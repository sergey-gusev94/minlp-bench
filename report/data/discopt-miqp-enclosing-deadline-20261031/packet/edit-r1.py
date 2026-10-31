from pathlib import Path
root=Path('/home/sgusev/worktrees/minlp-singleton-repair')
(root/'python/discopt/solvers/_deadline.py').write_text('''"""Soft absolute deadlines for nested matrix solves (perf_counter clock).

None explicitly means no limit. A nonpositive remainder must never be passed
as a backend limit: some backends interpret zero as unlimited. Native calls
remain cooperative; these checks cannot preempt an opaque backend.
"""

import time


def enclosing_deadline(time_limit=None, deadline=None):
    if time_limit is None:
        return deadline
    child = time.perf_counter() + max(0.0, float(time_limit))
    return child if deadline is None else min(child, deadline)


def remaining(deadline):
    return None if deadline is None else max(0.0, deadline - time.perf_counter())


def expired(deadline):
    return deadline is not None and remaining(deadline) <= 0.0


def bounded_options(options, deadline):
    """Fresh backend options, or None when no call may start."""
    left = remaining(deadline)
    if left is not None and left <= 0.0:
        return None
    opts = dict(options)
    if left is not None:
        opts["max_wall_time"] = min(float(opts.get("max_wall_time", left)), left)
    return opts
''')
p=root/'python/discopt/solver.py';s=p.read_text();s=s.replace('from discopt import _timing','from discopt import _timing\nfrom discopt.solvers._deadline import enclosing_deadline, expired, remaining',1)
s=s.replace('worker.join(timeout=30.0)','''# Do not wait for this optional capability. A slow probe conservatively
    # selects the serial fallback; Thread.start itself is not preemptible.
    worker.join(timeout=0.0)''')
