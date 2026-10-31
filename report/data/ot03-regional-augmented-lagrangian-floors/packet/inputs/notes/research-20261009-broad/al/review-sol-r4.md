# Fourth-round numerical correctness review of the AL bound

**Verdict: NOT SOUND.** The round-3 overflowing-denominator witness is refused on commit `d8af3efe` (`perf/broad-20261009`), and the targeted release tests pass. I found three other public-API calls that return `Certified` bounds strictly above feasible objectives. The first loses a fixed-row residual after overflow and NaN masking; the second certifies false convexity because an overflowing `log` square makes its nonzero second derivative appear to be zero; the third accepts a NaN anchor and drops its tangent displacement. These are independent of the old `2*rho` overflow.

## 1. Overflowing affine form is silently replaced by zero

Use columns `(a,b,x,t,w)` and box `a=b=2`, `x ∈ [0,1]`, `t=w=0`. Minimize `-x`, subject to the fixed row `1e308*a - 1e308*b + x <= 1`, and the fixed lifted term `w=t²`. The row is exactly `x<=1`, so `(2,2,1,0,0)` is feasible with objective **-1**. Give the row multiplier `lambda=1`, term multiplier `0`, zero bound multipliers, start `(2,2,0,0,0)`, and `AlParams { loss_budget: 1, newton_iters: 0, mult_updates: 0, rho_factors: [1,0,0], ..Default::default() }`.

The public-API probe `/tmp/al_r4_nan_probe.rs` returned:

```text
status=Certified bound=-0.0500000000000000028 feasible_objective=-1
anchor=[2.0, 2.0, 0.0, 0.0, 0.0] phi_lo=0
feasible_singleton=Some(-0.05)
```

[`form_enclosure`](../../discopt-exp/crates/discopt-core/src/bnb/mccormick_patch.rs) evaluates the first fixed product as `+inf` and the second as `-inf`, then returns `[NaN,NaN]`. In [`anchor`](../../discopt-exp/crates/discopt-core/src/bnb/al_bound.rs), multiplying that interval by the row penalty calls `interval_mul`, whose blanket NaN-to-zero substitution turns the row residual into zero. The anchor therefore omits the negative PHR value (about `-1`) but retains the row's gradient. The row activity test also drops its Hessian because its lower residual is NaN. A small positive `sigma` certifies the remaining one-dimensional matrix. The code's finite check sees only the *final* `phi` and gradient, after the NaN has disappeared. `interval_mul`'s NaN substitution is sound for `0*infinity` corners of otherwise valid intervals, but not for a NaN input interval. A non-finite affine enclosure must cause refusal before it is multiplied.

## 2. `log` second derivative becomes zero after overflow

Use columns `(x,w)`, box `x ∈ [-0.1,0.1]`, `w ∈ [350,360]`, and the lifted equality `w=log(2e154 + 1e154*x)`. Minimize `-5e99*x + 1e100*w`. Give the term multiplier `mu=-1e100`, no other multipliers, start `(0, log(2e154))`, and `AlParams { loss_budget: 1e93, newton_iters: 0, mult_updates: 0, ..Default::default() }`.

The public-API probe `/tmp/al_r4_log_wide_probe.rs` returned `Certified` with region bound **`3.55291251395647707e102`**. At `x=0.1`, the exact feasible choice is `w=log(2e154+1e154*x)`. The independent exact-rational interval calculation in `/tmp/al_r4_log_rational.py` bounds that feasible objective above by **`3.55290041665812419e102`**, proving the claimed lower bound is too high by more than **`1.2097e97`**. It also bounds `w` between `355.3400416658124126900` and `355.3400416658124126909`, well inside `[350,360]`. The calculation treats every binary64 input as an exact rational, uses `log(s)=k log(2)+2 atanh((m-1)/(m+1))` with `s=2^k m`, `1<=m<2`, and bounds the positive series tail after 20 terms by `2z^41/(41(1-z²))`. Thus this comparison does not depend on the code's libm widening assumption. The certificate's `bound_on` call for the outward enclosure of this feasible point returns `Some(3.5529125140186887e102)`.

