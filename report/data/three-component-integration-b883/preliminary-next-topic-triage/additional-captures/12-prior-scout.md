# Local predecessor scout for supported-policy recourse

2026-10-27 UTC. Read-only repository source comparison, except for this
owned report. **This is not a mathematical review** and gives no review
credit to the proposed author result. All external links were left
unopened. The earlier lattice-slope scout and its sources were not edited.

The proposed exact-envelope reconstruction has a very close existing
repository theorem. The defensible target is the stronger count in
**proper exposed policies**, supported by an implemented exact pricing and
finite-bit tie-selection contract. Vertex checks, convex hull coverage,
normal-fan interiors, and objective perturbation are existing mechanisms.
This comparison does not establish worldwide priority.

## Closest repository result: already exact vertex-query reconstruction

[Interface geometry](../../directions/interface-geometry.md), Section 5,
Theorem 4, assumes a finite rational affine-policy dictionary and an exact
minimizing-policy oracle on a compact full-dimensional rational polytope.
It reconstructs the envelope by querying upper vertices of a hypograph
outer approximation. Exact agreement verifies a vertex; a strict failure
adds a policy excluding it. Convexity gives completeness when all outer
vertices are verified. Its query count is

`|vert Q| + K_out + V`,

where `K_out` counts distinct returned dictionary policies and `V` counts
vertices of the actual hypograph polytope. It also charges subsequent
convex core optimizations and gives a direct active-set enumeration cost
with fixed-dimensional rational systems. Section 3 explicitly observes
that exact common affine-policy agreement at simplex vertices implies
zero error throughout the simplex.

The precise gap is already stated in that note: a tie oracle may return
redundant dictionary policies, so the count is not solely in a minimal
facet/policy representation. The final future-work paragraph explicitly
asks for a minimal exposed-policy count under a realizable tie contract.
The new task therefore addresses a recorded unresolved refinement of an
existing exact method, rather than first discovering vertex-query
reconstruction. Replacing a hypograph vertex scan by vertices of known
policy cells should be compared at the level of the same geometric
certificate.

## Primary texts actually inspected

| Source and exact inspected passage | Established mechanism and scope | Consequence for the author task |
| --- | --- | --- |
| [Grötschel–Lovász–Schrijver, *Geometric Algorithms and Combinatorial Optimization*](../../../literature/papers/grotschel1988-geometric-algorithms-and-combinatorial-optimization/fulltext.md), physical p.193 = printed p.181, Lemma 6.5.1 and Remark 6.5.2 | A strong optimization oracle for a nonempty well-described polytope can produce a vertex in oracle-polynomial time. The remark explicitly replaces `c` by `c+(epsilon,epsilon^2,...,epsilon^n)` for sufficiently small positive rational `epsilon`, obtaining a unique optimum vertex that is still optimal for `c`. The next paragraph treats secondary optimization on the original optimal face via `c+epsilon c'`. | Exact unique exposed-point selection and lexicographic objective perturbation are classical. A new result must specify its quantitative perturbation bound and charge pricing/query bit lengths; it should not claim tie removal itself as an invention. A vertex of the coefficient polytope is not automatically a policy proper on the requested parameter region, so the region-preserving step needs its own proof. |
| [Scott–Geunes, *A Normal Fan Projection Algorithm for Low-Rank Optimization*](../../../literature/papers/geunes2025-a-normal-fan-projection-algorithm/fulltext.md), physical pp.2–3, 8–10; Section 4.3 and Theorem 3 on p.9 | The method samples interiors of cells in a supplied normal-fan refinement of a projection. Each interior direction has a unique projected optimum. Theorem 3 shows that **any** native optimizer for the pulled-back direction gives that same projected vertex, even if the native preimage is tied. Its construction needs a supplied edge-direction/hyperplane refinement and charges arrangement enumeration and linear optimization. | Passing from unique aggregate coefficients to any original feasible optimizer is an established projected-normal-fan mechanism. A pricing-only method may avoid the supplied global refinement; that distinction should be explicit. No general small-output claim follows merely from rank. |
| [Ferrez–Fukuda–Liebling, *Solving the Fixed Rank Convex Quadratic Maximization in Binary Variables by a Parallel Zonotope Construction Algorithm*](../../../literature/papers/liebling2005-solving-the-fixed-rank-convex/fulltext.md), physical pp.8–10; Theorem 4.1 and ray-shooting discussion | Theorem 4.1 gives LP-based reverse search for rational arrangement cells with time `O(n LP(n,d) |C|)` and input-polynomial space. Canonical interior points support the search. Ties when a ray hits several hyperplanes use standard symbolic perturbation. | Output-sensitive arrangement enumeration, canonical interior witnesses and symbolic tie perturbation are strong predecessors. Here the input arrangement is known, unlike a hidden policy dictionary accessible through pricing. Arithmetic realization of perturbations is still an obligation when claiming finite-bit costs. |
| [Fukuda, *From the Zonotope Construction to the Minkowski Addition of Convex Polytopes*](../../../literature/papers/fukuda2004-from-the-zonotope-construction-to/fulltext.md), physical pp.1–3, 8–10; Section 3, Lemmas 3.4–3.5 and Theorem 3.3 proof | Output-polynomial, input-space-polynomial reverse search is developed for Minkowski sums of explicitly given V-polytopes. Its local search solves LPs for canonical interior normals and uses adjacency oracles; the time is charged by output vertices and oracle work. The text distinguishes this from H-polytope facet enumeration. | Output-sensitive geometric policy/catalog algorithms are established and representation-sensitive. A general factor-coupled recourse pricing oracle differs from explicit independent summands; the new statement should identify this rather than claim a new general enumeration principle. |
| [Gritzmann–Sturmfels, *Minkowski Addition of Polytopes*](../../../literature/papers/gritzmann1993-minkowski-addition-of-polytopes-computational/fulltext.md), physical pp.13–14; Theorem 2.3.7, Proposition 2.3.9 and Corollary 2.3.10 | Normal-fan common refinements generate all sum vertices through uniquely maximizing directions; fixed-dimensional construction has polynomial binary complexity. The text separately discusses output-sensitive constructions and effects of redundant input presentations. | The geometric interpretation and fixed-dimensional bit-cost discipline are old. Independence of summands is material; bounded-width recourse interactions require their own pricing and recovery argument. |

