# FER0–FER4 fresh-pair inventory

All units 0/2. Freeze these author files together:

```
RESULTS.md           LOCAL-AUDIT.md       VERIFICATION.md
FREEZE-INPUTS.md     sources.json
model.py            check_exact.py
```

Copy the checks records to frozen `artifacts/`:

```
result.json         verification.log     packaging-check.json
```

`checks/floor-after-envelope-rebuild/freeze-manifest.json` records each
file's hash/size and excludes its own hash. `sources.json` pins frozen
FP/EC/CP/CTR/CI mathematical sources and local literature, not mutable
CURRENT/acceptance/status ledgers. This is a generic three-variable
example with no external raw model or retained-instance mapping.

Exact default read-only replay:

```
python3 -S -B FROZEN_PACKAGE/check_exact.py
```

No artifact input is needed: the exact code contains the entire declared
model, state list, witnesses and certificates. `model.py` must remain
beside the checker. For a fresh report, use explicit reviewer scratch
`--output REVIEWER_SCRATCH/result.json`. No solver, numerical library or
installation is needed. `packaging-probe/` contains duplicate test copies,
not additional proof inputs.

The new pair must cover the analytic original optimum, floor/upper signs,
both nominal and rebuilt projections, redundant bound-only state, all
row weights/attainers/objectives,1/48 transport failure, full origin
diagnostics, companion boundary cases, exact enumeration and complete
source/cost/bit/output scope. Rebuilding/installation-order/solver-speed
claims must remain exactly as scoped in RESULTS.
