# Bounded MIQP result-authority repair

This packet qualifies source and native modules for a new unmerged sibling PR
against exact base ef4ab0d18d430cbd432eee2e9b21202f4dbea30c
(branch fix/certified-affine-source-r2, existing PR30). It does not activate Model
MIQP, qualify performance, establish DATA readiness, combine the deadline sibling,
or grant ROOT acceptance. Both prospective feature holds remain.

The release SHA256, ROOT gate, isolation override and immutable research seal were
verified against their supplied hashes. The actual report gate is published at
minlp-bench PR1 head af2139283d8b4aad78abd7bd5d2ecf081a809dc1. No shared
report or parent-project file was edited. The only production workspace was the
already existing reserved solver checkout. No checkout, worktree or clone was
created. Its old branch/ref and clean head are retained for restoration.

## Source findings and implementation

The fresh exact-base Rust test reproduces the field-role error: valid dual floor
-36 with integral point (1,4) becomes incumbent -36. The objective evaluated from
Q=diag(12,0), c=(0,-3), d=0 at that point is -6. This native module reproduction
is stronger than the antecedent source-only witness; it is not a final public
false-optimal solve or proof of observed failure on an official benchmark.

`_NodeRecovery` now carries a dual floor, optional checked point/primal value,
and verified infeasibility. Structured and callback recovery independently check
the supplied matrix frame and evaluate the point. Snap and round both set exact
integer pins, check all supplied bounds/rows and reevaluate Q/c/constant. They do
not use a bound or backend objective as a point value. Structural-prefix objective
and row matrices can coexist with full augmented bounds; slack bounds are checked.
Original, derived working and child boxes remain distinct caller-supplied scopes.

Rust `NodeResult.primal_value` and binding `primal_values` are optional. A missing
or nonfinite primal never inherits authority from a finite dual. TreeManager
checks finite point coordinates, its node box and integrality independently.
Incumbents use only the explicit checked primal value. Convex integer retirement
requires checked primal/dual closure under the explicit existing numerical gap
policy: 0 <= primal-dual <= 1e-8*max(1,abs(primal)). No independent numerical-QP
optimality authority is retained or inferred from raw status. Verified infeasibility
and normal dual pruning retain their roles. With no branch and no closure, the
valid finite floor remains in unresolved_floor; missing bounds leave an unresolved
global bound. Search exhaustion alone does not establish optimality/infeasibility.

The native MILP caller independently evaluates a verified integral vertex from
its working cost vector, apart from the safe node dual. Two independent reviewers
found a missed authority downgrade: lazy veto-cap and Failed separator transitions
left stale primal evidence. The new regressions failed on both transitions before
the fix. Both now clear primal evidence, and TreeManager rejects stale primals
attached to failure/exclusion sentinels. The ordinary lazy acceptance control stays
qualified. All original objections and failed reproduction attempts remain private.

The historical MIQP driver body, including its nonclean objective-to-bound fallback,
is already absent at this exact base: _solve_miqp_bb only suspends. It was not
restored. A feasible-only nonclean point is exercised at the real binding with
lower bound -inf and primal -6; it cannot supply dual/pruning authority. The remaining
legacy general Python tree caller omits the new field conservatively, while its
existing incumbent funnel remains unchanged. Native caller changes cover the real
Rust driver. No sibling code was integrated. Deadline plumbing is unchanged and
belongs to the separately scoped sibling; this packet makes no combined deadline
or hard-preemption claim. Added checks/copies cost work; no speed measurement or
improvement is claimed.

## Qualification and retained failures

The exact production native entry is discopt._rust.PyTreeManager.import_results /
process_evaluated. Private wheels are built by maturin from this reserved checkout,
with a private external CARGO_TARGET_DIR. A private venv holds the extension and
Python source; runtime maps verify module paths, byte hashes and the new contract
markers. The original mutable discopt-dev checkout, runtime and extension link are
not used or modified. Wheels/builds and dependency identities are retained privately;
they are local artifacts, not portable qualification for another runtime.

* Initial exact-base Rust reproduction: expected failure, incumbent incorrectly -36.
* Initial development: one Rust compile attempt failed (missing routing local / wrong
  TreeManager field); logs are retained. Compiler-failure full source preimage was
  not separately retained; no claim of an original full snapshot for that attempt.
* Early Rust controls failed because old synthetic successful-result fixtures supplied
  no explicit primal field. Fixtures expecting a checked incumbent now supply it;
  failed/sentinel fixtures remain without primal evidence. Intermediate logs remain.
* Initial focused recovery/native binding: 27 passed. The current focused test result
  is 30 passed after review fixes, objective-offset coverage and exact runtime check.
