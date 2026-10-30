"""Bounded JC02 cached-query diagnostic. No solver execution or export.
Source captures are historical SCIP JC03 strict observer outputs, immutable.
All numerical minimizers are proposals only; evaluate every selected scale
vector exactly from captured dyadics. No global/fixed-embedding completeness.
"""
from pathlib import Path
from fractions import Fraction as F
import json, hashlib, itertools, time
import numpy as np
ROOT=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/scip/release-87540072/source-gate')
OUT=Path(__file__).resolve().parent
CAP_PATHS=2048
CAP_GENERIC=32
U_CAP=F(32)

def points(path):
    p=None
    for line in path.read_text(errors='replace').splitlines():
        t=line.split('\t')
        if t[0]=='POINT':
            if p is not None: yield p
            p={'number':int(t[1]),'vs':{},'sq':{},'ed':{}}
        elif p is not None and t[0]=='VAR':
            p['vs'][int(t[1])]=(t[2],int(t[3]),*[F(float.fromhex(x)) for x in t[4:7]])
        elif p is not None and t[0] in ('SQUARE','PRODUCT'):
            a,b,q,pos,neg=map(int,t[1:6]); v=F(float.fromhex(t[6]))
            p['sq' if a==b else 'ed'][a if a==b else tuple(sorted((a,b)))]=(q,pos,neg,v)
    if p is not None:yield p

def query(p):
    vs=p['vs']; sq=p['sq']; ed=p['ed']; moms={}; edges={}
    for v,(_,typ,l,u,m) in vs.items():
        if not (-10**20<l<u<10**20):continue
        if typ==0:q=m
        elif v in sq and sq[v][0]>=0 and sq[v][1]>0:q=sq[v][3]
        else:continue
        moms[v]=((m-l)/(u-l),(q-2*l*m+l*l)/(u-l)**2)
    for (a,b),(q,pos,neg,v) in ed.items():
        if a not in moms or b not in moms or q<0 or pos<=0 or neg<=0:continue
        la,ua,ma=vs[a][2:];lb,ub,mb=vs[b][2:]
        edges[a,b]=(v-la*mb-lb*ma+la*lb)/((ua-la)*(ub-lb))
    return moms,edges

def bmatrix(m,q,e):
    B=np.zeros((5,5)); B[np.diag_indices(5)]=[q[0],q[1],1.,q[2],q[3]]
    for i,j,v in [(0,1,-e[0]),(1,3,e[1]),(3,4,-e[2]),(0,2,m[0]),(1,2,-m[1]),(2,3,-m[2]),(2,4,m[3])]:B[i,j]=B[j,i]=v
    return B

def reflect(m,q,e,mask):
    c=[(mask>>i)&1 for i in range(4)];t=[1-2*x for x in c]
    mm=[c[i]+t[i]*m[i] for i in range(4)]
    qq=[c[i]+2*c[i]*t[i]*m[i]+q[i] for i in range(4)]
    ee=[c[i]*c[i+1]+c[i]*t[i+1]*m[i+1]+t[i]*c[i+1]*m[i]+t[i]*t[i+1]*e[i] for i in range(3)]
    return mm,qq,ee

def exactval(mm,qq,ee,s):
    a,x,g,y,z=s
    return qq[0]*a*a+qq[1]*x*x+g*g+qq[2]*y*y+qq[3]*z*z-2*ee[0]*a*x+2*ee[1]*x*y-2*ee[2]*y*z+2*mm[0]*a*g-2*mm[1]*x*g-2*mm[2]*g*y+2*mm[3]*g*z

def compact_failures(m,q,e):
    fails=[]
    for i in range(4):
        if q[i]<m[i]*m[i]:fails.append('node_psd')
        if q[i]>m[i]:fails.append('square_cap')
        if not 0<=m[i]<=1:fails.append('mean_box')
    for i in range(3):
        a,b=m[i:i+2];u,v=q[i:i+2];p=e[i]
        if min(p,a-p,b-p,1-a-b+p)<0:fails.append('edge_rlt')
        if u*v-p*p<0 or (u-a*a)*(v-b*b)-(p-a*b)**2<0:fails.append('edge_psd')
    return sorted(set(fails))

def tolerant_compact_failures(m,q,e):
    tol=1e-8;fail=[]
    for i in range(4):
        if float(q[i]-m[i]*m[i]) < -tol:fail.append('node_psd')
        if float(q[i]-m[i]) > tol:fail.append('square_cap')
        if not -tol<=float(m[i])<=1+tol:fail.append('mean_box')
    for i in range(3):
        a,b=m[i:i+2];u,v=q[i:i+2];p=e[i]
        if float(min(p,a-p,b-p,1-a-b+p)) < -tol:fail.append('edge_rlt')
        if float(u*v-p*p)<-tol or float((u-a*a)*(v-b*b)-(p-a*b)**2)<-tol:fail.append('edge_psd')
    return sorted(set(fail))

