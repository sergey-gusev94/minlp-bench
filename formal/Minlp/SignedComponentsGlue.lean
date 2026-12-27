module

public import Minlp.SignedComponentsRound

@[expose] public section

/-!
# Assembly of the component laws

Mathlib's product-of-convex-hulls lemma glues the individual component laws
at each binary assignment. Every positive edge is internal to one component.
The final mixture realizes all retained coordinates with the indicated
square slacks.
-/

noncomputable section
namespace Minlp.SignedGraph

open Set
open scoped Classical

variable {V : Type} {G : SimpleGraph V} {P N : Set V} {ω : Assignment P}

private abbrev Blocks (G : SimpleGraph V) (P : Set V) :=
  (c : Component G P) → Point (Vert c)

private structure Glued (ω : Assignment P) (t : Blocks G P) (v : Point V) : Prop where
  block : ∀ c, Agrees v c (t c)
  outside : ∀ i, i ∉ P → v.1 i = bit ω i
  square : ∀ i, i ∉ P → v.2.2 i = bit ω i
  left : ∀ i j, i ∉ P → v.2.1 i j = bit ω i*v.1 j
  right : ∀ i j, j ∉ P → v.2.1 i j = v.1 i*bit ω j

private theorem glued_atom (ω : Assignment P) (x : (c : Component G P) → Vert c → ℝ)
    (hx : ∀ c, x c ∈ box (Vert c)) :
    ∃ v ∈ moments V, Glued ω (G := G) (fun c => atom (x c)) v := by
  let y (i : V) : ℝ := if hi : i ∈ P then
    x ((G.induce P).connectedComponentMk ⟨i,hi⟩) ⟨⟨i,hi⟩,rfl⟩ else bit ω i
  have h₁ (i : V) (hi : i ∉ P) : y i = bit ω i := dite_eq_right hi
  have h₂ (c : Component G P) (i : Vert c) : y i.1 = x c i := by
    rcases i with ⟨⟨i,hi⟩,h⟩
    change (G.induce P).connectedComponentMk ⟨i,hi⟩ = c at h
    subst c
    exact dite_eq_left hi
  have hy : y ∈ box V := by
    intro i
    by_cases hi : i ∈ P
    · rw [h₂ _ ⟨⟨i,hi⟩,rfl⟩]
      exact hx _ _
    · rw [h₁ _ hi]
      unfold bit
      rw [dite_eq_right hi]
      split <;> simp
  refine ⟨atom y,subset_convexHull ℝ _ ⟨y,hy,rfl⟩,fun c => ?_,h₁,
    fun i hi => ?_,fun i j hi => ?_,fun i j hj => ?_⟩
  · refine ⟨h₂ c,fun i => ?_,fun i j _ => ?_⟩
    all_goals simp only [atom,h₂ c]
  · change (y i)^2 = _
    rw [h₁ _ hi]
    unfold bit
    rw [dite_eq_right hi]
    split <;> norm_num
  · exact congrArg (· * y j) (h₁ i hi)
  · exact congrArg (y i * ·) (h₁ j hj)

