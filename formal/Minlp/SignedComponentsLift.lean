module

public import Minlp.SignedSmall

@[expose] public section

/-!
# Finite semidefinite lifts by positive components

The only lift inputs in the sufficiency theorem are the compact graph hulls
of the positive components. All remaining constraints are finite intersections
of affine equations, scalar inequalities and preimages of homogenized blocks.
`Minlp.SignedClassification` supplies all three inputs to `classification`.
-/

noncomputable section
namespace Minlp.SignedGraph

open Set SimpleGraph
open Minlp.AllocationPath (Liftable)
open scoped Classical

section Constraints

variable {E : Type} [AddCommGroup E] [Module ℝ E]

private def Linear (f : E → ℝ) : Prop :=
  ∀ (x y : E) (a b : ℝ), f (a • x + b • y) = a*f x + b*f y

private def Linear.map {f : E → ℝ} (h : Linear f) : E →ₗ[ℝ] ℝ where
  toFun := f
  map_add' x y := by simpa using h x y 1 1
  map_smul' a x := by simpa using h x x a 0

variable [FiniteDimensional ℝ E]

private theorem lin_eq {f g : E → ℝ} (hf : Linear f) (hg : Linear g) :
    Liftable {x | f x = g x} := Liftable.eq hf.map.toAffineMap hg.map.toAffineMap

private theorem lin_le {f g : E → ℝ} (hf : Linear f) (hg : Linear g) :
    Liftable {x | f x ≤ g x} := Liftable.le hf.map.toAffineMap hg.map.toAffineMap

private theorem lin_one {f : E → ℝ} (hf : Linear f) :
    Liftable {x | f x = 1} := Liftable.eq hf.map.toAffineMap (AffineMap.const ℝ E 1)

private theorem guarded {p : Prop} {Q : E → Prop} (h : Liftable {x | Q x}) :
    Liftable {x | p → Q x} := by
  by_cases hp : p
  · simpa only [hp,true_implies] using h
  · simpa [hp] using Liftable.eq (0 : E →ᵃ[ℝ] ℝ) 0

end Constraints

variable {V : Type} {G : SimpleGraph V} {P N : Set V} [Fintype V]

theorem slice_liftable (h : ∀ c : Component G P, Liftable (compactBlock c.toSimpleGraph))
    (ω : Assignment P) : Liftable {x : ℝ × Point V | Slice G P ω x.1 x.2} := by
  choose T hT ht using fun c => compact_scaled_lift (h c)
  let S : Set (ℝ × Point V) := {x | 0 ≤ x.1 ∧
    (∀ i, i ∉ P → x.2.1 i = x.1*bit ω i) ∧
    (∀ i j, G.Adj i j → i ∉ P → x.2.2.1 i j = bit ω i*x.2.1 j) ∧
    (∀ i j, G.Adj i j → j ∉ P → x.2.2.1 i j = x.2.1 i*bit ω j) ∧
    ∀ c, (x.1,componentMap c x.2) ∈ T c}
  have he : {x : ℝ × Point V | Slice G P ω x.1 x.2} = S := by
    ext x
    constructor
    · intro hx
      refine ⟨hx.nonneg,hx.outside,hx.left,hx.right,fun c => ?_⟩
      obtain ⟨v,hv,hc⟩ := hx.block c
      refine (ht c _ _ hx.nonneg).mpr ⟨_,⟨v,hv,rfl⟩,?_⟩
      exact (map_smul (observe c.toSimpleGraph univ) x.1 v).symm.trans (agrees_iff.mp hc)
    · rintro ⟨hn,ho,hl,hr,hb⟩
      refine ⟨hn,ho,hl,hr,fun c => ?_⟩
      obtain ⟨_,⟨v,hv,rfl⟩,hc⟩ := (ht c _ _ hn).mp (hb c)
      exact ⟨v,hv,agrees_iff.mpr ((map_smul _ _ _).trans hc)⟩
  rw [he]
  unfold S
  refine Liftable.and (Liftable.nonneg (AffineMap.fst : (ℝ × Point V) →ᵃ[ℝ] ℝ)) (Liftable.and ?_ (Liftable.and ?_
    (Liftable.and ?_ ?_)))
  · refine Liftable.all fun i => guarded (lin_eq (by intro x y a b; rfl) ?_)
    intro x y a b
    change (a*x.1+b*y.1)*bit ω i = _
    ring
  · refine Liftable.all fun i => Liftable.all fun j => guarded (guarded
      (lin_eq (by intro x y a b; rfl) ?_))
    intro x y a b
    change bit ω i*(a*x.2.1 j+b*y.2.1 j) = _
    ring
  · refine Liftable.all fun i => Liftable.all fun j => guarded (guarded
      (lin_eq (by intro x y a b; rfl) ?_))
    intro x y a b
    change (a*x.2.1 i+b*y.2.1 i)*bit ω j = _
    ring
  · refine Liftable.all fun c => ?_
    exact (hT c).preimage (AffineMap.fst.prod
      ((componentMap c).toAffineMap.comp AffineMap.snd))

private abbrev Variables (P : Set V) :=
  Point V × (V → ℝ) × (Assignment P → ℝ) × (Assignment P → Point V)

private def system (G : SimpleGraph V) (P N : Set V) : Set (Variables P) :=
  {x | (∀ i, i ∈ N → x.1.2.2 i ≤ x.1.1 i) ∧
    (∀ i, i ∈ P → x.2.1 i ≤ x.1.2.2 i) ∧
    (∀ ω, Slice G P ω (x.2.2.1 ω) (x.2.2.2 ω)) ∧
    (∑ ω, x.2.2.1 ω) = 1 ∧
    (∀ i, ∑ ω, (x.2.2.2 ω).1 i = x.1.1 i) ∧
    (∀ i j, G.Adj i j → ∑ ω, (x.2.2.2 ω).2.1 i j = x.1.2.1 i j) ∧
    ∀ i, i ∈ P → ∑ ω, (x.2.2.2 ω).2.2 i = x.2.1 i}

