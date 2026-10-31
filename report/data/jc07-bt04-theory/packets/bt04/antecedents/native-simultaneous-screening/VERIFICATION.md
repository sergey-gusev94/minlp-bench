Current parent status: the complete NS0--NS6 package has two terminal
independent full passes, reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). This author/source record is
historical; its 0/2 labels describe snapshot-time status, not current
coverage. Practical value and priority remain unresolved.

# Targeted author verification and handoff

2026-10-26. **NS0--NS6 and all supporting lemmas, examples, baseline/cost
claims and interpretations remain at 0 / 2 independent mathematical
reviews.** Parent must assign two independent full reviewers. No reviews
were requested or agents spawned by this author. Passing author checks
does not establish the theorem, practical value, or publication novelty.

## Files and scope

- RESULTS.md: literal native model; exact directed-interval proof;
  all-singleton flow/star/affine decisions; T5 meaning and future objective
  ceiling; raw arithmetic/bit/acquisition/output accounting; native tree
  noncomposition and cyclic true-marginal obstruction; limits.
- LOCAL-AUDIT.md: mandatory final/October 3/September 22 comparison,
  current-study and retained primary-source comparison, value objections,
  and exact independent-review coverage requested from the parent.
- check_exact.py: standard-library Fraction checker with interval messages,
  stored-message reconstruction, independent bounded circulation and tiny
  exhaustive rational LP vertices. No solver/dependency is needed.
- scratch/check-output.txt: captured output of the final recorded check.

Every write is beneath directions/native-simultaneous-screening. Sibling
and older files were preserved. No network/download/install, solver
integration, project-wide verification, or CI status/log inspection was
performed. Read-only source discovery/inspection used pwd, rg, find, cat,
sed, head, git status and wc; discovery output truncation is disclosed in
LOCAL-AUDIT.md. Those reads are not claimed as mathematical verification.

## Commands actually run

From `/home/sgusev/repo/minlp-notes`:

```
python3 -B research-20261026-bound-tightening/directions/native-simultaneous-screening/check_exact.py
```

First execution: exit 1, `KeyError: ('affine',)` in the author's summary
counter. The fixture action map used a string for its affine-only key,
while the summary used a tuple. Changed the map to the tuple convention.
Before rerunning, also made the forest solver reject an empty factor range
explicitly, before subtracting interval endpoints. An inconsistent range
must not become apparently feasible by subtracting a wide child interval.
That case now has a dedicated exact assertion.

Second execution of the same command: exit 0. It reported 344 seeded
forest fixtures and 3,449 singleton flag comparisons, 233 feasible and
87 infeasible bases among the first 320, and all boundary checks passed.

After adding tiny-LP comparisons of the **cavity** intervals as well as
full projections, plus explicit empty-range/empty-box/constant-row cases,
ran:

```
python3 -B research-20261026-bound-tightening/directions/native-simultaneous-screening/check_exact.py > research-20261026-bound-tightening/directions/native-simultaneous-screening/scratch/check-output.txt
```

Exit 0. Read the captured file with:

```
cat research-20261026-bound-tightening/directions/native-simultaneous-screening/scratch/check-output.txt
```

Final recorded output:

```
PASS: 344 seeded native forest fixtures; 3449 singleton flags checked
PASS: first 320 fixtures: 233 feasible bases, 87 infeasible bases
PASS: 24 tiny fixtures + tree example: LP vertices check flags, full/cavity intervals
PASS: tree noncomposition; cyclic true-marginal obstruction; exact reconstruction
PASS: empty/zero/unary/signed/missing/equality/range/cutoff/parallel/raw-bit boundaries
PASS: high-arity operand counts [(1, 13), (8, 90), (64, 706), (512, 5634)]; iterative depth 1200
AUTHOR CHECKS ONLY: NS0--NS6 and all support/cost claims remain 0/2 reviews
```

No project-wide checks or CI checks were run. All numerical assertions
use exact Fraction/integer arithmetic and exact equality/order tests.

A final scoped inline `python3 -B -` command parsed check_exact.py with
`ast.parse`, checked balanced Markdown fences, the literal `0 / 2` status
and absence of trailing whitespace in the three Markdown files, then listed
files beneath this directory with pathlib. Exit 0:
`PASS: checker syntax; Markdown fences, review-status labels, trailing whitespace`.
The listing contained exactly the five files above. This is a local
format/syntax check, not an additional mathematical or CI check.

