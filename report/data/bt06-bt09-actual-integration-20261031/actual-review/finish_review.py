from pathlib import Path
import hashlib,json,datetime,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'bt06-bt09-actual-review-20261031';D=B/'bt06-bt09-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def record(p):return {'bytes':p.stat().st_size,'sha256':h(p)}
bindings=[]
p=R/'report/data/bt06-affine-forest-backend';packet=p/'packet';core=h(packet/'content-manifest.json')
for item in json.loads((p/'review-bindings.json').read_text()):
 side=item['reviewer'];rec=packet/f'reviews/{side}/receipt.json';fin=packet/f'reviews/{side}/final-binding.json'
 assert h(rec)==item['receipt_sha256'] and h(fin)==item['final_binding_sha256']
 rr=json.loads(rec.read_text());ff=json.loads(fin.read_text());assert rr['verdict']=='PASS' and ff['verdict']=='PASS' and rr['content_manifest_sha256']==ff['original_content_manifest_sha256'] and ff['final_content_manifest_sha256']==core
 bindings.append({'family':'BT06','reviewer':side,'receipt':record(rec),'final_binding':record(fin),'original_core':rr['content_manifest_sha256'],'final_core':core,'scope':item['scope'],'reuse_only':True})
p=R/'report/data/bt09-series-parallel-flow-endpoints/packet';seal=json.loads((p/'seal.json').read_text());core=h(p/'core-manifest.json');assert core==seal['core_manifest_sha256']
for item in seal['reviews']:
 q=p/item['path'];assert h(q)==item['sha256'] and item['core_manifest_sha256']==core
 bindings.append({'family':'BT09','reviewer':item['reviewer'],'review':record(q),'core':core,'scope':seal['scope'],'reuse_only':True})
(O/'review-reuse-bindings.json').write_text(json.dumps(bindings,indent=2)+'\n')
ids=json.loads((O/'input-identities.json').read_text())
for n,v in ids.items():assert record(Path(n))==v,n
assert h(D/'build-r1/main.pdf')=='26b1da6c643f7b9a0ff648d042d33b646105ba79be678fedfb070f0ff3e6da41'
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged,n
(O/'final-input-check.json').write_text(json.dumps({'status':'PASS','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'identities_rechecked':len(ids),'protected_exact_UNSTAGED':len(pro),'bound_source_PDF_and_inputs_unchanged':True,'new_reused_scope_records':len(bindings),'review_reuse_bindings':record(O/'review-reuse-bindings.json')},indent=2)+'\n')
r=json.loads((O/'receipt.json').read_text());r['final_input_check']=record(O/'final-input-check.json');r['review_reuse_bindings']=record(O/'review-reuse-bindings.json');(O/'receipt.json').write_text(json.dumps(r,indent=2)+'\n')
files={str(p.relative_to(O)):record(p) for p in sorted(O.rglob('*')) if p.is_file() and p.name!='output-manifest.json'}
manifest={'schema':1,'scope':'Complete private affected-report review output, all own checks/failures, selected-page text/rasters/contact sheets and final decision.','acyclic_binding':'Receipt binds selected outputs; this manifest binds receipt and every ordinary local file, excluding only itself.','files':files}
(O/'output-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'verdict':'PASS','scope_complete':True,'checks':r['checks_passed'],'selected_actual_pages':37,'output_files':len(files),'manifest_sha256':h(O/'output-manifest.json'),'receipt_sha256':h(O/'receipt.json')}))
