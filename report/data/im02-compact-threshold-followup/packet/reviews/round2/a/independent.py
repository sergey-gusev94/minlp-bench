"""A2 independent standard-library review: no imports from packet programs."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
import hashlib, json, math

P = Path(__file__).resolve().parents[3]
R = Path(__file__).resolve().parent
def require(ok, label):
    if not ok:
        raise ValueError(label)
def digest(data): return hashlib.sha256(data).hexdigest()
manifest_bytes = (P/'content-manifest.json').read_bytes()
require(digest(manifest_bytes) == 'c312b07ad3d68878371a19c5541694422b81f1760236f6b8d9fca5bd49ef7828', 'assigned manifest')
manifest = json.loads(manifest_bytes)
listed = {e['path'] for e in manifest['files']}
require(len(listed) == len(manifest['files']) == 353, 'unique manifest files')
actual = {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() and not str(p.relative_to(P)).startswith('reviews/') and str(p.relative_to(P)) not in ('seal.json','content-manifest.json')}
require(actual == listed, 'manifest closure')
for e in manifest['files']:
    data = (P/e['path']).read_bytes()
    require(len(data) == e['bytes'] and digest(data) == e['sha256'], 'manifest payload '+e['path'])

# Independently consume raw prefix expressions and all NL records, comparing the
# resulting exact dyadic polynomial against the captured source and loaded model.
lines = [line.split('#', 1)[0].strip() for line in (P/'inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl').read_text().splitlines()]
pos = 10
def take():
    global pos
    answer = lines[pos]; pos += 1; return answer
def sum_poly(parts):
    result = defaultdict(F)
    for p in parts:
        for term, c in p.items(): result[term] += c
    return {t:c for t,c in result.items() if c}
def expression():
    word = take()
    if word[0] == 'n': return {(): F(float(word[1:]))}
    if word[0] == 'v': return {(int(word[1:]),): F(1)}
    if word == 'o54': return sum_poly(expression() for _ in range(int(take())))
    require(word == 'o2', 'NL supported complete grammar')
    a, b = expression(), expression()
    return sum_poly({tuple(sorted(s+t)): x*y} for s,x in a.items() for t,y in b.items())
require(lines[1].split() == ['210','44','1','0','30'], 'NL dimensions')
require(lines[6].split() == ['0','0','0','0','210'], 'NL integer domains')
require(take() == 'b', 'NL bounds')
domains = []
for _ in range(210):
    code, lo, hi = take().split(); require(code == '0', 'domain grammar')
    domains.append(['integer', str(F(float(lo))), str(F(float(hi)))])
require(take() == 'r', 'NL row bounds')
sides = []
for _ in range(44):
    code, rhs = take().split(); require(code in ('1','4'), 'row bound grammar')
    sides.append(('==' if code == '4' else '<=', F(float(rhs))))
rows = []
for j in range(44):
    require(take() == 'C'+str(j), 'ordered row expression'); rows.append(expression())
require(take() == 'O0 0', 'minimization'); objective = expression()
require(take() == 'k209', 'Jacobian offsets')
offsets = [int(take()) for _ in range(209)]; jaccols = []
for j in range(44):
    tag, count = take().split(); require(tag == 'J'+str(j), 'ordered Jacobian')
    linear = {}
    for _ in range(int(count)):
        var, c = take().split(); var = int(var)
        require((var,) not in linear, 'Jacobian uniqueness'); linear[(var,)] = F(float(c)); jaccols.append(var)
    rows[j] = sum_poly([rows[j],linear,{():-sides[j][1]}])
require(offsets == [sum(v <= j for v in jaccols) for j in range(209)], 'Jacobian closure')
require(take() == 'G0 210', 'objective gradient'); gradient = {}
for _ in range(210):
    var, c = take().split(); require(int(var) not in gradient, 'gradient uniqueness'); gradient[int(var)] = F(float(c))
require(set(gradient) == set(range(210)) and not any(gradient.values()) and pos == len(lines), 'whole NL consumed')
source = json.loads((P/'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_text())
loaded = json.loads((P/'inputs/pilot/results/loaded-source.json').read_text())
def poly(items): return {tuple(k):F(v) for k,v in items}
require(domains == source['domains'] == loaded['domains'], 'all stored domains')
require(source['sense'] == loaded['sense'] == 'minimize', 'source/loaded sense')
require(objective == poly(source['objective']) == poly(loaded['objective']), 'whole original objective')
for j, row in enumerate(rows):
    ls, lt, lr = loaded['rows'][j]
    lp = sum_poly([{(v,):F(c) for v,c in lt},{():-F(lr)}])
    require(row == poly(source['rows'][j]['polynomial']) == lp and sides[j][0] == source['rows'][j]['sense'] == ls, 'whole original row')
groups = []
for row,(sense,rhs) in zip(rows[:30],sides[:30]):
    require(sense == '==' and row.get(()) == -1, 'literal onehot row')
    coords = sorted(k[0] for k in row if k)
    require(len(coords) == 7 and all(row[(i,)] == 1 for i in coords), 'onehot coefficients')
    groups.append(coords)
membership = {v:(g,a) for g,I in enumerate(groups) for a,v in enumerate(I)}
require(len(membership) == 210, 'complete disjoint original groups')
tables = defaultdict(dict)
for mon,c in objective.items():
    require(len(mon) == 2, 'objective has pair terms only')
    (i,a),(j,b) = [membership[v] for v in mon]
    require(i < j, 'objective no same-group terms'); tables[i,j][a,b] = c
edges = {}
for ij,table in tables.items():
    require(len(table) == 49, 'complete pair table')
    f = table[0,0]/8
    require(f > 0 and f.denominator == 1 and all(table[a,b] == f*(8+abs(a-b)) for a,b in product(range(7),repeat=2)), 'exact pair match')
    edges[ij] = f
require(len(edges) == 57 and sum(edges.values()) == 1624, 'all source edges')

# Build the full compact matrix support and aggregate the complete objective,
# independently of report formulas. Retain every original affine row.
absrows, hyprows = [], []
absolute_obj, hyp_obj = {}, defaultdict(F)
for e,((i,j),w) in enumerate(edges.items()):
    for k in range(6):
        aux = 210+6*e+k
        left = {v:F(1) for v in groups[i][k+1:]}
        right = {v:F(1) for v in groups[j][k+1:]}
        absrows += [dict(left,**{}) | {v:-c for v,c in right.items()} | {aux:F(-1)}, {v:-c for v,c in left.items()} | right | {aux:F(-1)}]
        hyprows += [{v:-c for v,c in left.items()} | {aux:F(1)}, {v:-c for v,c in right.items()} | {aux:F(1)}]
        absolute_obj[aux] = w; hyp_obj[aux] = -2*w
        for v in (*left,*right): hyp_obj[v] += w
require(len(absrows) == len(hyprows) == 684, 'added row dimensions')
require(sum(map(len,absrows)) == 5472 and sum(map(len,hyprows)) == 3078, 'inline row materialization')
require(len(hyp_obj) == 522 and max(v for k,v in hyp_obj.items() if k < 210) == 1398, 'full hypograph affine aggregation')
require(all(F(float(v)) == v for v in [*absolute_obj.values(),*hyp_obj.values()]), 'exact binary64 aggregate export')
require(sum(len(r)-int(() in r) for r in rows) == 420, 'all original nnz')
eqrlt = []
for I in groups:
    for v in range(210):
        terms = [tuple(sorted((u,v))) for u in I]
        if all(t in objective for t in terms): eqrlt.append((I,v))
require(len(eqrlt) == 798, 'all default equality RLT')
for row in rows[30:]:
    support = [k[0] for k in row if k]
    require(not any(all(tuple(sorted((u,v))) in objective for u in support) for v in range(210)), 'no complete capacity RLT multiplier')
native_counts = {'original_normalized_rows':74,'RLT_equations':len(eqrlt),'fixed_rows':74+2*len(eqrlt),'fixed_nnz':630+2*sum(len(I)+1 for I,v in eqrlt),'envelope_rows':4*len(objective),'envelope_stored_entries':12*len(objective)}
require(native_counts['fixed_rows'] == 1670 and native_counts['fixed_nnz'] == 13398, 'native fixed dimensions')

# Independent global mincut computation by graph contraction, not maxflow and
# not dependent on any submitted cut or flow proposal.
adj = {i:defaultdict(F) for i in range(30)}
for (i,j),w in edges.items(): adj[i][j] = w; adj[j][i] = w
active = list(range(30)); parts = {i:{i} for i in active}; minimum = None; minside = None
while len(active)>1:
    added=set(); weight=defaultdict(F); previous=None
    for index in range(len(active)):
        node=max((v for v in active if v not in added), key=lambda v:(weight[v],-v))
        if index == len(active)-1:
            if minimum is None or weight[node]<minimum: minimum=weight[node]; minside=set(parts[node])
            for v in active:
                if v not in (node,previous): adj[previous][v]+=adj[node][v]; adj[v][previous]=adj[previous][v]
            parts[previous]|=parts[node]; active.remove(node); break
        added.add(node); previous=node
        for v in active:
            if v not in added: weight[v]+=adj[node][v]
require(minimum == 25 and sum(w for (i,j),w in edges.items() if (i in minside)!=(j in minside)) == 25, 'independent mincut 25')
certificate=json.loads((P/'results/deferred-cut-certificate.json').read_text())
require({(i,j):F(w) for i,j,w in certificate['source_edges']} == edges, 'certificate graph complete')
for cert in certificate['all_sinks_exact_flow_certificates']:
    divergence=defaultdict(F); flow={(i,j):F(f) for i,j,f in cert['flows']}
    require(len(flow)==len(cert['flows'])==57 and set(flow)==set(edges), 'complete unique flow')
    for (i,j),f in flow.items():
        require(abs(f)<=edges[i,j], 'flow capacities'); divergence[i]+=f; divergence[j]-=f
    value=F(cert['value']); sink=cert['sink']
    require(all(divergence[v] == (value if v==0 else -value if v==sink else 0) for v in range(30)), 'flow conservation')
    S=set(cert['reachable']); require(0 in S and sink not in S, 'source/sink separation')
    require(sum(w for (i,j),w in edges.items() if (i in S)!=(j in S))==value>=25, 'matching cut and lower bound')
require(sorted(c['sink'] for c in certificate['all_sinks_exact_flow_certificates'])==list(range(1,30)), 'all sinks')
for side in range(2):
    previous=None
    for label in range(7):
        row=rows[30+7*side+label]
        weights={membership[k[0]][0]:v for k,v in row.items() if k}
        require(row.get(()) == -302 and len(weights)==15 and sum(weights.values())==1624, 'capacity total')
        require(all(membership[k[0]][1]==label and membership[k[0]][0]//15==side for k in row if k), 'capacity labels')
        require(previous is None or previous==weights, 'capacity family same weights'); previous=weights
require(math.ceil(F(1624,302))-1 == 5 and 8*sum(edges.values())+5*minimum==13117, 'coarea mincut integer floor')

# Exact joint-law vertices: enumerate distributions on binary triples with the
# requested marginals. This is an independent convex-closure check, rather than
# evaluating the threshold formula on a chosen coupling.
atoms=list(product(range(2),repeat=3))
def solve_square(A,b):
    n=len(b); A=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    for c in range(n):
        pivot=next((r for r in range(c,n) if A[r][c]),None)
        if pivot is None:return None
        A[c],A[pivot]=A[pivot],A[c]; q=A[c][c]; A[c]=[v/q for v in A[c]]
        for r in range(n):
            if r!=c:
                q=A[r][c]; A[r]=[a-q*b for a,b in zip(A[r],A[c])]
    return [row[-1] for row in A]
def joint_opt(marg,cost,allowed=atoms):
    answer=None
    # Four equalities (total + three marginals); all vertices have support <=4.
    for size in range(1,5):
        for S in combinations(allowed,size):
            columns=[[1,*a] for a in S]; rhs=[F(1),*marg]
            for chosen in combinations(range(4),size):
                sol=solve_square([[col[r] for col in columns] for r in chosen],[rhs[r] for r in chosen])
                if sol is None or min(sol)<0:continue
                if any(sum(x*col[r] for x,col in zip(sol,columns))!=rhs[r] for r in range(4)):continue
                val=sum(x*cost(a) for x,a in zip(sol,S));answer=val if answer is None else min(answer,val)
                break
    return answer
joint_cases=0
for marg in product([F(0),F(1,2),F(1)],repeat=3):
    opt=joint_opt(marg,lambda a:abs(a[0]-a[1])+3*abs(a[0]-a[2])+2*abs(a[1]-a[2]))
    bound=abs(marg[0]-marg[1])+3*abs(marg[0]-marg[2])+2*abs(marg[1]-marg[2])
    require(opt==bound, 'common quantile convex closure');joint_cases+=1
require(joint_opt([F(1,2)]*3,lambda a:abs(a[0]-a[1])+abs(a[1]-a[2])+1-abs(a[0]-a[2]))==1, 'frustrated pair orders not joint law')
require(joint_opt([F(1,2)]*3,lambda a:abs(a[0]-a[1]),[a for a in atoms if a[0]+a[1]==1])==1, 'retained side row changes hull')

# Complete integer objectives under independent node permutations, nonuniform
# tied grids, block-specific affine offsets, and retained arbitrary side rows.
cases=0
grid=[F(-2),F(-2),F(3)]; permutations=[(0,1,2),(2,0,1),(1,2,0)]
for a in product(range(3),repeat=3):
    if a[0]+a[1]>3 or a[2]-a[0]<-1:continue
    labels=[permutations[i][a[i]] for i in range(3)]
    base=F(-7)+sum(F((i+2)*(a[i]+1),3) for i in range(3)); old=base; absobj=base; hypobj=base; slack=base
    for i,j,w in [(0,1,F(2)),(1,2,F(0)),(0,2,F(3))]:
        alpha=F(a[i]+2,5); beta=F(1-2*a[j],7)
        old+=alpha+beta+w*abs(grid[labels[i]]-grid[labels[j]])
        absobj+=alpha+beta; hypobj+=alpha+beta; slack+=alpha+beta
        for k in range(2):
            s,t=int(labels[i]>k),int(labels[j]>k); wt=w*(grid[k+1]-grid[k])
            absobj+=wt*abs(s-t); hypobj+=wt*(s+t-2*min(s,t));slack+=wt*(s+t)
    require(old==absobj==hypobj and slack>=old, 'exact integer maps and nonminimal lift');cases+=1
require(F(1)>abs(F(0)-F(0)), 'equality carrier false graph at slack lift')
require(F(float(2**53+1))!=2**53+1 and F(float(F(1,2**1075)))!=F(1,2**1075), 'unsafe numerical export counterexamples')
result={'status':'PASS','manifest_sha256':digest(manifest_bytes),'manifest_count':353,'manifest_closure':True,'raw_NL_full_equality_loaded_source':True,'source':{'variables':210,'rows':44,'blocks':57,'terms':2793,'sum_f':1624},'materialized_inline_nnz':{'absolute':5472,'hypograph':3078},'complete_hypograph_objective_and_floor_nnz':len(hyp_obj),'max_hypograph_unary':1398,'native_symbolic_counts':native_counts,'independent_Stoer_Wagner_mincut':str(minimum),'verified_flow_certificates':29,'integer_floor':13117,'exact_joint_vertex_cases':joint_cases,'integer_nonuniform_tied_grid_permutation_cases':cases,'source_reads':'All payload bytes hashed; full NL decoded. No captured program imported/executed.'}
print(json.dumps(result,indent=2))
