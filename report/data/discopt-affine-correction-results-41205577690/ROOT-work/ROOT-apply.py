from pathlib import Path
import hashlib
import json
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
N = R / 'report/data/discopt-affine-correction-results-41205577690'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')


assert sha(P / 'SEAL.json') == '5632a2e3cba3c405b037fe3f43684699859a875b314e3da49f2ccd27efc7e584'
seal = json.loads((P / 'SEAL.json').read_text())
assert sha(P / 'MANIFEST.json') == seal['manifest_sha256']
assert sha(P / 'readiness.json') == seal['readiness_sha256']
manifest = json.loads((P / 'MANIFEST.json').read_text())
for name, entry in manifest['files'].items():
    assert not Path(name).is_absolute() and '..' not in Path(name).parts
    assert sha(P / name) == entry['sha256'] and (P / name).stat().st_size == entry['bytes'], name
assert sha(P / 'proposal/application.json') == seal['application_sha256']
assert sha(P / 'PAYLOAD-MANIFEST.json') == seal['payload_manifest_sha256']
app = json.loads((P / 'proposal/application.json').read_text())
payload = json.loads((P / 'PAYLOAD-MANIFEST.json').read_text())['files']
assert len(payload) == len(app['guards']) == 24
assert subprocess.check_output(['git', '-C', str(R), 'rev-parse', 'HEAD']).decode().strip() == app['report_head']
assert not subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'])
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
for name, expected in protected.items():
    assert sha(R / name) == expected, name
assert not N.exists()
pending = []
for operation in app['guards']:
    name = operation['path']
    assert name not in protected
    source = P / 'proposal/postimages' / name
    assert sha(source) == operation['postimage_sha256'] == payload[name]['sha256']
    before = None
    if operation['operation'] == 'replace_exact':
        before = (R / name).read_bytes()
        assert hashlib.sha256(before).hexdigest() == operation['preimage_sha256']
    else:
        assert operation['operation'] == 'create_absent' and not (R / name).exists()
    pending.append((name, source.read_bytes(), before))
prior_gate = R / 'report/data/discopt-affine-correction-qualified-20261031/root-integration.json'
assert sha(prior_gate) == '76a8a228b56016c6fcc6eaeb973b8e40262226d8a4060e31794c827c25cc777d'
dump(D / 'entry.json', {'parent_HEAD': app['report_head'], 'private_seal_sha256': sha(P / 'SEAL.json'),
    'private_manifest_sha256': sha(P / 'MANIFEST.json'), 'all_guarded24_postimages_verified_before_any_write': True,
    'previous_PDF_sha256': sha(R / 'report/main.pdf'),
    'prior_source_inputs': json.loads(prior_gate.read_text())['source_inputs'],
    'prior_gate_sha256': sha(prior_gate), 'protected476_exact_UNSTAGED': True})

