module

public import Minlp.BooleanDP
public import Minlp.FiniteImages
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Int.Interval

@[expose] public section

/-!
# Signed resource totals in Boolean dynamic programming

See `report/topics/count-frontier/method.tex`. A cell is represented by the set of
integer thresholds it meets. An empty set means unreachable. A reachable cell
contains its minimum and all larger thresholds. This representation treats negative
weights and costs uniformly and avoids sentinel arithmetic.

The natural-order recurrence uses just the previous frontier key and the new bit.
The tree recurrence combines disjoint subtrees by signed min-plus convolution.
Neither recurrence clips partial totals to the final row.
-/

noncomputable section

namespace Minlp.CountFrontier

open Finset Minlp.BooleanWidth Minlp.BooleanDP
open scoped Classical

variable {V I : Type*} (w : V → ℤ)

def contribution (v : V) (x : Bits V) : ℤ := if x v then w v else 0

def total (s : Finset V) (x : Bits V) : ℤ := ∑ i ∈ s, contribution w i x

/-- Any positive common divisor works, including the gcd. The lower bound is
the ceiling of L/g, including for negative L. -/
theorem normalize (s : Finset V) (x : Bits V) (L U g : ℤ) (hg : 0 < g) :
    (L ≤ total (fun i => g * w i) s x ∧ total (fun i => g * w i) s x ≤ U) ↔
      -(-L / g) ≤ total w s x ∧ total w s x ≤ U / g := by
  have scale : total (fun i => g * w i) s x = total w s x * g := by
    rw [total, total, sum_mul]
    refine sum_congr rfl fun i _ => ?_
    simp only [contribution]
    split <;> simp [mul_comm]
  rw [scale, neg_le, Int.le_ediv_iff_mul_le hg, Int.le_ediv_iff_mul_le hg, neg_mul]
  omega

def lower (s : Finset V) := ∑ i ∈ s, min 0 (w i)

def upper (s : Finset V) := ∑ i ∈ s, max 0 (w i)

theorem bounds (s : Finset V) (x : Bits V) :
    lower w s ≤ total w s x ∧ total w s x ≤ upper w s := by
  constructor <;> apply sum_le_sum <;> intro i _ <;>
    cases h : x i <;> simp [contribution, h]

