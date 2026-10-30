# Independent mathematical review B: component-local ceilings, round 1

2026-10-26. Reviewed in `/home/sgusev/repo/minlp-notes`. All CL line
references below refer to the frozen `reviews/inputs/component-local-ceilings-r1/RESULTS.md`,
relative to `research-20261026-bound-tightening`.

**Verdict: mathematical pass, conditional on the stated model, certificates,
immutability and oracle premises.** I found no substantive mathematical or
cost-accounting defect in CL1--CL4, CL-X1/CL-X2 or their supporting arguments.
The local-rank and native-gap combination gives a useful, narrow implementation
contract beyond the frozen whole-residual-forest AF statement. It does not
establish an important new general decomposition theorem, net savings,
publication novelty or solver performance. Its strongest supported role is a
supporting corollary with explicit recognition, error and output costs.

This is **one independent mathematical review**, not completion of the required
pair. I read root `AGENTS.md`, this research directory's `AGENTS.md`, `PROGRAM.md`
and `ASSESSMENT.md`; all five files in the frozen CL directory; the specified
T1/T5 antecedents, both objective-benefit r2 reports and the relevant accepted
record; and the local sources listed below. I did not read the other new CL
round-1 review, spawn children, or change any producer, frozen input, other
review or ledger. Only this report and `checks/component-local-ceilings-b-r1/`
were written. No network, download, install, solver integration, project-wide
verification or CI inspection occurred.

## Integrity and per-result disposition

Every manifest entry matched SHA-256. The main hash also matched the hash in
the review brief. The manifest itself has no separately supplied authentication
hash. Full evidence is in the scratch `manifest-check.json`.

| Frozen file | SHA-256 |
|---|---|
| RESULTS.md | `0208e96e6d480230b06e014d96668c6a4646759758ba0bc212d93d4e76f0df3f` |
| LOCAL-AUDIT.md | `8f77d2ad8fbc7fcb5b9a82b02546d50b2153840558b27a100a2e1280d4dad1c5` |
| VERIFICATION.md | `e0a418ae7d28607044b35f68855bb671d34b96e6e96f099d777fd854e26d18c2` |
| check_exact.py | `d986096f6d8006e577d3957acb92eb5d0f9ae9338a58998c32d21c3f335ad4cc` |

“Pass” is a mathematical verdict in the named domain, not a practical or
novelty endorsement. Severity “none” means no mathematical correction is
required at this snapshot.

| Result and supporting obligations | Verdict | Severity / disposition |
|---|---|---|
| Model normalization, compact fibers, additive objective, isolated variables, equalities and true constant rows, lines 18--63 | Pass | None. Exactly condition on all original inputs; normalize repeated coefficients before making edges; reject invalid native data. |
| CL1 factorization, emptiness and attained full optimum (1) | Pass | None. Arbitrary selected sets, shared original labels and square aliases cause no exception. |
| CL1 arbitrary feasible native point, global-gap allocation, bracket inequality (2), signed objective shifts | Pass | None. The cutoff-feasible primal and lower bound for this LP are essential. Gamma appears once. |
| CL1 exact native optimality plus exact local optima recovers full T5 optimum | Pass | None. Zero global gap forces every conditional native component gap to vanish. |
| CL2 acceptance, rejection, unknown and empty-slice interpretations | Pass | None. Rejection concerns this common-witness class at this xbar only. |
| CL2 retention induction, lifted nesting, improvement/gap inequalities, rounding and strict pruning caveat | Pass | None with the T5 relaxation-sound update contract; optional wording precision below. |
| CL2 disjoint-component composition (3), combined cutoff, exclusion of overlapping singleton ceilings | Pass | None. Same baseline and immutable instance are essential. |
| CL3 subtraction identity (4), nonnegativity, removed isolated vertices, local-forest equivalence | Pass | None. Completeness concerns the specified literal graph. |
| CL3 three active intervals, canonical segment cover, rollback DSU, depth, time, space and counter sizes | Pass | None under the stated word/index model; rational normalization work is separate. |
| CL3 label-component deduplication at most 2p, d=0, absent labels and conservative base singleton handling | Pass | None. Structural eligibility does not establish numeric feasibility. |
| CL4 initial evaluation/validation, original-x RHS cache, source acquisition and version dependence | Pass | None. The immutable cache is a substantive premise, not a promise of free validity detection after mutation. |
| CL4 per-query (5), all-singleton sum, 2ph bound, sparse patch validation and full-output costs | Pass | None; optional output-notation precision below. Actual producer and lower-certificate work remain additional. |
| CL4 polynomial encoding and bit claims; FC and conditional FM costs | Conditional pass | None. Per evaluated input/certificate length, with the named arithmetic discipline. No independent positive FM status is inherited. |
| CL-X1 N=5 LP/path values, original optimum, r-copy ranks, ratio and all-singleton work | Pass | None. Independently proved and checked below. |
| CL-X1 copying baseline, component-aware native baseline and global clique limitation | Pass | None. No lower bound against all algorithms or measured speedup follows. |
| CL-X2 global-gap and local-bracket sharpness with actual feasible models | Pass | None. These establish necessity of the two allowances in this contract, not algorithmic lower bounds. |
| LOCAL-AUDIT mathematical statements and parent-checker coverage descriptions | Pass within stated limits | None. Generic separability/caching/gap arithmetic are antecedents; finite checks are not proofs. |
| Important practical advance, efficient action selection, publication priority, search-time improvement | Not established | A substantive value limitation if promoted beyond the note's current cautious claims. |

