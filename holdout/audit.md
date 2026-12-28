# Independent objective checks

Run [the audit](../tools/audit_holdout.py) separately for each numerical draw.
It needs Python, the generated directory, the pinned parents under
`$BENCH_HOME/minlplib` and each run's `run.json` and `instances.csv`.

```sh
python3 tools/audit_holdout.py holdout/generated RUN_DIR > first.csv
python3 tools/audit_holdout.py confirmation/generated RUN_DIR > second.csv
```

The CSV keeps every model and arm. Compare `class` with `audited_class`.
Only a contradiction changes the latter to `wrong`. A consistent claim still
needs the ordinary solution check. This audit checks reported values only.
It neither evaluates solution files nor changes the run.

For a minimum in [L, U], flag any incumbent below L or dual bound above U
beyond the harness allowance `1e-6 + 1e-4 max(1, |endpoint|)`. Only an
optimal claim must also have an objective at most U plus its allowance.
The CSV gives the signed differences, both allowances and every reason.
A finite enclosure also contradicts infeasibility or unboundedness.

Exit 1 means discrepancies. Exit 2 means an incomplete audit. A failed
proof leaves the row marked `unknown`. A run or file identity mismatch
stops output. The run must identify the generated manifest by digest.
The [certificate code](../tools/holdout_bounds.py) checks the pinned source
digest and every generated NL record except the new name and the price
slots it reads. It rounds the final interval outwards for the comparison.

## Why the bounds hold

**ex7_3_5.** With paired epigraph weights p and q, the objective is at
least max(|x − .175|/p, |y − .2|/q). Setting x = z = 0 and y = .2 attains
.175/p. The weight check confines improvements to 0 < x < .35,
0 ≤ y ≤ .4 and 0 ≤ t = z² ≤ 100. After eliminating the auxiliaries,
both sides of each remaining equation have nonnegative coefficients.
For x ≤ .0001 the second equation forces 85 < t/x < 131, making the
first impossible. Elsewhere exact decimal subdivision excludes each box
when opposite corners give disjoint ranges on one equation.

**hybriddynamic_fixedcc and hybriddynamic_varcc.** Write q = 1 − u in
[0, 2]. The states start at −2 and advance by h(1 + q). The cost is the
weighted sum of squared states plus squared terminal error and αP. Each
step contributes at least q max(x, 0) + (2 − q) max(−x, 0) to P at its
right endpoint, also at its left endpoint for variable steps. Taking
minimal positive and negative parts attains this penalty. An improvement
on the witnesses must have P < 2/900.

* For fixed steps take q = 2 for three steps and 0 thereafter. The fourth
  state is zero. The first three states are at most −.2, so the third is at
  least −.2 − P. From step five the states exceed .19. Thus P pays at
  least .19 per unit change in q except at step four. The convex quadratic's
  tangent has slopes of magnitude below one and a nonnegative fourth slope.
  The penalty covers any decrease.
* With variable steps the crossing interval forces some endpoint within
  P/2 of zero. Through that endpoint, left states are below −.158. After it,
  right states exceed .158. Changing q to 2 then 0 costs at most 7P in
  total absolute change, moving states at most 2P. The prefix duration
  is within P of 2/3, so it has three or four steps. Moving at most P
  duration between blocks within the step limits restores exact balance.
  States move at most 8P overall. Since state magnitudes and terminal error
  are bounded by four, the tracking cost increases by at most
  (2·8·8 + 16·2 + 8·8)P = 224P. Zero penalty therefore suffices.
* After crossing, elapsed times t with widths d end at T = 4/3.
  The suffix cost Σ dᵢtᵢ² equals T³/3 + Σ dᵢ²[(tᵢ + tᵢ₋₁)/2 + dᵢ/6].
  Using d ≥ .16 and the minimum remaining prefix lengths excludes four
  prefix steps. For three, both prefix derivatives are negative, so the
  first two widths are .24. Fix t₀ = 0 and t₇ = T. The suffix Hessian in
  t₁ through t₆ is tridiagonal with diagonal entries 6tᵢ − 2tᵢ₋₁.
  For 2 ≤ i ≤ 6, the mixed derivative of (tᵢ − tᵢ₋₁)tᵢ² with respect
  to tᵢ₋₁ and tᵢ is −2tᵢ. The Hessian is affine in the first six widths,
  so it is a convex combination of the corner Hessians. Positive leading
  minors at every corner prove convexity throughout the box. The times
  are linear in the widths, so the tangent in widths is a lower bound
  when the widths sum to T. Subtracting a common slope preserves the
  tangent on that slice. Minimizing it over the width box gives the
  lower bound. Feasible rational times give the upper bound.

**All four emfl models.** Each nonnegative distance bounds a Euclidean
norm. Projecting sites into the anchors' unit square can only decrease
distances. A vector of length at most the price gives a linear lower
bound by the dot product inequality. Minimize the sum over the square,
including any residual slopes. Trial sites and vectors come from floating
point iteration. Integer arithmetic checks the vector lengths and rounds
distances up at the trial sites for a feasible upper bound.

**Both radar models.** The cone and binary switch imply active cost at
least f + qx² for coverage x in [0, 1]. Rank groups by minimum cost per
unit, f + q for f ≥ q and 2√(fq) otherwise. Among k identical active
sensors equal shares minimize cost at kf + q/k. Enumerate k in the best
group. For a lower bound s on all unit costs, any other active sensor
adds at least min(f + qx² − sx) above s for unit demand. Require this
to exclude cheaper mixtures before accepting the best group's cost.
