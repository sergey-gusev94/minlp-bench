module

public import Minlp.DiagonalAttainment

@[expose] public section

/-!
# Strict diagonal attainment and scaled series bounds

A negative multiple of a nonconstant power of the full product makes the
averaging inequality strict away from the diagonal. This characterizes all
minimizers even when several diagonal values tie. The enclosure lemmas
restore the binary scales in the logarithm and exponential estimates.
-/

namespace Minlp.DiagonalAttainment
open Finset Real
noncomputable section

variable {I J : Type*} [Fintype I] [Nonempty I] [Fintype J]

private theorem strict_power_average {x : I → ℝ} (hx : ∀ i, 0 < x i)
    {b p : ℝ} (hb : 0 < b) (hp : p ≠ 0) {i k : I} (diff : x i ≠ x k) :
    (b * ∏ i, x i) ^ p * Fintype.card I < ∑ i, (b * x i ^ Fintype.card I) ^ p := by
  have hn : 0 < (Fintype.card I : ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  have hprod : 0 < ∏ i, x i := prod_pos fun i _ => hx i
  let z := fun i => (log b + (Fintype.card I : ℝ) * log (x i)) * p
  have distinct : z i ≠ z k := by
    intro he
    exact diff (log_injOn_pos (hx i) (hx k)
      (mul_left_cancel₀ hn.ne' (add_left_cancel (mul_right_cancel₀ hp he))))
  have mass : ∑ _ : I, (Fintype.card I : ℝ)⁻¹ = 1 := by
    rw [sum_const, card_univ, nsmul_eq_mul, mul_inv_cancel₀ hn.ne']
  have strict := strictConvexOn_exp.map_sum_lt (p := z)
    (fun _ _ => inv_pos.mpr hn) mass (fun _ _ => Set.mem_univ _)
    ⟨i, mem_univ i, k, mem_univ k, distinct⟩
  simp only [smul_eq_mul, ← mul_sum] at strict
  simp only [← div_eq_inv_mul] at strict
  have hz : (∑ i, z i) / Fintype.card I = log (b * ∏ i, x i) * p := by
    simp only [z, ← sum_mul, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul,
      ← mul_sum, log_mul hb.ne' hprod.ne', log_prod (fun i _ => (hx i).ne')]
    rw [div_eq_iff hn.ne']
    ring
  rw [hz, ← rpow_def_of_pos (mul_pos hb hprod)] at strict
  apply ((lt_div_iff₀ hn).mp strict).trans_le
  apply sum_le_sum
  intro i _
  rw [rpow_def_of_pos (mul_pos hb (pow_pos (hx i) _)),
    log_mul hb.ne' (pow_pos (hx i) _).ne', log_pow]

variable (M : Model J)

/-- One strictly negative coefficient with nonzero exponent suffices. -/
theorem strict_average {x : I → ℝ} (hx : ∀ i, 0 < x i)
    (active : ∃ j, M.coeff j < 0 ∧ M.power j ≠ 0) {i k : I} (diff : x i ≠ x k) :
    (∑ i, diagonal M I (x i)) / Fintype.card I < objective M x := by
  rw [div_lt_iff₀ (Nat.cast_pos.mpr Fintype.card_pos)]
  simp only [diagonal, objective, sum_const, prod_const, card_univ, nsmul_eq_mul,
    sum_add_distrib, add_mul]
  rw [← mul_sum, sum_comm]
  refine add_lt_add_of_le_of_lt (le_of_eq (by ring)) ?_
  rw [sum_mul]
  obtain ⟨j,hj,hp⟩ := active
  apply sum_lt_sum _ ⟨j, mem_univ j, ?_⟩
  · intro l _
    rw [← mul_sum, mul_assoc]
    exact mul_le_mul_of_nonpos_left (power_average hx (M.scale_pos l) _) (M.coeff_nonpos l)
  · rw [← mul_sum, mul_assoc]
    exact mul_lt_mul_of_neg_left (strict_power_average hx (M.scale_pos j) hp diff) hj

/-- Every minimizer is diagonal, with no uniqueness assumption on the
diagonal minimizer. -/
theorem minimizer_iff {D : Finset ℝ} (hpos : ∀ v ∈ D, 0 < v)
    (active : ∃ j, M.coeff j < 0 ∧ M.power j ≠ 0)
    {x : I → ℝ} (hx : ∀ i, x i ∈ D) :
    (∀ y : I → ℝ, (∀ i, y i ∈ D) → objective M x ≤ objective M y) ↔
    ∃ v ∈ D, x = (fun _ => v) ∧ ∀ w ∈ D, diagonal M I v ≤ diagonal M I w := by
  constructor
  · intro h
    let k := Classical.arbitrary I
    have eq : x = fun _ => x k := by
      funext i
      by_contra diff
      have strict := strict_average M (fun l => hpos _ (hx l)) active diff
      have hsum := sum_le_sum (s := univ) fun l _ =>
        show objective M x ≤ diagonal M I (x l) from h _ (fun _ => hx l)
      rw [div_lt_iff₀ (Nat.cast_pos.mpr Fintype.card_pos), mul_comm] at strict
      rw [sum_const, card_univ, nsmul_eq_mul] at hsum
      exact strict.not_ge hsum
    refine ⟨x k, hx k, eq, fun w hw => ?_⟩
    have hit := h (fun _ => w) (fun _ => hw)
    rwa [eq] at hit
  · rintro ⟨v,_,rfl,hmin⟩ y hy
    exact global_of_diagonal M hpos hmin hy

/-- The least lower endpoint remains a bound even with overlapping
enclosures. Subtracting a uniform error also gives a lower bound for
any evaluation that respects the error estimate. -/
theorem enclosure_bound {D : Finset ℝ} (hpos : ∀ v ∈ D, 0 < v)
    {L : ℝ → ℝ} (lower : ∀ v ∈ D, L v ≤ diagonal M I v)
    {v : ℝ} (least : ∀ w ∈ D, L v ≤ L w) {x : I → ℝ} (hx : ∀ i, x i ∈ D)
    {y ε : ℝ} (err : |objective M x - y| ≤ ε) :
    L v ≤ objective M x ∧ L v - ε ≤ y := by
  have h : L v ≤ objective M x := by
    refine le_trans ?_ (average_le M (fun i => hpos _ (hx i)))
    rw [le_div_iff₀ (Nat.cast_pos.mpr Fintype.card_pos), mul_comm]
    have total := sum_le_sum (s := univ) fun i _ => (least _ (hx i)).trans (lower _ (hx i))
    rwa [sum_const, card_univ, nsmul_eq_mul] at total
  exact ⟨h, by linarith only [h, (abs_le.mp err).2]⟩

/-- Truncated logarithm and its geometric remainder on [1,2]. -/
def logLower (n : ℕ) (m : ℝ) :=
  let r := (m-1)/(m+1)
  2 * ∑ i ∈ range n, r^(2*i+1) / (2*(i:ℝ)+1)

def logUpper (n : ℕ) (m : ℝ) :=
  let r := (m-1)/(m+1)
  logLower n m + 2 * r^(2*n+1) / ((2*(n:ℝ)+1) * (1-r^2))

private theorem log_mantissa {m : ℝ} (hm : m ∈ Set.Icc (1 : ℝ) 2) (n : ℕ) :
    log m ∈ Set.Icc (logLower n m) (logUpper n m) := by
  let r := (m-1)/(m+1)
  have pos : 0 < m+1 := by linarith [hm.1]
  have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr hm.1) pos.le
  have high : r ≤ 1/3 := by
    dsimp [r]
    rw [div_le_iff₀ pos]
    linarith [hm.2]
  have lt : r < 1 := by linarith
  have back : (1+r)/(1-r) = m := by
    rw [div_eq_iff (sub_pos.mpr lt).ne']
    dsimp [r]
    field_simp
    ring
  obtain ⟨lo, hi⟩ := log_tail hr lt n
  rw [back] at lo hi
  exact ⟨sub_nonneg.mp lo, (sub_le_iff_le_add'.mp hi)⟩

/-- Binary reduction of a positive argument, including the reversal of
endpoint order for negative binary exponents. -/
theorem scaled_log {x : ℝ} (hx : 0 < x) (n : ℕ) :
    ∃ (k : ℤ) (m : ℝ), x = 2^k * m ∧ m ∈ Set.Ico (1 : ℝ) 2 ∧
      log x ∈ Set.Icc
        (min (k * logLower n 2) (k * logUpper n 2) + logLower n m)
        (max (k * logLower n 2) (k * logUpper n 2) + logUpper n m) := by
  obtain ⟨k,lo,hi⟩ := exists_mem_Ico_zpow hx (by norm_num : (1 : ℝ) < 2)
  let m := x / 2^k
  have pos : 0 < (2 : ℝ)^k := by positivity
  have eq : x = 2^k * m := (mul_div_cancel₀ _ pos.ne').symm
  have hm : m ∈ Set.Ico (1 : ℝ) 2 := by
    rw [zpow_add₀ (by norm_num : (2 : ℝ) ≠ 0), zpow_one] at hi
    exact ⟨(one_le_div pos).mpr lo, (div_lt_iff₀ pos).mpr (by rwa [mul_comm])⟩
  refine ⟨k, m, eq, hm, ?_⟩
  have h2 := log_mantissa (m := 2) ⟨by norm_num, le_rfl⟩ n
  have h := log_mantissa ⟨hm.1, hm.2.le⟩ n
  rw [eq, log_mul pos.ne' (lt_of_lt_of_le zero_lt_one hm.1).ne', log_zpow]
  rcases le_total 0 (k : ℝ) with hk | hk
  · exact ⟨add_le_add (min_le_of_left_le (mul_le_mul_of_nonneg_left h2.1 hk)) h.1,
      add_le_add (le_max_of_le_right (mul_le_mul_of_nonneg_left h2.2 hk)) h.2⟩
  · exact ⟨add_le_add (min_le_of_right_le (mul_le_mul_of_nonpos_left h2.2 hk)) h.1,
      add_le_add (le_max_of_le_left (mul_le_mul_of_nonpos_left h2.1 hk)) h.2⟩

/-- Restoring the exponential scale by repeated squaring and, for a
negative input, taking the reciprocal with reversed endpoints. -/
theorem scaled_exp {z t : ℝ} {l n : ℕ} (hn : 0 < n)
    (scale : |z| = 2^l * t) (ht : t ∈ Set.Icc (0 : ℝ) (1/2)) :
    let a := ∑ i ∈ range n, t^i / i.factorial
    let b := a + t^n / n.factorial / (1 - t / (n + 1 : ℝ))
    let k : ℕ := 2^l
    exp z ∈ if z < 0 then Set.Icc (b^k)⁻¹ (a^k)⁻¹ else Set.Icc (a^k) (b^k) := by
  intro a b k
  obtain ⟨lo,hi⟩ := exp_tail ht.1 (by linarith [ht.2]) n
  have ha : 0 < a := by
    have pos := ht.1
    refine sum_pos' (fun i _ => by positivity) ⟨0, mem_range.mpr hn, ?_⟩
    simp
  have lower : a ≤ exp t := sub_nonneg.mp lo
  have upper : exp t ≤ b := sub_le_iff_le_add'.mp hi
  have scaled : exp |z| ∈ Set.Icc (a^k) (b^k) := by
    have eq : |z| = (k : ℝ) * t := by simpa [k] using scale
    rw [eq, exp_nat_mul]
    exact ⟨pow_le_pow_left₀ ha.le lower k, pow_le_pow_left₀ (exp_pos t).le upper k⟩
  split
  · next hz =>
    rw [abs_of_neg hz] at scaled
    rw [show exp z = (exp (-z))⁻¹ by rw [exp_neg, inv_inv]]
    exact ⟨inv_anti₀ (exp_pos _) scaled.2,
      inv_anti₀ (pow_pos ha _) scaled.1⟩
  · next hz => rwa [abs_of_nonneg (le_of_not_gt hz)] at scaled

end
end Minlp.DiagonalAttainment
