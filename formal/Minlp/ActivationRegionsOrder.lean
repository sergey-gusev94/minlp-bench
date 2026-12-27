module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Comparing irrational activation events with rational arithmetic

A coefficient pair represents a sum A + B√d over the remaining radicals.
Signs reduce recursively by squaring only after determining the signs of
both summands. This also detects exact ties when radicals are dependent.
-/

namespace Minlp.ActivationCovers.Regions.Radicals

abbrev Coeff : List ℚ → Type
  | [] => ℚ
  | _::l => Coeff l × Coeff l

noncomputable def value : (l : List ℚ) → Coeff l → ℝ
  | [], x => (x : ℚ)
  | d::l, x => value l x.1 + value l x.2 * Real.sqrt (d : ℝ)

def add : (l : List ℚ) → Coeff l → Coeff l → Coeff l
  | [], x, y => (x : ℚ) + (y : ℚ)
  | _::l, x, y => (add l x.1 y.1, add l x.2 y.2)

def scale (a : ℚ) : (l : List ℚ) → Coeff l → Coeff l
  | [], x => a * (x : ℚ)
  | _::l, x => (scale a l x.1,scale a l x.2)

def mul : (l : List ℚ) → Coeff l → Coeff l → Coeff l
  | [], x, y => (x : ℚ) * (y : ℚ)
  | d::l, x, y => (add l (mul l x.1 y.1) (scale (max d 0) l (mul l x.2 y.2)),
      add l (mul l x.1 y.2) (mul l x.2 y.1))

theorem value_add (l : List ℚ) (x y : Coeff l) : value l (add l x y) = value l x + value l y := by
  induction l with
  | nil => exact Rat.cast_add (α := ℝ) x y
  | cons d l ih =>
    simp only [add,value,ih]
    ring

theorem value_scale (a : ℚ) (l : List ℚ) (x : Coeff l) :
    value l (scale a l x) = a * value l x := by
  induction l with
  | nil => exact Rat.cast_mul (α := ℝ) a x
  | cons d l ih =>
    simp only [scale,value,ih]
    ring

theorem sqrt_sq (d : ℚ) : (Real.sqrt (d : ℝ))^2 = (↑(max d 0) : ℝ) := by
  rcases le_total 0 d with h|h
  · rw [max_eq_left h, Real.sq_sqrt (by exact_mod_cast h)]
  · rw [max_eq_right h, Real.sqrt_eq_zero_of_nonpos (by exact_mod_cast h)]
    simp

theorem value_mul (l : List ℚ) (x y : Coeff l) : value l (mul l x y) = value l x * value l y := by
  induction l with
  | nil => exact Rat.cast_mul (α := ℝ) x y
  | cons d l ih =>
    simp only [mul,value,value_add,value_scale,ih,← sqrt_sq]
    ring

def nonneg : (l : List ℚ) → Coeff l → Bool
  | [], x => decide (0 ≤ (x : ℚ))
  | d::l, x =>
    let aa := mul l x.1 x.1
    let bb := scale (max d 0) l (mul l x.2 x.2)
    if nonneg l x.1 then
      nonneg l x.2 || nonneg l (add l aa (scale (-1) l bb))
    else
      nonneg l x.2 && nonneg l (add l bb (scale (-1) l aa))

private theorem sign_rule (a b r : ℝ) (hr : 0 ≤ r) :
    (if 0 ≤ a then 0 ≤ b ∨ 0 ≤ a*a + (-1)*(r^2*(b*b))
     else 0 ≤ b ∧ 0 ≤ r^2*(b*b) + (-1)*(a*a)) ↔ 0 ≤ a + b*r := by
  by_cases ha : 0 ≤ a
  · rw [ite_eq_left ha]
    by_cases hb : 0 ≤ b
    · exact iff_of_true (.inl hb) (add_nonneg ha (mul_nonneg hb hr))
    rw [or_iff_right hb,← neg_le_iff_add_nonneg (a := b*r) (b := a),← sq_le_sq₀
      (neg_nonneg.mpr (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge hb) hr)) ha]
    constructor <;> intro h <;> linarith
  rw [ite_eq_right ha]
  by_cases hb : 0 ≤ b
  · rw [and_iff_right hb,← neg_le_iff_add_nonneg' (a := a) (b := b*r),← sq_le_sq₀
      (neg_nonneg.mpr (le_of_not_ge ha)) (mul_nonneg hb hr)]
    constructor <;> intro h <;> linarith
  exact iff_of_false (fun h => hb h.1) (not_le.mpr
    (add_neg_of_neg_of_nonpos (lt_of_not_ge ha)
      (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge hb) hr)))

theorem nonneg_iff (l : List ℚ) (x : Coeff l) : nonneg l x ↔ 0 ≤ value l x := by
  induction l with
  | nil =>
    change decide (0 ≤ (x : ℚ)) = true ↔ 0 ≤ ((x : ℚ) : ℝ)
    simp
  | cons d l ih =>
    rw [value,← sign_rule _ _ _ (Real.sqrt_nonneg _)]
    by_cases h : 0 ≤ value l x.1 <;>
      simp only [nonneg,ih,h,↓reduceIte, Bool.or_eq_true, Bool.and_eq_true,
        value_add,value_scale,value_mul,Rat.cast_neg,Rat.cast_one,← sqrt_sq]

end Minlp.ActivationCovers.Regions.Radicals
