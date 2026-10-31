"""Fresh A-r2 review checks. Standard library only; no saved code imports/runs."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product, combinations, permutations
import hashlib, json, math, random, re, subprocess

HERE = Path(__file__).resolve().parent
PACKET = HERE.parent.parent
TARGET = 'ba6396e77c071169417293990709c1e257c0c48a33c6e1202ac09559bccabc19'
out = {}
digest = lambda b: hashlib.sha256(b).hexdigest()
assert digest((PACKET/'FINAL-CONTENT.json').read_bytes()) == TARGET
manifest = json.loads((PACKET/'FINAL-CONTENT.json').read_text())
assert len(manifest['files']) == 52
for rec in manifest['files']:
    blob = (PACKET/rec['path']).read_bytes()
    assert len(blob) == rec['bytes'] and digest(blob) == rec['sha256']
assert not manifest['ready_for_code'] and manifest['report_integration_pending']
authorities = json.loads((PACKET/'input-manifest.json').read_text())
auth_count = 0
for rec in authorities:
    if 'file' not in rec:
        continue
    authority = rec['authority']
    if '@' in authority:
        repo, obj = authority.rsplit('@', 1)
        blob = subprocess.check_output(['git', '-C', repo, 'show', obj])
    else:
        blob = Path(authority).read_bytes()
    assert blob == (PACKET/rec['file']).read_bytes()
    assert digest(blob) == rec['sha256'] and len(blob) == rec['bytes']
    auth_count += 1
out['integrity'] = dict(manifest_sha256=TARGET, files=52, authorities=auth_count)

# Consume the NL in a generic record walk independent of the saved checker.
def parse_nl(text):
    lines = [line.split('#', 1)[0].strip() for line in text.splitlines()]
    expected = ['g3 0 1 0', '480 97 1 0 96', '0 1', '0 0', '0 48 0',
                '0 0 0 1', '432 0 0 0 0', '960 48', '3 4', '0 0 0 0 0']
    assert [' '.join(s.split()) for s in lines[:10]] == expected
    pos = 10
    recs = {}
    while pos < len(lines):
        head = lines[pos]; pos += 1
        if head == 'b': count = 480
        elif head == 'r': count = 97
        elif head.startswith('x'): count = int(head[1:])
        elif head.startswith('k'): count = int(head[1:])
        elif head.startswith(('J','G')): count = int(head.split()[1])
        elif head.startswith('C'): count = 1
        elif head.startswith('O'):
            assert head == 'O0 0' and lines[pos:pos+2] == ['o54','48']
            count = 146
        else: raise AssertionError(head)
        key = head.split()[0]
        assert key not in recs
        recs[key] = lines[pos:pos+count]; pos += count
    assert pos == len(lines)
    assert set(recs) == {'b','r','x48','k479','G0','O0'} | {f'C{i}' for i in range(97)} | {f'J{i}' for i in range(97)}
    assert recs['b'] == ['0 3 156']*48 + ['0 0 1']*432
    assert recs['r'] == ['1 300'] + ['4 0']*48 + ['4 1']*48
    assert recs['x48'] == [f'{i} 3' for i in range(48)]
    assert all(recs[f'C{i}'] == ['n0'] for i in range(97))
    rows = []
    for i in range(97):
        entries = [tuple(s.split()) for s in recs[f'J{i}']]
        assert len({int(j) for j,a in entries}) == len(entries)
        rows.append({int(j):F(a) for j,a in entries})
    D = [3,6,9,12,18,36,52,78,156]
    expected_rows = [dict.fromkeys(range(48),F(1))]
    expected_rows += [{r:F(-1), **{48+9*r+l:F(d) for l,d in enumerate(D)}} for r in range(48)]
    expected_rows += [dict.fromkeys(range(48+9*r,57+9*r),F(1)) for r in range(48)]
    assert rows == expected_rows
    assert recs['k479'] == [str(2*(i+1)) for i in range(479)]
    assert recs['G0'] == [f'{i} 0' for i in range(48)]
    objective = recs['O0'][2:]
    costs = []
    for i in range(48):
        assert objective[3*i] == 'o3' and objective[3*i+2] == f'v{i}'
        assert objective[3*i+1].startswith('n')
        costs.append(F(objective[3*i+1][1:]))
    assert all(c>0 for c in costs)
    return costs, rows
nl = (PACKET/'inputs/stockcycle.nl').read_text()
cost_decimal, rows = parse_nl(nl)
gms = (PACKET/'inputs/stockcycle.gms').read_text()
eq = {int(i): re.sub(r'\s+', '', body) for i,body in re.findall(r'e(\d+)\.\.(.*?);',gms,re.S)}
assert set(eq) == set(range(1,99))
literal_costs = re.findall(r'(\d+(?:\.\d+)?)/x(\d+)',eq[1])
assert [F(c) for c,j in literal_costs] == cost_decimal
assert eq[1] == '-(' + '+'.join(c+'/x'+j for c,j in literal_costs) + ')+objvar=E=0'
assert eq[2] == '+'.join(f'x{i}' for i in range(1,49)) + '=L=300'
D = [3,6,9,12,18,36,52,78,156]
for r in range(48):
    assert eq[r+3] == f'-x{r+1}+' + '+'.join(f'{d}*b{49+9*r+l}' for l,d in enumerate(D)) + '=E=0'
    assert eq[r+51] == '+'.join(f'b{49+9*r+l}' for l in range(9))+'=E=1'
    assert f'x{r+1}.lo = 3; x{r+1}.up = 156;' in gms
binary = re.search(r'Binary Variables(.*?);',gms,re.S)[1]
assert [int(i) for i in re.findall(r'b(\d+)',binary)] == list(range(49,481))
assert "Model m / all /;" in gms and "Solve m using %MINLP% minimizing objvar;" in gms
assert "$if NOT '%gams.u1%' == '' $include '%gams.u1%'" in gms
mutations = []
for i,line in enumerate(nl.splitlines()[:10]):
    changed = nl.splitlines(); changed[i] = 'unexpected'
    mutations.append('\n'.join(changed))
mutations += [nl.replace('48 3','48 3.0000000000000004',1), nl.replace('n30.06','n-30.06',1), nl+'n1\n']
for mutant in mutations:
    try: parse_nl(mutant)
    except (AssertionError,ValueError): pass
    else: raise AssertionError('accepted changed source')
out['source'] = dict(groups=48, choices=432, jacobian_nonzeros=sum(map(len,rows)), rejected_mutations=len(mutations))

# Exact coefficient loss, general signed box reserve, and conversion boundaries.
def floor64(q, sentinel=10**19):
    try: x = float(q)
    except OverflowError: return None
    if not math.isfinite(x): return None
    if F(x)>q: x = math.nextafter(x, -math.inf)
    if not math.isfinite(x) or abs(x)>=sentinel: return None
    assert F(x)<=q
    return F(x)
costs = [F(float(c)) for c in cost_decimal]
loss = sum(max(c/d-floor64(c/d) for d in D) for c in costs)
assert loss == F(7276171,351280770934898688)
assert sum(c/d!=floor64(c/d) for c in costs for d in D) == 306
sub = F(1,2**1074)
assert floor64(sub/5)==0 and floor64(-sub/5)==-sub
assert floor64(F(10**400)) is None and floor64(F(10**19)) is None
assert floor64(F(-10**400)) is None
rng=random.Random(99117)
reserve_cases=0
for _ in range(80):
    a=[F(rng.randrange(-19,20),rng.randrange(1,13)) for j in range(5)]
    ahat=[F(float(x)) for x in a]
    boxes=[(F(rng.randrange(-8,1)),F(rng.randrange(1,9))) for j in a]
    E=sum(max((v-u)*lo,(v-u)*hi) for u,v,(lo,hi) in zip(a,ahat,boxes))
    b=F(rng.randrange(-8,9),7)
    bhat=floor64(b-E)
    for y in product(*boxes): assert bhat+sum(v*x for v,x in zip(ahat,y)) <= b+sum(v*x for v,x in zip(a,y))
    reserve_cases+=1
out['export'] = dict(loss=str(loss), inexact=306, signed_box_cases=reserve_cases, corners_per_case=32)

# Sweep checked against ALL fractional vertices of product simplices + one budget.
# Every vertex has at most one fractional group; enumerate even nonadjacent edges.
def vertices(ds,cs,B):
    values=[]
    for choices in product(*[range(len(d)) for d in ds]):
        resource=sum(d[l] for d,l in zip(ds,choices))
        if resource<=B: values.append(sum(c/d[l] for d,c,l in zip(ds,cs,choices)))
    for r in range(len(ds)):
        other=[j for j in range(len(ds)) if j!=r]
        for choices in product(*[range(len(ds[j])) for j in other]):
            used=sum(ds[j][l] for j,l in zip(other,choices)); cost=sum(cs[j]/ds[j][l] for j,l in zip(other,choices))
            for a,b in combinations(ds[r],2):
                if a==b: continue
                lam=(B-used-a)/(b-a)
                if 0<=lam<=1: values.append(cost+(1-lam)*cs[r]/a+lam*cs[r]/b)
    return min(values) if values else None
def sweep(ds,cs,B):
    if sum(min(d) for d in ds)>B: return None,None
    val=sum(c/min(d) for d,c in zip(ds,cs)); slack=B-sum(min(d) for d in ds)
    segments=[]
    for d,c in zip(ds,cs):
        dd=sorted(set(d))
        segments.extend((c/(a*b), b-a) for a,b in zip(dd,dd[1:]))
    segments.sort(reverse=True)
    lam=F(0)
    for saving,width in segments:
        take=min(width,slack); val-=saving*take; slack-=take
        if take<width: lam=saving; break
    dual=-lam*B+sum(min(c/d+lam*d for d in dd) for dd,c in zip(ds,cs))
    assert dual==val
    return val,lam
sweep_cases=dp_cases=0
for trial in range(100):
    ds=[[F(rng.randrange(1,9)) for l in range(rng.randrange(1,5))] for r in range(rng.randrange(1,5))]
    cs=[F(rng.randrange(1,20),rng.randrange(1,6)) for d in ds]
    B=F(rng.randrange(0,30))
    got,lam=sweep(ds,cs,B)
    assert got==vertices(ds,cs,B)
    sweep_cases+=1
    signed=[c*rng.choice([-1,0,1]) for c in cs]
    choices=[sum(c/d[l] for d,c,l in zip(ds,signed,choice)) for choice in product(*[range(len(d)) for d in ds]) if sum(d[l] for d,l in zip(ds,choice))<=B]
    states={F(0):F(0)}
    for d,c in zip(ds,signed):
        new={}
        for amount,value in states.items():
            for x in d:
                if amount+x<=B:
                    cost=value+c/x
                    new[amount+x]=min(new.get(amount+x,cost),cost)
        states=new
    assert (min(states.values()) if states else None)==(min(choices) if choices else None)
    dp_cases+=1
out['resource'] = dict(sweep_vertex_dual_comparisons=sweep_cases, signed_dp_enumerations=dp_cases, full_stockcycle_optimization=False)

# Fresh top-three divide-and-conquer diagram: compare with all intersections.
def rank(lines,x): return tuple(sorted(range(len(lines)),key=lambda i:(-(lines[i][0]*x+lines[i][1]),i))[:3])
def diagram(lines,ids,lo,hi):
    if len(ids)<=1: return [(lo,hi,tuple(ids))]
    middle=len(ids)//2
    left=diagram(lines,ids[:middle],lo,hi); right=diagram(lines,ids[middle:],lo,hi)
    cuts=sorted({lo,hi}|{a for a,b,z in left+right}|{b for a,b,z in left+right})
    answer=[]; il=ir=0
    for low,high in zip(cuts,cuts[1:]):
        while left[il][1]<=low: il+=1
        while right[ir][1]<=low: ir+=1
        ids0=set(left[il][2])|set(right[ir][2]); subcuts={low,high}
        for i,j in combinations(ids0,2):
            ai,bi=lines[i]; aj,bj=lines[j]
            if ai!=aj:
                p=(bj-bi)/(ai-aj)
                if low<p<high: subcuts.add(p)
        subcuts=sorted(subcuts)
        for a,b in zip(subcuts,subcuts[1:]):
            x=(a+b)/2; rr=tuple(sorted(ids0,key=lambda i:(-(lines[i][0]*x+lines[i][1]),i))[:3])
            if answer and answer[-1][2]==rr: answer[-1]=(answer[-1][0],b,rr)
            else: answer.append((a,b,rr))
    return answer
diagram_cases=0
for size in [0,1,2,3,4,8,16,24]:
    for trial in range(12):
        lines=[(F(rng.randrange(-4,5)),F(rng.randrange(-4,5))) for i in range(size)]
        if trial==0: lines=[(F(i%4),F(0)) for i in range(size)]
        if trial==1: lines=[(F(0),F(0)) for i in range(size)]
        diag=diagram(lines,list(range(size)),F(-2),F(2))
        assert len(diag)<=16*size+1
        cuts={F(-2),F(2)}
        for i,j in combinations(range(size),2):
            a,b=lines[i]; aa,bb=lines[j]
            if a!=aa and -2<(bb-b)/(a-aa)<2: cuts.add((bb-b)/(a-aa))
        cuts=sorted(cuts)
        for a,b in zip(cuts,cuts[1:]):
            x=(a+b)/2
            assert next(z for lo,hi,z in diag if lo<x<hi)==rank(lines,x)
        # At every event, both adjacent lists have the true limiting top values.
        for lo,hi,rr in diag:
            for x in [lo,hi]:
                vals=sorted((a*x+b for a,b in lines),reverse=True)[:3]
                assert sorted((lines[i][0]*x+lines[i][1] for i in rr),reverse=True)==vals
        diagram_cases+=1
out['pricing_diagrams'] = dict(recursive_vs_arrangement=diagram_cases, degeneracies='identical/parallel/concurrent/empty/short')

# Full fixed-role row optimization via an independent transformed quadratic.
def row(kind,m,q,v,K,roles,fill,rho):
    i,j,k=roles
    if kind=='sq': h0,p0,h1,p1,h,p=F(0),F(0),F(1),F(2),rho*rho,2*rho
    else: h0,p0,h1,p1,h,p=F(1),F(-1),F(1,2),F(-1,4),1/(1+rho),-1/(1+rho)**2
    alpha=h1-p1; c=h-rho*p; beta=c-alpha
    return (2*alpha-c-(K-2)*beta + (p1-alpha+c)*m + (h0-alpha)*q[i]+(p0-p1)*v[i]
            +beta*(q[j]+q[k]+sum(q[l] for l in fill))+(p-p1)*v[j]-beta*v[k])
def optimum(kind,m,q,v,K,roles,fill):
    A=-1+m+q[roles[1]]+q[roles[2]]-v[roles[2]]-(K-2-sum(q[l] for l in fill)); b=v[roles[1]]
    candidates=[F(0),F(1)]
    if A>0: candidates.append(max(F(0),min(F(1),b/A)))
    fast=max(row(kind,m,q,v,K,roles,fill,x) for x in candidates)
    xs=[F(0),F(1,2),F(1)] if kind=='sq' else [F(1,2),F(3,4),F(1)]
    ys=[row(kind,m,q,v,K,roles,fill,x if kind=='sq' else 1/x-1) for x in xs]
    a=(ys[2]-2*ys[1]+ys[0])/(2*(xs[1]-xs[0])**2)
    b0=(ys[1]-ys[0])/(xs[1]-xs[0])-a*(xs[1]+xs[0])
    independent=[ys[0],ys[2]]
    if a<0 and xs[0]<=-b0/(2*a)<=xs[-1]:
        x=-b0/(2*a); independent.append(row(kind,m,q,v,K,roles,fill,x if kind=='sq' else 1/x-1))
    assert fast==max(independent)
    return fast
parameter_cases=validity_cases=0
for n in range(3,7):
    for K in range(2,n):
        for trial in range(8):
            q=[F(rng.randrange(-3,5),3) for _ in range(n)]
            v=[F(rng.randrange(-3,5),4) for _ in range(n)]; m=F(rng.randrange(-2,5),3)
            order=sorted(range(n),key=lambda i:(-q[i],i))
            for kind in ['sq','rec']:
                for roles in permutations(range(n),3):
                    fills=list(combinations([i for i in range(n) if i not in roles],K-2))
                    bestfill=tuple(i for i in order if i not in roles)[:K-2]
                    value=optimum(kind,m,q,v,K,roles,bestfill)
                    assert value==max(optimum(kind,m,q,v,K,roles,ff) for ff in fills)
                    parameter_cases+=1
        for z in product([F(0),F(1)],repeat=n):
            if sum(z)>K: continue
            for s,rho,kind in product([F(0),F(2,5),F(1)],[F(0),F(3,7),F(1)],['sq','rec']):
                val=row(kind,s,z,[s*a for a in z],K,(0,1,2),tuple(range(3,K+1)),rho)
                assert val<=(s*s if kind=='sq' else 1/(1+s))
                validity_cases+=1
out['anchor'] = dict(signed_role_filler_parameter_comparisons=parameter_cases, binary_tangent_cases=validity_cases)
assert digest((PACKET/'FINAL-CONTENT.json').read_bytes())==TARGET
(HERE/'check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
print('PASS fresh independent A-r2 exact checks; no native execution')
