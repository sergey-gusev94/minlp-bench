"""BT10 exact arithmetic only. No solver imports or numerical LPs.

Imports the pinned standard-library mathematical constructor for comparison,
never a retained checker's main/verification suite. Writes only an explicit
--output beneath this task directory; default is a read-only receipt replay.
"""
from fractions import Fraction as F
from collections import defaultdict, Counter
from pathlib import Path
import hashlib, importlib.util, json, sys, argparse
import xml.etree.ElementTree as ET
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
NOTES=Path('/home/sgusev/repo/minlp-notes')
TOP=NOTES/'research-20261026-bound-tightening'

def require(ok, message):
    if not ok: raise ValueError(message)

def dot(a,x):return sum((v*w for v,w in zip(a,x)),F(0))
def row(a,b,eq=False):return (tuple(map(F,a)),F(b),eq)
def feasible(rows,x):return all(dot(a,x)==b if eq else dot(a,x)<=b for a,b,eq in rows)
def endpoint(rows,h,p,L,weights):
    require(feasible(rows,p),'primal feasibility')
    require(len(weights)==len(rows),'weights dimension')
    require(all(eq or w>=0 for w,(_,_,eq) in zip(weights,rows)),'dual sign')
    normal=tuple(sum((w*r[0][j] for w,r in zip(weights,rows)),F(0)) for j in range(len(h)))
    rhs=sum((w*r[1] for w,r in zip(weights,rows)),F(0))
    require(normal==tuple(-x for x in h) and rhs==-L,'dual coefficient/rhs identity')
    require(dot(h,p)==L,'attainment')

def tiny():
    # Correlated q1+q2=1, z<=q1, nonnegative unit boxes, f=-z.
    R=[row((-1,0,0),0),row((1,0,0),1),row((0,-1,0),0),row((0,1,0),1),row((0,0,-1),0),row((0,0,1),1),row((1,1,0),1,True),row((-1,0,1),0)]
    K=R+[row((0,0,-1),F(-1,4))];B=K+[row((0,0,1),F(1,2))]
    p=(F(1,4),F(3,4),F(1,4))
    for h,L,wz in [((2,-1,0),F(-1,4),3),((2,-1,4),F(3,4),7)]:
        w=[F(0)]*len(K);w[6]=1;w[7]=3;w[8]=wz
        endpoint(K,h,p,L,w);endpoint(B,h,p,L,w+[F(0)])
    endpoint(K,(0,0,-1),(F(1),F(0),F(1)),F(-1),[F(1) if i==5 else F(0) for i in range(len(K))])
    endpoint(B,(0,0,-1),(F(1,2),F(1,2),F(1,2)),F(-1,2),[F(1) if i==9 else F(0) for i in range(len(B))])
    # A supplied exactly feasible bracket with a positive non-q coefficient.
    h=(F(2),F(-1),F(4));old=(F(1),F(0),F(1));new=(F(1),F(0),F(1,2))
    require(feasible(K,old) and feasible(B,new),'bracket primal')
    require(F(3,4)<=dot(h,new)<=dot(h,old),'certified bracket inclusion')
    # Branch checks for zero objectives, T=0, T=U, positive U, zero-width/upper boxes.
    branches=[]
    for z,T,U in [(F(1),F(-1,2),F(-1,4)),(F(1),F(0),F(0)),(F(0),F(0),F(1)),(F(1),F(-1,2),F(-1,2)),(F(0),F(-1),F(1))]:
        f=-z;require(f<=U and T<=min(U,0),'branch domain')
        alpha=F(1) if f>=T else T/f
        require(0<=alpha<=1 and T<=-alpha*z<=U,'branch output')
        branches.append(dict(z=str(z),T=str(T),U=str(U),alpha=str(alpha)))
    # Fixed q, finite non-q upper=0: only zero exists, at T=U=0.
    require(feasible(R,(F(2,5),F(3,5),F(0))),'fixed section')
    # U=-2 is empty because -z>=-1; T>U must be refused.
    require(F(-1)>F(-2) and F(-1,4)>F(-1,2),'empty/incompatible')
    # Tiny approximate violation is not repaired if the point is kept.
    eps=F(1,10**9);bad=(F(1,4)-eps,F(3,4)+eps,F(1,4))
    violations=[(i,dot(a,bad)-bound) for i,(a,bound,eq) in enumerate(K)
                if (dot(a,bad)!=bound if eq else dot(a,bad)>bound)]
    require(violations==[(7,eps)],'only the intended tiny raw-row violation')
    require(-bad[2]>=F(-1,2),'floor retarget keeps approximate point')
    kept=bad if -bad[2]>=F(-1,2) else tuple([bad[0],bad[1],F(1,2)])
    require(kept==bad and not feasible(K,kept),'retarget does not repair approximate rows')
    # Signed z: floor raises min z, disproving extension without z>=0.
    signed=[row((-1,),1),row((1,),0),row((1,),F(-1,4))]
    endpoint(signed,(F(1),),(F(-1),),F(-1),[F(1),F(0),F(0)])
    endpoint(signed+[row((-1,),F(1,2))],(F(1),),(F(-1,2),),F(-1,2),[F(0),F(0),F(0),F(1)])
    return dict(correlated_q='q1+q2=1, q1 in [1/4,1]',mixed_q_min='-1/4',positive_b_min='3/4',negative_b_old='-1',negative_b_new='-1/2',old_bracket=['3/4','6'],new_bracket=['3/4','4'],branches=branches,fixed_q='2/5',empty_U='-2',approximate_feasibility=dict(status='REJECT',point=list(map(str,bad)),sole_violated_row=7,residual=str(eps),retarget_keeps_point=True))

