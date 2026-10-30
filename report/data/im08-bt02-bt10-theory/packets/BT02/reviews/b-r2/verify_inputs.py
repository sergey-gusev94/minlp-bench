from pathlib import Path
from hashlib import sha256
import json,difflib,subprocess,sys
P=Path(__file__).resolve().parents[2]; O=Path(__file__).resolve().parent
rows=[]
for e in json.loads((P/'content-manifest.json').read_text())['files']:
 b=(P/e['path']).read_bytes(); good=sha256(b).hexdigest()==e['sha256'] and len(b)==e['bytes']; assert good,e['path']; rows.append({'path':e['path'],'sha256':sha256(b).hexdigest(),'bytes':len(b),'ok':good})
git=[]
sources=json.loads((P/'source-manifest.json').read_text())['files']
for e in sources:
 b=(P/e['path']).read_bytes();assert sha256(b).hexdigest()==e['sha256'] and len(b)==e['bytes']
 if 'commit' in e:
  repo,name=e['origin'].split(':',1)
  obj=e['commit']+':'+name
  gb=subprocess.check_output(['git','-C',repo,'show',obj]);assert gb==b,obj
  blob=subprocess.check_output(['git','-C',repo,'rev-parse',obj],text=True).strip()
  if 'blob' in e: assert e['blob']==blob
  git.append({'path':e['path'],'commit':e['commit'],'blob':blob,'sha256':sha256(gb).hexdigest(),'ok':True})
t=json.loads((P/'inputs/authority/source-identities.json').read_text()); ti={e['path']:e for e in t['notes_files']}; matched=[]
for e in sources:
 pre='inputs/notes/'
 if e['path'].startswith(pre) and e['path'][len(pre):] in ti:
  assert ti[e['path'][len(pre):]]['sha256']==e['sha256'];matched.append(e['path'])
base=P/'inputs/notes/research-20261026-bound-tightening'; frozen=base/'reviews/inputs/face-first-discovery-r1/main.md';live=base/'directions/face-first-discovery/main.md'
d=''.join(difflib.unified_diff(frozen.read_text().splitlines(True),live.read_text().splitlines(True),fromfile='historical-reviewed-main',tofile='captured-live-main'))
assert d==(P/'live-frozen.diff').read_text()
release=json.loads((P/'inputs/authority/root-release.json').read_text());g=release['actual_report_gate'];assert g['status']=='PASS'
assert sha256(Path(g['path']).read_bytes()).hexdigest()==g['sha256']
prior=[]
for r in g['two_fresh_whole_actual_reviews']:
 assert r['verdict']=='PASS' and r['full_scope'] and not r['unresolved_findings']
 for k in ('receipt','review'):
  f=Path('/home/sgusev/worktrees/minlp-campaign-report')/r[k]['path'];assert sha256(f.read_bytes()).hexdigest()==r[k]['sha256']
 prior.append(r['identity'])
old=json.loads((P/'superseded/r1/content-manifest.json').read_text())
for e in old['files']:
 b=(P/'superseded/r1'/e['path']).read_bytes();assert sha256(b).hexdigest()==e['sha256'] and len(b)==e['bytes'],e['path']
r={'status':'PASS','manifest_sha256':sha256((P/'content-manifest.json').read_bytes()).hexdigest(),'report_sha256':sha256((P/'report.tex').read_bytes()).hexdigest(),'entries':len(rows),'all_entries_verified':True,'source_entries':len(sources),'git_captures':git,'triage_note_matches':matched,'historical_live_diff_exact':True,'preserved_r1_entries':len(old['files']),'root_gate_sha256':g['sha256'],'prior_actual_reviews_verified':prior,'files':rows}
name=sys.argv[1] if len(sys.argv)>1 else 'verification.json';(O/name).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k not in ['files','git_captures','triage_note_matches']},indent=2))
