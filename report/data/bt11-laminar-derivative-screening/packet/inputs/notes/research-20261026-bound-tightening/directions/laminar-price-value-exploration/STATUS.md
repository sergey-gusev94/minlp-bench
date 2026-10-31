# Laminar price and value channels: the outside-cost bridge remains OPEN

2026-10-29. **One bounded analytical construction attempt. Every new identity,
helper, representation, source/class interpretation, work/TOTAL/bit claim,
policy and value claim below remains 0/2 independent full mathematical
reviews. The author supplies ZERO votes.** No theorem packet is proposed.
Only this new STATUS.md is authored. The broader research goal remains active.

**Disposition: OPEN / defer the proposed all-original economic engine.**
The restricted convolution-and-clip class has a closed fixed-price
quantity map and a closed actual-cost pair map *given the correct endpoint
costs*. One ordinary rooted FB history already supplies cheap upward
profile values; reproducing that interface with a price sweep is not a
material new scalar-query result. The missing part is a paid acquisition
and query method for all outside costs and minimizing policies, without
the old root-cover factor or IR's paid core-profile acquisition. The
outside endpoint reset constants are not supplied by the upward history.
An optimum anchor determines one outside value but does not implement
the required cost accumulation through the implicit price representation.

This is a failed construction attempt, not an impossibility result,
lower bound, new counterexample or rejection of the restricted target.
No scientific program, mathematical example, fixture, checker, optimizer,
vertex/basis/target search, native/model/source-record content scan, old
suite, web/fetch/install, CI or project-wide verification ran. Algorithms
described here were analyzed in prose only. The exhausted scientific
execution budget was not reset by the date.

## Exact restricted input and objective identity — all new claims 0/2

The complete input consists of disjoint explicitly supplied rooted trees
of ROW nodes. For each node v there is a bounded rational outgoing flow
x_v and the actual equality

    x_v = sum_(w child of v) x_w + sum_(j attached at v) z_j + b_v.       (1)

The root flow x_r is fixed to the supplied rational h. Each nonroot x_v
occurs in its own row and its parent's row; each primitive resource z_j
occurs in exactly its owner's row. Every x_v and z_j has its actual finite
rational box, including signed bounds and singleton boxes. The objective
is the full original affine objective

    c0 + sum_v d_v*x_v + sum_j c_j*z_j.                                (2)

If the root flow is a formal boundary rather than an original coordinate,
its d_r is zero; if it is an original fixed variable, retain its actual
cost and query ID. This convention does not drop fixed priced originals.
H counts all actual raw/evaluated/source/index fields and incidences,
before cancellation; L is their complete encoding. Every original row,
box, cost occurrence, constant, source-evaluation field and replay map is
retained and checked. Source expansion and serialization pay their actual
costs. The contract does not silently admit other cuts, gains, additional
couplings, integrality, a width bound or sparse costs. Input outside this
complete class is unsupported, rather than made admissible by omission.
This note makes no ranged-row extension claim. In particular, no fictitious
zero RHS/slack replaces a nonzero original equality.

Let p(v) denote the parent row and define, with tau_(p(r))=0,

    tau_v = tau_(p(v)) + d_v,
    sigma_j = c_j + tau_(owner(j)),
    kappa = c0 + sum_v tau_v*b_v.                                    (3)

For every vector satisfying all rows, the following is a pointwise
identity, not a change in the meaning of the original prices:

    c0 + sum_v d_v*x_v + sum_j c_j*z_j
      = kappa + sum_j sigma_j*z_j.                                  (4)

To verify (4), multiply (1) by tau_v and sum. The coefficient of a
nonroot x_v on the left after moving child terms is
tau_v-tau_(p(v))=d_v; the root coefficient is tau_r=d_r. Primitive
coefficients on the right are tau_owner. Add the original c_j*z_j and
c0. Thus all b_v constants have exactly the contribution in (3), and the
root cost is already counted: adding d_r*h again would be wrong.

