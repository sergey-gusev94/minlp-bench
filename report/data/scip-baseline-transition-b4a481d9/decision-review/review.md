# Focused SCIP baseline-adoption decision review

**PASS for the proposed next qualification stage.** The evidence supports
selecting exact `b4a481d944097755c652877421d4d40ba043f3fa` as the corrected
benchmark reference candidate, with the retained limitations stated below, then
performing the required new-source self-comparison before any feature experiment.
I found no concrete newly established source defect in this diagnostic that
requires another production repair before that stage. This is not unconditional
freeze readiness, a global correctness claim, a new SOURCE/DATA vote, reference
waiver or permission to change tags.

I worked alone. I read the completed diagnostic report, readiness record,
point-analysis data, original scoped records and both complete scoped reviews;
the accepted old-to-fixed ROOT DATA judgment and current ROOT impact adoption;
and the actual harness classification/reporting source and protocol. I did not
run a solver, build, test, classifier, scientific program or saved script, change
a source/ref/PR, or start a child. Existing qualified source and DATA coverage is
reused within its stated scope. Only fresh metadata/hash reads and this review's
own files were produced.

## What the existing classification actually counts

The main harness is exact `255831890a6a446257916e8f9e2df039976a9456`.
`bench.py:73` defines `FINISHED = ("solved", "unverified")`.
`classify`, lines407–449, checks reference conflicts before allowing an
`optimal` status to become `solved`. `report`, lines490–498, uses that class,
not the printed solver status, for finished/gained/lost counts and charges every
nonfinished record the configured time limit.

All four retained problematic cases remain **wrong**, not successful finishes:
emfl's bound exceeds the pinned reference primal beyond tolerance; ex7 and both
hybrid objectives fall below their pinned reference duals beyond tolerance.
The new point checks do not silently reclassify them. The emfl OSIL certificate
has an unresolved NL-equivalence boundary and cannot justify a reference override.
The two LP failures and five unsupported-reader cases remain **error**. The added
statusless killed candidate remains **limit**; killed results never become
finished merely because a solver previously printed an optimal status. These
classes receive the unfinished time charge. Consequently the accepted798
unchanged finished tuples exclude the four wrong flags and seven errors.

This is limited protection: the harness checks reported objectives/bounds against
pinned references, not all original returned-point constraints. Passing its
classification is not an exact-feasibility or whole-solver correctness proof.
The native ordinary acceptance of the four new points is likewise only acceptance
under the solver's ordinary numerical policy. The material point residuals and
auxiliary/original-objective distinctions must remain in the report.

## Why the correction can proceed without repairing every old symptom

The candidate repairs qualified shared allocation/ownership defects reachable
by ordinary LP/event code. The accepted full comparison has no new wrong class
or finished-case gain/loss. The diagnostic reproduces tolerance-scale original
point issues and the two existing LP errors, but establishes neither a broken
ordinary-tolerance contract nor a new owning-source defect caused by b4. Exact
feasible repair/reference validity remains unresolved for ex7 and the hybrids;
reader support and numerical-backend failures are separate issues.

The extra kill and limited-case quality deterioration remain adverse observations
with unknown causes. No allocation-failure trace explains them, and a different
local host/profile/watchdog cannot supply comparative server timing. They must
not be erased, attributed to noise as fact, or used to claim a speed benefit.
They do not establish an additional mandatory source patch. Baseline correction
is a correctness prerequisite, distinct from an optional feature's ON decision.
The protocol expressly distinguishes repaired source bugs, unresolved numerical
symptoms and unsupported capabilities; it does not require universal bug freedom.

## Remaining workflow prerequisites

ROOT must record the exact source/outcome adoption, including all inherited wrong
flags/errors, quality changes, kill, missing historical runtime/point provenance
and the bounded numerical policy. Revalidate exact source/configuration and
current remote identities, preserve the old annotated tag object/commit and
historical feature/evidence identities, and bind the applicable current user
authorization to the exact transition. Earlier absent-authorization snapshots
are historical; this review neither grants authority nor requires a redundant
permission request. ROOT determines applicability of the user's resumed
baseline/update/experiment instruction under the protocol.

After any actual transition, use the required new-source self-comparison with
both arms on exact b4, fresh BASE, empty options and the approved full60s/24-auto
profile. Bind actual source/build/profile/input and fresh-BASE provenance; retain
all wrong/error/kill/quality observations and investigate new discrepancies.
Complete the independent self-DATA reviews and ROOT outcome/noise assessment
before recording a freeze. Old AB5 noise/cache evidence cannot establish this
freeze. No feature experiment precedes it. Revalidate prepared feature heads,
source reviews, local controls, original cohorts and exact options against the
eventual frozen source; an unchanged-source prepared qualification need not be
repeated simply because the report or tag metadata changed.

The existing accepted old-to-fixed comparison need not be rerun merely to repeat
its DATA. A changed correction, execution profile or material harness behavior
would require a separate source-bound assessment. Historical OFF directions need
no automatic rerun. No extra supplementary control slot is created by this review.

No blocking finding remains on this conditional decision. Existing numerical and
evidence limitations remain open research items and explicit benchmark limits,
not waived results or a claim that the new baseline is already frozen.
