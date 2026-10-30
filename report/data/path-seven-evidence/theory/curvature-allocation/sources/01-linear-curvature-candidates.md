# R9: one-sided active bounds and a linear square-root candidate list

22 October 2026. PROOF DERIVED; restricted implementation passed 601 comparisons against the full pattern enumerator. Direct-class pilots are reported separately. Extends R6. Novelty unestablished. This is a candidate reduction in exact-real operation count, not a solver runtime guarantee.

## Bound stationarity removes most two-level patterns

Use R6's common-box problem with f''>0,h''<0 and strictly monotone rho=f''/(-h''). At a minimizer with TWO distinct interior levels, the active-row gradients are independent on free coordinates, hence also satisfy LICQ when active box constraints are included. The KKT bound signs are

    ell'(L)>=0 for an active lower bound,
    ell'(U)<=0 for an active upper bound,
    ell'=f'+lambda+mu*h'.

If rho is decreasing, ell' increases then decreases. Its smaller zero a is on the positive-curvature branch and its larger zero b on the negative-curvature branch. For L<a, ell'(L)<0. Thus NO coordinate can be at L when two distinct interior levels occur. Only upper-bound coordinates, repeated a, and at most one b are needed.

If rho is increasing, the larger zero b is on the positive-curvature branch. For U>b, ell'(U)>0, so NO coordinate can be at U when two distinct interior levels occur. Only lower-bound coordinates, at most one a, and repeated b are needed.

Consequently the expensive two-level root candidates need only O(n) one-sided bound counts, not O(n^2) lower/upper count pairs. Patterns with zero/one interior level must still be retained: their free-face constraint gradients can be dependent, so this KKT argument must not be applied to them.

## Square-root budget: enumerate all singular one-level patterns in O(n)

Let h(z)=sqrt(z), l=sqrt(L),u=sqrt(U), with L<U. If the balanced vector is feasible, Jensen solves the objective directly. Otherwise every optimum has an ACTIVE root budget by the smoothing argument in R6.

Consider r lower-bound coordinates, s upper-bound coordinates, and k=n-r-s coordinates at one common interior value a. Define D=d-rL-sU and E=B-r*l-s*u. The active equations are k*a=D and k*sqrt(a)=E. For k>0 they imply

    E^2=k*D, E>=0.

Expanding and cancelling r^2 and s^2 terms gives

    r*[d+nL-2B*l-s*(u-l)^2]
    +s*[d+nU-2B*u]+B^2-n*d = 0.

For each s=0,...,n, this is LINEAR in r. If its coefficient is nonzero, compute the unique candidate r and retain it only if r is an integer in[0,n-s], followed by the original resource, box and sign/equality checks. If the coefficient is zero and the constant is nonzero, there is no candidate. If both vanish, all admissible r must be checked.

The zero-coefficient exceptional s can occur at most once, since the coefficient decreases strictly in s by (u-l)^2>0. Hence even its O(n) scan leaves the total candidate count O(n). The k=0 case is handled directly by D=0 and E=0; a squared equation alone is not enough. The case L=U is a fixed vector and needs no enumeration.

## Combined algorithmic consequence

For the square-root budget and common positive bounds, with a strictly monotone curvature ratio:
1. Check box/total feasibility and the balanced vector.
2. Enumerate O(n) one-sided TWO-level patterns using R6's monotone root and correct orientation.
3. Enumerate O(n) active-budget ZERO/ONE-level patterns by the linear count equation above.
4. Take the least valid objective candidate.

This reduces the proposed O(n^2) candidate family to O(n) candidates and O(n) closed-radical evaluations for the sqrt budget. For rational-square bounds and rational d,B, count tests are exact rational arithmetic. It does NOT claim linear bit complexity or that evaluating an arbitrary f is constant-cost. A general h lacks the displayed algebraic cancellation, so its degenerate-pattern enumeration remains potentially quadratic even though its two-level roots reduce to a linear count.

## Required counterexample tests

Compare against the complete R5/R6 quadratic pattern enumerators, not merely local NLP output. Explicitly cover the zero-coefficient line, k=0, k=1, equal bounds, balanced feasibility, exact budget equality, and two-level candidates reaching a box endpoint (which must reclassify as a one-level pattern). Preserve all sign guards when squaring and do not round a near-integer count r to an integer.

The result uses stationarity only in the independent-gradient two-level case, and explicit algebra in the singular one-level case. Failing to make that distinction would incorrectly discard legitimate active-bound optima.

## Exact exceptional-line simplification

Substituting the zero r-coefficient relation into its constant term gives [B-n*l-s*(u-l)]^2. Therefore both vanish only at B=n*l+s*(u-l), d=nL+s(U-L). This is the lower/upper vertex itself, so checking r=n-s,k=0 suffices instead of scanning the entire exceptional line.

## Prototype update, 22 October 2026 04:32 UTC

curvature_linear1128.py implements this reduced candidate list for a sqrt budget, common rational-square bounds and signed integer objective exponents[-16,-1] or[2,16]. It stores compact candidate descriptors and constructs only the final n-coordinate witness, avoiding accidental quadratic list-building work. test_linear1129.py passed601 tests:600 comparisons against the complete quadratic pattern enumeration plus exact exceptional-line, boundary and scope checks. The numerical objective intervals overlap; every candidate witness was independently checked with integer-root enclosures. Solver-level timing has not yet been run for this reduced implementation.
