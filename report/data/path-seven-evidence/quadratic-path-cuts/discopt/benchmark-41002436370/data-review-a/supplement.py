"""Check calculator and every adverse row after independent recomputation."""
from pathlib import Path
import collections,csv,hashlib,importlib.util,json,math,statistics,subprocess
O=Path(__file__).resolve().parent;J=lambda p:json.loads(p.read_text());P=Path('/home/sgusev/worktrees/minlp-campaign-report')
M=J(O/'metrics.json');R={r['instance']:r for r in J(O/'all-rows.json')};Q=J(O/'paired-limit-rows.json')
def save(n,x):(O/n).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def same(x,y):
 if isinstance(x,float): return math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
 if isinstance(x,dict):return x.keys()==y.keys() and all(same(x[k],y[k]) for k in x)
 if isinstance(x,list):return len(x)==len(y) and all(same(a,b) for a,b in zip(x,y))
 return x==y
comparison=[]
for tag,v,folder in [('full','full_csv','analysis-full'),('source-leads','source_leads_csv','analysis-raw-leads')]:
 result=J(O/('calculator-'+tag)/'analysis.json');parent=O.parent/folder/'analysis.json';root=J(parent)
 for x,y in [(M['views']['full_csv'],result['full']),(M['views'][v],result['affected'])]:
  for k,z in x.items():
   if k in ['clear_gains','clear_losses']:continue
   z2=y[k]
   if k=='large_slowdowns':z2=[r['instance'] for r in z2]
   if k=='wrong':z2=[r['instance'] for r in z2]
   assert same(z,z2),(tag,k,z,z2)
 assert result['full']==root['full'] and result['affected']==root['affected'] and result['self_comparison']==root['self_comparison'] and result['self_comparison_affected']==root['self_comparison_affected'] and result['full_limit_comparison_from_summary']==root['full_limit_comparison_from_summary']
 for key,view in [('self_comparison','historical_full_csv'),('self_comparison_affected','historical_full_csv' if tag=='full' else 'historical_source_leads_csv')]:
  for field in ['sgm','sgm_ratio','both_finished','both_finished_sgm','both_finished_sgm_ratio']:assert same(M['views'][view][field],result[key][field]),(key,field)
 comparison.append({'view':tag,'independent_matches_official':True,'root_analysis_metrics_identical':True,'root_path':str(parent),'root_sha256':hashlib.sha256(parent.read_bytes()).hexdigest(),'calculator_sha256':hashlib.sha256((O/'inputs/published/report/tools/analyze_run.py').read_bytes()).hexdigest()})