s=s.replace('Spawning one thread asks exactly what Rayon is about to ask. Cached for the','Spawning one thread asks what Rayon is about to ask, without waiting for\n    optional preflight work. A delayed target conservatively declines. Cached for the')
# functions modify chunks individually
start=s.index('def _convex_qp_node_lower_bound(');end=s.index('\ndef _recovered_point_passes_exit_gate',start)
a=s[start:end];a=a.replace('    z=None,\n','    z=None,\n    *,\n    deadline=None,\n',1)
a=a.replace('    x = np.asarray(x, dtype=np.float64)','    if expired(deadline):\n        return float(-np.inf)\n    x = np.asarray(x, dtype=np.float64)',1)
a=a.replace('node_lb, node_ub, x),','node_lb, node_ub, x, deadline=deadline),')
a=a.replace('if not _highs_lp_verifier_available():','if expired(deadline) or not _highs_lp_verifier_available():',1)
a=a.replace('    res = _highs_solve_lp(','    if expired(deadline):\n        return box_only\n    res = _highs_solve_lp(',1)
a=a.replace('bounds=list(zip(np.asarray(node_lb, float).tolist(), np.asarray(node_ub, float).tolist())),','bounds=list(zip(np.asarray(node_lb, float).tolist(), np.asarray(node_ub, float).tolist())),\n        deadline=deadline,')
a=a.replace('    if res.status != SolveStatus.OPTIMAL','    if expired(deadline) or res.status != SolveStatus.OPTIMAL',1)
a=a.replace('def _linear_node_verified_empty(A_ub, b_ub, A_eq, b_eq, node_lb, node_ub) -> bool:', 'def _linear_node_verified_empty(\n    A_ub, b_ub, A_eq, b_eq, node_lb, node_ub, *, deadline=None\n) -> bool:')
a=a.replace('    lb = np.asarray(node_lb, dtype=np.float64)\n    if not', '    if expired(deadline):\n        return False\n    lb = np.asarray(node_lb, dtype=np.float64)\n    if not')
a=a.replace('        res0 = _simplex_solve_lp(','        if expired(deadline):\n            return False\n        res0 = _simplex_solve_lp(')
a=a.replace('bounds=list(zip(lb.tolist(), ub0.tolist())),','bounds=list(zip(lb.tolist(), ub0.tolist())),\n            time_limit=remaining(deadline),')
a=a.replace('return bool(res0.status == SolveStatus.INFEASIBLE)','return bool(not expired(deadline) and res0.status == SolveStatus.INFEASIBLE)')
a=a.replace('    res = _highs_solve_lp(\n        np.zeros', '    if expired(deadline):\n        return False\n    res = _highs_solve_lp(\n        np.zeros')
a=a.replace('bounds=list(zip(lb.tolist(), ub.tolist())),','bounds=list(zip(lb.tolist(), ub.tolist())),\n        deadline=deadline,')
a=a.replace('return bool(res.status == SolveStatus.INFEASIBLE)','return bool(not expired(deadline) and res.status == SolveStatus.INFEASIBLE)')
s=s[:start]+a+s[end:]
start=s.index('def _structured_node_recovery(');end=s.index('\ndef _two_product',start);a=s[start:end]
a=a.replace('    time_limit: Optional[float] = None,\n','    time_limit: Optional[float] = None,\n    *,\n    deadline=None,\n',1)
pos=a.index('    try:');a=a[:pos]+'    deadline = enclosing_deadline(time_limit, deadline)\n    if expired(deadline):\n        return None\n'+a[pos:]
a=a.replace('    try:\n        res = pounce.solve_qp(', '    if expired(deadline):\n        return None\n    try:\n        res = pounce.solve_qp(',1).replace('            time_limit=time_limit,','            time_limit=remaining(deadline),',1)
a=a.replace('    if res.status == "primal_infeasible":','    if expired(deadline):\n        return None\n    if res.status == "primal_infeasible":',1)
a=a.replace('A_eq_m, b_eq_m, lb_n, ub_n):','A_eq_m, b_eq_m, lb_n, ub_n, deadline=deadline):')
a=a.replace('        z=getattr(res, "z", None),','        z=getattr(res, "z", None),\n        deadline=deadline,',1)
a=a.replace('    return ("optimal", bound, x_sol)', '    if expired(deadline):\n        return None\n    return ("optimal", bound, x_sol)',1)
# recovery owner already absolute
pos=a.index('    try:',a.index('def _pounce_recover_node_bound'));a=a[:pos]+'    deadline = t_start + time_limit\n    if expired(deadline):\n        return None\n'+a[pos:]
a=a.replace('Q=Q, time_limit=remaining\n','Q=Q, time_limit=remaining, deadline=deadline\n') # local var remaining shadows helper no matter
# rename local variable to avoid imported helper collision
a=a.replace('remaining = time_limit - (time.perf_counter() - t_start)','left = remaining(deadline)').replace('and remaining > 0.0','and left > 0.0').replace('time_limit=remaining, deadline=deadline','time_limit=left, deadline=deadline')
a=a.replace('        if rec is not None:\n            return rec','        if expired(deadline):\n            return None\n        if rec is not None:\n            return rec')
a=a.replace('        time_limit=min(30.0, time_left),','        time_limit=min(30.0, time_left),\n        deadline=deadline,')
a=a.replace('    if (\n        res.status == SolveStatus.OPTIMAL','    if expired(deadline):\n        return None\n    if (\n        res.status == SolveStatus.OPTIMAL')
a=a.replace('node_lb, node_ub, x_r\n','node_lb, node_ub, x_r, deadline=deadline\n')
a=a.replace('        return ("optimal", bound, x_r)','        if expired(deadline):\n            return None\n        return ("optimal", bound, x_r)')
a=a.replace('A_eq, b_eq, node_lb, node_ub):','A_eq, b_eq, node_lb, node_ub, deadline=deadline):')
a=a.replace('The callback fallback keeps its 0.5 s floor.','Every subsequent verifier shares this deadline.')
s=s[:start]+a+s[end:]
start=s.index('def _pounce_qp_relaxation_nodes(');end=s.index('\ndef _solve_node_lp_pounce',start);a=s[start:end]
a=a.replace('    n_batch = len(batch_lb)','    deadline = t_start + time_limit\n    n_batch = len(batch_lb)',1)
a=a.replace('    # --- Batched structured-QP path','    if expired(deadline):\n        return clean, infeasible, obj_vals, lb_vals, x_vals\n\n    # --- Batched structured-QP path',1)
a=a.replace('if solve_qp_batch is not None and not _os_threads_available():','if solve_qp_batch is not None and (expired(deadline) or not _os_threads_available()):')
a=a.replace('                res = results[i]','                if expired(deadline):\n                    break\n                res = results[i]')
a=a.replace('                            z=getattr(res, "z", None),','                            z=getattr(res, "z", None),\n                            deadline=deadline,')
a=a.replace('problems[i]["lb"], problems[i]["ub"]\n','problems[i]["lb"], problems[i]["ub"], deadline=deadline\n')
a=a.replace('        time_left = max(0.5, time_limit - (time.perf_counter() - t_start))','        time_left = remaining(deadline)\n        if time_left <= 0.0:\n            break')
a=a.replace('                time_limit=min(30.0, time_left),','                time_limit=min(30.0, time_left),\n                deadline=deadline,')
a=a.replace('        if (\n            res.status','        if expired(deadline):\n            break\n        if (\n            res.status')
a=a.replace('lb_full, ub_full, x_full\n','lb_full, ub_full, x_full, deadline=deadline\n')
a=a.replace('_linear_node_verified_empty(None, None, A_eq, b_eq, lb_full, ub_full)','_linear_node_verified_empty(None, None, A_eq, b_eq, lb_full, ub_full, deadline=deadline)')
# no newly completed proof after verifier expires; preserve previously completed nodes
for marker in ['            return clean, infeasible, obj_vals, lb_vals, x_vals','    return clean, infeasible, obj_vals, lb_vals, x_vals']:
 pass
# check after bound per node to clear current proof if consumed budget
a=a.replace('                elif res.status == "primal_infeasible":','                        if expired(deadline):\n                            clean[i] = False\n                            lb_vals[i] = -np.inf\n                elif res.status == "primal_infeasible":')
a=a.replace('        elif res.status == SolveStatus.INFEASIBLE:','                if expired(deadline):\n                    clean[i] = False\n                    lb_vals[i] = -np.inf\n        elif res.status == SolveStatus.INFEASIBLE:')
s=s[:start]+a+s[end:]
start=s.index('def _pounce_round_incumbent(');end=s.index('\n# Reduced costs',start);a=s[start:end]
b=a.index('        # Floor each share');e=a.index('        fl = fl0.copy()',b)
a=a[:b]+'''        if left <= 0.0:
            break
        share = left / float(max(1, _ROUND_MAX_TRIES - attempt))
        cand_tl = min(time_limit, time_limit - left + share)
'''+a[e:]
a=a.replace('        if rec is not None and rec[0] == "optimal":','        if time.perf_counter() >= t_start + cand_tl:\n            continue\n        if rec is not None and rec[0] == "optimal":')
s=s[:start]+a+s[end:]
# misleading claim batch hard deadline
s=s.replace('chunks that all end by ``deadline``','chunks sharing ``deadline``').replace('and every chunk ends by the deadline.','and no new chunk starts after the deadline. Opaque native work may overrun.')
p.write_text(s)
