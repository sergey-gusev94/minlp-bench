from pathlib import Path
import json,hashlib,shutil,subprocess,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'combined-report-publication-20261031';D=B/'combined-jc01-ot02-root-integration-20261031';N=R/'report/data/jc01-ot02-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
def ref(p):return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':h(p)}
for child in ('combined-jc01-ot02-actual-readback-r4','jc01-first-admission-affected-check'):
 p=B/child;m=json.loads((p/'output-manifest.json').read_text())
 for x in m['files']:assert h(p/x['path'])==x['sha256'] and (p/x['path']).stat().st_size==x['bytes']
 for f in ('review.md','receipt.json','output-manifest.json'):
  q=N/child/f;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p/f,q)
for f in ('final-source-graphs.json','JC01-actual-metadata-receipt.json','jc01-final-metadata.json','scope-boundary-bridge.json','R2-punctuation-bridge.json'):
 shutil.copy2(D/f,N/f)
protect=json.loads((B/'preserved-worktree.json').read_text());staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for name,sha in protect['files'].items():assert h(R/name)==sha and name not in staged,name
assert h(R/'report/main.pdf')=='5567134096e7207e14c0e6c0f518b2b9c0ad180bdea9d0fb53cd4c87734cdb6c'
gate={'schema':2,'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'READY_FOR_PUBLICATION_AFTER_AFFECTED_CONTENT_REVIEW','actual_report_integration_reviewed':True,'review_policy':ref(N/'ROOT-review-policy.json'),'routine_two_whole_report_reviews_required':False,'whole_report_review_performed_for_this_update':False,'publication_pending':True,'scope':'New JC01 source/cancellation/results/repair/R2 and first OFF admission, OT02 first OFF admission, bounded JC04 selector qualification/shared SCIP hold, affected summaries and tooling pins. Unchanged prior material retains its exact earlier reviews.','reused_published_gate':ref(R/'report/data/ot02-jc04-side-count-correction-r2/root-integration.json'),'historical_failed_whole_reviews':'Original b12 FAIL/full_scope=false votes remain failed, preserved in original custody; no whole-report approval inferred. Explicit completed scoped checks retained.','independent_affected_reviews':[ref(N/x/'receipt.json') for x in ('combined-jc01-ot02-actual-readback-r4','jc01-first-admission-affected-check')],'prior_scoped_science_readback':{'custody_root':'combined-jc01-ot02-actual-readback-r2','receipt_sha256':h(B/'combined-jc01-ot02-actual-readback-r2/receipt.json'),'scope':'173 prior affected pages; original findings resolved by subsequent scoped reviews; not a whole-report approval.'},'actual_metadata':ref(N/'JC01-actual-metadata-receipt.json'),'final_graphs':ref(N/'final-source-graphs.json'),'final_scope_bridge':ref(N/'scope-boundary-bridge.json'),'quotation_only_bridge':ref(N/'R2-punctuation-bridge.json'),'OT02_adoption':ref(N/'ROOT-adoption.json'),'OT02_application':ref(N/'ROOT-application.json'),'JC01_judgment':ref(N/'JC01-R2-ROOT-judgment.json'),'JC01_adoption':ref(N/'JC01-R2-adoption.json'),'JC01_application':ref(N/'JC01-R2-application.json'),'custody':ref(R/'report/data/combined-report-review-20261031/custody-receipt.json'),'prior_complete_custody_map':ref(R/'report/data/jc01-ot02-integration-20261031/recovery-map.json'),'PDF':{**ref(R/'report/main.pdf'),'pages':1653,'overfull_undefined_duplicate_missing_glyph_diagnostics':0},'current':{'topics':26,'assessments':47,'on':13,'off':34,'master_topics':30,'master_features':51,'matrix_records':69,'ledger_rows':80,'theory_complete':27,'theory_remaining':18,'conditional_first_ports':[7,0,47,36]},'limitations':['Source-specific OFF recommendations; no merged/integrated configuration or pooled speed claim.','Server activation/runtime closure and regression mechanisms remain unknown where stated.','Known Discopt ordinary cancellation exact4000/false5000 remains adverse and deferred.','New SCIP feature comparisons held pending reviewed shared-core correction and required baseline gates.'],'protected':{'count':476,'sha256':h(B/'preserved-worktree.json'),'all_exact_and_UNSTAGED':True},'merges_defaults_tags_baseline_changes':False,'new_server_dispatch':False}
dump(N/'root-integration.json',gate)
raw=subprocess.check_output(['git','-C',str(R),'status','--porcelain=v1','-z','--untracked-files=all']).decode().split('\0');paths=sorted({x[3:] for x in raw if x and x[3:] not in protect['files']})
assert all(p.startswith('report/') and (R/p).is_file() for p in paths)
inputs=[ref(R/p) for p in paths if p not in {str((N/'root-integration.json').relative_to(R)),str((N/'publication-inputs.json').relative_to(R))}]
dump(N/'publication-inputs.json',{'schema':1,'parent_commit':'b4ca89ba883060ac8eca0db0fc93c4c606ad006e','scope':'Exact nonprotected publication files; gate and this manifest excluded to avoid self-hashes','files':inputs})
gate['publication_inputs']=ref(N/'publication-inputs.json');dump(N/'root-integration.json',gate)
paths=sorted(set(paths)|{str((N/'publication-inputs.json').relative_to(R))});snapshot=[ref(R/p) for p in paths];dump(O/'publication-whitelist.json',{'schema':1,'files':snapshot});(O/'publication-whitelist.nul').write_bytes(b'\0'.join(p.encode() for p in paths)+b'\0')
oldstaged=sorted(staged-{''});assert len(oldstaged)==3350;(O/'old-root-index-paths.nul').write_bytes(b'\0'.join(p.encode() for p in oldstaged)+b'\0')
# Only newly added, unreferenced evidence is pushed ahead of the final manuscript.
existing=set(subprocess.check_output(['git','-C',str(R),'ls-tree','-r','--name-only','-z','HEAD']).decode().split('\0'))
data=[p for p in paths if p.startswith('report/data/') and p not in existing and not p.startswith(str(N.relative_to(R))+'/')]
final=set(paths)-set(data);batches=[];batch=[];size=0
for p in data:
 n=(R/p).stat().st_size
 if batch and size+n>384*1024*1024:batches.append({'paths':batch,'bytes':size});batch=[];size=0
 batch.append(p);size+=n
if batch:batches.append({'paths':batch,'bytes':size})
for i,b in enumerate(batches):(O/f'evidence-batch-{i:02d}.nul').write_bytes(b'\0'.join(p.encode() for p in b['paths'])+b'\0')
(O/'final-content.nul').write_bytes(b'\0'.join(p.encode() for p in sorted(final))+b'\0')
dump(O/'publication-batches.json',{'schema':1,'data_batches':batches,'final_paths':sorted(final),'all_paths':len(paths),'staged_previous':len(oldstaged),'all_file_bytes':sum(x['bytes'] for x in snapshot),'new_individual_files_over_100MiB':[x['path'] for x in snapshot if x['bytes']>100*1024*1024]})
print(json.dumps({'gate_sha256':h(N/'root-integration.json'),'manifest_sha256':h(N/'publication-inputs.json'),'literal_whitelist':len(paths),'data_batches':len(batches),'final_paths':len(final),'bytes':sum(x['bytes'] for x in snapshot)}))
