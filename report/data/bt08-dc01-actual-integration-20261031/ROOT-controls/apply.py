from pathlib import Path
import json,hashlib,subprocess,shutil,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt08-dc01-integration-20261031';N=R/'report/data/bt08-dc01-actual-integration-20261031';F=B/'bt08-dc01-root-preflight-20261031/independent'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='b458640466936c2764738b2d2366c9ae372c155a'
assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only'])
assert not (D/'entry.json').exists()
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for f,x in prot.items():assert h(R/f)==x,f
# ROOT reads/accepts preflight prose separately. Its receipt is evidence, not a new proof/SOURCE/DATA vote.
rec=json.loads((F/'receipt.json').read_text());assert str(rec.get('verdict',rec.get('status',''))).startswith('PASS'),rec
app=json.loads((D/'composed-application.json').read_text());oldbinding=R/'report/data/im09-ot03-actual-integration-20261031/ROOT-controls/actual-input-binding.json';old=json.loads(oldbinding.read_text())
for op in app['operations']:
 src=D/op['source'];dst=R/op['target'];assert h(src)==op['sha256'] and src.stat().st_size==op['bytes']
 assert not dst.exists() if op['before_sha256'] is None else h(dst)==op['before_sha256'],op['target']
assert not set(prot).intersection(x['target'] for x in app['operations'])
dump(D/'entry.json',{'head':app['required_report_HEAD'],'time_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'old_source_inputs':old['source_inputs'],'old_PDF_sha256':h(R/'report/main.pdf'),'parent_gate_sha256':h(R/'report/data/im09-ot03-actual-integration-20261031/root-integration.json'),'preflight_receipt_sha256':h(F/'receipt.json'),'protected_476_exact_UNSTAGED':True})
for op in app['operations']:
 dst=R/op['target'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(D/op['source'],dst)
for op in app['operations']:assert h(R/op['target'])==op['sha256']
dump(N/'ROOT-application.json',{'status':'APPLIED_GUARDED_BT08_DC01','operations':len(app['operations']),'composed_application_sha256':h(D/'composed-application.json'),'actual_report_integration_reviewed':False,'ready_for_code':False,'both_feature_holds':True,'new_SOURCE_DATA_speed_baseline_vote':False})
print('APPLIED',len(app['operations']))
