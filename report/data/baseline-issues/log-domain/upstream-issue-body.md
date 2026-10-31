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


The affected production source is unchanged at the inspected current upstream master [`bde7ec60c23edb143eed0b3ab0270d4a57a183c6`](https://github.com/scipopt/scip/blob/bde7ec60c23edb143eed0b3ab0270d4a57a183c6/src/scip/expr_log.c). The production-only patch below applies to that file. Verification on upstream master was limited to source identity and patch-context application; no current-master build or adapted tests are claimed. The locally tested regressions use the frozen Criterion framework; current upstream tests use a different framework.

Minimal proposed production change:

```diff
diff --git a/src/scip/expr_log.c b/src/scip/expr_log.c
index c313fb45ae..cda1afd2f4 100644
--- a/src/scip/expr_log.c
+++ b/src/scip/expr_log.c
@@ -586,7 +586,12 @@ SCIP_DECL_EXPRMONOTONICITY(monotonicityLog)
    assert(result != NULL);
    assert(childidx == 0);
 
-   *result = SCIP_MONOTONE_INC;
+   /* A downward change of the child may leave the logarithm's domain. In this case, reporting increasing
+    * monotonicity would omit a down-lock and allow dual fixing to a nonpositive argument.
+    */
+   SCIP_CALL( SCIPevalExprActivity(scip, SCIPexprGetChildren(expr)[0]) );
+   *result = SCIPexprGetActivity(SCIPexprGetChildren(expr)[0]).inf > 0.0
+      ? SCIP_MONOTONE_INC : SCIP_MONOTONE_UNKNOWN;
 
    return SCIP_OKAY;
 }
```

Reviewed development PR: https://github.com/sergey-gusev94/scip-dev/pull/15. Full reviewed commit patch: https://github.com/sergey-gusev94/scip-dev/commit/ec33d40bebcce693c4abaccf40acca7020d642ae.patch . That development repository is private, so these links require access; the minimal source patch and complete original-model reproducer are included here for independent review. Both local debug and optimized candidate executables were linked incrementally from the pinned frozen baseline; this is not a fresh upstream-master build. No baseline tag was moved and the development PR remains unmerged.
