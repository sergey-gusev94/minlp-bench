# A three-component positive-lower budget preserves all ordinary endpoints

2026-10-27, revision 2. **CFB0–CFB4 and every new supporting proof, helper, data, event-maintenance, scope and cost claim: candidate, 0/2 fresh full independent mathematical/issue reviews.** Accepted CCFP/DS results are dependencies, not review coverage for this extension. No numerical LP, new partition, price/basis search, mandatory-set enumeration, endpoint acquisition, or new state/fixture was used.

The accepted CCFP result requires all non-q lower bounds to be zero. That restriction can be relaxed for the same retained `sppb0pq` source: retain every whole owner component containing a positive lower endpoint, including positive **W** lower endpoints, and delete only components that still admit zero. The existing component-cost certificates remain valid because they use nonnegative fields, fixed caps and complete columns, rather than zero lower endpoints.

The concrete candidate consequence is simple. **At any supplied current state with positive non-q lower bounds confined to at most three of the accepted 21 components, every globally nominal-original-valid objective floor preserves all 3,074 ordinary coordinate endpoints**, when T≤U. Factor boxes can otherwise have arbitrary valid nested positive lower endpoints in those components, and all current canonical McCormick planes are required. This is a supplied-state theorem. It does not establish that such restrictions are globally sound propagation, that such states occur often, or that a mixed OBBT trajectory stays inside this budget.

## CFB0. Fixed source, current state and mandatory components

Use the complete immutable accepted CCFP packet `reviews/inputs/coupled-component-floor-projection-r1/`. Its full matrix fingerprint is

```
85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec.
```

The source has 1,537 fields: 174 q, 210 primitive y and 1,153 distinct W=q*y. The accepted symbolic owner partition has 21 components. Each W belongs to the component of its actual primitive partner y; let Z_D denote all primitive and W fields in component D. These sets partition all 1,363 non-q fields. We do not recompute a partition, substitute a new q, or search for a better decomposition.

An admitted current uncut LP R preserves every accepted raw affine row, complete column and fixed capacity-RLT row. Its q boxes are closed subintervals of nominal [0,1]. Each non-q box `[a_j,d_j]` satisfies `0≤a_j≤d_j≤nominal_upper_j`. Every ordinary plane for W=q*y is built canonically from the **current** q and primitive y boxes. There are no extra cuts or silently changed rows. Product-box lower bounds are independent box constraints and are included in a_j. This family is compact and convex, possibly empty.

Define the mandatory set from the supplied bounds, not from a selected primal:

```
A={D : some j in Z_D has a_j>0}.                   (1)
```

Thus a positive W lower endpoint retains its whole y-owner component, even if every primitive lower endpoint there is zero. Positive q lower endpoints do not enter A because q is always retained. For one selected component C, let H_C=A union {C}. Define s_C(p) to keep q and every field in every Z_D with D in H_C, and set all other non-q fields to zero. This is the only section considered; no retained-subset optimization is proposed.

## CFB1. Exact current-row feasibility and additive cost bound

For every p in R, s_C(p) is in the same uncut R.

* Every deleted field has lower endpoint zero by (1), and its upper endpoint is nonnegative. Retained fields and all q are unchanged, so all their boxes hold, including arbitrary positive primitive or W lowers.
* Accepted CCFP's 17 q-only rows are unchanged. Each of its 735 one-component zero-compatible rows is entirely retained or set to zero. Deleting nonnegative fields from any of the 52 shared nonnegative upper-cap rows cannot increase activity. These roles exhaust all 804 raw affine rows; shared capacities need not decouple.
* Each complete column is wholly retained or becomes `0=0`. Each fixed RLT `sum W-P*q≤0`, P≥0, has unchanged q and a nonincreased nonnegative W sum. All 174, including the restored target, remain.
* For a retained product, its q,y,W and **current** planes stay unchanged from p. This directly handles an arbitrary current primitive lower endpoint a_y>0; we do not substitute zero or impose a graph section in a retained component. For a deleted product, both its primitive and W lower endpoints are zero, and y=W=0. With q in [l,u] and primitive upper d≥0, the four current planes reduce to `0≤0`, `d*q≤d*u`, `-d*q≤-d*l`, `0≤0`. These hold for d=0, l=u, and all other degenerate intervals as well.

An empty q simplex or other infeasibility is harmless: the pointwise premise p in R then has no instance. This is a symbolic proof using the accepted complete row/owner classification, not an inference from a numerical fixture.

Let `v_D(p)=sum_(j in Z_D)c_j*p_j`. CCFP2's full-space certificate proves `v_D(p)≥B_D` using only W/y nonnegativity, a fixed complete cap and complete column equalities. Positive lower bounds preserve those premises; current plane coefficients do not appear in that certificate. Its 21 saved constants therefore remain valid at every CFB0 state. There is no q objective coefficient or objective constant. Consequently