## What the checks independently compare

1. Each random fixture's base feasibility and every flow, concentration-star
   and representative affine-only singleton flag are compared against exact
   bounded circulation with a super-source/sink lower-bound reduction and
   breadth-first augmenting paths. The flow oracle uses neither tree
   messages nor the native flag formulas. Distinct residual edge records
   preserve parallel and oppositely directed arcs. Attributes are solved
   independently in this oracle too, as required by the tested native rows.
2. On 24 additional small fixtures with at most three product variables
   per attribute, and the two-edge tree example, exhaustively enumerate
   full-rank active sets of the bounded rational LP. Check every singleton
   feasibility flag and every full projection endpoint. For feasible bases,
   removing each incident factor and enumerating its remaining polytope
   also checks each variable-to-factor cavity endpoint. A bounded nonempty
   polytope has vertices, so this is a distinct exact finite reference on
   these fixtures; it is not grid sampling.
3. For every successful random query, reconstruct its attaining lift from
   the stored directed messages, rerooting at the forced edge variable or
   pool factor. Reuse the base solution elsewhere. Check every interval,
   factor row and forced target exactly. Tree/cycle examples also check
   their specified native feed-mass/quality data. Failed flags are compared
   with feasibility oracles, not interpreted as profitable OBBT calls.
4. NS5: both flows pass, concentration fails, full intervals are
   `[1/4,1/2]`, and jointly forcing both flows is infeasible. NS6: actual
   fibers and base lift pass; all outlet-flow singletons pass; exactly
   the A concentration star fails among the stated singletons. Its target
   sum equals M_A. The stated true projection endpoints are feasible and
   slightly exterior points are infeasible. Pair equations (4) provide
   the complete interval proof in RESULTS.md; exterior sampling alone
   would not prove it. The interval solver rejects this cyclic graph.
5. Dedicated boundaries check zero products/attributes, degree-zero pool
   and terminal rows, zero physical flows, signed concentration fibers,
   singleton boxes, equalities/ranges/missing sides, impossible constant
   and improper ranges, a false affine/cutoff test, a unary lift restriction
   excluding a graph target, and parallel physical arcs. Empty-star and
   affine-only flags are false when base checks fail.
6. Stars of degree 1,8,64,512 count linear interval-operand visits in the
   message core. An iterative 1,200-variable chain reconstructs a fixed-end
   witness without recursion depth assumptions. These finite counts are
   diagnostics for accidental squared-degree loops, not an asymptotic
   complexity proof. Raw cancellation/explicit-zero/denominator examples
   check why raw size and binary denominator length must be retained.

Random fixtures use the evaluated native quality-row interface: physical
edges, flows/boxes, concentrations/boxes, incoming quality totals and
terminal quality-mass ranges. They deliberately include inconsistent totals
to test rejection. They do not constitute a general raw P-form parser or
certify arbitrary source tables, extra rows or unsupported formulations.
The two worked examples have their complete native feed interpretation
written out and checked. One representative affine-only label suffices
for the identical no-product slice; n distinct affine labels have their
separate output cost in the theorem.

## Limits of the checker and open review work

The fixture compiler and reference query enumeration favor clear exhaustive
checks: they scan row incidences and instantiate each query. They are not
an implementation or benchmark of the theorem's complete linear batch.
The exact interval message core uses prefix/suffix scans; reference flow
and vertex enumeration deliberately cost more. No timings or speedup
claim is inferred. Finite checks do not prove the general tree gluing,
raw preprocessing, rational bit bound, T5 quantifiers, acquisition cost,
asymptotic output bound or source novelty.

The complete proof to review is NS0 substitution; NS1 independent interval
subtree projections and both-pass work; NS2 the native edge/star action
charge; NS3 smallest-box/common-witness persistence; NS4 reconstruction and
raw bit/output costs; NS5--NS6 exact boundary derivations. Reviewers must
also challenge whether the contract adds useful theory beyond established
tree consistency and native flow. Whole-block hulls require additional
persistent support checks, and arbitrary unions/cycles are excluded.

Unresolved importance/novelty objections: no native-solver prevalence,
nontrivial pass-rate or net-savings evidence; no superiority to strong
propagation, cached flow sensitivity or physical face witnesses; no cheap
exact optimality acquisition guarantee; possible loss of useful directional
duals; no publication priority. The theorem is a candidate application
contract, with all claims pending two independent full reviews.
