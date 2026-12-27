module

public import Minlp.PottsPatterns
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Max

@[expose] public section

/-!
# Labelled and equality-pattern bucket elimination

Full assignments let us write the table semantics independently of a storage
layout. Each entry is computed at one representative of the separator key.
Traceback transports the selected class to the actual separator labels.
-/

noncomputable section
namespace Minlp.Potts
open Finset Function

variable {V L : Type*} {q : Bool}

/-- When `q` is true, only the equality pattern matters. -/
structure Agree (q : Bool) (s : Finset V) (x y : V → L) : Prop where
  same : Same s x y
  labels : q = false → ∀ i ∈ s, x i = y i

theorem agree_of_eq {s : Finset V} {x y : V → L} (h : ∀ i ∈ s, x i = y i) :
    Agree q s x y :=
  ⟨fun i hi j hj => by rw [h i hi, h j hj], fun _ => h⟩

theorem Agree.symm {s : Finset V} {x y : V → L} (h : Agree q s x y) : Agree q s y x :=
  ⟨h.same.symm, fun he i hi => (h.labels he i hi).symm⟩

theorem Agree.trans {s : Finset V} {x y z : V → L} (h : Agree q s x y)
    (g : Agree q s y z) : Agree q s x z :=
  ⟨fun i hi j hj => (h.same i hi j hj).trans (g.same i hi j hj),
    fun he i hi => (h.labels he i hi).trans (g.labels he i hi)⟩

theorem Agree.mono {s t : Finset V} {x y : V → L} (h : Agree q t x y) (hs : s ⊆ t) :
    Agree q s x y :=
  ⟨fun i hi j hj => h.same i (hs hi) j (hs hj), fun he i hi => h.labels he i (hs hi)⟩

theorem represented (q : Bool) (s : Finset V) (x : V → L) :
    ∃ y, Agree q s y x := ⟨x, agree_of_eq (fun _ _ => rfl)⟩

def rep (q : Bool) (s : Finset V) (x : V → L) : V → L := (represented q s x).choose

theorem rep_eq {s : Finset V} {x y : V → L} (h : Agree q s x y) :
    rep q s x = rep q s y := by
  have eq : (fun z => Agree q s z x) = (fun z => Agree q s z y) := by
    funext z
    exact propext ⟨fun g => g.trans h, fun g => g.trans h.symm⟩
  have pick {P Q : (V → L) → Prop} (e : P = Q) (a : ∃ z, P z) (b : ∃ z, Q z) :
      a.choose = b.choose := by cases e; rfl
  exact pick eq (represented q s x) (represented q s y)

structure Factor (q : Bool) (V L : Type*) where
  scope : Finset V
  cost : (V → L) → ℝ
  stable : ∀ {x y}, Agree q scope x y → cost x = cost y

abbrev Factors (q : Bool) (V L : Type*) := List (Factor q V L)

def score (F : Factors q V L) (x : V → L) : ℝ := (F.map fun f => f.cost x).sum

variable [DecidableEq V]

def support (F : Factors q V L) : Finset V := F.foldr (fun f s => f.scope ∪ s) ∅

theorem score_eq {F : Factors q V L} {x y : V → L} (h : Agree q (support F) x y) :
    score F x = score F y := by
  induction F with
  | nil => rfl
  | cons f F ih =>
    change Agree q (f.scope ∪ support F) x y at h
    change f.cost x + score F x = f.cost y + score F y
    rw [f.stable (h.mono subset_union_left), ih (h.mono subset_union_right)]

def bucket (v : V) (F : Factors q V L) := F.filter fun f => v ∈ f.scope

def rest (v : V) (F : Factors q V L) := F.filter fun f => v ∉ f.scope

theorem split_bucket (v : V) (F : Factors q V L) (x : V → L) :
    score F x = score (bucket v F) x + score (rest v F) x ∧
    support F = support (bucket v F) ∪ support (rest v F) ∧ v ∉ support (rest v F) := by
  induction F with
  | nil => simp [score, bucket, rest, support]
  | cons f F ih =>
    obtain ⟨he, hs, hn⟩ := ih
    by_cases hv : v ∈ f.scope <;>
      simp only [bucket, rest, List.filter_cons, decide_eq_true_eq, hv, not_true, not_false_eq_true,
        ↓reduceIte, score, List.map_cons, List.sum_cons, support, List.foldr_cons] at he hs hn ⊢ <;>
      simp only [he, hs, hn, hv, add_assoc, add_left_comm, union_assoc, union_left_comm,
        mem_union, not_false_eq_true, false_or, and_self]

