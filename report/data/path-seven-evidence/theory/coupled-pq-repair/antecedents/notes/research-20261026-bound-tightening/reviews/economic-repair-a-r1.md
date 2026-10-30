# Economic repair: independent full review A, round 1

2026-10-26. Reviewer `/root/er_review_a`, independent of the author. This
is one full mathematical/factual review of the complete frozen ER package.
I did not read another current ER review or its scratch, edit the producer
or central ledgers, or delegate any work.

**Verdict: mathematical pass for ER0--ER7, every supporting claim and the
stated cost/output contracts. No required mathematical correction found.**
The pass is for the specified sufficient producer and its checked native
model. It does not establish publication priority, useful pass frequency,
an advantage over stronger primal/propagation baselines, or solver savings.
Two concrete stronger baselines for ER6 should be stated explicitly in the
parent's practical assessment; they are detailed below. They do not
contradict the frozen-current-box theorem or the displayed values.

## Version, independence and execution boundary

The target is the eight-file manifested package
`inputs/economic-repair-r1/`: all seven author files and the parent's
dependency record. I read the complete note, audit, verification and both
scripts. The large retained-rank JSON was decoded and checked in full,
rather than printed as evidence. All frozen hashes, all seven live
producer matches, the parser dependency and all 22 consulted-source hashes
matched initially and at final reconciliation. Exact records are in
`../checks/economic-repair-a-r1/{initial,final}-identities.json`.

| File | SHA-256 |
| --- | --- |
| RESULTS.md | `daf9bab9f45617827ccf29a653feb8af80569716f5e7233bba23423d1025ee0b` |
| LOCAL-AUDIT.md | `ab3da3c60bc566efb197939c629feb3e780529d3709e0a95e2a762f5b02e2ac9` |
| VERIFICATION.md | `3fada5df193ca339c828979119232adf39f353a0538c0a7afb0715ddf911c3f4` |
| check_exact.py | `9ebe67baa0a5aaa6df742bee2f12ca8c91fa65bbffd45a7c5d1556305e77ecc2` |
| check_retained_rank.py | `8eeece4fea3e30d2f39e7b056785f2fa4c81a71d2d84094e928b3f8f68938fd6` |
| retained-rank.json | `fe4f9c31e6cdf918c66402a97fde0704665c97b19512dc96ee311bba632677c2` |
| sources.sha256 | `c5effbc81e7ea42eae7483e666670c908d10b66908c2c8bf4e4104b190f64957` |
| dependencies.json | `a0c8b5251b45a05ba984d6cffad86de35a298af9af8d18d8bdc4d51c690c40ba` |

Root/topic AGENTS.md and PROGRAM.md were read. Writes are restricted to
this report and the owned check directory. No network, external source,
dependency installation, solver invocation/import, integration, child
agent, project-wide verification, or CI status/log inspection was used.
The static replay writes only its explicitly selected scratch output.

## Complete claim coverage

| Unit | Verdict | Independently checked obligations |
| --- | --- | --- |
| ER0 | Pass | Complete rectangular path/input roles; four-plane fibers; column mass and all fixed rows; source/terminal/capacity/RLT semantics; additional-row accounting; same-current-relaxation lower certificate; exact feasible baseline and acquisition charges; continuous/integrality boundary. |
| ER1 | Pass | Basis coordinates, both circuit formulas, normalized pivot coefficient, support at most rank+1, coloop equivalence, signs and potentially large coefficients, mass-only default, empty/rank-zero handling and dense factorization cost. |
| ER2 | Pass | Entire selected-row graph target; column/moment preservation; actual source-margin change without the row-margin premise; fiber/raw-row/objective/cutoff replay; smallest-box common witness; restricted persistence; UNCLASSIFIED versus infeasibility. |
| ER3 | Pass | Tau equivalence, optional rather than inferred row-margin identity, source/RLT and quality invariance under their stated premises, additive path potentials, nonseparable drift and full-signature limitation. |
| ER4 | Pass within its stated input contract | Complete raw/evaluation size; all sparse patch and reused-column visits; essential Psi term; native K/r/path expansion; streaming storage and handles; full reconstruction/replay/output costs; polynomial rational encoding rather than near-linear bit cost. |
| ER5 | Pass | Donors disjoint from selected rows, spanning representations, superposed selected targets, joint moment/source/economic conditions, combined fiber/row/cutoff audit, actual construction costs and no optimal-batch or arbitrary-union claim. |
| ER6 | Pass as a distinction example | Every displayed fiber/row/capacity/cutoff; exact root lower certificate and attainment; nonzero middle-q repair; original optimum and gap; restricted ceiling. Stronger primal/propagation baselines below materially limit its value interpretation. |
| ER7 | Pass | Five exact raw files, 69 pool maps, 713 source labels, 5,296 paths; complete coefficient signatures, ranks/basis/coloop records; dependency integrity and narrow null-circuit quantifier. No point, feasibility, prevalence or full-adapter inference. |
| All helpers, audit and checker claims | Pass within their expressly stated scope | Finite reference checks are not the complete sparse implementation or asymptotic proof. Classical nullspace, pooling and protection antecedents are credited; publication and strongest-engine questions remain open. |

