# Independent mathematical review A: native-model-bridge, round 1

2026-10-26. Reviewed only the frozen package in
`reviews/inputs/native-model-bridge-r1/`. Paths in this report are relative
to `research-20261026-bound-tightening/` unless stated otherwise.

**Disposition: mathematical PASS within the declared contracts for
NB1--NB6, including NB4(b), the supporting identities, example, baselines,
arithmetic bounds, rational bit bounds, and explicit output accounting.
No blocking mathematical error found. Practical importance remains
unestablished.** This is one independent mathematical review, not the
required pair. It neither promotes these candidates to 2/2 nor validates
later substantive revisions. Retain a fresh pair for such revisions.

The useful content is a concrete interface from native P-form pooling to
the existing fixed-input persistence/discovery contracts. Bounded
circulation, interval elimination on forests, conditional separability,
convex mixtures, and witness persistence are established mathematics.
The example supports applicability beyond affinely fixed inputs and
survival of separate local hulls. It provides no favorable comparison
against its strongest cheap native analyses. The frozen note largely
states these limitations correctly.

1. **Target identity and independence.**

   I read root `AGENTS.md`, this directory's `AGENTS.md`, `PROGRAM.md`, and
   `ASSESSMENT.md`, and all five frozen files plus `manifest.json`. Every
   manifest entry matched on initial verification and again when retaining
   the outputs in scratch:

   | File | SHA-256 |
   |---|---|
   | RESULTS.md | `3721072d5ec1cc9f7063c1ed2543a94e8e8bcaf2dfbabbcdc58732f4492b3e3f` |
   | LOCAL-AUDIT.md | `1b335be04cbf81007fcab4b9d40903fb5ae5489fec9492b180797056e2619065` |
   | VERIFICATION.md | `bc7623ffcac0f1483587e0ec5f3083fa85798e8d0c7304c14fa4636b4b524cf0` |
   | check_exact.py | `91599474bd5723ea1f373bd36e1a4a39a6d3d1da23b01ae176afd13ef0ea6762` |
   | REVIEW-NOTES.md | `3168330313e389034c9fb60055f1efdbfdea40f8da224bc4f2e47d6007afe035` |

   The manifest itself hashes to
   `f1ecf46dc66670c08168b2a9210b878b94ca351dffa4f3ac73e8fcfe1aa78adc`.
   See `checks/native-model-bridge-a-r1/hashes.txt`.
   I did not read another new same-round NB review, spawn children, use
   network access, install anything, integrate a solver, inspect CI, or
   run project-wide verification. The initial filename-only discovery was
   overbroad and truncated; it exposed archived filenames, not their
   review contents. Subsequent inspection used named paths and excerpts.
   The author was active when the package was copied. This disposition
   attaches to these hashes; reconciliation with later author edits is
   still the parent's responsibility.