def separator (v : V) (F : Factors q V L) : Finset V := (support (bucket v F)).erase v

theorem bag (v : V) (F : Factors q V L) :
    support (bucket v F) ⊆ insert v (separator v F) := by
  intro i hi
  by_cases h : i = v
  · exact mem_insert.mpr (.inl h)
  · exact mem_insert_of_mem (mem_erase.mpr ⟨h, hi⟩)

theorem rest_eq (v : V) (F : Factors q V L) (x : V → L) (a : L) :
    score (rest v F) (update x v a) = score (rest v F) x := by
  apply score_eq
  apply agree_of_eq
  intro i hi
  have h : i ≠ v := fun e => (split_bucket v F x).2.2 (e ▸ hi)
  exact update_of_ne h _ _

variable [DecidableEq L] [Fintype L]

def choices (q : Bool) (s : Finset V) (x : V → L) : Finset L :=
  if q then extensions (s.image x) else univ

theorem transfer {s : Finset V} {x y : V → L} (h : Agree q s x y) (v : V) (a : L) :
    ∃ b ∈ choices q s y, Agree q (insert v s) (update x v a) (update y v b) := by
  cases q with
  | false =>
    refine ⟨a, mem_univ _, agree_of_eq ?_⟩
    intro i hi
    by_cases e : i = v
    · simp [e]
    simp [e, h.labels rfl i ((mem_insert.mp hi).resolve_left e)]
  | true =>
    obtain ⟨b, hb, he⟩ := match_label h.same a
    exact ⟨b, hb, h.same.extend he v, by simp⟩

variable [Nonempty L]

theorem store (v : V) (F : Factors q V L) (y : V → L) :
    ∃ a ∈ choices q (separator v F) y, ∀ b ∈ choices q (separator v F) y,
      score (bucket v F) (update y v a) ≤ score (bucket v F) (update y v b) := by
  apply exists_min_image
  unfold choices
  split
  · exact extensions_nonempty _
  · exact univ_nonempty

def stored (v : V) (F : Factors q V L) (x : V → L) :=
  (store v F (rep q (separator v F) x)).choose

theorem stored_eq {v : V} {F : Factors q V L} {x y : V → L}
    (h : Agree q (separator v F) x y) : stored v F x = stored v F y := by
  exact congrArg (fun z => (store v F z).choose) (rep_eq h)

def value (v : V) (F : Factors q V L) (x : V → L) :=
  score (bucket v F) (update (rep q (separator v F) x) v (stored v F x))

/-- One message entry per separator key. -/
def message (v : V) (F : Factors q V L) : Factor q V L where
  scope := separator v F
  cost := value v F
  stable := by
    intro x y h
    unfold value
    rw [rep_eq h, stored_eq h]

theorem message_le (v : V) (F : Factors q V L) (x : V → L) (a : L) :
    value v F x ≤ score (bucket v F) (update x v a) := by
  have h : Agree q (separator v F) (rep q (separator v F) x) x :=
    (represented q _ x).choose_spec
  obtain ⟨b, hb, he⟩ := transfer h.symm v a
  rw [score_eq (he.mono (bag v F))]
  exact (store v F (rep q (separator v F) x)).choose_spec.2 b hb

/-- Realize the stored class on the actual boundary. -/
def recover (v : V) (F : Factors q V L) (x : V → L) :=
  (transfer (represented q (separator v F) x).choose_spec v (stored v F x)).choose

theorem message_exact (v : V) (F : Factors q V L) (x : V → L) :
    score (bucket v F) (update x v (recover v F x)) = value v F x :=
  score_eq ((transfer (represented q (separator v F) x).choose_spec v
    (stored v F x)).choose_spec.2.symm.mono (bag v F))

def step (v : V) (F : Factors q V L) : Factors q V L := message v F :: rest v F

theorem step_support (v : V) (F : Factors q V L) :
    support (step v F) = (support F).erase v := by
  obtain ⟨hs, hn⟩ := (split_bucket v F (fun _ => Classical.arbitrary L)).2
  change (support (bucket v F)).erase v ∪ support (rest v F) = _
  rw [hs]
  ext i
  by_cases hi : i = v <;> simp [hi, hn]

theorem step_le (v : V) (F : Factors q V L) (x : V → L) :
    score (step v F) x ≤ score F x := by
  rw [(split_bucket v F x).1]
  have h := message_le v F x (x v)
  rw [update_eq_self] at h
  exact add_le_add_left h _

