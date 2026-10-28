from pathlib import Path
import subprocess,hashlib,json,io,re,csv
from datetime import datetime,timezone
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/discopt-control2-review'
def git(*a):return subprocess.check_output(['git',*a],cwd=W)
def blob(p):return git('show',':'+p)
def h(v):return hashlib.sha256(v).hexdigest()
assert git('rev-parse','HEAD').decode().strip()=='d7fce9c025f9c492c83975062f16f9ca9c1db06a'
for p in ['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json','report/heuristics.pdf','report/chapters/discopt-control1.tex','report/features/generated/discopt-baseline-control-1/summary.tex','report/features/generated/discopt-baseline-control-1/quality.tex']:
 assert blob(p)==git('show','HEAD:'+p),p
rows=list(csv.DictReader(io.StringIO(blob('report/decisions.csv').decode())));assert len(rows)==42
src=json.loads(blob('report/data/campaign-execution/current-source-chapters.json'));oldsrc=json.loads(git('show','HEAD:report/data/campaign-execution/current-source-chapters.json'));assert src['features']==oldsrc['features']
methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:assert blob(p)==git('show','HEAD:'+p),p
for p in ['common-contract.tex','algebra.tex','quotient.tex','lp-certificates.tex','symmetry.tex']:
 name='report/baselines/repairs/'+p;assert blob(name)==git('show','HEAD:'+name)
sourcepaths=0
for x in src['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if x.get(k) and x.get(k+'_sha256'):assert h(blob(x[k]))==x[k+'_sha256'];sourcepaths+=1
for base in ['report/data/supplementary-baseline-controls/discopt-2-40771856920','report/data/topic-restructure/discopt-control2-review']:
 d=json.loads(blob(base+'/evidence-index.json'))
 for p,exp in d['sha256'].items():assert h(blob(base+'/'+p))==exp,p
for name in ['checkpoint-validation.json','workflow-status.json','current-source-chapters.json']:
 d=json.loads(blob('report/data/campaign-execution/'+name));assert d['corrected_baseline_tag_moved'] and not d['corrected_baseline_frozen'];assert d['pending_fresh_baseline_self_state'].startswith('RUNNING');assert d['current_baseline_tag_commit']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';assert d['baseline_transition_status'].endswith('discopt-control2-review/current-runtime-status.json')
wf=json.loads(blob('report/data/campaign-execution/workflow-status.json'));active={x['run_id']:x for x in wf['active_submissions']};assert 40777038152 not in active and active[40779254550]['status']=='in_progress';assert 'queued' in active[40788712132]['status'];assert wf['completed_temporal_control_measurements']==[40644002760,40771856920]
assert h(blob('report/main.pdf'))=='6471e9016244beb0a93f5bbeac2a184ec9dd6f56435123ccd7b93df400c97625'
assert h(blob('PROTOCOL.md'))=='4d883481916e160743e55c178ab05461fa73b9f27fac92e72a751ec50e52165d'
changed=git('diff','--cached','--name-only').decode().splitlines();assert not any('/declaration/' in p or '/scip-corrected-' in p or '/discopt-finite-log-images/40777038152/' in p for p in changed)
wc=subprocess.run(['git','diff','--cached','--check'],cwd=W,stdout=subprocess.PIPE,text=True).stdout;warnings=[]
for line in wc.splitlines():
 m=re.match(r'([^:]+):(\d+): (.+)',line)
 if m:warnings.append(m.groups())
allowed=[];unexpected=[]
for p,n,r in warnings:
 b=blob(p);ok=(p.endswith('instances.csv') and b'\r\n' in b) or (p.endswith('report.md') and ('/authority/' in p or '/40771856920/' in p))
 (allowed if ok else unexpected).append([p,int(n),r])
assert not unexpected,unexpected
out={'result':'PASS','checked_utc':datetime.now(timezone.utc).isoformat(),'parent_commit':git('rev-parse','HEAD').decode().strip(),'scope':'Exact staged control data/current status/source/hash bindings and conservation; no solver, raw-classification or mathematical re-audit.','ledger42_bytes_unchanged':True,'master35_bytes_unchanged':True,'main34_recommendations_unchanged':True,'source43_feature_entries_unchanged':True,'feature_method_files_unchanged':65,'baseline_mathematical_bodies_unchanged':5,'current_source_layer_hashes_checked':sourcepaths,'D1_inputs_and_archive_unchanged':True,'self_workflow_status':'in_progress at saved observation; DATA/freeze pending','finite_log_workflow_status':'Operational success/preserved; DATA/judgment pending','pdf_sha256':h(blob('report/main.pdf')),'pdf_pages':462,'changed_paths':len(changed),'coordinator_paths_excluded':True,'immutable_export_whitespace_notices':{'count':len(allowed),'files':sorted({p for p,_,_ in allowed})}}
(Q/'owner-staged-conservation-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['result','current_source_layer_hashes_checked','pdf_pages','changed_paths','pdf_sha256']}))
