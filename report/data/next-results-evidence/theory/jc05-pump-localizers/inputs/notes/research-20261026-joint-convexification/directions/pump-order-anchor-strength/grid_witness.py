"""Find and reconstruct a rational branch-law witness for the weaker baseline."""
import json
import numpy as np
import sympy as sp
from scipy.optimize import linprog

l = sp.Rational(3, 5)
t = sp.Rational(7, 10)
v = sp.Rational(9, 10)
speeds = [sp.Rational(k, 20) for k in range(12, 21)]
n = len(speeds)
size = 3*n+1
# x=(off1 mass, gate1-on atom masses, gate2-on masses, gate2-off masses).
def row():
    return sp.zeros(1, size)

eq = []
b = []
z = row()
z[0] = 1
for j in range(n):
    z[1+j] = 1
eq.append(z)
b.append(sp.Integer(1))
for k in range(4):
    z = row()
    z[0] = l**k
    for j, w in enumerate(speeds):
        z[1+j] = w**k
        z[1+n+j] = -w**k
        z[1+2*n+j] = -w**k
    eq.append(z)
    b.append(sp.Integer(0))
Aeq = sp.Matrix.vstack(*eq)
beq = sp.Matrix(b)
ineq = []
# Ordered-gap Bernstein moments; all lower-degree interval products follow.
for k in range(4):
    z = row()
    for j, w in enumerate(speeds):
        z[1+j] = (w-l)**k*(1-w)**(3-k)
        z[1+n+j] = -(w-l)**k*(1-w)**(3-k)
    ineq.append(z)
A = sp.Matrix.vstack(*ineq)
c = row()
for j, w in enumerate(speeds):
    c[1+j] = w**2-t*t/3-2*w**3/(3*t)
    c[1+n+j] = t*t/3+2*w**3/(3*t)-v*v/3-2*w**3/(3*v)
res = linprog(-np.array(c, dtype=float).ravel(),
              A_ub=-np.array(A, dtype=float), b_ub=np.zeros(A.rows),
              A_eq=np.array(Aeq, dtype=float), b_eq=np.array(beq, dtype=float).ravel(),
              bounds=(0, None), method='highs')
assert res.success, res.message
active = [Aeq.row(k) for k in range(Aeq.rows)]
rhs = list(beq)
for j in range(size):
    if abs(res.x[j]) < 1e-9:
        z = row()
        z[j] = 1
        active.append(z)
        rhs.append(sp.Integer(0))
for j in range(A.rows):
    if abs((np.array(A.row(j), dtype=float) @ res.x).item()) < 1e-9:
        active.append(A.row(j))
        rhs.append(sp.Integer(0))
aug = sp.Matrix.hstack(sp.Matrix.vstack(*active), sp.Matrix(rhs))
solution = sp.linsolve((aug[:, :-1], aug[:, -1]))
x = sp.Matrix(list(next(iter(solution))))
assert all(z.is_Rational for z in x)
assert Aeq*x == beq
assert all(z >= 0 for z in x)
assert all(z >= 0 for z in A*x)
margin = (c*x)[0]
assert margin > 0
def law(offset):
    return [[str(speeds[j]), str(x[offset+j])] for j in range(n) if x[offset+j]]
out = dict(contacts=[str(t), str(v)], off1=str(x[0]),
           on1=law(1), on2=law(1+n), off2=law(1+2*n),
           margin=str(margin), gap_bernstein=[str(z) for z in A*x])
print(json.dumps(out, indent=2))
