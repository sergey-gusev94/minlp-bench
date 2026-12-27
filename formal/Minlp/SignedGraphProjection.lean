module

public import Minlp.SignedGraphDichotomy
public import Minlp.AllocationPath

@[expose] public section

/-!
# Necessity by projection onto an all-positive subgraph

A graph copy can discard edges between kept vertices. To express the exact
image, retain only the requested coordinates. Edges use ordered endpoints,
so the two copies of every product agree on the hull. The last theorem
takes the two analytic nonliftability obstructions as explicit hypotheses.
-/

noncomputable section
namespace Minlp.SignedGraph

open SimpleGraph Set
open Minlp.AllocationPath (Liftable)

variable {V W : Type} {G : SimpleGraph V} {H : SimpleGraph W} {P N : Set V}

/-- The square index set contains exactly the retained loops. -/
abbrev Observations (G : SimpleGraph V) (L : Set V) :=
  (V → ℝ) × ({e : V × V // G.Adj e.1 e.2} → ℝ) × (L → ℝ)

def observe (G : SimpleGraph V) (L : Set V) : Point V →ₗ[ℝ] Observations G L where
  toFun x := (x.1,fun e => x.2.1 e.val.1 e.val.2,fun i => x.2.2 i)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def hull (G : SimpleGraph V) (P N : Set V) :=
  observe G (P ∪ N) '' {z | Signed G P N z}

def restrict (f : W → V) : Point V →ₗ[ℝ] Point W where
  toFun z := (fun i => z.1 (f i),fun i j => z.2.1 (f i) (f j),fun i => z.2.2 (f i))
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Restriction is onto the compact hull. Extend a box atom by zero,
then take convex hulls using linearity of the restriction. -/
theorem restrict_moments {f : W → V} (inj : Function.Injective f) :
    restrict f '' moments V = moments W := by
  rw [moments,moments,LinearMap.image_convexHull]
  congr 1
  ext z
  constructor
  · rintro ⟨_,⟨x,hx,rfl⟩,rfl⟩
    exact ⟨x ∘ f,fun i => hx (f i),rfl⟩
  · rintro ⟨x,hx,rfl⟩
    let y := Function.extend f x (fun _ => 0)
    have hy : y ∈ box V := by
      intro i
      by_cases hi : ∃ j, f j = i
      · obtain ⟨j,rfl⟩ := hi
        rw [show y (f j) = x j from inj.extend_apply _ _ _]
        exact hx j
      · rw [show y i = 0 from Function.extend_apply' _ _ _ hi]
        exact ⟨le_rfl,zero_le_one⟩
    refine ⟨_,⟨y,hy,rfl⟩,?_⟩
    change atom (y ∘ f) = atom x
    exact congrArg atom (funext fun j => inj.extend_apply x (fun _ => 0) j)

/-- Keep the means and squares of a positive vertex set and only the
products specified by the subgraph. -/
def project (f : Copy H G) (pos : ∀ i, f i ∈ P) (N : Set V) :
    Observations G (P ∪ N) →ₗ[ℝ] Observations H (univ ∪ ∅) where
  toFun z := (fun i => z.1 (f i),
    fun e => z.2.1 ⟨(f e.val.1,f e.val.2),f.toHom.map_adj e.property⟩,
    fun i => z.2.2 ⟨f i,Or.inl (pos i)⟩)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem project_observe (f : Copy H G) (pos : ∀ i, f i ∈ P) (N : Set V) (x : Point V) :
    project f pos N (observe G (P ∪ N) x) =
      observe H (univ ∪ ∅) (restrict f x) := rfl

theorem projection (f : Copy H G) (pos : ∀ i, f i ∈ P) (disj : Disjoint P N) :
    project f pos N '' hull G P N = hull H univ ∅ := by
  ext y
  have inj : Function.Injective f := f.injective
  constructor
  · rintro ⟨_,⟨x,⟨u,hu,m,prod,up,_⟩,rfl⟩,rfl⟩
    refine ⟨restrict f x,⟨restrict f u,?_,fun i => m (f i),
      fun i j h => prod _ _ (f.toHom.map_adj h),fun i _ => up _ (pos i),by simp⟩,rfl⟩
    rw [← restrict_moments inj]
    exact mem_image_of_mem _ hu
  · rintro ⟨z,⟨w,hw,m,prod,up,_⟩,rfl⟩
    rw [← restrict_moments inj] at hw
    obtain ⟨u,hu,rfl⟩ := hw
    let s := Function.extend f z.2.2 u.2.2
    let x : Point V := (u.1,u.2.1,s)
    have same (j) : s (f j) = z.2.2 j := inj.extend_apply _ _ j
    have rest (i) (hi : ¬ ∃ j, f j = i) : s i = u.2.2 i := Function.extend_apply' _ _ _ hi
    refine ⟨_,⟨x,⟨u,hu,fun _ => rfl,fun _ _ _ => rfl,?_,?_⟩,rfl⟩,?_⟩
    · intro i _
      change u.2.2 i ≤ s i
      by_cases hi : ∃ j, f j = i
      · obtain ⟨j,rfl⟩ := hi
        rw [same]
        exact up j (mem_univ _)
      · exact (rest i hi).symm.le
    · intro i hi
      exact (rest i (by rintro ⟨j,rfl⟩; exact Set.disjoint_left.mp disj (pos j) hi)).le
    · rw [project_observe]
      exact Prod.ext (funext m) (Prod.ext (funext fun e => prod _ _ e.property)
        (funext fun i => same i))

theorem liftable_subgraph (h : Liftable (hull G P N)) (disj : Disjoint P N)
    (sub : H ⊑ G.induce P) : Liftable (hull H univ ∅) := by
  obtain ⟨g⟩ := sub
  let f := (Copy.induce G P).comp g
  have pos (i) : f i ∈ P := (g i).property
  rw [← projection f pos disj]
  exact h.image (project f pos N).toAffineMap

/-- The only nonliftability inputs are the two fixed all-positive hulls.
There is no induced-subgraph hypothesis on the obstruction copies. -/
theorem necessity [Finite V] (disj : Disjoint P N)
    (path : ¬ Liftable (hull (pathGraph 4) univ ∅))
    (star : ¬ Liftable (hull (starGraph (0 : Fin 5)) univ ∅))
    (h : Liftable (hull G P N)) : ComponentsAllowed (G.induce P) := by
  apply components_iff.mpr
  rintro (hp|hs)
  · exact path (liftable_subgraph h disj hp)
  · exact star (liftable_subgraph h disj hs)

end Minlp.SignedGraph
