# Exact PLQ source attribution and application to the frozen path oracle

Author source addendum, 27 October 2026. **PROVISIONAL until two OTHER
whole-claim reviewers pass the frozen r1 together with this entire
addendum.** It changes no scientific file or seal in frozen r1.

The r1 scientific source is `../../note.md`, SHA-256
`b86cde9ec8d641b1ba74b6d74c452faf61e5d104bb82a7a92a849f295c401014`.
Its Theorems 1–2 retain exactly their stated conservative algebraic-operation,
polynomial-bit, rational-output, and memory bounds. No theorem, complexity
upgrade, algorithm implementation, or stronger query contract is added here.

The direct primary source for the EXACT univariate subroutine in r1
Sections 4 and 7 is Del Pia–Khajavirad, *Treewidth and the complexity of
box-constrained quadratic programs*, stored at
`literature/papers/pia2026-treewidth-and-the-complexity-of/`:

- Section 2.2, printed pp.5–6, defines the continuous piecewise-quadratic
  class Q with concave kinks, independently of its later tree application,
  and permits arbitrary nondegenerate compact intervals by affine rescaling.
- Section 2.4, Lemma 16, printed p.12, supplies fixed-depth radical sign
  comparisons with constant rational work.
- Lemma 17, printed pp.12–14, supplies the ordered original-contact list,
  its linear exact construction, and the bound of two nested square roots
  for temporary endpoints. This is the primary source for the original
  arc/carrier invariant described in r1 Section 7.
- Lemma 18, printed p.14, supplies the ordered value-function arcs in
  linear exact work, rational open polynomial coefficients, and fresh
  quadratic representations of price breakpoints.

Gardiner–Lucet (2010), `plq_coDirect` and Proposition 4.3, remains the
real-arithmetic convex-envelope scheme antecedent. Its real-arithmetic
stack bound alone should not be read as the source of the exact
no-degree-growth metadata theorem. Del Pia–Khajavirad explicitly credits
that scheme and supplies the exact contact representation needed here.
The elementary sign-comparison technique is also credited there as an
established ingredient. None of these local subroutines is claimed as a
new result of the path-pricing package.

## Complete match of the source hypotheses

Use r1 notation: for each retained middle vertex v and nonempty legal
endpoint set A, `f_v(t)=Q_vv t²-2m_v t-E_v(t)²`, where E_v is the maximum
of the zero line and the normalized endpoint lines. The source applies
to this function as follows.

1. **Nondegenerate rational compact interval.** R1 Lemma 1 computes a
   rational attained global minimizer t_v and restricts the function to
   [0,t_v]. Every retained middle vertex has Q_vv>0. The checked node cap
   Q_vv<=m_v implies m_v>0. The zero branch at t=m_v/Q_vv has value
   `-m_v²/Q_vv<0`, and f_v is no larger than that branch. Meanwhile
   f_v(0)=0: every positive-square endpoint has m_i>=Q_ii>0, so its line
   is negative at zero, and the zero line is active. Thus the attained
   global minimum is negative and every chosen minimizer t_v is strictly
   positive. The working interval cannot collapse to a point. Zero-square
   middle vertices were already excluded by r1 Section 2; no new case or
   algorithm step is required for them.

2. **Continuous PLQ with rational carriers.** R1 equations (6) and (10)
   show continuity and give rational coefficients on every open arc.
   Redundant knots and consecutive identical polynomials may be removed
   in one linear pass so that the arcs are maximal, as in the source's
   convention. Truncation at rational t_v creates only a rational endpoint.

3. **Quadratic representations of original knots.** Each nontrivial
   normalized-line intersection belongs to
   `Q(sqrt(Q_ii Q_jj))`. Zero-line switches and the compact domain endpoints
   are rational. Dividing a knot by nonzero rational t_v preserves this
   representation. Equal-slope and rational-square degeneracies remain
   handled by the r1 line-envelope rules.

4. **Concave kinks.** R1 equation (11) gives a downward derivative jump
   at every genuine positive-envelope switch. A zero-envelope switch is
   C1, so it is not a kink. All kinks therefore have the source's concave
   sign. Open arc curvatures are already nonnegative by the checked
   endpoint-edge PSD blocks. The source's optional replacement of a
   strictly concave arc by its chord is unnecessary here.