## Independent derivation of CL1 and the cutoff boundary

At fixed xbar, every direct product has a compact interval obtained by
evaluating its McCormick rows and intersecting its declared unary bounds.
The formulas also apply when both endpoints are the same original variable.
Every original-x-only row is a constant test. A normalized affine row
containing remaining variables puts all of those variables in one incidence
component. Consequently every nonconstant side row belongs wholly to one
component. The uncut feasible set is exactly the Cartesian product of the
component polytopes. The common original labels of two product columns do
not couple their remaining variables: those original coordinates have already
been fixed. They do affect which components an action touches.

Forcing products incident to an arbitrary S restricts exactly J(S).
No unaffected constraint changes. Thus the full uncut slice is
`product_{c in J} F_c^S times product_{c outside J} F_c`. Each factor is
compact; the unchanged factors are nonempty by validation of zbar. A touched
empty factor makes the full slice empty. Otherwise all minima are attained,
and additive minimization gives (1), with the constant objective part v0
included once. Constants in f_c may equivalently be moved into v0; their
consistent cancellation leaves every gap unchanged.

Let `L0=min_{R(B)} v` without the cutoff. Compactness and the validated
`Vbar<=U` imply `L0<=Vbar<=U`; an uncut minimizer therefore also satisfies
the cutoff. Hence `L0=L(B)` under CL's cutoff-based definition. This is the
step that makes removing the dense objective cutoff from the graph valid.
It does not say that its feasible set factors. Fixing x=xbar restricts the
uncut current LP, so

```
Lcert <= L(B)=L0 <= M0=v0+sum_c m_c <= Vbar.
g_c=b_c-m_c >= 0,       sum_c g_c=Vbar-M0 <= gamma.
```

For any supplied feasible local vectors, the exact error identity is

```
W-Vbest = sum_{c in J}(u_c-t_c) + sum_{c outside J} g_c.
```

The first summands lie in `[0,u_c-ell_c]`; the second are nonnegative
and their sum is at most gamma. This proves both sides of (2) with one
gamma, without computing any untouched m_c. No sign assumption on
`u_c-b_c`, objective coefficients or recourse changes is used. A feasible
nonoptimal native point can yield negative local shifts. Their signs do
not compromise the nonnegative error identity. If gamma=0 then every g_c
is zero, since their sum is zero and each is nonnegative. Exact affected
minima consequently recover the full optimum even when untouched components
are cyclic. If J is empty, the statement reduces correctly to the error
of retaining the entire native point at fixed xbar.

A solver status, an original-model lower bound above the relaxation value,
a cutoff-infeasible native point, or an unchecked local vector does not
establish these premises. Infeasible touched fibers, incompatible fixed
product bounds and false substituted constant rows must be rejected.
Isolated recourse/product variables are ordinary compact factors; true
constant rows have no objective or feasibility effect after their one-time
check. No elimination of base singleton fibers is assumed, so a literal
graph can conservatively retain cycles containing such columns.

