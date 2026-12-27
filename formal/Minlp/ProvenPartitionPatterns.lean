module

public import Minlp.PartitionPatternsPair
public import Minlp.PartitionPatternsBlock
public import Minlp.PartitionPatternsLP
public import Mathlib.Data.Fintype.Prod
public import Mathlib.Data.Fintype.Sum
public import Mathlib.Data.Fintype.Powerset

@[expose] public section

/-!
# From binary partitions to the exact search

Supplement A, partition patterns. Keep the column indices distinct, even
when their supports coincide. For both encodings we relate the pruned search
at an arbitrary target directly to existence of an improving binary point.
-/

noncomputable section
namespace Minlp.PartitionPatterns
open Finset

section Search
variable {I J K : Type*} {s : J → Finset I} {R : Finset I}

private theorem map_cover (e : K ↪ J) (P : Finset K) :
    CoversOn s R (P.map e) ↔ CoversOn (s ∘ e) R P := by
  constructor
  · intro h
    refine ⟨fun k hk => h.1 _ (mem_map_of_mem e hk), fun i hi => ?_⟩
    obtain ⟨j,⟨hj,hm⟩,hu⟩ := h.2 i hi
    obtain ⟨k,hk,rfl⟩ := mem_map.mp hj
    exact ⟨k,⟨hk,hm⟩,fun t ht => e.injective (hu _ ⟨mem_map_of_mem e ht.1,ht.2⟩)⟩
  · intro h
    constructor
    · intro j hj
      obtain ⟨k,hk,rfl⟩ := mem_map.mp hj
      exact h.1 _ hk
    · intro i hi
      obtain ⟨k,⟨hk,hm⟩,hu⟩ := h.2 i hi
      refine ⟨e k,⟨mem_map_of_mem e hk,hm⟩,?_⟩
      rintro j ⟨hj,hit⟩
      obtain ⟨t,ht,rfl⟩ := mem_map.mp hj
      exact congrArg e (hu _ ⟨ht,hit⟩)

variable [LinearOrder I] {f : J → ℝ} {w : I → ℝ}

/-- The search has the whole pool of valid columns as its index type. -/
theorem restricted_search (valid : J → Prop) (hn : ∀ j, valid j → (s j).Nonempty)
    (dual : ∀ j, valid j → (∑ i ∈ s j, w i) ≤ f j) (R : Finset I) (U : ℝ) :
    reaches (fun j : Subtype valid => s j.val) (fun j => f j.val) w R.card R U ↔
      ∃ P : Finset J, (∀ j ∈ P, valid j) ∧ CoversOn s R P ∧ (∑ j ∈ P, f j) < U := by
  classical
  rw [exact_search _ _ _ (fun j => hn _ j.property) (fun j => dual _ j.property) le_rfl]
  let e := Function.Embedding.subtype valid
  constructor
  · rintro ⟨P,hp,hu⟩
    refine ⟨P.map e, fun j hj => P.property_of_mem_map_subtype hj,
      (map_cover e P).mpr hp, ?_⟩
    rw [sum_map]
    exact hu
  · rintro ⟨P,hv,hp,hu⟩
    refine ⟨P.subtype valid, (map_cover e _).mp ?_, ?_⟩
    · rwa [show (P.subtype valid).map e = P from subtype_map_of_mem hv]
    · rw [← subtype_map_of_mem hv, sum_map] at hu
      exact hu

end Search

section Pair
variable {I : Type*} [LinearOrder I] [Fintype I]

def GoodCluster (good : I → (I → Bool) → Prop) (C : Finset I) :=
  C.Nonempty ∧ ∀ u ∈ C, good u (outside C)

