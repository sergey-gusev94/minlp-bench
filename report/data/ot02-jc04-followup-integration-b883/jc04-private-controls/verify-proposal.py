"""Read-only private proposal verifier. No shared writes, extraction or scientific execution."""
from pathlib import Path,PurePosixPath
import hashlib,json,subprocess,sys
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(d):return hashlib.sha256(d).hexdigest()
def j(p):return json.loads(p.read_bytes())
def check(p,x):
 d=p.read_bytes();assert len(d)==x['bytes'] and sha(d)==x['sha256'],str(p);return d
def safe(p):return p and not PurePosixPath(p).is_absolute() and '..' not in PurePosixPath(p).parts
app=j(O/'application-manifest.json');paths=set();append=[]
for x in app['files']:
 p=x['path'];assert safe(p) and p not in paths;paths.add(p);d=check(O/'proposed'/p,x)
 if x['action']=='new_file':assert x['preimage']=='ABSENT' and not (R/p).exists(),p
 else:
  assert x['action']=='append_existing_owner_at_eof';append.append(p)
  assert p=='report/chapters/shared-scalar-graphs.tex';pre=check(O/x['preimage_path'],x['preimage']);check(R/p,x['preimage']);suffix=check(O/x['append_path'],x['append']);assert d==pre+suffix
assert append==['report/chapters/shared-scalar-graphs.tex'];assert paths=={p.relative_to(O/'proposed').as_posix() for p in (O/'proposed').rglob('*') if p.is_file()}
leaf=check(O/'proposed'/app['scientific_leaf']['path'],app['scientific_leaf']);assert sha(leaf)=='d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64' and len(leaf)==26529
assert sha((O/'support/draft-checkpoint.json').read_bytes())=='5cf41add67c5fbc29912438e358937d217922c334133157b299dc80c9a195670'
assert app['actual_report_integration_reviewed'] is False and app['ready_for_code'] is False
assert j(O/'validation/document-receipt.json')['overfull']==0;v=j(O/'validation/visual-readback.json');assert v['all_pages_viewed']==list(range(1,9)) and v['equation_table_individual_pages']==[4,5,6] and not v['actual_report_gate']
for x in v['files']:check(O/x['path'],x)
# Independent subprocess executes only this proposal's newly authored metadata verifier.
d=O/'proposed/report/data/jc04-authentic-post-fixed-b883'
p=subprocess.run([sys.executable,'-B',str(d/'verify-recovery.py'),'--originals'],capture_output=True);assert p.returncode==0,p.stderr.decode();recovery=json.loads(p.stdout)
sealed=(O/'seal.json').exists()
if sealed:
 s=j(O/'seal.json');assert s['ready_for_root_inspection'] is True and s['actual_report_integration_reviewed'] is False and s['ready_for_code'] is False
 files=s['files'];assert len(files)==len({x['path'] for x in files});assert {x['path'] for x in files}=={p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file() and p.relative_to(O).as_posix() not in ['seal.json','SEAL.sha256']}
 for x in files:assert safe(x['path']);check(O/x['path'],x)
 assert (O/'SEAL.sha256').read_text()==sha((O/'seal.json').read_bytes())+'  seal.json\n'
print(json.dumps({'status':'PASS_PRIVATE_PROPOSAL_CUSTODY_APPLICATION_AND_READBACK','sealed':sealed,'application_files':len(paths),'owner_append_only':True,'exact_scientific_leaf':True,'component_pages':8,'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'ready_for_code':False,'recovery':recovery},indent=2,sort_keys=True))
