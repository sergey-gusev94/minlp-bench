module

public import Minlp.PartitionPatterns

@[expose] public section

/-!
# Block encoding and deletion of switched zero patterns

Each index names a private feasible binary assignment. Padding the common
index type with inadmissible assignments permits blocks of different sizes.
A linking row meets each block in at most one bit, so its contribution is
just membership in the pattern's set of hits.
-/

noncomputable section
namespace Minlp.PartitionPatterns.Block
open Finset

variable {B K I : Type*} [Fintype B] [Fintype K] [DecidableEq I]
  (ok : B → K → Prop) (s : B → K → Finset I) (f : B → K → ℝ)

def MasterRows (q : B → K → ℝ) :=
  (∀ b k, 0 ≤ q b k) ∧ (∀ b k, ¬ok b k → q b k = 0) ∧
  ∀ i, (∑ b, ∑ k with i ∈ s b k, q b k) = 1

def Full (q : B → K → ℝ) := MasterRows ok s q ∧ ∀ b, (∑ k, q b k) = 1

def Binary (q : B → K → ℝ) := ∀ b k, q b k = 0 ∨ q b k = 1

def Cost (q : B → K → ℝ) := ∑ b, ∑ k, q b k * f b k

def Assignment (x : B → K) :=
  (∀ b, ok b (x b)) ∧ ∀ i, (∑ b, if i ∈ s b (x b) then (1 : ℝ) else 0) = 1

variable [DecidableEq K]

def encode (x : B → K) (b : B) (k : K) : ℝ := if x b = k then 1 else 0

theorem encode_cost (x : B → K) : Cost f (encode x) = ∑ b, f b (x b) := by
  simp [Cost, encode, ite_mul]

omit [Fintype B] [Fintype K] in
theorem encode_injective : Function.Injective (encode (B := B) (K := K)) := by
  intro x y h
  funext b
  have he := congrFun (congrFun h b) (y b)
  simpa [encode] using he

theorem encode_iff (x : B → K) : Full ok s (encode x) ↔ Assignment ok s x := by
  have e (b : B) (i : I) :
      (∑ k with i ∈ s b k, encode x b k) = if i ∈ s b (x b) then (1 : ℝ) else 0 := by
    simp [encode]
  constructor
  · intro h
    refine ⟨fun b => ?_, fun i => ?_⟩
    · by_contra hn
      simpa [encode] using h.1.2.1 b (x b) hn
    · simpa only [e] using h.1.2.2 i
  · intro h
    refine ⟨⟨?_, ?_, fun i => ?_⟩, fun b => ?_⟩
    · intro b k
      unfold encode
      split <;> simp
    · intro b k hn
      exact ite_eq_right (fun he : x b = k => hn (he ▸ h.1 b))
    · simpa only [e] using h.2 i
    · simp [encode]

theorem exact_cover (q : B → K → ℝ) :
    Full ok s q ∧ Binary q ↔ ∃ x, Assignment ok s x ∧ encode x = q := by
  constructor
  · rintro ⟨hq, hi⟩
    have choose (b : B) : ∃ k, q b k = 1 := by
      by_contra! h
      have z : ∀ k, q b k = 0 := fun k => (hi b k).resolve_right (h k)
      simpa [z] using hq.2 b
    choose x hx using choose
    have eq : encode x = q := by
      funext b k
      by_cases he : x b = k
      · subst k
        simp [encode, hx]
      have hz : q b k = 0 := by
        refine (hi b k).resolve_right fun hk => ?_
        have two := sum_le_sum_of_subset_of_nonneg (subset_univ {x b, k})
          (f := q b) (fun i _ _ => hq.1.1 b i)
        rw [sum_pair he, hx, hk, hq.2] at two
        linarith
      simp [encode, he, hz]
    exact ⟨x, (encode_iff ok s x).mp (eq.symm ▸ hq), eq⟩
  · rintro ⟨x, hx, rfl⟩
    refine ⟨(encode_iff ok s x).mpr hx, fun b k => ?_⟩
    unfold encode
    split <;> simp

