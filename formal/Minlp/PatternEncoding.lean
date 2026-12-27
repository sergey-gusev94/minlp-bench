module

public import Minlp.PatternCells
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.Nat.Sqrt

@[expose] public section

/-!
# Exact decoding for interchangeable patterns

The decoding lemma of `report/topics/trim-loss-cells/method.tex`. A checked slot
table records its local image, uniqueness and term identity. The global proof
derives the row shift, feasibility in both directions and equality of objective
values. Direct links and square levels give concrete tables. The binary selector
set is its support, so the empty set denotes the all-zero state.
-/

namespace Minlp.PatternEncoding

open PatternCells

variable {P I E : Type*}

/-- Only local tests. The payload type P is common to all slots. -/
structure Table (pieces : P → I → ℕ) (E : Type*) where
  slot : Slot
  ok : E → Prop
  read : E → Column P
  enabled : E → Bool
  term : E → I → ℤ
  offset : I → ℤ
  cap : ∀ x, ok x → (read x).runs ≤ slot.cap
  inverse : ∀ c : Column P, c.runs ≤ slot.cap → ∃! x, ok x ∧ read x = c
  activation : ∀ x, ok x → (enabled x = true ↔ 0 < (read x).runs)
  grid : ∀ x, ok x → ∀ i, term x i =
    ((read x).runs * pieces (read x).pattern i : ℕ) + offset i

namespace Table

variable {pieces : P → I → ℕ} (ts : List (Table pieces E))

def decode (raw : List E) := List.zipWith Table.read ts raw

def amount (raw : List E) (i : I) :=
  (List.zipWith (fun t x => t.term x i) ts raw).sum

def fees (raw : List E) :=
  (List.zipWith (fun t x => if t.enabled x then t.slot.fee else 0) ts raw).sum

def shift (i : I) := (ts.map (fun t => t.offset i)).sum

def Valid (raw : List E) := List.Forall₂ Table.ok ts raw

variable (D : I → ℤ) (price : ℕ → ℚ)

/-- Subtraction is signed. `toNat` clips negative residual demands to zero. -/
def model : Model P I :=
  ⟨ts.map Table.slot, pieces, fun i => (D i - shift ts i).toNat, price⟩

def Feasible (raw : List E) : Prop := Valid ts raw ∧ ∀ i, D i ≤ amount ts raw i

def cost (raw : List E) := price (rolls (decode ts raw)) + fees ts raw

variable {ts}

private theorem rows {raw : List E} (h : Valid ts raw) :
    Fits (ts.map Table.slot) (decode ts raw) ∧
    fees ts raw = paid (ts.map Table.slot) (decode ts raw) ∧
    ∀ i, amount ts raw i =
      ((model ts D price).output (decode ts raw) i : ℤ) + shift ts i := by
  unfold Valid at h
  induction h with
  | nil => simp [Fits, decode, amount, paid, fees, shift, Model.output]
  | @cons t x ts raw hx _ ih =>
    obtain ⟨hf, hc, hr⟩ := ih
    refine ⟨.cons (t.cap x hx) hf, ?_, ?_⟩
    · change (if t.enabled x then t.slot.fee else 0) + fees ts raw =
        paid (t.slot :: ts.map Table.slot) (t.read x :: decode ts raw)
      simp only [paid, t.activation x hx, hc]
      split <;> simp
    · intro i
      change t.term x i + amount ts raw i =
        ((model (t :: ts) D price).output (t.read x :: decode ts raw) i : ℤ) +
          (t.offset i + shift ts i)
      rw [t.grid x hx, hr]
      simp only [model, Model.output, List.map_cons, List.sum_cons, Nat.cast_add]
      omega

