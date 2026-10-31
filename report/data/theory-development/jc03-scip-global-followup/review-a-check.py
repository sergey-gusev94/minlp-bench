"""Independent review A checks; writes only reviewer evidence."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json,hashlib,contextlib,io,random,time
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import diagnostic as d
import cached as c
import validate as v
import tolerant_envelope as te

def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check_hashes():
 m=json.loads((P/'candidate-manifest.json').read_text())
 assert sh(P/'candidate-manifest.json')=='26907e4d5bcc0f2b2d2ab76835cb90e0b68c59faa857cd94ab4430815477bcf9'
 for name,h in m['files'].items():assert sh(P/name)==h,name
 return len(m['files'])

def sgn(x):return (x>0)-(x<0)
def sqrt_bounds(x,bits=400):
 k=isqrt((x.numerator<<(2*bits))//x.denominator)
 return F(k,1<<bits),F(k+1,1<<bits)
def radical_sign(a,b,D,cc,E):
 lo=hi=a
 for w,x in [(b,D),(cc,E)]:
  if not w or not x:continue
  l,h=sqrt_bounds(x)
  lo+=min(w*l,w*h);hi+=max(w*l,w*h)
 if lo>0:return 1
 if hi<0:return -1
 # Exact zero is recognized by the independent rational-square special case.
 dd=isqrt(D.numerator);de=isqrt(D.denominator);ee=isqrt(E.numerator);ef=isqrt(E.denominator)
 if dd*dd==D.numerator and de*de==D.denominator and ee*ee==E.numerator and ef*ef==E.denominator:return sgn(a+b*F(dd,de)+cc*F(ee,ef))
 if D==E and b+cc==0:return sgn(a)
 return None

def read_raw(name):
 out={};pt=None
 for line in (P/'inputs/logs'/f'{name}.log').read_text().splitlines():
  s=line.split('\t')
  if s[0]=='POINT':pt={'vars':{},'sq':{},'edge':{}};out[int(s[1])]=pt
  elif s[0]=='VAR':pt['vars'][int(s[1])]=(s[2],int(s[3]),F(float.fromhex(s[4])),F(float.fromhex(s[5])),F(float.fromhex(s[6])))
  elif s[0] in ('SQUARE','PRODUCT'):
   i,j,q,pos,neg=map(int,s[1:6]);z=(q,pos,neg,F(float.fromhex(s[6])))
   pt['sq' if s[0]=='SQUARE' else 'edge'][i if s[0]=='SQUARE' else tuple(sorted((i,j)))]=z
 return out

def literal_data(q,flipped):
 p=1-q.p if flipped else q.p;u=1-2*q.p+q.u if flipped else q.u
 ls=[]
 for i,(m,Q,V) in enumerate(q.leaves):
  z=m-V if flipped else V
  ls.extend([(i,False,m if q.constant else m-z,z,Q),(i,True,1-m if q.constant else 1-p-m+z,p-z,1-2*m+Q)])
 return p,u,ls

def independent_min(book,p,u,ls,constant):
 # Derive an exact clipped minimum from active coupling subsets and their legal
 # intervals, independently of the candidate fixed clipping code.
 rr=F(1) if constant else 1-2*p+u;rs=p if constant else p-u
 A=book.a*rr-2*book.b*rs+book.c*u;B=-2*book.a*rr+2*book.b*rs;C=book.a*rr
 lines=[None if l is None else (dd*l[4],ee*l[2],ff*l[3]-ee*l[2]) for (dd,ee,ff),l in zip(book.roles,ls)]
 best=None
 for mask in range(16):
  left=F(0);right=F(1);a,b,cc=A,B,C;legal=True
  for j,z in enumerate(lines):
   active=bool(mask&(1<<j))
   if z is None:
    if active:legal=False;break
    continue
   den,inter,slope=z
   # active means L<=0, inactive L>=0; intersect exact halfspaces.
   sign=1 if active else -1;vv=sign*inter;kk=sign*slope
   if kk>0:right=min(right,-vv/kk)
   elif kk<0:left=max(left,-vv/kk)
   elif vv>0:legal=False;break
   if active:a-=slope*slope/den;b-=2*inter*slope/den;cc-=inter*inter/den
  if not legal or left>right:continue
  xs=[left,right]
  if a>0 and left<=-b/(2*a)<=right:xs.append(-b/(2*a))
  val=min((a*x+b)*x+cc for x in xs)
  best=val if best is None else min(best,val)
 assert best is not None
 return best

def main():
 started=time.monotonic();e={'manifest_files_before':check_hashes()};rng=random.Random(834216)
 # Exact interval crosscheck of independent radical signs.
 checked=0;zero_unresolved=0
 for _ in range(2000):
  a,b,cc=(F(rng.randrange(-50,51),rng.randrange(1,15)) for j in range(3));D,E=(F(rng.randrange(0,40),rng.randrange(1,12)) for j in range(2))
  expected=radical_sign(a,b,D,cc,E)
  if expected is None:zero_unresolved+=1;continue
  assert d.sign_two(a,b,D,cc,E)==expected;checked+=1
 e['independent_radical_interval_signs']=checked;e['unresolved_interval_zeros']=zero_unresolved
 qs=json.loads((P/'queries.json').read_text());raw={name:read_raw(name) for name in {q['name'] for q in qs}}
 # Authenticate every exact normalized query independently from unmodified logs.
 norm_checks=0
 census={r['name']:r for r in json.loads((P/'inputs/source-gate/strict-native-census.json').read_text())['instances']}
 for name in raw:assert sh(P/'inputs/logs'/f'{name}.log')==census[name]['log_sha256']
 for qr in qs:
  pt=raw[qr['name']][qr['point']];vs=pt['vars'];center=qr['center']
  _,typ,l,h,m=vs[center];Q=m if typ==0 else pt['sq'][center][3];p=(m-l)/(h-l);u=(Q-2*l*m+l*l)/(h-l)**2
  assert str(p)==qr['p'] and str(u)==qr['u'];assert p*p<=u or qr['mode']=='tolerant'
  eligible=[]
  for (a,b),z in sorted(pt['edge'].items()):
   if center not in (a,b) or z[0]<0 or min(z[1:3])<=0:continue
   i=b if a==center else a
   if i==center:continue
   _,itype,ll,hh,mean=vs[i]
   if abs(ll)>=10**20 or abs(hh)>=10**20 or ll>=hh:continue
   if itype!=0 and not(i in pt['sq'] and pt['sq'][i][0]>=0 and pt['sq'][i][1]>0):continue
   square=mean if itype==0 else pt['sq'][i][3];mm=(mean-ll)/(hh-ll);qq=(square-2*ll*mean+ll*ll)/(hh-ll)**2;vv=(z[3]-l*mean-ll*m+l*ll)/((h-l)*(hh-ll));eligible.append((i,mm,qq,vv))
  eligible=eligible[:64];tol=F(qr['screen_tolerance']);slacks=[];selected=[]
  for i,mm,qq,vv in eligible:
   s={'scalar':min(u-p*p,qq-mm*mm),'edge':min(vv,p-vv,mm-vv,1-p-mm+vv),'covariance':(u-p*p)*(qq-mm*mm)-(vv-p*mm)**2}
   if all(x>=-tol for x in s.values()):selected.append([i,str(mm),str(qq),str(vv)]);slacks.append({k:str(z) for k,z in s.items()})
  assert selected==qr['leaves'] and slacks==qr['slacks'];norm_checks+=1
 e['independent_query_authentication']=norm_checks
 # Complete replay of every primary case; check each saved row independently.
 rs=json.loads((P/'results.json').read_text())['results'];status_counts={};row_checks=0
 for r in rs:
  qr=qs[r['query_id']];book=c.form(r['thresholds']);q=d.Query(qr['p'],qr['u'],tuple(tuple(l[1:]) for l in qr['leaves']),r['constant']);target=q.center_flip() if r['flipped'] else q
  cut=d.separate(book,target,True,False)
  assert (cut is None)==(r['status']=='COMPLETE_NO_NEGATIVE_IN_TESTED_FAMILY')
  status_counts[r['status']]=status_counts.get(r['status'],0)+1
  if cut is None:continue
  assignment=tuple(None if l is None else d.Literal(l['leaf_index'],l['complement'],F(l['A']),F(l['B']),F(l['D'])) for l in r['assignments'])
  saved=d.Cut(F(r['alpha']),F(r['beta']),assignment,tuple(map(F,r['gamma'])),r['flipped'],r['constant']);row=v.independent_row(book,saved)
  assert {k:str(z) for k,z in row.items() if z}==r['row'];value=v.row_value(row,q);assert value==F(r['value'])<0
  assert sum(abs(z) for z in row.values())==F(r['monomial_L1']);assert -value/F(r['monomial_L1'])==F(r['relative_reserve'])
  for k,z in row.items():assert not(k=='u' or k.startswith('Q')) or z>=0
  positive=all(l is None or l.Q>0 for l in assignment)
  if positive:
   p,u,_=literal_data(q,r['flipped']);ls=[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in assignment]
   assert independent_min(book,p,u,ls,q.constant)==value
  row_checks+=1
 e['full_primary_replay']={'cases':len(rs),'statuses':status_counts,'independent_rows':row_checks}
 # Fresh independent exhaustive positive-square fixtures, all four forms/hubs.
 checks=0;embeddings=0
 for it in range(12):
  n=1 if it<8 else 2
  p=F(rng.randrange(-3,10),8);u=F(rng.randrange(-3,14),8)
  leaves=tuple((F(rng.randrange(0,9),8),F(rng.randrange(9,18),8),F(rng.randrange(-3,14),8)) for j in range(n))
  for th,constant,flip in product(c.MENU,(False,True),(False,True)):
   book=c.form(th);q=d.Query(p,u,leaves,constant);pp,uu,ls=literal_data(q,flip)
   best=min(independent_min(book,pp,uu,a,constant) for a in product([None]+ls,repeat=4));embeddings+=(len(ls)+1)**4
   target=q.center_flip() if flip else q;cut=d.separate(book,target,True,False);assert (cut is not None)==(best<0)
   enum_best=min(independent_min(book,pp,uu,[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in a],constant) for a in te.assignments(book,target));assert enum_best==best
   checks+=1
 e['fresh_exhaustive']={'configurations':checks,'assignments':embeddings}
 # Replay provided full witness/fixture tests with only their final output write
 # captured in memory, so no bound artifact is changed.
 old=Path.write_text;captured={}
 def capture(self,s,*args,**kwargs):
  assert self==P/'validation.json';captured[str(self)]=json.loads(s);return len(s)
 Path.write_text=capture
 try:
  with contextlib.redirect_stdout(io.StringIO()):v.main()
 finally:Path.write_text=old
 replay=captured[str(P/'validation.json')];saved_validation=json.loads((P/'validation.json').read_text());assert replay['counts']==saved_validation['counts'];assert replay['witness']==saved_validation['witness'];assert replay['certificate_replay']==saved_validation['certificate_replay'];e['author_validation_replay']={'counts':replay['counts'],'witness':replay['witness'],'certificate':replay['certificate_replay']}
 # Independently recompute graph correction arithmetic for every retained row.
 allrows=[r for r in rs if r['status'].startswith('NEGATIVE')]
 hist=json.loads((P/'historical-repriced.json').read_text())['records'];supp=json.loads((P/'tolerant-envelope-results.json').read_text())['records'];allrows+=hist+[b for r in supp for b in r['best_by_support'].values()]
 probes=0
 for r in allrows:
  ph=r['physical'];row={k:F(z) for k,z in ph['row'].items()};probe=ph['binary64_graph_rounding_probe']
  assert ph['export_authority'] is False
  if probe.get('status')=='REFUSED':continue
  coeff={k:F(float.fromhex(z)) for k,z in probe['coefficients'].items()};bounds={k:tuple(map(F,z)) for k,z in ph['graph_bounds'].items()}
  delta=sum(min((coeff[k]-z)*bounds[k][0],(coeff[k]-z)*bounds[k][1]) for k,z in row.items() if k!='None')
  assert delta==F(probe['delta']);assert F(float.fromhex(probe['rhs']))<=-row.get('None',F(0))+delta;assert probe['solver_tolerance_checked'] is False;probes+=1
 e['independent_graph_rounding_corrections']=probes
 e['historical_rows']=len(hist);e['supplementary_statuses']={status:sum(r['status']==status for r in supp) for status in {r['status'] for r in supp}}
 before=json.loads((P/'frozen-before.json').read_text());oldpacket=P.parent/'release-87540072';assert all(sh(oldpacket/name)==h for name,h in before.items());e['frozen_packet_hashes']=len(before)
 e['manifest_files_after']=check_hashes();e['elapsed_s']=time.monotonic()-started;e['status']='PASS'
 (P/'review-a-evidence.json').write_text(json.dumps(e,indent=2,sort_keys=True)+'\n')
 print(json.dumps({k:e[k] for k in ['status','manifest_files_after','independent_query_authentication','full_primary_replay','fresh_exhaustive','independent_graph_rounding_corrections','elapsed_s']},indent=2))
if __name__=='__main__':main()
