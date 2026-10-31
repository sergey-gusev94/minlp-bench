from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,io,csv,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/finite-log-data-review';E='report/data/discopt-finite-log-images/local/decision-evidence'
def git(*a):return subprocess.check_output(['git',*a],cwd=W)
def blob(p):return git('show',':'+p)
def h(b):return hashlib.sha256(b).hexdigest()
parent=git('rev-parse','HEAD').decode().strip();assert parent=='40d91143ced18f38b2715b2a37c024d873f1f8e7'
oldm=json.loads(git('show','HEAD:report/data/campaign-decisions/measured-decisions.json'));m=json.loads(blob('report/data/campaign-decisions/measured-decisions.json'));assert len(m)==36 and m[:35]==oldm;rec=m[-1];assert rec['feature']=='discopt-finite-log-images' and rec['accepted_recommendation']=='off' and rec['numerical_default']=='on' and rec['judgment_override'];assert rec['runs']==['40777038152','40644002760','40771856920'];assert rec['affected']['instances']==0 and rec['affected']['sgm_ratio'] is None and rec['self_comparison_affected']['sgm_ratio'] is None
old=git('show','HEAD:report/decisions.csv');new=blob('report/decisions.csv');assert new.startswith(old) and len(new)>len(old) and new[len(old):].count(b'\n')==1;rows=list(csv.DictReader(io.StringIO(new.decode())));assert len(rows)==43 and rows[-1]['name']=='finite-log-images' and rows[-1]['outcome']=='off';assert sum(x['kind']=='baseline' for x in rows)==5
assert h(blob(rec['root_receipt']))=='4f6f45bec165ad861bb505338c6f72172ed41a965f5fa29356025639b93de2dc';assert h(blob(rec['accepted_packet']))=='12e630f850438ebeba24a99d078371c6c7f3a196e75d796010cd79477b8248d3';root=json.loads(blob(rec['root_receipt']));assert root['full']==rec['full'];assert root['paired_limit_quality']==rec['paired_limit_quality'] and root['adverse_retention']==rec['adverse_retention']
src=json.loads(blob('report/data/campaign-execution/current-source-chapters.json'));methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:
 if p!='report/features/discopt-finite-log-images.tex':assert blob(p)==git('show','HEAD:'+p),p
 else:
  live=blob(p).decode();delta=json.loads(blob('report/data/topic-restructure/finite-log-data-review/method-performance-scope-delta.json'))
  for item in reversed(delta['replacements']):live=live.replace(item['after'],item['before'])
  assert live.encode()==git('show','HEAD:'+p),p
  assert blob(p).split(b'\\subsection{Arithmetic and publication authority}',1)[1]==git('show','HEAD:'+p).split(b'\\subsection{Arithmetic and publication authority}',1)[1]
for p in ['common-contract.tex','algebra.tex','quotient.tex','lp-certificates.tex','symmetry.tex']:
 name='report/baselines/repairs/'+p;assert blob(name)==git('show','HEAD:'+name)
for p in ['report/heuristics.pdf','report/chapters/discopt-control1.tex','report/chapters/discopt-control2.tex','report/data/scip-baseline-transition/promoted-ab5-baseline/feature-publication-complete-20.json']:
 assert blob(p)==git('show','HEAD:'+p),p
sourcepaths=0
for x in src['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if x.get(k) and x.get(k+'_sha256'):assert h(blob(x[k]))==x[k+'_sha256'],(x['feature'],k);sourcepaths+=1
for base in [E,'report/data/topic-restructure/finite-log-data-review','report/data/scip-baseline-transition/promoted-ab5-baseline']:
 d=json.loads(blob(base+'/evidence-index.json'))
 for p,exp in d['sha256'].items():assert h(blob(base+'/'+p))==exp,p
for p,exp in json.loads(blob(E+'/checklist.json'))['output_hash_manifest'].items():assert h(blob(E+'/'+Path(p).name))==exp,p
for name in ['checkpoint-validation.json','workflow-status.json']:
 d=json.loads(blob('report/data/campaign-execution/'+name));assert d['accepted_on']==16 and d['accepted_off']==19 and d['historical_master_performance_records']==36;assert d['corrected_baseline_tag_moved'] and not d['corrected_baseline_frozen'];assert d['pending_fresh_baseline_self_state'].startswith('RUNNING')
run=json.loads(blob('report/data/discopt-finite-log-images/40777038152/run.json'));assert run['workers']==24 and 'cpus' in run and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
assert run['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['cand']['sha']=='fb07c4b8fa65517722616e3d56b06ec6d22518a8';assert run['arms']['cand']['opts']=={'DISCOPT_FINITE_LOG_IMAGES':'1'}
assert h(blob('report/main.pdf'))=='444c62ec6318150cd4cafee235924e25022985cab8ec7c9668fb06477e4e560f';assert blob('PROTOCOL.md')==git('show','HEAD:PROTOCOL.md')
changed=git('diff','--cached','--name-only').decode().splitlines();assert not any('/declaration/' in p or '/scip-corrected-' in p for p in changed)
wc=subprocess.run(['git','diff','--cached','--check'],cwd=W,stdout=subprocess.PIPE,text=True).stdout;allowed=[];unexpected=[]
for line in wc.splitlines():
 mat=re.match(r'([^:]+):(\d+): (.+)',line)
 if not mat:continue
 p,n,reason=mat.groups();b=blob(p);ok=('/authority/' in p) or (p.endswith('instances.csv') and b'\r\n' in b) or (p.endswith('report.md') and '/40777038152/' in p)
 (allowed if ok else unexpected).append([p,int(n),reason])
assert not unexpected,unexpected
out={'result':'PASS','checked_utc':datetime.now(timezone.utc).isoformat(),'parent_commit':parent,'scope':'Exact staged finite-log source/data/status/PDF bindings and historical conservation; no raw classification, source/kernel or mathematical re-audit.','main_recommendations':35,'on':16,'off':19,'master_records':36,'prior35_master_records_exact':True,'ledger_rows':43,'prior42_ledger_bytes_exact':True,'new_event':'Delegated final finite-log OFF; numerical ON override','method_files':{'substantive_unchanged':65,'literal_exact':64,'one_reversible_performance_preface':1},'baseline_five_math_bodies_unchanged':True,'archive_and_control_wrappers_unchanged':True,'current_source_layer_hashes_checked':sourcepaths,'original_source_publication98009_unchanged':True,'immutable_ready_role_addendum':'c11efeac; same20 publications, no live-file edit','pdf_pages':466,'pdf_sha256':h(blob('report/main.pdf')),'new_freeze':False,'coordinator_paths_excluded':True,'changed_paths':len(changed),'immutable_whitespace_notices':{'count':len(allowed),'files':sorted({p for p,_,_ in allowed})}}
(Q/'owner-staged-conservation-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['result','main_recommendations','master_records','ledger_rows','current_source_layer_hashes_checked','pdf_pages','changed_paths']}))
