module

public import Minlp.SignedGraph
public import Minlp.AllocationSimplex
public import Minlp.AllocationMomentDNN

@[expose] public section

/-!
# Compact moment blocks on at most three vertices

A single box is an allocation face with a zero equality map. Retaining
all ordered pairs, including the diagonal, gives the full cube moment
hull by a linear projection. Its simplices have at most four vertices.
-/

namespace Minlp.SignedGraph
open AllocationSupport
noncomputable section

variable {V : Type}

def unpackCube : Moments ℝ Empty (fun _ _ : V => True) →ₗ[ℝ] Point V where
  toFun z := (z.1,fun i j => z.2.1 ⟨(i,j),trivial⟩,fun i => z.2.1 ⟨(i,i),trivial⟩)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

private theorem unpack_lift (x : V → ℝ) (t : Empty → ℝ) :
    unpackCube (lift (fun _ _ : V => True) x t) = atom x := by
  refine Prod.ext rfl (Prod.ext rfl (funext fun i => ?_))
  exact (sq (x i)).symm

/-- The cube moment hull is the image of the allocation moment formulation
with all pairs retained. In particular, the bound on matrix order also
holds when all three squares are required as equalities. -/
theorem cube_blocks [Finite V] (hs : Nat.card V ≤ 3) :
    ∃ C : Finset (Finset (V → ℝ)), (∀ s ∈ C, s.card ≤ 4) ∧
      moments V = unpackCube '' momentSDP C (fun _ _ : V => True) (Empty.elim : Empty → V) := by
  classical
  let := Fintype.ofFinite V
  have hcard : Fintype.card V ≤ 3 := by rwa [← Nat.card_eq_fintype_card]
  let A : (V → ℝ) →ₗ[ℝ] ℝ := 0
  have hb : box V = Set.Icc (0 : V → ℝ) 1 := by
    ext x
    exact forall_and
  have hd : Module.finrank ℝ (LinearMap.ker (columns A Finset.univ)) ≤ 3 := by
    refine (Submodule.finrank_le _).trans ?_
    simpa [Module.finrank_pi] using hcard
  obtain ⟨c,_⟩ := simplex_cover_extreme A 0 (fun _ _ : V => True) (Empty.elim : Empty → V)
    (fun x => x ∈ box V) ({()} : Finset Unit) (fun _ => Finset.univ) (fun _ => 0)
    (fun _ => 1) 3 3 1 (by simp) (fun _ _ => ⟨by simpa using hcard,hd⟩)
    (by simp) (by change Convex ℝ (box V); rw [hb]; exact convex_Icc _ _)
    (fun _ _ x _ hx => hb.symm ▸ hx) (by simp [hb,A])
  refine ⟨c.simplices,c.size,?_⟩
  rw [← c.moment_lift le_rfl, LinearMap.image_convexHull,moments]
  congr 1
  ext p
  constructor
  · rintro ⟨x,hx,rfl⟩
    exact ⟨_,⟨x,0,hx,fun i => i.elim,rfl⟩,unpack_lift x _⟩
  · rintro ⟨_,⟨x,t,hx,_,rfl⟩,rfl⟩
    exact ⟨x,hx,(unpack_lift x t).symm⟩

end
end Minlp.SignedGraph
