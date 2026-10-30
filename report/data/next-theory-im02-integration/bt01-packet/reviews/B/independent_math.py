"""Reviewer B: independent exact checks. Standard library; no packet/solver imports."""
from fractions import Fraction as Q
from itertools import product
import json, random, math
from pathlib import Path
rng=random.Random(20261030)
counts={}
def activity(a,p): return sum((x*y for x,y in zip(a,p)),Q(0))
def lagrange_max(rows,weights,c,box):
    # Maximize the full affine Lagrangian by visiting box corners; no residual evaluator.
    return max(activity(c,p)+sum((w*(b-activity(a,p)) for (a,b),w in zip(rows,weights)),Q(0)) for p in product(*box))
def facets(box,i,j,k):
    ans=[]
    for ci,cj in product((0,1),repeat=2):
        aa,bb=box[i][ci],box[j][cj];sgn=1 if ci==cj else -1
        vec=[Q(0)]*len(box);vec[i]+=sgn*bb;vec[j]+=sgn*aa;vec[k]-=sgn
        ans.append((tuple(vec),sgn*aa*bb))
    return ans
# Combined fixed, McCormick, explicit-bound and cutoff rows. Auxiliary residuals arbitrary.
for n in range(400):
    old=[(Q(-4),Q(5)),(Q(-3),Q(4)),(Q(-30),Q(30)),(Q(-30),Q(30))]
    new=[(Q(rng.randint(-4,0)),Q(rng.randint(0,5))),(Q(rng.randint(-3,0)),Q(rng.randint(0,4))),(Q(-29),Q(29)),(Q(-28),Q(28))]
    j=0 if n%2 else 1
    r0=facets(old,0,j,2)+facets(old,1,1,3)
    r1=facets(new,0,j,2)+facets(new,1,1,3)
    w=[Q(rng.randint(0,5),7) for _ in r0]
    incid=[[] for _ in old];g=Q(0)
    for off,ii,jj in [(0,0,j),(4,1,1)]:
        for k,(a,b) in enumerate(product((0,1),repeat=2)):
            da=new[ii][a]-old[ii][a];db=new[jj][b]-old[jj][b];s=1 if a==b else -1
            incid[ii].append(-w[off+k]*s*db);incid[jj].append(-w[off+k]*s*da)
            g+=w[off+k]*abs(da*db)
    boxgain=Q(0)
    for k in range(4):
        for side in [0,1]:
            a=tuple(Q((-1 if side==0 else 1) if t==k else 0) for t in range(4));v=Q(rng.randint(0,5),11)
            r0.append((a,(-old[k][0] if side==0 else old[k][1])));r1.append((a,(-new[k][0] if side==0 else new[k][1])));w.append(v)
            boxgain+=v*((new[k][0]-old[k][0]) if side==0 else (old[k][1]-new[k][1]))
    cut=tuple(Q(rng.randint(-3,3)) for _ in range(4));eta=Q(rng.randint(0,7),9);du=Q(rng.randint(0,5),3)
    r0.append((cut,Q(9)));r1.append((cut,Q(9)-du));w.append(eta)
    fixed=(tuple(Q(rng.randint(-2,2)) for _ in range(4)),Q(6));r0.append(fixed);r1.append(fixed);w.append(Q(3,8))
    c=tuple(Q(rng.randint(-2,2),3) for _ in range(4));q0=[c[t]-sum((ww*a[t] for (a,_),ww in zip(r0,w)),Q(0)) for t in range(4)]
    for k,v in enumerate(q0): incid[k].append(v)
    hg=lambda box: max(activity(q0,p) for p in product(*box))
    cancel=sum(((new[k][1]-new[k][0])*min(sum((v for v in vs if v>0),Q(0)),-sum((v for v in vs if v<0),Q(0))) for k,vs in enumerate(incid)),Q(0))
    d0=lagrange_max(r0,w,c,old);d1=lagrange_max(r1,w,c,new)
    assert d1==d0-eta*du-boxgain-g-(hg(old)-hg(new))-cancel
    assert d1<=d0
    # Verify containment on new full-box corners via old-minus-new slacks.
    for p in product(*new):
        assert all(b0-activity(a0,p)>=b1-activity(a1,p) for (a0,b0),(a1,b1) in zip(r0,r1))
counts['combined_gain_and_containment_instances']=400

