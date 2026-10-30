# Current review status

The full A/B r1 tasks are terminal with no pending child runs, and their
positive scoped mathematical reports are reconciled in
../../reviews/ACCEPTED.md. NB4(b)'s feasible-input assumption is now explicit;
no formula or checker changed. The author record below is historical,
including its original 0/2 labels. Mathematical review does not establish
publication novelty or practical superiority over the stronger baselines.

# Targeted author verification

2026-10-26. **0 / 2 independent mathematical reviews for NB1--NB6,
supporting identities, examples, cost bounds and comparison claims.**
All statements remain candidates. No solver implementation, external
package, network access, installation, project-wide check or CI inspection.

## Exact checker

Command run from /home/sgusev/repo/minlp-notes:

```
python3 research-20261026-bound-tightening/directions/native-model-bridge/check_exact.py
```

Latest result:

```
PASS: 1136 exact assertions; no optimization routine or external package
LP certificate 1/2; original certificate/attainment 2/3; incumbent 1
Checked repaired slice, whole-pool and terminal hull supports, physical faces,
degenerate/signed fibers, cyclic circulation, cut deficit, and integer boundary.
These finite author checks do not replace proofs or two independent reviews.
```

The initial checker run passed 1026 assertions; after adding source-usage
capacity checks and the general NB4(b) endpoint reconstruction checks, the
run above passed 1136. Both used only fractions and itertools from the
Python standard library. There were no failing mathematical checker runs.

Distinct confidence supplied:

- Both original and repaired lifted points meet every listed global row
  and their McCormick fibers. The repair changes an untouched lift and
  preserves source quality mass. Selected core products violate their
  stated constraints when exactified at the supplied projection.
- Twenty-five pairs of selected easy-outlet intervals, including
  asymmetric and singleton intervals, retain the repaired point at its
  exact cutoff level 1/2. The continuum statement is proved in RESULTS,
  not inferred from these samples.
- All coordinates of the two whole-pool support states average to the
  repaired point; their selected flows are identical. Both full terminal
  hull decompositions satisfy exact local product, demand and quality
  rows and have the stated common averages. Pool support states are not
  claimed to satisfy the global terminal rows.
- Explicit exact original points attain cost 2/3 and incumbent cost one.
  Physical endpoint witnesses cover both endpoints of each of the five
  nonlinear inputs at cutoff one, with actual source-usage capacities.
  These checks deliberately expose the stronger existing face-witness
  baseline rather than hide it.
- Rational evaluations check the original lower-bound factorization,
  including qualities 2^-80 and 1-2^-80. The proof separately handles
  p=0,1 without division; finite samples do not prove global minimization.
- Zero-flow and zero-width fibers, signed qualities, and the fractional
  integer-rounding boundary are explicit. The checker does not authorize
  binary rounding of its 1/2 selected coordinate.
- A positive native cut deficit and an explicit cyclic circulation check
  the mapping's boundary, without implementing a flow or LP optimizer.
- NB4(b)'s reconstruction formulas recover asymmetric-endpoint supports,
  unchanged selected columns, correct feed averages, near-zero p, and
  bound-endpoint singleton graph fibers.

Not checked by executable algorithm: general max-flow completeness or
Edmonds--Karp runtime, arbitrary forest message implementation, discovery
peeling, arbitrary hull membership, the general bit bound or any global
hardness reduction. Those rely on the written proofs/antecedents and
need independent mathematical review. No sibling solver/checker was run.

## Assigned-file checks

Also ran this narrow syntax/format/scope check from the repository root:

```
python3 - <<'PY'
from pathlib import Path
import ast
base = Path('research-20261026-bound-tightening/directions/native-model-bridge')
expected = {'RESULTS.md', 'LOCAL-AUDIT.md', 'VERIFICATION.md', 'check_exact.py'}
assert {p.name for p in base.iterdir()} == expected
for path in sorted(base.iterdir()):
    content = path.read_text()
    assert content.endswith('\n'), path
    assert all(line == line.rstrip() for line in content.splitlines()), path
ast.parse((base / 'check_exact.py').read_text())
print('PASS: four assigned files; UTF-8, final newlines, whitespace, Python syntax')
PY
```

It passed with the printed message above. No project-wide test, CI check,
or solver build was run. This is only an assigned-file check.

## Source inspection and scope

Read the four assigned control documents, requested T1--T5 and discovery/
forest/cutoff/face-first/fast-message contracts, final paper sources, the
October 3 and September 22 antecedents, and focused native pooling sources
listed with exact locators in LOCAL-AUDIT.md. Searches used rg --files
for discovery and rg -n/sed for focused inspection, with bounded output
after correcting the initial overbroad listing. The overbroad listing
was filename-only, produced truncated output, and is disclosed in the
audit; no generated solver files were subsequently read.

Only files in this assigned directory were created or modified. Failed
context matches during document patching changed no research statements;
the corrected patch added explicit source capacities and the stronger
physical-face baseline caveat. No other author's files were edited.

## Handoff and unresolved issues

RESULTS.md contains complete candidate proofs and validity scopes for
NB1--NB6, including NB4(b). LOCAL-AUDIT.md contains mandatory prior-work
and baseline comparisons. check_exact.py contains the finite exact checks.

The central mathematical handoff is native circulation/forest repair plus
constant-on-slice objective persistence, and a two-state whole-pool hull
producer with selected outlet flows synchronized across its states. The
main unresolved objection is practical and contribution value: no native
instance here establishes superiority to its strongest cheap global
normalization, and no solver speedup or publication novelty is shown.
All results and costs await two independent mathematical reviews arranged
by the parent; substantive changes require fresh review coverage.
