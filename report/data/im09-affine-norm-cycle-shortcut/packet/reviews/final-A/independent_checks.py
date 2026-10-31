"""New stdlib independent frozen-source authentication and tiny exact checks."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import hashlib,json,sys
P=Path(__file__).resolve().parents[2]
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'sandbox/checks'))
from exact_check import admit,value,uniform,sqrtcmp
from run_checks import original,enc

def objectid(kind,data):return hashlib.sha1(kind.encode()+b' '+str(len(data)).encode()+b'\0'+data).hexdigest()
def treeid(tree):
    rows=[]
    for name,v in tree.items():
        if isinstance(v,dict):mode='40000';oid=treeid(v)
        else:mode,oid=v
        key=name.encode()+(b'/' if mode=='40000' else b'')
        rows.append((key,mode.encode()+b' '+name.encode()+b'\0'+bytes.fromhex(oid)))
    return objectid('tree',b''.join(b for _,b in sorted(rows)))
checks=0
for solver,expected in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
    root=P/'inputs/source'/solver;commit=(root/'commit.txt').read_bytes()
    if objectid('commit',commit)!=expected:raise ValueError('commit object mismatch')
    tree={};flat={}
    for line in (root/'tree.txt').read_text().splitlines():
        info,path=line.split('\t',1);mode,kind,oid=info.split(' ');parts=path.split('/');node=tree
        for name in parts[:-1]:node=node.setdefault(name,{})
        node[parts[-1]]=(mode,oid);flat[path]=(kind,oid)
    actual=treeid(tree);wanted=commit.decode().splitlines()[0].split()[1]
    if actual!=wanted:raise ValueError(('tree root mismatch',solver,actual,wanted))
    for x in json.loads((P/'inputs/source-index.json').read_text()):
        if not x.get('path','').startswith('inputs/source/'+solver+'/'):continue
        path=x['path'].split('inputs/source/'+solver+'/',1)[1];data=(P/x['path']).read_bytes()
        if flat[path]!=('blob',objectid('blob',data)) or hashlib.sha256(data).hexdigest()!=x['sha256']:raise ValueError('source blob/tree mismatch')
        checks+=1
print('PASS authenticated exact commit objects, reconstructed complete root trees, selected tree/blob/SHA256 identities:',checks)

def ge(d,X,Y):
    # Separate sign-guarded formula; no call to production sign comparator.
    if d==0:return X>=Y
    if d>0:
        z=Y-X-d*d
        return z<=0 or z*z<=4*d*d*X
    t=-d;z=X-Y-t*t
    return z>=0 and z*z>=4*t*t*Y

def sign(d,X,Y):return int(ge(d,X,Y))-int(ge(-d,Y,X))
N=0
for d in [Q(k,3) for k in range(-9,10)]:
 for X in [Q(k,5) for k in range(13)]:
  for Y in [Q(k,7) for k in range(15)]:
   if sign(d,X,Y)!=sqrtcmp(d,X,Y):raise ValueError(('radical sign',d,X,Y))
   N+=1
print('PASS independent sign-guard comparator cross-checks:',N)
# Different energy/count scales, odd cycles, both parities/senses and all budgets on tiny fixtures.
N=0;sources=[]
for n in (3,5):
 for parity in (0,1):
  for sense in ('min','max'):
   for g in (Q(1,2),Q(3,2),Q(7,3)):
    for b in (Q(-7,8),Q(-1),Q(0),Q(5,3)):
     s=original(n,parity,b,sense=sense,offset=Q(-11,7));# Change only original binary square coefficients.
     # Original builder emits D*D terms in energy and mixed terms separately.
     for term in s['rows'][0]['lhs']:
      ids,ab=term
      if ids and all(i<n for i in ids):term[1]=enc(Q(*ab)*(g+Q(1,4))/Q(5,4))
     # Constant terms from a negative-preference square also participate. Distinguish offset first term.
     for term in s['rows'][0]['lhs'][1:]:
      ids,ab=term
      if not ids:term[1]=enc(Q(*ab)*(g+Q(1,4))/Q(5,4))
     s['parameters']['g']=enc(g);f=admit(s,Q(12));sources.append(s)
     counts=list(range(parity,n+1,2));j=parity+2
     for beta in [Q(k,4) for k in range(-1,49)]:
      active=[k for k in counts if g*k<=beta]
      if not active:
       if value(f,beta-Q(11,7))['status']!='infeasible':raise ValueError('missed infeasible')
      else:
       U=lambda k:(beta-g*k)*(n-k)
       ok=all(ge(b*(k-parity),U(parity),U(k)) for k in active)
       try:r=value(f,beta-Q(11,7));accepted=True
       except ValueError:accepted=False
       if accepted!=ok:raise ValueError(('query/full enum mismatch',n,parity,sense,g,b,beta))
      N+=1
print('PASS odd-cycle/fractional-g complete-source tiny query checks:',N)
(R/'independent-originals.json').write_text(json.dumps(sources,indent=2)+'\n')
print('No native, archive, solver or project programs imported; no external source bytes accessed.')
