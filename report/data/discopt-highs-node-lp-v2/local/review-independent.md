# Independent whole-feature review: native HiGHS node LP

Reviewer: `/root/potts_elimination`. I did not author this feature or change its
source. Reviewed commit: `1e36857ba96807ac8d025385532cb2fb89ee3278`.
Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Worktree: `/home/sgusev/worktrees/minlp-discopt-highs`.

Disposition: **pass for the protocol decision run**. I found no unresolved
correctness, mathematical, interface, build, or default-off issue in this
revision. This is a source and targeted-validation review, not evidence of a
solver speed improvement or a proof that the baseline is universally correct.

## Scope checked

I read the full baseline diff, including the new C API engine, node and tree
integration, warm and separation paths, binding, optional Cargo features and
lockfile, Python switch, tests and implementation notes. I traced the existing
assembly, primal audit, safe-bound evaluator, basis representation, warm solve,
OBBT entry and tree fathoming/publication paths that consume the new output.
I also checked the bundled HiGHS C API status constants and model/basis reset
semantics directly in the installed `highs-sys-1.15.0` source.

## Mathematical and semantic conclusions

The new engine receives the same original CSC equality LP, with the explicit
unit slacks still present. Column-wise matrix format, minimization sense,
objective padding, equality bounds, and returned row multipliers match the
existing representation. The infinity conversion agrees with the owning
simplex's documented `1e20` sentinel convention. Nonzero matrix magnitudes at or
below `1e-12`, large or nonfinite coefficients, and unsupported data are refused
before HiGHS can drop or reinterpret them.

For any finite equality multiplier y and any original feasible z,

```
c'z = b'y + (c-A'y)'z
   >= b'y + sum_j min_(l_j<=t<=u_j) (c-A'y)_j*t.
```

Thus the bound does not depend on HiGHS having an exact dual optimum. The code
uses the existing original-array directed/Neumaier-Shcherbina evaluator for this
expression, and treats its refusal as no finite bound. Neither HiGHS's objective
nor its infeasibility verdict supplies proof authority. Returned points pass the
same original-equation and bound audit as the owning simplex. The unchanged tree
closes regions only with its rigorous bound and its existing gap rule; a feasible
point or an `Optimal` proposal status does not by itself close a region.

The basis conversion is valid. In HiGHS's augmented equality system, a basic
implicit row variable has column `-e_r`. The explicit slack for that row has
column `+e_r`. A nonsingular basis cannot already contain both. Replacing the
former by the latter changes only a column sign and preserves nonsingularity.
The returned original point satisfies the original equality system and leaves
all remaining nonbasic coordinates unchanged, so uniqueness of the translated
basis solution preserves that original point, including a degenerate slack at
its bound. The existing warm and OBBT consumers recompute their own quantities;
the basis is a start, never a certificate. I also checked that inherited cut
slack deletion remains algebraically valid after this translation.

## Engineering conclusions

- The HiGHS handle has one owner and a destructor, and is absent with the switch
  off. Parent basis dimensions are filtered before FFI import. The old simplex
  remains the fallback on the same LP and live deadline.
- The C API receives checked integer conversions and correctly sized buffers
  derived from the owning LP assembly. Nonoptimal status, invalid buffers,
  primal audit failure, unsupported basis and infeasibility all refuse.
- Options force one thread, simplex and no presolve. The live remaining time
  and pivot limit reach each run, and cumulative HiGHS clocks are reset. C API
  setup and basis import are not interruptible; this limitation is explicitly
  retained in the implementation notes. Import admission uses the remaining
  deadline and observed import cost.
- The native keyword is appended, default is simplex, and Python sends the new
  keyword only on the opt-in route. Existing routes and certificate owners are
  preserved. New public Python statistics are gated by the same opt-in switch.
- The default build includes the optional native dependency; no-HiGHS builds
  have an explicit refusal path. The unchanged harness release build is the
  artifact used for the Python checks below.

## Reviewer-run checks

All Python checks used the exact optimized release venv
`/home/sgusev/build-scip/minlp-campaign-20261027/discopt-highs-release/venv` and
`python -I` to avoid importing the source worktree by accident. I set
`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1`.

1. Re-ran feature tests plus the narrow existing warm-start and convex-cut
   suites: **15 passed, 2 slow tests deselected**. Command:

   ```
   <release-venv>/bin/python -I -m pytest -q \
     python/tests/test_highs_spatial_node_lp.py \
     python/tests/test_1935_native_warm_start.py \
     python/tests/test_1962_kernel_convex_cuts.py -m 'not slow'
   ```

   Log: `review-independent-pytest.log`.

2. Rebuilt/re-ran the three new Rust contracts against this frozen worktree:
   **3 passed, 922 unrelated tests filtered**. The existing `unused_mut` warning
   in `presolve/fbbt.rs` is unrelated. Command:

   ```
   CARGO_BUILD_JOBS=2 \
   CARGO_TARGET_DIR=/home/sgusev/build-scip/minlp-campaign-20261027/target-highs \
   LIBCLANG_PATH=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/lib \
   cargo test -p discopt-core bnb::highs_node_lp::tests --lib
   ```

   Log: `review-independent-rust-current.log`.

3. Authored and ran a separate exact-rational two-dimensional LP vertex oracle:
   **72/72 random feasible LPs returned matching optimal values**, all with
   actual HiGHS calls. Cases included redundant rows, signed boxes and costs,
   degenerate equality pairs, OBBT and basis reuse. Every finite returned bound
   stayed on the safe side of the independently enumerated exact optimum.

4. Four additional boundary cases used matrix coefficients `1e-13`, `1e-12`,
   `1e15`, and `1e16`, with boxes making their contribution material. All four
   refused HiGHS before a run, used the fallback, and retained a bound below the
   exact optimum. Six deadline cases, including expiration before and during
   setup/solving, retained honest optimal or budget outcomes and valid bounds.

   Reviewer script: `review-independent-checks.py`.
   Data: `review-independent-checks.json`.
   Summary: `review-independent-checks.log`.

I checked the author's repeated baseline/off results and actual public/native
activation records as supporting evidence. The new independent checks above
exercise original-data semantics rather than repeating a timing comparison.
`git diff --check` passes and the reviewed source worktree remains clean at the
same full commit.

## Remaining limits

The review covers this isolated feature revision. Its timing, fallback rate,
solved-count effect and losses require the protocol's full decision run. The
existing numerical primal and gap tolerances remain the solver's contract;
passing them is not an exact-real feasibility proof for arbitrary MINLPs.
No interactions with other campaign features have been measured.
