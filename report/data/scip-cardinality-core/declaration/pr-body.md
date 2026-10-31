Solve a binary quadratic objective on one fixed-cardinality slice by an exact weak-sum decomposition and a bounded residual vertex cover. For each core assignment, choose the remaining variables by exact sorting. Publish only a checked incumbent and the justified objective-carrier bound; leave the default off.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Branch: `feat/cardinality-core`.
Candidate commit: `f16c99e1a160f4fdf04f6318dd9b70032cb8b5c6`.
Candidate options: `presolving/cardinalitycore/enabled=TRUE` (default `FALSE`).

The original model must have 2–120 binary domains, one equal-coefficient cardinality equality, and one quadratic epigraph/hypograph row with a sole unit continuous objective carrier. The implementation compares complete original/current variable and constraint ownership, sides, cardinality, objective, and exact canonical coefficients. It refuses pricing, Benders, reoptimization, mutable/advisory/disabled rows, and hidden clique, implication, variable-bound or domain-hole tables, and all retained fixed or aggregated variable owners, including transformed-only auxiliaries. It cooperates with native stop requests during extraction and kernel work, frees cancelled witnesses, and checks again before bound publication. All coefficient handling is exact within bounded dyadic and checked-int64 limits; unsupported precision refuses. It never fixes individual binary variables.

The retained-owner audit found that an earlier presolver could add a bounded auxiliary and multiaggregate it into two original binaries. Original/active counts then still agree, while the inactive auxiliary retains a restriction that excludes the source winner. The final guard requires `SCIPgetNFixedVars(scip)==0`; the public regression reproduces the unrestricted minimum -11 versus retained-owner minimum -6 and requires neither a bound nor an incumbent from this shortcut.

Local validation:

- Matching native-library CTest: both targets passed, containing 5 core and 3 integration test functions. Coverage includes 1,260 independent exhaustive fixed-cardinality comparisons, nonprefix residual cores, 120-variable ties and a star requiring one cover vertex, arithmetic refusal, both objective senses, dyadic coefficients, +7 objective offset, excluded carrier bounds, extra original/transformed rows, public `SCIPsetConstantExprSum` mutation of the attached transformed expression, unsupported operators, immediate/mid-computation cancellation, malformed later matrix rows, checked/enforced source admission, legal disabled-current-row refusal, hidden clique/implication tables, native interruption, and a transformed-only bounded auxiliary that remains in inactive owner storage after multiaggregation.
- `python3 /home/sgusev/work/minlp-campaign/cardinality-core/scip/local-checks.py`: three constructed native NL models activate with the exact candidate option and solve at zero nodes with matching exact bounds/objectives 2, 4.5 and -2. These are activation checks, not timing comparisons.
- Disabled-feature check: `nvs03`, `nvs06`, `autocorr_bern20-03` and `cardqp_iqp` match baseline exactly in status, objective, bound, nodes and LP iterations, twice per build. Settings: `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=3`, nonbinding `limits/time=3600`; BLAS/OMP/MKL/BLIS threads=1.
- Full build and `git diff --check` passed. Production plugin also compiles with `-std=c++11`; same-standard standalone core tests pass, preserving no-Boost Makefile builds.

Declared affected cohort before the decision run: `cardqp_iqp`, the official pure-binary fixed-cardinality quadratic-objective model, retained even if a bounded guard refuses it. The local run does refuse its coefficient precision (`dyadic numerator limit`), so no official gain is claimed. Full-set results must assess overhead and any additional matches. The constructed examples justify testing the mechanism, not extrapolating a MINLPLib speedup.

The earlier two approvals were withdrawn after the retained-owner audit. Both independent reviewers, including gpt-6.1-sol, accepted the final correction after matching-library test and public-probe reruns. Full decision-run results remain pending. No merge is requested or authorized by this PR.