2. **NB1: exact native formulation and circulation. PASS; no correction.**
   Target: `RESULTS.md:25--105`.

   With exact products, pool quality conservation is
   `p_lk sum_j f_lj = sum_i C_ik a_il`. Nonnegative physical mass balance
   replaces the sum of outlets by the sum of intakes. Each outgoing stream
   therefore has the common declared pool concentration, and terminal
   quality mass is `sum_l p_lk f_lj + sum_i C_ik b_ij`. Comparing this
   with the specified quality times total terminal throughput gives (2).
   All attributes use the same actual intake/outlet/bypass variables.
   This correctly represents linear mass/quality mixing; it does not
   permit different physical source allocations for different attributes.

   For fixed `xbar`, each McCormick inequality is a scalar bound on its
   own distinct `w_ljk`. Solving the four rows gives exactly (3), with
   the displayed max/min order. Shared original inputs no longer create
   shared unknowns after conditioning. Unary fixed lift bounds can be
   intersected independently. Pool sums and terminal sums are the only
   remaining multivariable lift constraints in this contract. Thus the
   product fibers are independent before those sums are imposed.

   The arc `r->l` fixes quality mass `M_lk`; conservation at a pool forces
   the sum of outlet lifts to `M_lk`. Conservation at a terminal sets
   its `j->r` value to its incoming lift sum. Its bounds are exactly the
   specified terminal interval after subtracting bypass quality mass.
   Summing these balances gives conservation at `r`; it is not an
   additional restriction. Conversely every feasible lift extends
   uniquely to the root arcs. The separate attribute networks compose
   because all their remaining lift variables are distinct.

   I independently checked the lower-bound reduction's orientation.
   Writing `w=l+y`, conservation requires
   `out(y)-in(y)=in(l)-out(l)=d_v`. A super-source arc entering a vertex
   with `d_v>0` correctly supplies this residual outflow; a vertex with
   `d_v<0` sends `-d_v` to the super-sink. The total is zero because every
   original lower bound contributes once with each sign. Saturating all
   super-source capacities therefore saturates the total sink capacity,
   and adding back the signed lower bounds recovers a circulation.
   `D=0` implies every `d_v=0`, so `y=0` works when the intervals passed.

   The cut signs are also correct. Conservation directly gives
   `sum_out(S) l <= sum_in(S) u`. More explicitly, if `T` is the original
   vertex set on the super-source side of a deficient augmented cut,
   `D-capacity(cut)=sum_in(T) l-sum_out(T) u>0`. Taking
   `S=V\T` yields exactly a violation of the displayed inequality.
   The complement matters when translating a returned max-flow cut.

   Signed quality values and negative quality-mass arc bounds cause no
   problem: only the shifted capacities must be nonnegative. Empty
   fibers/specification intersections fail first. Missing lower/upper
   specifications can be replaced by sums of incident fiber endpoints
   without losing a possible lift. A zero-degree terminal has possible
   lift sum zero and still checks bypass demand/quality through its
   x-only and specification data. A zero-degree pool requires `M=0`.
   At zero throughput all nonnegative incident physical flows are zero,
   so exact quality masses and zero-outlet McCormick fibers are zero.
   An inactive pool's concentration follows the declared box convention.
   Singleton bounds, singleton products, empty sets, and false constant
   rows are covered.

   This PASS excludes pool-to-pool products, nonlinear quality blending,
   cross-attribute lift rows, source-proportion/PQ links, other unmodeled
   nonlinear rows, and replacing the declared relaxation with another
   pooling relaxation. An out-of-contract row is not evidence of
   infeasibility of the native model.