## Mathematical assessment

For a nonbasis source, its basis expansion gives a null vector with its own
coefficient one. For a basis source b, a nonzero coefficient beta_bi in
some nonbasis column gives
`a_b = a_i/beta_bi - sum_(a!=b) beta_ai*a_a/beta_bi`.
This proves the displayed pivot-source formula and the same support bound.
If every such coefficient is zero, all other columns lie in the span of
the basis without b; deleting b lowers rank. Conversely a nonzero
coefficient reconstructs b. Thus circuit existence is exactly non-coloop
status, while bound-feasible circuit choice remains a different question.
The first signature component one enforces sum h=0. There is no hidden
convexity or nonnegative-donor premise.

The singleton correction has selected row error d and changes each donor
row by h_r*d. Column mass is invariant regardless of tau. Source--pool
margin changes are exactly h_r*tau; they cannot be omitted when tau is
nonzero. Preserved signature coordinates are invariant separately at each
outlet. Every omitted quality or generic raw row must receive its actual
delta; the acceptance test says so. The arbitrary affine objective changes
by exactly rho. This remains valid with negative/nonseparable path costs.

After all checks, fixing only the selected q in the comparison box forces
precisely that row's products. Other products retain their old fibers.
The proposed point therefore belongs to the smallest comparison box and,
by lifted nesting, to every containing box. A relaxation-sound bound update
retains its original projection. Induction proves the stated ceiling,
provided the other bounds, fixed rows, row family and permitted cutoffs
obey the contract. No source-feasible physical point, changed hull or new
cut is inferred from this partial graph witness.

Tau zero is exactly the stated pointwise row-margin condition. It implies
every modified source margin is unchanged, including donors. Full quality
signatures preserve quality rows. For separable path costs the source
term is proportional to tau and the outlet term to sum h, proving zero
drift. The residual-epsilon drift expression inherits tau zero; it is not
a formula for arbitrary failed-margin points. General ER2 still uses the
full objective delta in those cases.

In ER5, no selected source can be a donor for another selected source.
Consequently summing the patches leaves each selected row with exactly
its own error, rather than corrupting another target. Linear invariants
sum correctly. Bounds and nonpreserved rows do not compose from separate
PASS flags; their combined replay is essential and explicitly required.

The generic arithmetic bound keeps actual repeated donor-column incidence
work in Psi. The `(r+1)*p` patch count alone would not cover dense extra
rows. The native shortcut requires verified standard source-margin,
terminal-quality and RLT row identities; arbitrary further capacities or
affine combinations go through the generic audit. Computing the moment
change once per circuit and then multiplying it by each outlet error
gives the stated K/r expansion. For fixed K with mass-only circuits it is
linear in the declared explicit/expanded size, after acquisition.

An incremental pivot factorization can process a dense d-by-s signature
in O(d*s*r) rational operations, with basis-coordinate recovery fitting
that bound. The author checker is expressly not a claim to implement this
bound. Basis coordinates are ratios of minors; after denominator clearing,
the determinant expansion bounds their bits polynomially. Circuit ratios,
nonrecursive errors/patches and explicit row sums keep polynomial bits.
Neither the visit count nor arithmetic bound implies small bit constants,
good conditioning, cheap certificate acquisition or a solver-time gain.

