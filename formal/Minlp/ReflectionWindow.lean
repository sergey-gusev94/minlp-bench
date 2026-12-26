module

public import Minlp.Reflection
public import Minlp.BooleanDP
public import Minlp.FiniteImages
public import Mathlib.Order.Interval.Finset.Nat

@[expose] public section

/-!
# Exact window tables for reflection reduction

The recurrence in `report/topics/reflection-rescue/method.tex` uses an ordered
window of the free variables. The table invariant uses full assignments.
Each entry and its predecessor bit depend only on the window key.
-/

noncomputable section
namespace Minlp.Reflection.Window

open Finset
open BooleanDP (Bits Key Agree encode decode)
open scoped Classical

variable {ι : Type*} [Fintype ι] [LinearOrder ι]
variable (c : Finset ι →₀ ℤ) (P : Finset ι)

abbrev Word := Bits (Fin Pᶜ.card)

def toCube (x : Word P) : Fin Pᶜ.card → ZMod 2 := fun i => if x i then 1 else 0

theorem onto : Function.Surjective (toCube P) := by
  intro y
  refine ⟨fun i => decide (y i ≠ 0), ?_⟩
  funext i
  have bit : ∀ u : ZMod 2, u = 0 ∨ u = 1 := by decide
  rcases bit (y i) with h|h <;> simp [toCube, h]

def state (k : ℕ) : Finset (Fin Pᶜ.card) :=
  univ.filter fun i => k - bits c P ≤ i.val ∧ i.val < k

theorem states {k : ℕ} (hk : bits c P ≤ k) (hn : k ≤ Pᶜ.card) :
    Fintype.card (Key (state c P k)) = 2 ^ bits c P := by
  have eq : (state c P k).card = (Ico (k - bits c P) k).card := by
    refine card_bij (fun i _ => i.val) (fun i hi => mem_Ico.mpr (mem_filter.mp hi).2)
      (fun _ _ _ _ h => Fin.ext h) ?_
    intro i hi
    exact ⟨⟨i, (mem_Ico.mp hi).2.trans_le hn⟩, mem_filter.mpr ⟨mem_univ _, mem_Ico.mp hi⟩, rfl⟩
  rw [BooleanDP.key_count, eq, Nat.card_Ico, Nat.sub_sub_self hk]

def Done (k : ℕ) (M : Finset ι) :=
  ∀ j : ↥(Pᶜ : Finset ι), j.val ∈ M → ((Pᶜ.orderIsoOfFin rfl).symm j).val < k

def term (M : Finset ι) (x : Word P) :=
  if ∀ i ∈ M, lift P (toCube P x) i ≠ 0 then c M else 0

def charged (k : ℕ) (x : Word P) :=
  ∑ M ∈ surviving c P with Done P k M, term c P M x

def delta (k : ℕ) (x : Word P) :=
  ∑ M ∈ surviving c P with Done P (k+1) M ∧ ¬ Done P k M, term c P M x

theorem charge_once (k : ℕ) (x : Word P) :
    charged c P (k+1) x = charged c P k x + delta c P k x := by
  unfold charged delta
  rw [← sum_filter_add_sum_filter_not _ (Done P k)]
  simp only [filter_filter]
  have eq (M : Finset ι) : (Done P (k+1) M ∧ Done P k M) ↔ Done P k M :=
    ⟨And.right, fun h => ⟨fun j hj => Nat.lt_succ_of_lt (h j hj), h⟩⟩
  simp only [eq]

theorem all_charged (x : Word P) : charged c P Pᶜ.card x = reduced c P (toCube P x) := by
  have hd (M : Finset ι) : Done P Pᶜ.card M := fun j _ => Fin.isLt _
  simp [charged, hd, reduced, term]

private theorem term_eq {M : Finset ι} {x y : Word P}
    (h : ∀ i ∈ M, lift P (toCube P x) i = lift P (toCube P y) i) :
    term c P M x = term c P M y := by
  have hi : (∀ i ∈ M, lift P (toCube P x) i ≠ 0) ↔
      (∀ i ∈ M, lift P (toCube P y) i ≠ 0) :=
    ⟨fun a i hi => (h i hi) ▸ a i hi, fun a i hi => (h i hi).symm ▸ a i hi⟩
  simp only [term, hi]