* Full cargo test -p discopt-core: 813 library tests passed, followed by integration
  tests; presolve_determinism has two failures, independently repeated at exact base.
  That standard library run also executed its existing corpus-parser unit test.
  No new corpus scanner, benchmark sweep or campaign was run. It is not a fully
  green cargo-suite claim.
* Extended focused Python controls: 60 passed, 3 skipped, 2 failed. The MIQP budget
  wiring test reaches the preserved suspension; a legacy nvs14 control returns error
  through an already suspended route. These failures are not hidden or repaired by
  weakening suspension. Their unchanged guard/source identities are recorded.
* An initial inline source-map writer assumed every changed file existed at the base
  and failed on the new documentation file; the r2 writer records base absences.
  This is a packet-construction failure, unrelated to production qualification.
* Bounded smoke: 19 passed. Synthetic adversarial OA control: 1 passed (18 deselected).
  Full smoke and adversarial selections include corpus sweeps; the release's explicit
  no-corpus-scan limit takes precedence, so those complete selections were not run.
* Reviewer-objection regressions before repair: 2 actual Rust lazy-driver failures and
  2 binding sentinel failures; exact logs and reviewer reproductions retained.
* After review fix: 342 B&B Rust tests passed, including actual MILP caller/lazy tests.
* Source formatting and whitespace checks pass; exact final results are in test logs.

These limitations do not turn a source/module qualification into route activation,
end-to-end solve or performance qualification. A later activation release must supply
the missing source owner, original-domain publication checks, deadline composition,
public route tests and performance evidence independently. Existing point objective
recomputation, upward-drift/closure and stale-certificate guards are unchanged.

## Final publication and handoff

NEW unmerged PR: https://github.com/sergey-gusev94/discopt-dev/pull/31

Final implementation head: f0fc221337af632b80a356d902f724e136b92527.
Exact stacked base: ef4ab0d18d430cbd432eee2e9b21202f4dbea30c.
The remote head/base/body were read back and verified; PR31 is OPEN, unmerged,
and not a draft. PR30's remote metadata/head is identical before and after.
At handoff GitHub reports no checks and no submitted reviews; the two independent
complete SOURCE PASS reviews are the private native-agent receipts, not GitHub
approvals. No check monitoring/watch or merge was started.

Both independent final reviews are unconditional complete changed-source SOURCE
PASS at this exact head. Their original REQUEST_CHANGES votes remain preserved.
Review 1: reviews/reviewer-one/review-r2.md and receipt-r2.json.
Review 2: reviews/reviewer-two/review-final.md and receipt-final.json.
Each replayed 30 focused tests and 5 real Rust lazy-driver tests, checked exact
runtime identities, and reused its complete unchanged prior coverage. The second
reviewer also independently reran the real native lazy-cap witness: 1001 explicit
rejects, 1000 requeues, no incumbent, objective +infinity, lower bound -infinity.
All native reviewers and their validation processes finished before handoff.

The private extension SHA256 is
7f46abe9c05cafb7491d6fbb8492cf8dc26387ea241c1ac65db9f39bb85a3950.
It was built at 45bce3cc, whose Rust bytes are exactly the final head's Rust bytes.
The final Python solver source was copied byte-for-byte from the final head into
the private installed package; its SHA256 is
16952a37595605be9a67cc973b9bd37e1d868c57ab399bd0c2ae957772e30d76.
The wheel therefore retains its build-time Python snapshot; runtime-r3.json,
source-map.json and the separate retained final source define the actual qualified
runtime. No claim that the wheel alone contains the later Python docstring is made.

The reserved existing workspace was restored without reset/clean to the exact
old clean branch feat/variable-layout-epoch at
8740242d1688072bd9b444cc106a5b2370ccad86. Its old branch ref is unchanged;
the new repair branch and PR remain. Only this task's newly created ruff cache was
removed. The original solver checkout remains clean at 90d0dd45e64262ca1977cc7a8eaf3004b34b5200
and its extension link is unchanged. The final preservation receipt checks all
476 protected originals and their staged state. Shared report, parent project,
sibling checkout/outputs, baselines, references, FINISHED semantics, defaults,
tags and feature holds were not changed by this task.

`MANIFEST.json` binds the lightweight payload, exact retained source, reviews,
commands, logs, report text and binary inventory. Build/venv/target directories
remain private and are excluded from that payload manifest; binary-inventory.json
binds the relevant retained binaries/wheels by size/hash and absolute rooted path.
`ready.json` points to that manifest and final receipts; `SEAL.json` points to the
manifest and ready.json. The seal is acyclic and excludes its own terminal controls
from the payload manifest. SOURCE/module readiness is true; activation, performance,
DATA, combined-sibling qualification and ROOT acceptance remain false.
