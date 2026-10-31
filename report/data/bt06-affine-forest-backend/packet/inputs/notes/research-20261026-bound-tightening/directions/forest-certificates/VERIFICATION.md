Current parent status, 2026-10-26: the complete corrected r2 package has
two terminal independent mathematical passes. See
[ACCEPTED.md](../../reviews/ACCEPTED.md) for frozen hashes, scope and
remaining value objections. The author/development records below are
historical; their 0/2 labels describe snapshot-time status.

# Targeted author verification of FCERT

2026-10-26. These are author checks, **not independent mathematical reviews**.
FCERT0--FCERT4, FCERT-X1--X5, all supporting arguments, and all cost claims
remain at 0 / 2 reviews. Two distinct independent mathematical reviewers
must cover them before promotion. No child agents were used.

## Commands actually run

From `/home/sgusev/repo/minlp-notes`, the final checker command was:

```
python3 -B research-20261026-bound-tightening/directions/forest-certificates/check_exact.py
```

It exited zero. It was also run during development before adding the final
flat-optimum, rational-chain, and actual-row boundary cases; those earlier
runs passed too. The final output was:

```
exact vertex cases: 160; feasible 77; Farkas 83; dual/cutoff/corruption checks PASS
unbounded price intervals, nonoptimal rejection, cycle rejection PASS
interior flat optimum and tied equality price PASS
n=16: star primal 176, star dual 115, infeasible-chain 270 counted visits/edges
n=64: star primal 704, star dual 451, infeasible-chain 1086 counted visits/edges
n=256: star primal 2816, star dual 1795, infeasible-chain 4350 counted visits/edges
n=1024: star primal 11264, star dual 7171, infeasible-chain 17406 counted visits/edges
rational-price chain n=16: max output numerator/denominator bits 53
rational-price chain n=64: max output numerator/denominator bits 213
rational-price chain n=256: max output numerator/denominator bits 851
fixed-input McCormick cutoff contradiction and bound provenance PASS
empty systems PASS; all targeted author checks PASS
```

The following assigned-file syntax/whitespace check was run and exited zero:

```
python3 -B - <<'PY'
import ast
from pathlib import Path
p = Path('research-20261026-bound-tightening/directions/forest-certificates')
ast.parse((p / 'check_exact.py').read_text())
for path in p.iterdir():
    if path.is_file():
        data = path.read_text()
        assert data.endswith('\n'), path
        assert not any(line.rstrip() != line for line in data.splitlines()), path
print('assigned checker AST and assigned-file whitespace PASS')
PY
```

A final targeted `git diff --check --` and `git status --short --` were
restricted to this output directory. The diff check does not inspect
untracked file contents, so the explicit whitespace check above covers
those contents. Source SHA256 reads and bounded local `rg`/`sed`/`cat`
inspection are recorded in LOCAL-AUDIT.md. No project-wide verification,
CI status/log inspection, external service, download, or installation was
performed. These local results make no statement about CI.

## Parent revision after first-round reports

Both first-round reports pass the normalized interval, Farkas and price
algorithms. They require complete bit/output accounting to retain the raw
input and source-map lengths, and to bound denominator *binary length*.
The live note now distinguishes H,L for the normalized slice from
H_raw,L_raw for preprocessing and original-coordinate output. Its complete
arithmetic bound is T(H)+O(H_raw), and its complete polynomial bit bound
includes the raw/source data, supplied primal and cutoff. The original
normalized checker is unchanged. This repaired accounting and the new raw
scope examples require a fresh full independent pair; no acceptance of
the live revision is inferred from the first-round reports.

Actual additional parent command:

```
python3 -B research-20261026-bound-tightening/directions/forest-certificates/check_raw_scope.py
```

Exit 0: six raw-cancellation/zero-reading/denominator-bit/mapped-optimal-
price/mapped-cutoff-contradiction boundaries. RAW-SCOPE.md states the exact
families and the output-size necessity argument. These new supporting
claims need both fresh reviewers. No normalized algorithm was changed or
retested merely for the prose accounting changes.

## Original author checker implementation

`check_exact.py` is self-contained standard-library Python using
`fractions.Fraction`, symbolic unbounded endpoints, and iterative traversals.
It contains no solver integration, fast minimization producer, FM imports,
or external package dependency. Its prototype implements:

- Forest recognition and interval feasibility/reconstruction, with arbitrary
  nonzero rational coefficient signs and equality/inequality factors.
- Scalar endpoint-provenance nodes and reverse accumulation into an explicit
  original-row Farkas vector, checked by an independent row-sum routine.
