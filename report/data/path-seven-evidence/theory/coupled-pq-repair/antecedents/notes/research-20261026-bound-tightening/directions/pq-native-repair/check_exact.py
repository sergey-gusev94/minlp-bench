"""Finite exact diagnostics for the PR candidate; standard library only.

Prints JSON to stdout and writes no files. The expected feasibility test
rebuilds every selected complete point and directly replays raw rows and
McCormick planes; it does not use the cached row deltas.
"""
from fractions import Fraction as F
from itertools import combinations
import json
import random


def dot(entries, point):
    return sum((a * point[v] for v, a in entries), F(0))


def in_range(value, lo, hi):
    return (lo is None or lo <= value) and (hi is None or value <= hi)


def mc(q, y, w, qb, yb):
    a, b = qb
    c, d = yb
    return (a*y + c*q - a*c <= w and b*y + d*q - b*d <= w
            and w <= b*y + c*q - b*c and w <= a*y + d*q - a*d)


def propose(pools, base):
    patches = []
    for pool in pools:
        qs, ys, ws = pool
        total = sum((base[y] for y in ys), F(0))
        masses = [sum((base[w] for w in row), F(0)) for row in ws]
        ratios = [m / total for m in masses] if total else [base[q] for q in qs]
        patch = {q: r - base[q] for q, r in zip(qs, ratios)}
        for r, row in zip(ratios, ws):
            patch.update({w: r*base[y] - base[w] for y, w in zip(ys, row)})
        patches.append(patch)
    return patches


def cache(rows, base, patches):
    owners = {v: l for l, patch in enumerate(patches) for v in patch}
    result = []
    for entries, lo, hi in rows:
        changes = {}
        for v, a in entries:
            if v in owners:
                l = owners[v]
                changes[l] = changes.get(l, F(0)) + a*patches[l][v]
        result.append((dot(entries, base), lo, hi, changes))
    return result


def cached_pass(cached, selected):
    return all(in_range(t+sum((ds.get(l, F(0)) for l in selected), F(0)), lo, hi)
               for t, lo, hi, ds in cached)


def patched(base, patches, selected):
    z = dict(base)
    for l in selected:
        for v, delta in patches[l].items():
            z[v] += delta
    return z


def replay(z, rows, pools, bounds):
    if any(not in_range(dot(es, z), lo, hi) for es, lo, hi in rows):
        return False
    if any(not in_range(z[v], *b) for v, b in bounds.items()):
        return False
    for qs, ys, ws in pools:
        for q, row in zip(qs, ws):
            for y, w in zip(ys, row):
                if not mc(z[q], z[y], z[w], bounds[q], bounds[y]):
                    return False
    return True


def fixture(qvals, yvals, matrix, prefix="", qbounds=None, ybounds=None):
    k, n = len(qvals), len(yvals)
    qs = [prefix+f"q{i}" for i in range(k)]
    ys = [prefix+f"y{j}" for j in range(n)]
    ws = [[prefix+f"w{i},{j}" for j in range(n)] for i in range(k)]
    base = dict(zip(qs, qvals)) | dict(zip(ys, yvals))
    base.update({ws[i][j]: matrix[i][j] for i in range(k) for j in range(n)})
    bounds = {v: (F(0), F(1)) for v in base}
    if qbounds:
        bounds.update(dict(zip(qs, qbounds)))
    if ybounds:
        bounds.update(dict(zip(ys, ybounds)))
    rows = [([(q, F(1)) for q in qs], F(1), F(1))]
    rows += [([(ws[i][j], F(1)) for i in range(k)] + [(ys[j], F(-1))], F(0), F(0))
             for j in range(n)]
    rows += [([(v, F(1))], lo, hi) for v, (lo, hi) in bounds.items()]
    return (qs, ys, ws), base, bounds, rows


