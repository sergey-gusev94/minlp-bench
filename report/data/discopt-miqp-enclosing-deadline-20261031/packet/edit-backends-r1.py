from pathlib import Path
r=Path('/home/sgusev/worktrees/minlp-singleton-repair/python/discopt')
for filename,name,typ in [('solvers/lp_pounce.py','lp','LPResult'),('solvers/qp_pounce.py','qp','QPResult')]:
 p=r/filename;s=p.read_text();s=s.replace('from discopt import _timing','from discopt import _timing\nfrom discopt.solvers._deadline import bounded_options, enclosing_deadline, expired, remaining',1)
 start=s.index(f'def solve_{name}('); body=s.index('    if not POUNCE_AVAILABLE:', start)
 signature=s[start:s.index('    """',start)]
 signature=signature.replace('    solve_report: bool = False,\n','    solve_report: bool = False,\n    *,\n    deadline: Optional[float] = None,\n')
 s=s[:start]+s[start:].replace('    solve_report: bool = False,\n','    solve_report: bool = False,\n    *,\n    deadline: Optional[float] = None,\n',1)
 # wrapper owns elapsed including every phase, result normalization and proof expiry
 start=s.index(f'def solve_{name}(');end=s.index(f'\ndef solve_{name}_kkt(',start)
 a=s[start:end];a=a.replace(f'def solve_{name}(',f'def _solve_{name}(',1)
 args=('Q=Q, ' if name=='qp' else '')+'c=c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, integrality=integrality, time_limit=time_limit, gap_tolerance=gap_tolerance, x0=x0, options=options, certificate=certificate, solve_report=solve_report, deadline=deadline'
 wrapper=signature+f'''    """Solve with one soft deadline shared by all recovery and verifier phases.

    A stricter max_wall_time option also bounds the whole call. None preserves
    no-limit operation. Opaque backend calls cannot be forcibly interrupted.
    """
    started = time.perf_counter()
    deadline = enclosing_deadline(time_limit, deadline)
    if options and "max_wall_time" in options:
        deadline = enclosing_deadline(options["max_wall_time"], deadline)
    if expired(deadline):
        return {typ}(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - started)
    result = _solve_{name}({args})
    if expired(deadline):
        # Preserve ordinary point information; expired work grants no new proof.
        result.status = SolveStatus.TIME_LIMIT
        result.bound = result.gap = result.infeasibility_certificate = None
    result.wall_time = time.perf_counter() - started
    return result


'''
 a=a.replace('_phase1_min_violation(A, cl, cu, lb, ub, opts)','_phase1_min_violation(A, cl, cu, lb, ub, opts, deadline=deadline)')
 a=a.replace('_simplex_feasibility_verdict(A, cl, cu, lb, ub)','_simplex_feasibility_verdict(A, cl, cu, lb, ub, deadline=deadline)')
 a=a.replace('opts, solve_report=solve_report)','opts, solve_report=solve_report, deadline=deadline)')
 a=a.replace('lb, ub, opts, Q=Q_arr','lb, ub, opts, Q=Q_arr, deadline=deadline')
 a=a.replace('result, c_arr, A, cl, cu, lb, ub, opts)','result, c_arr, A, cl, cu, lb, ub, opts, deadline=deadline)')
 s=s[:start]+wrapper+a+s[end:]
 # deepest core refresh budget after pounce problem setup and just before solve
 core=f'_solve_{name}_core' if name=='qp' else '_solve_core'
 start=s.index(f'def {core}(');end=s.find('\ndef ',start+5);end=len(s) if end<0 else end
 a=s[start:end].replace('    solve_report: bool = False,\n','    solve_report: bool = False,\n    *,\n    deadline=None,\n')
 a=a.replace('    t0 = time.perf_counter()','''    opts = bounded_options(opts, deadline)
    if opts is None:
        return '''+typ+'''(status=SolveStatus.TIME_LIMIT)
    if "max_wall_time" in opts:
        problem.add_option("max_wall_time", opts["max_wall_time"])
    t0 = time.perf_counter()''',1)
 # must not interpret backend proof after expiry
 a=a.replace('    status = _LP_STATUS_MAP.get',f'''    if expired(deadline):
        return {typ}(status=SolveStatus.TIME_LIMIT, wall_time=wall_time)
    status = _LP_STATUS_MAP.get''')
 s=s[:start]+a+s[end:];p.write_text(s)
