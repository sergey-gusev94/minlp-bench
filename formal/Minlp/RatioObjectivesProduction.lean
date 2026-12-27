module

public import Mathlib.Analysis.SpecialFunctions.Exponential
public import Mathlib.Analysis.SpecificLimits.Normed
public import Minlp.OnOffHull
public import Minlp.RatioObjectives
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Production rewards in a fractional objective

Supplement A, `ratio-objectives`. A supporting line to the exponential
gives a tight plane for each positive count. The same planes prove joint
concavity. A geometric bound on the positive series supplies coefficients
using only field operations, including the correction for negative times.
-/

noncomputable section
namespace Minlp.Ratio
open Finset Real

/-- Apply the convex perspective theorem to the negated numerator. -/
theorem concave_perspective {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    {S : Set V} {f : V → ℝ} (h : ConcaveOn ℝ S f) :
    ConcaveOn ℝ {p : V × ℝ | 0 < p.2 ∧ p.2⁻¹ • p.1 ∈ S}
      (fun p => OnOffHull.perspective f p.1 p.2) := by
  simpa only [OnOffHull.perspective, Pi.neg_def, mul_neg, neg_neg] using
    (OnOffHull.convex_perspective h.neg).neg

def reward (β u v : ℝ) := v * (1 - exp (-(β*u/v)))

def plane (β a u v : ℝ) := (1 - (1+a)*exp (-a))*v + β*exp (-a)*u

variable {β u v a s : ℝ}

theorem homogeneous (hs : 0 < s) : reward β (s*u) (s*v) = s*reward β u v := by
  unfold reward
  rw [← mul_assoc, mul_comm β s, mul_assoc s β u, mul_div_mul_left _ _ hs.ne', mul_assoc]

theorem reward_box (hb : 0 ≤ β) (hu : 0 ≤ u) (hv : 0 < v) :
    reward β u v ∈ Set.Icc 0 v := by
  unfold reward
  constructor
  · exact mul_nonneg hv.le (sub_nonneg.mpr
      (exp_le_one_iff.mpr (neg_nonpos.mpr (div_nonneg (mul_nonneg hb hu) hv.le))))
  · exact mul_le_of_le_one_right hv.le (sub_le_self _ (exp_pos _).le)

theorem tangent (hv : 0 < v) : reward β u v ≤ plane β a u v := by
  have h := mul_le_mul_of_nonneg_right (add_one_le_exp (a-β*u/v)) (exp_pos (-a)).le
  rw [← exp_add, show a-β*u/v + -a = -(β*u/v) by ring] at h
  have ht := mul_le_mul_of_nonneg_right h hv.le
  have he : (a-β*u/v+1)*exp (-a)*v = ((1+a)*v-β*u)*exp (-a) := by
    field_simp
    ring
  rw [he] at ht
  unfold reward plane
  linarith

theorem tangent_tight (hv : 0 < v) : reward β u v = plane β (β*u/v) u v := by
  unfold reward plane
  field_simp
  ring

theorem reward_concave (β : ℝ) :
    ConcaveOn ℝ {p : ℝ × ℝ | 0 < p.2} (fun p => reward β p.1 p.2) := by
  have pos {x y c d : ℝ} (hx : 0 < x) (hy : 0 < y)
      (hc : 0 ≤ c) (hd : 0 ≤ d) (h : c+d = 1) : 0 < c*x + d*y := by
    rcases hc.eq_or_lt with h0 | hp
    · simpa [← h0, show d = 1 by linarith] using hy
    · exact add_pos_of_pos_of_nonneg (mul_pos hp hx) (mul_nonneg hd hy.le)
  constructor
  · intro x hx y hy c d hc hd h
    exact pos hx hy hc hd h
  · intro x hx y hy c d hc hd h
    let r := β*(c*x.1+d*y.1)/(c*x.2+d*y.2)
    change c * reward β x.1 x.2 + d * reward β y.1 y.2 ≤
      reward β (c*x.1+d*y.1) (c*x.2+d*y.2)
    rw [tangent_tight (pos hx hy hc hd h)]
    refine (add_le_add (mul_le_mul_of_nonneg_left (tangent (a := r) hx) hc)
      (mul_le_mul_of_nonneg_left (tangent (a := r) hy) hd)).trans_eq ?_
    unfold plane r
    ring

/-- Partial sum through degree K and the corresponding tail majorant. -/
def series (a : ℝ) (K : ℕ) := ∑ j ∈ range (K+1), a^j / j.factorial

def tail (a : ℝ) (K : ℕ) := (a^(K+1) / (K+1).factorial) / (1-a/(K+2))

private theorem series_pos (ha : 0 ≤ a) (K : ℕ) : 0 < series a K := by
  unfold series
  exact sum_pos' (fun _ _ => by positivity) ⟨0, mem_range.mpr (by omega), by simp⟩

theorem series_exp {K : ℕ} (ha : 0 ≤ a) (hk : a < (K:ℝ)+2) :
    series a K ≤ exp a ∧ exp a ≤ series a K + tail a K := by
  refine ⟨Real.sum_le_exp_of_nonneg ha _, ?_⟩
  let f (n : ℕ) := a^n / (n.factorial : ℝ)
  let q := a / (K+2 : ℝ)
  have hq : 0 ≤ q := by unfold q; positivity
  have h1 : q < 1 := (div_lt_one (by positivity)).mpr hk
  have e : HasSum f (exp a) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.expSeries_div_hasSum_exp a
  have step (n : ℕ) (hn : K+1 ≤ n) : f (n+1) ≤ f n * q := by
    have hf : 0 ≤ f n := by unfold f; positivity
    have hb : (K:ℝ)+2 ≤ (n:ℝ)+1 := by exact_mod_cast (show K+2 ≤ n+1 by omega)
    calc
      _ = f n * (a / ((n:ℝ)+1)) := by
        simp only [f, Nat.factorial_succ, pow_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one]
        rw [mul_comm ((n:ℝ)+1), mul_div_mul_comm]
      _ ≤ _ := mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_left ha (by positivity) hb) hf
  have bound (n : ℕ) : f (n+(K+1)) ≤ f (K+1) * q^n := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.succ_add, pow_succ, ← mul_assoc]
      exact (step _ (by omega)).trans (mul_le_mul_of_nonneg_right ih hq)
  have h := hasSum_le bound ((hasSum_nat_add_iff' (K+1)).mpr e)
    ((hasSum_geometric_of_lt_one hq h1).mul_left (f (K+1)))
  change exp a - series a K ≤ _ at h
  rw [← div_eq_mul_inv] at h
  exact (sub_le_iff_le_add'.mp h)

theorem exp_enclosure {K : ℕ} (ha : 0 ≤ a) (hk : a < (K:ℝ)+2) :
    exp (-a) ∈ Set.Icc ((series a K + tail a K)⁻¹) (series a K)⁻¹ := by
  obtain ⟨lo,hi⟩ := series_exp ha hk
  rw [Real.exp_neg]
  exact ⟨by simpa only [one_div] using one_div_le_one_div_of_le (exp_pos a) hi,
    by simpa only [one_div] using one_div_le_one_div_of_le (series_pos ha K) lo⟩

/-- The extra term vanishes for nonnegative lower bounds on the time. -/
theorem rounded_tangent {L lo hi : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ β)
    (hu : L ≤ u) (hv : 0 < v) (he : exp (-a) ∈ Set.Icc lo hi) :
    reward β u v ≤ (1-(1+a)*lo)*v + β*hi*u + β*(hi-lo)*max 0 (-L) := by
  have h₁ := mul_nonneg (mul_nonneg (show 0 ≤ 1+a by linarith)
    (sub_nonneg.mpr he.1)) hv.le
  have h₂ := mul_nonneg (mul_nonneg hb (sub_nonneg.mpr he.2))
    (show 0 ≤ u + max 0 (-L) by linarith [le_max_right (0:ℝ) (-L)])
  have h₃ := mul_nonneg (mul_nonneg hb (sub_nonneg.mpr he.1)) (le_max_left 0 (-L))
  apply (tangent (a := a) hv).trans
  unfold plane
  linarith

/-- Exact source rewards give simultaneous feasible LP witnesses at every
anchor. Positive weights keep the orientation of a profit bound. -/
theorem production_lift {I : Type*} [Fintype I] (p β t n : I → ℝ) (hs : 0 < s)
    (hb : ∀ i, 0 ≤ β i) (ht : ∀ i, 0 ≤ t i) (hn : ∀ i, 0 < n i) :
    ∃ h : I → ℝ, (∀ i, h i ∈ Set.Icc 0 (s*n i)) ∧
      (∀ i a, h i ≤ plane (β i) a (s*t i) (s*n i)) ∧
      (∑ i, p i * h i) = s * ∑ i, p i * reward (β i) (t i) (n i) := by
  refine ⟨fun i => reward (β i) (s*t i) (s*n i),
    fun i => reward_box (hb i) (mul_nonneg hs.le (ht i)) (mul_pos hs (hn i)),
    fun i _ => tangent (mul_pos hs (hn i)), ?_⟩
  rw [mul_sum]
  exact sum_congr rfl fun i _ => by dsimp only; rw [homogeneous hs]; ring

/-- A time box that extends below zero cannot in general use a zero
lower bound on production. -/
theorem signed_box {L : ℝ} (hb : 0 ≤ β) (hv : 0 < v) (hu : L ≤ u) :
    reward β u v ∈ Set.Icc (reward β L v) v := by
  unfold reward
  constructor
  · apply mul_le_mul_of_nonneg_left _ hv.le
    apply sub_le_sub_left
    exact exp_le_exp.mpr (neg_le_neg
      (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hu hb) hv.le))
  · exact mul_le_of_le_one_right hv.le (sub_le_self _ (exp_pos _).le)

/-- Compose the rational support planes and the checked LP dual. The
source point supplies the times, counts and affine profit. The embedding
places the normalized columns and rewards in the LP. Its obligations are
row and box containment and the stated objective allowance. -/
theorem production_ceiling {I J R A : Type*} [Fintype I] [Fintype J] [Fintype R]
    (P : LP R J) (π : R → ℝ) (embed : (I → ℝ) → J → ℝ)
    (p β t n L : I → ℝ) (a lo hi : I → A → ℝ) {D c κ α ε : ℝ} (hd : 0 < D)
    (hb : ∀ i, 0 ≤ β i) (hn : ∀ i, 0 < n i) (hl : ∀ i, L i ≤ D⁻¹*t i)
    (ha : ∀ i j, 0 ≤ a i j) (he : ∀ i j, exp (-a i j) ∈ Set.Icc (lo i j) (hi i j))
    (hmap : ∀ h : I → ℝ,
      (∀ i, h i ∈ Set.Icc (reward (β i) (L i) (D⁻¹*n i)) (D⁻¹*n i)) →
      (∀ i j, h i ≤ (1-(1+a i j)*lo i j)*(D⁻¹*n i) + β i*hi i j*(D⁻¹*t i) +
        β i*(hi i j-lo i j)*max 0 (-L i)) → P.covers π (embed h))
    (hobj : ∀ h, P.value (embed h) ≤ -(κ + α*(D⁻¹*c + ∑ i, p i*h i)) + ε) :
    κ + α*((c + ∑ i, p i * reward (β i) (t i) (n i))/D) ≤ -P.bound π + ε := by
  let h (i : I) := reward (β i) (D⁻¹*t i) (D⁻¹*n i)
  have hs := inv_pos.mpr hd
  have hv (i : I) := mul_pos hs (hn i)
  have hcert := P.certificate π (hmap h
    (fun i => signed_box (hb i) (hv i) (hl i))
    (fun i j => rounded_tangent (ha i j) (hb i) (hl i) (hv i) (he i j)))
  have hh := hcert.trans (hobj h)
  simp only [h, homogeneous hs] at hh
  rw [div_eq_inv_mul, mul_add, mul_sum]
  simp only [mul_left_comm (D⁻¹) (p _)]
  linarith

end Minlp.Ratio