The GLS book extraction omits some displayed equations in the proof of
Lemma 6.5.1. Remark 6.5.2's perturbation vector and its stated selection
property are legible and were inspected directly. This report cites that
specific passage rather than inventing a missing numerical epsilon bound.
The exact physical page markers above were checked against the local
files; printed page numbers were retained where helpful.

## Other local comparisons and coverage limits

- [Implicit branch coverage](../../directions/implicit-branch-coverage.md),
  Sections 1–3, already avoids joint product branch enumeration by local
  jet comparison arrangements and proves exact envelope coverage on
  closures, including ties. Its original feasible completion, Taylor
  remainder and exact convex-core master contracts remain predecessors.
- [Regional branch compression](../../directions/frontier/regional-branches.md),
  Sections 1–3, already turns complete affine-envelope coverage into
  quadratic pointwise lower/completion accuracy. A supported-policy
  construction can reduce the certificate search/list cost for a new
  native structure; it does not create a new Taylor bound.
- [Lattice-slope recourse](../../directions/lattice-slope-recourse.md),
  Sections 1–2 at the current author draft, pays a numerical aggregate
  slope range. A proper-policy-count theorem targets a different useful
  regime: few genuinely exposed policies despite a large lattice range.
  The lattice note is a separate candidate, not a reviewed premise.
- [Gajjar–Radhakrishnan](../../../literature/papers/gajjar2018-parametric-shortest-paths-in-planar/fulltext.md),
  physical pp.1–2, Theorem 1 and Section 1.1, shows large parametric
  shortest-path envelopes even with polynomial-bit integer coefficients.
  An output-sensitive bound remains consistent with large worst-case
  output; it is not a polynomial-input guarantee for all bounded-width or
  sparse recourse models.
- [Altschuler–Boix-Adserà](../../../literature/papers/altschuler2021-wasserstein-barycenters-can-be-computed/fulltext.md),
  physical pp.5–6, Section 2.3 and Theorem 6, restates exact vertex LP
  optimization from separation with polynomial dimension/coefficient-bit
  complexity. This is an inspectable primary-use source for the oracle
  discipline, rather than a theorem about enumerating every policy.

The local [Eichfelder–Stein–Warnow solver paper](../../../literature/papers/eichfelder2023-a-solver-for-multiobjective-mixed/fulltext.md)
cites Przybylski–Klamroth–Lacour's dichotomic multiobjective MILP search and
a Benson-type algorithm in its bibliography, references 40 and 37. Its
introduction discusses mixed-integer image-space cuts. The named
dichotomic and Benson originals were not located by this bounded scout
and were not theorem-audited. A metadata/bibliography lead supplies no
exact priority or assumption finding. Related local multiobjective papers
mostly concern approximate Pareto fronts or branch-and-bound, so no claim
of a complete supported-enumeration literature audit is justified.

## Obligations that remain for the proposed increment

For a count in proper affine policies rather than returned dictionary
members, distinguish identical affine functions from native assignments,
and distinguish full-dimensional relative exposure in the supplied
region from exposure only on its boundary. A perturbation that produces a
unique coefficient point outside the region does not alone prove the
required regional property. The quantitative step must keep a genuine
violation, remain inside the region's relative interior, avoid all
distinct hidden-policy equality hyperplanes, and use a bit bound derived
from the original encoded model rather than the unknown policy count.

The final certificate should have a complete vertex coverage argument
and replay exact pricing optimality, not only record sampled policies.
If the claim charges actual proper-policy count, every discovery must
add a new such policy and boundary-only or duplicate native optima must
not inflate that count. Exact bounded-width pricing, projection to a
region's affine hull, tree validation, feasible backtracking and the
master's global convex solves all retain their paid costs.

These are theorem-review obligations, not reviewed new results in this
source report.

## Targeted work actually performed

Read `AGENTS.md`; ran bounded `rg` and `rg --files` searches in live topic
sources, selected manuscripts/notes, literature topics and primary
`fulltext.md` files; used bounded `sed` reads for the passages identified
above. An inline standard-library Python scan checked source page markers.
No network, solvers, mathematical diagnostics, project-wide verification,
CI inspection or writes to other sources were used.
