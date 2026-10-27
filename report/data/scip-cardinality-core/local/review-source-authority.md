# Independent source-authority and exact-kernel review

Reviewed final commit: `f16c99e1a160f4fdf04f6318dd9b70032cb8b5c6` in `/home/sgusev/worktrees/minlp-scip-cardinality-core`, against baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The previous `f12aceea` acceptance was superseded by the retained inactive-owner defect below. The complete implementation review at that revision and complete corrective delta review together bind the final commit.

Reviewer: `/root/scope_exclusions`. The final worktree was clean. This review found no unresolved correctness or contract issue at this commit. It is a code and derivation review, not authorization to publish, run the server campaign, change defaults, or merge.

## What was reviewed

I read the complete kernel, native producer, registration/build changes, tests, `manifest.json`, and `math-design.md`. I checked the fixed-cardinality identity, residual vertex-cover search, core enumeration and outside-score minimization; the exact dyadic arithmetic and its integer bounds; original/current source equivalence; objective sense, ranged-row side and carrier projection; live source authority; hidden restrictions; refusal and cancellation paths; incumbent and bound publication; and the disabled path.

The identity is correct with the implementation's convention that `q[i][j]` is the coefficient of one unordered pair. For every potential vector, the adjusted linear and residual terms reproduce twice the original objective on the exact cardinality slice. A vertex cover removes all outside-outside residual edges, so selecting the required number of smallest outside scores solves each complete core assignment. Complete enumeration, original-polynomial replay and parity verification establish the returned optimum. The clean-triple argument is correct after the small-dimension explanation was corrected; its bounded search is an admission mechanism, not a completeness promise.

The carrier direction and selected ranged-row side give a valid bound for every feasible source point. The adapter publishes a carrier bound and a checked incumbent, rather than fixing the original binary variables. The original objective offset remains SCIP's responsibility. Exact coefficient normalization makes the admitted final carrier exactly representable, and the final value is also checked against SCIP's infinity sentinel.

## Findings resolved during review

The earlier producer accepted an active but disabled current cardinality row. A legal redundant-row probe reproduced that source-authority gap. The final producer requires the current rows to be active and enabled, and both original and current rows to be checked, enforced, static and nondeleted. It still handles the normal inactive original rows after transformation correctly. In the same probe the final producer made no carrier-bound change.

The final source also refuses clique, implication, variable-bound and domain-hole restrictions that are not represented by the two admitted rows. This matters because a source-slice optimum and a general solution check do not establish feasibility with respect to every hidden table. I independently exercised a hidden-clique restriction and verified refusal with the ordinary solver returning the restricted optimum.

A later cross-feature probe established a further wrong-answer defect in `f12aceea`: a transformed-only continuous owner with box `[0,1]`, multiaggregated as `y=x0+x1`, remains outside the original and active inventories. The original and active counts and rows still match, but the retained owner excludes the unrestricted winner. The old producer submitted objective -11 although the restricted optimum is -6. Its point checker did not reconstruct this owner's value reliably. The final corrective commit refuses `SCIPgetNFixedVars(scip)!=0` before doing source work. I inspected the native getter and inactive problem-variable storage contract, independently enumerated the unrestricted/restricted minima, and reran the legal public-API probe against the corrected feature library under UBSan. Both switch arms now leave primal and dual endpoints unset, submit no incumbent and make zero feature-bound changes. The committed regression also passes. This is a concrete admission defect and correction, not a hypothetical source mutation during a callback.

The final revision checks SCIP-infinite cardinality sides and carrier values, validates the complete matrix shape before symmetric indexing, and cooperates with stop requests in the extractor, kernel and publication path. The source and arithmetic caps remain deterministic refusal guards, rather than a hard wall-clock limit. The final C++11 correction preserves the existing build contract.

## Independent checks

I extracted the exact final source into `review-final-source/`, compiled my independent probes with C++11 and UBSan, and ran:

- `review-core-final`: 168 exact optimum comparisons against 58,428 original binary assignments, including signed arbitrary small quadratics and larger weak-sum quadratics with nonprefix residual supports; also 200,000 checked-arithmetic comparisons against `__int128`. All passed.
- `review-native-final`, then `review-native-f16` rebuilt against frozen final corrective source: 32 actual SCIP model comparisons against an exhaustive original-model oracle. These cover both objective senses, both unit carrier objective signs, both carrier-row signs, four boundary/interior cardinalities, dyadic signed coefficients, ranged sides, and a nonzero objective offset. All passed and activated at the final commit.
- The same native executable checked the legally disabled redundant current row and an additional hidden-clique fixture. Both refused producer bound publication and returned the independent restricted optimum. The last log line calls both cases “disabled-row probe”; one is the clique case. The individual checks are in `review-native.cpp`.
- Both canonical CTest targets passed independently again at final `f16c99e1`: `unittest-presol-cardinalitycore` and `unittest-presol-cardinalitycore_core`, 4.62 seconds total, including the added inactive-owner regression. The final HEAD was rechecked and remained clean.
- `git diff --check f12aceea426ac2b22324efa4c7a6876364b3c8bc HEAD` passed. The exact kernel header is unchanged by this corrective delta, so the 168-optimum and 200,000-arithmetic-check receipt remains applicable without being described as a new execution.

The independent source files and logs are `review-core.cpp`, `review-core-final.log`, `review-native.cpp`, `review-native-f16.log`, and `review-owner-source-authority.log` in this directory. The latter reruns the author's separate public-API owner fixture; it is not relabeled as reviewer-authored. The final frozen production files have SHA-256 `ebb33aff029c41132e61acddf8706ffc67748ff0b0f416b66acbe4fa420fc6a9` for `presol_cardinalitycore.cpp` and `84499dd13967583fbe311b9342bd1a03bfa44e0fe39b4888c1107601fd7d0240` for `cardinalitycore_internal.hpp`.

## Limits of this conclusion

This is a deliberately bounded exact finite method. Unsupported coefficients, source mutations, extra restrictions and incomplete work are refusals. The obvious official candidate `cardqp_iqp` is refused by the exact coefficient bound. Constructed activation and oracle tests support correctness; they establish no official solver-speed gain. The feature remains disabled by default. Integration with the other feature branches and the protocol's server performance decision remain separate work.
