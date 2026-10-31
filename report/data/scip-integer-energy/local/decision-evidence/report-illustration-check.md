# Focused original-NL report illustration check

PASS for the pinned `ball_mk4_15.nl` and source extract bound below. This is an independent check of one report illustration, not another run-level audit or feature qualification.

I read the original 560-line text NL file and used a separate exact-rational prefix decoder written for its four operator kinds. I did not run or import the auditor's extractor, production reader, solver, harness or raw-result classifier. Read-only AMPL MP format declarations supplied the operator meanings (`o2` multiplication, `o5` power, `o16` unary minus, `o54` sum), bound-code meanings and header field order. Their file hashes are recorded in the JSON. No solver build, test suite or raw JSONL was accessed.

The literal header declares 30 variables, one constraint and one objective. All 30 variables are nonlinear constraint variables. Its discrete-variable record is `0 0 0 30 0`: there are no linear binary/integer variables and no nonlinear integers in both/objective-only blocks, while all 30 constraint-only nonlinear variables are explicitly integer. This is declared integrality, not a consequence of their bounds. The `b` block has 30 literal `2 -100` records: lower bound −100 and no upper bound. The `r` block is `1 -1`, so the sole constraint has only upper side −1. Those bound interpretations agree with AMPL MP's format declarations.

The `C0` body is a sum of 90 prefix terms. Combining repeated monomials gives 30 diagonal coefficients 100, 30 linear coefficients −98 and 15 cross coefficients −4, with constant zero. The literal 30 negated product terms occur in duplicate pairs and combine to those 15 cross terms. `J0 30` then lists every variable index with coefficient zero, so no further linear term is added. The linear objective gradient `G0` belongs to the objective, not this constraint. Header common-expression counts are all zero, and the independently decoded constraint ends exactly at `O0 0`; no auxiliary definition or unparsed constraint tail supplies another term.

Using zero-based NL indices, the cross pairs are

`(0,29), (1,2), (3,4), …, (27,28)`.

These 15 disjoint pairs cover every coordinate exactly once. Expanding

\[
q(x)=98\sum_{i=0}^{29}x_i(x_i-1)
     +2\sum_{(i,j)\in M}(x_i-x_j)^2
\]

therefore gives diagonal `98+2=100` for every coordinate, linear coefficient −98, and cross coefficient `2·(−2)=−4` on exactly those pairs. The independent polynomial dictionary equals the complete original constraint polynomial coefficient for coefficient and agrees with every relevant field of the hash-bound auditor extract.

For an integer t, either t ≤ 0 or t ≥ 1, so t(t−1) ≥ 0. Every square is nonnegative. Consequently q(x) ≥ 0 on all 30 declared integer coordinates, contradicting the original row q(x) ≤ −1. The variable bounds are not used by this argument. The normalized row residual is q(x)−(−1)=q(x)+1 ≥ 1. **Do not state q ≥ 1:** the zero vector respects all variable bounds and gives q=0, making the lower bound zero sharp. This illustration is a consequence of the already reviewed integer-energy argument, not a new general theorem or production-policy review.

The retained protocol CSV has no pinned feasible primal reference and has finite pinned reference dual 58.828859. Its candidate class is `unverified`, status `infeasible`, with both candidate objective and candidate bound fields blank. Thus 58.828859 must not be presented as a candidate bound. This source proof provides independent mathematical context for infeasibility; it does not add an external primal reference, relabel the benchmark result or justify calling it an externally reference-verified solve.

Reproduce this narrow check:

```sh
python3 /home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/report-illustration-check.py
```

The script checks literal header/bound/row tokens, independently reconstructs every coefficient, expands the proposed identity and performs only a one-row reference/class transcription from the already retained CSV. It does not reclassify any result or recompute run-level statistics.

## Bound files

- Original NL: `/home/sgusev/minlp-bench-data/minlplib/nl/ball_mk4_15.nl`; SHA-256 `6eb378b0a6dd50fc97705ca0bcb03ce7d7fa10e163d504e35eb9c1c40c0ce193`.
- Auditor source extract: `/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/original-input-context.json`; SHA-256 `8df0b678715970928e26c827256e8de0fbfa9df67ed23698adb0ca13267fa975`.
- Independent check script: `/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/report-illustration-check.py`; SHA-256 `a8e5fd9d5e76345372e69f9696217235f5d91636577d51792579366feb7f5193`.
- Independent check JSON: `/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/report-illustration-check.json`; SHA-256 `0490c7969de505fc879bbc459b0b9276accdf6db881cb84d1e25f44510366ff9`.
- Protocol CSV: `/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-integer-energy/40581615311/instances.csv`; SHA-256 `bc86355be21e9b7bc9ac61850bc81c190eb749725ef62698e09161eb941bf4bf`.

Signed `/root/local_environment/energy_certificate_check`. No shared report or solver source was edited.
