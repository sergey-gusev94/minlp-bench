"""Independent reviewer B checks. Standard library, read-only packet inputs."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from collections import Counter
import hashlib,json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dec(a):return {tuple(k):Q(v) for k,v in a}
def add(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,Q(0))+v
    return {k:v for k,v in c.items() if v}
def scale(a,c):return {k:c*v for k,v in a.items() if c*v}
def mul(a,b):
    c={}
    for k,v in a.items():
        for l,w in b.items():
            t=tuple(sorted(k+l));assert len(t)<=2;c[t]=c.get(t,Q(0))+v*w
    return {k:v for k,v in c.items() if v}

def raw_obj(name):
    lines=[l.split('#')[0].strip() for l in (ROOT/'inputs/nl'/(name+'.nl')).read_text().splitlines()]
    nobj=next(i for i,l in enumerate(lines) if l.startswith('O0 '));sense=int(lines[nobj].split()[1]);pos=nobj+1
    def expr():
        nonlocal pos
        s=lines[pos];pos+=1
        if s.startswith('v'):return {(int(s[1:]),):Q(1)}
        if s.startswith('n'):return {():Q(float(s[1:]))} if float(s[1:]) else {}
        assert s.startswith('o'),s
        op=int(s[1:])
        if op==54:
            n=int(lines[pos]);pos+=1;c={}
            for _ in range(n):c=add(c,expr())
            return c
        if op==16:return scale(expr(),-1)
        a,b=expr(),expr()
        if op==0:return add(a,b)
        if op==1:return add(a,scale(b,-1))
        if op==2:return mul(a,b)
        if op==5:
            assert b=={():Q(2)};return mul(a,a)
        raise AssertionError(op)
    ans=expr()
    gi=next(i for i,l in enumerate(lines) if l.startswith('G0 '))
    for l in lines[gi+1:gi+1+int(lines[gi].split()[1])]:
        i,c=l.split();ans=add(ans,{(int(i),):Q(float(c))})
    return scale(ans,-1 if sense else 1),lines

def determinant(a):
    if not a:return Q(1)
    if len(a)==1:return a[0][0]
    return sum(((-1)**j)*a[0][j]*determinant([r[:j]+r[j+1:] for r in a[1:]]) for j in range(len(a)))
def cramer(a,b):
    d=determinant(a)
    if not d:return None
    return [determinant([r[:j]+[bi]+r[j+1:] for r,bi in zip(a,b)])/d for j in range(len(a))]

def simplex_minimum():
    q=[-4,-9,-2,-10,9,-1];vertices=[]
    for i in [0,1,2,3,5]:
        v=[Q(0)]*6;v[i]=Q(9,9-q[i]);v[4]=Q(-q[i],9-q[i]);vertices.append(v)
    a=[89,218,164,0,0,70];edges={(0,1):-382,(1,2):-715,(2,3):-1000,(3,4):1000,(4,5):-134}
    # Homogeneous barycentric quadratic: affine contribution uses sum beta=1.
    C=[[sum(ai*(vi+wi)/2 for ai,vi,wi in zip(a,v,w))+sum(c*(v[i]*w[j]+w[i]*v[j])/2 for (i,j),c in edges.items()) for w in vertices] for v in vertices]
    best=None;faces=0;singular=0
    for size in range(1,6):
        for s in combinations(range(5),size):
            faces+=1;mat=[[2*C[i][j] for j in s]+[-Q(1)] for i in s]+[[Q(1)]*size+[Q(0)]]
            sol=cramer(mat,[Q(0)]*size+[Q(1)])
            if sol is None:singular+=1;continue
            if min(sol[:-1])<0:continue
            val=sum(sol[i]*C[s[i]][s[j]]*sol[j] for i in range(size) for j in range(size))
            if best is None or val<best[0]:
                u=[sum(sol[k]*vertices[i][j] for k,i in enumerate(s)) for j in range(6)];best=(val,u)
    assert faces==31 and best[0]==Q(27138359,566280)
    return {'faces':faces,'singular':singular,'value':str(best[0]),'attainer':list(map(str,best[1]))}

def main():
    assert sha(ROOT/'content-manifest.json')=='ba6aa4ad3cb77898c24dd593ae002f728d9ed40475ef18e102b5935cef5575b2'
    manifest=json.loads((ROOT/'content-manifest.json').read_text())
    for r in manifest['files']:assert sha(ROOT/r['path'])==r['sha256'],r['path']
    models={d['name']:d for d in json.loads((ROOT/'source-models.json').read_text())}
    screens=json.loads((ROOT/'source-screen.json').read_text());actual=[];counts=Counter()
    for name,m in models.items():
        objective=dec(m['objective_min'])
        for j,row in enumerate(m['rows']):
            if row['sense']!='==' or 'polynomial' not in row:continue
            p=dec(row['polynomial']);r={k[0]:v for k,v in p.items() if len(k)==1}
            if any(len(k)>1 for k in p) or not 2<=len(r)<=12 or not(all(v>0 for v in r.values()) or all(v<0 for v in r.values())):continue
            es=[k for k,v in objective.items() if len(k)==2 and k[0]!=k[1] and set(k)<=set(r)]
            counts['rows']+=1;counts['nonzero' if es else 'zero']+=1
            if es:
                triangles=[s for s in combinations(r,3) if all(tuple(sorted(e)) in es for e in combinations(s,2))]
                assert triangles;actual.append((name,j,len(es)))
    assert dict(counts)=={'rows':124,'nonzero':4,'zero':120}
    assert sorted(actual)==[('alan',0,3),('alan',1,3),('ex2_1_9',0,22),('meanvarx',0,21)]
    raw=[]
    for name in ['alan','ex2_1_9','meanvarx']:
        obj,lines=raw_obj(name);assert obj==dec(models[name]['objective_min']);raw.append(name)
        nvars=int(lines[1].split()[0]);b_start=lines.index('b')
        nbin=int(lines[6].split()[0]);assert lines[6].split()[1:]==['0','0','0','0']
        for i,line in enumerate(lines[b_start+1:b_start+1+nvars]):
            v=line.split()
            assert v[0] in ['0','2']
            bounds=[str(Q(float(v[1]))),str(Q(float(v[2]))) if v[0]=='0' else 'inf']
            assert bounds==models[name]['variables'][i]['bounds']
            assert models[name]['variables'][i]['type']==('binary' if i>=nvars-nbin else 'continuous')
        # Every affine C row in these models has zero NL expression; J contains the coefficients.
        for ri in [r['row'] for r in screens['rows'] if r['name']==name]:
            at=lines.index('C'+str(ri));assert lines[at+1]=='n0'
            ji=next(i for i,l in enumerate(lines) if l.startswith('J'+str(ri)+' '));n=int(lines[ji].split()[1])
            terms={(int(i),):Q(float(v)) for i,v in (l.split() for l in lines[ji+1:ji+1+n]) if float(v)}
            ri_start=lines.index('r');rr=lines[ri_start+1+ri].split();assert rr[0]=='4';rhs=Q(float(rr[1]))
            if rhs:terms[()]=-rhs
            assert terms==dec(models[name]['rows'][ri]['polynomial'])
    assert determinant([[Q(4),Q(3),Q(-1)],[Q(3),Q(6),Q(1)],[Q(-1),Q(1),Q(10)]])==134
    result={'status':'PASS','content_files_hashed':len(manifest['files']),'source_census':dict(counts),'nonzero_rows':actual,'direct_NL_objective_resource_domain_type_agreement':raw,'independent_barycentric_minimum':simplex_minimum(),'scope':'No native LP point or performance claim; finite source deferral only.'}
    (HERE/'probe-result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
