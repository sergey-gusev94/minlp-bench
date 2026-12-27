module

public import Mathlib.Algebra.MonoidAlgebra.Basic
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Normalizing a separating functional on the exponent ring

The box obstruction in `resource-rank-product-hulls` and `signed-star-hulls`
uses the group of rational exponent vectors. Given a linear functional
over an ordered extension field, strict positivity on nonzero squares
gives positive definite moment matrices. The sign of the separating
inequality is preserved. Existence of that functional and the transfer
to Hahn series are separate inputs to the paper's argument.
-/

noncomputable section
namespace Minlp.Fan
open Finset Matrix

variable {Γ F : Type*} [AddCommMonoid Γ] [Field F] [LinearOrder F]
    (T : AddMonoidAlgebra F Γ →ₗ[F] F)

def moment (a : Γ) := T (AddMonoidAlgebra.single a 1) / T 1

variable (positive : ∀ g : AddMonoidAlgebra F Γ, g ≠ 0 → 0 < T (g^2))

include positive

private theorem normalizer_pos : 0 < T 1 := by simpa using positive 1 one_ne_zero

theorem moment_zero : moment T 0 = 1 := by
  rw [moment, ← AddMonoidAlgebra.one_def, div_self (normalizer_pos T positive).ne']

variable {I : Type*} [Fintype I] [IsStrictOrderedRing F]

theorem moment_posDef [StarRing F] [TrivialStar F] (a : I → Γ) (ha : Function.Injective a) :
    (of fun i j => moment T (a i + a j)).PosDef := by
  classical
  apply PosDef.of_dotProduct_mulVec_pos
  · exact IsHermitian.ext fun i j => by simp [add_comm]
  intro x hx
  let g := ∑ i, AddMonoidAlgebra.single (a i) (x i)
  have hg : g ≠ 0 := by
    intro h
    apply hx
    funext i
    have hc := congrArg (fun q : AddMonoidAlgebra F Γ => q.coeff (a i)) h
    simpa [g, AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply,
      Finsupp.single_apply, ha.eq_iff] using hc
  have eq : star x ⬝ᵥ ((of fun i j => moment T (a i + a j)) *ᵥ x) = T (g^2) / T 1 := by
    rw [star_trivial, sq]
    simp only [g, dotProduct, mulVec, of_apply, sum_mul, mul_sum, map_sum,
      div_eq_mul_inv, moment, AddMonoidAlgebra.single_mul_single]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [add_comm (a j) (a i), mul_comm (x j) (x i),
      show AddMonoidAlgebra.single (a i + a j) (x i * x j) =
        (x i * x j) • AddMonoidAlgebra.single (a i + a j) (1 : F) by
          rw [AddMonoidAlgebra.smul_single, smul_eq_mul, mul_one], map_smul, smul_eq_mul]
    ring
  rw [eq]
  exact div_pos (positive g hg) (normalizer_pos T positive)

/-- For the box obstructions, take a i = 2eᵢ and A the coefficient
matrix of the quadratic form. -/
theorem moment_negative (a : I → Γ) (A : I → I → F)
    (separates : T (∑ i, ∑ j, A i j • AddMonoidAlgebra.single (a i + a j) 1) < 0) :
    (∑ i, ∑ j, A i j * moment T (a i + a j)) < 0 := by
  have h := div_neg_of_neg_of_pos separates (normalizer_pos T positive)
  simpa only [map_sum, map_smul, smul_eq_mul, div_eq_mul_inv, sum_mul, mul_assoc, moment] using h

end Minlp.Fan
