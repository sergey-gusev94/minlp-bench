module

public import Mathlib.Analysis.Convex.Jensen
public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Analysis.SpecialFunctions.Exponential
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Data.Fintype.Card
public import Mathlib.Tactic.GCongr

@[expose] public section

/-!
# Diagonal attainment

Supplement A, `diagonal-attainment`. The coordinates have the same univariate
cost, which can be arbitrary. All interactions are nonpositive multiples of
real powers of a scaled product. We allow any finite domain of positive reals,
including the positive integer domains of the paper.
-/

namespace Minlp.DiagonalAttainment

open Finset Real
noncomputable section

variable {I J : Type*} [Fintype I] [Fintype J]

structure Model (J : Type*) where
  constant : ℝ
  cost : ℝ → ℝ
  coeff : J → ℝ
  scale : J → ℝ
  power : J → ℝ
  coeff_nonpos : ∀ j, coeff j ≤ 0
  scale_pos : ∀ j, 0 < scale j

variable (M : Model J)

def objective (x : I → ℝ) : ℝ :=
  M.constant + ∑ i, M.cost (x i) + ∑ j, M.coeff j * (M.scale j * ∏ i, x i) ^ M.power j

def diagonal (I : Type*) [Fintype I] (v : ℝ) : ℝ :=
  objective M (fun _ : I => v)

variable [Nonempty I]