def scan(name):
    start=time.monotonic(); path=ROOT/'strict-native'/(name+'.log')
    if not path.exists():return {'name':name,'missing_log':True}
    hist=list(points(path)); out={'name':name,'log_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'points_total':len(hist),'points_examined':0,'paths_examined':0,'orientations_examined':0,'path_cap_reached':False,'generic_embeddings':0,'systems_attempted':0,'systems_singular':0,'exact_scale_checks':0,'negative_checks':0,'negative_five_active_checks':0,'best':None,'best_five_active':None,'negative_exact_compact_checks':0,'negative_tolerant_compact_checks':0,'best_exact_compact':None,'best_tolerant_compact':None}
    for p in hist[-2:]:
        moms,edges=query(p); adj={v:[] for v in moms}
        for a,b in edges:adj[a].append(b);adj[b].append(a)
        paths=[]
        for b,d in sorted(edges):
            for a in sorted(adj[b]):
                for z in sorted(adj[d]):
                    if len({a,b,d,z})<4 or all(p['vs'][i][1]==0 for i in (a,b,d,z)):continue
                    paths.append((a,b,d,z))
                    if len(paths)>=CAP_PATHS:break
                if len(paths)>=CAP_PATHS:break
            if len(paths)>=CAP_PATHS:break
        out['points_examined']+=1;out['paths_examined']+=len(paths)
        out['path_cap_reached']|=len(paths)>=CAP_PATHS
        proposals=[]
        def check(pathids,mask,s,kind):
            mm=[moms[i][0] for i in pathids];qq=[moms[i][1] for i in pathids]
            ee=[edges[tuple(sorted((a,b)))] for a,b in zip(pathids,pathids[1:])]
            mm,qq,ee=reflect(mm,qq,ee,mask)
            s=[F(x) for x in s];v=exactval(mm,qq,ee,s);out['exact_scale_checks']+=1
            if v>=0:return
            out['negative_checks']+=1;five=all(x>0 for x in s)
            if five:out['negative_five_active_checks']+=1
            item={'point':p['number'],'path':pathids,'mask':mask,'kind':kind,'scale':list(map(str,s)),'value':str(v),'float_value':float(v),'active_scales':sum(x>0 for x in s),'exact_compact_failures':compact_failures(mm,qq,ee),'tolerant_compact_failures_NOT_AUTHORITY':tolerant_compact_failures(mm,qq,ee)}
            if not item['exact_compact_failures']:
                out['negative_exact_compact_checks']+=1
                if out['best_exact_compact'] is None or float(v)<out['best_exact_compact']['float_value']:out['best_exact_compact']=item
            if not item['tolerant_compact_failures_NOT_AUTHORITY']:
                out['negative_tolerant_compact_checks']+=1
                if out['best_tolerant_compact'] is None or float(v)<out['best_tolerant_compact']['float_value']:out['best_tolerant_compact']=item
            if out['best'] is None or float(v)<out['best']['float_value']:out['best']=item
            if five and (out['best_five_active'] is None or float(v)<out['best_five_active']['float_value']):out['best_five_active']=item
        for pathids in paths:
            mm=np.array([float(moms[i][0]) for i in pathids]);qq=np.array([float(moms[i][1]) for i in pathids]);ee=np.array([float(edges[tuple(sorted((a,b)))]) for a,b in zip(pathids,pathids[1:])])
            for mask in range(16):
                out['orientations_examined']+=1
                m,q,e=reflect(mm,qq,ee,mask)
                A=sum(q)-2*e[0]+2*e[1]-2*e[2];D=m[0]-m[1]-m[2]+m[3]
                us=[0.,3.,float(U_CAP)]
                if A>0:us.append(min(float(U_CAP),max(0.,-D/A)))
                u=min(us,key=lambda x:1+A*x*x+2*D*x)
                score=(1+A*u*u+2*D*u)/(1+4*u)**2
                proposals.append((score,pathids,mask,bmatrix(m,q,e),u))
                if score< -1e-10:check(pathids,mask,[F(u),F(u),F(1),F(u),F(u)],'float_scalar_proposal_exact_evaluation')
        proposals.sort(key=lambda x:(x[0],x[1],x[2]))
        # 24 best scalar proposals plus eight first-by-path orientations;
        # bounded numerical discovery is not a support completeness certificate.
        chosen=proposals[:24]+sorted(proposals,key=lambda x:(x[1],x[2]))[:8]
        seen=set()
        for _,ids,mask,B,u in chosen:
            if (ids,mask) in seen:continue
            seen.add((ids,mask));out['generic_embeddings']+=1
            for bits in range(1,32):
                idx=[i for i in range(5) if bits>>i&1];n=len(idx)
                M=np.zeros((n+1,n+1));M[:n,:n]=B[np.ix_(idx,idx)];M[:n,n]=-1;M[n,:n]=1
                rhs=np.zeros(n+1);rhs[n]=1;out['systems_attempted']+=1
                try:r=np.linalg.solve(M,rhs)
                except np.linalg.LinAlgError:out['systems_singular']+=1;continue
                if not np.all(np.isfinite(r)) or min(r[:n])<0:continue
                s=np.zeros(5);s[idx]=r[:n]
                if s@B@s < -1e-10:check(ids,mask,s.tolist(),'float_generic31_candidate_exact_evaluation')
    out['elapsed_s']=time.monotonic()-start
    return out

if __name__=='__main__':
    names=(ROOT/'strict-native-structural.txt').read_text().split();results=[]
    for name in names:
        r=scan(name);results.append(r)
        print(name,r.get('paths_examined'),r.get('negative_checks'),r.get('negative_five_active_checks'),r.get('elapsed_s'),flush=True)
        (OUT/'scan_cached.results.json').write_text(json.dumps({'scope':'READ_ONLY_CACHED_DIAGNOSTIC_NOT_NATIVE_ACTIVATION_OR_ABSENCE_PROOF','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'historical_name_list_sha256':hashlib.sha256((ROOT/'strict-native-structural.txt').read_bytes()).hexdigest(),'caps':{'last_points':2,'paths_per_point':CAP_PATHS,'scalar_U_interval':[0,int(U_CAP)],'generic_embeddings_per_point':CAP_GENERIC,'generic_float_support_systems':31},'results':results},indent=2)+'\n')
