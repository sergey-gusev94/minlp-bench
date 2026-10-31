from pathlib import Path
r=Path('/home/sgusev/worktrees/minlp-singleton-repair/python/discopt')
p=r/'solvers/lp_simplex.py';s=p.read_text();start=s.index('    _warm_kw: dict');end=s.index('\n    if expired(deadline):',s.index('    with _timing.charge("rust"):',start));a=s[start:end]
b=a.index('    with _timing.charge("rust"):');call=a[b:];args=call[call.index('            np.ascontiguousarray(c_std),'):call.index('            **_warm_kw,')]
args=''.join(line[8:] if line.startswith('        ') else line for line in args.splitlines(keepends=True))
prep='    native_args = (\n'+args+'    )\n'
pos=a.index('    left = remaining(deadline)');a=a[:pos]+prep+a[pos:b]+'''    with _timing.charge("rust"):
        status, x_full, obj, iters, _cs, _bv, dual, _ray = solve_lp_warm_csc_py(
            *native_args, **_warm_kw
        )
'''
s=s[:start]+a+s[end:]
s=s.replace('''        if expired(deadline):
            result.status = SolveStatus.TIME_LIMIT
            result.infeasibility_certificate = None
            result.ray_verified = None
        result.wall_time = time.perf_counter() - _t0''','''        finished = time.perf_counter()
        if deadline is not None and finished >= deadline:
            result.status = SolveStatus.TIME_LIMIT
            result.infeasibility_certificate = None
            result.ray_verified = None
        result.wall_time = finished - _t0''',1);p.write_text(s)
for fname,core,callback,typ in [('lp_pounce.py','_solve_core','_LPCallbacks(c, A)','LPResult'),('qp_pounce.py','_solve_qp_core','_QPCallbacks(Q, c, A)','QPResult')]:
 p=r/'solvers'/fname;s=p.read_text();s=s.replace('''    if expired(deadline):
        # Preserve ordinary point information; expired work grants no new proof.''','''    finished = time.perf_counter()
    if deadline is not None and finished >= deadline:
        # Preserve ordinary point information; expired work grants no new proof.''',1).replace('    result.wall_time = time.perf_counter() - started\n    return result','    result.wall_time = finished - started\n    return result',1)
 start=s.index('def '+core+'(');a=s[start:]
 pos=a.index('    problem = pounce.Problem(');a=a[:pos]+'''    callbacks = '''+callback+'''
    opts = bounded_options(opts, deadline)
    if opts is None:
        return '''+typ+'''(status=SolveStatus.TIME_LIMIT)
'''+a[pos:];a=a.replace('problem_obj='+callback,'problem_obj=callbacks',1)
 s=s[:start]+a;p.write_text(s)
p=r/'solver.py';s=p.read_text();start=s.index('def _structured_node_recovery(');end=s.index('\ndef ',start+5);a=s[start:end]
a=a.replace('    left = remaining(deadline)','    P_m = None if Q is None else _matrix_operand(Q)\n    c_m = np.asarray(c, dtype=np.float64)\n    left = remaining(deadline)',1).replace('            P=None if Q is None else _matrix_operand(Q),\n            c=np.asarray(c, dtype=np.float64),','            P=P_m,\n            c=c_m,',1);s=s[:start]+a+s[end:];p.write_text(s)
p=r/'solvers/lp_milp_highs.py';s=p.read_text().replace('''        if expired(deadline):
            out.status = "time_limit"
            out.bound = None
            out.gap_certified = False
            out.ray = None
        out.wall_time = time.perf_counter() - t0''','''        finished = time.perf_counter()
        if deadline is not None and finished >= deadline:
            out.status = "time_limit"
            out.bound = None
            out.gap_certified = False
            out.ray = None
        out.wall_time = finished - t0''',1);p.write_text(s)
