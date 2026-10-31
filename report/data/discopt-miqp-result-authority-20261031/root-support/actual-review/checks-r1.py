from pathlib import Path
from fractions import Fraction
import hashlib
import json
import re
import subprocess

R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-result-authority-intake-20261031')
O = D / 'actual-review'
N = R / 'report/data/discopt-miqp-result-authority-20261031'
records = []

def check(label, value):
    records.append({'label': label, 'pass': bool(value)})
    if not value:
        raise AssertionError(label)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(p, m, label):
    check(label + ':bytes', p.stat().st_size == m['bytes'])
    check(label + ':sha256', sha(p) == m['sha256'])

subject = json.loads((D / 'review-input.json').read_text())
check('subject', sha(D / 'review-input.json') == '37ff65cddb174f8ca45179366e71af2fa3040ac2918a542eff0dac7356e84ad3')
check('actual-file-count', len(subject['files']) == 152)
for f, m in subject['files'].items():
    check('safe-path:' + f, not Path(f).is_absolute() and '..' not in Path(f).parts)
    verify(R / f, m, f)
for f, m in subject['unchanged_controls'].items():
    verify(R / f, m, 'unchanged:' + f)

before = json.loads((D / 'before.json').read_text())
check('before-head', before['head'] == subject['before_head'])
check('before-README', sha(D / 'before/README.md') == before['files']['README.md']['sha256'])
check('before-root', sha(D / 'before/report/engineering.tex') == before['files']['report/engineering.tex']['sha256'])
check('before-PDF', sha(D / 'before/report/engineering.pdf') == before['files']['report/engineering.pdf']['sha256'])
for f, m in before['files'].items():
    verify(D / 'before' / f, m, 'preimage:' + f)
old = json.loads((D / 'old-TeX-inputs.json').read_text())
check('old-input-count', len(old) == 49)
for f, m in old.items():
    if f != 'report/engineering.tex':
        verify(R / f, m, 'old-nonroot:' + f)
check('actual-TeX-binding', sha(D / 'actual-TeX-inputs-r2.json') == subject['actual_TeX_bindings_sha256'])
actual = json.loads((D / 'actual-TeX-inputs-r2.json').read_text())
check('actual-input-count', len(actual) == 51)
for f, m in actual.items():
    verify(R / f, m, 'actual-TeX:' + f)

manifest = json.loads((N / 'packet/MANIFEST.json').read_text())
check('payload-count', len(manifest['files']) == 137)
for f, m in manifest['files'].items():
    verify(N / 'packet' / f, m, 'packet:' + f)
seal = json.loads((N / 'packet/SEAL.json').read_text())
ready = json.loads((N / 'packet/ready.json').read_text())
check('packet-seal', sha(N / 'packet/SEAL.json') == subject['packet_seal_sha256'])
check('packet-manifest-edge', seal['manifest_sha256'] == sha(N / 'packet/MANIFEST.json'))
check('packet-ready-edge', seal['ready_sha256'] == sha(N / 'packet/ready.json'))
for f, h in ready['final_review_receipts'].items():
    check('final-SOURCE-receipt:' + f, sha(N / 'packet' / f) == h)
    v = json.loads((N / 'packet' / f).read_text())
    check('SOURCE-final-head:' + f, v['head'] == ready['head'])
    check('SOURCE-final-base:' + f, v['base'] == ready['source_base'])
    check('SOURCE-unconditional:' + f, v['unconditional'] is True)
    check('SOURCE-verdict:' + f, v['verdict'] == 'SOURCE PASS')
check('no-Model-activation', ready['Model_MIQP_active'] is False)
check('no-performance', ready['performance_qualified'] is False)
check('no-DATA', ready['DATA_ready'] is False)
check('no-sibling', ready['combined_sibling_qualified'] is False)
check('private-ROOT-status', ready['ROOT_accepted'] is False)
check('private-SOURCE-module', ready['SOURCE_ready'] is True and ready['native_module_binding_qualified'] is True)

pref = N / 'packet-preflight'
check('preflight-receipt', sha(pref / 'receipt.json') == subject['packet_preflight_receipt_sha256'])
pr = json.loads((pref / 'receipt.json').read_text())
check('preflight-PASS', pr['status'] == 'PASS' and pr['full_scope'] and not pr['required_findings'] and not pr['conditions'])
check('six-heavy-binaries-already-verified', pr['six_indexed_local_binaries_verified'] is True)
check('no-heavy-binary-rehash-in-this-review', True)

fmt = json.loads((D / 'format-adaptations.json').read_text())
check('format-binding', sha(D / 'format-adaptations.json') == subject['format_adaptations_sha256'])
body = (R / 'report/chapters/engineering/discopt-miqp-result-authority/body.tex').read_text()
raw = (N / 'packet/report-ready.tex').read_text()
restored = body
for change in fmt['changes']:
    check('unique-format-change:' + change['after'], restored.count(change['after']) == 1)
    restored = restored.replace(change['after'], change['before'])
