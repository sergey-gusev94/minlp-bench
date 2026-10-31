"""Bounded fresh native-query JC02 scout; imports immutable cached scout helpers.
No solver execution, cuts, export, native activation, or absence proof.
Without compact caps this scout uses generic31 supports only; float/Schur
results never serve as proof. Eight selected embedding/orientations per point
receive complete exact generic31 pricing unless an elimination-row entry
exceeds4096 bits. This diagnostic guard is not a full operation/time/space
budget: inputs, pivot rows and outputs are not globally bit-budgeted.
"""
from pathlib import Path
from fractions import Fraction as F
import itertools,json,hashlib,time,sys
import numpy as np
from scan_cached import query,reflect,bmatrix,exactval,compact_failures
P=Path(__file__).resolve().parent.parent
OUT=Path(__file__).resolve().parent
PATH_CAP=1024
FLOAT_EMBED_CAP=32
EXACT_EMBED_CAP=8
BIT_CAP=4096
U_CAP=F(32)

def points(path):
    p=None
    for line in path.read_text(errors='replace').splitlines():
        t=line.split('\t')
        if t[0]=='POINT':
            if p is not None:yield p
            p={'number':int(t[1]),'meta':list(map(int,t[2:])),'vs':{},'sq':{},'ed':{}}
        elif p is not None and t[0]=='VAR':
            p['vs'][int(t[1])]=(t[2],int(t[3]),*[F(float.fromhex(x)) for x in t[4:7]])
        elif p is not None and t[0] in ('SQUARE','PRODUCT'):
            a,b,q,pos,neg=map(int,t[1:6]);v=F(float.fromhex(t[6]));p['sq' if a==b else 'ed'][a if a==b else tuple(sorted((a,b)))]=(q,pos,neg,v)
    if p is not None:yield p

def failure(m,q,e,tol=0.):
    # Necessary node/edge PSD/RLT only. q>m is permitted on epigraph queries.
    ff=[]; threshold=F(tol)
    for a,u in zip(m,q):
        if u-a*a < -threshold:ff.append('node_psd')
        if not -threshold<=a<=1+threshold:ff.append('mean_box')
    for i in range(3):
        a,b=m[i:i+2];u,v=q[i:i+2];p=e[i]
        if min(p,a-p,b-p,1-a-b+p) < -threshold:ff.append('edge_rlt')
        if u*v-p*p < -threshold or (u-a*a)*(v-b*b)-(p-a*b)**2 < -threshold:ff.append('edge_psd')
    return sorted(set(ff))

def bits(x):return max(x.numerator.bit_length(),x.denominator.bit_length())
def solve(M,rhs):
    n=len(rhs);A=[list(row)+[x] for row,x in zip(M,rhs)]
    for k in range(n):
        piv=next((i for i in range(k,n) if A[i][k]),None)
        if piv is None:return None
        A[k],A[piv]=A[piv],A[k];v=A[k][k];A[k]=[x/v for x in A[k]]
        for i in range(n):
            if i!=k:
                v=A[i][k];A[i]=[x-v*y for x,y in zip(A[i],A[k])]
                if any(bits(x)>BIT_CAP for x in A[i]):raise OverflowError('rational_bit_cap')
    return [row[-1] for row in A]

def generic31(m,q,e):
    B=[[F(0) for _ in range(5)] for _ in range(5)]
    for i,v in enumerate([q[0],q[1],F(1),q[2],q[3]]):B[i][i]=v
    for i,j,v in [(0,1,-e[0]),(1,3,e[1]),(3,4,-e[2]),(0,2,m[0]),(1,2,-m[1]),(2,3,-m[2]),(2,4,m[3])]:B[i][j]=B[j][i]=v
    best=None;singular=0;overflow=0;attempted=0
    for mask in range(1,32):
        ids=[i for i in range(5) if mask>>i&1];n=len(ids);attempted+=1
        M=[[B[i][j] for j in ids]+[F(-1)] for i in ids]+[[F(1)]*n+[F(0)]]
        try:r=solve(M,[F(0)]*n+[F(1)])
        except OverflowError:overflow+=1;continue
        if r is None:singular+=1;continue
        if min(r[:-1])<0:continue
        s=[F(0)]*5
        for i,v in zip(ids,r):s[i]=v
        val=exactval(m,q,e,s)
        if best is None or val<best[0]:best=(val,s)
    return best,{'attempted':attempted,'singular':singular,'overflow':overflow,'complete_fixed_embedding':overflow==0}

