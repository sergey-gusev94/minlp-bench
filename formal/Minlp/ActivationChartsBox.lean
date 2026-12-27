module

public import Minlp.BoxRational
public import Minlp.QuadraticBox

@[expose] public section

/-!
# Regular box optima for activation charts

In `indicator-activation-covers`, fixing a hub point leaves a rational
quadratic matrix with a potentially irrational linear field. The box
can have zero-width coordinates. Representing this quadratic in
`QuadraticBox` provides an optimizer with a nonsingular free block,
even when the full matrix is singular.
-/

noncomputable section
namespace Minlp.ActivationCharts
open Finset Set Filter Topology ContinuousLinearMap

variable {I : Type*} [Fintype I] (Q : I → I → ℚ) (p l u : I → ℝ)

def cost (y : I → ℝ) : ℝ :=
  ∑ i, y i * ((∑ j, (Q i j : ℝ) * y j) - 2 * p i)

private def mat : (I → ℝ) →L[ℝ] (I → ℝ) →L[ℝ] ℝ :=
  ∑ i, (proj i).smulRight (∑ j, (Q i j : ℝ) • (proj j : (I → ℝ) →L[ℝ] ℝ))

private theorem mat_apply (x y : I → ℝ) :
    mat Q x y = ∑ i, x i * ∑ j, (Q i j : ℝ) * y j := by
  simp only [mat, _root_.sum_apply, smulRight_apply, proj_apply,
    _root_.smul_apply, smul_eq_mul]

private def model (symm : ∀ i j, Q i j = Q j i) : QuadraticBox.Model I where
  c := 0
  g := ∑ i, (-p i) • (proj i : (I → ℝ) →L[ℝ] ℝ)
  H := mat Q
  symm := by
    intro x y
    simp only [mat_apply, mul_sum]
    rw [Finset.sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [symm j i]
    ring

private theorem value_eq (symm : ∀ i j, Q i j = Q j i) (x : I → ℝ) :
    cost Q p x = 2 * QuadraticBox.value (model Q p symm) x := by
  simp only [cost, QuadraticBox.value, model, mat_apply, _root_.sum_apply,
    _root_.smul_apply, smul_eq_mul, proj_apply, zero_add]
  rw [mul_add, mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0), mul_sum, ← sum_add_distrib]
  exact sum_congr rfl fun i _ => by ring

private theorem along (symm : ∀ i j, Q i j = Q j i) (x d : I → ℝ) (t : ℝ) :
    cost Q p (x + t • d) = cost Q p x +
      2*t * (∑ i, d i * ((∑ j, (Q i j : ℝ) * x j) - p i)) + t^2 * mat Q d d := by
  let A := model Q p symm
  have e : (∑ i, d i * ((∑ j, (Q i j : ℝ) * x j) - p i)) = A.H d x + A.g d := by
    simp only [A, model, mat_apply, _root_.sum_apply,
      _root_.smul_apply, proj_apply, smul_eq_mul, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [value_eq Q p symm, value_eq Q p symm, e]
  change 2 * QuadraticBox.value A (x + t • d) =
    2 * QuadraticBox.value A x + 2*t*(A.H d x + A.g d) + t^2 * A.H d d
  simp only [QuadraticBox.value, map_add, map_smul, _root_.add_apply,
    _root_.smul_apply, smul_eq_mul, A.symm x d]
  ring

/-- The sign conditions certify global optimality for positive semidefinite Q. -/
theorem signs_min (symm : ∀ i j, Q i j = Q j i) (psd : BoxRational.PSD Q)
    (x : I → ℝ) (_hx : x ∈ Icc l u)
    (hlo : ∀ i, x i < u i → 0 ≤ (∑ j, (Q i j : ℝ) * x j) - p i)
    (hhi : ∀ i, l i < x i → (∑ j, (Q i j : ℝ) * x j) - p i ≤ 0) :
    ∀ y ∈ Icc l u, cost Q p x ≤ cost Q p y := by
  intro y hy
  have terms : 0 ≤ ∑ i, (y-x) i * ((∑ j, (Q i j : ℝ) * x j) - p i) := by
    refine sum_nonneg fun i _ => ?_
    rw [Pi.sub_apply]
    rcases lt_trichotomy (y i) (x i) with h|h|h
    · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h.le) (hhi i ((hy.1 i).trans_lt h))
    · rw [h, sub_self, zero_mul]
    exact mul_nonneg (sub_nonneg.mpr h.le) (hlo i (h.trans_le (hy.2 i)))
  have eq := along Q p symm x (y-x) 1
  rw [one_smul, add_sub_cancel, mat_apply] at eq
  linarith only [eq, terms, psd (y-x)]

