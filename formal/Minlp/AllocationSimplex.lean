module

public import Minlp.AllocationSimplexData
public import Minlp.AllocationFaces
public import Minlp.AllocationVertex

@[expose] public section

/-!
# Simplex covers of allocation faces

For `resource-rank-product-hulls`, a face fixes all coordinates outside F.
Its differences are images of vectors in the kernel of the columns on F.
This gives the relevant dimension even if some equality rows are redundant.
Carathéodory's theorem then applies to each face's finite set of vertices.
-/

noncomputable section
open Finset Module
open scoped Classical

namespace Minlp.AllocationSupport

variable {V L W I : Type*} [AddCommGroup W] [Module ℝ W]

/-- Independent points on a face use at most one more vertex than the
dimension of the restricted nullspace. -/
theorem simplex_size {A : (V → ℝ) →ₗ[ℝ] W} {b : W} {l u : V → ℝ}
    {F : Finset V} {s : Finset (V → ℝ)} (fixed : ∀ i, i ∉ F → l i = u i)
    (points : ∀ x ∈ s, A x = b ∧ x ∈ Set.Icc l u)
    (ind : AffineIndependent ℝ (fun x : s => x.val)) :
    s.card ≤ finrank ℝ (LinearMap.ker (columns A F)) + 1 := by
  let ext := Function.ExtendByZero.linearMap ℝ ℝ (fun i : F => (i : V))
  let K := LinearMap.ker (columns A F)
  have sub : vectorSpan ℝ (Set.range (fun x : s => x.val)) ≤ K.map ext := by
    apply Submodule.span_le.mpr
    intro d hd
    obtain ⟨_,⟨x,rfl⟩,_,⟨y,rfl⟩,rfl⟩ := Set.mem_vsub.mp hd
    obtain ⟨hx,bx⟩ := points _ x.property
    obtain ⟨hy,by'⟩ := points _ y.property
    let v := fun i : F => x.val i - y.val i
    have he : ext v = x.val - y.val := by
      change Function.extend (fun i : F => (i : V)) v 0 = _
      funext i
      by_cases hi : i ∈ F
      · exact Subtype.val_injective.extend_apply v 0 ⟨i,hi⟩
      rw [Function.extend_apply' _ _ _ (by simpa using hi), Pi.zero_apply, Pi.sub_apply]
      have eq (z : V → ℝ) (hz : z ∈ Set.Icc l u) : z i = l i :=
        le_antisymm ((hz.2 i).trans (fixed i hi).ge) (hz.1 i)
      rw [eq _ bx,eq _ by',sub_self]
    refine Submodule.mem_map.mpr ⟨v,?_,he⟩
    change A (ext v) = 0
    rw [he,map_sub,hx,hy,sub_self]
  have card := ind.card_le_finrank_succ
  rw [Fintype.card_coe] at card
  exact card.trans (Nat.add_le_add_right
    ((Submodule.finrank_mono sub).trans (Submodule.finrank_map_le ext K)) 1)

/-- A nonempty simplex of vertices covers each feasible allocation on
the closed face. A vertex list may be empty if the face is empty. -/
theorem face_simplex {A : (V → ℝ) →ₗ[ℝ] W} {b : W} {l u : V → ℝ}
    {F : Finset V} {R : Finset (V → ℝ)} {x : V → ℝ}
    (fixed : ∀ i, i ∉ F → l i = u i)
    (vertices : convexHull ℝ (R : Set (V → ℝ)) = {y | A y = b ∧ y ∈ Set.Icc l u})
    (hx : A x = b ∧ x ∈ Set.Icc l u) :
    ∃ s : Finset (V → ℝ), s ⊆ R ∧ s.card ≤ finrank ℝ (LinearMap.ker (columns A F)) + 1 ∧
      s.Nonempty ∧ AffineIndependent ℝ (fun z : s => z.val) ∧ x ∈ convexHull ℝ (s : Set (V → ℝ)) := by
  have mem : x ∈ convexHull ℝ (R : Set (V → ℝ)) := by rw [vertices]; exact hx
  let s := Caratheodory.minCardFinsetOfMemConvexHull mem
  have sub : s ⊆ R := coe_subset.mp (Caratheodory.minCardFinsetOfMemConvexHull_subseteq mem)
  have ind := Caratheodory.affineIndependent_minCardFinsetOfMemConvexHull mem
  refine ⟨s,sub,simplex_size (b := b) fixed ?_ ind,
    Caratheodory.minCardFinsetOfMemConvexHull_nonempty mem,ind,
    Caratheodory.mem_minCardFinsetOfMemConvexHull mem⟩
  intro y hy
  exact (vertices ▸ subset_convexHull ℝ (R : Set (V → ℝ)) (sub hy) :
    y ∈ {z | A z = b ∧ z ∈ Set.Icc l u})

private theorem choices_mono {m n : ℕ} (h : m ≤ n) (k : ℕ) : choices m k ≤ choices n k := by
  unfold choices
  exact (sum_le_sum fun j _ => Nat.choose_le_choose j h).trans
    (sum_le_sum_of_subset_of_nonneg (range_mono (Nat.add_le_add_right (min_le_min_left k h) 1))
      (fun _ _ _ => Nat.zero_le _))

variable [Fintype V]

/-- Enumerate nonempty, affinely independent subsets of each vertex
list. The number of simplex blocks per face is bounded in terms of the
number of varying coordinates and the restricted nullity alone. -/
theorem simplex_cover_extreme (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (E : V → V → Prop) (ℓ : L → V)
    (P : (V → ℝ) → Prop) (D : Finset I) (F : I → Finset V) (lo hi : I → V → ℝ)
    (r n N : ℕ) (count : D.card ≤ N)
    (bounds : ∀ i ∈ D, (F i).card ≤ n ∧ finrank ℝ (LinearMap.ker (columns A (F i))) ≤ r)
    (fixed : ∀ i ∈ D, ∀ j, j ∉ F i → lo i j = hi i j)
    (conv : Convex ℝ {x | P x})
    (valid : ∀ i ∈ D, ∀ x, A x = b → x ∈ Set.Icc (lo i) (hi i) → P x)
    (hull : convexHull ℝ (atoms E ℓ P) = convexHull ℝ (atoms E ℓ
      (fun x => A x = b ∧ ∃ i ∈ D, x ∈ Set.Icc (lo i) (hi i)))) :
    ∃ c : SimplexCover P E ℓ r (N * choices (3^n) (r+1)),
      ∀ s ∈ c.simplices, ∃ i ∈ D, ∀ x ∈ s,
        x ∈ Set.extremePoints ℝ {y | A y = b ∧ y ∈ Set.Icc (lo i) (hi i)} := by
  choose R size extremes vertices using fun i : D =>
    vertex_list A b (lo i) (hi i) (F i) (fixed i i.property)
  let blocks (i : D) := (small (R i) (r+1)).filter fun s : Finset (V → ℝ) =>
    s.Nonempty ∧ AffineIndependent ℝ (fun x : s => x.val)
  let family := D.attach.biUnion blocks
  have each (i : D) : (blocks i).card ≤ choices (3^n) (r+1) := by
    refine (card_filter_le ..).trans ?_
    rw [card_small]
    exact choices_mono ((size i).trans
      (Nat.pow_le_pow_right (by decide) (bounds i i.property).1)) _
  have ext (s : Finset (V → ℝ)) (hs : s ∈ family) :
      ∃ i ∈ D, ∀ x ∈ s, x ∈ Set.extremePoints ℝ {y | A y = b ∧ y ∈ Set.Icc (lo i) (hi i)} := by
    obtain ⟨i,_,h⟩ := mem_biUnion.mp hs
    refine ⟨i,i.property,fun x hx => ?_⟩
    rw [← extremes i]
    exact (mem_small.mp (mem_filter.mp h).1).1 hx
  refine ⟨⟨family,?_,?_,?_,conv,?_,?_⟩,ext⟩
  · refine card_biUnion_le.trans ((sum_le_sum fun i _ => each i).trans ?_)
    rw [sum_const_nat (fun _ _ => rfl), card_attach]
    exact Nat.mul_le_mul_right _ count
  · intro s hs
    obtain ⟨i,_,h⟩ := mem_biUnion.mp hs
    exact (mem_small.mp (mem_filter.mp h).1).2
  · intro s hs
    obtain ⟨i,_,h⟩ := mem_biUnion.mp hs
    exact (mem_filter.mp h).2
  · intro s hs x hx
    obtain ⟨i,_,h⟩ := mem_biUnion.mp hs
    have mem : x ∈ convexHull ℝ (R i : Set (V → ℝ)) :=
      subset_convexHull ℝ _ ((mem_small.mp (mem_filter.mp h).1).1 hx)
    rw [vertices] at mem
    exact valid i i.property x mem.1 mem.2
  rw [hull]
  apply convexHull_mono
  rintro _ ⟨x,t,⟨hx,i,hi',hbox⟩,ht,rfl⟩
  let j : D := ⟨i,hi'⟩
  obtain ⟨s,sub,card,ne,ind,mem⟩ :=
    face_simplex (fixed i hi') (vertices j) (x := x) ⟨hx,hbox⟩
  have smallSize := card.trans (Nat.add_le_add_right (bounds i hi').2 1)
  exact ⟨x,t,⟨s,mem_biUnion.mpr ⟨j,mem_attach _ _,mem_filter.mpr
    ⟨mem_small.mpr ⟨sub,smallSize⟩,ne,ind⟩⟩,mem⟩,ht,rfl⟩

end Minlp.AllocationSupport