If W<=U the assembled point certifies cutoff existence. If
`W-gamma-delta>U`, then `Vbest>U` and no common cutoff witness at this
xbar exists. When W>U and the lower end is at most U, existence remains
unknown; equality at the lower end is not a rejection. An empty slice has
the same restricted scope. Neither conclusion proves an actual OBBT path
infeasible, implies useful objective improvement, or discards an original
point at another input. These facts remain valid for a dense objective
cutoff: only the scalar assembled objective is tested after conditioning.

## CL2: persistence and composition

For any containing comparison box unchanged outside S, untouched products
keep exactly their base fibers at xbar. Every touched product is at its
graph value and satisfies all rebuilt McCormick rows, including square
aliases and signed or degenerate input intervals. Fixed rows and recourse
bounds are unchanged. The assembled vector is therefore a common feasible
lift throughout this comparison family. If W<=U, it starts cutoff-feasible.
A relaxation-sound selected-coordinate update retains its projection xbar;
the same direct feasibility argument applies on the next box. Induction
proves persistence without fairness or eventual attainment of the fully
fixed comparison box. Lifted nesting and primal feasibility then give
`L(B)<=L(C)<=W`. Subtracting a valid Lcert and subtracting from U give
the other displayed CL2 inequalities. Current and future cutoff/uncut
minima agree whenever this witness survives, so their notation is consistent.

Integral selected witness coordinates survive endpoint ceiling/floor
rounding. Fractional ones need not. Support routines enforcing additional
integrality require a witness satisfying that integrality too. Original-valid
reductions stronger than this relaxation, branching, changed cutoff or rows,
and outside-S changes cannot be justified by the continuous retention
induction. A threshold rule `L>=U-tau` is excluded by `W<U-tau`; equality
does not exclude pruning.

For pairwise disjoint J(S_j), a component's union-action graph equalities
are exactly those imposed by its unique participating action. The patches
therefore assemble without a row conflict. Subtracting the same Vbar from
each patch value proves the first identity in (3); applying the CL1 error
identity to the union counts every untouched native gap once and adds the
local bracket gaps. Individual cutoff acceptance is insufficient: with two
affine-fixed half-input squares, objective w1+w2, old w1=w2=0 and cutoff
1/3, either individual patch has value 1/4 but their union has value 1/2.
The combined cutoff check in CL2 is necessary.

Overlapping supports are explicitly excluded. In the earlier C1 fixture,
the coupling row `w1+w2>=1/4` puts both products in the same component.
Each singleton's optimized ceiling is 1/4, while the union forces both
quarters and has value 1/2. Formula (3) cannot be applied to those singleton
patches. No disjoint-batch optimization or cheap selection theorem follows.

## CL3: rank identity and complete graph accounting

For a graph with N retained vertices and kappa components, each connected
component has a spanning tree, so `E-N+kappa` is the sum of its nonnegative
numbers of extra edges. It is zero exactly for a forest. Deleting incidences
never merges base components. An unaffected component retains beta_c;
inside affected components let the residual rank be beta_c(i). Thus

```
beta_i = sum_{c in J_i} beta_c(i) + sum_{c outside J_i} beta_c,
rho_i = sum_{c in J_i} beta_c(i) >= 0.
```

This independently proves (4) and the equivalence to every affected
residual being a forest. Retaining a removed product as an isolated vertex
adds one to both N and kappa relative to deleting that vertex, so it has no
rank effect. Absent labels give J_i empty and rho_i=0 even if the rest of
the graph is cyclic. Literal duplicate factors remain distinct; one equality
is one factor; cancelled coefficient positions give no edge. Structural
and numeric flags must remain separate.

For d ordered distinct queried labels, an edge is inactive at at most the
two distinct positions of its product's labels. Its active positions are
therefore at most three intervals. Square aliases create at most one hole;
recourse edges have no holes. Canonical segment-tree nodes cover each
interval disjointly, so each active edge occurs exactly once on a leaf path.
There are `P=O(E log(2+d))` placements. A successful DSU union decreases
kappa by one and does not change `E-N+kappa`; a redundant edge increases
both this expression and the saved rank counter by one. Reversing every
event, including redundant edges, restores the exact preceding state.

