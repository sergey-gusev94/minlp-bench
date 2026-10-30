# BT04: literal direct-P pooling singleton screens

This packet re-derives the bounded-circulation and physical-forest singleton
contracts. The source/cost decision is **DEFER for both solvers**. The official
lee2 input has a verified literal direct-P core, but no complete authenticated
current probing state with a certified useful witness was admitted. No native
singleton success rate, marginal cost, avoided endpoint LP, or solver speedup
is established. `ready_for_code=false`; `ready_for_implementation=false`.
Production implementation and measurements are NOT STARTED. The bounded
baseline observations below are source diagnostics, not feature experiments.
The fresh whole-packet review receipts and final seal govern mathematical
acceptance independently of this source/cost deferral.

## 1. Ownership, sources and selection

Only BT04 is developed here. BT05 uses coupled PQ path-margin repairs and
persistent q/y ceilings, sometimes with nonzero path economics. It is a
different formulation and repair contract. No PQ, STP, eliminated, recursive,
or source-proportion column is relabeled as a concentration to claim BT04.
No shared report, production tree, feature registry, branch, PR, workflow,
search policy or feature row was changed. Native observations used one solver
process at a time and one numerical-library thread. All outputs are here.

`source-manifest.json` pins copied bytes, sizes, origins and frozen solver
objects. The notes HEAD is metadata only: untracked note bytes and their
scoped acceptances, not HEAD alone, are the evidence. `antecedents/` contains
the complete live NB/NS notes, checks, local audits and verification records;
the complete retained structural audit; and historical review receipts.
`antecedents/reviews/ACCEPTED.md` reconciles NB1–NB6, NS0–NS6 and SF1–SF7.
Historical author-time 0/2 labels do not override those scoped acceptances;
those acceptances do not approve this packet or any native implementation.

Selection was fixed before observation: exactly the seven retained files in
the assigned structural audit, plus the official `genpooling_lee2.nl` named
by the brief. They are seven byte identities, six problem-name groups (the
two Adhya2 formulations are one group), not a corpus structural census or a
proof of physical equivalence of those formulations. The local corpus has
1609 NL files; the harness full set includes lee2. `source_audit.py` verifies
the archive against the pinned harness archive SHA and verifies lee2's bytes
against its unique archive member. No other official model was screened for
P-form or forest eligibility. None was selected by observed success.

The six other retained files are source/path-proportion or STP formulations.
Their all-original-fixed unary residual masks do not provide flexible physical
repair; freeing their path variables retains coupled capacity/quality rows
and nonzero objective coefficients. Their apparent unary forests under the
first projection are not physical pooling forests. Their physical mappings
are cyclic as documented in the retained audit; no forest plugin is justified
by this sample. A finite negative sample establishes no global absence.

For lee2 the retained zero-based OSiL map is
`a[i,l]=4*i+l` (5 sources, 4 pools), `f[l,j]=20+3*l+j` (3 terminals),
`p[l,k]=32+3*l+k` (3 attributes), and activations 44–52. Its physical graph
is K(4,3), with 7 vertices, 12 distinct physical arcs and cycle rank 6.
One shared lift per physical outlet/attribute gives 36 products. After exact
terminal sign-pair normalization there are three incidence components with
cycle rank 6 each. Counting the unpaired original specification factors gives
a different residual rank, 45; it is not a physical edge count.

`source_audit.py` independently reads the official NL through the matching
baseline reader and matches **all** 53 domains, 92 rows and the complete
minimization objective against the retained schema after decoding its decimal
coefficients to binary64. The explicit NL-to-OSiL column permutation is
`[20..43,0..19,44..52]`; row ordering is also different and the complete
bijection is in `source-audit.json`. Every row polynomial is retained as an
exact rational over the decoded binary64 coefficients. This is stronger than
a header/name match, but it remains original-source admission, not LP-state
admission. Decimal OSiL rationals alone are not current LP authority.

Retained rows 6–9 are pool mass balances; 10–21 are pool quality balances;
22–30 and 31–39 are exact opposite polynomial terminal inequalities, paired
into nine equality specifications. Both signs, including every physical-flow
coefficient, must match before pairing. The other 62 rows, including gating,
capacities and demands, are affine in the fixed originals. All nine activation
variables are binary and carry fixed costs. The objective has no quality-lift
cost; its whole value, including activation costs, is fixed during repair.
A continuous LP witness is not an integer solution; rounding is addressed
separately below. Complete source correspondence includes these rows and
costs rather than discarding them to manufacture a network.

