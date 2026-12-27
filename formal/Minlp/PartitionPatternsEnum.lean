module

public import Minlp.CardinalityCore

@[expose] public section

/-!
# Exact enumeration of quadratic partition patterns

See the complete pattern generation and pattern-count sections of
`report/topics/partition-patterns`. A point is the set of variables at one.
Each quadratic coefficient is indexed by its two-element set of endpoints.
An equality or a lower side can be tested by including the negated row.
-/

noncomputable section
open Finset
open Minlp.CardinalityCore (cheapest cheapest_spec)

namespace Minlp.PatternEnumeration

section Rows
variable {V : Type*} [DecidableEq V]

structure Row (V : Type*) where
  linear : V → ℚ
  pair : Finset V → ℚ
  rhs : ℚ

namespace Row

variable (g : Row V) {O H A B : Finset V}

def value (A : Finset V) : ℚ :=
  (∑ v ∈ A, g.linear v) + ∑ e ∈ A.powersetCard 2, g.pair e

/-- The diagonal never contributes. -/
def q (v w : V) : ℚ := if v = w then 0 else g.pair {v, w}

def conditioned (O : Finset V) (v : V) : ℚ :=
  g.linear v + ∑ w ∈ O, g.q v w

def ell (O H : Finset V) (v : V) : ℚ :=
  g.conditioned O v + ∑ w ∈ H, min 0 (g.q v w)

private theorem pair_insert {v : V} (hv : v ∉ A) :
    ∑ e ∈ (insert v A).powersetCard 2, g.pair e =
    (∑ e ∈ A.powersetCard 2, g.pair e) + ∑ w ∈ A, g.q v w := by
  rw [powersetCard_succ_insert hv 1, sum_union]
  · congr 1
    symm
    refine sum_bij (fun w _ => {v,w}) ?_ ?_ ?_ ?_
    · exact fun w hw => mem_image.mpr ⟨{w}, mem_powersetCard.mpr
        ⟨singleton_subset_iff.mpr hw, card_singleton w⟩, rfl⟩
    · intro w hw t _ h
      have hne : w ≠ v := fun e => hv (e ▸ hw)
      have : w ∈ ({v,t} : Finset V) := h ▸ mem_insert_of_mem (mem_singleton_self w)
      simpa [hne] using this
    · intro e he
      obtain ⟨s,hs,rfl⟩ := mem_image.mp he
      obtain ⟨hs,hc⟩ := mem_powersetCard.mp hs
      obtain ⟨w,rfl⟩ := card_eq_one.mp hc
      exact ⟨w,singleton_subset_iff.mp hs,rfl⟩
    · intro w hw
      exact ite_eq_right (show v ≠ w from fun e => hv (e.symm ▸ hw))
  · apply disjoint_left.mpr
    intro e he h
    obtain ⟨s,_,rfl⟩ := mem_image.mp h
    exact hv ((mem_powersetCard.mp he).1 (mem_insert_self v s))

theorem marginal {v : V} (hv : v ∉ A) :
    g.value (insert v A) = g.value A + g.conditioned A v := by
  rw [value, sum_insert hv, pair_insert g hv, value, conditioned]
  ring

/-- Only pairs of newly selected variables remain in the quadratic sum. -/
theorem increment (hd : Disjoint O A) :
    g.value (O ∪ A) = g.value O + (∑ v ∈ A, g.conditioned O v) +
      ∑ e ∈ A.powersetCard 2, g.pair e := by
  induction A using Finset.induction_on with
  | empty =>
    have h : (∅ : Finset V).powersetCard 2 = ∅ := powersetCard_eq_empty.mpr (by simp)
    simp [h]
  | @insert v A hv ih =>
    obtain ⟨ho,hd⟩ := disjoint_insert_right.mp hd
    rw [union_insert, marginal g (by simp [ho, hv]), ih hd, sum_insert hv,
      pair_insert g hv, conditioned, sum_union hd, conditioned]
    ring

/-- Further decisions move a free variable either into the set of ones or
out of consideration. Neither can decrease the marginal lower bound. -/
theorem ell_mono (hd : Disjoint O A) (hab : Disjoint A B) (h : A ∪ B ⊆ H) (v : V) :
    g.ell O H v ≤ g.ell (O ∪ A) B v := by
  have hneg := sum_le_sum_of_subset_of_nonpos (f := fun w => min 0 (g.q v w))
    h (fun _ _ _ => min_le_left ..)
  rw [sum_union hab] at hneg
  have ha := sum_le_sum (s := A) fun w _ => min_le_right (0 : ℚ) (g.q v w)
  simp only [ell, conditioned, sum_union hd]
  linarith

