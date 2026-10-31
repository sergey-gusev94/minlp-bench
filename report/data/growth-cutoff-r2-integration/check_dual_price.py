"""Independent offline arithmetic for a proposed, not native, dual cap."""
from pathlib import Path
from fractions import Fraction as F
import ast,hashlib,json,math
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
source=B/'diagnostics/ot02-root-cap/certificates/scip.json'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='33549cfe7018df2228bfb9a704186005d4ebb7bdc43d205ab63122d51c58340e'
doc=json.loads(source.read_text());m=doc['source_map'];n=m['N'];K=F(m['K'])
V={int(i):F(v) for i,v in m['V'].items()};c={int(i):F(v) for i,v in m['c'].items()}
G={ast.literal_eval(ij):F(v) for ij,v in m['G'].items()}
A={j:sum((V[i]*K*g for (i,k),g in G.items() if k==j),F(0)) for j in range(n)}
assert all(V[i]>0 and c[i]>=0 and A[i]>=0 for i in range(n))
remaining=F(1);opt=F(0);point={i:F(0) for i in range(n)};pivot=None
for j in sorted(range(n),key=lambda j:(-A[j]/V[j],j)):
    take=min(c[j],remaining/V[j]);point[j]=take;opt+=A[j]*take;remaining-=V[j]*take
    if remaining==0:pivot=j;break
assert remaining==0 and opt==F(doc['caps']['automatic_normalization'])
price=A[pivot]/V[pivot];nearest=float(price)
proposals=[F(0),F(-1),F(1),F(nearest),F(math.nextafter(nearest,-math.inf)),F(math.nextafter(nearest,math.inf)),price]
results=[]
for beta in proposals:
    eta={i:max(F(0),A[i]-beta*V[i]) for i in range(n)}
    upper=beta+sum((c[i]*eta[i] for i in range(n)),F(0))
    assert upper>=opt
    # Primal/dual slack identity checks the exact proposed certificate.
    gap=sum((eta[i]*(c[i]-point[i])+max(F(0),beta*V[i]-A[i])*point[i] for i in range(n)),F(0))
    assert gap==upper-opt
    up=float(upper)
    if F(up)<upper:up=math.nextafter(up,math.inf)
    assert F(up)>=upper and F(math.nextafter(up,-math.inf))<upper
    if beta==price:assert upper==opt
    results.append({'beta':str(beta),'beta_binary64':float(beta).hex() if F(float(beta))==beta else None,'dual_upper':str(upper),'gap_from_exact_LP':str(upper-opt),'outward_binary64':up.hex(),'eta':[str(eta[i]) for i in range(n)]})
out={'status':'PASS','source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'N':n,'source_role':'Previously authenticated one-source map only; no new source recognizer or native qualification.','exact_LP_reference':str(opt),'reference_pivot':pivot,'proposals':results,'native_runs':0,'production_changes':0,'scope':'Finite exact saved-input arithmetic corroborates the separate general weak-duality proof. Native directed evaluation, source recognition, ownership, costs and speed are unqualified.'}
p=B/'report-batch-next/dual-price-check.json';p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','proposals':len(results),'best_binary64_proposal_upper':min((r['outward_binary64'] for r in results if r['beta_binary64'] is not None),key=lambda x:float.fromhex(x)),'native_runs':0}))
