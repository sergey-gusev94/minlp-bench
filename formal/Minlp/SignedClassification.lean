module

public import Minlp.LeafConclusion
public import Minlp.ScaleHulls
public import Minlp.SignedComponentsLift

@[expose] public section

/-!
# Classification of finite semidefinite lifts for signed box hulls

For a finite simple graph, each component induced by the upward squares
must have at most three vertices or be a three-leaf star. The proof
supplies the positive star construction and both forbidden subgraphs.
-/

namespace Minlp.SignedGraph
open AllocationPath

theorem liftable_iff {V : Type} [Fintype V] (G : SimpleGraph V)
    (P N : Set V) (hPN : Disjoint P N) :
    Liftable (hull G P N) ↔ ComponentsAllowed (G.induce P) :=
  classification hPN Leaf.three_leaf_lift path_nonliftable star_nonliftable

end Minlp.SignedGraph