variable [DecidableEq B] [Zero K] (sw : Finset B)

structure Switch : Prop where
  allowed : ∀ b ∈ sw, ok b 0
  empty : ∀ b ∈ sw, s b 0 = ∅
  zero : ∀ b ∈ sw, f b 0 = 0
  common : ∀ b ∈ sw, ∃ i, ∀ k, ok b k → k ≠ 0 → i ∈ s b k

def Reduced (q : B → K → ℝ) :=
  MasterRows ok s q ∧ (∀ b ∈ sw, q b 0 = 0) ∧ ∀ b ∉ sw, (∑ k, q b k) = 1

variable {ok s f sw} (h : Switch ok s f sw) {q : B → K → ℝ}

def change (sw : Finset B) (q : B → K → ℝ) (d : B → ℝ) (b : B) (k : K) :=
  if b ∈ sw ∧ k = 0 then d b else q b k

include h in
omit [DecidableEq K] [DecidableEq B] in
theorem mass (hr : Reduced ok s sw q) {b : B} (hb : b ∈ sw) : (∑ k, q b k) ≤ 1 := by
  obtain ⟨i, hi⟩ := h.common b hb
  rw [← hr.1.2.2 i]
  have loc : (∑ k with i ∈ s b k, q b k) = ∑ k, q b k := by
    refine sum_subset (filter_subset _ _) fun k hk hh => ?_
    by_cases hz : k = 0
    · subst k
      exact hr.2.1 b hb
    exact hr.1.2.1 b k fun hok => hh (mem_filter.mpr ⟨hk, hi k hok hz⟩)
  rw [← loc]
  exact single_le_sum (f := fun a => ∑ k with i ∈ s a k, q a k)
    (fun a _ => sum_nonneg fun k _ => hr.1.1 a k) (mem_univ b)

include h in
theorem change_valid (hq : MasterRows ok s q) (d : B → ℝ) (hd : ∀ b ∈ sw, 0 ≤ d b) :
    MasterRows ok s (change sw q d) ∧ Cost f (change sw q d) = Cost f q := by
  have eq (b : B) (i : I) (k : K) (hk : i ∈ s b k) : change sw q d b k = q b k := by
    apply ite_eq_right
    rintro ⟨hb, rfl⟩
    rw [h.empty b hb] at hk
    exact notMem_empty _ hk
  refine ⟨⟨fun b k => ?_, fun b k hn => ?_, fun i => ?_⟩, ?_⟩
  · unfold change
    split
    next hg => exact hd b hg.1
    next => exact hq.1 b k
  · unfold change
    split
    next hg => exact (hn (hg.2.symm ▸ h.allowed b hg.1)).elim
    next => exact hq.2.1 b k hn
  · rw [← hq.2.2 i]
    exact sum_congr rfl fun b _ => sum_congr rfl fun k hk =>
      eq b i k (mem_filter.mp hk).2
  · refine sum_congr rfl fun b _ => sum_congr rfl fun k _ => ?_
    unfold change
    split
    next hg => simp [hg.2, h.zero b hg.1]
    next => rfl

include h in
theorem delete_zero (hp : Full ok s q) :
    Reduced ok s sw (change sw q 0) ∧ Cost f (change sw q 0) = Cost f q ∧
      (Binary q → Binary (change sw q 0)) := by
  obtain ⟨hm, hc⟩ := change_valid h hp.1 0 fun _ _ => le_rfl
  refine ⟨⟨hm, fun b hb => by simp [change, hb], fun b hb => ?_⟩, hc, fun hi b k => ?_⟩
  · simpa [change, hb] using hp.2 b
  · unfold change
    split
    · exact Or.inl rfl
    · exact hi b k

