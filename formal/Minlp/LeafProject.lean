module

public import Minlp.LeafDefs
public import Minlp.SignedComponentsScale

@[expose] public section

/-!
# The compact moment block of the three-leaf star

Vertex zero is the center. Both orientations of an observed edge use
the mixed moment indexed by its leaf.
-/

noncomputable section
namespace Minlp.Leaf
open Set SimpleGraph
open SignedGraph (Observations observe compactBlock)
open AllocationPath (Liftable)

private abbrev G := starGraph (0 : Fin 4)

private def join (t : ℝ) (y : X 3) : Fin 4 → ℝ := Fin.cons t y

private def leafIndex (i j : Fin 4) : Fin 3 :=
  Fin.cases (Fin.cases 0 id j) id i

private def project : Data 3 →ₗ[ℝ] Observations G univ where
  toFun z := (join (b z) (l z), fun e => k z (leafIndex e.val.1 e.val.2),
    fun i => join (a z) (d z) i)
  map_add' _ _ := by
    refine Prod.ext ?_ (Prod.ext rfl ?_)
    · funext i
      cases i using Fin.cases <;> rfl
    · funext ⟨i,_⟩
      cases i using Fin.cases <;> rfl
  map_smul' _ _ := by
    refine Prod.ext ?_ (Prod.ext rfl ?_)
    · funext i
      cases i using Fin.cases <;> rfl
    · funext ⟨i,_⟩
      cases i using Fin.cases <;> rfl

private theorem project_atom (t : ℝ) (y : X 3) :
    project (atom t y) = observe G univ (SignedGraph.atom (join t y)) := by
  refine Prod.ext rfl (Prod.ext ?_ ?_)
  · funext ⟨⟨i,j⟩,h⟩
    change t * y (leafIndex i j) = join t y i * join t y j
    obtain ⟨ne,hc⟩ := starGraph_adj.mp h
    cases i using Fin.cases <;> cases j using Fin.cases
    · exact (ne rfl).elim
    · rfl
    · exact mul_comm _ _
    · exact (hc.elim (Fin.succ_ne_zero _) (Fin.succ_ne_zero _)).elim
  · funext ⟨i,_⟩
    cases i using Fin.cases <;> rfl

theorem compact_star (h : Liftable (hull (m := 3))) :
    Liftable (compactBlock (starGraph (0 : Fin 4))) := by
  have he : project '' hull = compactBlock G := by
    rw [hull,compactBlock,SignedGraph.moments,LinearMap.image_convexHull,
      LinearMap.image_convexHull,image_image,image_image]
    congr 1
    ext z
    constructor
    · rintro ⟨⟨t,y⟩,⟨ht,hy⟩,rfl⟩
      refine ⟨join t y,?_,(project_atom t y).symm⟩
      intro i
      cases i using Fin.cases with
      | zero => exact ht
      | succ i => exact ⟨hy.1 i,hy.2 i⟩
    · rintro ⟨x,hx,rfl⟩
      let y : X 3 := fun i => x i.succ
      have eq : join (x 0) y = x := by
        funext i
        cases i using Fin.cases <;> rfl
      refine ⟨(x 0,y),⟨hx 0,fun i => (hx i.succ).1,fun i => (hx i.succ).2⟩,?_⟩
      exact (project_atom (x 0) y).trans (by rw [eq])
  exact he ▸ h.image project.toAffineMap

end Minlp.Leaf