3. **NB2: forest feasibility, reconstruction, costs and bits. PASS,
   scoped arithmetic claim; no correction.** Target: `RESULTS.md:107--165`.

   The forest is the allowed pool--terminal multigraph before adjoining
   the circulation root. Its subdivision by product variables is the
   row--lift incidence graph. The augmented circulation often has cycles
   even for a star; that does not invalidate the forest routine. Retaining
   parallel arcs makes the two-edge cycle visible. Combining them needs
   a valid aggregation, especially if actions distinguish the original
   flows. A retained zero-flow arc is harmless; removing one requires
   checking/absorbing its fiber contribution. Missing rows only remove
   incidences. One ranged/equality row is one factor; alternatively one
   bounded slack leaf gives the same factorization. Duplicating a
   multi-product equality as two factors would invalidate recognition.

   For child variable intervals `[l_h,u_h]`, their sums attain every point
   of `[sum l_h,sum u_h]` because the child subtrees are disjoint. A row
   `A<=w_parent+sum_h w_h<=B` therefore sends precisely
   `[A-sum u_h,B-sum l_h]`. Intersecting at a variable gives its exact
   conditional feasible interval. At a root row, intersect its allowed
   range with the child-sum interval; at a root variable choose a value
   in its final interval. To reconstruct a row, pick an allowed child
   sum, start at the children's lower endpoints, and fill capacities.
   Every chosen child value lies in its upward interval and hence has
   an extension. This proves feasibility and primal reconstruction,
   including isolated rows/variables and zero-width intervals.

   Graph recognition, evaluating all affine rows/RHSs and fibers, upward
   elimination, and traceback each visit the explicitly represented
   data a constant number of times. The total is `O(H)` arithmetic and
   `O(H)` rational working storage on a forest. This assumes the actual
   explicit input convention stated in the note: zeros/raw entries that
   must be acquired, attribute copies, bounds, coefficients and evaluation
   data count in H. Reading their bits additionally costs their encoded
   length; `O(H)` is not a bit-I/O bound. Acquiring a primal/lower-certificate
   pair is separately charged in NB3, and cannot be hidden inside NB2.

   General repair is not restricted to forests. After the shift,
   Edmonds--Karp's shortest-path critical-arc argument bounds augmentations
   by `O(VE)` and BFS/update work per augmentation by `O(E)` after ordinary
   linear preprocessing. Separate attribute networks have total explicit
   size `O(H)`, so summing `V_k E_k^2` is at most `O(H^3)`. Adjacency,
   residuals, paths and BFS labels take `O(H)` working words/rationals.
   One failed network's vertex-set cut has `O(H)` indices; its exact
   deficit is a sum of rational arc data. This is an available complete
   infeasibility certificate, rather than a claim that the author checker
   implements a flow algorithm. A forest rejection can also be traced
   through one failed message to its inconsistent subtree; retaining a
   cut requires charging its linear reconstruction, not copying all
   subtree sets at every message.

   For bit complexity, each evaluated datum is obtained by bounded-degree
   rational products and explicitly counted sums. Even unreduced common
   denominator products have bit length bounded polynomially in `H+L0`.
   For the evaluated data, take `D0` as the product of positive denominators;
   `log D0<=L1` up to the encoding convention. Shifted capacities/supplies,
   residuals and flow updates are integer multiples of `1/D0`. Individual
   residuals/flow values are bounded by original capacities and lower
   magnitudes, and the total max flow by total super-source supply, giving
   numerator length `O(L1+log(2+H))`. Forest interval subtraction, clipping
   and greedy reconstruction use the same denominator; the note's larger
   `O(H(L1+log(2+H)))` intermediate bound is conservative. Exact comparisons
   and elementary integer arithmetic therefore give polynomial bit time,
   polynomial lift output and polynomial cut/deficit output. A lift still
   costs one rational per product to output. None of this proves linear
   or cubic **bit** time, bounded conditioning, strongly polynomial bit
   complexity, or solver-time savings.

4. **NB3(a): common witness and objective ceiling. PASS; no correction.**
   Target: `RESULTS.md:167--206`.

   Let `C_S` fix exactly the selected original coordinates to `xbar`.
   It is a member of, and the smallest box in, the specified class.
   McCormick nesting gives
   `intersection_C R(C)=R(C_S)` with unchanged fixed rows. If either
   input of a product is fixed to its retained value, its four rows force
   the graph product at that projection, including signed/degenerate
   bounds. Every incident product must therefore be forced, across all
   attributes incident to a selected outlet or concentration. Products
   with neither input selected retain their old fibers and may move.
   Selection of an intake, bypass, or other purely affine input changes
   no product fiber. Its value still has to be retained in future boxes.

   Consequently NB1 decides exactly this T5 slice, not a touched-lifts-only
   heuristic. A successful circulation preserves all native rows. Since
   `v=c0+c*x` contains no lift term, every repaired point has the same
   objective `v(xbar)`. No cost-message or min-cost optimization is needed.
   If this value meets the fixed cutoff, each relaxation-sound OBBT step
   retains the projection. Rebuilding on any containing selected-coordinate
   box preserves its incident exact products and untouched fibers. Induction
   retains the same lift through any number/order of those steps. Nesting
   gives `L(B)<=L(C_t)`, and the witness gives `L(C_t)<=v(xbar)`; subtracting
   `L(B)>=Lcert` proves (4). Equality in the cutoff is permitted.

   The lower certificate must bound this current relaxation, not just the
   original optimum. The incumbent/cutoff value is a separate input. A
   primal optimal point is not required, but if optimal it gives a zero
   ceiling. Failure is complete only for the fixed-input common-witness
   class: it does not prove that actual OBBT reaches the smallest slice,
   that the action tightens anything, or that some other persistent witness
   fails. Continuous projection retention is essential. Integer rounding
   requires that projection to be integral on every rounded coordinate;
   the supplied easy flow `1/2` cannot inherit binary protection. Integral
   fixed installation inputs are possible only with all their capacity
   rows checked. New cuts, another formulation, unselected-bound changes,
   changed lift restrictions, or an incompatible cutoff need rechecking.

