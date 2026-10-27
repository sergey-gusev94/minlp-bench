# Wrong optimality and infeasibility after dual fixing through a logarithm domain

SCIP can fix an integer log argument outside its strict domain and then report a wrong optimum or infeasibility. The following feature-free model has exact optimum zero:

```text
STATISTICS
  Problem name     : log-integer-domain
OBJECTIVE
  Sense            : minimize
VARIABLES
  [integer] <x>: obj=0, original bounds=[-2,2]
  [integer] <y>: obj=0, original bounds=[-2,2]
  [continuous] <z>: obj=1, original bounds=[-200,200]
CONSTRAINTS
  [nonlinear] <objective>: <z> - log(<x>+<y>) >= 0;
END
```

At a feasible point, `x+y` is a positive integer, so `z >= log(x+y) >= 0`. The point `x=1,y=0,z=0` attains zero.

Run with ordinary defaults:

```sh
scip -c 'read endpoint-domain.cip' -c optimize -c 'display solution' -c quit
```

Both debug and release builds of commit `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` report optimal primal/dual 200. Disabling just the trivial heuristic changes the wrong result to infeasible:

```sh
scip -c 'read endpoint-domain.cip' -c 'set heuristics trivial freq -1' -c optimize -c quit
```

A debug trace attributes the fixing to `prop_dualfix`: both `t_x` and `t_y` have an up-lock but no down-lock and are fixed to their lower bound -2. The transformed row then contains `log(-4)`. `monotonicityLog` unconditionally reports increasing monotonicity, which permits decreasing the child through the domain boundary. Disabling `constraints/nonlinear/checkvarlocks` still reproduces the failure; the issue is not attributed to the nonlinear single-lock endpoint routine.

The proposed minimal repair returns unknown monotonicity unless the evaluated child interval is wholly positive. Existing lock propagation then protects both directions whenever decreasing the argument could leave the logarithm's domain. No generic dual reduction is disabled.

The proposed patch includes callback, lock-propagation and full-solve regressions. Nineteen focused tests pass in both debug and release; the new solve regression fails against both unmodified builds. Both fixed executables solve the original model with and without the trivial heuristic to values within `1e-8` of zero under ordinary numerical tolerances.

A read-only check of upstream master `bde7ec60c23edb143eed0b3ab0270d4a57a183c6` finds the same unconditional callback. Upstream searches for log-domain and monotonicity reports found no matching ticket; please link an existing report if this is already tracked. This patch is separate from an integer-log secant reference-point assertion repair.