/-- A strict target for the pair model, including its objective offset.
The cost is written with one term per unordered pair. -/
theorem pair_search (good : I → (I → Bool) → Prop)
    (c : I → I → ℝ) (symm : ∀ u v, c u v = c v u) (g : I → (I → Bool) → ℝ)
    (w : I → ℝ) (dual : ∀ C, GoodCluster good C → (∑ i ∈ C, w i) ≤ clusterCost c g C)
    (κ U : ℝ) :
    reaches (fun C : Subtype (GoodCluster good) => C.val) (fun C => clusterCost c g C.val)
      w (Fintype.card I) univ (U-κ) ↔
    ∃ s : I → I → Bool, Triangles s ∧ (∀ u, good u (s u)) ∧
      κ + ((∑ u, ∑ v with u < v ∧ s u v, c u v) + ∑ u, g u (s u)) < U := by
  have eq := restricted_search (s := id) (GoodCluster good) (fun _ h => h.1)
    dual univ (U-κ)
  rw [card_univ] at eq
  refine eq.trans ⟨?_,?_⟩
  · rintro ⟨P,hv,hp,hu⟩
    have hc : ClusterCover P := ⟨fun C h => (hv C h).1, hp⟩
    refine ⟨separate P, cover_to_pair hc, (star_rows hc good).mpr
      (fun C h => (hv C h).2), ?_⟩
    rw [← pair_value hc c symm g]
    linarith only [hu]
  · rintro ⟨s,hs,hg,hu⟩
    have hp := pair_to_cover hs
    have hh := (star_rows hp good).mp (by rwa [pair_inverse hs])
    refine ⟨partition s,fun C h => ⟨hp.1 C h,hh C h⟩,hp.2,?_⟩
    rw [pair_value hp c symm g,pair_inverse hs]
    linarith only [hu]

end Pair

namespace Block

local instance {V : Type*} : Zero (Finset V) := ⟨∅⟩

section Rows
variable {B I V : Type*} [Fintype B] [Fintype I] [DecidableEq I] [DecidableEq B] [DecidableEq V]
    (R : I → Finset (B × V))

/-- A block assignment is its set of bits equal to one. The block
identifier makes the variable sets disjoint. -/
def hits (b : B) (k : Finset V) : Finset I :=
  univ.filter fun i => ∃ v ∈ k, (b,v) ∈ R i

def Feasible (ok : B → Finset V → Prop) (x : B → Finset V) :=
  (∀ b, ok b (x b)) ∧ ∀ i, (∑ p ∈ R i, if p.2 ∈ x p.1 then (1 : ℝ) else 0) = 1

/-- Projecting a selected variable to its block is injective on each
linking row. Hence counting hit blocks gives the original unit row. -/
theorem assignment_iff
    (one : ∀ i b v t, (b,v) ∈ R i → (b,t) ∈ R i → v = t)
    (ok : B → Finset V → Prop) (x : B → Finset V) :
    Assignment ok (hits R) x ↔ Feasible R ok x := by
  have eq (i : I) :
      (∑ p ∈ R i, if p.2 ∈ x p.1 then (1 : ℝ) else 0) =
      ∑ b, if i ∈ hits R b (x b) then (1 : ℝ) else 0 := by
    rw [← sum_filter, ← sum_filter]
    refine sum_bij (fun p _ => p.1) ?_ ?_ ?_ (fun _ _ => rfl)
    · rintro ⟨b,v⟩ hp
      obtain ⟨hr,hv⟩ := mem_filter.mp hp
      exact mem_filter.mpr ⟨mem_univ _, mem_filter.mpr ⟨mem_univ _,v,hv,hr⟩⟩
    · rintro ⟨b,v⟩ hv ⟨d,t⟩ ht (e : b = d)
      subst d
      exact Prod.ext rfl (one i b v t (mem_filter.mp hv).1 (mem_filter.mp ht).1)
    · intro b hb
      obtain ⟨v,hv,hr⟩ := (mem_filter.mp (mem_filter.mp hb).2).2
      exact ⟨(b,v),mem_filter.mpr ⟨hr,hv⟩,rfl⟩
  unfold Assignment Feasible
  simp only [eq]

