module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Shared polar products and certified cone supports

See Supplement A, `polar-pair-cones`. The scale and angle are real values at the
original point. In particular, the orientation acts on the whole angle. The
square lifts in the exact identities below are values of the square expressions.
-/

noncomputable section
open Real

namespace Minlp.PolarPairs

/-- Each angle key has a unique extension. Arbitrary downstream expressions,
including constraints and the objective, see the original oriented products. -/
theorem sharing (r φ : ℝ) :
    ∃! w : ℝ × ℝ, w.1 = r * cos φ ∧ w.2 = r * sin φ ∧
      ∀ σ : ℝ, σ = 1 ∨ σ = -1 →
        ∀ (α β : ℝ) (f : ℝ → ℝ → ℝ),
          f (α * r * cos (σ * φ)) (β * r * sin (σ * φ)) =
            f (α * w.1) (σ * β * w.2) := by
  refine ⟨(r * cos φ, r * sin φ), ⟨rfl, rfl, ?_⟩, fun _ h => Prod.ext h.1 h.2.1⟩
  rintro _ (rfl | rfl) α β f <;> simp [mul_assoc]

theorem links (r φ : ℝ) {σ τ : ℝ} (hσ : σ = 1 ∨ σ = -1) (hτ : τ = 1 ∨ τ = -1) :
    r * cos (σ * φ) = r * cos (τ * φ) ∧
      r * sin (σ * φ) = σ * τ * (r * sin (τ * φ)) := by
  rcases hσ with rfl | rfl <;> rcases hτ with rfl | rfl <;> simp

theorem radius (r φ : ℝ) : (r * cos φ)^2 + (r * sin φ)^2 = r^2 := by
  rw [mul_pow, mul_pow, ← mul_add, cos_sq_add_sin_sq, mul_one]

/-- The two-factor identity also covers a signed switch. -/
theorem switched_identity (z x y φ : ℝ) :
    (z * (x*y*cos φ))^2 + (z * (x*y*sin φ))^2 = (z*x^2) * (z*y^2) := by
  rw [mul_pow, mul_pow z, ← mul_add, radius]
  ring

def Cone (p q u v : ℝ) : Prop := 0 ≤ u ∧ 0 ≤ v ∧ p^2 + q^2 ≤ u*v

theorem graph (x y φ : ℝ) : Cone (x*y*cos φ) (x*y*sin φ) (x^2) (y^2) :=
  ⟨sq_nonneg _, sq_nonneg _, by rw [radius, mul_pow]⟩

theorem switched_graph {z : ℝ} (hz : 0 ≤ z) (x y φ : ℝ) :
    Cone (z * (x*y*cos φ)) (z * (x*y*sin φ)) (z*x^2) (z*y^2) :=
  ⟨mul_nonneg hz (sq_nonneg _), mul_nonneg hz (sq_nonneg _),
    (switched_identity z x y φ).le⟩

variable {p q u v a b c t : ℝ}

theorem Cone.zero (h : Cone p q u v) (hz : u = 0 ∨ v = 0) : p = 0 ∧ q = 0 := by
  have hle := h.2.2
  rw [mul_eq_zero.mpr hz] at hle
  constructor <;> nlinarith [sq_nonneg p, sq_nonneg q]

theorem Cone.scale (h : Cone p q u v) (ht : 0 ≤ t) :
    Cone (t*p) (t*q) (t*u) (t*v) := by
  refine ⟨mul_nonneg ht h.1, mul_nonneg ht h.2.1, ?_⟩
  linear_combination t^2 * h.2.2

/-- The three-dimensional support direction is tested in squared norm. -/
def UnitBall (a b c : ℝ) : Prop := a^2 + b^2 + c^2 ≤ 1

theorem grid (i j k : ℤ) (h : i^2 + j^2 + k^2 ≤ 2^32) :
    UnitBall (i / (2:ℝ)^16) (j / (2:ℝ)^16) (k / (2:ℝ)^16) := by
  have h' : (i:ℝ)^2 + (j:ℝ)^2 + (k:ℝ)^2 ≤ 2^32 := by exact_mod_cast h
  unfold UnitBall
  rw [div_pow, div_pow, div_pow, ← add_div, ← add_div, div_le_iff₀ (by positivity)]
  rwa [one_mul, ← pow_mul]

