# Dense binary resource band: native SCIP derivation

This development concerns finite binary decisions. It assumes neither convexity of the fee sequence nor ordinary unimodality. The candidate code is fresh; older notes supply the problem and intended method, not source code or current timing evidence.

Let each original decision be binary, let nonnegative integer weights be w_i, and let C be an integer upper capacity. Suppose the full effective objective is exactly

    D + sum_i p_i z_i + A (sum_i w_i z_i)^2,    A > 0.

The native recognizer uses the sufficient integral scope A,p_i,D in Z. A linear resource term B r is absorbed into p_i; B=0 in the kernel is a gauge, not a restriction excluding linear resource terms. The source polynomial includes native linear objective coefficients outside the objective carrier. Every pair coefficient must equal 2 A w_i w_j. After folding verified binary squares, each unary coefficient equals p_i+A w_i^2. Every encoded integer and performed arithmetic intermediate has absolute value at most 2^40.

Zero-weight bits are independent and select exactly the negative fees; zero-fee bits select zero. Group equal positive weights v_k with multiplicity m_k. Sort fees within each group by (fee, original column index). For a fixed count, a cheapest prefix attains its minimum fee. Among tied fee prefixes the rule picks the smallest original numeric mask.

The decisive condition is

    v_k = v_0 + sum_{i<k} m_i v_i.

Induction gives v_k/v_0 = product_{i<k}(m_i+1). Thus the group counts are unique mixed-radix digits, and all resources are consecutive ordinals q times v_0, through sum_i w_i/v_0. The capacity truncates them to q=0,...,Q, Q=floor(min(C,sum_i w_i)/v_0). No resource enumeration is needed to establish this identity.

An edge q -> q+1 increments one group k to count c and resets all lower groups. Its fee increment is

    delta_{k,c} = fee[k,c] - sum_{i<k} totalfee_i.

It occurs somewhere in the capacity prefix iff 1<=c<=min(m_k,floor(C/v_k)). Taking the minimum and maximum of all such values gives exact global carry-fee extrema. With T=2 A v_0^2 and O=A v_0^2, the full objective edge is T q+O+delta(q). Therefore retain the inclusive window

    lo=clip(-floor((O+delta_max)/T), 0,Q),
    hi=clip(floor((-O-delta_min)/T)+1, 0,Q).

For every omitted left edge q<lo the objective strictly decreases toward the window. For every omitted right edge q>=hi it strictly increases away from the window. Every minimizing resource is retained, including both endpoints of any zero-cost edge. Endpoints must be clipped independently; intersecting an unbounded window with the domain would incorrectly discard a boundary minimum.

If hi-lo>2, perform one local pass. A carry of group k has P=v_k/v_0, R=m_k+1 and q+1=P t. On the current internal edges q in [lo,hi-1], its incremented count is c=t mod R with c nonzero. For each c=1,...,m_k, existence is checked exactly by

    ceil((ceil((lo+1)/P)-c)/R) <= floor((floor(hi/P)-c)/R).

The implementation checks at most one residue per binary coordinate, not every resource ordinal. The resulting local minimum/maximum fee increments are exact. Apply the same sign thresholds, clipped independently to the old interval. All its minimizers are retained, hence every global minimizer retained by the first pass remains retained. No further contractions are used. If more than three vertices remain, decline with no point, bound or infeasibility claim.

Decode at most three remaining ordinals greedily from largest weight group, choose each group's cheapest fee prefix, and compute the original complete polynomial exactly. Select the cheapest point, breaking ties by original numeric mask. This proves the minimum of the containing capacity relaxation. Every original affine row must also hold exactly at that point. If it does, the point attains a valid relaxation lower bound and is a complete original optimum. If it fails, the feature declines; it neither claims original infeasibility nor fixes a partial candidate.

SCIP represents the nonlinear objective by one free continuous carrier e with objective coefficient 1 and the row f(z)-e<=0. Its exact integer reconstruction is the complete certified assignment cost minus the native linear objective on the chosen binary point. The original objective offset stays with SCIP and does not affect the optimizer. The feature admits no additional carrier occurrence or continuous coordinate.

Whole-model fixing additionally requires unchanged, complete live proof ownership: all mapped variables and rows remain present and identical; mapped variables are loose with the same explicit binary/integer domain (including integer-to-binary normalization), unchanged bounds and objective, and a continuous carrier; all rows are global, active, enabled, checked, enforced, nonmodifiable and nondeleted; every checked-handler row belongs to the captured live set. Unknown row-free feasibility handlers, active countsols, pricing and Benders decline. Accepted handler names assume pinned stock semantics. Native cliques, VLB/VUB relations, implications and holes, and fixed/aggregated/multiaggregated extra columns decline because those stores can impose restrictions without visible source rows. This is a static-model contract; arbitrary callbacks that mutate the model during publication are outside the supported source. No SCIPcheckSol callback supplies proof authority.


## Raw witness arithmetic correction

The polynomial identity and capacity optimum do not bound every raw expression intermediate. In the superseded 842a7f9f source, an objective could include zero times 30 nested one-child sums, each scaled by 2^40. Weighted polynomial collection accepted the original cost -40000 while native evaluation of the hidden child returned SCIP_INVALID (1e99). A direct call to that exact old public presolver published 11 fixings. The ordinary final status/objective in the recorded case remained optimal/-40000; this is a demonstrated scope/publication gap, not a demonstrated wrong optimum or status.

The corrected source independently evaluates the original and mapped live objective ASTs at the exact binary winner and reconstructed carrier. It uses only the admitted integer semantics for variables, constants, sums, products and powers 1 or 2. Every child is evaluated before its parent, including under a zero coefficient. Each integer conversion, addition and multiplication must remain within 2^40, sharing the existing 200,000-checkpoint budget and depth 64 limit. The original and live row values must both be zero before fixing. Unsupported or overflowing raw evaluation supplies no result; no expression or solution-check callback supplies authority. This changes no carry mathematics, source dimensions, candidate policy or native ownership guard.

Committed regressions separately establish public refusal for the original overflowing AST and exercise the transformed-variable witness map on a detached overflowing raw expression, avoiding mutation of initialized nonlinear-owner child bookkeeping. The exact old842 publication path fails the new zero-fixes expectation. Old qualification and receipts are retained as superseded history under superseded-842a7f9f-raw-witness; corrected source 5b026aa999f5fec5029928487342f79e13831bbc needs renewed exact-SHA review.
