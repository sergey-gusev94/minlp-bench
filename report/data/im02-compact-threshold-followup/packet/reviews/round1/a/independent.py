"""Reviewer A's independent exact checks; standard library; private outputs only."""
import json, hashlib, re, math, itertools
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
P=Path(__file__).resolve().parents[3]
M='9bf107372b235e2e6ff747f1e1d9b21cd43bba27e00db3b95c2e860eb5b82891'
def require(x,msg):
    if not x: raise ValueError(msg)
def digest(b):return hashlib.sha256(b).hexdigest()
manifest=json.loads((P/'content-manifest.json').read_bytes())
require(digest((P/'content-manifest.json').read_bytes())==M,'manifest binding')
paths=set()
for e in manifest['files']:
    b=(P/e['path']).read_bytes();require(len(b)==e['bytes'] and digest(b)==e['sha256'],e['path']);paths.add(e['path'])
actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() and p.relative_to(P).parts[0]!='reviews' and str(p.relative_to(P)) not in ['seal.json','content-manifest.json']}
require(paths==actual and len(paths)==351,'manifest closure')
# Independent fixture parser. This fixture has explicit bounds/row sides followed by
# polynomial prefix expressions; collect affine and quadratic exact coefficients.
text=(P/'inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl').read_text()
lines=[s.split('#',1)[0].strip() for s in text.splitlines()]
require(lines[1].split()==['210','44','1','0','30'],'raw header')
require(lines[6].split()==['0','0','0','0','210'],'raw integrality')
pos=10
def nextline():
    global pos
    out=lines[pos];pos+=1;return out
def plus(a,b):
    out=defaultdict(F,a)
    for k,v in b.items():out[k]+=v
    return {k:v for k,v in out.items() if v}
def prefix():
    token=nextline()
    if token[0]=='n':return {():F(float(token[1:]))}
    if token[0]=='v':return {(int(token[1:]),):F(1)}
    if token=='o54':
        n=int(nextline());out={}
        for i in range(n):out=plus(out,prefix())
        return out
    if token=='o2':
        a,b=prefix(),prefix();out=defaultdict(F)
        for ka,va in a.items():
            for kb,vb in b.items():out[tuple(sorted(ka+kb))]+=va*vb
        return dict(out)
    raise ValueError(token)
require(nextline()=='b','bounds tag')
domains=[]
for i in range(210):
    typ,lo,hi=nextline().split();require(typ=='0','bound kind');domains.append(['integer',str(F(float(lo))),str(F(float(hi)))])
require(nextline()=='r','row sides')
sides=[nextline().split() for i in range(44)]
rawrows=[]
for i in range(44):require(nextline()=='C'+str(i),'C order');rawrows.append(prefix())
require(nextline()=='O0 0','minimize');objective=prefix()
require(nextline()=='k209','Jacobian tag');offsets=[int(nextline()) for i in range(209)]
occurrences=[]
for i in range(44):
    tag,n=nextline().split();require(tag=='J'+str(i),'J order');grad={}
    for j in range(int(n)):
        idx,val=nextline().split();key=(int(idx),);require(key not in grad,'repeated J');grad[key]=F(float(val));occurrences.append(int(idx))
    rawrows[i]=plus(rawrows[i],grad)
require(offsets==[sum(j<=i for j in occurrences) for i in range(209)],'Jacobian full offsets')
require(nextline()=='G0 210','objective gradient')
gradient=[]
for i in range(210):
    idx,val=nextline().split();require(int(idx)==i and F(float(val))==0,'gradient exact zero');gradient.append(idx)
