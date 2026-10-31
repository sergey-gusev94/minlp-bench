# Qualified worker diagnostics and one accepted request

The minimal worker repair and declared eight-case cohort are published in open,
unmerged PR https://github.com/sergey-gusev94/minlp-bench/pull/2 at
`7c02bbc8db330f7eef27be26d1af2ac166aee2c2`, based on canonical harness
`255831890a6a446257916e8f9e2df039976a9456`.

The worker adds a bounded scalar whitelist for returned error, route, termination,
bound provenance/certification and source/refusal/primal/certificate scope claims.
`returned_error` is separate from existing exception `error`/`traceback`. Legacy
status, objective, bound, nodes and metrics remain unchanged. Existing raw-record
plumbing already preserves these fields. No solver code or workflow changed.

All 29 unit tests pass. The fresh fake-solve cache check passes; it confirms
unchanged build recipe, a changed results recipe, isolation from the full-set
BASE cache and preservation of matching diagnostic BASE origin. Fixture results
recipe changes from `7728db728960` to `0fa2f0da5eef`; these use a fake dependency
lock, not the runner lock. The actual runner recipe and `base_reused_from` have
not been observed and must be retained from the eventual artifact. The original
formal comparison remains on harness255 with results recipe `ef1da1dff85c`.

Two independent final complete changed-SOURCE roles give unconditional PASS on
the exact published head. Scoped rechecks followed removal of dict-valued
`exact_source` from the scalar whitelist. Prior source subjects, both initial
reviews, all test records and the finding/fix remain preserved. Unchanged solver
SOURCE25 reviews are reused; there was no whole-report review.

The frozen cohort is 4stufen, acopf_case1354pegase_qcqp, alan, cardqp_iqp,
color_lab3_3x0, crossdock_15x7, ex2_1_1 and ex8_1_5. `cohort-rule.json` records
thresholds and fixed fallbacks before selection. `cohort-selection.json` binds
every normalized and both original raw source rows. All names belong to the
authenticated 1609-name list. No fallback or post-result tuning occurred.

Live gates passed: canonical main255, exact reviewed remote branch, open/unmerged
PR, dispatchable unchanged branch workflow, candidate ef4ab0d18d430cbd432eee2e9b21202f4dbea30c,
BASE 8740242d1688072bd9b444cc106a5b2370ccad86 and baseline tag dereference. All
476 protected files remain exact and unstaged. The pre-dispatch readiness, manifest,
seal and SUBMITTING_ONCE journal bind inputs, source, tests, cohort, reviews and refs.

Exactly one workflow request was accepted with HTTP 204 at
2026-10-31T15:16:20Z. The one immediate post-request list had zero matching new
runs: accepted request, run identity pending. No further lookup, monitoring,
resubmission or experiment completion wait was performed. Exact request and raw
HTTP/command/list receipts are retained. This is an accepted-request handoff,
not a completed-run or DATA judgment.

The request uses the reviewed branch, discopt, exact candidate/BASE above,
set diag-discopt-affine-telemetry-20261031, 60 seconds, 24 workers, automatic CPU
placement, empty BASE/CAND options and fresh_base=false. It permits at most eight
ordinary CAND and eight normal BASE solves. The process watchdog is 120 seconds
(1.5 * 60 + 30); each solve requests one thread. The harness memory parameter is
16000 MB, but this worker does not enforce a Discopt RSS ceiling.

Diagnostics are solver-reported claims. A logged scope or source hash is not
independent point/certificate verification. This development-exposed cohort is
not a holdout or full census. Returned metadata alone establishes no speed,
correctness or per-case causal result. No original comparison was rescored.
Both production-feature holds remain. No solver source, shared report, baseline,
default, tag, epoch, pin, registry, advice, ledger or merge action occurred.

The packet includes exact code snapshots, selection inputs and source-row hashes,
authority, reused solver-review receipts, all new tests/reviews, live ref readbacks
and the one-shot request. `portable-inputs.json` states the external archive,
runtime and physical-cache limits. PRE-DISPATCH controls precede the journal;
final readiness precedes MANIFEST, which precedes SEAL, with no self-hash cycle.