theorem charged_depends (k : ℕ) {x y : Word P} (h : ∀ i, i.val < k → x i = y i) :
    charged c P k x = charged c P k y := by
  refine sum_congr rfl fun M hM => term_eq c P fun i hi => ?_
  obtain ⟨_, hd⟩ := mem_filter.mp hM
  unfold lift
  split
  · rename_i free
    exact congrArg (fun b : Bool => if b then (1 : ZMod 2) else 0) (h _ (hd ⟨i, free⟩ hi))
  · rfl

/-- Only the preceding window and the arriving bit can affect the stage cost. -/
theorem delta_depends (k : ℕ) {x y : Word P}
    (h : ∀ i, k - bits c P ≤ i.val → i.val ≤ k → x i = y i) :
    delta c P k x = delta c P k y := by
  let z : Word P := fun i => if i.val ≤ k then y i else x i
  have eq (s : ℕ) (hs : s ≤ k+1) : charged c P s z = charged c P s y := by
    refine charged_depends c P s fun i hi => ?_
    exact ite_eq_left (by omega)
  have hzy : delta c P k z = delta c P k y := by
    have hh := eq (k+1) le_rfl
    rw [charge_once, charge_once, eq k (by omega)] at hh
    exact add_left_cancel hh
  rw [← hzy]
  refine sum_congr rfl fun M hM => term_eq c P ?_
  obtain ⟨hm, _, hn⟩ := mem_filter.mp hM
  unfold Done at hn
  push Not at hn
  obtain ⟨j, hj, hl⟩ := hn
  refine window c P M hm k j hj hl _ _ fun i hi => ?_
  have he : x i = z i := by
    unfold z
    split
    · exact h _ hi ‹_›
    · rfl
  simp only [toCube, he]

theorem delta_zero {k : ℕ} (hk : k < Pᶜ.card) (x : Word P) (hx : x ⟨k,hk⟩ = false) :
    delta c P k x = 0 := by
  refine sum_eq_zero fun M hM => ?_
  obtain ⟨_, hd, hn⟩ := mem_filter.mp hM
  unfold Done at hn
  push Not at hn
  obtain ⟨j, hj, hl⟩ := hn
  have he : (Pᶜ.orderIsoOfFin rfl).symm j = ⟨k, hk⟩ :=
    Fin.ext (le_antisymm (Nat.le_of_lt_succ (hd j hj)) hl)
  have hz : lift P (toCube P x) j.val = 0 := by
    simp only [lift, dite_eq_left j.property, toCube, he, hx, Bool.false_eq_true, ite_false]
  exact ite_eq_right fun h => h j.val hj hz

/-- Minimum charged cost with the last window prescribed. -/
def table (k : ℕ) : Word P → ℤ := BooleanDP.value (state c P k) (charged c P k)

theorem lookup (k : ℕ) (x : Word P) :
    table c P k (decode _ (encode (state c P k) x)) = table c P k x :=
  BooleanDP.value_depends _ _ (BooleanDP.decode_encode _ _)

theorem initial (x : Word P) : table c P (bits c P) x = charged c P (bits c P) x := by
  obtain ⟨y, hy, he⟩ := BooleanDP.witness (state c P (bits c P)) (charged c P (bits c P)) x
  exact he.symm.trans (charged_depends c P _ fun i hi =>
    hy _ (mem_filter.mpr ⟨mem_univ _, by omega, hi⟩))

/-- Restore just the oldest bit. The incoming bit remains available for charging. -/
def pred (k : ℕ) (x : Word P) (b : Bool) : Word P :=
  fun i => if i.val = k - bits c P then b else x i

def offer (k : ℕ) (x : Word P) (b : Bool) :=
  table c P k (pred c P k x b) + delta c P k (pred c P k x b)

/-- Break ties towards the zero predecessor. -/
def choice (k : ℕ) (x : Word P) :=
  decide (offer c P k x true < offer c P k x false)

private theorem choice_min (k : ℕ) (x : Word P) :
    offer c P k x (choice c P k x) = min (offer c P k x false) (offer c P k x true) := by
  rcases lt_or_ge (offer c P k x true) (offer c P k x false) with h|h
  · simp [choice, h, min_eq_right h.le]
  · simp [choice, h.not_gt, h]

