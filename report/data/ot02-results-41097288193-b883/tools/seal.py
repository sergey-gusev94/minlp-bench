"""Own private document handoff control. No source programs or shared writes."""
from pathlib import Path
import json,hashlib,datetime
O=Path(__file__).resolve().parents[1]
def M(p):b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(name,x):(O/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
# First invocation --manifest makes only the exact reviewable install manifest.
# After read-only application and storage checks, --seal binds every payload.
if __import__('sys').argv[1:]==['--manifest']:
 N='report/data/ot02-results-41097288193-b883';leaf='application/report/chapters/evidence/ot02-results-41097288193-b883.tex';exclusions=['application-manifest.json','seal.json','ready.json','support/application-check.json','support/verification-final.json']
 new=[]
 for p in sorted(O.rglob('*')):
  if not p.is_file():continue
  rel=str(p.relative_to(O))
  if rel in exclusions:continue
  if rel.startswith('application/'):
   if rel==leaf:new.append({'source':rel,'destination':rel.removeprefix('application/'),**M(p)})
   continue
  new.append({'source':rel,'destination':N+'/'+rel,**M(p)})
 a={'status':'PRIVATE_UNAPPLIED','ROOT_checkout':'/home/sgusev/worktrees/minlp-campaign-report','namespace':N,'new_files':new,'owner':{'path':'report/chapters/nuclear-root-bounds.tex','preimage_copy':'support/owner-preimage.tex','preimage':M(O/'support/owner-preimage.tex'),'append_copy':'application/owner-EOF-append.tex','append':M(O/'application/owner-EOF-append.tex'),'postimage_copy':'application/owner-postimage.tex','postimage':M(O/'application/owner-postimage.tex'),'operation':'exact guarded EOF append; preserve prefix'},'actual_report_integration_reviewed':False,'official_DATA_vote':False,'ROOT_performance_judgment':False,'admission':False,'no_overwriting_prior_namespaces':True,'private_control_exclusions':exclusions,'application_support_exclusions':'Application owner append/postimage and staged duplicate README stay private; exact active leaf installed once. Primary README.md maps to new namespace README.md. Private application manifest and final seal/ready stay custody controls, not mutable report status.','publication_gate':'ROOT actual integration/build/readback and TWO NEW whole-actual PASS; separately TWO fresh official DATA and ROOT judgment/admission'}
 assert len({x['destination'] for x in new})==len(new)
 put('application-manifest.json',a);print('Manifest prepared',len(new));raise SystemExit
assert __import__('sys').argv[1:]==['--seal']
assert not (O/'seal.json').exists() and not (O/'ready.json').exists(),'Never silently reseal'
for name in ['support/document-checks.json','support/verification-final.json']:assert json.loads((O/name).read_text())['status']=='PASS'
assert json.loads((O/'support/application-check.json').read_text())['status']=='CHECK_PASS_ONLY'
a=json.loads((O/'application-manifest.json').read_text())
for x in a['new_files']:assert M(O/x['source'])=={k:x[k] for k in ['bytes','sha256']},x['source']
files={str(p.relative_to(O)):M(p) for p in sorted(O.rglob('*')) if p.is_file()}
assert all(m['bytes']<=100000000 for m in files.values())
seal={'schema':1,'status':'SEALED_PRIVATE_PROPOSAL_UNACCEPTED','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files,'file_count':len(files),'payload_bytes':sum(m['bytes'] for m in files.values()),'intake_ready_sha256':'40979fd05fc5997f7b0274d5c090a1a6af3aa9fec348f6bdc23da5a5eb63e92e','intake_seal_sha256':'a2f6f154717e50ec3e96212c9057b7f03c95140e5deef4745288709358c63936','input_payloads':112,'input_controls':2,'pinned_inputs':2933,'inherited_physical_recovery_bindings':19527,'inherited_archive_duplicated':False,'newly_preserved_pinned_paths':1842,'newly_preserved_unique_objects':1677,'protected_unchanged':476,'owner_exact_prefix_preserved':True,'ready_for_ROOT_inspection':True,'actual_report_integration_reviewed':False,'official_DATA_vote':False,'ROOT_performance_judgment':False,'admission':False,'final_recommendation':None,'children':0,'shared_writes':False,'scientific_native_producer_execution':False,'experiment':False,'PR_action_watch_merge':False,'private_preview_only':True,'remaining_gates':'ROOT actual integration/build/readback; TWO NEW whole-actual PASS before publication; TWO fresh official DATA reviews and separate ROOT judgment/admission'}
put('seal.json',seal)
ready={k:seal[k] for k in ['status','ready_for_ROOT_inspection','actual_report_integration_reviewed','official_DATA_vote','ROOT_performance_judgment','admission','final_recommendation','children','shared_writes','remaining_gates']}
ready.update({'schema':1,'run':41097288193,'seal':'seal.json','seal_binding':M(O/'seal.json'),'application_manifest':{'path':'application-manifest.json',**M(O/'application-manifest.json')},'report_ready_leaf':{'path':'application/report/chapters/evidence/ot02-results-41097288193-b883.tex',**M(O/'application/report/chapters/evidence/ot02-results-41097288193-b883.tex')},'private_PDF':{'path':'preview/OT02-results.pdf',**M(O/'preview/OT02-results.pdf')},'owner':a['owner'],'payload_files':len(files)})
put('ready.json',ready);print(json.dumps({'status':seal['status'],'payload_files':len(files),'seal_sha256':M(O/'seal.json')['sha256'],'ready_sha256':M(O/'ready.json')['sha256'],'ready_for_ROOT_inspection':True},indent=2))