def scan(name,folder='native'):
    start=time.monotonic();path=P/folder/(name+'.log');raw=path.read_bytes();hist=list(points(path));complete=b'END\t' in raw
    out={'name':name,'folder':folder,'log_sha256':hashlib.sha256(raw).hexdigest(),'log_complete':complete,'points_total':len(hist),'selected_points':[],'paths_examined':0,'path_cap_reached':False,'orientations':0,'necessary_screen_float_pass':0,'generic_float_embeddings':0,'generic_exact_embeddings':0,'exact_support_systems':0,'exact_support_overflows':0,'exact_checked_negative':0,'best':None,'best_necessary_screen':None,'best_tolerant_necessary_screen':None,'best_necessary_five_active':None,'best_tolerant_necessary_five_active':None}
    # Pendingcuts0 preferred. Last two selected among zero-pending snapshots;
    # absent such queries, last two ordinary snapshots are retained as limited leads.
    pending0=[p for p in hist if len(p['meta'])>=3 and p['meta'][2]==0]
    selection=(pending0 or hist)[-2:]
    for p in selection:
        out['selected_points'].append({'number':p['number'],'metadata':p['meta'],'pending_zero':bool(pending0)})
        moms,edges=query(p);adj={v:[] for v in moms}
        for a,b in edges:adj[a].append(b);adj[b].append(a)
        paths=[]
        for b,d in sorted(edges):
            for a in sorted(adj[b]):
                for z in sorted(adj[d]):
                    if len({a,b,d,z})<4 or all(p['vs'][i][1]==0 for i in (a,b,d,z)):continue
                    paths.append((a,b,d,z))
                    if len(paths)>=PATH_CAP:break
                if len(paths)>=PATH_CAP:break
            if len(paths)>=PATH_CAP:break
        out['paths_examined']+=len(paths);out['path_cap_reached']|=len(paths)>=PATH_CAP
        props=[]
        def exactquery(ids,mask):
            m=[moms[i][0] for i in ids];q=[moms[i][1] for i in ids];e=[edges[tuple(sorted((a,b)))] for a,b in zip(ids,ids[1:])]
            return reflect(m,q,e,mask)
        def check(ids,mask,s,kind,extra=None):
            m,q,e=exactquery(ids,mask);s=list(map(F,s));v=exactval(m,q,e,s)
            if v>=0:return
            out['exact_checked_negative']+=1
            item={'point':p['number'],'meta':p['meta'],'path':ids,'mask':mask,'kind':kind,'scale':list(map(str,s)),'value':str(v),'float_value':float(v),'active_scales':sum(x>0 for x in s),'exact_necessary_failures':failure(m,q,e),'tolerant_necessary_failures_NOT_AUTHORITY':failure(m,q,e,1e-8),'exact_compact_failures':compact_failures(m,q,e)}
            if extra:item.update(extra)
            for key,ok in [('best',True),('best_necessary_screen',not item['exact_necessary_failures']),('best_tolerant_necessary_screen',not item['tolerant_necessary_failures_NOT_AUTHORITY']),('best_necessary_five_active',not item['exact_necessary_failures'] and item['active_scales']==5),('best_tolerant_necessary_five_active',not item['tolerant_necessary_failures_NOT_AUTHORITY'] and item['active_scales']==5)]:
                if ok and (out[key] is None or float(v)<out[key]['float_value']):out[key]=item
        for ids in paths:
            mm=np.array([float(moms[i][0]) for i in ids]);qq=np.array([float(moms[i][1]) for i in ids]);ee=np.array([float(edges[tuple(sorted((a,b)))]) for a,b in zip(ids,ids[1:])])
            for mask in range(16):
                m,q,e=reflect(mm,qq,ee,mask);B=bmatrix(m,q,e);out['orientations']+=1
                A=sum(q)-2*e[0]+2*e[1]-2*e[2];D=m[0]-m[1]-m[2]+m[3];us=[0.,3.,32.]
                if A>0:us.append(min(32.,max(0.,-D/A)))
                u=min(us,key=lambda x:1+A*x*x+2*D*x);score=(1+A*u*u+2*D*u)/(1+4*u)**2
                screened=not failure(m,q,e,1e-8);out['necessary_screen_float_pass']+=screened
                props.append((score,ids,mask,B,u,screened))
                if score< -1e-10:check(ids,mask,[u,u,1.,u,u],'float_scalar_proposal_exact_evaluation')
        props.sort(key=lambda x:(x[0],x[1],x[2]));screen=[p for p in props if p[5]]
        # Include screened sources even when transient scalar gaps dominate.
        floatmenu=props[:12]+screen[:16]+sorted(props,key=lambda x:(x[1],x[2]))[:4]
        seen=set()
        for _,ids,mask,B,u,screened in floatmenu:
            if (ids,mask) in seen:continue
            seen.add((ids,mask));out['generic_float_embeddings']+=1
            for bitsmask in range(1,32):
                ix=[i for i in range(5) if bitsmask>>i&1];n=len(ix);M=np.zeros((n+1,n+1));M[:n,:n]=B[np.ix_(ix,ix)];M[:n,n]=-1;M[n,:n]=1;rhs=np.zeros(n+1);rhs[n]=1
                try:r=np.linalg.solve(M,rhs)
                except np.linalg.LinAlgError:continue
                if not np.all(np.isfinite(r)) or min(r[:n])<0:continue
                s=np.zeros(5);s[ix]=r[:n]
                if s@B@s< -1e-10:check(ids,mask,s,'float_generic31_proposal_exact_evaluation')
        exactmenu=screen[:6]+props[:2];seen=set()
        for _,ids,mask,B,u,screened in exactmenu:
            if (ids,mask) in seen:continue
            seen.add((ids,mask));m,q,e=exactquery(ids,mask);best,receipt=generic31(m,q,e);out['generic_exact_embeddings']+=1;out['exact_support_systems']+=receipt['attempted'];out['exact_support_overflows']+=receipt['overflow']
            if best is not None and best[0]<0:check(ids,mask,best[1],'exact_generic31_minimizer',receipt)
    out['elapsed_s']=time.monotonic()-start
    return out

