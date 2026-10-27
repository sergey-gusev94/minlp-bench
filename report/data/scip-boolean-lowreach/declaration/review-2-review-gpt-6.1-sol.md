# Independent review: SCIP Boolean low reach

Reviewer: GPT gpt-6.1-sol, independent of implementation and test authors.

Reviewed candidate: `be1b1b909f59308ec032199cd3b8ae4cdf15c1ca` (`feat/boolean-lowreach`).
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Verdict: **passed**. The full mathematical argument, production diff, committed tests, and local qualification have no unresolved blocking finding. This approval does not establish a speed improvement.

## Proof and publication

The admitted current row is `L <= p(x)+a*z <= U`, with full-domain binary `x`, one continuous objective variable `z`, and exact unit coefficients `a,c` for the row and transformed minimization objective. The selected finite side is `L` when `c*a>0`, otherwise `U`. That side implies `c*z >= c*a*(side-p(x))`. Minimizing this polynomial over the independent Boolean cube therefore gives a valid objective lower bound. Reconstructing `z=c*minimum` gives an attainer when it respects the auxiliary box and the complete current model. The other ranged side holds because `L<=U`.

The implementation publishes an implied bound on the auxiliary variable, rather than any objective-optimal binary fixing. It checks the auxiliary's current global bounds, invokes full `SCIPcheckSol`, and submits the checked point before tightening the objective variable. A rejected source or witness supplies no bound. An existing better incumbent does not invalidate the implied variable bound; the proof holds for every feasible point. SCIP handles transformed objective scaling, offsets, and original objective sense when this bound reaches the solver's ordinary certificate machinery.

For the polynomial kernel, substituting `x_i=(1-(-1)^x_i)/2` gives the implemented exact Walsh expansion with scale `2^degree`. Replacing each nonconstant character by `1-2*parity` gives the parity-cost form. Odd-cardinality Walsh coefficients must vanish for global complement symmetry. Two independent complement gauges are valid precisely when every retained support is even within both index parity classes; otherwise the checked global complement gives one gauge.

Pairing consecutive support indices within a gauge residue creates disjoint chain intervals. Their union masks therefore equal the required XOR masks. With `y_i=x_i XOR x_(i+g)`, each source parity equals the quotient parity. Every quotient assignment extends to a source assignment by fixing the final `g` anchors and reconstructing backward, so minimization loses no objective value. This quotient uses only verified symmetry and full binary boxes.

The local Walsh-Hadamard transform computes complete parity tables exactly. The path DP assigns each local cost at its largest variable index. A state retains the preceding `width-1` quotient bits; the two predecessor states in the code differ in the discarded low bit. Induction on the prefix establishes that every finite state stores its exact minimum prefix cost. The final state and recorded predecessor bits reconstruct an optimizer, including padded width-one tables and a zero-length quotient. The kernel independently evaluates the original polynomial at that witness and checks both equality to the DP numerator and divisibility by the source scale.

## Authority, arithmetic, and resource bounds

The presolver reads live transformed variables and constraints. It requires exactly one current global nonmodifiable nonlinear row, maps every expression variable, and refuses any remaining variable outside the supported binary-plus-auxiliary layout. It does not reuse a source-file certificate or original-variable fixing after transformation. Additional original and transformed rows are refusal cases; active pricing and Benders decompositions are excluded. These rules address the campaign's original/transformed source-authority concern.

Expression parsing uses only integral finite source data and total polynomial operators, with every child inspected before zero coefficients or zero powers can cancel it. The continuous auxiliary is never Boolean-idempotent: multiplication involving it and another nonconstant monomial is refused. Fixed or aggregated variables not represented by the admitted current variable layout cannot silently acquire an independent Boolean coordinate.

Checked arithmetic refuses before signed overflow. Final source absolute coefficient sum is below `2^46`; degree is at most four. The parity coefficient magnitude bound is at most twice the source scale times that sum, below `2^51`. Walsh intermediates and finite DP path costs remain inside the stricter checked arithmetic range. The infinity sentinel is never added. The final integer objective is exactly representable as binary64.

