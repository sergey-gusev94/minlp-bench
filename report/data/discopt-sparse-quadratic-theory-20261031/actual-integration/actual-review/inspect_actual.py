"""Fresh read-only administration for the assigned actual report review.

Historical programs are hashed as data. No candidate module is imported.
Only this review directory receives output.
"""
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path('/home/sgusev/worktrees/minlp-campaign-report')
W = Path('/home/sgusev/work/minlp-theory-speed-20261030')
B = W / 'baseline-resume-20261031'
PUB = B / 'live-next-wave-20261101/report-publish-three'
Q = PUB / 'quadratic'
OUT = Q / 'actual-review'
P = B / 'remaining-preparation-reviews-20261031/quadratic-report'
BASE = 'b93753a46fe0f4ea0bc9d5338bed83bf2f8c0418'
DATA = R / 'report/data/discopt-sparse-quadratic-theory-20261031'
CH = R / 'report/chapters/engineering/discopt-sparse-quadratic-theory'
failures = []
bindings = []
checks = []

def sha(data):
    return hashlib.sha256(data).hexdigest()

def check(name, result, detail=None):
    row = {'name': name, 'pass': bool(result)}
    if detail is not None:
        row['detail'] = detail
    checks.append(row)
    if not result:
        failures.append(row)

def bind(path, expected=None):
    p = Path(path)
    try:
        data = p.read_bytes()
        row = {'path': str(p), 'bytes': len(data), 'sha256': sha(data)}
        if expected:
            row['expected_sha256'] = expected['sha256']
            row['pass'] = row['sha256'] == expected['sha256'] and ('bytes' not in expected or row['bytes'] == expected['bytes'])
        else:
            row['pass'] = True
    except Exception as e:
        row = {'path': str(p), 'pass': False, 'error': str(e)}
    bindings.append(row)
    if not row['pass']:
        failures.append(row)
    return row

def read_json(path):
    return json.loads(Path(path).read_text())

def git(*args):
    return subprocess.check_output(['git', '-C', str(R), *args])

task = bind(PUB / 'TASK.md', {'sha256': '4405075afd90dc793705a8900aff34e1482802a86a40e83140dfc5aa52135d28'})
actual_input = bind(Q / 'actual-review-inputs.json')
application_binding = bind(Q / 'application.json')
inputs = read_json(Q / 'actual-review-inputs.json')
application = read_json(Q / 'application.json')
for row in inputs['files'] + inputs['rendered_pages'] + [inputs['custody']]:
    bind(row['path'], row)
check('actual_input_file_count', len(inputs['files']) == 20)
check('selected_pages_complete', [int(Path(x['path']).stem) for x in inputs['rendered_pages']] == [1,2,3,4,5,79,80,81,82,83,84,85])
for path in ['application.json', 'affected-text.txt', 'owner-readback.json', 'prior-review-resolution.json', 'unchanged-page-map.json']:
    check('local_and_retained_' + path, (Q / path).read_bytes() == (DATA / 'actual-integration' / path).read_bytes())

seal = read_json(P / 'SEAL.json')
bind(P / 'SEAL.json')
bind(P / seal['manifest']['path'], seal['manifest'])
manifest = read_json(P / 'MANIFEST.json')
for row in manifest['files']:
    bind(P / row['path'], row)
check('all_63_private_manifest_members', len(manifest['files']) == 63)
proposal_manifest = read_json(P / 'APPLICATION-MANIFEST.json')
for row in proposal_manifest['files']:
    src = P / 'application' / row['path']
    dst = R / row['destination']
    expected = src.read_bytes()
    if dst.name == 'component.tex':
        needle = b'\\label{ch:discopt-sparse-quadratic-theory}\n'
        status_input = b'\\input{data/discopt-sparse-quadratic-theory-20261031/actual-integration/publication-status}\n'
        check('wrapper_only_adds_current_status_input', dst.read_bytes() == expected.replace(needle, needle + status_input, 1))
    else:
        check('proposal_copy_exact:' + row['path'], dst.read_bytes() == expected)
check('exact_original_scientific_body', (CH / 'body.tex').read_bytes() == (B / 'discopt-followup-parallel-20261031/quadratic-theory/report-ready.tex').read_bytes())

external = read_json(DATA / 'external-evidence.json')
external_count = 0
for packet in external['packets']:
    for row in packet['files']:
        bind(row['path'], row)
        external_count += 1
    if 'manifest' in packet:
        member_manifest = read_json(packet['manifest']['path'])
        members = member_manifest['files']
        check('complete_external_packet:' + packet['name'], len(members) == packet['manifest_member_count'] and {str(Path(packet['directory']) / row['path']) for row in members} | {packet['manifest']['path']} == {row['path'] for row in packet['files']})
