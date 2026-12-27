module

public import Minlp.CompactHull
public import Minlp.LeafBasic
public import Mathlib.Analysis.LocallyConvex.Separation

@[expose] public section

/-!
# Separating a proposed star moment vector

The ordinary moment hull is compact. On the slice with unit constant
coordinate, an affine separator is a star quadratic on the atoms.
-/

namespace Minlp.Leaf

variable {m : ℕ}
open Set Finset

theorem compact_hull : IsCompact (hull (m := m)) :=
  Minlp.isCompact_convexHull (compact_cube.image continuous_atom)

private theorem coefficients (f : Data m →L[ℝ] ℝ) (s : ℝ) :
    ∃ p : Data m, ∀ z : Data m, c z = 1 → pair p z = f z - s := by
  let e₀ : Data m := (1,0,0,0,0,0)
  let e₁ : Data m := (0,1,0,0,0,0)
  let e₂ : Data m := (0,0,1,0,0,0)
  let u : Fin m → Data m := fun i => (0,0,0,Pi.single i 1,0,0)
  let v : Fin m → Data m := fun i => (0,0,0,0,Pi.single i 1,0)
  let w : Fin m → Data m := fun i => (0,0,0,0,0,Pi.single i 1)
  refine ⟨(f e₀ - s, f e₁, f e₂, f ∘ u, f ∘ v, f ∘ w), fun z hz => ?_⟩
  have expand : c z • e₀ + b z • e₁ + a z • e₂ +
      ∑ i, (l z i • u i + k z i • v i + d z i • w i) = z := by
    simp [Prod.ext_iff, Prod.fst_sum, Prod.snd_sum, u, v, w, e₀, e₁, e₂,
      c, b, a, l, k, d, ← Pi.single_smul', smul_eq_mul, univ_sum_single]
  conv_rhs => rw [← expand, map_add, map_add, map_add, map_sum]
  simp only [pair, c, b, a, l, k, d, Function.comp_apply, map_add, map_smul, smul_eq_mul,
    show z.1 = 1 from hz]
  simp only [mul_comm (f e₁), mul_comm (f e₂), mul_comm (f (u _)), mul_comm (f (v _)),
    mul_comm (f (w _))]
  ring

/-- Every normalized point outside the hull violates a valid quadratic. -/
theorem separate {z : Data m} (hz : z ∉ hull) (hc : c z = 1) :
    ∃ p, Valid p ∧ pair p z < 0 := by
  obtain ⟨f,s,hf,hsep⟩ := geometric_hahn_banach_point_closed
    (convex_convexHull ℝ _) compact_hull.isClosed hz
  obtain ⟨p,hp⟩ := coefficients f s
  refine ⟨p, ?_, by rw [hp z hc]; exact sub_neg.mpr hf⟩
  intro t ht y hy
  rw [← val_atom, hp _ rfl]
  exact sub_nonneg.mpr (hsep _ (subset_convexHull ℝ _ ⟨(t,y), ⟨ht,hy⟩, rfl⟩)).le

end Minlp.Leaf
