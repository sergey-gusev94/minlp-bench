module

public import Minlp.LogSpace

@[expose] public section

/-!
# Physical-coordinate curvature of positive monomials

The curvature test in the appendix to `log-space-monomials`. We prove the
matrix inequality by completing a square. A global support inequality gives
convexity directly, including real exponents and zero exponents.
-/

noncomputable section
namespace Minlp.LogSpace
open Real Finset

variable {I : Type*} [Fintype I]

/-- Either every power is nonpositive, or their sum is at least one
and at most one variable can have a positive power. -/
def Curvature (a : I → ℝ) :=
  (∀ i, a i ≤ 0) ∨ ∃ p, 1 ≤ ∑ i, a i ∧ ∀ i, i ≠ p → a i ≤ 0

/-- The quadratic form of aaᵀ − diag(a) is nonnegative. -/
theorem exponent_psd {a : I → ℝ} (ha : Curvature a) (v : I → ℝ) :
    (∑ i, a i * v i ^ 2) ≤ (∑ i, a i * v i) ^ 2 := by
  rcases ha with h | ⟨p, hs, h⟩
  · exact (sum_nonpos fun i _ => mul_nonpos_of_nonpos_of_nonneg (h i) (sq_nonneg _)).trans
      (sq_nonneg _)
  have hneg : (∑ i, a i * (v i - v p)^2) ≤ 0 := by
    apply sum_nonpos
    intro i _
    by_cases he : i = p
    · simp [he]
    exact mul_nonpos_of_nonpos_of_nonneg (h i he) (sq_nonneg _)
  have hdec :
      (∑ i, a i * (v i - v p)^2) =
        (∑ i, a i * v i^2) - 2 * (∑ i, a i * v i) * v p + (∑ i, a i) * v p^2 := by
    rw [mul_sum, sum_mul, sum_mul, ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intros
    ring
  linarith only [hdec, hneg, mul_le_mul_of_nonneg_right hs (sq_nonneg (v p)),
    sq_nonneg ((∑ i, a i * v i) - v p)]

private theorem weighted_log {a r : I → ℝ} (ha : Curvature a) (hr : ∀ i, 0 < r i)
    {q : ℝ} (hq : 0 < q) (he : log q = ∑ i, a i * log (r i)) :
    (∑ i, a i * (r i - 1)) ≤ q - 1 := by
  obtain ⟨c, hc, hsign, hbase⟩ :
      ∃ c : ℝ, 0 < c ∧ (∀ i, a i ≤ 0 ∨ r i = c) ∧ (c = 1 ∨ 1 ≤ ∑ i, a i) := by
    rcases ha with h | ⟨p, hs, h⟩
    · exact ⟨1, one_pos, fun i => .inl (h i), .inl rfl⟩
    exact ⟨r p, hr p, fun i => or_iff_not_imp_right.mpr fun hn =>
      h i (fun e => hn (congrArg r e)), .inr hs⟩
  have hterm (i : I) : a i * (r i - c) ≤ a i * ((log (r i) - log c)*c) := by
    rcases hsign i with hi|hi
    · apply mul_le_mul_of_nonpos_left _ hi
      have h := log_le_sub_one_of_pos (div_pos (hr i) hc)
      rw [log_div (hr i).ne' hc.ne', div_sub_one hc.ne'] at h
      exact (le_div_iff₀ hc).mp h
    · simp [hi]
  have ht := sum_le_sum (s := univ) (fun i _ => hterm i)
  simp only [← mul_assoc, mul_sub, sum_sub_distrib, ← sum_mul, ← he] at ht
  have hb : ((∑ i, a i) - 1) * (c - 1) ≤ ((∑ i, a i) - 1) * (log c * c) := by
    rcases hbase with rfl|hs
    · simp
    apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr hs)
    have h := mul_le_mul_of_nonneg_right (one_sub_inv_le_log_of_pos hc) hc.le
    rwa [sub_mul, one_mul, inv_mul_cancel₀ hc.ne'] at h
  have hh := log_le_sub_one_of_pos (div_pos hq hc)
  rw [log_div hq.ne' hc.ne', div_sub_one hc.ne'] at hh
  simp only [mul_sub, sum_sub_distrib, mul_one]
  linarith only [ht, hb, (le_div_iff₀ hc).mp hh]

private theorem eval_log (m : Atom I) {x : I → ℝ} (h : ∀ i, 0 < x i) :
    0 < m.eval x ∧ log (m.eval x) = m.lin (log ∘ x) := by
  have he : (fun i => exp ((log ∘ x) i)) = x := funext fun i => exp_log (h i)
  have e := m.eval_exp (log ∘ x)
  rw [he] at e
  rw [e, log_exp]
  exact ⟨exp_pos _, rfl⟩

theorem physical_support (m : Atom I) (ha : Curvature m.power)
    {x y : I → ℝ} (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i) :
    (∑ i, m.power i * (y i / x i - 1)) ≤ m.eval y / m.eval x - 1 := by
  obtain ⟨xpos, ex⟩ := eval_log m hx
  obtain ⟨ypos, ey⟩ := eval_log m hy
  apply weighted_log (r := fun i => y i / x i) ha (fun i => div_pos (hy i) (hx i))
    (div_pos ypos xpos)
  rw [log_div ypos.ne' xpos.ne', ex, ey, Atom.lin, affine, affine, add_sub_add_left_eq_sub,
    ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  rw [log_div (hy i).ne' (hx i).ne', mul_sub]
  rfl

theorem physical_convex (m : Atom I) (ha : Curvature m.power) :
    ConvexOn ℝ {x : I → ℝ | ∀ i, 0 < x i} m.eval := by
  have hc : Convex ℝ {x : I → ℝ | ∀ i, 0 < x i} := by
    intro x hx y hy s t hs ht hst i
    exact (convex_Ioi (𝕜 := ℝ) (0 : ℝ)) (hx i) (hy i) hs ht hst
  refine ⟨hc, ?_⟩
  intro x hx y hy s t hs ht hst
  let z := s • x + t • y
  have hz : ∀ i, 0 < z i := hc hx hy hs ht hst
  have h₁ := mul_le_mul_of_nonneg_left (physical_support m ha hz hx) hs
  have h₂ := mul_le_mul_of_nonneg_left (physical_support m ha hz hy) ht
  have hsums : s * (∑ i, m.power i * (x i / z i - 1)) +
      t * (∑ i, m.power i * (y i / z i - 1)) = 0 := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    apply sum_eq_zero
    intro i _
    have he : s * (x i / z i) + t * (y i / z i) = 1 := by
      rw [← mul_div_assoc, ← mul_div_assoc, ← add_div]
      exact div_self (hz i).ne'
    linarith only [congrArg (fun q => m.power i * q) he,
      congrArg (fun q => m.power i * q) hst]
  have hle : 1 ≤ (s * m.eval x + t * m.eval y) / m.eval z := by
    rw [add_div, mul_div_assoc, mul_div_assoc t]
    linarith only [h₁, h₂, hsums, hst]
  rw [le_div_iff₀ (eval_log m hz).1, one_mul] at hle
  exact hle

end Minlp.LogSpace
