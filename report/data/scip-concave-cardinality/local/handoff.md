# Native SCIP concave cardinality handoff

Final clean commit: `dda08aca5abdcdc59a718176babdf4b84dbf26ed`.
Branch: `feat/concave-cardinality`.
Worktree: `/home/sgusev/worktrees/minlp-scip-concave-cardinality`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Exact candidate option: `presolving/concavecardinality/enabled=TRUE`; default false.

The implementation, proof and local qualification are complete. `manifest.json`
and `pr-body.md` contain the reviewable packet. Publication and decision runs
remain with root/coordinator. The user prohibited merging any PR.

The native representation needs two details beyond the Python model: the NL
reader leaves linear objective costs on the integer coordinates while placing
only the nonlinear part behind a carrier, and original integer `[0,1]` variables
become binary during transformation. The proof includes all original objective
costs, retains the raw carrier row separately, and admits the equivalent explicit
integer/binary domains. It requires the complete live objective vector to equal
the original vector after minimization-sense normalization. Other rescalings are
conservatively refused. Negative unit cardinality rows are normalized exactly.

The chord certificate and complete kinetic sweep share the same rank-one
factorization and exact source witness check. Source parsing traverses operands
under zero coefficients/exponents, retains squares, and has term, depth, work
and clock limits. Every native restriction store identified in prior campaign
reviews is refused. The complete source/live model is checked before fixing
only Boolean coordinates. Ordinary SCIP evaluation determines the carrier value
and publishes numerical objective/bound results.

Final qualification:

- Release CTest: all 25 committed contracts pass; `tests-release.log`.
- Exact source/test linked with matching baseline Debug SCIP plus UBSan:
  all 25 pass; `verify-debug.sh`, `tests-debug-ubsan.log`.
- Six actual NL targets activate the exact switch and solve with zero nodes;
  three chord and three kinetic cases. `local-results.json` and
  `local-checks.log` record every outcome.
- Four instances each reproduce across two baseline and two feature-off runs,
  including LP iterations, with one thread, 100 nodes and a nonbinding 600-second
  cap. No local timing claim is made.
- The fresh clean executable reports `GitHash: dda08aca5a`; the final incremental
  build has no compiler warnings. `build-command.json` and
  `build-final-clean.log` record the pinned build.

The broader native census uses actual NL headers without a type filter: 492
inputs have at most 71 declared variables and 33 rows. The matching baseline
reader parses 491, and the exact original-source recognizer finds no match.
`ann_fermentation_tanh` has an unsupported native-reader operator and never
reaches this feature. `source-matches.txt` is empty. The final pre-run `affected.txt` conservatively
contains all 1,609 full-set instances, covering recognition overhead and
potentially reachable normalized structure. It is fixed before outcomes and is
not an activation list; `coverage-superset.txt` preserves the same declaration. No official activation or official-set speed
benefit is claimed. Root owns the final pre-run declaration. The older
135-model metadata census is retained as superseded local evidence. See
`source-census.json`, `nl-header-census.json`, `source-census.jsonl`,
`source_census.c` and `census-candidates.txt`.

The independent GPT review approves this exact SHA in
`review-gpt-6.1-sol.md`: 25 Release contracts, 27 Debug/UBSan cases, 180 additional
complete original-input oracles and 10 offset solves. Reviewer 2 also approves this exact SHA in
`review-independent.md`: 500 independent exhaustive cases, the 25 Debug/UBSan
contracts, six NL activations and 16 fresh off-check solves. Both final reviews
are complete. No feature source edits are planned.

The report should state the conjugate proof, simultaneous-event completeness,
chord endpoint equality, 128-bit bounds, whole-model ownership and the absence
of an official affected instance. The server run is still pending; apply the
protocol's decision rules only to the saved decision data. Do not reuse old
prototype timings or infer improvement from fewer arithmetic operations alone.
