# Independent full review B: component positive-lower budget, r1

**Terminal r1 verdict: CHANGES REQUIRED.** 2026-10-27. The complete CFB0–CFB3
mathematics and the CFB4 admission/event, cache, boundary, history and arithmetic
claims pass within their stated scope. One required CFB4 storage-accounting
correction remains: hashing allocates an entire pinned file, and that temporary
buffer is absent from the stated helper storage bound. This is an accounting
finding, not a counterexample to the projection theorem. The frozen packet and
all producer bytes remain unchanged. No new or stronger corollary is adopted
in this review.

This is a fresh complete independent review of every r1 unit, helper and cost.
No CI, CCFP, DS, FP, LI or other prior review vote transfers. Accepted CCFP's
full raw-role/owner and full-space cost certificates are explicit dependencies;
they are not newly discovered, reconstructed or granted a new review vote here.
The parent must reconcile both fresh full reports and any revised packet before
promotion. A source/value opinion supplies neither mathematical vote.

The frozen packet is `reviews/inputs/component-floor-positive-lower-budget-r1/`.
RESULTS.md SHA256 is
`e7d064961fc4ae7eb9ce79b91c988009e1076af59460d435dcc16de904feeea7`;
outer manifest SHA256 is
`7aa7ff97331daae1db6db6402047b267bf8c461ab3b61b0210e72b0c1b8c4b52`.
I read all eleven manifested files and the outer manifest. Every manifested
file matches its live producer path, hash and byte count. The author manifest's
ten entries also match. All 125 distinct pinned paths match at intake and
closeout, totaling 4,376,974 bytes. They are exactly the complete 17-path
accepted CCFP packet, including its manifests, plus its 108 pinned dependencies;
there is no mutable acceptance-ledger pin. The complete frozen directory file
set and bytes are unchanged. The evidence records every identity.

| Entire r1 unit | Independent full verdict |
| --- | --- |
| CFB0: complete supplied-state contract, owners, mandatory set, positive W and q treatment | PASS |
| CFB1: all current box/raw/column/RLT/MC cases and additive full-component costs | PASS |
| CFB2: projection equality, exact sufficient-number budget, endpoints and cache scope | PASS |
| CFB3: saved constants, strict J comparison, at-most-two implication, global/node quantifiers | PASS |
| CFB4: trusted admission initialization/update calculation and analytical event costs | PASS |
| CFB4: current matrix/plane validation, interpolation, output and rational-bit work | PASS |
| CFB4: fixed-data helper and execution/history/data claims | PASS, except its peak-storage bound below |
| CFB4: fixed-helper storage | Required correction B1 |
| All comparisons, boundaries and contribution/performance limitations | PASS |

**B1 — required storage correction.** RESULTS.md, CFB4, says: “If L is its
parsed data size, this is O(L+N+C) index/rational work plus O(Bsrc) hashing
bytes, with O(L+N+C) storage.” But `check_exact.py:sha` computes
`hashlib.sha256(p.read_bytes()).hexdigest()`. Each hash temporarily materializes
the full file as a bytes object. Parsed JSON/data size L does not include these
unparsed source buffers. The largest pinned file here is the raw OSiL,
1,206,324 bytes. Its temporary allocation is real even though only its digest
is retained. The source pass does not hold all 125 file contents simultaneously,
so adding all Bsrc as resident memory would be unnecessarily loose.

A precise correction is to retain the O(L+N+C) parsed/index/rational storage
charge and separately charge O(Bmax) bytes of temporary hash-buffer storage,
where `Bmax=max_pinned_file_bytes`; alternatively define L to include those
buffers explicitly. Actual Python-object/rational bit storage still pays its
encoding, so this should distinguish entry accounting from byte buffers rather
than treating rationals as fixed-size objects. The O(Bsrc) source-reading work
is already correctly charged. Streaming hashes could change the buffer bound,
but no code change is needed merely to describe the present implementation
accurately. I reported the finding to the parent, who confirmed that the stated
parsed L excludes this buffer and requested that the r1 finding be preserved.
No producer correction or interpretation that silently absorbs it is made here.

