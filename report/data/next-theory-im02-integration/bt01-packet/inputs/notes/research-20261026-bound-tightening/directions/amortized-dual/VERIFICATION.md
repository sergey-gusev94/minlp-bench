# Targeted verification record

Date: 2026-10-26. Working directory: `/home/sgusev/repo/minlp-notes`.

Command actually run:

```bash
python research-20261026-bound-tightening/directions/amortized-dual/check_transport.py
```

Result: exit status 0. The same command was run three times during development,
each successfully; the final run includes all fixtures below.

```text
PASS: 4000 exact M1 identities and M2 nested-step checks
PASS: 300 sparse bank updates; 3239 counted dual incidence visits
PASS: residual sign switches, additions/deletions, and primal feasibility counts
PASS: worked examples and rank obstruction sizes 1..12
PASS: 117 exact quadratic gap-region membership checks
PASS: 200 nonstationary-dual gain identities with auxiliary residuals
Arithmetic fixtures only; general statements rely on the written proofs.
```

The deterministic seed is `20261026`. All arithmetic uses `fractions.Fraction`
or integers; the checker has no solver or external dependency. The dual-incidence
count reports scalar update events in the fixture; it is not a runtime benchmark
or a comparison against another implementation.

The checks cover signed and zero-width boxes, all four McCormick corner
orientations, repeated-variable square rows, cancellation, nonstationary
initial residuals including auxiliary coordinates, simultaneous RHS/coefficient/
box changes, zero and switched residual signs, row additions/deletions, and
primal feasibility sign counts. The general proofs and source comparisons
are in `RESULTS.md`; finite arithmetic fixtures cannot prove those theorems.

No project-wide tests or prior-study test suites were run. CI status and logs
were not inspected. No browsing, fetching, downloading, solver integration,
or external research was performed. All new files are within the assigned
`directions/amortized-dual` directory. Existing untracked workspace content
was preserved.

Independent review remains pending. The delegated assignment prohibited
spawning agents, so the author did not initiate an independent review.
