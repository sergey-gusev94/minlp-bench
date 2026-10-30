"""Independent exact mathematical fixtures; no source imports or solver use."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def det(a):
    a = [list(map(F, row)) for row in a]
    value = F(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            value = -value
        q = a[j][j]
        value *= q
        for i in range(j + 1, len(a)):
            r = a[i][j] / q
            for k in range(j + 1, len(a)):
                a[i][k] -= r * a[j][k]
    return value


def solve(a, b):
    a = [list(map(F, row)) + [F(rhs)] for row, rhs in zip(a, b)]
    n = len(a)
    for j in range(n):
        p = next((i for i in range(j, n) if a[i][j]), None)
        if p is None:
            return None
        a[j], a[p] = a[p], a[j]
        q = a[j][j]
        a[j] = [v / q for v in a[j]]
        for i in range(n):
            if i != j:
                q = a[i][j]
                a[i] = [v - q * w for v, w in zip(a[i], a[j])]
    return [row[-1] for row in a]


def oracle(B):
    n = len(B)
    candidates, singular = [], 0
    for size in range(1, n + 1):
        for S in combinations(range(n), size):
            a = [[B[i][j] for j in S] + [-1] for i in S]
            a.append([1] * size + [0])
            z = solve(a, [0] * size + [1])
            if z is None:
                singular += 1
            elif min(z[:-1]) >= 0:
                s = [F(0)] * n
                for i, v in zip(S, z):
                    s[i] = v
                assert sum(s) == 1
                objective = sum(s[i] * B[i][j] * s[j] for i in range(n) for j in range(n))
                assert objective == z[-1]
                candidates.append((objective, s))
    return min(candidates), singular


def h(z):
    a, b, c, d, e = z
    return sum(t*t for t in z)-2*(a*b+b*c+c*d+d*e)+2*(a*c+b*d+c*e)


def q(m, Q, U=F(3)):
    return 1+U*U*(sum(Q[i][i] for i in range(4))+2*(-Q[0][1]+Q[1][2]-Q[2][3]))+2*U*(m[0]-m[1]-m[2]+m[3])


def lawcheck(law, order, m, Q):
    assert sum(w for w, atom in law) == 1
    assert all(w >= 0 and all(0 <= t <= 1 for t in atom) for w, atom in law)
    for i, oi in enumerate(order):
        assert sum(w*atom[i] for w, atom in law) == m[oi]
        for j, oj in enumerate(order):
            assert sum(w*atom[i]*atom[j] for w, atom in law) == Q[oi][oj]


def main():
    # A quadratic identity is determined by values on 0,e_i,2e_i,e_i+e_j.
    tests = [[F(0)]*5]
    for i in range(5):
        for v in (1, 2):
            z = [F(0)]*5
            z[i] = F(v)
            tests.append(z)
    for i, j in combinations(range(5), 2):
        z = [F(0)]*5
        z[i] = z[j] = F(1)
        tests.append(z)
    for a, b, c, d, e in tests:
        assert h((a,b,c,d,e)) == (b-c+d-e)**2+a*a+2*a*c+2*(e-a)*b
        assert h((a,b,c,d,e)) == (a-b+c-d)**2+e*e+2*e*c+2*(a-e)*d
    # Independent literal laws from the certificate, not code-derived weights.
    A = [(F(147,800), [F(4,7), F(19,21), F(0)]),
         (F(578163,1468000), [F(0), F(367,1317), F(0)]),
         (F(9522,22625), [F(0), F(0), F(181,276)]),
         (F(102571,66427000), [F(0)]*3)]
    B = [(F(361,2275), [F(91,152), F(1), F(0)]),
         (F(4,125), [F(5,16), F(0), F(1)]),
         (F(14247122,23102625), [F(0), F(2031,10676), F(0)]),
         (F(5329,28000), [F(0), F(0), F(28,73)]),
         (F(131297,56868000), [F(0)]*3)]
    m = [F(21,200), F(69,250), F(69,250), F(21,200)]
    Q = [[F(3,50),F(19,200),F(0),F(1,100)],
         [F(19,200),F(181,1000),F(0),F(0)],
         [F(0),F(0),F(181,1000),F(19,200)],
         [F(1,100),F(0),F(19,200),F(3,50)]]
    orders = [(A,(0,1,2)),(A,(3,2,1)),(B,(0,1,3)),(B,(3,2,0))]
    for law, order in orders:
        lawcheck(law, order, m, Q)
    M = [[F(1)]+m]+[[m[i]]+Q[i] for i in range(4)]
    minors = [det([row[:k] for row in M[:k]]) for k in range(1,6)]
    assert all(t>0 for t in minors)
    assert q(m,Q) == -F(67,500)
    mm = [F(999,1000)*v+F(1,2000) for v in m]
    QQ = [[F(999,1000)*v+F(1,4000) for v in row] for row in Q]
    for law, order in orders:
        mixed = [(F(999,1000)*w,z) for w,z in law]+[(F(1,1000),[F(1,2)]*3)]
        lawcheck(mixed,order,mm,QQ)
    slacks = []
    for i,j in product(range(4),repeat=2):
        slacks.extend((QQ[i][j],mm[i]-QQ[i][j],mm[j]-QQ[i][j],1-mm[i]-mm[j]+QQ[i][j]))
    assert min(slacks) == F(1,4000)
    assert q(mm,QQ) == -F(64183,500000)
    valueA = sum(QQ[i][i] for i in range(4))+2*(-QQ[0][1]+QQ[1][2]-QQ[2][3])
    valueD = mm[0]-mm[1]-mm[2]+mm[3]
    ustar = -valueD/valueA
    assert valueA > 0 and ustar > 0 and q(mm,QQ,ustar) <= q(mm,QQ)
    # All 16 reflection formulas checked on a nontrivial true law.
    atomlaw = [(F(2,5),[F(1,7),F(2,9),F(4,5),F(1,3)]),
               (F(3,5),[F(3,4),F(5,6),F(1,11),F(4,7)])]
    am = [sum(w*z[i] for w,z in atomlaw) for i in range(4)]
    aQ = [[sum(w*z[i]*z[j] for w,z in atomlaw) for j in range(4)] for i in range(4)]
    for r in product((0,1),repeat=4):
        sigma = [1-2*v for v in r]
        rm = [r[i]+sigma[i]*am[i] for i in range(4)]
        rQ = [[r[i]*r[j]+r[i]*sigma[j]*am[j]+r[j]*sigma[i]*am[i]+sigma[i]*sigma[j]*aQ[i][j] for j in range(4)] for i in range(4)]
        for i,j in product(range(4),repeat=2):
            assert rQ[i][j] == sum(w*(r[i]+sigma[i]*z[i])*(r[j]+sigma[j]*z[j]) for w,z in atomlaw)
        assert all(rQ[i][i] == aQ[i][i]+2*r[i]*sigma[i]*am[i]+r[i] for i in range(4))
        assert q(rm,rQ) >= 0
    # Degenerate fixtures: flat simplex, strictly convex interior, boundary.
    degenerate = []
    for matrix, expected in (([[0]*5 for _ in range(5)],F(0)),
                             ([[-1]*5 for _ in range(5)],F(-1)),
                             ([[int(i==j) for j in range(5)] for i in range(5)],F(1,5)),
                             ([[F(-1) if i==j==0 else F(1) for j in range(5)] for i in range(5)],F(-1))):
        (v,s), singular = oracle(matrix)
        assert v == expected
        degenerate.append({'minimum':v,'singular_supports':singular})
    # Full fan oracle must recover a rational row on the strong-baseline point.
    fanB = [[QQ[0][0],-QQ[0][1],mm[0],0,0],
            [-QQ[0][1],QQ[1][1],-mm[1],QQ[1][2],0],
            [mm[0],-mm[1],1,-mm[2],mm[3]],
            [0,QQ[1][2],-mm[2],QQ[2][2],-QQ[2][3]],
            [0,0,mm[3],-QQ[2][3],QQ[3][3]]]
    (minimum,scale), singular = oracle(fanB)
    assert minimum < 0
    print(json.dumps({'status':'PASS','quadratic_identity_basis_points':len(tests),
                      'four_triple_laws':'exact base and mixed moments pass',
                      'base_leading_minors':minors,'mixed_min_RLT':min(slacks),
                      'mixed_U3_value':q(mm,QQ),'uniform_optimal_U':ustar,
                      'uniform_optimal_value':q(mm,QQ,ustar),
                      'reflections_checked':16,'degenerate_oracles':degenerate,
                      'fan_oracle_minimum':minimum,'fan_oracle_scale':scale},default=str,indent=2))


if __name__ == '__main__':
    main()
