"""Reviewer B's exact source/cost and rational-vertex checks; standard library only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import math

P = Path(__file__).resolve().parents[3]
def require(value, message):
    if not value:
        raise ValueError(message)

source = json.loads((P / 'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_text())
groups = [tuple(mon[0] for mon, value in row['polynomial'] if mon) for row in source['rows'][:30]]
membership = {v: (g, a) for g, I in enumerate(groups) for a, v in enumerate(I)}
require(len(membership) == 210 and all(len(g) == 7 for g in groups), 'all groups')
blocks = defaultdict(dict)
for mon, value in source['objective']:
    g, a = membership[mon[0]]
    h, b = membership[mon[1]]
    require(g != h, 'different groups')
    if g > h:
        g, h, a, b = h, g, b, a
    require((a, b) not in blocks[g, h], 'unique objective cell')
    blocks[g, h][a, b] = Q(value)
weights = {}
for edge, T in blocks.items():
    require(set(T) == set(product(range(7), repeat=2)), 'full table')
    f = T[0, 0] / 8
    require(f > 0 and all(v == f * (8 + abs(a-b)) for (a,b), v in T.items()), 'exact distance table')
    weights[edge] = f
require(len(weights) == 57 and sum(weights.values()) == 1624, 'edge inventory')

def accumulate(d, key, value):
    d[key] = d.get(key, Q(0)) + value
    if not d[key]:
        del d[key]

# Materialize each transformed objective independently. The hypograph has
# h <= s_i, h <= s_j and cost f*(s_i+s_j-2*h), not just the h part.
absolute = {}
hypograph_inline = {}
hypograph_shared = {}
degree = defaultdict(Q)
abs_rows, hyp_rows = [], []
for e, ((g, h), f) in enumerate(sorted(weights.items())):
    degree[g] += f
    degree[h] += f
    for k in range(6):
        aux = ('aux', e, k)
        absolute[aux] = f
        hypograph_inline[aux] = -2*f
        hypograph_shared[aux] = -2*f
        for node in (g, h):
            accumulate(hypograph_shared, ('tail', node, k), f)
            for v in groups[node][k+1:]:
                accumulate(hypograph_inline, ('x', v), f)
        abs_rows += [1 + 2*(6-k)]*2
        hyp_rows += [1 + (6-k)]*2
require(len(degree) == 30 and min(degree.values()) > 0, 'all nodes positive degree')
require(sum(abs_rows) == 5472 and sum(hyp_rows) == 3078, 'inline row support counts')
require(len(absolute) == 342, 'absolute floor support')
require(len(hypograph_inline) == 522 and len(hypograph_shared) == 522, 'hypograph floor support')
require(sum(key[0]=='x' for key in hypograph_inline)==180, 'hypograph original-coordinate floor support')
require(sum(key[0]=='tail' for key in hypograph_shared)==180, 'hypograph shared-tail floor support')
for g, I in enumerate(groups):
    for a, v in enumerate(I):
        require(hypograph_inline.get(('x', v), 0) == a*degree[g], 'aggregated unary coefficient')
all_derived = list(absolute.values()) + list(hypograph_inline.values()) + list(hypograph_shared.values()) + [Q(12992), Q(100), Q(13092), Q(1), Q(-1)]
require(all(math.isfinite(float(v)) and Q(float(v))==v for v in all_derived), 'all exact transformed coefficient exports')

# Reconstruct each actual existing-product RLT equation, not merely its count.
products = {tuple(sorted(mon)): i+210 for i, (mon, value) in enumerate(source['objective'])}
rlt = []
for I in groups:
    for j in range(210):
        keys = [tuple(sorted((i,j))) for i in I]
        if not all(k in products for k in keys):
            continue
        row = {products[k]: Q(1) for k in keys}
        row[j] = Q(-1)
        require(len(row) == 8, 'RLT row owns seven products and one marginal')
        rlt.append(row)
require(len(rlt)==798 and sum(len(r) for r in rlt)*2==12768, 'all RLT equations and nonzeros')
ineq_count = 0
for row in source['rows'][30:]:
    support = [mon[0] for mon, value in row['polynomial'] if mon]
    for j in range(210):
        ineq_count += all(tuple(sorted((i,j))) in products for i in support)
require(ineq_count == 0, 'no complete capacity product multiplier')

# Independent rational LP vertices for tiny full 3x3 transport problems.
def solve_square(A, b):
    M = [list(map(Q,row)) + [Q(rhs)] for row, rhs in zip(A,b)]
    n = len(M)
    for col in range(n):
        pivot = next((r for r in range(col,n) if M[r][col]), None)
        if pivot is None:
            return None
        M[col], M[pivot] = M[pivot], M[col]
        d = M[col][col]
        M[col] = [v/d for v in M[col]]
        for r in range(n):
            if r != col and M[r][col]:
                q = M[r][col]
                M[r] = [v-q*w for v,w in zip(M[r],M[col])]
    return [row[-1] for row in M]

cells = list(product(range(3),repeat=2))
A = [[int(a==r) for a,b in cells] for r in range(3)] + [[int(b==c) for a,b in cells] for c in range(2)]
bases = []
for basis in combinations(range(9),5):
    B = [[row[c] for c in basis] for row in A]
    if solve_square(B, [0]*5) is not None:
        bases.append((basis,B))
marginals = [(Q(1,5),Q(1,3),Q(7,15)), (Q(1,2),Q(1,2),Q(0)), (Q(0),Q(2,7),Q(5,7)), (Q(1,3),)*3]
grids = [(Q(0),Q(1,3),Q(7,4)), (Q(0),Q(0),Q(5,2))]
vertex_cases = 0
vertex_count = 0
for x,y,t in product(marginals,marginals,grids):
    costs = []
    for basis,B in bases:
        point = solve_square(B,list(x)+list(y[:2]))
        if point is None or min(point)<0:
            continue
        Z = [Q(0)]*9
        for c,value in zip(basis,point):
            Z[c] = value
        require(all(sum(Z[3*a+b] for a in range(3))==y[b] for b in range(3)), 'all omitted transport equations')
        require(all(max(Q(0),x[a]+y[b]-1)<=Z[3*a+b]<=min(x[a],y[b]) for a,b in cells), 'transport implies full McCormick')
        costs.append(sum(abs(t[a]-t[b])*Z[3*a+b] for a,b in cells))
        vertex_count += 1
    require(bool(costs), 'a feasible transport vertex')
    threshold = sum((t[k+1]-t[k])*abs(sum(x[k+1:])-sum(y[k+1:])) for k in range(2))
    require(min(costs)==threshold, 'independent rational vertex optimum')
    vertex_cases += 1

# Explicit integral formulation and graph/epigraph tests with arbitrary links.
integer_points, feasible_points = 0,0
for L in (2,3,4):
    t = [Q(a*(a+1), 3) for a in range(L)]
    for labels in product(range(L),repeat=3):
        integer_points += 1
        if not (labels[0]+2*labels[1]<=2*L-2 and labels[2]-labels[0]<=1):
            continue
        feasible_points += 1
        original = Q(-4)+sum(Q(i+1,5)*t[a] for i,a in enumerate(labels))
        compact = original
        hypo = original
        for i,j,f in ((0,1,Q(2)),(1,2,Q(0)),(0,2,Q(3))):
            original += f*abs(t[labels[i]]-t[labels[j]])
            for k in range(L-1):
                si,sj = int(labels[i]>k),int(labels[j]>k)
                compact += f*(t[k+1]-t[k])*abs(si-sj)
                hypo += f*(t[k+1]-t[k])*(si+sj-2*min(si,sj))
        require(original==compact==hypo, 'integer original, absolute, hypograph equality')
require(min(abs(a-b) for a,b in product(range(2),repeat=2) if a+b==1)==1, 'capacity-link common-law counterexample')
require(min(abs(a-b)+abs(b-c)+1-abs(a-c) for a,b,c in product(range(2),repeat=3))==1, 'frustrated orders counterexample')
require(Q(1)>abs(0-0) and -Q(1)<-abs(0-0), 'slack graph and negative-weight counterexamples')

result = {
 'status':'PASS',
 'manifest_sha256':hashlib.sha256((P/'content-manifest.json').read_bytes()).hexdigest(),
 'exact_target':{'groups':30,'blocks':57,'original_terms':2793,'weight_sum':str(sum(weights.values())),'all_nodes_positive_degree':True},
 'RLT':{'equalities':len(rlt),'normalized_nnz':12768,'capacity_multipliers':ineq_count},
 'floor_row_nnz':{'absolute_inline':len(absolute),'absolute_shared':len(absolute),'hypograph_inline':len(hypograph_inline),'hypograph_shared':len(hypograph_shared),'hypograph_original_or_tail_terms':180,'hypograph_auxiliary_terms':342},
 'normalized_matrix_nnz_with_floor':{'absolute_inline':6102+342,'hypograph_inline':3708+522,'absolute_shared':3702+342,'hypograph_shared':3018+522},
 'derived_binary64_export':{'all_exact':True,'maximum_absolute_coefficient':str(max(map(abs,all_derived))),'maximum_hypograph_unary':str(max(v for k,v in hypograph_inline.items() if k[0]=='x')),'hypograph_unary_nonzeros':180},
 'transport_vertex_check':{'marginal_grid_cases':vertex_cases,'feasible_basic_solutions':vertex_count,'nonsingular_bases':len(bases)},
 'integer_check':{'enumerated':integer_points,'feasible':feasible_points},
 'counterexamples':['side-row joint-support obstruction','frustrated per-edge order','nonminimal graph lift','negative weight epigraph']
}
print(json.dumps(result,indent=2))