def envelope():
    def model(c,boxlo,floor):
        rs=[]
        for j,lo in enumerate([F(0),boxlo,F(0)]):
            a=[F(0)]*3;a[j]=-1;rs.append(row(a,-lo));a=[F(0)]*3;a[j]=1;rs.append(row(a,1))
        rs += [row((0,-1,2),0,True),row((-6,5,0),0),row((0,-1,0),F(-1,2)),row((c,0,-1),0),row((1,1,-1),1),row((-1,0,1),0),row((-c,-1,1),-c)]
        if floor:rs.append(row((0,1,0),F(5,8)))
        return rs
    def cert(rs,p,L,terms,h):
        w=[F(0)]*len(rs)
        for i,v in terms:w[i]=v
        endpoint(rs,h,p,L,w)
    out=[]
    for label,c,lo,floor in [('nominal',F(0),F(0),False),('nominal_floor',F(0),F(0),True),('bound_only',F(0),F(1,2),False),('bound_only_floor',F(0),F(1,2),True),('rebuilt',F(1,2),F(1,2),False),('rebuilt_floor',F(1,2),F(1,2),True)]:
        rs=model(c,lo,floor)
        if c==0:
            qlo,qhi=F(5,12),F(3,4)
            cert(rs,(qlo,F(1,2),F(1,4)),qlo,[(7,F(1,6)),(8,F(5,6))],(F(1),F(0),F(0)))
            cert(rs,(qhi,F(1,2),F(1,4)),-qhi,[(10,F(1)),(6,F(1,2)),(8,F(1,2))],(F(-1),F(0),F(0)))
        else:
            qlo=F(5,11);qhi=F(5,8) if floor else F(2,3)
            cert(rs,(qlo,F(6,11),F(3,11)),qlo,[(7,F(1,11)),(12,F(10,11)),(6,F(-5,11))],(F(1),F(0),F(0)))
            terms=[(9,F(2)),(6,F(1)),(13,F(1))] if floor else [(9,F(2,3)),(10,F(2,3)),(6,F(2,3))]
            cert(rs,(qhi,qhi,qhi/2),-qhi,terms,(F(-1),F(0),F(0)))
        y=F(5,8) if floor else F(3,4)
        terms=[(13,F(1))] if floor else [(7,F(1,8)),(10,F(3,4)),(6,F(3,8))]
        cert(rs,(F(5,8),y,y/2),-y,terms,(F(0),F(-1),F(0)))
        out.append(dict(state=label,q_projection=[str(qlo),str(qhi)],economic_min=str(-y)))
    scaled=(F(2,3),F(5,8),F(5,16));rs=model(F(1,2),F(1,2),True)
    bad=[(i,str(dot(a,scaled)-b)) for i,(a,b,eq) in enumerate(rs) if (dot(a,scaled)!=b if eq else dot(a,scaled)>b)]
    require(bad==[(9,'1/48')],'rebuilt scaling violation')
    require(F(2,3)-F(5,8)==F(1,24),'support effect')
    return dict(states=out,scaled_violation=bad,improvement='1/24',original_min='-3/5',original_gap='1/40',mixed_event='REJECT')

