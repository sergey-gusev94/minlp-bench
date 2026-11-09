# Inactive-model cost and frame-layout evidence

The measured discopt candidate has repeatable cost on models outside the affected
set where composite is neither applicable nor active. Much of that cost remains
with the switch off. The cause is Python 3.12 frame-stack layout: small changes
to solve frames put NLP callbacks near a 16 KiB storage boundary, repeatedly
allocating and freeing chunks. Padding controls reproduce and remove that cost
without changing solver work. The decision is on, with reconsider because
both benchmark runs are disturbed.

## Sample and timing contract

The sample contains the ten identical-search models outside A with the largest
repeated candidate/base time ratios. Rank by the smaller ratio of the two server
runs, requiring both arms to finish with equal nodes and equal LP iterations when
known, base time at least one second, and `cand_feat_acted=0` in both runs. This
requires a slowdown in both runs rather than selecting a single-run outlier.
The exact server rows are in `decision-checks.json`.

Each model has three solves in each of three arms: the measured candidate with
`DISCOPT_COMPOSITE_ENVELOPES=1`, that same installed candidate with the switch `0`,
and the measured baseline. Run one fresh solver process at a time. Rotate arm
order across repeats: base/off/on, off/on/base, on/base/off. Each process uses:

- `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `RAYON_NUM_THREADS=1`;
- `DISCOPT_MILP_CONCURRENT_CROSS=0`, `DISCOPT_FEATURE_MARKERS=1`;
- a clean set of other `DISCOPT_*` overrides, matching the decision-run options;
- `model.solve(time_limit=60, threads=1)` without a deterministic override;
- `ulimit -v 6000000`, `solver.sh 100`, and an outer timeout;
- a single dispatcher under `slot.sh`.

Import discopt, load the `.nl` with `from_nl`, then time the solve separately:

```python
wall_start = time.perf_counter()
cpu_start = time.process_time()
result = model.solve(time_limit=60, threads=1)
solve_wall = time.perf_counter() - wall_start
solve_cpu = time.process_time() - cpu_start
```

The parent also records total process wall time, including imports and loading.
All three arms use Python 3.12.13, NumPy 2.5.4, SciPy 1.18.1, highspy 1.15.1 and
pounce-solver 0.14.0. The native discopt extensions are byte-identical. Installed
Python source differs only in `solver.py`, `_relax/uniform_relax.py`, and the new
`_relax/composite_envelopes.py`, matching the measured source difference. The
candidate was built in the shared cache with two build jobs. The existing
baseline build supplies the baseline arm. Exact provenance is in the JSON.

The reading rule is repeated extra candidate cost with equal results and search
counts, supported by CPU measurements rather than one wall-time outlier. These
local checks diagnose cost; they do not replace the server decision metrics.

## Results

All 90 solves finish optimal with matching objectives, bounds, nodes and reported
LP iterations across arms. Every enabled marker says applicable=0 and acted=0.
All ten models have a larger median solve CPU time in both candidate arms than
in the baseline.

Take each model's median of three measurements, divide the arm medians, then take
the geometric mean across the ten models. These ratios have no shift:

- Total process wall: on/base 1.378, off/base 1.329, on/off 1.037.
- Solve wall: on/base 1.469, off/base 1.428, on/off 1.029.
- Solve CPU: on/base 1.481, off/base 1.462, on/off 1.013.

The enabled median CPU ratios against baseline range from 1.315 to 1.705. The
switch-off ratios range from 1.251 to 1.676. The large candidate/baseline cost
therefore cannot be assigned to enabled enclosure work alone. The on/off CPU
ratios range from 0.988 to 1.051; their geometric mean is small.

On `prob09`, median solve CPU time is 0.923 seconds in baseline, 1.547 off and
1.573 on. The enabled markers report less than 0.001 seconds. A separate process
per build solves three freshly loaded copies of that model without restarting
Python. Baseline CPU times are 0.993, 0.785 and 0.779 seconds; candidate-off times
are 1.882, 1.699 and 1.819 seconds. Thus the cost survives beyond the first solve.
The unchanged evaluator callbacks dominate the extra time because their frame
allocation crosses a storage boundary; their mathematical work does not change.

## Diagnosis and independent padding control

The second decision traced the slowdown to CPython 3.12 frame storage. One extra
wrapper frame and a few locals shift the pounce callback depth. Near a 16 KiB
chunk boundary, callbacks repeatedly map and unmap a new chunk. On `prob09`, the
diagnosis counted 40,178 16 KiB unmaps in the candidate versus 5,218 in baseline.
Adding one to five empty frames to unchanged baseline reproduces the slowdown;
adding enough frames moves both arms past that boundary. Its ten-model controls
at padding 8, 20 and 40 give geometric mean ratios 1.017, 0.974 and 0.955.

The first decision independently repeated the unchanged `pad_probe.py` on
`prob09`, `ex9_2_7` and `ex5_2_4`, all from the original ten-model sample. Two
repeats reverse arm order. Each process warms imports once, then solves fresh
models at k=0,8,20,40; `prob09` also uses k=1..7. Both builds have composite off,
matching dependency versions, one numerical-library thread, the memory/time
caps above, and a serial dispatcher under `slot.sh`. The candidate is rebuilt
from the measured source in the shared commit cache with two build jobs. Source
comes from a Git worktree. Installation and bytecode compilation run serially.

The reading rule, written before the repeat, is that padding must reproduce the
slowdown on unchanged baseline and remove most of the candidate's extra cost at
larger depths without changing objectives or nodes. It passes. All objectives
and node counts agree for each model across both arms, depths and repeats.
Geometric means of per-model median CPU ratios are 1.265 at k=0, 1.023 at k=8,
1.077 at k=20 and 1.003 at k=40. This does not assert neutrality at every depth:
at k=40 the individual ratios are 0.947, 0.928 and 1.147 respectively. On unchanged
`prob09`, median CPU time is 1.547 s at k=0, 2.359 s at k=4 and 0.998 s at k=40.
The JSON preserves every repeated measurement and the exact probe source.

The outside-A timing in these discopt runs carries the same layout effect seen
in an approximately forty-model NLP-heavy cluster across unrelated features,
with changes in both directions. An off merge retains the wrapper layout too.
The large inactive candidate/base ratio therefore does not isolate enabled
feature cost. The measured on/off CPU ratio of 1.013 supports small enabled cost,
while the repeated radial gains support on. Both decision agents agree on on
after the diagnosis. Reconsider: both benchmark runs are disturbed; obtain an
undisturbed, layout-robust comparison, which could change speed, outside slowdown
and qualifying completions. These local controls diagnose cause and do not
replace benchmark metrics.

## Missing gate seconds

The same 46 outside instances lack marker seconds in both server runs:

- Thirty-eight completed `syn*hfsg` and `rsyn*hfsg` models return through the native
  convex kernel before calling `solve_model`. Composite's scope and marker wrap
  `solve_model`, so those solves bypass both. A separate route probe records the
  convex-kernel return and counts calls to `solve_model`; all 38 return optimal
  from the kernel with zero such calls. Probe timings are not used in the cost
  ratios.
- Eight candidate solves have no final result and about 120 seconds of process
  time, matching the harness hard timeout, `1.5 * 60 + 30`. They are
  `autocorr_bern30-30`, `autocorr_bern35-26`, `autocorr_bern35-35fix`,
  `autocorr_bern40-20`, `autocorr_bern40-30`, `autocorr_bern45-23`,
  `autocorr_bern60-15` and `hadamard_7`. An external kill does not run the scope's
  final marker. Their feature work remains unknown; these missing values are not
  evidence of zero cost.

The original CSV files and the recommendation's coverage of 1258/1304 remain
unchanged. The JSON stores all 46 original rows, the 38 route probes, the ten
selected pairs from both server runs, the local medians, and all 90 local timing
records. The timing ratios use the ten repeated slowdowns; the 46 missing-marker
rows have a separate audit explaining their missing measurements.


## Merge checks

The default is on in all seven production switch reads. The default change has
its own commit. A documentation-only follow-up corrects the remaining
default-off gate count. The installed build and final source have identical
production code.

The deterministic equivalence sample is `kriging_peaks-red030`, `ex6_2_6` and
`nvs09`, all in A. Each build solves each model twice in fresh processes, with
reversed arm order, `DISCOPT_DETERMINISTIC=1`, `max_nodes=5`, `time_limit=120`
and one thread. All twelve earlier features are explicitly off. The measured
candidate explicitly enables composite; the merged build uses its on default.
All four results per model agree exactly on status, objective, bound, nodes and
certification flag. Red030 is optimal with action at three nodes. The other
two stop on the node budget and agree at seven processed nodes. The time limit
is non-binding. The JSON includes every result, marker and command.

The 35 composite tests pass. Expanded checks cover fractional homogenization,
binary aliases, termwise convexity, uniform relaxation and both inventories:
318 pass, one is deselected by the existing test configuration, and one
reserved-HiGHS-option assertion fails. The same assertion fails on unchanged
main without composite; it also fails there with fractional homogenization off.
This is a pre-existing validation concern, not a new composite regression.
It is not silently added to the baseline's saved failure list. The full expanded
set runs with composite enabled and the other defaults unchanged; tests may
set their own switches. JAX checks use one-core affinity to respect the thread
and address-space limits.

The two mechanical conflicts retain both sides: adjacent solve helpers and
the composite decorator in `solver.py`, and appended audit sections in
`flag-retirement-audit.md`. Independent review approves the resolution and
confirms that the auto-merged uniform relaxation and pre-solve inventory retain
both branches' additions. Its gate-count correction is applied and the audit
tests pass. No semantic conflict was resolved.