theorem step_exact (v : V) (F : Factors q V L) (x : V → L) :
    score F (update x v (recover v F x)) = score (step v F) x := by
  rw [(split_bucket v F _).1, message_exact, rest_eq]
  rfl

def eliminate : List V → Factors q V L → Factors q V L
  | [], F => F
  | v :: vs, F => eliminate vs (step v F)

def traceback : List V → Factors q V L → (V → L) → V → L
  | [], _, x => x
  | v :: vs, F, x =>
      let z := traceback vs (step v F) x
      update z v (recover v F z)

theorem traceback_exact (vs : List V) (F : Factors q V L) (x : V → L) :
    score F (traceback vs F x) = score (eliminate vs F) x := by
  induction vs generalizing F with
  | nil => rfl
  | cons v vs ih => rw [traceback, step_exact, eliminate, ih]

theorem eliminate_le (vs : List V) (F : Factors q V L) (y : V → L) :
    score (eliminate vs F) y ≤ score F y := by
  induction vs generalizing F with
  | nil => exact le_rfl
  | cons v vs ih => exact (ih (step v F)).trans (step_le v F y)

theorem residual_scope (vs : List V) (F : Factors q V L) :
    support (eliminate vs F) = support F \ vs.toFinset := by
  induction vs generalizing F with
  | nil => simp [eliminate]
  | cons v vs ih =>
    rw [eliminate, ih, step_support, List.toFinset_cons]
    ext i
    simp [and_assoc, and_left_comm]

/-- Any order covering the input scopes works for both variants. The seed
assignment to the empty final separator may be chosen arbitrarily. -/
theorem optimal (vs : List V) (F : Factors q V L) (cover : support F ⊆ vs.toFinset)
    (x : V → L) :
    score F (traceback vs F x) = score (eliminate vs F) x ∧
      ∀ y, score (eliminate vs F) x ≤ score F y := by
  refine ⟨traceback_exact vs F x, fun y => ?_⟩
  have he : score (eliminate vs F) x = score (eliminate vs F) y := by
    apply score_eq
    rw [residual_scope, sdiff_eq_empty_iff_subset.mpr cover]
    exact agree_of_eq (by simp)
  exact he.le.trans (eliminate_le vs F y)

/-- Count one table entry per key. For a transition, include the eliminated
variable in the key as well. -/
def entries (q : Bool) (labels width : ℕ) : ℕ :=
  if q then beta labels width else labels ^ width

theorem entries_mono (q : Bool) {labels : ℕ} (h : 0 < labels) : Monotone (entries q labels) := by
  cases q
  · exact fun _ _ he => Nat.pow_le_pow_right h he
  · exact beta_mono h

/-- Width and bucket size are bounds on the actual intermediate scopes and
factor counts in this elimination order. -/
def Fits (s f : ℕ) : List V → Factors q V L → Prop
  | [], _ => True
  | v :: vs, F => (separator v F).card ≤ s ∧ (bucket v F).length ≤ f ∧ Fits s f vs (step v F)

def charge (cost : ℕ → ℕ → ℕ) : List V → Factors q V L → ℕ
  | [], _ => 0
  | v :: vs, F =>
    cost (separator v F).card (bucket v F).length + charge cost vs (step v F)

/-- Message and traceback pairs, followed by factor evaluations. This counts
table operations only. It excludes initial input storage and key construction. -/
theorem table_bounds (vs : List V) (F : Factors q V L) {s f : ℕ} (h : Fits s f vs F) :
    let n := entries q (Fintype.card L)
    charge (fun w _ => n w) vs F ≤ vs.length * n s ∧
    charge (fun w b => b * n (w + 1)) vs F ≤ vs.length * (f * n (s + 1)) := by
  dsimp only
  induction vs generalizing F with
  | nil => simp [charge]
  | cons v vs ih =>
    obtain ⟨hs, hf, ht⟩ := h
    obtain ⟨hi, hj⟩ := ih (step v F) ht
    have mono := entries_mono q (Fintype.card_pos (α := L))
    rw [List.length_cons, Nat.succ_mul, Nat.succ_mul, charge, charge,
      add_comm _ (charge _ vs _), add_comm _ (charge _ vs _)]
    exact ⟨Nat.add_le_add hi (mono hs),
      Nat.add_le_add hj (Nat.mul_le_mul hf (mono (Nat.succ_le_succ hs)))⟩

end Minlp.Potts