bind(external['preserved_originals']['path'], external['preserved_originals'])
check('all_65_complete_external_bindings', external_count == 65)
custody = read_json(inputs['custody']['path'])
check('retained_entry_custody_complete', custody['summary']['bindings'] == 4358 and not custody['summary']['failures'] and all(row['ok'] for row in custody['bindings']))

resolution = read_json(Q / 'prior-review-resolution.json')
for row in resolution['current_preimages']:
    bind(row['path'], row)
    check('preimage_matches_base:' + row['original'], Path(row['path']).read_bytes() == git('show', BASE + ':' + row['original']))
for row in resolution['immutable_published_history']:
    data = git('show', row['commit'] + ':' + row['original'])
    check('history_blob:' + row['commit'] + ':' + row['original'], sha(data) == row['sha256'] and len(data) == row['bytes'] and git('rev-parse', row['commit'] + ':' + row['original']).decode().strip() == row['git_blob'])
check('history_resolution_captured_before_overwrite', resolution['before_any_overwrite'] is True)
pre = (Q / 'preimages/report/engineering.tex').read_bytes()
post = (R / 'report/engineering.tex').read_bytes()
new_input = b'\\input{chapters/engineering/discopt-sparse-quadratic-theory/component}\n\n'
check('parent_exact_single_input_append', post == pre.replace(b'\\appendix', new_input + b'\\appendix', 1))
check('after_complete_accepted_route_before_appendix', post.index(b'\\input{chapters/engineering/discopt-diagonal-ordinary-route/component}') < post.index(new_input) < post.index(b'\\appendix') and post.count(new_input) == 1)
check('destinations_absent_at_base', not git('ls-tree', '-r', '--name-only', BASE, '--', 'report/chapters/engineering/discopt-sparse-quadratic-theory', 'report/data/discopt-sparse-quadratic-theory-20261031'))
label_locations = {}
for path in (R / 'report').rglob('*.tex'):
    for label in re.findall(r'\\label\{([^}]+)\}', path.read_text(errors='replace')):
        label_locations.setdefault(label, []).append(str(path))
for label, path in application['new_label_uniqueness'].items():
    check('unique_new_label:' + label, label_locations.get(label) == [path], label_locations.get(label))

inventory = read_json(W / 'preserved-worktree.json')
protected = inventory['files']
protected_errors = []
for name, expected in protected.items():
    path = R / name
    if not path.is_file() or sha(path.read_bytes()) != expected:
        protected_errors.append(name)
staged = git('diff', '--cached', '--name-only', '-z').decode().split('\0')
staged = [x for x in staged if x]
tracked_changed = [x for x in git('diff', '--name-only', BASE, '-z').decode().split('\0') if x]
untracked = [x for x in git('ls-files', '--others', '--exclude-standard', '-z').decode().split('\0') if x]
protected_tracked = [x for x in tracked_changed if x in protected]
protected_untracked = [x for x in untracked if x in protected]
topic_new = [x for x in untracked if x not in protected]
actual_owned = {str(Path(row['path']).relative_to(R)) for row in inputs['files']}
check('all_476_protected_exact', len(protected) == 476 and not protected_errors, protected_errors)
check('protected_16_tracked_460_untracked', len(protected_tracked) == 16 and len(protected_untracked) == 460)
check('all_protected_unstaged_and_index_empty', not staged, staged)
check('only_owned_tracked_delta', set(tracked_changed) - set(protected) == {'report/engineering.tex', 'report/engineering.pdf'})
new_manifest_paths = actual_owned - {'report/engineering.tex', 'report/engineering.pdf'}
ignored_payloads = [x for x in git('ls-files', '--others', '--ignored', '--exclude-standard', '-z', '--', *sorted(new_manifest_paths)).decode().split('\0') if x]
check('only_manifest_bound_new_paths', set(topic_new) | set(ignored_payloads) == new_manifest_paths and not (set(topic_new) - new_manifest_paths), {'untracked':topic_new,'ignored_bound_payloads':ignored_payloads})
check('expected_base_HEAD', git('rev-parse', 'HEAD').decode().strip() == BASE)
check('expected_topic_branch', git('branch', '--show-current').decode().strip() == 'report/sparse-quadratic-theory-20261101')