def projection(rows,target):
    # Fourier-Motzkin elimination of the other coordinate; independent of vertices.
    flat=[];pos=[];neg=[]
    for a,b in rows:
        aa,bb=a[target],a[1-target]
        if bb>0:pos.append((aa,bb,b))
        elif bb<0:neg.append((aa,bb,b))
        else:flat.append((aa,b))
    for a,b,c in pos:
        for d,e,f in neg:flat.append((a*(-e)+d*b,c*(-e)+f*b))
    lo=None;hi=None
    for a,b in flat:
        if not a:
            if b<0:return None
        elif a>0:hi=b/a if hi is None else min(hi,b/a)
        else:lo=b/a if lo is None else max(lo,b/a)
    if lo is None or hi is None:raise AssertionError('finite boxes expected')
    return None if lo>hi else (lo,hi)

def slice_range(rows,target,x):
    lo=None;hi=None
    for a,b in rows:
        v=a[1-target];rhs=b-a[target]*x
        if not v:
            if rhs<0:return None
        elif v>0:hi=rhs/v if hi is None else min(hi,rhs/v)
        else:lo=rhs/v if lo is None else max(lo,rhs/v)
    return None if lo>hi else (lo,hi)
nonempty=empty=brackets=slices=0
for n in range(240):
    l=Q(rng.randint(-5,0));u=Q(rng.randint(0,5));box=[(l,u),(Q(-100),Q(100))]
    rows=facets(box,0,0,1)+[((Q(1),Q(0)),u),((Q(-1),Q(0)),-l),((Q(0),Q(1)),Q(100)),((Q(0),Q(-1)),Q(100))]
    rows += [(tuple(Q(rng.randint(-3,3)) for _ in range(2)),Q(rng.randint(-4,7))) for _ in range(3)]
    weights=[Q(rng.randint(0,4),5) for _ in rows]
    for axis in [0,1]:
        interval=projection(rows,axis)
        if interval is None:empty+=1;continue
        nonempty+=1
        for sign in [-1,1]:
            value=interval[sign==1];other=slice_range(rows,axis,value);assert other is not None
            p=[Q(0),Q(0)];p[axis]=value;p[1-axis]=other[0]
            assert all(activity(a,p)<=b for a,b in rows)
            c=tuple(Q(sign if k==axis else 0) for k in range(2));h=sign*value;d=lagrange_max(rows,weights,c,box)
            assert d>=h and activity(c,p)==h
            cap=min(d,max(sign*box[axis][0],sign*box[axis][1]));assert h<=cap
            gap=cap-h;assert gap>=0
            brackets+=1
        for x in [interval[0],interval[1],sum(interval)/2,interval[0]-1,interval[1]+1]:
            sl=slice_range(rows,axis,x);assert (sl is not None)==(interval[0]<=x<=interval[1]);slices+=1
counts.update(projected_feasible_cases=nonempty,projected_empty_cases=empty,signed_support_brackets=brackets,full_row_slice_cases=slices)
# Directed conversion of upper and lower exports, including signed values and subnormal ties.
for q in [Q(1,10),Q(-1,10),Q(1,2**1075),Q(-1,2**1075),Q(2**53+1),Q(-(2**53+1)),Q(0),Q(71,64)]:
    f=float(q);up=f if Q.from_float(f)>=q else math.nextafter(f,math.inf)
    down=f if Q.from_float(f)<=q else math.nextafter(f,-math.inf)
    assert Q.from_float(down)<=q<=Q.from_float(up)
    assert -Q.from_float(up)<=-q
counts['outward_two_sided_exports']=8
# Retained adverse examples and stronger-reading attacks.
assert Q(1)+max(Q(0),Q(1))==2  # removed normal, same feasible box
assert Q(1,2)+max(Q(0),Q(1,2)*2)==Q(3,2)  # untransformed scale
assert 2*Q(5,4)*Q(5,4)-1>Q(5,4)**2  # old point, rebuilt tangent
assert Q(1,4)*Q(5,4)**2+Q(1,4)+Q(3,8)*Q(5,4)==Q(71,64)
assert (Q(5,4)**2+1)/(2*Q(5,4))==Q(41,40)
assert slice_range(facets([(Q(0),Q(5,4)),(Q(-4),Q(4))],0,0,1)+[((Q(0),Q(1)),Q(1,2))],0,Q(1)) is None
counts['named_adverse_groups']=6
out={'status':'PASS','counts':counts,'authority':'independent exact mathematics; Fourier-Motzkin projection and full affine corner maximization; no solver imports or execution'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
