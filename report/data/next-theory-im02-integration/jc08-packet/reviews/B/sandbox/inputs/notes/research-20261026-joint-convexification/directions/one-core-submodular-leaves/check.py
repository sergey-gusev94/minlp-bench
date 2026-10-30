"""Exact small-fixture author guards; standard library, no solver/source imports."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
from hashlib import sha256
import json

O=Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/one-core-submodular-leaves')
assert O.resolve()==O and Path(__file__).resolve().parent==O
checks=0

def check(value):
    global checks
    assert value
    checks+=1

def write(name,value):
    p=(O/name).resolve();assert p.parent==O and p!=O
    p.write_text(json.dumps(value,indent=2)+'\n')

def subsets(n):return [frozenset(i for i,b in enumerate(bits) if b) for bits in product([0,1],repeat=n)]
def val(linear,pairs,S):return sum((linear[i] for i in S),Q(0))+sum((c for (i,j),c in pairs.items() if i in S and j in S),Q(0))
def weight(w,S):return sum((w[i] for i in S),Q(0))

def chain(linear,pairs,w):
    n=len(w);sets=subsets(n);cost={S:val(linear,pairs,S) for S in sets};W={S:weight(w,S) for S in sets}
    check(n>0 and all(x>0 for x in w));check(all(c<=0 for c in pairs.values()))
    crossings=sorted({(cost[A]-cost[B])/(W[A]-W[B]) for A,B in combinations(sets,2) if W[A]!=W[B]})
    samples=[crossings[0]-1]+[(a+b)/2 for a,b in zip(crossings,crossings[1:])]+[crossings[-1]+1]
    seq=[]
    for sample in samples:
        minimum=min(cost[S]-sample*W[S] for S in sets)
        minimizers=[S for S in sets if cost[S]-sample*W[S]==minimum]
        check(len(minimizers)==1);S=minimizers[0]
        if not seq or seq[-1]!=S:seq.append(S)
    check(seq[0]==frozenset() and seq[-1]==frozenset(range(n)))
    beta=[];h=[Q(0)]*n
    for A,B in zip(seq,seq[1:]):
        check(A<B);slope=(cost[B]-cost[A])/(W[B]-W[A]);beta.append(slope)
        minimum=min(cost[S]-slope*W[S] for S in sets)
        check(cost[A]-slope*W[A]==minimum==cost[B]-slope*W[B])
        minimizers=[S for S in sets if cost[S]-slope*W[S]==minimum]
        check(frozenset().union(*minimizers)==B)
        block=B-A
        for i in block:h[i]=slope*w[i]
        for T in subsets(n):
            if T<=block:check(cost[A|T]-cost[A]>=slope*W[T])
    check(all(a<b for a,b in zip(beta,beta[1:])))
    for S in sets:check(cost[S]>=sum((h[i] for i in S),Q(0)))
    for S in seq:check(cost[S]==sum((h[i] for i in S),Q(0)))
    # Exhaustive submodularity and diminishing-returns guards.
    for A,B in product(sets,repeat=2):check(cost[A]+cost[B]>=cost[A&B]+cost[A|B])
    return seq,beta,h,sets,cost

def scalar_min(a,b,c):
    candidates=[(Q(0),c),(Q(1),a+b+c)]
    if a>0 and 0<=-b/(2*a)<=1:
        x=-b/(2*a);candidates.append((x,a*x*x+b*x+c))
    return min(value for x,value in candidates)

def case(name,linear,pairs,w):
    seq,beta,h,sets,cost=chain(linear,pairs,w);n=len(w)
    d=[a-b for a,b in zip(linear,h)]
    for S in sets:check(val(d,pairs,S)>=0)
    p_cases=0
    for r,(s0,s1) in product([Q(-2),Q(0),Q(3,2)],[(Q(1,5),Q(2,3)),(Q(3,4),Q(-5,4)),(Q(-1,3),Q(0))]):
        v=Q(1,3)
        c=-min(scalar_min(r,v-2*s1*weight(w,S),cost[S]-2*s0*weight(w,S)) for S in seq)
        # Exact minimum of every Boolean-leaf restriction, not a core sample.
        minima={S:scalar_min(r,v-2*s1*weight(w,S),c+cost[S]-2*s0*weight(w,S)) for S in sets}
        check(min(minima.values())==0)
        check(all(value>=0 for value in minima.values()))
        for S in sets:
            qconstant=c+sum((h[i] for i in S),Q(0))-2*s0*weight(w,S)
            check(scalar_min(r,v-2*s1*weight(w,S),qconstant)>=0)
            check(c+cost[S]-2*s0*weight(w,S)==val(d,pairs,S)+qconstant)
        # All breakpoints of the star decision on the scalar box.
        samples={Q(0),Q(1)}
        if s1:
            samples|={(b/2-s0)/s1 for b in beta if 0<=(b/2-s0)/s1<=1}
        ordered=sorted(samples);samples|={(a+b)/2 for a,b in zip(ordered,ordered[1:])}
        for x in samples:
            values={S:r*x*x+v*x+c+sum((h[i]-2*(s0+s1*x)*w[i] for i in S),Q(0)) for S in sets}
            check(min(values.values())==min(values[S] for S in seq))
        p_cases+=1
    # Common-threshold comparison with arbitrary supplied McCormick pairs.
    for seed in range(1,8):
        means=[Q((seed*(i+2))%7,6) for i in range(n)]
        upper=sum((d[i]*means[i] for i in range(n)),Q(0))+sum((a*min(means[i],means[j]) for (i,j),a in pairs.items()),Q(0))
        lower=sum((d[i]*means[i] for i in range(n)),Q(0))+sum((a*max(Q(0),means[i]+means[j]-1) for (i,j),a in pairs.items()),Q(0))
        cuts=sorted(set([Q(0),Q(1)]+means));expected=Q(0)
        for a,b in zip(cuts,cuts[1:]):
            midpoint=(a+b)/2;S=frozenset(i for i,m in enumerate(means) if midpoint<=m)
            expected+=(b-a)*val(d,pairs,S)
        check(expected==upper and lower>=upper>=0)
    return {'name':name,'n':n,'positive_weights':list(map(str,w)),
       'linear':list(map(str,linear)),'pairs':[{'edge':list(e),'coefficient':str(a)} for e,a in sorted(pairs.items())],
       'chain':[sorted(S) for S in seq],'breakpoints':list(map(str,beta)),
       'modular_lower_bound':list(map(str,h)),'boolean_subsets_checked':len(sets),'core_cases':p_cases}

def zero_weights():
    w=[Q(0),Q(2),Q(0)];linear=[Q(3),Q(-1),Q(2)];pairs={(0,1):Q(-4),(1,2):Q(-3)}
    records=[]
    # Nonzero leaf edges incident to zero weights are deliberately retained.
    for epsilon in [Q(1,8),Q(1,17),Q(1,100)]:
        seq,beta,h,sets,cost=chain(linear,pairs,[a+epsilon for a in w])
        for s0,s1 in [(Q(1,5),Q(2,3)),(Q(3,4),Q(-5,4)),(Q(0),Q(0))]:
            M=max(abs(s0),abs(s0+s1))
            for S in sets:
                for x in [Q(0),Q(1,3),Q(1)]:check(-2*epsilon*(s0+s1*x)*len(S)+2*len(w)*epsilon*M>=0)
        records.append({'epsilon':str(epsilon),'chain':[sorted(S) for S in seq],'modular_lower_bound':list(map(str,h))})
    allzero=case('all-zero weights regularized',[Q(1),Q(-2)],{(0,1):Q(-3)},[Q(1,7),Q(1,7)])
    return {'coupled_zero_weight_edges':True,'positive_perturbations':records,'all_zero_positive_perturbation':allzero}

def main():
    sources=json.loads((O/'source-pins.json').read_text())['sources']
    R=O.parent.parent.parent
    for row in sources:check(sha256((R/row['path']).read_bytes()).hexdigest()==row['sha256'])
    records=[]
    # A directed four-cycle has a single principal block. Missing diagonals
    # of the leaf graph prevent negative rank-one pair factorization.
    w=list(map(Q,[1,2,1,3]));beta=Q(-1);edgeweights=[Q(1),Q(3),Q(2),Q(4)]
    linear=[beta*w[i]+edgeweights[i] for i in range(4)]
    pairs={(0,1):-edgeweights[0],(1,2):-edgeweights[1],(2,3):-edgeweights[2],(0,3):-edgeweights[3]}
    records.append(case('non-rank-one directed cycle, single pooled block',linear,pairs,w))
    check(len(records[-1]['chain'])==2 and records[-1]['breakpoints']==['-1'])
    # This leaf D has an explicit literal certificate, independently of LP duality.
    for S in subsets(4):check(val([linear[i]-beta*w[i] for i in range(4)],pairs,S)==sum((edgeweights[i] for i in range(4) if i in S and (i+1)%4 not in S),Q(0)))
    records.append(case('sparse path multiple blocks',list(map(Q,[-2,0,3,7])),{(0,1):Q(-1),(1,2):Q(-2),(2,3):Q(-1)},list(map(Q,[1,2,1,1]))))
    records.append(case('simultaneous modular ties',list(map(Q,[0,0,2,2])),{},[Q(1)]*4))
    check(records[-1]['chain']==[[],[0,1],[0,1,2,3]])
    records.append(case('arbitrary sparse five-leaf graph',list(map(Q,[-3,5,0,7,-1])),{(0,1):Q(-2),(1,2):Q(-3),(2,3):Q(-1),(3,4):Q(-2),(0,4):Q(-1),(1,4):Q(-4)},list(map(Q,[2,1,3,1,2]))))
    records.append(case('one leaf negative breakpoint',[Q(-3)],{},[Q(2)]))
    zero=zero_weights()
    for a,b,c in [(Q(2),Q(-1),Q(1)),(Q(0),Q(2),Q(0)),(Q(-1),Q(1),Q(0))]:check(scalar_min(a,b,c)>=0)
    # Exact endpoint-cap interpolation of nonpositive leaf own squares.
    for z in [Q(0),Q(1,5),Q(2,3),Q(1)]:
        for d in [Q(-3),Q(0)]:check(d*z*z+d*z*(1-z)==d*z)
    rejected=0
    for name in ['', '../unowned-probe.json','/tmp/unowned-probe.json']:
        try:write(name,{})
        except AssertionError:rejected+=1
        else:raise AssertionError('unowned destination accepted')
    write('chain-fixtures.json',{'scope':'Small exact author fixtures, not a solver, algorithm or substitute for the arbitrary-n proof.','cases':records,'zero_weights':zero})
    out={'status':'PASS','assertions':checks,'positive_weight_fixtures':len(records),
      'valid_core_polynomials':sum(x['core_cases'] for x in records)+zero['all_zero_positive_perturbation']['core_cases'],
      'zero_weight_perturbations':len(zero['positive_perturbations']),
      'explicit_nonrankone_D_literal_certificate':True,'expected_owned_output_rejections':rejected,
      'scope':'Author evidence; zero OTHER votes. Chain enumeration is exponential and only a fixture prototype; no scientific source imported.'}
    write('check-results.json',out);print(json.dumps(out,indent=2))


if __name__=='__main__':main()
