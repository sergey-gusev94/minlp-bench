# Facet migration: independent reviewer B, round 1

**Verdict:** the mathematical claims in `directions/facet-migration/main.md`
are correct under their stated nesting, row-correspondence, and bounding
assumptions. I found no serious mathematical error. The cost statement needs
an explicit arithmetic-operation interpretation, and the supplied checker
does not directly cover several important extensions. These are minor
clarifications and verification gaps, not counterexamples to the theorem.

The contribution is an elementary quantitative corollary of existing
corrected-dual bounds and McCormick nesting. The candidate already says this
and credits its antecedents. This review does not establish publication
priority or a major new OBBT result.

I read the root `AGENTS.md`, this research directory's `AGENTS.md`, and
`PROGRAM.md`. I did not read reviewer A's report or rely on another review's
verdict. No earlier review finding is assumed. I used only repository sources,
ran narrow exact-arithmetic checks, and wrote only this report. I did not
browse, fetch, download, install dependencies, integrate a solver, run
project-wide checks, inspect CI, or create subagents.

Reviewed input SHA-256 values:

```text
main.md:
771546cb255c2dcc6f01797e54903e3528465e215a594151279cb6c53ca0d80f
check_exact.py:
247c5a5274c4aa34766acb4d4f6ade6f33bf4e8e853a9471bf0cf3774e22a90e
```

## Result-by-result assessment

The identifiers below are review coverage identifiers; the candidate does
not assign theorem numbers to every claim.

| Identifier and candidate location | Verdict | Reason or qualification |
| --- | --- | --- |
| B-LL, lines 35–36: LL identity and minimum | Pass | Direct expansion gives the stated expression; all variable-distance terms are nonnegative. The minimum is `d_i*d_j`. |
| B-UU, lines 37–38: UU identity and minimum | Pass | Direct expansion gives the stated expression. The minimum is `e_i*e_j`. |
| B-LU, lines 39–40, 45–47: LU identity and row orientation | Pass | The row `w-u_j*x_i-l_i*x_j <= -l_i*u_j` has the stated slack difference and minimum `d_i*e_j`. |
| B-UL, lines 41–42: UL identity and minimum | Pass | The minimum is `e_i*d_j`; both coefficients and signs agree with the upper-estimator row. |
| B-SHARP, lines 49–51: sharpness for independent factors | Pass | The new corners `(L_i,L_j)`, `(U_i,U_j)`, `(L_i,U_j)`, and `(U_i,L_j)` attain the respective minima. Their product lifts satisfy all four rows. |
| B-SQT, lines 53–54: square tangent aliases | Pass | After identifying the two factor columns, the LL difference is `2*d*(x-L)+d^2`; the UU difference is `2*e*(U-x)+e^2`. Both constants are sharp. |
| B-SQS, lines 54–64: duplicate secants and sharp gain | Pass | Both upper rows become `w-(l+u)*x <= -l*u`. Their slack difference is affine; its endpoint values are exactly `d*(u-l-d)` and `e*(u-l-e)`. |
| B-SUPPORT, lines 68–80, 96: corrected upper bound | Pass | Nonnegative row aggregation followed by rectangular residual maximization proves the formula. Bounds used for nonzero residual coordinates must contain the supplied relaxation. |
| B-MONO, lines 80–96: quantitative monotonicity | Pass | Pointwise Lagrangian domination on the new rectangle and nesting of the maximization domains prove (1). No optimality, active-set, or strict-complementarity premise is needed. |
| B-AUX0, lines 98–101: omission of balanced auxiliary columns | Pass | Unchanged auxiliary columns preserve their zero residual under a fixed exactly balanced multiplier vector. Original-factor quadratic lifts satisfy this premise. |
| B-AUXF, lines 103–107: auxiliary factors | Pass | The same facet identities apply to auxiliary factor coordinates with valid nested factor intervals. Changed auxiliary coefficients can create nonzero residuals and require bounds. |
| B-FROZEN, lines 111–127: same-multiplier frozen comparison | Pass | Exact balance of the old normals makes the frozen Lagrangian constant. Subtract the pointwise facet gains and maximize. This is not a comparison with an optimized frozen LP. |
| B-ROWS, lines 128–131: changing row sets | Pass | New valid rows may receive zero weight. A removed positive-weight row must remain independently valid if its inequality is retained in the certificate. |
| B-CACHE, line 138: finite minimum of cached bounds | Pass | For a fixed finite cache for the same objective, each constituent is monotone, so its minimum is monotone. Cache eviction or multiplier replacement is a separate operation. |
| B-COST, lines 135–141: sparse reevaluation and gain floor | Pass with clarification | The cost is a sparse arithmetic-operation count once bounds and row identities are supplied. It is not a bit-complexity or incremental-update theorem. Aggregate cancellation may improve on the individual minima. |
| B-BOUNDARY, lines 143–150: stopping, rates, and usefulness limits | Pass | Monotone upper certificates neither identify the exact support nor certify an exact-OBBT fixed point. The candidate correctly claims no contraction factor or search-time improvement. |

