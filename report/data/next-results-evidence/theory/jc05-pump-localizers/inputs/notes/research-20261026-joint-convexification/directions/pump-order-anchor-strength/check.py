"""Exact, targeted checks for the ordered-pump author note; no optimization."""
from hashlib import sha256
from pathlib import Path
import json
import re
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
R = s.Rational
l = R(3, 5)
w = s.Symbol('w')
INPUTS = {
    'research-20261026-joint-convexification/audits/cardinality-native-applications/report.md':
        '8b6e1fef46586525ff3c410c4cf6e3eb81e265b490efaff9247e4a67a5f06abc',
    'research-20261026-joint-convexification/directions/pump-cardinality-transfer/note.md':
        'b9def7c816121a0cf7fe6c1293afbf1cbacb1d976e0ac43e0d18f7113a041c83',
    'results/shared-variable-term-links.md':
        'b770bfef036c564972592ad102cba0aae8bf7bc52c2617d365979a72f0a697c5',
    'research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms':
        '114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a',
}
for path, digest in INPUTS.items():
    assert sha256((ROOT/path).read_bytes()).hexdigest() == digest, path
source = (ROOT/next(p for p in INPUTS if p.endswith('.gms'))).read_text()
expected_rows = {
    'e450': '-0.4*b2+x524=L=0.6',
    'e474': 'b2-b8=G=0',
    'e480': 'b8-b14=G=0',
    'e954': 'sqr(x524)-x950=E=0',
    'e959': 'POWER(x524,3)-x951=E=0',
    'e960': 'b2*x951-x555=E=0',
    'e961': 'b8*x951-x585=E=0',
    'e962': 'b14*x951-x615=E=0',
}
for name, expected in expected_rows.items():
    found = re.search(rf'(?m)^{name}\.\.(.*?);', source, flags=re.S)
    assert found and re.sub(r'\s+', '', found.group(1)) == expected, name
binary = re.search(r'Binary Variables\s+(.*?);', source, flags=re.S).group(1)
positive = re.search(r'Positive Variables\s+(.*?);', source, flags=re.S).group(1)
for gate in ('b2', 'b8', 'b14'):
    assert re.search(rf'\b{gate}\b', binary), gate
for name, lower, upper in (('x524', l, 1), ('x950', l*l, 1), ('x951', l**3, 1)):
    for suffix, expected in (('lo', lower), ('up', upper)):
        value = re.search(rf'\b{name}\.{suffix}\s*=\s*([0-9.]+)\s*;', source)
        assert value and R(value.group(1)) == expected
for name in ('x555', 'x585', 'x615'):
    assert not re.search(rf'\b{name}\.(?:lo|up|fx)\s*=', source)
    assert not re.search(rf'\b{name}\b', positive)


def moment(law):
    assert all(l <= atom <= 1 and mass >= 0 for atom, mass in law)
    return s.Matrix([sum((mass*atom**k for atom, mass in law), s.Integer(0))
                     for k in range(4)])


def L(y):
    return s.Matrix([[y[1]-l*y[0], y[2]-l*y[1]],
                     [y[2]-l*y[1], y[3]-l*y[2]]])


def U(y):
    return s.Matrix([[y[0]-y[1], y[1]-y[2]],
                     [y[1]-y[2], y[2]-y[3]]])


def Q(y):
    return s.Matrix([[y[0], y[1]], [y[1], y[2]]])


def psd2(mat):
    assert mat == mat.T
    return mat[0, 0] >= 0 and mat[1, 1] >= 0 and mat.det() >= 0


def in_K(y):
    return y[0] >= 0 and psd2(L(y)) and psd2(U(y))


def pair(y, poly):
    p = s.Poly(s.expand(poly), w)
    assert p.degree() <= 3
    return sum((p.nth(k)*y[k] for k in range(4)), s.Integer(0))


def F(r, y):
    return r*r*y[0]/3+2*y[3]/(3*r)-y[2]


def tangent_row(r0, r1, r2, M, Y):
    a, b = Y[:2]
    return (r0*r0/3*(1-a[0])+2/(3*r0)*(M[3]-a[3])
            +r1*r1/3*(a[0]-b[0])+2/(3*r1)*(a[3]-b[3])
            +r2*r2/3*b[0]+2/(3*r2)*b[3])