private theorem step_depends (k : ℕ) {x y : Word P}
    (h : ∀ i, k - bits c P ≤ i.val → i.val ≤ k → x i = y i) :
    table c P k x + delta c P k x = table c P k y + delta c P k y := by
  have ht : table c P k x = table c P k y := by
    refine BooleanDP.value_depends _ _ fun i hi => ?_
    obtain ⟨_, hl, hr⟩ := mem_filter.mp hi
    exact h _ hl hr.le
  rw [ht, delta_depends c P k h]

/-- Both competing values and the recorded bit are functions of the new key. -/
theorem choice_depends {k : ℕ} (hk : bits c P ≤ k) {x y : Word P}
    (h : Agree (state c P (k+1)) x y) :
    (∀ b, offer c P k x b = offer c P k y b) ∧ choice c P k x = choice c P k y := by
  have eq (b : Bool) : offer c P k x b = offer c P k y b := by
    refine step_depends c P k fun i hi hi' => ?_
    unfold pred
    split
    · rfl
    · exact h _ (mem_filter.mpr ⟨mem_univ _, by omega, by omega⟩)
  exact ⟨eq, by simp only [choice, eq]⟩

/-- Each candidate cost is attained by a single prefix, including the candidate
that loses the comparison. -/
private theorem offer_attains {k : ℕ} (hk : bits c P ≤ k) (x : Word P) (b : Bool) :
    ∃ y, Agree (state c P (k+1)) y x ∧ charged c P (k+1) y = offer c P k x b := by
  have keep (i : Fin Pᶜ.card) (hi : k+1 - bits c P ≤ i.val) :
      pred c P k x b i = x i := ite_eq_right (by omega)
  let p := pred c P k x b
  obtain ⟨z, hz, he⟩ := BooleanDP.witness (state c P k) (charged c P k) p
  let y : Word P := fun i => if i.val < k then z i else p i
  have eq (i : Fin Pᶜ.card) (hi : k - bits c P ≤ i.val) : y i = p i := by
    unfold y
    split
    · exact hz _ (mem_filter.mpr ⟨mem_univ _, hi, ‹_›⟩)
    · rfl
  have hy : Agree (state c P (k+1)) y x := by
    intro i hi
    obtain ⟨_, hl, _⟩ := mem_filter.mp hi
    exact (eq i (by omega)).trans (keep i hl)
  refine ⟨y, hy, ?_⟩
  rw [charge_once, charged_depends c P k (x := y) (y := z) (fun i hi => ite_eq_left hi),
    delta_depends c P k (x := y) (y := p) (fun i hi _ => eq i hi), he]
  rfl

/-- The new key has exactly two candidate predecessors, distinguished by
the forgotten bit. This includes linear objectives, where the window is one bit. -/
theorem recurrence {k : ℕ} (hk : bits c P ≤ k) (hn : k < Pᶜ.card) (x : Word P) :
    table c P (k+1) x = min (offer c P k x false) (offer c P k x true) := by
  have old : k - bits c P < k := by
    unfold bits at *
    omega
  have le (b : Bool) : table c P (k+1) x ≤ offer c P k x b := by
    obtain ⟨_, hy, he⟩ := offer_attains c P hk x b
    exact (BooleanDP.value_le _ _ hy).trans_eq he
  refine le_antisymm (le_min (le false) (le true)) ?_
  obtain ⟨y, hy, he⟩ := BooleanDP.witness (state c P (k+1)) (charged c P (k+1)) x
  let j : Fin Pᶜ.card := ⟨k - bits c P, old.trans hn⟩
  have eq : offer c P k x (y j) = table c P k y + delta c P k y := by
    refine step_depends c P k fun i hi hi' => ?_
    unfold pred
    split
    · rename_i e
      exact congrArg y (Fin.ext e.symm)
    · exact (hy _ (mem_filter.mpr ⟨mem_univ _, by omega, by omega⟩)).symm
  have hmin : min (offer c P k x false) (offer c P k x true) ≤ offer c P k x (y j) := by
    cases y j
    · exact min_le_left ..
    · exact min_le_right ..
  refine hmin.trans ?_
  rw [eq]
  change _ ≤ BooleanDP.value _ _ _
  rw [← he, charge_once]
  exact add_le_add (BooleanDP.value_le _ _ fun _ _ => rfl) le_rfl

/-- The bit stored for a key has no dependence on the decoded padding. -/
def record (k : ℕ) (s : Key (state c P (k+1))) : Bool := choice c P k (decode _ s)

