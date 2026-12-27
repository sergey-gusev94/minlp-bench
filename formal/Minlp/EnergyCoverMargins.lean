module

public import Minlp.EnergyCover

@[expose] public section

/-!
# Energy covers with coordinate-dependent margins

The growth, adjusted gap and adjusted weight calculations of
`report/topics/finite-energy-cover/details.tex`. These bounds are at
integer points and do not require a finite bounding box.
-/

noncomputable section
namespace Minlp.EnergyCover
open Finset

variable {I : Type*}

/-- A missed balance in a sufficiently coarse additive lattice is impossible. -/
theorem exact_balance {r g μ : ℝ} (lattice : ∃ k : ℤ, r = g*k) (small : μ < g)
    (near : |r| ≤ μ) : r = 0 := by
  obtain ⟨k, rfl⟩ := lattice
  by_cases eq : k = 0
  · simp [eq]
  have one : 1 ≤ |(k : ℝ)| := by exact_mod_cast Int.one_le_abs eq
  have pos := (abs_nonneg _).trans (near.trans small.le)
  rw [abs_mul, abs_of_nonneg pos] at near
  exact (small.not_ge ((le_mul_of_one_le_right pos one).trans near)).elim

/-- A common divisor is required for the right side as well as the coefficients. -/
theorem balance_lattice (S : Finset I) (x : I → ℤ) {a : I → ℝ} {b g : ℝ}
    (ha : ∀ i ∈ S, ∃ n : ℤ, a i = g*n) (hb : ∃ n : ℤ, b = g*n) :
    ∃ k : ℤ, (∑ i ∈ S, a i * x i) - b = g*k := by
  choose! n hn using ha
  obtain ⟨m, rfl⟩ := hb
  refine ⟨(∑ i ∈ S, n i * x i) - m, ?_⟩
  push_cast
  rw [mul_sub, mul_sum]
  congr 1
  exact sum_congr rfl fun i hi => by rw [hn i hi, mul_assoc]

theorem bound_allowance (b : ℝ) :
    0.000001 + 0.0001 * |b| ≤ 2*(0.0001+0.00001)*max 1 |b| := by
  linarith only [le_max_right 1 |b|, le_max_left (1:ℝ) |b|]

def growth (α γ x : ℝ) := α * x^2 + γ * |x|

def discount (α γ c : ℝ) := α * (2 * |c| + 1) + γ

private theorem abs_le_square (h : ℤ) : |(h : ℝ)| ≤ (h : ℝ)^2 := by
  by_cases eq : h = 0
  · simp [eq]
  have one : 1 ≤ |(h : ℝ)| := by exact_mod_cast Int.one_le_abs eq
  simpa [← sq] using le_mul_of_one_le_right (abs_nonneg (h : ℝ)) one

/-- The extra allowance relative to the center can be charged to
the squared displacement, even when the center is nonzero. -/
theorem growth_bound {α γ : ℝ} (ha : 0 ≤ α) (hg : 0 ≤ γ) (c : ℝ) (h : ℤ) :
    growth α γ (c+h) ≤ growth α γ c + discount α γ c * (h : ℝ)^2 := by
  have cross : c*h ≤ |c| * (h : ℝ)^2 := by
    apply (le_abs_self _).trans
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (abs_le_square h) (abs_nonneg c)
  have linear := (abs_add_le c (h : ℝ)).trans (add_le_add le_rfl (abs_le_square h))
  unfold growth discount
  linarith only [mul_le_mul_of_nonneg_left cross ha, mul_le_mul_of_nonneg_left linear hg]

/-- Use the reduced weights and the enlarged budget in the four-cycle
theorem. The threshold tests there apply to these new weights. -/
theorem adjusted_weights {S : Finset I} {α γ w : I → ℝ} {c h : I → ℤ} {B μ : ℝ}
    (ha : ∀ i ∈ S, 0 ≤ α i) (hg : ∀ i ∈ S, 0 ≤ γ i)
    (fit : (∑ i ∈ S, w i * (h i : ℝ)^2) ≤
      B + μ + ∑ i ∈ S, growth (α i) (γ i) (↑(c i + h i : ℤ))) :
    (∑ i ∈ S, (w i - discount (α i) (γ i) (c i)) * (h i : ℝ)^2) ≤
      B + μ + ∑ i ∈ S, growth (α i) (γ i) (c i) := by
  simp only [Int.cast_add] at fit
  have le := sum_le_sum (s := S) fun i hi =>
    growth_bound (ha i hi) (hg i hi) (c i) (h i)
  rw [sum_add_distrib] at le
  simp only [sub_mul, sum_sub_distrib]
  linarith only [fit, le]

