#!/usr/bin/env python3
"""Independent exact JC02 examples; no solver or author-checker imports."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def det(a):
    a = [list(row) for row in a]
    out = F(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            out = -out
        d = a[k][k]
        out *= d
        for i in range(k + 1, len(a)):
            r = a[i][k] / d
            for j in range(k + 1, len(a)):
                a[i][j] -= r * a[k][j]
    return out


def leading(m, X):
    M = [[F(1)] + m] + [[m[i]] + X[i] for i in range(4)]
    return [det([row[:k] for row in M[:k]]) for k in range(1, 6)]


def slacks(m, X):
    return [v for i, j in product(range(4), repeat=2)
            for v in (X[i][j], m[i] - X[i][j], m[j] - X[i][j],
                      1 - m[i] - m[j] + X[i][j])]


def coefficients(m, X):
    A = sum(X[i][i] for i in range(4)) - 2*X[0][1] + 2*X[1][2] - 2*X[2][3]
    B = m[0] - m[1] - m[2] + m[3]
    return A, B


def q(m, X, U):
    A, B = coefficients(m, X)
    return 1 + 2*B*U + A*U*U


def check_law(m, X, indices, law):
    assert sum(w for w, _ in law) == 1
    assert all(w > 0 and all(0 <= x <= 1 for x in atom) for w, atom in law)
    for k, i in enumerate(indices):
        assert sum(w*a[k] for w, a in law) == m[i]
        for l, j in enumerate(indices):
            assert sum(w*a[k]*a[l] for w, a in law) == X[i][j]


def reflected(law):
    # The atom order stays fixed; the physical index order is reversed separately.
    return list(law)


def poly_add(*terms):
    result = {}
    for p in terms:
        for k, v in p.items():
            result[k] = result.get(k, F(0)) + v
    return {k: v for k, v in result.items() if v}


def poly_mul(a, b):
    result = {}
    for x, c in a.items():
        for y, d in b.items():
            z = tuple(i+j for i, j in zip(x, y))
            result[z] = result.get(z, F(0)) + c*d
    return {k: v for k, v in result.items() if v}


def scale(a, c):
    return {k: v*c for k, v in a.items() if v*c}


def fan_identities():
    var = [{tuple(int(k == i) for k in range(5)): F(1)} for i in range(5)]
    a,b,c,d,e = var
    sq = lambda x: poly_mul(x,x)
    fan = poly_add(*(sq(v) for v in var),
                   *(scale(poly_mul(var[i],var[i+1]),-2) for i in range(4)),
                   *(scale(poly_mul(var[i],var[i+2]),2) for i in range(3)))
    left = poly_add(sq(poly_add(b,scale(c,-1),d,scale(e,-1))),sq(a),
                    scale(poly_mul(a,c),2),scale(poly_mul(poly_add(e,scale(a,-1)),b),2))
    right = poly_add(sq(poly_add(a,scale(b,-1),c,scale(d,-1))),sq(e),
                     scale(poly_mul(e,c),2),scale(poly_mul(poly_add(a,scale(e,-1)),d),2))
    assert fan == left == right


def small_U_certificate():
    variables = [{tuple(int(k == i) for k in range(5)): F(1)} for i in range(5)]
    a,b,d,e,U = variables
    one = {(0,0,0,0,0):F(1)}
    sq = lambda x: poly_mul(x,x)
    qpoly = poly_add(one,poly_mul(sq(U),poly_add(sq(a),sq(b),sq(d),sq(e),
                     scale(poly_mul(a,b),-2),scale(poly_mul(b,d),2),scale(poly_mul(d,e),-2))),
                     scale(poly_mul(U,poly_add(a,scale(b,-1),scale(d,-1),e)),2))
    rhs = poly_add(sq(poly_add(poly_mul(U,b),scale(one,-1),poly_mul(U,d),scale(poly_mul(U,e),-1))),
                   poly_mul(sq(U),sq(a)),
                   scale(poly_mul(poly_mul(sq(U),a),poly_add(one,scale(b,-1))),2),
                   scale(poly_mul(poly_mul(U,poly_add(one,scale(U,-1))),a),2),
                   scale(poly_mul(sq(U),poly_mul(b,e)),2))
    assert qpoly == rhs


def rank(a):
    a=[list(r) for r in a]
    k=0
    for j in range(len(a[0])):
        p=next((i for i in range(k,len(a)) if a[i][j]),None)
        if p is None:
            continue
        a[k],a[p]=a[p],a[k]
        d=a[k][j]
        a[k]=[v/d for v in a[k]]
        for i in range(len(a)):
            if i!=k:
                d=a[i][j]
                a[i]=[x-d*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):
            break
    return k


def threshold_zero_constraints():
    # A generic triple quadratic must vanish on each zero segment. Its partial
    # derivative must also vanish when that physical coordinate is interior.
    # Every restriction has degree <=2; three exact t samples give its full
    # value polynomial, two give each derivative polynomial. Using t=0,1,2
    # checks polynomial identities, not feasibility of those sampled atoms.
    monomials=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(0,2,0),(0,0,2),
               (1,1,0),(1,0,1),(0,1,1)]
    segments=[(lambda t:(0,t,1-t,0),{1,2}),
              (lambda t:(0,0,1+t,t),{2,3}),
              (lambda t:(t,1+t,0,0),{0,1})]
    dims=[]
    expected_bases=[[(1,0,1)],[(1,1,0),(1,0,1)],
                    [(0,1,1),(1,0,1)],[(1,0,1)]]
    for omitted in range(4):
        indices=[i for i in range(4) if i!=omitted]
        rows=[]
        for segment, interior in segments:
            for t in (F(0),F(1),F(2)):
                x=[F(segment(t)[i]) for i in indices]
                rows.append([prod(xi**e for xi,e in zip(x,exp)) for exp in monomials])
            for physical in interior.intersection(indices):
                coord=indices.index(physical)
                for t in (F(0),F(1)):
                    x=[F(segment(t)[i]) for i in indices]
                    row=[]
                    for exp in monomials:
                        row.append(F(0) if exp[coord]==0 else
                                   exp[coord]*prod(xi**(e-int(j==coord))
                                                   for j,(xi,e) in enumerate(zip(x,exp))))
                    rows.append(row)
        dims.append(len(monomials)-rank(rows))
        for basis_exp in expected_bases[omitted]:
            j=monomials.index(basis_exp)
            assert all(row[j]==0 for row in rows)
    assert dims==[1,2,2,1]
    return dims


def prod(values):
    result=F(1)
    for v in values:
        result*=v
    return result


def main():
    fan_identities()
    small_U_certificate()
    m = list(map(F, ('21/200','69/250','69/250','21/200')))
    X = [[F(x) for x in row] for row in (
        ('3/50','19/200','0','1/100'),
        ('19/200','181/1000','0','0'),
        ('0','0','181/1000','19/200'),
        ('1/100','0','19/200','3/50'))]
    lawA = [(F(w),tuple(map(F,a))) for w,a in (
        ('147/800',('4/7','19/21','0')),
        ('578163/1468000',('0','367/1317','0')),
        ('9522/22625',('0','0','181/276')),
        ('102571/66427000',('0','0','0')))]
    lawB = [(F(w),tuple(map(F,a))) for w,a in (
        ('361/2275',('91/152','1','0')),
        ('4/125',('5/16','0','1')),
        ('14247122/23102625',('0','2031/10676','0')),
        ('5329/28000',('0','0','28/73')),
        ('131297/56868000',('0','0','0')))]
    triples = [((0,1,2),lawA),((3,2,1),reflected(lawA)),
               ((0,1,3),lawB),((3,2,0),reflected(lawB))]
    assert {frozenset(i) for i,_ in triples} == {frozenset(i) for i in combinations(range(4),3)}
    for i,law in triples:
        check_law(m,X,i,law)
    expected=list(map(F,('1','1959/40000','155023/200000000',
                         '102571/200000000000','171/4000000000000')))
    assert leading(m,X)==expected and all(v>0 for v in expected)
    assert min(slacks(m,X))==0
    assert q(m,X,F(3))==F(-67,500)
    eps=F(1,1000)
    mp=[(1-eps)*v+eps/2 for v in m]
    Xp=[[(1-eps)*v+eps/4 for v in row] for row in X]
    for i,law in triples:
        mixed=[((1-eps)*w,a) for w,a in law]+[(eps,(F(1,2),)*3)]
        check_law(mp,Xp,i,mixed)
    assert all(v>0 for v in leading(mp,Xp))
    assert min(slacks(mp,Xp))==F(1,4000)
    assert q(mp,Xp,F(3))==F(-64183,500000)<F(-1,8)
    A,B=coefficients(mp,Xp)
    assert (A,B)==(F(51199,500000),F(-170829,500000))
    optU=-B/A
    optval=q(mp,Xp,optU)
    assert optU==F(170829,51199) and optval<q(mp,Xp,F(3))
    # Fixed coefficient normalization includes the constant, four squares,
    # three path products, and four linear coefficients.
    norm=lambda U: 1+10*U*U+8*U
    assert norm(3)==115
    newgap=-q(mp,Xp,F(3))/norm(3)
    oldgap=F(4,17)/norm(128)
    assert F(780)<newgap/oldgap<F(785)
    R=[[F(v) for v in row] for row in ((52,55,1,1,22),(55,102,55,1,1),
          (1,55,102,55,1),(1,1,55,102,55),(22,1,1,55,52))]
    assert [det([r[:k] for r in R[:k]]) for k in range(1,6)]==[52,2279,81106,1364285,2506404]
    indices=(0,1,3,4)
    def old(U):
        mo=[R[2][i]/(102*U) for i in indices]
        xo=[[R[i][j]/(102*U*U) for j in indices] for i in indices]
        assert q(mo,xo,F(U))==F(-4,17)
        assert all(v>0 for v in leading(mo,xo))
        assert min(slacks(mo,xo))==F(1,102*U*U)
        return mo,xo
    m64,X64=old(64)
    assert m64[0]-X64[0][1]-X64[0][3]+X64[1][3]==F(-1,34816)
    m128,X128=old(128)
    oldA=[(F(w),tuple(map(F,a))) for w,a in (
        ('3025/10404',('51/3520','1/7040','1/7040')),
        ('2209/55172412',('0','5303/6016','5609/6016')),
        ('2100575919/3223439156',('0','0','8939/1409088')),
        ('104945/1823556',('0','0','0')))]
    oldB=[(F(w),tuple(map(F,a))) for w,a in (
        ('1/5304',('13/32','11/64','1/128')),
        ('5/65416',('0','37/64','473/640')),
        ('6713415/7496422',('0','0','5959/1284480')),
        ('31663/303909',('0','0','0')))]
    for i,law in [((2,0,1),oldA),((1,3,2),oldA),((3,0,1),oldB),((0,3,2),oldB)]:
        check_law(m128,X128,i,law)
    dims=threshold_zero_constraints()
    print(json.dumps({
        'status':'PASS', 'arithmetic':'Python standard-library Fraction; exact',
        'fan_polynomial_identities':2, 'small_U_SOS_RLT_identity':True,
        'U3_boundary_leading_minors':list(map(str,expected)),
        'triple_laws_checked':{'U3_boundary':4,'U3_strict_mixture':4,'U128':4},
        'U3_boundary_value':str(q(m,X,F(3))),
        'U3_strict_value':str(q(mp,Xp,F(3))), 'U3_strict_min_RLT_slack':str(min(slacks(mp,Xp))),
        'U3_normalized_gap_all_coefficient_L1':str(newgap),
        'uniform_U_optimum_for_strict_fixture':str(optU),
        'uniform_U_best_raw_value_for_strict_fixture':str(optval),
        'U64_excluded_by_triangle':True, 'U128_value':str(q(m128,X128,F(128))),
        'threshold_zero_constraint_nullities':dims,
        'limits':'Finite identities and exact examples only; no solver execution, timing, global PLQ complexity proof, or all-U quantitative gap certificate.'
    },indent=2))


if __name__=='__main__':
    main()
