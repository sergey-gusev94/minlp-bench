from pathlib import Path
import base64,datetime,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'scip-allocation-correction-dispatch-20261031';I=D/'independent';P=B/'upstream-fixes/scip-lp-allocation-atomicity';H=Path('/home/sgusev/repo/minlp-bench');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';CAND='b4a481d944097755c652877421d4d40ba043f3fa';HC='255831890a6a446257916e8f9e2df039976a9456'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
def api(endpoint):return json.loads(subprocess.check_output(['gh','api',endpoint]))
seal=json.loads((I/'seal.json').read_text());assert h(I/'receipt.json')==seal['receipt_sha256'] and h(I/'review.md')==seal['review_sha256'];assert h(I/'output-manifest.json')==seal['manifest_sha256']
rec=json.loads((I/'receipt.json').read_text());assert rec['verdict']=='PASS' and rec['complete_requested_scope'] and rec['comparison_source_evidence_sufficient'] and not rec['findings_requiring_changes']
ready=json.loads((P/'ready.json').read_text());assert ready['ready'] and ready['candidate']==CAND and ready['base']==BASE
assert h(P/'ready.json')==rec['inputs']['ready.json']['sha256']
for name in ['subject-manifest.json','source-identity.json','qualification.json','impact.json']:
 assert h(P/name)==rec['inputs'][name]['sha256']
for review in ready['reviews']:
 assert review['verdict']=='UNCONDITIONAL_SOURCE_PASS' and review['head']==CAND and review['subject_manifest_sha256']==ready['subject_manifest_sha256'];assert h(P/review['receipt'])==review['receipt_sha256'] and h(P/review['review'])==review['review_sha256']
pr=json.loads(subprocess.check_output(['gh','pr','view','34','--repo','sergey-gusev94/scip-dev','--json','url,state,mergedAt,headRefName,headRefOid,baseRefName,baseRefOid,statusCheckRollup,reviews']))
assert pr['state']=='OPEN' and pr['mergedAt'] is None and pr['headRefOid']==CAND and pr['baseRefOid']==BASE and pr['baseRefName']=='baseline/corrected-20261028'
tag=api('repos/sergey-gusev94/scip-dev/git/ref/tags/baseline');assert tag['object']['type']=='tag' and tag['object']['sha']=='b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb'
annotated=api('repos/sergey-gusev94/scip-dev/git/tags/'+tag['object']['sha']);assert annotated['object']['sha']==BASE
holding=api('repos/sergey-gusev94/scip-dev/git/ref/heads/baseline/corrected-20261028');assert holding['object']['sha']==BASE
main=api('repos/sergey-gusev94/minlp-bench/git/ref/heads/main');assert main['object']['sha']==HC
assert subprocess.check_output(['git','-C',str(H),'rev-parse','HEAD']).decode().strip()==HC
workflow=api('repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml');assert workflow['state']=='active'
source_bindings={}
for n in ['.github/workflows/bench.yml','bench.py','sets/full.txt','solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh']:
 obj=api('repos/sergey-gusev94/minlp-bench/contents/'+n+'?ref='+HC);data=base64.b64decode(obj['content']);assert data==(H/n).read_bytes();source_bindings[n]={'git_blob':obj['sha'],'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
names=[x.strip() for x in (H/'sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')];assert len(names)==1609 and len(set(names))==1609
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged
payload={'ref':'main','inputs':{'solver':'scip','candidate':CAND,'base':BASE,'set':'full','time_limit':'60','workers':'24','cpus':'','base_opts':'','cand_opts':'','fresh_base':False}}
dump(D/'dispatch-inputs.json',payload)
live={'PR':pr,'baseline_tag':tag,'annotated_baseline':annotated,'holding':holding,'harness_main':main,'workflow':workflow,'source_bindings':source_bindings,'protected_exact_UNSTAGED':476};dump(D/'live-readiness.json',live)
authority={'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'EXACT_SCIP_CORRECTION_SOURCE_ACCEPTED_FOR_COMPARISON','candidate':CAND,'base':BASE,'scope':'Reviewed regular/buffer realloc and selected active LP/caller/event correction, qualified current default build. No global allocation safety or source exemption.','native_primary_sha256':ready['production_binary_sha256'],'two_unconditional_SOURCE_reviews':ready['reviews'],'Root_independent_intake_receipt_sha256':h(I/'receipt.json'),'live_readiness_sha256':h(D/'live-readiness.json'),'protocol':'Published report PROTOCOL.md section2 step3; user authorized queuing qualified experiments in advance.','dispatch':payload,'dispatch_input_sha256':h(D/'dispatch-inputs.json'),'memory_mb':16000,'cpus_semantics':'blank requests automatic placement; actualrun must confirmnull','fresh_base_semantics':'false, no forced BASE refresh; actual cache reuse/provenance is unclaimed until artifacts verify it','accepted_first_feature_measurement_or_speed_vote':False,'new_baseline_transition_self_freeze_or_feature_release':False,'both_feature_holds_remain':True,'default_tag_baseline_merge_actions':False}
dump(D/'ROOT-source-acceptance.json',authority)
assert not (D/'dispatch-attempt.json').exists(),'An earlier dispatch attempt exists; do not duplicate.'
before=api('repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/runs?event=workflow_dispatch&per_page=10');dump(D/'runs-before.json',before)
dump(D/'dispatch-attempt.json',{'status':'SUBMITTING_ONCE','started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'inputs_sha256':h(D/'dispatch-inputs.json')})
proc=subprocess.run(['gh','api','--method','POST','repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/dispatches','--input',str(D/'dispatch-inputs.json')],capture_output=True,text=True)
(D/'dispatch.stdout').write_text(proc.stdout);(D/'dispatch.stderr').write_text(proc.stderr)
assert proc.returncode==0,proc.stderr
dump(D/'dispatch-accepted.json',{'status':'DISPATCH_REQUEST_ACCEPTED','exit_code':proc.returncode,'accepted_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'inputs_sha256':h(D/'dispatch-inputs.json'),'source_acceptance_sha256':h(D/'ROOT-source-acceptance.json'),'no_wait_or_poll_loop':True})
after=api('repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/runs?event=workflow_dispatch&per_page=10');dump(D/'runs-after.json',after)
oldids={x['id'] for x in before['workflow_runs']};new=[x for x in after['workflow_runs'] if x['id'] not in oldids and x['head_sha']==HC and x['event']=='workflow_dispatch' and x['head_branch']=='main']
receipt={'status':'DISPATCH_ACCEPTED','candidate':CAND,'base':BASE,'inputs':payload,'candidate_new_runs':[{'id':x['id'],'url':x['html_url'],'status':x['status'],'head_sha':x['head_sha'],'created_at':x['created_at']} for x in new],'run_identity':'Unique newly created same-workflow/main/harness commit bounded by submit and one immediate post-read' if len(new)==1 else 'Pending unique correlation; request accepted, do not redispatch.','source_acceptance_sha256':h(D/'ROOT-source-acceptance.json'),'default_tag_baseline_merge_or_feature_release':False,'DATA_speed_judgment':'PENDING'}
if len(new)==1:receipt['run']=new[0]['id'];receipt['url']=new[0]['html_url']
dump(D/'dispatch-receipt.json',receipt);print(json.dumps(receipt))
