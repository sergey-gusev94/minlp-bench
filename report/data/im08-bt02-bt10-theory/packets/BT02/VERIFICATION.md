# Executed checks and their limits

Executed in this fresh task directory using the system Python standard library:

```
python3 -B /home/sgusev/work/minlp-theory-speed-20261030/theory/face-first-protected-box/check_exact.py > /home/sgusev/work/minlp-theory-speed-20261030/theory/face-first-protected-box/check-results.json
python3 -B /home/sgusev/work/minlp-theory-speed-20261030/theory/face-first-protected-box/audit_sources.py > /home/sgusev/work/minlp-theory-speed-20261030/theory/face-first-protected-box/source-audit.json
```

Both final commands exit 0 with PASS. `check-results.json` records 1,489 finite families, 3,646 reachable fixed-cutoff states, 14,013 face sets, 8,799 safe-deletion edges and 7,001 terminal certificates. These include all 96 monotone Boolean tables on the three-point line, all 1,296 monotone Boolean tables on the tied four-corner square, 45 seeded monotone families, 40 actual two-square families and explicit boundary families. Counts merge histories with equal active sets; they are not counts of all deletion permutations.

Every family independently enumerates all subpools to form the expected greatest subpool. Every legal face-attainer set and every possible first failed face is explored. Minimum/maximum call recurrences include any number of successful tests before the first failure, so every within-stage ordering is covered without factorially enumerating irrelevant permutations. Returned hulls and optional recovered subpools match. Discovery `<=2nk` and recovery `<=k` are checked separately. The explicit `31+10>40` regression rejects the misleading combined bound.

The actual two-square fibers use aliased four-plane McCormick bounds plus fixed nonnegativity, arbitrary-sign linked rows in originals and lifts, and a dense affine objective cutoff. Vertex-pair enumeration and independently written Fourier–Motzkin elimination agree at 681 hull/point queries, including lower-dimensional and singleton fibers. This is tiny exact feasibility, not a solver library. It proves neither a native structured oracle nor generic LP complexity.

Sorted-coordinate pointer extrema and face hulls are compared with direct active-set scans for all 42 deletion permutations of four tied/duplicate/zero-width fixtures. Their total observed advances are 204; the `2nk` bound is asserted per run. This is distinct from the historical set-scan checker and does not replace the general pointer proof or benchmark native runtime. Stage stamp deduplication is proved in the report; the small pointer checker uses a Python set to keep itself simple.

Explicit checks cover infeasible interior active points; duplicates; empty, singleton and zero-width cases; the stale square success `w=0,x=1/2` on `[-1,1]` failing after rebuild on `[0,1/2]`; UNKNOWN without deletion; changed-row/cutoff reuse refusal; a tied identical-box deletion saving one repair (5 versus 4 calls); two deleted-point resurrection cases requiring whole-run refusal or full-reservoir restart; and a protected-hull installation that would remove feasible original `x=2`.

During development, the first proposed reuse fixture failed the assertion that reuse saved work: its deterministic ordering failed before any success had been acquired. This was a test-fixture error, not accepted evidence. The replacement fixture explicitly tests a successful lower face before a failed tied upper face, and the report states exactly that fixture. A later pre-review correction made seeded duplicate projections share their oracle, as the declared fiber contract requires. Final deterministic counts above refer to the corrected code. Historical notes programs were read, not rerun. No all-cutoff variant is retained or newly tested. Historical counts and BT04 native trace statistics are source-reported only.

The source audit verifies 25 frozen inputs, captured triage note hashes, the historical/live FD main distinction, root release binding, actual report gate and its two existing PASS reviews' artifact hashes. These existing reviews are not this packet's two fresh mathematical/report reviews.

A report-only syntax check may compile `checks/wrapper.tex` to a local PDF and read its text. Its command/result is recorded separately in `checks/latex-result.json`. It is not a production solver build and does not satisfy ROOT's actual shared-report integration/build/readback gate. No solver imports, native probes, production builds, benchmarks, CI, servers or remote actions are used. Exact finite checks are evidence; the general theorems and cost qualifications require mathematical review.

## R1 correction and renewed verification

Both independent whole-packet r1 reviews requested explicit whole-run refusal on changes to assumed fixed state. Their reports/receipts and the complete 45-entry input packet are preserved under `reviews/{a-r1,b-r1}` and `superseded/r1`. The revised checker observes a cutoff change after an exact deletion, returns `REFUSED_STATE` with no outer hull, and checks that restarting from full `V` recovers a resurrected projection. A row-relaxation case independently gives the same resurrection boundary. The final exact checker again exits 0, with the original counts unchanged and `deleted_point_resurrection_refused=2` added. `REVIEW-RESOLUTION.md` records the correction. Two new complete independent reviews bind the revised final manifest; prior rounds are not substituted.
