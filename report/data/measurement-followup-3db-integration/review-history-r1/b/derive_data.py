from pathlib import Path
import json,csv,math,gzip,collections
from fractions import Fraction
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data');B=Path(__file__).parent
refs={r['name']:r for r in csv.DictReader((R/'scip-shared-scalar-graphs/41048856763/evidence/intake/reference/instancedata.csv').open(),delimiter=';')}
def f(v):
 try:v=float(v)
 except (TypeError,ValueError):return None
 return v if math.isfinite(v) else None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def cls(rec,ref):
 st=rec.get('status');kill=rec.get('killed',False);sgn=-1 if ref['objsense']=='max' else 1
 if st=='error' or st is None and not kill:return 'error'
 pb,db=f(ref.get('primalbound')),f(ref.get('dualbound'));o,z=f(rec.get('objective')),f(rec.get('bound'))
 try:inf=sgn*float(ref['dualbound'])==math.inf
 except (TypeError,ValueError):inf=False
 if st=='infeasible' and pb is not None or inf and o is not None:return 'wrong'
 if pb is not None and z is not None and sgn*z>sgn*pb+tol(pb):return 'wrong'
 if db is not None and o is not None and sgn*o<sgn*db-tol(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if kill else 'unverified'
  if o is None or sgn*o>sgn*pb+tol(pb):return 'wrong'
  return 'limit' if kill else 'solved'
 if st=='infeasible':return 'limit' if kill else 'solved' if inf else 'unverified'
 return 'limit'
def direction(base,cand,sign):
 a,b=f(base),f(cand)
 if a is None or b is None:return (a is None)-(b is None)
 a*=sign;b*=sign
 return 1 if b<a-tol(a) else -1 if b>a+tol(a) else 0
out={}
for folder,origin,op in [('discopt-onehot-transport-floor/41036228871','packet/intake/origin40616068911/results.jsonl.gz',103),('scip-shared-scalar-graphs/41048856763','evidence/intake/origin40779254550/results.jsonl',9)]:
 p=R/folder;rows=list(csv.DictReader((p/'instances.csv').open()));rawlines=(p/'results.jsonl').read_bytes().splitlines();records=[json.loads(l) for l in rawlines];raw={(z['name'],z['arm']):z for z in records};assert len(raw)==len(records)==3218 and len({z['instance'] for z in rows})==len(rows)==1609
 mismatches=[];finished=lambda r,a:r[a+'_class'] in ('solved','unverified')
 for row in rows:
  n=row['instance'];ref=refs[n]
  for a in ['base','cand']:
   z=raw[n,a]
   if row[a+'_class']!=cls(z,ref):mismatches.append([n,a,'class'])
   for k,rk in [('status','status'),('objective','objective'),('bound','bound'),('nodes','nodes')]:
    actual=row[a+'_'+k];expected=z.get(rk)
    if k=='status':okay=actual==(expected or '')
    else:okay=f(actual)==f(expected)
    if not okay:mismatches.append([n,a,k])
   if float(row[a+'_time'])!=round(z['wall'],2):mismatches.append([n,a,'time'])
  for k,rk in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
   if f(row[k])!=f(ref[rk]):mismatches.append([n,k])
 assert not mismatches,mismatches[:10]
 a,b=[sum(finished(r,a) for r in rows) for a in ['base','cand']]
 gains=[r['instance'] for r in rows if not finished(r,'base') and finished(r,'cand')];losses=[r['instance'] for r in rows if finished(r,'base') and not finished(r,'cand')]
 means=[math.expm1(sum(math.log1p(float(r[arm+'_time']) if finished(r,arm) else 60) for r in rows)/1609) for arm in ['base','cand']]
 pair=[r for r in rows if r['base_class']==r['cand_class']=='limit'];quality=collections.Counter();changed=set();adverse=set()
 for r in pair:
  sign=-1 if refs[r['instance']]['objsense']=='max' else 1
  for k,s in [('objective',sign),('bound',-sign)]:
   q=direction(r['base_'+k],r['cand_'+k],s);quality[k+str(q)]+=1
   if q:changed.add(r['instance'])
   if q==-1:adverse.add(r['instance'])
 originfile=p/origin;original=gzip.decompress(originfile.read_bytes()) if originfile.suffix=='.gz' else originfile.read_bytes()
 assert [l for l in rawlines if json.loads(l)['arm']=='base']==[l for l in original.splitlines() if json.loads(l)['arm']=='base']
 strict=[];wall=[]
 for r in rows:
  n=r['instance'];x,y=(Fraction(str(raw[n,a]['wall'])) for a in ['base','cand'])
  if y-x>5:wall.append(n)
  if y>2*x and y-x>5:strict.append(n)
 result={'csv_rows':1609,'raw_records':3218,'csv_raw_reference_mismatches':mismatches,'finished':[a,b],'gains':gains,'losses':losses,'sgms':means,'ratio':means[1]/means[0],'paired_limits':len(pair),'directions':dict(quality),'directional_union':len(changed),'adverse_union':len(adverse),'base_identical_to_origin':True,'strict_slowdowns':strict,'raw_added_wall_over5':wall,'kills':[sum(z.get('killed',False) for z in records if z['arm']==arm) for arm in ['base','cand']],'classes':{arm:dict(collections.Counter(r[arm+'_class'] for r in rows)) for arm in ['base','cand']}}
 out[folder]=result
(B/'data-derivation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
