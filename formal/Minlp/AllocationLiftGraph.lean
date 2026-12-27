module

public import Minlp.AllocationFaces
public import Mathlib.Combinatorics.SimpleGraph.Acyclic

@[expose] public section

/-! # Graph bounds for the small allocation lifts -/

namespace Minlp.AllocationSupport
open Finset Module

variable {V W : Type*} {E : V → V → Prop}

/-- Five distinct vertices with exactly the edges of a cycle, listed in
cyclic order. The graph relation is symmetric in the application. -/
def InducedFiveCycle (E : V → V → Prop) (a b c d e : V) : Prop :=
  [a,b,c,d,e].Nodup ∧ E a b ∧ E b c ∧ E c d ∧ E d e ∧ E e a ∧
    ¬ E a c ∧ ¬ E b d ∧ ¬ E c e ∧ ¬ E d a ∧ ¬ E e b

private theorem other_neighbor [DecidableEq V] [DecidableRel E]
    {S : Finset V} {c : V} (h : ((S.erase c).filter (E c)).card = 2) (d : V) :
    ∃ b ∈ S, b ≠ c ∧ b ≠ d ∧ E c b := by
  obtain ⟨i,j,hij,he⟩ := card_eq_two.mp h
  have hm : ∃ b ∈ (S.erase c).filter (E c), b ≠ d := by
    rw [he]
    by_cases hd : i = d
    · exact ⟨j,by simp,hij.symm.trans_eq hd⟩
    exact ⟨i,by simp,hd⟩
  obtain ⟨b,hb,hbd⟩ := hm
  rw [mem_filter,mem_erase] at hb
  exact ⟨b,hb.1.2,hb.1.1,hbd,hb.2⟩

variable {K : Type*} [Field K] [Fintype V] [AddCommGroup W] [Module K W]
  {A : (V → K) →ₗ[K] W} {S : Finset V}

/-- A terminal support of size five induces a five-cycle. The two
nonneighbors of a chosen vertex must be adjacent to avoid an independent
triple. Their respective other neighbors complete the cycle. -/
theorem five_cycle [DecidableEq V] (had : Admissible A E S)
    (hloop : ∀ i, ¬ E i i) (hsym : ∀ i j, E i j → E j i)
    (htri : ∀ i j k, E i j → E j k → ¬ E k i)
    (hr : finrank K (LinearMap.range A) ≤ 2) (hs : S.card = 5) :
    ∃ a b c d e, S = {a,b,c,d,e} ∧ InducedFiveCycle E a b c d e := by
  classical
  have deg := (triangle_free_bounds had hloop hsym htri hr).2.2.2 hs
  obtain ⟨a,ha⟩ := card_pos.mp (show 0 < S.card by omega)
  have hn : ((S.erase a).filter (fun i => ¬ E a i)).card = 2 := by
    have h := (S.erase a).card_filter_add_card_filter_not (E a)
    rw [card_erase_of_mem ha,hs,deg a ha] at h
    omega
  obtain ⟨c,d,hcd,he⟩ := card_eq_two.mp hn
  have hspec (i : V) : ((i ≠ a ∧ i ∈ S) ∧ ¬ E a i) ↔ i = c ∨ i = d := by
    simpa only [mem_filter,mem_erase,mem_insert,mem_singleton] using
      (show i ∈ (S.erase a).filter (fun i => ¬ E a i) ↔ i ∈ ({c,d} : Finset V) by rw [he])
  obtain ⟨⟨hca,hc⟩,hac⟩ := (hspec c).mpr (.inl rfl)
  obtain ⟨⟨hda,hd⟩,had'⟩ := (hspec d).mpr (.inr rfl)
  have ecd : E c d := by
    by_contra h
    have hind : ∀ i ∈ ({a,c,d} : Finset V), ∀ j ∈ ({a,c,d} : Finset V), ¬ E i j := by
      intro i hi j hj
      simp only [mem_insert,mem_singleton] at hi hj
      grind
    have hc3 := independent_card had (I := {a,c,d}) (by simp [insert_subset_iff,ha,hc,hd]) hind
    have hu := hc3.trans ((Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)).trans hr)
    simp [hca.symm,hda.symm,hcd] at hu
  obtain ⟨b,hb,hbc,hbd,ecb⟩ := other_neighbor (deg c hc) d
  obtain ⟨e,he',hed,hec,ede⟩ := other_neighbor (deg d hd) c
  have hba : b ≠ a := fun h => hac (h ▸ hsym c b ecb)
  have hea : e ≠ a := fun h => had' (h ▸ hsym d e ede)
  have eab : E a b := by
    by_contra h
    exact ((hspec b).mp ⟨⟨hba,hb⟩,h⟩).elim hbc hbd
  have eae : E a e := by
    by_contra h
    exact ((hspec e).mp ⟨⟨hea,he'⟩,h⟩).elim hec hed
  have hbe : b ≠ e := fun h => htri b c d (hsym _ _ ecb) ecd (h.symm ▸ ede)
  have uniq : [a,b,c,d,e].Nodup := by
    simp [hba.symm,hca.symm,hda.symm,hea.symm,hbc,hbd,hbe,hcd,hec.symm,hed.symm]
  have equal : S = {a,b,c,d,e} := by
    apply Eq.symm
    apply eq_of_subset_of_card_le (by simp [insert_subset_iff,ha,hb,hc,hd,he'])
    rw [hs]
    simpa using (List.toFinset_card_of_nodup uniq).symm.le
  exact ⟨a,b,c,d,e,equal,uniq,eab,hsym _ _ ecb,ecd,ede,hsym _ _ eae,hac,
    htri d c b (hsym _ _ ecd) ecb,htri e d c (hsym _ _ ede) (hsym _ _ ecd),
    fun h => had' (hsym _ _ h),htri b a e (hsym _ _ eab) eae⟩

/-- A forest has a two-coloring and strictly fewer edges than vertices.
Extend it to a spanning tree to bound the number of unordered edges. -/
theorem forest_bounds [Nonempty V] {G : SimpleGraph V} (hg : G.IsAcyclic) :
    ∃ color : V → Bool, (∀ i j, G.Adj i j → color i ≠ color j) ∧
      (edges G.Adj).card + 1 ≤ Fintype.card V := by
  classical
  let e := Fintype.equivOfCardEq (show Fintype.card (Fin 2) = Fintype.card Bool by simp)
  refine ⟨fun i => e (hg.coloringTwo i),fun i j h =>
    fun he => (hg.coloringTwo.valid h) (e.injective he),?_⟩
  obtain ⟨T,hGT,_,ht⟩ := SimpleGraph.connected_top.exists_isTree_le_of_le_of_isAcyclic le_top hg
  have hsub : edges G.Adj ⊆ T.edgeFinset.image Sym2.toFinset := by
    intro s hs
    obtain ⟨⟨i,j⟩,hij,rfl⟩ := mem_image.mp hs
    exact mem_image.mpr ⟨s(i,j),SimpleGraph.mem_edgeFinset.mpr
      (T.mem_edgeSet.mpr (hGT (mem_filter.mp hij).2.2)),Sym2.toFinset_mk_eq⟩
  exact (Nat.add_le_add_right ((card_le_card hsub).trans card_image_le) 1).trans_eq
    ht.card_edgeFinset

end Minlp.AllocationSupport