/-- The logarithm of the powered product is the mean of the logarithms
of its diagonal values. Apply Jensen to the exponential. -/
theorem power_average {x : I → ℝ} (hx : ∀ i, 0 < x i) {b : ℝ} (hb : 0 < b) (p : ℝ) :
    (b * ∏ i, x i) ^ p * Fintype.card I ≤ ∑ i, (b * x i ^ Fintype.card I) ^ p := by
  have hn : 0 < (Fintype.card I : ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  have hprod : 0 < ∏ i, x i := prod_pos fun i _ => hx i
  let z := fun i => (log b + (Fintype.card I : ℝ) * log (x i)) * p
  have hmass : 0 < ∑ _ : I, (1 : ℝ) := by simpa using hn
  have hj := convexOn_exp.map_centerMass_le (p := z) (fun _ _ => zero_le_one) hmass
    (fun _ _ => Set.mem_univ _)
  simp only [centerMass, Function.comp_apply, smul_eq_mul, one_mul, sum_const, card_univ,
    nsmul_eq_mul, mul_one, ← div_eq_inv_mul] at hj
  have hz : (∑ i, z i) / Fintype.card I = log (b * ∏ i, x i) * p := by
    simp only [z, ← sum_mul, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul,
      ← mul_sum, log_mul hb.ne' hprod.ne', log_prod (fun i _ => (hx i).ne')]
    rw [div_eq_iff hn.ne']
    ring
  rw [hz, ← rpow_def_of_pos (mul_pos hb hprod)] at hj
  apply ((le_div_iff₀ hn).mp hj).trans
  apply sum_le_sum
  intro i _
  rw [rpow_def_of_pos (mul_pos hb (pow_pos (hx i) _)),
    log_mul hb.ne' (pow_pos (hx i) _).ne', log_pow]

/-- The objective dominates the average of its diagonal evaluations. -/
theorem average_le {x : I → ℝ} (hx : ∀ i, 0 < x i) :
    (∑ i, diagonal M I (x i)) / Fintype.card I ≤ objective M x := by
  rw [div_le_iff₀ (Nat.cast_pos.mpr Fintype.card_pos)]
  simp only [diagonal, objective, sum_const, prod_const, card_univ, nsmul_eq_mul,
    sum_add_distrib, add_mul]
  rw [← mul_sum, sum_comm]
  apply add_le_add
  · exact le_of_eq (by ring)
  · rw [sum_mul]
    apply sum_le_sum
    intro j _
    rw [← mul_sum, mul_assoc]
    exact mul_le_mul_of_nonpos_left (power_average hx (M.scale_pos j) _) (M.coeff_nonpos j)

open scoped Classical in
/-- Exact box size, size of the diagonal search and number of strict
comparisons against a candidate. -/
theorem search_size (I : Type*) [Fintype I] [Nonempty I] {D : Finset ℝ} {v : ℝ} (hv : v ∈ D) :
    Fintype.card (I → D) = D.card ^ Fintype.card I ∧
      (D.image (fun t => fun _ : I => t)).card = D.card ∧ (D.erase v).card = D.card - 1 := by
  refine ⟨by rw [Fintype.card_fun, Fintype.card_coe], card_image_of_injective D ?_,
    card_erase_of_mem hv⟩
  intro u w heq
  exact congrFun heq (Classical.arbitrary I)

section Box

variable {D : Finset ℝ}

theorem minimum_le_average {v : ℝ} (hmin : ∀ w ∈ D, diagonal M I v ≤ diagonal M I w)
    {x : I → ℝ} (hx : ∀ i, x i ∈ D) :
    diagonal M I v ≤ (∑ i, diagonal M I (x i)) / Fintype.card I := by
  rw [le_div_iff₀ (Nat.cast_pos.mpr Fintype.card_pos)]
  have h := sum_le_sum (s := univ) (fun i _ => hmin _ (hx i))
  simpa only [sum_const, card_univ, nsmul_eq_mul, mul_comm] using h

/-- Testing a candidate with least upper endpoint cannot miss a strict
certificate. The strictly separated candidate must be that same point. -/
theorem selection {v w : ℝ} (hv : v ∈ D) (hw : w ∈ D) {L U : ℝ → ℝ}
    (hencl : ∀ t ∈ D, L t ≤ U t) (hmin : ∀ t ∈ D, U v ≤ U t)
    (hsep : ∀ t ∈ D, t ≠ w → U w < L t) : v = w := by
  by_contra hne
  exact (hsep _ hv hne).not_ge ((hencl _ hv).trans (hmin _ hw))

variable (hpos : ∀ v ∈ D, 0 < v)
include hpos

/-- Every diagonal minimizer gives a global minimizer on the box. -/
theorem global_of_diagonal {v : ℝ} (hmin : ∀ w ∈ D, diagonal M I v ≤ diagonal M I w)
    {x : I → ℝ} (hx : ∀ i, x i ∈ D) : diagonal M I v ≤ objective M x :=
  (minimum_le_average M hmin hx).trans (average_le M fun i => hpos _ (hx i))

theorem attainment (I : Type*) [Fintype I] [Nonempty I] (hne : D.Nonempty) :
    ∃ v ∈ D, ∀ x : I → ℝ, (∀ i, x i ∈ D) → diagonal M I v ≤ objective M x := by
  obtain ⟨v, hv, hmin⟩ := D.exists_min_image (diagonal M I) hne
  exact ⟨v, hv, fun _ hx => global_of_diagonal M hpos hmin hx⟩

/-- Strict separation of one enclosure from the others proves uniqueness,
even when some of the other enclosures overlap. -/
theorem strict_certificate {v : ℝ} (hv : v ∈ D) {L U : ℝ → ℝ}
    (hencl : ∀ w ∈ D, diagonal M I w ∈ Set.Icc (L w) (U w))
    (hsep : ∀ w ∈ D, w ≠ v → U v < L w)
    {x : I → ℝ} (hx : ∀ i, x i ∈ D) (hne : x ≠ fun _ => v) :
    diagonal M I v < objective M x := by
  have hlt (i : I) (hi : x i ≠ v) : diagonal M I v < diagonal M I (x i) :=
    lt_of_le_of_lt (hencl _ hv).2 ((hsep _ (hx i) hi).trans_le (hencl _ (hx i)).1)
  obtain ⟨k, hk⟩ := Function.ne_iff.mp hne
  apply lt_of_lt_of_le _ (average_le M (fun i => hpos _ (hx i)))
  rw [lt_div_iff₀ (Nat.cast_pos.mpr Fintype.card_pos)]
  have hle (i : I) (_ : i ∈ univ) : diagonal M I v ≤ diagonal M I (x i) := by
    by_cases heq : x i = v
    · rw [heq]
    · exact (hlt i heq).le
  have h := sum_lt_sum hle ⟨k, mem_univ k, hlt k hk⟩
  simpa only [sum_const, card_univ, nsmul_eq_mul, mul_comm] using h

end Box

/-! ## Exact truncation errors for the two series in the appendix -/

private theorem geometric_tail {f : ℕ → ℝ} {s r : ℝ} (hf : HasSum f s)
    (hpos : ∀ i, 0 ≤ f i) (hr : 0 ≤ r) (hr' : r < 1) (n : ℕ)
    (hstep : ∀ i ≥ n, f (i + 1) ≤ f i * r) :
    s - ∑ i ∈ range n, f i ∈ Set.Icc 0 (f n / (1 - r)) := by
  have ht := (hasSum_nat_add_iff' n).mpr hf
  refine ⟨hasSum_le (fun i => hpos (i + n)) hasSum_zero ht, ?_⟩
  rw [div_eq_mul_inv]
  refine hasSum_le ?_ ht ((hasSum_geometric_of_lt_one hr hr').mul_left (f n))
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Nat.succ_add, pow_succ, ← mul_assoc]
    exact (hstep (i+n) (Nat.le_add_left _ _)).trans (mul_le_mul_of_nonneg_right ih hr)

/-- With 64 terms the first omitted power is 129. This also covers log 2 at r = 1/3. -/
theorem log_tail {r : ℝ} (hr : 0 ≤ r) (hlt : r < 1) (n : ℕ) :
    log ((1+r)/(1-r)) - 2 * ∑ i ∈ range n, r^(2*i+1) / (2*(i:ℝ)+1) ∈
      Set.Icc 0 (2 * r^(2*n+1) / ((2*(n:ℝ)+1) * (1-r^2))) := by
  let f := fun i : ℕ => 2 * (r^(2*i+1) / (2*(i:ℝ)+1))
  have hs : HasSum f (log ((1+r)/(1-r))) := by
    rw [log_div (by positivity) (sub_pos.mpr hlt).ne']
    refine (hasSum_log_sub_log_of_abs_lt_one (by simpa [abs_of_nonneg hr] using hlt)).congr_fun ?_
    intro i
    dsimp [f]
    ring
  rw [mul_sum, ← div_div, mul_div_assoc]
  apply geometric_tail hs (fun i => by dsimp [f]; positivity) (sq_nonneg r)
    (pow_lt_one₀ hr hlt (by decide))
  intro i _
  dsimp [f]
  rw [show 2 * (i + 1) + 1 = 2*i+1+2 by omega, pow_add, mul_assoc, div_mul_eq_mul_div]
  gcongr
  exact_mod_cast Nat.le_succ i

/-- With 33 terms the first omitted term is t^33 / 33! and the ratio
of successive omitted terms is at most t/34. -/
theorem exp_tail {t : ℝ} (ht : 0 ≤ t) (hlt : t < 1) (n : ℕ) :
    exp t - ∑ i ∈ range n, t^i / i.factorial ∈
      Set.Icc 0 (t^n / n.factorial / (1 - t / (n + 1 : ℝ))) := by
  rw [Real.exp_eq_exp_ℝ]
  have hr : t / (n + 1 : ℝ) < 1 := by
    rw [div_lt_iff₀ (by positivity), one_mul]
    exact hlt.trans_le (le_add_of_nonneg_left (by positivity))
  apply geometric_tail (NormedSpace.expSeries_div_hasSum_exp t) (fun i => by positivity)
    (by positivity) hr
  intro i hi
  rw [pow_succ, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ, div_mul_div_comm,
    mul_comm ((i:ℝ)+1)]
  gcongr

end
end Minlp.DiagonalAttainment
