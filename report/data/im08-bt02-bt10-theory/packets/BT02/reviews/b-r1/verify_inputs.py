from pathlib import Path
from hashlib import sha256
import json, subprocess
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
expected_manifest='99fbb467a4d122919ad3c526b777cb19211ea8e9fff801630b8a012db962bab0'
expected_report='7d85b4c9af8ebd8a480555c49820e37c359976876acfa45121b60c8de92841be'
h=lambda p:sha256(p.read_bytes()).hexdigest()
assert h(ROOT/'content-manifest.json')==expected_manifest
assert h(ROOT/'report.tex')==expected_report
m=json.loads((ROOT/'content-manifest.json').read_text()); checked=[]
for x in m['files']:
 p=ROOT/x['path']; assert h(p)==x['sha256'];assert p.stat().st_size==x['bytes'];checked.append(x['path'])
sources=json.loads((ROOT/'source-manifest.json').read_text());git=[]
for x in sources['files']:
 assert h(ROOT/x['path'])==x['sha256']
 if 'commit' in x:
  repo,rel=x['origin'].split(':',1)
  native=subprocess.check_output(['git','-C',repo,'show',x['commit']+':'+rel])
  assert sha256(native).hexdigest()==x['sha256']
  if 'blob' in x:
   assert subprocess.check_output(['git','-C',repo,'rev-parse',x['commit']+':'+rel],text=True).strip()==x['blob']
  git.append(x['path'])
release=json.loads((ROOT/'inputs/authority/root-release.json').read_text())
assert release['published_report_commit']=='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
g=release['actual_report_gate'];assert g['status']=='PASS'
assert g['sha256']=='ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598'
assert h(Path(g['path']))==g['sha256']
for r in g['two_fresh_whole_actual_reviews']:
 assert r['verdict']=='PASS' and r['full_scope'] and not r['unresolved_findings']
 for k in ('receipt','review'):
  assert h(Path('/home/sgusev/worktrees/minlp-campaign-report')/r[k]['path'])==r[k]['sha256']
print(json.dumps({'status':'PASS','manifest_sha256':expected_manifest,'report_sha256':expected_report,'manifest_entries_verified':len(checked),'files':checked,'immutable_git_sources_verified':git,'root_actual_gate_and_both_prior_PASS_artifacts_verified':True},indent=2))