At the lower argument endpoint `t≈1.9e154`, the real `log''(t)=-1/t²≈-2.77e-309`. In [`uni_enclosures`](../../discopt-exp/crates/discopt-core/src/bnb/al_bound.rs), `mul_down(t,t)` and `mul_up(t,t)` both return `+inf`; the subsequent reciprocal produces `[-0,-0]`, which passes the finite-endpoint check. The Hessian lower bound consequently omits the negative curvature induced by `mu=-1e100`. The `sigma` term makes the *computed* matrix positive definite while the actual AL is nonconvex on the box. `Sqrt`'s `t*sqrt(t)` reciprocal has the same overflow-to-zero pattern at sufficiently large `t`. Overflow in a derivative denominator must not become a finite zero derivative; reject it or use a scaled directed formula.

## 3. A NaN start yields a certificate with a NaN anchor

Use columns `(x,t,w)`, box `x ∈ [0,1]`, `t=w=0`, objective `-x`, and the fixed term `w=t²`. Set all multipliers to zero, start `(NaN,0,0)`, and `AlParams { loss_budget: 1, newton_iters: 0, mult_updates: 0, rho_factors: [1,0,0], ..Default::default() }`. The true minimum is **-1** at `x=1`.

The public-API probe `/tmp/al_r4_nan_start_probe.rs` returned `status=Certified`, `bound=0`, `anchor=[NaN,0,0]`, and `cert.bound_on` at the feasible singleton returned `Some(0)`. [`al_bound`](../../discopt-exp/crates/discopt-core/src/bnb/al_bound.rs) clips starts with `clamp`, which preserves NaN; neither `anchor` nor [`bound_on`](../../discopt-exp/crates/discopt-core/src/bnb/al_bound.rs) checks that the anchor is finite and inside its region. `interval_mul` maps products containing that NaN to zero in both the value and the tangent displacement. Reject non-finite starts or anchors, and verify the stored anchor before applying a certificate.

## Other arithmetic examined

For **finite, valid intervals**, `isq` uses the right monotonic cases; `imul`, `sub_down`, and the sign-dependent PHR divisions use the right endpoint directions. The new finite doubled-denominator checks stop the specific round-3 `-0` error. Signed zero did not create a separate counterexample. The main missing safeguard is that a non-finite or NaN intermediate can enter `imul` and be mistaken for a valid interval, as in findings 1 and 3.

The [`rho_b` active-regime test](../../discopt-exp/crates/discopt-core/src/bnb/al_bound.rs) uses an upward product and downward subtraction, so accepted finite bound penalties are active over their region; the anchor uses outward residuals and a checked `2*rho_b`. The `sigma` expression selects a nonnegative coefficient, and its interval value and gradient use outward products for finite anchors. `bound_on`'s box-containment comparisons correctly reject a NaN *query box* and require every column to fit, but they do not validate the stored anchor. Very small form products widen outward; very large products need an explicit refusal before overflow and cancellation. `Exp`, `Entropy`, and `Pow` gave no separate false-bound witness in this review. Their libm enclosures still rely on the platform error assumption noted in round 2.

The public `AlMultipliers` type also lacks an entry check: `/tmp/al_r4_nan_multiplier_probe.rs` returned `Certified` for a NaN equality multiplier and NaN bound multipliers. In that particular probe, NaN-to-zero effectively selected zero multipliers and the bound was not above the feasible objective. This is an input-contract gap, not a fourth false-bound witness; refusing non-finite multipliers would remove the ambiguity and keep NaNs out of interval arithmetic.

## Targeted checks

- `LIBCLANG_PATH=/home/sgusev/tools/libclang/clang/native cargo test --release --lib al_bound` in `discopt-exp/crates/discopt-core`: **17 passed, 0 failed, 920 filtered out**. The filter also matched several tests outside `al_bound` by name. The repeated-column and former overflowing-penalty regression tests passed.
- `LIBCLANG_PATH=/home/sgusev/tools/libclang/clang/native cargo build --release --lib -p discopt-core` in `discopt-exp`: passed. I compiled and ran the four temporary Rust public-API probes above against that build, and used a temporary Python rational-arithmetic script for the `log` witness. Recompiling the round-3 public-API witness against this build returned `NotConvex`, `bound=-inf`.
- No project-wide or CI checks were run. No repository code was modified; this review file is the only repository write.