**CFB0 — source and supplied state.** I checked the frozen CCFP declaration,
source inventory, scan/helper code and the full cost proof as dependency
contracts. Its immutable matrix fingerprint is
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`.
The source partition comprises 174 q, 210 primitives and 1,153 distinct direct
products W=q*y. The accepted symbolic owner partition has 21 components whose
Z_D sets cover precisely 1,363 non-q coordinates, with every W assigned to its
actual primitive partner's component. The required unchanged source rows are
all 804 raw affine rows, 115 complete column equalities and 174 fixed
source-capacity RLT rows, including the restored target. All 4,612 ordinary
planes must use current q and primitive-factor boxes. These are the complete
retained LP premises, not a local component surrogate.

The new admitted non-q boxes are arbitrary nested `[a_j,d_j]` with
`0<=a_j<=d_j<=nominal_upper_j`. This includes independent positive W lower
endpoints. q boxes remain nested closed subintervals of [0,1], and q is never
deleted. CFB does not manufacture an original-valid positive bound or infer
such a state is reachable or nonempty. Compactness follows from all finite
boxes; convexity follows because at one fixed state every row, including its
current planes, is affine. Infeasible boxes/simplexes/rows simply give an empty
R. Integrality, extra cuts, regenerated different RLTs or altered product roles
are outside this declared family.

The mandatory set A is determined by every supplied non-q lower endpoint:
retain D whenever any j in Z_D has a_j>0. This is minimal for the particular
zero-deletion rule's box admission, not an optimized retained-set or section
choice. A positive W lower endpoint must retain its whole primitive-owner
component even if that primitive lower endpoint is zero. Keeping only positive
primitive owners would miss that independent W box. Positive q endpoints do
not contribute because the entire q vector is retained in every section.
For query C the retained union is A union {C}, with no repeated C when C is
already mandatory. The map depends on the input LP point and keeps its relaxed
W; it is not DS's original graph-at-lower-bounds section.

**CFB1 — exact feasibility for arbitrary positive lowers.** For every deleted
component, the definition of A forces every primitive and W lower endpoint
there to be zero. Each finite upper endpoint is nonnegative, so setting all
its non-q fields to zero meets every changed box. In a retained component,
every value is copied from p, hence meets all its arbitrary positive and
possibly degenerate bounds. All q boxes and their actual simplexes are
unchanged.

The accepted raw classification is exhaustive: 17 q-only rows, 735 one-owner
zero-compatible rows and 52 shared nonnegative upper-cap rows, totaling804.
A one-component row is either copied wholly or evaluated at its allowed zero
vector; arbitrary signed coefficients within that component cause no issue.
The shared cap rows need not separate into components: deleting nonnegative
fields with nonnegative coefficients cannot increase their upper activity.
Their lower side is absent, as required by the accepted gate. No hidden
positive demand or mixed q/non-q row is used. Complete columns live within
one owner and either stay unchanged or become 0=0. In each fixed RLT,
`sum W-P*q<=0`, P>=0 and q are unchanged while the nonnegative W sum decreases.
Thus all 174 source caps remain satisfied even though a source star may touch
several different owner components.

For retained products, q,y,W and the current four plane coefficients/RHSs
are all unchanged. This is why any allowed positive primitive lower endpoint
can remain without a new graph-section or universal-q feasibility test. For
a deleted product, both a_y and a_W are zero, y=W=0 and q remains in[l,u].
Writing each canonical plane as lhs<=rhs, its slack becomes respectively

```
0,  d*(u-q),  d*(q-l),  0.
```

The three sign facts d>=0, q<=u and q>=l prove every case. There is no division
by d or by interval width: d=0, l=u, lower=upper boxes and zero-throughput
columns are covered. Independent zero upper clipping of W also admits zero.
No stale nominal plane is silently used in this current-state proof. My own
formal symbolic checker independently expands these four slack reductions;
it constructs no numeric state or fixture and performs no state-pattern scan.

The inherited component-cost inequality applies directly to each v_D(p),
not only to a graph-exact or zero-lower point. For a complete column,
`alpha_y=min_i c_Wiy` gives
`sum_i c_Wiy*Wiy>=alpha_y*sum_i Wiy=alpha_y*y`, since each W is nonnegative.
Together with direct primitive costs this yields beta_y=c_y+alpha_y. The
accepted cap/column identity gives `sum_D y<=K_D`. With
`mu_D=min(0,min beta_y)<=0`,

```
v_D(p)>=sum_D beta_y*y>=mu_D*sum_D y>=mu_D*K_D=B_D.
```

All inequalities use only nonnegative fields and unchanged fixed columns/caps;
positive lower endpoints strengthen those nonnegativity premises and do not
invalidate the certificate. Current McCormick coefficients never appear in
this bound. The accepted full-space identity has nonnegative bound/slack
multipliers and signed column prices. I checked its algebraic orientation
independently by formal expansion; its source-bound full 1,537-coefficient
proofs remain the accepted CCFP dependency, not new price discovery or a newly
reconstructed raw certificate here.

The objective has neither q coefficients nor a constant. Since Z_D are a
partition, the section objective is exactly the sum of v_D(p) over the retained
union. Adding the valid component inequalities gives its lower bound b_C(A).
No field is duplicated and C contributes no extra term when already in A.
An LP-only retained section may be above the upper cutoff. Neither original
validity of T by itself nor original graph membership is substituted for the
component-cost inequalities.

**CFB2 — projection proof and the exact scope of the budget.** Set
K=R intersect {v<=U} and B=R intersect {T<=v<=U}, with finite T<=U. For a
selected C with T<=b_C(A), a point p in K at v(p)>=T is already in B. Otherwise
its uncut section s is feasible and has
`v(s)>=b_C(A)>=T>v(p)`. Therefore v(s)-v(p)>0,
`theta=(T-v(p))/(v(s)-v(p))` satisfies 0<theta<=1, and the uncut convex
combination is feasible with objective exactly T. Its q and every retained
coordinate stay identical because the two endpoints agree there. My formal
checker separately verifies this affine identity after clearing the known
nonzero denominator; this is not a sampling-based proof.

Consequently projection_(q,Z_(A union {C}))(K) equals the corresponding band
projection, with B subset K supplying the reverse inclusion. The section s
may have value above U: convexity is applied in uncut R, and the final exact
value T meets U. If v(s)=T, theta=1 is allowed. If v(p)=T the keep branch avoids
division entirely. T=U, tied/zero-cost components, degenerate intervals and
empty R or K cause no exception. Empty K forces empty B; if K has a point the
construction proves B has one. There are no finite attained support values
asserted for empty sets. For nonempty sets, compactness supplies extrema.

For the given nonpositive saved bounds, the formula

```
S_A=sum_(D in A) B_D,
budget(A)=S_A+min({0} union {B_D:D outside A})
```

is exactly the minimum of the sufficient numbers b_C(A) over the 21 possible
queries C. This is an exact minimum of those supplied numbers, not the exact
best section value, a necessary condition for actual projection equality or
an optimal budget/knapsack problem. I checked its cases analytically, without
enumerating mandatory sets. If A is nonempty, a query inside A gives S_A and
an outside query gives S_A+B_C. If no outside query exists, every query gives
S_A. If A is empty, only outside queries exist, giving B_C; inclusion of zero
does not lower their minimum because all B_C<=0. These cases include all
mandatory and all-zero-bound degeneracies without inventing a query inside an
empty A. Nonpositivity of the saved bounds is an actual checked premise.

If T<=budget(A), the sufficient condition holds for every C. All q are
retained in every projection and every non-q coordinate belongs to one selected
component, so both scalar endpoints of all 1,537 coordinates agree:3,074 ordinary
endpoint objectives. No endpoint value is computed, and no equality to the
declared box endpoints is asserted. Different queried components can require
different transformed points. Their separate projection equalities therefore
do not identify the full joint non-q union, economic minimum or an arbitrary
mixed linear support crossing unretained components. Equality at a matched state
also does not identify supports at a different bound state, row family or U.
Failure of the sufficient gate says nothing decisive about actual endpoint
change or feasibility.

A valid no-floor outer support certificate remains valid on B by inclusion;
for an LP dual its zero new-row multiplier gives the explicit embedding.
An exact old feasible attainer is retargeted for its owner component without
changing the signed coordinate objective, preserving the sandwich with the
outer bound. A validated feasible approximately optimal primal similarly keeps
its directional value and therefore its certified bracket. Approximate row
feasibility is never accepted. Old endpoint acquisition, full current-state/
cutoff validation and any expanded point output remain paid. Projection equality
can transfer true support values semantically between two admitted floors at
one R,U, but an arbitrary old floor-priced dual, basis or LVB does not survive
literal row replacement automatically. Changed U, rows, boxes or history need
their own state/cache validation; the theorem supplies no policy or trajectory
identity.

**CFB3 — fresh saved-data checks and the stated two-component consequence.**
My own checker imports none of the producer's helpers, scanners or model
constructors. It checks the accepted saved owner/constant records and source
bindings independently. It verifies all 210 primitive assignments exactly once,
all 1,363 non-q saved assignments exactly once,1,153 remaining W assignments,
the 174 complementary q coordinates against the literal CI role inventory, and
the 21 saved component memberships/beta supports. It recalculates each B from
its saved nonnegative K and minimum beta, checks the selected lowest-ID cap
record, and checks all 21 explicit values against the source table. It is a
fresh complete fixed-data check, not a new raw ownership or partition proof.

The smallest saved B is exactly -11310 and every B_D>=-11310. CI's exact saved
objective J matches the accepted CCFP fixture's J. Fresh rational comparison
proves

```
J < -33930 = 3*(-11310),
-33930-J >0, approximately 6905.979012843587.
```

The J fraction has 1,299/1,283 numerator/denominator bits; the exact strict margin
has 1,296/1,283 bits. The displayed decimal is merely diagnostic. The independent
helper verifies the exact scalar, without performing a new incumbent point
replay, model construction or optimization. CI's accepted full original witness
is the explicit premise behind using J as an original upper value.

If |A|<=2, then for every selected C the deduplicated union has at most three
components. Adding at most three inequalities B_D>=-11310 gives
b_C(A)>=-33930. With |A|=0,1,2 the outside-query lower bounds -11310,-22620,
-33930 follow respectively; querying a member of A contributes one fewer term.
No nonexistent inside query for empty A is used. This is the stated uniform
count consequence only. I did not search distinct-bound combinations, propose
a stronger count, enumerate mandatory sets or expand a revised theorem.

For the nominal original problem, accepted CI establishes a nonempty closed
bounded feasible set and hence an attained minimum M<=J. Any globally nominal-
original-valid floor satisfies T<=M<=J<-33930<=b_C(A). Together with T<=U this
is exactly CFB2's sufficient premise for every C. A genuine global incumbent
upper value also implies M<=U, hence T<=U. The particular CI point need not
belong to a supplied restricted current box: this is a nominal global scalar
comparison coupled with uniform current-state component inequalities, not a
claim that CI is a local witness. A node-only valid floor may exceed J when
that node excludes CI; it requires the direct gate or another valid local
comparison. Declaring arbitrary positive bounds does not prove their original
validity, reachability, prevalence or nonempty-state acquisition. For more than
two mandatory components this packet supplies only its direct sufficient gate,
with no additional uniform-count result established here.

**CFB4 — admission/events and complete work.** The stated bookkeeping algorithm
is sound as an analytical contract after a trusted owner map and fixed constants
exist. Read all N supplied boxes, validate the nested-interval contract, and
count positive non-q lower endpoints by owner; keep an N-field owner lookup
and C positive counts. This is O(N+C) index/comparison work and entries. q is
checked but has no owner-count contribution. Counts rather than merely Boolean
flags are needed because several fields can require the same owner.

For one changed field, subtract the previous positive-lower indicator and add
the new one to that owner's count. Applying this for the k supplied changes
and then scanning all C counts/constants obtains A, S_A and the outside minimum
in O(k+C) rational/index/comparison operations. The elementary count invariant
was checked symbolically, not by an event-state simulation. A proper trusted
batch interpretation must preserve the actual prior interval and process any
repeated field consistently. Under nested lower increases an already positive
indicator cannot become zero, although the general subtract/add formula remains
correct. A fresh O(N+C) rescan avoids relying on event history. Upper-only
changes may leave A unchanged while requiring factor-plane rebuilding; the
budget bookkeeping does not make those changed planes current by itself.

No event API, dynamic data structure, propagation implementation or benchmark
is present. The helper contains no changed-state input or event loop. Its
absence is disclosed, so the O(k+C) bound is an explicitly analyzed algorithm
rather than a measured implementation claim. The count-only corollary still
needs validated intervals, owner binding and the matched fixed row/template
state. A trusted event log is not a substitute for that matrix validation.

For an untrusted supplied matrix with established roles/indexing, comparison
against fixed raw/column/RLT data and all canonical current MC templates costs
O(H+N+P) sparse coefficient/template work. All ordinary plane materialization
costs O(P), separate from the k-event arithmetic. Reading and decoding a new
native source or discovering the accepted symbolic partition/cost identities
is additional paid work, as are hashing, indexing, sorting and current bound
products. A section, objective evaluation and dense interpolation cost O(N)
when the objective and owner data are indexed. An untrusted expanded point
requires O(H+N+P) full replay, including graphs when original feasibility is
claimed. k expanded witnesses have at least k*N output fields and their actual
encoded bytes. Compact handles do not erase expansion or replay work.

The rational-bit accounting is conservative and correct apart from B1's
byte-buffer omission. A direct sum of up to C b-bit rationals can have O(C*b)
bits, by multiplying denominators and bounding numerator sums. Integer and
rational arithmetic/comparisons/gcd reductions pay those lengths and the floor's
own length; count storage pays O(log(N+1)) bits. Template products and objective/
interpolation quotients pay endpoint, coefficient, supplied-point and floor
lengths. The known-positive interpolation denominator avoids zero division;
it gives no small-bit, conditioning or floating-tolerance guarantee. No
unit-cost-rational, end-to-end bit-runtime or solver-time saving follows.

**Helper/data/history coverage.** I read all of check_exact.py before running
it. It hashes the 125 sources before and after, parses the fixed accepted
scan/fixture, checks the model fingerprint, saved partition/count consistency,
21 K*min-beta calculations and strict J comparisons, then prints a fixed JSON
report. Only --output writes the explicitly requested path; default execution
has no output-file write. It imports no optimizer, numeric library, scanner or
model. It does not validate a current matrix, a new bound state or event batch,
reconstruct raw owner/cost identities, replay a point, acquire an endpoint or
perform any mandatory-set/search enumeration. Those limits match the prose.
The source-bound code's data checks do not need to be a generic adversarial
schema frontend; complete immutable hash binding supplies the accepted input.

The report, verification.log and default-check.log are byte-identical. The
default-readonly evidence checks the eight files that existed before its own
packaging outputs, with identical before/after hashes and exit0. The author
manifest then binds the ten packaged files; the outer manifest binds eleven
including that author manifest. This is consistent with the stated two author
executions of the same fixed-data calculations. The source file does not
contain another optimization/model/point/event path. Saved logs provide the
execution history; their positive status is not an independent mathematical
vote or proof of all external execution history. No hidden new acquisition is
represented as zero paid work. The new helper's own acquisition does not replace
the accepted CCFP/CI work that created its constants and witness.

Hashing all 125 files before/after pays repeated O(Bsrc) byte reads and digest
work. Parsed source inventories and fixed records are also read and validated.
The index/rational O(L+N+C) bound for this fixed-data helper is appropriate,
with actual parsing/name and rational-bit costs charged. The entry storage for
those parsed records has the same bound. The additional transient Bmax-byte
buffer from read_bytes must be stated separately; that is required correction
B1. There is no measured runtime result in the packet.

**Direct comparisons and contribution boundary.** I read the actual CCFP0–3/5
proofs and local audit, DS0–3/5, FP's section/projection/cache contract and LI's
upward-closure and endpoint contract. CCFP already provides all symbolic owners,
zero-compatible row classes and full cost identities, but explicitly requires
zero non-q lower bounds. Retaining A plus the query is a valid relaxation of
that admission restriction. Its current source-specific increment is the
positive-lower sufficient budget and the stated automatic count consequence,
not new deletion, aggregation, convex interpolation, a new general graph section
or a stronger arbitrary-family theorem.

DS constructs a graph section at primitive lower bounds and tests every box/row
over outer boxed simplexes. CFB's point-dependent LP-only section can retain
relaxed W and avoids that new universal recognition task on this fixed source.
The methods have different premises; all 3,074 CFB endpoint directions within
its budget do not imply that it dominates DS on arbitrary positive-lower inputs.
FP already preserves joint q projection through a zero-flow section. LI already
covers1,711 directions and warns that positive-lower events can leave its class.
CFB extends the admitted family through whole-owner retention and imported
component costs, while keeping all their matched-state/cache limitations.

CI's fixed-q repair uses homogeneous component deletion as an existing local
construction. The pooling-triviality note's Lemma1 splits physical flow by its
final destination while preserving homogeneous quality and nonnegative upper
capacities, attributing destination disaggregation to Boland–Kalinowski–Rigterink.
The retained Vujanic et al. manuscript, Remark3.6 on manuscript page10, explicitly
uses local zero-admitting sets and nonnegative coupling contributions to recover
feasibility by setting subsystems to zero. These are genuine classical deletion
antecedents. CFB does not claim their general principle or publication priority.

The adaptive paper's cutoff-mixing proposition explicitly mixes two validated
points in one uncut convex relaxation. Its constraints section distinguishes
fixed-matrix dual envelopes from changed current planes and residual-corrected
reuse. October3 R1–R4 distinguishes current points, protected boxes and all-future
claims; iterated-OBBT Section1 distinguishes exact matched endpoint maps and
serial rebuilding. These passages support the scope restrictions here rather
than an unrestricted mixed-trajectory theorem. Installing bounds can create a
third mandatory component or change the matrix/U, and a preceding exact equality
cannot replace the next state's gate. The paper's effort accounting also charges
admission, matrix construction, validation, callbacks and bookkeeping. Fewer
named LP calls, all-endpoint equality or a small trusted-update count proves no
net solver benefit. Source comparison is additional evidence, never a vote.

**Targeted checks and final disposition.** Commands actually executed:

```
python3 -S -B research-20261026-bound-tightening/checks/component-floor-positive-lower-budget-b-r1/independent.py
python3 -S -B research-20261026-bound-tightening/reviews/inputs/component-floor-positive-lower-budget-r1/check_exact.py --output research-20261026-bound-tightening/checks/component-floor-positive-lower-budget-b-r1/author-replay.json
python3 -S -B research-20261026-bound-tightening/reviews/inputs/component-floor-positive-lower-budget-r1/check_exact.py
```

All passed. My own data/algebra checker covers the saved owners,21 constants,
J/margin, manifests, source pins and formal MC/cost/interpolation/count identities.
The author-output/default/frozen report JSONs agree exactly. A standard-library
wrapper captured default stdout and verified all eleven frozen/live files,
125 source hashes and the complete frozen file set remained unchanged.
No new model construction, partition, full point replay, fixture/state-pattern/
mandatory-set scan, optimizer, endpoint acquisition, price/basis search, child,
external access, installation, CI or project-wide check was performed. Accepted
raw and full cost proofs remain dependencies rather than silently rerun work.
No producer/frozen/sibling or parent-ledger byte was edited.

Complete coverage appears in the table above. Required corrections: B1, the
omitted maximum pinned-file hash buffer in the fixed-helper storage bound.
Other unresolved mathematical objections: none. Terminal r1 verdict:
**CHANGES REQUIRED**, with CFB0–CFB3 and every other reviewed unit passing
within the recorded scope. No full-package acceptance vote is issued for r1.

Review-owned evidence hashes:

| Artifact in checks/component-floor-positive-lower-budget-b-r1/ | SHA256 |
| --- | --- |
| independent.py | `aebf55f471df3fcd7ad137dea169377754bec4fcac94caa31b8678d70b989878` |
| independent.json | `af8d9f6441279e379238a3adac02e8fe7ad2f4a358319b38de7de64a78f44e3c` |
| author-replay.json | `c43bef9104da4a883da87bc3616216c9095b43e7e4aff733b14dfeedfe837e80` |
| readonly.json | `13579832b04b5418cf02413061cfff88ba80e6a941c10b84267e7ceeed9d3eb0` |
| closeout.json | `0d6445f768fc1d586bc6a65b181d0fd5f9d7389321991fae5e6779a55266f415` |

Final binding check: all eleven frozen/live files and 125 sources unchanged.
Complete coverage: CFB0–CFB4 and every new supporting/helper/data/cache/event/
boundary/history/bit/output/cost/source unit. Required correction: B1.
Terminal r1 verdict: **CHANGES REQUIRED**. Final report SHA256 is recorded in
`checks/component-floor-positive-lower-budget-b-r1/report.sha256`.