### Edge cases and validity domains

The four differences are independent of `w`, because corresponding rows
have the same coefficient on the product column. Their nonnegativity does
not require `w=x_i*x_j` or even McCormick feasibility. The graph lift is
needed only for the stated attainment argument. Additional coupling can
prevent a particular corner from being feasible in the full application;
the constants remain valid, but need not be sharp for that smaller set.

Endpoint signs do not enter the nonnegativity proof. Negative-only,
positive-only, crossing-zero, zero-endpoint, and singleton intervals are all
covered. Zero inward displacements give zero corresponding terms. There is
no division by a width, so zero old or new widths cause no exception.

For a square, let `t=U-L` and `W=u-l=d+t+e`. An equivalent expression is

```text
g_secant = d*e + t*min(d,e).
```

Thus it is at least `d*e`, strictly larger when `t>0` and both displacements
are positive, and equal to `d*e` on a singleton new interval. On a singleton
old interval every displacement and gain is zero. Duplicate secants must
be counted with the sum of their stored multipliers if an implementation
merges them; counting two inequalities with their respective weights is
already mathematically correct.

The box-row gains are `u_j-U_j` for `z_j<=u_j` and `L_j-l_j` for
`-z_j<=-l_j`. For a fixed affine cutoff `a^T*z+a0<=U`, the slack difference
is `U-U'`. These signs give the claimed nonnegative `gamma`.

The McCormick rows themselves are valid on the product graph: substituting
`w=x_i*x_j` makes their slacks products of nonnegative distances to the
appropriate endpoints. Fixed rows must be valid for the original feasible
set if the bounds are to preserve that set, and a cutoff must be admissible
for the solutions one intends to retain. The support theorem bounds the
supplied relaxation; it does not independently validate arbitrary fixed
rows or the choice of cutoff.

The proof still needs the factor coordinates inside the factor intervals
used to construct the facets, even if the aggregate residual on a factor
coordinate vanishes. Omitting a zero residual term from the support sum
does not remove that domain premise.

## Serious issues

None found in the candidate statements or proofs. In particular, I found
no missing residual correction: the candidate explicitly identifies that
formula as existing work and includes the correction throughout.

## Minor issues and requested clarifications

1. **State containment explicitly.** At lines 68–72, write that the supplied
   relaxation is contained in `Z(B)` and that each factor projection of
   `Z(B)` lies in its stated McCormick interval. The current wording calls
   these quantities bounds and is naturally read this way, but the explicit
   inclusion removes ambiguity. A bound valid only on the original graph
   cannot silently replace a bound needed over a larger relaxation unless
   that bound is also imposed or proved there.