Acquire tau, sigma and kappa with one tree pass and explicit sums,
O(H) rational/index work and records after admission. Keep an O(H)
parent-linked trace of the recurrences and the original IDs; do not
materialize an ancestor list for every leaf. Original coordinates are
unchanged. Given primitive values, (1) reconstructs every internal flow
by a postorder pass, and original boxes/root rows are still checked.
Every original unary remains on the source ledger. In particular, IR's
p still means nonzero ORIGINAL unaries, not the number of distinct
sigma values and not the support after this identity.

The arithmetic bound is not a bit bound. Each tau/sigma is a sum of at
most H original costs; kappa is a sum of at most H products of such a
sum and an original bias. Expansion uses O(H^2) primitive terms with
bounded product depth. Taking products of their input denominators gives
a conservative polynomial per-number allowance O(H^2*(L+log(2+H)+1)),
including one-operation unreduced intermediates. This argument concerns
these particular sums and products, not arbitrary rational circuits.

## Proper domains and the upward price channel — all new claims 0/2

Separate a proper subtree domain D_v from the full global projection P_v.
The postorder recurrence is

    D_v = I_v intersect
          (b_v + sum_children D_w + sum_attached I_j),                (5)

where I_r includes {h}. An empty interval means a genuinely empty
subtree; stop before using its endpoints. Independent child intervals
fill their entire Minkowski sum, so (5) is exact. A complete postorder
base-feasibility test followed, when feasible, by SA1's reverse pass
acquires the full projections and proper outside domains in O(H) work.
Do not substitute P_v for a proper-side domain without a separate
replacement proof. Singletons are nonempty; negative endpoints, empty
child/terminal lists and b_v of either sign need no different arithmetic.

Let f_v(t) be the minimum of the pushed terminal objective inside v's
subtree at x_v=t, including all descendant boxes and I_v. The recurrence
is convolution of child f_w and terminal affines sigma_j*z_j, translated
by b_v and restricted to I_v. Compactness gives attainment. For each
nonempty nonsingleton profile, every genuine finite slope belongs to the
GLOBAL terminal list {sigma_j}: convolution merges slopes and clipping
deletes or shortens pieces. Translation changes coordinates, not slopes.
Singleton profiles have no finite segment. If there are no terminals,
every feasible subtree is fixed by its biases and has zero pushed cost;
kappa still retains its original cost. A fixed nonzero terminal retains
sigma_j*z_j even though it creates no positive capacity or activation.

At price theta write X_v^-(theta), X_v^+(theta) for the least and greatest
argmin of f_v(t)-theta*t. A terminal selects its lower bound before its
sigma, upper bound after its sigma, and the whole box at equality.
Convolution adds argmin intervals. Restricting a convex function to a
nonempty subinterval clamps both argmin endpoints to that subinterval:
the function is nonincreasing before its first minimizer and
nondecreasing after its last. Therefore

    X_v^eps(theta) = clamp(b_v + sum_w X_w^eps(theta)
                                   + sum_j z_j^eps(theta), D_v),     (6)

for eps=-,+. Endpoint normal rays are represented by the actual box
clamps; no infinite capacity, nonzero width or slope division is assumed.

These upward functions are ALREADY available as genuine retained native
roots in one ordinary rooted FM/FB construction. In particular their
values at a prescribed flow use actual native value/prefix searches in
O(log(2+H)) work, with no new price-sweep engine. Retaining the chronological
roots is covered by FB's total-allocation proof; it does not acquire all
outside roots. The diagnostics below do not improve this upward baseline.

## Actual-cost pair algebra — all new claims 0/2

Fix a price and one coherent selection of the light-child/terminal
argmin pairs. For a distinguished heavy child write its pair as
(x,V), where V is the ACTUAL f_child(x). Let A be b_v plus the other
selected coordinates, and B their ACTUAL cost sum; b_v has no pushed
unary cost. Write D_v=[L_v,U_v] and retain

    C_v,L=f_v(L_v),       C_v,U=f_v(U_v).                             (7)

