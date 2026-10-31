# Tracking-resource weighted amendment: independent review B, r2

2026-10-27 UTC. **ACCEPT all new TR-U/TR-B mathematics and every affected
scope statement in the unchanged current source. No required repair
remains.** This is the same independent reviewer B's complete amendment
review, paired with [r1](tracking-resource-fptas-b-r1.md). It supplies no
additional independent reviewer or vote beyond that review stream. Root
and source/support authors are coauthors; scouts, helpers and diagnostics
supply no review votes.

## Exact source, amendment and coverage

I read all 968 lines of
[tracking-resource-fptas.md](../directions/tracking-resource-fptas.md),
SHA256 `7ab386687dfb2d95e54c4974d780b444cd52894341d8a3883a020df77de57426`,
in complete ranges 1–165, 166–330, 331–500, 501–665, 666–825 and
826–968. I read the complete literal 526-line diff in ranges 1–180,
181–360 and 361–526, and the complete proposal README/map, source
manifest and relevant saved provenance. I read no other r2 report before
freezing my own report. No source or author artifact changed during r2.

[First receipts](../checks/tracking_resource_fptas_b/amendment/initial-inputs.json)
captured the exact current source and parent/proposal metadata before
their first r2 read. The
[complete input capture](../checks/tracking_resource_fptas_b/amendment/initial-package-bindings.json)
matched all 45 manifest identities before the new mathematical read.
The diff SHA is
`61f7bbbc52faffd31000af9af6cb9f0f2411812cf5148cfcc3767d72cbbe599e`;
the manifest SHA is
`5c519b0717617d1deb3ead21042bde6e185528a310ea1100ca6d028b4b868fcc`.

New inline comparisons reconstructed all eight single-match prose edits,
matched the complete diff and confirmed all 19 original core code blocks
unchanged. The 375-line addendum is byte-for-byte the current Section 11
suffix; its mathematics was read completely as that suffix. R1 remains
bound to its original `920a...` source and unchanged artifacts. No old
validator was run against changed live text. The proposal's earlier
unapplied status records remain honest historical receipts after the
parent's explicit application; they were not silently rewritten.

| Complete scope | Finding |
| --- | --- |
| TR-U1–TR-U3 | Weighted input, exact feasibility, zero/LB/guesses, automatic actual-condition import and original support QP/Farkas are valid |
| TR-U4–TR-U6 | Same-support weighted rounddown, original nonnegative factor ceilings and complete capped resource dominance are valid |
| TR-U7–TR-U9 | Empty-cap/global lowers, both minimum branches, original-relative ratio, full rational work/output/replay are valid |
| TR-B1–TR-B3 | Padding, positive native rows, all-dispatch cost gap, deterministic no-FPTAS and binary costs are valid |
| Every changed and unnumbered claim | Opening/output, graph/resource representation, equality example, source/evidence and scope limits remain accurate |

## Weighted input, scales and exact original support optimization

TR-U uses the original K and native physical coordinates. It does not
rescale variables by d_i and then assume the original bands or condition
survive. The automatic rational inverse-norm construction from TR4
therefore applies unchanged, including `kappa<=n kappa_2(K)` and paid
elimination/bit work. Weighted resource and capacity bits enter I_U.
The optional checked spectral pair retains its stated paid ratio.

Positivity of d and native nonnegativity prove exact original infeasibility
when b<0. All-off is feasible when b>=0, and is forced when b=0. The n=0
and zero-C0 branches are correct. Otherwise positive fees give the stated
positive LB and original UB=C0. Exact doubling has polynomially many
guesses in the evaluated rational heights. One good guess exists without
any exact global value oracle. Local tau_U and M_U do not change the unit
theorem's constants or equality phase.

Unary rejection and strict heavy-edge tests depend only on objective
costs. They exclude no point costing at most U under the weighted row.
Threshold equalities remain eligible, only labels propagate, and the
ambiguous-component Rayleigh/all-node derivative argument remains valid
at forced vertices and arbitrary targets. No heavy edge merges amplitudes
or adds a nonlocal objective scope.

A surviving unique support is feasible exactly when its **weighted**
lower endpoint sum D_T is at most b. The resulting QP includes the actual
d_T row, all original native bounds, off-incident diagonal penalties,
tracking constants and fees. It is compact, rational and strictly convex.
The paid KTK/LP production and rational KKT argument apply to these actual
coefficients, including degeneracy at b=D_T, redundant active rows and
nonunique multipliers. The quadratic lower identity has the correct sign.

