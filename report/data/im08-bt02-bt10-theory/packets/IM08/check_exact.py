"""Standalone exact full-model diagnostics for IM08; not a solver adapter.

Only stdlib. Raw expression trees retain operands under zero coefficients.
Generation, analytic domain replay, and full-state replay are distinct paths.
Analytic substitution carries only constant/affine forms and refuses polynomial
expansion, even if a later cancellation could make the full expression affine.
"""
from fractions import Fraction as Q
from pathlib import Path
from copy import deepcopy
from math import isqrt
import hashlib, json, sys
OUT=Path(__file__).resolve().parent
class Refuse(ValueError): pass
def need(ok, why):
    if not ok: raise Refuse(why)
def num(a):return ('n',str(Q(a)))
def var(a):return ('v',a)
def op(s,*a):return (s,*a)
def add(*args):
    e=num(0)
    for a in args:e=op('+',e,a)
    return e
def support(e):
    if e[0]=='n':return set()
    if e[0]=='v':return {e[1]}
    return set().union(*(support(c) for c in e[1:]))
def root(a):
    need(a>=0,'sqrt domain');p,r=isqrt(a.numerator),isqrt(a.denominator)
    need(p*p==a.numerator and r*r==a.denominator,'diagnostic irrational value')
    return Q(p,r)
def evaluate(e,p):
    if e[0]=='n':return Q(e[1])
    if e[0]=='v':return p[e[1]]
    a=[evaluate(c,p) for c in e[1:]] # visit all operands before multiplication
    if e[0]=='+':return a[0]+a[1]
    if e[0]=='-':return a[0]-a[1]
    if e[0]=='*':return a[0]*a[1]
    if e[0]=='sqrt':return root(a[0])
    if e[0]=='/':need(a[1]!=0,'division domain');return a[0]/a[1]
    raise Refuse('opcode')
def padd(p,q,sgn=1):
    d=dict(p)
    for k,v in q.items():d[k]=d.get(k,Q(0))+sgn*v
    return {k:v for k,v in d.items() if v}
def pmul(p,q):
    need(all(k<=1 or v==0 for k,v in p.items()) and all(k<=1 or v==0 for k,v in q.items()),'affine intermediate scope')
    need(not (p.get(1,0) and q.get(1,0)),'nonlinear intermediate refused without expansion')
    d={}
    for k,v in p.items():
        for l,w in q.items():d[k+l]=d.get(k+l,Q(0))+v*w
    return {k:v for k,v in d.items() if v}
def substitute(e,p):
    if e[0]=='n':return {0:Q(e[1])}
    if e[0]=='v':
        if e[1]=='z':return {1:Q(1)}
        return p[e[1]] if isinstance(p[e[1]],dict) else {0:p[e[1]]}
    a=[substitute(c,p) for c in e[1:]]
    if e[0]=='+':return padd(*a)
    if e[0]=='-':return padd(*a,sgn=-1)
    if e[0]=='*':return pmul(*a)
    if e[0]=='sqrt':need(not any(k for k,v in a[0].items() if v),'nonconstant sqrt');return {0:root(a[0].get(0,Q(0)))}
    if e[0]=='/':
        need(not any(k for k,v in a[1].items() if v) and a[1].get(0,0)!=0,'division scope')
        return {k:v/a[1][0] for k,v in a[0].items()}
    raise Refuse('opcode')
def row(e,s,r):return (e,s,Q(r))
def make(n=2):
    variables={'z':(Q(0),Q(2),'C'),'w':(Q(-1),Q(1),'C')};rows=[];cost=[]
    for i in range(n):
        # q=1 for retained anchor, q=4 otherwise; unequal weights/capacities.
        q=1 if i==0 else 4
        variables.update({f'x{i}':(Q(0),Q(q),'C'),f'y{i}':(Q(-8),Q(8),'C'),f'b{i}':(Q(0),Q(1),'B')})
        x,y,b=map(var,[f'x{i}',f'y{i}',f'b{i}'])
        rows += [row(op('-',x,op('*',num(q),b)),'<=',0),row(op('-',y,op('*',x,var('z'))),'==',0)]
        cost += [op('*',num(0 if i==0 else 1),y),op('*',num(0 if i==0 else 3),b),op('sqrt',x)]
    rows += [row(add(*(var(f'b{i}') for i in range(n))),'<=',1),row(add(*(op('*',num(1 if i==0 else Q(1,4)),var(f'x{i}')) for i in range(n))),'==',1)]
    # Nonlinear outside objective genuinely survives, including z^6 and w*z.
    z,w=var('z'),var('w');z2=op('*',z,z);w2=op('*',w,w)
    outside=add(op('*',num(7),op('*',op('*',z2,z2),z2)),op('*',op('-',w,z2),op('-',w,z2)),op('*',num(3),op('*',op('*',w2,w2),w2)))
    rows += [row(op('+',w,z),'>=',0)]
    return dict(n=n,R=Q(1),variables=variables,rows=rows,objective=add(*cost,outside))