The local transfer is

    s=x+A;
    if s<=L_v: output (L_v,C_v,L);
    else if s>=U_v: output (U_v,C_v,U);
    else: output (s,V+B).                                           (8)

For L_v=U_v use the one actual endpoint cost as a constant pair.
Before clipping, the sum of independent minimizers attains the
convolution at s. Inside D_v it therefore has cost V+B=f_v(s).
Outside, clamping proves the selected coordinate is an argmin of the
restricted tilted function and (7) supplies its correct actual cost.
At equality, the raw allocation and endpoint evaluation attain the SAME
f_v value, so the reset agrees. This is a claim about coherent actual
argmin pairs, not about assigning f_child(x) to arbitrary input V.

The algebra of maps in (8) is constant-size. For T_2 after T_1, coordinate
composition has shift A_1+A_2 and endpoints

    L' = clamp(L_1+A_2,[L_2,U_2]),
    U' = clamp(U_1+A_2,[L_2,U_2]).                                  (9)

Acquire its lower and upper reset pairs by applying T_2 to
(L_1,C_1,L) and (U_1,C_1,U). Where both maps are unsaturated the cost
addition is B_1+B_2. Monotonicity of x+A implies there is only one such
middle interval: it is the intersection of the two open unsaturated
preimages. On either remaining side, one map has already reset to its
appropriate constant; direct substitution gives the reset pairs just
specified. If L'=U', either the second map resets the whole first range,
or the first map was constant, so use the single resulting pair. The
<=/>= conventions settle touching boundaries. This proves closure of
the specified piecewise pair maps without manufacturing endpoint costs.
Its interpretation as actual profile costs still uses the coherence
argument and the exact constants (7).

The upward constants (7) can be acquired by two actual endpoint value
queries per retained f_v root. Their total O(H log(2+H)) work/allocations
is paid in addition to the one rooted build. This is a valid source for
upward resets, not for outside resets. Actual costs V, rather than
f(x)-theta*x, are useful because an activation changes only the selected
terminal pair (z_j,sigma_j*z_j); no field needs an artificial global
theta-dependent update.

A heavy-chain price sweep could store these constant-size compositions.
It would have to retain separate coherent versions before and after
ALL terminals tied at one price. Intermediate tied activations are not
the public least/greatest endpoint versions. A persistent balanced array
for chain-root IDs would pay each lookup and copied path; it is not a
free dictionary. At most logarithmically many light ancestors and a
logarithmic segment update per chain suggest the familiar
O(H log^2(2+H)) upward sweep charge. No new full persistent algorithm or
whole bit bound is asserted from that suggestion: native upward roots
already do the useful value job, and the outside construction below is
unclosed. CQ's accepted finite-state chain tables are an accounting
antecedent, not a continuous pair-map/value oracle.

If an actual value pair is available at both endpoint minimizers of one
price, any y in [X^-,X^+] satisfies

    f(y)=V^-+theta*(y-X^-).                                         (10)

The tilted objective is constant on that argmin interval, proving (10).
Searching the finite terminal-price list can locate such an interval
for any feasible y of a nonsingleton profile. Domain endpoints and
singletons use actual endpoint costs. This explains the needed value
information; it supplies no missing outside V^- or attaining assignment.

## The outside recurrence and the exact unresolved bridge — all new claims 0/2

Use r_v=-x_v. Define g_v(r_v) as the proper outside minimum, excluding
v's subtree and excluding v's own outgoing box. Include that box before
transmitting further:

    bar_g_v = g_v restricted to -I_v.

At the root g_r is zero on {-h} and +infinity elsewhere. For child w
of v, moving its term in (1) gives

    r_w = r_v + sum_(s child, s!=w) x_s
                + sum_(j attached at v) z_j + b_v.                   (11)

