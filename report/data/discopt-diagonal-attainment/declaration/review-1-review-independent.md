Independent Discopt diagonal attainment review

Reviewed commit: `07900a19006e89709ffd7eccab0c4c02db3a2864` in `/home/sgusev/worktrees/minlp-discopt-diagonal`, based on frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewer read the complete new module, solver/tuning/core diff, all new tests, `report-notes.md`, local activation and off-check evidence. Reviewer did not edit feature code.

Final disposition: approved at `546f119c5b118e8566d8afc99c71b0dbf7907106`. DIA-IR-01 below records the initial snapshot defect and is fixed in the final review addendum. No unresolved mathematical, correctness or API-contract blocker remains.

DIA-IR-01 (medium): the early return bypasses explicit engine intent and downstream option validation. `nlp_bb=True` explicitly requests NLP branch-and-bound, but the hook does not guard it. Also, `branching_rule` and `milp_cuts` are bound named arguments rather than entries in `kwargs`; checking `not kwargs` does not protect them. Independent reproduction on the same admissible two-variable source gives `ValueError` with the feature off for `branching_rule='invalid-rule'`, and `optimal/diagonal_attainment` with it on. That is an observable invalid-option/API regression. Preserve validations and route intent by guarding the explicit controls or locating the hook after the applicable checks. Add regression tests that make the recognizer fail if those calls reach it. Author and root were notified immediately.

The full theorem was independently rederived. Write `s_i=log(x_i)` and `H_j(s)=c_j*exp(p_j*log(beta_j)+p_j*s)`. For every finite real p_j, positive beta_j and negative c_j, `H_j''=c_j*p_j^2*exp(...)<=0`. Concavity at the average of the n points `n*s_i` gives `H_j(sum_i s_i)>=sum_i H_j(n*s_i)/n`. The identical univariate terms and constant distribute exactly, proving `F(x)>=sum_i F(x_i,...,x_i)/n>=min_v F(v,...,v)`. Diagonal points lie in the common independent domain and attain its minimum. If one diagonal upper interval is strictly below every other diagonal lower interval, any nonuniform vector includes at least one strictly worse diagonal value in this average; it cannot be another minimizer. This uniqueness proof does not require strict concavity or convexity of the univariate term.

Source admission matches this theorem. The exact type guards, scalar declared integer types, equal effective integer domains, positive bounds, no original rows, no bulk builder, no mutable parameters and no hidden GDP/complementarity/domain bookkeeping protect the product-domain assumption. Syntactic templates erase only the identity of a single variable; exact coefficient/multiplicity/template counters must match across all variables. Full-product recognition counts every model variable once and allows only positive scaling. Negative aggregate coefficients and stored binary64 exponent values are preserved. Partial/repeated products or positive aggregate signs refuse. Every original DAG node is evaluated, including zero-weight operands, so a zero multiplier cannot erase an undefined logarithm/division domain. Univariate domain checks on every diagonal value cover every per-coordinate value admitted in a nonuniform point. Aggregate products stay positive over the whole source box.