## 2. Complete mathematical input and exact repair

Use a literal, uneliminated concentration P-form without pool-to-pool arcs.
Sources i, pools l, terminals j and attributes k are explicitly indexed.
Each physical outlet arc e=(l,j) has its own nonnegative flow f_e, even for
parallel arcs. Originals x include nonnegative bounded intakes a_il,
bypasses b_ij, flows f_e, bounded possibly signed concentrations p_lk, and
explicit affine-only coordinates. All original boxes B are finite rational
intervals. Source quality C_ik is constant. Mass, supply, capacities,
demands, activation rows and every other original-only row are checked.
There is one continuous, shared product lift per outlet and attribute:

    w_ek = p_lk f_e,
    sum_{e at l} w_ek = M_lk(x) = sum_i C_ik a_il,
    Qlo_jk t_j - B_jk(x) <= sum_{e at j} w_ek
                         <= Qhi_jk t_j - B_jk(x),
    t_j = sum_{e at j} f_e + sum_i b_ij,
    B_jk(x) = sum_i C_ik b_ij.

The ordinary objective is v(x)=c0+c*x, with no lift cost, in minimization
units and cutoff v(x)<=U. Any extra coupled lift row is outside the exact
network characterization until separately handled. Unary lift bounds are
allowed by intersection. Every source expression occurrence, constant,
row side, substitution and column copy must be accounted for.

Fix all originals at a supplied rational xbar in B. This point is an input,
not something acquired for free. For a product with input boxes [ls,us],
[lt,ut] and values s,t, evaluate

    L = max(ls*t+lt*s-ls*lt, us*t+ut*s-us*ut),
    H = min(us*t+lt*s-us*lt, ls*t+ut*s-ls*ut),  g=s*t.

Intersect [L,H] with every current applicable unary lift restriction.
Reject false original-only rows, boxes, cutoff or empty intervals first.
Terminal sums lie in the sum of initial fiber intervals. Intersect that
finite sum interval with the supplied terminal range, replacing missing
sides by these implied sides; a degree-zero terminal has attainable sum 0.
Pool ranges are [M,M]. This clipping is redundant in the complete fixed
system, and its constants remain part of every cavity subproblem.

**P1 (circulation).** For each attribute independently, form arcs root->pool
with [M,M], pool->terminal with [L,H] for each physical edge, and terminal->root
with the clipped terminal range. Feasible circulation is equivalent to fixed-
input lift feasibility. Pool conservation is its quality row; terminal
conservation equates its return arc with its incoming product sum. Summing
these gives root conservation. Conversely any satisfying lift uniquely fixes
the root arcs. Attributes combine because all their shared originals are
fixed. Signed quality masses are mathematical flows and cause no problem.

Subtract each signed lower bound l_e and keep capacity u_e-l_e. Let
`d_v=sum_in l_e-sum_out l_e`. Add super-source->v of capacity d_v when
positive, and v->super-sink of capacity -d_v when negative. A max flow
saturating total D=sum positive d_v is equivalent to feasibility: residual
outflow minus inflow equals d_v. Add lower bounds back and replay the complete
system. A failed max flow gives a cut with
`sum_out(S) l_e > sum_in(S) u_e`, where S is the complement of the original
vertices reachable from the super-source in the final residual graph.
Such a cut certifies failure of this slice, not original-model infeasibility.
D=0 needs no augmentation. Empty intervals and false isolated rows fail.
These are classical bounded-circulation facts, not a new flow algorithm.

For a chosen original-coordinate action i, fix every product touched by i to
its graph value g. An outlet flow forces one product per attribute. A single
concentration p_lk forces its **entire** pool star in attribute k. Intakes,
bypasses and affine-only labels force none. All other products may move.
Running P1 on these changed intervals is an exact cyclic singleton oracle.
Lee2 must use this cyclic route; removing one edge or forgetting parallel
arcs to obtain a forest is invalid.

## 3. A true physical forest gives one complete singleton batch