omit [Fintype B] [DecidableEq I] in
/-- A linked switch bit in each reduced block gives the common column
membership used to restore the zero pattern. -/
theorem linked_switch (ok : B → Finset V → Prop) (f : B → Finset V → ℝ) (sw : Finset B)
    (zero : ∀ b ∈ sw, ok b ∅) (free : ∀ b ∈ sw, f b ∅ = 0)
    (gate : ∀ b ∈ sw, ∃ σ : V, ∃ i, (b,σ) ∈ R i ∧
      ∀ k, ok b k → ∀ v ∈ k, v ≠ σ → σ ∈ k) :
    Switch ok (hits R) f sw := by
  refine switch_rows (fun _ k => k) zero ?_ free ?_ ?_
  · intro b _
    change hits R b ∅ = ∅
    simp [hits]
  · exact fun _ _ _ _ h => nonempty_iff_ne_empty.mpr h
  · intro b hb
    obtain ⟨σ,i,hi,hg⟩ := gate b hb
    exact ⟨σ,i,hg,fun k hk => mem_filter.mpr ⟨mem_univ _,σ,hk,hi⟩⟩

end Rows

section Master
variable {B I K : Type*} [Fintype B] [Fintype I] [Fintype K]
  [DecidableEq B] [DecidableEq I] [DecidableEq K] [Zero K]
  {ok : B → K → Prop} {s : B → K → Finset I} {f : B → K → ℝ} {sw : Finset B}

open scoped Classical

/-- Keep a block element exactly when its zero pattern was not deleted. -/
def ground (sw : Finset B) : Finset (I ⊕ B) :=
  univ.filter (Sum.elim (fun _ => True) (fun b => b ∉ sw))

def column (s : B → K → Finset I) (sw : Finset B) (j : B × K) : Finset (I ⊕ B) :=
  univ.filter (Sum.elim (fun i => i ∈ s j.1 j.2) (fun b => b ∉ sw ∧ b = j.1))

def available (ok : B → K → Prop) (sw : Finset B) (j : B × K) : Prop :=
  ok j.1 j.2 ∧ (j.1 ∈ sw → j.2 ≠ 0)

def weights (P : Finset (B × K)) (b : B) (k : K) : ℝ := if (b,k) ∈ P then 1 else 0

omit [Zero K] in
private theorem weight_sum (P : Finset (B × K)) (test : B → K → Prop)
    [∀ b, DecidablePred (test b)] :
    (∑ b, ∑ k with test b k, weights P b k) = 1 ↔
      ∃! j : B × K, j ∈ P ∧ test j.1 j.2 := by
  let S := univ.filter (fun j : B × K => j ∈ P ∧ test j.1 j.2)
  have eq : (∑ b, ∑ k with test b k, weights P b k) = ∑ _ ∈ S, (1 : ℝ) := by
    simp only [S, sum_filter, Fintype.sum_prod_type, weights]
    refine sum_congr rfl fun b _ => sum_congr rfl fun k _ => ?_
    by_cases h : (b,k) ∈ P <;> simp [h]
  rw [eq, sum_const, nsmul_eq_mul, mul_one, Nat.cast_eq_one, card_eq_one_iff_existsUnique]
  simp [S]

omit [Zero K] in
private theorem weight_cost (P : Finset (B × K)) :
    Cost f (weights P) = ∑ j ∈ P, f j.1 j.2 := by
  have h := Fintype.sum_prod_type (fun j : B × K => if j ∈ P then f j.1 j.2 else 0)
  rw [← sum_filter, filter_mem_eq_inter, univ_inter] at h
  simpa [Cost, weights, ite_mul] using h.symm

omit [Fintype K] [DecidableEq I] [DecidableEq K] in
theorem column_nonempty (h : Switch ok s f sw) (j : B × K) (hj : available ok sw j) :
    (column s sw j).Nonempty := by
  by_cases hb : j.1 ∈ sw
  · obtain ⟨i,hi⟩ := h.common j.1 hb
    exact ⟨.inl i, mem_filter.mpr ⟨mem_univ _, hi j.2 hj.1 (hj.2 hb)⟩⟩
  · exact ⟨.inr j.1, mem_filter.mpr ⟨mem_univ _,hb,rfl⟩⟩

