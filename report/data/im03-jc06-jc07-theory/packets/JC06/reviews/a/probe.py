"""Reviewer A independent finite probe; writes only in reviews/a."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import csv,hashlib,importlib.util,json,random,subprocess,zipfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PIN='ba6aa4ad3cb77898c24dd593ae002f728d9ed40475ef18e102b5935cef5575b2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dec(p):return {tuple(k):Q(v) for k,v in p}

def rref(a,b,n):
    m=[[Q(x) for x in row]+[Q(v)] for row,v in zip(a,b)]; piv=[]; k=0
    for j in range(n):
        p=next((i for i in range(k,len(m)) if m[i][j]),None)
        if p is None:continue
        m[k],m[p]=m[p],m[k];f=m[k][j];m[k]=[x/f for x in m[k]]
        for i in range(len(m)):
            if i!=k:
                f=m[i][j];m[i]=[x-f*y for x,y in zip(m[i],m[k])]
        piv.append(j);k+=1
        if k==len(m):break
    if any(not any(row[:n]) and row[n] for row in m):return None
    p=[Q(0)]*n
    for i,j in enumerate(piv):p[j]=m[i][n]
    null=[]
    for j in range(n):
        if j not in piv:
            v=[Q(0)]*n;v[j]=1
            for i,k in enumerate(piv):v[k]=-m[i][j]
            null.append(v)
    return p,null

def whole_max(q,t,c,e,d):
    n=len(q);best=None
    h=[[Q(0)]*n for _ in range(n)]
    for (i,j),v in e.items():h[i][j]=h[j][i]=Q(v)
    for i,v in d.items():h[i][i]=2*Q(v)
    # Original coordinate faces; affine null-space stationarity, no KKT system.
    for k in range(1,n+1):
        for s in combinations(range(n),k):
            aff=rref([[1]*k,[q[i] for i in s]],[1,t],k)
            if aff is None:continue
            p,z=aff
            if z:
                g=[sum(v[a]*(c[i]+sum(h[i][j]*p[b] for b,j in enumerate(s))) for a,i in enumerate(s)) for v in z]
                ht=[[sum(v[a]*h[i][j]*w[b] for a,i in enumerate(s) for b,j in enumerate(s)) for w in z] for v in z]
                station=rref(ht,[-x for x in g],len(z))
                if station is None or station[1]:continue
                y=station[0];p=[p[i]+sum(v[i]*w for v,w in zip(z,y)) for i in range(k)]
            if min(p)<0:continue
            u=[Q(0)]*n
            for i,v in zip(s,p):u[i]=v
            f=sum(x*y for x,y in zip(u,c))+sum(v*u[i]*u[j] for (i,j),v in e.items())+sum(v*u[i]**2 for i,v in d.items())
            if best is None or f>best[0]:best=(f,u)
    return best

def raw_nl(name):
    lines=[x.split('#')[0].strip() for x in (ROOT/'inputs/nl'/(name+'.nl')).read_text().splitlines()]
    n=int(lines[1].split()[0]);obj=None;grad={};jac={};bounds=None;rhs=None
    def add(a,b):
        out=dict(a)
        for k,v in b.items():out[k]=out.get(k,Q(0))+v
        return {k:v for k,v in out.items() if v}
    def mul(a,b):
        out={}
        for k,v in a.items():
            for l,w in b.items():
                s=tuple(sorted(k+l));out[s]=out.get(s,Q(0))+v*w
        return {k:v for k,v in out.items() if v}
    def expr(i):
        tok=lines[i];i+=1
        if tok[0]=='n':return ({():Q(float(tok[1:]))} if float(tok[1:]) else {}),i
        if tok[0]=='v':return {(int(tok[1:]),):Q(1)},i
        assert tok[0]=='o',tok
        op=int(tok[1:])
        if op==54:
            count=int(lines[i]);i+=1;out={}
            for _ in range(count):a,i=expr(i);out=add(out,a)
            return out,i
        a,i=expr(i)
        if op==16:return {k:-v for k,v in a.items()},i
        b,i=expr(i)
        if op==0:return add(a,b),i
        if op==1:return add(a,{k:-v for k,v in b.items()}),i
        if op==2:return mul(a,b),i
        if op==5 and b=={():Q(2)}:return mul(a,a),i
        raise AssertionError((name,op))
    for i,line in enumerate(lines):
        if line=='b':
            bounds=[]
            for raw in lines[i+1:i+1+n]:
                f=raw.split();kind=int(f[0]);v=[Q(float(x)) for x in f[1:]]
                lo,hi={0:(v[0],v[-1]),1:('-inf',v[0]),2:(v[0],'inf'),3:('-inf','inf'),4:(v[0],v[0])}[kind] if v else ('-inf','inf')
                bounds.append([str(lo),str(hi)])
        if line=='r':rhs=lines[i+1:i+1+int(lines[1].split()[1])]
        if line.startswith('O0 '):obj,_=expr(i+1);assert line.split()[1]=='0'
        if line.startswith('G0 '):
            grad={(int(a),):Q(float(b)) for a,b in [r.split() for r in lines[i+1:i+1+int(line.split()[1])]] if Q(float(b))}
        if line.startswith('J'):
            f=line.split();row=int(f[0][1:]);count=int(f[1]);jac[row]={(int(a),):Q(float(b)) for a,b in [r.split() for r in lines[i+1:i+1+count]]}
    assert obj is not None and bounds is not None and rhs is not None
    return add(obj,grad),bounds,jac,rhs

def main():
    assert sha(ROOT/'content-manifest.json')==PIN
    manifest=json.loads((ROOT/'content-manifest.json').read_text());inp=json.loads((ROOT/'inputs-manifest.json').read_text())
    for r in manifest['files']+inp['files']:assert sha(ROOT/r['path'])==r['sha256'],r['path']
    git=0
    for sol,repo,commit in [('discopt','/home/sgusev/repo/discopt-dev',inp['discopt']),('scip','/home/sgusev/repo/scip-dev',inp['scip'])]:
        base=ROOT/'inputs/solvers'/sol
        for p in base.rglob('*'):
            if p.is_file():
                b=subprocess.check_output(['git','-C',repo,'show',commit+':'+str(p.relative_to(base))]);assert hashlib.sha256(b).hexdigest()==sha(p);git+=1
    expected=json.loads((ROOT/'inputs/jc07/source/default-read-models.json').read_text())
    maps=json.loads((ROOT/'source-models.json').read_text());byname={d['name']:d for d in maps}
    meta={r['name']:r for r in csv.DictReader((ROOT/'inputs/harness/instancedata.csv').open(),delimiter=';')}
    selected=[n for n in (ROOT/'inputs/harness/sets/full.txt').read_text().split() if (meta[n]['objtype']=='quadratic' and int(meta[n]['nvars'])<=60) or n.startswith('nvs')]
    assert selected==[d['name'] for d in expected]
    for d in expected:
        if d['name'] in byname:
            a=byname[d['name']]
            for k in ['sha256','variables','objective_min','original_sense','rows']:
                # Refused rows preserve refusal, not necessarily identical error wording.
                if k=='rows':
                    for x,y in zip(a[k],d[k],strict=True):assert x==y or ('failure' in x and 'failure' in y and x['sense']==y['sense'])
                else:assert a[k]==d[k]
    records=[]
    for d in maps:
        obj=dec(d['objective_min'])
        for ri,row in enumerate(d['rows']):
            if row['sense']!='==' or 'polynomial' not in row:continue
            p=dec(row['polynomial']);s={i for k in p for i in k}
            if any(len(k)>1 for k in p) or not 2<=len(s)<=12:continue
            signs={1 if v>0 else -1 for k,v in p.items() if k};
            if len(signs)!=1:continue
            edges=[k for k,v in obj.items() if len(k)==2 and k[0]!=k[1] and set(k)<=s and v]
            records.append((d['name'],ri,edges))
    assert len(records)==124 and sum(bool(e) for _,_,e in records)==4
    for n,i,e in records:
        if e:assert any(all(tuple(sorted(x)) in e for x in combinations(t,2)) for t in combinations(sorted({v for k in e for v in k}),3))
    raw=[]
    for name in ['alan','ex2_1_9','meanvarx']:
        obj,bs,js,rs=raw_nl(name);d=byname[name]
        assert obj==dec(d['objective_min']);assert bs==[v['bounds'] for v in d['variables']]
        for nn,ri,e in records:
            if nn==name:
                co=dict(js[ri]);kind,value=rs[ri].split();assert kind=='4'
                co[()]=-Q(float(value));co={k:v for k,v in co.items() if v}
                assert co==dec(d['rows'][ri]['polynomial'])
        raw.append(name)
    spec=importlib.util.spec_from_file_location('lead',ROOT/'check_exact.py');lead=importlib.util.module_from_spec(spec);spec.loader.exec_module(lead)
    rng=random.Random(60793);trials=[]
    for trial in range(42):
        n=1+trial%6;e={}
        for j in range(1,n):
            if rng.randrange(4):e[(rng.randrange(j),j)]=rng.randrange(-4,5)
        q=[rng.randrange(-2,3) for _ in range(n)];t=Q(sum(q),n) if trial%3 else Q(rng.randrange(-3,4))
        c=[Q(rng.randrange(-5,6),3) for _ in range(n)];d={i:Q(rng.randrange(3),2) for i in range(n)}
        answer=whole_max(q,t,c,e,d);other,_=lead.oracle(q,t,c,e,d)
        assert (None if answer is None else answer[0])==(None if other is None else other[0]),trial
        trials.append(None if answer is None else str(answer[0]))
    answer=whole_max([-4,-9,-2,-10,9,-1],0,[-89,-218,-164,0,0,-70],{(0,1):382,(1,2):715,(2,3):1000,(3,4):-1000,(4,5):134},{})
    assert answer[0]==-Q(27138359,566280)
    q=[[4,3,-1],[3,6,1],[-1,1,10]]
    assert q[0][0]==4 and q[0][0]*q[1][1]-q[0][1]**2==15
    det=q[0][0]*(q[1][1]*q[2][2]-q[1][2]**2)-q[0][1]*(q[0][1]*q[2][2]-q[1][2]*q[0][2])+q[0][2]*(q[0][1]*q[1][2]-q[1][1]*q[0][2]);assert det==134
    result={'status':'PASS','content_manifest_sha256':PIN,'direct_content_files':len(manifest['files']),'input_files':len(inp['files']),'immutable_git_sources':git,'source_rows':124,'nonzero_product_rows':4,'all_product_rows_have_triangle':True,'raw_NL_full_objective_domains_resource_checks':raw,'independent_nullspace_random_trials':len(trials),'trial_values':trials,'combined_direction_max':str(answer[0]),'native_solves':0,'frozen_programs_executed':False}
    (HERE/'probe-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
