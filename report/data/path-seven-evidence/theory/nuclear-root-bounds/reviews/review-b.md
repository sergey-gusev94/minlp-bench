# OT02 independent final whole-packet review B

Reviewer: /root/ot02_final_review_b. Model: inherited gpt-6.1-sol. Development author: no.
Verdict: **PASS** for the entire final target `8bd1542da9477d57afd7b1c5eef909450f1c90a00fd3b73ea48cfea3ff75b9d5`.

This accepts the scoped mathematics, complete report/checker/evidence packet, and honest native source/cost deferral. It does not release native implementation, establish native speed, solve an original reload problem, or replace ROOT's actual published-report gate. Both solver readiness flags and ready_for_code remain false.

## Whole-packet scope

I read the full final development.md and report-ready.tex, native-findings.md, decision.json and README; all proposed programs (kernel.py, check_packet.py, cheap_caps.py, replay_iep.py, observe_discopt.py, observe_scip.py, verify_seal.py and capture-time prepare.py); the complete relevant historical nuclear source/assessment and adverse independent reviews, including the B4 addendum; the active exact parsers, nstruct/kchk, struct_nuc and cert_root_iep antecedents; original input/source manifests, exact certificates and saved proposals, observer logs/receipts, both authentic baseline cohorts and relevant frozen reader/presolve/publication hooks. I assessed the complete mathematics/report/checker/source/numerical/improvement packet, not merely a diff. The final layout renewal changed only report-ready.tex, standalone.pdf, report-readback.txt and latex-build.txt; all mathematical checker/source/native evidence bytes remain identical to the preceding whole review.

## Findings and resolution

The F1 acyclic weighted-average, F2 strictly positive-burn, and F3 capped-source proofs establish the required fresh reactivity cap on their separate source contracts. Complete objective mapping to min(-lambda_T) and preservation of all original extra rows justify a lower-only global consequence. There is no claim of an original feasible completion or global optimum. Copies, physical weights, exact decimals, time links and the104-node anomaly are preserved. The new preflight rejects ignored nonzero row constants and F2/F3 source-binary multiplicities; the original 18 captured inputs remain admitted.

The CW diagonal-norm upper bound does not need irreducibility; the stronger lower-Perron propagation uses positivity and irreducibility to identify the original eigenvalue. The peaking denominator must be strictly positive over the complete normalization polytope. Fractional-knapsack exchange, equality filling with negative scores, zero y entries, LP-dual signs and outward rational/binary export are correct. Numerical proposals are not proof authority. The historical max-epigraph construction is correctly identified as vacuous in projection.

The earlier objections are preserved in review-b-initial.* and review-b-layout.*. Residual repair beta0+max(0,R)/m is now incorporated with a complete proof and exact helper, using no extra sort. The automatic y_i=V_i*h_i candidate is incorporated with denominator exactly one, one sparse product and one knapsack. The cheaper candidate improves row-sum on nine source inputs, yet is weaker than optimized historical y on all18; the packet retains both facts and takes minima. The ignored-row-constant and F2/F3 multiplicity safeguards are implemented and tested. The overfull seven-cap inline math is split into breakable name/value pairs; the final compile has no Overfull warning and retains all seven values in readback.

The enforced-bit-budget complexity is appropriately conditional on bounded intermediate integers. Sparse indexed acquisition and a bounded root cap are the smallest plausible implementation scope. Dense eigensolves and repeated-row-scan observations are diagnostics, not claimed cheap native kernels. Extra LP-based IEP, full power-variable reformulation and reload-pattern closure remain deferred for concrete cost/authority reasons. No absolute future-unimprovability claim is made.

## Actual independent validation

