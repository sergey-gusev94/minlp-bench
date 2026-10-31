Current parent status: the complete FB0--FB6 package has two terminal
independent full mathematical passes, reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). The author/source record below
is historical; original 0/2 markings describe snapshot-time coverage.
No mathematical statement or checker changed after r1; only status and
the now-completed FNR baseline reference changed. Priority and practical
performance remain unestablished.

# Exact author verification for FB0--FB6

2026-10-26. **All results, helpers, examples, counterexamples, costs, bit
bounds and checker interpretations remain 0 / 2.** These finite author
checks are not mathematical proofs or either independent review. The parent
must assign two full independent reviewers. Source comparison is separate.
No solver integration, external research, network, downloads, installations,
children, project-wide verification or CI inspection was used.

## Final targeted command and result

From `/home/sgusev/repo/minlp-notes`:

```sh
python3 -B -u research-20261026-bound-tightening/directions/fast-forest-bulk/check_exact.py > research-20261026-bound-tightening/directions/fast-forest-bulk/scratch/check-output.txt
```

Exit **0**. Saved output:

```text
exact bulk pairs / saved overlay histories: (240, 240)
actual-piece/weight inversion, tied/flat, asymmetric addition: PASS
nested mixed operations / retained overlays: (63, 35)
tiny forest LPs versus frozen exhaustive vertices: (180, 112)
empty, singleton, signs, high arity, branching, cutoff, cycle fixtures: PASS
signed rational chain (stages, max output bits): (48, 77)
explicit-stack chain (stages, returned coordinates): (1100, 1101)
bulk union allocation observations (m,n,cost nodes,overlay nodes,enumerated):
(1, 256, 16, 33, 1)
(8, 256, 70, 99, 8)
(64, 256, 411, 552, 64)
(256, 256, 1015, 1526, 256)
ALL TARGETED CHECKS PASSED; all FB claims remain 0/2
```

Final tested `check_exact.py` SHA-256:

```text
a9864a357440f6a6afa8570f92759157654836a23206829fbe2d69b8e848f736
```

An earlier unredirected run of the final code also exited 0 with identical
output. The initial development run failed because the **test's** knot-set
helper called rank selection on an empty singleton tree. The helper was
corrected to return the singleton coordinate; both subsequent full targeted
runs above passed. This was a checker-harness correction, not evidence of a
bulk or overlay algorithm failure. No algorithm code changed after the
final logged run.

## What is implemented and checked

The checker uses only the Python standard library and `fractions.Fraction`.
Its new code implements bulk sorted-slope union, bulk coordinate addition,
paired AVL split/join/rebalancing with pure-view and mixed annotations,
colored-prefix traceback, and explicit expression-stack reconstruction.
It reads frozen dependencies with `runpy.run_path`, checks their SHA-256
values and does not run their `main` suites or create bytecode:

- `../../reviews/inputs/fast-forest-messages-r1/check_exact.py`:
  `9c6245b519cedef23d1f2308c168f1fac566d40cbc860cf95b525adac705c8b9`.
- `../../reviews/inputs/fast-forest-messages-r1/reference_forest_check.py`:
  `a4f87f7d6ef770e8b774c81947fc8e8ad244d882120e1d537479c98314281378`.

The frozen FM cost primitives, immutable expression record, graph/upward
forest scaffold and finite fixture generators are reused read-only.
The scaffold's `binary` and `traceback` names are replaced only in its
private in-memory globals, so all forest fixture solves use the new bulk
operations and allocation overlays. The old immutable-weight insertion and
binary-search traceback routines remain in the imported module but are not
the algorithms used by those forest solves. One inherited direct boundary
assertion still checks the old singleton-split helper; new singleton overlay
behavior is checked independently in the new pair suite. This code is a
research prototype, not a solver or unrestricted production interface.

**Pair checks.** There are 240 seeded rational pairs with 0--12 pieces,
nonuniform capacities, negative/zero/positive slopes, rational domain starts,
and signed argument maps that exercise pending reversals/scalings. Every
17th pair shares the exact same cost-root pointer. The reference explicitly
sorts uncoalesced `(slope,current_child,capacity)` records and fills by that
order. At all output knots, 20 rational totals and additional strict
interior portions of both halves of every tied slope, the checker compares
values, exact first-child-priority allocations, child domains, coordinate
sums and the at-least-one-old-knot property. These are **not** first-minimizer
comparisons: first-child priority can choose a different minimizer from FM3.

Addition is checked at input knots inside the common domain and 18 rational
points, with empty/singleton branches included. AVL balance, canonical strict
slopes, lengths and integrals are checked on outputs. Mixed annotations must
align with their cost children and sum f capacities; Pure annotations must
have the specified current color. The suite saves all 240 overlays and
operand/output cost roots, then applies negative maps, clipping, prefixing
and newer self-convolutions. It rechecks old leaves and all saved allocation
queries after all later work, including when inputs share pointers.

