module

public import Minlp.LinkingBasisDefs
public import Mathlib.LinearAlgebra.Matrix.Rank

@[expose] public section

/-!
# Basis selection in the bounded linking LP

A dual vertex isolates a square nonsingular block of tight columns.
Cramer's rule then expresses each perturbed reduced cost as a polynomial
in the perturbation parameter divided by the block determinant.
-/

noncomputable section
namespace Minlp.LinkingOracle
open Finset Polynomial

variable {I J : Type*} [Fintype I] [DecidableEq I]

/-- Choose independent tight columns. The hypothesis says no nonzero
direction fixes all of their reduced costs. -/
theorem extract_basis [Fintype J] (A : I → J → ℝ) (d : J → ℝ) (p : I → ℝ)
    (h : ∀ v : I → ℝ, (∀ j, d j - ∑ i, p i * A i j = 0 →
      ∑ i, v i * A i j = 0) → v = 0) :
    ∃ σ : I ↪ J, (basisMat A σ).det ≠ 0 ∧
      ∀ a, d (σ a) - ∑ i, p i * A i (σ a) = 0 := by
  classical
  let Z := {j : J // d j - ∑ i, p i * A i j = 0}
  let B : Matrix I Z ℝ := Matrix.of fun i j => A i j.val
  have hB : LinearIndependent ℝ B.row := by
    rw [← Matrix.vecMul_injective_iff]
    intro v w hvw
    apply sub_eq_zero.mp
    refine h _ fun j hj => ?_
    have eq := congrFun hvw (⟨j,hj⟩ : Z)
    simp only [Pi.sub_apply, sub_mul, sum_sub_distrib]
    exact sub_eq_zero.mpr eq
  obtain ⟨K, f, hf, hs, hi⟩ := exists_linearIndependent' ℝ B.col
  let : Finite K := Finite.of_injective f hf
  let := Fintype.ofFinite K
  have he : Fintype.card I = Fintype.card K := by
    rw [← hB.rank_matrix, Matrix.rank_eq_finrank_span_cols, ← hs,
      linearIndependent_iff_card_eq_finrank_span.mp hi, Set.finrank]
  let e := Fintype.equivOfCardEq he
  let σ : I ↪ J := ⟨fun i => (f (e i)).val, Subtype.val_injective.comp (hf.comp e.injective)⟩
  refine ⟨σ, ?_, fun i => (f (e i)).property⟩
  exact ((Matrix.isUnit_iff_isUnit_det _).mp
    (Matrix.linearIndependent_col_iff_isUnit.mp (hi.comp e e.injective))).ne_zero

/-- Every nonsingular basis determines dual prices for arbitrary costs. -/
theorem basis_dual (A : I → J → ℝ) (d : J → ℝ) (σ : I ↪ J)
    (hn : (basisMat A σ).det ≠ 0) :
    ∃ p : I → ℝ, ∀ a, d (σ a) - ∑ i, p i * A i (σ a) = 0 := by
  have hu := (Matrix.isUnit_iff_isUnit_det _).mpr (isUnit_iff_ne_zero.mpr hn)
  obtain ⟨p,hp⟩ := Matrix.vecMul_surjective_iff_isUnit.mpr hu (d ∘ σ)
  exact ⟨p, fun a => sub_eq_zero.mpr (congrFun hp a).symm⟩

variable [Fintype J] (M : I → J → ℝ[X]) (c : J → ℝ[X]) (σ : I ↪ J)

private theorem cost_sum (x ε : ℝ) (j : J) :
    (∑ t ∈ range (Fintype.card J + 1), (costCoeff c j t).eval x * ε ^ t) =
      (c j).eval x + ε ^ perturbIndex j := by
  simp [costCoeff, apply_ite (Polynomial.eval x), add_mul, sum_add_distrib, ite_mul,
    Nat.lt_succ_of_le (perturbIndex_le j)]

private theorem red_sum (x ε : ℝ) (j : J) :
    (∑ t ∈ range (Fintype.card J + 1), (redCoeff M c σ j t).eval x * ε ^ t) =
      (basisMat M σ).det.eval x * ((c j).eval x + ε ^ perturbIndex j) -
      ∑ a, ((basisMat M σ).cramer (fun i => M i j) a).eval x *
        ((c (σ a)).eval x + ε ^ perturbIndex (σ a)) := by
  simp only [redCoeff, eval_sub, eval_mul, eval_finsetSum, sub_mul, sum_mul,
    sum_sub_distrib, mul_assoc, ← mul_sum]
  rw [sum_comm (s := range _)]
  simp only [← mul_sum, cost_sum]

/-- Clearing the determinant recovers the reduced cost coefficients
for every column, for any dual prices tight on the selected basis. -/
theorem red_eq (x ε : ℝ) (p : I → ℝ)
    (hb : ∀ a, (c (σ a)).eval x + ε ^ perturbIndex (σ a) -
      ∑ i, p i * (M i (σ a)).eval x = 0) (j : J) :
    (basisMat M σ).det.eval x *
        ((c j).eval x + ε ^ perturbIndex j - ∑ i, p i * (M i j).eval x) =
      ∑ t ∈ range (Fintype.card J + 1), (redCoeff M c σ j t).eval x * ε ^ t := by
  rw [red_sum, mul_sub]
  congr 1
  have h (i : I) :
      (∑ a, (M i (σ a)).eval x * ((basisMat M σ).cramer (fun l => M l j) a).eval x) =
        (basisMat M σ).det.eval x * (M i j).eval x := by
    have eq := congrFun (Matrix.mulVec_cramer (basisMat M σ) (fun l => M l j)) i
    change (∑ a, M i (σ a) * (basisMat M σ).cramer (fun l => M l j) a) =
      (basisMat M σ).det * M i j at eq
    simpa only [eval_finsetSum, eval_mul] using congrArg (Polynomial.eval x) eq
  simp only [fun a => sub_eq_zero.mp (hb a), mul_sum]
  rw [sum_comm (s := univ) (t := univ)]
  refine sum_congr rfl fun a _ => ?_
  rw [mul_left_comm, ← h a, mul_sum]
  exact sum_congr rfl fun _ _ => by ac_rfl

omit [Fintype J] in
theorem basis_det_degree (hM : ∀ i j, (M i j).natDegree ≤ 1) :
    (basisMat M σ).det.natDegree ≤ Fintype.card I := by
  simpa using Basis.det_bound (basisMat M σ) (fun _ => 1) (fun i a => hM i (σ a))

theorem redCoeff_degree (hM : ∀ i j, (M i j).natDegree ≤ 1)
    (hc : ∀ j, (c j).natDegree ≤ 1) (j : J) (t : ℕ) :
    (redCoeff M c σ j t).natDegree ≤ Fintype.card I + 1 := by
  have hcost (k : J) : (costCoeff c k t).natDegree ≤ 1 := by
    unfold costCoeff
    refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
    · split <;> simp [hc]
    · split <;> simp
  refine (natDegree_sub_le _ _).trans (max_le
    (natDegree_mul_le.trans (Nat.add_le_add (basis_det_degree M σ hM) (hcost j))) ?_)
  refine natDegree_sum_le_of_forall_le _ _ fun a _ =>
    natDegree_mul_le.trans (Nat.add_le_add ?_ (hcost (σ a)))
  rw [Matrix.cramer_apply]
  apply (Basis.det_bound _ (fun _ => 1) ?_).trans
  · simp
  · intro i b
    by_cases he : b = a
    · subst b
      simpa using hM i j
    · rw [Matrix.updateCol_ne he]
      exact hM i (σ b)

theorem redTests_degree (hM : ∀ i j, (M i j).natDegree ≤ 1)
    (hc : ∀ j, (c j).natDegree ≤ 1) :
    ∀ q ∈ redTests M c σ, q.natDegree ≤ Fintype.card I + 1 := by
  intro q hq
  rcases mem_insert.mp hq with rfl | h
  · exact (basis_det_degree M σ hM).trans (Nat.le_succ _)
  obtain ⟨j, _, hj⟩ := mem_biUnion.mp h
  obtain ⟨t, _, rfl⟩ := mem_image.mp hj
  exact redCoeff_degree M c σ hM hc j t

end Minlp.LinkingOracle
