module

public import Minlp.BudgetStar
public import Minlp.LineCellsCount
public import Minlp.PolygonMinData
public import Mathlib.Order.Prod.Lex.Basic
public import Mathlib.Data.Finset.Sort

@[expose] public section

/-!
# Cells and discrete choices for the budget-star oracle

On a cell a single sorted list per weight class suffices for every count,
including at ties. We orient each unordered pair in index order so that a
tie at the representative point always selects the nonnegative side.
-/

noncomputable section
open Finset Minlp.PolygonMin

namespace Minlp.BudgetStar.Model

variable {ι : Type*} [Fintype ι] (M : Model ι)

abbrev Cut (ι : Type*) := (ι × ι) ⊕ (ι × Bool)

def positive := univ.filter (fun i => 0 < M.d i)

def verticals : Finset (Cut ι) :=
  ((M.nonpos ×ˢ M.nonpos).filter fun t =>
    Fintype.equivFin ι t.1 < Fintype.equivFin ι t.2 ∧ M.w t.1 = M.w t.2).map
      Function.Embedding.inl

def breaks : Finset (Cut ι) := (M.positive ×ˢ (univ : Finset Bool)).map Function.Embedding.inr

def boundary : Cut ι → Row
  | .inl (i,k) => ⟨M.e k - M.e i, 0, (M.d k + M.f k) - (M.d i + M.f i)⟩
  | .inr (i,h) => ⟨M.e i, M.w i, M.f i + if h then 2*M.d i else 0⟩

def regions [DecidableEq ι] :=
  LineCells.patterns (fun t => (M.boundary t).a) (fun t => (M.boundary t).b)
    (fun t => (M.boundary t).c) (M.verticals ∪ M.breaks)

def cellBound :=
  1 + M.verticals.card + 2*M.positive.card + (2*M.positive.card).choose 2 +
    2*M.positive.card*M.verticals.card

