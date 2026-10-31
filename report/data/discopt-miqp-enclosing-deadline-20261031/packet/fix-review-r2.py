from pathlib import Path
import ast
r=Path('/home/sgusev/worktrees/minlp-singleton-repair/python/discopt')
p=r/'solver.py';s=p.read_text()
# Direct structured backend: sample the grant once, and test that same value.
s=s.replace('''    if expired(deadline):
        return None
    try:
        res = pounce.solve_qp(''','''    left = remaining(deadline)
    if left is not None and left <= 0.0:
        return None
    try:
        res = pounce.solve_qp(''',1).replace('            time_limit=remaining(deadline),','            time_limit=left,',1)
# Simplex verifier grant sampled once, with parent absolute deadline retained.
s=s.replace('''        if expired(deadline):
            return False
        res0 = _simplex_solve_lp(''','''        left = remaining(deadline)
        if left is not None and left <= 0.0:
            return False
        res0 = _simplex_solve_lp(''',1).replace('            time_limit=remaining(deadline),\n            deadline=deadline,','            time_limit=left,\n            deadline=deadline,',1)
# reporting-only fixed-integer dual owner: include its setup, decline late report
start=s.index('def _mip_recover_relaxation_duals(');end=s.index('\ndef ',start+5);a=s[start:end]
a=a.replace('    backend: Optional[str] = None,','    backend: Optional[str] = None,\n    deadline: Optional[float] = None,',1)
a=a.replace('    if backend not in (None, "highs"):','    deadline = enclosing_deadline(time_limit, deadline)\n    if expired(deadline):\n        return None, None, None\n    if backend not in (None, "highs"):',1)
a=a.replace('    try:\n        relax: Any','    left = remaining(deadline)\n    if left is not None and left <= 0.0:\n        return None, None, None\n    try:\n        relax: Any',1)
a=a.replace('                time_limit=time_limit,','                time_limit=left,\n                deadline=deadline,')
a=a.replace('    if relax.status != SolveStatus.OPTIMAL:','    if expired(deadline) or relax.status != SolveStatus.OPTIMAL:')
a=a.replace('    return cd, bdl, bdu','    if expired(deadline):\n        return None, None, None\n    return cd, bdl, bdu')
s=s[:start]+a+s[end:];p.write_text(s)
# POUNCE object construction is also native work; refuse before, refresh after.
for filename,name,typ in [('lp_pounce.py','_solve_core','LPResult'),('qp_pounce.py','_solve_qp_core','QPResult')]:
 p=r/'solvers'/filename;s=p.read_text();start=s.index('def '+name+'(');a=s[start:]
 a=a.replace('    import pounce\n','    opts = bounded_options(opts, deadline)\n    if opts is None:\n        return '+typ+'(status=SolveStatus.TIME_LIMIT)\n    import pounce\n',1)
 s=s[:start]+a;p.write_text(s)
# Ray grant: sample only once and do not start optional setup if already expired.
p=r/'solvers/lp_pounce.py';s=p.read_text();s=s.replace('''    sf = _ray_std_form(c, A_ray, cl_ray, cu_ray, d_lo, d_hi)
    if expired(deadline):
        return False
    d = recession_ray(sf, time_limit=remaining(deadline))''','''    if expired(deadline):
        return False
    sf = _ray_std_form(c, A_ray, cl_ray, cu_ray, d_lo, d_hi)
    left = remaining(deadline)
    if left is not None and left <= 0.0:
        return False
    d = recession_ray(sf, time_limit=left, deadline=deadline)''')
s=s.replace('''    if expired(deadline):
        return PHASE1_UNDECIDED
    try:
        res = _simplex_solve_lp(''','''    left = remaining(deadline)
    if left is not None and left <= 0.0:
        return PHASE1_UNDECIDED
    try:
        res = _simplex_solve_lp(''',1).replace('            time_limit=remaining(deadline),\n            deadline=deadline,','            time_limit=left,\n            deadline=deadline,',1)
p.write_text(s)
# Simplex owner finalizes every return, including postprocessing cost.
p=r/'solvers/lp_simplex.py';s=p.read_text();start=s.index('def solve_lp(');end=s.index('\ndef ',start+5);a=s[start:end]
a=a.replace('''    if expired(deadline):
        return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - _t0)
    if deadline is not None:
        _warm_kw["time_limit_s"] = remaining(deadline)''','''    left = remaining(deadline)
    if left is not None:
        if left <= 0.0:
            return LPResult(status=SolveStatus.TIME_LIMIT)
        _warm_kw["time_limit_s"] = left''',1)
