# Targeted author verification

2026-10-26. These checks support the unreviewed FM0--FM6 candidates in
`RESULTS.md`. They do not prove the general complexity or bit bounds and
do not count as either of the two required independent mathematical reviews.
No solver integration, external research, downloads, installations,
project-wide verification, CI inspection, or child agents were used.

## Exact checker command and observed result

Run from `/home/sgusev/repo/minlp-notes`:

```
python3 -u research-20261026-bound-tightening/directions/fast-forest-messages/check_exact.py
```

Final run: **exit 0**. Exact output:

```
persistent primitive cases: 100
PL operation / binary traceback cases: 150
nested mixed merges / saved-root checks: (620, 1240)
tiny forest LPs versus exhaustive vertices: 180 feasible: 112
zero, empty, singleton, flat, signs, dense objective, branching, cycle checks: PASS
rational signed equality traceback (stages, max numerator/denominator bits): (48, 77)
chain (stages, explicit variable pieces, small-side scanned segments, allocated nodes):
(16, 136, 32, 145)
(32, 528, 64, 327)
(64, 2080, 128, 725)
(128, 8256, 256, 1587)
weight-ledger and truncation checks: PASS
ALL TARGETED CHECKS PASSED (author checks, not independent review)
```

Earlier development runs of the same targeted script also passed. The
first run, before adding nested mixed trees and the signed rational chain,
was invoked without `-u`. The final output above is from the final checker
source, not an extrapolation from the earlier smaller suite. The last
changes after that run were prose only.

Final tested checker SHA-256:

```
9c6245b519cedef23d1f2308c168f1fac566d40cbc860cf95b525adac705c8b9
```

## What the checks cover

**FM0--FM1: representation and primitives.** One hundred seeded rational
convex functions test AVL invariants, strict slope order, aggregate lengths
and integrals, eight split/clip positions each, inverse argument changes,
and composition of two reversing affine tags with nonzero slope offsets.
Old roots are checked after the transformations. Each test uses positive
rational lengths and distinct canonical slopes.

**FM0 and FM3: scalar operations and reconstruction.** One hundred fifty
seeded pairs include singleton operands, negative and positive slopes,
ties across operands, flat segments, and empty domain intersections.
Convolution values are compared with the sibling explicit-list checker.
For each pair, binary traceback is checked at 21 rational totals against
the exact convolution value. Addition and prefix minima are checked at
additional rational points; original operand roots are checked unchanged.

**FM0--FM2: nested composition.** Twenty trees with 32 initial PL functions
each perform 620 nested additions/convolutions, with intervening clips,
prefix extensions, rational scaling, and negative argument changes.
Explicit PL functions from the sibling checker provide a separate list
representation reference. Every resulting reference knot and additional
rational points are compared. All 1,240 saved operand roots are checked
after later operations. This exercises accumulated lazy tags and
structural sharing across operation types, beyond single primitive calls.

**FM3--FM4: full forests.** There are 180 seeded forest LPs, 45 each with
one through four variables. They include arbitrary-sign fractional row
coefficients, equality and inequality rows, high-degree factors, branching
variables, singleton intervals, unary rows, infeasibility, and signed
objectives. The prototype minimum is compared with exhaustive rational
vertex enumeration: 112 are feasible and 68 are infeasible. For every
reported feasible solution the checker verifies all original intervals,
row activities, and equality of its objective with the returned minimum.

Additional explicit cases cover the empty system, false constant rows,
zero coefficients, an empty supplied interval, unary equality inversion,
disjoint message domains at a variable, a flat minimizing interval,
singleton convolution traceback, the inherited dense-objective example,
and rejection of a cyclic incidence graph. A seven-variable tree with
degree-three row factors and a degree-three variable is compared with
the sibling explicit forest implementation and checked against every
original row. This last comparison is not exhaustive vertex enumeration.

**FM3 and FM5: rational traceback.** A 48-row equality chain uses changing
signed fractional coefficients and RHSs, a fixed rational root, and wide
finite intervals. Its entire reconstructed vector is compared with the
direct rational recurrence. The observed maximum numerator/denominator
length is 77 bits. This is a finite exact-output check, not evidence that
77 bits or linear bit growth bounds the general model.

**FM2 and the inherited FC5 stress family.** Four equality chains are
rooted so their upward variable messages have one through N distinct
slopes. The checker verifies the inherited `N(N+1)/2` explicit variable
piece count. It checks `p_small<=weight_small`, weight doubling at each
charged merge, and a total weight charge at most `W*bit_length(W)`.
It also clips a 64-piece function to one piece while retaining weight
1000, then adds a two-piece function of weight 2. This exercises selection
by immutable weight even when the selected small side has more current
pieces than the other side.

The reported node counts count **all `Node` constructions during the
chain oracle call**, including copying done by traceback queries and
assertions. They exclude graph/expression records and later audit
inspection. A node stores several rational fields, whereas a list piece
has a different constant storage cost. The numbers therefore are not
byte-memory ratios. The counts and the small-side scans are observations
on these four special chains, not an empirical proof of the asymptotic
theorem or a runtime benchmark. No wall-clock speedup was measured.