theorem ell_le (hd : Disjoint O A) (ha : A ⊆ H) (v : V) :
    g.ell O H v ≤ g.conditioned (O ∪ A) v := by
  simpa [ell] using g.ell_mono (B := ∅) hd (by simp) (by simpa using ha) v

/-- Every extension can be charged one marginal lower bound per selected bit. -/
theorem charge (hd : Disjoint O A) (ha : A ⊆ H) :
    g.value O + ∑ v ∈ A, g.ell O H v ≤ g.value (O ∪ A) := by
  induction A using Finset.induction_on with
  | empty => simp
  | @insert v A hv ih =>
    obtain ⟨ho,hd⟩ := disjoint_insert_right.mp hd
    have hs := (subset_insert v A).trans ha
    rw [sum_insert hv, union_insert, marginal g (by simp [ho,hv]), add_comm (g.ell O H v),
      ← add_assoc]
    exact add_le_add (ih hd hs) (g.ell_le hd hs v)

def floor (O H : Finset V) : ℚ :=
  g.value O + ∑ v ∈ H, min 0 (g.ell O H v)

theorem subtree_bound (hd : Disjoint O A) (ha : A ⊆ H) :
    g.floor O H ≤ g.value (O ∪ A) := by
  refine le_trans (add_le_add le_rfl ?_) (g.charge hd ha)
  exact (sum_le_sum_of_subset_of_nonpos ha (fun _ _ _ => min_le_left ..)).trans
    (sum_le_sum fun _ _ => min_le_right ..)

theorem monotone (hd : Disjoint O H) (ht : ∀ v ∈ H, 0 ≤ g.ell O H v)
    (ha : A ⊆ B) (hb : B ⊆ H) :
    g.value (O ∪ A) ≤ g.value (O ∪ B) := by
  have hA := ha.trans hb
  have hd' : Disjoint (O ∪ A) (B \ A) :=
    disjoint_union_left.mpr ⟨hd.mono_right (sdiff_subset.trans hb), disjoint_sdiff_self_right⟩
  have step := g.charge hd' (Subset.rfl : B \ A ⊆ B \ A)
  rw [union_assoc, union_sdiff_of_subset ha] at step
  refine le_trans (le_add_of_nonneg_right (sum_nonneg ?_)) step
  intro v hv
  exact (ht v (hb (mem_sdiff.mp hv).1)).trans
    (g.ell_mono (hd.mono_right hA) disjoint_sdiff_self_right
      (by rwa [union_sdiff_of_subset ha]) v)

def firstSum {T : Type*} [DecidableEq T] (S : Finset T) (k : ℕ) (f : T → ℚ) : ℚ :=
  ∑ u ∈ cheapest S f k, f u

private theorem firstSum_le {T : Type*} [DecidableEq T] {S U : Finset T} {k : ℕ}
    (h : U ⊆ S) (hc : U.card = k) (f : T → ℚ) :
    firstSum S k f ≤ ∑ u ∈ U, f u :=
  (cheapest_spec S f k (hc ▸ card_le_card h)).2.2 _ h hc

/-- Sum the k smallest conditioned coefficients and the choose(k,2) smallest
nonpositive pair contributions. The latter sum is the negative of the sum
of the largest negative magnitudes. -/
def sizeFloor (O H : Finset V) (k : ℕ) : ℚ :=
  g.value O + firstSum H k (g.conditioned O) +
    firstSum (H.powersetCard 2) (k.choose 2) (fun e => min 0 (g.pair e))

theorem size_bound (hd : Disjoint O A) (ha : A ⊆ H) :
    g.sizeFloor O H A.card ≤ g.value (O ∪ A) := by
  rw [increment g hd, sizeFloor]
  exact add_le_add (add_le_add le_rfl (firstSum_le ha rfl _))
    ((firstSum_le (powersetCard_mono ha) (card_powersetCard 2 A) _).trans
      (sum_le_sum fun _ _ => min_le_right ..))

end Row

/-- A block row always applies. A star row applies when its centre is
selected. Adding members cannot turn off a row that already applies. -/
structure System (V I : Type*) where
  row : I → Row V
  applies : I → Finset V → Prop
  persist : ∀ i, Monotone (applies i)

namespace System

open scoped Classical

variable {I : Type*} (P : System V I) {O H A B S : Finset V}

def accepts (S : Finset V) : Prop :=
  ∀ i, P.applies i S → (P.row i).value S ≤ (P.row i).rhs

