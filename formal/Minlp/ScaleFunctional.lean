module

public import Minlp.ScaleChars
public import Minlp.ScaleSeparation
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Separating a forbidden form on finitely many characters

Include the zero exponent before separation. The resulting moment matrix
is positive definite on the enlarged list, so its zero-exponent diagonal
is positive and its restriction to the original list stays positive definite.
-/

noncomputable section
namespace Minlp.Scale
open Matrix Finset

variable {D I : Type} [Fintype D] [DecidableEq D] [Fintype I]

omit [Fintype D] [DecidableEq D] in
private theorem moment_matrix {X : Type} (v : (D → ℚ) → X → ℝ)
    (mul : ∀ a b, v (a + b) = v a * v b) (L : (X → ℝ) →ₗ[ℝ] ℝ)
    (e : I → D → ℚ)
    (positive : ∀ c : I → ℝ, c ≠ 0 → 0 < L (fun x => (∑ i, c i * v (e i) x)^2)) :
    (of fun i j => L (v (e i + e j))).PosDef := by
  apply PosDef.of_dotProduct_mulVec_pos
  · exact IsHermitian.ext fun i j => by simp [add_comm]
  intro c hc
  have hs : (fun x => (∑ i, c i * v (e i) x)^2) =
      ∑ i, ∑ j, (c i * c j) • v (e i + e j) := by
    funext x
    simp only [sq, sum_mul, mul_sum, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mul, Pi.mul_apply]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    ring
  have h := positive c hc
  rw [hs] at h
  refine h.trans_eq ?_
  simp only [star_trivial, dotProduct, mulVec, of_apply, mul_sum, map_sum, map_smul, smul_eq_mul]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  ring

private theorem separate_moments {A : D → D → ℝ} (hA : Forbidden A) (b : D)
    {e : I → D → ℚ} (he : Function.Injective e) :
    ∃ M : (D → ℚ) → ℝ, (∑ i, ∑ j, A i j * M (diff b i + diff b j)) < 0 ∧
      (of fun i j => M (e i + e j)).PosDef := by
  let h := ∑ i, ∑ j, A i j • character (diff b i + diff b j)
  obtain ⟨L,neg,pos⟩ := separate_squares (fun i => character (e i)) h
    (character_independent he) (by
      intro J _ c hc
      apply normalized_forbidden hA b e c
      simpa only [h, Finset.sum_apply, Pi.smul_apply, smul_eq_mul] using hc)
  refine ⟨fun a => L (character a), ?_, moment_matrix character character_add L e pos⟩
  simpa only [h, map_sum, map_smul, smul_eq_mul] using neg

/-- A strict separating moment functional for any finite set of rational exponents. -/
theorem exists_functional
    {A : D → D → ℝ} (hA : Forbidden A) (b : D)
    {e : I → D → ℚ} (he : Function.Injective e) :
    ∃ M : (D → ℚ) → ℝ, 0 < M 0 ∧ (∑ i, ∑ j, A i j * M (diff b i + diff b j)) < 0 ∧
      (of fun i j => M (e i + e j)).PosDef := by
  classical
  let S : Finset (D → ℚ) := insert 0 (univ.image e)
  let z : S := ⟨0, mem_insert_self ..⟩
  let incl : I → S := fun i => ⟨e i, mem_insert_of_mem (mem_image_of_mem e (mem_univ i))⟩
  have hincl : Function.Injective incl := fun _ _ h => he (congrArg Subtype.val h)
  obtain ⟨M,neg,pd⟩ := separate_moments hA b (e := fun i : S => i.val) Subtype.val_injective
  refine ⟨M, ?_, neg, pd.submatrix hincl⟩
  simpa only [of_apply, z, add_zero] using pd.diag_pos (i := z)

end Minlp.Scale