For b<D_T, multiplying each native lower row by d_i and adding the
resource row cancels every coordinate and leaves `0<=b-D_T<0`.
Empty support is handled directly. These are restricted-support outputs;
they do not contradict original all-off feasibility. `min(U,v)` or U
bounds all original points by the cheap-support/high-cost split.

## Cost indices and minimum exact resource

Downward physical gridding preserves the native on band and the same
support. Positive d preserves the actual weighted upper inequality.
The displacement and full-box gradient bound give TR-U4, with no
denominator-driven physical mesh, shifted phase or equality recovery.

Each ceiling is applied to a **whole nonnegative original unary or pair
factor**, not to signed monomials of its expansion. Thus all indices are
nonnegative and TR-U6 holds, including zero factors and integer ceiling
ties. Combining physical and cost rounding gives an accepted cheap-point
image within Cmax. The cap is polynomial in m and inverse tolerance,
independent of the numerical resource coefficients. An excessive local
ceiling can be rejected without materializing that many states.

The resource table uses forgotten vertices only. I reconstructed all nice
node recurrences: introductions add nothing; forgetting charges a unary,
its actual resource summand and edges to remaining bag vertices; joins
convolve disjoint forgotten cost sets and add their exact resources.
No edge joins forgotten sets across children. Every pair is charged at
its first forgotten endpoint, every unary/resource once at its unique
highest disappearance. Repeated introductions below joins are harmless.
Bag–bag factors and bag resources remain uncharged until then.

For fixed physical bag values and rounded cost c, future feasible
extensions and future contributions are identical. Smaller forgotten
resource therefore dominates larger resource for one upper row, even
though their actual objective values may differ. The proof uses only
the rounded index's common upper surrogate for their actual costs.
Nonnegative cost indices justify every intermediate cap truncation.
Complete tables, including infinities and all root indices, are necessary
for the lower certificate and are explicitly required.

At the empty root, the least feasible cost index c* has an actual
original-feasible witnessing point. Its exact original value u is
evaluated separately and satisfies u<=sigma_U c*. The upper surrogate is
not substituted for that actual feasible upper.

## Whole-domain lower, both minimum branches and paid replay

Every beta_U covers high-cost points by U and cheap original points by
their surviving grid/QP comparison. A capped-empty grid implies no point
costs at most U; it does not certify original infeasibility. A feasible
root yields `sigma_U c*<=G(x,z)+2tau_U U` for every cheap point, proving
the global lower direction. Taking the maximum with zero preserves it.

At the good ambiguous guess, original feasibility gives
`OPT<=u<=sigma_U c*`, and rounding gives the displayed upper surrogate
bound. If the minimum in TR-U7 selects the corrected surrogate, its gap
to that surrogate is exactly 2tau_U U. If it selects U, the good-guess
bound gives `sigma_U c*-U<=2tau_U U`. Thus both routes give the stated
actual gap. The lower is at least `(1-4tau_U)OPT>0` and the ratio is at
most `4tau_U/(1-4tau_U)=epsilon/(2-epsilon)<=epsilon`.
Aggregation only improves the actual upper and global lower. A good
unique-support probe gives exact optimum. No original constant is removed.

Ordinary menu costs have common denominator Q M_U^2. Resource sums have
denominators dividing `M_U product D_i`, whose **bit length**, rather than
numerical value, is paid. Numerator heights charge all actual weight bits
and finite summation. Ceilings, comparisons to b, predecessor witnesses,
probe bounds and exact QP outputs retain polynomial height. Maxima across
probes do not multiply unrelated denominators.

TR-U9 pays every bag assignment, forgetting alternative, join convolution,
local factor/ceiling, exact resource operation and certificate entry for
every probe. Preprocessing and at most J_U QP/multiplier calls have their
separate polynomial bit cost. The checker regenerates all transitions,
infinity tags, least-index tests, original values, global lowers and final
ratio. This is a paid finite production/replay contract, without a supplied
continuous value profile or a trusted approximate-DP assertion.

## Equality counterexample and two-row boundary

