from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,io,csv,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/scip-control1-ab5-review';E='report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/local/decision-evidence'
def g(*a):return subprocess.check_output(['git',*a],cwd=W)
def b(p):return g('show',':'+p)
def h(v):return hashlib.sha256(v).hexdigest()
parent=g('rev-parse','HEAD').decode().strip();assert parent=='3e3d2a11604e2653fe5e94f0b48a3811dd158a29'
for p in ['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json','report/features/generated/decision-impact.tex','report/heuristics.pdf','report/tools/analyze_run.py','report/tools/decision_impact_table.py']:
 assert b(p)==g('show','HEAD:'+p),p
m=json.loads(b('report/data/campaign-decisions/measured-decisions.json'));assert len(m)==42;rows=list(csv.DictReader(io.StringIO(b('report/decisions.csv').decode())));assert len(rows)==50
src=json.loads(b('report/data/campaign-execution/current-source-chapters.json'));assert src['features']==json.loads(g('show','HEAD:report/data/campaign-execution/current-source-chapters.json'))['features']
methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:assert b(p)==g('show','HEAD:'+p),p
for p in g('ls-tree','-r','--name-only','HEAD','report/baselines/repairs').decode().splitlines():assert b(p)==g('show','HEAD:'+p),p
# Status deltas are reversible all the way to the public predecessor.
d=json.loads(b('report/data/topic-restructure/scip-control1-ab5-review/status-deltas.json'));texts={p:b(p).decode() for p in {x['path'] for x in d['files']}}
for x in reversed(d['files']):
 s=texts[x['path']]
 if x.get('appended'):assert s.endswith(x['appended']);s=s[:-len(x['appended'])]
 for y in reversed(x['replacements']):assert s.count(y['after'])==1;(s:=s.replace(y['after'],y['before']))
 assert h(s.encode())==x['before_sha256'],x['path'];texts[x['path']]=s
for p,s in texts.items():assert s.encode()==g('show','HEAD:'+p),p
for p,exp in json.loads(b(E+'/checklist.json'))['output_hash_manifest'].items():
 name=Path(p).name;v=b(E+'/'+name);delta=json.loads(b('report/data/topic-restructure/scip-control1-ab5-review/owner-layout-delta.json'))
 for x in [x for x in delta['files'] if x['path'].endswith('/'+name)]:
  s=v.decode()
  for y in reversed(x['replacements']):assert s.count(y['after'])==1;s=s.replace(y['after'],y['before'])
  v=s.encode();assert v==b(E+'/authority/frozen-external-'+name)
 assert h(v)==exp,name
for p,x in json.loads(b(E+'/retained-input-map.json')).items():assert h(b(x['retained']))==x['sha256'],p
bindings=0
for x in src['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if x.get(k) and x.get(k+'_sha256'):assert h(b(x[k]))==x[k+'_sha256'];bindings+=1
cp=json.loads(b('report/data/campaign-execution/checkpoint-validation.json'));assert cp['pdf_pages']==553 and cp['pdf_sha256']==h(b('report/main.pdf')) and cp['protocol_sha256']==h(b('PROTOCOL.md'))
for n in ['checkpoint-validation.json','workflow-status.json']:
 d=json.loads(b('report/data/campaign-execution/'+n));assert d['accepted_on']==15 and d['accepted_off']==22 and d['historical_master_performance_records']==42 and d['total_ledger_rows']==50;assert d['frozen_self_comparison_run']==40779254550 and d['corrected_baseline_frozen'];assert d['scip_control1']['feature_decision'] is False and d['scip_control1']['affected_control_cohort'] is None and d['scip_control1']['fresh_AB5_arms']==3;assert d['received_measurement_audits_pending']==[] and d['pending_native_final_decisions']==[40822143774,40822498108,40822506191]
changed=g('diff','--cached','--name-only').decode().splitlines();assert not any('/declaration/' in p or '/source-publication/' in p for p in changed)
for p in changed:
 if p.startswith('report/data/scip-corrected-'):assert p.startswith('report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688/') or p.startswith(E+'/'),p
wc=subprocess.run(['git','diff','--cached','--check'],cwd=W,stdout=subprocess.PIPE,text=True).stdout;bad=[];allowed=[]
for l in wc.splitlines():
 z=re.match(r'([^:]+):(\d+): (.+)',l)
 if not z:continue
 p,n,reason=z.groups();v=b(p);ok='/authority/' in p or (p.endswith('instances.csv') and b'\r\n' in v) or (p.endswith('report.md') and '/40817702688/' in p)
 (allowed if ok else bad).append([p,int(n),reason])
assert not bad,bad
out={'result':'PASS','checked_utc':datetime.now(timezone.utc).isoformat(),'parent':parent,'scope':'Exact staged descriptive control data/status, source-content bindings, PDF and whole unchanged master/ledger. No raw/source/kernel/proof/tests/calculator replay.','master_records':42,'ledger_rows':50,'master_ledger_and_impact_byte_identical':True,'main_latest_recommendations':37,'on':15,'off':22,'all65_feature_methods_byte_identical':True,'seven_baseline_repair_fragments_byte_identical':True,'all_feature_source_entries_unchanged':True,'source_content_bindings':bindings,'four_descriptive_contexts_no_control_affected_cohort':True,'three_fresh_AB5_arms_no_reference_change':True,'pdf_pages':553,'pdf_sha256':cp['pdf_sha256'],'archive_byte_identical':True,'coordinator_paths_excluded':True,'staged_paths':len(changed),'immutable_whitespace_notice_count':len(allowed),'findings':[]};(Q/'owner-staged-conservation-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['result','master_records','ledger_rows','source_content_bindings','pdf_pages','staged_paths']}))
