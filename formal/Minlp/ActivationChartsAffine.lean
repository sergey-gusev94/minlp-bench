module

public import Minlp.ActivationFacesCover
public import Mathlib.Data.Rat.BigOperators
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Rational polynomials in the two hub coordinates

The affine constraints and quadratic values from
`report/theory/indicator-activation-covers/details.tex` become rational rows
on the five-dimensional lift. Validity tests use only the first two columns.
-/

noncomputable section

namespace Minlp.ActivationCharts

open Finset ActivationCovers ActivationCovers.Components

open ActivationFaces (RationalRow)

def Aff (f : Plane → ℝ) : Prop :=
  ∃ a b c : ℚ, ∀ h, f h = (a : ℝ) * h 0 + (b : ℝ) * h 1 + c

def Quad (f : Plane → ℝ) : Prop :=
  ∃ a b c d e k : ℚ, ∀ h, f h =
    (a : ℝ) * h 0 + (b : ℝ) * h 1 + (c : ℝ) * h 0 ^ 2 +
      (d : ℝ) * (h 0 * h 1) + (e : ℝ) * h 1 ^ 2 + k

variable {I : Type*} [Fintype I] {f g : Plane → ℝ}

theorem Aff.const (a : ℚ) : Aff (fun _ => (a : ℝ)) :=
  ⟨0, 0, a, by simp⟩

theorem Aff.zero : Aff (fun _ => 0) := by simpa using Aff.const 0

theorem Aff.scale (a : ℚ) (hf : Aff f) : Aff (fun h => (a : ℝ) * f h) := by
  obtain ⟨b,c,d,he⟩ := hf
  refine ⟨a*b,a*c,a*d,fun h => ?_⟩
  simp only [he, Rat.cast_mul]
  ring

theorem Aff.sub (hf : Aff f) (hg : Aff g) : Aff (fun h => f h - g h) := by
  obtain ⟨a,b,c,he⟩ := hf
  obtain ⟨d,e,k,hk⟩ := hg
  refine ⟨a-d,b-e,c-k,fun h => ?_⟩
  simp only [he, hk, Rat.cast_sub]
  ring

theorem Aff.neg (hf : Aff f) : Aff (fun h => -f h) := by
  simpa using Aff.zero.sub hf

theorem Aff.sum {F : I → Plane → ℝ} (hF : ∀ i, Aff (F i)) :
    Aff (fun h => ∑ i, F i h) := by
  unfold Aff at hF
  choose a b c he using hF
  exact ⟨∑ i, a i, ∑ i, b i, ∑ i, c i, fun h => by
    simp only [he, Rat.cast_sum, sum_mul, sum_add_distrib]⟩

theorem Aff.mul (hf : Aff f) (hg : Aff g) : Quad (fun h => f h * g h) := by
  obtain ⟨a,b,c,he⟩ := hf
  obtain ⟨d,e,k,hk⟩ := hg
  refine ⟨a*k + c*d, b*k + c*e, a*d, a*e + b*d, b*e, c*k, fun h => ?_⟩
  simp only [he, hk, Rat.cast_mul, Rat.cast_add]
  ring

theorem Quad.sum {F : I → Plane → ℝ} (hF : ∀ i, Quad (F i)) :
    Quad (fun h => ∑ i, F i h) := by
  unfold Quad at hF
  choose a b c d e k he using hF
  exact ⟨∑ i, a i, ∑ i, b i, ∑ i, c i, ∑ i, d i, ∑ i, e i, ∑ i, k i, fun h => by
    simp only [he, Rat.cast_sum, sum_mul, sum_add_distrib]⟩

theorem Quad.add_const (hf : Quad f) (v : ℚ) : Quad (fun h => f h + v) := by
  obtain ⟨a,b,c,d,e,k,he⟩ := hf
  exact ⟨a,b,c,d,e,k+v,fun h => by simp only [he, Rat.cast_add, add_assoc]⟩

private def rowOf (a b c d e k : ℚ) : Row 5 :=
  ⟨fun j => match j.val with
    | 0 => a
    | 1 => b
    | 2 => c
    | 3 => d
    | _ => e, k⟩

private theorem rational_row (a b c d e k : ℚ) : RationalRow (rowOf a b c d e k) := by
  refine ⟨fun i => ?_, k, rfl⟩
  fin_cases i <;> exact ⟨_,rfl⟩

private theorem row_eval (a b c d e k : ℚ) (h : Plane) :
    (rowOf a b c d e k).eval (lift h) =
      (a : ℝ) * h 0 + (b : ℝ) * h 1 + (c : ℝ) * h 0 ^ 2 +
        (d : ℝ) * (h 0 * h 1) + (e : ℝ) * h 1 ^ 2 + k := by
  simp [Row.eval, score, rowOf, lift, Fin.sum_univ_succ, add_assoc]

theorem Quad.row (hf : Quad f) :
    ∃ r : Row 5, RationalRow r ∧ ∀ h, r.eval (lift h) = f h := by
  obtain ⟨a,b,c,d,e,k,he⟩ := hf
  exact ⟨_, rational_row a b c d e k, fun h => (row_eval _ _ _ _ _ _ h).trans (he h).symm⟩

theorem Aff.row (hf : Aff f) :
    ∃ r : Row 5, RationalRow r ∧ (∀ i, 2 ≤ i.val → r.slope i = 0) ∧
      ∀ h, r.eval (lift h) = f h := by
  obtain ⟨a,b,c,he⟩ := hf
  refine ⟨_, rational_row a b 0 0 0 c, ?_, fun h => ?_⟩
  · intro i
    fin_cases i <;> simp [rowOf]
  · simp [row_eval, he]

end Minlp.ActivationCharts