section Gaps
variable {p : Quadratic ℝ} {α γ : ℝ} {D : Set ℤ} {t x : ℤ}

def adjusted (p : Quadratic ℝ) (α γ : ℝ) (x : ℤ) :=
  p.eval x - growth α γ x

/-- The directional first difference of the quadratic less the worst
increase of the absolute-value term for a unit move. -/
def stepGap (p : Quadratic ℝ) (α γ : ℝ) (t z : ℤ) :=
  p.eval z - p.eval t - α * ((z : ℝ)^2 - (t : ℝ)^2) - γ

theorem adjusted_gap (ha : α < p.a) (hg : 0 ≤ γ) (hd : D.OrdConnected)
    (ht : t ∈ D) (hx : x ∈ D) (ne : x ≠ t) {B : ℝ} (hb : 0 ≤ B)
    (test : ∀ z ∈ D, z = t - 1 ∨ z = t + 1 → B < stepGap p α γ t z) :
    B < adjusted p α γ x - adjusted p α γ t := by
  have le : |(x : ℝ)| ≤ |(t : ℝ)| + |(x : ℝ) - t| := by
    simpa using abs_add_le (t : ℝ) ((x : ℝ)-t)
  have err := mul_le_mul_of_nonneg_left le hg
  have one : 1 ≤ |(x : ℝ) - t| := by exact_mod_cast Int.one_le_abs (sub_ne_zero.mpr ne)
  have quad : |(x : ℝ) - t| ≤ ((x : ℝ)-t)^2 := by
    simpa using abs_le_square (x-t)
  have extra := mul_le_mul_of_nonneg_left quad (sub_nonneg.mpr ha.le)
  have step (z : ℤ) (hz : z ∈ D) (side : z = t-1 ∨ z = t+1) :
      B < stepGap p α γ t z * |(x : ℝ)-t| :=
    (test z hz side).trans_le (le_mul_of_one_le_right (hb.trans (test z hz side).le) one)
  unfold adjusted growth Quadratic.eval
  rcases ne.lt_or_gt with lt | lt
  · have h := step (t-1) (hd.out hx ht ⟨by omega, by omega⟩) (Or.inl rfl)
    unfold stepGap Quadratic.eval at h
    push_cast at h
    rw [abs_of_neg (sub_neg.mpr (by exact_mod_cast lt : (x : ℝ) < t))] at err h extra
    linarith only [err, h, extra]
  · have h := step (t+1) (hd.out ht hx ⟨by omega, by omega⟩) (Or.inr rfl)
    unfold stepGap Quadratic.eval at h
    push_cast at h
    rw [abs_of_pos (sub_pos.mpr (by exact_mod_cast lt : (t : ℝ) < x))] at err h extra
    linarith only [err, h, extra]

end Gaps

/-- Subtracting the coordinate allowances from the summands and the
constant allowance from the offset enlarges the budget exactly by the
margin at the center. Only neighboring directions need to be checked. -/
theorem adjusted_singleton [Fintype I] {D : I → Set ℤ} {p : I → Quadratic ℝ}
    {t : I → ℤ} {c μ : ℝ} {α γ : I → ℝ}
    (ha : ∀ i, α i < (p i).a) (hg : ∀ i, 0 ≤ γ i) (hd : ∀ i, (D i).OrdConnected)
    (ht : ∀ i, t i ∈ D i)
    (budget : 0 ≤ value μ (fun i z => growth (α i) (γ i) z) t -
      value c (fun i z => (p i).eval z) t)
    (test : ∀ i, ∀ z ∈ D i, z = t i - 1 ∨ z = t i + 1 →
      value μ (fun j y => growth (α j) (γ j) y) t - value c (fun j y => (p j).eval y) t <
        stepGap (p i) (α i) (γ i) (t i) z) (x : I → ℤ) :
    ((∀ i, x i ∈ D i) ∧ value c (fun i z => (p i).eval z) x ≤
      value μ (fun i z => growth (α i) (γ i) z) x) ↔ x = t := by
  have eq (y : I → ℤ) : value (c-μ) (fun i => adjusted (p i) (α i) (γ i)) y =
      value c (fun i z => (p i).eval z) y - value μ (fun i z => growth (α i) (γ i) z) y := by
    simp only [value, adjusted, sum_sub_distrib]
    ring
  rw [← sub_nonpos, ← eq]
  refine singleton ht (by rw [eq]; linarith only [budget]) ?_ x
  intro i z hz ne
  rw [eq, neg_sub]
  exact adjusted_gap (ha i) (hg i) (hd i) (ht i) hz ne budget (test i)

end Minlp.EnergyCover
