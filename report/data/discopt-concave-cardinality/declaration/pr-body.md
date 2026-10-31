Add optional exact presolve for a complete Boolean cardinality model whose canonical minimized objective is a linear term minus a positive multiple of one squared linear form. It first checks whether a cheap affine chord bound is attained. Otherwise a complete exact kinetic line-order sweep finds an optimal binary witness. Every source row and the source objective are checked exactly before returning a certified result.

Branch `feat/concave-cardinality` was created from frozen discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Candidate: `efc711c59354eaa56cc56eb9a3890396a82bd999`. Target: `main`. Enable with `DISCOPT_CONCAVE_CARDINALITY=1`; the default remains off. No native code or dependency changes.

The recognized source has at most 70 scalar full-domain Boolean variables and eight full, unweighted linear cardinality rows defining an allowed count interval. The entire normalized objective must reconstruct exactly as `constant + a'x - A*(t'x)^2`, with `A > 0`. Signed weights, identical lines, simultaneous crossings, count endpoints and sign-normalized maximization are handled. Extra rows, builder payloads, foreign variables, unsupported or hidden domains, and exhausted work/bit/time limits decline without changing the model. Alternative engines, callbacks, explicit engine options and warm starts retain ordinary dispatch. The disabled path only reads its switch.

The conjugate identity reduces each fixed-count linearized problem to its smallest affine scores. All rational pair crossings are grouped exactly; simultaneous connected score blocks are checked and reordered together. Only affected prefixes are updated, for `O(n^2 log n)` arithmetic work plus rational bit cost. The full proof, source admission rule, caps, chord attainment condition and breakpoint/tie argument are in `docs/dev/concave-cardinality.md`. A partial sweep cannot certify optimality. Equal primal/dual endpoints are published only when the exact source optimum is binary64-representable and its absolute value is below the public certificate threshold `1e29`, with bound provenance `exact_search`.

Validation:

```sh
env PYTHONPATH=python DISCOPT_MILP_CONCURRENT_CROSS=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_concave_cardinality.py python/tests/test_1244_bound_valid.py -k 'concave_cardinality or bound_source'
```

**45 passed, 63 deselected.** The only warning is the unavailable pytest-timeout configuration plugin. Tests include 45 complete-model exhaustive oracle cases and a separate full interval-sorting oracle; signed/dyadic and degenerate data; min/max/count endpoints; chord attainment and kinetic fallback; full source domains; builder/parameter refusal; intermediate rational-growth and deadline/work limits; callbacks, options and default-off behavior. New-file lint and `git diff --check` pass.

Exact planned option activation and repeated off-checks:

```sh
python3 /home/sgusev/work/minlp-campaign/concave-cardinality/discopt/local_checks.py activation
python3 /home/sgusev/work/minlp-campaign/concave-cardinality/discopt/local_checks.py offcheck
```

The driver sets `DISCOPT_CONCAVE_CARDINALITY=1` exactly for ON, uses the frozen-baseline environment with unchanged Rust code, and runs imported NL files through `Model.solve`. Six constructed targets certify at zero nodes, covering both chord and kinetic paths. The 70-variable chord and kinetic targets have objectives -41427 and -35000483; the latter also has an independent strict-dominance witness proof. No official MINLPLib activation is claimed.

For `rank4-min`, `nvs01`, `nvs02` and `ex4_1_1`, two baseline and two candidate-OFF runs each match exactly in status, objective, bound, nodes and route. Settings are deterministic mode, `DISCOPT_MILP_CONCURRENT_CROSS=0`, one thread, 20 nodes and a nonbinding 600-second time limit; numerical-library threads are also one. The existing batched limit reports 31 nodes on `nvs02` in every arm. **Local runs support no timing claim.** Activation and off-checks were repeated at final reviewed commit `efc711c59354eaa56cc56eb9a3890396a82bd999` after the public sentinel-range correction.

Pre-run structural declaration: the complete source contract stated above, within its fixed caps and route restrictions. All 1,609 actual NL headers were screened without a type filter; 290 files meet the 1..70-column and 1..8-row dimensions and none passes exact recognition. No census budget was exhausted. The empty `source-affected.txt` records those source matches. The pre-run `affected.txt` conservatively contains all 1,609 full-set instances, covering recognition overhead and any potential normalization route. It is fixed before outcomes and is not an activation list. Historical R208 timings supplied motivation only and are not current-protocol measurements.

Two independent final whole-code/mathematical reviews approve `efc711c59354eaa56cc56eb9a3890396a82bd999`: GPT gpt-6.1-sol (`/home/sgusev/work/minlp-campaign/concave-cardinality/discopt/review-gpt-6.1-sol.md`) and the second independent reviewer (`/home/sgusev/work/minlp-campaign/concave-cardinality/discopt/review-independent.md`). No decision run or performance recommendation is recorded yet. A protocol run would use `solver=discopt`, this reviewed branch/commit, `base=baseline` at the frozen commit above, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_CONCAVE_CARDINALITY=1`, and all other inputs at defaults; no `base_opts` or `fresh_base`. Baseline self-comparison: run 40441271447. The review packet is in `/home/sgusev/work/minlp-campaign/concave-cardinality/discopt`. Keep the switch off and the PR unmerged, as requested by the user.