/-- Exact cover on the remaining elements is precisely the binary
reduced master. Distinct assignments remain distinct column indices. -/
theorem columns_iff (P : Finset (B × K)) :
    (∀ j ∈ P, available ok sw j) ∧ CoversOn (column s sw) (ground sw) P ↔
      Reduced ok s sw (weights P) := by
  have links (i : I) :
      (∑ b, ∑ k with i ∈ s b k, weights P b k) = 1 ↔
      ∃! j ∈ P, Sum.inl i ∈ column s sw j := by
    simpa [column] using weight_sum P (fun b k => i ∈ s b k)
  have blocks (b : B) (hb : b ∉ sw) :
      (∑ k, weights P b k) = 1 ↔ ∃! j ∈ P, Sum.inr b ∈ column s sw j := by
    have eq := weight_sum P (fun d _ => b = d)
    rw [sum_eq_single b] at eq
    · simpa [column,hb] using eq
    · intro d _ hd
      simp [Ne.symm hd]
    · simp
  constructor
  · rintro ⟨hv,hp⟩
    refine ⟨⟨fun b k => by simp [weights]; split <;> norm_num, fun b k hn => ?_,
      fun i => (links i).mpr (hp.2 _ (by simp [ground]))⟩,fun b hb => ?_,
      fun b hb => (blocks b hb).mpr (hp.2 _ (by simp [ground,hb]))⟩
    · exact ite_eq_right fun h => hn (hv (b,k) h).1
    · exact ite_eq_right fun h => (hv (b,0) h).2 hb rfl
  · intro hr
    refine ⟨?_,fun j _ z hz => ?_,fun z hz => ?_⟩
    · rintro ⟨b,k⟩ hk
      constructor
      · by_contra hn
        simpa [weights,hk] using hr.1.2.1 b k hn
      · intro hb e
        change k = 0 at e
        subst k
        simpa [weights,hk] using hr.2.1 b hb
    · cases z <;> simp [column,ground] at hz ⊢
      exact hz.1
    · cases z with
      | inl i => exact (links i).mp (hr.1.2.2 i)
      | inr b =>
        have hb : b ∉ sw := (mem_filter.mp hz).2
        exact (blocks b hb).mp (hr.2.2 b hb)

variable [LinearOrder (I ⊕ B)]

/-- Deleting the zero columns does not affect the strict search target. -/
theorem block_search (h : Switch ok s f sw) (w : I ⊕ B → ℝ)
    (dual : ∀ j, available ok sw j → (∑ i ∈ column s sw j, w i) ≤ f j.1 j.2)
    (κ U : ℝ) :
    reaches (fun j : Subtype (available ok sw) => column s sw j.val)
      (fun j => f j.val.1 j.val.2) w (ground (I := I) sw).card (ground sw) (U-κ) ↔
      ∃ x, Assignment ok s x ∧ κ + (∑ b, f b (x b)) < U := by
  rw [restricted_search (s := column s sw) (f := fun j => f j.1 j.2)
    (available ok sw) (column_nonempty h) dual]
  constructor
  · rintro ⟨P,hv,hp,hu⟩
    have hr := (columns_iff P).mp ⟨hv,hp⟩
    have hi : Binary (weights P) := by
      intro b k
      unfold weights
      split <;> simp
    obtain ⟨q,hq,cost,_,binary⟩ := restore_zero h hr
    obtain ⟨x,hx,eq⟩ := (exact_cover ok s q).mp ⟨hq,binary hi⟩
    rw [← eq,encode_cost,weight_cost] at cost
    exact ⟨x,hx,by linarith only [hu,cost]⟩
  · rintro ⟨x,hx,hu⟩
    obtain ⟨hr,cost,hb⟩ := delete_zero h ((encode_iff ok s x).mpr hx)
    let q := change sw (encode x) 0
    have bin : Binary q := hb (by intro b k; unfold encode; split <;> simp)
    let P := univ.filter (fun j : B × K => q j.1 j.2 = 1)
    have eq : weights P = q := by
      funext b k
      rcases bin b k with he|he <;> simp [P,weights,he]
    obtain ⟨hv,hp⟩ := (columns_iff (ok := ok) (s := s) (sw := sw) P).mpr (eq.symm ▸ hr)
    refine ⟨P,hv,hp,?_⟩
    rw [← weight_cost,eq]
    change Cost f q = _ at cost
    rw [cost,encode_cost]
    linarith only [hu]

end Master

