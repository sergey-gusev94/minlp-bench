module

public import Minlp.BooleanWidth
public import Mathlib.Algebra.Order.Ring.Int
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Exact dynamic programming on Boolean frontiers

The level variant of `report/topics/boolean-exact/method.tex`. Factors can have
arbitrary finite scopes, including singleton fields and pair interactions.
We use full assignments to state the semantic invariant. The recurrence
`step_keys` needs only the old frontier and the new variable. `traceback`
lifts any minimizing transition to a minimizing prefix, including ties.
-/

noncomputable section

namespace Minlp.BooleanDP

open Finset Minlp.BooleanWidth
open scoped Classical

variable {V I : Type*}

abbrev Bits (V : Type*) := V → Bool
abbrev Cost (V : Type*) := Bits V → ℤ

def Agree (s : Finset V) (x y : Bits V) : Prop := ∀ v ∈ s, x v = y v

/-- The nonconstant part of an integer-scaled objective. Every factor scope
induces a clique in the interaction graph. -/
structure Model (V I : Type*) where
  terms : Finset I
  scope : I → Finset V
  cost : I → Cost V
  nonempty : ∀ i ∈ terms, (scope i).Nonempty
  depends : ∀ i ∈ terms, ∀ x y, Agree (scope i) x y → cost i x = cost i y
  edge : V → V → Prop
  covered : ∀ i ∈ terms, ∀ u ∈ scope i, ∀ v ∈ scope i, u ≠ v → edge u v

variable [DecidableEq V]

/-- Once a vertex has left the frontier, no new factor needs its bit. -/
theorem frontier_next [Fintype V] (edge : V → V → Prop) (s : Finset V) (v : V) :
    frontier edge (insert v s) ⊆ insert v (frontier edge s) := by
  intro x hx
  obtain ⟨h, y, hy, he⟩ := mem_filter.mp hx
  rcases mem_insert.mp h with rfl | hs
  · exact mem_insert_self _ _
  · exact mem_insert_of_mem (mem_filter.mpr
      ⟨hs, y, fun hy' => hy (mem_insert_of_mem hy'), he⟩)

namespace Model

variable (m : Model V I)

def charged (s : Finset V) : Cost V :=
  fun x => ∑ i ∈ m.terms with m.scope i ⊆ s, m.cost i x

def delta (s : Finset V) (v : V) : Cost V :=
  fun x => ∑ i ∈ m.terms with m.scope i ⊆ insert v s ∧ ¬ m.scope i ⊆ s, m.cost i x

theorem charge_once (s : Finset V) (v : V) (x : Bits V) :
    m.charged (insert v s) x = m.charged s x + m.delta s v x := by
  unfold charged delta
  rw [← sum_filter_add_sum_filter_not _ (fun i => m.scope i ⊆ s)]
  simp only [filter_filter]
  have eq (i : I) : (m.scope i ⊆ insert v s ∧ m.scope i ⊆ s) ↔ m.scope i ⊆ s :=
    ⟨And.right, fun h => ⟨h.trans (subset_insert _ _), h⟩⟩
  simp only [eq]

theorem charged_depends (s : Finset V) {x y : Bits V} (h : Agree s x y) :
    m.charged s x = m.charged s y := by
  refine sum_congr rfl fun i hi => ?_
  obtain ⟨ht, hs⟩ := mem_filter.mp hi
  exact m.depends i ht x y fun u hu => h u (hs hu)