2. **Specify the cost model.** A direct evaluation can be bounded by

   ```text
   O(|supp(pi)| + sum_{r in supp(pi)} nnz(a_r) + |J|),
   J = supp(c) union the supports of the weighted row normals.
   ```

   This counts arithmetic operations, including constant work per weighted
   row to form its right-hand side. It assumes current valid bounds and the
   correspondence of the rows are already available. For a cache, sum this
   work over its entries and include their comparison cost. Generating or
   validating auxiliary bounds, maintaining update incidence information,
   and rational bit growth are additional costs. The candidate's phrase
   “touched residual coordinates” should not imply an incremental algorithm
   that has not been specified; changes to coordinate bounds can change a
   support contribution even when that coordinate's residual is unchanged.

3. **Retain canonical row normalization.** The identities use the specific
   McCormick normalization in Section 2 and fixed box/cutoff normals. A
   box-dependent row rescaling requires a corresponding multiplier
   transformation; matching only a corner label is insufficient in such an
   implementation. This is already implicit in Section 2, not a failure of
   the present mathematical theorem.

4. **Extend the persistent checker narrowly.** The supplied checker is
   correct for what it checks, but does not directly assert the full four
   displayed identities. It checks their corner lower bounds and sharpness
   on one old rectangle. Its corrected-bound tests use two distinct factors;
   its square tests identify coordinates only for the facet-slack checks.
   It does not test frozen-row aggregation, fixed/cutoff/box row gains,
   auxiliary-factor chains, or merged-square corrected bounds. A few exact
   cases covering those claims would make the saved evidence match the
   theorem's scope. The independent checks below cover them in this review;
   I have not edited the candidate or its checker.

These changes need no alteration of the displayed theorem or square gain.
Any substantive mathematical extension still needs the required fresh
independent reviews.

## Adversarial checks and an optional stronger statement

The following are reviewer-created derivations and diagnostics, not alleged
earlier findings. If adopted as new candidate results, they need the same
independent review coverage as other results.

### Auxiliary-factor bounds are a real requirement

Let the coordinates be `(x,v,w)`, where `v` is an auxiliary factor, with old
intervals `x in [0,2]`, `v in [1,2]`, and product `w=x*v`. Use multiplier
`1/2` on the UU row `2*x+2*v-w<=4`, multiplier `1/2` on `w<=1`, and
multiplier `1` on `-v<=-1`. The old normals sum to the original-coordinate
objective `c=(1,0,0)`.

Rebuilding after `x in [0,1]` gives UU row `2*x+v-w<=2`. The aggregate
right-hand side is now `1/2`, and the residual is `(0,1/2,0)`. Ignoring the
auxiliary residual would give the false bound `x<=1/2`: the graph point
`(1,1,1)` satisfies all the new McCormick rows, the bounds, and the cutoff.
Using the valid upper bound `v<=2` gives the safe corrected bound `3/2`.
This verifies the necessity of the candidate's restriction; it does not
contradict B-AUX0, because that auxiliary column changes.

### Exact aggregate improvement over frozen rows

The candidate correctly calls its sum of individual minima a floor. A
stronger computable quantity follows without another LP. Under the
candidate's assumptions, for old and new row families define

```text
delta(z) = pi^T*((b_old-b_new) - (A_old-A_new)*z),
rho = min_{z in Z_new} delta(z).
```

Writing `delta(z)=k+v^T*z` gives

```text
rho = k + sum_j min(v_j*L_j, v_j*U_j).
```

The facet theorem implies `rho>=pi^T*gamma`. Since
`L_new(z)=L_old(z)-delta(z)`, it also proves

```text
G_new <= G_old-rho.
```

There is a further nonnegative term if one separately counts contraction
of the old residual's support domain. With `q_old=c-A_old^T*pi`, the same
argument gives

```text
G_new <= G_old-rho
         - (h_Z_old(q_old)-h_Z_new(q_old)),
```

where `h_Z` denotes rectangular support. The last support difference is
nonnegative by nesting. This is a direct algebraic strengthening, not a
new OBBT stopping certificate.

For the comparison in Section 4, let “old” mean the frozen normals with
the *updated* box/cutoff right-hand sides. Exact balance makes the old
Lagrangian constant, so the aggregate formula is an equality:

```text
G_new = D_frozen-rho_facet,
rho_facet = min_{z in Z_new} sum_{r a McCormick row}
                         pi_r*(s_frozen,r(z)-s_new,r(z)).
```