**P2 (forest calibration).** Suppose the physical undirected multigraph on
pools and terminals is a forest. Two parallel arcs are a length-two cycle.
Subdivision by one product-variable node per edge gives an incidence forest
for each attribute. Pool factors are one equality and terminal factors one
range each; exact duplicate/sign-pair consolidation requires proof first.
Keep zero/singleton edges for this sufficient recognition rule.

For an incidence (v,r), let C(v->r) be the exact projection of the variable-
side subtree including its fiber I_v. Let D(r->v) omit that fiber but retain
the row's fixed clipped range [rlo,rhi]. Then

    C(v->r) = I_v intersect all D(s->v) for s != r,
    D(r->v) = [rlo - sum_{u != v} upper C(u->r),
               rhi - sum_{u != v} lower C(u->r)],
    P_v = I_v intersect all D(r->v).

At a variable the branches share only its value, giving intersection. At a
factor its child subtrees are disjoint. Their interval sums attain every
value between their summed endpoints: start at all lowers and fill available
capacities. Intersecting this sum with the row range proves the displayed D
formula. Induction from the leaves proves both directed projections, and
then the full P. Empty child subtrees are infeasible; never subtract endpoints
of an empty interval. An upward pass decides base feasibility for each
component, including components with no products. Isolated factors check
0 in their ranges. If any component or original-only/cutoff test fails,
**every flag is false**, including affine-only labels and empty stars.

After a feasible upward pass, a downward pass computes all reverse messages.
At each factor, prefix/suffix lower/upper sums give all leave-one-out sums
in time linear in its degree. At variables use prefix/suffix intersections,
anchored by I; here variable degree is at most two. No squared-degree scan,
real infinity subtraction, or bounded-depth recursion is required. All
numerical endpoints are finite after initial clipping.

**P3 (all singleton flags).** After this single calibration:

* flow f_e passes iff g_ek belongs to P_ek for every k;
* concentration p_lk passes iff every star target belongs to C(ek->pool(l,k))
  and their sum equals M_lk;
* affine-only labels pass iff the complete base slice passes.

For one flow, exact projection membership is necessary and sufficient in
each independent attribute. For one concentration, remove its factor. The
neighbor branches are disjoint precisely because this is a forest. Their
cavity memberships supply compatible extensions; the sum test restores the
removed row. This proves necessity and sufficiency, including empty stars
whose checked M must be zero. Each product participates once in a flow test
and once in a star test. This is one all-singleton result, not separate new
features for the generic star lemma and the native corollary.

To reconstruct, root a successful component at its forced variable or pool
factor. Assign the forced target(s). At a row with fixed parent value t,
intersect its required child-sum range with the sum of child intervals.
Choose a value in that intersection and fill from lower endpoints. Descend
iteratively; use a base solution in untouched components. The same inductive
interval proof establishes a complete attaining lift. Independently replay
all rows, bounds, fibers, selected graph equalities and cutoff. Untouched
products need only satisfy their relaxation, not their nonlinear graphs.
A relaxed witness is not an incumbent or an original-optimum attainer.

## 4. Publication authority and noncomposition

**P4 (restricted objective ceiling).** Let F({i},xbar) be the full fixed-
input slice above. The smallest box C_i subset B containing xbar and changed
only on i fixes i to xbar_i. Exactly its incident McCormick fibers collapse
to graph values. Other fibers are unchanged. Thus F is the fixed-input slice
on C_i. A successful witness on C_i also lies in every containing box by
McCormick nesting. Conversely a common witness for all those boxes lies in
C_i. This proves the common-witness equivalence for the specified family.

If Lcert<=L(B) is certified for this **same relaxation**, repair success and
vbar=v(xbar)<=U imply, for relaxation-sound future bound updates on i only,

    L(B) <= L(C_t) <= vbar,
    0 <= L(C_t)-L(B) <= vbar-Lcert.

Each update retains the witness's projection because it is cutoff-relaxation
feasible; rebuilt incident envelopes retain its exact graph values. Induction
proves persistence. Fixed rows, objective, unselected bounds and lift-domain
restrictions stay unchanged. A tighter cutoff is permissible only while it
remains at least vbar. If vbar=L(B), the objective gain is zero. A floating LP
status/dual without independent certification is not this premise. Different
successful singletons can require different lifts and cannot be united.

