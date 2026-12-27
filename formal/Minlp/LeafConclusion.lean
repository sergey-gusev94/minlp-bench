module

public import Minlp.LeafFlip
public import Minlp.LeafGrid
public import Minlp.LeafInclusion
public import Minlp.LeafMatrix
public import Minlp.LeafProject
public import Minlp.LeafSeparate
public import Minlp.LeafSquare
public import Minlp.LeafTests
public import Mathlib.Analysis.Convex.Combination

@[expose] public section

/-!
# Exactness with a joint leaf law

Any point of the relaxation outside the moment hull would have a
separating quadratic. Choose one minimizing its normalized evaluation.
The elementary moment inequalities force this quadratic to be tight.
The segment argument then extends nonnegativity to the entire center
line. Completing the square contradicts strict separation.
-/

namespace Minlp.Leaf
open AllocationPath SimpleGraph

/-- The joint leaf law gives an exact formulation for any finite number of leaves. -/
theorem exact_hull {m : ℕ} : hull (m := m) = relax := by
  refine Set.Subset.antisymm hull_subset ?_
  intro z hz
  by_contra outside
  obtain ⟨p,hp⟩ := minimize z (separate outside hz.1.one)
  exact hp.neg.not_ge ((hp.tight hz.1).allReal.pair_nonneg hz)

section Upward
open Set
open scoped Pointwise

variable {m : ℕ}

/-- Only observed squares can increase. -/
def slack : Set (Data m) :=
  {0} ×ˢ ({0} ×ˢ (Ici 0 ×ˢ ({0} ×ˢ ({0} ×ˢ Ici 0))))

/-- The upward-slack version of the star projection. Each coordinate can
absorb additional square slack before or after taking the convex hull. -/
theorem upward_hull :
    convexHull ℝ (((fun w : ℝ × X m => atom w.1 w.2) '' cube) + slack) =
      relax + slack := by
  have hc : Convex ℝ (slack (m := m)) :=
    (convex_singleton _).prod ((convex_singleton _).prod ((convex_Ici _).prod
      ((convex_singleton _).prod ((convex_singleton _).prod (convex_Ici _)))))
  rw [convexHull_add, hc.convexHull_eq, ← exact_hull]
  rfl

end Upward

/-- The joint leaf moment block has a finite lift for three leaves. -/
theorem three_leaf_lift : Liftable (SignedGraph.compactBlock (starGraph (0 : Fin 4))) :=
  compact_star (exact_hull.symm ▸ liftable_relax)

end Minlp.Leaf
