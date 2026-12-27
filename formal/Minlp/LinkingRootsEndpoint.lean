module

public import Minlp.LinkingRootsDegree
public import Minlp.LinkingModel
public import Minlp.LinkingPerturbSolve

@[expose] public section

/-!
# Endpoint solves over the field of the scalar

The formulas here also apply to the zero endpoint. All rational data and
the evaluated bounds belong to any intermediate field containing x. The
selected columns, products and objective stay in the same field.
-/

noncomputable section
namespace Minlp.LinkingRoots
open LinkingOracle Polynomial
open scoped Classical

variable {I J : Type*} {K : IntermediateField ℚ ℝ} {x : ℝ}

theorem affine (r s : ℚ) : RationalPoly (Model.affine r s) :=
  (RationalPoly.const r).add ((RationalPoly.const s).mul RationalPoly.var)

theorem model_M [DecidableEq I] (m : Model I J) (i : I) (j : J ⊕ I) :
    RationalPoly (m.M i j) := by
  cases j with
  | inl j => exact affine _ _
  | inr k => exact RationalPoly.branch _ _ RationalPoly.one RationalPoly.zero (i = k)

theorem model_cost (m : Model I J) (j : J ⊕ I) : RationalPoly (m.cost j) := by
  cases j with
  | inl j => exact affine _ _
  | inr k => exact RationalPoly.zero

private theorem rat (K : IntermediateField ℚ ℝ) (r : ℚ) : (r : ℝ) ∈ K :=
  K.algebraMap_mem r

theorem model_bounds [Fintype J] (m : Model I J) (hx : x ∈ K) (j : J ⊕ I) :
    m.lo x j ∈ K ∧ m.hi x j ∈ K := by
  have minM {a b : ℝ} (ha : a ∈ K) (hb : b ∈ K) : min a b ∈ K := by
    rcases min_choice a b with h | h <;> rwa [h]
  have maxM {a b : ℝ} (ha : a ∈ K) (hb : b ∈ K) : max a b ∈ K := by
    rcases max_choice a b with h | h <;> rwa [h]
  cases j with
  | inr i => exact ⟨zero_mem K, rat K _⟩
  | inl j =>
    change m.lower x j ∈ K ∧ m.upper x j ∈ K
    unfold Model.lower Model.upper
    split
    · exact ⟨rat K _, rat K _⟩
    exact ⟨maxM (rat K _) (minM (div_mem (rat K _) hx) (div_mem (rat K _) hx)),
      minM (rat K _) (maxM (div_mem (rat K _) hx) (div_mem (rat K _) hx))⟩

variable [Fintype I] [DecidableEq I] [Fintype J]

private theorem det_mem {M : Matrix I I ℝ} (hm : ∀ i j, M i j ∈ K) : M.det ∈ K := by
  let A : Matrix I I K := Matrix.of fun i j => ⟨M i j, hm i j⟩
  have eq : K.val.mapMatrix A = M := by ext i j : 1; rfl
  rw [← eq, ← K.val.map_det]
  exact A.det.property

theorem candidates_mem {M : I → J → ℝ[X]} {c : J → ℝ[X]} {b : I → ℝ} {l u z : J → ℝ}
    (hm : ∀ i j, (M i j).eval x ∈ K) (hb : ∀ i, b i ∈ K)
    (box : ∀ j, l j ∈ K ∧ u j ∈ K)
    (hz : z ∈ candidates M c x b l u) : ∀ j, z j ∈ K := by
  obtain ⟨σ, _, rfl⟩ := Finset.mem_image.mp hz
  let B := basisMat (fun i j => (M i j).eval x) σ
  let v := fixedBounds M c x l u σ
  let rhs := fun i => b i - ∑ j, (M i j).eval x * v j
  have hB (i a : I) : B i a ∈ K := hm i (σ a)
  have hv (j : J) : v j ∈ K := by
    unfold v fixedBounds
    split
    · exact zero_mem _
    split
    · exact (box j).1
    · exact (box j).2
  have hr (i : I) : rhs i ∈ K :=
    sub_mem (hb i) (sum_mem fun j _ => mul_mem (hm i j) (hv j))
  intro j
  change Function.extend σ (fun a => B.cramer rhs a / B.det) v j ∈ K
  by_cases hj : j ∈ Set.range σ
  · obtain ⟨a, rfl⟩ := hj
    rw [σ.injective.extend_apply, Matrix.cramer_apply]
    refine div_mem (det_mem ?_) (det_mem hB)
    intro i k
    rw [Matrix.updateCol_apply]
    split
    · exact hr i
    · exact hB i k
  rw [Function.extend_apply' _ _ _ hj]
  exact hv j

theorem endpoint_mem (m : Model I J) (hx : x ∈ K) {z : J ⊕ I → ℝ}
    (hz : z ∈ candidates m.M m.cost x (fun i => (m.h i).eval x) (m.lo x) (m.hi x)) :
    (∀ j, z j ∈ K) ∧ (∀ j, x * z (.inl j) ∈ K) ∧
      m.obj x (fun j => z (.inl j)) (fun j => x * z (.inl j)) ∈ K := by
  have hy := candidates_mem (M := m.M) (c := m.cost) (b := fun i => (m.h i).eval x)
    (l := m.lo x) (u := m.hi x) (z := z) (fun i j => (model_M m i j).eval_mem hx)
    (fun i => (affine (m.c i) (m.d i)).eval_mem hx) (model_bounds m hx) hz
  have hw (j : J) := mul_mem hx (hy (.inl j))
  refine ⟨hy, hw, add_mem (mul_mem (rat K _) hx) (sum_mem fun j _ => ?_)⟩
  exact add_mem (mul_mem (rat K _) (hy (.inl j))) (mul_mem (rat K _) (hw j))

end Minlp.LinkingRoots