This theorem permits declaring selected work unpromising under an explicitly
objective-only policy; it is **not an endpoint certificate**. For a current
endpoint LP, a full checked feasible point with x_i=l_i proves min x_i=l_i;
with x_i=u_i it proves max x_i=u_i. An epsilon-distance witness only caps
possible movement by that distance. A singleton success with interior x_i
proves neither assertion. Example: variable x in [0,1], original row x>=1/5,
zero objective and supplied xbar=1/2. Its affine-only singleton slice passes,
yet lower-end OBBT tightens 0 to 1/5. Adding a disconnected valid P block
preserves this distinction. Hence no endpoint solve may be skipped from a
singleton flag alone. Existing feasible endpoint filtering already uses the
appropriate full-point certificate. Restoring lifts while holding xbar fixed
can at most recover a previously unavailable full witness at that same face;
it cannot move an interior original coordinate to the face for free.

Even zero objective gain leaves possible width reduction, useful dual/LVB
information, better conditioning and downstream search benefit. A failed
screen gives no new bound, no proof of profitable OBBT, no trajectory
infeasibility, and no original infeasibility. Integer rounding preserves the
argument only when the retained value is integral on every rounded original
coordinate and every additional applicable integer row is checked. Original-
valid nonlinear deductions may remove a nonphysical relaxed witness; the
persistence proof covers relaxation-sound updates, not arbitrary deductions.
Current extra rows can be checked for a one-state witness, but regenerated
rows or changed row families require new persistence proof or reverification.

**P5 (boundaries).** The exact fixture in `check_exact.py` has one pool,
qualities 0 and 1, intakes 1/4 and 3/4, pbar=1/2, two unit-box outlet flows
1/2, missing terminal quality specs and allowable demands [0,1]. Source and
intake capacities one suffice; mass is one and quality mass 3/4. Both product
fibers are [0,1/2]. Zero economics satisfies cutoff one. Each flow target 1/4
extends with partner 1/2, so both flow flags pass; their joint target sum is
1/2, not 3/4. Concentration fails its star sum test. True projections are
[1/4,1/2]. This is a complete fixed-input counterexample to union, with no
claim of original infeasibility or positive objective gain.

On a cycle, even exact marginal intervals plus the star sum are insufficient.
Pools A,B,C connect to terminals 1–4 as A:all four, B:1,2, C:3,4. All outlet
flows are one in [0,2]; concentrations are 1/2,7/10,3/10 in [0,1]. Intakes
from 0/1 sources are A:(2,2), B:(3/5,7/5), C:(7/5,3/5), with source capacities
four and intake bounds [0,4]. Terminal demand is two and exact quality 1/2,
so each quality sum is one. Zero economics and cutoff one apply. Fibers are
A:[0,1], B:[2/5,1], C:[0,3/5]. The lift A:(3/10,3/10,7/10,7/10),
B:(7/10,7/10), C:(3/10,3/10) passes every row. Elimination gives
A1+A2=3/5 and A3+A4=7/5. Thus A's exact marginals are [0,3/5] twice and
[2/5,1] twice. Each A target 1/2 extends using partner 1/10 or 9/10;
B/C targets already occur at the base. All eight flow flags pass. A's entire
star has entries in the true marginals and sum two, but its two pair sums
are one and violate the equations. Ordinary circulation detects the failure.
No tree algorithm on a cyclic graph, complexity lower bound, or benefit claim
is inferred. Parallel arcs likewise cannot be silently collapsed.

## 5. Numerical, cost and refusal contract

Treat finite native binary64 values as their exact dyadic rationals using
bit-preserving capture; nonfinite data or unknown infinity sentinels refuse.
Capture row constants, sides after row constants, aggregation/substitution
coefficients, column bounds, auxiliary IDs, local/global scope, objective sense
and offset, cutoff convention, current point and pending OBBT directions from
one immutable state. Shared monomials in original expressions do not prove
that native auxiliary columns are identical or that extra sum auxiliaries
are free. Every relevant native column/row must be mapped and checked.
Unknown rows/maps are UNSUPPORTED, not mathematical infeasibility.

