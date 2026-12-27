module

public import Minlp.CardinalityCore
public import Minlp.FiniteImages
public import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
public import Mathlib.Data.Finset.Lattice.Fold
public import Mathlib.Data.Fintype.Basic
public import Mathlib.Logic.Relation

@[expose] public section

/-!
# Exact count reduction and messages on a forest

The mathematical method of `report/topics/binary-count-forest/method.tex`.
Coefficients belong to any linearly ordered field. A bit is indexed by a class and a member of
that class. A point lists the selected members separately in each class.
We reuse `CardinalityCore.cheapest_spec` for selection with ties.

The reduction works for arbitrary interactions between classes. Each uniform
cross term depends only on two counts. The forest pass uses a depth function
to orient and schedule the edges. We prove optimality by summing the local
message inequalities, with equality along the reconstructed counts.
-/

noncomputable section

namespace Minlp.CountForest

open Finset CardinalityCore

variable {V G K : Type*}

/-- Equal or interaction twins. No condition on the linear costs. -/
def Twins (q : V → V → K) (i j : V) : Prop :=
  ∀ v, v ≠ i → v ≠ j → q i v = q j v

theorem twin_classes {q : V → V → K} (sym : ∀ i j, q i j = q j i) :
    Equivalence (Twins q) := by
  refine ⟨fun _ _ _ _ => rfl, fun h v hi hj => (h v hj hi).symm, ?_⟩
  intro i j k a b v hi hk
  by_cases hv : v = j
  · subst v
    by_cases h : i = k
    · rw [h]
    exact (sym i j).trans ((b i hi.symm h).trans ((sym k i).trans
      ((a k (Ne.symm h) hk.symm).trans (sym j k))))
  exact (a v hi hv).trans (b v hv hk)

