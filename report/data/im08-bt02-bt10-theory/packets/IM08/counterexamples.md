# Retained negative cases and development failures

These are exact diagnostics or hand proofs, not solver measurements.

- An omitted private row b1>=1 allows the source and forbids retained anchor b0=1. Local cost dominance cannot license a fixing. Fresh binding rejects the old certificate; full domain replay makes the proposed anchor unavailable.
- A private/outside row or objective term involving x1 and w violates the one-scalar-interface partition. The standalone checker explicitly refuses both.
- If y0>=1, any inactive y0=0 state is infeasible. Pattern 1 is empty even if its active product and cost look attractive. The valid retained pattern 0 must also satisfy its own y0 bounds.
- A local even function z^4 has equal values at 1 and -1; outside row z>=0 excludes the reflected point. Identity replacement avoids this incompatibility.
- Independent [7/5,3/2] enclosures of equal sqrt(2) costs leave a positive upper difference 1/10 and must retain. Matching original root identities cancel exactly. Forging a sqrt(3) ID as sqrt(2), or an upper root bound 7/5 for sqrt(2), is rejected.
- Tied alternatives may both be optimal. Retaining one anchor and deleting only direct sources preserves a representative; deleting the anchor too fails coverage.
- Costs 0 and 2 with uniform delta=epsilon=2 show why a closed additive epsilon-optimal set requires delta>epsilon. Strict dominance still deletes feasible points.
- Changes to source/target bounds, outside objective or interface width invalidate conservative full-data binding. Tightening the interface preserves the theorem, but the executable diagnostic obtains a fresh binding.
- No-on is infeasible at R>0. At R=0, no-on and on-at-zero are distinct binary states and require another derivation; the checker refuses the scope.
- Domains under zero coefficients survive: 0*sqrt(-1) and 0*(1/0) remain undefined. Cost cancellation cannot cure them.
- Missing candidate records, extra forged fixings and removal of the anchor are refused. Singleton domains are tested as genuine feasible states; empty source domains require full bound/row checks.

During initial standalone-check development, active y was represented by its value at z=0 during analytic substitution, instead of by q*z. This was corrected before final qualification by passing a polynomial substitution for each y. The finite replay evaluates original product equalities independently. A second fixture incorrectly attempted to narrow pattern 1 with a global positive lower bound y1>=1 while expecting pattern 0 to remain feasible. The targeted run failed with `retained anchor unavailable`, as required by the inactive-product condition. The valid narrowed-domain case now uses y1>=b1 and 0<=y1<=4; the singleton case uses y1=2*b1. This retains zero when pattern 1 is inactive. Both initial failures are retained here; no initial run is counted as passing evidence. Normal and optimized final receipts bind the corrected script.

The historical warm2204_results.json and warm2225_results.json remain absent at their owning paths. This packet cannot replay or authenticate their claimed native timings and does not reconstruct them from review-script aggregate constants.

The first complete review found a material cost-scope gap: final affinity of a substituted row does not bound intermediate polynomial expansion by its original encoding size. The first algorithm and diagnostic now carry only constant/affine forms, refusing multiplication of two nonconstant forms. A private row (z*z-z*z)+b1<=1 is ultimately affine but is conservatively refused at its nonlinear intermediate product. This restriction makes the claimed structural substitution work bound explicit; arbitrary cancellation recognition is deferred. Original r1 reviews are preserved.