if __name__=='__main__':
    folder=sys.argv[2] if len(sys.argv)>2 else 'native'
    names=Path(sys.argv[1]).read_text().split() if len(sys.argv)>1 else sorted(p.stem for p in (P/folder).glob('*.log') if b'END\t' in p.read_bytes())
    results=[]
    for name in names:
        r=scan(name,folder);results.append(r);print(name,r['paths_examined'],r['exact_checked_negative'],bool(r['best_necessary_screen']),bool(r['best_tolerant_necessary_screen']),r['elapsed_s'],flush=True)
        (OUT/('scan_'+folder+'.results.json')).write_text(json.dumps({'scope':'BOUNDED_NATIVE_QUERY_SCOUT_NO_EXPORT_NO_QUALIFICATION_NO_ABSENCE_PROOF','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'helper_source_sha256':hashlib.sha256((OUT/'scan_cached.py').read_bytes()).hexdigest(),'caps':{'last_points':2,'paths_per_point':PATH_CAP,'generic_float_embeddings_per_point':FLOAT_EMBED_CAP,'generic_exact_embeddings_per_point':EXACT_EMBED_CAP,'exact_elimination_row_entry_bit_refusal':BIT_CAP,'scalar_U_interval':[0,32]},'results':results},indent=2)+'\n')