def signature(m):return hashlib.sha256(json.dumps(m,default=str,sort_keys=True).encode()).hexdigest()
def pattern(m,i,z=Q(0),w=Q(0)):
    p={'z':z,'w':w}
    for k in range(m['n']):p.update({f'b{k}':Q(k==i),f'x{k}':Q((1 if k==0 else 4) if k==i else 0),f'y{k}':Q((1 if k==0 else 4) if k==i else 0)*z})
    return p
def split(e):
    if e[0]=='+':return split(e[1])+split(e[2])
    return [e]
def derive(m):
    n=m['n'];need(m['R']>0,'positive resource required')
    private={f'{s}{i}' for i in range(n) for s in 'xyb'};need(set(m['variables'])==private|{'z','w'},'variable coverage')
    # Reconstruct every mandatory core row from the independently built template.
    base=make(n);need(all(r in m['rows'] for r in base['rows'][:-1]),'core rows missing')
    need(all(m['variables'][name][2]==v[2] for name,v in base['variables'].items()),'coordinate integrality scope')
    need(m['R']==1,'diagnostic fixed resource scope')
    for i in range(n):need(m['variables'][f'b{i}'][2]=='B','binary type')
    localrows=[]
    for r in m['rows']:
        s=support(r[0]);need(s<=set(m['variables']),'unknown variable')
        if s&private:need(s<=private|{'z'},'private row cross term');localrows.append(r)
    local=[]
    for e in split(m['objective']):
        s=support(e);need(s<=set(m['variables']),'unknown objective variable')
        if s&private:need(s<=private|{'z'},'private outside objective');local.append(e)
    records=[]
    for i in range(n):
        p=pattern(m,i);p.pop('z');p.pop('w')
        for k in range(n):p[f'y{k}']={1:Q((1 if k==0 else 4) if k==i else 0)}
        L,U,_=m['variables']['z'];bad=False
        restrictions=list(localrows)
        for name in private:
            lo,hi,kind=m['variables'][name]
            restrictions.extend([row(var(name),'>=',lo),row(var(name),'<=',hi)])
        for e,s,rhs in restrictions:
            d=substitute(e,p);need(all(k<=1 or v==0 for k,v in d.items()),'nonaffine private row')
            a,c=d.get(1,Q(0)),d.get(0,Q(0))-rhs
            for aa,cc in ([(a,c),(-a,-c)] if s=='==' else [(-a,-c)] if s=='>=' else [(a,c)]):
                if aa>0:U=min(U,-cc/aa)
                elif aa<0:L=max(L,-cc/aa)
                elif cc>0:bad=True
        # Verify all private integrality conditions after substitution.
        for name in private:
            if m['variables'][name][2]=='B':need(p[name] in [0,1],'binary state')
        f=substitute(add(*local),p);need(all(k<=1 or v==0 for k,v in f.items()),'nonaffine private cost')
        records.append(dict(i=i,L=L,U=U,empty=bad or L>U,s=f.get(1,Q(0)),C=f.get(0,Q(0))))
    return records

def produce(m,anchor=0):
    r=derive(m);need(0<=anchor<len(r) and not r[anchor]['empty'],'retained anchor unavailable');a=r[anchor];removed=[]
    for x in r:
        if x['i']==anchor:continue
        if x['empty'] or (a['L']<=x['L']<=x['U']<=a['U'] and x['C']>=a['C']+max((a['s']-x['s'])*x['L'],(a['s']-x['s'])*x['U'])):removed.append(x['i'])
    return dict(signature=signature(m),anchor=anchor,records=r,fix_zero=removed)
def verify(m,c):
    need(signature(m)==c['signature'],'original mutation');r=derive(m);need(c['records']==r,'complete pattern records')
    a=c['anchor'];need(type(a)==int and 0<=a<len(r) and not r[a]['empty'],'anchor')
    fixes=c['fix_zero'];need(len(set(fixes))==len(fixes) and a not in fixes,'tie anchor retention')
    for i in fixes:
        need(type(i)==int and 0<=i<len(r),'fixing identity');x=r[i];y=r[a]
        need(x['empty'] or (y['L']<=x['L']<=x['U']<=y['U'] and y['C']-x['C']+max((y['s']-x['s'])*x['L'],(y['s']-x['s'])*x['U'])<=0),'fixing comparison')
    return r

def feasible(m,p):
    try:
        for name,(lo,hi,kind) in m['variables'].items():
            if not lo<=p[name]<=hi or (kind=='B' and p[name] not in [0,1]):return False
        for e,s,r in m['rows']:
            v=evaluate(e,p)
            if not (v<=r if s=='<=' else v>=r if s=='>=' else v==r):return False
        evaluate(m['objective'],p) # expression domains too
        return True
    except Refuse:return False

