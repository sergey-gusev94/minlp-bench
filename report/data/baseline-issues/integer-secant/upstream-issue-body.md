SCIP's integer logarithm overestimator aborts in a debug build when an LP reference point lies between zero and one. The upstream master source inspected at `bde7ec60c23edb143eed0b3ab0270d4a57a183c6` still uses the same code.

`addLogLinearization()` in `src/scip/expr_log.c` chooses `f = floor(refpoint)` for a positive fractional reference point with an integral log argument, then constructs a secant through `f` and `f+1`. Initial separation can choose `refpoint = 0.1`, so `f = 0` and the code reaches `assert(f > 0)` before evaluating `log(0)`.

A reproducer using no experimental feature is:

```text
STATISTICS
  Problem name : integer-log-secant
OBJECTIVE
  Sense : minimize
VARIABLES
  [integer] <x>: obj=0, original bounds=[-2,2]
  [integer] <y>: obj=0, original bounds=[-2,2]
  [continuous] <z>: obj=1, original bounds=[0,2]
CONSTRAINTS
  [linear] <domain>: <x> + <y> >= 1;
  [nonlinear] <graph>: <z> - log(<x>+<y>) == 0;
END
```

Run `scip -c 'read integer-secant.cip' -c optimize -c quit`. Frozen SCIP 10.1.0 plus baseline fixes (`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`) aborts in debug mode at `expr_log.c:148` with return code `-6`. The optimized build happens to finish this instance at the correct optimum zero; this report does not assert a demonstrated optimized wrong answer.

The exact optimum is zero: `x+y` is a positive integer, hence `z = log(x+y) >= 0`, and `x = 1, y = 0, z = 0` attains zero.

A minimal fix is `f = MAX(1.0, SCIPfloor(scip, refpoint))`. Every positive integral argument is at least one. The secant through consecutive positive integers `f` and `f+1` globally overestimates the logarithm at positive integers: concavity places all integer graph points outside that open interval below its extended chord, and no integer lies strictly between the endpoints. Direct nonpositive and infinite reference refusal and ordinary continuous tangents are unchanged.

The proposed patch has six passing targeted Criterion tests in debug and optimized modes, including initial-estimator and public-callback paths and the original model. Both fixed native builds solve the reproducer with primal and dual bounds zero. Two independent code and mathematical reviews approved commit `35bce1eabf93342e44818567f344e76ccddd9e7d`. The patch does not address the separate nonlinear endpoint/domain wrong-answer report.

Read-only searches for issues matching `log integral linearization`, issues matching `addLogLinearization`, and PRs matching `log integer` returned no matches. These searches do not prove that no duplicate exists. Source, logs, exact upstream blob metadata, review receipts and test commands are retained in the implementation packet. 


The affected production source is unchanged at the inspected current upstream master [`bde7ec60c23edb143eed0b3ab0270d4a57a183c6`](https://github.com/scipopt/scip/blob/bde7ec60c23edb143eed0b3ab0270d4a57a183c6/src/scip/expr_log.c). The production-only patch below applies to that file. Verification on upstream master was limited to source identity and patch-context application; no current-master build or adapted tests are claimed. The locally tested regressions use the frozen Criterion framework; current upstream tests use a different framework.

Minimal proposed production change:

```diff
diff --git a/src/scip/expr_log.c b/src/scip/expr_log.c
index c313fb45ae..c7c8a51bdc 100644
--- a/src/scip/expr_log.c
+++ b/src/scip/expr_log.c
@@ -144,7 +144,11 @@ void addLogLinearization(
       /* log(x) -> secant between f=floor(refpoint) and f+1 = log((f+1.0)/f) * x + log(f) - log((f+1.0)/f) * f */
       SCIP_Real f;
 
-      f = SCIPfloor(scip, refpoint);
+      /* Positive integral log arguments are at least one. Reference points
+       * from an LP relaxation or initial estimator can still lie below one;
+       * use the first valid consecutive integer pair in this case.
+       */
+      f = MAX(1.0, SCIPfloor(scip, refpoint));
       assert(f > 0.0);
 
       coef     = log((f+1.0) / f);
```

Reviewed development PR: https://github.com/sergey-gusev94/scip-dev/pull/14. Full reviewed commit patch: https://github.com/sergey-gusev94/scip-dev/commit/35bce1eabf93342e44818567f344e76ccddd9e7d.patch . That development repository is private, so these links require access; the minimal source patch and complete original-model reproducer are included here for independent review. Both local debug and optimized candidate executables were linked incrementally from the pinned frozen baseline; this is not a fresh upstream-master build. No baseline tag was moved and the development PR remains unmerged.