def possible (O H : Finset V) : Prop :=
  ∀ i, P.applies i O → (P.row i).floor O H ≤ (P.row i).rhs

theorem no_false_cut (ho : O ⊆ S) (hs : S ⊆ O ∪ H) (hp : P.accepts S) :
    P.possible O H := by
  intro i hi
  have ha : S \ O ⊆ H := by
    intro v hv
    exact (mem_union.mp (hs (mem_sdiff.mp hv).1)).resolve_left (mem_sdiff.mp hv).2
  have h := (P.row i).subtree_bound disjoint_sdiff_self_right ha
  rw [union_sdiff_of_subset ho] at h
  exact h.trans (hp i (P.persist i ho hi))

/-- Search all remaining bits in the given order. Each child recomputes
the row bounds after its fixing. -/
def search (O : Finset V) : List V → Finset (Finset V)
  | [] => if P.accepts O then {O} else ∅
  | v :: vs => if P.possible O (insert v vs.toFinset) then
      search O vs ∪ search (insert v O) vs
    else ∅

theorem search_exact (vs : List V) :
    S ∈ P.search O vs ↔ O ⊆ S ∧ S ⊆ O ∪ vs.toFinset ∧ P.accepts S := by
  induction vs generalizing O with
  | nil =>
    simp only [search, List.toFinset_nil, union_empty]
    by_cases h : P.accepts O
    · rw [ite_eq_left h, mem_singleton]
      exact ⟨by rintro rfl; exact ⟨Subset.rfl,Subset.rfl,h⟩,
        fun ⟨h₁,h₂,_⟩ => Subset.antisymm h₂ h₁⟩
    · rw [ite_eq_right h]
      simp only [notMem_empty, false_iff]
      rintro ⟨h₁,h₂,h₃⟩
      exact h (Subset.antisymm h₂ h₁ ▸ h₃)
  | cons v vs ih =>
    rw [search, List.toFinset_cons]
    split
    · rw [mem_union, ih, ih, union_insert, insert_union]
      constructor
      · rintro (⟨ho,hs,hp⟩|⟨ho,hs,hp⟩)
        · exact ⟨ho, hs.trans (subset_insert ..), hp⟩
        · exact ⟨(subset_insert ..).trans ho, hs, hp⟩
      · rintro ⟨ho,hs,hp⟩
        by_cases hv : v ∈ S
        · exact Or.inr ⟨insert_subset hv ho, hs, hp⟩
        · refine Or.inl ⟨ho, ?_, hp⟩
          intro u hu
          exact (mem_insert.mp (hs hu)).resolve_left fun e => hv (e ▸ hu)
    · rename_i hn
      simp only [notMem_empty, false_iff]
      exact fun ⟨ho,hs,hp⟩ => hn (P.no_false_cut ho hs hp)

/-- The marginal test covers every row that could become active, even those
whose centre is not yet fixed to one. -/
def test (O H : Finset V) : Prop :=
  ∀ i, P.applies i (O ∪ H) → ∀ v ∈ H, 0 ≤ (P.row i).ell O H v

/-- The test remains true after fixing any set of bits. -/
theorem test_preserved (hd : Disjoint O H) (ht : P.test O H)
    (hab : Disjoint A B) (hs : A ∪ B ⊆ H) : P.test (O ∪ A) B := by
  intro i hi v hv
  rw [union_assoc] at hi
  have h := P.persist i (union_subset_union_right hs) hi
  exact (ht i h v (hs (mem_union_right _ hv))).trans
    ((P.row i).ell_mono (hd.mono_right (subset_union_left.trans hs)) hab hs v)

