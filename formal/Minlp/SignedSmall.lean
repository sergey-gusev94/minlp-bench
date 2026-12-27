module

public import Minlp.SignedSmallCube
public import Minlp.SignedComponentsScale
public import Minlp.AllocationMomentLiftable

@[expose] public section

/-! # Finite lifts of compact graph components on at most three vertices -/

namespace Minlp.SignedGraph
open AllocationPath (Liftable)
open AllocationSupport (liftable_momentSDP)

variable {V : Type} [Finite V]

/-- All first and second moments on a cube of dimension at most three. -/
theorem moments_small (hs : Nat.card V ≤ 3) : Liftable (moments V) := by
  obtain ⟨C,_,he⟩ := cube_blocks hs
  rw [he]
  exact (liftable_momentSDP C _ (Empty.elim : Empty → V)).image unpackCube.toAffineMap

/-- Project the full cube lift onto the observed edges and all squares. -/
theorem compactBlock_small (G : SimpleGraph V) (hs : Nat.card V ≤ 3) :
    Liftable (compactBlock G) :=
  (moments_small hs).image (observe G Set.univ).toAffineMap

end Minlp.SignedGraph