private theorem system_liftable (N : Set V)
    (h : ∀ c : Component G P, Liftable (compactBlock c.toSimpleGraph)) :
    Liftable (system G P N) := by
  unfold system
  refine Liftable.and ?_ (Liftable.and ?_ (Liftable.and ?_ (Liftable.and ?_
    (Liftable.and ?_ (Liftable.and ?_ ?_)))))
  · refine Liftable.all fun i => guarded (lin_le ?_ ?_) <;> intro x y a b <;> rfl
  · refine Liftable.all fun i => guarded (lin_le ?_ ?_) <;> intro x y a b <;> rfl
  · refine Liftable.all fun ω => ?_
    let f : Variables P →ₗ[ℝ] (ℝ × Point V) :=
      { toFun := fun x => (x.2.2.1 ω,x.2.2.2 ω)
        map_add' := fun _ _ => rfl
        map_smul' := fun _ _ => rfl }
    exact (slice_liftable h ω).preimage f.toAffineMap
  · apply lin_one
    intro x y a b
    simp [Finset.sum_add_distrib,Finset.mul_sum]
  · refine Liftable.all fun i => lin_eq ?_ (by intro x y a b; rfl)
    intro x y a b
    simp [Finset.sum_add_distrib,Finset.mul_sum]
  · refine Liftable.all fun i => Liftable.all fun j => guarded (lin_eq ?_
      (by intro x y a b; rfl))
    intro x y a b
    simp [Finset.sum_add_distrib,Finset.mul_sum]
  · refine Liftable.all fun i => guarded (lin_eq ?_ (by intro x y a b; rfl))
    intro x y a b
    simp [Finset.sum_add_distrib,Finset.mul_sum]

/-- A finite semidefinite lift for each compact positive component suffices
for the signed hull of the entire graph. No condition on the edges incident
to the other vertices is needed. -/
theorem liftable_of_components (hPN : Disjoint P N)
    (h : ∀ c : Component G P, Liftable (compactBlock c.toSimpleGraph)) :
    Liftable (hull G P N) := by
  let f : Variables P →ᵃ[ℝ] Observations G (P ∪ N) :=
    (observe G (P ∪ N)).toAffineMap.comp AffineMap.fst
  suffices hull G P N = f '' system G P N by
    rw [this]
    exact (system_liftable N h).image f
  ext y
  constructor
  · rintro ⟨z,hz,rfl⟩
    obtain ⟨hn,s,hs,p,u,hu,hp,hm,he,hq⟩ := (signed_iff_components hPN z).mp hz
    exact ⟨(z,s,p,u),⟨hn,hs,hu,hp,hm,he,hq⟩,rfl⟩
  · rintro ⟨⟨z,s,p,u⟩,⟨hn,hs,hu,hp,hm,he,hq⟩,rfl⟩
    exact ⟨z,(signed_iff_components hPN z).mpr ⟨hn,s,hs,p,u,hu,hp,hm,he,hq⟩,rfl⟩

omit [Fintype V] in
/-- A copy can omit edges as well as vertices. The corresponding compact
block is a linear projection of the larger one. -/
theorem compact_subgraph {W : Type} {H : SimpleGraph W}
    (h : Liftable (compactBlock G)) (sub : H ⊑ G) : Liftable (compactBlock H) := by
  obtain ⟨f⟩ := sub
  let F : Observations G univ →ₗ[ℝ] Observations H univ :=
    { toFun := fun z => (fun i => z.1 (f i),
        fun e => z.2.1 ⟨(f e.val.1,f e.val.2),f.toHom.map_adj e.property⟩,
        fun i => z.2.2 ⟨f i.val,mem_univ _⟩)
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have he : compactBlock H = F '' compactBlock G := by
    rw [compactBlock,compactBlock,← restrict_moments f.injective,image_image,image_image]
    rfl
  rw [he]
  exact h.image F.toAffineMap

omit [Fintype V] in
theorem compact_star [Finite V] (center : V) (hv : Nat.card V = 4)
    (star : Liftable (compactBlock (starGraph (0 : Fin 4)))) :
    Liftable (compactBlock (starGraph center)) := by
  let e := Finite.equivFinOfCardEq hv
  let f := e.trans (Equiv.swap (e center) 0)
  have h0 : f center = 0 := Equiv.swap_apply_left _ _
  apply compact_subgraph star
  refine ⟨⟨⟨f,?_⟩,f.injective⟩⟩
  intro i j h
  obtain ⟨hne,hc⟩ := starGraph_adj.mp h
  refine starGraph_adj.mpr ⟨f.injective.ne hne,?_⟩
  rcases hc with rfl | rfl
  · exact Or.inl h0
  · exact Or.inr h0

/-- Reduction of the classification to the compact three-leaf star lift
and the two fixed nonliftability obstructions. -/
theorem classification (hPN : Disjoint P N)
    (three : Liftable (compactBlock (starGraph (0 : Fin 4))))
    (path : ¬ Liftable (hull (pathGraph 4) univ ∅))
    (star : ¬ Liftable (hull (starGraph (0 : Fin 5)) univ ∅)) :
    Liftable (hull G P N) ↔ ComponentsAllowed (G.induce P) := by
  refine ⟨necessity hPN path star,fun h => liftable_of_components hPN fun c => ?_⟩
  rcases h c with hs | ⟨hs,i,he⟩
  · exact compactBlock_small c.toSimpleGraph hs
  · rw [he]
    exact compact_star _ hs three

end Minlp.SignedGraph
