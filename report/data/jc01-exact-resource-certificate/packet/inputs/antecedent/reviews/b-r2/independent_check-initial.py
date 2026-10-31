"""Reviewer B-r2 original exact checks; standard library only; no saved code imports."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations, permutations
import hashlib, json, math, random, re, subprocess
HERE=Path(__file__).resolve().parent
P=HERE.parent.parent
HASH='ba6396e77c071169417293990709c1e257c0c48a33c6e1202ac09559bccabc19'
manifest=P/'FINAL-CONTENT.json'
assert hashlib.sha256(manifest.read_bytes()).hexdigest()==HASH
frozen=json.loads(manifest.read_text())
assert len(frozen['files'])==52 and not frozen['ready_for_code'] and frozen['report_integration_pending']
for f in frozen['files']:
    data=(P/f['path']).read_bytes()
    assert len(data)==f['bytes'] and hashlib.sha256(data).hexdigest()==f['sha256'], f['path']
identities=json.loads((P/'input-manifest.json').read_text()); authority_count=0
for f in identities:
    if 'file' not in f: continue
    auth=f['authority']
    if '@' in auth:
        repo,obj=auth.split('@',1)
        run=subprocess.run(['git','-C',repo,'show',obj],check=True,capture_output=True)
        data=run.stdout
    else:data=Path(auth).read_bytes()
    assert hashlib.sha256(data).hexdigest()==f['sha256'],auth
    assert data==(P/f['file']).read_bytes(),auth
    authority_count+=1
# Whole text-NL record parser. Expressions are recursive trees rather than expected line slices.
raw=(P/'inputs/stockcycle.nl').read_text()
lines=[line.partition('#')[0].strip() for line in raw.splitlines()]
header=[lines[0]]+[tuple(map(int,line.split())) for line in lines[1:10]]
assert header==['g3 0 1 0',(480,97,1,0,96),(0,1),(0,0),(0,48,0),(0,0,0,1),(432,0,0,0,0),(960,48),(3,4),(0,0,0,0,0)]
i=10
bounds=[]; starts={}; sides=[]; cn={}; on={}; J={}; G={}; cols=[]
def expr():
    global i
    line=lines[i];i+=1
    if line.startswith('n'):return ('n',F(line[1:]),F(float(line[1:])))
    if line.startswith('v'):return ('v',int(line[1:]))
    assert line.startswith('o')
    op=int(line[1:])
    if op==3:return ('/',expr(),expr())
    if op==54:
        n=int(lines[i]);i+=1
        return ('sum',tuple(expr() for _ in range(n)))
    raise AssertionError(('unsupported expression',line))
while i<len(lines):
    tag=lines[i];i+=1
    if tag=='b':
        bounds=[tuple(map(F,line.split())) for line in lines[i:i+480]];i+=480
    elif tag=='r':
        sides=[tuple(map(F,line.split())) for line in lines[i:i+97]];i+=97
    elif tag.startswith('x'):
        n=int(tag[1:]);starts=dict(tuple(map(F,line.split())) for line in lines[i:i+n]);i+=n
    elif tag.startswith('C'):cn[int(tag[1:])]=expr()
    elif tag.startswith('O'):
        o,sense=map(int,tag[1:].split());on[o]=(sense,expr())
    elif tag.startswith('k'):
        n=int(tag[1:]);cols=list(map(int,lines[i:i+n]));i+=n
    elif tag[0] in 'JG':
        r,n=map(int,tag[1:].split());row=[(int(line.split()[0]),F(line.split()[1])) for line in lines[i:i+n]];i+=n
        assert len(dict(row))==n
        (J if tag[0]=='J' else G)[r]=dict(row)
    else:raise AssertionError(('unrecognized record',tag))
D=tuple(map(F,(3,6,9,12,18,36,52,78,156)))
assert bounds==[(F(0),F(3),F(156))]*48+[(F(0),F(0),F(1))]*432
assert starts==dict.fromkeys(range(48),F(3))
assert sides==[(F(1),F(300))]+[(F(4),F(0))]*48+[(F(4),F(1))]*48
assert cn==dict.fromkeys(range(97),('n',F(0),F(0)))
assert set(on)=={0} and on[0][0]==0 and on[0][1][0]=='sum'
terms=on[0][1][1];assert len(terms)==48
costs=[];decimal_costs=[]
for j,t in enumerate(terms):
    assert t[0]=='/' and t[1][0]=='n' and t[2]==('v',j)
    decimal_costs.append(t[1][1]);costs.append(t[1][2]);assert costs[-1]>0
assert J[0]==dict.fromkeys(range(48),F(1))
for j in range(48):
    assert J[1+j]=={j:F(-1),**dict(zip(range(48+9*j,57+9*j),D))}
    assert J[49+j]==dict.fromkeys(range(48+9*j,57+9*j),F(1))
assert len(J)==97 and sum(map(len,J.values()))==960
assert cols==list(range(2,960,2)) and G=={0:dict.fromkeys(range(48),F(0))}
gms=(P/'inputs/stockcycle.gms').read_text()
eqs={int(n):re.sub(r'\s+','',s) for n,s in re.findall(r'e(\d+)\.\.(.*?);',gms,re.S)}
assert set(eqs)==set(range(1,99))
gc=re.findall(r'(\d+(?:\.\d+)?)\s*/\s*x(\d+)',re.search(r'e1\.\.(.*?);',gms,re.S)[1])
assert [int(j) for c,j in gc]==list(range(1,49)) and [F(c) for c,j in gc]==decimal_costs
assert [F(float(c)) for c,j in gc]==costs
assert eqs[1]=='-('+'+'.join(c+'/x'+j for c,j in gc)+')+objvar=E=0'
assert eqs[2]=='+'.join('x'+str(j) for j in range(1,49))+'=L=300'
for j in range(48):
    names=['b'+str(49+9*j+l) for l in range(9)]
    assert eqs[j+3]=='-x'+str(j+1)+'+'+'+'.join(str(int(d))+'*'+name for d,name in zip(D,names))+'=E=0'
    assert eqs[j+51]=='+'.join(names)+'=E=1'
assert '$include' in gms and "'%gams.u1%'" in gms and 'using %MINLP%' in gms
assert re.findall(r'b(\d+)',re.search(r'Binary Variables(.*?);',gms,re.S)[1])==list(map(str,range(49,481)))
for j in range(1,49):assert f'x{j}.lo = 3; x{j}.up = 156;' in gms
# Coefficient export and a signed-box proof checked on every corner.
def down(v):
    try: d=float(v)
    except OverflowError:return None
    if not math.isfinite(d) or abs(d)>=1e19:return None
    if F(d)>v:d=math.nextafter(d,-math.inf)
    if not math.isfinite(d):return None
    return F(d)
errors=[[c/d-down(c/d) for d in D] for c in costs]
loss=sum(max(e) for e in errors)
assert str(loss)=='7276171/351280770934898688'
assert sum(e!=0 for row in errors for e in row)==306
tiny=F(1,2**1074)
assert down(tiny/5)==0 and down(-tiny/5)==-tiny
assert down(F(10**400)) is None and down(F(10**19)) is None
rng=random.Random(2902);box_cases=0
for _ in range(80):
    a=[F(rng.randrange(-9,10),rng.randrange(1,8)) for _ in range(5)]
    aa=[F(float(x)) for x in a]
    boxes=[(F(rng.randrange(-6,0)),F(rng.randrange(0,7))) for _ in a]
    e=sum(max((v-u)*l,(v-u)*h) for u,v,(l,h) in zip(a,aa,boxes))
    b=F(-2,7);bb=down(b-e)
    for ys in product(*boxes):assert bb+sum(x*y for x,y in zip(aa,ys))<=b+sum(x*y for x,y in zip(a,ys))
    box_cases+=1
# Full finite choices and DP on small signed/duplicate selections; no stockcycle optimization.
choice_cases=0;resource_cases=0
for trial in range(70):
    ds=[tuple(F(rng.randrange(1,8)) for _ in range(rng.randrange(1,4))) for j in range(3)]
    cc=[F(rng.randrange(-5,7),rng.randrange(1,6)) for _ in ds]
    B=rng.randrange(3,22)
    points=[(sum(xs),sum(c/x for c,x in zip(cc,xs))) for xs in product(*ds)]
    exact=[v for w,v in points if w<=B]
    dp={0:F(0)}
    for c,dd in zip(cc,ds):
        nxt={}
        for w,v in dp.items():
            for d in dd:
                if w+d<=B:nxt[w+d]=min(nxt.get(w+d,v+c/d),v+c/d)
        dp=nxt
    assert (min(exact) if exact else None)==(min(dp.values()) if dp else None)
    # Every integral original point lifts with exactly the same cost, even with duplicates.
    for js in product(*(range(len(dd)) for dd in ds))):
        z=[tuple(F(j==k) for k in range(len(dd))) for j,dd in zip(js,ds)]
        xx=[sum(d*t for d,t in zip(dd,zz)) for dd,zz in zip(ds,z)]
        assert sum(c/x for c,x in zip(cc,xx))==sum(c*sum(t/d for t,d in zip(zz,dd)) for c,dd,zz in zip(cc,ds,z))
        choice_cases+=1
    # Positive-cost local-hull resource LP: exhaustive vertices (at most one mixed group).
    cc=[abs(c)+1 for c in cc]; ds=[tuple(sorted(set(dd))) for dd in ds]
    base=sum(dd[0] for dd in ds)
    if B<base:continue
    spare=F(B)-base; val=sum(c/dd[0] for c,dd in zip(cc,ds));segments=[]
    for j,(c,dd) in enumerate(zip(cc,ds)):
        for a,b in zip(dd,dd[1:]):segments.append((c/(a*b),b-a,j))
    threshold=F(0)
    for savings,width,j in sorted(segments,reverse=True):
        take=min(spare,width);val-=take*savings;spare-=take
        if take<width:
            threshold=savings;break
    lp=[sum(c/x for c,x in zip(cc,xx)) for xx in product(*ds) if sum(xx)<=B]
    for j in range(3):
        others=[k for k in range(3) if k!=j]
        for xx in product(*(ds[k] for k in others)):
            r=F(B)-sum(xx)
            for a,b in combinations(ds[j],2):
                if a<=r<=b:
                    t=(r-a)/(b-a)
                    lp.append(sum(cc[k]/x for k,x in zip(others,xx))+cc[j]*((1-t)/a+t/b))
    assert val==min(lp)
    dual=-threshold*B+sum(min(c/d+threshold*d for d in dd) for c,dd in zip(cc,ds))
    assert dual==val
    resource_cases+=1
# Affine anchor rows and exact whole-parameter maximization via quadratic interpolation.
def hp(kind,r):return (r*r,2*r) if kind==0 else (1/(1+r),-1/(1+r)**2)
def row(kind,m,q,v,K,roles,fill,r):
    h0,p0=hp(kind,F(0));h1,p1=hp(kind,F(1));hh,p=hp(kind,r)
    alpha=h1-p1;c=hh-r*p;beta=c-alpha;i,j,k=roles
    return ((h0-alpha)*q[i]+(p0-p1)*v[i]+alpha*(2-m-q[j]-q[k]+v[k])+p1*(m-v[j])+(-1+m+q[j]+q[k]-v[k])*c+v[j]*p-beta*(K-2-sum(q[l] for l in fill)))
def polymax(kind,m,q,v,K,roles,fill):
    # independent chart: sample an exact quadratic in r or u=1/(1+r).
    lo,hi=(F(0),F(1)) if kind==0 else (F(1,2),F(1))
    mid=(lo+hi)/2
    def f(x):return row(kind,m,q,v,K,roles,fill,x if kind==0 else 1/x-1)
    y0,ym,y1=map(f,(lo,mid,hi));d=(hi-lo)/2
    aa=(y1-2*ym+y0)/(2*d*d);bb=(ym-y0)/d-aa*(mid+lo)
    candidates=[y0,y1]
    if aa<0 and lo<=-bb/(2*aa)<=hi:candidates.append(f(-bb/(2*aa)))
    return max(candidates)
def rule(kind,m,q,v,K,roles,fill):
    i,j,k=roles;A=-1+m+q[j]+q[k]-v[k]-(K-2-sum(q[l] for l in fill));b=v[j]
    rr=[F(0),F(1)]
    if A>0:rr.append(max(F(0),min(F(1),b/A)))
    return max(row(kind,m,q,v,K,roles,fill,r) for r in rr)
# Actually construct coalesced top-three diagrams by divide-and-conquer, not all pairs.
def diagram(lines,lo,hi):
    def rank(ll,x):return tuple(sorted(ll,key=lambda t:(-(t[0]*x+t[1]),t[2]))[:3])
    if len(lines)<=3:
        children=[(lo,hi,tuple(lines))]
    else:
        a=diagram(lines[:len(lines)//2],lo,hi);b=diagram(lines[len(lines)//2:],lo,hi)
        children=[];i=j=0
        while i<len(a) and j<len(b):
            l=max(a[i][0],b[j][0]);h=min(a[i][1],b[j][1]);children.append((l,h,tuple(set(a[i][2]+b[j][2]))))
            if a[i][1]==h:i+=1
            if b[j][1]==h:j+=1
    out=[]
    for l,h,cand in children:
        xx={l,h}
        for a,b in combinations(cand,2):
            if a[0]!=b[0]:
                x=(b[1]-a[1])/(a[0]-b[0])
                if l<x<h:xx.add(x)
        xx=sorted(xx)
        for x,y in zip(xx,xx[1:]):
            ids=rank(cand,(x+y)/2)
            if out and out[-1][2]==ids:out[-1]=(out[-1][0],y,ids)
            else:out.append((x,y,ids))
    assert len(out)<=16*len(lines)+1
    return out
pricing_cases=0;valid_states=0;packing_cases=0;diagram_cases=0
for n in range(3,8):
 for K in range(2,n):
  for trial in range(4):
    m=F(rng.randrange(-3,5),3);q=[F(rng.randrange(-3,5),3) for _ in range(n)];v=[F(rng.randrange(-3,5),4) for _ in range(n)]
    if trial==0:m=F(0);q=[F(0)]*n;v=[F(0)]*n
    for kind in (0,1):
        order=sorted(range(n),key=lambda l:(-q[l],l));B0=order[:K+1];C=B0[-3:];I=B0[:-3];O=order[K+1:]
        h0,p0=hp(kind,F(0));h1,p1=hp(kind,F(1));alpha=h1-p1;R=[(h0-alpha)*x+(p0-p1)*y for x,y in zip(q,v)]
        vals=[]
        for roles in permutations(range(n),3):
            for fill in combinations([l for l in range(n) if l not in roles],K-2):
                z=polymax(kind,m,q,v,K,roles,fill);assert z==rule(kind,m,q,v,K,roles,fill);vals.append(z)
        db=diagram([(-q[l],R[l],l) for l in I],F(0),F(1) if kind==0 else F(1,4))
        dt=diagram([(q[l],-v[l],l) for l in O],F(1,2) if kind==0 else F(1,3),F(1))
        # Verify each complete diagram against all-line rankings in its own intervals.
        for dd,ll in [(db,[(-q[l],R[l],l) for l in I]),(dt,[(q[l],-v[l],l) for l in O])]:
            for l,h,ids in dd:assert ids==tuple(sorted(ll,key=lambda t:(-(t[0]*(l+h)/2+t[1]),t[2]))[:3])
            diagram_cases+=1
        ib=len(db)-1;it=0;cells=[]
        def chart(x):return 4*x*(1-x) if kind==0 else 2*x*(1-x)/(1+x)**2
        while True:
            cells.append(([l[2] for l in db[ib][2]],[l[2] for l in dt[it][2]]))
            bb=db[ib][0] if ib else None;tt=dt[it][1] if it+1<len(dt) else None
            if bb is None and tt is None:break
            if tt is None:ib-=1
            elif bb is None:it+=1
            elif bb>chart(tt):ib-=1
            elif bb<chart(tt):it+=1
            else:ib-=1;it+=1
        best=[]
        for li,lj in cells:
            ri=li+sorted(O,key=lambda l:(-R[l],l))[:3]+C
            rj=lj+sorted(I,key=lambda l:(v[l],l))[:3]+C
            rk=sorted(I,key=lambda l:(v[l],l))[:3]+sorted(O,key=lambda l:(v[l]-q[l],l))[:3]+C
            for roles in product(ri,rj,rk):
                if len(set(roles))!=3:continue
                fill=[l for l in order if l not in roles][:K-2]
                best.append(rule(kind,m,q,v,K,roles,fill))
        assert max(best)==max(vals)
        pricing_cases+=1
# Pointwise states include convex anchors beyond the two event charts.
for K in range(2,6):
 n=K+1;fill=tuple(range(3,n))
 for bits in product((F(0),F(1)),repeat=n):
  if sum(bits)>K:continue
  for kind,s,r in product((0,1),(F(0),F(1,5),F(1)),(F(0),F(2,3),F(1))):
    assert row(kind,s,bits,[s*z for z in bits],K,(0,1,2),fill,r)<=hp(kind,s)[0];valid_states+=1
# Cover suffix algorithm checked on signed data and strict ties, including empty covers.
for n in range(3,8):
 for trial in range(12):
  w=[F(rng.randrange(0,7),3) for _ in range(n)];B=F(2);m=F(rng.randrange(-3,4),3)
  q=[F(rng.randrange(-3,4),3) for _ in range(n)];v=[F(rng.randrange(-3,4),3) for _ in range(n)]
  for kind in (0,1):
    vals=[polymax(kind,m,q,v,2,t,()) for t in permutations(range(n),3) if sum(w[l] for l in t)>B]
    h0,p0=hp(kind,F(0));h1,p1=hp(kind,F(1));alpha=h1-p1;R=[(h0-alpha)*x+(p0-p1)*y for x,y in zip(q,v)]
    order=sorted(range(n),key=lambda l:(w[l],l));suffix=[[] for _ in range(n+1)]
    for j in range(n-1,-1,-1):suffix[j]=sorted(suffix[j+1]+[order[j]],key=lambda l:(-R[l],l))[:3]
    fast=[]
    for j in range(n):
        ptr=n
        for k in order:
            while ptr and w[order[ptr-1]]>B-w[j]-w[k]:ptr-=1
            if k==j:continue
            eligible=[l for l in suffix[ptr] if l not in (j,k)]
            if eligible:fast.append(rule(kind,m,q,v,2,(eligible[0],j,k),()))
    assert (max(fast) if fast else None)==(max(vals) if vals else None);packing_cases+=1
receipt={'target_sha256':HASH,'manifest_files_verified':len(frozen['files']),'original_and_git_authorities_verified':authority_count,'NL_complete_records_and_GMS_equations':'pass','export_loss_exact':str(loss),'signed_box_cases':box_cases,'complete_small_integer_choice_points':choice_cases,'small_sweep_vertex_dual_cases':resource_cases,'whole_cardinality_pricing_cases':pricing_cases,'coalesced_recursive_diagrams':diagram_cases,'pointwise_states':valid_states,'packing_pricing_cases':packing_cases,'saved_programs_executed':False,'native_execution':False}
(HERE/'check-results.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2));print('PASS independent exact reviewer checks')
