module

public import Mathlib.Algebra.Order.Star.Real
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Completely positive real matrices

Use an explicit finite family of nonnegative vectors so the factors can
serve as graph points in a convex hull proof.
-/

namespace Minlp.DNN
open Matrix Finset

variable {I : Type*} {A B : Matrix I I ℝ}

/-- A finite sum of outer products of entrywise nonnegative real vectors. -/
def CP (A : Matrix I I ℝ) : Prop :=
  ∃ k : ℕ, ∃ v : Fin k → I → ℝ, (∀ t i, 0 ≤ v t i) ∧
    ∀ i j, A i j = ∑ t, v t i * v t j

theorem CP.zero : CP (0 : Matrix I I ℝ) :=
  ⟨0,fun _ _ => 0,fun _ _ => le_rfl,by simp⟩

theorem CP.rankOne {v : I → ℝ} (hv : ∀ i, 0 ≤ v i) : CP (vecMulVec v v) :=
  ⟨1,fun _ => v,fun _ => hv,by simp [vecMulVec_apply]⟩

theorem CP.add (ha : CP A) (hb : CP B) : CP (A+B) := by
  obtain ⟨k,u,hu,ea⟩ := ha
  obtain ⟨l,v,hv,eb⟩ := hb
  refine ⟨k+l,Fin.append u v,fun t i => ?_,fun i j => ?_⟩
  · refine Fin.addCases (fun t => ?_) (fun t => ?_) t
    · simpa only [Fin.append_left] using hu t i
    simpa only [Fin.append_right] using hv t i
  simp only [Matrix.add_apply,ea,eb,Fin.sum_univ_add,Fin.append_left,Fin.append_right]

theorem CP.smul (ha : CP A) {t : ℝ} (ht : 0 ≤ t) : CP (t • A) := by
  obtain ⟨k,u,hu,ea⟩ := ha
  refine ⟨k,fun j i => Real.sqrt t * u j i,
    fun j i => mul_nonneg (Real.sqrt_nonneg _) (hu j i),fun i j => ?_⟩
  rw [Matrix.smul_apply,smul_eq_mul,ea,mul_sum]
  refine sum_congr rfl fun s _ => ?_
  rw [mul_mul_mul_comm (Real.sqrt t),Real.mul_self_sqrt ht]

theorem CP.sum {J : Type*} (s : Finset J) {M : J → Matrix I I ℝ}
    (h : ∀ j ∈ s, CP (M j)) : CP (∑ j ∈ s, M j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using (CP.zero (I := I))
  | @insert j s hj ih =>
    rw [sum_insert hj]
    exact (h _ (mem_insert_self _ _)).add (ih fun i hi => h _ (mem_insert_of_mem hi))

theorem CP.nonneg (ha : CP A) (i j : I) : 0 ≤ A i j := by
  obtain ⟨k,u,hu,ea⟩ := ha
  rw [ea]
  exact sum_nonneg fun t _ => mul_nonneg (hu t i) (hu t j)

theorem CP.psd [Finite I] (ha : CP A) : A.PosSemidef := by
  obtain ⟨k,u,hu,ea⟩ := ha
  have eq : A = ∑ t, vecMulVec (u t) (star (u t)) := by
    ext i j
    simp only [Matrix.sum_apply,vecMulVec_apply,star_trivial,ea]
  rw [eq]
  exact posSemidef_sum _ fun t _ => posSemidef_vecMulVec_self_star _

end Minlp.DNN
