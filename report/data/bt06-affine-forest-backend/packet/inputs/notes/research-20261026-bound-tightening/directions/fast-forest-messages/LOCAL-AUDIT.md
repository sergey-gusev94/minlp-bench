# Bounded local antecedent audit

2026-10-26. Researcher/source comparison only. This is additional evidence
for FM0--FM6, not either independent mathematical review. No network or
external lookup was used. The review requirement applies to all candidate
results, supporting examples, and costs. No publication priority is claimed.

## Closest exact predecessor

Read the full concurrent draft
`research-20261026-bound-tightening/directions/forest-cutoff/RESULTS.md`,
FC0--FC5, including model, arithmetic bound, geometric bit proof,
reconstruction, cutoff reduction, all-cutoff construction, and size examples.
Read its exact checker, including scalar operations, forest recursion,
vertex enumeration, and boundary tests.

FC0 already gives addition, signed contribution scaling, convolution by
sorted slopes, and prefix minima. FC1 already gives the exact forest
minimum and primal lift, with quadratic explicit-list storage. FC2 already
uses projected LP polygons and determinant bounds for rational encoding.
FC3 already removes the dense cutoff from the graph and uses the attained
minimum. FC4's reservoir filtration and FC5's examples are not contributions
of this direction. This note's candidate contribution relative to that
draft is an implementation and full reconstruction cost bound using
persistent implicit sequences, with the weight argument and actual tag
accounting supplied explicitly.

Observed source hashes at the time of comparison:

```
forest-cutoff/RESULTS.md
00b74d544222b17f404da90feafb7bd5957e6359dc95620c7ac821f5abfb7b38
forest-cutoff/check_exact.py
a4f87f7d6ef770e8b774c81947fc8e8ad244d882120e1d537479c98314281378
```

The checker reads the sibling checker at runtime with `runpy.run_path`.
It uses `pl`, `convolve`, `add_messages`, `forest_min`, and `vertex_min`
as references without executing that file's main suite or writing bytecode.
The source hash therefore matters for reproducibility. Nothing in the
sibling directory was edited by this researcher.

## Primary full texts inspected

`literature/papers/gardiner2010-convex-hull-algorithms-for-piecewise/fulltext.md`:
read the retained full text. Introduction: full-graph convex computation,
addition, scalar multiplication, conjugacy, PLQ/GPH algorithms. §3:
quadratic-time composition from explicit operators. §4, Proposition 4.3:
linear-time convex envelope on one PLQ list, with a counting proof for
added/removed/split pieces. §6: higher-dimensional overlay limits and
nonconvex inf-convolution questions. This establishes strong antecedents
for the scalar operations and output-sensitive list reasoning; it is not
a theorem about total persistent forest-message cost.

```
SHA256 6265cefb767b530ee64c83e11769b8a0fd7e5a50441073f74de302860587a974
```

`literature/papers/moallemi2010-convergence-of-min-sum-message/fulltext.md`:
read the retained artifact, with attention to §1, §§2--4, and §5's
implementation discussion. The text is dated **28 May 2007**. Its title is
*Convergence of the Min-Sum Algorithm for Convex Optimization*. Its primary
theorems concern smooth, coercive, strictly convex unary factors and
diagonal-dominance convergence; its hypergraph extension is in §3. §5
uses quadratic or sampled PL approximations rather than proving the exact
persistent implementation here. Continuous-function representation is an
explicit practical issue there. Do not silently identify this retained
artifact with a later journal version based on its directory name.

```
SHA256 6e9d9baf11a491977ec214cb9033d4fff23f63a8768b0405a36a51930790be6c
```

`literature/papers/faltings1994-arc-consistency-for-continuous-variables/fulltext.md`:
inspected the tree result in §3, Theorem 3.2, its two-pass proof, and the
discussion of the higher-arity limitation. Continuous upward/downward tree
consistency and finite termination are antecedents. General high-arity
regions there do not reduce automatically to scalar resources; this note's
affine-row assumption does that work.

Also inspected the introduction and elimination/data-structure discussion
of `literature/papers/hochbaum1994-simple-and-fast-algorithms-for/fulltext.md`.
It treats two-variable inequalities, envelope maintenance, and
Fourier--Motzkin feasibility, with different graph and objective premises.
It reinforces that efficient PL envelope maintenance is classical; it is
not used as a theorem interface in the new proof.

