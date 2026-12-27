module

public import Minlp.AllocationMomentDNN
public import Minlp.CompactHull
public import Mathlib.Topology.Algebra.Group.Pointwise

@[expose] public section

/-!
# Closedness of the allocation moment hull

Square hypographs allow unbounded downward slack. Separating those
coordinates from the compact graph of the equalities proves closedness of
the ordinary convex hull and of the exact semidefinite projection.
-/

namespace Minlp.AllocationSupport
open scoped Pointwise

variable {V L : Type*} [Finite V] [Finite L]

theorem isClosed_atom_hull (E : V → V → Prop) (ℓ : L → V)
    {P : (V → ℝ) → Prop} (hP : IsCompact {x | P x}) :
    IsClosed (convexHull ℝ (atoms E ℓ P)) := by
  classical
  let F := fun x : V → ℝ => lift E x (fun j => x (ℓ j)^2)
  let D : Set (Moments ℝ L E) := {0} ×ˢ ({0} ×ˢ Set.Iic 0)
  have hc : Convex ℝ D :=
    Convex.prod (convex_singleton _) (Convex.prod (convex_singleton _) (convex_Iic _))
  have hd : IsClosed D := isClosed_singleton.prod (isClosed_singleton.prod isClosed_Iic)
  have he : atoms E ℓ P = F '' {x | P x} + D := by
    ext p
    rw [Set.mem_add]
    constructor
    · rintro ⟨x, t, hx, ht, rfl⟩
      refine ⟨F x, ⟨x, hx, rfl⟩, (0, 0, fun j => t j - x (ℓ j)^2),
        ⟨rfl, rfl, fun j => sub_nonpos.mpr (ht j)⟩, ?_⟩
      ext <;> simp [F, lift]
    · rintro ⟨_, ⟨x, hx, rfl⟩, ⟨y, z, d⟩, ⟨hy, hz, hd'⟩, rfl⟩
      change y = 0 at hy
      change z = 0 at hz
      subst y z
      refine ⟨x, fun j => x (ℓ j)^2 + d j, hx, fun j => add_le_of_nonpos_right (hd' j), ?_⟩
      ext <;> simp [F, lift]
  rw [he, convexHull_add, hc.convexHull_eq]
  exact hd.add_left_of_isCompact (Minlp.isCompact_convexHull
    (hP.image (show Continuous F by unfold F lift; fun_prop)))

theorem isClosed_momentSDP (C : Finset (Finset (V → ℝ))) (h : ∀ s ∈ C, s.card ≤ 4)
    (E : V → V → Prop) (ℓ : L → V) : IsClosed (momentSDP C E ℓ) := by
  rw [← exact_blocks C h]
  apply isClosed_atom_hull
  convert (C.finite_toSet.isCompact_biUnion fun s _ =>
    Minlp.isCompact_convexHull s.finite_toSet.isCompact) using 1
  ext x
  simp

end Minlp.AllocationSupport