def boundary_checks():
    pool, base, bounds, rows = fixture([F(1,5), F(4,5)], [F(9,10), F(1,10)],
                                     [[F(1,5), F(1,10)], [F(7,10), F(0)]])
    patches = propose([pool], base)
    new = patched(base, patches, [0])
    assert replay(base, rows, [pool], bounds)
    assert replay(new, rows, [pool], bounds)
    assert new[pool[2][0][0]] == F(27,100)
    assert not mc(base[pool[0][0]], base[pool[1][0]], new[pool[2][0][0]],
                  bounds[pool[0][0]], bounds[pool[1][0]])
    source_row = ([(w,F(1)) for w in pool[2][0]], F(3,10), F(3,10))
    assert dot(source_row[0], new) == F(3,10)
    fixed_old_graph = dict(base)
    for q, wr in zip(pool[0], pool[2]):
        for y, w in zip(pool[1], wr):
            fixed_old_graph[w] = base[q]*base[y]
    assert dot(source_row[0], fixed_old_graph) == F(1,5)
    forbidden = ([(pool[2][0][0],F(1))], None, F(1,5))
    quality = ([(pool[2][0][0],F(1)), (pool[1][0],F(-2,9))], None, F(0))
    for extra in [forbidden, quality]:
        assert replay(base, rows+[extra], [pool], bounds)
        assert not replay(new, rows+[extra], [pool], bounds)
        assert not cached_pass(cache(rows+[extra],base,patches),[0])
    # Separate pools, shared terminal-quality row.
    p2,b2,bd2,r2 = fixture([F(1,5), F(4,5)], [F(9,10), F(1,10)],
                           [[F(1,5), F(1,10)], [F(7,10), F(0)]], "B")
    jointbase = base | b2
    jointrows = rows+r2+[([(pool[2][0][0],F(1)), (p2[2][0][0],F(1))],None,F(1,2))]
    pp = propose([pool,p2],jointbase)
    cc = cache(jointrows,jointbase,pp)
    assert cached_pass(cc,[0]) and cached_pass(cc,[1]) and not cached_pass(cc,[0,1])
    assert replay(patched(jointbase,pp,[0]),jointrows,[pool,p2],bounds|bd2)
    assert not replay(patched(jointbase,pp,[0,1]),jointrows,[pool,p2],bounds|bd2)
    # Nontrivial q boxes and positive lower y bound; ratio changes old q.
    p,b,bd,rr = fixture([F(1,2),F(1,2)], [F(2,5),F(3,5)],
                        [[F(4,25),F(13,50)], [F(6,25),F(17,50)]],
                        qbounds=[(F(1,5),F(4,5))]*2,
                        ybounds=[(F(1,5),F(4,5))]*2)
    assert replay(b,rr,[p],bd)
    bn=patched(b,propose([p],b),[0])
    assert bn[p[0][0]]==F(21,50) and replay(bn,rr,[p],bd)
    for yv,mat in [([F(0),F(0)],[[F(0),F(0)],[F(0),F(0)]]),([], [[],[]])]:
        p,b,bd,rr=fixture([F(1,3),F(2,3)],yv,mat)
        assert all(d==0 for d in propose([p],b)[0].values())
        assert replay(b,rr,[p],bd)
    # Small throughput tests exact arithmetic without a conditioning claim.
    eps=F(1,2**150)
    p,b,bd,rr=fixture([F(1,2),F(1,2)],[eps,eps],[[eps,F(0)],[F(0),eps]])
    assert replay(patched(b,propose([p],b),[0]),rr,[p],bd)
    return 9


def random_checks():
    rng = random.Random(20261026)
    counts = dict(fixtures=0, subset_replays=0, singletons=0, passing_subsets=0,
                  margin_identities=0, rank_minors=0, economics=0, nested_boxes=0)
    for case in range(160):
        pools,base,bounds,rows=[],{},{},[]
        for l in range(rng.randint(1,4)):
            k,n=rng.randint(2,4),rng.randint(1,4)
            ys=[F(rng.randint(0,4),4*k) for _ in range(n)]
            cols=[]
            for y in ys:
                weights=[rng.randint(1,5) for _ in range(k)]
                cols.append([y*w/sum(weights) for w in weights])
            mat=[[cols[j][i] for j in range(n)] for i in range(k)]
            p,b,bd,rr=fixture([F(1,k)]*k,ys,mat,f"{l}:")
            total=sum(ys,F(0))
            capacity=max([total]+[k*sum(wr,F(0)) for wr in mat])
            rr += [([(w,F(1)) for w in wr]+[(q,-capacity)],None,F(0))
                   for q,wr in zip(p[0],p[2])]
            pools.append(p);base.update(b);bounds.update(bd);rows+=rr
        # Raw rows deliberately include repeated, canceling and zero entries.
        names=list(base)
        for _ in range(rng.randint(2,8)):
            es=[(rng.choice(names),F(rng.randint(-3,3),rng.randint(1,4)))
                for _ in range(rng.randint(1,16))]
            v=rng.choice(names)
            es += [(v,F(5,7)),(v,F(-5,7)),(v,F(0))]
            t=dot(es,base)
            slack=F(rng.randint(0,4),8)
            rows.append((es,t-slack,t+slack))
        patches=propose(pools,base)
        cc=cache(rows,base,patches)
        assert replay(base,rows,pools,bounds)
        for l,(qs,ys,ws) in enumerate(pools):
            z=patched(base,patches,[l])
            for wr in ws:
                assert sum(z[w] for w in wr)==sum(base[w] for w in wr)
                counts['margin_identities']+=1
            for j,y in enumerate(ys):
                assert sum(z[wr[j]] for wr in ws)==base[y]
                counts['margin_identities']+=1
            for i,h in combinations(range(len(qs)),2):
                for j,t in combinations(range(len(ys)),2):
                    assert z[ws[i][j]]*z[ws[h][t]]==z[ws[i][t]]*z[ws[h][j]]
                    counts['rank_minors']+=1
            alpha=[F(rng.randint(-9,9),3) for _ in qs]
            beta=[F(rng.randint(-9,9),4) for _ in ys]
            costs=[(ws[i][j],alpha[i]+beta[j]) for i in range(len(qs)) for j in range(len(ys))]
            assert dot(costs,z)==dot(costs,base)
            counts['economics']+=1
            counts['singletons']+=1
        for mask in range(1<<len(pools)):
            chosen=[l for l in range(len(pools)) if mask>>l&1]
            z=patched(base,patches,chosen)
            expected=replay(z,rows,pools,bounds)
            assert cached_pass(cc,chosen)==expected
            counts['subset_replays']+=1
            if expected:
                counts['passing_subsets']+=1
                narrow=dict(bounds)
                for l in chosen:
                    for q in pools[l][0]:
                        lo,hi=bounds[q]
                        narrow[q]=(z[q]+(lo-z[q])/3,z[q]+(hi-z[q])/5)
                assert replay(z,rows,pools,narrow)
                counts['nested_boxes']+=1
        counts['fixtures']+=1
    return counts


if __name__ == '__main__':
    print(json.dumps({'boundary_groups':boundary_checks(), **random_checks()},indent=2,sort_keys=True))