Accordingly g_w is the convolution of bar_g_v, the sibling f_s and
the attached terminal affines, translated by b_v. It excludes I_w;
bar_g_w then clips to -I_w. Deleting the edge separates disjoint
interiors, so conditional minima glue and prove this recurrence.
The reflected edge box is [-u_w,-l_w]; b_v keeps its sign in (11).
All finite slopes remain in the SAME sigma list. Reflecting the target
argument in q later does not require negating the terminal prices in
this r-coordinate recurrence. Proper outside domains and their clipped
versions are distinct from full global projections.

For an original primitive j at v, the same recurrence excludes that
literal terminal, includes all row children and the other terminals,
and uses r_j=-z_j. Offsets of fixed or zero-width excluded resources
must still be removed. No coalesced price key replaces a literal source ID.

For component C let m_C=f_r(h), with f measured only in pushed terminal
cost, and let K_other=kappa+sum_(D!=C)m_D. Then for an original internal
flow and for an original primitive, respectively,

    q_xv(y) = K_other + f_v(y) + g_v(-y),
    q_zj(y) = K_other + sigma_j*y + g_j(-y).                         (12)

These are exact attained conditional values when both sides are finite;
otherwise the target slice is empty. Necessity restricts an original
point to the two sides; sufficiency glues their independent minimizers
at the same boundary. Constants and other-component baselines occur
once. An original fixed root permits only y=h.

The quantities in (11) again permit clamp-and-add transfers. Applying
(8) to bar_g_w, however, requires the ACTUAL values of g_w at the two
ends of dom(g_w) intersect (-I_w). They are outside conditional costs,
not the upward values in (7). The root's one zero cost seeds the
recurrence semantically, but does not make these new clipped endpoint
values constant-work children of that seed. A convolution endpoint
created by clipping can require an optimizing allocation through the
incoming outside profile and siblings. A symbol naming this evaluation
is precisely a still-unimplemented value operation.

The once-paid original optimum a does provide one value per edge:

    g_v(-a_v) = m_C - f_v(a_v).                                     (13)

Indeed each side of a global optimum is conditionally optimal, or a
cheaper side could replace it. Thus, together with the full inverse
quantity graph, (13) determines g_v mathematically. The issue is ACCESS,
not a remaining ambiguity about an additive constant. Evaluating at a
new y needs the appropriate slope-capacity moments, an equivalent exact
integral, or already acquired value pairs. Pointwise inverse quantities
and an anchor do not implement that aggregate. Scanning all terminal
price versions separately for every edge is paid repeated work; no
near-linear shared sum bound for those scans was obtained. A persistent
scalar clamp circuit is not a free area-query structure.

Three attempted shortcuts therefore remain unjustified:

* Reusing upward endpoint constants in a reversed transfer substitutes
  different functions' values. The partition, boundary box and minimization
  problem have changed.
* Defining every outside endpoint by a fresh target-pinned FB call pays
  that complete solve each time. It does not remove the root-cover work
  by renaming the calls as preprocessing.
* Fixing or repricing a queried leaf changes ancestor profiles. Old
  endpoint constants then belong to a different F. A fixed-price
  Lagrangian selection among minimizers of the SAME profiles is allowed;
  changing the admitted objective or target boxes is a different history.

No noncircular shared acquisition, aggregate integral, or alternative
cost augmentation closing this bridge was found. This restricted class
uses convolution and interval clipping only, so the earlier general
mixed addition/convolution context obstruction is not being assumed.
The concrete failure here is the unpaid outside value channel.

## Whole output, bits and comparison — all new interpretations 0/2

An exact number alone is insufficient for the requested compact minimizing
policy. A successful outside engine must also acquire deterministic
attaining splits at the selected boundaries, with actual immutable source,
side, run and version IDs. Its handle may defer mechanical decoding of
already selected choices; it may not mean “solve the outside problem
later.” Dense output pays every original coordinate, reconstruction,
other-component copies, source expansion, raw-row/box/root/target/objective
replay, and actual serialization. No full new policy or dense bound is
established here. Existing FB or BR/IR policies remain valid at their
paid acquisition and output costs.