Arithmetic review found proper directed enclosure ownership. Decimal.from_float retains the exact binary64 literal; 0.2 is not silently replaced by1/5. Directed addition/multiplication/division enclose all interval endpoints, and denominator intervals containing zero refuse. Integer powers use interval repeated squaring/reciprocal; noninteger powers use enclosed log, multiplication and exp. The Python3.12 documented exp/ln contracts give nearest-even correctly rounded results, and next_minus/next_plus enclose the mathematical result at each monotone endpoint. Outward float conversion compares the exact Decimal value of the rounded float and steps only in the required direction. Context-independent copy_negate avoids ambient-context negation. Primitive/node/domain/exponent/bit/work caps and deadline checks are conservative refusals, not partial bound publication. These are cooperative bounds, not a preemptive wall-time guarantee. Documentation checked: [Python3.12 decimal reference](https://docs.python.org/3.12/library/decimal.html), exp, ln, from_float and next_minus/next_plus.

Publication retains the original minimization sense; maximization sources refuse. The witness is an exactly represented integer coordinate, the upper endpoint encloses its objective and the lower endpoint bounds the entire source box by the reduction. The solver applies the caller's actual gap predicate before returning and uses the agreed `exact_search` provenance. The ordinary original-model final point/objective guard still runs. Full source preservation and lack of post-proof mutation matter: this implementation does not add fixings or replace the objective. Callback, explicit solver, decomposition and backend exclusions are present; DIA-IR-01 identifies the missing named-control guards.

Actual independent verification:

- `env PYTHONPATH=python OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RAYON_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_diagonal_attainment.py`:16 passed in0.89s; existing unknown-timeout pytest-config warning.
- Independently written exhaustive rational oracle over150 reproducibly generated polynomial/rational sources: n2or3, domains1..2/3/4, varied identical linear/quadratic/quartic unary terms, negative scaled product powers p∈{-2,-1,0,1,2,3}.149 accepted proofs had exactly one full-box minimizer equal to the returned diagonal and outward binary64 intervals containing the independent Fraction optimum;1 source safely refused. This checker enumerated the whole original box and did not use the production proof to compute its reference optimum.
- `git diff --check`: passed.
- Independent named-control reproduction confirmed DIA-IR-01 as stated above. It changed no repository file.
- Author-produced local records were inspected, not rerun: nvs09 activates on both repetitions with objective−43.1343369180353, bound−43.13433691803531,0nodes; four repeated disabled-arm baseline/candidate comparisons agree in status/objective/bound/nodes. Those records support local activation/equivalence, not timing claims.

No new tests mirroring the implementation are requested. The missing validation case is an observable public option contract. Small-box brute force and the stored exponent counterexample provide distinct mathematical confidence. The source remains intentionally narrow; no constrained diagonal theorem or general algebraic recognition is claimed.

Reviewed file SHA-256 identities at07900a19:

| File | SHA-256 |
| --- | --- |
| `python/discopt/_relax/diagonal_attainment.py` | `83d25fe499c6ce8528baabf64433120e999eb4f048285b6b25734582823c9393` |
| `python/discopt/modeling/core.py` | `1ae976eac026d34800f3d04e589d3dc383f70e57c150098690be88d782c05199` |
| `python/discopt/solver.py` | `6984471872e39f43fc3520230e718d0353d0d4bedb12e8bacf8f761f74ecc49a` |
| `python/discopt/solver_tuning.py` | `d66b290d3b3f25ed6ab1837df0dc51f90e0618992b09aa6e50781fb805590429` |
| `python/tests/test_diagonal_attainment.py` | `fac9b3914b1a61e07445af332adf25959cb81bf94a547485a75d04cb9f7038c1` |

Initial disposition at07900a19: request correction for DIA-IR-01; mathematical derivation and admitted numerical/source proof accepted. See final signoff below.

Final review addendum — approved `146bae99cd113ae895cbc9ce1e2bcbd9086bc037`

The final commit is clean and was reviewed against07900a19. DIA-IR-01 is fixed: the hook now follows solver/backend/callback-contract validation, declines explicit NLP-BB and named MILP search controls, and retains option errors. Added tests cover invalid branching rules, invalid environment backend selection, explicit NLP-BB and presolve controls. The helper's source product traversal now memoizes variable-support sets, refuses intersecting supports immediately and polls the deadline; this fixes the other reviewer's shared-DAG exponential-work finding. The new tuning field is keyword-only, preserving existing positional constructor slots. The0.1-second discretionary allowance now passes through the existing role-2 deadline helper, preserving deterministic-mode fixed-work semantics while retaining the complete-solve deadline. The role-1 deadline is set immediately before the optional route, so its deterministic return is a finite deadline in this call.

Independent final verification reran all21new module tests successfully in0.82s and rechecked the source diff. The author's separate22-test receipt includes one existing bound-source-vocabulary contract, not22new tests. A standard-library comparison independently joined all8updated off-check records on instance/repetition and confirmed exact equality in status, objective, bound and nodes. The same nvs09 activation remains documented. The mathematical/source/interval findings above still apply. There is no outstanding requested code change.

Final SHA-256 identities:

| File | SHA-256 |
| --- | --- |
| `python/discopt/_relax/diagonal_attainment.py` | `402515c1c72faeb5b6cbd7505f4608af2d54c0d308730cd9f200a4c9be03cb36` |
| `python/discopt/modeling/core.py` | `1ae976eac026d34800f3d04e589d3dc383f70e57c150098690be88d782c05199` |
| `python/discopt/solver.py` | `341c5ea9e1ee775dee84b0ee6be489c394716175d357503b2dc26ff1f5b339b0` |
| `python/discopt/solver_tuning.py` | `51fcd510b72f5393a6bef1e1113486f155fd060dafaa0334d9e81a4e13cf4ec2` |
| `python/tests/test_diagonal_attainment.py` | `579b771f45ff17625471e4a796bdae8d339f9c70b0a9d6344f8cfb02cdb48efa` |

This signoff is a local implementation and mathematics review before server measurement. It makes no performance decision and does not approve future source changes without review.

Formatting successor approved: `04c31c33bd46e02eeb6eb5b99776aaa851cb8205`. Reviewer independently compared Python AST dumps of solver.py between146bae99 and04c31c33 with source-location attributes removed; they are identical. The only changed file is solver.py, and its diff is formatter whitespace/line wrapping. The worktree is clean. The prior exact semantic signoff carries to this formatting-only final commit; no test rerun is necessary for identical ASTs.

Final public-bound-range successor approved: `546f119c5b118e8566d8afc99c71b0dbf7907106`. Author identified that SolveResult strips bounds in the shared public infinity-sentinel range. Reviewer read both912116ee and546f119c, caught that checking the range before outward nextafter could still round into the sentinel, and verified the correction places the check after outward rounding. The shared BOUND_INF constant is used. Positive and negative original-model threshold regressions preserve the source arithmetic and both safely refuse; reviewer independently ran those2cases successfully, plus the large-offset case successfully. These changes only narrow publication admission and add tests. There is no remaining blocker; final code/math approval binds546f119c. The author's final25-test receipt comprises24new tests and1existing provenance contract.