# Historical raw/CSV references and classification as a separate authenticated input.
sp=importlib.util.spec_from_file_location('measured_bench',O/'inputs/harness/bench.py');b=importlib.util.module_from_spec(sp);sp.loader.exec_module(b)
refs={r['name']:r for r in csv.DictReader(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').open(),delimiter=';')}
nr=[json.loads(l) for l in (O/'inputs/historical-results.jsonl').read_text().splitlines()];nm={(r['name'],r['arm']):r for r in nr};csvr=list(csv.DictReader((P/'report/data/discopt-baseline/40441271447/instances.csv').open()));assert {r['instance'] for r in csvr}==set(R)
for row in csvr:
 for a in ['base','cand']:
  z=nm[row['instance'],a]
  assert b.classify(z,refs[row['instance']])==row[a+'_class']
  assert str(round(z['wall'],2))==row[a+'_time']
  for k in ['status','objective','bound','nodes']:assert row[a+'_'+k]==('' if z[k] is None else str(z[k]))
# Timing decomposition is descriptive; only successful final JSON captures have load and solver fields.
timing={}
for cohort,names in [('full',set(R)),('source_leads',{n for n,r in R.items() if r['source_lead']}),('both_finished',{n for n,r in R.items() if all(r['raw'][a]['class'] in ['solved','unverified'] for a in ['base','cand'])})]:
 timing[cohort]={}
 for a in ['base','cand']:
  rs=[R[n]['raw'][a] for n in names if all('load_time' in R[n]['raw'][x] and 'solver_time' in R[n]['raw'][x] for x in ['base','cand'])]
  overhead=sorted(r['wall']-r['load_time']-r['solver_time'] for r in rs)
  timing[cohort][a]={'paired_complete_fields_n':len(rs),'wall_sum':sum(r['wall'] for r in rs),'load_sum':sum(r['load_time'] for r in rs),'solver_sum':sum(r['solver_time'] for r in rs),'residual_sum':sum(overhead),'residual_median':statistics.median(overhead),'residual_min':min(overhead),'residual_max':max(overhead)}
# Adverse quality includes directional comparisons and gap-distance increases, explicitly distinguished.
qad=[q for q in Q if q['incumbent_change']<0 or q['bound_change']<0]
gapad=[q for q in Q if any(q[k]['cand']>q[k]['base'] for k in ['final_gap','primal_gap','dual_gap'])]
union=sorted({q['instance'] for q in qad+gapad})
complete=[]
for n in union:
 q=next(q for q in Q if q['instance']==n);r=R[n]
 flags=[]
 if q['incumbent_change']<0:flags.append('incumbent worse')
 if q['bound_change']<0:flags.append('bound worse')
 flags += [k+' distance increased' for k in ['final_gap','primal_gap','dual_gap'] if q[k]['cand']>q[k]['base']]
 complete.append({'instance':n,'flags':flags,'paired_limit':q,'evidence':r,'causal_explanation':'Unresolved: endpoint records contain no path callback/row/route trace. Syntactic source screen and cached timing do not identify causation.'})
save('adverse-quality-rows.json',complete)
# Exact readable inventories: all official affected names, all source leads, every adverse and every process termination.
def v(x):return 'missing' if x is None or x=='' else str(x)
def arr(x,key):return v(x['base'].get(key))+' → '+v(x['cand'].get(key))
lines=['# Every adverse paired-limit row','',f'{len(qad)} rows have a worse incumbent or bound under the harness tolerance; {len(complete)} rows have either such a directional loss or an increased reported gap distance. Gap distance increases are separate from directional quality; a better-than-reference incumbent can increase a distance.','', 'All raw objectives and bounds below are in the original objective sense. Detailed rows, references, census, raw precision and final/primal/dual gaps are retained in `adverse-quality-rows.json`. Every cause remains unresolved by these endpoint records. A source lead is prospective syntax only.','', '| Instance | Lead | Base/cand status | Wall s | Objective | Bound | Nodes | Flags |','|---|---|---|---|---|---|---|---|']
for x in complete:
 r=x['evidence']; raw=r['raw'];lines.append(f"| {x['instance']} | {'yes' if r['source_lead'] else 'no'} | {arr(raw,'status')} | {arr(raw,'wall')} | {arr(raw,'objective')} | {arr(raw,'bound')} | {arr(raw,'nodes')} | {'; '.join(x['flags'])} |")
(O/'adverse-quality-rows.md').write_text('\n'.join(lines)+'\n')
lines=['# Every declared source lead','', 'These 45 names were declared before outcomes. They do not identify server activation. All 1,609 names remain in the primary affected cohort.','', '| Instance | Base/cand class | Wall s | Objective | Bound | Gap | Nodes |','|---|---|---|---|---|---|---|']
for n,r in sorted(R.items()):
 if not r['source_lead']:continue
 raw=r['raw'];rows=r['csv'];lines.append(f"| {n} | {arr(raw,'class')} | {arr(raw,'wall')} | {arr(raw,'objective')} | {arr(raw,'bound')} | {rows['base_gap'] or '—'} → {rows['cand_gap'] or '—'} | {arr(raw,'nodes')} |")
(O/'source-leads.md').write_text('\n'.join(lines)+'\n')
# Full cohort with all refusals as a compact TSV.
with (O/'census-and-outcomes.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['instance','source_lead','census_refusal','nl_sha256','base_class','cand_class','base_wall','cand_wall','base_nodes','cand_nodes'])
 for n,r in sorted(R.items()):w.writerow([n,r['source_lead'],r['source_census'].get('scan_refusal',''),r['source_census']['input_sha256'],*[r['raw'][a]['class'] for a in ['base','cand']],*[r['raw'][a]['wall'] for a in ['base','cand']],*[r['raw'][a]['nodes'] for a in ['base','cand']]])
extras={'official_calculator_comparisons':comparison,'historical_raw_csv_matches':3218,'timing_decomposition':timing,'adverse_quality':{'directional_union':len(qad),'gap_increase_union':len(gapad),'combined_union':len(complete),'gap_increases':{k:sum(q[k]['cand']>q[k]['base'] for q in Q) for k in ['final_gap','primal_gap','dual_gap']},'missing_incumbent_losses':[q['instance'] for q in Q if q['objective']['base'] is not None and q['objective']['cand'] is None],'missing_incumbent_gains':[q['instance'] for q in Q if q['objective']['base'] is None and q['objective']['cand'] is not None],'missing_bound_losses':[q['instance'] for q in Q if q['bound']['base'] is not None and q['bound']['cand'] is None],'missing_bound_gains':[q['instance'] for q in Q if q['bound']['base'] is None and q['bound']['cand'] is not None]},'raw_keys':sorted({k for r in R.values() for z in r['raw'].values() for k in z if k!='class'})}
extras['derived_class_field_note']='Canonical raw JSONL contains no class. all-rows/adverse-quality records append the independently recomputed class inside their raw view; canonical files remain byte-identical.'
extras['raw_cpu_all_null']=all(r['raw'][a]['cpu'] is None for r in R.values() for a in ['base','cand'])
extras['successful_record_cross_setting_all_zero']=all(r['raw'][a].get('milp_concurrent_cross')=='0' for r in R.values() for a in ['base','cand'] if 'solver_time' in r['raw'][a])
extras['missing_finite_reference_union_count']=len(set(M['reference_stats']['missing_finite_primal']+M['reference_stats']['missing_finite_dual']))
save('supplement.json',extras)
print(json.dumps(extras,indent=2))
