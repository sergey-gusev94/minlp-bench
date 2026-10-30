"""Finite exact diagnostics for the resource-rank candidate.

Uses the standard library and writes only beside this file. These checks
do not prove the generic theorems or the imported nonrepresentability.
"""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import random


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows = [list(map(F,row)) for row in matrix]
    pivot_row = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row,len(rows)) if rows[i][col]),None)
        if pivot is None:
            continue
        rows[pivot_row],rows[pivot] = rows[pivot],rows[pivot_row]
        divisor = rows[pivot_row][col]
        rows[pivot_row] = [x/divisor for x in rows[pivot_row]]
        for i in range(pivot_row+1,len(rows)):
            factor = rows[i][col]
            rows[i] = [a-factor*b for a,b in zip(rows[i],rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def solve(matrix,rhs):
    n = len(matrix)
    rows = [list(map(F,row))+[F(value)] for row,value in zip(matrix,rhs)]
    for col in range(n):
        pivot = next((i for i in range(col,n) if rows[i][col]),None)
        if pivot is None:
            return None
        rows[col],rows[pivot] = rows[pivot],rows[col]
        divisor = rows[col][col]
        rows[col] = [x/divisor for x in rows[col]]
        for i in range(n):
            if i != col:
                factor = rows[i][col]
                rows[i] = [a-factor*b for a,b in zip(rows[i],rows[col])]
    return [row[-1] for row in rows]


def independent(mask,edges):
    return not any(mask>>i&1 and mask>>j&1 for i,j in edges)


def column_rank(a,mask):
    columns = [i for i in range(len(a[0])) if mask>>i&1]
    return rank([[row[i] for i in columns] for row in a])


def cover_checks():
    possible = [(i,j) for i in range(3) for j in range(3,6)]
    total_supports = 0
    max_objects = 0
    selected = []
    for edge_mask in range(1<<len(possible)):
        edges = [edge for k,edge in enumerate(possible) if edge_mask>>k&1]
        objects = [1<<i for i in range(6)]+[(1<<i)|(1<<j) for i,j in edges]
        canonical = {}
        for k in range(1,4):
            for collection in combinations(range(len(objects)),k):
                support = 0
                for index in collection:
                    support |= objects[index]
                canonical.setdefault(support,collection)
        independents = [mask for mask in range(64) if independent(mask,edges)]
        for support in range(1,64):
            alpha = max(mask.bit_count() for mask in independents
                        if mask & support == mask)
            assert (support in canonical) == (alpha<=3)
            if support in canonical:
                assert len(canonical[support]) == alpha
                assert support.bit_count()<=2*alpha
                total_supports += 1
                max_objects = max(max_objects,len(canonical[support]))
        if edge_mask in [0,1,7,73,255,511]:
            selected.append(edges)
    selected += [[(0,i) for i in range(1,6)],
                 [(0,1),(2,3),(4,5),(0,2),(2,4)]]
    matrices = [
        [[1]*6,list(range(6)),[i*i for i in range(6)]],
        [[1]*6,[i//2 for i in range(6)],[(i//2)**2 for i in range(6)]],
        [[1]*6,list(range(6)),[2*i for i in range(6)]],
        [[1]*6,[0]*6,[0]*6],
    ]
    admissible_tests = 0
    for edges in selected:
        independents = [mask for mask in range(1,64) if independent(mask,edges)]
        for a in matrices:
            bad = [mask for mask in independents
                   if column_rank(a,mask)<mask.bit_count()]
            for support in range(1,64):
                if not any(mask & support == mask for mask in bad):
                    local_rank = column_rank(a,support)
                    assert support.bit_count()<=2*local_rank
                    assert support.bit_count()-local_rank<=local_rank
                    admissible_tests += 1
    return dict(bipartite_graphs=512,covered_supports=total_supports,
                largest_cover=max_objects,admissible_rank_tests=admissible_tests)


def quadratic_value(u,q,c):
    return sum(ci*x for ci,x in zip(c,u))+sum(u[i]*q[i][j]*u[j]
          for i in range(len(u)) for j in range(len(u)))


def slice_maximum(a,b,q,c):
    n = len(c)
    best = None
    for mask in range(1,1<<n):
        columns = [i for i in range(n) if mask>>i&1]
        chosen = []
        basis = []
        for index,row in enumerate(a):
            restricted = [row[i] for i in columns]
            if rank(basis+[restricted])>len(basis):
                basis.append(restricted)
                chosen.append(index)
        k,s = len(columns),len(basis)
        matrix = [[2*q[i][j] for j in columns]+[-basis[h][v] for h in range(s)]
                  for v,i in enumerate(columns)]
        matrix += [list(row)+[F(0)]*s for row in basis]
        answer = solve(matrix,[-c[i] for i in columns]+[b[i] for i in chosen])
        if answer is None or min(answer[:k])<0:
            continue
        u = [F(0)]*n
        for i,x in zip(columns,answer[:k]):
            u[i] = x
        if any(sum(F(ai)*x for ai,x in zip(row,u))!=bi for row,bi in zip(a,b)):
            continue
        value = quadratic_value(u,q,c)
        if best is None or value>best[0]:
            best = (value,u)
    return best


def box_maximum(q,c,constant):
    best = None
    for state in product([-1,0,1],repeat=3):
        free = [i for i,x in enumerate(state) if x==-1]
        fixed = [i for i,x in enumerate(state) if x!=-1]
        point = [F(max(x,0)) for x in state]
        answer = solve([[2*q[i][j] for j in free] for i in free],
                       [-c[i]-2*sum(q[i][j]*point[j] for j in fixed) for i in free])
        if answer is None or any(x<0 or x>1 for x in answer):
            continue
        for i,x in zip(free,answer):
            point[i] = x
        value = constant+quadratic_value(point,q,c)
        if best is None or value>best[0]:
            best = (value,point)
    return best


def cube_checks():
    a = [[1]*6,[1,1,0,0,0,0],[0,0,1,1,0,0]]
    b = [F(1),F(1,3),F(1,3)]
    edges = [(0,1),(2,3),(4,5),(0,2),(2,4)]
    assert rank(a)==3
    assert all(column_rank(a,mask)==mask.bit_count()
               for mask in range(1,64) if independent(mask,edges))
    def allocation(point):
        return [x for t in point for x in [t/3,(1-t)/3]]
    simplex_vertices = {}
    for order in permutations(range(3)):
        points = [[F(0)]*3]
        for i in order:
            point = list(points[-1]);point[i]=F(1);points.append(point)
        simplex_vertices[order] = [allocation(point) for point in points]
    checked = 0
    for point in product([F(0),F(1,3),F(2,3),F(1)],repeat=3):
        u = allocation(point)
        order = tuple(sorted(range(3),key=lambda i:(-point[i],i)))
        x,y,z = [point[i] for i in order]
        weights = [1-x,x-y,y-z,z]
        assert min(weights)>=0 and sum(weights)==1
        vertices = simplex_vertices[order]
        assert all(sum(row[i]*u[i] for i in range(6))==bi for row,bi in zip(a,b))
        assert all(sum(w*v[i] for w,v in zip(weights,vertices))==u[i] for i in range(6))
        # One rank-one CP4 block reproduces every second moment, not just edges.
        block = [[wi*wj for wj in weights] for wi in weights]
        assert all(sum(vertices[h][i]*block[h][k]*vertices[k][j]
                       for h in range(4) for k in range(4))==u[i]*u[j]
                   for i in range(6) for j in range(6))
        checked += 1
    rng = random.Random(26026)
    records = []
    u0 = allocation([F(0)]*3)
    transform = [[F(1,3) if i==2*j else -F(1,3) if i==2*j+1 else F(0)
                  for j in range(3)] for i in range(6)]
    for trial in range(14):
        c = [F(rng.randint(-3,3)) for _ in range(6)] if trial else [F(0)]*6
        q = [[F(0)]*6 for _ in range(6)]
        for i,j in edges:
            value = F(rng.randint(-4,4),2) if trial else F(0)
            q[i][j]=q[j][i]=value
        if trial % 3 == 0:
            for i in range(6):
                q[i][i]=F(trial%4)
        qt = [[sum(transform[i][k]*q[i][j]*transform[j][h]
                   for i in range(6) for j in range(6)) for h in range(3)] for k in range(3)]
        ct = [sum(transform[i][k]*(c[i]+2*sum(q[i][j]*u0[j] for j in range(6)))
                  for i in range(6)) for k in range(3)]
        constant = quadratic_value(u0,q,c)
        original = slice_maximum(a,b,q,c)
        reference = box_maximum(qt,ct,constant)
        assert original is not None and reference is not None
        assert original[0]==reference[0]
        assert quadratic_value(original[1],q,c)==original[0]
        records.append(str(original[0]))
    return dict(simplex_blocks=6,exact_point_reconstructions=checked,
                independent_support_comparisons=len(records),support_values=records)


def obstruction_checks():
    edges = [(2*i,2*i+1) for i in range(4)]+[(1,2),(3,4),(5,6)]
    a = [[1]*8]+[[int(i in [2*j,2*j+1]) for i in range(8)] for j in range(3)]
    b = [F(1)]+[F(1,4)]*3
    assert rank(a)==4 and len(edges)==7
    assert max(sum(i in edge for edge in edges) for i in range(8))==2
    reached={0}
    while True:
        enlarged=reached|{j for i,j in edges if i in reached}|{i for i,j in edges if j in reached}
        if enlarged==reached:
            break
        reached=enlarged
    assert len(reached)==8
    assert all(column_rank(a,mask)==mask.bit_count()
               for mask in range(1,256) if independent(mask,edges))
    checked=0
    for point in product([F(0),F(1,2),F(1)],repeat=4):
        u=[x for t in point for x in [t/4,(1-t)/4]]
        assert all(sum(F(ai)*x for ai,x in zip(row,u))==bi for row,bi in zip(a,b))
        assert all(4*u[2*i]-16*u[2*i]*u[2*i+1]==point[i]**2 for i in range(4))
        assert all(4*u[2*i+2]-16*u[2*i+1]*u[2*i+2]==point[i]*point[i+1]
                   for i in range(3))
        checked+=1
    source=ROOT/'research-20261026-joint-convexification/directions/positive-tree-lifts/note.md'
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest=='b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db'
    return dict(resource_rank=4,path_vertices=8,path_edges=7,maximum_degree=2,
                projection_grid_points=checked,imported_P4_note_sha256=digest)


def main():
    result=dict(status='finite exact diagnostics passed; two full independent reviews required',
                covers=cover_checks(),cube=cube_checks(),obstruction=obstruction_checks())
    (HERE/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