# Finalizer applies after all successful/failed result assembly, without wrappers/signature duplication.
tree=ast.parse(a);lines=a.splitlines(keepends=True);offset=[0]
for line in lines: offset.append(offset[-1]+len(line))
edits=[]
for n in ast.walk(tree):
 if isinstance(n,ast.Return) and n.value is not None:
  v=n.value;i=offset[v.lineno-1]+v.col_offset;j=offset[v.end_lineno-1]+v.end_col_offset
  edits.append((i,j,'done('+a[i:j]+')'))
for i,j,value in sorted(edits,reverse=True):a=a[:i]+value+a[j:]
a=a.replace('    if expired(deadline):\n        return done(LPResult(status=SolveStatus.TIME_LIMIT))','''    def done(result):
        if expired(deadline):
            result.status = SolveStatus.TIME_LIMIT
            result.infeasibility_certificate = None
            result.ray_verified = None
        result.wall_time = time.perf_counter() - _t0
        return result

    if expired(deadline):
        return done(LPResult(status=SolveStatus.TIME_LIMIT))''',1)
# Pass original absolute deadline to the verification phase, never remake it.
a=a.replace('            time_limit=remaining(deadline),','            time_limit=remaining(deadline),\n            deadline=deadline,')
s=s[:start]+a+s[end:];p.write_text(s)
# HiGHS nested owner retains exact absolute deadline through setup and proof phases.
p=r/'solvers/lp_milp_highs.py';s=p.read_text();s=s.replace('from __future__ import annotations','from __future__ import annotations\n\nfrom discopt.solvers._deadline import enclosing_deadline, expired, remaining as deadline_remaining',1)
for name in ['phase1_infeasibility_proof','recession_ray','solve_lp_std']:
 start=s.index('def '+name+'(');end=s.index('\ndef ',start+5);a=s[start:end]
 a=a.replace('time_limit: Optional[float])','time_limit: Optional[float], deadline=None)',1).replace('time_limit: Optional[float] = None)','time_limit: Optional[float] = None, deadline=None)',1)
 # all entry owners have t0. Start before import for LP std.
 if name=='solve_lp_std': a=a.replace('    highspy = require_highspy()\n    t0 = time.perf_counter()','    t0 = time.perf_counter()\n    highspy = require_highspy()',1)
 a=a.replace('    t0 = time.perf_counter()','    t0 = time.perf_counter()\n    deadline = enclosing_deadline(time_limit, deadline)',1)
 a=a.replace('return None if time_limit is None else float(time_limit) - (time.perf_counter() - t0)','return deadline_remaining(deadline)')
 a=a.replace('if time_limit is not None and remaining() <= 0.0:','if expired(deadline):')
 a=a.replace('    if time_limit is not None:\n        rem = float(time_limit) - (time.perf_counter() - t0)','    if deadline is not None:\n        rem = deadline_remaining(deadline)')
 a=a.replace('if time_limit is not None and time.perf_counter() >= t0 + float(time_limit):','if expired(deadline):')
 a=a.replace('    deadline = None if time_limit is None else t0 + float(time_limit)\n','')
 # LP std formerly indented local deadline assignment for certify_lp_dual; remove correctly
 a=a.replace('            deadline = None if time_limit is None else t0 + float(time_limit)\n','')
 if name=='phase1_infeasibility_proof':
  a=a.replace('    if g is not None and g > margin:','    if expired(deadline):\n        return False, "phase-1 verification exhausted budget"\n    if g is not None and g > margin:')
  a=a.replace('    if g2 is not None and g2 > margin:','    if expired(deadline):\n        return False, "phase-1 verification exhausted budget"\n    if g2 is not None and g2 > margin:')
 if name=='recession_ray': a=a.replace('    return d if float(sf.c @ d) < 0.0 else None','    return d if float(sf.c @ d) < 0.0 and not expired(deadline) else None')
 if name=='solve_lp_std':
  a=a.replace('recession_ray(sf, time_limit=remaining())','recession_ray(sf, time_limit=remaining(), deadline=deadline)')
  a=a.replace('phase1_infeasibility_proof(sf, time_limit=remaining())','phase1_infeasibility_proof(sf, time_limit=remaining(), deadline=deadline)')
 s=s[:start]+a+s[end:]
# matrix adapter samples once; std wrapper still guards before any backend work
s=s.replace('''    if expired(deadline):
        return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - started)
    out = solve_lp_std(sf, time_limit=remaining(deadline))''','''    left = deadline_remaining(deadline)
    if left is not None and left <= 0.0:
        return LPResult(status=SolveStatus.TIME_LIMIT, wall_time=time.perf_counter() - started)
    out = solve_lp_std(sf, time_limit=left, deadline=deadline)''')
p.write_text(s)
