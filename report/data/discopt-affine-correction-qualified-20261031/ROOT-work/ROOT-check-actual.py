from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
D = B / 'discopt-affine-report-integration-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, value):
    (D / name).write_text(json.dumps(value, indent=2) + '\n')


checks = []


def check(name, value):
    checks.append({'check': name, 'pass': bool(value)})
    assert value, name


app = json.loads((D / 'composed-application.json').read_text())
allowed = {item['target'] for item in app['operations']}
for item in app['operations']:
    check('applied bytes ' + item['target'], sha(R / item['target']) == item['actual_sha256'])
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
staged = subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'])
check('index empty', not staged)
for name, expected in protected.items():
    check('protected ' + name, sha(R / name) == expected)
changes = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--name-only', '-z']).decode().split('\0')) - {''}
check('only authorized tracked files changed', changes <= allowed | set(protected) | {'report/main.pdf'})

entry = json.loads((D / 'entry.json').read_text())
old = entry['prior_source_inputs']
current = {}
for line in (R / 'report/main.fls').read_text().splitlines():
    if not line.startswith('INPUT '):
        continue
    path = Path(line[6:])
    path = (path if path.is_absolute() else R / 'report' / path).resolve()
    if path.is_relative_to(R) and path.is_file() and path.suffix in ['.tex', '.md', '.csv', '.json', '.sty', '.cls']:
        current[str(path.relative_to(R))] = {'bytes': path.stat().st_size, 'sha256': sha(path)}
check('all prior872 source inputs retained', len(old) == 872 and set(old) <= set(current))
changed = [name for name in old if old[name]['sha256'] != current[name]['sha256']]
check('only main and adoption wrapper changed in prior input set', set(changed) == {
    'report/main.tex', 'report/chapters/evidence/root-adoption-context-20261031.tex'})
added = sorted(set(current) - set(old))
check('only new correction chapter added to input set', added == ['report/chapters/discopt-affine-correction-qualified.tex'])

snapshot = R / 'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json'
check('accepted45-family snapshot unchanged', sha(snapshot) == '68e49f55fd8590a2ce36025acb7ea111ae915c751c53d1a43ebf63caa5c53bb9')
state = json.loads(snapshot.read_text())
check('45 complete families and seven accepted first admissions', len(state['families']) == 45
      and all(item['full_report_theory_packet'] for item in state['families'])
      and len(state['accepted_first_admissions']) == 7)
check('zero remaining and90 partition7-0-83-0', state['counts']['remaining_family_theory_source_packets'] == 0
      and [state['counts'][key] for key in ['accepted_measured_ports', 'authorized_unmeasured_investigations',
          'other_unmeasured_ports_in_reviewed_families', 'port_slots_in_remaining_families']] == [7, 0, 83, 0])

log = (R / 'report/main.log').read_text()
critical = [line for line in log.splitlines() if any(term in line for term in [
    'Overfull', 'undefined', 'multiply defined', 'destination with the same identifier', 'Missing character'])]
save('layout-diagnostics.json', {'critical': critical, 'other_warning_lines': [line for line in log.splitlines() if 'Warning' in line or 'Underfull' in line]})
check('no critical glyph/reference/duplicate/overflow diagnostic', not critical)
for name, target in [('main.pdf', 'actual-report.pdf'), ('main.log', 'actual-report.log'), ('main.fls', 'actual-report.fls')]:
    shutil.copyfile(R / 'report' / name, D / target)
subprocess.run(['pdftotext', '-layout', str(D / 'actual-report.pdf'), str(D / 'actual-report.txt')], check=True)
raw = (D / 'actual-report.txt').read_text()
pages = raw.split('\f')
if not pages[-1].strip():
    pages.pop()
flat = [' '.join(page.split()) for page in pages]
first = next(i for i, page in enumerate(pages, 1) if re.search(r'(?m)^Chapter 1\s*$', page))
start = next(i for i, page in enumerate(pages, 1) if re.search(r'(?m)^Chapter 80\s*$', page))
end = next(i for i, page in enumerate(pages, 1) if i > start and re.search(r'(?m)^Chapter 81\s*$', page))
check('chapter80 is new correction', 'Discopt exact-affine correction' in flat[start - 1])
selected = set(range(1, first + 1)) | set(range(start - 1, end + 1))
needles = ['Later Discopt checkpoint.', 'Shared-core correction progress', 'Current review policy.',
           'Current work remaining in the 45-family inventory', 'Completed 45-family theory inventory']
located = {}
for text in needles:
    located[text] = [i for i, page in enumerate(flat, 1) if text in page]
    for page in located[text]:
        if page > first:
            selected.update(range(max(1, page - 1), min(len(pages), page + 1) + 1))
selected = sorted(selected)
readback = D / 'selected-pages'
readback.mkdir(exist_ok=True)
for number in selected:
    (readback / ('page-%04d.txt' % number)).write_text(pages[number - 1])
save('affected-pages.json', {'physical_pages_one_based': selected, 'count': len(selected),
    'new_chapter_pages': list(range(start, end)), 'new_chapter_start': start, 'next_chapter_start': end,
    'located_context': located, 'whole_report_review': False,
    'scope': 'All new correction pages and boundaries; current navigation/TOC; changed adoption context and affected hold/progress/review/inventory summaries. Unchanged mathematical, SOURCE and DATA reviews reused.'})
save('actual-input-binding.json', {'source_inputs': current, 'old_input_count': len(old),
    'unchanged_old_inputs': len(old) - len(changed), 'changed_old_inputs': changed, 'new_inputs': added,
    'actual_report_pdf_sha256': sha(R / 'report/main.pdf'), 'actual_report_pages': len(pages),
    'work_remaining_sha256': sha(snapshot), 'composed_application_sha256': sha(D / 'composed-application.json')})
save('integration-checks.json', {'status': 'ACTUAL_BUILD_AND_METADATA_PASS_AFFECTED_REVIEW_PENDING',
    'checks': checks, 'check_count': len(checks), 'all476_protected_exact_UNSTAGED': True,
    'both_feature_holds_remain': True, 'no_new_SOURCE_DATA_native_speed_baseline_or_feature_vote': True,
    'actual_report_integration_reviewed': False})
print(json.dumps({'checks': len(checks), 'selected_pages': len(selected), 'new_pages': end - start,
    'PDF_pages': len(pages), 'PDF_sha256': sha(R / 'report/main.pdf'),
    'input_count': len(current), 'changed_prior_inputs': changed, 'added_inputs': added}))