5. **NB3(b): native discovery/FD inheritance and output. PASS; no new
   discovery theorem.** Target: `RESULTS.md:208--234`.

   At fixed `x`, lift objective minimization is exactly a feasibility
   decision: the finite value is `v(x)`, otherwise infinity. Exact negative
   answers, not failed heuristics, are needed for deletion. For the declared
   forest case, multiplying FD's at most `2nk` calls by the complete `O(H)`
   oracle gives `O(nkH)` arithmetic, in addition to `O(nk log(2+k))`
   sorting/face/list work. These are distinct costs. The cyclic alternative
   instead gives the conservative `O(nkH^3)` oracle bound; the linear claim
   in the text is correctly confined to forest models.

   There are `nk` stored original coordinates and at most `2n` lifted face
   witnesses in one nonempty box return. Their lift entries cost `O(nq)`
   rationals, plus IDs referring to the reservoir. Keeping up to `k`
   all-cutoff records gives `O(nk)` box/ID data and at most `O(nkq)` stored
   lift entries. Copies/materialized outputs must be paid for; recomputing
   discarded witnesses needs fresh calls. FD's returned active set is not
   certified as the full greatest subpool; that output still requires the
   optional final scan and its witnesses. No completeness over unknown
   projections or convex combinations follows.

   Every finite per-stage oracle value is an original `v(x)`, so finite
   running record minima and genuine box transitions lie among those
   scores. The fixed-point argument includes equality at each level.
   Duplicate score levels and tie choices do not justify interpreting
   deletion records as full-subpool survival labels. Box endpoints are
   drawn from the immutable finite reservoir; counting its complete
   rational encoding makes NB2's polynomial bit statement transfer through
   the polynomial number of calls. Lower/primal acquisition, all checked
   encodings, certificate output and future invalidation are not free.
   FM is not a premise. Lift prices would create a different min-cost
   contract, and free affine recourse can change both the network and cost.

6. **NB4: separate full local hull support certificate. PASS as a
   sufficient certificate.** Target: `RESULTS.md:236--277`.

   Each supplied exact support belongs to its own declared `E_Q(B)`, not
   necessarily to the entire original model. Every selected original
   coordinate appearing in that block is fixed to `xbar` at **every**
   support point. Such a support remains inside every allowed `C` because
   all its other original bounds stay unchanged; its exact equations and
   fixed local rows also stay unchanged. The same rational convex weights
   therefore prove `z_Q in conv(E_Q(C))`. Different blocks can have different
   distributions on a shared variable. Only their averages must coincide
   with the one global `z`, and they must coincide on every shared
   coordinate, including shared lifts if any. This is enough to belong
   simultaneously to the separate hulls.

   Global affine rows, source sharing and cutoff are checked at that
   averaged global point; they need not hold at an individual block's
   support. Combining this with the same retention induction proves (4).
   Conversely, merely averaging selected coordinates to `xbar`, while
   allowing supports to vary there, would not justify persistence under
   singleton selected bounds. The stronger support-equality premise in
   (6) is therefore necessary for this proof and is explicitly present.

   The `O(H+sum_Q r_Q H_Q)` bound is valid for explicitly supplied rational
   supports and the declared exact product/row descriptions, counting
   evaluation of each support's rows and weighted entries. Actual support
   encoding, storage and output count. This is not a cheap membership or
   decomposition-discovery algorithm, and need not cover all hull members.
   The robustness claim applies to cuts valid for these exact same local
   sets in these same retained coordinates. It does not certify a hull
   imposing pool and terminal restrictions jointly, PQ auxiliary links,
   cross-attribute constraints, or extra rows merely because they are
   called rank-one or aggregate cuts.

