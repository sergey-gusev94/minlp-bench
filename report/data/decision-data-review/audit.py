"""Independent CSV-only audit. Does not import report or harness calculator code."""
import csv,hashlib,json,math,statistics
from pathlib import Path
from collections import Counter
ROOT=Path('/home/sgusev/worktrees/minlp-campaign-report/report');OUT=Path(__file__).parent
RUNS={'discopt-integer-energy':'40456908790','discopt-grid-counts':'40457246063','discopt-diagonal-attainment':'40457775266','discopt-integer-quadratic':'40463321645'}
NOISE=ROOT/'data/discopt-baseline/40441271447'
FIN={'solved','unverified'}
def read(path,delimiter=','):return list(csv.DictReader(path.open(),delimiter=delimiter))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def num(v):
 try:x=float(v);return x if math.isfinite(x) else None
 except (ValueError,TypeError):return None
def tolerance(x):return 1e-6+1e-4*max(1,abs(x))
def distance(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tolerance(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def compare(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if c<b-tolerance(b) else -1 if c>b+tolerance(b) else 0
def sgm(values):return math.expm1(statistics.fmean(math.log1p(v) for v in values)) if values else None
def metric(rows):
 times={arm:[float(r[arm+'_time']) if r[arm+'_class'] in FIN else 60. for r in rows] for arm in ('base','cand')}
 common=[r for r in rows if r['base_class'] in FIN and r['cand_class'] in FIN]
 gained=[r for r in rows if r['cand_class'] in FIN and r['base_class'] not in FIN];lost=[r for r in rows if r['base_class'] in FIN and r['cand_class'] not in FIN]
 def detail(r):return {key:r[key] for key in ('instance','base_class','base_status','base_time','base_objective','base_bound','base_nodes','cand_class','cand_status','cand_time','cand_objective','cand_bound','cand_nodes')}
 bg,bc=sgm(times['base']),sgm(times['cand']);cb=sgm([float(r['base_time']) for r in common]);cc=sgm([float(r['cand_time']) for r in common]);slow=[r for r in rows if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5]
 return dict(n=len(rows),classes={a:dict(Counter(r[a+'_class'] for r in rows)) for a in ('base','cand')},finished={a:sum(r[a+'_class'] in FIN for r in rows) for a in ('base','cand')},sgm=[bg,bc],ratio=bc/bg,common=len(common),common_sgm=[cb,cc],common_ratio=cc/cb if cb else None,gained=[detail(r) for r in gained],lost=[detail(r) for r in lost],borderline_flips=[detail(r) for r in gained+lost if max(float(r['base_time']),float(r['cand_time']))>55],large_slowdowns_raw=[detail(r) for r in slow],large_slowdowns_finished=[detail(r) for r in slow if r['base_class'] in FIN and r['cand_class'] in FIN],class_flips=[detail(r) for r in rows if r['base_class']!=r['cand_class']],wrong_or_error=[detail(r) for r in rows if any(r[a+'_class'] in {'wrong','error'} for a in ('base','cand'))])
noise=read(NOISE/'instances.csv');noise_map={r['instance']:r for r in noise};senses={r['name']:r['objsense'] for r in read(ROOT/'data/baseline-audit/objective-senses.csv',';')}
def stopped(rows):
 rows=[r for r in rows if r['base_class']==r['cand_class']=='limit'];known=[r for r in rows if num(r['ref_primal']) is not None]
 def signed(r,a,field):
  v=num(r[a+'_'+field]);return None if v is None else v*(-1 if senses[r['instance']]=='max' else 1)
 def changes(field,flip):
  counts=Counter();names={k:[] for k in ('better','worse','same','missing')}
  for r in rows:
   b,c=signed(r,'base',field),signed(r,'cand',field)
   cat='missing' if b is None and c is None else {1:'better',-1:'worse',0:'same'}[compare(None if b is None else flip*b,None if c is None else flip*c)]
   counts[cat]+=1;names[cat].append(r['instance'])
  return dict(counts=counts,names=names)
 return dict(n=len(rows),with_reference=len(known),incumbents=[sum(num(r[a+'_objective']) is not None for r in rows) for a in ('base','cand')],final_gap=[statistics.fmean(distance(num(r[a+'_objective']),num(r[a+'_bound'])) for r in rows) for a in ('base','cand')],primal_gap=[statistics.fmean(distance(num(r[a+'_objective']),num(r['ref_primal'])) for r in known) for a in ('base','cand')],dual_gap=[statistics.fmean(distance(num(r[a+'_bound']),num(r['ref_primal'])) for r in known) for a in ('base','cand')],incumbent_change=changes('objective',1),bound_change=changes('bound',-1))
def correctness(rows):
 bad=[];inversions=[]
 for r in rows:
  sign=-1 if senses[r['instance']]=='max' else 1;pb=num(r['ref_primal']);db=num(r['ref_dual'])
  for a in ('base','cand'):
   o,b=num(r[a+'_objective']),num(r[a+'_bound']);st=r[a+'_status'];reasons=[]
   if st=='error':reasons.append('raw error')
   if st=='infeasible' and pb is not None:reasons.append('infeasible with known feasible point')
   if b is not None and pb is not None and sign*(b-pb)>tolerance(pb):reasons.append('bound cuts reference feasible')
   if o is not None and db is not None and sign*(db-o)>tolerance(db):reasons.append('objective beats proven reference')
   if st=='optimal' and pb is not None and (o is None or sign*(o-pb)>tolerance(pb)):reasons.append('claimed optimum worse than reference feasible')
   if st=='infeasible' and o is not None:reasons.append('infeasible with incumbent')
   if o is not None and b is not None and sign*(b-o)>0:inversions.append(dict(name=r['instance'],arm=a,amount=sign*(b-o),tolerance=tolerance(o),material=sign*(b-o)>tolerance(o)))
   if reasons:bad.append(dict(name=r['instance'],arm=a,reasons=reasons))
 return dict(reference_violations=bad,primal_bound_inversions=inversions)
audit={'noise_full':metric(noise),'noise_stopped':stopped(noise),'runs':{}}
for feature,runid in RUNS.items():
 path=ROOT/'data'/feature/runid;rows=read(path/'instances.csv');names=[r['instance'] for r in rows];assert len(names)==len(set(names))==1609 and set(names)==set(noise_map)
 affected_file=ROOT/'data'/feature/'declaration/affected.txt';affected=affected_file.read_text().split();assert len(affected)==len(set(affected)) and set(affected)<=set(names)
 meta=json.loads((path/'run.json').read_text());assert meta['time_limit']==60 and meta['workers']==48 and meta['memory_mb']==16000 and meta['set']=='full' and meta['solver']=='discopt';assert meta['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86' and meta['arms']['base']['opts']=={};assert meta['base_reused_from']['run'].endswith('40441271447-discopt-full');assert meta['results_recipe']=='c83b22f43a69';assert meta['host']=='dantzig.ecn.purdue.edu'
 base_diffs=[]
 for r in rows:
  nr=noise_map[r['instance']]
  for key in r:
   if key.startswith('base_') or key.startswith('ref_'):
    if r[key]!=nr[key]:base_diffs.append((r['instance'],key,nr[key],r[key]))
 assert not base_diffs,base_diffs
 full=metric(rows);aff=metric([r for r in rows if r['instance'] in affected]);noaff=metric([r for r in noise if r['instance'] in affected]);st=stopped(rows)
 # Compare only after independent computations are complete.
 gen=json.loads((ROOT/'features/generated'/feature/'analysis.json').read_text());summary=json.loads((path/'summary.json').read_text());differences=[]
 for field,ours,theirs in [('full ratio',full['ratio'],gen['full']['sgm_ratio']),('common ratio',full['common_ratio'],gen['full']['both_finished_sgm_ratio']),('affected ratio',aff['ratio'],gen['affected']['sgm_ratio']),('noise affected ratio',noaff['ratio'],gen['self_comparison_affected']['sgm_ratio'])]:
  if abs(ours-theirs)>1e-12:differences.append((field,ours,theirs))
 for key in ('instances','with_reference','incumbents','final_gap','primal_gap','dual_gap','incumbent_change','bound_change'):
  k='n' if key=='instances' else key;actual=st[k]['counts'] if key.endswith('_change') else st[k];reported=summary['limits'][key]
  if isinstance(actual,list):match=all(abs(a-b)<1e-12 for a,b in zip(actual,reported))
  else:match=actual==reported
  if not match:differences.append((key,actual,reported))
 artifact_hashes={p.name:sha(p) for p in path.iterdir() if p.name in {'instances.csv','summary.json','report.md','run.json'}}
 bothrows=[r for r in rows if r['instance'] in affected];details=[{key:r[key] for key in r} for r in bothrows]
 audit['runs'][feature]=dict(run=runid,candidate=meta['arms']['cand']['sha'],options=meta['arms']['cand']['opts'],metadata=meta,artifact_hashes=artifact_hashes,affected_sha256=sha(affected_file),base_fields_identical_to_selfcomparison=True,full=full,affected=aff,noise_affected=noaff,stopped=st,correctness=correctness(rows),affected_rows=details,report_disagreements=differences,summary_sgm_unrounded=summary['sgm'],noise_candidate_times_match=[r['instance'] for r in bothrows if r['cand_time']==noise_map[r['instance']]['cand_time']],zero_node_transitions=[r['instance'] for r in bothrows if num(r['base_nodes']) is not None and num(r['base_nodes'])>0 and num(r['cand_nodes'])==0])
 (OUT/feature).mkdir(exist_ok=True);(OUT/feature/'audit.json').write_text(json.dumps(audit['runs'][feature],indent=2)+'\n')
audit['input_hashes']={'selfcomparison_csv':sha(NOISE/'instances.csv'),'objective_senses':sha(ROOT/'data/baseline-audit/objective-senses.csv'),'harness_bench':sha(ROOT.parent/'bench.py')}
(OUT/'audit.json').write_text(json.dumps(audit,indent=2)+'\n')
for f,r in audit['runs'].items():print(f,{'ratio':r['full']['ratio'],'common_ratio':r['full']['common_ratio'],'affected':r['affected']['ratio'],'affected_noise':r['noise_affected']['ratio'],'gained':[x['instance'] for x in r['full']['gained']],'lost':r['full']['lost'],'slowdowns':r['full']['large_slowdowns_raw'],'violations':r['correctness']['reference_violations'],'disagreements':r['report_disagreements']})
print('noise',audit['noise_full']['ratio'],audit['noise_full']['common_ratio'])
