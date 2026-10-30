"""Reviewer A bounded exact checks; standard library only, no candidate imports."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json, random

R = Path(__file__).resolve().parent
P = R.parent.parent
rng = random.Random(2026103081)
counts = {}

def check(name, condition):
    counts[name] = counts.get(name, 0) + 1
    assert condition, name

for trial in range(240):
    n = rng.randrange(0, 7)
    rat = lambda: F(rng.randrange(-9, 10), rng.randrange(1, 5))
    binary = [bool(rng.randrange(2)) for _ in range(n)]
    a = [rat() for _ in range(n)]
    d = [rat() if binary[i] else -abs(rat()) for i in range(n)]
    w = [abs(rat()) if rng.randrange(2) else F(0) for _ in range(n)]
    pairs = {(i,j): -abs(rat()) for i in range(n) for j in range(i+1,n) if rng.randrange(2)}
    orders = [(i,j) for i in range(n) for j in range(n) if rng.randrange(12)==0]
    A = [a[i]+d[i] for i in range(n)]
    subsets = [frozenset(i for i,b in enumerate(bits) if b) for bits in product((0,1),repeat=n)]
    feasible = [s for s in subsets if all(i not in s or j in s for i,j in orders)]
    def intercept(s): return sum((A[i] for i in s),F(0))+sum((c for (i,j),c in pairs.items() if i in s and j in s),F(0))
    def weight(s): return sum((w[i] for i in s),F(0))
    calls = 0
    def oracle(lam):
        global calls
        calls += 1
        vals = {s:intercept(s)-lam*weight(s) for s in feasible}
        best = min(vals.values())
        maximal = frozenset().union(*(s for s,v in vals.items() if v==best))
        check('maximal union feasible optimum',maximal in vals and vals[maximal]==best)
        # Enumerate every cut, including forbidden patterns, independently of flow.
        un = [A[i]-lam*w[i]+sum(c for (u,j),c in pairs.items() if u==i) for i in range(n)]
        penalty = 1+sum(abs(A[i]-lam*w[i]) for i in range(n))-sum(pairs.values())
        offset = -sum(t for t in un if t<0)
        cuts = {}
        for s in subsets:
            cost = sum((max(t,F(0)) if i in s else max(-t,F(0))) for i,t in enumerate(un))
            cost += sum(-c for (i,j),c in pairs.items() if i in s and j not in s)
            cost += penalty*sum(i in s and j not in s for i,j in orders)
            cuts[s] = cost
            if s in vals: check('cut identity',cost==vals[s]+offset)
            else: check('finite order penalty strict',cost-offset>0)
        mc = min(cuts.values())
        check('all global minimum cuts feasible',all(s in vals for s,v in cuts.items() if v==mc))
        check('maximal cut agrees',frozenset().union(*(s for s,v in cuts.items() if v==mc))==maximal)
        return maximal
    s0,s1 = rat(),rat()
    lo,hi = sorted((2*s0,2*(s0+s1)))
    if n==0: patterns=[frozenset()]
    elif lo==hi or not any(w): patterns=[oracle(lo)]
    else:
        first,last=oracle(lo),oracle(hi)
        patterns={first,last}
        pending=[(lo,first,hi,last)]
        while pending:
            left,u,right,v=pending.pop()
            if u==v: continue
            check('positive strict weight change',u<v and weight(u)<weight(v))
            chord=(intercept(v)-intercept(u))/(weight(v)-weight(u))
            check('chord inside interval',left<chord<=right)
            middle=oracle(chord)
            check('chord nesting',u<=middle<=v)
            if middle!=v:
                check('strict chord improvement',u<middle<v and intercept(middle)-chord*weight(middle)<intercept(u)-chord*weight(u))
                patterns.add(middle)
                pending.extend([(left,u,chord,middle),(chord,middle,right,v)])
        patterns=list(patterns)
    p=sum(v>0 for v in w)
    check('pattern bound',len(patterns)<=p+1)
    check('query bound',calls<=max(2,2*p+1))
    # All crossings and all open cells, unlike testing just the crossings.
    params={lo,hi}
    for u in feasible:
        for v in feasible:
            if weight(u)!=weight(v):
                t=(intercept(u)-intercept(v))/(weight(u)-weight(v))
                if lo<t<hi: params.add(t)
    ordered=sorted(params)
    params.update((x+y)/2 for x,y in zip(ordered,ordered[1:]))
    for t in params:
        check('whole envelope including open cells',min(intercept(s)-t*weight(s) for s in patterns)==min(intercept(s)-t*weight(s) for s in feasible))
    r,v,c=rat(),rat(),rat()
    def scalar(s,integer=False):
        linear=v-2*s1*weight(s)
        const=c+intercept(s)-2*s0*weight(s)
        if integer:
            # Use a non-unit integer interval, independent of normalized x.
            L,U=-3,4
            points=[F(L),F(U)]
            if r>0:
                vertex=-linear/(2*r)
                floor=vertex.numerator//vertex.denominator
                points.extend(F(max(L,min(U,k))) for k in [floor,floor+1])
        else:
            points=[F(0),F(1)]
            if r>0:
                vertex=-linear/(2*r)
                if 0<vertex<1: points.append(vertex)
        return min(r*x*x+linear*x+const for x in points)
    check('continuous scalar global minimum',min(scalar(s) for s in patterns)==min(scalar(s) for s in feasible))
    for s in feasible:
        check('integer nearest candidates',scalar(s,True)==min(r*x*x+(v-2*s1*weight(s))*x+c+intercept(s)-2*s0*weight(s) for x in range(-3,5)))
    if r<=0:
        endpoint=min(r*x*x+v*x+c+min(intercept(s)-2*(s0+s1*x)*weight(s) for s in feasible) for x in [0,1])
        check('nonpositive core endpoint shortcut',endpoint==min(scalar(s) for s in feasible))
    # Ordered continuous rounding: only use a grid point satisfying all orders.
    z=[F(rng.randrange(4),3) if not binary[i] else F(rng.randrange(2)) for i in range(n)]
    if all(z[i]<=z[j] for i,j in orders):
        x=F(2,5)
        original=sum(a[i]*z[i]+d[i]*z[i]**2-2*(s0+s1*x)*w[i]*z[i] for i in range(n))+sum(c*z[i]*z[j] for (i,j),c in pairs.items())
        thresholds=sorted({F(0),F(1),*z})
        expectation=F(0)
        for l,h in zip(thresholds,thresholds[1:]):
            s=frozenset(i for i in range(n) if z[i]>(l+h)/2)
            check('threshold outcome preserves domain',s in feasible)
            expectation+=(h-l)*(intercept(s)-2*(s0+s1*x)*weight(s))
        check('threshold expected energy no worse',expectation<=original)

# Exact reflection identities and parity admission, including the core vertex.
for trial in range(70):
    n=4
    coeff={(i,j):rng.choice([-3,-1,1,2]) for i in range(n) for j in range(i+1,n) if rng.randrange(2)}
    labels={}
    consistent=True
    for root in range(n):
        if root in labels:continue
        labels[root]=0;queue=[root]
        for u in queue:
            for (i,j),c in coeff.items():
                if u not in (i,j):continue
                v=j if u==i else i;want=labels[u]^(c>0)
                if v in labels:
                    consistent &= labels[v]==want
                else:labels[v]=want;queue.append(v)
    assignments=[h for h in product((0,1),repeat=n) if all((h[i]^h[j])==(c>0) for (i,j),c in coeff.items())]
    check('parity traversal equals all reflections',consistent==bool(assignments))
    if consistent:
        for z in product([F(0),F(2,7),F(1)],repeat=n):
            old=[1-z[i] if labels[i] else z[i] for i in range(n)]
            direct=sum(c*old[i]*old[j] for (i,j),c in coeff.items())
            expanded=F(0)
            for (i,j),c in coeff.items():
                hi,hj=labels[i],labels[j]
                expanded+=c*(hi*hj+hi*(1-2*hj)*z[j]+hj*(1-2*hi)*z[i]+(1-2*hi)*(1-2*hj)*z[i]*z[j])
                check('reflected pair sign',c*(1-2*hi)*(1-2*hj)<0)
            check('reflection expanded identity',expanded==direct)

# The carrier inequality works for arbitrary nonzero coefficients in all signs.
for beta,a in product([F(-3,2),F(2,3)],repeat=2):
    L,U=F(-4),F(7)
    side=L if beta/a>0 else U
    for polynomial in [F(-5),F(0),F(11,3)]:
        tstar=(side-polynomial)/a
        check('carrier equality at selected side',polynomial+a*tstar==side)
        for sidevalue in [L,(L+U)/2,U]:
            t=(sidevalue-polynomial)/a
            check('carrier lower bound all signs',beta*t>=beta/a*(side-polynomial))

# Independent literal-NL AST evaluator; no polynomial expansion or candidate code.
outputs=json.loads((P/'source-check-results.json').read_text())
for item in outputs:
    if item.get('status')!='exact polynomial records': continue
    lines=[x.split('#')[0].strip() for x in (P/'inputs/models/nl'/(item['name']+'.nl')).read_text().splitlines()]
    n,m=map(int,lines[1].split()[:2]);cursor=10;trees={};linear={};bounds=[];sides=[]
    def parse():
        global cursor
        token=lines[cursor];cursor+=1
        if token.startswith('n'): return ('n',F(token[1:]))
        if token.startswith('v'): return ('v',int(token[1:]))
        op=int(token[1:]);arity=1 if op==16 else 2
        if op==54: arity=int(lines[cursor]);cursor+=1
        return (op,tuple(parse() for _ in range(arity)))
    def evaluate(tree,x):
        op,arg=tree
        if op=='n':return arg
        if op=='v':return x[arg]
        val=[evaluate(t,x) for t in arg]
        if op==54:return sum(val,F(0))
        if op==16:return -val[0]
        if op==0:return val[0]+val[1]
        if op==1:return val[0]-val[1]
        if op==2:return val[0]*val[1]
        if op==3:return val[0]/val[1]
        if op==5:return val[0]**val[1].numerator
        raise AssertionError(op)
    while cursor<len(lines):
        line=lines[cursor];cursor+=1
        if line=='b':bounds=lines[cursor:cursor+n];cursor+=n
        elif line=='r':sides=lines[cursor:cursor+m];cursor+=m
        elif line[0] in 'xdk':cursor+=int(line[1:])
        elif line[0] in 'CO':trees[line[0]+line[1:].split()[0]]=parse()
        elif line[0] in 'JG':
            ix,k=map(int,line[1:].split());key=('C' if line[0]=='J' else 'O')+str(ix)
            linear[key]=[(int(a),F(b)) for a,b in (lines[cursor+j].split() for j in range(k))];cursor+=k
        else:raise AssertionError(line)
    check('literal bounds and sides',bounds==item['bounds'] and sides==item['row_sides'])
    def symbolic(tree):
        op,arg=tree
        if op=='n':return {():arg}
        if op=='v':return {(arg,):F(1)}
        polys=[symbolic(t) for t in arg]
        def combine(left,right,multiply=False):
            result={}
            if multiply:
                for i,a in left.items():
                    for j,b in right.items():
                        k=tuple(sorted(i+j));result[k]=result.get(k,F(0))+a*b
            else:
                for poly in [left,right]:
                    for k,v in poly.items():result[k]=result.get(k,F(0))+v
            return {k:v for k,v in result.items() if v}
        if op in (0,54):
            result={}
            for poly in polys:result=combine(result,poly)
            return result
        if op==16:return {k:-v for k,v in polys[0].items()}
        if op==1:return combine(polys[0],{k:-v for k,v in polys[1].items()})
        if op==2:return combine(*polys,multiply=True)
        if op==3:return {k:v/polys[1][()] for k,v in polys[0].items()}
        if op==5:
            exponent=int(polys[1][()]);result={():F(1)}
            for _ in range(exponent):result=combine(result,polys[0],multiply=True)
            return result
        raise AssertionError(op)
    for key,poly in item['polynomials'].items():
        actual=symbolic(trees.get(key,('n',F(0))))
        for j,v in linear.get(key,[]):actual[(j,)]=actual.get((j,),F(0))+v
        actual={k:v for k,v in actual.items() if v}
        claimed={tuple(map(int,k.split(','))) if k else ():F(v) for k,v in poly.items()}
        check('every literal coefficient equals independent expansion',actual==claimed)
    for sample in range(5):
        x=[F(rng.randrange(-5,6),rng.randrange(1,5)) for _ in range(n)]
        for key,poly in item['polynomials'].items():
            direct=evaluate(trees.get(key,('n',F(0))),x)+sum(v*x[i] for i,v in linear.get(key,[]))
            expanded=F(0)
            for monomial,v in poly.items():
                term=F(v)
                if monomial:
                    for j in monomial.split(','):term*=x[int(j)]
                expanded+=term
            check('literal AST versus polynomial output',direct==expanded)

# Complete original-source endpoint certificate, independently hand-transcribed.
quad=[F(-3,2),F(-1),F(-1),F(-2),F(-1),F(-5,2)]
linear=[F(21,2),F(-79,20),F(3),F(5),F(3,2),F(-3,2)]
vals=[min(F(0),q*99**2+l*99) for q,l in zip(quad,linear)]
check('st_bsj3 exact original optimum',sum(vals)==F(-1735371,20) and all(v<0 for v in vals) and 6*99<10**10)
result={'status':'PASS','seed':2026103081,'random_instances':240,'checks':counts,'total_checks':sum(counts.values()),'limitations':'Bounded exhaustive and exact-grid checks supplement proofs; no native reader, solver activation, timing, or large-size validation.'}
(R/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