private theorem reverse {plan : List (Column P)} (h : Fits (ts.map Table.slot) plan) :
    ∃! raw, Valid ts raw ∧ decode ts raw = plan := by
  induction ts generalizing plan with
  | nil =>
    cases plan with
    | nil =>
      refine ⟨[], ⟨.nil, rfl⟩, ?_⟩
      rintro raw ⟨hr, _⟩
      cases hr
      rfl
    | cons => cases h
  | cons t ts ih =>
    cases plan with
    | nil => cases h
    | cons c cs =>
      cases h with
      | cons hcap htail =>
        obtain ⟨x, ⟨hx, ex⟩, ux⟩ := t.inverse c hcap
        obtain ⟨xs, ⟨hs, es⟩, us⟩ := ih htail
        refine ⟨x :: xs, ⟨.cons hx hs, ?_⟩, ?_⟩
        · exact congrArg₂ List.cons ex es
        · rintro raw ⟨hr, er⟩
          cases hr with
          | @cons _ y _ ys hy hys =>
            obtain ⟨e, es'⟩ := List.cons.inj er
            exact congrArg₂ List.cons (ux y ⟨hy, e⟩) (us ys ⟨hys, es'⟩)

/-- The shifted demand is equivalent to the original row, including at zero
runs. The fee is charged precisely when the slot is active. -/
theorem decode_iff {raw : List E} (h : Valid ts raw) :
    (Feasible ts D raw ↔ (model ts D price).Feasible (decode ts raw)) ∧
      cost ts price raw = (model ts D price).cost (decode ts raw) := by
  obtain ⟨hf, hc, hr⟩ := rows D price h
  have eq : (∀ i, D i ≤ amount ts raw i) ↔ (model ts D price).Covers (decode ts raw) := by
    unfold Model.Covers
    apply forall_congr'
    intro i
    rw [hr]
    change _ ↔ (D i - shift ts i).toNat ≤ _
    omega
  exact ⟨⟨fun a => ⟨hf, eq.mp a.2⟩, fun b => ⟨h, eq.mpr b.2⟩⟩, congrArg (_ + ·) hc⟩

/-- Every feasible decoded plan has exactly one feasible preimage. -/
theorem lift {plan : List (Column P)} (hp : (model ts D price).Feasible plan) :
    ∃! raw, Feasible ts D raw ∧ decode ts raw = plan := by
  obtain ⟨raw, ⟨hv, he⟩, hu⟩ := reverse (ts := ts) hp.1
  exact ⟨raw, ⟨(decode_iff D price hv).1.mpr (by rw [he]; exact hp), he⟩,
    fun other h => hu other ⟨h.1.1, h.2⟩⟩

theorem values :
    {z | ∃ raw, Feasible ts D raw ∧ cost ts price raw = z} = (model ts D price).planValues := by
  ext z
  constructor
  · rintro ⟨raw, h, rfl⟩
    obtain ⟨a, b⟩ := decode_iff D price h.1
    exact ⟨_, a.mp h, b.symm⟩
  · rintro ⟨plan, hp, rfl⟩
    obtain ⟨raw, ⟨h, rfl⟩, _⟩ := lift D price hp
    exact ⟨raw, h, (decode_iff D price h.1).2⟩

/-- End-to-end optimality equivalence from the written rows to objective cells. -/
theorem cells [Nonempty P] (h : Compatible (ts.map Table.slot)) (z : ℚ) :
    IsLeast {v | ∃ raw, Feasible ts D raw ∧ cost ts price raw = v} z ↔
      IsLeast (model ts D price).cellValues z := by
  rw [values]
  exact (model ts D price).cells h z

end Table

/-- A direct activation link allows exactly a closed slot or a positive
multiplicity within the cap. -/
def link (s : Slot) (n : ℕ) (b : Bool) := b.toNat ≤ n ∧ n ≤ s.cap * b.toNat

theorem link_iff (s : Slot) (n : ℕ) (b : Bool) :
    link s n b ↔ n ≤ s.cap ∧ b = decide (0 < n) := by
  cases b <;> simp [link] <;> omega

def direct (pieces : P → I → ℕ) (s : Slot) : Table pieces (Column P × Bool) where
  slot := s
  ok := fun (c, b) => link s c.runs b
  read := Prod.fst
  enabled := Prod.snd
  term := fun (c, _) i => (c.runs * pieces c.pattern i : ℕ)
  offset := fun _ => 0
  cap := fun x h => ((link_iff s x.1.runs x.2).mp h).1
  inverse := by
    intro c h
    refine ⟨(c, decide (0 < c.runs)), ⟨(link_iff ..).mpr ⟨h, rfl⟩, rfl⟩, ?_⟩
    rintro ⟨d, b⟩ ⟨hl, he⟩
    change d = c at he
    subst d
    exact Prod.ext rfl ((link_iff ..).mp hl).2
  activation := by
    rintro ⟨c, b⟩ h
    simp [((link_iff s c.runs b).mp h).2]
  grid := by intros; simp

/-! ## Finite level codes -/

variable {J : Type*}

/-- A single selected bit adds its table difference. No bit selects the
baseline, which can be nonzero. -/
def affine (v : Option J → ℤ) (bits : Finset J) :=
  v none + ∑ j ∈ bits, (v (some j) - v none)

def selector : Option J → Finset J
  | none => ∅
  | some j => {j}

theorem affine_selector (v : Option J → ℤ) (j : Option J) :
    affine v (selector j) = v j := by
  cases j <;> simp [affine, selector]

theorem mask_cases {bits : Finset J} (h : bits.card ≤ 1) :
    ∃ j, bits = selector j := by
  rcases Nat.eq_zero_or_pos bits.card with h0 | h1
  · exact ⟨none, Finset.card_eq_zero.mp h0⟩
  · obtain ⟨j, e⟩ := Finset.card_eq_one.mp (le_antisymm h h1)
    exact ⟨some j, e⟩

theorem level_inverse (v : Option J → ℤ) (hv : Function.Injective v)
    {z : ℤ} (hz : z ∈ Set.range v) :
    ∃! bits : Finset J, bits.card ≤ 1 ∧ affine v bits = z := by
  obtain ⟨j, rfl⟩ := hz
  refine ⟨selector j, ⟨by cases j <;> simp [selector], affine_selector v j⟩, ?_⟩
  rintro bits ⟨h, e⟩
  obtain ⟨k, rfl⟩ := mask_cases h
  rw [affine_selector] at e
  exact congrArg selector (hv e)

theorem affine_use (v : Option J → ℤ) (bits : Finset J) (a b : ℚ) :
    (a + b * v none) + (∑ j ∈ bits, b * ((v (some j) : ℚ) - v none)) =
      a + b * affine v bits := by
  simp only [affine, Int.cast_add, Int.cast_sum, Int.cast_sub, mul_add, Finset.mul_sum, add_assoc]

/-! ## Square levels -/

variable {H K : ℕ}

def count (bits : Finset (Fin H)) := ∑ i ∈ bits, (i.val + 1)

def image (bits : Finset (Fin H)) := 1 + ∑ i ∈ bits, ((i.val + 2)^2 - 1)

def code (H n : ℕ) : Finset (Fin H) :=
  if h : 0 < n ∧ n ≤ H then {⟨n - 1, by omega⟩} else ∅

theorem code_spec {n : ℕ} (h : n ≤ H) :
    (code H n).card ≤ 1 ∧ count (code H n) = n := by
  unfold code
  split <;> simp [count] <;> omega

theorem count_unique {a b : Finset (Fin H)} (ha : a.card ≤ 1) (hb : b.card ≤ 1)
    (h : count a = count b) : a = b := by
  obtain ⟨i, rfl⟩ := mask_cases ha
  obtain ⟨j, rfl⟩ := mask_cases hb
  cases i <;> cases j <;> simp [count, selector, Fin.ext_iff] at h ⊢
  exact h

theorem image_sq {b : Finset (Fin H)} (h : b.card ≤ 1) :
    image b = (count b + 1)^2 := by
  obtain ⟨i, rfl⟩ := mask_cases h
  cases i with
  | none => simp [image, count, selector]
  | some j =>
    have : 0 < (j.val + 2)^2 := Nat.pow_pos (by omega)
    simp [image, count, selector, add_assoc]
    omega

theorem exact_root {m : Finset (Fin H)} {a : Finset (Fin K)}
    (hm : m.card ≤ 1) (ha : a.card ≤ 1) :
    Real.sqrt (↑(image m * image a)) = ↑(Nat.sqrt (image m * image a)) := by
  rw [image_sq hm, image_sq ha, ← mul_pow, Nat.sqrt_eq', Nat.cast_pow,
    Real.sqrt_sq (Nat.cast_nonneg _)]

def squareTerm (m : Finset (Fin H)) (a : Finset (Fin K)) : ℤ :=
  (Nat.sqrt (image m * image a) : ℤ) - count m - count a

theorem square_term {m : Finset (Fin H)} {a : Finset (Fin K)}
    (hm : m.card ≤ 1) (ha : a.card ≤ 1) :
    squareTerm m a = (↑(count m * count a) : ℤ) + 1 := by
  rw [squareTerm, image_sq hm, image_sq ha, ← mul_pow, Nat.sqrt_eq']
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

/-- Every local content row and bound acts on the decoded count vector.
In particular a closed slot still requires a legal pattern. -/
structure PatternCode (allowed : (I → ℕ) → Prop) (K : ℕ) where
  bits : I → Finset (Fin K)
  one : ∀ i, (bits i).card ≤ 1
  legal : allowed (fun i => count (bits i))

variable {allowed : (I → ℕ) → Prop}

def pattern (p : PatternCode allowed K) : Subtype allowed :=
  ⟨fun i => count (p.bits i), p.legal⟩

def encodePattern (bound : ∀ p : Subtype allowed, ∀ i, p.val i ≤ K)
    (p : Subtype allowed) : PatternCode allowed K where
  bits i := code K (p.val i)
  one i := (code_spec (bound p i)).1
  legal := by
    have e : (fun i => count (code K (p.val i))) = p.val :=
      funext fun i => (code_spec (bound p i)).2
    rw [e]
    exact p.property

theorem pattern_code (bound : ∀ p : Subtype allowed, ∀ i, p.val i ≤ K)
    (p : Subtype allowed) : pattern (encodePattern bound p) = p := by
  exact Subtype.ext (funext fun i => (code_spec (bound p i)).2)

theorem pattern_inj : Function.Injective (pattern (allowed := allowed) (K := K)) := by
  intro a b h
  have e : a.bits = b.bits := funext fun i =>
    count_unique (a.one i) (b.one i) (congrFun (congrArg Subtype.val h) i)
  cases a
  cases b
  cases e
  rfl

/-- The selector table for a slot, with arbitrary enclosing ranges H and K.
The cap can be tighter than the number of available levels. -/
def square (s : Slot) (hH : s.cap ≤ H) (bound : ∀ p : Subtype allowed, ∀ i, p.val i ≤ K) :
    Table (fun p : Subtype allowed => p.val)
      (Finset (Fin H) × Bool × PatternCode allowed K) where
  slot := s
  ok := fun (m, b, _) => m.card ≤ 1 ∧ link s (count m) b
  read := fun (m, _, p) => ⟨count m, pattern p⟩
  enabled := fun (_, b, _) => b
  term := fun (m, _, p) i => squareTerm m (p.bits i)
  offset := fun _ => 1
  cap := fun x h => ((link_iff s (count x.1) x.2.1).mp h.2).1
  inverse := by
    intro c hc
    obtain ⟨hb, he⟩ := code_spec (le_trans hc hH)
    refine ⟨(code H c.runs, decide (0 < c.runs), encodePattern bound c.pattern),
      ⟨⟨hb, ?_⟩, ?_⟩, ?_⟩
    · rw [he]
      exact (link_iff ..).mpr ⟨hc, rfl⟩
    · exact congrArg₂ Column.mk he (pattern_code bound _)
    · rintro ⟨m, b, p⟩ ⟨⟨hm, hl⟩, eq⟩
      have e : count m = c.runs := congrArg Column.runs eq
      have f : pattern p = c.pattern := congrArg Column.pattern eq
      refine Prod.ext (count_unique hm hb (e.trans he.symm)) (Prod.ext ?_ ?_)
      · exact ((link_iff s (count m) b).mp hl).2.trans (by rw [e])
      · exact pattern_inj (f.trans (pattern_code bound _).symm)
  activation := by
    rintro ⟨m, b, p⟩ h
    simp [((link_iff s (count m) b).mp h.2).2]
  grid := fun x h i => square_term h.1 (x.2.2.one i)

/-- The square shift counts every slot once, even for inactive slots. -/
theorem shift_one {pieces : P → I → ℕ} (ts : List (Table pieces E))
    (h : ∀ t ∈ ts, ∀ i, t.offset i = 1) (i : I) :
    Table.shift ts i = (ts.length : ℤ) := by
  induction ts with
  | nil => simp [Table.shift]
  | cons t ts ih =>
    change t.offset i + Table.shift ts i = _
    rw [h t (by simp), ih (fun u hu => h u (by simp [hu]))]
    simp [add_comm]

/-! ## Completeness of pattern enumeration -/

section Enumeration

open Finset
open scoped Classical

variable [Fintype I] [DecidableEq I] {R : Type*}

/-- A box encloses the feasible patterns of every slot. The prefix tests may
include width, knife count, or other nonnegative upper rows. The leaf predicate
also checks any remaining slot-specific bounds and rows. -/
noncomputable def enumerate (box : I → Finset ℕ) (weight : R → I → ℕ) (limit : R → ℕ)
    (prefixes : List (Finset I)) (leaf : (I → ℕ) → Prop) : Finset (I → ℕ) :=
  (Fintype.piFinset box).filter fun p =>
    (∀ s ∈ prefixes, ∀ r, ∑ i ∈ s, weight r i * p i ≤ limit r) ∧ leaf p

/-- Prefix pruning is complete in any variable order. -/
theorem enumerate_iff (box : I → Finset ℕ) (weight : R → I → ℕ) (limit : R → ℕ)
    (prefixes : List (Finset I)) (leaf : (I → ℕ) → Prop)
    (encloses : ∀ p, leaf p → ∀ i, p i ∈ box i)
    (upper : ∀ p, leaf p → ∀ r, ∑ i, weight r i * p i ≤ limit r)
    (p : I → ℕ) : p ∈ enumerate box weight limit prefixes leaf ↔ leaf p := by
  rw [enumerate, mem_filter, Fintype.mem_piFinset]
  refine ⟨fun h => h.2.2, fun hp => ⟨encloses p hp, ?_, hp⟩⟩
  intro s _ r
  exact le_trans (sum_le_sum_of_subset (subset_univ s)) (upper p hp r)

end Enumeration

end Minlp.PatternEncoding
