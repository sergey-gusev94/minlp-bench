"""Independent saved-record audit; imports no solver, harness or report calculator."""
from pathlib import Path
import csv,json,math,collections,hashlib
ROOT=Path('/home/sgusev/work/minlp-campaign/matching-certificate/discopt')
DATA=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
RUN=DATA/'discopt-matching-certificate/40598708912'
RAW=Path('/home/sgusev/work/minlp-campaign/downloads/40598708912/bench-40598708912/results.jsonl')
REF=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
with REF.open() as f:refs={r['name']:r for r in csv.DictReader(f,delimiter=';')}
with (RUN/'instances.csv').open() as f:csvrows={r['instance']:r for r in csv.DictReader(f)}
with (DATA/'discopt-baseline/40441271447/instances.csv').open() as f:old={r['instance']:r for r in csv.DictReader(f)}
raw={};duplicates=[]
for i,line in enumerate(RAW.read_text().splitlines(),1):
 r=json.loads(line);key=(r['name'],r['arm'])
 if key in raw:duplicates.append(key)
 raw[key]=dict(r,raw_line=i)
cohort=[n for n in (ROOT/'affected.txt').read_text().splitlines() if n.strip()]
assert not duplicates and len(raw)==3218 and len(csvrows)==1609
assert len(set(cohort))==9 and set(cohort)<=set(csvrows)
def number(x):
 try:v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tolerance(v):return 1e-6+1e-4*max(1.,abs(v))
def sign(n):return -1 if refs[n].get('objsense')=='max' else 1
def classify(r,n):
 st=r.get('status');killed=bool(r.get('killed'));sgn=sign(n);ref=refs[n]
 if st=='error' or (st is None and not killed):return 'error'
 primal=number(ref.get('primalbound'));dual=number(ref.get('dualbound'));obj=number(r.get('objective'));bound=number(r.get('bound'))
 try:infeasible=sgn*float(ref.get('dualbound'))==math.inf
 except (ValueError,TypeError):infeasible=False
 if st=='infeasible' and primal is not None:return 'wrong'
 if infeasible and obj is not None:return 'wrong'
 if primal is not None and bound is not None and sgn*bound>sgn*primal+tolerance(primal):return 'wrong'
 if dual is not None and obj is not None and sgn*obj<sgn*dual-tolerance(dual):return 'wrong'
 if st=='optimal':
  if primal is None:return 'limit' if killed else 'unverified'
  if obj is None or sgn*obj>sgn*primal+tolerance(primal):return 'wrong'
  return 'limit' if killed else 'solved'
 if st=='infeasible':return 'limit' if killed else ('solved' if infeasible else 'unverified')
 return 'limit'
def compact(r):return {k:r.get(k) for k in ['raw_line','cpu','wall','solver_time','rc','killed','status','objective','bound','nodes','class']}
classes={a:collections.Counter() for a in ['base','cand']};mismatches=[];scalar=[];process=[];shape=[];counts={a:{'status':collections.Counter(),'rc':collections.Counter(),'killed':collections.Counter()} for a in classes};wrongerror={};inversions=[]
for (n,a),r in raw.items():
 assert n in csvrows and a in classes
 c=classify(r,n);r['class']=c;classes[a][c]+=1
 if c!=csvrows[n][a+'_class']:mismatches.append([n,a,c,csvrows[n][a+'_class']])
 for k in ['objective','bound','nodes']:
  if number(r.get(k))!=number(csvrows[n][a+'_'+k]):scalar.append([n,a,k])
 if (r.get('status') or '')!=csvrows[n][a+'_status']:scalar.append([n,a,'status'])
 if round(r['wall'],2)!=float(csvrows[n][a+'_time']):scalar.append([n,a,'rounded_wall'])
 for k in ['status','rc','killed']:counts[a][k][str(r.get(k))]+=1
 if r.get('rc') not in [0,None] and not r.get('killed') and c not in ['error','wrong']:process.append(compact(r)|{'name':n,'arm':a})
 for k in ['objective','bound','nodes','wall']:
  v=r.get(k)
  if v is not None and (type(v) not in [int,float] or not math.isfinite(v)):shape.append([n,a,k,str(v)])
 if c in ['wrong','error']:
  wrongerror.setdefault(n,{})[a]=compact(r)|{'error_lines':[line for line in r.get('output_tail','').splitlines() if 'ERROR' in line or 'Error' in line or 'unsupported' in line]}
 obj,bnd=number(r.get('objective')),number(r.get('bound'))
 if obj is not None and bnd is not None and sign(n)*bnd>sign(n)*obj:inversions.append({'name':n,'arm':a,'difference':sign(n)*(bnd-obj),'beyond_tolerance':sign(n)*(bnd-obj)>tolerance(obj)})
