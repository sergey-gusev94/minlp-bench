from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'correction-dc10-integration-20261031';N=R/'report/data/correction-dc10-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def guard():
    staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
    for n,v in json.loads((B/'preserved-worktree.json').read_text())['files'].items():assert h(R/n)==v and n not in staged,n
guard()
app=json.loads((D/'composed-application.json').read_text());assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==app['required_report_HEAD']
assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only'])
intakes=[]
for name,expected in [('correction-progress-root-preflight-20261031','9385cf83c43f3c6307004389b80f4b66f41a113deca6874c388ef99be4b5c895'),('dc10-proposal-root-preflight-20261031','9848ce9e6c90a5e460c89ef9be1a37de82f7eda7d092d1348e008761031814a8')]:
    p=B/name/'independent';seal=json.loads((p/'SEAL.json').read_text());assert h(p/'output-manifest.json')==expected==seal['manifest_sha256'];assert h(p/'receipt.json')==seal['receipt_sha256'];rec=json.loads((p/'receipt.json').read_text());assert rec['complete_requested_scope'];intakes.append({'path':str(p),'receipt_sha256':h(p/'receipt.json'),'verdict':rec['verdict']})
    if name.startswith('correction-progress'):
        assert [x['id'] for x in rec['findings_requiring_changes']]==['P1']
        policy=json.loads((D/'postimages/report/data/correction-dc10-actual-integration-20261031/local-heavy-captures.json').read_text());assert policy['status']=='NARROW_PUBLICATION_SCOPE_RECONCILIATION' and len(policy['retained_locally_not_in_Git'])==16
    else:assert not rec['findings_requiring_changes']
oldinputs={}
for line in (R/'report/main.fls').read_text().splitlines():
    if line.startswith('INPUT '):
        p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p
        p=p.resolve()
        if p.is_relative_to(R) and p.is_file() and p.suffix=='.tex':oldinputs[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
entry={'HEAD':app['required_report_HEAD'],'index_empty':True,'protected_exact_UNSTAGED':476,'old_PDF_sha256':h(R/'report/main.pdf'),'old_project_TeX_inputs':oldinputs,'intakes':intakes,'P1_resolution':'Explicit local-only heavy retention; human/source-review/report evidence published. Original322-op proposal remains immutable and not fully applied.'}
dump(D/'entry.json',entry)
for x in app['operations']:
    target=R/x['target'];source=D/x['source'];assert h(source)==x['sha256'] and source.stat().st_size==x['bytes']
    if x['before_sha256'] is None:assert not target.exists(),x['target']
    else:assert h(target)==x['before_sha256'],x['target']
    assert x['target'] not in json.loads((B/'preserved-worktree.json').read_text())['files']
for x in app['operations']:
    target=R/x['target'];source=D/x['source'];target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target);assert h(target)==x['sha256']
guard()
dump(N/'ROOT-application.json',{'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'COMPOSED_APPLICATION_COMPLETE_ACTUAL_REVIEW_PENDING','antecedent':app['required_report_HEAD'],'composed_application_sha256':h(D/'composed-application.json'),'entry_sha256':h(D/'entry.json'),'exact_operations':len(app['operations']),'new_current_theory_families':30,'remaining':15,'P1_resolved_by':'local-heavy-captures.json','actual_report_integration_reviewed':False,'ready_for_code':False,'both_feature_holds_remain':True,'new_DATA_SPEED_baseline_default_tag_merge_or_dispatch_vote':False,'protected_exact_UNSTAGED':476})
print(json.dumps({'applied':len(app['operations']),'protected_exact_UNSTAGED':476,'application_sha256':h(N/'ROOT-application.json'),'old_TeX_inputs':len(oldinputs)}))