private theorem direction (symm : ∀ i j, Q i j = Q j i)
    (x : I → ℝ) (hx : x ∈ Icc l u) (hm : ∀ y ∈ Icc l u, cost Q p x ≤ cost Q p y)
    (d : I → ℝ) (lo : ∀ i, x i = l i → 0 ≤ d i) (hi : ∀ i, x i = u i → d i ≤ 0) :
    0 ≤ ∑ i, d i * ((∑ j, (Q i j : ℝ) * x j) - p i) := by
  by_contra! hn
  have box : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ i, x i + t * d i ∈ Icc (l i) (u i) := by
    apply eventually_all.mpr
    intro i
    have left := small_step (x i - l i) (d i) (sub_nonneg.mpr (hx.1 i))
      (fun h => lo i (sub_eq_zero.mp h))
    have right := small_step (u i - x i) (-d i) (sub_nonneg.mpr (hx.2 i))
      (fun h => neg_nonneg.mpr (hi i (sub_eq_zero.mp h).symm))
    filter_upwards [left, right] with t h₁ h₂
    constructor <;> linarith
  have descent := small_step _ (-(mat Q d d)) (neg_pos.mpr hn).le
    (fun e => ((neg_pos.mpr hn).ne' e).elim)
  obtain ⟨t, ⟨hbox, ht⟩, hpos⟩ :=
    ((box.and descent).and (self_mem_nhdsWithin (s := Ioi (0 : ℝ)))).exists
  have h := hm (x + t • d) ⟨fun i => (hbox i).1, fun i => (hbox i).2⟩
  rw [along Q p symm] at h
  change 0 < t at hpos
  linarith only [h, mul_lt_mul_of_pos_left hn hpos, mul_nonneg hpos.le ht]

/-- Select a global minimum whose free-coordinate principal block is
injective. Positive semidefiniteness is needed only for the converse
certificate in `signs_min`. -/
theorem exists_regular (symm : ∀ i j, Q i j = Q j i) (_psd : BoxRational.PSD Q)
    (hbox : l ≤ u) :
    ∃ x ∈ Icc l u,
      (∀ i, x i < u i → 0 ≤ (∑ j, (Q i j : ℝ) * x j) - p i) ∧
      (∀ i, l i < x i → (∑ j, (Q i j : ℝ) * x j) - p i ≤ 0) ∧
      (∀ v : I → ℝ, (∀ i, x i = l i ∨ x i = u i → v i = 0) →
        (∀ i, l i < x i → x i < u i → ∑ j, (Q i j : ℝ) * v j = 0) → v = 0) := by
  classical
  let A := model Q p symm
  obtain ⟨x, ⟨hx, _, regular⟩, hmin⟩ :=
    QuadraticBox.exists_minimizing_candidate A hbox
  have hm (y : I → ℝ) (hy : y ∈ Icc l u) : cost Q p x ≤ cost Q p y := by
    rw [value_eq Q p symm, value_eq Q p symm]
    exact mul_le_mul_of_nonneg_left (isMinOn_iff.mp hmin y hy) zero_le_two
  have test := direction Q p l u symm x hx hm
  refine ⟨x, hx, fun i hi => ?_, fun i hi => ?_, ?_⟩
  · have h := test (Pi.single i 1)
      (by intro j _; simp [Pi.single_apply]; split <;> simp)
      (by
        intro j hj
        by_cases e : j = i
        · exact (hi.ne (e ▸ hj)).elim
        · simp [e])
    simpa [Pi.single_apply, ite_mul] using h
  · have h := test (Pi.single i (-1))
      (by
        intro j hj
        by_cases e : j = i
        · exact (hi.ne' (e ▸ hj)).elim
        · simp [e])
      (by intro j _; simp [Pi.single_apply]; split <;> simp)
    simpa [Pi.single_apply, ite_mul] using h
  intro v fixed free
  apply regular v fixed
  intro e he
  rw [A.symm v e]
  change mat Q e v = 0
  rw [mat_apply]
  refine sum_eq_zero fun i _ => ?_
  by_cases hi : x i = l i ∨ x i = u i
  · exact mul_eq_zero_of_left (he i hi) _
  have hl := lt_of_le_of_ne (hx.1 i) (fun h => hi (.inl h.symm))
  have hu := lt_of_le_of_ne (hx.2 i) (fun h => hi (.inr h))
  exact mul_eq_zero_of_right _ (free i hl hu)

end Minlp.ActivationCharts