## ER6: exact values and stronger baselines

Column mass and the two demand equations give
`v=13/5+b_A+b_B`. The weighted nonnegative McCormick slacks in the note
give `t_A-p-y_A+1` and `p-t_B`. Adding both terminal-quality slacks gives
`b_A+b_B-1/2`. Therefore `v>=31/10`, attained by the displayed root
point. This is a lower certificate for the declared current LP, not a
lower bound imported from nonlinear optimization.

The supplied suboptimal point and its patch satisfy all nine old fibers,
column sums, qualities, source/pool limits, capacity RLT and cutoff. The
middle-row error and normalized circuit produce exactly the displayed
table. Its value is 16/5 and selected-action ceiling 1/10. The endpoint
rows remain nonphysical on the A/B outlets.

For an original point of pool quality p, the two terminal inequalities
give the separate nonnegative bypass lower bounds in ER6.1. On
[1/4,3/4], their sum minus 2/3 has the stated nonnegative factored form;
outside that interval one summand is already at least 2/3. The p=0,1
cases need at least 3/4. The displayed original point attains total cost
49/15 and satisfies the source/RLT limits. Hence all three displayed
values, the 1/6 original/LP gap and the 1/10 ceiling are correct.

Two limitations deserve explicit practical treatment:

1. **The supplied exact root optimum is already a stronger singleton
   witness.** It has q_middle=0 and its entire middle path row is zero,
   hence already graph-exact for that selected original coordinate.
   Applying the same existing T5 argument to that displayed root primal
   and Lcert=31/10 gives a zero ceiling. No new repair or fixed-input
   optimization is needed once that root point is supplied. The repaired
   suboptimal point demonstrates a nonzero map, not an advantage over
   every available primal certificate for the example.
2. **The E equality permits immediate bound propagation.** Fixing the
   y_E box to [3/5,3/5] forces every E path to q_i*3/5. The supplied
   unpatched baseline violates these new fibers. The repaired witness
   and displayed root point have exact E products and survive that
   stronger representation. Thus the frozen-box theorem and original
   economic gap remain valid, but the particular nonzero repair input
   is not evidence of a need left by routine E-bound propagation.

The frozen text explicitly states the E affine equality, the cheap
one-dimensional original solution and that the T5 LP may do better. It
does not spell out these two stronger consequences. I recommend adding
them to the parent value assessment or agreed scope clarification before
using ER6 as evidence of practical advantage. They are not reasons to
reject the mathematically correct specified producer. They should receive
the other reviewer's independent check before being promoted as additional
supporting observations.

## Independent verification and retained ranks

The author checker replay passed all its recorded cases. Its static replay
reproduced the frozen retained-rank JSON byte-for-byte. Independent checks
then used a separate row-oriented rational rank routine and explicit
convex mixtures of original graph points, including narrowed boxes.
The author circuit/repair functions were the system under test; rank,
full raw-row evaluation, fresh McCormick evaluation and containment checks
were independently written. Results:

- 1,620 circuit/coloop columns;
- 698 repair queries, including 693 with nonzero tau;
- 2,792 raw affine-row delta checks with duplicates and cancellations;
- 518 fiber-valid repairs and 1,554 containing-box replays;
- 266 complete passes under the separately generated row/cutoff tests;
- the E-propagation and stronger supplied-root boundaries above.

For ER7, a separate standard-library XML decoder reconstructed every
product definition, pool simplex, source/outlet rectangle and quality-row
component directly from each raw file. It imports neither the author rank
routine nor the producer parser. It reconstructed every recorded signature
coefficient. Full column rank was independently certified by selecting a
full-rank minor modulo prime 1000000007, with every encountered denominator
invertible modulo that prime. A nonzero such minor proves full rank over
Q. All 69 pool matrices have rank equal to their number of sources;
therefore every column is a coloop. All stored rank/basis/coloop lists and
the total 713 labels/5,296 paths match. The selected modular minor rows
are retained in `independent-rank-results.json`.