Discovery may use approximate flows/LPs. Positive authority comes from exact
rational replay of the full point against the **actual** state and selected
graph constraints, or a rigorous directed certificate strong enough to imply
those checks. Outer projected intervals alone are insufficient: an outer
projection can contain an unattainable target. Inward arithmetic can produce
a sufficient feasible inner witness but is incomplete. Equality rows require
exact residual zero or a validated reconstruction; a feasibility tolerance
alone cannot certify them. Row/fiber calculations and objectives must use
outward enclosures for exclusion and exact or sufficient inward/attained
checks for acceptance. No transcendental functions or assumed libm error
bounds are needed. Do not accept a rounded graph value from hardware
multiplication without certifying the intended exact dyadic product relation.
There is no row export or native bound publication in this packet.

Let H count 1 plus all raw variables, original labels, rows, bounds, objective
entries, attribute copies and nonzeros that must be read, including zeros,
repeats and cancellations. Include expanded source-arc-attribute evaluation
incidences even if a source-quality table is compressed. Let n be reported
original labels and q product lifts. Acquisition of xbar and Lcert is separate.
P2/P3 give O(H+n) rational/index operations and stored rational/index records
for a genuine forest. Feasible base and one full requested witness cost O(H)
more; n lazy handles cost O(n). Materializing n q-entry lifts costs Omega(nq)
output and simple traceback costs O(nH); repeating n original coordinates in
every point costs Omega(n^2) additional output. No cost is hidden as an LP
oracle call. For cycles, one Edmonds–Karp repair costs O(H^3) arithmetic as a
loose bound, O(H) working records; independent n singleton calls cost
O(nH^3). This is a safe baseline, not best network complexity or claimed
measured cost. Reuse across independent attributes/components can reduce
paid work without changing the contract.

For raw rational encoding length Lraw, bounded-degree fiber products and
explicit sums have evaluated encoding length Leval polynomial in H+Lraw.
A common denominator equal to the product of evaluated denominators has bit
length at most Leval. Message/reconstruction operations thereafter are sums,
differences, min/max and comparisons on its lattice. Across O(H+n) operations,
each binary sum at most doubles magnitude, giving the deliberately loose
numerator bit bound O(Leval+H+n+log(2+H+n)). Flow residuals are bounded by the
sum of encoded capacities/supplies on the same lattice. Exact normalized
rational arithmetic therefore has polynomial bit time and storage, charging
actual source/certificate/output encoding and logarithmic index bits.
Arithmetic-linear work is neither bit-linear work nor a speed claim.

Budget exhaustion, stale state, missing finite domains, failed reconstruction,
nonzero unverified equality residual, cutoff mismatch, unknown product owner,
extra coupled rows or missing current-row metadata yield no screen. A proved
infeasible declared slice may return false but cannot tighten original bounds.
No general response-session cache or persistent mutable-model engine is built.

## 6. Native owner and baseline observations

Discopt objects are pinned to 8740242d1688072bd9b444cc106a5b2370ccad86.
The harness calls `from_nl` then `model.solve(time_limit=...,threads=1)`.
`run_obbt_on_relaxation` consumes current inequality rows, internal minimizing
objective/cutoff and bounds, equilibrates rows, and already uses persistent
CSC and warm bases; width/deadline skips and optional top-k scoring exist.
It is not necessarily the default owner. `build_spatial_kernel_spec` compiles
original expressions into fixed/envelope rows for the Rust spatial kernel;
its returned template is not a live node LP. Rust `obbt_probe_sweep` already
runs warm directional LPs in-kernel; moving a Python loop there is no BT04
advance. Fixed-row/RLT ownership and every default route would need inspection
at the actual selected state before any implementation hook is released.

`observe_discopt.py` ran once with the installed matching baseline Python,
three-second ordinary solve limit and one thread. All 377 tracked installed
Python source files matched frozen bytes; the native extension's actual hash
is recorded, with its baseline wheel/package provenance. The matching build
is a supplied reusable facility; this packet does not independently reproduce
its native build. No ignored feature extension was loaded. The observation
returned time_limit, objective/bound None, nodes zero, with a warning that no
valid dual bound was produced. The read-only profiler observed no named OBBT
or spatial-spec call, captured no LP, and changed no route, row or bound.
The warning is not diagnosed as a baseline defect or an unenveloped term.
There is no useful primal/lower pair, base witness or pending-endpoint list.