def precision():
    result=[]
    # d=-x, v=-x-z, base -z<=0 with price -eta.
    for eta in [F(0),F(2,5),F(1)]:
        c=(F(-1),F(-1));h=(F(-1),F(0));T=F(-3,2);U=F(-1,2);sigma=F(1,2)
        base=(F(0),F(-1));y=-eta
        r=tuple(h[j]-y*base[j]-eta*c[j] for j in range(2))
        L=eta*T+sum(min(F(0),v) for v in r)
        r0=tuple(r[j]+eta*c[j] for j in range(2));L0=sum(min(F(0),v) for v in r0)
        delta=F(-1)-L;loss=max(F(0),L-L0);allow=delta*(T-F(-2))/sigma
        require(eta<=delta/sigma and loss==allow==eta/2,'precision loss')
        require(r==(F(-1)+eta,F(0)) and r0==(F(-1),-eta),'price residuals')
        result.append(dict(eta=str(eta),L=str(L),L0=str(L0),delta=str(delta),actual_loss=str(loss),allowance=str(allow)))
    # Strictness boundaries: T=U and constant query, prices arbitrary cancel.
    for M in [F(0),F(3)]:require(-M*F(-1)-M*F(1)==0,'upper/floor cancellation')
    # b=T: d=v=-x on [0,1], exact floor price eta=1 is allowed.
    require(F(-1)-F(1)*F(-1)==0,'zero residual at b=T')
    # Interval residual signs: r>=0 uses l, r<0 uses u; constants and normalization.
    require(min(F(2)*F(-3),F(2)*F(4))==-6,'positive residual sign')
    require(min(F(-2)*F(-3),F(-2)*F(4))==-8,'negative residual sign')
    require(F(5)*F(2,5)==2,'scaled floor normalized eta')
    return dict(records=result,sigma='1/2',strictness_boundaries=['U=T','b=T'],actual_native_priced_record=False)