All temporary, old, rejected, duplicate, unused and discarded records
belong in TOTAL even when reclaimed. A finite number of short scalar
fields does not bound all constructor calls or all original source reads.
The particular cost-push sums have the polynomial encoding argument
above, and actual upward roots/evaluations retain FB5's specified bit
discipline. The local pair algebra uses sums, selections and endpoint
resets, but the complete outside numerical history is unspecified.
Consequently no polynomial bit closure for a new whole engine follows,
and no near-linear bit-time, constant-word, runtime or search claim is
made. Tiny rational slope differences and long targets must pay their
actual operands. A short final LP optimum is not a bound on an arbitrary
intermediate circuit.

For unknown-U roots there is an additional obligation beyond scalar
(12): q is the sum of f(y) and g(-y), so its slopes can be differences
of terminal prices. The terminal-price list of either side is not by
itself q's coordinate-event index or a proved root algorithm. One would
owe exact event bracketing, plateau/saturation rules, nonzero interpolation
denominators and immediate minimizing policies. This optional extension
is not claimed while even the all-original prescribed-value bridge is OPEN.

There is a separate conditional diagnostic consumer for quantities alone,
suggested by the parent during this attempt. It does not close that exact
bridge. Suppose a PAID all-oriented inverse-quantity structure could
acquire the appropriate finite one-sided derivatives at a feasible target.
Within a nondegenerate common domain,

    q'_+(y)=f'_+(y)-g'_-(-y),
    q'_-(y)=f'_-(y)-g'_+(-y).                                       (14)

Take the actual global optimum coordinate a with q(a)=b. For t!=a put
e=sign(t-a), ell=abs(t-a), r(u)=q(a+e*u), and delta=ell/K for a supplied
positive integer K. On [0,ell], r is convex and nondecreasing, with
r(0)=b. At segment ends use derivatives TOWARD the segment, excluding
outward domain normal rays; for e=-1, r'_+(u)=-q'_-(a-u) and
r'_-(u)=-q'_+(a-u). Monotone one-sided slopes on each grid cell give

    b+delta*sum_(i=0..K-1) r'_+(i*delta) <= q(t)
      <= b+delta*sum_(i=1..K) r'_-(i*delta).                         (15)

Each increment lies between its left right-derivative times delta and
its right left-derivative times delta. Summing proves (15). Subtracting
the sums cancels interior terms except nonpositive slope-jump differences,
so their gap is at most

    delta*(r'_-(ell)-r'_+(0)).                                      (16)

This is a classical O(1/K) Riemann bound, not an O(1/K^2) profile guarantee.
ell=0 returns b; a constant derivative on the segment makes (15) exact.
An upper bound <=U proves existence of an affordable conditional point;
a lower bound >U excludes t and all more extreme coordinates on that
side of a. The intermediate case is UNRESOLVED. No acquired conditional
minimizing policy, explicit point, original integer/nonlinear incumbent,
or protected rebuilt box follows from these scalar bounds. A requested
actual point could pay a fresh full FB solve and replay.

This remains a CONDITIONAL possible consumer, all 0/2, not a new closed
algorithm. Inverting global price ranks to obtain (14) still requires
the actual all-oriented version directory, endpoint/tie rank rules,
reflected boxes, source maps and work/TOTAL/bit proof. They were not
completed here. An O(log^2 H) outside inverse-query premise could suggest
an extra logarithm for price-rank inversion and K such derivative probes,
but neither that premise nor its resulting setup/query contract is claimed.
The derivative consumer therefore does not rescue the original exact
value-plus-policy target or establish a complete approximate alternative.

The strongest complete retained baselines remain frontmost:

