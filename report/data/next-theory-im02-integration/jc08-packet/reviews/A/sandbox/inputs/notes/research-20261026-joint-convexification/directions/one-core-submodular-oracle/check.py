"""Exact small-instance guards and literal trace builder, no external solver."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from hashlib import sha256
from random import Random
import json
import oracle

O=Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/one-core-submodular-oracle')
R=O.parent.parent.parent
assert O.resolve()==O and Path(__file__).resolve().parent==O
checks=0

def check(value):
    global checks
    assert value
    checks+=1

def write(name,data):
    p=(O/name).resolve();assert p.parent==O and p!=O
    p.write_text(json.dumps(data,indent=2)+'\n')

def subsets(n):return [frozenset(i for i,b in enumerate(bits) if b) for bits in product([0,1],repeat=n)]

def brute_value(data,S,x):
    return data['r']*x*x+data['v']*x+data['c']+sum((data['linear'][i]+data['leaf_square'][i] for i in S),Q(0))+sum((c for i,j,c in data['pairs'] if i in S and j in S),Q(0))-2*(data['s0']+data['s1']*x)*sum((data['weights'][i] for i in S),Q(0))

def brute(data):
    candidates=[];n=len(data['linear'])
    for S in subsets(n):
        if any(i in S and j not in S for i,j in data['orders']):continue
        b=data['v']-2*data['s1']*sum((data['weights'][i] for i in S),Q(0))
        xs=[Q(0),Q(1)]
        if data['r']>0 and 0<=-b/(2*data['r'])<=1:xs.append(-b/(2*data['r']))
        candidates.extend((brute_value(data,S,x),x,tuple(sorted(S))) for x in xs)
    return min(candidates)

def model(n,**kw):
    data={'r':Q(1),'v':Q(0),'c':Q(0),'s0':Q(-1),'s1':Q(2),
       'linear':[Q(0)]*n,'weights':[Q(1)]*n,'leaf_square':[Q(0)]*n,'pairs':[],'orders':[]}
    data.update(kw);return data

def fixtures():
    cases=[('no leaves convex',model(0,r=Q(2),v=Q(-1),c=Q(1,7))),
      ('no leaves concave',model(0,r=Q(-2),v=Q(1))),
      ('maximal tie at lambda zero',model(3,s0=Q(0),s1=Q(1))),
      ('multiple modular breakpoints',model(4,linear=list(map(Q,[-2,0,2,4])))),
      ('fixed coupled zero vertices',model(4,weights=list(map(Q,[0,1,0,2])),linear=list(map(Q,[-3,1,10,5])),pairs=[(0,1,Q(-1)),(1,2,Q(-1)),(1,3,Q(-2))],s0=Q(-2),s1=Q(4))),
      ('all weights zero',model(3,weights=[Q(0)]*3,linear=list(map(Q,[2,-1,3])),pairs=[(0,1,Q(-4)),(1,2,Q(-2))])),
      ('constant parameter',model(3,s0=Q(2,7),s1=Q(0),pairs=[(0,1,Q(-2))])),
      ('same endpoint pattern',model(3,linear=[Q(100)]*3,s0=Q(0),s1=Q(1,10))),
      ('tiny rational weights',model(3,weights=[Q(1,2**80),Q(1,3**30),Q(0)],linear=[Q(1,2**81),Q(2**70,3),Q(-1,11)],s0=Q(-2**65,7),s1=Q(2**66,7),pairs=[(0,2,Q(-1,2**82))])),
      ('closure directed chain',model(4,linear=list(map(Q,[-7,3,4,-1])),orders=[(0,1),(1,2)],weights=list(map(Q,[2,1,0,1])))),
      ('closure cycle coupled zero weights',model(4,linear=list(map(Q,[-6,4,2,-1])),weights=list(map(Q,[0,1,0,2])),orders=[(0,1),(1,0),(1,2)],pairs=[(2,3,Q(-2))],leaf_square=[Q(-1),Q(0),Q(-3),Q(0)])),
      ('all zero costs closure ties',model(3,r=Q(0),s0=Q(0),s1=Q(0),orders=[(0,1),(1,0)]))]
    rng=Random(20261027)
    for n in range(1,7):
        for k in range(6):
            data=model(n,r=Q(rng.randrange(-3,4),rng.randrange(1,5)),v=Q(rng.randrange(-5,6),3),c=Q(rng.randrange(-3,4),5),
              s0=Q(rng.randrange(-3,4),2),s1=Q(rng.randrange(-3,4),3),
              linear=[Q(rng.randrange(-7,8),rng.randrange(1,6)) for i in range(n)],
              weights=[Q(rng.randrange(0,4),rng.randrange(1,5)) for i in range(n)],
              leaf_square=[Q(-rng.randrange(0,4),rng.randrange(1,4)) for i in range(n)],
              pairs=[(i,j,Q(-rng.randrange(1,5),rng.randrange(1,4))) for i in range(n) for j in range(i+1,n) if rng.randrange(2)])
            if k%3==0 and n>1:data['orders']=[(i,i+1) for i in range(n-1)]
            if k==3 and n>2:data['orders'].append((n-1,0))
            cases.append(('seeded n%d case%d'%(n,k),data))
    return cases

def main():
    sources=json.loads((O/'source-pins.json').read_text())['sources']
    for row in sources:check(sha256((R/row['path']).read_bytes()).hexdigest()==row['sha256'])
    records=[];cutcalls=nodes=largest_bits=0
    for name,raw in fixtures():
        answer=oracle.solve(raw);data=answer['model'];n=len(data['linear'])
        optimum=brute(data)
        check(answer['minimum']==optimum[0]);check(brute_value(data,frozenset(answer['selected']),answer['x'])==optimum[0])
        check(all(i not in answer['selected'] or j in answer['selected'] for i,j in data['orders']))
        check(len(answer['chain'])<=n+1 and answer['mincut_calls']<=(2*n+1 if n else 0))
        a,pairs,penalty=oracle.leaf_model(data)
        for query in answer['queries']:
            lam=query['lambda'];cost={S:sum((a[i]-lam*data['weights'][i] for i in S),Q(0))+sum((c for (i,j),c in pairs.items() if i in S and j in S),Q(0)) for S in subsets(n)}
            best=min(cost.values());allmin=[S for S,value in cost.items() if value==best]
            check(frozenset(query['selected'])==frozenset().union(*allmin))
            if name=='maximal tie at lambda zero' and lam==0:check(len(allmin)==2**n and query['selected']==list(range(n)))
            for arc in query['arcs']:largest_bits=max(largest_bits,arc['capacity'].bit_length(),arc['flow'].bit_length())
        # Pointwise leaf-envelope identity at endpoints and all pairwise line crossings.
        cuts={2*data['s0'],2*(data['s0']+data['s1'])};alpha,beta=min(cuts),max(cuts)
        patterns=[frozenset(S) for S in answer['chain']];sets=subsets(n)
        if n<=5:
            for A in sets:
                for B in sets:
                    wa=sum((data['weights'][i] for i in A),Q(0));wb=sum((data['weights'][i] for i in B),Q(0))
                    if wa!=wb:
                        lam=(oracle.F_value(a,pairs,A)-oracle.F_value(a,pairs,B))/(wa-wb)
                        if alpha<=lam<=beta:cuts.add(lam)
        ordered=sorted(cuts);cuts|={(a+b)/2 for a,b in zip(ordered,ordered[1:])}
        for lam in cuts:
            allvalue=min(oracle.F_value(a,pairs,S)-lam*sum((data['weights'][i] for i in S),Q(0)) for S in sets)
            chainvalue=min(oracle.F_value(a,pairs,S)-lam*sum((data['weights'][i] for i in S),Q(0)) for S in patterns)
            check(allvalue==chainvalue)
        if name=='fixed coupled zero vertices':check(answer['chain'][0]==[0] and answer['chain'][-1]==[0,1,3])
        if name=='all weights zero':check(answer['mincut_calls']==1)
        if name=='constant parameter':check(answer['mincut_calls']==1)
        records.append({'name':name,'answer':oracle.jsonable(answer),'brute_minimum':str(optimum[0])})
        cutcalls+=answer['mincut_calls'];nodes+=len(answer['nodes'])
    invalid=[]
    bad=model(1);bad['weights']=[Q(-1)];invalid.append(bad)
    bad=model(1);bad['leaf_square']=[Q(1)];invalid.append(bad)
    bad=model(2);bad['pairs']=[(0,1,Q(1))];invalid.append(bad)
    bad=model(2);bad['pairs']=[(0,1,Q(-1)),(0,1,Q(-2))];invalid.append(bad)
    bad=model(1);bad['weights']=[];invalid.append(bad)
    bad=model(1);bad['orders']=[(0,1)];invalid.append(bad)
    bad=model(1);bad['r']=0.2;invalid.append(bad)
    bad=model(1);bad['unknown']=1;invalid.append(bad)
    rejected=0
    for raw in invalid:
        try:oracle.solve(raw)
        except (ValueError,TypeError):rejected+=1
        else:raise AssertionError('invalid input accepted')
    guards=0
    for name in ['', '../outside-owned-probe.json','/tmp/outside-owned-probe.json']:
        try:write(name,{})
        except AssertionError:guards+=1
        else:raise AssertionError('unowned output accepted')
    write('trace-certificate.json',{'scope':'Exact bounded author fixtures/flow traces, no universal benchmark claim.','records':records})
    out={'status':'PASS','assertions':checks,'fixtures':len(records),'mincut_calls':cutcalls,'chord_nodes':nodes,
       'largest_saved_capacity_or_flow_bits':largest_bits,'expected_input_rejections':rejected,'expected_owned_output_rejections':guards,
       'scope':'Author checks only; zero OTHER votes. Independent literal verifier checks saved flows/chords/scalars.'}
    write('check-results.json',out);print(json.dumps(out,indent=2))


if __name__=='__main__':main()