include h in
theorem restore_zero (hr : Reduced ok s sw q) :
    ∃ p, Full ok s p ∧ Cost f p = Cost f q ∧ change sw p 0 = q ∧ (Binary q → Binary p) := by
  let d := fun b => 1 - ∑ k, q b k
  obtain ⟨hm, hc⟩ := change_valid h hr.1 d fun _ hb => sub_nonneg.mpr (mass h hr hb)
  refine ⟨change sw q d, ⟨hm, fun b => ?_⟩, hc, ?_, fun hi b k => ?_⟩
  · by_cases hb : b ∈ sw
    · have he (k : K) : change sw q d b k = q b k + (if k = 0 then d b else 0) := by
        by_cases hk : k = 0 <;> simp [change, hb, hk, hr.2.1 b hb]
      simp only [he, sum_add_distrib, sum_ite_eq', mem_univ, ↓reduceIte, d]
      ring
    · simpa [change, hb] using hr.2.2 b hb
  · funext b k
    by_cases hb : b ∈ sw
    · by_cases hk : k = 0 <;> simp [change, hb, hk, hr.2.1 b hb]
    · simp [change, hb]
  · unfold change
    split
    next hg =>
      by_cases hz : ∀ a, q b a = 0
      · right
        simp [d, hz]
      push Not at hz
      obtain ⟨a, ha⟩ := hz
      have one : q b a = 1 := (hi b a).resolve_left ha
      have lower := single_le_sum (f := q b) (fun j _ => hr.1.1 b j) (mem_univ a)
      exact Or.inl (sub_eq_zero.mpr ((one.symm.le.trans lower).antisymm (mass h hr hg.1)))
    next => exact hi b k

omit [Fintype B] [Fintype K] [DecidableEq B] [DecidableEq K] [DecidableEq I] in
/-- Construct the common-hit property directly from the switch rows.
The zero pattern is the only assignment with no active bit. -/
theorem switch_rows {V : Type*} (bits : B → K → Finset V)
    (zero_ok : ∀ b ∈ sw, ok b 0) (empty : ∀ b ∈ sw, s b 0 = ∅)
    (free : ∀ b ∈ sw, f b 0 = 0)
    (active : ∀ b ∈ sw, ∀ k, ok b k → k ≠ 0 → (bits b k).Nonempty)
    (gate : ∀ b ∈ sw, ∃ σ : V, ∃ i : I,
      (∀ k, ok b k → ∀ v ∈ bits b k, v ≠ σ → σ ∈ bits b k) ∧
      (∀ k, σ ∈ bits b k → i ∈ s b k)) : Switch ok s f sw := by
  refine ⟨zero_ok, empty, free, fun b hb => ?_⟩
  obtain ⟨σ, i, rows, link⟩ := gate b hb
  refine ⟨i, fun k hk ne => link k ?_⟩
  obtain ⟨v, hv⟩ := active b hb k hk ne
  by_cases eq : v = σ
  · exact eq ▸ hv
  · exact rows k hk v hv eq

omit [Fintype B] in
/-- Restoring omitted zero weights is unique by each block equation. -/
theorem delete_injective {p : B → K → ℝ} (h₁ : ∀ b, (∑ k, p b k) = 1)
    (h₂ : ∀ b, (∑ k, q b k) = 1) (eq : change sw p 0 = change sw q 0) :
    p = q := by
  funext b k
  have he (l : K) (hl : l ≠ 0) : p b l = q b l := by
    simpa [change, hl] using congrFun (congrFun eq b) l
  by_cases hk : k = 0
  · subst k
    have hsum := (h₁ b).trans (h₂ b).symm
    rw [← add_sum_erase univ _ (mem_univ (0 : K)), ← add_sum_erase univ (q b) (mem_univ 0)] at hsum
    have hz : (∑ i ∈ univ.erase 0, p b i) = ∑ i ∈ univ.erase 0, q b i :=
      sum_congr rfl fun i hi => he i (mem_erase.mp hi).1
    rw [hz] at hsum
    exact add_right_cancel hsum
  · exact he k hk

end Minlp.PartitionPatterns.Block