adaptations = {
    'report/README.md': [(
        'returned causes were not exported. Status is `PRELIMINARY_UNACCEPTED`, pending\n'
        'two fresh official NEW-run DATA reviews and ROOT judgment. No speed/baseline\n',
        'returned causes were not exported. The original owner packet remains\n'
        '`PRELIMINARY_UNACCEPTED`; the later official NEW-run DATA reviews and ROOT\n'
        '[applicability judgment](data/discopt-affine-correction-results-41205577690/root-integration.json)\n'
        'have their own authority. No speed/baseline\n')],
    'report/chapters/discopt-affine-correction-qualified.tex': [(
        '\\section{Later completed-run checkpoint: preliminary DATA only}\n',
        '\\section{Later completed-run checkpoint and applicability}\n'), (
        '\\texttt{PRELIMINARY\\_UNACCEPTED}. No baseline or speed recommendation is accepted;\n'
        'two fresh official DATA reviews and ROOT judgment remain pending. Both feature\n',
        '\\texttt{PRELIMINARY\\_UNACCEPTED} in the original owner packet. Official DATA\n'
        'reviews and ROOT\'s later applicability judgment are recorded separately in\n'
        '\\path{data/discopt-affine-correction-results-41205577690/root-integration.json}.\n'
        'No baseline promotion or speed gain follows. Both feature\n')],
    'report/chapters/evidence/root-adoption-context-20261031.tex': [(
        '\\paragraph{Later Discopt completed-run checkpoint (preliminary DATA).}',
        '\\paragraph{Later Discopt completed-run checkpoint and applicability.}'), (
        'This is \\texttt{PRELIMINARY\\_UNACCEPTED}, pending two official NEW-run DATA\n'
        'reviews and ROOT judgment. It supplies no speed/baseline adoption or new SCIP\n',
        'The original owner packet is \\texttt{PRELIMINARY\\_UNACCEPTED}. Official\n'
        'NEW-run DATA reviews and ROOT\'s later applicability judgment have their own\n'
        'record under \\path{data/discopt-affine-correction-results-41205577690/}.\n'
        'This supplies no speed/baseline adoption or new SCIP\n')],
    'report/chapters/discopt-affine-correction-results-41205577690.tex': [(
        'Two fresh official NEW-run DATA reviews and ROOT judgment remain pending. Actual report integration and affected-parts review are false in this private proposal.',
        'The original private proposal supplied no official DATA vote or actual integration approval. The two official NEW-run DATA reviews, ROOT applicability judgment and actual affected-parts report review are recorded separately in \\path{data/discopt-affine-correction-results-41205577690/root-integration.json}; those later records govern acceptance.'), (
        '\\texttt{\\seqsplit{PRELIMINARY\\_UNACCEPTED}} recommendation: retain both holds and do not treat this comparison as a baseline adoption or speed recommendation.',
        'The applicability recommendation is to retain both holds and withhold baseline promotion for this candidate. This comparison supplies no speed recommendation.'), (
        'ROOT should obtain the two fresh independent official NEW-run DATA reviews, then judge the current correction\'s applicability and acceptable capability before any separate baseline/default/epoch or feature action. This is a proposal and owner calculation only; it issues no acceptance or approval vote.',
        'The two official independent NEW-run DATA reviews assess recorded accuracy and completeness; that acceptance does not itself approve baseline adoption. ROOT\'s separate record governs the applicability judgment and preserves this original owner calculation as preparation history.'), (
        'The actual shared report and Git index are untouched; all 476 protected files remain byte-exact and unstaged. ROOT retains application, one affected-parts actual report review, both official DATA reviews, publication and judgment.',
        'Private preparation left the shared report and Git index untouched. All 476 protected originals remain byte-exact and unstaged. Actual ROOT application, the one affected-parts report review, both official DATA reviews, publication and judgment have their separate record.')]
}
operations = []
for name, data, before in pending:
    original_sha = hashlib.sha256(data).hexdigest()
    used = []
    if name in adaptations:
        text = data.decode()
        for original, replacement in adaptations[name]:
            assert text.count(original) == 1, name
            text = text.replace(original, replacement)
            used.append({'original': original, 'replacement': replacement})
        data = text.encode()
    destination = R / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    if before is not None:
        pre = D / 'preimages' / name
        pre.parent.mkdir(parents=True, exist_ok=True)
        pre.write_bytes(before)
    destination.write_bytes(data)
    operations.append({'target': name, 'before_sha256': None if before is None else hashlib.sha256(before).hexdigest(),
        'private_postimage_sha256': original_sha, 'actual_sha256': hashlib.sha256(data).hexdigest(),
        'bytes': len(data), 'ROOT_preparation_wording_adaptations': used})
dump(D / 'composed-application.json', {'parent_HEAD': app['report_head'],
    'private_application_sha256': sha(P / 'proposal/application.json'), 'operations': operations,
    'scope': 'Exact guarded postimages plus explicit preparation-versus-later-ROOT-authority wording only. No numerical/table/source-contract change.',
    'DATA_review_and_actual_report_acceptance': False,
    'no_baseline_tag_default_epoch_registry_ledger_advice_or_merge_action': True})
for name, expected in protected.items():
    assert sha(R / name) == expected
print(json.dumps({'verified_sealed_private_files': len(manifest['files']), 'applied_files': len(operations),
    'ROOT_wording_adaptations': len(adaptations), 'protected476_exact_UNSTAGED': True}))