7. **NB4(b): normalized two-feed producer. PASS, including endpoints,
   selected support tests and arithmetic.** Target: `RESULTS.md:279--319`.

   Solving the two equations
   `lambda_a f^a+lambda_b f^b=fbar` and
   `lambda_a a f^a+lambda_b b f^b=w` with the stated mean concentration
   gives exactly (10). Both weights are positive in the interior and sum
   to one. Summing over outlets gives weighted high-quality intake `sum w`,
   which equals proposed `h1` by the pool quality row; weighted total intake
   is `sum fbar`, so weighted low-quality intake is proposed `h0` by mass
   balance. Thus all the declared pool coordinates, not only the products,
   have the required means. If `w_j=pbar*fbar_j`, substitution cancels
   the two denominators and yields `f^a_j=f^b_j=fbar_j`.

   Selected concentrations/intakes do not enjoy this cancellation and
   require their own support-equality checks. Every capacity, feed bound,
   and arbitrary listed local row must be checked separately at each
   constructed state. They are not consequences of McCormick feasibility.
   If `pbar=a` or `b` (also `a=b`), the concentration is at a box endpoint
   and the McCormick fiber equals the graph product. A proposed point
   satisfying its pool bounds/rows is then its own exact support without
   division. Failed endpoint-state checks in the interior are not a
   nonmembership certificate.

   There are constantly many rational operations and two output entries
   per original coordinate, plus a full scan of the local rows, giving
   `O(H_pool)` arithmetic. Division by `b-pbar` or `pbar-a` incurs its
   actual rational bit cost. A very small nonzero rational denominator
   can enlarge the output values but has encoding controlled by the
   supplied rational encodings and a constant number of rational
   operations. Successful capacity checks additionally bound physical
   values. There is no uniform numerical conditioning conclusion.
   More feeds, other quality normalizations or multiple coupled attributes
   require the stated transformation or a different certificate; they
   are not automatic extensions of this producer.

8. **NB5: all numerical points, gap, local hulls and baselines. PASS;
   practical-value objection remains material.** Target: `RESULTS.md:321--435`.

   I independently derived the following, in addition to reading/running
   the frozen checker.

   - At (7), pool throughput is `5/2` and both intakes are `5/4`.
     Core outlet fibers are `[1/4,1/2]`; easy fibers are `[0,1/2]`.
     Old lifts `(1/4,1/2,0,1/2)` and repaired lifts
     `(1/4,1/2,1/4,1/4)` both sum to `5/4`. A has quality mass `1/4`;
     B has quality mass plus bypass `1/2+1/4=3/4`. Each source usage is
     `5/4+1/4=3/2<=4`; all demands, bounds and pool capacity hold. Cost
     is `1/2`. The point is nonphysical on the core products.
   - Adding the two valid inequalities in (8) yields `fA+fB<=3/2`, hence
     `v>=1/2`. The feasible points attain this value, proving the exact
     termwise LP bound without an LP optimizer. Any strengthening that
     retains the repaired point and the original termwise rows has the
     same bound.
   - Fixing `fE=1/2` forces `wE=1/4`; the old lift fails. Reducing the
     untouched `wF` by `1/4` compensates exactly. The repair also works
     for `S={fE,fF}`. Its graph products remain admissible for every
     selected interval containing `1/2`, including singleton/asymmetric
     intervals. At cutoff `1/2` or any larger fixed cutoff this yields
     the zero restricted objective ceiling. In contrast, selecting fA
     forces `3/8>1/4`; selecting fB forces `3/8<1/2`; selecting p forces
     both contradictions. These are failures at this supplied projection,
     not evidence of achievable bound reductions on those coordinates.
   - The incumbent has throughput two, `h0=h1=1`, graph core products
     `1/4`, bypasses `1/2`, and cost one. It is a genuine original point.
     In the original problem `p fA<=1/4` and
     `p fB+1-fB>=3/4` give (9) when `0<p<1`. For
     `1/4<=p<=3/4`, the excess of their lower-bound sum over `2/3` is
     `(4p-1)(3-4p)/(12p(1-p))`, with both factors nonnegative. Below
     `1/4`, `(3/4-p)/(1-p)` is decreasing and at least `2/3`; above
     `3/4`, `1-1/(4p)` is increasing and at least `2/3`. At p=0,1 the
     original rows instead require cost at least `3/4`, so division has
     not discarded singular solutions. The stated p=`1/4` attainment
     has throughput `7/3`, `h1=7/12`, `h0=7/4`, source usages `7/4`
     and `7/12+2/3=5/4`, and cost `2/3`. Symmetry also permits p=`3/4`.
     Therefore the claimed original optimum `2/3` and residual gap
     `2/3-1/2=1/6` are exact. The LP witness is not an original upper bound.
   - The two repaired pool supports have throughput `5/2`, respectively
     `(h0,h1)=(5/2,0)` and `(0,5/2)`, exact products, concentration 0/1,
     and outlet vectors `(1,1/2,1/2,1/2)` and `(1/2,1,1/2,1/2)`.
     Their equal-weight average is every pool coordinate of (7).
     Both selected easy flows are identically `1/2`. The old lift also
     has a valid pool decomposition with easy support flows `(1,0)`
     and `(0,1)`; this does not provide selected-coordinate persistence.
   - In A's two local terminal states, `w=p f=1/4`, demand is one,
     and quality meets the upper bound. Weights `2/3,1/3` give means
     `(p,f,w,b)=(1/2,3/4,1/4,1/4)`. In B's states, products are 0 and
     `3/4`, demand is one, and `w+b=3/4` at each. Weights `1/3,2/3`
     give means `(1/2,3/4,1/2,1/4)`. Easy terminal singleton graph
     points suffice. All blocks agree on their shared averages, although
     their distributions on p differ. Their own declared rows hold;
     pool support states are not asserted to meet A and B's global
     specifications. Separate full hulls therefore retain the bound
     `1/2` and the selected-flow persistence certificate. A coupled hull
     imposing the full original model has cost at least `2/3`, so it
     excludes this point. No PQ-equivalence claim follows.
   - For the physical faces use `(p,fA,fB)=(0,1,1/4)`, `(1,1/4,1)`,
     `(1,0,1)`, `(0,1,0)`. Choose easy flows arbitrarily in `[0,1]`
     and set `h1=p sum f`, `h0=(1-p) sum f`. Core costs are `3/4`
     or one, throughput is at most `13/4`, and source usages are
     within four. These points attain p=0,1 and both endpoints of all
     four outlets at cutoff one. Consequently even exact valid original
     cutoff-bound reduction cannot narrow those five intervals. Other
     intake/bypass bounds may narrow; this is not a whole-model propagation
     fixed-point claim. This is stronger endpoint protection than the
     selected easy-flow witness supplies, and explicitly refutes any
     inference that failed core slices identify useful actual tightening.

   **Severity: high for any headline practical-superiority claim, not a
   correctness defect of this frozen note.** Its final baseline paragraphs
   already disclose both physical face protection and the elementary
   one-parameter solution. The opening says the example does not establish
   superiority; no checked caption reverses that qualification. The face
   witnesses protect coordinate endpoints at U=1; their costs alone do
   not reproduce the low `1/2` objective witness. Keep that distinction
   when comparing the different certificate outputs. Neither their
   availability nor the low objective ceiling proves runtime dominance.

