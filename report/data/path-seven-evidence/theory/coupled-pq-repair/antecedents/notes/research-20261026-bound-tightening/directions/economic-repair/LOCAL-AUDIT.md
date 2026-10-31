# Local source comparison and value boundary

2026-10-26. Repository sources only; no browser, external request, download,
installation, optimization or solver import was used. Relevant passages,
not every page of every cited source, were read. `sources.sha256` identifies
the exact retained files used. Local source absence is not priority proof.
All new mathematics and the retained-rank audit remain 0/2 independent
reviews. This is additional source evidence, not either required review.

The strongest comparisons are existing T3/T5 and retained nullspace/RRLT
work. Sparse donor corrections are not a new equality-repair principle.
The useful unresolved question was whether one can **construct** a small,
checked family of repairs for coupled PQ slices with real path costs,
rather than assume a supplied dense right inverse or a forest.

## Mandatory existing-result comparisons

- `paper-adaptive-obbt/sections/certificates.tex`, reference family and
  `lem:reference-family`, `thm:protected`, objective-ceiling and certificate-
  cost sections: fixed-point/containing-box witness persistence, scope and
  construction-versus-validation are antecedents. ER2 uses these facts.
  A persistent ceiling is not a guarantee of lower solver time or less
  valuable future dual information.
- `paper-adaptive-obbt/sections/constraints.tex`, Section
  `sec:repair-con`, `thm:repair-con` and `cor:repair-rate-con`: feasible
  repair and explicit objective-growth/distance constants are already
  developed. That theorem moves arbitrary relaxed inputs to original
  feasible points under uniform assumptions. ER2 instead keeps one
  original projection fixed and constructs a potentially nonphysical
  partial-graph lift; no original-distance or contraction claim is added.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R4 and
  opening distinction between current filtering and all-future certificates:
  lifted monotonicity and protected-box bounds are existing theory. They
  do not establish a cheap PQ point/repair acquisition method.
- `research-20260922/iterated-obbt/theory.md`, Section1, OBBT operator and
  Lemma1: rebuilding, monotonicity, retained feasible points and persistent
  stalls are existing tools. ER2 does not recount them as a discovery.
- `directions/objective-benefit/main.md`, T3 equations(7)--(9), T4
  equations(10), T5 Section7 and cost Section10: this is the closest local
  mathematical baseline. Given any sparse correction, explicit equality,
  bound, row and objective auditing already validates it. The full T5 LP
  optimizes the fixed-input witness class and can dominate this producer.
  ER1/ER2 construct one concrete sparse map from native source moments;
  ER4 pays for its discovery, actual reused-column work and expanded data.
  This is narrower than a new general repair or witness theorem.
- `directions/component-local-ceilings/RESULTS.md`, CL1--CL2: native-gap
  quality control and component patch composition are already available.
  ER2 need not decompose the coupled row graph and may alter paths within
  a cyclic, globally coupled quality system. It does not improve CL's
  optimality quality guarantee or claim exact T5 minimization.
- `directions/star-local-actions/RESULTS.md`, SA0 and action/witness scope,
  and `directions/cost-aware-star-batching/RESULTS.md`, CB0/CB1: their
  respective constant-objective and economic forest contracts have shape
  and topology assumptions. ER2 retains actual PQ quality/source rows;
  its graph can be cyclic, but acceptance is sufficient and based on a
  particular explicit sparse repair rather than a complete oracle.
- `directions/native-model-bridge/RESULTS.md`, NB1--NB3, and
  `audit/native-structure-fit/RESULTS.md`, SF3--SF5: P concentration-quality
  flow repair does not imply an adapter for the PQ projection. ER0 declares
  W as path lifts and q/y/b as originals. It keeps source/quality economic
  recourse and permits arbitrary path costs; it does not set every original
  OSiL W to a fixed value or assert P/PQ relaxation equivalence.

## Closest retained primary sources

**Liberti--Pantelides (2006), An exact reformulation algorithm for large
nonconvex NLPs involving bilinear terms.** Read
`literature/papers/liberti2006-an-exact-reformulation-algorithm-for/fulltext.md`,
Section3.1, manuscript pp7--8 / PDF pages7--8 (the extraction has page8
between the theorem statement and its nullspace proof). The proof writes
product residuals as `u_j=w_j-x_j*y`, obtains `A*u=0`, partitions pivot and
nonpivot columns and deduces exactness of all remaining products from a
suitable subset plus RRLT. Its next paragraph explicitly warns that exact
nonlinear equivalence need not imply redundancy of eliminated McCormick
relaxations. This is a close substantive antecedent for moment-null
corrections and basis selection. ER1's normalized one-column circuits
are elementary linear algebra in this same framework, not novel nullspace
machinery. ER2 imposes graph exactness for an action and checks an old
fiber/cost-compatible correction; it does not eliminate constraints from
or claim equivalence of the original relaxation.