Union by size bounds root depth by log N in every reachable state: whenever
a root acquires a parent, its containing set at least doubles; reverse
undo returns an earlier such state. No path compression is used. Each
insertion costs `O(log(2+H))`, each undo O(1); tree visits and outputs cost
O(d). With initial normalization, the more explicit word bound is

```
O(H log(2+H) + d + E log(2+d) log(2+H)),
```

which is bounded as claimed by
`O((H+d)log(2+d)log(2+H))`. Exact coefficient sums/evaluations add O(H)
rational operations and their encoded reading/arithmetic costs; they are
not constant-bit word operations. Already grouped normalized input needs
only linear initial graph work. Storage comprises O(H+d) graph/DSU/output
words, P placements, at most E active history entries and logarithmic DFS
depth, giving the stated bound. Index/rank words require
`O(log(2+H+d))` bits. Multiplying word storage by this size gives a bit
storage bound, and ordinary integer implementations add a polynomial
(indeed logarithmic for basic index operations) overhead. These are not
near-linear rational bit-time claims. For d=0 there is no traversal/output;
the initial input/preprocessing charge is not silently erased.

Each product contributes at most two queried-label/base-component pairs.
For example, process base components in order and use one length-d mark
array to append each label once per component. This realizes O(H+d)
indexed work with O(H+d) storage. Sorting all O(p) pairs gives the alternative
comparison bound. The pair count is at most 2p, so the affected-base-rank
sums take linear additional work. A base singleton column can stay in the
literal graph and make the test reject an otherwise easy instance; the
claim explicitly permits this conservative choice. General propagation,
elimination or redundancy recognition is not included.

The offline graph algorithm is classical and also appears in frozen AF1.
I checked its proof independently and implemented it in the scratch checker;
I did not inherit a mathematical pass from that concurrent package.

## CL4: local validation, source validity and costs

One initial full scan evaluates every original-x RHS contribution and the
original-x/objective constant at xbar, every product fiber, every row/bound
at zbar, Vbar and b_c, and the component and label indexes. H includes raw
listed entries, constant rows and original-coordinate data, so no missing
n-, row- or zero-entry scan is hidden. Ungrouped coefficient positions need
the charged sorting step. Acquisition of the model/primal, producing a
certified lower bound for this relaxation and validating its certificate
are additional; numeric status strings do not replace them.

Subsequent queries use the same xbar. A conditioned RHS remains exactly
the cached rational value even when its original row had many original-x
coefficients or shared original labels. Selected original bounds change
the comparison-box envelopes, not these fixed-input RHS values. Only touched
product constants must now be substituted. For an affected component, scanning
all its cached rows/bounds/objective fields checks the returned vector,
remaining fibers, fixed graph equalities and new constants in O(H_c) work.
No row connects it to an unaffected component. Those components use exactly
the already validated data and native coordinates. The original-x-only
tests also remain identical. This is a valid compositional full-witness
validation proof; there is no uncharged original-row validation per query.

It requires truly immutable data, baseline and patch records, together with
their common version identity. Detecting arbitrary out-of-band model mutation
by rereading all data would cost H; the theorem avoids that issue by its
explicit freeze/invalidate contract. A new model, primal, box-conditioned
cache or lower certificate is not silently interchangeable with the old one.
Persistent consequences of the old certificate are distinct from using its
cache as if it had been built on new native data.

Reading I(i), visiting J_i, substituting/validating affected data and writing
the local coordinates costs `O(1+|I(i)|+h_i)`. Add every actual producer T_ci,
local lower-certificate production/check, and structural preprocessing.
Even with supplied local feasible points, optimal lower bounds are not free.
For a recognized residual, FC1's explicit-list contract gives
`O(H_c^2 log(2+H_c))` rational operations and O(H_c^2) stored rational fields,
including reconstruction; constants/reinsertion/validation are charged in
h_i. The FM bound is an explicitly conditional alternative with all of its
representation, reconstruction and arithmetic premises retained. No cyclic
affected component is promised a forest solve. Arbitrary repairs are allowed
with their real costs.