def baseline(off1, on1, on2, off2):
    M = moment(off1+on1)
    assert M == moment(on2+off2)
    assert M[0] == 1
    Y = [moment(on1), moment(on2), s.zeros(4, 1)]
    for law, y in ((off1, M-Y[0]), (on1, Y[0]),
                   (off2, M-Y[1]), (on2, Y[1])):
        assert moment(law) == y and in_K(y)
    assert in_K(M)
    for y in Y:
        assert in_K(y) and in_K(M-y)
    assert M-Y[0] == (1-Y[0][0])*s.Matrix([l**k for k in range(4)])
    q = [y[0] for y in Y]
    assert 1 >= q[0] >= q[1] >= q[2] >= 0
    assert M[1] <= l+(1-l)*q[0]
    assert M[3]-Y[0][3] == l**3*(1-q[0])
    for k in range(1, 4):
        assert l**k <= M[k] <= 1
        for qi, y in zip(q, Y):
            # All four source-range McCormick inequalities.
            assert l**k*qi <= y[k] <= qi
            assert M[k]-(1-qi) <= y[k] <= M[k]-l**k*(1-qi)
    D = [M-Y[0], Y[0]-Y[1], Y[1]-Y[2], Y[2]]
    bernstein = []
    for d in D:
        assert d[0] >= 0
        beta = [pair(d, (w-l)**k*(1-w)**(3-k)) for k in range(4)]
        assert all(z >= 0 for z in beta)
        bernstein.append(beta)
        for k in range(1, 4):
            assert l**k*d[0] <= d[k] <= d[0]
        for k in range(3):
            assert l*d[k] <= d[k+1] <= d[k]
    # Exact ordered-gate pair equations, their Boolean McCormick rows,
    # and a common gate-only Gram decomposition (no nonlinear-carrier Shor).
    G = s.Matrix(4, 4, lambda i, j: 1 if i == j == 0
                 else q[max(i, j)-1])
    states = [s.Matrix(z) for z in ((1, 0, 0, 0), (1, 1, 0, 0),
                                   (1, 1, 1, 0), (1, 1, 1, 1))]
    assert G == sum((d[0]*z*z.T for d, z in zip(D, states)), s.zeros(4))
    for i in range(3):
        for j in range(3):
            gij = q[max(i, j)]
            assert 0 <= gij <= q[i] and gij <= q[j]
            assert gij >= q[i]+q[j]-1
    assert L(D[1]) == L(M-Y[1]) and psd2(L(D[1]))
    return M, Y, D, bernstein


r = s.Symbol('r', positive=True)
assert s.expand(r*r/3+2*w**3/(3*r)-w*w
                -(w-r)**2*(2*w+r)/(3*r)) == 0
d = s.Matrix(s.symbols('d0:4'))
a = s.Matrix([-r, 1])
assert s.expand(3*r*F(r, d)-(a.T*(2*L(d)+(2*l+r)*Q(d))*a)[0]) == 0
assert s.expand(F(1, d)-R(11, 6)*pair(d, (1-w)**3)
                -R(5, 2)*pair(d, (w-l)*(1-w)**2)) == 0
# The whole contact-family residual identity, in common symbolic carriers.
M = s.Matrix([1, *s.symbols('m1:4')])
Y1 = s.Matrix(s.symbols('y10:14'))
Y2 = s.Matrix(s.symbols('y20:24'))
r0, r1, r2 = s.symbols('r0 r1 r2', positive=True)
assert s.expand(tangent_row(r0, r1, r2, M, [Y1, Y2])-M[2]
                -F(r0, M-Y1)-F(r1, Y1-Y2)-F(r2, Y2)) == 0
original_rhs = (R(3, 25)+R(10, 9)*M[3]+R(16, 75)*Y1[0]
                -R(4, 9)*Y1[3]-R(3, 25)*Y2[0]+R(1, 6)*Y2[3])
assert s.expand(original_rhs-tangent_row(l, s.Integer(1), R(4, 5), M, [Y1, Y2])) == 0