private theorem Glued.mix {t t' : Blocks G P} {u v : Point V}
    (h : Glued ω t u) (h' : Glued ω t' v) {a b : ℝ} (hab : a+b = 1) :
    Glued ω (a • t + b • t') (a • u + b • v) := by
  have same (x : ℝ) : a*x+b*x = x := by rw [← add_mul,hab,one_mul]
  refine ⟨fun c => ?_,fun i hi => ?_,fun i hi => ?_,fun i j hi => ?_,fun i j hj => ?_⟩
  · refine ⟨fun i => ?_,fun i => ?_,fun i j e => ?_⟩
    · simp only [Pi.add_apply,Pi.smul_apply,Prod.fst_add,Prod.smul_fst,
        (h.block c).mean i,(h'.block c).mean i]
    · simp only [Pi.add_apply,Pi.smul_apply,Prod.snd_add,Prod.smul_snd,
        (h.block c).square i,(h'.block c).square i]
    · simp only [Pi.add_apply,Pi.smul_apply,Prod.snd_add,Prod.smul_snd,
        Prod.fst_add,Prod.smul_fst,(h.block c).edge i j e,(h'.block c).edge i j e]
  · change a*u.1 i + b*v.1 i = _
    rw [h.outside _ hi,h'.outside _ hi,same]
  · change a*u.2.2 i + b*v.2.2 i = _
    rw [h.square _ hi,h'.square _ hi,same]
  · change a*u.2.1 i j + b*v.2.1 i j = bit ω i*(a*u.1 j+b*v.1 j)
    rw [h.left _ _ hi,h'.left _ _ hi]
    ring
  · change a*u.2.1 i j + b*v.2.1 i j = (a*u.1 i+b*v.1 i)*bit ω j
    rw [h.right _ _ hj,h'.right _ _ hj]
    ring

variable [Fintype V]

private theorem glue (ω : Assignment P) {t : Blocks G P}
    (ht : ∀ c, t c ∈ moments (Vert c)) : ∃ v ∈ moments V, Glued ω t v := by
  have hp : t ∈ convexHull ℝ (Set.univ.pi
      (fun c : Component G P => atom '' box (Vert c))) :=
    mem_convexHull_pi fun c _ => ht c
  apply mem_convexHull_iff.mp hp {u | ∃ v ∈ moments V, Glued ω u v}
  · intro u hu
    choose x hx he using fun c => hu c (mem_univ c)
    rw [show u = fun c => atom (x c) from funext (fun c => (he c).symm)]
    exact glued_atom ω x hx
  · rintro u ⟨x,hx,h⟩ v ⟨y,hy,h'⟩ a b ha hb hab
    exact ⟨_,(convex_convexHull ℝ _) hx hy ha hb hab,h.mix h' hab⟩

/-- Resolve one scaled slice by a common law. This works unchanged for a
zero-probability assignment, where the retained scaled entries vanish. -/
theorem Slice.realize {p : ℝ} {u : Point V} (hs : Slice G P ω p u) :
    ∃ v ∈ moments V, (∀ i, p*v.1 i = u.1 i) ∧
      (∀ i j, G.Adj i j → p*v.2.1 i j = u.2.1 i j) ∧
      (∀ i ∈ P, p*v.2.2 i = u.2.2 i) ∧ ∀ i ∉ P, p*v.2.2 i = u.1 i := by
  choose t ht hu using hs.block
  obtain ⟨v,hv,h⟩ := glue ω ht
  have hm (i) : p*v.1 i = u.1 i := by
    by_cases hi : i ∈ P
    · let c := (G.induce P).connectedComponentMk ⟨i,hi⟩
      let j : Vert c := ⟨⟨i,hi⟩,rfl⟩
      rw [(h.block c).mean j]
      exact ((hu c).mean j).symm
    · rw [h.outside i hi,hs.outside i hi]
  refine ⟨v,hv,hm,fun i j e => ?_,fun i hi => ?_,fun i hi => ?_⟩
  · by_cases hi : i ∈ P
    · by_cases hj : j ∈ P
      · let c := (G.induce P).connectedComponentMk ⟨i,hi⟩
        let ii : Vert c := ⟨⟨i,hi⟩,rfl⟩
        have he : (G.induce P).Adj ⟨i,hi⟩ ⟨j,hj⟩ := e
        let jj : Vert c := ⟨⟨j,hj⟩,
          (SimpleGraph.ConnectedComponent.connectedComponentMk_eq_of_adj he).symm⟩
        rw [(h.block c).edge ii jj e]
        exact ((hu c).edge ii jj e).symm
      · rw [hs.right i j e hj,h.right i j hj,← mul_assoc,hm]
    · rw [hs.left i j e hi,h.left i j hi,mul_left_comm,hm]
  · let c := (G.induce P).connectedComponentMk ⟨i,hi⟩
    let j : Vert c := ⟨⟨i,hi⟩,rfl⟩
    rw [(h.block c).square j]
    exact ((hu c).square j).symm
  · rw [h.square i hi,hs.outside i hi]

/-- Assemble all slices. Every outside square is now equal to its mean. -/
theorem Mixture.realize {z : Point V} (hz : Mixture G P z) :
    ∃ v ∈ moments V, (∀ i, v.1 i = z.1 i) ∧
      (∀ i j, G.Adj i j → v.2.1 i j = z.2.1 i j) ∧
      (∀ i ∈ P, v.2.2 i = z.2.2 i) ∧ ∀ i ∉ P, v.2.2 i = z.1 i := by
  obtain ⟨p,u,h,hp,hm,he,hs⟩ := hz
  choose v hv hv₁ hv₂ hv₃ hv₄ using fun ω => (h ω).realize
  refine ⟨∑ ω, p ω • v ω,(convex_convexHull ℝ _).sum_mem
    (fun ω _ => (h ω).nonneg) hp (fun ω _ => hv ω),
    fun i => ?_,fun i j e => ?_,fun i hi => ?_,fun i hi => ?_⟩
  · simp only [Prod.fst_sum,Finset.sum_apply,Prod.smul_fst,Pi.smul_apply,
      smul_eq_mul,hv₁,hm]
  · simp only [Prod.snd_sum,Prod.fst_sum,Finset.sum_apply,Prod.smul_fst,
      Prod.smul_snd,Pi.smul_apply,smul_eq_mul,fun ω => hv₂ ω i j e,he i j e]
  · simp only [Prod.snd_sum,Finset.sum_apply,Prod.smul_snd,Pi.smul_apply,
      smul_eq_mul,fun ω => hv₃ ω i hi,hs i hi]
  · simp only [Prod.snd_sum,Finset.sum_apply,Prod.smul_snd,Pi.smul_apply,
      smul_eq_mul,fun ω => hv₄ ω i hi,hm i]

omit [Fintype V] in
theorem square_le_mean {v : Point V} (hv : v ∈ moments V) (i : V) : v.2.2 i ≤ v.1 i := by
  apply mem_convexHull_iff.mp hv {u | u.2.2 i ≤ u.1 i}
  · rintro _ ⟨x,hx,rfl⟩
    change (x i)^2 ≤ x i
    rw [sq]
    exact mul_le_of_le_one_right (hx i).1 (hx i).2
  · intro x hx y hy a b ha hb _
    exact add_le_add (mul_le_mul_of_nonneg_left hx ha) (mul_le_mul_of_nonneg_left hy hb)

/-- The signed hull is exactly the formulation with one mass per outside
assignment and one scaled compact moment block per positive component and
assignment. Individual positive squares receive upward slack. Each negative
square needs only its upper bound by the corresponding first moment. -/
theorem signed_iff_components (hPN : Disjoint P N) (z : Point V) :
    Signed G P N z ↔ (∀ i ∈ N, z.2.2 i ≤ z.1 i) ∧
      ∃ s : V → ℝ, (∀ i ∈ P, s i ≤ z.2.2 i) ∧ Mixture G P (z.1,z.2.1,s) := by
  constructor
  · rintro ⟨u,hu,hm,he,hs,hn⟩
    refine ⟨fun i hi => (hn i hi).trans ((square_le_mean hu i).trans (hm i).le),
      u.2.2,hs,?_⟩
    obtain ⟨p,x,hx,hp,hm',he',hs'⟩ := mixture_of_moments G P hu
    exact ⟨p,x,hx,hp,fun i => (hm' i).trans (hm i),
      fun i j e => (he' i j e).trans (he i j e),hs'⟩
  · rintro ⟨hn,s,hs,h⟩
    obtain ⟨v,hv,hm,he,hp,ho⟩ := h.realize
    exact ⟨v,hv,hm,he,fun i hi => (hp i hi).le.trans (hs i hi),
      fun i hi => (hn i hi).trans (ho i (fun hip => Set.disjoint_left.mp hPN hip hi)).symm.le⟩

/-- In particular the number of assignments is finite, including one
assignment for the empty outside set. -/
theorem assignment_count (P : Set V) :
    Fintype.card (Assignment P) = 2 ^ Fintype.card ↥(Pᶜ) := by
  simp [Assignment]

end Minlp.SignedGraph