theorem range_size (s : Finset V) :
    (Icc (lower w s) (upper w s)).card = (∑ i ∈ s, |w i|).toNat + 1 := by
  have e : upper w s - lower w s = ∑ i ∈ s, |w i| := by
    rw [upper, lower, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    rcases le_total 0 (w i) with h | h
    · simp [max_eq_right h, min_eq_left h, abs_of_nonneg h]
    · simp [max_eq_left h, min_eq_right h, abs_of_nonpos h]
  have hn : 0 ≤ ∑ i ∈ s, |w i| := sum_nonneg fun _ _ => abs_nonneg _
  rw [Int.card_Icc]
  omega

/-- The two integer arguments are the exact total and the cost threshold. -/
abbrev Profile (V : Type*) := Bits V → ℤ → ℤ → Prop

def profile (s boundary : Finset V) (f : Cost V) : Profile V :=
  fun a t z => ∃ x, Agree boundary x a ∧ total w s x = t ∧ f x ≤ z

theorem witness (s boundary : Finset V) (f : Cost V) (a : Bits V) (t z : ℤ)
    (h : IsLeast {r | profile w s boundary f a t r} z) :
    ∃ x, Agree boundary x a ∧ total w s x = t ∧ f x = z := by
  obtain ⟨x, hx, ht, hz⟩ := h.1
  exact ⟨x, hx, ht, le_antisymm hz (h.2 ⟨x, hx, ht, le_rfl⟩)⟩

variable [DecidableEq V] [Fintype V]

theorem attainable (s boundary : Finset V) (f : Cost V) (a : Bits V) (t z : ℤ)
    (h : profile w s boundary f a t z) :
    ∃ b, ∀ r, profile w s boundary f a t r ↔ b ≤ r := by
  let candidates := univ.filter fun x => Agree boundary x a ∧ total w s x = t
  obtain ⟨x, hx, ht, _⟩ := h
  obtain ⟨y, hy, least⟩ := candidates.exists_min_image f
    ⟨x, mem_filter.mpr ⟨mem_univ _, hx, ht⟩⟩
  obtain ⟨_, ey, et⟩ := mem_filter.mp hy
  refine ⟨f y, fun r => ⟨?_, fun e => ⟨y, ey, et, e⟩⟩⟩
  rintro ⟨u, hu, ht', e⟩
  exact le_trans (least u (mem_filter.mpr ⟨mem_univ _, hu, ht'⟩)) e

section Natural

variable (m : Model V I) (c : ℤ)

def table (s : Finset V) := profile w s (frontier m.edge s) (fun x => c + m.charged s x)

/-- Each key specifies just the previous frontier and the bit assigned at v.
Existential union of threshold sets takes the minimum of all candidates. -/
def step (s : Finset V) (v : V) (prev : Profile V) : Profile V :=
  fun a t z => ∃ key : Key (insert v (frontier m.edge s)),
    let b := decode _ key
    Agree (frontier m.edge (insert v s)) b a ∧
      prev b (t - contribution w v b) (z - m.delta s v b)

omit [Fintype V] [DecidableEq V] in
private theorem total_congr (s : Finset V) {x y : Bits V} (h : Agree s x y) :
    total w s x = total w s y := by
  exact sum_congr rfl fun i hi => by simp [contribution, h i hi]

/-- Glue any valid predecessor witness to the selected bit. The total
includes bits that are no longer in the current frontier. -/
theorem traceback (s : Finset V) {v : V} (fresh : v ∉ s) {a b x : Bits V}
    (hb : Agree (frontier m.edge (insert v s)) b a)
    (hx : Agree (frontier m.edge s) x b) :
    Agree (frontier m.edge (insert v s)) (Model.join s x b) a ∧
    total w (insert v s) (Model.join s x b) = total w s x + contribution w v b ∧
    m.charged (insert v s) (Model.join s x b) = m.charged s x + m.delta s v b := by
  have hg : Agree (insert v (frontier m.edge s)) (Model.join s x b) b := by
    intro i hi
    rcases mem_insert.mp hi with rfl | h
    · simp [Model.join, fresh]
    · simp [Model.join, (mem_filter.mp h).1, hx i h]
  have old : Agree s (Model.join s x b) x := fun i hi => by simp [Model.join, hi]
  refine ⟨fun i hi => (hg i (frontier_next _ _ _ hi)).trans (hb i hi), ?_, ?_⟩
  · rw [total, sum_insert fresh, add_comm]
    exact congrArg₂ (· + ·) (total_congr w s old) (by simp [contribution, Model.join, fresh])
  · rw [m.charge_once, m.charged_depends s old, m.delta_depends s v hg]

theorem recurrence (s : Finset V) {v : V} (fresh : v ∉ s) :
    step w m s v (table w m c s) = table w m c (insert v s) := by
  funext a t z
  apply propext
  constructor
  · rintro ⟨key, hb, x, hx, ht, hz⟩
    obtain ⟨ha, et, ec⟩ := traceback w m s fresh hb hx
    refine ⟨_, ha, ?_, ?_⟩
    · rw [et, ht, sub_add_cancel]
    · dsimp only
      rw [ec, ← add_assoc]
      exact le_sub_iff_add_le.mp hz
  · rintro ⟨x, hx, ht, hz⟩
    let D := insert v (frontier m.edge s)
    have hd := decode_encode D x
    have ec : contribution w v (decode D (encode D x)) = contribution w v x := by
      simp [contribution, hd v (mem_insert_self ..)]
    refine ⟨encode D x, fun i hi => (hd i (frontier_next _ _ _ hi)).trans (hx i hi),
      x, fun i hi => (hd i (mem_insert_of_mem hi)).symm, ?_, ?_⟩
    · rw [ec, ← ht, total, total, sum_insert fresh, add_comm, add_sub_cancel_right]
    · rw [m.delta_depends s v hd, le_sub_iff_add_le, add_assoc, ← m.charge_once]
      exact hz

/-- As in BooleanDP the list is stored in reverse processing order. -/
def pass : List V → Profile V
  | [] => fun _ t z => t = 0 ∧ c ≤ z
  | v :: vs => step w m vs.toFinset v (pass vs)

theorem invariant (vs : List V) (nd : vs.Nodup) :
    pass w m c vs = table w m c vs.toFinset := by
  induction vs with
  | nil =>
    have zero (x : Bits V) : m.charged ∅ x = 0 := by
      refine sum_eq_zero fun i hi => ?_
      obtain ⟨hi, hi'⟩ := mem_filter.mp hi
      obtain ⟨u, hu⟩ := m.nonempty i hi
      exact (notMem_empty _ (hi' hu)).elim
    funext a t z
    simp [pass, table, profile, total, zero, Agree, frontier, eq_comm]
  | cons v vs ih =>
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp nd
    rw [pass, ih nd, recurrence _ _ _ _ (by simpa using fresh : v ∉ vs.toFinset),
      List.toFinset_cons]

/-- Apply the resource interval only after completing the order. -/
theorem terminal (vs : List V) (nd : vs.Nodup) (all : vs.toFinset = univ)
    (L U z : ℤ) (a : Bits V) :
    (∃ t, L ≤ t ∧ t ≤ U ∧ pass w m c vs a t z) ↔
      ∃ x, L ≤ total w univ x ∧ total w univ x ≤ U ∧ c + m.objective x ≤ z := by
  have full : m.charged univ = m.objective := by
    funext x
    simp [Model.charged, Model.objective]
  rw [invariant _ _ _ vs nd, all, table, full]
  constructor
  · rintro ⟨t, hl, hu, x, _, rfl, hz⟩
    exact ⟨x, hl, hu, hz⟩
  · rintro ⟨x, hl, hu, hz⟩
    exact ⟨_, hl, hu, x, by simp [Agree, frontier], rfl, hz⟩

end Natural

section Tree

omit [Fintype V]

/-- In the filled graph the later neighbors of h form a clique. Its first
remaining neighbor v is therefore adjacent to every other one when v leaves. -/
theorem parent_bag (sep : V → Finset V) (rank : V → ℕ) (inj : Function.Injective rank)
    (clique : ∀ h, ∀ v ∈ sep h, ∀ u ∈ sep h, rank v < rank u → u ∈ sep v)
    {v h : V} (hv : v ∈ sep h) (first : ∀ u ∈ sep h, rank v ≤ rank u) :
    sep h ⊆ insert v (sep v) := by
  intro u hu
  rcases (first u hu).eq_or_lt with he | hl
  · exact mem_insert.mpr (.inl (inj he.symm))
  · exact mem_insert_of_mem (clique h v hv u hu hl)

def Depends (bag : Finset V) (f : Cost V) :=
  ∀ x y, Agree bag x y → f x = f y

/-- Signed convolution of profiles conditioned on the same assignment. Each
profile consults just its own separator. The two thresholds sum to z. -/
def convolve (p q : Profile V) : Profile V :=
  fun a t z => ∃ r b, p a r b ∧ q a (t - r) (z - b)

/-- Split off one child. The parent bag may contain its own processed bit,
but never any of the child's processed bits. -/
theorem convolution {s child bag sep : Finset V} {f g : Cost V}
    (dis : Disjoint s child) (free : Disjoint bag child) (sub : sep ⊆ bag)
    (hf : Depends (s ∪ bag) f) (hg : Depends (child ∪ sep) g) :
    convolve (profile w s bag f) (profile w child sep g) =
      profile w (s ∪ child) bag (fun x => f x + g x) := by
  funext a t z
  apply propext
  constructor
  · rintro ⟨r, b, ⟨x, hx, ht, hz⟩, y, hy, hu, hc⟩
    let u := Model.join child y x
    have old : Agree (s ∪ bag) u x := by
      intro i hi
      have hn : i ∉ child := by
        rcases mem_union.mp hi with h | h
        · exact disjoint_left.mp dis h
        · exact disjoint_left.mp free h
      simp [u, Model.join, hn]
    have new : Agree (child ∪ sep) u y := by
      intro i hi
      rcases mem_union.mp hi with h | h
      · simp [u, Model.join, h]
      · exact (old i (mem_union_right _ (sub h))).trans ((hx i (sub h)).trans (hy i h).symm)
    have left : total w s u = r :=
      (total_congr w s (x := u) (y := x) fun i hi => old i (mem_union_left _ hi)).trans ht
    have right : total w child u = t - r :=
      (total_congr w child (x := u) (y := y) fun i hi => new i (mem_union_left _ hi)).trans hu
    refine ⟨u, fun i hi => (old i (mem_union_right _ hi)).trans (hx i hi), ?_, ?_⟩
    · rw [total, sum_union dis]
      change total w s u + total w child u = _
      omega
    · change f u + g u ≤ z
      rw [hf u x old, hg u y new]
      omega
  · rintro ⟨x, hx, ht, hz⟩
    rw [total, sum_union dis] at ht
    change total w s x + total w child x = t at ht
    change f x + g x ≤ z at hz
    refine ⟨total w s x, f x, ⟨x, hx, rfl, le_rfl⟩, x, fun i hi => hx i (sub hi), ?_, ?_⟩ <;>
      omega

def forget (v : V) (p : Profile V) : Profile V :=
  fun a t z => ∃ b, p (Function.update a v b) t z

theorem minimize_bit (s sep : Finset V) (v : V) (fresh : v ∉ sep) (f : Cost V) :
    forget v (profile w s (insert v sep) f) = profile w s sep f := by
  funext a t z
  apply propext
  constructor
  · rintro ⟨b, x, hx, ht, hz⟩
    refine ⟨x, fun i hi => ?_, ht, hz⟩
    have ne : i ≠ v := fun e => fresh (e ▸ hi)
    simpa [ne] using hx i (mem_insert_of_mem hi)
  · rintro ⟨x, hx, ht, hz⟩
    refine ⟨x v, x, fun i hi => ?_, ht, hz⟩
    rcases mem_insert.mp hi with rfl | h
    · simp
    · have ne : i ≠ v := fun e => fresh (e ▸ h)
      simp [ne, hx i h]

/-- A tree computation carries its processed set, separator, objective and
message. An atom owns the local terms of a vertex. Attach children one at
a time, then minimize the vertex's bit. The virtual root owns only the
constant and combines all connected components. -/
inductive Tree : Finset V → Finset V → Cost V → Profile V → Prop
  | root (c : ℤ) : Tree ∅ ∅ (fun _ => c) (fun _ t z => t = 0 ∧ c ≤ z)
  | atom (v : V) (sep : Finset V) (f : Cost V) (localCost : Depends (insert v sep) f) :
      Tree {v} (insert v sep) f (fun a t z => t = contribution w v a ∧ f a ≤ z)
  | attach {s child bag sep f g p q} (left : Tree s bag f p) (right : Tree child sep g q)
      (dis : Disjoint s child) (free : Disjoint bag child) (sub : sep ⊆ bag) :
      Tree (s ∪ child) bag (fun x => f x + g x) (convolve p q)
  | eliminate {s sep v f p} (prev : Tree s (insert v sep) f p)
      (processed : v ∈ s) (fresh : v ∉ sep) :
      Tree s sep f (forget v p)

/-- Every intermediate convolution and every subtree message is exact. -/
theorem tree_recurrence {s bag : Finset V} {f : Cost V} {p : Profile V}
    (h : Tree w s bag f p) : Depends (s ∪ bag) f ∧ p = profile w s bag f := by
  induction h with
  | root c =>
    refine ⟨fun _ _ _ => rfl, ?_⟩
    funext a t z
    simp [profile, total, Agree, eq_comm]
  | atom v sep f loc =>
    refine ⟨fun x y h => loc x y fun i hi => h i (mem_union_right _ hi), ?_⟩
    funext a t z
    apply propext
    constructor
    · rintro ⟨rfl, hz⟩
      exact ⟨a, fun _ _ => rfl, by simp [total], hz⟩
    · rintro ⟨x, hx, ht, hz⟩
      rw [loc x a hx] at hz
      simp only [total, sum_singleton, contribution, hx v (mem_insert_self ..)] at ht
      exact ⟨ht.symm, hz⟩
  | @attach s child bag sep f g p q left right dis free sub ih ig =>
    refine ⟨?_, ?_⟩
    · intro x y h
      refine congrArg₂ (· + ·) (ih.1 x y ?_) (ig.1 x y ?_) <;> intro i hi <;> apply h
      · rcases mem_union.mp hi with a | b
        · exact mem_union_left _ (mem_union_left _ a)
        · exact mem_union_right _ b
      · rcases mem_union.mp hi with a | b
        · exact mem_union_left _ (mem_union_right _ a)
        · exact mem_union_right _ (sub b)
    · rw [ih.2, ig.2, convolution w dis free sub ih.1 ig.1]
  | @eliminate s sep v f p prev processed fresh ih =>
    refine ⟨?_, ?_⟩
    · intro x y h
      apply ih.1
      intro i hi
      apply h
      rcases mem_union.mp hi with hs | hi
      · exact mem_union_left _ hs
      rcases mem_insert.mp hi with rfl | hi
      · exact mem_union_left _ processed
      · exact mem_union_right _ hi
    · rw [ih.2, minimize_bit _ _ _ _ fresh]

end Tree

theorem tree_terminal {f : Cost V} {p : Profile V} (h : Tree w univ ∅ f p)
    (L U z : ℤ) (a : Bits V) :
    (∃ t, L ≤ t ∧ t ≤ U ∧ p a t z) ↔
      ∃ x, L ≤ total w univ x ∧ total w univ x ≤ U ∧ f x ≤ z := by
  rw [(tree_recurrence w h).2]
  constructor
  · rintro ⟨t, hl, hu, x, _, rfl, hz⟩
    exact ⟨x, hl, hu, hz⟩
  · rintro ⟨x, hl, hu, hz⟩
    exact ⟨_, hl, hu, x, by simp [Agree], rfl, hz⟩

omit [DecidableEq V] in
/-- For either terminal theorem, the least successful threshold is exactly
the optimum and has an attaining assignment. If the row is infeasible
neither side has a minimum. -/
theorem optimum (f : Cost V) (L U : ℤ) (success : ℤ → Prop)
    (exactRow : ∀ z, success z ↔
      ∃ x, L ≤ total w univ x ∧ total w univ x ≤ U ∧ f x ≤ z) (b : ℤ) :
    IsLeast {z | success z} b ↔
      IsLeast {z | ∃ x, L ≤ total w univ x ∧ total w univ x ≤ U ∧ f x = z} b := by
  constructor
  · intro h
    obtain ⟨x, hl, hu, hz⟩ := (exactRow b).mp h.1
    have hb : b ≤ f x := h.2 ((exactRow (f x)).mpr ⟨x, hl, hu, le_rfl⟩)
    refine ⟨⟨x, hl, hu, le_antisymm hz hb⟩, ?_⟩
    rintro _ ⟨y, l, u, rfl⟩
    exact h.2 ((exactRow (f y)).mpr ⟨y, l, u, le_rfl⟩)
  · intro h
    obtain ⟨x, hl, hu, hx⟩ := h.1
    refine ⟨(exactRow b).mpr ⟨x, hl, hu, hx.le⟩, ?_⟩
    intro z hz
    obtain ⟨y, l, u, hy⟩ := (exactRow z).mp hz
    exact le_trans (h.2 ⟨y, l, u, rfl⟩) hy

/-- If the minimizing carrier is inside its variable bounds, projecting onto
the appropriate finite row endpoint gives the exact minimum. The other side
of the row may be infinite. -/
theorem carrier {K X : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (feasible : X → Prop) (p : X → K) (row domain : Set K) (a c k s : K)
    (ha : a ≠ 0) (hc : c ≠ 0) (hs : s ∈ row)
    (lo : 0 < c / a → ∀ t ∈ row, s ≤ t) (hi : c / a < 0 → ∀ t ∈ row, t ≤ s)
    {x : X} (hx : feasible x) (valid : (s - p x) / a ∈ domain)
    (minimum : ∀ y, feasible y → c * ((s - p x) / a) ≤ c * ((s - p y) / a)) :
    IsLeast {b | ∃ y z, feasible y ∧ z ∈ domain ∧ a * z + p y ∈ row ∧ k + c * z = b}
      (k + c * ((s - p x) / a)) := by
  have endpoint (y) := FiniteImages.carrier row a c (p y) s ha hc hs lo hi
  refine ⟨⟨x, _, hx, valid, (endpoint x).1, rfl⟩, ?_⟩
  rintro _ ⟨y, z, hy, _, hr, rfl⟩
  apply add_le_add_right
  apply le_trans (minimum y hy)
  by_cases e : z = (s - p y) / a
  · exact le_of_eq (congrArg (c * ·) e.symm)
  exact ((endpoint y).2 z hr e).le

end Minlp.CountFrontier
