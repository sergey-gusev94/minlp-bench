module

public import Mathlib.Order.Filter.Ultrafilter.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.LinearAlgebra.Quotient.Basic
public import Mathlib.LinearAlgebra.FiniteDimensional.Basic
public import Mathlib.LinearAlgebra.LinearIndependent.Defs

@[expose] public section

/-!
# Growth classes for semidefinite lift obstructions

Take logarithms along a free ultrafilter. Quotienting by bounded
sequences identifies positive scales whose ratios stay bounded above
and away from zero. Only finitely many scales enter each certificate.
-/

noncomputable section
namespace Minlp.Scale
open Filter

abbrev Seq := ℕ → ℝ
abbrev U : Filter ℕ := (hyperfilter ℕ).toFilter
def NZ (f : Seq) : Prop := ∀ᶠ n in U, f n ≠ 0

def bounded : Submodule ℚ Seq where
  carrier := {f | ∃ c : ℝ, ∀ᶠ n in U, |f n| ≤ c}
  add_mem' := by
    rintro f g ⟨c,h⟩ ⟨d,k⟩
    refine ⟨c+d, ?_⟩
    filter_upwards [h,k] with n a b
    exact (abs_add_le _ _).trans (add_le_add a b)
  zero_mem' := ⟨0, by simp⟩
  smul_mem' := by
    rintro a f ⟨c,h⟩
    refine ⟨|(a : ℝ)| * c, ?_⟩
    filter_upwards [h] with n hn
    simpa only [Pi.smul_apply, Rat.smul_def, smul_eq_mul, abs_mul] using
      mul_le_mul_of_nonneg_left hn (abs_nonneg (a : ℝ))

abbrev Γ := Seq ⧸ bounded

def wt (f : Seq) : Γ := Submodule.Quotient.mk (fun n => Real.log |f n|)

variable {D : Type} [Fintype D]

def form (A : D → D → ℝ) (x : D → ℝ) : ℝ := ∑ i, ∑ j, A i j * x i * x j

def Mono (e : D → ℚ) (y : D → ℝ) : ℝ := ∏ i, (y i) ^ (e i : ℝ)

def Forbidden (A : D → D → ℝ) : Prop :=
  ∀ {I : Type} [Fintype I] {J : I → Type} [∀ i, Fintype (J i)]
    (c : ∀ i, J i → ℝ) (e : ∀ i, J i → D → ℚ),
    (∀ y : D → ℝ, (∀ i, 0 < y i) →
       (∑ i, (∑ j, c i j * Mono (e i j) y)^2) = form A y) → False

variable [DecidableEq D]

def diff (b i : D) : D → ℚ := Pi.single i 1 - Pi.single b 1

structure Scales (b : D) (x : D → Seq) : Prop where
  pos : ∀ i, ∀ᶠ n in U, 0 < x i n
  base : wt (x b) = 0
  independent : LinearIndependent ℚ (fun i : {i : D // i ≠ b} => wt (x i.val))

end Minlp.Scale
