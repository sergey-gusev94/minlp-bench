from pathlib import Path
import json,csv,math,collections,hashlib
V=Path(__file__).resolve().parent;O=V.parents[1];C=O.parent;B=C/'quadratic-path-cuts/discopt/benchmark-41002436370';P=O/'proposed/report/data/discopt-quadratic-path-cuts/41002436370'
refs={r['name']:r for r in csv.DictReader(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').open(),delimiter=';')}
raw=[json.loads(x) for x in (P/'results.jsonl').read_text().splitlines()];rows={r['instance']:r for r in csv.DictReader((P/'instances.csv').open())}
R={(r['name'],r['arm']):r for r in raw};assert len(R)==len(raw)==3218 and len(rows)==1609
F={'solved','unverified'}
def finite(x):
 try:y=float(x)
 except (TypeError,ValueError):return None
 return y if math.isfinite(y) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def cls(r,ref):
 s=r.get('status');kill=r['killed'];sgn=-1 if ref['objsense']=='max' else 1;p=finite(ref.get('primalbound'));d=finite(ref.get('dualbound'));obj=finite(r.get('objective'));bd=finite(r.get('bound'))
 if s=='error' or s is None and not kill:return 'error'
 try:inf=sgn*float(ref.get('dualbound'))==math.inf
 except (TypeError,ValueError):inf=False
 if (s=='infeasible' and p is not None) or (inf and obj is not None):return 'wrong'
 if p is not None and bd is not None and sgn*(bd-p)>tol(p):return 'wrong'
 if d is not None and obj is not None and sgn*(d-obj)>tol(d):return 'wrong'
 if s=='optimal':
  if p is None:return 'limit' if kill else 'unverified'
  if obj is None or sgn*(obj-p)>tol(p):return 'wrong'
  return 'limit' if kill else 'solved'
 if s=='infeasible':return 'limit' if kill else 'solved' if inf else 'unverified'
 return 'limit'
classes={}
for (n,a),r in R.items():
 classes[n,a]=cls(r,refs[n]);assert classes[n,a]==rows[n][a+'_class']
 for key in ['status','objective','bound','nodes']:
  value=r.get(key);assert rows[n][a+'_'+key]==('' if value is None else str(value))
 assert float(rows[n][a+'_time'])==round(r['wall'],2)
def sgm(vals):return math.expm1(math.fsum(math.log1p(t) for t in vals)/len(vals))
names=sorted(rows);both=[n for n in names if all(classes[n,a] in F for a in ['base','cand'])];lost=[n for n in names if classes[n,'base'] in F and classes[n,'cand'] not in F];gains=[n for n in names if classes[n,'base'] not in F and classes[n,'cand'] in F]
metrics={}
for precision in ['CSV','raw']:
 wall=lambda n,a:float(rows[n][a+'_time']) if precision=='CSV' else R[n,a]['wall']
 allsg={a:sgm([wall(n,a) if classes[n,a] in F else 60 for n in names]) for a in ['base','cand']};bothsg={a:sgm([wall(n,a) for n in both]) for a in ['base','cand']}
 metrics[precision]={'sgm':allsg,'sgm_ratio':allsg['cand']/allsg['base'],'both_finished_sgm_ratio':bothsg['cand']/bothsg['base']}
assert gains==[] and lost==['cvxnonsep_psig20','squfl020-150','squfl040-080','tspn08']
def worse(b,c,lower=True):
 if b is None:return False
 if c is None:return True
 return (c-b if lower else b-c)>tol(b)
adverse=[];ic=collections.Counter();bc=collections.Counter();gapcounts=collections.Counter();gapnames=set();gapnames_tol=set()
def gap(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tol(y):return 0.
 return 1. if x*y<0 else abs(x-y)/max(abs(x),abs(y))
paired=[n for n in names if classes[n,'base']==classes[n,'cand']=='limit'];assert len(paired)==1000
for n in paired:
 sg=-1 if refs[n]['objsense']=='max' else 1
 inc=[None if finite(R[n,a].get('objective')) is None else sg*R[n,a]['objective'] for a in ['base','cand']];bd=[None if finite(R[n,a].get('bound')) is None else sg*R[n,a]['bound'] for a in ['base','cand']]
 def cmp2(b,c,lower):
  if b is None or c is None:return 'missing' if b is c else 'better' if b is None else 'worse'
  delta=(c-b) if lower else (b-c)
  return 'worse' if delta>tol(b) else 'better' if delta< -tol(b) else 'same'
 i=cmp2(*inc,True);b=cmp2(*bd,False);ic[i]+=1;bc[b]+=1
 if i=='worse' or b=='worse':adverse.append(n)
 rp=finite(refs[n]['primalbound']);rp=None if rp is None else sg*rp
 for key,v in [('final',[gap(inc[t],bd[t]) for t in range(2)]),('primal',[gap(inc[t],rp) for t in range(2)]),('dual',[gap(bd[t],rp) for t in range(2)])]:
  if key!='final' and rp is None:continue
  if v[1]>v[0]:gapcounts[key]+=1;gapnames.add(n)
  if v[1]>v[0]+1e-12:gapcounts[key+'_gt1e-12']+=1;gapnames_tol.add(n)
assert len(adverse)==278 and set(adverse)=={r['name'] for r in json.loads((B/'data-review-b/paired-limit-adverse.json').read_text())}
A=json.loads((B/'data-review-a/adverse-quality-rows.json').read_text());assert len(A)==348 and set(adverse)|gapnames=={r['instance'] for r in A}
assert len(set(adverse)|gapnames_tol)==319
kills={a:[{'name':n,'wall':R[n,a]['wall'],'rc':R[n,a]['rc']} for n in names if R[n,a]['killed']] for a in ['base','cand']};assert [len(kills[a]) for a in ['base','cand']]==[4,3]
assert refs['ball_mk4_15']['primalbound']=='' and float(refs['ball_mk4_15']['dualbound'])==58.828859
assert all(classes['ball_mk4_15',a]=='unverified' for a in ['base','cand'])
# Accepted calculator outputs are unchanged exactly; no old program rerun.
for src,dst in [('analysis-full','full'),('analysis-raw-leads','raw-leads')]:
 for n in ['analysis.json','summary.tex','affected.tex']:assert (B/src/n).read_bytes()==(O/'calculator-replay'/dst/n).read_bytes()
result={'status':'PASS','scope':'Independent saved-data arithmetic/classification disclosure audit only; no new DATA acceptance, solver execution, scientific checker/capture or workflow access.','classes':{a:dict(collections.Counter(classes[n,a] for n in names)) for a in ['base','cand']},'metrics':metrics,'losses':lost,'directional_adverse_names':adverse,'incumbent_change':dict(ic),'bound_change':dict(bc),'distance_increases':dict(gapcounts),'distance_union':len(gapnames),'directional_plus_distance_union':len(set(adverse)|gapnames),'directional_plus_gt1e12_distance_union':len(set(adverse)|gapnames_tol),'kills':kills,'no_raw_or_CSV_strict_large_slowdowns':not any((c>2*b and c-b>5) for n in names for b,c in [(R[n,'base']['wall'],R[n,'cand']['wall']),(float(rows[n]['base_time']),float(rows[n]['cand_time']))]),'all_six_calculator_outputs_exact':True}
(V/'saved-data-results.json').write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items() if k not in ['directional_adverse_names','kills']})
