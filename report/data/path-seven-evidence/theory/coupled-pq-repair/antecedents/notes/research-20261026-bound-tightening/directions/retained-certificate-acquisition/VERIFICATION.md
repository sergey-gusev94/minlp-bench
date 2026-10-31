# Exact acquisition verification record

2026-10-26. Every RC claim is an author candidate at **0/2 independent
reviews**. These targeted exact checks supplement the explicit proof.
They are not CI, solver experiments or a broad benchmark campaign.

Actual final command from repository root:

```
python3 -B research-20261026-bound-tightening/directions/retained-certificate-acquisition/derive.py --output research-20261026-bound-tightening/directions/retained-certificate-acquisition/acquisition.json --matrix-output research-20261026-bound-tightening/directions/retained-certificate-acquisition/relaxation.json
```

Exit 0. It verifies the exact raw upper-row identity, nonnegative residual,
130-row declared LP primal, all original boxes/products/rows for the new
incumbent, actual cutoff, two PB and five ER mass-only default proposals,
inverse matrix identities and exact determinant contradiction at gap 6.
The final output reports:

```
exact declared-LP optimum -13220/23 -574.7826086956521
exact original incumbent/cutoff -45264772172260759/82329398050000 -549.8008396073868
PB full-pool flags [True, False]
ER mass-only default flags [False, False, False, False, False]
strict original lower bound -13082/23 -568.7826086956521
retained numerical records audited 8
PASS exact row/box/product/cutoff/certificate checks; all claims 0/2 independent reviews
```

The console's decimal approximations are explanatory only. Every assertion,
matrix/point/row coefficient, objective value, residual and gap comparison
uses `fractions.Fraction` on the exact retained decimal data. JSON stores
each such rational as a fraction string. Ordinary binary64 campaign
vectors are separately converted to their exact binary64 rational values
to test the stated limitation; none supplies an exact witness by assumption.

The program first enumerates 330 normalized 5x5 terminal bases each, and
144 and 208 6x6 quality-only certificate bases for zero-throughput A/C. It
then directly rechecks the selected row combination. This finite
certificate derivation was expressly authorized by the parent as a small
mathematical check; no optimization package, solver environment, external
network/dependency or unrelated campaign process was invoked.

Two exploratory exact runs preceded the final implementation. The first
assumed each terminal had a feasible normalized unit-flow vertex and failed
its `candidates` assertion. Investigation showed A/C have only zero
throughput. The correction supplies independently replayed quality-only
certificates for that case; it does not silently discard those terminals.
The next derivation passed the four terminal certificates, and bounded
fixed-q interval calculations selected a nearby exact original incumbent.
The missing historical global dual fields led to **new** certificate
construction rather than inference from scalar numerical bounds.

The read-only parser is
`audit/native-structure-fit/check_structure.py`. The code uses its exact
OSiL decoder and explicit direct-product/simplex/terminal maps; it does
not import solver-bearing pooling code. `--output` and `--matrix-output`
are explicit so reviewers can regenerate artifacts in their own scratch
and compare with frozen files. Default execution writes no artifact.
All consulted source/record identities are in sources.sha256 and/or the
machine-readable provenance. File/hash checks bind evidence; they are
not proof checks or CI status checks.

No producer file in PB, ER or another research direction was modified.
Two independent full reviewers must cover RC0--RC6, all direct coefficient
checks, numerical/exact provenance distinctions, the strict gap of 6 and the
limited practical interpretation before these claims are promoted.
