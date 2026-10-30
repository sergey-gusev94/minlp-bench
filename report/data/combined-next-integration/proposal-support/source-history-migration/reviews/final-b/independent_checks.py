"""Read-only authority inputs, with all created files in this review directory."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

OUT = Path(__file__).resolve().parent
PACKET = OUT.parents[1]
FIXTURE = PACKET / 'fixture'
REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT = 'a0234554e6d7906b4a3f6e89085dc95883e3253a'
sha = lambda b: hashlib.sha256(b).hexdigest()
gitdir = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--absolute-git-dir'], text=True).strip()
os.environ['GIT_DIR'] = gitdir
sys.path.insert(0, str(FIXTURE / 'report/tools'))
import source_history as history
import measured_extension as ext

results = {}
manifest = json.loads((PACKET / 'application.json').read_bytes())
patch_fixture = OUT / 'application-fixture'
patch_fixture.mkdir(exist_ok=True)
for entry in manifest['files']:
    path = patch_fixture / entry['destination']
    if entry['preimage_sha256']:
        data = subprocess.check_output(['git', '-C', str(REPO), 'show', COMMIT + ':' + entry['destination']])
        assert sha(data) == entry['preimage_sha256']
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    else:
        path.unlink(missing_ok=True)
    assert sha((PACKET / entry['source']).read_bytes()) == entry['proposed_sha256']
local_env = dict(os.environ)
local_env.pop('GIT_DIR', None)
local_env.pop('GIT_WORK_TREE', None)
for flags in (['--check'], []):
    subprocess.run(['git', 'apply', *flags, str(PACKET / 'proposed.patch')], cwd=patch_fixture, env=local_env, check=True)
for entry in manifest['files']:
    assert sha((patch_fixture / entry['destination']).read_bytes()) == entry['proposed_sha256']
results['exact_preimage_patch_and_output'] = 'PASS'

source = json.loads((FIXTURE / ext.REGISTRIES[1]).read_bytes())['features'][-1]
snapshot_root = OUT / 'source-snapshot-fixture'
(snapshot_root / 'report').mkdir(parents=True, exist_ok=True)
snapshot = history.Snapshot(snapshot_root, COMMIT)
for layer in ext.LAYERS:
    name = source[layer]
    assert sha(snapshot(name)) == source[layer + '_sha256']
    target = snapshot_root / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(b'REVIEW-ONLY MODIFIED CURRENT TEXT; NOT EVIDENCE\n')
    assert sha(snapshot(name)) == source[layer + '_sha256']
    assert snapshot(name) != target.read_bytes()
results['real_git_six_layer_snapshot_ignores_modified_current_text'] = 'PASS'

campaign = ext.load_campaign(FIXTURE / 'report')
assert campaign['successor_events'] == 0
assert campaign['current_decisions']['discopt-book-star-cuts']['candidate'] == 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
assert campaign['current_decisions']['discopt-book-star-cuts']['run'] == '40995788260'
assert campaign['current_decisions']['discopt-book-star-cuts']['accepted_recommendation'] == 'off'
assert history.HISTORY_SHA256 is None
assert ext.TRANCHE_SHA256 == '85e6836259dafca707ed903d69e04a31cd0b91b723d20ca733a2b0e68b68da05'
results['real_r1_current_identity_no_successor_and_independent_pins'] = 'PASS'

output = OUT / 'impact.tex'
subprocess.run(['python3', 'report/tools/decision_impact_table.py', ext.REGISTRIES[2], '--topic-map', ext.REGISTRIES[0], '--document', 'main', '--out', str(output)], cwd=FIXTURE, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), check=True)
assert output.read_bytes() == (FIXTURE / 'report/features/generated/decision-impact.tex').read_bytes()
results['actual_r1_impact_unchanged'] = 'PASS'

protected = json.loads((PACKET.parent / 'preserved-worktree.json').read_bytes())
assert not ({entry['destination'] for entry in manifest['files']} & set(protected['files']))
assert all(sha((Path(protected['root']) / name).read_bytes()) == digest for name, digest in protected['files'].items())
results['all_476_protected_paths_unchanged_and_no_application_overlap'] = 'PASS'
(OUT / 'independent-results.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
