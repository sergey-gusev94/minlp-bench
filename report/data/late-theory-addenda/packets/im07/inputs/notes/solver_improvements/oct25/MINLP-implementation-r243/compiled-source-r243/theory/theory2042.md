# Lower-quota heap implementation notes and asymmetric monotonicity

Status: the lower-quota corner heap is implemented and has passed 67 standalone tests plus 18 original-model/guard tests; its matched campaign is running. The cheap q>=0 lower-resource gate is implemented and tested. The derivative-enclosure gate remains unimplemented.

The corner heap initializes kmin cheapest full assignments, which form a minimum-cost value-kmin flow under the mandatory full lower quota. Each subsequent compressed shortest augmentation assigns one new item and switches at most two existing items among full, empty and off. Residual full-to-on reverse capacity is current full count minus kmin.

For these three item categories plus the on group, a six-node augmentation graph suffices. There are at most 2*(n-kmin) existing-item switches, at most 9n heap pushes, and no more pops than pushes. Thus heap operations are O(n log n) in arithmetic/comparison complexity for this fixed network. Rational bit complexity and newness relative to classical fixed-destination methods are not claimed.

IMPORTANT difference from the old fixed-full-count certificate: the final sink can participate in a residual cycle. On-to-sink and off-to-sink arcs need not both be saturated. The final compressed certificate must retain the sink as a fifth residual node. It then lifts all potentials to the original lower-quota network, checked using dual terms lower*max(0,reduced_cost)+upper*min(0,reduced_cost).

A dedicated one-item test has off cost 0, empty cost -1 and full cost -2, with no mandatory full item. The feasible off assignment is suboptimal through a cycle that goes through the sink. The new certificate rejects it; omitting the sink would miss this route. Full-network independent dual checking remains mandatory.

Asymmetric monotonicity caution:
q>=0 with a positive concave power term safely implies nondecreasing cost and hence a lower-resource optimum. The opposite sign q<=0 does NOT imply a nonincreasing cost. With zero shift and 0<p<1, the derivative is positive and unbounded near zero. A tiny partial activation can cost more than staying at a nearby all-full corner even if q is negative.

A safe upper-resource dominance theorem needs extra hypotheses:
- every activity cost is nonincreasing on its whole interval; for positive shift, this follows if its derivative at zero is nonpositive;
- sufficient already-on capacity reaches Rup for every feasible binary pattern, OR activating a new activity never increases fixed cost (all relevant charges nonpositive).
For equal weighted caps, ceil(Rlo/H)*H>=Rup is one sufficient already-on-capacity condition. Positive minimum loading, nonredundant product bounds and other coupling must still be excluded.
This upper-resource extension is derived only and unimplemented. Do not replace it with a negative-q heuristic.
