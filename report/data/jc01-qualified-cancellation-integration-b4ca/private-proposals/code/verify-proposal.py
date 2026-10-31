"""Read-only private application/custody verifier; never run input programs."""
from pathlib import Path, PurePosixPath
import hashlib, json, os, subprocess, sys
O=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def check(p,x):
 b=p.read_bytes();assert len(b)==x['bytes'] and sha(b)==x['sha256'],str(p);return b
def safe(p):return p and not PurePosixPath(p).is_absolute() and '..' not in PurePosixPath(p).parts
def git(p,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(p),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
app=load(O/'application-manifest.json');seen=set();appends=[]
assert app['actual_report_integration_reviewed'] is False
assert app['DATA_speed_admission_code_release'] is False
for x in app['files']:
 p=x['path'];assert safe(p) and p not in seen;seen.add(p);b=check(O/'proposed'/p,x)
 if x['action']=='new_file':assert x['preimage']=='ABSENT' and not (R/p).exists(),p
 else:
  assert x['action']=='append_existing_owner_at_eof';appends.append(p)
  pre=check(O/x['preimage_path'],x['preimage']);check(R/p,x['preimage']);suffix=check(O/x['append_path'],x['append']);assert b==pre+suffix
assert appends==['report/chapters/jc01-cardinality-anchors.tex']
assert seen=={p.relative_to(O/'proposed').as_posix() for p in (O/'proposed').rglob('*') if p.is_file()}
for x in app['required_existing_files']:check(R/x['path'],x)
for p,x in load(O/'support/shared-before.json').items():check(R/p,x)
protected=load(O/'support/protected-before.json');assert len(protected['files'])==476
for p,h in protected['files'].items():assert sha((R/p).read_bytes())==h
assert not set(git(R,'diff','--cached','--name-only','-z').decode().split('\0')).intersection(protected['files'])
after=load(O/'validation/preservation.json')
for repo,x in load(O/'support/git-before.json').items():
 assert git(repo,'rev-parse','HEAD').decode().strip()==x['head'];check(Path(x['index_path']),x['index'])
 original=dict(line.split(' ',1)[::-1] for line in x['refs'].splitlines());current=dict(line.split(' ',1)[::-1] for line in git(repo,'show-ref').decode().splitlines())
 assert all(current.get(k)==v for k,v in original.items())
 assert {k:v for k,v in current.items() if k not in original}==after['repositories'][repo]['added_administrative_refs']
for p,h in load(O/'support/anchors.json').items():assert sha(Path(p).read_bytes())==h,p
leaf=check(O/'proposed'/app['scientific_leaf']['path'],app['scientific_leaf']);assert sha(leaf)=='413b0881c1d3da6d0cff4ccae92e38d2d5694a24240eba35e47271890e9e3fda'
v=load(O/'validation/visual-readback.json');assert v['all_pages_viewed']==list(range(1,24)) and not v['actual_report_gate']
for x in v['files']:check(O/x['path'],x)
d=load(O/'validation/document-receipt.json');assert d['pages']==23 and d['overfull']==0 and d['undefined_or_missing_glyph']==0 and d['exact_full_owner_used']
for x in d['project_inputs']:check(O/x['path'],x)
rr=load(O/'validation/recovery-roundtrip.json');assert rr['complete_recovery_roundtrip'] and rr['physical_files']==7915 and rr['closure_missing']==[]
assert rr['hardlink_groups']==14 and rr['hardlink_relations_restored_and_verified']
cmd=[sys.executable,'-B',str(O/'proposed/report/data/discopt-jc01-qualified-41125218340/verify-recovery.py'),'--report-root',str(R)]
r=subprocess.run(cmd,capture_output=True);assert r.returncode==0,r.stderr.decode();recovery=json.loads(r.stdout)
sealed=(O/'seal.json').exists()
if sealed:
 s=load(O/'seal.json');assert s['ready_for_root_inspection'] is True and s['actual_report_integration_reviewed'] is False and s['DATA_speed_admission_code_release'] is False
 paths={x['path'] for x in s['files']};assert len(paths)==len(s['files'])
 assert paths=={p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file() and p.relative_to(O).as_posix() not in ('seal.json','SEAL.sha256')}
 for x in s['files']:assert safe(x['path']);check(O/x['path'],x)
 assert (O/'SEAL.sha256').read_text()==sha((O/'seal.json').read_bytes())+'  seal.json\n'
print(json.dumps({'status':'PASS_PRIVATE_PROPOSAL','sealed':sealed,'application_files':len(seen),'owner_append_only':True,'exact_author_leaf':True,'component_pages':23,'protected_476_unchanged_unstaged':True,'existing_refs_and_indexes_unchanged':True,'recorded_automatic_checkpoint_additions':after['unique_added_administrative_refs'],'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'DATA_speed_admission_code_release':False,'recovery':recovery},indent=2,sort_keys=True))
