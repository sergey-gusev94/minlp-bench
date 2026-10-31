# EC-R3-02 chain replay repair

Implemented the detached-input repair in both chain replay paths. Independent
review and guarded execution are pending. No mathematical defect was asserted
by R3, and this change does not expand either admitted theorem class.

The authoritative finding is `energy-chain-independent-review-r3.md/json`,
EC-R3-02 (P2). Previously only the outer certificate class was checked before
comparing detached source/data. Nested custom equality and malformed Fraction
components could escape the cooperative allowance or typed refusal contract.

## Change and bounded contract

Only these implementation files changed:

- `_scope.py`: shared validation of the existing canonical primitive tuples,
  captured source, exact rational points and authority literals. `Work.check`
  checks Fraction component types before invoking any component operation.
- `products.py`: validate the complete detached Certificate before source/data
  equality, endpoint comparison, floor arithmetic or original-point comparison;
  charge omitted-index validation to the same Work.
- `steady_chain.py`: validate the complete SteadyCertificate before source/data
  equality, including optional floor/point fields on the infeasibility branch.

The shared rule accepts only exact built-in tuples, integers, strings and exact
Fractions from the established source/theorem data contract. It is not a
serializer, importer or generic dataclass traversal. The theorem-specific
validators require exact `Captured`, `Data`, `Block` and `ChainData` classes and
pass their explicit canonical fields through that rule. Subclasses refuse.

Fresh original source and freshly derived theorem data determine every required
tuple dimension. Each tuple length is checked before its entries are visited.
Every nested leaf is charged to the same Work. Canonical string lengths are
checked before comparison, with a 256-character cap; strings must match the
fresh source literals/names. Authority is an exact string of at most 13
characters and must be one of that proof family's supported literals.

Exact Fraction type alone is insufficient. Numerator and denominator must be
exact built-in integers, each at most 8,192 bits, before bit-dependent work,
comparison or arithmetic. Denominators must be positive. Detached fractions
must be reduced, including `0/1` for zero; a bounded integer gcd checks this
after component validation. Other canonical integer leaves also have an
8,192-bit limit. Omitted indices are exact integers with at most six bits and
must lie in the current original-row range; there are at most eight, sorted
and distinct. No unchecked object is passed to set/sort or equality.

The validator's maximum canonical tuple nesting is 136, which covers the
existing expression grammar's depth-64 trees, sum-child tuples, row wrappers
and source fields. It does not increase the original expression depth or
visit caps. Proofs cannot supply an independent shape/reference contract.

Source/data equality remains mandatory after leaf validation. The independent
category floor, exact original objective check, complete original-row/domain
attainment and steady-chain resource contradiction remain in their existing
paths. Budget checks surround detached comparisons. Each public verifier still
constructs exactly one Work; internal replay and validation construct none.
Preparation and its internal replay also retain their original shared Work.

Unchanged limits: one finite absolute deadline; 200,000 operations; 8,192-bit
rational results; 25 coordinates; 32 rows; eight activities/blocks and omitted
rows; 4,096 expression visits; source-expression depth 64; degree two; 512
polynomial terms; bounded chain lengths and rational endpoint requirements.
The extra validation is charged rather than given a fresh allowance. Earlier
refusal within the same budget is possible. There is no speed claim or hard
wall/memory guarantee for an individual import or integer operation. Stable
trusted class definitions and no concurrent mutation remain assumptions.

## Tests and preserved evidence

Added `tests/test_detached_replay.py`: 13 test functions declaring 26 pytest
cases through two replay fixtures and one two-component parameter. This is a
static count, not collection or execution. Its small loops cover every outer
proof field; every captured/theorem field; nested source/role/block values;
metadata and endpoint/original-point traps; primitive and dataclass subclasses;
malformed Fraction components; noncanonical/invalid denominators; one-kilobyte
over-limit integer components; and wrong tuple dimensions. Rejected custom
objects must have zero callback invocations. No giant vectors or timing
assertions were added. Valid roundtrip, omitted-row bound-only and full-source
infeasibility roundtrips are included.

Both old test files are byte-identical to their preimages. The user reports
that the old 22 tests passed within a 248-pass batch. That remains pre-repair
evidence; it does not qualify this delta. No old receipt or review was edited.

Eight before files (all six original Python files and the original handoff/
coverage) were preserved under `chain-certificates-ec-r3-02-before-*`, with
exact hashes in `chain-certificates-ec-r3-02-before.json`. The original handoff
and coverage JSON remain unchanged; their implementation hashes describe the
pre-repair package. Use this delta's JSON for current source identities.

## Static checks actually run

`python3 -I -B - <<'PY' ... PY` was used only with standard-library `ast`,
`pathlib`, `hashlib` and `json` to read/write the assigned work files, preserve
preimages, parse scoped source text and compare identities. No project code was
imported or evaluated. All seven package/test Python files parse. The four
implementation files contain zero assertions. AST inspection finds one Work
constructor per public replay wrapper and none in either private replay.

Selected original source, mathematical and preparation function ASTs remain
identical: source capture/parser/root/evaluation/feasibility, product costs,
counts/enumeration/independent floor/point reconstruction/core/preparation,
and chain recognition/preparation. Their exact inventory and before/current
file hashes are in `chain-certificates-ec-r3-02-delta.json`.

No test was collected or run, including the new traps and optimized Python.
No project/native import, solver, build, benchmark, CI inspection or heavy job
ran. D0/S0, archives, old snapshots, reports, defaults, source admission,
energy/transport/value/count modules and root adapters were not edited.

## Targeted commands proposed for root — all UNRUN

Use the root's existing pinned features/modeling import context from the prior
guarded batch, without a new runtime, loader or path scheme. Root retains
guarded execution and commissions a fresh independent next review round.

```bash
python -m pytest -q solver_improvements/consolidated/features/chain_certificates/tests/test_detached_replay.py
python -m pytest -q solver_improvements/consolidated/features/chain_certificates/tests/test_products.py solver_improvements/consolidated/features/chain_certificates/tests/test_steady_chain.py
python -O -m pytest -q solver_improvements/consolidated/features/chain_certificates/tests/test_detached_replay.py
```

Public APIs and proof authorities are unchanged. Existing guarded native
finalizers still own raw admission, source/column association, original
validation, deadline enforcement and publication. No native consumer, parity,
performance or default-promotion qualification follows from this repair.
