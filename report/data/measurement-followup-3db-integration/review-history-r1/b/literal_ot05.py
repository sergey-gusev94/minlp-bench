from pathlib import Path
import gzip,xml.etree.ElementTree as E,json,hashlib
from fractions import Fraction as Q
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent
raw=gzip.decompress((R/'report/data/ot05-calibration/packet/inputs/original/optcdeg2.osil.gz').read_bytes());assert len(raw)==23167624 and hashlib.sha256(raw).hexdigest()=='6a9bcd91abdbe1b226b5e25aa2c7c61d82eea730e56b80506e186b2f64529ef9'
root=E.fromstring(raw);ns='{os.optimizationservices.org}';d=root.find(ns+'instanceData');assert [x.tag[len(ns):] for x in d]==['variables','objectives','constraints','linearConstraintCoefficients','quadraticCoefficients']
N=50000;Y=lambda t:50001+t;V=lambda t:100002+t if t<N else 49999;U=lambda t:t if t<N-1 else 50000
variables=list(d.find(ns+'variables'));assert len(variables)==150002 and sorted([Y(t) for t in range(N+1)]+[V(t) for t in range(N+1)]+[U(t) for t in range(N)])==list(range(150002))
for t in range(N+1):
 v=variables[Y(t)].attrib; assert v.get('type','C')=='C';assert v.get('lb','0')==('-INF' if t else '10') and v.get('ub','INF')==('INF' if t else '10')
 v=variables[V(t)].attrib;assert v.get('type','C')=='C';assert Q(v.get('lb','0'))==(0 if t in (0,N) else -1) and v.get('ub','INF')==('0' if t in (0,N) else 'INF')
 if t<N:
  v=variables[U(t)].attrib;assert v.get('type','C')=='C' and Q(v['lb'])==-Q(1,5) and Q(v['ub'])==Q(1,5)
obj=list(d.find(ns+'objectives'));assert len(obj)==1 and obj[0].attrib=={'maxOrMin':'min','name':'defObj_objvar','numberOfObjCoef':'0'} and len(obj[0])==0
con=list(d.find(ns+'constraints'));assert len(con)==100000 and all(Q(v.get('lb','0'))==Q(v.get('ub','0'))==0 for v in con)
lc=d.find(ns+'linearConstraintCoefficients')
def expand(tag,typ):
 arr=[]
 for x in lc.find(ns+tag):
  val=typ(x.text);arr.extend(val+j*typ(x.get('incr','0')) for j in range(int(x.get('mult','1'))))
 return arr
starts=expand('start',int);idx=expand('colIdx',int);val=expand('value',Q);assert len(starts)==100001 and len(idx)==len(val)==350000 and starts[-1]==350000
for t in range(N):
 for row,terms in [(t,{Y(t):Q(-1),Y(t+1):Q(1),V(t):-Q(1,2500)}),(N+t,{V(t):Q(-1),V(t+1):Q(1),U(t):-Q(1,2500),Y(t):Q(1,125000)})]:
  actual={idx[k]:val[k] for k in range(starts[row],starts[row+1])};assert len(actual)==starts[row+1]-starts[row] and actual==terms
quad=list(d.find(ns+'quadraticCoefficients'));actual={}
for z in quad:
 key=int(z.get('idx')),int(z.get('idxOne')),int(z.get('idxTwo'));assert key not in actual;actual[key]=Q(z.get('coef'))
expected={(-1,Y(t),Y(t)):Q(1,5000) for t in range(N+1)};expected.update({(N+t,V(t),V(t)):Q(1,12500) for t in range(N)})
assert actual==expected
out={'status':'PASS','source_sha256':hashlib.sha256(raw).hexdigest(),'variables':150002,'linear_terms':350000,'quadratic_terms':100001,'all_row_objective_domain_and_index_coefficients_matched':True};(B/'literal-ot05.json').write_text(json.dumps(out,indent=2));print(out)
