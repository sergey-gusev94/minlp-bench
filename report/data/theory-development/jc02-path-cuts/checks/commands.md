# Targeted commands and results

All writes are inside this packet. No solver execution/build, performance measurement, experiment dispatch, CI or project-wide check was run. Python scripts are standalone mathematical checks. Root reran all three contributor checkers, so those root replays are not extra independent reviews.

- `python3 -B capture_sources.py`:25 sources/control/template files and7 frozen-baseline Git objects captured; all15 direct global/normalization acceptance pins matched. Notes HEAD recorded only for context.
- `python3 -B checks/independent_examples.py > checks/root-examples.results.json`: PASS exact fan and small-U identities, U3 all4 boundary/mixture triple laws and U128 all4 laws, PSD/RLT, exact gaps, coordinate normalization comparison, U64 weaker-baseline qualification; source threshold zero-constraint nullities. Original contributor output also retained.
- `python3 -B antecedents/checks-fixed.py > checks/root-fixed.results.json`: PASS fan identity basis, all4 U3 laws, gap, all16 reflections, singular/flat/boundary support fixtures and full31-support rational recovery. Exact support minimum −27321378206323/33804903214100000.
- `python3 -B checks-global/check_literal_extension.py > checks/root-global.results.json`: PASS14016 exact assertions for literal transformations, compact pair PSD/RLT including same-variable opposite literals/zero squares, reflected repeated-role physical square coefficient identity, finite distinguishing-color coverage. No full fast PLQ implementation is tested.
- `python3 -B checks/contracts.py > checks/contracts.results.json`: PASS PSD-not-exact-triple counterexample, exact box coefficient-error reserve, uncapped epigraph refusal example, source affine normalization flat-tail compactification fixture, r2 downward-positive-square graph-plus-slack export, and normalized scalar derivative identity.
- From `checks/`: `pdflatex -interaction=nonstopmode -halt-on-error standalone.tex > compile.stdout`: standalone theory component compilation only; this is not the actual report integration/build gate.
- `pdftotext -f16 -l16 -layout <captured fan primary original.pdf> antecedents/fan-primary-page16.txt`: primary fan identity/attribution inspection, not a scientific execution.

Polynomial-time, all-path completeness, all-scale validity and the exact original-contact PLQ invariant require the mathematical proofs and independent complete reviews. Finite sample checks alone do not establish them.

After the material r2 export/report improvements, root reran all four checkers successfully and rebuilt/read back the standalone component (8 pages; no overfull warnings). Final whole review receipts must bind r2 hashes.

R3 adopted compact-only16-support pricing: `python3 -B checks/compact_support.py > checks/compact_support.results.json` passed80 compact reflected fixtures,522 singular-support skips, sign comparison with generic31 and exact feasible-grid lower checks. The two objectives have different normalizations and were not equated. Root reran all5 checkers and rebuilt/read back the standalone component after adoption.

R4 compact sign refinement: `python3 -B checks/compact_sign.py > checks/compact_sign.results.json` passed512 compact reflected cases for four-system sign equivalence against16,80 triple-promised reflected cases for one-system equivalence, and exact Schur-vs-direct support linear systems. Its imported80-case compact reference was run with captured stdout. All6 current topic mathematical checkers were rerun; no native solver or timing was involved.
