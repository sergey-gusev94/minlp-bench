import datetime,hashlib,json,re,subprocess,shutil
from pathlib import Path
O=Path(__file__).parent;B=O.parent.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=json.loads((O/'source.json').read_text());suites={}
for kind in ('focused','adversarial','smoke'):
 receipt=json.loads((O/f'final-{kind}-command.json').read_text());assert receipt['returncode']==0
 assert receipt['source_manifest_sha256']==sha(O/'source.json')
 text=(O/f'final-{kind}.log').read_text();summary=[line for line in text.splitlines() if re.search(r'\d+ passed',line)][-1]
 suites[kind]={'command_receipt':f'final-{kind}-command.json','receipt_sha256':sha(O/f'final-{kind}-command.json'),'log_sha256':sha(O/f'final-{kind}.log'),'summary':summary}
assert json.loads((O/'controls-final/summary.json').read_text())['status']=='PASS'
assert json.loads((O/'native-final.json').read_text())['source_manifest_sha256']==sha(O/'source.json')
assert json.loads((O/'dual-final.json').read_text())['inequalities']==432
assert (O/'lint-final.log').read_text().strip()=='All checks passed!'
inputs=O/'inputs';inputs.mkdir(exist_ok=True)
for p in (B/'jc01-fallback-result-repair-release').iterdir():
 if p.is_file():shutil.copy2(p,inputs/p.name)
for commit,name in [('b4ca89ba883060ac8eca0db0fc93c4c606ad006e','PROTOCOL.md')]:
 b=subprocess.check_output(['git','show',commit+':'+name],cwd=R);(inputs/(commit[:8]+'-'+name)).write_bytes(b)
q={'status':'QUALIFIED_LOCAL_PENDING_TWO_NEW_WHOLE_SOURCE_REVIEWS','head':s['head'],'base':s['base'],'switch':'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1','default':'OFF','cohort':['stockcycle'],'source_manifest_sha256':sha(O/'source.json'),'suites':suites,'feature_cases_in_focused':87,'new_cases':13,'final_controls':12,'stockcycle_native_repeats':2,'dual_inequalities':432,'native_build_reused':True,'no_speed_claim':True,'old_run':'41125218340 UNACCEPTED on bd source only','old_negative_control':'Six ordinary fallback retention cases demonstrate the old bug; six other failures depend on absent new private type and are not independent failing-before proof-guard demonstrations.','retained_intermediate_head':'ac13a2d4ef8338eae02a91065524d7c4e2630784','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(O/'qualification.json').write_text(json.dumps(q,indent=2)+'\n')
# Acyclic whole-final review subject. Later reviews/publication/restoration/ready
# and outer seal are explicitly outside this candidate manifest.
excludes={'CONTENT.json','SEAL.json','ready.json','verify-final.json','publication.json','remote-after.json','remote-checks.json','restoration.json','closeout.py','remote-refs-after.txt','post-protected.json'}
files=[]
for p in sorted(O.rglob('*')):
 if not p.is_file() or 'reviews' in p.relative_to(O).parts or p.relative_to(O).as_posix() in excludes:continue
 files.append({'path':p.relative_to(O).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
d={'schema':1,'head':s['head'],'base':s['base'],'scope':'Entire final production/test/report/evidence, preserved intermediate subject and failures. External original-source/history/data authorities are bound by authentication.json/external-final.json. New whole reviews and publication/restoration/ready/seal are separate noncircular closeout.','files':files}
(O/'CONTENT.json').write_text(json.dumps(d,indent=2)+'\n');print(s['head'],sha(O/'CONTENT.json'),len(files),suites)
