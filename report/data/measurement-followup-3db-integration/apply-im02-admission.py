"""ROOT adopts exact IM02 normalization and schema3 physical placement; publication gate remains separate."""
from pathlib import Path
import json,hashlib,subprocess,shutil,re,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'im02-off-admission-proposal-3db';D=B/'report-followup-3dbdf18';O=R/'report/data/measurement-followup-3db-integration'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
def oh(j):return hashlib.sha256(json.dumps(j,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
manifest=json.loads((P/'packet-manifest.json').read_text());app=json.loads((P/'application-manifest.json').read_text())
assert sha(P/'packet-manifest.json')=='52b8f01342aa7e56551cdecda3a9d77e981b3031c23695293418ee92d0e64675'
for e in manifest['files']:assert sha(P/e['path'])==e['sha256'] and (P/e['path']).stat().st_size==e['bytes'],e['path']
for e in app['files']:
 assert sha(P/e['proposal_path'])==e['proposed_sha256']
 p=R/e['destination']
 if e['action']=='add':assert not p.exists(),str(p)
 elif e['destination']!='report/main.tex':assert sha(p)==e['preimage']['sha256'],str(p)
paths=set(json.loads((D/'publication-paths.json').read_text()))
for e in app['files']:
 p=R/e['destination']
 if e['destination']=='report/main.tex':
  s=p.read_text();anchor='\\include{topics/quadratic-path-cuts}\n';insert='\\include{topics/onehot-transport-floor}\n';assert s.count(anchor)==1 and insert not in s;s=s.replace(anchor,anchor+insert);p.write_text(s)
 else:
  p.parent.mkdir(parents=True,exist_ok=True)
  if e['action']=='add':
   with p.open('xb') as f:f.write((P/e['proposal_path']).read_bytes())
  else:p.write_bytes((P/e['proposal_path']).read_bytes())
 paths.add(e['destination'])
# Keep the final published chapter accurate; original provisional proposal is archived below.
p=R/'report/topics/onehot-transport-floor.tex';s=p.read_text();old='''This chapter proposes its first
measured port in the existing IM02 family. Registry admission and this
actual report gate remain pending ROOT integration.''';new='''This publication records its first
measured port in the existing IM02 family through the reviewed interleaving
migration and ROOT's separate actual-report publication gate.''';assert old in s;s=s.replace(old,new);p.write_text(s)
# Adopt precise path-normalizations; never rewrite the original scientific reviews or qualification.
base=R/'report/data/measured-topic-extension/im02-r1'
q=json.loads((base/'qualification.json').read_text());q['normalization_status']='ROOT_ADOPTED_EXACT_PATH_EQUIVALENCE_OF_EXISTING_QUALIFICATION';q['authority_scope']='Existing source/native qualification adopted by ROOT from exact preserved antecedents; no new source execution, review, build or default approval.';dump(base/'qualification.json',q)
for role in ['a','b']:
 p=base/f'data-review-{role}.json';j=json.loads(p.read_text());j['normalization_status']='ROOT_ADOPTED_EXACT_EVIDENCE_PATH_NORMALIZATION';dump(p,j)
mapping_path=R/'report/data/campaign-execution/topic-map.json';mapping=json.loads(mapping_path.read_text());topic=mapping['topics'][-1];feature=topic['features'][0];assert feature['id']=='discopt-onehot-transport-floor'
source_path=R/'report/data/campaign-execution/current-source-chapters.json';source=json.loads(source_path.read_text());src=source['features'][-1]
for key in ['chapter','theory','discussion','implementation','results','provenance']:src[key+'_sha256']=sha(R/src[key])
dump(source_path,source)
matrix_path=R/'report/data/campaign-decisions/measured-decisions.json';matrix=json.loads(matrix_path.read_text());record=matrix[-1];assert record['feature']==feature['id']
# Read exact proposed final CSV event independently of serialized field order.
import csv,io
ledger=list(csv.DictReader(io.StringIO((R/'report/decisions.csv').read_text())));event=ledger[-1];assert event['name']=='onehot-transport-floor'
p=base/'acceptance.json';receipt=json.loads(p.read_text());receipt['status']='ACCEPTED';receipt['normalization_status']='ROOT_ADOPTED_EXACT_NORMALIZATION_FOR_FINAL_ACTUAL_REPORT_REVIEW';receipt['accepted_DATA_not_registry_admission']=False
receipt['root_actual_admission_integration_receipt']={'path':'report/data/measurement-followup-3db-integration/root-integration.json','hash_contract':'Separate final publication gate binds this exact acceptance via publication-inputs.json; no future or circular gate hash is embedded here.'}
receipt['actual_admission_gate_status']='REQUIRED_BEFORE_PUBLICATION';receipt['authority_basis']='ROOT accepts the two original independent DATA votes and OFF judgment, adopts exact source/qualification/evidence normalization, and approves this first admission subject to the separate final whole-actual-report gate before publication.'
receipt['qualification']['sha256']=sha(base/'qualification.json')
for role,ref in zip(['a','b'],receipt['data_reviews']):ref['sha256']=sha(base/f'data-review-{role}.json')
receipt.update(topic_sha256=oh({k:v for k,v in topic.items() if k!='features'}),feature_map_sha256=oh(feature),source_sha256=oh(src),record_sha256=oh({k:v for k,v in record.items() if k not in ('root_receipt','root_receipt_sha256')}),ledger_sha256=oh(event))
assert receipt['source_dependencies']=={}
dump(p,receipt);receipt_hash=sha(p);record['root_receipt_sha256']=receipt_hash;dump(matrix_path,matrix)
tranche_path=R/'report/data/measured-topic-extension/tranche.json';tranche=json.loads(tranche_path.read_text());tranche['admissions'][-1]['acceptance']['sha256']=receipt_hash
# IM02 SCIP is still a pending, independently deferred port of this same family.
assert not any(t['topic_id']=='im02-onehot-transport-monge' for t in tranche['pending']);tranche['pending'].append({'topic_id':'im02-onehot-transport-monge','solvers':{'scip':'deferred'}});dump(tranche_path,tranche)
history_path=R/'report/data/source-history/revisions.json';history=json.loads(history_path.read_text());assert history['schema']==2
history['schema']=3;history['positions']=[{'kind':'first','feature':a['feature'],'matrix_index':61+i,'ledger_index':72+i} for i,a in enumerate(tranche['admissions'][:-1])]
assert len(history['positions'])==3
history['positions'].append({'kind':'successor','acceptance':history['chains'][0]['events'][0]['acceptance'],'matrix_index':64,'ledger_index':75})
history['positions'].append({'kind':'first','feature':feature['id'],'matrix_index':65,'ledger_index':76});dump(history_path,history);paths.add(str(history_path.relative_to(R)))
for name,key,value in [('measured_extension.py','TRANCHE_SHA256',sha(tranche_path)),('source_history.py','HISTORY_SHA256',sha(history_path))]:
 p=R/'report/tools'/name;s=p.read_text();s,n=re.subn(r'^'+key+r" = '[0-9a-f]{64}'$",key+" = '"+value+"'",s,flags=re.M);assert n==1;p.write_text(s);paths.add(str(p.relative_to(R)))
# Preserve the entire original private proposal outside its applied destinations.
copies=[]
for f in P.rglob('*'):
 if not f.is_file() or f.is_relative_to(P/'proposed'):continue
 dst=O/'proposal-support/im02-admission'/f.relative_to(P);dst.parent.mkdir(parents=True,exist_ok=True);assert not dst.exists();shutil.copyfile(f,dst);paths.add(str(dst.relative_to(R)));copies.append({'source':str(f),'destination':str(dst.relative_to(R)),'sha256':sha(dst)})
script=O/'apply-im02-admission.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)))
report={'schema':1,'status':'ROOT_ADOPTED_FIRST_ADMISSION_INPUTS_PENDING_FINAL_ACTUAL_GATE','input_report_commit':'3dbdf186668e3c7b9817c269116f9a3c5b1e0b79','ROOT_DATA_judgment_sha256':'0548557f76381ba8f6878f91f6992398135f810d425958f90fbc7c966cb95bc4','application_manifest_sha256':sha(P/'application-manifest.json'),'acceptance_sha256':receipt_hash,'tranche_sha256':sha(tranche_path),'history_sha256':sha(history_path),'physical_first_position':{'matrix':65,'ledger':76},'ROOT_adjustments':['Contextual main include preserves fvextra and unrelated ROOT work.','Adopt exact source/qualification/DATA path-normalization with original reviews unchanged.','Final chapter states first admission; separate final publication gate required.','Retain independently deferred SCIP port as IM02 pending entry.','Install reviewed schema3 physical ordering while preserving old positions/authorities/prefixes.'],'original_private_application_files':app['files'],'preserved_private_support':copies,'no_merge_default_tag_baseline_or_solver_change':True};dump(O/'im02-application.json',report);paths.add(str((O/'im02-application.json').relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==h for p,h in protected.items());assert not paths&set(protected)
dump(D/'publication-paths.json',sorted(paths));print(json.dumps({'status':report['status'],'acceptance_sha256':receipt_hash,'history_sha256':sha(history_path),'tranche_sha256':sha(tranche_path),'owned_paths':len(paths),'preserved_support':len(copies)}))
