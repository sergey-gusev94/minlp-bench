from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
D = B / 'discopt-telemetry-report-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, value):
    (D / name).write_text(json.dumps(value, indent=2) + '\n')


checks = []


def check(name, condition):
    checks.append({'check': name, 'pass': bool(condition)})
    assert condition, name


app = json.loads((D / 'application.json').read_text())
allowed = {item['target'] for item in app['operations']}
for item in app['operations']:
    check('actual application ' + item['target'], sha(R / item['target']) == item['after_sha256'])
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
check('index empty', not subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']))
for name, expected in protected.items():
    check('protected ' + name, sha(R / name) == expected)
changed = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--name-only', '-z']).decode().split('\0')) - {''}
check('only allowed tracked changes', changed <= allowed | set(protected) | {'report/main.pdf'})
old = json.loads((D / 'entry.json').read_text())['prior_source_inputs']
current = {}
for line in (R / 'report/main.fls').read_text().splitlines():
    if line.startswith('INPUT '):
        path = Path(line[6:])
        path = (path if path.is_absolute() else R / 'report' / path).resolve()
        if path.is_relative_to(R) and path.is_file() and path.suffix in ['.tex', '.md', '.csv', '.json', '.sty', '.cls']:
            current[str(path.relative_to(R))] = {'bytes': path.stat().st_size, 'sha256': sha(path)}
check('all875 old sources retained', len(old) == 875 and set(old) <= set(current))
changes = [name for name in old if old[name]['sha256'] != current[name]['sha256']]
check('only results owner appended', changes == ['report/chapters/discopt-affine-correction-results-41205577690.tex'])
added = sorted(set(current) - set(old))
check('only new diagnostic source added', added == ['report/chapters/evidence/discopt-returned-error-diagnostic-41214048098.tex'])
snapshot = R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json'
check('inventory unchanged', sha(snapshot) == '68e49f55fd8590a2ce36025acb7ea111ae915c751c53d1a43ebf63caa5c53bb9')
log = (R / 'report/main.log').read_text()
critical = [line for line in log.splitlines() if any(term in line for term in [
    'Overfull', 'undefined', 'multiply defined', 'destination with the same identifier', 'Missing character'])]
save('layout-diagnostics.json', {'critical': critical,
    'other_warning_lines': [line for line in log.splitlines() if 'Warning' in line or 'Underfull' in line]})
check('no critical layout/reference/glyph diagnostic', not critical)
for source, target in [('main.pdf', 'actual-report.pdf'), ('main.log', 'actual-report.log'), ('main.fls', 'actual-report.fls')]:
    shutil.copyfile(R / 'report' / source, D / target)
subprocess.run(['pdftotext', '-layout', str(D / 'actual-report.pdf'), str(D / 'actual-report.txt')], check=True)
pages = (D / 'actual-report.txt').read_text().split('\f')
if not pages[-1].strip():
    pages.pop()
flat = [' '.join(page.split()) for page in pages]
first = next(i for i, text in enumerate(pages, 1) if re.search(r'(?m)^Chapter 1\s*$', text))
results = next(i for i, text in enumerate(pages, 1) if re.search(r'(?m)^Chapter 81\s*$', text))
start = next(i for i, text in enumerate(flat, 1) if i > results and 'Later returned-error diagnostic: run 41214048098' in text)
end = next(i for i, text in enumerate(pages, 1) if i > start and re.search(r'(?m)^Chapter 82\s*$', text))
selected = sorted(set(range(1, first + 1)) | set(range(start - 1, end + 1)) | {results, results + 3, results + 4})
out = D / 'selected-pages'
out.mkdir(exist_ok=True)
for number in selected:
    (out / ('page-%04d.txt' % number)).write_text(pages[number - 1])
save('affected-pages.json', {'physical_pages_one_based': selected, 'count': len(selected),
    'new_diagnostic_pages': list(range(start, end)), 'start': start, 'next_chapter_start': end,
    'whole_report_review': False, 'scope': 'All diagnostic pages and table; updated navigation/boundaries; earlier full-run telemetry/decision context. Unchanged source/math/fullDATA authority reused.'})
save('actual-input-binding.json', {'source_inputs': current, 'old_inputs': 875,
    'old_unchanged': 874, 'old_changed': changes, 'new_inputs': added,
    'actual_report_pdf_sha256': sha(R / 'report/main.pdf'), 'actual_report_pages': len(pages),
    'application_sha256': sha(D / 'application.json'), 'work_remaining_sha256': sha(snapshot)})
save('integration-checks.json', {'status': 'ACTUAL_BUILD_AND_BYTES_PASS_DIAGNOSTIC_REVIEW_PENDING',
    'checks': checks, 'count': len(checks), 'actual_report_and_diagnostic_review_accepted': False,
    'protected476_exact_UNSTAGED': True, 'both_feature_holds_remain': True})
print(json.dumps({'checks': len(checks), 'PDF_pages': len(pages), 'selected_pages': len(selected),
    'new_diagnostic_pages': end - start, 'source_inputs': len(current),
    'PDF_sha256': sha(R / 'report/main.pdf'), 'diagnostic_start': start, 'next_chapter': end}))