Box/cutoff rows cancel in this comparison. This explains exactly how
aggregate cancellation can improve on the sum of the rowwise minima.

For example, take `x,y in [0,2]`, rebuild only `x` to `[1/2,3/2]`, and give
LL and UU weight one. Their old sum has normal `(2,2,-2)` and right-hand
side `4`. The new sum has the same normal and right-hand side `3`.
Individually the two generic gains are zero because `y` did not change.
Together their slack differences are `(1/2)*y` and `(1/2)*(2-y)`, whose sum
is identically one. Thus `D_frozen=4`, `G_new=3`, and `rho_facet=1` for this
objective. This is consistent with the candidate's existing qualification.

## Local-source comparison

I checked the following repository sources directly. Local absence of an
identical formula is not a publication-priority result.

- `paper-adaptive-obbt/sections/constraints.tex:474–520`, Proposition
  `prop:corrected-dual-con`: already gives exactly the corrected upper
  bound for any nonnegative multipliers, including changed coefficients,
  zero auxiliary residuals for original-factor lifts, and the requirement
  for auxiliary bounds in composite products. The source's square example
  gives `5/4 -> 71/64` with the cached multipliers and LP-free repeated
  tightening. The candidate does not newly introduce these tools.
- `paper-adaptive-obbt/appendices/numerical-validation.tex:38–80`,
  Proposition `prop:dual-residual`: identifies safe residual bounding as
  established work and derives the rectangular dual function. Thus neither
  residual correction nor evaluating it without an LP is new here.
- `paper-adaptive-obbt/sections/certificates.tex:62–108`, equation
  `eq:mccormick-gap` and Lemma `lem:reference-family`: already use products
  of endpoint distances to prove pointwise domination of corresponding
  facets and lifted nesting. The candidate expands that mechanism into
  sharp finite displacement constants and aggregates them in the existing
  dual function. This is a useful explicit specialization, but elementary.
- `paper-adaptive-obbt/sections/constraints.tex:415–450`, Lemma
  `lem:frozen-con`: already proves frozen relaxation dominance and the
  one-round stopping property of exact frozen-row OBBT at a fixed cutoff.
  The candidate's Section 4 makes the narrower same-multiplier comparison;
  it does not establish dominance over the optimized frozen support.