theorem verticals_card : M.verticals.card ≤ M.nonpos.card.choose 2 := by
  classical
  rw [verticals, card_map, ← card_powersetCard]
  apply card_le_card_of_injOn (fun t : ι × ι => ({t.1,t.2} : Finset ι))
  · rintro ⟨i,k⟩ h
    obtain ⟨h,hlt,_⟩ := mem_filter.mp h
    obtain ⟨hi,hk⟩ := mem_product.mp h
    exact mem_powersetCard.mpr ⟨insert_subset hi (singleton_subset_iff.mpr hk),
      card_pair (fun e => hlt.ne (congrArg _ e))⟩
  · rintro ⟨i,k⟩ h ⟨a,b⟩ h' e
    have h₁ : Fintype.equivFin ι i < Fintype.equivFin ι k := (mem_filter.mp h).2.1
    have h₂ : Fintype.equivFin ι a < Fintype.equivFin ι b := (mem_filter.mp h').2.1
    change ({i,k} : Finset ι) = {a,b} at e
    have hi : i ∈ ({a,b} : Finset ι) := e ▸ (by simp : i ∈ ({i,k} : Finset ι))
    have hk : k ∈ ({a,b} : Finset ι) := e ▸ (by simp : k ∈ ({i,k} : Finset ι))
    simp only [mem_insert, mem_singleton] at hi hk
    rcases hi with rfl|rfl <;> rcases hk with rfl|rfl <;>
      first | rfl | exact (lt_irrefl _ h₁).elim | exact (lt_asymm h₁ h₂).elim

theorem regions_card [DecidableEq ι] : M.regions.card ≤ M.cellBound := by
  have h : M.breaks.card = 2*M.positive.card := by simp [breaks, mul_comm]
  unfold cellBound
  rw [← h]
  unfold regions
  apply LineCells.card_le
  intro t ht
  obtain ⟨⟨i,k⟩,_,rfl⟩ := mem_map.mp ht
  rfl

variable [DecidableEq ι]

def Patch (u : Finset (Cut ι)) (p : ℝ × ℝ) :=
  ∀ t ∈ M.verticals ∪ M.breaks,
    if t ∈ u then 0 ≤ (M.boundary t).eval p else (M.boundary t).eval p ≤ 0

theorem patch_cover (p : ℝ × ℝ) : ∃ u : ↥M.regions, M.Patch u p := by
  obtain ⟨u,h,hp⟩ := LineCells.cover (fun t => (M.boundary t).a)
    (fun t => (M.boundary t).b) (fun t => (M.boundary t).c) (M.verticals ∪ M.breaks) p
  exact ⟨⟨u,h⟩,hp⟩

theorem labeled (u : ↥M.regions) :
    ∃ z : ℝ × ℝ, (M.verticals ∪ M.breaks).filter (fun t => 0 ≤ (M.boundary t).eval z) = u.val :=
  (LineCells.mem_patterns _ _ _).mp u.property

def key (u : ↥M.regions) (i : ι) :=
  toLex (M.endpoint (M.labeled u).choose.1 i, Fintype.equivFin ι i)

/-- Endpoint comparisons use only the label and a fixed enumeration of indices.
The representative defining `key` is needed only in the proof of sorting. -/
def comesFirst (u : ↥M.regions) (i k : ι) : Bool :=
  if Fintype.equivFin ι i < Fintype.equivFin ι k then decide (.inl (i,k) ∈ u.val)
  else if Fintype.equivFin ι k < Fintype.equivFin ι i then decide (.inl (k,i) ∉ u.val)
  else true

private theorem cut_mem {i k : ι} (hi : i ∈ M.nonpos) (hk : k ∈ M.nonpos)
    (he : M.w i = M.w k) (hlt : Fintype.equivFin ι i < Fintype.equivFin ι k) :
    Sum.inl (i,k) ∈ M.verticals ∪ M.breaks :=
  mem_union_left _ (mem_map.mpr ⟨(i,k),mem_filter.mpr ⟨mem_product.mpr ⟨hi,hk⟩,hlt,he⟩,rfl⟩)

omit [Fintype ι] [DecidableEq ι] in
private theorem cut_eval (i k : ι) (z : ℝ × ℝ) :
    (M.boundary (.inl (i,k))).eval z = M.endpoint z.1 k - M.endpoint z.1 i := by
  simp only [boundary, Row.eval, endpoint, linear]
  ring

theorem comesFirst_eq (u : ↥M.regions) {i k : ι} (hi : i ∈ M.nonpos) (hk : k ∈ M.nonpos)
    (he : M.w i = M.w k) : M.comesFirst u i k = decide (M.key u i ≤ M.key u k) := by
  apply Bool.eq_iff_iff.mpr
  simp only [comesFirst,decide_eq_true_eq,key,Prod.Lex.toLex_le_toLex]
  rcases lt_trichotomy (Fintype.equivFin ι i) (Fintype.equivFin ι k) with hlt|eq|hgt
  · rw [ite_eq_left hlt,decide_eq_true_eq]
    conv_lhs => rw [← (M.labeled u).choose_spec]
    rw [mem_filter,
      and_iff_right (M.cut_mem hi hk he hlt),M.cut_eval,sub_nonneg,and_iff_left hlt.le]
    exact le_iff_lt_or_eq
  · rw [(Fintype.equivFin ι).injective eq]
    simp
  · rw [ite_eq_right hgt.not_gt,ite_eq_left hgt,decide_eq_true_eq]
    conv_lhs => rw [← (M.labeled u).choose_spec]
    simp only [mem_filter,and_iff_right (M.cut_mem hk hi he.symm hgt),
      M.cut_eval,sub_nonneg,not_le]
    simp [hgt.not_ge]

theorem fixed_order {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    {i k : ι} (hi : i ∈ M.nonpos) (hk : k ∈ M.nonpos) (he : M.w i = M.w k)
    (h : M.key u i ≤ M.key u k) : M.endpoint p.1 i ≤ M.endpoint p.1 k := by
  have h' := (M.comesFirst_eq u hi hk he).trans (decide_eq_true h)
  unfold comesFirst at h'
  rcases lt_trichotomy (Fintype.equivFin ι i) (Fintype.equivFin ι k) with hlt|eq|hgt
  · rw [ite_eq_left hlt,decide_eq_true_eq] at h'
    simpa only [ite_eq_left h',M.cut_eval,sub_nonneg] using hp _ (M.cut_mem hi hk he hlt)
  · rw [(Fintype.equivFin ι).injective eq]
  · rw [ite_eq_right hgt.not_gt,ite_eq_left hgt,decide_eq_true_eq] at h'
    simpa only [ite_eq_right h',M.cut_eval,sub_nonpos] using hp _ (M.cut_mem hk hi he.symm hgt)

def pool (j : ι) (v : ↥M.groups) :=
  (M.nonpos.erase j).filter fun i => M.w i = v.val

def firstLeaves (u : ↥M.regions) (j : ι) (v : ↥M.groups) (n : ℕ) :=
  (((M.pool j v).toList.mergeSort (M.comesFirst u)).take n).toFinset

private theorem first_spec (u : ↥M.regions) (j : ι) (v : ↥M.groups) (n : ℕ) :
    M.firstLeaves u j v n ⊆ M.pool j v ∧
    (M.firstLeaves u j v n).card = min n (M.pool j v).card ∧
    ∀ i ∈ M.firstLeaves u j v n, ∀ k ∈ M.pool j v, k ∉ M.firstLeaves u j v n →
      M.key u i ≤ M.key u k := by
  let L := (M.pool j v).toList.mergeSort (fun i k => decide (M.key u i ≤ M.key u k))
  have he : (M.pool j v).toList.mergeSort (M.comesFirst u) = L := by
    have eq := List.map_mergeSort (l := (M.pool j v).toList) (r := M.comesFirst u)
      (s := fun i k => decide (M.key u i ≤ M.key u k)) (f := id) (by
        intro i hi k hk
        obtain ⟨hi,ei⟩ := mem_filter.mp (mem_toList.mp hi)
        obtain ⟨hk,ek⟩ := mem_filter.mp (mem_toList.mp hk)
        exact M.comesFirst_eq u (mem_erase.mp hi).2 (mem_erase.mp hk).2 (ei.trans ek.symm))
    simpa using eq
  simp only [firstLeaves,he]
  have hm (i : ι) : i ∈ L ↔ i ∈ M.pool j v := List.mem_mergeSort.trans mem_toList
  have hn : L.Nodup := (List.mergeSort_perm _ _).symm.nodup (M.pool j v).nodup_toList
  refine ⟨fun i hi => (hm i).mp (List.mem_of_mem_take (List.mem_toFinset.mp hi)), ?_, ?_⟩
  · rw [List.toFinset_card_of_nodup (hn.sublist (List.take_sublist ..))]
    simp [L]
  have order : L.Pairwise (fun i k => M.key u i ≤ M.key u k) := by
    simpa using List.pairwise_mergeSort (le := fun i k => decide (M.key u i ≤ M.key u k))
      (by simp; exact fun i k l => le_trans)
      (by simp; exact fun i k => le_total _ _) (M.pool j v).toList
  rw [← List.take_append_drop n L, List.pairwise_append] at order
  intro i hi k hk ho
  have h := (hm k).mpr hk
  rw [← List.take_append_drop n L, List.mem_append] at h
  exact order.2.2 i (List.mem_toFinset.mp hi) k
    (h.resolve_left fun hh => ho (List.mem_toFinset.mpr hh))

/-- A count exceeding the size of its pool simply duplicates the full prefix. -/
def selected (u : ↥M.regions) (j : ι) (c : M.Counts) :=
  univ.biUnion fun v => M.firstLeaves u j v (c v)

theorem cheapest_selected {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    (j : ι) (c : M.Counts) : M.Cheapest p.1 j (M.selected u j c) := by
  have sub : M.selected u j c ⊆ M.nonpos.erase j := by
    intro i hi
    obtain ⟨v,_,hv⟩ := mem_biUnion.mp hi
    exact (mem_filter.mp ((M.first_spec u j v (c v)).1 hv)).1
  refine ⟨sub.trans (erase_subset _ _),fun h => notMem_erase _ _ (sub h),?_⟩
  intro i hi k hk ne ho hw
  obtain ⟨v,_,hv⟩ := mem_biUnion.mp hi
  obtain ⟨hs,_,le⟩ := M.first_spec u j v (c v)
  obtain ⟨he,eq⟩ := mem_filter.mp (hs hv)
  exact M.fixed_order hp (mem_erase.mp he).2 hk hw (le i hv k
    (mem_filter.mpr ⟨mem_erase.mpr ⟨ne,hk⟩,hw.symm.trans eq⟩)
    (fun h => ho (mem_biUnion.mpr ⟨v,mem_univ _,h⟩)))

theorem selected_counts {u : ↥M.regions} {p : ℝ × ℝ} (hp : M.Patch u p)
    {j : ι} {S : Finset ι} (hS : M.Cheapest p.1 j S) :
    M.counts S hS.sub = M.counts _ (M.cheapest_selected hp j (M.counts S hS.sub)).sub := by
  let c := M.counts S hS.sub
  funext v
  have eq : (M.selected u j c).filter (fun i => M.w i = v.val) = M.firstLeaves u j v (c v) := by
    ext i
    constructor
    · intro hi
      obtain ⟨hs,he⟩ := mem_filter.mp hi
      obtain ⟨w,_,hw⟩ := mem_biUnion.mp hs
      have e : w = v := Subtype.ext ((mem_filter.mp ((M.first_spec u j w (c w)).1 hw)).2.symm.trans he)
      subst w
      exact hw
    · intro hi
      exact mem_filter.mpr ⟨mem_biUnion.mpr ⟨v,mem_univ _,hi⟩,
        (mem_filter.mp ((M.first_spec u j v (c v)).1 hi)).2⟩
  have le : (c v).val ≤ (M.pool j v).card := by
    apply card_le_card
    intro i hi
    obtain ⟨hs,he⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨mem_erase.mpr ⟨fun h => hS.out (h ▸ hs),hS.sub hs⟩,he⟩
  apply Fin.ext
  change (c v).val = ((M.selected u j c).filter (fun i => M.w i = v.val)).card
  rw [eq, (M.first_spec u j v (c v)).2.1, min_eq_left le]

end Minlp.BudgetStar.Model
