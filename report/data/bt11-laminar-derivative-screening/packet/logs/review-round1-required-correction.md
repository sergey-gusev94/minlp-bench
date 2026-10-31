# Preserved required review findings, round 1

Both independent reviewers reported the same T1 TOTAL defect before final binding of core 6e3e00ca3a3af9b35bdaf86dba2e4e2c2142deaa46873646c7a5d38a2f069331.

Review A: T1 gives O((M+1)(H+n^2)) TOTAL allocated records for the straightforward Gaussian enumeration anchor, while T7 counts every arithmetic temporary/freed allocation. Each candidate can allocate O(n^3) rational fields in elimination. The n^2 bound is live matrix storage, not TOTAL. Required repair: O((M+1)(H+n^3)) for both work and TOTAL.

Review B: The O((M+1)(H+n^2)) TOTAL bound is unjustified for ordinary exact Gaussian elimination; the checker creates cubic Fraction/arithmetic records per dense solve via elimination comprehensions. Use O((M+1)(H+n^3)) TOTAL or prove a different bounded-allocation algorithm. This is a local cost-ledger correction, not an enclosure-validity objection.

The author independently identified the same omission during final audit. Disposition: adopted the conservative cubic TOTAL charge. Prior manifest/development/TeX/PDF/text/page/log bytes remain under history/review-round1-cost. Both reviewers must assess the corrected affected cost contract and bind the revised final core. No old-core approval is counted.