/-- Start with the actual linking rows and the switch implications. The
zero pattern is the empty set of active bits. Taking no switched blocks
recovers the master with all its block elements. -/
theorem binary_search {B I V : Type*} [Fintype B] [Fintype I] [Fintype V]
    [DecidableEq B] [DecidableEq I] [DecidableEq V] [LinearOrder (I ⊕ B)]
    (R : I → Finset (B × V)) (ok : B → Finset V → Prop) (f : B → Finset V → ℝ)
    (sw : Finset B) (one : ∀ i b v t, (b,v) ∈ R i → (b,t) ∈ R i → v = t)
    (zero : ∀ b ∈ sw, ok b ∅) (free : ∀ b ∈ sw, f b ∅ = 0)
    (gate : ∀ b ∈ sw, ∃ σ : V, ∃ i, (b,σ) ∈ R i ∧
      ∀ k, ok b k → ∀ v ∈ k, v ≠ σ → σ ∈ k)
    (w : I ⊕ B → ℝ)
    (dual : ∀ j, available ok sw j → (∑ i ∈ column (hits R) sw j, w i) ≤ f j.1 j.2)
    (κ U : ℝ) :
    reaches (fun j : Subtype (available ok sw) => column (hits R) sw j.val)
      (fun j => f j.val.1 j.val.2) w (ground (I := I) sw).card (ground sw) (U-κ) ↔
      ∃ x, Feasible R ok x ∧ κ + (∑ b, f b (x b)) < U := by
  rw [block_search (linked_switch R ok f sw zero free gate) w dual]
  simp_rw [assignment_iff R one ok]

end Block

namespace Scan
open StationPatterns
variable {I J : Type*} [DecidableEq I]

/-- The counter records one comparison per occurrence of an element in
a column. An element yet to occur has value infinity. -/
abbrev State (I : Type*) := (I → WithTop ℝ) × ℕ

def visit (v : ℝ) : List I → State I → State I
  | [], t => t
  | i::is, t => visit v is (Function.update t.1 i (min (t.1 i) v), t.2 + 1)

private theorem visit_spec (v : ℝ) (is : List I) (t : State I) :
    (visit v is t).2 = t.2 + is.length ∧
      ∀ i a, a ≤ (visit v is t).1 i ↔ a ≤ t.1 i ∧ (i ∈ is → a ≤ (v : WithTop ℝ)) := by
  induction is generalizing t with
  | nil => simp [visit]
  | cons j is ih =>
    rw [visit]
    obtain ⟨count,entry⟩ := ih (Function.update t.1 j (min (t.1 j) v), t.2+1)
    constructor
    · rw [count, List.length_cons]
      dsimp only
      omega
    · intro i a
      rw [entry]
      by_cases e : i = j
      · subst i
        simp
        tauto
      · simp [e]

/-- Process each column once, updating all its members at the same value. -/
def sweep (s : J → Finset I) (v : J → ℝ) : List J → State I → State I
  | [], t => t
  | j::js, t => sweep s v js (visit (v j) (s j).toList t)

private theorem sweep_spec (s : J → Finset I) (v : J → ℝ) (js : List J) (t : State I) :
    (sweep s v js t).2 = t.2 + (js.map fun j => (s j).card).sum ∧
    ∀ i a, a ≤ (sweep s v js t).1 i ↔
      a ≤ t.1 i ∧ ∀ j ∈ js, i ∈ s j → a ≤ (v j : WithTop ℝ) := by
  induction js generalizing t with
  | nil => simp [sweep]
  | cons j js ih =>
    rw [sweep]
    obtain ⟨count,entry⟩ := ih (visit (v j) (s j).toList t)
    obtain ⟨n,u⟩ := visit_spec (v j) (s j).toList t
    constructor
    · rw [count,n]
      simp [Nat.add_assoc]
    · intro i a
      rw [entry,u]
      simp [and_assoc]

