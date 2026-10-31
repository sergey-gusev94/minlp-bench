"""Read-only stdlib metadata verification. Never execute scientific evidence."""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, subprocess
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C=O.parent/'report-jc01-code-proposal-41125218340'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def check(p,x):
 b=p.read_bytes();assert len(b)==x['bytes'] and sha(b)==x['sha256'],str(p);return b
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--phase',choices=['private','after-code-application'],default='private');a=ap.parse_args()
s=load(O/'seal.json');assert (O/'SEAL.sha256').read_text()==sha((O/'seal.json').read_bytes())+'  seal.json\n'
paths={x['path'] for x in s['files']};assert len(paths)==len(s['files'])
assert paths=={p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file() and p.relative_to(O).as_posix() not in ('seal.json','SEAL.sha256')}
for x in s['files']:
 assert not PurePosixPath(x['path']).is_absolute() and '..' not in PurePosixPath(x['path']).parts;check(O/x['path'],x)
app=load(O/'application-manifest.json');owner='report/chapters/jc01-cardinality-anchors.tex';files=app['files']
assert app['ready_for_code'] is False and app['actual_report_integration_reviewed'] is False and app['report_integration_pending'] is True
assert {x['path'] for x in files}=={p.relative_to(O/'proposed').as_posix() for p in (O/'proposed').rglob('*') if p.is_file()}
assert len({x['path'] for x in files})==len(files)
for x in files:
 raw=check(O/'proposed'/x['path'],x)
 if x['action']=='new_file':assert not (R/x['path']).exists() and not (R/x['path']).is_symlink(),x['path']
 else:
  assert x['path']==owner and x['action']=='append_existing_owner_at_eof'
  pre=check(O/x['preimage_path'],x['required_preimage']);suffix=check(O/x['append_path'],x['append']);assert raw==pre+suffix
  assert sha(pre)=='6f0fcc9a39456c32dfa3d0a8235ff0c3f5356b6d7d88002c1a9d815a6ab390ff'
  if a.phase=='private':assert (R/owner).read_bytes()==(O/'support/published-owner-at-entry.tex').read_bytes();assert (C/'proposed'/owner).read_bytes()==pre
  else:check(R/owner,x['required_preimage'])
assert sha((C/'seal.json').read_bytes())=='1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965'
for x in load(C/'seal.json')['files']:check(C/x['path'],x)
for x in app['required_existing_files_after_code_application']:
 p=R/x['path']
 if not p.exists() and a.phase=='private':p=C/'proposed'/x['path']
 check(p,x)
for x in load(O/'proposed/report/data/jc01-affine-cancellation-b4ca/source-body-transformations.json'):
 raw=check(O/'proposed'/x['original_path'],x['original']);body=check(O/'proposed'/x['component_path'],x['component']);assert body==raw[x['body_byte_start_inclusive']:x['body_byte_end_exclusive']]
protected=load(O/'support/protected-before.json');assert len(protected['files'])==476
for p,h in protected['files'].items():assert sha((R/p).read_bytes())==h,p
assert not set(git('diff','--cached','--name-only','-z').decode().split('\0')).intersection(protected['files'])
d=load(O/'validation/document-receipt.json');assert d['pages']==34 and d['overfull']==d['missing_or_undefined']==0 and d['exact_full_future_owner_used']
for x in d['project_inputs']:check(O/x['path'],x)
v=load(O/'validation/visual-readback.json');assert v['all_pages_visually_read']==list(range(1,35)) and not v['unresolved_visual_findings'] and v['actual_report_gate'] is False
for x in v['pages']:
 for k in ('text','image'):check(O/x[k]['path'],x[k])
rr=load(O/'validation/recovery-roundtrip.json');assert rr['status']=='PASS_CUSTODY_ONLY' and rr['closure_missing']==[]
assert [(x['physical_files'],x['hardlink_groups'],x['full_roundtrip']) for x in rr['summaries']]==[(410,0,True),(7915,14,True)]
print(json.dumps({'status':'PASS_PRIVATE_SEALED_PROPOSAL','phase':a.phase,'seal_sha256':sha((O/'seal.json').read_bytes()),'files_authenticated':len(paths),'application_files':len(files),'full_chapter_pages':34,'protected_476_unchanged_unstaged':True,'owner_append_prefix_exact':True,'ready_for_root_inspection':True,'ready_for_code':False,'actual_report_integration_reviewed':False,'report_integration_pending':True,'source_speed_production':'DEFERRED','new_ROOT_SOURCE_or_DATA_vote':False},indent=2,sort_keys=True))
