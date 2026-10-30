from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib,itertools,importlib.util
from kernel import *
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'antecedents/research-20260922/benchmark-observations/code/review_nuclear'))
import parse,kchk
# Execute captured historical structure checker on captured exact source, never mutable cache.
def load(name):
    # Historical parser hardcodes its input path; replace only ET.parse input, preserve its implementation.
    original=parse.ET.parse
    try:
        parse.ET.parse=lambda path:original(P/'inputs/osil'/Path(path).name)
        return original_load(name)
    finally:parse.ET.parse=original
original_load=parse.load
kchk.ns.load=load
certs=json.loads((P/'antecedents/research-20260922/benchmark-observations/nuclear_cw_bounds.json').read_text())
results=[]
for r in certs:
    name=r['name'];rep,info,S=kchk.check(name)
    source_guards(rep,info)
    N=S['N'];G=[[S['G'].get((i,j),F(0)) for j in range(N)] for i in range(N)]
    def reach(transpose=False):
        seen={0};stack=[0]
        while stack:
            i=stack.pop()
            for j in range(N):
                if (G[j][i] if transpose else G[i][j])>0 and j not in seen:seen.add(j);stack.append(j)
        return len(seen)==N
    assert reach() and reach(True)
    V=[S['Vw'][i] for i in range(N)];c=[S['peak'][i,S['T']-1] for i in range(N)];h=[info['KF']]*N
    cw_value=cw(G,h,list(map(F,r['w'])))
    peak_value,iterations=ratio(G,h,list(map(F,r['y'])),V,c)
    assert cw_value==F(r['bound_lamT_exact']) and peak_value==F(r['bound_peak_exact'])
    bound=min(cw_value,peak_value);assert bound==F(r['best_bound_exact'])
    rounded=F(math.ceil(bound*10**6),10**6)
    ok,proof=peak_check(G,h,list(map(F,r['y'])),V,c,F(math.ceil(peak_value*10**6),10**6));assert ok
    assert F(upper_float(bound))>=bound
    results.append(dict(name=name,N=N,T=S['T'],family=info['fam'],alpha=str(rep['alpha'][0]),KF=str(info['KF']),V=sorted(set(map(str,V))),c=sorted(set(map(str,c))),max_age=info.get('max_age'),cw=str(cw_value),peak=str(peak_value),best=str(bound),upper_six=str(rounded),iterations=iterations,single_check=proof,max_G_rowsum=str(max(map(sum,G))),native_authority=False))
# Exhaustive small-box vertex oracle tests stable kernel, ties, negative scores, nonuniform caps.
for V in [[F(1)]*3,[F(1),F(2),F(3)]]:
 for c in [[F(1)]*3,[F(1,2),F(2,3),F(3,4)]]:
  for d in itertools.product(map(F,[-2,0,3]),repeat=3):
   vertices=[]
   for free in range(3):
    others=[j for j in range(3) if j!=free]
    for bits in itertools.product([0,1],repeat=2):
     p=[F(0)]*3
     for j,b in zip(others,bits):p[j]=b*c[j]
     p[free]=(1-sum(V[j]*p[j] for j in others))/V[free]
     if 0<=p[free]<=c[free]:vertices.append(sum(d[j]*p[j] for j in range(3)))
   assert knapsack(d,V,c)[0]==max(vertices)
   assert knapsack(d,V,c,False)[0]==min(vertices)
G=[[F(1),F(0)],[F(0),F(2)]];h=V=c=[F(1),F(1)]
assert not peak_check(G,h,[F(1),F(0)],V,c,F(3))[0] # zero denominator
assert peak_check(G,h,[F(1),F(1)],V,c,F(2))[0]
assert not peak_check(G,h,[F(1),F(1)],V,c,F(3,2))[0]
try:knapsack([F(1)],[F(1)],[F(1,2)])
except ValueError:pass
else:raise AssertionError('empty P accepted')
# Vacuous historical max epigraph counterexample: nu can always grow.
lam=F(100);nu=F(100);forms=[F(1),F(2)];assert lam<=nu and all(nu>=f for f in forms) and lam>max(forms)
assert dual_floor([F(1)],[[F(-1)]],F(1),[F(0)],[F(1)],[F(2)])==1
try:source_guards(dict(burn_all=True,alpha=[F(1)],phi_lb=[F(0)],k_lb=[F(1)],lam_lb=[F(0)],T=2),dict(KF=F(1),fam='F2'))
except AssertionError:pass
else:raise AssertionError('zero-burn F2 cycle accepted')
out=dict(status='PASS',historical_certificates_exact=18,knapsack_vertex_cases=108,fixtures='zero denominator, optimistic beta, empty P, outward export, vacuous auxiliary, weak duality',results=results)
(P/'checks.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS: 18 exact historical certificates; 108 knapsack cases; numerical and authority fixtures')
