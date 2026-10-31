"""Feasibility probe for augmented-Lagrangian local exactness.

For each instance: solve, recover KKT multipliers at the returned point by
sign-constrained least squares on the active set, and report the smallest
eigenvalue of the PHR augmented-Lagrangian Hessian
    H_rho = H_L + rho * (J_A^T J_A + sum_{active bounds} e_i e_i^T)
for growing rho, plus the reduced Hessian on the null space of the active
gradients (second-order sufficiency check).  Continuous models only.

usage: probe_al_hessian.py NAME [NAME ...]
"""
import sys
import numpy as np
from scipy.optimize import lsq_linear
from scipy.linalg import null_space
from discopt.modeling import from_nl
from discopt._tape_nlp_evaluator import make_evaluator

NL = "/home/sgusev/data/minlplib/nlraw/minlplib/nl/"
checked = 0
for name in sys.argv[1:]:
    m = from_nl(NL + name + ".nl")
    if any(v.var_type.name != "CONTINUOUS" for v in m._variables if hasattr(v, "var_type")):
        print(name, "skip: integer variables")
        continue
    r = m.solve(time_limit=60)
    if r.x is None:
        print(name, "no point", r.status)
        continue
    x = np.concatenate([np.asarray(r.x[v.name], dtype=float).reshape(-1) for v in m._variables])
    lb = np.concatenate([np.asarray(v.lb, dtype=float).reshape(-1) for v in m._variables])
    ub = np.concatenate([np.asarray(v.ub, dtype=float).reshape(-1) for v in m._variables])
    sign = 1.0 if str(m._objective.sense).endswith("MINIMIZE") or "MIN" in str(m._objective.sense).upper() and "MAX" not in str(m._objective.sense).upper() else -1.0
    ev = make_evaluator(m)
    g = ev.evaluate_constraints(x)
    J = ev.evaluate_jacobian(x)
    gf = sign * ev.evaluate_gradient(x)
    n = x.size
    # convert every row to   s_i * (body_i - rhs_i) <= 0  or  == 0
    rows, sgn, eq = [], [], []
    for start, stop, con in ev.constraint_row_map():
        s = 1.0 if con.sense == "<=" else (-1.0 if con.sense == ">=" else 0.0)
        for k in range(start, stop):
            rows.append(k)
            sgn.append(s if s != 0.0 else 1.0)
            eq.append(s == 0.0)
    sgn = np.array(sgn)
    eq = np.array(eq, dtype=bool)
    rhs = np.zeros(len(rows))  # bodies are already moved to the left side
    viol = sgn * (g - rhs)
    scale = 1.0 + np.abs(g)
    active = eq | (viol > -1e-6 * scale)
    A = (sgn[:, None] * J)[active]  # active constraint gradients (rows)
    lo_act = np.where(np.abs(x - lb) <= 1e-7 * (1 + np.abs(lb)))[0]
    hi_act = np.where(np.abs(x - ub) <= 1e-7 * (1 + np.abs(ub)))[0]
    # stationarity: gf + A^T lam - nu_lo + nu_hi = 0
    cols = [A.T]
    lbs = [np.where(eq[active], -np.inf, 0.0)]
    for idx, sg in ((lo_act, -1.0), (hi_act, 1.0)):
        E = np.zeros((n, idx.size))
        E[idx, np.arange(idx.size)] = sg
        cols.append(E)
        lbs.append(np.zeros(idx.size))
    M = np.hstack(cols) if sum(c.shape[1] for c in cols) else np.zeros((n, 0))
    if M.shape[1] == 0:
        mult = np.zeros(0)
        res = np.linalg.norm(gf)
    else:
        sol = lsq_linear(M, -gf, bounds=(np.concatenate(lbs), np.full(M.shape[1], np.inf)))
        mult = sol.x
        res = np.linalg.norm(M @ mult + gf)
    lam_act = mult[: A.shape[0]]
    lam = np.zeros(len(rows))
    lam[np.where(active)[0]] = lam_act * sgn[active]
    H = ev.evaluate_lagrangian_hessian(x, sign, lam)
    G = A.copy()
    for idx in (lo_act, hi_act):
        E = np.zeros((idx.size, n))
        E[np.arange(idx.size), idx] = 1.0
        G = np.vstack([G, E])
    Z = null_space(G) if G.shape[0] else np.eye(n)
    red = np.linalg.eigvalsh(Z.T @ H @ Z).min() if Z.shape[1] else float("inf")
    hscale = max(1.0, np.abs(H).max())
    out = []
    for rho in (0, 1, 10, 100, 1e3, 1e4, 1e5, 1e6):
        Hr = H + rho * hscale * (G.T @ G) if G.shape[0] else H
        out.append(f"{rho:g}:{np.linalg.eigvalsh(Hr).min() / hscale:+.1e}")
    checked += 1
    print(f"{name:24s} n={n:3d} act={G.shape[0]:3d} nullsp={Z.shape[1]:3d} kkt_res={res:.1e} "
          f"reduced_min_eig={red / hscale:+.2e}  rho(scaled)->min_eig/scale: " + " ".join(out), flush=True)
print("instances checked:", checked)
sys.exit(0 if checked else 1)
