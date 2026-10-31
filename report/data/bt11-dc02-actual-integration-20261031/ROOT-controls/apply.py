from pathlib import Path
import hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt11-dc02-integration-20261031';A=B/'bt11-dc02-root-preflight-20261031/independent';N=R/'report/data/bt11-dc02-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
app=json.loads((D/'composed-application.json').read_text());assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==app['required_report_HEAD'];assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only'])
seal=json.loads((A/'SEAL.json').read_text());assert h(A/'output-manifest.json')==seal['manifest_sha256']=='f866640f65d4a5146c568504a4b805f1c7f9836db9eebe8bcf1f18ce4a1a89ed';assert h(A/'receipt.json')==seal['receipt_sha256'];rec=json.loads((A/'receipt.json').read_text());assert rec['verdict']=='PASS' and rec['complete_requested_scope'] and not rec['findings_requiring_changes']
pro=json.loads((B/'preserved-worktree.json').read_text())['files']
for n,v in pro.items():assert h(R/n)==v,n
old={}
for line in (R/'report/main.fls').read_text().splitlines():
    if line.startswith('INPUT '):
        p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
        if p.is_relative_to(R) and p.is_file() and p.suffix in ['.tex','.md','.csv','.json','.sty','.cls']:old[str(p.relative_to(R))]={'sha256':h(p),'bytes':p.stat().st_size}
dump(D/'entry.json',{'HEAD':app['required_report_HEAD'],'old_source_inputs':old,'old_PDF_sha256':h(R/'report/main.pdf'),'bounded_preflight_receipt_sha256':h(A/'receipt.json'),'protected_exact_UNSTAGED':476})
for x in app['operations']:
    t=R/x['target'];s=D/x['source'];assert x['target'] not in pro
    assert h(s)==x['sha256'] and s.stat().st_size==x['bytes']
    if x['before_sha256'] is None:assert not t.exists(),x['target']
    else:assert h(t)==x['before_sha256'],x['target']
for x in app['operations']:
    t=R/x['target'];t.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(D/x['source'],t);assert h(t)==x['sha256']
for n,v in pro.items():assert h(R/n)==v,n
dump(N/'ROOT-application.json',{'ROOT':'/root','status':'EXACT_APPLICATION_COMPLETE_AFFECTED_REVIEW_PENDING','antecedent':app['required_report_HEAD'],'composed_application_sha256':h(D/'composed-application.json'),'entry_sha256':h(D/'entry.json'),'operations':len(app['operations']),'actual_report_integration_reviewed':False,'both_native_ports_each_family':'DEFERRED','ready_for_code':False,'no_new_SOURCE_DATA_measurement_baseline_default_tag_merge_or_dispatch':True,'protected_exact_UNSTAGED':476})
print(json.dumps({'applied':len(app['operations']),'old_source_inputs':len(old),'protected_exact_UNSTAGED':476}))
