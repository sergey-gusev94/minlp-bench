module

public import Minlp.LeafMatrixDefs
public import Mathlib.Algebra.Order.Star.Real
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Necessity of the joint moment conditions

Each atom has a rank-one joint matrix. In a convex combination, the
witnesses for the leaf moments can use exactly the same weights.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set

private theorem rows_atom {t : ℝ} {y : X m} (ht : t ∈ Icc (0:ℝ) 1) (hy : y ∈ box) :
    Rows (atom t y) := by
  have h (i : Fin m) : y i ∈ Icc (0:ℝ) 1 := ⟨hy.1 i, hy.2 i⟩
  refine ⟨rfl, ?_, fun i => ?_, fun i => ?_, fun i => ?_, fun i => ?_, fun i => ?_⟩
  · exact (sq t).le.trans (mul_le_of_le_one_right ht.1 ht.2)
  · exact (sq (y i)).le.trans (mul_le_of_le_one_right (h i).1 (h i).2)
  · exact mul_nonneg ht.1 (h i).1
  · exact mul_le_of_le_one_right ht.1 (h i).2
  · exact mul_le_of_le_one_left (h i).1 ht.2
  · change 0 ≤ 1 - t - y i + t * y i
    linarith only [mul_nonneg (sub_nonneg.mpr ht.2) (sub_nonneg.mpr (h i).2)]

private theorem rows_mix {z w : Data m} (hz : Rows z) (hw : Rows w)
    {α β : ℝ} (ha : 0 ≤ α) (hb : 0 ≤ β) (hab : α + β = 1) :
    Rows (α • z + β • w) := by
  refine ⟨?_, ?_, fun i => ?_, fun i => ?_, fun i => ?_, fun i => ?_, fun i => ?_⟩
  · change α * c z + β * c w = 1
    rw [hz.one, hw.one, mul_one, mul_one, hab]
  · exact add_le_add (mul_le_mul_of_nonneg_left hz.center ha)
      (mul_le_mul_of_nonneg_left hw.center hb)
  · exact add_le_add (mul_le_mul_of_nonneg_left (hz.leaf i) ha)
      (mul_le_mul_of_nonneg_left (hw.leaf i) hb)
  · exact add_nonneg (mul_nonneg ha (hz.low i)) (mul_nonneg hb (hw.low i))
  · exact add_le_add (mul_le_mul_of_nonneg_left (hz.upper₁ i) ha)
      (mul_le_mul_of_nonneg_left (hw.upper₁ i) hb)
  · exact add_le_add (mul_le_mul_of_nonneg_left (hz.upper₂ i) ha)
      (mul_le_mul_of_nonneg_left (hw.upper₂ i) hb)
  · change 0 ≤ 1 - (α * b z + β * b w) - (α * l z i + β * l w i) + (α * k z i + β * k w i)
    linarith only [hab, mul_nonneg ha (hz.high i), mul_nonneg hb (hw.high i)]

private theorem atom_mem {t : ℝ} {y : X m} (ht : t ∈ Icc (0:ℝ) 1) (hy : y ∈ box) :
    atom t y ∈ relax := by
  have hu : SignedGraph.atom y ∈ SignedGraph.moments (Fin m) :=
    subset_convexHull ℝ _ ⟨y, fun i => ⟨hy.1 i, hy.2 i⟩, rfl⟩
  refine ⟨rows_atom ht hy, SignedGraph.atom y, hu, rfl, rfl, ?_⟩
  let v : Axis m → ℝ
    | none => 1
    | some none => t
    | some (some i) => y i
  have he : joint (atom t y) (SignedGraph.atom y) = Matrix.vecMulVec v (star v) := by
    ext i j
    rcases i with _ | (_ | i) <;> rcases j with _ | (_ | j) <;>
      simp [joint, Matrix.vecMulVec_apply, v, atom, SignedGraph.atom, c, b, a, l, k, sq, mul_comm]
  rw [he]
  exact Matrix.posSemidef_vecMulVec_self_star v

theorem convex_relax : Convex ℝ (relax (m := m)) := by
  rintro z ⟨hz, u, hu, h₁, h₂, hp⟩ w ⟨hw, v, hv, g₁, g₂, hq⟩ α β ha hb hab
  refine ⟨rows_mix hz hw ha hb hab, α • u + β • v, convex_convexHull ℝ _ hu hv ha hb hab,
    ?_, ?_, ?_⟩
  · exact congrArg₂ (fun x y => α • x + β • y) h₁ g₁
  · exact congrArg₂ (fun x y => α • x + β • y) h₂ g₂
  · change (jointLinear (α • (z,u) + β • (w,v))).PosSemidef
    rw [map_add, map_smul, map_smul]
    exact (hp.smul ha).add (hq.smul hb)

theorem hull_subset : hull (m := m) ⊆ relax := by
  refine convexHull_min ?_ convex_relax
  rintro _ ⟨⟨t,y⟩, h, rfl⟩
  exact atom_mem h.1 h.2

end Minlp.Leaf
