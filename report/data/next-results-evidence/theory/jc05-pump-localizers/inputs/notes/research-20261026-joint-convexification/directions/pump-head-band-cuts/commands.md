# Targeted commands and evidence

The parent ran only topic-specific checks. No project-wide verification,
CI inspection, installation, network request or solver integration occurred.

```sh
python3 -B research-20261026-joint-convexification/directions/pump-head-band-cuts/check_exact.py
```

Passed on initial six-atom reconstruction, then after adding the explicit
classical localizer identity and rational nine-by-nine matrix certificate.
A final run after the note's completion checks the same scope, including
the exact monotonicity condition for the input curve.

The checker writes `certificate.json` only beside itself. It uses the
standard library. Rational Gaussian elimination reconstructs all six
weights. Exact comparisons certify every quadratic-field coefficient
ceiling; floating estimates only initialize that search. The file records
the source SHA-256, 146 literal source checks, all twelve coordinate maps,
atom powers, rational probabilities, moments, beta, and both cut values.

The discovery LP was a bounded local mathematical experiment using the
already available SciPy `linprog`, not an instance solve or solver change.
The grid was q=(5000+37*i)/15000, w=0.7+j/400, 0<=i,j<=100.
Keep only atoms with u>0 and 0<=p<=kappa*Gmax; impose normalization,
E g=E(qg)=E(wg)=0, E q=11/25, E w=2019/2500. Minimize D_c for
c in {1.3,1.4,1.45,1.5,1.6}; c=1.5 supplied the six atoms retained.
The numerical objective and residuals are discovery evidence only.

A separate nine-by-nine floating eigendecomposition suggested the integer
direction in the note. Its sign was then established with `Fraction`
arithmetic in the checker. These finite computations do not prove hull
completeness, publication novelty or practical solver improvement.

Independent complete reviews remain separate, required work.