/-- Cauchy–Schwarz in the coordinates used by the LP rows. -/
theorem direction_le {x y z : ℝ} (d : UnitBall a b c) (ht : 0 ≤ t)
    (h : x^2+y^2+z^2 ≤ t^2) : a*x + b*y + c*z ≤ t := by
  rcases ht.eq_or_lt with he | ht
  · subst t
    have hx : x = 0 := by nlinarith [sq_nonneg y, sq_nonneg z]
    have hy : y = 0 := by nlinarith [sq_nonneg x, sq_nonneg z]
    have hz : z = 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
    simp [hx, hy, hz]
  apply le_of_mul_le_mul_left _ (show 0 < 2*t by positivity)
  unfold UnitBall at d
  linear_combination h + t^2 * d + sq_nonneg (x-t*a) + sq_nonneg (y-t*b) + sq_nonneg (z-t*c)

/-- Normalization maximizes the support value, including at the zero vector
where Lean's division by zero returns the zero direction. -/
theorem best_direction (x y z : ℝ) :
    let n := √(x^2+y^2+z^2)
    UnitBall (x/n) (y/n) (z/n) ∧ (x/n)*x+(y/n)*y+(z/n)*z = n ∧
      ∀ a b c, UnitBall a b c → a*x + b*y + c*z ≤ n := by
  intro n
  have hn : n^2 = x^2+y^2+z^2 := Real.sq_sqrt (by positivity)
  refine ⟨?_, ?_, fun _ _ _ d => direction_le d (Real.sqrt_nonneg _) hn.ge⟩
  · unfold UnitBall
    rw [div_pow, div_pow, div_pow, ← add_div, ← add_div, ← hn]
    exact div_self_le_one _
  · rw [div_mul_eq_mul_div, div_mul_eq_mul_div, div_mul_eq_mul_div,
      ← add_div, ← add_div, ← sq, ← sq, ← sq, ← hn]
    by_cases h : n = 0
    · simp [h]
    · field_simp

theorem norm_iff (ht : 0 ≤ t) (x y z : ℝ) :
    x^2+y^2+z^2 ≤ t^2 ↔ ∀ a b c, UnitBall a b c → a*x+b*y+c*z ≤ t := by
  refine ⟨fun h _ _ _ d => direction_le d ht h, fun h => ?_⟩
  obtain ⟨hd, he, _⟩ := best_direction x y z
  exact (Real.sqrt_le_iff.mp (he ▸ h _ _ _ hd)).2

def row (a b c p q u v : ℝ) := 2*a*p + 2*b*q + (c-1)*u - (c+1)*v

/-- Exact equivalence with the Lorentz cone and with all linear supports. -/
theorem rotated (hu : 0 ≤ u) (hv : 0 ≤ v) :
    Cone p q u v ↔ √((2*p)^2+(2*q)^2+(u-v)^2) ≤ u+v := by
  simp only [Cone, hu, hv, Real.sqrt_le_iff, add_nonneg hu hv, true_and]
  constructor <;> intro h <;> linarith

theorem supports (hu : 0 ≤ u) (hv : 0 ≤ v) :
    Cone p q u v ↔ ∀ a b c, UnitBall a b c → row a b c p q u v ≤ 0 := by
  rw [rotated hu hv, Real.sqrt_le_iff, and_iff_right (add_nonneg hu hv),
    norm_iff (add_nonneg hu hv)]
  unfold row
  constructor <;> intro h a b c d <;> linarith only [h a b c d]

theorem Cone.mix {p' q' u' v' s : ℝ} (h : Cone p q u v) (h' : Cone p' q' u' v')
    (ht : 0 ≤ t) (hs : 0 ≤ s) :
    Cone (t*p+s*p') (t*q+s*q') (t*u+s*u') (t*v+s*v') := by
  apply (supports (add_nonneg (mul_nonneg ht h.1) (mul_nonneg hs h'.1))
    (add_nonneg (mul_nonneg ht h.2.1) (mul_nonneg hs h'.2.1))).mpr
  intro a b c d
  have h₁ := (supports h.1 h.2.1).mp h a b c d
  have h₂ := (supports h'.1 h'.2.1).mp h' a b c d
  unfold row at *
  linear_combination t * h₁ + s * h₂

end Minlp.PolarPairs
