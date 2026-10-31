from pathlib import Path
import json,csv,math,collections,hashlib
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-path-seven');B=O.parent/'quadratic-path-cuts/discopt/benchmark-41002436370';D=O/'reviews/a';R=O/'proposed/report/data/discopt-quadratic-path-cuts/41002436370'
def load(p):return json.loads(p.read_bytes())
# Traverse every complete original review and delivered adverse/quality object.
reviews=[load(B/f'data-review-{a}/review.json') for a in ['a','b']]
A=load(B/'data-review-a/paired-limit-rows.json');AA=load(B/'data-review-a/adverse-quality-rows.json');AB=load(B/'data-review-b/paired-limit-adverse.json');PB=load(B/'data-review-b/paired-limit-all.json');kills=load(B/'data-review-a/process-terminations.json')
assert len(A)==len(PB)==1000;assert len(AA)==348 and len(AB)==278 and len(kills)==7
raw=[json.loads(s) for s in (R/'results.jsonl').read_text().splitlines()];pairs={(r['name'],r['arm']):r for r in raw};assert len(pairs)==len(raw)==3218
csvrows=list(csv.DictReader((R/'instances.csv').open()));assert len({r['instance'] for r in csvrows})==len(csvrows)==1609
full={arm:collections.Counter(r[arm+'_class'] for r in csvrows) for arm in ['base','cand']}
finished=lambda r,a:r[a+'_class'] in ['solved','unverified']
sgm=lambda a,rows:math.expm1(sum(math.log1p(float(r[a+'_time']) if finished(r,a) else 60) for r in rows)/len(rows))
ratio=sgm('cand',csvrows)/sgm('base',csvrows);assert abs(ratio-1.0383383188604651)<1e-14
lost=[r['instance'] for r in csvrows if finished(r,'base') and not finished(r,'cand')];assert lost==['cvxnonsep_psig20','squfl020-150','squfl040-080','tspn08']
assert not any(finished(r,'cand') and not finished(r,'base') for r in csvrows)
# Independently compare every retained paired-limit original objective/bound by source sense.
def change(v,w,minimize):
 if v is None and w is None:return 0
 if v is None:return 1
 if w is None:return -1
 d=(v-w) if minimize else (w-v);tol=1e-6+1e-4*max(1,abs(v))
 return 1 if d>tol else -1 if d< -tol else 0
adverse=set();inc=collections.Counter();bound=collections.Counter()
for r in A:
 name=r['instance'];b=pairs[name,'base'];c=pairs[name,'cand'];minimize=r['sense']=='min'
 def original(v):return v if v is None or minimize else -v
 for k in ['objective','bound']:
  assert r[k]=={'base':original(b.get(k)),'cand':original(c.get(k))},(name,k)
 ic=change(r['objective']['base'],r['objective']['cand'],True);bc=change(r['bound']['base'],r['bound']['cand'],False)
 assert (ic,bc)==(r['incumbent_change'],r['bound_change']),(name,ic,bc,r)
 inc[ic]+=1;bound[bc]+=1
 if ic<0 or bc<0:adverse.add(name)
assert adverse=={r['name'] for r in AB} and len(adverse)==278
assert adverse<={r['instance'] for r in AA}
assert len([r for r in raw if r.get('killed')])==7
for r in kills:
 z=pairs[r['instance'],r['arm']];assert z['rc']==-9 and z['killed'] and z=={k:v for k,v in r['record'].items() if k!='class'}
for r in csvrows:
 for arm in ['base','cand']:
  z=pairs[r['instance'],arm];assert float(r[arm+'_time'])==round(z['wall'],2)
judgment=load(B/'root-r1-data-judgment.json');assert judgment['accepted_judgment']=='OFF' and judgment['override'] is False
ball=next(r for r in csvrows if r['instance']=='ball_mk4_15');assert ball['base_class']==ball['cand_class']=='unverified' and not ball['ref_primal'] and ball['ref_dual']=='58.828859'
out={'status':'PASS','raw_records':len(raw),'CSV_rows':len(csvrows),'classes':{k:dict(v) for k,v in full.items()},'CSV_sgm_ratio':ratio,'losses':lost,'paired_limit_incumbent_changes':dict(inc),'paired_limit_bound_changes':dict(bound),'adverse_names':sorted(adverse),'all_seven_kill_records_exact':True,'finite_dual_missing_primal_preserved':True,'review_complete_JSON_files_loaded':True,'scope':'Independent direct artifact/structured-evidence checks; no new DATA acceptance, scientific checker, source capture or solver run.'}
(D/'data-audit.json').write_text(json.dumps(out,indent=2)+'\n');print({k:v for k,v in out.items() if k!='adverse_names'})