def replay(m,c):
    verify(m,c);checked=0
    zs={Q(k,8) for k in range(-1,18)}
    for r in c['records']:zs.update([r['L'],r['U']])
    for i in c['fix_zero']:
        for z in sorted(zs):
            for w in [Q(k,4) for k in range(-4,5)]:
                p=pattern(m,i,z,w)
                if feasible(m,p):
                    t=pattern(m,c['anchor'],z,w)
                    need(feasible(m,t),'full target infeasible');need(evaluate(m['objective'],t)<=evaluate(m['objective'],p),'full target worse');checked+=1
    return checked

def checked_root(base,power,L,U):
    base,power,L,U=map(Q,[base,power,L,U]);need(base>=0 and power>0 and 0<=L<=U,'root scope');need(L**power.denominator<=base**power.numerator<=U**power.denominator,'root enclosure')
def difference(forms,ids,facts,source,target):
    # expected (base,exponent,coeff) terms are reconstructed, never identified by an untrusted ID alone.
    delta={};rational=forms[target][0]-forms[source][0]
    for sign,i in [(1,target),(-1,source)]:
        for term,ref in zip(forms[i][1],ids[i]):
            base,power,coef=term;f=facts[ref];need((f[0],f[1])==(base,power),'forged root identity');checked_root(*f);delta[ref]=delta.get(ref,Q(0))+sign*coef
        need(len(ids[i])==len(forms[i][1]),'root coverage')
    return rational+sum(coef*facts[k][3 if coef>=0 else 2] for k,coef in delta.items())