## Reference independence and implementation limits

The checker is standard-library Python with `fractions.Fraction` and a
deterministic persistent AVL tree. It implements the proposed upward
operations and old-root traceback, including the simultaneous position
and slope searches. It is research checking code, not a production API.
Inputs in its checks are explicitly constructed `Fraction` objects.

For a tiny independent algorithmic reference it reads
`../forest-cutoff/check_exact.py` with `runpy.run_path`, using that file's
exact Gaussian-elimination vertex enumeration. Its main suite is not
executed and no bytecode file is written. Scalar/list and the larger
branching-tree comparisons also use that sibling file, so they share
the mathematical min-sum decomposition; those comparisons provide less
independent confidence than vertex enumeration. Neither reference was
authored by an independent reviewer for this new direction.

The sibling checker's observed SHA-256 is
`a4f87f7d6ef770e8b774c81947fc8e8ad244d882120e1d537479c98314281378`.
Its possible later modification by concurrent work should be considered
when reproducing these results. The author did not run its whole suite.

Tests do not exhaust rational inputs, forest sizes, all AVL shapes, or
all cancellation histories. They do not prove the bit bound on lazy
tags, amortized charges, or traceback complexity. Those obligations are
addressed by the candidate proofs and remain especially important for
the two independent reviewers.

## Other scoped commands and file boundary

The following preservation and scope commands were actually run:

```
sha256sum research-20261026-bound-tightening/directions/fast-forest-messages/PROPOSAL.md
git diff --check -- research-20261026-bound-tightening/directions/fast-forest-messages/PROPOSAL.md
git status --short -- research-20261026-bound-tightening/directions/fast-forest-messages
```

The proposal hash before and after work was
`c10e27deec74c7eca986649aa1474696b5f7f93f9ce48f45a64ffdbbf8cca88c`.
The scoped diff command exited 0 with no output. The scoped status
showed this direction as untracked; it does not certify other repository
changes or check whitespace in new untracked files. Source inspection
used only local `rg`, `sed`, `cat`, `wc`, and hash commands, as detailed
in `LOCAL-AUDIT.md`.

The only authored files are `RESULTS.md`, `check_exact.py`,
`VERIFICATION.md`, and `LOCAL-AUDIT.md` in this direction. The inherited
`PROPOSAL.md` is unchanged. No manuscript build or CI check was run, and
none is implied by the passing targeted checker.

A final inline `python3 -` check using only `pathlib` and `hashlib`
asserted that the directory contains exactly those four new files plus
`PROPOSAL.md`, checked final newlines and absence of trailing whitespace,
and rechecked the proposal and checker hashes. It exited 0 and printed:

```
Only the four permitted new files plus unchanged PROPOSAL.md; newline/whitespace checks: PASS
Final checker SHA256: 9c6245b519cedef23d1f2308c168f1fac566d40cbc860cf95b525adac705c8b9
```

That inspection preceded this prose-only recording of its result; no
checker code changed afterward.

## Independent review handoff

Coverage is **0 / 2 for FM0, FM1, FM2, FM3, FM4, FM5, and FM6**, including
supporting claims, examples, and costs. The researcher is not one of the
two independent reviewers and did not spawn reviewers.

The parent should provide the full original task, proposal, these four
files, and antecedent drafts to each reviewer. Specific targets:

- Check every domain endpoint and singleton branch in FM0, especially a
  decreasing convolution extended past its upper endpoint by a prefix.
- Check that FM1's lazy reversal, tag order, AVL join, split telescoping,
  coalescence, and copying costs work simultaneously.
- Challenge FM2's disjoint-atom expression tree, partial accumulators,
  prefix budget, clipping, and distinction between active pieces and
  allocated persistent nodes.
- Check FM3's right-minus-left derivative, both endpoint conventions,
  coincident/reflected knots, flat minima, and logarithmic-squared rank
  search cost.
- Verify FM4's original-row reconstruction and exact objective ownership,
  rather than only its root value.
- Challenge FM5's canonical polygon argument, intermediate semantic
  numbers, nonoverlapping lazy histories, cancellation, and affine
  traceback bit bound. No near-linear bit-time claim is made.
- Audit FM6's conditional repeated-call multiplication, witness output
  storage, and novelty limits against any matching locally retained
  tree-TV or convex-flow source.

## Parent reconciliation in progress

Both full review tasks are terminal with no pending child runs and their
positive mathematical reports are reconciled in `../../reviews/ACCEPTED.md`.
The additional focused cost/bit report is positive; its task was last active
and is not counted as a completed third review. The live RESULTS.md now
applies the empty-W convention and adds the AVL fragment-height induction
and repeated-call input-bit scope clarifications. The prototype is unchanged.
It is finite research checking code with recursive traceback, not an
unrestricted practical API; a scalable implementation would need an explicit
expression-frame stack. No claim of solver integration is made.

Record both reviewers' coverage by ID, all corrections, and unresolved
objections before promoting any claim. Substantive revisions require
fresh independent rounds for the affected claims.
