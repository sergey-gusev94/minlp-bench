# Whole production/test review A, round 1

Reviewer: independent native subagent `/root/native_source_audit`, runtime GPT gpt-6.1-sol. Author of earlier read-only source-admission audit; did not author production code. Source reviewed: full candidate change set at8d523259a18dab89c03d9202d107df08cb8981e3 relative8740242d1688072bd9b444cc106a5b2370ccad86. All six file identities are bound in the adjacent receipt. This is a production/test review, distinct from the earlier theory and source-admission reviews.

Verdict: REQUEST_CHANGES on this head. Two concrete findings below. No invalid-row, invalid-bound, ownership leak or required new theory was found in the reviewed implementation. Author has reported working fixes; this receipt does not approve a later source. Renewed whole-source review and affected build/tests/activation/OFF evidence are required on its final head.

## Findings

1. P2, new native re-solve work accounting, `spatial_tree.rs:1073` and common accounting tail. On successful replacement, the new block adds `next` counters immediately, assigns `node=next`, then the common tail adds `next` again. It loses the prior final node's pivots and, when OBBT is used, potentially its extra LP solves. A bounded independent reproducer on native nvs13, max_nodes1, no convex rounds: OFF reports1 solve/15 pivots; adding the valid redundant callback row x0<=10 reports2 solves/0 pivots. Preserve the old final node counters before replacement, or count failed `next` when refusing, so the common tail counts the accepted final result exactly once. Add a narrow regression. The preexisting ordinary separation loop has related diagnostic accounting behavior; do not silently rewrite baseline behavior as this feature.

2. P2, strict OFF work contract, `spatial_tree.rs:1050`: new root/status/deadline predicates run even when `book_separator=None`. Put the callback-presence guard first, with all new predicates/work inside it. Python's OFF import/scan gate otherwise follows the contract. This finding concerns strict optional-feature cost isolation, not mathematical correctness.

Minor documentation issue: the old observer-only doc lines were attached to the new RootBookSeparator alias. A book separator changes the LP and is not read-only. Keep the aliases' contracts separate.

## Mathematical and numerical review

Read the complete published JC03 theory component and the candidate book module/tests/documentation; traced every candidate production edit through the surrounding native dispatch, spec builder, root separation, solve/certificate and cut-pool paths. The adopted finite forms match the reviewed movable-band formulas at W=1. Positive weights, b<0, both hub families and complements give the required physical square signs. Fixed-embedding pricing partitions at exact rational coupling roots, checks each endpoint and positive-curvature stationary point, and correctly recovers nonnegative scales. Repetitions are valid; native baseline does not supply the full PSD/exact-leaf-hull promise needed to exclude them. Nonpositive literal-square refusal and bounded discovery correctly disclaim global completeness.

Independent exact oracle:400 rational cases, deterministic seed271828, three forms, arbitrary rational hub/query data, repeated assignments. Enumerating all16 coupling-active patterns and their feasible stationary points/endpoints agreed exactly with `_reprice`, including the recovered direct row value. This independently exercises the cell decision rather than sampling only the implementation's knots.

Normalization uses exact dyadics and authentic bare-square/simple BLF identities, expands complements and affine boxes, and coalesces duplicate physical columns before export. Export computes the exact graph-box coefficient conversion reserve, rounds the RHS downward, rechecks exported square signs and strict exported violation, then negates exactly. Graph-first validity plus nonnegative exported physical square coefficients correctly extends to upward square rays without bounding slack. No unreviewed mathematical assertion is needed.

## Source, ownership, OFF and cost review

The callback is created only in the actual native owning solve after its final spec/cutoff box selection; no Python-tree callback or unrelated option is enabled. It captures independent rational maps and bounds, refuses missing/ambiguous carrier ownership and unsupported affine descriptors, runs once after baseline native convex cuts, and cannot leak its cutoff-box rows to another solve/fallback. The Rust binding copies bounded row vectors, validates sorted unique columns/finiteness/shape/caps, and the native solve owns inherited Rc pools. Failed re-solves retain the prior decided node and existing cut pool. Safe lower-bound/Farkas logic remains the authority. Exceptions authorize no row and propagate after the tree returns.

The form/center/leaf/embedding/bit/row/time caps form a reasonable scoped first implementation. Exact rational sampled winner selection and all-scale repricing support more than the old fixed seed without radical infrastructure. No concrete benefit case warrants global envelopes, continuous form optimization or exhaustive discovery in this patch. The soft discovery timer and fixed operation caps preserve validity but do not establish deterministic ON work counts or global completeness. The actual nvs13 point is removed while its degenerate root objective is unchanged; no native speed benefit follows.

Native observer x is the actual result vector. The historical observer matrix still omits separated cut rows; docs must retain that limit. Existing shared diagnostic-only count inaccuracies are not node/bound correctness findings and are not permission to alter the baseline.

## Checks

- `PYTHONPATH=python /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python -B -m pytest -q python/tests/test_book_cuts.py`:18 passed in1.37s on initial source/build.
- Independent exact400-case active-pattern repricing oracle:PASS.
- Independent valid redundant callback reproducer:CONFIRMED15->0 lost pivots, described above.
- Read author targeted log:53 passed,2 deselected. Read repeated local OFF summary (four targets, statuses/objectives/bounds/nodes match with no feature import) and exact-options native activation. Those receipts predate reported working fixes and must be rebound/renewed; this review does not qualify a later build or source.

No repository mutation, PR/workflow action, global unrelated suite or speed measurement was performed by this reviewer.