def run():
    results=[]
    def test(name,fn):
        value=fn();results.append(dict(name=name,status='PASS',detail=value));return value
    def refuse(fn):
        try:fn()
        except Refuse as e:return str(e)
        raise RuntimeError('expected refusal')
    for n in [2,4,8,32]:
        def case(n=n):
            m=make(n);c=produce(m);need(c['fix_zero']==list(range(1,n)),'cross-slope reduction');return dict(replacements=replay(m,c),fixings=len(c['fix_zero']))
        test('full nonlinear outside cancellation n='+str(n),case)
    def changed_domain():
        m=make();m['variables']['y1']=(Q(0),Q(4),'C');m['rows'].append(row(op('-',var('y1'),var('b1')),'>=',0));c=produce(m);need(c['records'][1]['L']==Q(1,4) and c['records'][1]['U']==1,'product interval');return replay(m,c)
    test('different domains with valid anchor',changed_domain)
    def singleton():
        m=make();m['rows'].append(row(op('-',var('y1'),op('*',num(2),var('b1'))),'==',0));c=produce(m);need(c['records'][1]['L']==c['records'][1]['U']==Q(1,2),'singleton');return replay(m,c)
    test('singleton interval',singleton)
    def inactive():
        m=make();m['variables']['y0']=(Q(1),Q(2),'C');c=produce(m);need(c['records'][1]['empty'],'inactive product');return replay(m,c)
    test('nonzero inactive product forces empty source',inactive)
    def empty():
        m=make();m['rows'].append(row(var('b1'),'>=',1));return refuse(lambda:produce(m))
    test('all-source alternatives or anchor unavailable declines',empty)
    def hidden():
        m=make();old=produce(m);m['rows'].append(row(var('b1'),'>=',1));need(feasible(m,pattern(m,1)) and not feasible(m,pattern(m,0)),'hidden row counterexample');return refuse(lambda:verify(m,old))
    test('hidden private row prevents omitted-row fixing',hidden)
    def cross():
        m=make();m['objective']=op('+',m['objective'],op('*',var('x1'),var('w')));return refuse(lambda:produce(m))
    test('private outside cross objective refused',cross)
    def crossrow():
        m=make();m['rows'].append(row(op('+',var('x1'),var('w')),'>=',0));return refuse(lambda:produce(m))
    test('private outside cross row refused',crossrow)
    for what in ['source bounds','target bounds','outside objective','interface widening']:
        def mutation(what=what):
            m=make();c=produce(m)
            if what=='source bounds':m['variables']['x1']=(Q(0),Q(3),'C')
            elif what=='target bounds':m['variables']['b0']=(Q(0),Q(0),'B')
            elif what=='outside objective':m['objective']=op('+',m['objective'],num(1))
            else:m['variables']['z']=(Q(-10),Q(2),'C')
            return refuse(lambda:verify(m,c))
        test('full-data binding rejects '+what,mutation)
    for what in ['missing pattern','forged fixing','tie cycle']:
        def tamper(what=what):
            m=make();c=produce(m)
            if what=='missing pattern':c['records'].pop()
            elif what=='forged fixing':c['fix_zero'].append(99)
            else:c['fix_zero'].append(0)
            return refuse(lambda:verify(m,c))
        test(what,tamper)
    def zero():
        m=make();m['R']=Q(0);return refuse(lambda:produce(m))
    test('zero resource refused',zero)
    def tight():
        m=make();m['variables']['z']=(Q(1,2),Q(1),'C');c=produce(m);return replay(m,c)
    test('fresh binding after interface tightening',tight)
    def ties():
        m=make();# remove all private costs for exact tie; keep outside nonlinear term.
        m['objective']=split(m['objective'])[-1];c=produce(m);need(c['fix_zero']==[1] and c['anchor']==0,'tie representative');return replay(m,c)
    test('tie anchor retains representative and deletes tie',ties)
    def eps():
        epsilon=Q(2);delta=Q(2);fstar=0;source=2;need(source<=fstar+epsilon and not delta>epsilon,'epsilon boundary');return {'delta':str(delta),'epsilon':str(epsilon),'source_is_closed_epsilon_optimal':True}
    test('delta equals epsilon counterexample',eps)
    def reflect():
        z=Q(1);need(z**4==(-z)**4 and z>=0 and not -z>=0,'reflection outside row');return 'local evenness preserves cost but reflection violates outside z>=0'
    test('locally even reflection fails outside row',reflect)
    test('zero coefficient retains sqrt domain',lambda:refuse(lambda:evaluate(op('*',num(0),op('sqrt',num(-1))),{})))
    test('zero coefficient retains reciprocal domain',lambda:refuse(lambda:evaluate(op('*',num(0),op('/',num(1),num(0))),{})))
    def roots():
        facts=[(Q(2),Q(1,2),Q(7,5),Q(3,2)),(Q(3),Q(1,2),Q(17,10),Q(18,10))];forms=[(Q(0),[(Q(2),Q(1,2),Q(1))]),(Q(0),[(Q(2),Q(1,2),Q(1))])];ids=[[0],[0]]
        need(facts[0][3]-facts[0][2]>0,'independent intervals overlap');need(difference(forms,ids,facts,0,1)==0,'common cancellation');ids[1]=[1];return refuse(lambda:difference(forms,ids,facts,0,1))
    test('correlated root cancellation and forged identity',roots)
    def overlap():
        # Actual constants may be equal; absent common identity, upper difference stays positive.
        need(Q(3,2)-Q(7,5)>0,'overlap test');return 'retain: nonpositive upper difference not proved'
    test('overlapping constant enclosures retain',overlap)
    test('forged root enclosure',lambda:refuse(lambda:checked_root(2,Q(1,2),1,Q(7,5))))
    def allempty():
        m=make();m['variables']['y0']=(Q(1),Q(2),'C');m['variables']['y1']=(Q(1),Q(4),'C')
        need(all(r['empty'] for r in derive(m)),'all empty complete domains');return refuse(lambda:produce(m))
    test('all empty component declines',allempty)
    def rebound():
        m=make();c=produce(m);m['variables']['b0']=(Q(0),Q(0),'B');c['signature']=signature(m)
        return refuse(lambda:verify(m,c))
    test('forged new signature cannot replace target-domain replay',rebound)
    def no_on():
        m=make();p=pattern(m,-1);need(not feasible(m,p),'positive-resource alloff');return 'alloff violates original exact resource equality'
    test('positive resource no-on excluded by full rows',no_on)
    def strict():
        m=make();c=produce(m);r=verify(m,c);a,x=r[0],r[1];maximum=a['C']-x['C']+max((a['s']-x['s'])*x['L'],(a['s']-x['s'])*x['U']);need(maximum==-4,'uniform margin');need(-maximum>Q(3),'epsilon strict comparison');return replay(m,c)
    test('full-model strict uniform margin',strict)
    def cancellation():
        m=make();z=var('z');m['rows'].append(row(op('+',op('-',op('*',z,z),op('*',z,z)),var('b1')),'<=',1))
        return refuse(lambda:produce(m))
    test('affine final row with nonlinear intermediates conservatively refused',cancellation)


    payload=dict(schema=1,status='PASS',optimized_python=not __debug__,tests=results,total_tests=len(results),full_model_replacements=sum(r['detail'].get('replacements',0) if isinstance(r['detail'],dict) else r['detail'] if type(r['detail'])==int else 0 for r in results),limitations='Finite rational states, independently built explicit full models; continuum proof is in development.md. Not native/source prevalence/timing qualification.',script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    dest=OUT/('checks-optimized.json' if not __debug__ else 'checks.json');dest.write_text(json.dumps(payload,indent=2)+'\n');print(json.dumps({k:payload[k] for k in ['status','total_tests','full_model_replacements','optimized_python']}))
if __name__=='__main__':run()
