# Independent DISCOPT code and mathematics review

Reviewed candidate: `2c4d7c3d83949621a95a27d0ed74a74a676c83a2`.
Tested production/test revision: `b7a8cb3dfd1d49c6ab33074c887a6dd61eb250d4`.
Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Initial review candidate: `3ce11d46637011bbc6aa2019b42f205a06137026`.
Reviewer: the independent reviewer assigned to the GPT gpt-6.1-sol slot.

Code-review verdict: approve the corrected frozen candidate. No unresolved
correctness or resource-contract defect found. This is code-review approval
only; it does not authorize a server run, publication, PR, merge or default flip.

I rebound this approval to the final SHA after reading its complete delta from
the tested revision: only six lines of docs/dev/reflection-rescue.md changed.
The wording now distinguishes charged zeta/transition entries from separately
bounded zeroing, packing and setup. That is accurate. All production and test
source blobs are unchanged, so the executed checks below remain applicable;
I did not claim a new execution on the documentation-only successor.

I read the campaign PROTOCOL.md, supplied global AGENTS instructions, solver
CLAUDE.md, complete feature diff, all new source and tests, integration and
result-provenance changes, and the derivation in docs/dev/reflection-rescue.md.
I did not author or modify feature code, copy an older implementation into it,
start a server/full benchmark run, or take a repository publication action.

The scaled Fourier expansion is correct. The nonzero Fourier supports define
the complete translation stabilizer, and the elimination/back-substitution
constructs its full binary nullspace. The explicit character-equation replay
adds a useful independent invariant. A full-rank restriction to d coordinates
gives exactly one zero-pivot representative per orbit. Deleting pivot monomials
therefore constructs a valid complete section without assuming that objective
symmetry preserves arbitrary side rows. Side rows are correctly refused except
for the single proved objective carrier relation.

I checked the carrier normalization for both objective senses, both unit
objective signs, both unit row signs, and equality/inequality directions.
Binding carrier reconstruction and exact original row/objective checks match
the derived bound. Binary idempotence is used only after full original domains
and ownership are established. Every accepted operation is total on those
domains; unsupported operands are audited before cancellation, multiplication
by zero or a zero power can erase them.

The window recurrence covers every predecessor and new bit, charges each source
term at its largest coordinate, and forgets only coordinates absent from future
terms. Packed traceback reverses those same transitions. The strict absolute
source mass below 2^30 bounds zeta entries and compatible partial sums; the
transition adds disjoint old/new source terms, so signed int32 addition cannot
overflow. Fourier arithmetic uses unbounded integers. Parsed rational and
publication arithmetic have explicit bit caps.

The DP payload forecast covers the simultaneous current, stage and following
cost arrays, Boolean choices and all packed records, including the newly packed
record while choices still exist. The NumPy operations use out arrays and
views; no unaccounted full-sized arithmetic result is apparent. The 160 MiB cap
is correctly described as DP payload, not process RSS. Source storage, pivot
work, search work and cooperative deadline checks are bounded separately. A
refusal supplies no result or partial bound and does not mutate the source.

I checked selector/callback validation placement, named-option admission after
argument consumption, explicit tuning handling, final whole-source recapture,
output representation checks, and `exact_search` provenance through SolveResult.
The switch-off hook performs only its switch read. The corrected delta closes
the other reviewer's malformed unary/sense, scalar-sum and explicit-option
findings. I verified those corrections with separate source/API probes. The
initial frozen candidate is not the approved revision.

Executed locally on the corrected clean production SHA b7a8cb3, using the frozen baseline
extension with candidate Python sources:

```
PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-reflection-rescue/python \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest python/tests/test_reflection_rescue.py -q
```

Result: 44 passed. The environment reports an unavailable pytest timeout
configuration plugin; no test failed or skipped as a result.

The adjacent `review-sol-oracles.py` asserts the imported module path, exact
candidate HEAD and clean status before executing. Its saved log records 404
independent comparisons: 234 arbitrary window polynomials checked against all
original assignments, 104 full stabilizer/section cases with one through three
reflection dimensions checked against original truth tables, 32 binding carrier
cases, 16 nonbinding carrier refusals, 10 erased-operand refusals, exact source
capture, int32 mass boundaries, kernel refusals and memory refusal before table
allocation. The same 404 comparisons also passed on the initial clean SHA.

`review-sol-boundaries.py` and its log record nine further executed checks on
the corrected SHA: unsupported unary and invalid objective sense refuse, scalar
explicit sums work, five consumed named controls reach ordinary dispatch, and
a partial-search work refusal leaves original source identities intact.

I also ran `python/tests/test_1244_bound_valid.py` locally: 15 passed. The
author's saved public actual-NL activation records -55288 with equal primal and
dual values, zero nodes, reach 24, payload 119537664 and valid exact-search
provenance. The saved off-check reports 16 identical records across repeated
baseline/candidate runs. I inspected those records and commands; they are
author evidence, not additional independently executed benchmark runs. The
structural census identifies its six admitted sources without a DP solve or
gain-based selection.

The remaining protocol work is qualification of this exact candidate with the
required broader checks and the separately authorized decision procedure.
Nothing in these local checks establishes a performance benefit or guarantees
hard preemption during a single in-flight NumPy operation.