| Accepted frozen source | Relevant complete paid interface |
|---|---|
| BR0–BR11 | Setup O(H+sum_C q_C*h_C*log^2(2+h_C)+H log(2+H)); original scalar values or both cutoff endpoints and compact minimizing policies O(log^2(2+H)); all-original batch and EACH dense minimizer O(H log^2(2+H)). All old root runs remain paid. |
| IR0–IR10 | Setup O(H log(2+p)+p^2 log(2+p)); scalar O(log^2(2+p)); batch O(H log^2(2+p)); EACH dense minimizer O(H+p log(2+p)). p counts nonzero ORIGINAL unaries, including fixed ones. Already degree independent. |
| FB4–FB5 | ONE fresh prescribed-target minimum WITH a full attaining primal costs O(H log(2+H)), plus actual source/target/output and its separate polynomial-bit ledger. Retained upward native roots already answer subtree values cheaply. |
| SA1 | Linear exact feasibility, proper domains, global projections and reconstruction, including the stronger simple-cost branches. Feasibility alone supplies no nonconstant economic minimum. |
| FNR2/FNR5 | Exact source-preserving bounded-flow and objective maps with paid encoding/certificates. This classical map is not an all-arc value-query engine. |

BR11 also retains ES r2's actual-support comparator: S is the ACTUAL
support, setup O(H log(2+H)+(H+S)log(2+H+S)), each retained local-universe
whole-root batch O(H+S), and dense output O(H log(2+H+S)). It is not
replaced by a fabricated larger bound. No native frequency, structural
prevalence, automatic selector, measured saving or publication priority
is inferred. Existing path-core and constant/simple-cost cases keep
their stronger interfaces.

The mandatory adaptive comparisons were read directly: the manuscript's
certificates section separates current frozen screening, protected rebuilt
boxes and discovery cost; its constraints section separates fixed cutoff
changes from rebuilt coefficients and source-row authority. October 3
R2–R3 makes the same screening/protection distinction and pays witness
acquisition. September 22 theory section 1 defines the box-dependent
operator and Jacobi/sequential scope. A static conditional-minimum
engine would change none of these OBBT, persistence or rate statements.

The named older context/flow STATUS files are failure history only,
with ZERO votes and no mathematical premises. Li–Han's retained primary
text, section 1.2.2, discusses parametric tree DP and reports tree-TV
algorithms secondarily under different node/edge hypotheses. Its own
fixed-charge model is different. The matching Kolmogorov–Pock–Rolinek
and Kuric primary interfaces were not located by the bounded filename
search; FB LOCAL-AUDIT's tree-TV section is guidance only. Neither that
gap nor local absence licenses priority, an oracle, or a lower bound.
No external primary was fetched.

## Read and metadata record

Read-only shell operations were pwd, rg --files, rg -n, cat and sed -n.
Some initial combined/name-list outputs were truncated; decisive named
history and cost/source passages were reread in bounded outputs. No
claim uses an omitted passage. The filename searches had no content
execution and no inference of global source absence. Two additional
named frozen files were inspected only as orientation: greedy-forest-
witnesses headings and the anchored-witness header/model/interval passage.
They are not theorem premises or a conditional-minimum substitute.
Only the seven named frozen proof sources in the table below are used
for mathematical baseline comparison; no mutable CURRENT/WORK, review,
audit or gate supplies a mathematical premise. The parent's supplied
accepted scope, not unchanged historical author headers, identifies the
accepted baseline status. The pinned BR bytes and SHA match that supplied
source identity exactly.

The following was a SEPARATE standard-library pathlib/hashlib metadata
pass. It read each listed file once to count bytes/newlines and compute
SHA-256; it imported or executed no source code. Lines mean newline count
plus a final unterminated line if any. Totals are UNIQUE-file metadata
reads, not text-IO totals, output bytes, a source-record scan count,
scientific execution, or an independent review. The full source bytes
hashed need not equal the passages read as text.

Paths abbreviated T/... mean research-20261026-bound-tightening/...;
F/... means T/reviews/inputs/...; P/... means paper-adaptive-obbt/sections/....