Summing touched products costs at most 2p. A component is visited d_c times,
so total assembly is `O(d+p+sum_c d_c H_c)`. If H_c<=h for every touched
component, then `sum_c d_c H_c<=h sum_c d_c<=2ph`. A single large shared
component can make the sum quadratic; there is no general near-linear numeric
theorem. One immutable original xbar and native lift plus per-action patches
have the claimed sharing semantics. Explicitly emitting d full lift vectors
requires d(p+r) coordinate fields, even if patches are empty; explicitly
emitting their original x coordinates adds dn fields. Patch storage also
includes patch indices and action/version identity, and the total numeric
storage must include whatever supplied local certificates are retained.

RHS substitutions use fixed-depth products and finite sums of explicit
rationals. Denominator/numerator lengths grow by sums of input lengths,
not by an unrestricted arithmetic circuit. Their total encoding is polynomial
in the full encoded model/native/lower-certificate data. Local points and
lower certificates have their own charged lengths. Exact arithmetic is
polynomial in operand length, not unit bit cost. FC2 supplies polynomial
local producer/traceback bit complexity; FM5 does so only conditionally on
its separate claim and discipline. None of this bounds indefinitely changing
boxes/certificates by the initial model length or proves strongly polynomial
or near-linear bit complexity.

## Examples and baseline interpretations

For N=5, nonnegative simplex inputs give each original pair row because
`x_(j+1)(x_j+x_(j+2))<=x_(j+1)(1-x_(j+1))<=1/4`.
At xbar=1/5, each product fiber is [0,1/5]. Summing all five lifted pair
rows yields `sum w<=5/8`, and w=1/8 attains it. This upper bound on the
sum holds throughout the full LP, not just the fixed-input fiber, so its
objective minimum is -5/8. The simplex row is a checked constant after
conditioning and does not join the product-side cycles.

Selecting one input forces exactly its two incident products to 1/25.
The remaining three free products have bounds 1/5, two path pair rows,
and weaker end bounds 21/100. Half of each path row plus half of each
endpoint upper bound gives `u+t+z<=9/20`; `(1/5,1/20,1/5)` attains it.
Including the forced products gives total 53/100 and slice objective
-53/100. The forced-forced constant row is also satisfied. Independent
exact five-variable vertex enumeration in my checker recovered both values.

For the original optimum, maximize the edge-product sum on the whole
simplex and choose a maximizer with minimum positive support. If two
positive coordinates are nonadjacent, transferring their fixed total mass
makes the objective affine in the transfer, since their mutual product is
absent. One endpoint does not decrease it and removes a positive coordinate.
This contradicts minimal support. Thus the support is a clique, of size
at most two on the chordless five-cycle. Its edge sum is at most 1/4.
Equal half-masses on one edge attain this and satisfy every valid side row.
This proves the original minimum -1/4 and supplies the incumbent cutoff.
It is the classical clique/simplex proof, not an appeal to an unchecked AF
citation or a new optimization result.

Disjoint blocks add their full LP and original minima. With gamma=0 and
one affected block, `W=Vbest=-5r/8+19/200`, so the best-T5 all-future
ceiling is 19/200. The initial cutoff gap is `3r/8`; their ratio is
`19/(75r)`. The base rank is r, global residual rank r-1, and affected
base rank one, so rho=0. For r>=2 every global residual still has a cycle.
Only one constant-size block is optimized; unchanged cyclic blocks keep
their optimal native values. There are 5r singleton queries and constant
component sizes, so numeric producer/patch work is linear in r, plus
the shared recognition cost. Explicitly copying a size-Theta(r) system
for every query writes Theta(r^2) fields. This last comparison is only
against that prescribed copying/output behavior. Component-aware LP
decomposition can use the same sharing, and global clique reasoning solves
the original toy outright. No broad runtime or all-algorithm lower bound
follows. The LOCAL-AUDIT qualifications are correct.

CL-X2 uses actual feasible model points. Untouched recourse z in [0,1]
with objective z, zbar=1, Lcert=0 and U=2 has gamma=1, empty J, W=1 and
best fixed-input value zero. Selected original inputs may be irrelevant.
For the local term, at x=t=0 the unit-box product fiber is exactly {0}.
The row w-z<=0 and z in [0,1] permit every proposed z=epsilon in [0,1],
while the minimum remains zero. The base native point w=z=0 is globally
optimal, giving gamma=0; ell=0 gives delta=epsilon and error epsilon.
Retaining the base singleton w in the literal graph makes the affected
component contain z, exactly as stipulated. Eliminating that singleton
would be a different chosen base graph. Both error terms are therefore
sharp for the stated construction; neither example forces a good algorithm
to choose the poor native point or poor local proposal.