/-- Covers both internal and cross pairs, including overlapping pairs. -/
theorem uniform {q : V → V → K} (sym : ∀ i j, q i j = q j i)
    {i j u v : V} (a : Twins q i u) (b : Twins q j v) (h : i ≠ j) (h' : u ≠ v) :
    q i j = q u v := by
  by_cases e : u = j
  · subst u
    by_cases d : i = v
    · subst v
      exact sym _ _
    exact (sym i j).trans ((b i h d).trans ((sym v i).trans (a v (Ne.symm d) h'.symm)))
  exact (a j h.symm (Ne.symm e)).trans ((sym u j).trans ((b u e h').trans (sym v u)))

def counts (x : G → Finset V) (g : G) : ℕ := (x g).card

/-- Every selected cross pair contributes once. -/
theorem cross [Field K] (w : K) (s t : Finset V) :
    (∑ _i ∈ s, ∑ _j ∈ t, w) = w * s.card * t.card := by
  simp only [sum_const, nsmul_eq_mul]
  ring

structure Groups (G V K : Type*) where
  members : G → Finset V
  linear : G → V → K
  inside : G → K
  constant : K

namespace Groups

variable (a : Groups G V K)

def size (g : G) : ℕ := (a.members g).card
def Point (x : G → Finset V) : Prop := ∀ g, x g ⊆ a.members g
def Valid (k : G → ℕ) : Prop := ∀ g, k g ≤ a.size g

theorem valid_counts {x : G → Finset V} (hx : a.Point x) : a.Valid (counts x) :=
  fun g => card_le_card (hx g)

variable [DecidableEq V] [Field K] [LinearOrder K] [IsStrictOrderedRing K]

def pick (k : G → ℕ) (g : G) : Finset V :=
  cheapest (a.members g) (a.linear g) (k g)

theorem pick_spec {k : G → ℕ} (hk : a.Valid k) :
    a.Point (a.pick k) ∧ counts (a.pick k) = k :=
  ⟨fun g => (cheapest_spec _ _ _ (hk g)).1, funext fun g =>
    (cheapest_spec _ _ _ (hk g)).2.1⟩

/-- Cost at count `k`. The pair multiplicity is computed in natural numbers. -/
def table (g : G) (k : ℕ) : K :=
  (∑ i ∈ cheapest (a.members g) (a.linear g) k, a.linear g i) +
    a.inside g * ↑(k * (k - 1)) / 2

/-- Sum over ordered distinct pairs and divide by two. -/
def localBits (g : G) (s : Finset V) : K :=
  (∑ i ∈ s, a.linear g i) + (∑ _p ∈ s.offDiag, a.inside g) / 2

omit [DecidableEq V] [LinearOrder K] [IsStrictOrderedRing K] in
private theorem pairs (g : G) (s : Finset V) :
    a.localBits g s = (∑ i ∈ s, a.linear g i) +
      a.inside g * ↑(s.card * (s.card - 1)) / 2 := by
  rw [localBits, sum_const, nsmul_eq_mul, offDiag_card, Nat.mul_sub_one, mul_comm]

variable [Fintype G]

/-- The term `between` may be any function of the counts, in particular a
sum over arbitrary edges by `cross`. -/
def objective (between : (G → ℕ) → K) (x : G → Finset V) : K :=
  a.constant + (∑ g, a.localBits g (x g)) + between (counts x)

def reduced (between : (G → ℕ) → K) (k : G → ℕ) : K :=
  a.constant + (∑ g, a.table g (k g)) + between k

theorem reduction (between : (G → ℕ) → K) {x : G → Finset V} (hx : a.Point x) :
    a.reduced between (counts x) ≤ a.objective between x := by
  unfold reduced objective
  refine add_le_add_left (add_le_add_right (sum_le_sum fun g _ => ?_) _) _
  rw [pairs, table, counts]
  exact add_le_add_left ((cheapest_spec _ _ _ (a.valid_counts hx g)).2.2 _ (hx g) rfl) _

theorem reduction_attained (between : (G → ℕ) → K) {k : G → ℕ} (hk : a.Valid k) :
    a.objective between (a.pick k) = a.reduced between k := by
  have eq := (a.pick_spec hk).2
  have card (g : G) : (a.pick k g).card = k g := congrFun eq g
  simp only [objective, reduced, eq, pairs, card, table]
  rfl

/-- The count and binary minima agree even when the quotient contains cycles. -/
theorem count_minimum (between : (G → ℕ) → K) :
    ∃ k, a.Valid k ∧ a.Point (a.pick k) ∧ a.objective between (a.pick k) = a.reduced between k ∧
      (∀ t, a.Valid t → a.reduced between k ≤ a.reduced between t) ∧
      ∀ x, a.Point x → a.reduced between k ≤ a.objective between x := by
  classical
  let val (k : ∀ g, Fin (a.size g + 1)) := fun g => (k g).val
  obtain ⟨k, _, least⟩ := exists_min_image univ (fun t => a.reduced between (val t))
    ⟨fun _ => 0, mem_univ _⟩
  have hk : a.Valid (val k) := fun g => Nat.le_of_lt_succ (k g).isLt
  have low (t) (ht : a.Valid t) : a.reduced between (val k) ≤ a.reduced between t :=
    least (fun g => ⟨t g, Nat.lt_succ_of_le (ht g)⟩) (mem_univ _)
  exact ⟨_, hk, (a.pick_spec hk).1, a.reduction_attained _ hk, low,
    fun _ hx => (low _ (a.valid_counts hx)).trans (a.reduction _ hx)⟩

end Groups

/-- A parent edge is charged to its child. The weight at a root is ignored. -/
structure Forest (G V K : Type*) extends Groups G V K where
  parent : G → Option G
  depth : G → ℕ
  level : ∀ g p, parent g = some p → depth g = depth p + 1
  weight : G → K

namespace Forest

variable (a : Forest G V K)

def above (k : G → ℕ) (g : G) : ℕ := (a.parent g).elim 0 k

variable [Fintype G]

section Arithmetic

variable [Field K]

def edge (g : G) (k b : ℕ) : K := a.weight g * k * b

def between (k : G → ℕ) : K := ∑ g, a.edge g (k g) (a.above k g)

/-- The edge terms are exactly the cross pairs of the grouped binary point. -/
theorem edges (x : G → Finset V) :
    a.between (counts x) =
      ∑ g, ∑ _i ∈ x g, ∑ _j ∈ (a.parent g).elim ∅ x, a.weight g := by
  refine sum_congr rfl fun g _ => ?_
  rw [cross]
  cases e : a.parent g <;> simp [edge, counts, above, e]

variable [LinearOrder K]

def best (n : ℕ) (f : ℕ → K) : ℕ :=
  (exists_min_image (range (n+1)) f ⟨0, mem_range.mpr (Nat.succ_pos _)⟩).choose

omit [Field K] in
private theorem best_spec (n : ℕ) (f : ℕ → K) :
    best n f ≤ n ∧ ∀ k ≤ n, f (best n f) ≤ f k := by
  have h := (exists_min_image (range (n+1)) f ⟨0, mem_range.mpr (Nat.succ_pos _)⟩).choose_spec
  exact ⟨Nat.le_of_lt_succ (mem_range.mp h.1),
    fun k hk => h.2 k (mem_range.mpr (Nat.lt_succ_of_le hk))⟩

section Messages

variable [DecidableEq G] [DecidableEq V]

def children (g : G) : Finset G := univ.filter fun h => a.parent h = some g

def incoming (m : G → ℕ → K) (g : G) (k : ℕ) : K :=
  ∑ h ∈ a.children g, m h k

def candidate (m : G → ℕ → K) (g : G) (b k : ℕ) : K :=
  a.table g k + a.edge g k b + a.incoming m g k

/-- Bottom-up recurrence. Only the diagonal at the appropriate depth is used. -/
def pass : ℕ → G → ℕ → K
  | 0 => fun _ _ => 0
  | d+1 => fun g b =>
    let f := a.candidate (pass d) g b
    f (best (a.size g) f)

def message (g : G) : ℕ → K :=
  a.pass (univ.sup a.depth - a.depth g + 1) g

def choice (g : G) (b : ℕ) : ℕ :=
  best (a.size g) (a.candidate a.message g b)

theorem recurrence (g : G) (b : ℕ) :
    a.message g b = a.candidate a.message g b (a.choice g b) := by
  have eq : a.candidate (a.pass (univ.sup a.depth - a.depth g)) g b =
      a.candidate a.message g b := by
    funext k
    unfold candidate incoming
    congr 1
    refine sum_congr rfl fun h hh => ?_
    have e := a.level h g (mem_filter.mp hh).2
    have le := le_sup (f := a.depth) (mem_univ h)
    rw [message, show univ.sup a.depth - a.depth h + 1 =
      univ.sup a.depth - a.depth g by omega]
  rw [message, pass]
  simp only [eq, choice]

theorem minimum (g : G) (b : ℕ) :
    a.choice g b ≤ a.size g ∧ ∀ k ≤ a.size g, a.message g b ≤ a.candidate a.message g b k := by
  rw [recurrence]
  exact best_spec _ _

/-- Traceback follows the chosen minimizers. An override pins a specified
subtree root when proving the meaning of an individual table entry. -/
def descend (pin : G → Option ℕ) : ℕ → G → ℕ
  | 0 => fun _ => 0
  | d+1 => fun g => (pin g).getD (a.choice g (a.above (descend pin d) g))

def traceWith (pin : G → Option ℕ) (g : G) : ℕ :=
  a.descend pin (a.depth g + 1) g

theorem traceback (pin : G → Option ℕ) (g : G) :
    a.traceWith pin g = (pin g).getD (a.choice g (a.above (a.traceWith pin) g)) := by
  rw [traceWith, descend]
  cases h : a.parent g with
  | none => simp [above, h]
  | some p => simp [above, h, a.level _ _ h, traceWith]

def value (g : G) (k : ℕ) : K := a.table g k + a.incoming a.message g k

/-- A root has no parent contribution. Its message at zero minimizes
the table over the entire range of counts. -/
theorem root_minimum (g : G) :
    a.message g 0 = a.value g (a.choice g 0) ∧
      ∀ k ≤ a.size g, a.message g 0 ≤ a.value g k := by
  constructor
  · simpa [candidate, edge, value] using a.recurrence g 0
  · intro k hk
    simpa [candidate, edge, value] using (a.minimum g 0).2 k hk

/-- The gap vanishes when traceback picks this count. -/
def gap (k : G → ℕ) (g : G) : K :=
  a.candidate a.message g (a.above k g) (k g) - a.message g (a.above k g)

variable [IsStrictOrderedRing K]

theorem gap_nonneg {k : G → ℕ} {g : G} (h : k g ≤ a.size g) : 0 ≤ a.gap k g :=
  sub_nonneg.mpr ((a.minimum _ _).2 _ h)

omit [IsStrictOrderedRing K] in
theorem gap_zero {pin : G → Option ℕ} {g : G} (hp : pin g = none) :
    a.gap (a.traceWith pin) g = 0 := by
  unfold gap
  have e := a.traceback pin g
  rw [hp] at e
  rw [e, recurrence]
  exact sub_self _

/-- A downward-closed set contains every child of every member. -/
def Closed (s : Finset G) : Prop := ∀ g ∈ s, a.children g ⊆ s

def internal (s : Finset G) (g : G) : Bool :=
  (a.parent g).elim false fun p => decide (p ∈ s)

/-- The cost induced by the set, excluding edges to parents outside it. -/
def subcost (s : Finset G) (k : G → ℕ) : K :=
  ∑ g ∈ s, (a.table g (k g) + if a.internal s g then a.edge g (k g) (a.above k g) else 0)

omit [IsStrictOrderedRing K] in
/-- Each message occurs once at its parent, except for the roots of this set. -/
private theorem balance {s : Finset G} (hs : a.Closed s) (k : G → ℕ) :
    (∑ g ∈ s, a.incoming a.message g (k g)) =
      ∑ h ∈ s, if a.internal s h then a.message h (a.above k h) else 0 := by
  have restrict (g : G) (hg : g ∈ s) :
      a.children g = s.filter fun h => a.parent h = some g := by
    ext h
    refine ⟨fun hh => mem_filter.mpr ⟨hs g hg hh, (mem_filter.mp hh).2⟩,
      fun hh => mem_filter.mpr ⟨mem_univ _, (mem_filter.mp hh).2⟩⟩
  unfold incoming
  rw [sum_congr rfl fun g hg => by rw [restrict g hg, sum_filter]]
  rw [sum_comm]
  refine sum_congr rfl fun h _ => ?_
  cases e : a.parent h <;> simp [e, internal, above]

private theorem account {s : Finset G} (hs : a.Closed s) (k : G → ℕ) :
    a.subcost s k =
      ∑ g ∈ s, if a.internal s g then a.gap k g else a.value g (k g) := by
  apply add_right_cancel (b := ∑ g ∈ s, a.incoming a.message g (k g))
  conv_rhs => rw [a.balance hs]
  rw [subcost, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun g _ => ?_
  cases h : a.internal s g <;> simp [gap, value, candidate]

/-- A subtree has a unique root relative to its induced edges. -/
def Subtree (s : Finset G) (r : G) : Prop :=
  r ∈ s ∧ a.Closed s ∧ ∀ g ∈ s, (a.internal s g = true ↔ g ≠ r)

/-- The vertices reachable from `r` along parent-to-child edges. -/
def descendants (r : G) : Finset G := by
  classical
  exact univ.filter (Relation.ReflTransGen (fun p h => a.parent h = some p) r)

omit [DecidableEq V] [Field K] [LinearOrder K] [IsStrictOrderedRing K] in
theorem subtree_spec (r : G) : a.Subtree (a.descendants r) r := by
  have mem (g : G) : g ∈ a.descendants r ↔
      Relation.ReflTransGen (fun p h => a.parent h = some p) r g := by
    classical
    simp [descendants]
  have deeper (g : G) (hg : g ∈ a.descendants r) : a.depth r ≤ a.depth g := by
    have path := (mem g).mp hg
    clear hg
    induction path with
    | refl => exact le_rfl
    | @tail p h _ he ih =>
      rw [a.level h p he]
      exact Nat.le_succ_of_le ih
  refine ⟨(mem r).mpr .refl, ?_, ?_⟩
  · intro g hg h hh
    exact (mem h).mpr (((mem g).mp hg).tail (mem_filter.mp hh).2)
  intro g hg
  constructor
  · rintro he rfl
    cases hp : a.parent g with
    | none => simp [internal, hp] at he
    | some p =>
      simp [internal, hp] at he
      have := deeper p he
      have := a.level g p hp
      omega
  · intro ne
    obtain ⟨p, path, edge⟩ := ((mem g).mp hg).cases_tail.resolve_left ne
    simp [internal, edge, (mem p).mpr path]

private theorem subtree_eq {s : Finset G} {r : G} (h : a.Subtree s r) (k : G → ℕ) :
    a.subcost s k = a.value r (k r) + ∑ g ∈ s.erase r, a.gap k g := by
  rw [a.account h.2.1, ← add_sum_erase _ _ h.1]
  simp only [h.2.2 r h.1, ne_eq, not_true_eq_false, ite_false]
  congr 1
  exact sum_congr rfl fun g hg => ite_eq_left ((h.2.2 g (mem_erase.mp hg).2).mpr (mem_erase.mp hg).1)

/-- Each entry is exactly the optimum with the subtree root count fixed.
This includes attainment, even when minimizing counts tie. -/
theorem subtree_optimum {s : Finset G} {r : G} (h : a.Subtree s r)
    {j : ℕ} (hj : j ≤ a.size r) :
    (∀ k, a.Valid k → k r = j → a.value r j ≤ a.subcost s k) ∧
    ∃ k, a.Valid k ∧ k r = j ∧ a.subcost s k = a.value r j := by
  constructor
  · intro k hk hr
    rw [a.subtree_eq h, hr]
    exact le_add_of_nonneg_right (sum_nonneg fun g _ => a.gap_nonneg (hk g))
  let pin : G → Option ℕ := fun g => if g = r then some j else none
  have hr : a.traceWith pin r = j := by rw [traceback]; simp [pin]
  refine ⟨a.traceWith pin, ?_, hr, ?_⟩
  · intro g
    by_cases hg : g = r
    · rw [hg, hr]
      exact hj
    rw [traceback]
    simp only [pin, ite_eq_right hg, Option.getD_none]
    exact (a.minimum _ _).1
  rw [a.subtree_eq h, hr, sum_eq_zero (fun _ hg => a.gap_zero (ite_eq_right (mem_erase.mp hg).1)),
    add_zero]

def trace : G → ℕ := a.traceWith (fun _ => none)
def lower : K :=
  a.constant + ∑ g, if a.parent g = none then a.message g 0 else 0

omit [IsStrictOrderedRing K] in
theorem trace_valid : a.Valid a.trace := by
  intro g
  rw [trace, traceback]
  exact (a.minimum _ _).1

/-- The difference from the root sum is the sum of all local deviations
from minimizing choices. This also characterizes arbitrary tied optima. -/
theorem identity (k : G → ℕ) :
    a.reduced a.between k = a.lower + ∑ g, a.gap k g := by
  have full : a.Closed univ := fun _ _ => subset_univ _
  have eq : a.reduced a.between k = a.constant + a.subcost univ k := by
    rw [Groups.reduced, between, add_assoc, ← sum_add_distrib, subcost]
    congr 1
    refine sum_congr rfl fun g _ => ?_
    cases h : a.parent g <;> simp [internal, above, h, edge]
  rw [eq, a.account full, lower, add_assoc, ← sum_add_distrib]
  congr 1
  refine sum_congr rfl fun g _ => ?_
  cases h : a.parent g <;> simp [internal, above, h, gap, value, candidate, edge]

/-- The returned binary point attains the root bound on the full cube. -/
theorem optimum :
    a.Point (a.pick a.trace) ∧ a.objective a.between (a.pick a.trace) = a.lower ∧
      ∀ x, a.Point x → a.lower ≤ a.objective a.between x := by
  refine ⟨(a.pick_spec a.trace_valid).1, ?_, ?_⟩
  · rw [a.reduction_attained _ a.trace_valid, identity, trace,
      sum_eq_zero (fun _ _ => a.gap_zero rfl), add_zero]
  intro x hx
  apply le_trans _ (a.reduction a.between hx)
  rw [identity]
  exact le_add_of_nonneg_right (sum_nonneg fun g _ => a.gap_nonneg (a.valid_counts hx g))

/-- If this particular optimum passes the row tests, the same value is
optimal over the constrained model. Failure of the tests gives no converse. -/
theorem attainer (rows : (G → Finset V) → Prop) (h : rows (a.pick a.trace)) :
    (∃ x, a.Point x ∧ rows x ∧ a.objective a.between x = a.lower) ∧
      ∀ x, a.Point x → rows x → a.lower ≤ a.objective a.between x :=
  ⟨⟨_, a.optimum.1, h, a.optimum.2.1⟩, fun x hx _ => a.optimum.2.2 x hx⟩

end Messages

end Arithmetic

/-- One child index per edge. -/
def nonroots : Finset G := univ.filter fun g => a.parent g ≠ none

def up (g : G) : G := (a.parent g).getD g

private theorem step {g : G} (hg : g ∈ a.nonroots) :
    a.depth g = a.depth (a.up g) + 1 := by
  cases h : a.parent g with
  | none => exact ((mem_filter.mp hg).2 h).elim
  | some p => simpa [up, h] using a.level g p h

private theorem edge_count : a.nonroots.card ≤ Fintype.card G - 1 := by
  by_cases h : (univ : Finset G).Nonempty
  · obtain ⟨g, hg, least⟩ := exists_min_image _ a.depth h
    have proper : a.nonroots ⊂ univ := by
      refine ⟨subset_univ _, fun rev => ?_⟩
      have := a.step (rev hg)
      have := least (a.up g) (mem_univ _)
      omega
    have := card_lt_card proper
    rw [card_univ] at this
    omega
  have : a.nonroots = ∅ := eq_empty_iff_forall_notMem.mpr fun g _ => h ⟨g, mem_univ g⟩
  simp [this]

private def left : Finset G := univ.filter fun g => a.depth g % 2 = 0

/-- Record an edge with the even-depth endpoint first. -/
private def endpoints (g : G) : G × G :=
  if a.depth g % 2 = 0 then (g, a.up g) else (a.up g, g)

private theorem bipartite [DecidableEq G] :
    a.nonroots.image a.endpoints ⊆ a.left ×ˢ a.leftᶜ := by
  intro p hp
  obtain ⟨g, hg, rfl⟩ := mem_image.mp hp
  have step := a.step hg
  unfold endpoints
  split <;> simp [left] <;> omega

private theorem unique_edge : Set.InjOn a.endpoints ↑a.nonroots := by
  intro g hg h hh e
  have sg := a.step hg
  have sh := a.step hh
  unfold endpoints at e
  split at e <;> split at e <;> simp only [Prod.mk.injEq] at e
  · exact e.1
  · rw [e.2, e.1] at sg
    omega
  · rw [e.1, e.2] at sg
    omega
  · exact e.2

variable [DecidableEq G]

/-- A bipartite weighted graph is bounded by its complete bipartite closure. -/
private theorem products (size : G → ℕ) :
    (∑ g ∈ a.nonroots, size g * size (a.up g)) ≤ (∑ g, size g) ^ 2 / 4 := by
  let f : G × G → ℕ := fun p => size p.1 * size p.2
  calc
    _ = ∑ p ∈ a.nonroots.image a.endpoints, f p := by
      rw [sum_image a.unique_edge]
      refine sum_congr rfl fun g _ => ?_
      unfold endpoints
      split <;> simp [f, Nat.mul_comm]
    _ ≤ ∑ p ∈ a.left ×ˢ a.leftᶜ, f p :=
      sum_le_sum_of_subset_of_nonneg a.bipartite (fun _ _ _ => Nat.zero_le _)
    _ = (∑ g ∈ a.left, size g) * (∑ g ∈ a.leftᶜ, size g) := by
      rw [sum_product]
      simp only [f, ← mul_sum, ← sum_mul]
    _ ≤ _ := by
      rw [← sum_add_sum_compl a.left size, Nat.le_div_iff_mul_le (by decide : 0 < 4)]
      generalize (∑ g ∈ a.left, size g) = x
      generalize (∑ g ∈ a.leftᶜ, size g) = y
      rcases le_total x y with h | h
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
        nlinarith
      · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
        nlinarith

/-- Number of child-count and parent-count pairs in the edge tables.
This counts the entries for a tabulated implementation, excluding sorting. -/
def evaluations : ℕ :=
  ∑ g ∈ a.nonroots, (a.size g + 1) * (a.size (a.up g) + 1)

theorem work (n : ℕ) (hn : n = ∑ g, a.size g) :
    a.evaluations ≤ n ^ 2 / 4 + (Fintype.card G - 1) * n + (Fintype.card G - 1) := by
  have small (g : G) (hg : g ∈ a.nonroots) : a.size g + a.size (a.up g) ≤ n := by
    have ne : g ≠ a.up g := fun h => by
      have eq := congrArg a.depth h
      have := a.step hg
      omega
    rw [hn, ← sum_pair ne]
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => Nat.zero_le _
  calc
    _ ≤ ∑ g ∈ a.nonroots, (a.size g * a.size (a.up g) + n + 1) := by
      refine sum_le_sum fun g hg => ?_
      nlinarith [small g hg]
    _ = (∑ g ∈ a.nonroots, a.size g * a.size (a.up g)) +
        a.nonroots.card * n + a.nonroots.card := by
      simp [sum_add_distrib]
    _ ≤ _ := by
      subst n
      exact Nat.add_le_add (Nat.add_le_add (a.products a.size) (Nat.mul_le_mul_right _ a.edge_count))
        a.edge_count

/-- Count the zero choice at each vertex before applying the bipartite bound. -/
theorem work_bipartite (n : ℕ) (hn : n = ∑ g, a.size g) :
    a.evaluations ≤ (n + Fintype.card G) ^ 2 / 4 := by
  simpa only [sum_add_distrib, sum_const, card_univ, smul_eq_mul, mul_one, hn, evaluations]
    using a.products (fun g => a.size g + 1)

omit [DecidableEq G] in
theorem work_singletons (h : ∀ g, a.size g = 1) :
    a.evaluations = 4 * a.nonroots.card ∧ a.evaluations ≤ 4 * (Fintype.card G - 1) := by
  have eq : a.evaluations = 4 * a.nonroots.card := by
    simp [evaluations, h, Nat.mul_comm]
  exact ⟨eq, eq.trans_le (Nat.mul_le_mul_left 4 a.edge_count)⟩

end Forest

variable [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Free continuous objective carrier in a single upper row. Here `c` is
the signed coefficient and `p` is the quadratic part evaluated at any
binary point. The boundary is the unique minimizing carrier. -/
theorem carrier (a c r p : K) (ha : a ≠ 0) (sign : 0 < -(c / a)) :
    let e := (r - p) / a
    a * e + p ≤ r ∧ c * e = -(c / a) * (p - r) ∧
    ∀ t, a * t + p ≤ r → t ≠ e → c * e < c * t := by
  have neg : c / a < 0 := neg_pos.mp sign
  have hc : c ≠ 0 := fun h => by simp [h] at neg
  obtain ⟨row, least⟩ := FiniteImages.carrier {w | w ≤ r} a c p r ha hc (show r ≤ r from le_rfl)
    (fun pos => (not_lt_of_ge neg.le pos).elim) (fun _ _ h => h)
  exact ⟨row, by ring, least⟩

end Minlp.CountForest