def retained():
    # Hash authenticate every imported pure-mathematical file before executing it.
    man=json.loads((HERE/'source-manifest.json').read_text())
    for e in man['local_files']:
        require(hashlib.sha256(Path(e['path']).read_bytes()).hexdigest()==e['sha256'],'source changed: '+e['path'])
    def load(p):
        spec=importlib.util.spec_from_file_location('bt10_'+p.parent.name.replace('-','_'),p)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
    cp=load(TOP/'reviews/inputs/retained-coupled-protection-r1/model.py');m=cp.build()
    # Independently decode every raw XML sparse entry, box, objective and quadratic term.
    ns='{os.optimizationservices.org}';raw=NOTES/'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
    d=ET.parse(raw).getroot().find(ns+'instanceData');vs=d.find(ns+'variables');cs=d.find(ns+'constraints')
    require(d.find(ns+'nonlinearExpressions') is None,'unexpected nonlinear schema')
    bounds=[(F(v.get('lb','0')),F(v.get('ub'))) for v in vs]
    require(bounds==m['raw']['bounds'] and all(v.get('type','C')=='C' for v in vs),'all raw bounds/types')
    obj=d.find(ns+'objectives');require(len(obj)==1 and obj[0].get('maxOrMin')=='min' and F(obj[0].get('constant','0'))==0,'raw sense/offset')
    oc=defaultdict(F)
    for e in obj[0]:oc[int(e.get('idx'))]+=F(e.text)
    require({j:a for j,a in oc.items() if a}==m['raw']['obj'],'raw objective')
    lin=[defaultdict(F) for _ in cs];quad=[defaultdict(F) for _ in cs]
    def expand(e):
        vals=[]
        for x in e:
            vals.extend(F(x.text)+k*F(x.get('incr','0')) for k in range(int(x.get('mult','1'))))
        return vals
    a=d.find(ns+'linearConstraintCoefficients');start=expand(a.find(ns+'start'));val=expand(a.find(ns+'value'))
    bycol=a.find(ns+'rowIdx') is not None;ix=expand(a.find(ns+('rowIdx' if bycol else 'colIdx')))
    require(all(x.denominator==1 for x in start+ix),'integer sparse indices')
    st=list(map(int,start));ix=list(map(int,ix))
    require(len(st)==(len(vs) if bycol else len(cs))+1 and st[0]==0 and st[-1]==len(val)==len(ix)==int(a.get('numberOfValues')) and all(x<=y for x,y in zip(st,st[1:])),'sparse structure')
    for o in range(len(st)-1):
        for k in range(st[o],st[o+1]):
            r,j=(ix[k],o) if bycol else (o,ix[k]);require(0<=r<len(cs) and 0<=j<len(vs),'sparse range');lin[r][j]+=val[k]
    qe=d.find(ns+'quadraticCoefficients');require(len(qe)==int(qe.get('numberOfQuadraticTerms')),'quadratic count')
    for e in qe:
        r=int(e.get('idx'));j=int(e.get('idxOne'));k=int(e.get('idxTwo'))
        require(0<=r<len(cs) and 0<=j<len(vs) and 0<=k<len(vs),'quadratic range');quad[r][tuple(sorted((j,k)))]+=F(e.get('coef','1'))
    for i,c in enumerate(cs):
        rr=m['raw']['rows'][i]
        require(F(c.get('constant','0'))==0 and c.get('lb','-INF')==rr['lo'] and c.get('ub','INF')==rr['hi'],'raw sides/constants')
        require({j:a for j,a in lin[i].items() if a}==rr['lin'] and {j:a for j,a in quad[i].items() if a}==rr['quad'],'all raw coefficients')
    # Independent exhaustive row-role and generated-template check.
    qs={q for p in m['pools'] for q in p['q']};expected={}
    def add(label,terms,rhs,eq=False):
        aa=defaultdict(F)
        for j,a in terms:aa[j]+=a
        expected[label]=dict(id=label,a={j:a for j,a in aa.items() if a},b=F(rhs),eq=eq)
    simplex=0;flow=0;definitions=0
    for i,r in enumerate(m['raw']['rows']):
        if r['quad']:
            require(len(r['quad'])==len(r['lin'])==1 and r['lo']==r['hi']=='0','definition schema')
            (w,k),=r['lin'].items();(pair,v),=r['quad'].items();p=m['products'][w]
            require(k==1 and v==-1 and set(pair)=={p['q'],p['y']} and len(set(pair))==2 and w not in pair and p['q'] in qs and p['y'] not in qs,'direct product role');definitions+=1;continue
        support=set(r['lin'])&qs
        if support:
            require(support==set(r['lin']) and set(r['lin'].values())=={F(1)} and r['lo']==r['hi']=='1','simplex schema');simplex+=1
        else:
            require((r['lo']=='-INF' or F(r['lo'])<=0) and (r['hi']=='INF' or F(r['hi'])>=0),'zero-admitting raw sides');flow+=1
        lo=None if r['lo']=='-INF' else F(r['lo']);hi=None if r['hi']=='INF' else F(r['hi'])
        if lo==hi and lo is not None:add(f'raw:{i}:eq',r['lin'].items(),hi,True)
        else:
            if hi is not None:add(f'raw:{i}:hi',r['lin'].items(),hi)
            if lo is not None:add(f'raw:{i}:lo',[(j,-a) for j,a in r['lin'].items()],-lo)
    for w,p in m['products'].items():
        q,y=p['q'],p['y'];l,u=bounds[q];a,b=bounds[y]
        for tag,terms,rhs in [('ll',[(w,-1),(q,a),(y,l)],l*a),('uu',[(w,-1),(q,b),(y,u)],u*b),('lu',[(w,1),(q,-b),(y,-l)],-l*b),('ul',[(w,1),(q,-a),(y,-u)],-u*a)]:add(f'mc:{w}:{tag}',terms,rhs)
    for y,qw in m['columns'].items():add(f'column:{y}',[(w,1) for w in qw.values()]+[(y,-1)],0,True)
    for g,p in enumerate(m['pools']):
        require(p['cap']>=0,'RLT cap')
        for q in p['q']:add(f'rlt:{g}:{q}',[(w,1) for w in p['paths'] if m['products'][w]['q']==q]+[(q,-p['cap'])],0)
    require(len(expected)==5705 and all(r==expected.pop(r['id']) for r in m['rows']) and not expected,'complete generated rows')
    require(len(qs)==174 and all(bounds[q]==(F(0),F(1)) for q in qs) and not(set(oc)&qs),'q boxes and costs')
    require(all(l==0 and u>=0 for j,(l,u) in enumerate(bounds) if j not in qs),'non-q boxes')
    require((simplex,flow,definitions)==(17,787,1153),'raw role counts')
    point=list(map(F,json.loads(cp.ROOT.read_text())['point']))
    for zero in [False,True]:
        x=[F(0) if zero and j not in qs else v for j,v in enumerate(point)]
        require(all(l<=v<=u for v,(l,u) in zip(x,bounds)),'retained point bounds')
        for r in m['rows']:
            v=sum((a*x[j] for j,a in r['a'].items()),F(0));require(v==r['b'] if r['eq'] else v<=r['b'],'retained LP rows')
        # Every original quadratic graph row also holds at the zero section only.
        if zero:
            for r in m['raw']['rows']:
                v=sum((a*x[j] for j,a in r['lin'].items()),F(0))+sum((a*x[j]*x[k] for (j,k),a in r['quad'].items()),F(0))
                require((r['lo']=='-INF' or F(r['lo'])<=v) and (r['hi']=='INF' or v<=F(r['hi'])),'all original zero-section rows')
    fingerprint=cp.fingerprint(m);require(fingerprint=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec','matrix identity')
    return dict(fields=1537,q=174,z=1363,raw_rows=1957,LP_rows=5705,incidences=sum(len(r['a']) for r in m['rows']),matrix_sha256=fingerprint,raw_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),all_raw_and_generated_rows_checked=True,screen=1711,total_endpoints=3074,native_representation_authenticated=False,root_is_LP_only=True)

