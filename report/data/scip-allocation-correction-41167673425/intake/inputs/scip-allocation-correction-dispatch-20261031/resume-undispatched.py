from pathlib import Path
import datetime,hashlib,json,subprocess
D=Path('/home/sgusev/work/minlp-theory-speed-20261030/scip-allocation-correction-dispatch-20261031')
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';CAND='b4a481d944097755c652877421d4d40ba043f3fa';HC='255831890a6a446257916e8f9e2df039976a9456'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
def api(endpoint):return json.loads(subprocess.check_output(['gh','api',endpoint]))
authority=json.loads((D/'ROOT-source-acceptance.json').read_text());payload=json.loads((D/'dispatch-inputs.json').read_text())
assert h(D/'dispatch-inputs.json')==authority['dispatch_input_sha256'] and h(D/'live-readiness.json')==authority['live_readiness_sha256']
assert authority['candidate']==CAND and authority['base']==BASE and payload==authority['dispatch']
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
