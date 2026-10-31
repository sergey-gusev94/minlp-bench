Adds an optional exact root certificate for sparse determinant and weighted
permutation objectives on Boolean matrices of order 4–6. A source count row proves
a global determinant/permanent bound; resource-aware assignment matching proposes
an original feasible point attaining it. Complete source and point checks grant
optimality. A failed or unfinished search falls back to ordinary solving. The
default is off.

- Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- Branch: `feat/matching-certificate`, created from that baseline.
- Candidate: `1b79181049233acf46875e594eec0bf60dfce34c`.
- Exact planned `cand_opts`: `DISCOPT_MATCHING_CERTIFICATE=1`.

The source has r² full-domain Boolean columns and at most one continuous objective
carrier, at most 16 scalar algebraic rows, and an original signed full-count row
giving at most r+5 matrix ones. Recovery verifies a complete grid/permutation
polynomial identity, including literal complements and every coefficient. The
determinant and permanent bounds use separate finite kernel tables. The search
uses subset/parity/two-resource matching rather than enumerating the Boolean box.
All original rows, domains, bounds and objective are checked exactly; publication
also requires exact binary64 point representation, the independent original
numerical checker, unchanged source, outward result conversion and the requested
gap. No partial bound or infeasibility result is published. Proof/source/arithmetic
limits refuse safely. Explicit NLP/sub-NLP backends and options, initial solutions, warm starts,
disabled presolve, explicit engines, callbacks and validated selectors retain
their existing routes; a disabled switch imports no feature module.

Local validation commands, run from the candidate worktree:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_matching_certificate.py -q
ruff check python/discopt/solvers/matching_certificate.py python/tests/test_matching_certificate.py python/discopt/solver.py python/discopt/modeling/core.py
ruff format --check python/discopt/solvers/matching_certificate.py python/tests/test_matching_certificate.py
git diff --check
```

All 43 cases pass, including exhaustive independent verification of 21,700 sparse
cycle kernels,240 random matching comparisons against exhaustive column
permutations, an original constrained Boolean-grid oracle, determinant/permanent
and arbitrary weighted coefficients, exact-count padding, complements, finite
carriers, max sense, source/domain refusals, shared DAGs and public-route checks.
Ruff and diff checks pass. The local pytest environment emits a timeout-plugin
configuration warning.

Actual NL activation uses five freshly constructed files preserved with the
campaign evidence, with no instance-name recognition in the solver:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/matching-certificate/discopt/local_checks.py generate
DISCOPT_MATCHING_CERTIFICATE=1 DISCOPT_MILP_CONCURRENT_CROSS=0 PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/matching-certificate/discopt/local_checks.py activation
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/matching-certificate/discopt/local_checks.py offcheck
```

All five NL targets activate under the exact planned option and solve optimally
with valid certified bounds and zero B&B nodes. They cover determinant orders 4–6,
two resources, exact count, complements and permanent objectives. The switch-off
check solves nvs03,nvs04,gear twice per baseline and candidate using deterministic
mode, `DISCOPT_MILP_CONCURRENT_CROSS=0`, threads=1, node limit 3 and a nonbinding
600-second limit. Status, objective, bound and nodes match exactly within and
between builds. These are local correctness and activation checks, not speed
measurements.

The prospective affected subset is all nine pinned MINLPLib full-set models with
metadata binary+integer count in {16,25,36}, zero or one other variable and 1–16
constraints. This structural superset is independent of solve outcomes and
includes recognition refusals; its full list is `matching-certificate/discopt/affected.txt`.
The subsequent local proof census safely refused all nine, so no public
certificate improvement is claimed. The complete decision comparison remains
necessary to measure recognition overhead and other side effects. Constructed
activation does not establish a public-set speed gain.

The mathematical derivation and local evidence are in the campaign packet
`matching-certificate/discopt/`. Two independent whole-code and mathematical reviews, including GPT gpt-6.1-sol, approved exact final commit `1b79181049233acf46875e594eec0bf60dfce34c`. Receipts are `review-gpt-6.1-sol.md` and `review-independent.md` in the packet. No decision run or performance/default decision is
claimed. The expected protocol run uses solver=discopt, candidate=feat/matching-certificate,
base=baseline,set=full,time_limit=60,cand_opts=DISCOPT_MATCHING_CERTIFICATE=1,
all other defaults and no fresh_base.

Keep this pull request unmerged, as requested by the user.

