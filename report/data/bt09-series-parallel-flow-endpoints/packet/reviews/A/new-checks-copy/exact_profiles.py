"""New BT09 bounded exact checker. No external modules, solvers, or archived code.
Profiles and source fixtures use fractions. The independent reference enumerates
vertices of original conservation/box/cutoff LPs (at most five arcs).
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import bisect, copy, hashlib, json

class Refusal(Exception):
    pass

def rat(x):
    if not isinstance(x, str):
        raise Refusal('INPUT INVALID')
    try:
        return Q(x)
    except (ValueError, ZeroDivisionError):
        raise Refusal('INPUT INVALID')

class PL:
    def __init__(self, lo, value, segments=(), trace=None):
        self.lo, self.v = Q(lo), Q(value)
        self.seg = tuple((Q(w), Q(s)) for w, s in segments if w)
        assert all(w > 0 for w, s in self.seg)
        assert all(self.seg[i][1] <= self.seg[i+1][1] for i in range(len(self.seg)-1))
        self.hi = self.lo + sum((w for w, s in self.seg), Q(0))
        self.x = [self.lo]; self.y = [self.v]
        for w, s in self.seg:
            self.x.append(self.x[-1]+w); self.y.append(self.y[-1]+w*s)
        self.trace = trace
    def val(self, t):
        assert self.lo <= t <= self.hi
        i = min(bisect.bisect_right(self.x,t)-1, len(self.seg)-1)
        return self.v if not self.seg else self.y[i]+(t-self.x[i])*self.seg[i][1]
    def sample(self, t):
        assert self.lo <= t <= self.hi
        return self.trace(t) if self.trace else {}
    def endpoints(self, U):
        # Checker scans all affine pieces; theory uses indexed binary searches.
        pts = [x for x,y in zip(self.x,self.y) if y <= U]
        for i,(w,s) in enumerate(self.seg):
            if s:
                t = self.x[i]+(U-self.y[i])/s
                if self.x[i] <= t <= self.x[i+1]: pts.append(t)
        return (min(pts),max(pts)) if pts else None

def merge(a,b):
    assert not (set(a)&set(b)), 'witness cost/arc ownership overlap'
    return dict(a,**b)

def transform(p, sign=1, shift=Q(0)):
    # result(t) = p(sign*t + shift); sign is a unit sign.
    if p is None: return None
    if sign == 1:
        return PL(p.lo-shift,p.v,p.seg,lambda t:p.sample(t+shift))
    assert sign == -1
    return PL(shift-p.hi,p.val(p.hi),[(w,-s) for w,s in reversed(p.seg)],lambda t:p.sample(-t+shift))

def add(a,b):
    if a is None or b is None: return None
    lo,hi=max(a.lo,b.lo),min(a.hi,b.hi)
    if lo>hi:return None
    knots=sorted(set([lo,hi]+[x for x in a.x+b.x if lo<x<hi]))
    seg=[(v-u, (a.val(v)+b.val(v)-a.val(u)-b.val(u))/(v-u)) for u,v in zip(knots,knots[1:])]
    return PL(lo,a.val(lo)+b.val(lo),seg,lambda t:merge(a.sample(t),b.sample(t)))

def conv(a,b):
    if a is None or b is None:return None
    # sorted slopes; ties consume the left operand first. Keep split provenance.
    runs=sorted([(s,0,w) for w,s in a.seg]+[(s,1,w) for w,s in b.seg])
    ends=[Q(0)]; ax=[a.lo]; bx=[b.lo]
    for s,owner,w in runs:
        ends.append(ends[-1]+w); ax.append(ax[-1]+(w if owner==0 else 0)); bx.append(bx[-1]+(w if owner==1 else 0))
    def trace(t):
        z=t-a.lo-b.lo
        if not runs:return merge(a.sample(a.lo),b.sample(b.lo))
        i=min(bisect.bisect_right(ends,z)-1,len(runs)-1)
        extra=z-ends[i]; owner=runs[i][1]
        return merge(a.sample(ax[i]+(extra if owner==0 else 0)),b.sample(bx[i]+(extra if owner==1 else 0)))
    return PL(a.lo+b.lo,a.v+b.v,[(w,s) for s,owner,w in runs],trace)

def prepare(raw):
    # Explicit bounded fixture format, complete row/column map, no compressed rows.
    if set(raw)!={'name','vertices','arcs','balance','c0','root','nodes','rows','column_map'}:raise Refusal('INPUT INVALID')
    vs=raw['vertices']; arcs=raw['arcs']; nodes=raw['nodes']
    if len(vs)!=len(set(vs)) or set(raw['balance'])!=set(vs):raise Refusal('INPUT INVALID')
    bs={v:rat(raw['balance'][v]) for v in vs}; c0=rat(raw['c0'])
    es={}
    for a in arcs:
        if set(a)!={'id','tail','head','lo','hi','cost'} or a['id'] in es or a['tail'] not in bs or a['head'] not in bs:raise Refusal('INPUT INVALID')
        es[a['id']]={**a,'lo':rat(a['lo']),'hi':rat(a['hi']),'cost':rat(a['cost'])}
    if raw['column_map']!={e:i for i,e in enumerate(es)}:raise Refusal('UNSUPPORTED')
    # All actual rows must be listed once; repeated raw terms aggregated, then compared.
    if len(raw['rows'])!=len(vs):raise Refusal('UNSUPPORTED')
    covered=set()
    for row in raw['rows']:
        if set(row)!={'vertex','rhs','terms'} or row['vertex'] not in bs or row['vertex'] in covered:raise Refusal('UNSUPPORTED')
        v=row['vertex']; covered.add(v); got={e:Q(0) for e in es}
        rhs=rat(row['rhs'])
        for e,c in row['terms']:
            if e not in es:raise Refusal('UNSUPPORTED')
            got[e]+=rat(c)
        expect={e:Q(int(a['tail']==v)-int(a['head']==v)) for e,a in es.items()}
        if got!=expect or rhs!=bs[v]:raise Refusal('UNSUPPORTED')
    if covered!=set(vs):raise Refusal('UNSUPPORTED')
    if not es:
        if nodes or raw['root'] is not None:raise Refusal('UNSUPPORTED')
        if any(bs.values()):raise Refusal('UNCUT EMPTY')
        return es,bs,c0,{},[],None
    root=raw['root']; seen=set(); leaves=set(); born=set(); incidence={v:0 for v in vs}
    for a in es.values():incidence[a['tail']]+=1;incidence[a['head']]+=1
    if not isinstance(root,list) or len(root)!=3:raise Refusal('UNSUPPORTED')
    ri,s,t=root
    if s==t or s not in bs or t not in bs:raise Refusal('UNSUPPORTED')
    born.update([s,t]); info={}; order=[]; stack=[(ri,s,t)]
    while stack:
        i,s,t=stack.pop()
        if not isinstance(i,int) or i<0 or i>=len(nodes) or i in seen:raise Refusal('UNSUPPORTED')
        seen.add(i); order.append(i); nd=nodes[i]; typ=nd[0]
        if s==t:raise Refusal('UNSUPPORTED')
        if typ=='L' and len(nd)==2:
            e=nd[1]
            if e not in es or e in leaves:raise Refusal('UNSUPPORTED')
            leaves.add(e); a=es[e]
            if (a['tail'],a['head'])==(s,t):sgn=1
            elif (a['tail'],a['head'])==(t,s):sgn=-1
            else:raise Refusal('UNSUPPORTED')
            info[i]={'type':'L','e':e,'sign':sgn,'B':Q(0)}
        elif typ=='P' and len(nd)==3:
            info[i]={'type':'P','l':nd[1],'r':nd[2]};stack.extend([(nd[2],s,t),(nd[1],s,t)])
        elif typ=='S' and len(nd)==4:
            j=nd[3]
            if j not in bs or j in born:raise Refusal('UNSUPPORTED')
            born.add(j);info[i]={'type':'S','l':nd[1],'r':nd[2],'j':j};stack.extend([(nd[2],j,t),(nd[1],s,j)])
        else:raise Refusal('UNSUPPORTED')
    if seen!=set(range(len(nodes))) or leaves!=set(es) or born!={v for v,k in incidence.items() if k}:raise Refusal('UNSUPPORTED')
    # Only after full validation do these conditions certify emptiness.
    if any(a['lo']>a['hi'] for a in es.values()) or sum(bs.values()) or any(bs[v] for v,k in incidence.items() if not k):raise Refusal('UNCUT EMPTY')
    for i in reversed(order):
        nd=info[i]
        if nd['type']!='L':
            l,r=info[nd['l']],info[nd['r']]
            nd['B']=l['B']+r['B']+(bs[nd['j']] if nd['type']=='S' else 0)
            if nd['type']=='S':nd['d']=l['B']+bs[nd['j']]
    return es,bs,c0,info,order,root

def engine(raw,targets=None):
    es,bs,c0,info,order,root=prepare(raw)
    if not es:return {},PL(0,c0),None
    F={}
    for i in reversed(order):
        nd=info[i];typ=nd['type']
        if typ=='L':
            e=nd['e'];a=es[e];sgn=nd['sign'];lo,hi=a['lo'],a['hi']
            if targets and e in targets:lo=max(lo,targets[e]);hi=min(hi,targets[e])
            if lo>hi:F[i]=None;continue
            f=PL(lo,a['cost']*lo,[(hi-lo,a['cost'])],lambda t,e=e:{e:t})
            F[i]=transform(f,sgn)
        elif typ=='P':F[i]=conv(F[nd['l']],F[nd['r']])
        else:F[i]=add(F[nd['l']],transform(F[nd['r']],1,nd['d']))
    ri,s,t=root
    if F[ri] is None or not F[ri].lo<=bs[s]<=F[ri].hi:raise Refusal('TARGET EMPTY' if targets else 'UNCUT EMPTY')
    G={ri:PL(bs[s],c0)};q={}
    for i in order:
        nd=info[i];typ=nd['type']
        if typ=='L':q[nd['e']]=transform(add(F[i],G[i]),nd['sign'])
        elif typ=='P':
            G[nd['l']]=conv(G[i],transform(F[nd['r']],-1))
            G[nd['r']]=conv(G[i],transform(F[nd['l']],-1))
        else:
            G[nd['l']]=add(G[i],transform(F[nd['r']],1,nd['d']))
            G[nd['r']]=transform(add(G[i],F[nd['l']]),1,-nd['d'])
    return q,F[ri],bs[s]

def linear_solve(rows,n):
    a=[list(x)+[b] for x,b in rows];pivot=[];k=0
    for col in range(n):
        found=next((j for j in range(k,len(a)) if a[j][col]),None)
        if found is None:continue
        a[k],a[found]=a[found],a[k];d=a[k][col];a[k]=[v/d for v in a[k]]
        for j in range(len(a)):
            if j!=k and a[j][col]:
                d=a[j][col];a[j]=[x-d*y for x,y in zip(a[j],a[k])]
        pivot.append(col);k+=1
    if any(not any(r[:n]) and r[n] for r in a):return None,k
    if k<n:return None,k
    sol=[Q(0)]*n
    for j,col in enumerate(pivot):sol[col]=a[j][n]
    return sol,k

def vertices(raw,targets=None,U=None):
    es=list(raw['arcs']);n=len(es);rows=[]
    for v in raw['vertices']:
        rows.append(([Q(int(a['tail']==v)-int(a['head']==v)) for a in es],rat(raw['balance'][v])))
    for e,t in (targets or {}).items():rows.append(([Q(int(a['id']==e)) for a in es],Q(t)))
    _,rank=linear_solve(rows,n)
    inequalities=[]
    for i,a in enumerate(es):
        vec=[Q(int(i==j)) for j in range(n)];inequalities += [(vec,rat(a['hi'])),([-x for x in vec],-rat(a['lo']))]
    if U is not None:inequalities.append(([rat(a['cost']) for a in es],U-rat(raw['c0'])))
    result=[]
    for active in combinations(inequalities,n-rank):
        x,_=linear_solve(rows+list(active),n)
        if x is not None and all(sum(a*b for a,b in zip(v,x))<=r for v,r in inequalities):result.append(x)
    return result

def replay(raw,flow,targets=None,U=None,cost=None):
    assert set(flow)=={a['id'] for a in raw['arcs']}
    for a in raw['arcs']:assert rat(a['lo'])<=flow[a['id']]<=rat(a['hi'])
    for v in raw['vertices']:
        assert sum((Q(int(a['tail']==v)-int(a['head']==v))*flow[a['id']] for a in raw['arcs']),Q(0))==rat(raw['balance'][v])
    value=rat(raw['c0'])+sum((rat(a['cost'])*flow[a['id']] for a in raw['arcs']),Q(0))
    if U is not None:assert value<=U
    if cost is not None:assert value==cost
    for e,t in (targets or {}).items():assert flow[e]==t

def fixture(name,vertices,arcs,balances,nodes,root,c0='0'):
    model={'name':name,'vertices':vertices,'arcs':[dict(zip(['id','tail','head','lo','hi','cost'],a)) for a in arcs], 'balance':dict(zip(vertices,balances)),'c0':c0,'nodes':nodes,'root':root,'rows':[],'column_map':{a[0]:i for i,a in enumerate(arcs)}}
    for v in vertices:
        terms=[]
        for a in model['arcs']:
            if a['tail']==v:terms.append([a['id'],'1'])
            if a['head']==v:terms.append([a['id'],'-1'])
        model['rows'].append({'vertex':v,'rhs':model['balance'][v],'terms':terms})
    return model

def run():
    here=Path(__file__).resolve().parent
    cases=[
      fixture('parallel-rational',['s','t'],[['a','s','t','1/3','8/3','-2/5'],['b','s','t','-1/2','7/2','7/3']],['2','-2'],[['P',1,2],['L','a'],['L','b']],[0,'s','t'],'5/7'),
      fixture('series-shift-reverse',['s','j','t'],[['a','j','s','-4','2','3/2'],['b','j','t','-3','5','-1/3']],['1','2','-3'],[['S',1,2,'j'],['L','a'],['L','b']],[0,'s','t'],'-2'),
      fixture('nested-balance',['s','j','k','t','iso'],[['a','s','j','-1','5','-2'],['b','k','j','-3','2','1/3'],['c','k','t','0','6','5/2'],['d','s','t','0','5','-1']],['3','-1','2','-4','0'],[['P',1,6],['S',2,3,'j'],['L','a'],['S',4,5,'k'],['L','b'],['L','c'],['L','d']],[0,'s','t'],'9/11'),
      fixture('flat-singleton',['s','t'],[['a','t','s','-1','-1','0'],['b','s','t','0','4','0']],['3','-3'],[['P',1,2],['L','a'],['L','b']],[0,'s','t'],'4'),
      fixture('five-arc-wide',['s','j','t'],[['a','s','j','0','1000000000000','-3'],['b','s','j','0','2','4'],['c','j','t','0','1000000000000','1'],['d','s','t','0','4','-1'],['e','t','s','-5/3','1/3','2']],['4','0','-4'],[['P',1,8],['P',2,7],['S',3,6,'j'],['P',4,5],['L','a'],['L','b'],['L','c'],['L','d'],['L','e']],[0,'s','t'],'0'),
      fixture('no-arcs',['s'],[],['0'],[],None,'2/3')]
    (here/'fixtures.json').write_text(json.dumps(cases,indent=2)+'\n')
    ledger=[]; comparisons=0; witnesses=0
    for raw in cases:
        q,F,root=engine(raw); entry={'name':raw['name'],'arcs':len(raw['arcs']),'profiles':{}}
        if not q:
            assert F.val(0)==rat(raw['c0']);ledger.append(entry);continue
        for e,p in q.items():
            assert p is not None
            tests=sorted(set(p.x+[(x+y)/2 for x,y in zip(p.x,p.x[1:])]))
            for t in tests:
                vv=vertices(raw,{e:t});assert vv
                costs=[rat(raw['c0'])+sum(rat(a['cost'])*x for a,x in zip(raw['arcs'],v)) for v in vv]
                assert p.val(t)==min(costs);comparisons+=1
                replay(raw,p.sample(t),{e:t},cost=p.val(t));witnesses+=1
            cuts=sorted(set(p.y+[min(p.y)-1,max(p.y)+1]+[(min(p.y)+max(p.y))/2]))
            for U in cuts:
                vv=vertices(raw,U=U);pos=next(i for i,a in enumerate(raw['arcs']) if a['id']==e)
                expect=(min(v[pos] for v in vv),max(v[pos] for v in vv)) if vv else None
                assert p.endpoints(U)==expect;comparisons+=1
                if expect:
                    for t in expect:replay(raw,p.sample(t),{e:t},U=U,cost=p.val(t));witnesses+=1
            entry['profiles'][e]={'knots':list(zip(p.x,p.y)),'cutoffs':cuts,'point_checks':len(tests),'endpoint_checks':len(cuts)}
        # Two-target rational group: fresh masked model vs original independent LP.
        ids=list(q)[:2];targets={e:(q[e].lo+q[e].hi)/2 for e in ids};vv=vertices(raw,targets)
        try:
            _,rootprofile,t=engine(raw,targets)
            assert vv;value=rootprofile.val(t)+rat(raw['c0'])
            assert value==min(rat(raw['c0'])+sum(rat(a['cost'])*x for a,x in zip(raw['arcs'],v)) for v in vv)
            replay(raw,rootprofile.sample(t),targets,cost=value);witnesses+=1
            entry['group']='FINITE'
        except Refusal as ex:
            assert str(ex)=='TARGET EMPTY' and not vv;entry['group']='TARGET EMPTY'
        comparisons+=1;ledger.append(entry)
    negatives=[]
    def negative(name,raw,expected):
        try:engine(raw)
        except Refusal as ex:assert str(ex)==expected;negatives.append({'name':name,'expected':expected,'observed':str(ex),'input':raw})
        else:raise AssertionError(name)
    x=copy.deepcopy(cases[0]);x['rows'].append({'vertex':'s','rhs':'1','terms':[['a','1']]});negative('extra-coupling-row',x,'UNSUPPORTED')
    x=copy.deepcopy(cases[2]);x['nodes'][3][3]='j';negative('shared-join-birth',x,'UNSUPPORTED')
    x=copy.deepcopy(cases[0]);x['nodes'][2]=['L','a'];negative('duplicate-missing-arc',x,'UNSUPPORTED')
    x=copy.deepcopy(cases[0]);x['arcs'][0]['lo']='9';negative('inconsistent-box',x,'UNCUT EMPTY')
    x=copy.deepcopy(cases[0]);x['balance']['s']='3';x['rows'][0]['rhs']='3';negative('nonzero-total',x,'UNCUT EMPTY')
    x=copy.deepcopy(cases[0]);x['arcs'][0]['hi']='nan';negative('nonrational',x,'INPUT INVALID')
    x=copy.deepcopy(cases[5]);x['balance']['s']='1';x['rows'][0]['rhs']='1';negative('isolated-nonzero',x,'UNCUT EMPTY')
    # Integral flow polytope does not make cutoff endpoints integral.
    x=fixture('integer-data-fractional-endpoint',['s','t'],[['a','s','t','0','1','1'],['b','s','t','0','1','0']],['1','-1'],[['P',1,2],['L','a'],['L','b']],[0,'s','t'])
    p,_,_=engine(x);assert p['a'].endpoints(Q(1,2))==(Q(0),Q(1,2));ledger.append({'name':x['name'],'input':x,'endpoint':['0','1/2']});comparisons+=1
    result={'status':'PASS','scope':'new stdlib exact-math small fixtures only','comparisons':comparisons,'witness_replays':witnesses,'cases':ledger,'refusals':negatives,'limits':{'max_arcs':5,'no_native_execution':True,'no_performance_claim':True,'profile_checker_uses_sorts_and_linear_endpoint_scans':True},'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (here/'results.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps({k:result[k] for k in ['status','comparisons','witness_replays','checker_sha256']}))
if __name__=='__main__':run()
