# Native affected-set coverage

The lists are structural positives from the native NL models. A later current-row
certificate refusal stays in A; a reader or resource failure is not an absence proof.

The capture-only retry of `telecomsp_nor_sun` completes with a 16 GiB address-space
and resident-memory limit and one CPU. It reads and transforms 31,926 variables and
21,270 constraints, then finds zero option components. At the earlier four-million-unit cap, capture leaves 1,625,446 units unused. It runs neither ordinary presolve nor a solve.
This establishes that the production SCIP nominal gate does not admit this model;
it does not add a member to A. The probe uses `solver.sh` around a user service with
explicit 16 GiB limits, so the solver service receives that limit instead of the
wrapper's usual 5 GiB cap. The local log is `panel-telecom16.log` in the lead scratch.

The discopt scan's earlier work-limit refusal is recorded separately. A final
native refresh attempts all models under the production caps; remaining unsupported
reader constructs and resource failures are disclosed with its gate-cost records.
The larger SCIP retry resolves this model's earlier capture coverage gap.

Under benchmark defaults, SCIP is expected to publish rows on 30 of the 32 listed
models. `sepasequ_complex` refuses the independent finite box; on `super3t`, the
clique heuristic consumes the time limit before root separation. A counted
heuristics-off root diagnostic can activate on the latter and is reported separately.

The paired work calibration raises the SCIP cap to 7.2 million units. Retrying
the eight models whose nominal capture previously reached the work cap admits
no new structural positives; both affected lists remain at 32. Five of those
eight still refuse at the cap. The cap follows the paired probe ratio, not
these outcomes. The refreshed counted roots have zero work-cap stops; under
local benchmark defaults at seed zero, nine A models reach the lifetime cap
after at least two certification snapshots.