The equality example is complete for the original continuous domain.
Both-on has resource at least three and empty support is infeasible;
the singleton equalities force outputs two or one. Hence the true optimum
is two. At cost index two, the smaller resource record discards its needed
resource-two point, and equality on compressed records returns cost five.
This invalidates that dominance rule for equality, without asserting an
impossibility theorem for all weighted-equality algorithms. Unit equality
and its separate exact phase argument remain unchanged.

TR-B pads m positive SUBSET SUM entries with m distinct indexed zeros.
Any successful original subset can be filled to k=m indices, and deleting
selected zeros proves the converse. Trivial target cases are handled
directly; no positive-source sign or complexity promise is lost.
The complementary rows have strictly positive integer weights and positive
capacities. All-off is feasible for every source instance. K=I, objective
bags have size one, and every original unary/fee term stays nonnegative.
Full physical row support is acknowledged separately from objective width.

For every real native dispatch the cost identity TR-B2 is exact. Lowering
on outputs to one weakly improves both original upper rows and the
objective. Adding those rows bounds total output by k, hence support size
by k. At size k all outputs are one, and the separate rows force the exact
padded sum B. This proves the YES/NO support equivalence and the gap one
half on **every** NO feasible point, not merely on sampled or rational
dispatches. The retained constant is N, and theta=3N/4.

At epsilon=1/(4N), a YES feasible approximation costs at most theta+3/16,
strictly below every NO output. Exact rational evaluation distinguishes
them. Construction and evaluation have polynomial binary cost; numerical
capacities may be large, while inverse epsilon is only 4N. The two rows
are genuinely nonproportional by the stated determinant. The conclusion
is the narrow deterministic no-FPTAS implication. It makes no strong-NP,
parameterized, PTAS-impossibility or multiple-unit-row claim and excludes
neither a pseudopolynomial capacity DP nor either one-row theorem.

## Sources, frozen diagnostics and distinct checks

I directly read all eight decisive exact primary extracts in the
[source-only support](../checks/tracking_resource_fptas_b/amendment/primary-support/source-support.md).
Actual Mittal pp.4–5,7 preserve capacity inside the paid exact-profit
oracle under their finite-objective/range assumptions. Actual Bokler
pp.1–6 preserve the first criterion with a paid RelaxedDualRestrict oracle
and strictly positive rational values/known encoding bounds. Actual Bai
pp.8–10 use minimum actual capacity for rounded utility. These strong
precedents are correctly credited; none is treated as a free native
continuous oracle. Actual Levi pp.2,7 support the imported positive-item,
positive-target SUBSET SUM convention and its Karp reference, without
importing Levi's different utility reduction.

I read all 327 historical weighted-scout lines, 270 two-row-scout lines
and 189 prior-audit lines, their diagnostic descriptions, current saved
support-QP results and proposal provenance. The
[evidence support](../checks/tracking_resource_fptas_b/amendment/evidence-support/evidence-support.md)
inspected all current and archival code without executing it. Its five-node
star weighted controls are finite DP-core/rounddown tests; the two-row
controls sample real dispatches; the new support diagnostic checks only
weighted QP/KKT/Farkas. Their saved counts and exclusions match their code.
The earlier two successful two-row runs and recorded author grammar drift
remain visible, without numerical or source history being rewritten.

The distinct independent command was:

`python3 -B research-20261026-decomposition/checks/tracking_resource_fptas_b/amendment/check_independent.py`

It passed on its first run: 32 chorded-cycle nice-tree fixtures with
344,960 complete cost entries, including 22,960 join entries; 128 exact
weighted root comparisons and 14 empty caps; 28 weighted QP certificates,
335 original KKT identities, eight Farkas contradictions and seven
degenerate lower corners; 573 padded source instances, 10,149 feasible
supports and 9,004 fractional samples; 81 ratio controls and the equality
compression example. Large resource denominators and 100-bit source
weights are included. These are finite exact contract fixtures, not a
general KTK producer, implementation of the full FPTAS or proof by sampling.

No current/archival author program or old validator was run. There was no
network, project-wide verification, CI inspection, shared edit or other
r2 report read. Explicit final receipts bind the current source/diff,
all new artifacts and unchanged earlier B packages. There was no required
mathematical repair or initial independent-check failure.

**Final verdict: ACCEPT all TR-U1–TR-U9, TR-B1–TR-B3 and every new or
affected claim at current SHA `7ab386...`, paired with unchanged r1.
Required repairs: none.** This completes reviewer B's amendment scope;
it is not an additional independent full-review vote.