SCIP objects are pinned to ab5d7f0d7f94588f9112b5a2800e53da1a855bcf (AB5),
not historical main a767. `prop_obbt.c` already defaults to trivial feasible
LP-primal endpoint filtering, generalized variable bounds and a cutoff row;
aggressive filter rounds are default false. `filterExistingLP` may still solve
a filtered bound's LP to obtain useful genvbounds. LP columns/rows, active
transformed substitutions, local bounds and the probing cutoff belong to the
live OBBT callback, not the original NL or postsolve CIP alone.

A first shell attempt used menu syntax `set lp threads 1`; threads is an
advanced parameter and the menu rejected it. Subsequent commands stayed in
that menu. Exit zero did **not** mean solve success: no problem or LP was
loaded. Both raw attempt logs/commands are preserved. One corrected observation
loaded the three parameter assignments from `scip-observe.set`: lp/threads=1,
parallel/maxnthreads=1, limits/time=3. All other search/presolve behavior was
default. The release binary hash matches its immutable AB5 snapshot receipt;
its banner identifies optimized mode, SoPlex, PaPILO, AMPL/MP and Ipopt.
No build was performed. Settings, argv, output and full post-limit LP/CIP
exports are retained in `observations/`.

SCIP read 53 variables (9 binary,44 continuous),92 constraints; default
presolve retained 53 variables and 89 constraints. At the three-second limit,
the transformed CIP lists 119 variables and 89 initial/91 maximal constraints;
the exported node LP has 154 rows and 119 indexed columns. Its objective
substitution includes a CIP offset -7892.1 that must accompany the displayed
LP objective for original-value claims. The log records 3 OBBT calls, zero
OBBT domain reductions, about 0.06 seconds in that propagator, and 112 aggregate
diving/probing LP calls with 4268 iterations. Those LP totals are **not** an
OBBT-only pending-call list or a BT04 cost comparison. The reported dual/primal
bounds and root behavior are diagnostic floating native output, not exact
certificates. The full logs retain these values and every warning.

This is a complete text export of one node LP, not an authenticated binary64
snapshot from inside the OBBT probing state. No current feasible vector,
optimality certificate, probing cutoff snapshot, pending-direction list,
column-to-original/product substitution bijection, or full-row repair was
obtained. The 66 additional transformed variables include expression
auxiliaries whose precise ownership is unqualified here; they cannot simply
be identified with 36 products. All154 exported rows remain in the packet;
none is removed to infer a network. Dump decimal values may round-trip, but
this packet neither proves that contract nor binds them to a live probing
instant. Therefore actual product fibers and current full-row admission,
base-witness success, singleton pass rate and marginal-native cost remain
UNKNOWN for both solvers. No native screen was attempted on a weakened LP.

The bounded observations stop here under the source gate. Increasing the
solve limit, disabling presolve/strengthening, choosing a different route,
or instrumenting a new binary is not justified merely to force an admission.

## 7. Prior work, improvements and joint decision

Audet et al.'s local primary text motivates the flow/concentration equations;
Gleixner et al., Section3.2/Remark5, gives feasible endpoint filtering and its
lost-LVB caveat. Bounded flow, two-way tree consistency and feasible-primal
filtering are classical. Local adaptive-OBBT certificates, October3 R1–R4 and
September22 iterated bounds already supply persistence, protected witnesses
and repeated-envelope nesting. NB specializes those facts to native pooling;
NS supplies the explicit all-singleton edge/star batch. No publication
priority or absolute unimprovability claim is made. The historical NB5 gap
example is already solved by elementary one-dimensional analysis, and its
original physical endpoint witnesses protect more coordinates. It is not
native evidence for a profitable new screen.

The copied report inventories and topic map cover the existing measured
families. Their selected campaign excludes protected-box/OBBT/pooling-repair
methods; integer/assignment/count/quadratic kernels do not establish this
consumer. Book/star and path cuts can add stronger rows in their own qualified
variants; their cuts cannot be silently ignored in any future integrated
state. They are not baseline BT04 features. No existing recommendation or
measured count is changed here.

Meaningful improvements considered and their disposition:

* **Use ordinary circulation on cycles:** adopted as the first comparator and
  correct lee2 oracle; it avoids exponential cycle conditioning and a false
  forest recognition. It is already NB's classical baseline, not a new port.