Source depth, visited edges, polynomial operations, cached terms, degree, natural reach, quotient width, DP operation estimate, and storage are bounded. Cached preflight visits and polynomial-copy terms are charged before expansion or copying. The stage estimate counts both additions in each Walsh butterfly. No unbounded shared-DAG traversal was found. The presolver checks stopping before entry and uses bounded work internally; its DP is not a preemptively interrupted wall-clock routine. Default-off execution returns before recognition or model mutation.

Registration is independent of PaPILO, both CMake and Make build paths include the plugin, and the population-count implementation is portable C++14. Adding the C++ core test to CMake does not introduce any unrelated existing C++ test targets in this tree.

## Independently reproduced checks

Ran against the matching final candidate library:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 ctest --test-dir /home/sgusev/work/minlp-campaign/scip-boolean/build -R '^unittest-presol-booleanlowreach(_core)?$' --output-on-failure
```

Both targets pass: three core tests, including 720 exhaustive source comparisons, and six integration tests. These cover senses and row signs, activation, disabled mode, unsupported/asymmetric/fractional sources, nonlinear auxiliary refusal, finite auxiliary boxes, additional original and transformed rows, and nonzero ranged sides.

Recompiled the independent high-word probe against the final header and ran it: **81 additional exact value and witness checks pass**, including supports crossing bit 64 and a 120-variable boundary case.

Built a scratch copy of the committed integration suite with a `+7` original objective offset, linked to the final candidate library. All six tests pass; cases requiring feature activation require exact equality of primal and dual values after the offset. The initial copied `1e-9` assertion in a refused asymmetric fallback case missed its boundary by roughly `8e-17` (`6.9999999989999999` versus `7`). The scratch test gives ordinary fallback cases `1e-8` tolerance while retaining exact checks for feature activation. No production or committed test was changed. The scratch source and binary are `review-sol-offset.c` and `review-sol-offset` in this evidence directory.

Independently reran the three real targets with the exact planned `presolving/booleanlowreach/enabled=TRUE`, explicit single-thread settings, and the candidate binary reporting Git hash `be1b1b909f`:

| Instance | Original objective and bound | Nodes | LP iterations |
| --- | --- | --- | --- |
| autocorr_bern20-05 | -416 | 0 | 0 |
| autocorr_bern25-06 | -960 | 0 | 0 |
| autocorr_bern30-08 | -2952 | 0 | 0 |

All show the exact presolver activation message and optimal status.

Independently reran one baseline and one candidate-off solve for each off-check instance, using the recorded commands and nonbinding time limits. All required observables match exactly:

| Instance | Objective | Bound | Nodes | LP iterations |
| --- | --- | --- | --- | --- |
| nvs03 | 16 | 16 | 1 | 13 |
| nvs06 | 1.7703125 | 1.7703125 | 1 | 172 |
| autocorr_bern20-03 | -72 | -72 | 1 | 29 |
| autocorr_bern25-06 | -960 | -3482.16718229765 | 50 | 15064 |

The last case reaches its node limit; the others are optimal. No off solve activates the feature. The author additionally records two repetitions per build. The baseline binary reports `NoGitInfo`; I verified that all **1,411** tracked `src/` files in its configured source snapshot exactly match the frozen baseline commit. The candidate's runtime hash matches the reviewed final commit. `git diff --check` passes and the feature worktree is clean.

## Scope of the approval

The declared prospective cohort includes structural refusals, which is appropriate for measuring admission overhead without selecting by gains. Recognition on transformed Boolean variables can differ from original MINLPLib integer metadata; the real target activations demonstrate that conversion correctly occurs before this presolver. No local timing claim follows from these checks. Source coefficients, reach, symmetry, work, and storage limits intentionally exclude many Boolean models. Performance, full-set correctness investigation, losses, and the final on/off decision remain subject to the protocol decision run.