- `research-20261003-adaptive-obbt/theory/constrained-obbt.md:24–75`,
  especially Proposition C1: already distinguishes changing matrices from
  affine right-hand sides, permits finite minima of dual envelopes, and
  gives guaranteed cutoff gains. The new candidate correctly handles
  changing normals through the existing residual formula.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md:239–320`,
  R5: requires a uniform sensitivity bound for a residual-tail certificate
  and warns that partial or inexact displacement does not bound the exact
  Jacobi residual. The candidate's fixed-point warning is consistent with
  this distinction.
- `research-20260922/iterated-obbt/theory.md:31–103,338–365`: treats
  validity, inclusion monotonicity, iterated tightening, and qualifications
  for composite relaxations. Neither fixed-point language nor generic
  monotonicity is new. The present proof is specifically about stored dual
  certificates evaluated on explicitly bounded lifted coordinates.
- `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md:159–320`,
  Sections 2.1–2.3: Theorem 1 derives LVBs by aggregation, Section 2.2
  propagates them by endpoint substitution after domain/cutoff changes,
  and Section 2.3 gives dependency graphs and repeated propagation. The
  text explicitly connects LVBs with the earlier PU-PR range-reduction
  framework. Those are antecedents, as the candidate declares. Its
  corresponding-facet finite gain and rebuilt-row corrected bound are
  more specific than the fixed learned LVB inequalities in those sections.
- `literature/papers/tawarmalani2004-global-optimization-of-mixed-integer/fulltext.md:330–438`,
  Sections 4.1–4.2: confirms that nonlinear/Lagrangian range reduction and
  reuse of dual information, including nonoptimal dual solutions, are
  earlier ingredients. The equations in this Markdown extraction are
  incomplete; I used its surrounding explanatory text for this comparison
  and do not claim an equation-by-equation audit of that paper.

The additional inspection of `results/mccormick-gap-degeneracy-bound.md`
concerned McCormick-versus-hull gap bounds, not a cached-dual transport
theorem. It supplies no basis for claiming novelty of residual correction.

## Commands and exact-check results

All commands were local. Inspection used `cat` for the three instruction
files, `nl -ba` for both candidate files, and `rg`, `rg --files`, `head`, and
`sed -n` for source discovery and the locators above. An initial repository
filename search produced truncated output; it was discovery, not a
project-wide verification run. No CI status or logs were consulted.

The supplied targeted checker was run as:

```text
python research-20261026-bound-tightening/directions/facet-migration/check_exact.py
PASS: 400 facet corner checks; 4050 corrected-bound dominance checks; 40 square alias checks (exact rationals).
```

I also ran three independent `python - <<'PY'` heredoc commands using only
`fractions`, `itertools`, `runpy`, and `random` from the standard library.
Their bodies were supplied on stdin and were not saved as extra files.
Their checks and exact outputs were:

1. The first imported only the candidate row/slack helpers with
   `runpy.run_path` and checked the four independently written full
   identities at corners and midpoints with arbitrary nongraph `w` values.
   Old intervals were `[-5,-2]`, `[2,5]`, `[-2,3]`, `[-3,0]`, `[0,3]`,
   `[-3,-3]`, `[0,0]`, and `[2,2]`. New endpoints used all ordered pairs
   from the fractions `0,1/2,1` of each old width. It also checked sharp
   minima, graph-row validity, and independently merged square normals.

   ```text
   PASS independent identities: 165888 graph-row validity: 82944 sharp minima: 9216 aliased checks: 864
   ```

2. The second independently assembled dense rows for the chain `v=x*y`,
   `w=v*x`, explicit bounds on all four coordinates, a fixed row, and a
   decreasing cutoff. Using `Random(20261026)`, it tested 120 rational
   nested instances, nonnegative multiplier vectors, two arbitrary support
   objectives, and extraction-balanced objectives for frozen comparisons.
   It checked the exact aggregate frozen equality and the two explicit
   diagnostics above. Graph-row checks covered the eight product rows and
   eight box rows, not feasibility under every chosen cutoff.

   ```text
   PASS composite auxiliary factors: 240 monotonicity checks; 120 frozen comparisons; 120 exact aggregate-gap equalities; 7680 graph-row checks
   PASS auxiliary omission diagnostic: uncorrected 1/2 < feasible objective 1; auxiliary residual (0,1/2,0)
   PASS aggregate strengthening diagnostic: frozen 4, corrected 3, individual gain floor 0
   ```

3. The third independently assembled the merged two-column square rows,
   including duplicate secants, all box rows, a cutoff, and exact square
   range bounds with zero as the lower range bound when the interval crosses
   zero. Using `Random(71)`, the same eight old intervals and six endpoint
   fraction pairs, it tested arbitrary nonnegative multipliers, three
   objectives, and exactly balanced frozen comparisons. It also evaluated
   the final adaptive-OBBT square example and checked auxiliary cancellation.

   ```text
   PASS merged square columns: 2880 monotonicity checks; 960 frozen comparisons
   PASS source square example: 5/4 -> 71/64; exact gain 9/64; zero auxiliary residual
   ```

Input fingerprints were obtained with:

```text
sha256sum research-20261026-bound-tightening/directions/facet-migration/main.md research-20261026-bound-tightening/directions/facet-migration/check_exact.py
```

Final file checks used a standard-library `python -` command to verify that
the report exists, contains its verdict and coverage identifiers, and that
both candidate SHA-256 values still match the reviewed inputs.

Every completed Python command exited with code zero. These finite exact
checks support the symbolic arguments; they are not proofs of the general
theorem, solver experiments, or CI results. This report supplies reviewer B's
coverage only. Another independent mathematical review remains necessary
before the parent labels any result established under the program's rules.