- The complementary-price forest, exact activity classification, free or
  nonnegative/unbounded prices, and the singleton bound-normal branch.
- Independent sparse checks of primal feasibility, multiplier signs,
  stationarity, complementarity, and primal/dual objective equality.
- The extra dense-cutoff row with multiplier one and exact strictly negative
  combined RHS. The tiny tests include a nonzero objective constant.

The independent tiny minimizer enumerates all subsets of n input rows/bounds,
solves their rational square systems by Gaussian elimination, rejects singular
systems, and keeps exactly feasible vertices. Equalities are included in the
active-equation candidates and checked again in feasibility. Finite original
bounds make a nonempty feasible set compact; lower-dimensional polytopes still
have vertices defined by n independent active rows, including singleton bounds.
The tiny enumerator and interval algorithm share only row data and simple
feasibility evaluation; the enumerator does not use interval messages or price
conditions. It supplies optimum points for tests only and has no fast cost claim.

## Coverage by candidate ID

| IDs | Targeted coverage | Limit |
|---|---|---|
| FCERT0 | 160 compact LPs against exhaustive rational vertices; four explicit extended-interval cases; disconnected/isolated/singleton/constant cases; stars and chains | Does not exhaust rational inputs or all unbounded trees |
| FCERT1 | All 83 infeasible tiny cases checked as actual weighted-row contradictions; initial l>u and false constant rows; n+1-entry chain certificates through n=1024 | Does not replace the provenance identity/DAG proof |
| FCERT2 | All 77 feasible tiny LPs get exact optimum duals; feasible nonoptimal tree witnesses are rejected when encountered; explicit interior nonoptimum rejection; interior point of a flat optimum face; rational-price chains | Tiny optima mostly vertices; flat interior case supplied separately; no FM producer execution |
| FCERT3 | Every feasible tiny optimum gets a strict cutoff contradiction and equality-cutoff attainer; fixed-input McCormick source tie, fixed equalities, nonunit inequality/equality source normalization, and empty absorbed interval | Generic actual-row mapper is specified mathematically; code checks explicit mappings rather than implementing a general row registry |
| FCERT4 | Visit/reference ledgers for stars/chains; output rational lengths on three chain sizes; AST/whitespace | Counts are finite structural diagnostics, not measurements of all arithmetic or a complexity proof; bit-size proof remains unreviewed |
| FCERT-X1--X5 | Singleton positive/negative costs, no Slater equality chain, high-arity mixed signs, flat/tied optimum, disconnected singleton, negative repair, actual source mapping, cycle rejection, empty system | All examples require independent review, including any interpretation beyond their exact identities |

The 160 tiny cases consist of ten explicit boundary cases and 150 seeded
rational forests (`random.Random(20261026)`) with one to four variables.
Each new nonunary factor introduces fresh variables and at most one already
used variable, so its incidence graph is a forest. Random unary factors do
not create a cycle. Objective coefficients, row signs, equality/inequality
choices, rational denominators, and zero-width domains vary. The checker
also recognizes and rejects an explicitly cyclic representation.

For each feasible tiny case, perturbing one bound multiplier must fail the
independent verifier. This checks that a returned optimum value alone is
not accepted as a certificate. The verifier also enforces vector lengths;
strict multiplier signs and original row types are checked directly.
For infeasible cases, every returned row multiplier is checked for its
permitted sign and every coefficient must cancel exactly, with a strictly
negative RHS. No feasibility tolerance appears.

The long infeasible chain is arranged so the contradiction reaches the
root through the full equality path, not just an immediate false leaf row.
The returned vector has exactly n+1 nonzero entries. The rational-price
chain has a singleton first variable, otherwise interior zero coordinates,
and signed fractional equality coefficients. It exercises long free-price
propagation; the reported bit counts are output numerator/denominator
lengths, not total resident memory or maximum arithmetic intermediates.

## Scope and handoff

The proof is deliberately independent of persistent-message derivatives.
No H-vector is attached to a message. The direct Farkas pass and added
price-recovery work have linear draft proofs; the full near-linear
minimum/primal/dual output bound is conditional on the frozen FM0--FM6
claims and their specified arithmetic discipline. Neither these finite
checks nor the local literature comparison constitute either required
independent review.

Only RESULTS.md, LOCAL-AUDIT.md, check_exact.py, and VERIFICATION.md were
written, all under directions/forest-certificates. No producer, global
research register, review record, or other concurrent output was edited.