/-- Under the element coverage check, a full sweep computes the exact
minimum share at every element. It makes exactly one comparison per
membership, independently of signs and ties. -/
theorem price_scan [Fintype J] (s : J → Finset I) (f : J → ℝ)
    (covered : ∀ i, ∃ j, i ∈ s j) :
    ∃ m, ExactShares s f m ∧ ∀ π,
      sweep s (share s f π) (univ : Finset J).toList (fun _ => ⊤, 0) =
        ((fun i => (m π i : WithTop ℝ)), ∑ j, (s j).card) := by
  have least (π : I → ℝ) (i : I) : ∃ r, IsLeast {r | ∃ j, i ∈ s j ∧ share s f π j = r} r := by
    obtain ⟨j,hj⟩ := covered i
    obtain ⟨k,hk,hmin⟩ := exists_min_image (univ.filter fun k => i ∈ s k)
      (share s f π) ⟨j,mem_filter.mpr ⟨mem_univ _,hj⟩⟩
    refine ⟨_,⟨k,(mem_filter.mp hk).2,rfl⟩,?_⟩
    rintro _ ⟨t,ht,rfl⟩
    exact hmin t (mem_filter.mpr ⟨mem_univ _,ht⟩)
  choose m hm using least
  refine ⟨m,hm,fun π => ?_⟩
  obtain ⟨n,u⟩ := sweep_spec s (share s f π) univ.toList (fun _ => ⊤, 0)
  refine Prod.ext ?_ (by simpa using n)
  funext i
  dsimp only
  obtain ⟨j,hj,he⟩ := (hm π i).1
  apply le_antisymm
  · rw [← he]
    exact ((u i _).mp le_rfl).2 j (mem_toList.mpr (mem_univ _)) hj
  · exact (u i _).mpr ⟨le_top,fun k _ hk => WithTop.coe_le_coe.mpr
      ((hm π i).2 ⟨k,hk,rfl⟩)⟩

/-- Count a comparison at each update, one addition per summand, a
subtraction and division per share, and two additions per final corrected
price. This counts arithmetic and comparisons, excluding bit costs. -/
theorem correction_work [Fintype I] [Fintype J] (s : J → Finset I) (f : J → ℝ)
    (π : I → ℝ) (covered : ∀ i, ∃ j, i ∈ s j) (nonempty : ∀ j, (s j).Nonempty) :
    let updates := (sweep s (share s f π) univ.toList (fun _ => ⊤, 0)).2
    updates + (∑ j, ((s j).card + 2)) + 2 * Fintype.card I ≤ 6 * ∑ j, (s j).card := by
  have union : univ.biUnion s = univ := by
    ext i
    simpa using covered i
  have elements : Fintype.card I ≤ ∑ j, (s j).card := by
    rw [← card_univ, ← union]
    exact card_biUnion_le
  have columns : Fintype.card J ≤ ∑ j, (s j).card := by
    simpa using (sum_le_sum (s := univ)
      (fun j _ => Nat.succ_le_of_lt (card_pos.mpr (nonempty j))))
  obtain ⟨_,_,h⟩ := price_scan s f covered
  simp only [h π,sum_add_distrib,sum_const,card_univ,smul_eq_mul]
  omega

end Scan

/-- The objective without its offset is a sum of the active binary monomial
coefficients. Only the complete sum is required to have the stated spacing. -/
theorem grid_round {T : Type*} (active : Finset T) (c : T → ℝ) {γ L : ℝ} (hg : 0 < γ)
    (grid : ∀ t, ∃ k : ℤ, c t = k * γ) (bound : L ≤ ∑ t ∈ active, c t) :
    (⌈L / γ⌉ : ℝ) * γ ≤ ∑ t ∈ active, c t := by
  choose k hk using grid
  have eq : (∑ t ∈ active, c t) = (↑(∑ t ∈ active, k t) : ℝ) * γ := by
    simp only [hk,Int.cast_sum,sum_mul]
  rw [eq] at bound ⊢
  exact mul_le_mul_of_nonneg_right (Int.cast_le.mpr (Int.ceil_le.mpr
    ((div_le_iff₀ hg).mpr bound))) hg.le

namespace OddCover
open StationPatterns
variable {I : Type*} [LinearOrder I] [Fintype I]

/-- A free pair for every arc of a permutation and a paid singleton at
every vertex. The Boolean flag chooses the pair. -/
def support (τ : Equiv.Perm I) (j : Bool × I) : Finset I :=
  if j.1 then {j.2,τ j.2} else {j.2}

