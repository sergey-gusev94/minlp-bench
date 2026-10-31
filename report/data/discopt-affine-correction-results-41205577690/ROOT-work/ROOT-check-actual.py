from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
D = B / 'discopt-affine-results-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, value):
    (D / name).write_text(json.dumps(value, indent=2) + '\n')


checks = []


def check(name, condition):
    checks.append({'check': name, 'pass': bool(condition)})
    assert condition, name


app = json.loads((D / 'composed-application.json').read_text())
allowed = {item['target'] for item in app['operations']}
for item in app['operations']:
    check('actual postimage ' + item['target'], sha(R / item['target']) == item['actual_sha256'])
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
check('index empty', not subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']))
for name, expected in protected.items():
    check('protected ' + name, sha(R / name) == expected)
changed = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--name-only', '-z']).decode().split('\0')) - {''}
check('only authorized tracked changes', changed <= allowed | set(protected) | {'report/main.pdf'})
old = json.loads((D / 'entry.json').read_text())['prior_source_inputs']
current = {}
for line in (R / 'report/main.fls').read_text().splitlines():
    if line.startswith('INPUT '):
        path = Path(line[6:])
        path = (path if path.is_absolute() else R / 'report' / path).resolve()
        if path.is_relative_to(R) and path.is_file() and path.suffix in ['.tex', '.md', '.csv', '.json', '.sty', '.cls']:
            current[str(path.relative_to(R))] = {'bytes': path.stat().st_size, 'sha256': sha(path)}
check('all873prior sources retained', len(old) == 873 and set(old) <= set(current))
changed_old = sorted(name for name in old if old[name]['sha256'] != current[name]['sha256'])
check('only three old source inputs change', set(changed_old) == {
    'report/main.tex', 'report/chapters/discopt-affine-correction-qualified.tex',
    'report/chapters/evidence/root-adoption-context-20261031.tex'})
new = sorted(set(current) - set(old))
check('exact new results chapter and complete tables', new == sorted([
    'report/chapters/discopt-affine-correction-results-41205577690.tex',
    'report/data/discopt-affine-correction-results-41205577690/tables/all-pairs.tex']))
snapshot = R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json'
check('all45 and measured inventory unchanged', sha(snapshot) == '68e49f55fd8590a2ce36025acb7ea111ae915c751c53d1a43ebf63caa5c53bb9')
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
chapter = {}
for number in [1, 80, 81, 82]:
    chapter[number] = next(i for i, page in enumerate(pages, 1) if re.search(r'(?m)^Chapter ' + str(number) + r'\s*$', page))
check('chapter81 is completed Discopt comparison', 'Discopt correction results' in flat[chapter[81] - 1])
selected = set(range(1, chapter[1] + 1)) | set(range(chapter[81] - 2, chapter[82] + 1)) | {chapter[80]}
located = {}
for needle in ['Later Discopt completed-run checkpoint', 'Completed 45-family theory inventory',
               'Current work remaining in the 45-family inventory', 'Later Discopt checkpoint.']:
    located[needle] = [i for i, page in enumerate(flat, 1) if needle in page]
    for number in located[needle]:
        if number > chapter[1]:
            selected.update(range(max(1, number - 1), min(len(pages), number + 1) + 1))
selected = sorted(selected)
out = D / 'selected-pages'
out.mkdir(exist_ok=True)
for number in selected:
    (out / ('page-%04d.txt' % number)).write_text(pages[number - 1])
save('affected-pages.json', {'physical_pages_one_based': selected, 'count': len(selected),
    'all_new_results_pages': list(range(chapter[81], chapter[82])), 'chapter_starts': chapter,
    'located_context': located, 'whole_report_review': False,
    'scope': 'Complete new results/case-table chapter; affected qualification/adoption/current-summary and navigation boundaries; unchanged mathematics/SOURCE/old DATA reviewed previously.'})
save('actual-input-binding.json', {'source_inputs': current, 'old_inputs': len(old),
    'old_unchanged': len(old) - len(changed_old), 'old_changed': changed_old, 'new_inputs': new,
    'actual_report_pdf_sha256': sha(R / 'report/main.pdf'), 'actual_report_pages': len(pages),
    'composed_application_sha256': sha(D / 'composed-application.json'),
    'work_remaining_sha256': sha(snapshot)})
save('integration-checks.json', {'status': 'BUILD_AND_BYTES_PASS_DATA_AND_AFFECTED_REVIEW_PENDING',
    'checks': checks, 'count': len(checks), 'official_DATA_acceptance': False,
    'actual_affected_report_review': False, 'both_feature_holds_remain': True,
    'protected476_exact_UNSTAGED': True})
print(json.dumps({'checks': len(checks), 'PDF_pages': len(pages), 'selected_pages': len(selected),
    'new_results_pages': chapter[82] - chapter[81], 'source_inputs': len(current),
    'PDF_sha256': sha(R / 'report/main.pdf'), 'chapter_starts': chapter}))
