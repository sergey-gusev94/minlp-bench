# Third-round focused AL review

**Verdict: NOT FIXED.** Commit `2d0541dc` refuses both round-2 witnesses, but a separate overflow in anchor evaluation still produces a certified bound above a feasible node minimum.

The repeated-column singleton now makes `AlModel::new` return `None`. The original Hessian product `(-1e-250 * 1e-70) * 1e100` sets `SymAcc::underflow`, so `certify_pd` refuses it; the new regression test passes. All `Form::new` call sites propagate refusal, and the direct `acc.add` calls for `sigma` and bound penalties pass through the new subnormal check.

**New witness (public `al_bound` API).** Use columns `(x,t,w)`, box `x ∈ [-5e-155,0]`, `t=0`, `w=1`, objective `-5e153 x`, fixed row `x ≤ 0`, and the unique-column term `w=(1e100 t+1)^2`. Take row multiplier `λ=1e154`, term multiplier `μ=5e107`, all bound multipliers zero, start `(-5e-155,0,1)`, and `AlParams { target: 0.0, ..Default::default() }`. The node is feasible at `(0,0,1)` and its true minimum is **0**. The temporary public-API probe `/tmp/al_r3_overflow_strong.rs` returned `status=Certified`, `bound=0.25`; its stored certificate also gives `bound_on((0,0,1))=0.25`.

Here the curvature scale selects finite `ρ≈1e308`, and the inequality is active throughout the box, so the PD test accepts a normal matrix entry. At the anchor, `λ+ρx≈5e153` and the exact PHR penalty is about `-0.375`, giving `Φ(anchor)≈-0.125`. In `Eval::anchor` (`al_bound.rs:1075`), `2.0 * rho` overflows to `+∞`; dividing the negative numerator by it returns `-0`, so the stored lower enclosure is the objective value `0.25`. The anchor gradient encloses zero. Thus the certificate authorizes a bound above the feasible objective. The region-bound PHR evaluation has the same unchecked `2.0 * r` pattern (`al_bound.rs:1153`). This path has positive finite penalties and no subnormal matrix product. Refuse non-finite doubled denominators or evaluate these quotients with a sound scaling that cannot overflow.

Theory revision 3 adds the needed pathwise `ε` independence and finite-work assumptions to Corollary 6; its proof is sound under those ideal assumptions. The heading still says “revision 2,” a minor label inconsistency.

**Targeted checks:** `LIBCLANG_PATH=/home/sgusev/tools/libclang/clang/native cargo test --release --lib al_bound` in `discopt-exp/crates/discopt-core`: **16 passed, 0 failed**. `cargo build --release --lib -p discopt-core` and temporary Rust probes reproduced the duplicate refusal and the new `0.25 > 0` witness. No project-wide or CI checks were run. No repository code was edited.