Full stacked rank rules out a normalized null vector of that complete
coefficient matrix. It does not rule out a particular baseline-dependent
repair whose errors vanish at some outlets, cross-outlet cancellation,
slack-aware checks or cross-pool moves. ER7 states that quantifier correctly.
The records supply no point, fiber, generated-relaxation semantics, useful
pass frequency or prevalence estimate.

Actual commands from the repository root, all exit zero:

```sh
python3 -B research-20261026-bound-tightening/reviews/inputs/economic-repair-r1/check_exact.py > research-20261026-bound-tightening/checks/economic-repair-a-r1/author-replay.log
python3 -B research-20261026-bound-tightening/reviews/inputs/economic-repair-r1/check_retained_rank.py --repo-root /home/sgusev/repo/minlp-notes --output research-20261026-bound-tightening/checks/economic-repair-a-r1/recomputed-rank.json > research-20261026-bound-tightening/checks/economic-repair-a-r1/author-rank-replay.log
cmp research-20261026-bound-tightening/reviews/inputs/economic-repair-r1/retained-rank.json research-20261026-bound-tightening/checks/economic-repair-a-r1/recomputed-rank.json
python3 -B research-20261026-bound-tightening/checks/economic-repair-a-r1/independent_checks.py > research-20261026-bound-tightening/checks/economic-repair-a-r1/independent-checks.log
python3 -B research-20261026-bound-tightening/checks/economic-repair-a-r1/independent_rank.py > research-20261026-bound-tightening/checks/economic-repair-a-r1/independent-rank.log
python3 -B research-20261026-bound-tightening/checks/economic-repair-a-r1/check_identities.py
```

Initial/final identity checks use only the standard library. No production
frontend, fast sparse implementation, general parser, runtime asymptotic,
numerical tolerance or broad solver campaign is validated by these finite
checks. Several combined source reads were truncated; focused later reads
supplied the relevant passages, and no absence claim relies on truncation.

## Prior results and research-value boundary

Directly checked T3/T4/T5 in `directions/objective-benefit/main.md` already
give affine equality recourse, raw bound/row/objective tests and the complete
best fixed-input common-witness LP. ER supplies a specific sparse proposal
family and explicitly pays to compile it. The older adaptive-OBBT protected
box, objective-ceiling and certificate-cost sections, the October 3
remaining-benefit R1--R4 setting, and the September iterated-OBBT setting
already distinguish nesting, persistence, acquisition and solving time.
Those principles remain antecedents.

Liberti--Pantelides (2006), Section 3.1, explicitly writes product residuals
u and the null system A*u=0, chooses pivot/nonpivot columns and derives
redundant product exactness. The next paragraph distinguishes nonlinear
equivalence from redundancy of the corresponding McCormick rows. This is
a close substantive antecedent, correctly credited in the package.
Alfaki--Haugland (2013), Sections 4.1--4.2, gives source proportions,
path flows, capacity/quality rows, column identities and capacity RLT.
Those inequalities do not imply the pointwise row-margin equality used
only in ER3. Audet et al. (2004), opening model and Section 2, already
describes feed/outlet economics and fixed-proportion LPs. Read-only
`instance.py:build_pq` confirms the retained source/outlet rows and both
standard additive and supplied nonseparable path objectives. The related
`spp.py` mapping shows why terminal coefficient signatures must be read
rather than inferred from a source-quality label.

The surviving contract can remove a supplied sparse repair map on the
declared class; it is neither a new nullspace principle nor exact economic
repair. Full quality neutrality has no nonzero compiled circuit in the
five selected raw matrices. The mass-only default avoids that obstruction
but needs actual fiber/slack/cost room, whose frequency is unmeasured.
Useful baseline/lower-certificate acquisition, donor choice, stronger fixed
or regenerated rows, and warm-started full repair remain substantial
practical questions. A positive proof review resolves none of them.

No blocking mathematical objection remains from this review. The parent
must reconcile a distinct second full review, exact versions and the
practical qualifications before describing the package as paired-reviewed.
