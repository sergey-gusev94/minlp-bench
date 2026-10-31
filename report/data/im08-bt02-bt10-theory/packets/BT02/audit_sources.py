"""Verify frozen sources and authority bindings. Local read-only originals."""
from pathlib import Path
from hashlib import sha256
import json, difflib
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'source-manifest.json').read_text())
for entry in manifest['files']:
    data=(ROOT/entry['path']).read_bytes()
    assert sha256(data).hexdigest()==entry['sha256']
    assert len(data)==entry['bytes']
triage=json.loads((ROOT/'inputs/authority/source-identities.json').read_text())
triage_by_path={x['path']:x for x in triage['notes_files']}
matches=[]
for e in manifest['files']:
    prefix='inputs/notes/'
    if e['path'].startswith(prefix):
        rel=e['path'][len(prefix):]
        if rel in triage_by_path:
            assert e['sha256']==triage_by_path[rel]['sha256']
            matches.append(rel)
release=json.loads((ROOT/'inputs/authority/root-release.json').read_text())
assert release['published_report_commit']=='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
gate=release['actual_report_gate'];assert gate['status']=='PASS'
assert gate['sha256']=='ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598'
assert sha256(Path(gate['path']).read_bytes()).hexdigest()==gate['sha256']
# Verify both existing actual-report review artifacts without substituting their
# scientific scope for this packet's two fresh reviews.
report_root=Path('/home/sgusev/worktrees/minlp-campaign-report')
old_reviews=[]
for r in gate['two_fresh_whole_actual_reviews']:
    assert r['verdict']=='PASS' and r['full_scope'] and not r['unresolved_findings']
    for k in ('receipt','review'):
        assert sha256((report_root/r[k]['path']).read_bytes()).hexdigest()==r[k]['sha256']
    old_reviews.append(r['identity'])
notes=ROOT/'inputs/notes/research-20261026-bound-tightening'
frozen=notes/'reviews/inputs/face-first-discovery-r1/main.md'
live=notes/'directions/face-first-discovery/main.md'
assert sha256(frozen.read_bytes()).hexdigest()=='0a398209034a145846992dc4699038d02acdd9a095ff908aaa677da9bc48ccf5'
assert sha256(live.read_bytes()).hexdigest()=='96e12328b6247dc288330df6dc128689d927517d02baacdbacd651fc20cebc68'
(ROOT/'live-frozen.diff').write_text(''.join(difflib.unified_diff(frozen.read_text().splitlines(True),live.read_text().splitlines(True),fromfile='historical-reviewed-main',tofile='captured-live-main')))
print(json.dumps({'status':'PASS','frozen_source_files':len(manifest['files']),'triage_notes_matches':matches,'published_report_commit':release['published_report_commit'],'actual_report_gate_sha256':gate['sha256'],'actual_report_review_identities_verified':old_reviews,'historical_main_sha256':sha256(frozen.read_bytes()).hexdigest(),'live_main_sha256':sha256(live.read_bytes()).hexdigest(),'native_scope':'immutable Git objects captured in source-manifest; no execution','report_context':'immutable 9b332a9; not actual report integration by this task'},indent=2))
