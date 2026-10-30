# Targeted verification record

2026-10-26. Author diagnostics, **not either required independent review**.
All PR0--PR6 and PR-X1--X4 claims remain 0/2. No solver, network access,
dependency installation, project-wide test or CI inspection was used.

The standard-library checker prints JSON and writes no files. The command
was run from `/home/sgusev/repo/minlp-notes`:

```
python3 -B research-20261026-bound-tightening/directions/pq-native-repair/check_exact.py
```

Initial run passed. A second run strengthened the nontrivial-box fixture so
the proposed q actually changes and added the explicit pool-capacity RLT
rows to every random fixture. It also passed, with unchanged counts:

- 160 seeded rational fixtures, 403 individual whole-pool patches.
- 1,232 subset decisions compared with independent full raw-row, bound and
  McCormick replay at the rebuilt complete point.
- 605 feasible subset witnesses, each replayed on smaller selected-q boxes
  containing its proposed q vector.
- 2,190 row/column margin identities, 3,157 rank-one 2-by-2 minors, and
  403 separable-economic objective equalities.
- Nine boundary groups cover old-fiber false rejection, fixed-old-q failure,
  immutable unary and quality rejection, individual-versus-joint failure,
  nontrivial q boxes and positive y lower bounds, zero throughput, empty
  outlet lists, and a throughput with a 150-bit denominator.

A final third replay through `subprocess.run` exited 0 and wrote the same
stdout to `exact-checks.json`; the source-capture script wrote fourteen
SHA-256 source identities to `source-state.json`. `manifest.json` binds
the six package files other than itself. A final read-only hash check
verified those six entries and the fourteen captured source identities.

The numerical checker exercises sparse row-delta arithmetic, but does not
measure a complete native input parser or implement timestamped dense-ID
storage. The operation/allocation and bit bounds are proof claims requiring
review. Exhaustive subsets are exhaustive within each small seeded fixture,
not over the model class. No finite run proves asymptotic bounds or utility.

Read-only investigation used bounded `sed -n`, `rg -n`, and Python line
selection on the sources listed in LOCAL-AUDIT. One initial keyword scan
over long fulltext lines was truncated; its relevant sections were reread
directly. Two attempted one-line documentation patches had mismatched
context and changed no files; the subsequent exact-context patch succeeded.
No conclusion depends on truncated output or a failed edit.

Final source identities, output evidence and a package hash manifest are
recorded beside this note. Replaying the checker should be done with `-B`
to avoid incidental bytecode files; it is safe to redirect stdout to a
reviewer's own evidence directory.
