from pathlib import Path
r=Path('/home/sgusev/worktrees/minlp-singleton-repair/python/discopt')
p=r/'solvers/lp_pounce.py';s=p.read_text().replace('result.bound = result.gap = result.infeasibility_certificate = None','result.infeasibility_certificate = None',1).replace('            time_limit=remaining(deadline),\n','            time_limit=remaining(deadline),\n            deadline=deadline,\n',1);p.write_text(s)
p=r/'solver.py';s=p.read_text().replace('            time_limit=remaining(deadline),\n        )\n        return bool','            time_limit=remaining(deadline),\n            deadline=deadline,\n        )\n        return bool',1);p.write_text(s)
p=r/'solvers/lp_simplex.py';s=p.read_text();s=s.replace('    **_kwargs: Any,\n) -> LPResult:','    deadline: Optional[float] = None,\n    **_kwargs: Any,\n) -> LPResult:',1)
s=s.replace('    _reject_unknown_kwargs(_kwargs)','''    from discopt.solvers._deadline import enclosing_deadline, expired, remaining

    _t0 = time.perf_counter()
    deadline = enclosing_deadline(time_limit, deadline)
    if expired(deadline):
        return LPResult(status=SolveStatus.TIME_LIMIT)
    _reject_unknown_kwargs(_kwargs)''',1)
s=s.replace('    if time_limit is not None:\n        _warm_kw["time_limit_s"] = max(0.0, float(time_limit))','''    if expired(deadline):
        return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - _t0)
    if deadline is not None:
        _warm_kw["time_limit_s"] = remaining(deadline)''',1)
s=s.replace('    _t0 = time.perf_counter()\n\n    with _timing.charge("rust"):', '    with _timing.charge("rust"):',1)
s=s.replace('    status_map = {','    if expired(deadline):\n        return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - _t0)\n    status_map = {',1)
s=s.replace('''            time_limit=(
                None
                if time_limit is None
                else max(0.0, float(time_limit) - (time.perf_counter() - _t0))
            ),''','''            time_limit=remaining(deadline),''',1)
s=s.replace('        if proved:\n            return LPResult(status=SolveStatus.INFEASIBLE)','        if expired(deadline):\n            return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - _t0)\n        if proved:\n            return LPResult(status=SolveStatus.INFEASIBLE)',1)
s=s.replace('        return LPResult(status=st, ray_verified=bool(verified))','        if expired(deadline):\n            return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - _t0)\n        return LPResult(status=st, ray_verified=bool(verified))',1)
p.write_text(s)
# Refresh HiGHS wall budget immediately before each actual run, after model setup.
p=r/'solvers/lp_milp_highs.py';s=p.read_text()
for fname,endname in [('phase1_infeasibility_proof','recession_ray'),('recession_ray','_version_number'),('solve_lp_std','_point_obj')]:
 start=s.index(f'def {fname}(');end=s.find('\ndef ',start+5);a=s[start:end]
 if fname=='recession_ray':
  a=a.replace('    highspy = require_highspy()','    t0 = time.perf_counter()\n    highspy = require_highspy()',1)
 if fname=='solve_lp_std':
  # whole route proof publication also includes validation cost
  a=a.replace('        out.wall_time = time.perf_counter() - t0','''        if time_limit is not None and remaining() <= 0.0:
            out.status = "time_limit"
            out.bound = None
            out.gap_certified = False
            out.ray = None
        out.wall_time = time.perf_counter() - t0''',1)
  a=a.replace('        run_st = h.run()','''        rem = remaining()
        if rem is not None:
            if rem <= 0.0:
                return done(HighsOutcome("time_limit", message="LP setup exhausted budget"))
            _set_options(h, highspy, [("time_limit", float(rem))])
        run_st = h.run()''',1)
 else:
  ret='return None' if fname=='recession_ray' else 'return False, "phase-1 time budget exhausted"'
  a=a.replace('    h.run()',f'''    if time_limit is not None:
        rem = float(time_limit) - (time.perf_counter() - t0)
        if rem <= 0.0:
            {ret}
        _set_options(h, highspy, [("time_limit", rem)])
    h.run()
    if time_limit is not None and time.perf_counter() >= t0 + float(time_limit):
        {ret}''',1)
 s=s[:start]+a+s[end:]
p.write_text(s)