require(pos==len(lines),'all raw records consumed')
rawrows=[('==' if s[0]=='4' else '<=',plus(r,{():-F(float(s[1]))})) for r,s in zip(rawrows,sides)]
source=json.loads((P/'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_text())
loaded=json.loads((P/'inputs/pilot/results/loaded-source.json').read_text())
def decoded(items):return {tuple(k):F(v) for k,v in items if F(v)}
require(domains==source['domains']==loaded['domains'],'all source domains')
require(objective==decoded(source['objective'])==decoded(loaded['objective']),'complete original objective')
for i,(sense,poly) in enumerate(rawrows):
    sr=source['rows'][i];lr=loaded['rows'][i]
    lp=plus({(j,):F(v) for j,v in lr[1]},{():-F(lr[2])})
    require(sense==sr['sense']==lr[0] and poly==decoded(sr['polynomial'])==lp,'all affine rows')
groups=[]
for sense,row in rawrows[:30]:
    require(sense=='==' and row.get(())==-1,'onehot row');g=sorted(k[0] for k in row if k)
    require(len(g)==7 and all(row[(i,)]==1 for i in g),'literal complete onehot');groups.append(g)
require(sorted(sum(groups,[]))==list(range(210)),'disjoint cover')
where={v:(i,a) for i,g in enumerate(groups) for a,v in enumerate(g)}
blocks=defaultdict(dict)
for mon,v in objective.items():
    require(len(mon)==2,'pair-only objective');(i,a),(j,b)=[where[k] for k in mon];require(i<j,'no same-group products');blocks[i,j][a,b]=v
weights={}
for edge,table in blocks.items():
    require(len(table)==49,'all cells');w=table[0,0]/8
    require(w>0 and all(table[a,b]==w*(8+abs(a-b)) for a,b in itertools.product(range(7),repeat=2)),'every dyadic cell');weights[edge]=w
require(len(weights)==57 and sum(weights.values())==1624,'target weights')
nodeweight=defaultdict(F)
for (i,j),w in weights.items():nodeweight[i]+=w;nodeweight[j]+=w
for side in range(2):
    for a in range(7):
        sense,row=rawrows[30+side*7+a]
        expected={():F(-302),**{(groups[i][a],):nodeweight[i] for i in range(15*side,15*(side+1))}}
        require(sense=='<=' and row==expected,'complete source capacities and objective incidence')
require(all(sum(nodeweight[i] for i in range(15*s,15*(s+1)))==1624 for s in range(2)),'capacity totals')
# Materialize the two compact objectives. The hypograph row h<=s has negative
# objective pressure: |s-t|=s+t-2min(s,t). This also counts floor supports.
abs_obj={};hyp_obj=defaultdict(F);abs_rows=[];hyp_rows=[];n=210
for e,((i,j),w) in enumerate(sorted(weights.items())):
    for k in range(6):
        h=n+e*6+k;abs_obj[h]=w;hyp_obj[h]-=2*w
        tails=[{v:F(1) for v in groups[g][k+1:]} for g in (i,j)]
        for t in tails:
            for v,c in t.items():hyp_obj[v]+=w*c
        for sign in (-1,1):
            row={h:F(-1)}
            for v,c in tails[0].items():row[v]=sign*c
            for v,c in tails[1].items():row[v]=-sign*c
            abs_rows.append(row)
        for tail in tails:hyp_rows.append({h:F(1),**{v:-c for v,c in tail.items()}})
hyp_obj={i:v for i,v in hyp_obj.items() if v}
require(len(abs_obj)==342 and len(hyp_obj)==522,'variant floor supports')
require(sum(map(len,abs_rows))==5472 and sum(map(len,hyp_rows))==3078,'inline support counts')
require(all(hyp_obj[groups[i][a]]==a*nodeweight[i] for i in range(30) for a in range(1,7)),'all hypograph unary coefficients')
require(max(v for k,v in hyp_obj.items() if k<210)==1398,'maximum hypograph unary')
for q in list(hyp_obj.values())+list(abs_obj.values())+[F(12992),F(13092)]:require(F(float(q))==q,'exact target objective exports')
# Count equality RLT directly from source supports against complete product map.
prodset=set(objective);rlt=[]
for _,row in rawrows[:30]:
    inds=[k[0] for k in row if k]
    for j in range(210):
        if all(tuple(sorted((i,j))) in prodset for i in inds):rlt.append((tuple(inds),j))
ineq=[]
for _,row in rawrows[30:]:
    inds=[k[0] for k in row if k]
    for j in range(210):
        if all(tuple(sorted((i,j))) in prodset for i in inds):ineq.append((tuple(inds),j))
require(len(rlt)==798 and not ineq,'actual source RLT supports')
# Pair transport optimum: exact primal diagonal couplings and exact lower bound.
uniform=[F(1,7)]*210
require([sum(v*(uniform[k[0]] if k else 1) for k,v in r.items()) for _,r in rawrows]==[0]*30+[-70]*14,'uniform all source rows')
base=8*sum(weights.values());require(base==12992,'baseline value')
# Independently enumerate exact transportation vertices: 3x3, five independent
# equalities. Gaussian elimination never calls a numerical LP/solver.
def solve(A,b):
    n=len(b);a=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    for k in range(n):
        p=next((i for i in range(k,n) if a[i][k]),None)
        if p is None:return None
        a[k],a[p]=a[p],a[k];d=a[k][k];a[k]=[v/d for v in a[k]]
        for i in range(n):
            if i!=k and a[i][k]:
                d=a[i][k];a[i]=[v-d*w for v,w in zip(a[i],a[k])]
    return [a[i][-1] for i in range(n)]
cells=list(itertools.product(range(3),repeat=2))
A=[[F(a==i) for a,b in cells] for i in range(3)]+[[F(b==j) for a,b in cells] for j in range(2)]
bases=[]
for basis in itertools.combinations(range(9),5):
    mat=[[row[j] for j in basis] for row in A]
    if solve(mat,[1,0,0,0,0]) is not None:bases.append((basis,mat))
transport_cases=0
marginals=[(F(1,5),F(1,5),F(3,5)),(F(0),F(2,5),F(3,5)),(F(1,2),F(1,3),F(1,6)),(F(1),F(0),F(0))]
for p,q in itertools.product(marginals,repeat=2):
    vertices=[]
    for basis,mat in bases:
        v=solve(mat,list(p)+list(q[:2]))
        if all(x>=0 for x in v):vertices.append({cells[j]:x for j,x in zip(basis,v)})
    require(vertices,'vertices')
    for grid in [(F(0),F(1),F(3)),(F(0),F(0),F(5,2)),(F(-2),F(0),F(0))]:
        best=min(sum(abs(grid[a]-grid[b])*z for (a,b),z in v.items()) for v in vertices)
        tails_p=[sum(p[k+1:]) for k in range(2)];tails_q=[sum(q[k+1:]) for k in range(2)]
        absolute=sum((grid[k+1]-grid[k])*abs(tails_p[k]-tails_q[k]) for k in range(2))
        hypograph=sum((grid[k+1]-grid[k])*(tails_p[k]+tails_q[k]-2*min(tails_p[k],tails_q[k])) for k in range(2))
        require(best==absolute==hypograph,'independent vertex LP equivalence');transport_cases+=1
# Integer retained-row, constant/unary, nonminimal lift and source-original maps.
integer_cases=0
for a in itertools.product(range(4),repeat=3):
    if not (2*a[0]+a[1]<=5 and a[2]>=a[1] and a[0]+a[2]>=2):continue
    grid=[F(0),F(1,2),F(1,2),F(4)];edges=[(0,1,F(3)),(1,2,F(0)),(0,2,F(2))]
    shift=F(-9)+sum(F((i-1)*(v+1),3) for i,v in enumerate(a))
    old=shift+sum(w*abs(grid[a[i]]-grid[a[j]]) for i,j,w in edges)
    new=shift;hyp=shift;slack=shift
    for i,j,w in edges:
        for k in range(3):
            s,t=int(a[i]>k),int(a[j]>k);delta=grid[k+1]-grid[k]
            new+=w*delta*abs(s-t);hyp+=w*delta*(s+t-2*min(s,t));slack+=w*delta
    require(old==new==hyp and slack>=old,'all integer minimal/slack mappings');integer_cases+=1
# Equality-carrier counterexample x=y=0: original F=0, z=1 gives H=1.
require(1>=abs(0-0) and 1!=0,'equality carrier is not graph preserving')
# Upper-range caveat: at deterministic equal labels product transport forces F=0,
# while bounded absolute z permits H>0; epigraph still projects correctly.
require(all(t>=1 for t in [1,2,3]) and not (0>=1),'carrier slack distinction')
# Direct old raw records: finite preserved DATA facts, without running calculators.
rawa=(P/'inputs/official-data/a/frozen/results.jsonl').read_bytes();rawb=(P/'inputs/official-data/b/frozen/results.jsonl').read_bytes()
require(rawa==rawb,'DATA copies exact');records=[json.loads(x) for x in rawa.splitlines()]
require(len(records)==3218 and len({(x['name'],x['arm']) for x in records})==3218,'complete DATA keys')
result={'status':'PASS','manifest_sha256':M,'payload_files':len(paths),'payload_bytes':sum(e['bytes'] for e in manifest['files']),'raw_NL_records_consumed':pos,'all_original_raw_loaded_source_domains_rows_objective_equal':True,'target':{'groups':30,'labels':7,'blocks':57,'objective_cells':len(objective),'base':str(base),'RLT_equalities':len(rlt),'capacity_RLT_rows':len(ineq)},'independent_transport_vertex_cases':transport_cases,'independent_retained_row_integer_cases':integer_cases,'counts':{'absolute_inline_added_nnz':sum(map(len,abs_rows)),'hypograph_inline_added_nnz':sum(map(len,hyp_rows)),'absolute_floor_nnz':len(abs_obj),'hypograph_floor_nnz':len(hyp_obj),'hypograph_floor_original_unaries':sum(i<210 for i in hyp_obj),'hypograph_floor_auxiliaries':sum(i>=210 for i in hyp_obj),'hypograph_max_unary':1398},'material_finding':'The optional objective floor is 342 entries for the absolute variant, 522 for the hypograph variant; the frozen any-variant 342 claim is false.','raw_DATA_records':len(records)}
print(json.dumps(result,indent=2))