theorem downward (hd : Disjoint O H) (ht : P.test O H)
    (ha : A ⊆ B) (hb : B ⊆ H) (hp : P.accepts (O ∪ B)) :
    P.accepts (O ∪ A) := by
  intro i hi
  have h := P.persist i (union_subset_union_right ha) hi
  have h' := P.persist i (union_subset_union_right hb) h
  exact ((P.row i).monotone hd (ht i h') ha hb).trans (hp i h)

def pool (O H : Finset V) : Finset (Finset V) :=
  H.powerset.filter (fun A => P.accepts (O ∪ A))

theorem mem_pool : A ∈ P.pool O H ↔ A ⊆ H ∧ P.accepts (O ∪ A) := by
  rw [pool, mem_filter, mem_powerset]

theorem binary_count (O H : Finset V) : (P.pool O H).card ≤ 2 ^ H.card := by
  exact (card_filter_le ..).trans_eq (card_powerset H)

/-- Different size-(K+1) extensions can use different applicable rows.
To certify a relaxed tolerance, include its allowance in those row sides. -/
theorem count (hd : Disjoint O H) (ht : P.test O H) (K : ℕ)
    (cut : ∀ A ⊆ H, A.card = K + 1 → ∃ i, P.applies i (O ∪ A) ∧
      (P.row i).rhs < (P.row i).sizeFloor O H (K + 1)) :
    (P.pool O H).card ≤ ∑ k ∈ range (K+1), H.card.choose k := by
  let families := (range (K + 1)).biUnion (fun k => H.powersetCard k)
  have incl : P.pool O H ⊆ families := by
    intro B hB
    obtain ⟨hb,hp⟩ := P.mem_pool.mp hB
    refine mem_biUnion.mpr ⟨B.card, mem_range.mpr ?_, mem_powersetCard.mpr ⟨hb,rfl⟩⟩
    by_contra! hlarge
    obtain ⟨A,ha,hc⟩ := exists_subset_card_eq hlarge
    obtain ⟨i,hi,hcut⟩ := cut A (ha.trans hb) hc
    have h := (P.row i).size_bound (hd.mono_right (ha.trans hb)) (ha.trans hb)
    rw [hc] at h
    exact hcut.not_ge (h.trans (P.downward hd ht ha hb hp i hi))
  exact (card_le_card incl).trans
    (card_biUnion_le.trans_eq (sum_congr rfl fun k _ => card_powersetCard k H))

end System

end Rows

namespace System

open scoped Classical
variable {V I : Type*} [LinearOrder V] (P : System V I) {O H A B : Finset V}

/-- In increasing order, every permitted next index follows all the selected ones. -/
def remaining (H A : Finset V) : Finset V :=
  H.filter (fun v => ∀ u ∈ A, u < v)

/-- The increasing search starts at the empty extension and stops a branch
as soon as any applicable side fails. -/
inductive Visited (O H : Finset V) : Finset V → Prop
  | root (h : P.accepts O) : Visited O H ∅
  | next {A : Finset V} {v : V} (ha : Visited O H A) (hv : v ∈ remaining H A)
      (h : P.accepts (O ∪ insert v A)) : Visited O H (insert v A)

theorem increasing_exact (hd : Disjoint O H) (ht : P.test O H) :
    P.Visited O H A ↔ A ∈ P.pool O H := by
  rw [mem_pool]
  constructor
  · intro h
    induction h with
    | root h => simpa using h
    | next _ hv h ih => exact ⟨insert_subset (mem_filter.mp hv).1 ih.1, h⟩
  · induction A using Finset.induction_on_max with
    | empty =>
      rintro ⟨_,h⟩
      exact .root (by simpa using h)
    | @insert v A hmax ih =>
      rintro ⟨ha,hp⟩
      have sub := subset_insert v A
      exact .next (ih ⟨sub.trans ha, P.downward hd ht sub ha hp⟩)
        (mem_filter.mpr ⟨ha (mem_insert_self ..), hmax⟩) hp

/-- Even rejected children have only one possible parent since the latest
insertion is the maximum element. -/
theorem unique_parent {v w : V} (hv : v ∈ remaining H A) (hw : w ∈ remaining H B)
    (h : insert v A = insert w B) : v = w ∧ A = B := by
  have le {v w : V} {A B : Finset V} (hw : w ∈ remaining H B)
      (h : insert v A = insert w B) : v ≤ w := by
    have hm : v ∈ insert w B := h ▸ mem_insert_self v A
    exact (mem_insert.mp hm).elim (fun e => e.le) (fun t => ((mem_filter.mp hw).2 v t).le)
  have e := le_antisymm (le hw h) (le hv h.symm)
  subst w
  have hA : v ∉ A := fun m => lt_irrefl v ((mem_filter.mp hv).2 v m)
  have hB : v ∉ B := fun m => lt_irrefl v ((mem_filter.mp hw).2 v m)
  have he := congrArg (fun S => S.erase v) h
  rw [erase_insert hA, erase_insert hB] at he
  exact ⟨rfl, he⟩

def rejected (O H : Finset V) : Finset (Finset V) :=
  (P.pool O H).biUnion (fun A => ((remaining H A).image (fun v => insert v A)).filter
    (fun B => ¬P.accepts (O ∪ B)))

theorem rejected_count (O H : Finset V) :
    (P.rejected O H).card ≤ ∑ A ∈ P.pool O H, (remaining H A).card := by
  exact card_biUnion_le.trans (sum_le_sum fun _ _ =>
    (card_filter_le ..).trans card_image_le)

end System

end Minlp.PatternEnumeration
