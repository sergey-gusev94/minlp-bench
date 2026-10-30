Current R161 status: the three scalar inverse formulas are implemented in inverse1447.py and pass640 tests. The full backward hull algorithm, native tightening and decomposition remain unimplemented.

# R55: exact whole-chain interval hulls in two passes

Status: derivation only, after R160. Backward inverse-root propagation, native bound tightening and decomposition are not implemented. The forward pass and a special terminal-maximum locking rule are implemented in research1436; do not confuse that with this full two-pass method. Interval constraint propagation and dynamic programming are established principles; novelty is unresolved.

For the R53 scalar chain, let R_t be the exact forward reachable interval, including original state/production bounds. Let B_T be the allowed terminal interval intersected with R_T. Because F_t is continuous strictly increasing and maps the positive axis onto the positive axis in the positive-power-plus-linear class, define backward

B_t = R_t intersect [ F_t^{-1}(lower(B_(t+1))+cL_t),
                      F_t^{-1}(upper(B_(t+1))+cU_t) ].

For infinite cU, the inverse upper endpoint is infinity. Every B_t is exactly the projection of the full feasible trajectory set onto state k_t, not merely a necessary enclosure, in exact real arithmetic.

Proof: a predecessor k extends to some state in B_(t+1) if and only if [F(k)-cU,F(k)-cL] intersects B_(t+1), equivalently the two inverse inequalities. Intersection with R_t supplies a feasible prefix. Concatenate that prefix, the admitted edge/control, and a feasible suffix from B_(t+1). No unaccounted global or non-neighbor constraints may be present. The same argument inducts backward.

The original production hull is its monotone image of B_t. The exact control hull is

[max(cL_t,F_t(lower(B_t))-upper(B_(t+1))),
 min(cU_t,F_t(upper(B_t))-lower(B_(t+1)))].

Any adjacent pair in these state intervals satisfying the control bounds can be joined to a feasible prefix and suffix, so the interval difference argument is exact. These marginal hulls are not a Cartesian-product description of the trajectory set and do not by themselves solve a nontrivial objective.

This needs two linear-length real-oracle passes. A directed implementation gives original-valid outer hulls and may return unknown near algebraic equality. There is no uniform bit-complexity or runtime guarantee. Native bound updates must round lower endpoints down and upper endpoints up, preserve all original constraints, and never replace an irrational fixed state by an unrelated floating equality.

## Cheap inverse oracles for common powers

For F(x)=delta*x+a*sqrt(x), with positive coefficients and s>0:

F_inverse(s) = [2*s/(a+sqrt(a*a+4*delta*s))]^2.

For F(x)=delta*x+a*x*x:

F_inverse(s) = 2*s/(delta+sqrt(delta*delta+4*a*s)).

Both rationalized forms avoid subtraction cancellation and admit directed positive arithmetic. For p=1 the inverse is s/(delta+a). Other positive powers need a verified monotone inverse-root oracle; float root finding alone cannot certify a hull.

## Potential solver uses, not yet tested

- Tighten a whole chain's state, production and control boxes before spatial branching.
- Recognize implied fixed states and split independent additive segments, preserving exact endpoint identity and total-gap accounting.
- Construct a feasible start backward from an allowed terminal state.
- Certify a unique trajectory and evaluate its objective without optimization when every projected state is a verified singleton.

An objective cutoff, global resource sum, cycle or extra cross-stage constraint breaks the exact-projection argument unless explicitly incorporated. Ignoring such a constraint can still yield a relaxation-valid necessary bound, but cannot justify a full-model feasibility or uniqueness claim. Performance and integration remain untested.