finished={'solved','unverified'};gains=[];losses=[];severe=[];limited=[]
for n in sorted(csvrows):
 b,c=raw[n,'base'],raw[n,'cand'];pair={'instance':n,'sense':refs[n]['objsense'],'in_declared_cohort':n in cohort,'base':compact(b),'cand':compact(c)}
 if c['class'] in finished and b['class'] not in finished:gains.append(pair|{'borderline':c['wall']>55})
 if b['class'] in finished and c['class'] not in finished:losses.append(pair|{'borderline':b['wall']>55})
 if c['wall']>2*b['wall'] and c['wall']-b['wall']>5:severe.append(pair|{'ratio':c['wall']/b['wall'],'seconds_lost':c['wall']-b['wall']})
 if b['class']==c['class']=='limit':limited.append(n)
def minimize(n,v):v=number(v);return None if v is None else sign(n)*v
def compare(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if c<b-tolerance(b) else -1 if c>b+tolerance(b) else 0
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tolerance(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
quality={'instances':len(limited),'with_reference':0,'incumbents':[0,0],'incumbent_change':collections.Counter(),'bound_change':collections.Counter(),'changed_incumbents':[],'changed_bounds':[],'cohort':{}}
final=[[],[]];primal=[[],[]];dual=[[],[]]
for n in limited:
 o=[minimize(n,raw[n,a].get('objective')) for a in ['base','cand']];b=[minimize(n,raw[n,a].get('bound')) for a in ['base','cand']];ref=minimize(n,refs[n].get('primalbound'))
 if ref is not None:quality['with_reference']+=1
 for i in range(2):
  quality['incumbents'][i]+=o[i] is not None;final[i].append(gap(o[i],b[i]))
  if ref is not None:primal[i].append(gap(o[i],ref));dual[i].append(gap(b[i],ref))
 oc=compare(o[0],o[1]);bc=compare(None if b[0] is None else -b[0],None if b[1] is None else -b[1])
 key=lambda change,values:'missing' if all(x is None for x in values) else 'better' if change==1 else 'worse' if change==-1 else 'same'
 quality['incumbent_change'][key(oc,o)]+=1;quality['bound_change'][key(bc,b)]+=1
 pair={'instance':n,'sense':refs[n]['objsense'],'in_declared_cohort':n in cohort,'base':compact(raw[n,'base']),'cand':compact(raw[n,'cand'])}
 if oc:quality['changed_incumbents'].append(pair|{'change':'better' if oc==1 else 'worse'})
 if bc:quality['changed_bounds'].append(pair|{'change':'better' if bc==1 else 'worse'})
for k,v in [('final_gap',final),('primal_gap',primal),('dual_gap',dual)]:quality[k]=[sum(xs)/len(xs) for xs in v]
for field in ['objective','bound']:
 q=collections.Counter()
 for n in sorted(set(limited)&set(cohort)):
  vals=[minimize(n,raw[n,a].get(field)) for a in ['base','cand']]
  if field=='bound':vals=[None if v is None else -v for v in vals]
  q[key(compare(*vals),vals)]+=1
 quality['cohort'][field]=q
basecols=[k for k in next(iter(csvrows.values())) if k.startswith('base_')]
base_mismatches=[(n,k) for n,r in csvrows.items() for k in basecols if r[k]!=old[n][k]]
inherited=[]
for n,pair in wrongerror.items():
 fields=['rc','killed','status','objective','bound','nodes'];same=all(pair['base'][k]==pair['cand'][k] for k in fields)
 oldsame=all(csvrows[n]['base_'+k]==old[n]['base_'+k] for k in ['class','status','objective','bound','nodes'])
 inherited.append({'instance':n,'both_arms_identical_semantic_process':same,'same_original_csv':oldsame,'records':pair})
result={'run':40598708912,'scope':'Independent full raw classification/process and fixed-source measurement review; no solver/harness/report calculator imported.','raw_records':len(raw),'unique_instances':len(csvrows),'classes':classes,'classification_mismatches':mismatches,'scalar_or_wall_mismatches':scalar,'shape_anomalies':shape,'unexpected_process_records':process,'process_counts':counts,'wrong_error':inherited,'new_wrong_error_names':[n for n in wrongerror if csvrows[n]['cand_class'] in ['wrong','error'] and csvrows[n]['base_class'] not in ['wrong','error']],'strict_inversions':inversions,'gains':gains,'losses':losses,'severe_actual_wall':severe,'paired_limits':quality,'cohort_count':len(cohort),'cohort_sha256':hashlib.sha256((ROOT/'affected.txt').read_bytes()).hexdigest(),'base_field_mismatches':base_mismatches,'input_hashes':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [RAW,REF,RUN/'run.json',RUN/'instances.csv',RUN/'summary.json',RUN/'report.md',DATA/'discopt-baseline/40441271447/instances.csv',ROOT/'affected.txt',ROOT/'decision-root-metrics-prejudgment.json',Path(__file__)]}}
(ROOT/'decision-raw-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['raw_records','unique_instances','classes','classification_mismatches','scalar_or_wall_mismatches','shape_anomalies','unexpected_process_records','new_wrong_error_names','process_counts','base_field_mismatches']},indent=2))
print('severe',[(r['instance'],r['ratio'],r['seconds_lost']) for r in severe]);print('paired_limits', {k:v for k,v in quality.items() if not k.startswith('changed_')})
