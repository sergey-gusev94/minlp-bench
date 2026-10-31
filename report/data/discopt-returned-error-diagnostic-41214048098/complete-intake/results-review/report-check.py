from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
D = B / 'discopt-telemetry-report-integration-20261031'
I = B / 'discopt-telemetry-intake-20261031'
O = I / 'results-review'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
expected_pdf = sys.argv[1]
checks = []
inputs = {}


def raw(path):
    value = path.read_bytes()
    inputs[str(path)] = {'bytes': len(value), 'sha256': hashlib.sha256(value).hexdigest()}
    return value


def sha(path):
    return hashlib.sha256(raw(path)).hexdigest()


def obj(path):
    return json.loads(raw(path))


def ck(name, ok):
    checks.append({'check': name, 'pass': bool(ok)})
    assert ok, name


ck('final expected PDF bytes', sha(R / 'report/main.pdf') == expected_pdf)
binding = obj(D / 'actual-input-binding.json')
ck('ROOT actual PDF binding', binding['actual_report_pdf_sha256'] == expected_pdf and binding['actual_report_pages'] == 2041)
for name, entry in binding['source_inputs'].items():
    ck('current source ' + name, sha(R / name) == entry['sha256'] and (R / name).stat().st_size == entry['bytes'])
ck('all875 earlier inputs retained', binding['old_inputs'] == 875 and binding['old_unchanged'] == 874 and len(binding['source_inputs']) == 876)
ck('one appended source and one new leaf', binding['old_changed'] == ['report/chapters/discopt-affine-correction-results-41205577690.tex'] and binding['new_inputs'] == ['report/chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex'])
app = obj(D / 'application.json')
ck('application binding', sha(D / 'application.json') == binding['application_sha256'])
ck('unchanged publication parent', app['parent_HEAD'] == subprocess.check_output(['git', '-C', str(R), 'rev-parse', 'HEAD']).decode().strip() == '2f032e7cece2b895e5717e770a43543b89fc6055')
for item in app['operations']:
    target = R / item['target']
    ck('actual postimage ' + item['target'], sha(target) == item['after_sha256'] and target.stat().st_size == item['bytes'])
    if item['kind'] == 'append_exact':
        old = subprocess.check_output(['git', '-C', str(R), 'show', 'HEAD:' + item['target']])
        ck('old bytes retained ' + item['target'], hashlib.sha256(old).hexdigest() == item['before_sha256'] and raw(target) == old + item['addition_utf8'].encode())
scope = obj(D / 'affected-pages.json')
ck('complete24 selected scope and two new pages', len(scope['physical_pages_one_based']) == scope['count'] == 24 and scope['new_diagnostic_pages'] == [1513, 1514])
leaf_name = 'report/chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex'
leaf = raw(R / leaf_name).decode()
table = leaf.split('\\toprule Case & Status & Returned message or scope', 1)[1].split('\\bottomrule', 1)[0]
displayed = {}
for line in table.splitlines():
    match = re.fullmatch(r'\\path\{([^}]+)\} & (error|feasible) & (.+)\\\\', line.strip())
    if match:
        name, status, message = match.groups()
        if message.startswith('\\path{'):
            ck('proper path cell ' + name, message.endswith('}'))
            message = message[6:-1]
        displayed[name] = {'status': status, 'message': message}
records = [json.loads(line) for line in raw(I / 'artifact/results.jsonl').decode().splitlines()]
candidates = {row['name']: row for row in records if row['arm'] == 'cand'}
ck('all8 source table cases exactly', set(displayed) == set(candidates) and len(displayed) == 8)
for name, cell in displayed.items():
    row = candidates[name]
    expected_message = row['returned_error'] if row['status'] == 'error' else row['algorithm_route']
    ck('source status and message ' + name, cell['status'] == row['status'] and cell['message'] == expected_message)
old_snapshot = R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json'
ck('inventory metadata unchanged', sha(old_snapshot) == '68e49f55fd8590a2ce36025acb7ea111ae915c751c53d1a43ebf63caa5c53bb9')
protected = obj(B / 'preserved-worktree.json')['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
for name, expected in protected.items():
    ck('protected ' + name, sha(R / name) == expected and name not in staged)

snapshot = O / 'actual-snapshot'
snapshot.mkdir()
shutil.copyfile(R / 'report/main.pdf', snapshot / 'main.pdf')
shutil.copyfile(D / 'actual-input-binding.json', snapshot / 'actual-input-binding.json')
shutil.copyfile(D / 'application.json', snapshot / 'application.json')
shutil.copyfile(D / 'affected-pages.json', snapshot / 'affected-pages.json')
shutil.copyfile(R / leaf_name, snapshot / 'diagnostic-leaf.tex')
shutil.copyfile(R / 'report/README.md', snapshot / 'README.md')
subprocess.run(['pdftotext', '-layout', str(snapshot / 'main.pdf'), str(snapshot / 'main.txt')], check=True)
pages = (snapshot / 'main.txt').read_text().split('\f')
if not pages[-1].strip():
    pages.pop()
ck('actual2041 pages', len(pages) == 2041)
text_dir = O / 'selected-page-text'
render_dir = O / 'rendered-pages'
text_dir.mkdir()
render_dir.mkdir()
for page in scope['physical_pages_one_based']:
    (text_dir / ('page-%04d.txt' % page)).write_text(pages[page - 1])
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-scale-to', '1500', '-png', '-singlefile',
        str(snapshot / 'main.pdf'), str(render_dir / ('page-%04d' % page))], check=True,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
selected_text = '\n'.join(pages[page - 1] for page in scope['new_diagnostic_pages'])
flat = ' '.join(selected_text.split())
for name in candidates:
    ck('PDF candidate name ' + name, name in flat or name.replace('_', '') in re.sub(r'[\s_]', '', flat))
for message in ['nonlinear row point authority is not qualified', 'exact-affine:Budget', 'exact-affine:Export', 'source-bound:numerical-affine-rows']:
    haystack = flat if ' ' in message else re.sub(r'\s+', '', selected_text)
    ck('PDF message ' + message, message in haystack)
ck('PDF source and recipe identities', all(value in re.sub(r'\s+', '', selected_text) for value in ['41214048098', '92664c4c92ce']))
ck('final input PDF unchanged after snapshot/render', sha(R / 'report/main.pdf') == expected_pdf)
(O / 'report-input-bindings.json').write_text(json.dumps(inputs, indent=2) + '\n')
(O / 'report-check-result.json').write_text(json.dumps({'status': 'PASS_BYTES_AND_COMPLETE_SOURCE_CASE_TABLE_PERSONAL_VISUAL_PENDING',
    'checks': checks, 'check_count': len(checks), 'actual_report_pdf_sha256': expected_pdf,
    'source_input_count': len(binding['source_inputs']), 'selected_pages': scope['physical_pages_one_based'],
    'displayed_case_cells': displayed, 'all24_rendered_from_immutable_snapshot': True,
    'personal_visual_review_complete': False}, indent=2) + '\n')
print(json.dumps({'status': 'PASS_BYTES_TABLE_AND_RENDER', 'checks': len(checks), 'selected_pages': len(scope['physical_pages_one_based']),
    'new_pages': scope['new_diagnostic_pages'], 'PDF_sha256': expected_pdf}))
