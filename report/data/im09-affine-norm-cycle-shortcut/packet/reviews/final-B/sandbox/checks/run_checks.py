"""New independent tiny original-model fixtures and exact reference checks."""
import copy
import json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from exact_check import (admit,value,uniform,export_point,evaluate,enc,Refusal,
                         sqrtcmp,bracket,Work,loadpoly)
P=Path(__file__).resolve().parents[1]

def E(q):
    return enc(Q(q))

def original(n,parity,b=Q(0),a=Q(0),sense='min',offset=Q(0),flat=False,scale_y=Q(1)):
    # Build UNREDUCED original polynomial term lists, not checker identities.
    edges=[[i,(i+1)%n,int(parity and i==n-1)] for i in range(n)]
    energy=[[[],E(offset)]];objective=[[[],E(a)]]
    for t,(i,j,s) in enumerate(edges):
        D=[([i],Q(1)),([j],Q(-1))] if not s else [([i],Q(1)),([j],Q(1)),([],Q(-1))]
        C=[([],Q(1)),([i],Q(-1)),([j],Q(-1))] if not s else [([i],Q(1)),([j],Q(-1))]
        for u,c in D:
            for v,d in D:
                energy.append([u+v,E(Q(5,4)*c*d)])
                objective.append([u+v,E(b*c*d)])
            energy.append([u+[n+t],E(c*scale_y)])
        energy.append([[n+t,n+t],E(scale_y**2)])
        for u,c in C: objective.append([u+[n+t],E(c*scale_y)])
    if sense=='max':
        for term in objective: term[1][0]*=-1
    m=n+int(flat)
    return dict(n=n,m=m,binary_bounds=[[0,1] for _ in range(n)],continuous_bounds=[[None,None] for _ in range(m)],edges=edges,
                rows=[{'lhs':energy,'sense':'<=','rhs':E(offset+8)}],objective=objective,sense=sense,offset=E(offset),
                parameters={k:E(v) for k,v in dict(g=1,a=a,b=b,alpha=n,sigma=-1).items()})

def direct(terms,x):
    # Independently evaluate ORIGINAL unreduced terms: no binary simplification.
    s=Q(0)
    for ids,(a,b) in terms:
        z=Q(a,b)
        for i in ids: z*=x[i]
        s+=z
    return s

def reference_cmp(x,u,v):
    # Equality guard plus rational interval refinement, independent of sqrtcmp.
    t=v-u-x*x
    equal=(u==v) if x==0 else (t*t==4*x*x*u and ((t>0)-(t<0))==((x>0)-(x<0)) if u else v==x*x and x>=0)
    if equal and (x>=0 or u>=x*x):return 0
    D=1
    for _ in range(512):
        l,h=bracket(u,D);j,k=bracket(v,D)
        if x+l-k>0:return 1
        if x+h-j<0:return -1
        D*=2
        # Reference brackets use unrestricted local integers beyond fixture API cap.
        if D.bit_length()>250:break
    raise RuntimeError('reference separation bound exhausted')

