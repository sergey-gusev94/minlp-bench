`intEvalQuotient` and `reversepropQuotient` can produce NaN or exclude valid values for `f(x) = (a*x+b)/(c*x+d) + e`. This PR preserves the enclosure at proportional quotients and infinite forward or reverse endpoints.

| Regression | Before | Repaired enclosure |
| --- | --- | --- |
| `x/x` on `[0,1]` | The constant branch evaluates `b/d = 0/0`, producing `[NaN,NaN]`. | `[1,1]` on defined points; empty for the zero-only box. |
| `1/(x+1)-2`, `x` in `[0,+infinity]` | `[-1,0]` excludes `f(1)=-1.5`. | Range closure `[-2,-1]`. |
| `(x+2)/(x+1)` with target `[2,+infinity]` | Inverse interval `[0,0]` excludes `x=-0.5`, where the value is `3`. | Inverse-image closure `[-1,0]`. |

A proportional quotient is constant where its denominator is nonzero. The forward callback now rejects a denominator interval equal to `[0,0]` and proves proportionality only when finite, unsaturated directed enclosures of `a*d` and `b*c` have difference exactly `[0,0]`. Equal rounded products, underflow and saturation cannot establish that proof. It encloses the constant with directed `a/c+e` when `c!=0`, otherwise `b/d+e` for nonzero `d`; a nonrepresentable ratio such as `1/3` gets an interval rather than a rounded point.

The forward endpoint calculation now adds `e` in the infinite branch as well. For `c != 0`, the infinite limit is `a/c+e`. At an infinite reverse target endpoint with `c!=0`, the inverse approaches the excluded denominator pole `-d/c`; the callback encloses that closure endpoint directly instead of dividing saturated infinities. The `c==0` case keeps its ordinary linear inverse.

This is the complete standalone quotient change on branch `publication/repair407420-quotient`, head `cc69b7224b007600f24942cde260d8ebfc525b12`, based on old main `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. It changes only `src/scip/nlhdlr_quotient.c` and `tests/src/cons/nonlinear/nlhdlr_quotient.c`. It has no production dependency on the seven existing correctness PRs. Both owned files are byte-identical to the complete quotient component `4fbf187ff68991dace11effdaadef3ffa319b921` and combined candidate `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`; the standalone endpoint does not have the combined candidate's complete tree.

All 15 quotient groups pass in Debug and Release on the actual standalone endpoint, linked against pinned a767 production objects. The recorded commands were:

```sh
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/publication-endpoint-qualification/ab5-local-v1/debug/quotient/cons-nonlinear-nlhdlr_quotient --verbose -j1
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/publication-endpoint-qualification/ab5-local-v1/release/quotient/cons-nonlinear-nlhdlr_quotient --verbose -j1
```

These ran serially from separate recorded test directories, with one Criterion worker, `LANG=C.UTF-8`, the recorded dependency library path, and `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `RAYON_NUM_THREADS` and `BLIS_NUM_THREADS` set to `1`. The 15 groups include three added groups: `proportional_quotient_domains`, `infinite_endpoint_offsets` and `reverseprop_infinite_endpoints`. They cover zero-only and signed domains, constant denominators, directed `1/3`, rounded/underflowed/saturated cross products, both forward infinities and reverse infinite endpoints. Preceding-source controls fail each added group in both modes. All selected publication endpoints together pass 123 groups per mode; that aggregate is broader than this PR's 15-group result and contains no native CLI run.

Native reachability of the proportional NaN was measured on `ex8_4_6` and `fin2bb` in a local domain-preserving build with the old quotient handler: Debug asserted during nonlinear propagation and Release returned an LP error. The unmodified a767 comparison reached its limit, so those native crashes are not attributed to stock a767. On combined candidate ab5, both instances return normally at their 60-second limits in Debug and Release without solver errors. These are combined-candidate results, not standalone-endpoint native measurements, and do not establish optimality.

The combined ab5 evidence also passes 201 affected-unit groups per mode, the MAIN58 target set, and a separate 68-invocation run of 34 sealed prior native controls in both modes. The supplemental logical four retain three explicit LP errors and one normal time limit; they are not a 62-invocation PASS. Root policy and independent assessment treat the errors as inherited numerical symptoms with unresolved numerical causes and no established new source contract defect. The static source/input/action review is separate from runtime approval. Root has accepted the bounded author index. Both canonical whole-source reviews of combined ab5 are PASS under the inherited numerical residual policy, including the required `GPT gpt-6.1-sol` review; the final core handoff binds both reviews and the qualification records. No solver-speed claim is made.

Upstream report: [SCIP quotient-intervals report](https://github.com/scipopt/scip/issues/256).
