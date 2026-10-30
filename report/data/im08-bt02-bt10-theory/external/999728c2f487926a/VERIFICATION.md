# Narrow exact verification and review inventory

2026-10-27. **All PT0–PT5 results, proofs, supporting examples, helpers
and cost claims remain 0/2 fresh full independent mathematical/issue
reviews.** Accepted section dependencies and a passing checker do not
provide either review vote.

The standard-library checker validates the exact supplied toy row prices
and finite-box correction, primal feasibility, the complete nonnegative
gap identity, residual update after deleting only the floor, actual
computed L0 and its loss versus the allowance. It checks the authorized
sharpness family at eta=0,2/5,1; and the two authorized strictness
boundaries. At each of those three eta values it also repeats the
within-family theta=1 check from (1,1/2) to (1,0). This is supplementary
work on the same family, not another actual-data fixture. It acquires no
actual record or optimizer. The proofs for all eta in[0,1], constants,
equalities, normalization, empty-set scope and arbitrary finite-box
certificates are analytic, not inferred from these checks.

From the repository root, the read-only replay command is:

```
python research-20261026-bound-tightening/directions/floor-price-precision-transport/check_exact.py
```

The initial capture uses `--output` set to this directory's checks.json.
A frozen checker copy outside the repository can pass
`--repo /home/sgusev/repo/minlp-notes`; default execution writes nothing
and compares against checks.json. Imports suppress bytecode output.
Source hashing reads whole files, paying total pinned bytes and a
largest-file buffer Bmax; it is not advertised as streaming memory.
Section/oracle acquisition and actual row/price/primal validation remain
separate paid premises of the general contract, not operations secretly
performed on retained data by this checker.

| Unit | Fresh complete review required | Current |
|---|---|---|
|PT0|current compact LP/box, nonempty K, same-d section, constants and price normalization|0/2|
|PT1|sigma without half, interpolation, theta endpoints, attainment and same-d values|0/2|
|PT2|completed slack decomposition, endpoint gap, exact all-optimal-certificate eta=0, no full Slater|0/2|
|PT3|only-floor deletion, constants/signs, actual bound/loss versus allowance, admitted replacement-floor scope|0/2|
|PT4|whole eta family and sharp constants, both distinct strictness boundaries, constant-query caveat|0/2|
|PT5|all validation/oracle/residual/copy/output/bit/source costs, no useful-workload claim|0/2|

No numerical LP, extra example, basis/price/mandatory-set search,
external source, child agent, installation, CI or project-wide check is
used. No accepted package or parent file is edited. This packet needs a
fresh complete pair before any new statement is described as established.

## Author commands and observed output

One explicit `--output` capture to this directory's checks.json and one
final default read-only replay were run on 2026-10-27. Each invocation
hashes the 17 source files **once before** its toy checks. There is no
before/after duplicate source pass. Each invocation repeats the three
eta evaluations, three within-family theta=1 checks, and the two boundary
checks; the repeated arithmetic and encoding are paid.

```
PASS eta0,2/5,1 sharpness; upper-equality and section-equality boundaries; no optimizer/search
```

The source pass reads 857,167 pinned bytes. Its largest single whole-file
buffer is 316,700 bytes; this Bmax is charged separately from decoded
data/output storage. checks.json is 2,723 bytes. No algebraic failure,
corrected mathematical example or failed price proposal occurred. The
actual sharpness loss and the allowance agree at each sampled eta; no
native record precision, current-box scan or useful workload is measured.