def run():
    checks=[];fixtures=[];tot=0
    def check(ok,label):
        nonlocal tot
        if not ok: raise RuntimeError(label)
        tot+=1
    def refuses(fn,label):
        try:fn()
        except Refusal: check(True,label);return
        raise RuntimeError('missing refusal '+label)
    for n in (4,6):
      for parity in (0,1):
       for sense in ('min','max'):
        for slope in (Q(0),Q(-1),Q(-9,8),Q(2)):
         mod=original(n,parity,slope,sense=sense,offset=Q(7,3));B=Q(8);f=admit(mod,B);fixtures.append(mod)
         counts={};norms={}
         for bits in product((0,1),repeat=n):
            k=sum((bits[i]^bits[j])!=s for i,j,s in mod['edges']);counts[k]=counts.get(k,0)+1
            centers=[-Q(bits[i]-bits[j] if not s else bits[i]+bits[j]-1,2) for i,j,s in mod['edges']]
            grads=[Q(1-bits[i]-bits[j] if not s else bits[i]-bits[j]) for i,j,s in mod['edges']]
            check(direct(mod['rows'][0]['lhs'],list(bits)+centers)==Q(7,3)+k,'original Schur center')
            actual=direct(mod['objective'],list(bits)+centers)*(1 if sense=='min' else -1)
            check(actual==slope*k,'original center objective')
            check(sum(c*c for c in grads)==n-k,'original norm')
            norms[k]=n-k
         check(sorted(counts)==f['counts'],'reachable parity counts')
         from math import comb
         check(all(counts[k]==2*comb(n,k) for k in counts),'two sign branches per violation set')
         for beta in (Q(-1),Q(parity),Q(21,8),Q(3),Q(4),Q(8)):
            theta=beta+Q(7,3)
            active=[k for k in counts if beta>=k]
            if not active:
                check(value(f,theta)['status']=='infeasible','energy infeasible');continue
            r=parity
            dominates=all(reference_cmp(slope*(k-r),(beta-r)*(n-r),(beta-k)*(n-k))>=0 for k in active)
            if dominates:
                res=value(f,theta);check(res['s']==(beta-r)*(n-r) and res['h']==slope*r,'enumerated source optimum')
            else:refuses(lambda:value(f,theta),'query dominance')
         check(uniform(f)==(slope>=-1),'B beyond common turn uniform predicate')
    checks.append('32 complete original fixtures: 4/6-cycle, both parities/senses, four slopes, offsets; exhaustive <=64 binary assignments')
    for x in (Q(-3),Q(-1),Q(0),Q(1),Q(3),Q(1,3)):
     for u in (Q(0),Q(1),Q(2),Q(9,4)):
      for v in (Q(0),Q(1),Q(2),Q(9,4)):
       check(sqrtcmp(x,u,v)==reference_cmp(x,u,v),'radical comparator')
    checks.append('96 radical signs cross-checked by equality guard and rational interval refinement')
    sw=admit(original(4,1,Q(-9,8),Q(9,8)),Q(8))
    for beta,winner in [(Q(3),1),(Q(4),3),(Q(8),1)]:
        k=1 if reference_cmp(Q(-9,4),(beta-1)*3,beta-3)>=0 else 3
        check(k==winner,'switchback 1,3,1')
    check(not uniform(sw),'unconditional threshold refusal')
    bounded=admit(original(4,1,Q(-9,8)),Q(3));check(uniform(bounded),'strict bounded improvement')
    check(value(bounded,Q(3))['status']=='value','bounded value')
    refuses(lambda:value(bounded,Q(4)),'above B')
    no_next=admit(original(4,1,Q(-100)),Q(2));check(uniform(no_next),'no next active')
    check(admit(original(4,1),Q(3))['identity']!=admit(original(4,1),Q(4))['identity'],'B hash binding')
    for slope in (Q(-1),Q(-9,8),Q(0),Q(2)):
        f=admit(original(4,1,slope),Q(8));check(uniform(f)==(slope>=0 or slope*slope<=1),'sign-aware threshold')
    checks.append('switchback, threshold equality, bounded strict improvement and ceiling identity/refusal')
    f=admit(original(4,1),Q(8));refuses(lambda:export_point(f,Q(21,8)),'irrational native support')
    check(export_point(f,Q(1)) is not None,'zero slack native center')
    check(export_point(f,Q(4)) is not None,'rational native support')
    thirds=admit(original(4,1,scale_y=Q(3)),Q(8));refuses(lambda:export_point(thirds,Q(1)),'rational nonbinary64')
    lo,hi=bracket(Q(6),16);check(lo*lo<=6<=hi*hi,'rational sqrt bracket')
    check(bracket(Q(9,4),16)==(Q(3,2),Q(3,2)),'exact-square bracket collapse')
    for D in (True,0,-1,Q(2),1<<257):refuses(lambda:bracket(Q(2),D),'bracket cap/type')
    # Degenerate all-flat continuous block; zero norm at winner.
    flat=original(4,0,flat=True);flat['objective']=[];flat['parameters']['alpha']=E(0);flat['parameters']['sigma']=E(0)
    f0=admit(flat,Q(8));check(export_point(f0,Q(4))==list(map(Q,f0['bits']))+[Q(0)]*5,'zero norm and inert nullspace')
    rank0=copy.deepcopy(flat);rank0['m']=0;rank0['continuous_bounds']=[]
    rank0['rows'][0]['lhs']=[t for t in rank0['rows'][0]['lhs'] if all(i<4 for i in t[0])]
    # Replace energy by exact signed count (not the old 5/4 term).
    for t in rank0['rows'][0]['lhs']:t[1]=E(Q(*t[1])*Q(4,5))
    fr=admit(rank0,Q(8));check(export_point(fr,Q(0)) is not None,'rank zero no active continuous coords')
    fixtures.extend([flat,rank0])
    bads=[]
    def bad(label,mut):
        z=original(4,1);mut(z);bads.append({'label':label,'source':z});refuses(lambda:admit(z,Q(8)),label)
    bad('extra original row',lambda z:z['rows'].append(copy.deepcopy(z['rows'][0])))
    bad('binary fixing',lambda z:z['binary_bounds'].__setitem__(0,[0,0]))
    bad('continuous bound',lambda z:z['continuous_bounds'].__setitem__(0,[0,None]))
    bad('hidden constant',lambda z:z['rows'][0]['lhs'].append([[],E(1)]))
    bad('missing objective coordinate',lambda z:z['objective'].append([[8],E(1)]))
    bad('unsupported continuous cross',lambda z:z['rows'][0]['lhs'].append([[4,5],E(1)]))
    bad('Boolean parameter',lambda z:z['parameters'].__setitem__('g',[True,1]))
    bad('noncycle duplicate',lambda z:z['edges'].__setitem__(0,z['edges'][1]))
    bad('negative norm claim',lambda z:z['parameters'].__setitem__('alpha',E(-1)))
    tamper=admit(original(4,1),Q(8));tamper['b']=Q(-100);refuses(lambda:value(tamper,Q(3)),'detached proof tamper')
    tamper=admit(original(4,1),Q(8));tamper['B']=Q(9);refuses(lambda:value(tamper,Q(3)),'detached ceiling tamper')
    z=copy.deepcopy(flat);z['objective'].append([[8],E(1)]);refuses(lambda:admit(z,Q(8)),'noninert nullspace')
    checks.append('export/refusal, zero slack/norm/rank, complete-row/domain/objective and proof-tamper boundaries')
    # Full original constant/increasing-norm fixtures, with explicit objective remap.
    for mode in ('constant','increasing'):
      z=original(4,0);z['objective']=[]
      for t,(i,j,sign) in enumerate(z['edges']):
        if mode=='constant':z['objective'].append([[4+t],E(1)])
        else:
          D=[([i],Q(1)),([j],Q(-1))]
          for ids,c in D:
            z['objective'].append([ids+[4+t],E(c)])
            for ids2,c2 in D:z['objective'].append([ids+ids2,E(c*c2/2)])
      z['parameters']['alpha']=E(4 if mode=='constant' else 0)
      z['parameters']['sigma']=E(0 if mode=='constant' else 1)
      ff=admit(z,Q(8));fixtures.append(z)
      check(uniform(ff)==(mode=='constant'),'constant/increasing source uniform')
      if mode=='increasing':
        check(value(ff,Q(0))['s']==0,'increasing norm zero winner')
        refuses(lambda:value(ff,Q(8)),'increasing norm later count wins')
      else:check(value(ff,Q(8))['s']==32,'constant norm original value')
    # Larger zero-norm count can win outside minimum-count admission.
    zw=admit(original(4,0,Q(-2)),Q(8))
    refuses(lambda:value(zw,Q(4)),'zero-norm larger winner is not min-count shortcut')
    check(all(reference_cmp(Q(-2)*(k-4),Q(0),(4-k)*(4-k))>=0 for k in (0,2,4)), 'count four zero-norm optimum')
    checks.append('full original constant/increasing norms and larger zero-norm winning-count refusal')
    # General theorem tests for sigma>=0 using standalone reduced arithmetic (not source qualification).
    for alpha,sigma in [(Q(0),Q(0)),(Q(4),Q(0)),(Q(0),Q(1)),(Q(8),Q(-1))]:
     for b in (Q(-2),Q(-1),Q(0),Q(2)):
      for beta in (Q(2),Q(3),Q(4),Q(8)):
       counts=[k for k in (0,2,4) if k<=beta];U=lambda k:(beta-k)*(alpha+sigma*k)
       nextok=sqrtcmp(2*b,U(0),U(2))>=0
       check(nextok==all(reference_cmp(b*k,U(0),U(k))>=0 for k in counts),'convex next count general sigma')
    checks.append('reduced-only next-count arithmetic for zero/constant/increasing/decreasing norms; not a native source test')
    (P/'checks/fixtures.json').write_text(json.dumps({'complete_originals':fixtures,'rejected_originals':bads},indent=2)+'\n')
    out={'status':'PASS','checks':tot,'groups':checks,'native_or_archive_programs_executed':0,'limits':'tiny synthetic exact fixtures; no production extraction, general LDL or native adapter; normal and -O must both run'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':run()
