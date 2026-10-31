"""One generic three-variable example; exact row construction only."""
from fractions import Fraction as F

STATES={
 'nominal':(F(0),F(0),False),
 'nominal_floor':(F(0),F(0),True),
 'bound_only':(F(1,2),F(0),False),
 'bound_only_floor':(F(1,2),F(0),True),
 'rebuilt':(F(1,2),F(1,2),False),
 'rebuilt_floor':(F(1,2),F(1,2),True)}


def row(name,a,b,eq=False):return {'id':name,'a':tuple(map(F,a)),'b':F(b),'eq':eq}


def build(state):
    box_lo,envelope_lo,floor=STATES[state]
    bounds=[(F(0),F(1)),(box_lo,F(1)),(F(0),F(1))]
    rows=[]
    for j,(lo,hi) in enumerate(bounds):
        a=[F(0)]*3;a[j]=-1;rows.append(row(f'box:{j}:lo',a,-lo))
        a=[F(0)]*3;a[j]=1;rows.append(row(f'box:{j}:hi',a,hi))
    rows += [row('quality',(0,-1,2),0,True),row('cap',(-6,5,0),0),
             row('cutoff',(0,-1,0),F(-1,2))]
    # Exact four ordinary McCormick rows on q in[0,1], y in[c,1].
    c=envelope_lo
    rows += [row('mc:ll',(c,0,-1),0),row('mc:uu',(1,1,-1),1),
             row('mc:lu',(-1,0,1),0),row('mc:ul',(-c,-1,1),-c)]
    if floor:rows.append(row('floor',(0,1,0),F(5,8)))
    return rows


def activity(r,x):return sum((a*v for a,v in zip(r['a'],x)),F(0))


def violations(rows,x):
    assert len(x)==3
    return {r['id']:str(activity(r,x)-r['b']) for r in rows
            if (activity(r,x)!=r['b'] if r['eq'] else activity(r,x)>r['b'])}


def original(x):
    q,y,w=x
    return all(F(0)<=v<=1 for v in x) and w==q*y and 2*w==y and 5*y<=6*q


def objective(x):return -x[1]


def substitute(rows):
    # quality is exactly w=y/2; all other rows become inequalities in(q,y).
    assert next(r for r in rows if r['id']=='quality')==row('quality',(0,-1,2),0,True)
    return [{'id':r['id'],'a':(r['a'][0],r['a'][1]+r['a'][2]/2),'b':r['b']}
            for r in rows if not r['eq']]


def enumerate_vertices(rows):
    from itertools import combinations
    reduced=substitute(rows);vertices=set();pairs=0;parallel=0
    for a,b in combinations(reduced,2):
        pairs+=1;aq,ay=a['a'];bq,by=b['a'];det=aq*by-ay*bq
        if not det:parallel+=1;continue
        q=(a['b']*by-ay*b['b'])/det;y=(aq*b['b']-a['b']*bq)/det
        if all(r['a'][0]*q+r['a'][1]*y<=r['b'] for r in reduced):
            point=(q,y,y/2);assert not violations(rows,point);vertices.add(point)
    assert vertices
    return sorted(vertices),pairs,parallel