**Specific asymmetric examples.** A high-weight function is clipped from
96 pieces to one and added to a two-piece weight-2 operand. The smaller
actual side is chosen despite opposite immutable-weight order. A zero-slope
capacity-2/capacity-9 pair checks left-child-first filling at 45 totals.
A 257-piece versus two-piece common-domain addition checks old knots and
new cuts through pieces. These examples, their semantics and claimed costs
are all new unreviewed FB statements; numerical checks do not approve them.

**Nested operations.** A tree of 64 four-piece functions performs 63
seeded additions/convolutions. Every merge is followed by a signed rational
map, a possibly extending prefix minimum and clipping. An explicit PL list
from the frozen FC reference checks values at reference knots. All 35 saved
convolution overlays are later queried at 13 totals after other operations.
This shares the scalar-message mathematics with the candidate and supplies
less independent confidence than an original LP vertex check.

**Forests.** The inherited fixture generator supplies 180 signed rational
forests on one through four variables. The new algorithm's minimum agrees
exactly with exhaustive rational LP vertex enumeration: 112 are feasible
and 68 infeasible. Each feasible full vector is checked against every
original interval, row and objective. This covers equalities, inequalities,
high-arity factors, row/variable branching, fractional signs, singleton
bounds and infeasibility. Inherited explicit fixtures additionally check
empty systems, true/false constant rows, zero coefficients, empty intervals,
unary equality inversion, disjoint domains, flat minima, a dense-objective
example, a branching seven-variable tree and cyclic-incidence rejection.

The 48-stage signed rational equality chain exactly matches its direct
coordinate recurrence; its observed largest numerator/denominator is 77
bits. This does not prove any general bit bound. A separate 1,100-row
identity chain has one fixed `1/7` root and bounded other variables; all
1,101 returned coordinates equal `1/7`. It runs without increasing Python's
normal recursion limit because expression traceback is an explicit stack.
It checks this particular depth, not arbitrary production scalability.

**Allocation observations.** The last four tuples count cost Node
constructors, overlay constructors and enumerated small records **during
one bulk convolution call**, after building its inputs and before later
inspection. Cost counters include lazy exposures and all temporary cost
nodes executed by that call; overlay counters include all wrappers,
annotations and discarded temporary records. They exclude input construction,
arrays/scalars, expression/graph records and assertion inspection outside
the measured call. Those excluded objects are included separately in the
candidate theoretical bounds. Nodes and overlays contain different fields;
these tuples are not byte-memory ratios. They establish no big-O bound,
optimality, wall time or practical solver speedup. FB1--FB5's constructive
proofs, rather than counters, carry those unreviewed claims.

## Limits and required review

The prototype takes already constructed Fraction data with unique variable
indices in each row dictionary. Raw input reading, duplicate-index
aggregation, external lift interval/RHS evaluation and c0 addition have
explicit costs in RESULTS but are not a new parser/evaluator implementation
here. Root minima, all n coordinates and exact row/objective checks are
executed. No external LP solver is used; exhaustive vertex enumeration is
only for tiny references and is not the candidate algorithm.

The code reuses reviewed primitives; finite checks do not independently
prove the split/join interface. The new overlay and bulk routines are
unreviewed, as are the mathematical all-allocation Jensen bound, entropy
comparison when actual count/weight orders disagree, canonical and historical
bit bounds, full raw-input/output costs and the source interpretations.
No general asymptotic conclusion follows from seeded random examples or
four allocation observations. Parent reviewers need to attack the entire
proof chain separately, including all supporting claims, not just run this
script or perform source comparisons.

## Scope and reproducibility checks actually run

Read-only source inspection used `cat`, bounded `sed`/`rg`, `cmp`, `diff`,
`wc` and `sha256sum`, as described in LOCAL-AUDIT. The current/frozen FM
checker `cmp` exited 0; intentional live/frozen prose `diff` commands exited
1 and showed the documented reconciliation edits. `rg --files -g AGENTS.md`
on the directions subtree exited 1 with no matches (no deeper instruction
file was found by that bounded search). A scoped `git status --short --
research-20261026-bound-tightening/directions/fast-forest-bulk` showed only
this new direction as untracked. No assertion about concurrent sibling
changes is inferred from that scoped status.

An inline `python3 -B -` command using only `pathlib`, `hashlib` and `json`
recorded 27 selected inspected local source hashes in
`scratch/source-hashes.json`, including the two frozen runtime dependencies,
live FM/FC notes and required old paper/study passages. It printed:

```text
Recorded 27 local source hashes; no source files written
```

The final inline `python3 -B -` check used `pathlib` and `hashlib` to assert
the exact six-file boundary, final newlines, absence of trailing whitespace,
the tested checker hash and the final logged PASS marker. It exited 0:

```text
Six assigned-direction files only; newlines/whitespace, tested checker hash and final log: PASS
```

This paragraph records that completed check; no checker code changed
afterward. All authored files are restricted to this direction and its
`scratch/`. No manuscript build, solver benchmark, project-wide test, CI
status or CI log was run or inspected.