9. **NB6 and contribution/source judgment. PASS as a qualified scope
   statement; important practical new result not established.**
   Target: `RESULTS.md:437--516` and `LOCAL-AUDIT.md`.

   Arbitrary affine physical-flow capacities, supplies, demand rows,
   bypass topology/economics and multiple conserved attributes can remain
   in the original problem while fixed-input lift repair stays simple.
   This is a recognized model class, not an affine-fixed-half-input toy.
   Conditional simplicity does not make concentration/physical-flow
   optimization easy. The cited repository hardness theorem has one pool,
   one quality, two pool outlets, sparse bypasses, finite capacities and
   polynomially encoded but potentially large quality/economic data.
   Its pool--terminal graph is a star, so the claimed contrast with a
   cheap fixed-input oracle is valid. The frozen NB package claims no
   new reduction, strong hardness, or approximation barrier. I checked
   that theorem's restrictions and the displayed penalty/normalization
   reasoning; I did not independently re-audit its transitive Matsui/copy
   reduction or run its old solver experiments. This review does not add
   another full review of that antecedent hardness theorem.

   The following local comparisons support the narrow positioning. These
   are inspected sources/excerpts, not an exhaustive literature search.

   | Repository source and inspected locator | Consequence for NB |
   |---|---|
   | `paper-adaptive-obbt/sections/certificates.tex`: reference-family nesting proof; protected-box theorem; fixed-box/face witnesses; objective-ceiling corollary; integer scope; certificate cost and completed-round reuse | The protection, nesting, finite-face and objective-gap principles already exist; finding a certificate is distinct from checking it. |
   | Same paper, `sections/related.tex` range-reduction and iterated-reduction paragraphs; `sections/discussion.tex` final scope paragraphs | Feasible filtering and iteration are old; whole-family monotonicity and stronger native formulations matter. |
   | `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R3/R3a/R3b and R4 context; `theory/constrained-obbt.md`, feasible-repair section | Original sublevel face protection and all-future value ceilings precede NB; physical repair/error-bound theory is a different contract. |
   | October 3 `literature/source-ledger.md`, GBMW2017 entry, and `CLOSEOUT.md` | Directional dual/LVB value and total enhancement costs prevent an LP-call reduction from proving speedup. |
   | `research-20260922/iterated-obbt/theory.md`, setting/monotonicity and quadratic section; `literature.md`, Findings; `proofs-12-11.md`, product/interval rules and lemma context | Monotone rebuilding, iteration, envelope identities and rate distinctions are antecedents. Historical searches do not establish priority. |
   | Current `directions/objective-benefit/main.md`, setting, T1 and T5 | NB3 is a native exact T5 feasibility specialization; untouched-lift recourse and common-witness quantifiers were already explicit. |
   | Current `directions/witness-discovery/RESULTS.md`, R1--R4, especially forest factor/equality extension | Greatest-subpool repair and scalar interval tree elimination already exist. Native circulation goes beyond a forest promise without introducing a new flow algorithm. |
   | Current `directions/face-first-discovery/main.md`, FD0--FD4 and costs; its `LOCAL-AUDIT.md` | The `2nk` call bound, box/full-subpool distinction, ties and all-cutoff history are inherited. Endpoint supports and consistency have older precedents. |
   | Current `directions/forest-cutoff/RESULTS.md`, input/FC context and cutoff filtration comparison | Dense-cutoff optimization is an existing broader contract; ordinary pooling's constant objective makes it unnecessary here. No FM validation/inheritance is needed. |
   | `literature/papers/audet2004-the-pooling-problem-alternate-formulations/fulltext.md`, §2/§2.1 and text following Figure 1 | Linear economics, concentration-flow products and conditional LPs are standard. Positive-throughput concentrations are determined by actual flows; inactive pools need a convention. |
   | `literature/papers/luedtke2020-strong-convex-nonlinear-relaxations-of/fulltext.md`, formulation paragraph on (1i)/(1j), §3 aggregation and §3.1 | Redundant PQ links strengthen relaxations; McCormick is weaker than full local quality/demand hulls. NB's explicit terminal mixtures are meaningful, without equating P and PQ. |
   | `literature/papers/jalilian2026-improved-rank-one-based-relaxations/fulltext.md`, introduction, §2.1--§2.3 excerpts and §3.2 source-based formulation | Whole nonnegative rank-one row/column/total-bound hulls and RLT strengthening are serious existing baselines. Some stated exact descriptions have exponential size; NB supplies membership supports, not a new hull description or all auxiliary links. |
   | `literature/papers/faltings1994-arc-consistency-for-continuous-variables/fulltext.md`, introduction and §2 | Tree consistency/reconstruction and slack treatment are old. Its binary total-constraint model is not a blanket arbitrary-arity interval algorithm. |
   | `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`, §3.2 and Remark 5 | Cached feasible primal filtering is old, and skipped solves can lose useful LVBs. |
   | `literature/papers/caprara2010-global-optimization-problems-and-domain/fulltext.md`, introduction and §4 | Removing nonlinearities by fixing selected variables and studying conditional values is established. NB fixes the whole original projection and repairs lifts. |
   | `results/pooling-two-source-qualities-convex-feasibility.md`, theorem, §§1--2 and §6; `notes/pooling-two-source-qualities-convex-feasibility-novelty.md` | Existing exact physical feasibility allows source intervals but requires exact product demand/quality and particular outlet/common lower capacities. It is not an arbitrary economic-optimization theorem, and NB5 lies outside some premises. |
   | `results/pooling-quality-scaled-path-flow.md`, model, signed scaling and incidence reduction; `notes/pooling-quality-scaled-contracts-novelty.md` | Signed quality mass, bounded incidence flow and cut conditions already have a pooling application, for a different physical contract. Its source audit identifies classical signed-flow/cut machinery. |
   | `results/pooling-fixed-product-contracts-algorithm.md`, theorem and §§1--4 | Stronger exact standard-economic optimization exists with fixed receiving-outlet count, exact supplies/nonreceiving contracts and bounded bypass degree. NB does not supersede it. |
   | `results/pooling-triviality-polynomial.md`, model and theorem | A homogeneous profitable-flow decision can be polynomial; writing native products alone does not establish a useful hard optimization task. |
   | `research-20260925/pooling-hull-literature.md`, strongest-prior/significance passages | Elementary convexification and richer retained-variable wording do not establish an important new theorem. |
   | `results/pooling-one-pool-upper-bounds-np-completeness.md`, theorem, §§0--1 and penalty/normalization passages | The retained star-graph hardness scope is consistent with NB6, subject to the antecedent reliance described above. |

   Artifact identity is correctly qualified. I inspected the opening of
   `dey2015-analysis-of-milp-techniques-for/fulltext.md`: it is slides.
   The opening of `haugland2014-the-hardness-of-the-pooling/fulltext.md`
   is the MAGO 2014 proceedings/extended-abstract collection. Neither is
   a substitute for a full primary journal-paper proof. I did not read or
   cite Al-Khayyal's primary paper. Several retained paper conversions
   omit displayed formulas; no detailed claim here reconstructs an absent
   formula as if it were visible primary text. The independent NB proofs
   do not require those missing displays.

   **Severity: medium, unresolved contribution/value question.** There is
   no evidence here that the fixed-input circulation interface or two-state
   membership producer is absent from earlier bound-tightening work. Nor
   is there evidence that useful native primal projections routinely pass
   after stronger solver propagation/cuts, or that acquisition, exact
   checking, support output and invalidation are cheaper than warm-started
   native baselines. NB5 does not resolve this. Accept this package as a
   scoped application contract/supporting mathematics, not as fulfillment
   of the program's request for important practical new results.

10. **Actual targeted verification and limits.**

    From `/home/sgusev/repo/minlp-notes`, I ran:

    ```text
    python3 research-20261026-bound-tightening/reviews/inputs/native-model-bridge-r1/check_exact.py
    python3 research-20261026-bound-tightening/checks/native-model-bridge-a-r1/independent_checks.py > research-20261026-bound-tightening/checks/native-model-bridge-a-r1/independent-output.txt
    ```

    The frozen author checker passed **1,136 assertions** and prints only.
    I reran that same checker once inside the hash/output-retention Python
    command to save its printed result as `author-output.txt`; this repeat
    is not distinct mathematical confidence. The independent standard-library
    checker passed **12,629 assertions**, including 3,281 signed-circulation
    versus all-cut cases, 4,132 forest decisions versus exhaustive finite
    enumeration, 1,078 primal tracebacks, signed/singleton/zero fibers,
    asymmetric and near-endpoint two-feed recovery, physical source-usage
    faces, and the lower-bound factor identity. The scratch tree checker
    implements only its tiny exact test cases; it is not a production
    native oracle or a runtime experiment.

    I also ran two inline `python3 - <<'PY'` hash verification commands
    using `pathlib`, `hashlib` and `json`; the second used `subprocess` to
    retain the author output. Both asserted all five hashes matched.
    `checks/native-model-bridge-a-r1/command-log.md` records the check
    commands, inspection commands and failed path lookups. The final narrow
    format/syntax/hash check is recorded there as well.

    Finite enumeration does not prove arbitrary rational flow completeness,
    forest complexity, bit bounds, full hull membership beyond the supplied
    supports, discovery correctness, or hardness. Those verdicts rely on
    the independent derivations and appropriately scoped antecedents above.
    No solver/global-optimization experiment, project-wide test or CI
    inspection was run. Scratch outputs do not establish numerical
    robustness or publication novelty.

    No correction to the frozen mathematical statements is required by
    this review. Preserve their stated restrictions and unfavorable
    strongest-baseline comparison. The second independent review and
    reconciliation of any later author edits remain outstanding.
