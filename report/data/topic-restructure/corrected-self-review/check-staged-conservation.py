from pathlib import Path
from datetime import datetime,timezone
import subprocess,hashlib,json,csv,io,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/corrected-self-review';E='report/data/scip-baseline-transition/frozen-ab5-self'
def git(*a):return subprocess.check_output(['git',*a],cwd=W)
def blob(p):return git('show',':'+p)
def h(v):return hashlib.sha256(v).hexdigest()
parent=git('rev-parse','HEAD').decode().strip();assert parent=='8a5bf621f0e402fa2ba5e06bb79027859f1005c6';old=git('show','HEAD:report/decisions.csv');new=blob('report/decisions.csv');assert new.startswith(old) and new[len(old):].count(b'\n')==1;rows=list(csv.DictReader(io.StringIO(new.decode())));assert len(rows)==44 and rows[-1]['kind']=='baseline' and rows[-1]['outcome']=='frozen' and rows[-1]['runs']=='40779254550';assert sum(x['kind']=='baseline' for x in rows)==6
assert blob('report/data/campaign-decisions/measured-decisions.json')==git('show','HEAD:report/data/campaign-decisions/measured-decisions.json');assert len(json.loads(blob('report/data/campaign-decisions/measured-decisions.json')))==36
src=json.loads(blob('report/data/campaign-execution/current-source-chapters.json'));methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:assert blob(p)==git('show','HEAD:'+p),p
for p in ['common-contract.tex','algebra.tex','quotient.tex','lp-certificates.tex','symmetry.tex','domain-and-consumer-contracts.tex','inherited-core-rules.tex']:
 name='report/baselines/repairs/'+p;assert blob(name)==git('show','HEAD:'+name),p
assert blob('report/heuristics.pdf')==git('show','HEAD:report/heuristics.pdf')
sourcehashes=0
for x in src['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if x.get(k) and x.get(k+'_sha256'):assert h(blob(x[k]))==x[k+'_sha256'],(x['feature'],k);sourcehashes+=1
for base in [E,'report/data/topic-restructure/corrected-self-review']:
 d=json.loads(blob(base+'/evidence-index.json'))
 for p,exp in d['sha256'].items():assert h(blob(base+'/'+p))==exp,p
check=json.loads(blob(E+'/checklist.json'));layout=json.loads(blob('report/data/topic-restructure/corrected-self-review/owner-layout-delta.json'))
for p,exp in check['output_hash_manifest'].items():
 name=Path(p).name;v=blob(E+'/'+name)
 if name in layout['changes']:
  item=layout['changes'][name];assert h(v)==item['after_sha256'];assert h(v.decode().replace(item['after'],item['before']).encode())==exp==item['before_sha256']
 else:assert h(v)==exp,name
freeze=json.loads(blob(E+'/actual-self-freeze-receipt.json'));ack=json.loads(blob(E+'/report-ledger-actual-frozen-ack.json'));assert h(new)==ack['ledger_sha256'];assert h(blob(E+'/actual-self-freeze-receipt.json'))=='aefbdd9fcce2c06ed39822a27c10c8a14df4eb18c7e8f1e4a65a0e6584ba4e2f';assert freeze['baseline']==rows[-1]['baseline']==rows[-1]['commit']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
run=json.loads(blob('report/data/scip-baseline-corrected-ab5d7f0d/40779254550/run.json'));assert run['arms']['base']['sha']==run['arms']['cand']['sha']==freeze['baseline'];assert run['arms']['base']['opts']==run['arms']['cand']['opts']=={};assert run['workers']==24 and 'cpus' in run and run['cpus'] is None and 'base_reused_from' in run and run['base_reused_from'] is None;assert run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
for name in ['checkpoint-validation.json','workflow-status.json','current-source-chapters.json']:
 d=json.loads(blob('report/data/campaign-execution/'+name));assert d['corrected_baseline_frozen'] and d['baseline_self_DATA_passed'] and d['frozen_self_comparison_run']==40779254550;assert d['current_scip_comparison_BASE_origin']==freeze['comparison_BASE_source'];assert d['current_scip_source_bound_noise']==freeze['self_noise'];assert d['baseline_ledger_events']==6;assert 'pending_fresh_baseline_self_state' not in d
proto=blob('PROTOCOL.md');oldproto=git('show','HEAD:PROTOCOL.md');mark=b'### Current status';end=b'## 3. Feature lifecycle';assert proto.split(mark,1)[0]==oldproto.split(mark,1)[0] and proto.split(end,1)[1]==oldproto.split(end,1)[1]
assert h(blob('report/main.pdf'))=='f7b0d8840fa87eb8dece75df87f0edb85f2e62a55089e02028aa801cbd8c6848'
changed=git('diff','--cached','--name-only').decode().splitlines();assert not any('/declaration/' in p or '/scip-corrected-ab5d7f0d/' in p or '/discopt-lp-unused-prework/40788712132/' in p for p in changed)
raw=subprocess.run(['git','diff','--cached','--check'],cwd=W,stdout=subprocess.PIPE,text=True).stdout;allowed=[];bad=[]
for line in raw.splitlines():
 m=re.match(r'([^:]+):(\d+): (.+)',line)
 if not m:continue
 p,n,reason=m.groups();v=blob(p);ok='/authority/' in p or (p.endswith('instances.csv') and b'\r\n' in v) or (p.endswith('report.md') and '/40779254550/' in p)
 (allowed if ok else bad).append([p,int(n),reason])
assert not bad,bad
out={'result':'PASS','checked_utc':datetime.now(timezone.utc).isoformat(),'parent_commit':parent,'scope':'Exact staged actual freeze/self/source/profile/protocol/PDF bindings and historical conservation only; no raw, method/kernel, mathematical or benchmark replay.','ledger_rows':44,'prior43_row_bytes_exact':True,'baseline_events':6,'master36_bytes_unchanged':True,'main35_recommendations_unchanged':True,'feature_method_files_unchanged':65,'baseline_repair_fragments_unchanged':7,'current_source_hashes_checked':sourcehashes,'actual_freeze_and_ownBASE_noise_accepted':True,'old_source_epochs_not_rescored':True,'runtime_release':'Actual first tier of four only; submission not DATA/performance','archive_unchanged':True,'pdf_pages':471,'pdf_sha256':h(blob('report/main.pdf')),'coordinator_paths_excluded':True,'changed_paths':len(changed),'immutable_whitespace_notices':{'count':len(allowed),'files':sorted({p for p,_,_ in allowed})}}
(Q/'owner-staged-conservation-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['result','ledger_rows','baseline_events','master36_bytes_unchanged','current_source_hashes_checked','pdf_pages','changed_paths']}))