| Source | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| AGENTS.md | 472 | 9 | 5600589262ae170d8ae6ac74bf2ebcd93e768b84a598ecd2fa2d54c204060c54 |
| T/AGENTS.md | 2011 | 34 | 3182ccee5271c496bf8a570bf9ce34e2eb1f321380f37d74d0396f9fed658204 |
| T/directions/forest-context-query-exploration/STATUS.md | 20783 | 183 | a78a43fc06ac28358f0957a74eb5ae3b0ed1b6aa4d7909cc7a6942598bc4836a |
| T/directions/forest-flow-query-exploration/STATUS.md | 16749 | 276 | 4b9fef9c221ac7019efe7a77fdd4c6aa138a872eb4678f029fe505ab971a69d2 |
| F/fast-forest-messages-r1/RESULTS.md | 38512 | 708 | 6ba78d3689afaa758321d26051ebd8e43297e47462f7bc83ae82f0dc1c7dbafb |
| F/fast-forest-bulk-r1/RESULTS.md | 39141 | 693 | 6bfa96503841d3e78d202b41b2b1a84b329d245be8fdfafe8a061ed4e66386ea |
| F/branch-compiled-forest-responses-r1/RESULTS.md | 46984 | 277 | 463fdf26c5074189c38a1ae1af9839fae2c2be7a298abced03932e89d38c3e4c |
| F/implicit-economic-core-responses-r1/RESULTS.md | 50165 | 178 | f9d8f229ece7b8fc2d211b6afb7ce3a51221565648170df263140e4217047abc |
| F/star-local-actions-r1/RESULTS.md | 28282 | 500 | 6575f6c7fb12f83dd35ad13e1c00c93788497ec70e8cc8de800a7c103216dc39 |
| F/forest-network-reduction-r1/RESULTS.md | 23805 | 468 | 7f234ca3f1d8bc42d2413ae52e99d89734bb6fd306183ba088ae91314e1b6b8e |
| F/convex-chain-flow-queries-r1/RESULTS.md | 36700 | 663 | 4b946e677c3e530ec2300df989c0eaa7278f9dbbbabde375418054026ce69583 |
| F/greedy-forest-witnesses-r1/RESULTS.md (orientation only) | 26740 | 499 | 06b65a6b9262059eaa5e2624ff350ae564bc4c2d182af7c2e39d89f6268e3909 |
| F/anchored-forest-witness-batching-r1/RESULTS.md (orientation only) | 27133 | 504 | 0f2af114e64c7fc21426cb6a39a13a1b0c8874dad69e791fc1cdc3edc096ce61 |
| F/fast-forest-bulk-r1/LOCAL-AUDIT.md (guidance only) | 11919 | 197 | 89b4409d12215bff9e2f6b8b1b35a8827183ec2483df9d00ea60504af93cb4d5 |
| P/certificates.tex | 34239 | 629 | a4373749b2d769e600d364c4ae67f173a5fafbc966e95ce89647f71cbcbbb9db |
| P/constraints.tex | 55911 | 1106 | 1506f7c8e0e765ec0694edab086c5dd2ac424f596b891dff6e43559efa6feee7 |
| research-20261003-adaptive-obbt/theory/remaining-benefit.md | 22638 | 435 | 25a088de19b16c7fa87ace876624f6b0ee42acd0710a510740b43ec557257385 |
| research-20260922/iterated-obbt/theory.md | 32183 | 553 | 31b9bcf7fcd373e35213d3c3bdf61a90c267f9a131a801f28c6ab6231daa300a |
| literature/papers/li2026-nonlinear-optimization-over-trees-with/fulltext.md | 62087 | 866 | b4cab600e68e90334a2db013d1b89ebf7bab0654f0c1eb8a29c3cab021088aa4 |

Metadata totals: **19 unique files, 576454 bytes, 8778 lines**. The own-file
final self-read and byte/hash/line identity are reported separately in
the parent handoff; no self-referential hash is embedded here.

**Stop:** the proposed outside cost acquisition/value/policy bridge is
OPEN. All new supporting diagnostics remain 0/2. No next direction,
automatic author/reviewer handoff, review report or broad-goal completion
is authorized by finishing this bounded note.
