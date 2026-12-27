module

public import Minlp.LinkingBasisDefs
public import Minlp.LinkingPartitionData
public import Mathlib.LinearAlgebra.Matrix.Nondegenerate

@[expose] public section

/-!
# Embedding a polynomial basis in the original column set

A column embedding picks an ordered square matrix. Its complement
carries the selected nonbasic bounds. The Cramer coordinates are the
unique solution with those nonbasic values whenever x and the
determinant are nonzero.
-/

noncomputable section
namespace Minlp.LinkingOracle.Cell

open Set Polynomial
open scoped Classical

variable {I J : Type*} (σ : I ↪ J)

private theorem split_sum [Fintype I] [Fintype J] (f : J → ℝ) :
    ∑ j, f j = (∑ i, f (σ i)) + ∑ j : {j // j ∉ Set.range σ}, f j.val := by
  rw [← Fintype.sum_subtype_add_sum_subtype (fun j => j ∈ Set.range σ)]
  congr 1
  let _ : Fintype {j : J // j ∈ Set.range σ} := Subtype.fintype _
  let e : I ≃ {j : J // j ∈ Set.range σ} := Equiv.ofInjective σ σ.injective
  symm
  exact Fintype.sum_equiv e (fun i => f (σ i)) (fun j => f j.val) fun _ => rfl

private def merge (a : I → ℝ) (r : J → ℝ) (j : J) :=
  if hj : j ∈ Set.range σ then a ((Equiv.ofInjective σ σ.injective).symm ⟨j,hj⟩) else r j

private theorem merge_basis (a : I → ℝ) (r : J → ℝ) (i : I) :
    merge σ a r (σ i) = a i := by
  rw [merge, dite_eq_left (Set.mem_range_self i)]
  exact congrArg a ((Equiv.ofInjective σ σ.injective).symm_apply_apply i)

private theorem merge_other (a : I → ℝ) (r : J → ℝ) (j : J) (hj : j ∉ Set.range σ) :
    merge σ a r j = r j := by rw [merge, dite_eq_right hj]

variable (D : Cell I J) (σ : I ↪ J) (s : J → Prop) [DecidablePred s]

/-- The bound choice matters only outside the range of the embedding. -/
def basis : Basis I {j : J // j ∉ Set.range σ} where
  M := basisMat D.M σ
  N := Matrix.of fun i j => D.M i j.val
  h := D.h
  r j := if s j.val then D.L j.val else D.U j.val
  c i := D.c (σ i)
  d j := D.c j.val
  e := D.e
  affM i j := D.affM i (σ j)
  affN i j := D.affM i j.val
  affh := D.affh
  affr j := by
    split
    · exact D.affL _
    · exact D.affU _
  affc i := D.affc (σ i)
  affd j := D.affc j.val
  affe := D.affe

variable [Fintype I] [DecidableEq I] [Fintype J]

omit [Fintype J] in
theorem regular_iff (x : ℝ) :
    (D.basis σ s).denominator.eval x ≠ 0 ↔
      x ≠ 0 ∧ (basisMat (fun i j => (D.M i j).eval x) σ).det ≠ 0 := by
  simp only [Basis.denominator, eval_mul, eval_X, ne_eq, mul_eq_zero, not_or,
    show (D.basis σ s).M = basisMat D.M σ from rfl, eval_basis_det]

omit [Fintype I] [DecidableEq I] [Fintype J] in
private theorem split_selected {x : ℝ} {z : J → ℝ}
    (sel : ∀ j, j ∉ Set.range σ → z j =
      if s j then (D.L j).eval x / x else (D.U j).eval x / x)
    (j : {j : J // j ∉ Set.range σ}) :
    z j.val = ((D.basis σ s).r j).eval x / x := by
  rw [sel _ j.property]
  simp only [basis]
  split <;> rfl

omit [DecidableEq I] in
private theorem split_linking {x : ℝ} {z : J → ℝ}
    (sel : ∀ j, j ∉ Set.range σ → z j =
      if s j then (D.L j).eval x / x else (D.U j).eval x / x)
    (i : I) :
    (∑ j, (D.M i j).eval x * z j) =
      (∑ j, ((D.basis σ s).M i j).eval x * z (σ j)) +
      ∑ j, ((D.basis σ s).N i j).eval x * (((D.basis σ s).r j).eval x / x) := by
  rw [split_sum σ (fun j => (D.M i j).eval x * z j)]
  exact congrArg (_ + ·) (Finset.sum_congr rfl fun j _ => by rw [split_selected D σ s sel j]; rfl)


/-- The rows and the prescribed nonbasic bounds alone determine the
remaining coordinates, with no assumption on feasibility of their bounds. -/
theorem basis_unique {x : ℝ} (hx : (D.basis σ s).denominator.eval x ≠ 0)
    (z : J → ℝ) (rows : ∀ i, ∑ j, (D.M i j).eval x * z j = (D.h i).eval x)
    (sel : ∀ j, j ∉ Set.range σ → z j =
      if s j then (D.L j).eval x / x else (D.U j).eval x / x) :
    (fun i => z (σ i)) = (D.basis σ s).coordinates x := by
  apply Matrix.mulVec_injective_of_det_ne_zero ((D.regular_iff σ s x).mp hx).2
  ext i
  exact add_right_cancel ((D.split_linking σ s sel i).symm.trans
    ((rows i).trans ((D.basis σ s).evaluated_linking x hx i).symm))

/-- After the nonbasic values have been fixed, only the basic coordinates
require box checks. The reverse implication constructs the full point. -/
theorem basis_feasible {x : ℝ} (hx : (D.basis σ s).denominator.eval x ≠ 0)
    (hLU : ∀ j, (D.L j).eval x / x ≤ (D.U j).eval x / x) :
    (∃ z : J → ℝ, (∀ i, ∑ j, (D.M i j).eval x * z j = (D.h i).eval x) ∧
      (∀ j, z j ∈ Icc ((D.L j).eval x / x) ((D.U j).eval x / x)) ∧
      ∀ j, j ∉ Set.range σ → z j =
        if s j then (D.L j).eval x / x else (D.U j).eval x / x) ↔
    ∀ i, (D.basis σ s).coordinates x i ∈
      Icc ((D.L (σ i)).eval x / x) ((D.U (σ i)).eval x / x) := by
  constructor
  · rintro ⟨z,rows,box,sel⟩ i
    rw [← D.basis_unique σ s hx z rows sel]
    exact box _
  intro h
  let r := fun j => if s j then (D.L j).eval x / x else (D.U j).eval x / x
  let z := merge σ ((D.basis σ s).coordinates x) r
  have basic (i : I) : z (σ i) = (D.basis σ s).coordinates x i := merge_basis _ _ _ _
  have sel (j : J) (hj : j ∉ Set.range σ) : z j =
      if s j then (D.L j).eval x / x else (D.U j).eval x / x := merge_other _ _ _ _ hj
  refine ⟨z, ?_, ?_, sel⟩
  · intro i
    rw [D.split_linking σ s sel]
    simp only [basic]
    exact (D.basis σ s).evaluated_linking x hx i
  intro j
  by_cases hj : j ∈ Set.range σ
  · obtain ⟨i,rfl⟩ := hj
    rw [basic]
    exact h i
  rw [sel _ hj]
  split
  · exact ⟨le_rfl, hLU j⟩
  exact ⟨hLU j, le_rfl⟩

/-- Recombine the basic and nonbasic costs in the original column order. -/
theorem basis_cost {l u : ℝ} (h : ∀ x ∈ Ioo l u, (D.basis σ s).denominator.eval x ≠ 0)
    {x : ℝ} (hx : x ∈ Ioo l u)
    (z : J → ℝ) (rows : ∀ i, ∑ j, (D.M i j).eval x * z j = (D.h i).eval x)
    (sel : ∀ j, j ∉ Set.range σ → z j =
      if s j then (D.L j).eval x / x else (D.U j).eval x / x) :
    ((D.basis σ s).piece l u h).value x = D.e.eval x + ∑ j, (D.c j).eval x * z j := by
  rw [Basis.evaluated_cost _ h hx, ← D.basis_unique σ s (h _ hx) z rows sel,
    split_sum σ (fun j => (D.c j).eval x * z j), ← add_assoc]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [D.split_selected σ s sel j]
  rfl

end Minlp.LinkingOracle.Cell