**Alfaki--Haugland (2013), Strong formulations for the pooling problem.**
Read `literature/papers/alfaki2013-strong-formulations-for-the-pooling/fulltext.md`,
Section4.1--4.2, printed pp903--905 / retained PDF pages7--9, with particular
attention to source path flows, terminal mass/quality rows, redundant
capacity RLT and the McCormick relaxation. Sections5's opening STP
construction and Section3's one-pool hardness/fixed-quality discussion
were inspected for scope. PQ path/source/outlet margins and economics
are antecedents. The ordinary PQ source capacity RLT does not impose
`sum_j W_ij=q_i*sum_j y_j` at an arbitrary relaxed point; ER3 therefore
makes that equality an explicit point check, not a free premise. STP
has two product descriptions and falls outside ER0 unless separately
represented and audited.

**Audet et al. (2004), The pooling problem: alternate formulations and
solution methods.** Read
`literature/papers/audet2004-the-pooling-problem-alternate-formulations/fulltext.md`,
opening model description and Section2, particularly source/feed costs,
terminal revenues, physical balances and the flow/proportion split.
Standard source/outlet economic potentials and fixed-proportion LP
subproblems are old. ER3's zero drift for separable path costs is ordinary
margin cancellation. Optimizing a whole fixed-proportion LP remains a
strong baseline; ER2 only proposes an explicit checked alternative.

`literature/papers/dey2020-convexifications-of-rank-one-based/fulltext.md`
was searched for related rank-one/margin terminology. No absence or
priority conclusion is based on that bounded search. Stronger valid
rank-one/RLT/hull rows can invalidate this package's witness unless the
actual rows are explicitly replayed and the changing relaxation family
is itself covered. They are not an optional omitted baseline.

## Retained code and exact structural evidence

- `research-20260922/pooling-multiattribute/code/instance.py`,
  `build_pq`, lines67--112 in the inspected source: source/pool capacity
  RLT, column mass, source usage, terminal quality and standard separable
  or supplied nonseparable `cpath` economics. This source was read as text,
  never imported; it creates a Gurobi environment at import.
- `research-20260922/pooling-multiattribute/code/spp.py`, source/product/
  terminal mapping and `gamma`, especially lines93--140: retained raw
  path costs need not be assumed separable; all native qualities cannot
  be inferred from a filename or count of rows.
- `audit/native-structure-fit/check_structure.py`, exact decoder `read`,
  product map `path_definitions` and `pq_physical`: reused read-only by the
  rank checker. The dependencies have no solver calls. Bytecode writes
  are suppressed. The explicit maps plus fresh coefficient reads, not
  historical status strings, establish the rank-audit input.
- `audit/native-structure-fit/RESULTS.md`, SF1/SF2/SF4/SF7: the five chosen
  PQ files are a deliberately bounded selected set, not independent
  evidence of model prevalence, point feasibility or useful pass frequency.

ER7's new exact rank computation gives 0 noncoloop columns in all69
selected pools and all713 selected source-proportion labels. It rules out
normalized null circuits for the complete stacked coefficient signature.
It does not rule out baseline-dependent neutral repairs with zero error
at some outlets or specific cancellations; their quantifiers differ. This is a reason to prefer the slack-aware default or another
representation, not evidence that the exact-neutral case is broadly useful.
The complete general affine T5 LP and the complementary whole-pool proposal
producer remain stronger alternatives to this particular sparse family.

## Practical conclusion, still provisional

The strongest useful claim is inexpensive, explicitly checked **proposals**
with a counted sparse-native interface, not exact classification or better
lower bounds. The low-rank neutral subcase supplies a strict nonphysical
witness below every original feasible value in ER6, with a genuine economic
gap, but has no nonzero donor in the five selected retained coefficient
systems. Useful slacks may allow mass-only repairs; their frequency is
unknown. Good baseline acquisition, small certified gap, circuit choice,
fiber room, extra hull rows and native decoding remain substantive inputs.
No solver integration, campaign, numerical-tolerance analysis, search-tree
improvement or net speedup has been performed or claimed.
