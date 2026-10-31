# Discopt concave-cardinality local handoff

Final candidate: `efc711c59354eaa56cc56eb9a3890396a82bd999`, branch `feat/concave-cardinality`, frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. The worktree is clean. No native code or dependency change. No push, PR, workflow dispatch, default flip or merge was performed.

The full recognition contract and freshly derived chord/conjugate/kinetic proofs are in `docs/dev/concave-cardinality.md`. Switch: `DISCOPT_CONCAVE_CARDINALITY=1`, default off. The disabled path only reads the switch. The hook follows existing selector/callback validation and precedes declared-box tightening. Callbacks, explicit alternative engine routes, engine option dictionaries and warm starts keep ordinary dispatch.

Focused validation from the candidate worktree:

```sh
env PYTHONPATH=python DISCOPT_MILP_CONCURRENT_CROSS=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_concave_cardinality.py python/tests/test_1244_bound_valid.py -k 'concave_cardinality or bound_source'
```

Result: **45 passed, 63 deselected**, with only the missing pytest-timeout configuration plugin warning. This includes 44 feature tests, 45 complete-model exhaustive oracle cases, and a separate interval-sorting oracle for simultaneous crossings and identical lines. Further checks cover signed and dyadic weights, min/max, count endpoints and intervals, hidden source domains, builder and parameter refusal, exhausted-budget no-publication, intermediate rational growth, callback/route ownership and default-off behavior. `ruff check` of both new Python files and `git diff --check` pass.

Actual NL qualification commands:

```sh
python3 /home/sgusev/work/minlp-campaign/concave-cardinality/discopt/local_checks.py activation
python3 /home/sgusev/work/minlp-campaign/concave-cardinality/discopt/local_checks.py offcheck
```

The driver launches the exact worker with the frozen-baseline Python executable, candidate source through PYTHONPATH, deterministic mode, cross-concurrency disabled and all numerical thread variables set to one. Each solve uses 600 seconds, 20 nodes and one thread. ON uses exactly `DISCOPT_CONCAVE_CARDINALITY=1`; OFF uses zero.

Six constructed NL targets certify optimality at zero nodes. Small min/max/count-range optima are exhaustively checked. `rank3-fallback` exercises a failed chord followed by a complete three-event sweep. `rank70` attains the chord bound at objective -41427. `rank70-sweep` requires the kinetic path and certifies -35000483; `rank70-sweep-proof.json` independently proves its unique winner by comparing a strict linear-cost separation with the entire possible squared-weight improvement. Inputs and hashes are retained in `activation.json`. These checks make no timing claim and establish no official MINLPLib activation.

The repeated off-check compares `rank4-min`, `nvs01`, `nvs02` and `ex4_1_1`: two baseline and two candidate-OFF solves each. Every status, objective, bound, node count and route matches exactly, including same-build repeats. The 600-second time limit does not bind. Existing batching returns 31 nodes on `nvs02` despite a 20-node request in every arm.

Activation and off-checks were repeated at final reviewed commit `efc711c59354eaa56cc56eb9a3890396a82bd999`. The public result normalizer's sentinel policy is respected: exact optima at or beyond its absolute threshold decline before publication, and five boundary controls pass.

`source-census.json` screens all 1,609 actual NL headers without a type filter. Of 290 dimension-eligible files, none passes exact source recognition; no census budget was exhausted. The source-match list `source-affected.txt` is empty. Pre-run `affected.txt` conservatively contains all 1,609 full-set instances, covering recognition overhead and potentially reachable normalized structure. This is fixed independently of outcomes and is not an activation list.

Both final independent reviews approve this exact commit: `review-gpt-6.1-sol.md` and `review-independent.md`. Their additional exact-kernel, source-model, large-interval and public-NL checks are retained separately from author validation. The three-page `report-preview.pdf` compiles from `chapter-draft.tex` without warnings or overfull boxes. Its wrapper adds the AMS mathematics packages needed by this chapter.

The PR, protocol decision run, correctness/loss investigation and integrated final report remain pending. The publication manifest stays `ready:false` for root authorization. The switch remains off and the user forbids merging the PR. This handoff authorizes no remote action.