pdf = R / 'report/engineering.pdf'
pdfinfo = subprocess.check_output(['pdfinfo', str(pdf)]).decode()
pages_count = int(re.search(r'^Pages:\s+(\d+)', pdfinfo, re.M).group(1))
check('actual_149_physical_pages', pages_count == 149)
pdf_text = subprocess.check_output(['pdftotext', '-layout', str(pdf), '-']).decode()
old_text = subprocess.check_output(['pdftotext', '-layout', str(Q / 'preimages/report/engineering.pdf'), '-']).decode()
pages = pdf_text.split('\f')
old_pages = old_text.split('\f')
if not pages[-1].strip(): pages.pop()
if not old_pages[-1].strip(): old_pages.pop()
check('actual_full_extraction_matches_build_readback', pdf_text == (Q / 'build/engineering.txt').read_text())
affected = ''.join('PHYSICAL PAGE ' + str(n) + '\n' + pages[n-1].strip() + '\n\n' for n in [1,2,3,4,5,79,80,81,82,83,84,85])
# Compare per-page content without imposing this fresh reader's envelope format.
retained_affected = (Q / 'affected-text.txt').read_text()
sections = re.split(r'PHYSICAL PAGE (\d+)\n', retained_affected)
check('fresh_affected_text_equals_retained', len(sections) == 25 and all(pages[int(sections[i])-1].strip() == sections[i+1].strip() for i in range(1,len(sections),2)))

def normalize_page(text):
    # Match the retained map's trimming of surrounding extraction whitespace.
    return re.sub(r'\n\s*\d+\s*$', '', text.rstrip()).strip()

page_map = read_json(Q / 'unchanged-page-map.json')
page_matches = []
for row in page_map['matched_pages']:
    a = normalize_page(old_pages[row['old_page']-1])
    b = normalize_page(pages[row['new_page']-1])
    page_matches.append({'old_page': row['old_page'], 'new_page': row['new_page'], 'equal': a == b, 'sha256': sha(a.encode())})
check('all_140_prior_content_pages_unchanged', len(page_matches) == 140 and all(row['equal'] for row in page_matches))
check('all_140_page_map_hashes_exact', all(a['sha256'] == b['normalized_text_sha256'] for a,b in zip(page_matches,page_map['matched_pages'])))
check('only_prior_title_TOC_unmatched', page_map['old_unmatched_pages'] == [1,2,3])
destinations = subprocess.check_output(['pdfinfo', '-dests', str(pdf)]).decode()
relevant_destinations = [line for line in destinations.splitlines() if any(s in line for s in ['chapter.17', 'section.17.1', 'appendix.A'])]
check('new_chapter_and_section_destinations', any(re.match(r'\s*80\s', x) and 'chapter.17' in x for x in relevant_destinations) and any(re.match(r'\s*81\s', x) and 'section.17.1' in x for x in relevant_destinations))
log = (DATA / 'actual-integration/final-engineering.log').read_text()
check('no_undefined_references_or_rerun_request', not re.search(r'undefined|multiply defined|Rerun to get|Label\(s\) may have changed', log, re.I))
overfull = re.findall(r'Overfull \\hbox \(([^p]+)pt too wide\)', log)
check('retained_minor_overfulls_only', overfull == ['1.01393', '2.47852'], overfull)
check('scope_flags_remain_false', application['scope_flags'] == {'code':False,'practical_baseline':False,'activation':False,'DATA':False,'performance':False})
status = (DATA / 'actual-integration/publication-status.tex').read_text()
check('sibling_diagnostics_explicitly_pending', 'DD source-reach and native-refusal sibling' in status and 'diagnostics remain pending and are not adopted here.' in status)

result = {
    'schema': 'fresh-scoped-actual-report-inspection/v1',
    'utc': datetime.now(timezone.utc).isoformat(),
    'task': task,
    'actual_input_manifest': actual_input,
    'application': application_binding,
    'base': BASE,
    'actual_pdf': bind(pdf),
    'checks': checks,
    'binding_count': len(bindings),
    'bindings': bindings,
    'protected': {'count':len(protected),'tracked':len(protected_tracked),'untracked':len(protected_untracked),'hash_errors':protected_errors,'staged':staged},
    'tracked_topic_delta': sorted(set(tracked_changed) - set(protected)),
    'new_topic_paths': sorted(topic_new),
    'ignored_bound_payloads': ignored_payloads,
    'current_preimages': resolution['current_preimages'],
    'immutable_history_bindings_checked': len(resolution['immutable_published_history']),
    'external_binding_count': external_count,
    'page_matches': page_matches,
    'PDF_physical_pages': pages_count,
    'relevant_PDF_destinations': relevant_destinations,
    'overfull_pt': overfull,
    'failures': failures,
    'historical_programs_executed': False,
    'solver_native_scientific_test_or_build_runs': 0,
    'shared_workspace_mutations': 0,
}
(OUT / 'inspection.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'checks':len(checks),'bindings':len(bindings),'failures':failures,'protected':result['protected'],'new_topic_files':len(topic_new),'history':len(resolution['immutable_published_history']),'PDF_destinations':relevant_destinations}, indent=2))