## Local antecedents and value assessment

This is separate from the mathematical derivations above. No external links
in repository files were followed. These inspected local passages establish
attribution and distinctions, not publication-priority clearance.

| Local source / locator | Relevance |
|---|---|
| `paper-adaptive-obbt/sections/certificates.tex`: `eq:mccormick-gap`, `lem:reference-family`, `thm:protected`, `cor:objective-ceiling`, `prop:integer-rounding`, `sec:cert-cost`; `sections/foundations.tex`, `lem:order` and relaxation-sound update definitions | Signed product errors, lifted nesting, persistent primal ceilings, optimal-witness minimization, integer-retention and verification/discovery distinctions are already explicit. |
| `directions/objective-benefit/main.md`, setting, T1, T5 and C1; both `reviews/objective-benefit-{a,b}-r2.md`; `reviews/ACCEPTED.md`, objective-ceilings r2 entry | Existing exact fixed-input common-witness class, untouched-lift recourse, persistence and overlap obstruction. The separate objective-only sharpness paragraph now requires minimizing fibers and recourse; CL does not use that paragraph. |
| Frozen `reviews/inputs/action-induced-forests-r1/RESULTS.md`, AF0--AF5 | Same literal column-deletion model, classical all-singleton offline rank algorithm and N5 fixture. Its whole-residual criterion differs from CL's affected-component test. It is a concurrent candidate; none of its math status was inherited. |
| `paper-decomposition-aware/sections/recourse-convex.tex`, `def:cv-model`, `eq:cv-value` and the following conditional independence identity | Explicit conditional independent blocks, a sum of minima and attaining blockwise lifts. CL's factorization and summed local gaps are elementary applications, not a new separability principle. |
| `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R4 and R3a; `CLOSEOUT.md`, remaining research questions | Persistent upper ceilings, certified current lower bounds, cache/model scope, and the still-open cheap native discovery/net-saving question already occur locally. |
| `research-20260922/iterated-obbt/theory.md`, section 1/Lemma 1 and section 4b | Nested relaxation operators and direct-product monotonicity are antecedents; composite DAGs require additional premises and are properly excluded here. |
| Local primary `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`, section 3.2/Remark 5 | Nonoptimal cutoff-feasible primal points already support current-bound filtering; producing useful points costs work, and zero tightening can still yield useful LVBs. CL's objective ceiling does not bound all downstream value of an OBBT call. |
| Local primary `literature/papers/caprara2010-global-optimization-problems-and-domain/fulltext.md`, section 4's NRDR construction | Fixing a variable and reoptimizing a restricted relaxation is old. CL fixes all evaluation inputs and compares common lifts for selected box changes; it does not compute the actual iterated domain limit. The local extraction omits some displayed formulas, so no fine formula comparison rests on that OCR. |
| `directions/forest-cutoff/RESULTS.md`, FC1--FC2; `directions/fast-forest-messages/RESULTS.md`, FM5--FM6 and its stated model/complexity locators | Exact attaining forest optimization and explicit-list bit cost are existing oracle contracts; faster persistent costs remain conditional here. |
| `research-20261022-structural-oracles/theory/literature.md`, conditioning, two-way messages and caching sections; `research-20261026-decomposition/audit/prior-results.md`, opening scope | Additional local background already credits conditioning, factorization, repeated-query reuse and dependency-scoped caches. These source audits do not substitute for primary mathematics. |

The defensible increment is specific: optimize and validate only affected
side-row components, reuse any validated native point on all untouched
components including cyclic ones, certify its loss against the best full
T5 slice by one native gap plus affected bracket gaps, and recognize singleton
local forests by subtracting unchanged ranks. With exact native optimality,
no untouched minima are needed even for exact full-T5 optimality. This can
remove an actual structural obstruction in the frozen AF whole-graph criterion.

The subtraction identity and gap proof are short consequences of established
decomposition and primal/lower-bound arithmetic. The note supplies no evidence
that many useful native instances have small affected components, that native
gaps are small when screening matters, or that local lower/repair production
beats directional LPs and strong native alternatives. The toy family proves
scope and an explicit output comparison, not the requested broader practical
importance. Retain supporting-corollary status and the stated caveats; do not
count this as a demonstrated major cost-effective OBBT advance.

## Optional wording precision and required future scope

There is no required mathematical correction or unresolved counterexample.
Three small wording changes would make already stated premises harder to
misread:

- At line 121, write **“relaxation-sound future sequence”** to match the
  explicit T1/T5 contract; original-valid reductions can remove relaxed
  witnesses.
- At line 134, write **“certified slice infeasibility”** instead of
  “numerical slice emptiness,” distinguishing numeric feasibility from
  structural recognition without suggesting that a solver status is proof.
- At lines 253--255, use **Theta(d(p+r)) coordinate fields**, and Theta(dn)
  additional fields if xbar is explicitly repeated, when stating unavoidable
  full-vector write volume. The current O upper bounds and prose are correct,
  but Theta states the intended output lower bound directly.

These are low-severity clarifications, not substantive revisions. I applied
none to the frozen or live note. Every later substantive revision needs a
fresh pair of independent mathematical reviews. This report alone does not
complete the current pair or authorize promotion.

## Commands and verification evidence

All commands were run from the repository root. The exact checker commands
and read-only inspection record are in scratch `COMMANDS.md`. Only topic
checks were executed, and no CI result is claimed.

An inline `python3 -B` command read every manifest entry, computed SHA-256,
asserted all four matches and the brief's main hash, wrote
`checks/component-local-ceilings-b-r1/manifest-check.json`, then ran:

```
python3 -B research-20261026-bound-tightening/reviews/inputs/component-local-ceilings-r1/check_exact.py
```

Exit 0, saved in `frozen-checks.txt`: 2,400 rank/local-forest comparisons,
3,848 native-gap/bracket queries, 1,272 empty combinations, 3,688 disjoint
compositions, and 30 repeated-cycle identities plus the stated boundary
assertions. I read the producer checker. It is a finite fixture checker;
its graph test does not implement the offline algorithm and some sharp-gap
assertions are arithmetic only.

```
python3 -B research-20261026-bound-tightening/checks/component-local-ceilings-b-r1/independent_check.py > research-20261026-bound-tightening/checks/component-local-ceilings-b-r1/independent-results.json
```

Exit 0. This separate standard-library checker imports no producer. It
exhausts 21,952 three-variable/two-row graph and label patterns, checks
87,808 offline ranks and local flags against fresh adjacency-component
counts, visits 112,896 canonical placements, checks rollback restoration
and removed-isolate equivalence, and includes absent labels and d=0.
It tests 32 actual affine-fixed-input signed LP fixtures: square/shared
labels, arbitrary selected subsets, isolated recourse, nonoptimal native
points, slack lower bounds, equality rows, negative local objective shifts
and empty local slices. Results are 368 finite queries, 144 empty queries,
12 negative local shifts, 184 exact-native equalities, 392 cutoff accepts,
260 rejects, 84 unresolved cases, 9 disjoint compositions and 2,208 nested
signed-box fiber checks. Exact vertex enumeration yields 62 old and 11
repaired N5 vertices, recovering 5/8 and 53/100 product sums; 40 copy-family
identities and four feasible local-gap proposals also pass.

The graph universe is small and the numeric family deliberately affine-fixes
the original inputs so its conditional LP lower bound is also a valid full
current LP lower bound. These tests do not establish useful native component
prevalence, an asymptotic cost, general LP correctness, persistence for every
box or original N5 global optimality. Those claims receive the independent
proof review above. No FC/FM implementation was tested, and the faster FM
theorem remains outside this review's positive conclusions.

Read-only inspection used `pwd`, `rg --files`, targeted `rg -n`, `cat`,
`nl -ba`, `sed -n`, `wc -l`, directory listings, and a final scoped git
status. An initial repository-wide filename search was excessively broad;
some combined source outputs were truncated, and the relevant passages were
reread in bounded ranges. This was source inspection, not project-wide
verification. The final integrity check repeated all four hashes and checked
saved evidence/report contents. No other CL same-round review was read.