- `PYTHONDONTWRITEBYTECODE=1 python verify_seal.py --target-only`: PASS all232 final target files and captured source hashes; target SHA above.
- `PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python replay_iep.py --saved`: exit0, PASS all seven full exact derivations from saved untrusted proposals, without an LP/eigensolver call. These checker/input bytes are unchanged in the final layout renewal.
- Independent inline XML/CSV/JSON/CIP checks: all18 captured OSiL constraint constants are zero; every full objective is min(-one variable) with zero offset; both1609-row BASE cohorts bind the stated frozen SHA; all18 selected rows are limits and each finite BASE bound is weaker than the exact historical floor; all18 stored Discopt outward floats dominate their exact cap; SCIP original final-lambda upper bounds are +inf, three complete presolves retain the stated weak bounds, and104 alone has the internal-time-limit status. PASS.
- An independent exact vertex oracle tested500 heterogeneous cases:100 G/h configurations with physical V=[1,2,3], c=[1/2,1/2,1/3], including zero y coordinates; four beta0 proposals each plus one automatic candidate. Then the actual final peak_repair/peak_check/normalization_cap helpers were checked against this independent oracle: all500 PASS. Repaired caps dominate the exact maximum vertex ratio and validate their residual; normalization_cap equals the exact linear vertex maximum and validates its peaking bound. Seed817 and the reproducible program below fix the cases.
- Independent exact source-candidate calculation on all18 matched the new automatic diagnostic. Confirmed nine automatic improvements over row-sum and all18 weaker than optimized historical certificates.
- `pdfinfo standalone.pdf`: four pages. Final compile/readback inspection: no Overfull warnings; every seven-case improved cap appears; only four layout artifacts changed since the preceding complete review. PASS.

No native observer was rerun, no frozen packet output was regenerated, no solver/source/report outside this assigned packet was changed, and no benchmark/CI or production comparison was run by this reviewer.

## Remaining limits accepted by this review

Discopt has a checked reader-level subset consequence, not a priced default-presolve bound consumer or reproduced extension build attestation. SCIP has three completed bounded presolve observations and one interrupted anomaly observation, not18 exact SCIP-native certificates. CIP printing is rounded and cannot supply exact source authority. Historical profiles, version claims, primals and bound improvements remain historical. Native source/cost readiness is held in both solvers, ready_for_code=false, and production/measurements are NOT STARTED. These explicit limitations are part of the accepted result.

## Reproducible500-case independent kernel check

Run the following from the packet directory with PYTHONDONTWRITEBYTECODE=1. It writes no packet files.

```python
from fractions import Fraction as F
import itertools, random
from kernel import peak_repair, peak_check, normalization_cap
r=random.Random(817)
V=list(map(F,[1,2,3])); c=[F(1,2),F(1,2),F(1,3)]; vertices=[]
for free in range(3):
    others=[j for j in range(3) if j!=free]
    for bits in itertools.product([0,1],repeat=2):
        p=[F(0)]*3
        for j,b in zip(others,bits): p[j]=b*c[j]
        p[free]=(1-sum(V[j]*p[j] for j in others))/V[free]
        if 0<=p[free]<=c[free]: vertices.append(p)
count=0
for k in range(100):
    G=[[F(r.randrange(5),r.randrange(1,5)) for _ in range(3)] for _ in range(3)]
    h=[F(r.randrange(1,6),r.randrange(1,5)) for _ in range(3)]
    y=[F(0 if k%2==0 else 1),F(2),F(3)]
    A=[sum(y[i]*G[i][j] for i in range(3)) for j in range(3)]
    B=[y[i]/h[i] for i in range(3)]
    true=max(sum(A[j]*p[j] for j in range(3))/sum(B[j]*p[j] for j in range(3)) for p in vertices)
    for beta0 in list(map(F,[0,1,2,5])):
        beta=peak_repair(G,h,y,V,c,beta0)
        assert beta>=true and peak_check(G,h,y,V,c,beta)[0]
        count+=1
    auto=normalization_cap(G,h,V,c)
    AA=[sum(V[i]*h[i]*G[i][j] for i in range(3)) for j in range(3)]
    assert auto==max(sum(AA[j]*p[j] for j in range(3)) for p in vertices)
    assert peak_check(G,h,[V[i]*h[i] for i in range(3)],V,c,auto)[0]
    count+=1
assert count==500
print('PASS500 exact independent vertex cases')
```