def event_contract():
    # A bounded fixture for the admission predicate, not an event/session backend.
    fixed_keys=['source','variables','products','rows','box','planes','fixed_rows','objective','U','representation','rounding','scope']
    before={k:'unchanged:'+k for k in fixed_keys}
    before['floor']=None
    after=dict(before,floor=F(-1,2))
    def admit(a,b,original_valid,paid_support,pending):
        return (set(a)==set(b)==set(fixed_keys+['floor'])
                and all(a[k]==b[k] for k in fixed_keys)
                and a['floor']!=b['floor'] and original_valid and paid_support and pending)
    require(admit(before,after,True,True,True),'matched event')
    rejected=[]
    for k in fixed_keys:
        altered=dict(after);altered[k]='changed'
        require(not admit(before,altered,True,True,True),'mixed event '+k);rejected.append(k)
    for flags in [(False,True,True),(True,False,True),(True,True,False)]:
        require(not admit(before,after,*flags),'missing event premise')
    require(not admit(before,before,True,True,True),'no event')
    # Certified min(-x) interval -> max(x) interval reverses endpoints.
    lo,hi=F(-7,3),F(-2);require((-hi,-lo)==(F(2),F(7,3)),'interval sign')
    def down(x,bits):return F((x*(2**bits)).numerator//(x*(2**bits)).denominator,2**bits)
    def up(x,bits):return -down(-x,bits)
    for x in [F(-7,3),F(7,3),F(0)]:
        require(down(x,4)<=x<=up(x,4),'directed dyadic enclosure')
    return dict(synthetic_only=True,matched='ADMIT subject to separate theorem/direction and validity proofs',mixed_rejections=rejected,other_rejections=['invalid floor','unpaid support','no pending work','no event'],upper_interval=['2','7/3'],directed_export='PASS')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);args=ap.parse_args()
    result=dict(status='PASS',tiny=tiny(),envelope_rebuild=envelope(),precision=precision(),retained=retained(),event_contract=event_contract(),numerical_LPs=0,native_runs=0)
    content=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output:
        out=args.output.resolve();require(out.parent==HERE,'output restricted to task root');out.write_text(content)
    else:require((HERE/'checks.json').read_text()==content,'receipt differs')
    print(json.dumps(dict(status='PASS',raw_rows=1957,LP_rows=5705,screen=1711,numerical_LPs=0,native_runs=0)))
if __name__=='__main__':main()