theorem record_eq {k : ℕ} (hk : bits c P ≤ k) (x : Word P) :
    record c P k (encode _ x) = choice c P k x :=
  (choice_depends c P hk (BooleanDP.decode_encode _ _)).2

theorem trace_size :
    (∑ n ∈ range (Pᶜ.card - bits c P),
      Fintype.card (Key (state c P (bits c P + n + 1)))) =
        (Pᶜ.card - bits c P) * 2 ^ bits c P := by
  have eq (n : ℕ) (hn : n ∈ range (Pᶜ.card - bits c P)) :
      Fintype.card (Key (state c P (bits c P + n + 1))) = 2 ^ bits c P := by
    have h := mem_range.mp hn
    exact states c P (by omega) (by omega)
  rw [sum_congr rfl eq, sum_const, card_range, smul_eq_mul]

/-- Recover the bits from newest to oldest, starting at the final assignment
of the window. Only one recorded Boolean per stage and key is read. -/
def recover : ℕ → Word P → Word P
  | 0, x => x
  | n+1, x =>
    let k := bits c P + n
    recover n (pred c P k x (record c P k (encode _ x)))

theorem traceback (n : ℕ) (hn : bits c P + n ≤ Pᶜ.card) (x : Word P) :
    (∀ i : Fin Pᶜ.card, n ≤ i.val → recover c P n x i = x i) ∧
    charged c P (bits c P + n) (recover c P n x) = table c P (bits c P + n) x := by
  induction n generalizing x with
  | zero => exact ⟨fun _ _ => rfl, (initial c P x).symm⟩
  | succ n ih =>
    let k := bits c P + n
    let p := pred c P k x (choice c P k x)
    rw [recover, record_eq c P (Nat.le_add_right ..)]
    obtain ⟨ha, hc⟩ := ih (by omega) p
    have hk : k - bits c P = n := by unfold k; omega
    constructor
    · intro i hi
      exact (ha _ (by omega)).trans (show p i = x i from ite_eq_right (by omega))
    · change charged c P (k+1) (recover c P n p) = table c P (k+1) x
      rw [recurrence c P (Nat.le_add_right ..) (by omega), ← choice_min, charge_once,
        delta_depends c P k (x := recover c P n p) (y := p)
          (fun i hi _ => ha i (by omega))]
      exact congrArg (fun t => t + delta c P k p) hc

/-- The final search visits just the keys of the last window. -/
def final (s : Key (state c P Pᶜ.card)) := table c P Pᶜ.card (decode _ s)

def point (s : Key (state c P Pᶜ.card)) :=
  lift P (toCube P (recover c P (Pᶜ.card - bits c P) (decode _ s)))

theorem attains (s : Key (state c P Pᶜ.card)) : value c (point c P s) = final c P s := by
  have eq : bits c P + (Pᶜ.card - bits c P) = Pᶜ.card :=
    Nat.add_sub_of_le (min_le_left ..)
  have he := (traceback c P _ eq.le (decode _ s)).2
  rw [eq, all_charged, reduced_eq] at he
  exact he

theorem optimal (h : FullRank (reflections c) P)
    (s : Key (state c P Pᶜ.card)) (hs : ∀ z, final c P s ≤ final c P z) :
    ∀ x, value c (point c P s) ≤ value c x := by
  intro x
  obtain ⟨y, he⟩ := (show value c x ∈ Set.range (reduced c P) by
    rw [h.preserve (c := c) (fun a g => g.property a)]
    exact Set.mem_range_self _)
  obtain ⟨z, rfl⟩ := onto P y
  rw [attains, ← he, ← all_charged]
  refine (hs (encode _ z)).trans ?_
  rw [final, lookup]
  exact BooleanDP.value_le _ _ fun _ _ => rfl

/-- Choose a section of least reach and trace a minimizing final key back to a
cube optimum. The result includes the empty cube and constant objectives. -/
theorem solve :
    ∃ P, FullRank (reflections c) P ∧
      (∀ Q, FullRank (reflections c) Q → score c P ≤ score c Q ∧
        reach c P ≤ reach c Q ∧ 2 ^ bits c P ≤ (2 : ℕ) ^ bits c Q) ∧
      ∃ s : Key (state c P Pᶜ.card), (∀ z, final c P s ≤ final c P z) ∧
        value c (point c P s) = final c P s ∧ ∀ x, final c P s ≤ value c x := by
  obtain ⟨Q, hq, best⟩ := best_section (reflections c) c
  obtain ⟨s, _, hs⟩ := exists_min_image univ (final c Q) univ_nonempty
  have least := fun z => hs z (mem_univ _)
  exact ⟨Q, hq, best, s, least, attains c Q s,
    fun x => (attains c Q s).symm.le.trans (optimal c Q hq s least x)⟩

