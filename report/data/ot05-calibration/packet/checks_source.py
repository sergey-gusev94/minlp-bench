"""Independent literal-source audit using fixed explicit indices, not saved checker inference."""
from pathlib import Path
import xml.etree.ElementTree as ET
from fractions import Fraction as Q
import hashlib,json,copy
P=Path.cwd(); b=(P/'inputs/original/optcdeg2.osil').read_bytes(); root=ET.fromstring(b)
ns='{os.optimizationservices.org}'
def tag(e):return e.tag.removeprefix(ns)
D=root.find(ns+'instanceData'); N=50000
Y=list(range(50001,100002)); V=list(range(100002,150002))+[49999]; U=list(range(49999))+[50000]
def audit(d):
 assert [tag(x) for x in d]==['variables','objectives','constraints','linearConstraintCoefficients','quadraticCoefficients']
 vs=d.find(ns+'variables');cs=d.find(ns+'constraints');ob=d.find(ns+'objectives');lc=d.find(ns+'linearConstraintCoefficients');qu=d.find(ns+'quadraticCoefficients')
 assert len(vs)==int(vs.get('numberOfVariables'))==150002
 assert len(cs)==int(cs.get('numberOfConstraints'))==100000
 assert len(ob)==1 and len(ob[0])==0 and ob[0].get('maxOrMin')=='min' and ob[0].get('constant','0')=='0' and ob[0].get('numberOfObjCoef')=='0'
 assert set(ob[0].attrib)<= {'name','maxOrMin','constant','numberOfObjCoef'}
 assert set(U+Y+V)==set(range(len(vs))) and len(U+Y+V)==len(vs)
 expected={j:('-INF','INF') for j in Y}; expected[Y[0]]=('10','10')
 expected.update({j:('-1','INF') for j in V});expected[V[0]]=expected[V[-1]]=('0','0');expected.update({j:('-.2','.2') for j in U})
 for j,x in enumerate(vs):
  assert tag(x)=='var' and len(x)==0 and x.get('type','C')=='C' and set(x.attrib)<= {'name','lb','ub','type'}
  assert (x.get('lb','0'),x.get('ub','INF'))==expected[j]
 for x in cs:assert tag(x)=='con' and set(x.attrib)<= {'name','lb','ub','constant'} and x.get('lb')==x.get('ub')=='0' and x.get('constant','0')=='0' and len(x)==0
 def vector(e,integer=False):
  out=[]
  for x in e:
   assert tag(x)=='el' and set(x.attrib)<= {'mult','incr'} and len(x)==0
   m=int(x.get('mult','1'));assert m>0
   base=Q(x.text);inc=Q(x.get('incr','0'))
   out.extend(base+i*inc for i in range(m))
  if integer: assert all(v.denominator==1 for v in out);return [int(v) for v in out]
  return out
 assert [tag(x) for x in lc]==['start','colIdx','value']
 starts=vector(lc[0],True); cols=vector(lc[1],True); vals=vector(lc[2]);assert len(starts)==100001 and starts[0]==0 and starts[-1]==len(cols)==len(vals)==int(lc.get('numberOfValues'))==350000
 for i in range(2*N):
  lo,hi=starts[i:i+2];assert lo<=hi
  actual=list(zip(cols[lo:hi],vals[lo:hi]));assert len(dict(actual))==len(actual)
  if i<N:t=i; want={Y[t]:Q(-1),Y[t+1]:Q(1),V[t]:-Q(1,2500)}
  else:t=i-N;want={V[t]:Q(-1),V[t+1]:Q(1),U[t]:-Q(1,2500),Y[t]:Q(1,125000)}
  assert dict(actual)==want
 wantq={(-1,j,j):Q(1,5000) for j in Y};wantq.update({(N+t,V[t],V[t]):Q(1,12500) for t in range(N)})
 assert len(qu)==int(qu.get('numberOfQuadraticTerms'))==len(wantq)
 seen=set()
 for x in qu:
  assert tag(x)=='qTerm' and set(x.attrib)=={'idx','idxOne','idxTwo','coef'} and len(x)==0
  k=tuple(int(x.get(a)) for a in ['idx','idxOne','idxTwo']);assert k not in seen;seen.add(k);assert k in wantq and Q(x.get('coef'))==wantq[k]
 return True
audit(D)
# Mutate and restore one small element each; do not copy the entire large tree.
mutations=[]
def reject(label,edit,restore):
 edit()
 try:audit(D)
 except AssertionError: mutations.append(label)
 else:raise AssertionError('accepted '+label)
 finally:restore()
obj=D.find(ns+'objectives')[0];reject('stale objective sense',lambda:obj.set('maxOrMin','max'),lambda:obj.set('maxOrMin','min'))
qu=D.find(ns+'quadraticCoefficients');x=qu[-1];old=x.get('coef');reject('wrong dynamic coefficient',lambda:x.set('coef','8.1e-5'),lambda:x.set('coef',old))
x=qu[N];old=x.get('coef');reject('omitted terminal objective term',lambda:x.set('coef','0'),lambda:x.set('coef',old))
x=qu[0];old=x.get('idxOne');reject('wrong variable map',lambda:x.set('idxOne','50002'),lambda:x.set('idxOne',old))
cs=D.find(ns+'constraints');extra=ET.Element(ns+'con',lb='0',ub='0');reject('extra original row',lambda:cs.append(extra),lambda:cs.remove(extra))
extra=ET.Element(ns+'nonlinearExpressions');reject('extra nonlinear section',lambda:D.append(extra),lambda:D.remove(extra))
out=dict(source_sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),candidate_original_count=1,N=N,variables=150002,rows=100000,linear_terms=350000,quadratic_terms=100001,sections=[tag(x) for x in D],map=dict(y='50001+t (0<=t<=N)',v='100002+t (t<N), 49999 (t=N)',u='t (t<N-1), 50000 (t=N-1)'),result='complete literal exact-decimal audit passed',rejected_mutations=mutations,native_authority=False,historical_byte_identity_established=False)
Path('checks').mkdir(exist_ok=True);Path('checks/source-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
