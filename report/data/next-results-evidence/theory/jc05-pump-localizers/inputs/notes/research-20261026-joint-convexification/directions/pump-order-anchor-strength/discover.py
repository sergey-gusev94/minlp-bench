"""Scoped numerical discovery; exact claims are checked separately."""
from fractions import Fraction
import argparse
import json
import cvxpy as cp
import numpy as np
import sympy as sp

L = Fraction(3, 5)


def psd2(a, b, c):
    return cp.SOC(a + c, cp.hstack([2 * b, a - c]))


def cubic(y):
    l = float(L)
    return [psd2(y[1]-l*y[0], y[2]-l*y[1], y[3]-l*y[2]),
            psd2(y[0]-y[1], y[1]-y[2], y[2]-y[3])]


def bernstein(y):
    x = sp.Symbol('x')
    rows = []
    for k in range(4):
        p = sp.Poly((x-sp.Rational(3, 5))**k*(1-x)**(3-k), x)
        rows.append(sum(float(p.nth(j))*y[j] for j in range(4)) >= 0)
    return rows


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--middle', type=Fraction, default=Fraction(7, 10))
    p.add_argument('--high', type=Fraction, default=Fraction(9, 10))
    p.add_argument('--gap-psd', action='store_true')
    p.add_argument('--bernstein', action='store_true')
    args = p.parse_args()
    m = cp.Variable(4)
    y1 = cp.Variable(4)
    y2 = cp.Variable(4)
    d = y1-y2
    off = m-y1
    delta = np.array([float(L**k) for k in range(4)])
    cons = [m[0] == 1, off == (1-y1[0])*delta, y2[0] >= 0,
            d[0] >= 0, y1[0] <= 1]
    for y in (m, y1, y2, m-y2):
        cons += cubic(y)
    # Every gate and ordered-gap degree <= 3 speed bound/product order row.
    for y in (off, d, y2):
        for k in range(1, 4):
            cons += [float(L**k)*y[0] <= y[k], y[k] <= y[0]]
        for k in range(3):
            cons += [float(L)*y[k] <= y[k+1], y[k+1] <= y[k]]
        if args.bernstein:
            cons += bernstein(y)
        if args.gap_psd:
            cons += [psd2(y[0], y[1], y[2])]
    t, v = float(args.middle), float(args.high)
    rhs = float(L**2)*(1-y1[0]) + t*t/3*d[0] + 2/(3*t)*d[3]
    rhs += v*v/3*y2[0] + 2/(3*v)*y2[3]
    prob = cp.Problem(cp.Maximize(m[2]-rhs), cons)
    prob.solve(solver='CLARABEL', tol_gap_abs=1e-10, tol_feas=1e-10,
               tol_gap_rel=1e-10, max_iter=500)
    result = dict(middle=str(args.middle), high=str(args.high),
                  gap_psd=args.gap_psd, bernstein=args.bernstein,
                  status=prob.status, objective=prob.value,
                  m=m.value.tolist(), y1=y1.value.tolist(),
                  y2=y2.value.tolist(), gap=d.value.tolist())
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
