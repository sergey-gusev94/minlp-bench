"""Reviewer B independent numerical/source checks. No solver imports or writes outside reviews/b."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,subprocess
p=Path(__file__).resolve().parents[2]
r=p/'reviews/b'
def require(test,why):
    if not test:raise RuntimeError(why)
source=[]
for rec in json.loads((p/'inputs-manifest.json').read_text()):
    copied=(p/rec['path']).read_bytes()
    if 'git_commit' in rec:
        repo,commit,rel=rec['origin'].split(':',2)
        raw=subprocess.check_output(['git','-C',repo,'show',commit+':'+rel])
        blob=subprocess.check_output(['git','-C',repo,'rev-parse',commit+':'+rel],text=True).strip()
        require(blob==rec['git_blob'],'Git blob mismatch '+rec['path'])
        require(raw==copied,'frozen Git bytes mismatch '+rec['path'])
        source.append(dict(path=rec['path'],authority='immutable Git '+commit,match=True))
    elif rec['path'].startswith(('inputs/nl/','inputs/notes/','inputs/baseline/')):
        raw=Path(rec['origin']).read_bytes()
        require(raw==copied,'source bytes changed '+rec['path'])
        source.append(dict(path=rec['path'],authority=rec['origin'],match=True))

h=json.loads((r/'rerun-01/hulls.json').read_text())
def rational_pair(pair):return tuple(map(Q,pair))
for root in h['root_receipts']:
    coeff=list(map(Q,root['coeff']));target=Q(root['target']);lo=Q(root['lo']);hi=Q(root['hi'])
    require(0<=lo<=hi and target>=0 and coeff[0]==0 and all(x>=0 for x in coeff) and any(coeff[1:]),'root hypotheses')
    evaluate=lambda x:sum(a*x**j for j,a in enumerate(coeff))
    require(evaluate(lo)<=target<=evaluate(hi),'root sign')

# An independent fixed dyadic-lattice root implementation at 192 bits. It
# searches integer lattice coordinates; it does not use producer functions.
D=1<<192
calls=0
def root(coeff,target):
    global calls
    calls+=1
    target=Q(target)
    evaluate=lambda m:sum(a*Q(m,D)**j for j,a in enumerate(coeff))
    left,right=0,D
    while evaluate(right)<target:right*=2
    while right-left>1:
        middle=(left+right)//2
        if evaluate(middle)<=target:left=middle
        else:right=middle
    lo,hi=Q(left,D),Q(right,D)
    require(sum(a*lo**j for j,a in enumerate(coeff))<=target<=sum(a*hi**j for j,a in enumerate(coeff)),'independent root')
    return lo,hi

dec=json.loads((r/'rerun-01/decoded-nl.json').read_text())
a=[Q(x) for x in dec['chakra']['admission']['a']];delta=Q(dec['chakra']['admission']['delta'])
def production(x,at):
    zl,zu=root([Q(0),Q(0),Q(0),Q(0),Q(1)],x)
    return at*zl**3,at*zu**3
def F(x,t):
    l,u=production(x,a[t]);return delta*x+l,delta*x+u
def inverse(s,t):
    zl,zu=root([Q(0),Q(0),Q(0),a[t],delta],s)
    return zl**4,zu**4
def endpoint(y,at):
    zl,zu=root([Q(0),Q(0),Q(0),Q(1)],y/at)
    return zl**4,zu**4
initial=endpoint(Q(dec['chakra']['admission']['initial_production']),a[0])
terminal=endpoint(Q(dec['chakra']['admission']['terminal_production']),a[-1])
lower=[max(Q(1),endpoint(Q(1),at)[0]) for at in a]
R=[initial]
for t in range(20):R.append((lower[t+1],F(R[t][1],t)[1]-1))
B=R[:];B[20]=terminal
for t in range(19,-1,-1):B[t]=(max(R[t][0],inverse(B[t+1][0]+1,t)[0]),R[t][1])
for t,outer in enumerate(h['state_outer']):
    lo,hi=map(Q,outer);require(lo<=B[t][0]<=B[t][1]<=hi,'state outer containment '+str(t))
for t,outer in enumerate(h['control_outer']):
    lo,hi=map(Q,outer)
    wantlo=max(Q(1),F(B[t][0],t)[0]-B[t+1][1]);wanthi=F(B[t][1],t)[1]-B[t+1][0]
    require(lo<=wantlo<=wanthi<=hi,'control outer containment '+str(t))
for t,outer in enumerate(h['production_outer']):
    lo,hi=map(Q,outer)
    if t in (0,20):
        want=Q(dec['chakra']['admission']['initial_production' if t==0 else 'terminal_production'])
        require(lo==want==hi,'fixed production')
    else:
        wantlo=max(Q(1),production(B[t][0],a[t])[0]);wanthi=production(B[t][1],a[t])[1]
        require(lo<=wantlo<=wanthi<=hi,'production outer containment '+str(t))

# Reconstruct an actual implicit-real witness from the ORIGINAL capital-start
# tokens, not the producer witness array. Endpoint roots are shared symbols.
starts=dec['chakra']['model']['starts']
cap=[initial]+[(Q(starts[str(t)]),Q(starts[str(t)])) for t in range(1,20)]+[terminal]
minc=None
for t,(lo,hi) in enumerate(cap):
    require(lo>=1,'state domain')
    yl,yu=production(lo,a[t])[0],production(hi,a[t])[1]
    require(yl>1,'production domain')
    if t<20:
        cl=F(lo,t)[0]-cap[t+1][1];cu=F(hi,t)[1]-cap[t+1][0]
        require(cl>1,'control domain')
        minc=cl if minc is None else min(minc,cl)
        reported=tuple(map(Q,h['constructive_witness']['controls'][t]))
        require(reported[0]<=cl<=cu<=reported[1],'reported witness control encloses independently reconstructed value')

# All four scientific JSON results must exactly reproduce the author's final run.
reproduction={}
for name in ['decoded-nl.json','hulls.json','exact-checks.json','baseline-observations.json']:
    same=(r/'rerun-01'/name).read_bytes()==(p/'checks/run-05'/name).read_bytes()
    require(same,'scientific replay differs '+name);reproduction[name]=same

res=dict(source_correspondence=source,root_receipts_checked=len(h['root_receipts']),independent_root_calls=calls,independent_precision=192,state_control_production_outer_containment=True,strict_implicit_witness=True,minimum_control_lower=str(minc),scientific_reproduction=reproduction,authority='independent exact rational checks on sealed Chakra stored-coefficient real model only; no native qualification or speed')
(r/'independent-checks.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items() if k!='source_correspondence'},indent=2))
