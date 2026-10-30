# R7: fixed-number bound classes for the curvature-ratio reduction

22 October 2026. THEORY ONLY, no implementation or tests. Novelty unestablished. This extends the proof candidate R6, not its validation evidence.

Common functions f,h and fixed total remain required, but coordinates may now belong to K distinct bound classes [L_g,U_g], with multiplicities n_g. Suppose the same strict curvature-ratio monotonicity holds over the union's containing interval.

The free-face multiplier proof is unchanged by unequal bounds: all interior coordinates still solve the same stationarity equation. Hence there are at most two interior levels, with at most one occurrence of the negative-curvature level in the entire vector, not one per class. Bound coordinates must nevertheless be enumerated with their own class values.

For decreasing curvature ratio, enumerate r_g lower-bound and s_g upper-bound coordinates in each class, with r_g+s_g<=n_g. Choose the class h containing the sole exceptional large interior value b; every other interior coordinate has value a<=b. Remove one member of class h from its interior count. Let m be the number of remaining small coordinates and D,E the residual total and concave budget after fixed bound contributions.

For m>0, b=D-ma. Intersect the small-level bounds over every class still containing a small coordinate, then also impose

    (D-U_h)/m <= a <= (D-L_h)/m,
    a <= D/(m+1).

On this interval the same monotone scalar power/concave-budget equation determines the largest feasible a. The objective is nonincreasing along that parametrization by convexity of f. Zero or one free coordinate and no-outlier cases are handled directly or by allowing a=b. For an increasing curvature ratio, exchange the small/large roles and the monotone direction as in R6.

The number of count patterns is

    product_g [(n_g+1)(n_g+2)/2],

with at most K choices for the exceptional class. Thus, for FIXED K, the number of scalar candidate problems is polynomial in n, with a conservative O(K*n^(2K)) bound. It is exponential in the number of distinct bound classes; do not present it as a polynomial algorithm for arbitrary heterogeneous boxes. Exact group construction and root/evaluation bit costs also remain separate.

This may be useful when many variables repeat a few equipment-capacity bounds, but that occurrence is an application hypothesis. No claim has been checked on an actual process-synthesis model. Differing f/h coefficients cannot be folded into bound classes without an additional normalization proof.
