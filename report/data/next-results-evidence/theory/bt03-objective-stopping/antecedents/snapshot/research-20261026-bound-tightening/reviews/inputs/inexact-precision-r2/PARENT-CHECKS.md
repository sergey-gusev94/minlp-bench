# Targeted commands after review corrections

These parent checks concern only the named research directions. They are
author validation, not independent reviews or proofs. No project-wide
verification, solver timing campaign, network access or CI inspection ran.

- `python3 -B research-20261026-bound-tightening/directions/coordinate-allocation/exact_checks.py`:
  exit 0; 18 McCormick support checks, 200 coupled-cone checks, 1,440
  transport/cost updates, 70 blocks, 48 stale/inexact cases and 220 exhaustive
  scalar allocations passed. New exact assertions demonstrate invalid cap
  transport outside the verified region and a valid exact-update contrast.
- `python3 -B research-20261026-bound-tightening/directions/structural-obstructions/check_exact.py`:
  exit 0; 792 pair minimizations, 72 subset tables and 65,520 subset checks
  passed. Added 72 sign/model/radius/coefficient face-witness choices, each
  checked with either pair member selected. Its live JSON output was updated
  by the script; frozen inputs were not touched. Reviewers should import the
  checker or copy it to scratch if its main block would write inside a snapshot.
- `python3 -B research-20261026-bound-tightening/directions/dual-fusion/check_exact.py`:
  exit 0; all earlier 4,535 pair, 160 update, 80 margin, 30 rebuild, square,
  graph and bank fixtures passed. Three new boundaries passed: static skip
  invalidation after an unrelated worsening incumbent, the zero reference
  margin under common offsets, and independently encoded witness precision.
- `python3 -B research-20261026-bound-tightening/directions/relaxation-aware-allocation/check_exact.py`:
  exit 0; 32,768 corner outcomes, 216 polynomial-grid outcomes, 10,240 forest
  allocations, 10,240 subset bounds, six sharp fixtures, 144 finish events
  and 24 exact LP-vertex fixtures passed. Changes were scope/budget-bound
  clarifications; no square-loop algorithm was added.

No repeat checker was needed for the anchor-free, forest-cutoff and integer-
event scope/cost clarifications. The lifted-tangent relative-interior
counterexample is a new symbolic candidate, requiring fresh paired review;
it has not been promoted using old finite checks.
