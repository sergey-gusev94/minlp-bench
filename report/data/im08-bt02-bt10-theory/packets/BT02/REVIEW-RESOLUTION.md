# R1 findings and final correction

R1 input manifest: `99fbb467a4d122919ad3c526b777cb19211ea8e9fff801630b8a012db962bab0`.
R1 report: `7d85b4c9af8ebd8a480555c49820e37c359976876acfa45121b60c8de92841be`.
The entire 45-entry packet and its manifest are copied unchanged under `superseded/r1`. Both complete independent reports/receipts remain in `reviews/a-r1` and `reviews/b-r1`, with all their artifacts preserved.

Both reviewers independently requested the same scope correction (A1, medium; R1-B1, low). The core theorem fixes all rows/cutoff/state and was sound. The limited-reuse wording could nevertheless be read to permit an arbitrary state change after flushing successful lifts while retaining previous deletions. That does not preserve greatestness. Both reviewers' other mathematical, improvement, cost, source and report judgments passed.

The correction now separates two events. A changed common box within the same fixed family clears successful lifts and restarts face validation. A change of any assumed fixed rows, cutoff, maps or other state refuses the whole ongoing run with no current-state certificate or outer hull. A newly admitted state must restart from full immutable `V` (containment-filtered if its containing box changed), not merely from the pruned active set. No transport exception or dynamic engine is added.

The report gives both resurrection counterexamples. Old `x>=1` deletes `0` from `V={0,1}`; relaxing to `x>=0` restores it. Old objective `x` with cutoff `0` deletes `1`; raising the cutoff to `1` restores it. Simply clearing success caches would return the wrong singleton. The revised standalone checker actually observes a fixed-state change after the cutoff run's exact deletion, returns `REFUSED_STATE` with no diagnostic box, checks both changed-state greatest sets by subpool enumeration, and verifies full-`V` fresh runs recover `[0,1]`. It adds no native solver behavior. Final checks pass and the local report wrapper compiles with zero overfull boxes.

README, improvement decisions, numerical contract, handoff and executed-check record carry the same rule. Two fresh complete independent final reviews must assess the entire revised packet, including this correction and every improvement decision, against the new exact manifest. The prior reviews alone do not accept changed bytes. No solver source/cost gate, inventory, implementation release or runtime setting changes.
