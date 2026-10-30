from pathlib import Path
import datetime
import hashlib
import json
import re
import shutil
import subprocess

base = Path('/home/sgusev/work/minlp-theory-speed-20261030')
root = Path('/home/sgusev/worktrees/minlp-campaign-report')
packet = base / 'report-path-seven'
migration = base / 'source-history-migration'
output = base / 'root-integration-next'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def save(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2) + '\n')

assert subprocess.check_output(['git', '-C', str(root), 'rev-parse', 'HEAD'], text=True).strip() == 'a0234554e6d7906b4a3f6e89085dc95883e3253a'
assert not subprocess.check_output(['git', '-C', str(root), 'diff', '--cached', '--name-only'])
protected = json.loads((base / 'preserved-worktree.json').read_text())['files']
for name, h in protected.items():
    assert sha(root / name) == h, name
plan = json.loads((packet / 'application-manifest.json').read_text())
mp = json.loads((migration / 'application.json').read_text())
ready = json.loads((packet / 'ready.json').read_text())
seal = json.loads((migration / 'seal.json').read_text())
assert ready['ready_for_root_inspection'] and seal['ready_for_root_inspection']
assert sha(packet / 'application-manifest.json') == ready['application_manifest']['sha256']
assert sha(migration / 'application.json') == seal['application_manifest']['sha256']
for ref in ready['independent_entire_proposal_reviews']:
    assert ref['verdict'] == 'PASS'
    for k in ('review', 'report', 'receipt'):
        assert sha(packet / ref[k]['path']) == ref[k]['sha256']
for ref in seal['independent_fresh_final_whole_reviews']:
    assert ref['verdict'] == 'PASS' and sha(migration / ref['path']) == ref['sha256']

paths = set()
for item in plan['files']:
    name = item['destination']
    assert Path(name).as_posix() == name and name.startswith('report/') and '..' not in Path(name).parts
    assert name not in protected and name not in paths
    paths.add(name)
    src, dest = Path(item['source']), root / name
    assert sha(src) == item['sha256'] and src.stat().st_size == item['bytes'], name
    before = item['required_input_sha256']
    assert (not dest.exists()) if before is None else (dest.is_file() and sha(dest) == before), name
for item in mp['files']:
    name = item['destination']
    assert name not in protected
    src, dest = migration / item['source'], root / name
    assert sha(src) == item['proposed_sha256'], name
    before = item['preimage_sha256']
    assert (not dest.exists()) if before is None else (dest.is_file() and sha(dest) == before), name
for item in plan['unchanged_uncommitted_canonical_publication_inputs']:
    assert sha(root / item['destination']) == item['sha256'] == sha(Path(item['source']))

before = {n: sha(root / n) if (root / n).is_file() else None for n in paths | {x['destination'] for x in mp['files']}}
for item in plan['files']:
    dest = root / item['destination']
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(item['source'], dest)
for item in plan['files']:
    assert sha(root / item['destination']) == item['sha256']

pin_path = root / 'report/tools/measured_extension.py'
new_pin = re.search(r"^TRANCHE_SHA256 = '([0-9a-f]{64})'$", pin_path.read_text(), re.M).group(1)
for item in mp['files']:
    name = item['destination']
    if name in ('report/tools/measured_extension.py', 'report/tools/README.md'):
        continue
    dest = root / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(migration / item['source'], dest)
text = (migration / 'proposed/report/tools/measured_extension.py').read_text()
text = re.sub(r"^TRANCHE_SHA256 = '[0-9a-f]{64}'$", "TRANCHE_SHA256 = '" + new_pin + "'", text, flags=re.M)
pin_path.write_text(text)
assert sha(pin_path) == '01f817a6b0dd71ef09b2955d38527b36fb72297160cb67c542495e089c60cb9c'
assert 'HISTORY_SHA256 = None' in (root / 'report/tools/source_history.py').read_text()
assert not (root / 'report/data/source-history/revisions.json').exists()

readme = root / 'report/tools/README.md'
text = readme.read_text()
old = 'The current tranche retains one accepted decision per new feature. A later source\nrevision/rerun requires a separately reviewed append-only migration, retaining R1;\nno fake ID, count increase or runtime contract change substitutes for it.'
new = (migration / 'proposed/report/tools/README.md').read_text().split('The v1 tranche retains one accepted first admission per feature.', 1)[1]
assert text.count(old) == 1
text = text.replace(old, 'The v1 tranche retains one accepted first admission per feature.' + new.rstrip())
text = text.replace('path R1 is the second admission.\nits previous', 'path R1 is the second admission.\nThe previous')
text = text.replace('Current a0234554 extension proposal:', 'Current integrated extension:')
text = text.replace('The only runtime code change\nis the exact descriptor hash pin; v1 admission semantics are unchanged. Later', 'The path admission changes its descriptor pin; the separately reviewed\nsource-history tooling adds frozen-version validation and explicit successor\nprojection. No successor is authorized while HISTORY_SHA256 is None. Later')
text += '\nPublication includes all five canonical files for each new run. Check their\nGit object presence in the resulting commit; local path/hash validation alone\ndoes not establish that an artifact was published.\n'
readme.write_text(text)

for n, h in protected.items():
    assert sha(root / n) == h, n
publication = set(paths) | {x['destination'] for x in mp['files']}
publication.update(x['destination'] for x in plan['unchanged_uncommitted_canonical_publication_inputs'])
canonical = {}
for feature, run in [('discopt-book-star-cuts', '40995788260'), ('discopt-quadratic-path-cuts', '41002436370'), ('scip-quadratic-path-cuts', '41010769189')]:
    for name in ('run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl'):
        rel = 'report/data/' + feature + '/' + run + '/' + name
        publication.add(rel)
        canonical[rel] = sha(root / rel)
save(output / 'initial-application.json', {
    'schema': 1, 'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'input_report_head': 'a0234554e6d7906b4a3f6e89085dc95883e3253a',
    'path_proposal_manifest_sha256': sha(packet / 'application-manifest.json'),
    'migration_manifest_sha256': sha(migration / 'application.json'),
    'path_exact_files_applied_before_tool_merge': len(plan['files']),
    'migration_files': len(mp['files']), 'v1_tranche_sha256': new_pin,
    'HISTORY_SHA256': None, 'successor_descriptor_present': False,
    'protected_files_unchanged': len(protected),
    'book_R1_publication_gap': 'Five exact already-bound local canonical files explicitly added to final publication plan; old a023455 did not track them. No DATA value/source/judgment change.',
    'canonical_publication_inputs': canonical,
    'preimage_sha256': before,
    'root_merged_tool_files': ['report/tools/measured_extension.py', 'report/tools/README.md'],
    'publication_paths': sorted(publication),
    'status': 'APPLIED_PENDING late-addenda, actual checks/build/readback and two independent entire actual-integration reviews'
})
print(json.dumps({'path_files': len(plan['files']), 'publication_paths': len(publication), 'canonical_inputs': len(canonical), 'protected_unchanged': len(protected), 'tool_merge_sha256': sha(pin_path)}, indent=2))
