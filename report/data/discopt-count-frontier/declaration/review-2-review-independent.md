# Independent whole-feature review: discopt count frontier

Final reviewed commit: `10e73b336cc44b802d879c5f1f8251b974dcb3fc`.
Previously reviewed commit: `2802e00657a78e1db67e88f3222269bcc0b07f96` (superseded by the allocation fixes below).
Initial source reviewed: `02ea679032947bd0cce7760a948fc817676da510`.
Reviewer: `/root/grid_counts`, independent of the implementation and its mathematics.
Verdict: **APPROVED** at the final commit. No unresolved required change.

## Mathematics and complete source

I read the complete new parser, exact kernel and solve integration; the committed test suite; the full derivation; and the local activation/off-check/cohort packet. The natural-order frontier recurrence is sound. A monomial is charged only at its last variable; every earlier member of that monomial remains in the entering frontier. For each frontier assignment and complete introduced resource total, retaining the least charged objective is sufficient because all future objective terms depend on the retained frontier only. A forgotten bit's resource contribution remains in the total. Appending the new bit adds its weight exactly once. The final empty frontier and final-only resource interval filtering therefore give the exact constrained optimum, including signed prefixes that leave and return to the final interval.

Each improved cell copies an attaining packed prefix witness and sets the new bit. The induction preserves both its exact cost and its resource sum; final polynomial/resource replay checks both independently. Ties need no uniqueness claim. Unreachable cells use a distinct sentinel, and the bounded absolute coefficient sum keeps every finite table cost safely within the signed integer and exact binary64 range. Bit63, the full64-bit witness, arbitrary zero weights, signed primitive rows and inward integer ceiling/floor normalization were checked. Proportional resource sides must canonicalize to the same primitive vector.

The optional carrier is genuinely free, has unit objective coefficient and exactly one unit-coefficient owning row with the correct binding orientation. Its reconstruction and minimization/maximization signs are correct. The original resource remains in the optimization itself; this is not a post-check of an unconstrained optimum. Every original row is replayed exactly, and the complete point/objective must pass original `verify_point` before exact publication. Empty/incomplete/unsupported computations publish no optimum, infeasibility, or partial bound. No model edits occur.

The scalar-source parser uses exact integer literals, eager child auditing, active-node cycle detection, bounded per-node polynomial caches, and exact class checks. Zero factors or powers do not erase unsupported domain expressions. The reviewed corrective commits enforce cache limits at each extraction boundary and require an owned, unchanged variable layout before an array-index or array-sum allocation. The final route gates preserve explicit solver controls and later validation rather than silently taking this early exact route. No positional tuning fields were added, and the off path reads only its switch before ordinary solving.

I inspected all changes from the initial to the final commit, including the added adversarial foreign-base allocation and option/validation regressions. The final cap accounting, pre-allocation DP plan, checked source arithmetic and cooperative deadline tests were reviewed. No new resource or publication defect was found.

## Independent verification

From `/home/sgusev/worktrees/minlp-discopt-count-frontier`:

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
 -m pytest -q python/tests/test_count_frontier.py
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
 /home/sgusev/work/minlp-campaign/count-frontier/review-grid-counts/python_oracle.py
```

Final targeted suite: **54 passed**. The existing missing `pytest-timeout` configuration warning and an expected ordinary-route callback warning were recorded; neither indicates a failed check.

Independent exact checks: **280** kernel cases with signed resource weights, random integer degree-up-to-four objectives, final intervals and dimensions2–9 match complete original assignment enumeration, including empty cases. **210** independently constructed original models include shuffled declarations, two differently scaled proportional resource sides, minimization/maximization, offsets and both direct and explicit-carrier objectives. All **177** published results equal the independently enumerated original constrained optimum, and their points pass original-model `verify_point`. Refusals are retained and do not count as successes.

Final logs and standalone checker are in `../review-grid-counts/python_tests_10e73.log`, `python_oracle_10e73.log`, and `python_oracle.py`. Earlier logs remain as superseded source evidence. The random cases differ from the committed suite. These counts are separate confidence checks, not a unique combined aggregate.

I inspected the two explicit64-variable epigraph `.nl` activation records (objective/bound64 and139, zero nodes, exact planned option and original-point checks), repeated baseline/candidate-off agreement, and the broad ten-instance prospective metadata cohort including source refusals. There is no current official positive admission or timing claim. The direct-objective control and constructed target limitations remain explicit.

The worktree was clean at the final reviewed commit. This review made no source changes or remote calls. Performance decisions remain with the protocol benchmark and report.


## Final allocation-boundary corrections

The 2802 approval did not cover two subsequently found optional-recognition allocation gaps. I reviewed the complete diffs through `fd3e86e6154bea6c37b582f63ebb3d9faecf301a` and final `10e73b336cc44b802d879c5f1f8251b974dcb3fc`, including all new regressions. No solver integration, recurrence or publication behavior changed in these two commits.

Array indices now admit only full-arity scalar integer coordinates, with Python and NumPy booleans excluded. Bounds and negative-coordinate normalization are checked before computing the flat C-order index arithmetically; no NumPy indexing or index-array allocation occurs. This preserves the supported multidimensional and negative-index semantics while refusing range, slice, list and array indices before allocation.

Declared variables must be exact `Variable` objects with an integer size and cumulative count at most65 before any bound flattening. Both bounds must be ordinary numeric NumPy arrays whose shape and size agree with the declared layout. Only then are at most65 values flattened. The eventual binary cap remains64, with at most one scalar carrier. A noncontiguous admitted bound can therefore copy only a bounded small array. The tests spy on allocation entrypoints and retain normal multidimensional/noncontiguous positive controls.

I reran all54 final targeted tests and the independent280 kernel/210 original-model oracle comparisons at the exact final commit. All passed again;177 published answers match independently enumerated original constrained optima and pass original-point verification. The final source hashes in `manifest.json` match disk, and the inspected final qualification file has SHA-256 `19f27ae3f0964368dfee2ba58dbbe63d3f8ddf67826f399a989583f8a9019875`, exactly as recorded. The byte-identical baseline/candidate native extension identity and the transparent classification of the superseded smoke failures were checked; no clean broad-suite result is inferred. The final focused qualification and these checks are sufficient for this review.

The two pre-allocation gaps are resolved. This final receipt supersedes approval at2802; no unresolved finding remains at10e73. Performance and default decisions remain pending the protocol run.
