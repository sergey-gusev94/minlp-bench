from pathlib import Path
import hashlib
import json
import re
import subprocess

R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-result-certificate-integration-20261031')
O = D / 'actual-review'
records = []

def check(name, ok):
    records.append({'name': name, 'passed': bool(ok)})
    if not ok:
        raise AssertionError(name)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def bound(root, files, label):
    if isinstance(files, list):
        files = {v['path']: v for v in files}
    for name, v in files.items():
        p = root / name
        check(label + ':' + name, p.is_file() and p.stat().st_size == v['bytes'] and digest(p) == v['sha256'])

try:
    check('subject', digest(D / 'review-input.json') == '64a609587209622e84eb007fccd01ac5f002a3b44207ce63776a7d331c804d2b')
    subject = json.loads((D / 'review-input.json').read_text())
    check('282-bound-files', len(subject['files']) == 282)
    bound(R, subject['files'], 'actual')
    bound(R, subject['unchanged_controls'], 'control')
    for name, key in [('packet-bindings.json', 'packet_bindings_sha256'), ('actual-TeX-inputs.json', 'actual_TeX_bindings_sha256'), ('unchanged-pages.json', 'unchanged_pages_sha256')]:
        check(name + ':binding', digest(D / name) == subject[key])
    actual = json.loads((D / 'actual-TeX-inputs.json').read_text())
    bound(R, actual, 'TeX')
    check('49-current-TeX-inputs', len(actual) == 49)
    old = json.loads((D / 'old-TeX-inputs.json').read_text())
    unchanged = {k: v for k, v in old.items() if k != 'report/engineering.tex'}
    check('45-old-nonroot-TeX', len(unchanged) == 45)
    bound(R, unchanged, 'old-TeX')
    packets = json.loads((D / 'packet-bindings.json').read_text())
    for label, v in packets.items():
        p = R / 'report/data/discopt-miqp-result-certificate-20261031' / label / 'packet'
        bound(p, v['all_files'], label + ':all')
        check(label + ':seal', digest(p / 'SEAL.json') == v['seal_sha256'])
        check(label + ':manifest', digest(p / 'MANIFEST.json') == v['manifest_sha256'])
        manifest = json.loads((p / 'MANIFEST.json').read_text())
        bound(p, manifest['files'], label + ':payload')
        for version in ['r1', 'r2']:
            s = json.loads((p / ('REVIEW-SUBJECT-' + version + '.json')).read_text())
            if version == 'r2':
                bound(p, s['files'], label + ':final-subject')
        for role in (['scoped-owner'] if label == 'owner' else ['math', 'source']):
            receipt = json.loads((p / 'reviews' / role / 'receipt-r2.json').read_text())
            target = digest(p / 'REVIEW-SUBJECT-r2.json')
            check(label + ':' + role + ':review-subject', receipt['subject']['sha256'] == target)
    chapter = R / 'report/chapters/engineering/discopt-miqp-result-certificate'
    for label, source in [('owner', 'report-ready.tex'), ('certificate', 'report-theory.tex')]:
        p = R / 'report/data/discopt-miqp-result-certificate-20261031' / label / 'packet' / source
        check(label + ':complete-body-byte-exact', (chapter / (label + '-body.tex')).read_bytes() == p.read_bytes())
    def extract(pdf, target):
        subprocess.run(['pdftotext', '-layout', str(pdf), str(target)], check=True)
        return target.read_text().split('\f')[:-1]
    before = extract(D / 'before/report/engineering.pdf', O / 'before-readback-r1.txt')
    after = extract(R / 'report/engineering.pdf', O / 'actual-readback-r1.txt')
    check('PDF-120-before', len(before) == 120)
    check('PDF-130-current', len(after) == 130)
    check('current-PDF-bound', digest(R / 'report/engineering.pdf') == subject['PDF_sha256'])
    def body(s):
        lines = s.splitlines()
        while lines and not lines[-1].strip():
            lines.pop()
        if lines and re.fullmatch(r'\s*\d+\s*', lines[-1]):
            lines.pop()
        return '\n'.join(lines).strip()
    mapping = json.loads((D / 'unchanged-pages.json').read_text())
    check('119-matched-pages', len(mapping['matched']) == 119)
    check('only-old-TOC3-unmatched', mapping['unmatched_old'] == [3])
    for i, j in mapping['matched']:
        check('old-page-%s-to-%s' % (i, j), body(before[i-1]) == body(after[j-1]))
    (O / 'affected-readback-r1.txt').write_text('\n\n'.join('PHYSICAL PAGE %s\n%s' % (i, after[i-1]) for i in subject['required_pages']))
    final_log = (D / 'build-pass3/engineering.log').read_text()
    check('no-overfull-or-unresolved', not any(v in final_log for v in ['Overfull', 'undefined references', 'multiply defined']))
    preserved = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
    check('476-protected', len(preserved) == 476)
    for name, sha in preserved.items():
        check('protected:' + name, digest(R / name) == sha)
    staged = subprocess.check_output(['git', 'diff', '--cached', '--name-only', '-z'], cwd=R).decode().strip('\0').split('\0')
    check('protected-UNSTAGED', not set(staged) & set(preserved))
    result = {'status': 'PASS', 'checks': len(records), 'records': records}
except Exception as error:
    result = {'status': 'FAIL', 'checks': len(records), 'error': repr(error), 'records': records}
    raise
finally:
    (O / 'checks-r1.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'checks': len(records)}))
