# R112: recognize a solvable relaxation core without pretending extra constraints disappear

Status: derived only, unimplemented and untested. Relaxation lower bounds and primal validation are standard; the proposed extension is a separately typed extraction/certificate path for this structural solver.

The current recognizers require exactly the template rows and reject additional coupling. A broader safe use is possible when the complete original objective and relevant variable bounds are preserved, but only a proved subset of constraints is used to form the solvable core. The original feasible set is then a subset of the core feasible set, so the core global lower bound is valid for the original model.

This is a lower-bound certificate, not automatically a solved original model. The core optimizer can violate omitted rows. It may be used as an original feasible upper witness only after checking every original constraint, bound and integrality requirement. If that full validation passes and the original upper/lower gap closes, a complete original certificate follows. Otherwise retain a lower-bound-only result and native fallback.

A first implementation should keep the same variables and whole objective, identify an unambiguous shared-product/activation/throughput/cardinality core, and list every omitted row explicitly. It must not relax the historical complete-model guard: hidden/bulk/opaque constraints cannot be silently ignored when claiming full primal feasibility. Unsupported or ambiguous objective mappings remain rejected.

A valid core lower bound could be injected as a bound on the full native objective, with the existing objective-offset and nonlinear-auxiliary safeguards. It must not be applied only to the nonlinear auxiliary as if that were the entire objective. A rejected core point must not be stored as a feasible native seed.

The scientific comparison should use extra-coupling controls that current recognizers reject: core bound only, core bound plus a fully checked feasible hint when available, and unchanged native solving. Include a case where the core optimizer is explicitly infeasible in the original model. Measure whether the strengthened lower bound compensates for core-solve overhead before any default activation.

Later variants might permit zero-objective auxiliary variables outside the core, but then a core point is not even a complete original assignment. That extension needs a separate mapping proof and cannot inherit primal feasibility from the core witness. The initial proposal does not implement it.

Potential value: useful solver bounds in larger or more constrained models rather than only exact whole-template matches. No broad applicability, performance gain or novelty is established yet.