def fee (j : Bool × I) : ℝ := if j.1 then 0 else 1

/-- On any odd ground set with a fixed-point-free permutation, the free
pairs yield a zero supergradient at price zero. There is a cover, but
all integral covers cost strictly more than the corrected bound. -/
theorem zero_supergradient (τ : Equiv.Perm I) (hne : ∀ i, τ i ≠ i) (ho : Odd (Fintype.card I)) :
    ∃ m, ExactShares (support τ) fee m ∧ corrected m 0 = 0 ∧
      (∀ i, i ∈ support τ (true,i) ∧ share (support τ) fee 0 (true,i) = m 0 i) ∧
      (∀ i, 1 - (∑ j with i ∈ support τ (true,j),
        1 / ((support τ (true,j)).card : ℝ)) = 0) ∧
      (∃ P, CoversOn (support τ) univ P) ∧
      ∀ P, CoversOn (support τ) univ P → corrected m 0 < ∑ j ∈ P, fee j := by
  have hit (i : I) : i ∈ support τ (true,i) := by simp [support]
  obtain ⟨m,hm,_⟩ := Scan.price_scan (support τ) fee (fun i => ⟨(true,i),hit i⟩)
  have zero (i : I) : m 0 i = 0 := by
    have h := (hm 0 i).2 ⟨(true,i),hit i,rfl⟩
    refine le_antisymm (by simpa [share,fee] using h) ?_
    obtain ⟨⟨b,j⟩,_,e⟩ := (hm 0 i).1
    rw [← e]
    cases b <;> simp [share,fee]
  have eq : corrected m 0 = 0 := by simp [corrected,zero]
  have size (i : I) : (support τ (true,i)).card = 2 := by
    simpa only [support,↓reduceIte] using card_pair (hne i).symm
  refine ⟨m,hm,eq,fun i => ⟨hit i,by simp [share,fee,zero]⟩,fun i => ?_,?_,fun P hp => ?_⟩
  · have two : univ.filter (fun j => i ∈ support τ (true,j)) = {i,τ.symm i} := by
      ext j
      simp [support,Equiv.eq_symm_apply,eq_comm]
    have diff : i ≠ τ.symm i := by rw [Ne,Equiv.eq_symm_apply]; exact hne i
    rw [two,sum_pair diff,size,size]
    norm_num
  · refine ⟨univ.image (fun i : I => (false,i)),fun _ _ => subset_univ _,fun i _ => ?_⟩
    refine ⟨(false,i),⟨mem_image_of_mem _ (mem_univ _),by simp [support]⟩,?_⟩
    rintro j ⟨hj,hi⟩
    obtain ⟨t,_,rfl⟩ := mem_image.mp hj
    simp [support] at hi
    rw [hi]
  · rw [eq]
    have pay : ∃ j ∈ P, j.1 = false := by
      by_contra! hn
      have cover : P.biUnion (support τ) = univ := by
        ext i
        exact iff_of_true (mem_biUnion.mpr (hp.2 i (mem_univ i)).exists) (mem_univ i)
      have hd : Set.PairwiseDisjoint (↑P) (support τ) := by
        intro j hj k hk ne
        exact disjoint_left.mpr fun i hi hi' => ne ((hp.2 i (mem_univ i)).unique
          ⟨hj,hi⟩ ⟨hk,hi'⟩)
      have even : Fintype.card I = P.card * 2 := by
        rw [← card_univ, ← cover,card_biUnion hd]
        have h (j : Bool × I) (hj : j ∈ P) : (support τ j).card = 2 := by
          obtain ⟨b,i⟩ := j
          cases b
          · exact (hn (false,i) hj rfl).elim
          · exact size i
        rw [sum_congr rfl h,sum_const,smul_eq_mul]
      obtain ⟨k,hk⟩ := ho
      omega
    obtain ⟨j,hj,paid⟩ := pay
    exact sum_pos' (fun t _ => by unfold fee; split <;> simp) ⟨j,hj,by simp [fee,paid]⟩

end OddCover
end Minlp.PartitionPatterns
