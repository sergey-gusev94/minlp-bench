# Targeted checks

Date: 2026-10-26. Scope: `directions/inexact-precision` only.

Command run from `/home/sgusev/repo/minlp-notes`:

```text
python research-20261026-bound-tightening/directions/inexact-precision/check.py
```

Result: exit code 0, with output:

```text
square-envelope exact value cases: 20
segment-repair bracket cases: 9
allocation cases against exhaustive finite-range optimum: 156
rational rounding brackets: 46700; integer-boundary brackets: 6660
nonempty integer-data polytopes for determinant checks: 152
PASS: exact checks; no solver or performance claim
```

The checker uses Python's standard-library `Fraction`, exact enumeration of
pairs of active rows in two dimensions, finite integer allocation enumeration,
and a fixed random seed for small integer-data polytopes. It makes no network
calls and invokes no LP solver. The allocation comparison enumerates levels
0 through 8, corresponding to the stated finite-range engine contract; it is
not a numerical solution of the continuous allocation proof. The rational
rounding checks cover positive, negative and exactly integer supports, and
include the strict-guard counterexample. The square checks include an old
witness that fails after rebuilding and the interior maximum missed by an
incorrect square-parameter corner check.

These are finite diagnostics. The general claims depend on the proofs and
explicit assumptions in `main.md`. They establish no runtime improvement,
publication priority, or independent proof review.

Additional narrow source checks used `rg -n` on the named TeX theorem labels;
they corrected the driver locator to `lem:lp-certificate` and `thm:closure`.
Only local source reads and searches were used for the prior-art comparison.
No project-wide tests were run. CI status and logs were not inspected.

## Parent corrections after first independent review

Command actually run after the live corrections:

```text
python3 -B research-20261026-bound-tightening/directions/inexact-precision/check.py
```

Exit 0, with the same displayed case counts. Added exact boundary assertions
that are not included as new cases in those earlier counters:

- A square secant at a fixed anchor passes the two corresponding endpoint
  pairs but fails a mixed endpoint corner. This verifies why all four
  lower/upper parameter corners must be checked, separately from the
  one-parameter tangent critical-point test.
- A valid level-1 bracket `[0,1]` for integer support 1 need not pass the
  exact-rounded inference tests; `[1/2,1]` after a further level does pass.
  The work claim therefore needs enough available refinement levels.

The corrected rational-input and finite-range text still needs full paired
review of the revised version. This command is targeted author validation,
not an independent review or a proof of the universal claims.