/-- Lift the optimum through a free carrier variable. The row set can be
unbounded on the unused side. The identity for the integer polynomial is the
projection formula, with the signs specialized by the caller. -/
theorem carrier {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (h : FullRank (reflections c) P) (s : Key (state c P Pᶜ.card))
    (hs : ∀ z, final c P s ≤ final c P z)
    (D : Set K) (p : (ι → ZMod 2) → K) (a g σ : K) (ha : a ≠ 0) (hg : g ≠ 0)
    (hσ : σ ∈ D) (lo : 0 < g/a → ∀ w ∈ D, σ ≤ w) (hi : g/a < 0 → ∀ w ∈ D, w ≤ σ)
    (proj : ∀ x, (value c x : K) = g * ((σ - p x)/a)) :
    let x := point c P s
    let z := (σ - p x)/a
    a*z + p x = σ ∧ a*z + p x ∈ D ∧ g*z = (final c P s : K) ∧
      ∀ y t, a*t + p y ∈ D → g*z ≤ g*t := by
  intro x z
  have row : a*z + p x = σ := by
    unfold z
    rw [mul_div_cancel₀ _ ha, sub_add_cancel]
  have he : g*z = (value c x : K) := (proj x).symm
  refine ⟨row, row.symm ▸ hσ, he.trans (congrArg (Int.cast (R := K)) (attains c P s)), ?_⟩
  intro y t ht
  have le : (value c x : K) ≤ (value c y : K) := Int.cast_le.mpr (optimal c P h s hs y)
  rw [he]
  refine le.trans ?_
  rw [proj]
  by_cases eq : t = (σ - p y)/a
  · exact le_of_eq (congrArg (g * ·) eq.symm)
  · exact ((FiniteImages.carrier D a g (p y) σ ha hg hσ lo hi).2 t ht eq).le

/-! ## Subset sums and integer bounds -/

/-- Each evaluation used by the initial table or a stage is the subset zeta
sum of its coefficients on the support of the lifted bits. -/
theorem subset_sum (D : Finset (Finset ι)) (x : Word P) :
    (∑ M ∈ D, term c P M x) =
      ∑ M ∈ (univ.filter fun i => lift P (toCube P x) i ≠ 0).powerset,
        if M ∈ D then c M else 0 := by
  unfold term
  rw [← sum_filter, ← sum_filter]
  refine sum_congr ?_ fun _ _ => rfl
  ext M
  simp [Finset.subset_iff, and_comm]

/-- A partial sum over distinct source terms lies within the absolute budget. -/
theorem sum_bound (D : Finset (Finset ι)) (hD : D ⊆ c.support) (x : Word P) :
    |∑ M ∈ D, term c P M x| ≤ ∑ M ∈ c.support, |c M| := by
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum ?_).trans
    (sum_le_sum_of_subset_of_nonneg hD fun _ _ _ => abs_nonneg _))
  intro M _
  unfold term
  split
  · exact le_rfl
  · simp

theorem charged_bound (k : ℕ) (x : Word P) :
    |charged c P k x| ≤ ∑ M ∈ c.support, |c M| :=
  sum_bound c P _ ((filter_subset _ _).trans (filter_subset _ _)) x

theorem table_bound (k : ℕ) (x : Word P) :
    |table c P k x| ≤ ∑ M ∈ c.support, |c M| := by
  obtain ⟨y, _, he⟩ := BooleanDP.witness (state c P k) (charged c P k) x
  unfold table
  rw [← he]
  exact charged_bound c P k y

theorem offer_bound {k : ℕ} (hk : bits c P ≤ k) (x : Word P) (b : Bool) :
    |offer c P k x b| ≤ ∑ M ∈ c.support, |c M| := by
  obtain ⟨y, _, he⟩ := offer_attains c P hk x b
  rw [← he]
  exact charged_bound c P (k+1) y

end Minlp.Reflection.Window