5. **Explicit rescaling and the nonzero coupling.** Put
   `phi_v(s)=f_v(t_v s)` for 0<=s<=1. Its arc coefficients are
   `(A t_v²,B t_v,C)` when the original coefficients are `(A,B,C)`.
   They are rational; the number of arcs is unchanged. Derivative jumps
   are multiplied by positive t_v, preserving their concavity. Apply
   source Lemma 17 to phi_v and source Lemma 18 with its coupling
   parameter equal to the nonzero rational t_v. For its price argument p,

       min_(0<=s<=1) [phi_v(s)+t_v p s]
           = min_(0<=t<=t_v) [f_v(t)+p t] = F_v(p).

   This is exactly r1 equation (12). Restrict the resulting ordered list
   to p>=0. Lemma 18 produces its list in decreasing price order for this
   positive coupling; reversing a list takes linear work. For a particular
   middle edge, r1 subsequently substitutes p=2Q_bd x. The case Q_bd=0
   remains the direct rational constant case in r1 Section 5 and does not
   call Lemma 18 with a zero coupling.

## Original supports, genuine recovery, and arithmetic scope

Use the source's envelope list rather than treating generated bridges
as fresh polynomial carriers. Each list item stores its ORIGINAL arc
index and contact interval; its carrier coefficients are obtained from
that original index. A failed update pops an original contact item and
its bridge. New candidates come from common tangencies of original
parabolas, tangencies from original breakpoint points, or lines through
original points. Even when a surviving contact interval has a generated
left boundary, an interior contact is a tangency to its original carrier,
not a fresh point from which another nested construction is started.
Every endpoint is therefore recomputed from the original arc and knot
data. Lemma 17 proves the bounded-depth invariant for this actual update,
not only for the final envelope. This directly supports the corresponding
primitive-support requirement in frozen r1 Section 7.

Lemma 18 reads original convex contact arcs into rational value-function
polynomials. Bridges, affine carriers and degenerate contact pieces
create price events. Each final price event separates two distinct
rational polynomial arcs, giving a rational defining equation of degree
at most two; the source selects its correct root and replaces temporary
nested records by the fresh quadratic representation. It also retains
the ordering needed in r1's per-middle-edge merge. At a bridge-price tie,
the path oracle must still select a genuine ORIGINAL contact endpoint,
as r1 requires, so that endpoint assignment and scale recovery correspond
to f_v rather than only to its convex envelope. Rescaling returns the
physical scale t=t_v s and preserves contact identities.

The source proves stronger local rational-operation accounting than the
conservative theorem statement in r1. This addendum does not promote a
new operation bound for the complete path separator, nor cubic bit time.
R1's global endpoint-role reduction, graph accounting, coloring,
distinctness, eligibility, and rational fixed-embedding recovery remain
separate arguments requiring both whole reviewers' coverage. The source
subroutine does not by itself prove those global results.

## Prior-result boundary and verification

The inspected paper's abstract, Introduction, Theorem 1 and Sections
2.1–2.4 concern optimization of a SUPPLIED rational box quadratic; its
forest result has O(n²) arithmetic work. The source's class-Q analysis is
a general exact local primitive used within that algorithm. Its later
problem statements concern other structural quadratic programs. Targeted
searches for copositivity, fan forms, moment queries, separation, and
embeddings, together with those passages, did not identify a theorem
pricing every canonical fan-path embedding and scale. Thus the exact
local primitive is prior work; the complete proposed all-path theorem
was not identified there. This repository-only comparison establishes
no external publication priority.

Direct extractions from the stored ORIGINAL PDF cover printed pp.5–6
and 12–14 beside this addendum. The primary PDF, Markdown, original-r1
seal, inspected audit report, and exact extraction hashes are pinned in
the new source manifest and seal. The eight original r1 seal entries
were checked for identity; no original file or checksum entry changed.
Only read-only source inspection and identity verification were needed:
the r1 mathematics and checker were unchanged, so no mathematical test
or discovery computation was rerun. Both whole reviewers must cover the
entire frozen r1 AND this entire addendum at the recorded hashes before
their review pair supports acceptance.