```
v(s_C(p)) = sum_(D in H_C) v_D(p)
           ≥ sum_(D in H_C) B_D = b_C(A).          (2)
```

There is no double counting when C is already mandatory. This lower bound is required for this proof; it is not asserted necessary for every possible projection equality. The section can be LP-only and above U. Original validity of T alone would not prove (2) without the imported component certificates.

## CFB2. Projection, endpoints and the exact admission gate

For finite T,U require T≤U. Let `K={p in R:v(p)≤U}` and `B={p in R:T≤v(p)≤U}`. If `T≤b_C(A)`, their projections onto q and all fields in H_C are equal.

Proof: B⊆K gives one inclusion. For p in K with v(p)≥T keep p. Otherwise s=s_C(p) is uncut feasible and `v(s)≥b_C(A)≥T>v(p)`. The exact map

```
theta=(T-v(p))/(v(s)-v(p)),
p'=(1-theta)*p+theta*s                             (3)
```

has positive denominator and 0<theta≤1. It is feasible in the convex uncut R, has v(p')=T≤U, and preserves q and every retained field. This proves the reverse inclusion. The section s need not meet U. T=U, v(p)=T and v(s)=T are included; there is no zero division. Empty K implies empty B; a point in K would construct one in B, so the equality also covers emptiness. Compactness gives attained min/max values when the sets are nonempty.

To cover **every** selected C define `S_A=sum_(D in A)B_D`. The minimum of these supplied sufficient bounds b_C(A), rather than a necessary bound for actual projection equality, is exactly

```
budget(A)=S_A + min({0} union {B_D : D not in A}).   (4)
```

Indeed, a selected C in A gives b_C=S_A; a selected C outside A gives S_A+B_C. Every saved B_D≤0, so when A is nonempty and the outside set is nonempty its outside terms cannot exceed S_A, and including zero in the minimum is exact. If A is empty, the actually possible selected bounds are the B_C; including zero does not change their minimum because every saved B_C≤0. If all components are mandatory, the outside list is empty and (4) is S_A. These observations prove the formula in all cases without enumerating mandatory sets or optimizing their membership.

The direct gate `T≤U` and `T≤budget(A)` therefore preserves all selected projections. Each field is q or belongs to one selected component, so **all 2*1537=3074 ordinary endpoint values agree at this matched state**. Their exact values are not computed here. The separate projection equalities do not imply equality of the full joint union of components or of economic minima.

An already valid no-floor outer certificate remains valid after adding the floor by inclusion. A validated old feasible endpoint attainer can be retargeted with (3) for its owner component and keeps its coordinate objective; exact old supports or certified approximate-optimality brackets transfer. Approximate feasibility is not licensed. Acquisition of old supports, point encoding and current-state/cutoff validation remain paid. A no-floor dual embeds with floor price zero; an old floor-priced vector need not remain valid after floor replacement. Equality at one state does not justify reusing a point or price at a different state or U.

## CFB3. Uniform consequence for at most three positive-lower components

Sort the 21 saved constants once in nondecreasing order (ties by component root). The first five distinct owners and bounds are

```
(root 177, -11310), (193, -9184), (181, -9120),
(206, -8960), (185, -8470).
```

All saved constants are nonpositive. Their four-smallest and five-smallest sums satisfy, exactly,

```
P4=-11310-9184-9120-8960=-38574 > J,
P5=P4-8470=-47044 < J,
J≈-40835.979012843585,
P4-J≈2261.9790128435875 > 0.                        (5)
```

The checker sorts those same 21 fixed numbers and verifies every constant, both exact sums and both signs. It enumerates no mandatory sets.

Any set of at most four **distinct** owners has sum at least P4. For a four-owner set this follows by ordering its values: its kth smallest value is at least the kth globally smallest value for k=1,...,4, so summing gives P4. For a shorter set, pad it with unused owners to reach four; there are 21 owners, and adding their nonpositive constants cannot increase the sum. Apply the four-owner bound to the padded set, then remove the padding to obtain the asserted lower bound. Distinct owner unions count each component once; there is no repeated multiplication by the worst constant.

For |A|≤3 and every selected C, H_C=A union {C} has at most four owners. Hence b_C(A)≥P4. This covers A empty, one, two or three mandatory components. If C is already in A, the union has one fewer owner; the same padding proof covers it. No nonexistent selected-in-empty-A case is required.

Let M be the nominal original minimum. Accepted CI proves a nonempty compact original feasible set and M≤J. Every floor T globally valid for that nominal original problem satisfies T≤M≤J. Thus (5) gives T<P4≤b_C(A) for every C whenever |A|≤3. With T≤U, CFB2 applies and all 3,074 endpoints are preserved. For a genuine global original incumbent upper cutoff, M≤U gives T≤U automatically.

The accepted incumbent need not survive the supplied current box: the global comparison uses nominal validity, while the component-cost bounds are uniform on every nested state. A **node-local** valid floor can exceed J if the node excludes that incumbent; it must instead pass (4) or a separately valid local comparison. Such a local comparison is not supplied here.

No positive bound is claimed implied by the nominal model. The theorem applies conditionally to the supplied restriction; its bounds may represent branching or another separately justified operation. It does not assert any nonempty actual positive-lower state has been reached. The inequality P5<J shows only that the five-smallest saved-cost/global-J comparison does not automatically certify every four-mandatory-owner case. It is not an actual failure of projection equality, evidence of infeasibility, a maximality theorem for the true state family, or a claim that some globally valid floor fails. A particular state/floor can still pass the direct gate (4); failure of that sufficient gate proves neither endpoint change nor infeasibility. No subset search, best retained set or general optimal-budget problem is developed.

## CFB4. Admission maintenance, costs and boundaries

Given the accepted decoded owner map and constants, initialize an owner lookup and per-component count of positive non-q lower endpoints by reading all N boxes: O(N+C) index/comparison work and O(N+C) entries, where C=21. Validate nested interval bounds at the same time; q is checked but does not affect the positive counts. Sorting the C saved constants once and summing the first four/five costs O(C log C) comparison/index work and O(C) arithmetic work; that fixed setup is paid. The source decoding, accepted partition/cost-certificate acquisition and verification are separate paid prerequisites.

For a supplied batch of k bound changes at a trusted fixed row/template state, inspect each changed interval and its previous lower sign, adjust its owner's positive count, then recompute A, S_A and the outside minimum by one C-entry scan. This costs O(k+C) rational/index/comparison operations per batch, with no dynamic heap or subset optimization. Recomputing from scratch costs O(N+C) and needs no event-history trust. A batch may alter only uppers without altering A, but current planes still need rebuilding when a factor bound changes. The count-only corollary checks |A|≤3 and the saved global comparison; it does not eliminate interval or matrix validation.

This is an admission calculation, not an implementation of bound propagation or an event API. Untrusted supplied planes must be compared with their complete current canonical templates, with full fixed-row/box scope checked: O(H+N+P) sparse coefficient/template work after trusted roles, plus whatever input decoding/identity acquisition is required. Ordinary plane materialization costs O(P). These are separate from the O(k+C) arithmetic above. The checker in this packet only verifies fixed constants/owner data; it does not validate a new matrix or state.

A section and interpolation on an already validated dense point cost O(N) plus objective evaluation. A requested full untrusted point replay costs O(H+N+P), and k expanded witnesses require Omega(k*N) fields and their actual encoded bytes. No points are constructed in this packet. For rational input lengths b, direct sums of up to C saved constants have O(C*b) bit intermediates, and comparisons also pay floor lengths; count storage needs O(log(N+1)) bits. Charge arithmetic, comparisons and gcd reductions at their actual bit lengths. Current template products, dense interpolation, source bytes and output are separately paid as in accepted CCFP5. There is no unit-cost-rational or end-to-end runtime claim.

The fixed-data helper reads all pinned bytes, parses saved owner/cost data, checks all 1,363 saved non-q assignments and 21 cap-bound recalculations, sorts all 21 constants, and verifies (5). If L is the number of parsed data entries, this costs O(L+N+C log C) index/rational work plus O(Bsrc) hashing bytes. Storage is O(L_dec+(N+C)*w+Bmax) **bytes**, where L_dec is the total stored byte size of decoded JSON/rational data, w bounds bytes per owner/count/index entry, and Bmax is the largest pinned file read into a temporary buffer by sha(read_bytes()). Variable-length rational/index values are charged at their actual bit sizes; these byte units are not mixed with abstract entries. The unchanged helper hashes whole files, rather than using a claimed streaming bound. It does not reconstruct the raw XML, accepted partition or full-space price identities; those are accepted dependencies. No new fixture, state pattern, numerical LP, endpoint solve, price/basis search or mandatory-set enumeration is hidden in this contract.

A mixed trajectory may create a fourth mandatory component, add cuts, change U or leave the declared row/template family. This packet supplies no unrestricted trajectory equality, automatic cross-state cache validity, maximum admissible retained set, generic knapsack theorem, or priority/runtime claim. Classical block deletion, row aggregation and convex interpolation remain the mathematical antecedents. All CFB0–CFB4 units await a fresh full pair.
