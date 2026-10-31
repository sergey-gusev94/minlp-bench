# Discopt returned diagnostics

The worker retains `result.error` as `returned_error`. The existing `error` and
`traceback` fields continue to describe exceptions raised during import, load,
solve or legacy result extraction. Status, objective, bound, nodes and timing
keep their existing meanings; diagnostic fields do not affect classification.

The result whitelist is `error`, `algorithm_route`, `termination`, `bound_source`,
`gap_certified`, `bound_valid` and `incumbent_verification_failed`. The nested
`solver_stats` whitelist is `source_refusal`, `exact_source`, `source_sha256`,
`source_point_checked`, `certificate_scope`, `primal_scope`,
`global_bound_qualified` and `suspended_transforms`. These names exist in candidate
`ef4ab0d18d430cbd432eee2e9b21202f4dbea30c`; older results may lack them.
Only built-in scalar values are retained. Strings are capped at 2000 characters;
finite numbers are limited to magnitude 1e100. Unsupported values become null;
missing result fields become null, missing stats keys remain absent, and failed
optional accessors are omitted. A missing/unsupported stats dictionary is omitted.
No points, row arrays, domains, reports or certificate objects are serialized.

These are solver-reported claims. A source hash identifies the reported capture;
a scope or check flag is not independent validation of a point or certificate.
Null or absent metadata does not establish a cause. Text can be truncated. A
returned error can coexist with a non-error status and does not override it.

`bench.solve` already copies worker JSON into raw records. Its classification
uses the legacy fields. Its Discopt results recipe includes the worker bytes;
the build recipe does not. The BASE cache key also includes sorted instance
names, BASE SHA/options, time limit, workers, memory, CPU placement and host.
This repair and cohort therefore use a different cache entry from the original
full-set BASE, without `fresh_base`. A matching diagnostic entry may be reused;
`run.json.base_reused_from` records observed origin. No diagnostic result
rescores the original harness-255 comparison.

# Frozen development cohort

`sets/diag-discopt-affine-telemetry-20261031.txt` contains eight cases selected
before any new diagnostic from completed run 41205577690's authenticated
1609-name list. Selection is lexicographic within each stratum, excluding names
already chosen. Early errors have candidate wall < 5 seconds: two with available
warnings (`alan`, `cardqp_iqp`) and two without (`4stufen`,
`acopf_case1354pegase_qcqp`). Near-cap errors have candidate wall >= 50 seconds:
the first name (`color_lab3_3x0`) and first with a different maximal leading
ASCII-letter prefix (`crossdock_15x7`). Two candidate `feasible`/class `limit`
outputs complete the set: first with BASE solved/unverified (`ex2_1_1`) and
first with both arms class limit (`ex8_1_5`). No fallback was needed.

Fixed fallbacks: fill missing early slots with unused early errors regardless
of warning, then unused candidate errors; fill missing near-cap slots with
unused near errors regardless of prefix, then unused candidate errors. Fill a
missing feasible stratum with an unused feasible/class-limit output; stop if
still short. Every fallback remains lexicographic. A name starting with a
nonletter uses its first character as prefix.

The external qualification packet preserves the preselection rule, fresh
selection source, exact input and source-row hashes, tests and independent
source reviews. The cohort is development-exposed reason/route diagnosis,
not a holdout or corpus census. Returned diagnostics alone support no speed,
correctness or per-case causal conclusion. Both feature holds remain.

Qualification uses fake models/results and mocked process launches, with no
native solve or build: `python -m unittest discover -s tests -v`.
