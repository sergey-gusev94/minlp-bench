"""Final readback/restoration/outer-seal verification; never changes a ref."""
import datetime,hashlib,json,subprocess
from pathlib import Path
O=Path(__file__).parent;D=Path('/home/sgusev/repo/discopt-dev');B=O.parent.parent
URL='https://github.com/sergey-gusev94/discopt-dev/pull/29';HEAD='ef302b5661f42f420ff1c9c74d3448ab164ecce5';BASE='8740242d1688072bd9b444cc106a5b2370ccad86';ORIGINAL='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*a):return subprocess.check_output(['git',*a],cwd=D).decode().strip()
content=json.loads((O/'CONTENT.json').read_text());assert sha(O/'CONTENT.json')=='3e32c02cd7dff23d45df7856803e00f62ff8e423f7add12058b4dfffd662ff47'
for e in content['files']:
 p=O/e['path'];assert sha(p)==e['sha256'] and p.stat().st_size==e['bytes'],p
reviews=[]
for who in ('a','b'):
 p=O/'reviews/round1'/who/'receipt.json';r=json.loads(p.read_text());text=json.dumps(r)
 assert HEAD in text and content['base'] in text and sha(O/'CONTENT.json') in text
 assert r.get('verdict',r.get('vote'))=='PASS',r
 reviews.append({'reviewer':who,'receipt':str(p.relative_to(O)),'sha256':sha(p),'review_sha256':sha(p.parent/'review.md'),'vote':'PASS','whole_scope':'Verify complete substantive review/receipt in recorded artifact; no focused vote transfer.'})
assert git('branch','--show-current')=='feat/onehot-transport-floor'
assert git('rev-parse','HEAD')==ORIGINAL and not git('status','--porcelain')
assert git('rev-parse','feat/reciprocal-resource-certificate')==HEAD
assert git('rev-parse','main')==BASE and git('rev-parse','baseline^{}')==BASE
link=D/'python/discopt/_rust.abi3.so';old=json.loads((O/'authentication.json').read_text())
assert str(link.readlink())==old['extension']['target'] and sha(link)==old['extension']['sha256']
refs=dict(line.split(' ',1)[::-1] for line in git('show-ref').splitlines())
prior=dict(line.split(' ',1)[::-1] for line in old['refs'].strip().splitlines())
assert {k:v for k,v in refs.items() if k not in ('refs/heads/feat/reciprocal-resource-certificate','refs/remotes/origin/feat/reciprocal-resource-certificate')}=={k:v for k,v in prior.items() if k not in ('refs/heads/feat/reciprocal-resource-certificate','refs/remotes/origin/feat/reciprocal-resource-certificate')}
protected=json.loads((B/'preserved-worktree.json').read_text());R=Path(protected['root']);assert len(protected['files'])==476
for p,h in protected['files'].items():assert sha(R/p)==h,p
staged=subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0');assert not set(staged)&protected['files'].keys()
protection={'count':476,'all_exact':True,'none_staged':True,'ROOT_other_staging_allowed':True,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};(O/'post-protected.json').write_text(json.dumps(protection,indent=2)+'\n')
remote=json.loads((O/'remote-after.json').read_text());assert remote['html_url']==URL and remote['state']=='open' and not remote['merged'] and not remote['draft'];assert remote['head']['sha']==HEAD and remote['base']['sha']==BASE and remote['base']['ref']=='main'
body=(O/'pr-body.md').read_text();assert remote['body'].rstrip('\n')==body.rstrip('\n')
assert 'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1' in remote['body'] and 'stockcycle' in remote['body'] and '41125218340' in remote['body'] and 'UNACCEPTED' in remote['body'] and 'pending ROOT' in remote['body']
checks=json.loads((O/'remote-checks.json').read_text());assert checks['actions_permissions']['enabled'] is False
restoration={'branch':git('branch','--show-current'),'head':git('rev-parse','HEAD'),'clean':True,'extension':old['extension'],'other_local_refs_unchanged':True,'feature_head':HEAD,'protected':protection};(O/'restoration.json').write_text(json.dumps(restoration,indent=2)+'\n')
pub={'url':URL,'head':HEAD,'base':BASE,'body_sha256':hashlib.sha256(remote['body'].encode()).hexdigest(),'body_matches_reviewed_draft_except_optional_terminal_newline':True,'state':'open unmerged','actions_disabled':True,'checks_reviews':checks,'no_dispatch_watch_merge':True};(O/'publication.json').write_text(json.dumps(pub,indent=2)+'\n')
ready={'status':'READY_FOR_ROOT_JUSTIFIED_REPEAT','head':HEAD,'base':BASE,'url':URL,'source_subject_sha256':sha(O/'CONTENT.json'),'source_manifest_sha256':sha(O/'source.json'),'qualification_sha256':sha(O/'qualification.json'),'reviews':reviews,'publication_sha256':sha(O/'publication.json'),'restoration_sha256':sha(O/'restoration.json'),'default':'OFF','exact_option':'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1','cohort':['stockcycle'],'old_run':'41125218340 UNACCEPTED on bd only; preserved','new_measurement':'PENDING_ROOT','limits':'No speed/DATA/admission/integration/merge claim; no default/tag/baseline/shared-report changes; old affine limitation remains DEFERRED.','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};(O/'ready.json').write_text(json.dumps(ready,indent=2)+'\n')
files=[]
for p in sorted(O.rglob('*')):
 if p.is_file() and p.relative_to(O).as_posix() not in ('SEAL.json','verify-final.json'):files.append({'path':p.relative_to(O).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
seal={'schema':1,'head':HEAD,'base':BASE,'url':URL,'source_subject_sha256':sha(O/'CONTENT.json'),'scope':'Every file under this disjoint packet except this SEAL and verify-final.json. External original authorities and physical reused test dependencies are independently bound in authentication.json/external-final.json.','files':files};(O/'SEAL.json').write_text(json.dumps(seal,indent=2)+'\n')
for e in files:assert sha(O/e['path'])==e['sha256']
assert {p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file() and p.relative_to(O).as_posix() not in ('SEAL.json','verify-final.json')}=={e['path'] for e in files}
verify={'status':'PASS_READY_SEALED','head':HEAD,'SEAL_sha256':sha(O/'SEAL.json'),'ready_sha256':sha(O/'ready.json'),'source_subject_sha256':sha(O/'CONTENT.json'),'outer_files':len(files),'protected':protection,'whole_source_votes':2,'restored_original_checkout':True};(O/'verify-final.json').write_text(json.dumps(verify,indent=2)+'\n');print(json.dumps(verify))
