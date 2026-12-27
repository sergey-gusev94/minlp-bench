module

public import Minlp.ScaleObstruction
public import Minlp.ScaleFan
public import Minlp.ScaleStar

@[expose] public section

/-!
# Semidefinite obstructions for the path and the four-leaf star

The compact path uses exact squared coordinates. The signed path and
star allow upward square slacks. The scaled rows supplied for each
case are valid on the corresponding hull.
-/

namespace Minlp
open AllocationPath Scale SimpleGraph Set

theorem AllocationPath.box_nonliftable : ¬ Liftable boxHull := by
  obtain ⟨w⟩ := FanPath.obstructions.1
  exact w.not_liftable forbidden_fan

/-- The rank-four allocation example, with no caps or with all caps 3/16. -/
theorem AllocationPath.rank_four_nonliftable (c : Bool) : ¬ Liftable (pathHull c) :=
  nonliftable box_nonliftable c

theorem SignedGraph.path_nonliftable :
    ¬ Liftable (SignedGraph.hull (pathGraph 4) univ ∅) := by
  obtain ⟨w⟩ := FanPath.obstructions.2
  exact w.not_liftable forbidden_fan

theorem SignedGraph.star_nonliftable :
    ¬ Liftable (SignedGraph.hull (starGraph (0 : Fin 5)) univ ∅) := by
  obtain ⟨_, ha, ⟨w⟩⟩ := star_obstruction
  exact w.not_liftable ha

end Minlp