theorem delta_depends [Fintype V] (s : Finset V) (v : V) {x y : Bits V}
    (h : Agree (insert v (frontier m.edge s)) x y) :
    m.delta s v x = m.delta s v y := by
  refine sum_congr rfl fun i hi => ?_
  obtain ⟨ht, hvs, hs⟩ := mem_filter.mp hi
  obtain ⟨w, hw, hw'⟩ := not_subset.mp hs
  refine m.depends i ht x y fun u hu => h u ?_
  rcases mem_insert.mp (hvs hu) with rfl | hus
  · exact mem_insert_self _ _
  · exact mem_insert_of_mem (mem_filter.mpr ⟨hus, w, hw',
      m.covered i ht u hu w hw (fun eq => hw' (eq ▸ hus))⟩)

end Model

section Minima

variable [Fintype V]

/-- Minimize over all extensions of the given boundary values. -/
theorem attain (s : Finset V) (f : Cost V) (a : Bits V) :
    ∃ x, Agree s x a ∧ ∀ y, Agree s y a → f x ≤ f y := by
  let candidates := univ.filter fun x => Agree s x a
  have ne : candidates.Nonempty := ⟨a, mem_filter.mpr ⟨mem_univ _, fun _ _ => rfl⟩⟩
  obtain ⟨x, hx, least⟩ := candidates.exists_min_image f ne
  exact ⟨x, (mem_filter.mp hx).2, fun y hy => least y (mem_filter.mpr ⟨mem_univ _, hy⟩)⟩

def value (s : Finset V) (f : Cost V) : Cost V :=
  fun a => f (attain s f a).choose

theorem witness (s : Finset V) (f : Cost V) (a : Bits V) :
    ∃ x, Agree s x a ∧ f x = value s f a :=
  ⟨_, (attain s f a).choose_spec.1, rfl⟩

theorem value_le (s : Finset V) (f : Cost V) {x a : Bits V} (hx : Agree s x a) :
    value s f a ≤ f x :=
  (attain s f a).choose_spec.2 x hx

theorem value_depends (s : Finset V) (f : Cost V) {x y : Bits V} (h : Agree s x y) :
    value s f x = value s f y := by
  obtain ⟨u, hu, eu⟩ := witness s f x
  obtain ⟨v, hv, ev⟩ := witness s f y
  apply le_antisymm
  · rw [← ev]
    exact value_le s f fun i hi => (hv i hi).trans (h i hi).symm
  · rw [← eu]
    exact value_le s f fun i hi => (hu i hi).trans (h i hi)

namespace Model

variable (m : Model V I)

/-- Semantic invariant for the table of the placed vertices. -/
def table (s : Finset V) : Cost V := value (frontier m.edge s) (m.charged s)

def step (s : Finset V) (v : V) (prev : Cost V) : Cost V :=
  value (frontier m.edge (insert v s)) fun x => prev x + m.delta s v x

/-- Glue a predecessor witness to the new bit. -/
def join (s : Finset V) (x b : Bits V) : Bits V := fun i => if i ∈ s then x i else b i

private theorem glue (s : Finset V) {v : V} (hv : v ∉ s) {x b : Bits V}
    (prev : Agree (frontier m.edge s) x b) :
    Agree (insert v (frontier m.edge s)) (join s x b) b := by
  intro i hi
  rcases mem_insert.mp hi with rfl | h
  · simp [join, hv]
  · simp [join, (mem_filter.mp h).1, prev i h]

/-- Backtracking accepts any minimizing choice of the leaving bits.
The predecessor witness fixes the remaining old variables. -/
theorem traceback (s : Finset V) {v : V} (fresh : v ∉ s) {a b x : Bits V}
    (hb : Agree (frontier m.edge (insert v s)) b a)
    (hx : Agree (frontier m.edge s) x b)
    (ex : m.charged s x = m.table s b) :
    Agree (frontier m.edge (insert v s)) (join s x b) a ∧
    m.charged (insert v s) (join s x b) = m.table s b + m.delta s v b := by
  have hg := m.glue s fresh hx
  refine ⟨fun i hi => (hg i (frontier_next _ _ _ hi)).trans (hb i hi), ?_⟩
  rw [charge_once, charged_depends m s (x := join s x b) (y := x)
      (fun i hi => by simp [join, hi]), m.delta_depends s v hg, ex]

/-- Bellman recurrence for one insertion. -/
theorem recurrence (s : Finset V) {v : V} (fresh : v ∉ s) :
    m.step s v (m.table s) = m.table (insert v s) := by
  funext a
  apply le_antisymm
  · obtain ⟨x, hx, eq⟩ := witness (frontier m.edge (insert v s)) (m.charged (insert v s)) a
    unfold table
    rw [← eq, charge_once]
    apply (value_le _ _ hx).trans
    exact add_le_add_left (value_le _ _ fun _ _ => rfl) _
  · obtain ⟨b, hb, eb⟩ := witness (frontier m.edge (insert v s))
      (fun x => m.table s x + m.delta s v x) a
    obtain ⟨x, hx, ex⟩ := witness (frontier m.edge s) (m.charged s) b
    obtain ⟨ha, he⟩ := m.traceback s fresh hb hx ex
    exact (value_le _ _ ha).trans (le_of_eq (he.trans eb))

/-- The order is represented in reverse, so its head is the last variable placed. -/
def pass : List V → Cost V
  | [] => fun _ => 0
  | v :: l => m.step l.toFinset v (pass l)

omit [Fintype V] in
private theorem zero (x : Bits V) : m.charged ∅ x = 0 := by
  refine sum_eq_zero fun i hi => ?_
  obtain ⟨hi, hi'⟩ := mem_filter.mp hi
  obtain ⟨z, hz⟩ := m.nonempty i hi
  exact (notMem_empty _ (hi' hz)).elim

theorem invariant (l : List V) (hl : l.Nodup) : m.pass l = m.table l.toFinset := by
  induction l with
  | nil =>
    funext a
    simp [pass, table, value, zero]
  | cons v l ih =>
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp hl
    rw [pass, ih nd, recurrence _ _ (by simpa using fresh : v ∉ l.toFinset), List.toFinset_cons]

/-- At each step recover an optimal extension, then follow its predecessor. -/
def back : List V → Bits V → Bits V
  | [], a => a
  | v :: l, a =>
    let b := (attain (frontier m.edge (insert v l.toFinset))
      (fun x => m.pass l x + m.delta l.toFinset v x) a).choose
    join l.toFinset (back l b) b

theorem back_correct (l : List V) (hl : l.Nodup) (a : Bits V) :
    Agree (frontier m.edge l.toFinset) (m.back l a) a ∧
    m.charged l.toFinset (m.back l a) = m.pass l a := by
  induction l generalizing a with
  | nil =>
    rw [List.toFinset_nil, zero, pass, back]
    exact ⟨fun _ _ => rfl, rfl⟩
  | cons v l ih =>
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp hl
    let b := (attain (frontier m.edge (insert v l.toFinset))
      (fun x => m.pass l x + m.delta l.toFinset v x) a).choose
    obtain ⟨hx, ex⟩ := ih nd b
    rw [invariant _ l nd] at ex
    have hb : Agree (frontier m.edge (insert v l.toFinset)) b a :=
      (attain _ _ _).choose_spec.1
    obtain ⟨ha, hcost⟩ := m.traceback l.toFinset (by simpa using fresh : v ∉ l.toFinset) hb hx ex
    rw [List.toFinset_cons, back, pass]
    rw [← invariant _ l nd] at hcost
    exact ⟨ha, hcost⟩

def objective (x : Bits V) : ℤ := ∑ i ∈ m.terms, m.cost i x

/-- Any complete order returns the minimum, and reverse choices attain it. -/
theorem optimal (l : List V) (hl : l.Nodup) (all : l.toFinset = univ) (a : Bits V) :
    m.objective (m.back l a) = m.pass l a ∧ ∀ x, m.pass l a ≤ m.objective x := by
  have full : m.charged univ = m.objective := by
    funext x
    simp [charged, objective]
  have ha := (m.back_correct l hl a).2
  rw [all, full] at ha
  refine ⟨ha, fun x => ?_⟩
  rw [invariant _ l hl, all, table, full]
  apply value_le
  simp [Agree, frontier]

end Model

/-- One bit per vertex in the chosen set, with no other coordinates. -/
abbrev Key (s : Finset V) := ↥s → Bool

def encode (s : Finset V) (x : Bits V) : Key s := fun i => x i

def decode (s : Finset V) (z : Key s) : Bits V :=
  fun i => if h : i ∈ s then z ⟨i, h⟩ else false

omit [Fintype V] in
theorem decode_encode (s : Finset V) (x : Bits V) :
    Agree s (decode s (encode s x)) x := by
  intro i hi
  simp [decode, hi, encode]

/-- Reading a key ignores all other coordinates. -/
theorem Model.lookup (m : Model V I) (s : Finset V) (x : Bits V) :
    m.table s (decode (frontier m.edge s) (encode (frontier m.edge s) x)) = m.table s x :=
  value_depends _ _ (decode_encode _ _)

/-- Evaluate one transition by visiting only the extended keys, grouping
them by the surviving frontier. This gives the same minimum in every group. -/
theorem Model.step_keys (m : Model V I) (s : Finset V) (v : V) (a : Bits V) :
    let D := insert v (frontier m.edge s)
    let B := frontier m.edge (insert v s)
    IsLeast {t : ℤ | ∃ z : Key D, Agree B (decode D z) a ∧
      m.table s (decode D z) + m.delta s v (decode D z) = t}
      (m.step s v (m.table s) a) := by
  intro D B
  constructor
  · obtain ⟨x, hx, ex⟩ := witness B (fun b => m.table s b + m.delta s v b) a
    have hd := decode_encode D x
    refine ⟨encode D x, fun i hi => (hd i (frontier_next _ _ _ hi)).trans (hx i hi), ?_⟩
    have ht : m.table s (decode D (encode D x)) = m.table s x :=
      value_depends _ _ fun i hi => hd i (mem_insert_of_mem hi)
    rw [ht, m.delta_depends s v hd]
    exact ex
  · rintro _ ⟨z, hz, rfl⟩
    exact value_le B (fun b => m.table s b + m.delta s v b) hz

def flip (x : Bits V) : Bits V := fun i => !(x i)

omit [Fintype V] [DecidableEq V] in
theorem flip_flip (x : Bits V) : flip (flip x) = x := by
  funext i
  simp [flip]

omit [Fintype V] [DecidableEq V] in
private theorem agree_flip {s : Finset V} {x y : Bits V} (h : Agree s x y) :
    Agree s (flip x) (flip y) := by
  intro i hi
  simp [flip, h i hi]

/-- Every minimizing extension has a complementary minimizing extension. -/
theorem value_flip (s : Finset V) (f : Cost V) (hf : ∀ x, f (flip x) = f x)
    (a : Bits V) : value s f (flip a) = value s f a := by
  obtain ⟨x, hx, ex⟩ := witness s f a
  obtain ⟨y, hy, ey⟩ := witness s f (flip a)
  apply le_antisymm
  · rw [← ex, ← hf x]
    exact value_le _ _ (agree_flip hx)
  · rw [← ey, ← hf y]
    have := agree_flip hy
    rw [flip_flip] at this
    exact value_le _ _ this

/-- The zero-field criterion needed by the level algorithm. -/
def Model.Even (m : Model V I) : Prop := ∀ i ∈ m.terms, ∀ x, m.cost i (flip x) = m.cost i x

theorem Model.table_flip (m : Model V I) (he : m.Even) (s : Finset V) (x : Bits V) :
    m.table s (flip x) = m.table s x :=
  value_flip _ _ (fun y => sum_congr rfl fun i hi => he i (mem_filter.mp hi).1 y) x

theorem Model.transition_flip (m : Model V I) (he : m.Even)
    (s : Finset V) (v : V) (x : Bits V) :
    m.table s (flip x) + m.delta s v (flip x) = m.table s x + m.delta s v x := by
  rw [m.table_flip he]
  exact congrArg (m.table s x + ·) (sum_congr rfl fun i hi => he i (mem_filter.mp hi).1 x)

/-- Complement the whole assignment when the designated pivot bit is one. -/
def orient (p : V) (a : Bits V) := if a p then flip a else a

/-- The pivot is zero after orientation. Decoding an erased pivot defaults
it to zero, so one bit less suffices for the stored value. -/
theorem compressed (s : Finset V) (f : Cost V) (hf : ∀ x, f (flip x) = f x)
    (p : V) (a : Bits V) :
    let z := encode (s.erase p) (orient p a)
    value s f (decode (s.erase p) z) = value s f a := by
  intro z
  have hp : orient p a p = false := by cases ha : a p <;> simp [orient, ha, flip]
  have hd : Agree s (decode (s.erase p) z) (orient p a) := by
    intro i hi
    by_cases eq : i = p
    · subst i
      simp [decode, hp]
    exact decode_encode _ _ i (mem_erase.mpr ⟨eq, hi⟩)
  rw [value_depends _ _ hd]
  unfold orient
  split
  · exact value_flip s f hf a
  · rfl

/-- Recover an actual transition by flipping the canonical minimizing choice
as a whole. Ties in the canonical orientation are unrestricted. -/
theorem unflip_trace (s : Finset V) (f : Cost V) (hf : ∀ x, f (flip x) = f x)
    (p : V) (a b : Bits V) (h : Agree s b (orient p a))
    (best : f b = value s f (orient p a)) :
    let x := if a p then flip b else b
    Agree s x a ∧ f x = value s f a := by
  unfold orient at *
  cases ha : a p <;> simp only [ha, Bool.false_eq_true, ite_false, ite_true] at *
  · exact ⟨h, best⟩
  · have hb := agree_flip h
    rw [flip_flip] at hb
    exact ⟨hb, (hf b).trans (best.trans (value_flip s f hf a))⟩

/-- For a canonical output state it suffices to visit one member of each
pair of complementary extended keys. The pivot may be any surviving bit,
or a leaving bit when the new frontier is empty. -/
theorem Model.compressed_step_keys (m : Model V I) (he : m.Even) (s : Finset V) (v p : V)
    (a : Bits V) (pivot : frontier m.edge (insert v s) = ∅ ∨
      p ∈ frontier m.edge (insert v s) ∧ a p = false) :
    let D := (insert v (frontier m.edge s)).erase p
    let B := frontier m.edge (insert v s)
    IsLeast {t : ℤ | ∃ z : Key D, Agree B (decode D z) a ∧
      m.table s (decode D z) + m.delta s v (decode D z) = t}
      (m.step s v (m.table s) a) := by
  intro D B
  obtain ⟨x, hx, ex⟩ := witness B (fun b => m.table s b + m.delta s v b) a
  have ho : Agree B (orient p x) a := by
    rcases pivot with emp | ⟨hp, hp0⟩
    · simp [Agree, B, emp]
    · simpa only [orient, (hx p hp).trans hp0, Bool.false_eq_true, ite_false] using hx
  let z := encode D (orient p x)
  have hd : Agree (insert v (frontier m.edge s)) (decode D z) (orient p x) := by
    intro i hi
    by_cases eq : i = p
    · subst i
      cases hh : x p <;> simp [decode, D, orient, hh, flip]
    exact decode_encode _ _ i (mem_erase.mpr ⟨eq, hi⟩)
  constructor
  · refine ⟨z, fun i hi => (hd i (frontier_next _ _ _ hi)).trans (ho i hi), ?_⟩
    have ht : m.table s (decode D z) = m.table s (orient p x) :=
      value_depends _ _ fun i hi => hd i (mem_insert_of_mem hi)
    rw [ht, m.delta_depends s v hd]
    unfold orient
    split
    · rw [m.transition_flip he]; exact ex
    · exact ex
  · rintro _ ⟨w, hw, rfl⟩
    exact value_le B (fun b => m.table s b + m.delta s v b) hw

end Minima


/-! ## Spin symmetry and the independent pass -/

def spin (bit : Bool) : ℤ := if bit then 1 else -1

omit [DecidableEq V] in
theorem pair_even (c : ℤ) (u v : V) (x : Bits V) :
    c * spin (flip x u) * spin (flip x v) = c * spin (x u) * spin (x v) := by
  cases h : x u <;> cases k : x v <;> simp [spin, flip, h, k]

/-- A true gauge bit negates the corresponding spin. -/
def gauge (g x : Bits V) : Bits V := fun i => if g i then !(x i) else x i

omit [DecidableEq V] in
theorem gauge_twice (g x : Bits V) : gauge g (gauge g x) = x := by
  funext i
  cases h : g i <;> simp [gauge, h]

/-- Triple each factor after a change of spin signs. -/
def Model.second (m : Model V I) (g : Bits V) : Model V I where
  terms := m.terms
  scope := m.scope
  cost i x := 3 * m.cost i (gauge g x)
  nonempty := m.nonempty
  depends i hi x y ha := by
    apply congrArg (3 * ·)
    exact m.depends i hi _ _ fun j hj => by simp [gauge, ha j hj]
  edge := m.edge
  covered := m.covered

omit [DecidableEq V] in
theorem Model.second_objective (m : Model V I) (g x : Bits V) :
    (m.second g).objective x = 3 * m.objective (gauge g x) := by
  simp only [objective, second, mul_sum]

/-- The independent pass may use any other complete order. -/
theorem Model.second_pass [Fintype V] (m : Model V I) (g : Bits V) (l r : List V)
    (hl : l.Nodup) (hr : r.Nodup) (L : l.toFinset = univ) (R : r.toFinset = univ)
    (a b : Bits V) : (m.second g).pass r b = 3 * m.pass l a := by
  obtain ⟨el, low⟩ := m.optimal l hl L a
  obtain ⟨er, high⟩ := (m.second g).optimal r hr R b
  have h := high (gauge g (m.back l a))
  rw [second_objective, gauge_twice, el] at h
  rw [second_objective] at er
  have := low (gauge g ((m.second g).back r b))
  omega

/-! ## Table, transition and traceback sizes -/

theorem key_count (s : Finset V) : Fintype.card (Key s) = 2 ^ s.card := by
  unfold Key
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe]

theorem half_count (s : Finset V) (p : V) (hp : p ∈ s) :
    2 * Fintype.card (Key (s.erase p)) = Fintype.card (Key s) := by
  rw [key_count, key_count, ← card_erase_add_one hp, pow_succ, Nat.mul_comm]

theorem extended_count [Fintype V] (edge : V → V → Prop) (s : Finset V) {v : V}
    (fresh : v ∉ s) :
    Fintype.card (Key (insert v (frontier edge s))) = 2 ^ ((frontier edge s).card + 1) ∧
    (frontier edge (insert v s)).card ≤ (frontier edge s).card + 1 := by
  have hv : v ∉ frontier edge s := fun h => fresh (mem_filter.mp h).1
  have h := card_le_card (frontier_next edge s v)
  rw [card_insert_of_notMem hv] at h
  exact ⟨by rw [key_count, card_insert_of_notMem hv], h⟩

/-- A width bound translates to bounds for both full and pivot-free tables. -/
theorem table_sizes (s : Finset V) {k : ℕ} (hw : s.card ≤ k+1) :
    Fintype.card (Key s) ≤ 2^(k+1) ∧
    ∀ p ∈ s, Fintype.card (Key (s.erase p)) ≤ 2^k := by
  refine ⟨by rw [key_count]; exact Nat.pow_le_pow_right (by decide) hw, ?_⟩
  intro p hp
  rw [key_count, card_erase_of_mem hp]
  exact Nat.pow_le_pow_right (by decide) (by omega)

/-- A single level order bounds the number of keys in every table.
For an empty frontier the one full key suffices. For a nonempty frontier
of an even model the erased-pivot count applies by `compressed`. -/
theorem level_tables [Fintype V] (edge : V → V → Prop) (level : V → ℕ) (k : ℕ)
    (size : ∀ i, (layer level i).card ≤ k)
    (adj : ∀ x y, edge x y → level y ≤ level x + 1)
    (thin : ∀ i y, y ∈ layer level (i + 1) → ((layer level i).bipartiteBelow edge y).card ≤ 2) :
    ∃ order, LevelOrder level order ∧
      ∀ i (p q : List V), order i = p ++ q →
        let A := frontier edge ((univ.filter fun x => level x < i) ∪ p.toFinset)
        Fintype.card (Key A) ≤ 2^(k+1) ∧
        ∀ u ∈ A, Fintype.card (Key (A.erase u)) ≤ 2^k := by
  obtain ⟨order, ho, bound⟩ := upper edge level k size adj thin
  exact ⟨order, ho, fun i p q eq => table_sizes _ (bound i p q eq)⟩

/-- Sequential elimination of r bits ends with b bits. Indexing the bits in
reverse order gives the exponents b through b+r-1. -/
def traceBits (b r : ℕ) : ℕ := ∑ j ∈ range r, 2^(b+j)

theorem trace_cost (b r : ℕ) :
    traceBits b r + 2^b = 2^(b+r) ∧ r * 2^b ≤ traceBits b r := by
  induction r with
  | zero => simp [traceBits]
  | succ r ih =>
    have step : traceBits b (r+1) = traceBits b r + 2^(b+r) := sum_range_succ _ _
    have h : 2^b ≤ (2:ℕ)^(b+r) :=
      Nat.pow_le_pow_right (by decide) (Nat.le_add_right ..)
    rw [step, ← Nat.add_assoc, pow_succ, Nat.succ_mul]
    omega

/-- At transition i the extended state has f(i)+1 bits and ends with f(i+1). -/
def bitsAt (f : ℕ → ℕ) (i : ℕ) :=
  traceBits (f (i+1)) (f i + 1 - f (i+1))

/-- The total number of extended states visited is twice the sequential
trace bound, since the initial and final frontier sizes coincide. -/
theorem visits (n : ℕ) (f : ℕ → ℕ) (equal : f n = f 0)
    (growth : ∀ i < n, f (i+1) ≤ f i + 1) :
    (∑ i ∈ range n, 2^(f i + 1)) = 2 * (∑ i ∈ range n, bitsAt f i) := by
  let states (i : ℕ) := 2^(f i)
  have cycle : (∑ i ∈ range n, states i) = ∑ i ∈ range n, states (i+1) := by
    have h := (sum_range_succ states n).symm.trans (sum_range_succ' states n)
    rw [show states n = states 0 by simp [states, equal]] at h
    exact Nat.add_right_cancel h
  have step (i : ℕ) (hi : i ∈ range n) :
      bitsAt f i + states (i+1) = 2 * states i := by
    have h := (trace_cost (f (i+1)) (f i + 1 - f (i+1))).1
    rw [Nat.add_sub_of_le (growth i (mem_range.mp hi)), pow_succ, Nat.mul_comm] at h
    exact h
  have tot := sum_congr (s₁ := range n) rfl step
  rw [sum_add_distrib, ← cycle, ← mul_sum] at tot
  simp only [pow_succ, ← sum_mul]
  unfold states at tot
  omega

/-- With a global flip, each nonempty table halves. When only the final
frontier is empty, its last eliminated bit is free and needs no storage. -/
theorem flip_visits (n : ℕ) (f : ℕ → ℕ) (hn : 0 < n) (h0 : f 0 = 0) (last : f n = 0)
    (nonempty : ∀ i, 0 < i → i < n → 0 < f i)
    (growth : ∀ i < n, f (i+1) ≤ f i + 1) :
    (∑ i ∈ range n, bitsAt f i) = 2 * (∑ i ∈ range n, bitsAt f i / 2) + 1 ∧
    (∑ i ∈ range n, 2^(f i)) = 2 * (∑ i ∈ range n, bitsAt f i / 2) + 1 := by
  have step (i : ℕ) (hi : i ∈ range n) :
      bitsAt f i = 2 * (bitsAt f i / 2) + (if i + 1 = n then 1 else 0) := by
    have hl := mem_range.mp hi
    have h : bitsAt f i + 2^(f (i+1)) = 2^(f i) * 2 := by
      have h := (trace_cost (f (i+1)) (f i + 1 - f (i+1))).1
      rw [Nat.add_sub_of_le (growth i hl), pow_succ] at h
      exact h
    split
    · rename_i hlast; rw [hlast, last, pow_zero] at h; omega
    · rename_i hne
      obtain ⟨k, hk⟩ := Nat.exists_eq_succ_of_ne_zero (nonempty (i+1) (by omega) (by omega)).ne'
      rw [hk, pow_succ] at h
      omega
  have one : (∑ i ∈ range n, if i + 1 = n then 1 else 0) = 1 := by
    rw [sum_eq_single_of_mem (n-1) (mem_range.mpr (by omega))]
    · rw [ite_eq_left (by omega)]
    · intro i hi hne; rw [ite_eq_right (by omega)]
  have tot := sum_congr (s₁ := range n) rfl step
  rw [sum_add_distrib, one, ← mul_sum] at tot
  have h := visits n f (last.trans h0.symm) growth
  simp only [pow_succ, ← sum_mul] at h
  refine ⟨tot, ?_⟩
  rw [← tot]
  exact Nat.mul_right_cancel (show 0 < 2 by decide) (h.trans (Nat.mul_comm ..))


/-- The cardinality sequence of every complete order satisfies the hypotheses
of the accounting identities. Connectivity is expressed by a crossing edge
for every proper nonempty subset. -/
theorem prefix_sizes [Fintype V] (edge : V → V → Prop) (l : List V)
    (hl : l.Nodup) (all : l.toFinset = univ)
    (connected : ∀ s : Finset V, s.Nonempty → s ≠ univ → ∃ x ∈ s, ∃ y ∉ s, edge x y) :
    let f := fun i => (frontier edge (l.take i).toFinset).card
    f 0 = 0 ∧ f l.length = 0 ∧
    (∀ i, 0 < i → i < l.length → 0 < f i) ∧
    ∀ i < l.length, f (i+1) ≤ f i + 1 := by
  intro f
  refine ⟨by simp [f, frontier], by unfold f; rw [List.take_length, all]; simp [frontier], ?_, ?_⟩
  · intro i hi hi'
    have hc : (l.take i).toFinset.card = i := by
      rw [List.toFinset_card_of_nodup (hl.sublist (List.take_sublist _ _)),
          List.length_take, min_eq_left hi'.le]
    have hu : (l.take i).toFinset ≠ univ := by
      intro he
      rw [he, ← all, List.toFinset_card_of_nodup hl] at hc
      omega
    obtain ⟨x, hx, hy⟩ := connected _ (card_pos.mp (by omega : 0 < (l.take i).toFinset.card)) hu
    exact card_pos.mpr ⟨x, mem_filter.mpr ⟨hx, hy⟩⟩
  · intro i hi
    have h : (l.take (i+1)).toFinset = insert l[i] (l.take i).toFinset := by
      rw [List.take_succ_eq_append_getElem hi, List.toFinset_append]
      ext x
      simp [or_comm]
    unfold f
    rw [h]
    exact (card_le_card (frontier_next _ _ _)).trans (card_insert_le _ _)

/-- One read and at most three newly charged terms per visit for a quadratic
with duplicate scopes combined, processed in the stated level order. -/
theorem Model.work_per_visit [Fintype V] (m : Model V I) (level : V → ℕ)
    (adj : ∀ x y, m.edge x y → level x + 1 = level y ∨ level y + 1 = level x)
    (thin : ∀ i y, y ∈ layer level (i + 1) → ((layer level i).bipartiteBelow m.edge y).card ≤ 2)
    (quad : ∀ i ∈ m.terms, (m.scope i).card ≤ 2)
    (unique : Set.InjOn m.scope m.terms)
    (s : Finset V) (v : V) (before : ∀ u ∈ s, level u ≤ level v) :
    1 + (m.terms.filter fun i => m.scope i ⊆ insert v s ∧ ¬ m.scope i ⊆ s).card ≤ 4 := by
  let N := s.bipartiteBelow m.edge v
  have pred (u : V) (hu : u ∈ N) : level u + 1 = level v := by
    obtain ⟨hs, he⟩ := (mem_bipartiteBelow m.edge).mp hu
    have := adj u v he
    have := before u hs
    omega
  have size : N.card ≤ 2 := by
    cases h : level v with
    | zero =>
      have hN : N = ∅ := eq_empty_iff_forall_notMem.mpr fun u hu => by have := pred u hu; omega
      simp [hN]
    | succ i =>
      refine (card_le_card ?_).trans (thin i v (mem_filter.mpr ⟨mem_univ _, h⟩))
      intro u hu
      exact (mem_bipartiteBelow m.edge).mpr ⟨mem_filter.mpr ⟨mem_univ _,
        Nat.succ.inj ((pred u hu).trans h)⟩, ((mem_bipartiteBelow m.edge).mp hu).2⟩
  let scopes := insert ({v} : Finset V) (N.image fun u => ({v,u} : Finset V))
  have small : scopes.card ≤ 3 :=
    (card_insert_le _ _).trans (Nat.succ_le_succ (card_image_le.trans size))
  refine Nat.add_le_add_left (m := 3) ?_ 1
  refine (card_le_card_of_injOn m.scope ?_ (unique.mono fun i hi => (mem_filter.mp hi).1)).trans small
  intro i hi
  obtain ⟨hit, hvs, hs⟩ := mem_filter.mp hi
  obtain ⟨z, hz, hz'⟩ := not_subset.mp hs
  have hv : v ∈ m.scope i := ((mem_insert.mp (hvs hz)).resolve_right hz') ▸ hz
  by_cases one : m.scope i = {v}
  · exact mem_insert.mpr (.inl one)
  have other : ∃ u ∈ m.scope i, u ≠ v := by
    by_contra! none
    exact one (eq_singleton_iff_unique_mem.mpr ⟨hv, none⟩)
  obtain ⟨u, hu, hne⟩ := other
  have huN : u ∈ N := (mem_bipartiteBelow m.edge).mpr
    ⟨(mem_insert.mp (hvs hu)).resolve_left hne, m.covered i hit u hu v hv hne⟩
  refine mem_insert_of_mem (mem_image.mpr ⟨u, huN, eq_of_subset_of_card_le ?_ ?_⟩)
  · exact insert_subset_iff.mpr ⟨hv, singleton_subset_iff.mpr hu⟩
  · simpa [hne.symm] using quad i hit

end Minlp.BooleanDP