check('exact-body-after-inverse-format', restored == raw)
check('raw-body-binding', sha(N / 'packet/report-ready.tex') == fmt['source_body_sha256'])
check('rendered-body-binding', sha(R / 'report/chapters/engineering/discopt-miqp-result-authority/body.tex') == fmt['rendered_body_sha256'])
check('README-exact-prefix', (R / 'README.md').read_bytes().startswith((D / 'before/README.md').read_bytes()))
oldroot = (D / 'before/report/engineering.tex').read_text()
newroot = (R / 'report/engineering.tex').read_text()
added = '\n\\input{chapters/engineering/discopt-miqp-result-authority/component}\n'
check('root-only-one-include-addition', newroot.replace(added, '', 1) == oldroot)

subprocess.run(['pdftotext', '-layout', str(R / 'report/engineering.pdf'), str(O / 'current-text-r1.txt')], check=True)
subprocess.run(['pdftotext', '-layout', str(D / 'before/report/engineering.pdf'), str(O / 'before-text-r1.txt')], check=True)
current = (O / 'current-text-r1.txt').read_text().split('\f')[:-1]
previous = (O / 'before-text-r1.txt').read_text().split('\f')[:-1]
check('current-PDF-hash', sha(R / 'report/engineering.pdf') == subject['PDF_sha256'])
check('current-PDF-pages', len(current) == 132)
check('old-PDF-pages', len(previous) == 130)
def pagebody(s):
    lines = s.splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    if lines and re.fullmatch(r'\s*\d+\s*', lines[-1]):
        lines.pop()
    return '\n'.join(lines).strip()
mapping = json.loads((D / 'unchanged-pages-r2.json').read_text())
check('page-continuity-metadata', sha(D / 'unchanged-pages-r2.json') == subject['unchanged_pages_sha256'])
check('129-old-bodies', len(mapping['matched']) == 129)
check('only-old-contents-3-unmatched', mapping['unmatched_old'] == [3])
for a, b in mapping['matched']:
    check(f'old-page-{a}-current-{b}', pagebody(previous[a-1]) == pagebody(current[b-1]))
required = subject['required_pages']
check('required-pages-exact', required == [2, 3, 65, 66, 67, 68])
(O / 'affected-text-r1.txt').write_text('\n\n'.join(f'PHYSICAL PAGE {p}\n{current[p-1]}' for p in required))
for p in required:
    subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-scale-to', '1500', '-png', '-singlefile', str(R / 'report/engineering.pdf'), str(O / f'page-{p}-r1')], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

log = (D / 'build-pass6/engineering.log').read_text()
check('no-overfull', 'Overfull' not in log)
check('no-unresolved-ref', 'undefined references' not in log and 'multiply defined' not in log)
check('only-inherited-warning', [x for x in log.splitlines() if 'Warning' in x] == ['Package amsmath Warning: Foreign command \\over;'])
wrapper = (R / 'report/chapters/engineering/discopt-miqp-result-authority/component.tex').read_text()
for name, phrase in {
    'compiler-preimage-loss': 'A compiler-failure full-source preimage was not separately',
    'wheel-runtime-distinction': 'a wheel alone does not identify the final qualified installed',
    'local-only-binary-custody': 'Git does not recover those',
    'incidental-parser-unit': 'existing corpus-parser unit',
    'not-whole-suite-green': 'No claim of fully green repository-wide tests',
    'no-public-falseoptimal': 'It does not establish a final public false-optimal',
    'no-route-restoration': 'suspended Model MIQP route',
    'no-combined-sibling': 'combine the independent deadline sibling',
}.items():
    check('wrapper:' + name, phrase in wrapper)

check('exact-fixture-primal', Fraction(1,2)*12*1*1 - 3*4 == -6)
check('weak-floor-distinct', -36 < -6)
check('weak-floor-does-not-close', Fraction(-6)-Fraction(-36) > Fraction(1,10**8)*6)
check('equal-roles-can-close-only-checked', Fraction(-6)-Fraction(-6) == 0)

protected = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
check('protected-count', len(protected) == 476)
staged = set(subprocess.check_output(['git', 'diff', '--cached', '--name-only', '-z'], cwd=R).decode().strip('\0').split('\0'))
for f, h in protected.items():
    check('protected:' + f, sha(R / f) == h)
    check('UNSTAGED:' + f, f not in staged)

result = {'status': 'PASS', 'count': len(records), 'scope': 'fresh metadata, immutable report/text continuity and small exact-data checks; no solver/native or saved program execution', 'checks': records}
(O / 'checks-r1.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'checks': len(records), 'required_pages_rendered': required, 'PDF_pages': len(current)}))