## Current continuous-message and OBBT work

Inspected these current local sources and their relevant statements:

- `research-20261026-decomposition/audit/prior-results.md`, especially
  the convex-recourse comparison and unresolved-message discussion.
- `paper-decomposition-aware/sections/recourse-convex.tex`, convex private
  polytope model and finite response certificates; and `sections/limits.tex`,
  exact-message growth and tree-TV antecedents.
- `research-20261026-decomposition/directions/relative-message-errors.md`,
  introduction, oracle contract, and distinction between relative errors
  and attaining absolute conditional values.
- `research-20261026-decomposition/directions/decomposable-penalties.md`,
  model and source comparison: interface penalties and unknown-oracle
  calibration are different contracts.
- `research-20261022-structural-oracles/theory/literature.md`, bucket
  elimination, two-way messages, caching, and conditioning. These already
  credit classical min-sum and reuse principles.
- `paper-adaptive-obbt/sections/certificates.tex`, protection,
  fixed-box certificates, and discovery versus checking; and
  `sections/cutoff.tex`, face and box expiry thresholds.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`,
  relaxation isotonicity, witness protection, and certificate-cost scope.
- `research-20260922/iterated-obbt/theory.md`, model, monotonicity, and
  the distinction between Jacobi and sequential tightening.

These sources already establish the protection/cutoff motivation and the
importance of counting actual oracle work. This direction supplies an
exact continuous affine subclass; it does not settle their general
nonconvex continuous-message or global-optimization questions.

The decomposition manuscript cites Kolmogorov--Pock--Rolinek,
*Total Variation on a Tree*, SIAM J. Imaging Sciences 9(2), 605--636 (2016),
DOI 10.1137/15M1010257, and Kuric--Ahmetspahic--Pock (2024).
The bibliography and manuscript discussion were inspected. Filename
searches in the local literature and named decomposition directories did
not locate their matching primary full texts. Therefore no detailed theorem
comparison with these especially relevant algorithms is claimed. A review
with access to already-retained exact primary material elsewhere may
identify an antecedent that narrows novelty further.

## Bounded searches and their limits

The completed parent source-only audit in
`../../audit/fast-forest-antecedents.md` also located
`research-20260922/ridge-envelopes/code/bruteforce.py`, class
`MinkowskiSeparator`, lines 55--92. The parent read that code directly:
it sorts explicit resource edges by slope and provides value and allocation
queries using floating point. Resource slope merging and allocation recovery
therefore have a direct earlier local implementation. It does not give the
exact rational total forest/persistent-node bound claimed here. That audit
also failed to locate a matching retained tree-TV primary text in its bounded
search; the access/comparison gap remains material. The audit is not a
mathematical review and establishes no publication priority.

Used `rg --files`, `rg -n`, and `sed` to locate and inspect the above named
current sources, keeping later searches out of snapshot/review copies.
An initial repository-wide filename discovery was overbroad and truncated;
it was not treated as an exhaustive source audit.

Searched the current decomposition directions, structural-oracle theory,
and decomposition manuscript sections for persistent slope/message,
small-to-large, and logarithmic-squared constructions. No matching exact
construction was identified in those current sources.

Also ran this local full-text search:

```
rg -l -i 'slope.?trick|small.to.large|meldable|persistent.{0,35}(convex|slope|message)|(convex|slope).{0,35}persistent' literature/papers -g fulltext.md
```

It returned three files: Haugland 2015 pooling, Zhou 2025 water networks,
and Schweidtmann 2021 process optimization. The matched contexts were
ordinary “small to large” instance sizes or persistent homology, not the
proposed data structure. Their matched contexts were inspected with
`rg -n -i -C 1` before dismissing these as incidental hits.

Keyword and filename searches can miss algorithms expressed in different
language. Even a complete negative search in this repository would not
establish publication novelty. The defensible novelty status remains
**unresolved**. Balanced sequence trees, slope representations, lazy
updates, persistence, and small-to-large accounting are standard tools.
What is offered for independent mathematical review is the full scoped
composition, attaining reconstruction, and cost/bit contract.