* **One calibration for true forests, lazy witnesses:** adopted in the theorem,
  including prefix/suffix degree work. No authentic retained forest found,
  and no forest-native implementation proposed on that basis.
* **Component/attribute reuse and direct graph-residual mask first:** accepted
  as call-local cheap filters. Already exact incident products make a singleton
  trivial. Untouched independent attributes can reuse a certified base lift.
  These do not acquire a missing native state or extend to PQ recourse.
* **Exact constant-row, capacity and star-sum tests before flow:** adopted;
  false pool sums reject a concentration cheaply. Finite missing-side clipping
  and no throughput division cover zero-flow degeneracy. One source acquisition
  may be shared across the entire batch, never across unvalidated states.
* **Residual-network arc projections on cycles:** a plausible classical reuse
  alternative for single-edge queries. Concentration stars still need joint
  feasibility, as P5 shows. Deferred without a native pending-work/cost case;
  no new cyclic batching complexity is claimed.
* **Ratio proposals p=M/F and deleting verified zero-width arcs:** can be useful
  sufficient producers/recognition refinements with all-row checks, but change
  the supplied original projection or need explicit row elimination. They are
  not implemented or relied upon. F=0 has no defined ratio; no division-based
  claim is made. The bounded spec asks for a state/witness before expansion.
* **Extra whole-pool/terminal hulls:** NB's explicit persistent local convex
  support certificates are valid sufficient checks when all supports, averages
  and selected-coordinate equalities are supplied. Checking membership once
  is not persistence under rebuilt hulls. Discovery can dominate, and no such
  supports exist for the observed native state here. A coupled whole-model
  hull is a stronger separate baseline; no termwise screen can claim it.
* **Generic response-session engine, coupled PQ port, exponential small-pool
  extension and broad parser:** deferred as unnecessary unsupported complexity.
  BT05 owns coupledPQ. A narrow frozen-state adapter is the next diagnostic.
* **Skip endpoint calls solely from a zero objective ceiling:** rejected by
  P4's endpoint distinction. Any future objective-only screen must state its
  policy and charge possible lost width/dual work rather than call such LPs
  redundant without the appropriate endpoint witness.

Historical adverse records remain: NB4(b)'s endpoint support shortcut required
explicit McCormick-feasible input; NS's clipped-system cavity meaning and
full-relaxation replay needed clarification; NS's author checker had an initial
summary-key failure and added empty-range rejection. Complete verification and
historical review bytes are retained. No old timing, assertion count or
acceptance is promoted to current solver evidence. Own checks and reviews
are separately recorded in `validation.md` and `reviews/`.

The smallest reopening diagnostic is **one read-only snapshot from the actual
unmodified default OBBT owner**, for official lee2 at either frozen baseline:
all current rows/columns and binary64 bits, original/auxiliary substitutions,
current box, objective/offset/cutoff, available point and lower certificate,
and the directions still pending after existing filters. Admit or refuse every
row. Replay one cheap full-row base witness; test the predeclared singleton
set (24 product-bearing lee2 labels, plus all affine-only labels if admitted)
with complete circulation. Distinguish objective flags from endpoint-face
witnesses. Record success/failure/unsupported counts, acquisition/replay/flow
work and the warm LPs **actually** avoidable under that same contract. If the
rows are stronger, test complete proposed witnesses against them; do not remove
them. A successful one-state check still needs a future-row persistence argument
for a multi-round claim. This diagnostic is a condition, not a released task.

Conditional Discopt PR scope: one default-OFF call-local screen at the actual
Python relaxation owner or Rust spatial OBBT owner identified by that snapshot;
no dual backend, new route or generalized session framework. Conditional SCIP
PR scope: one default-OFF OBBT callback screen after existing trivial filtering,
with complete probing-state substitution/replay and unchanged genvbound policy
explicitly assessed. These are at most one PR per solver for this family,
not authorized implementations. Each needs independent source/numerical reviews,
exact-option activation and OFF qualification before a separate protocol run.

Joint decision: mathematical contract retained; source/cost readiness deferred
for **both** solvers. Do not add a dormant plugin, production code, feature row,
PR or experiment. Root must integrate, build, read back and independently
review the actual shared report before any later code release. This packet
leaves `ready_for_code=false` regardless of its mathematical review result.