p=r/'solvers/lp_pounce.py';s=p.read_text()
# helpers accepting optional absolute deadline; unchanged direct callers keep no limit
for name in ['_certify_unbounded_ray','_settle_ambiguous_unbounded','_simplex_feasibility_verdict','_phase1_min_violation']:
 start=s.index(f'def {name}(');end=s.find('\ndef ',start+5);end=len(s) if end<0 else end;a=s[start:end]
 if name=='_certify_unbounded_ray': a=a.replace('    Q: Optional[np.ndarray] = None,\n','    Q: Optional[np.ndarray] = None,\n    *,\n    deadline=None,\n')
 else:
  ret=a.index(') ->');a=a[:ret]+'    *,\n    deadline=None,\n'+a[ret:]
 if name=='_simplex_feasibility_verdict':
  a=a.replace('    try:\n        res = _simplex_solve_lp(', '    if expired(deadline):\n        return PHASE1_UNDECIDED\n    try:\n        res = _simplex_solve_lp(').replace('            max_iter=_FEASIBILITY_ORACLE_MAX_ITER,','            max_iter=_FEASIBILITY_ORACLE_MAX_ITER,\n            time_limit=remaining(deadline),')
  a=a.replace('    if res.status == SolveStatus.INFEASIBLE:', '    if expired(deadline):\n        return PHASE1_UNDECIDED\n    if res.status == SolveStatus.INFEASIBLE:')
 if name=='_phase1_min_violation':
  a=a.replace('    m, n = A.shape','    if expired(deadline):\n        return None\n    m, n = A.shape',1).replace('x0, opts)','x0, opts, deadline=deadline)')
 if name=='_certify_unbounded_ray':
  a=a.replace('    n = len(c)','    if expired(deadline):\n        return False\n    n = len(c)',1).replace('        opts,\n    )','        opts,\n        deadline=deadline,\n    )',1)
  a=a.replace('return _ray_verified_exactly_highs(c, A_ray, cl_ray, cu_ray, d_lo, d_hi)','return _ray_verified_exactly_highs(c, A_ray, cl_ray, cu_ray, d_lo, d_hi, deadline=deadline)')
  a=a.replace('            return True','            return not expired(deadline)')
 if name=='_settle_ambiguous_unbounded': a=a.replace('_certify_unbounded_ray(c, A, cl, cu, lb, ub, opts)','_certify_unbounded_ray(c, A, cl, cu, lb, ub, opts, deadline=deadline)')
 s=s[:start]+a+s[end:]
s=s.replace('def _ray_verified_exactly_highs(c, A_ray, cl_ray, cu_ray, d_lo, d_hi) -> bool:', 'def _ray_verified_exactly_highs(c, A_ray, cl_ray, cu_ray, d_lo, d_hi, *, deadline=None) -> bool:')
s=s.replace('    d = recession_ray(sf, time_limit=None)','    if expired(deadline):\n        return False\n    d = recession_ray(sf, time_limit=remaining(deadline))')
s=s.replace('    return primal_ray_verified(d, sf)','    return primal_ray_verified(d, sf) and not expired(deadline)',1)
p.write_text(s)
# HiGHS matrix adapter: includes marshal cost and final result; inner route already shares per-phase remainder
p=r/'solvers/lp_milp_highs.py';s=p.read_text();start=s.index('def solve_lp(c,');a=s[start:];a=a.replace('bounds=None, time_limit=None):','bounds=None, time_limit=None, *, deadline=None):',1)
a=a.replace('    c = np.asarray(c, dtype=np.float64).ravel()', '''    from discopt.solvers._deadline import enclosing_deadline, expired, remaining

    started = time.perf_counter()
    deadline = enclosing_deadline(time_limit, deadline)
    if expired(deadline):
        return LPResult(status=SolveStatus.TIME_LIMIT)
    c = np.asarray(c, dtype=np.float64).ravel()''',1)
a=a.replace('    out = solve_lp_std(sf, time_limit=time_limit)','    if expired(deadline):\n        return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - started)\n    out = solve_lp_std(sf, time_limit=remaining(deadline))')
a=a.replace('    return LPResult(\n        status=status,','    if expired(deadline):\n        status = SolveStatus.TIME_LIMIT\n    return LPResult(\n        status=status,',1).replace('wall_time=out.wall_time,','wall_time=time.perf_counter() - started,',1)
s=s[:start]+a;p.write_text(s)
# source successful wall time measured after context's mandatory final native publication
p=r/'_certified_solve.py';s=p.read_text().replace('            result.solver_stats["result_wall_time_stage"] = "before-final-source-publication"','            result.solver_stats["result_wall_time_stage"] = "after-final-source-publication"').replace('            result.wall_time = time.perf_counter() - start\n        result.solver_stats','        result.wall_time = time.perf_counter() - start\n        result.solver_stats');p.write_text(s)
# Explicitly poll final source validation even after native source_matches returns; failure sticky for direct publish callers
p=r/'_source_capture.py';s=p.read_text();s=s.replace('''        self.publication_capture_count += 1
        if not self.repr.source_matches(self.model):
            raise SourceRefusal("source changed during the operation")''','''        try:
            self.remaining_time()
            self.publication_capture_count += 1
            if not self.repr.source_matches(self.model):
                raise SourceRefusal("source changed during the operation")
            self.remaining_time()
        except (SourceRefusal, RuntimeError) as exc:
            self.latch_failure(exc)
            raise''');p.write_text(s)