first_laws = (
    [(l, R(7, 20))],
    [(R(3, 4), R(14, 25)), (s.Integer(1), R(9, 100))],
    [(R(9, 10), R(7, 25))],
    [(R(13, 20), R(18, 25))],
)
m1, y1, d1, beta1 = baseline(*first_laws)
assert m1 == s.Matrix([1, R(18, 25), R(531, 1000), R(8037, 20000)])
assert y1[0] == s.Matrix([R(13, 20), R(51, 100), R(81, 200), R(261, 800)])
assert y1[1] == s.Matrix([R(7, 25), R(63, 250), R(567, 2500), R(5103, 25000)])
assert beta1[1] == [R(k, 100000) for k in (847, 441, 63, 9)]
rhs13 = (R(9, 25)-R(59, 300)*y1[0][0]+R(8, 75)*y1[1][0]
         +R(20, 21)*y1[0][3]-R(40, 189)*y1[1][3])
assert rhs13 == tangent_row(l, R(7, 10), R(9, 10), m1, y1)
assert m1[2]-rhs13 == R(61, 42000)
assert Q(d1[1]).det() == -R(63, 100000)
a7 = s.Matrix([-R(7, 10), 1])
assert (a7.T*Q(d1[1])*a7)[0] == -R(17, 10000)
original_slack = tangent_row(l, s.Integer(1), R(4, 5), m1, y1)-m1[2]
assert original_slack >= 0

second_laws = (
    [(l, R(1, 50))],
    [(l, R(19, 50)), (R(4, 5), R(3, 10)), (s.Integer(1), R(3, 10))],
    [(l, R(2, 5))],
    [(R(4, 5), R(3, 10)), (s.Integer(1), R(3, 10))],
)
m2, y2, d2, beta2 = baseline(*second_laws)
assert m2 == s.Matrix([1, R(39, 50), R(159, 250), R(27, 50)])
assert d2[1] == s.Matrix([R(29, 50), R(66, 125), R(303, 625), R(1404, 3125)])
assert beta2[1] == [R(7, 6250), R(3, 1250), R(3, 1250), R(27, 1250)]
assert psd2(Q(d2[1])) and Q(d2[1]).det() == R(3, 1250)
a8 = s.Matrix([-R(4, 5), 1])
assert (a8.T*U(d2[1])*a8)[0] == -R(1, 3125)
assert y2[1][3] == l**3*y2[1][0]
contacts = [l, R(7, 10), R(4, 5), R(9, 10), s.Integer(1)]
sample_minimum = None
for a0 in contacts:
    for a1 in contacts:
        for a2 in contacts:
            slack = tangent_row(a0, a1, a2, m2, y2)-m2[2]
            assert slack >= 0
            sample_minimum = slack if sample_minimum is None else min(sample_minimum, slack)

result = {
    'status': 'passed',
    'arithmetic': 'exact rational and symbolic; no numerical optimization in this checker',
    'inputs_sha256': INPUTS,
    'source': {'equations': list(expected_rows), 'bounds_and_binary_types': 'passed',
               'P_has_no_explicit_lo_up_fx': True},
    'symbolic_identities': ['power tangent factorization', 'whole contact-family split',
                            'original cut coefficients', 'two-row endpoint RLT certificate',
                            'inherited-localizer tangent identity'],
    'branch_law_certificates': 2,
    'each_witness_checked': ['common moments through degree 3', 'all three exact single-gate hulls',
                            'first off branch fixed at source lower speed', 'all source local order',
                            'all explicit retained source bounds', 'offspeed',
                            'all four McCormick rows for each gate times w/B/C',
                            'all ordered-state interval Bernstein rows through degree 3',
                            'declared gap bounds and product order', 'ordered gate-pair equations',
                            'common gate-only Gram matrix', 'inherited lower gap localizer'],
    'first_witness': {'M': list(m1), 'Y': [list(y) for y in y1],
                      'general_row_violation': R(61, 42000),
                      'original_cut_slack': original_slack,
                      'quadratic_gap_determinant': Q(d1[1]).det(),
                      'gap_bernstein': beta1[1]},
    'second_witness': {'M': list(m2), 'Y': [list(y) for y in y2],
                       'quadratic_gap_determinant': Q(d2[1]).det(),
                       'upper_gap_negative_quadratic_form': -R(1, 3125),
                       'contact_triples_checked': len(contacts)**3,
                       'minimum_sampled_tangent_slack': sample_minimum},
    'limitations': ['not full-network witnesses', 'not all affine RLT',
                    'not full Shor on nonlinear carriers', 'no solver benefit or priority claim',
                    'two OTHER whole-claim reviews still required',
                    'no project-wide or CI checks'],
}
print(json.dumps(result, indent=2, default=str))
