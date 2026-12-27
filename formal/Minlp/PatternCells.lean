module

public import Mathlib.Algebra.BigOperators.Group.List.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Floor.Div
public import Mathlib.Algebra.Order.Ring.Rat
public import Mathlib.Basic.Finite.Prod
public import Mathlib.Data.List.Sort
public import Mathlib.Data.Set.Finite.Lemmas
public import Mathlib.Order.Bounds.Defs

@[expose] public section

/-!
# Interchangeable integer patterns

See `report/topics/trim-loss-cells/method.tex`, "Objective cells". A decoded plan lists
one column per slot, including a legal pattern in every closed slot. The type `P` is
the common set of legal patterns. No assumption of distinct patterns is made.

The reduction uses arbitrary rational fees of either sign. The non-fee part of
the objective may be any function of the total multiplicity, including c₀ + αR.
Only the frontier and capacity bounds need that function to be nondecreasing.

`Model.cells` gives equality of optimal values and `Model.optimum` proves attainment.
`Model.search` proves completeness of a finite search with the excess, roll,
material, pattern support and optional knife tests. It assumes a complete list
of legal patterns. The results concern exact arithmetic after decoding.
-/

namespace Minlp.PatternCells

structure Slot where
  cap : ℕ
  fee : ℚ

structure Column (P : Type*) where
  runs : ℕ
  pattern : P

variable {P I : Type*}

def Compatible (slots : List Slot) : Prop :=
  slots.Pairwise (fun s t => t.cap ≤ s.cap ∧ s.fee ≤ t.fee)

def active (plan : List (Column P)) :=
  plan.filter fun x => 0 < x.runs

def rolls (xs : List (Column P)) := (xs.map Column.runs).sum

/-- Every slot has a column, possibly with zero runs. -/
def Fits (slots : List Slot) (plan : List (Column P)) :=
  List.Forall₂ (fun s x => x.runs ≤ s.cap) slots plan

/-- Match the columns to a prefix. Any unused slots will be closed. -/
def FitsPrefix : List Slot → List (Column P) → Prop
  | _, [] => True
  | [], _ :: _ => False
  | s :: ss, x :: xs => x.runs ≤ s.cap ∧ FitsPrefix ss xs

def paid : List Slot → List (Column P) → ℚ
  | s :: ss, x :: xs => if 0 < x.runs then s.fee + paid ss xs else paid ss xs
  | _, _ => 0

def prefixFee (slots : List Slot) (k : ℕ) : ℚ :=
  ((slots.take k).map Slot.fee).sum

def earlier (x y : Column P) := y.runs ≤ x.runs

instance : DecidableRel (earlier (P := P)) := fun _ _ => Nat.decLe _ _
instance : Std.Total (earlier (P := P)) := ⟨fun x y => le_total y.runs x.runs⟩
instance : IsTrans (Column P) earlier := ⟨fun _ _ _ h g => le_trans g h⟩

variable {s : Slot} {ss : List Slot} {xs plan : List (Column P)}

/-- An idle slot can be placed at the end. Moving the entire prefix one
slot earlier can only relax caps and decrease charges. -/
private theorem moveEarlier (hs : Compatible (s :: ss)) (hx : FitsPrefix ss xs) :
    FitsPrefix (s :: ss) xs ∧ prefixFee (s :: ss) xs.length ≤ prefixFee ss xs.length := by
  induction xs generalizing s ss with
  | nil => simp [FitsPrefix, prefixFee]
  | cons x xs ih =>
    cases ss with
    | nil => contradiction
    | cons t ts =>
      obtain ⟨hhead, htail⟩ := List.pairwise_cons.mp hs
      obtain ⟨hc, hf⟩ := hhead t List.mem_cons_self
      obtain ⟨hfit, hprice⟩ := ih htail hx.2
      refine ⟨⟨le_trans hx.1 hc, hfit⟩, ?_⟩
      simpa [prefixFee] using add_le_add hf hprice

/-- When the first column belongs later, its larger successor can take
the first slot. The displaced column fits the successor's slot. -/
private theorem insert_fits {x : Column P} (hs : Compatible (s :: ss))
    (hx : x.runs ≤ s.cap) (ht : FitsPrefix ss xs) :
    FitsPrefix (s :: ss) (xs.orderedInsert earlier x) := by
  induction xs generalizing s ss with
  | nil => simp [List.orderedInsert_nil, FitsPrefix, hx]
  | cons y ys ih =>
    rw [List.orderedInsert_cons]
    split
    · exact ⟨hx, ht⟩
    · next h =>
      cases ss with
      | nil => contradiction
      | cons t ts =>
        obtain ⟨hhead, htail⟩ := List.pairwise_cons.mp hs
        have ht' := le_trans (le_of_not_ge (show ¬ y.runs ≤ x.runs from h)) ht.1
        exact ⟨le_trans ht.1 (hhead t List.mem_cons_self).1, ih htail ht' ht.2⟩

/-- The sorted active columns always fit the first slots and incur at
most the original fees. The two inequalities use the same slot order. -/
theorem reassign (hs : Compatible ss) (hp : Fits ss plan) :
    FitsPrefix ss ((active plan).insertionSort earlier) ∧
    prefixFee ss (active plan).length ≤ paid ss plan := by
  unfold Fits at hp
  induction hp with
  | nil => simp [FitsPrefix, prefixFee, active, paid]
  | @cons s x ss xs hcap _ ih =>
    obtain ⟨ht, hf⟩ := ih (List.pairwise_cons.mp hs).2
    by_cases h : 0 < x.runs
    · have he : active (x :: xs) = x :: active xs := by simp [active, h]
      rw [he, List.insertionSort_cons]
      refine ⟨insert_fits hs hcap ht, ?_⟩
      simpa [prefixFee, paid, h] using add_le_add_right hf s.fee
    · have he : active (x :: xs) = active xs := by simp [active, h]
      rw [he]
      obtain ⟨hfit, hprice⟩ := moveEarlier hs ht
      rw [List.length_insertionSort] at hprice
      exact ⟨hfit, by simpa [paid, h] using le_trans hprice hf⟩

/-- Filler can be any member of the legal pattern type. -/
def fill (filler : P) (slots : List Slot) (xs : List (Column P)) :=
  xs ++ List.replicate (slots.length - xs.length) (Column.mk 0 filler)

theorem fill_prefix (filler : P) (hf : FitsPrefix ss xs)
    (hp : ∀ x ∈ xs, 0 < x.runs) :
    Fits ss (fill filler ss xs) ∧ active (fill filler ss xs) = xs ∧
      paid ss (fill filler ss xs) = prefixFee ss xs.length := by
  induction ss generalizing xs with
  | nil =>
    cases xs with
    | nil => simp [Fits, fill, active, paid, prefixFee]
    | cons => contradiction
  | cons s ss ih =>
    cases xs with
    | nil =>
      obtain ⟨ha, hb, hc⟩ := ih (xs := []) (by simp [FitsPrefix]) (by simp)
      have eq : fill filler (s :: ss) [] = ⟨0, filler⟩ :: fill filler ss [] := by
        simp [fill, List.replicate_succ]
      rw [eq]
      refine ⟨.cons (Nat.zero_le _) ha, ?_, ?_⟩
      · simpa [active] using hb
      · simpa [paid, prefixFee] using hc
    | cons x xs =>
      obtain ⟨ha, hb, hc⟩ := ih hf.2 fun y hy => hp y (List.mem_cons_of_mem _ hy)
      have hx := hp x List.mem_cons_self
      have eq : fill filler (s :: ss) (x :: xs) = x :: fill filler ss xs := by
        simp [fill]
      rw [eq]
      refine ⟨.cons hf.1 ha, ?_, ?_⟩
      · simp [active] at hb
        simp [active, hx, hb]
      · simp [paid, hx, hc, prefixFee]

private theorem fits_congr {ys : List (Column P)} (hf : FitsPrefix ss xs)
    (h : xs.map Column.runs = ys.map Column.runs) : FitsPrefix ss ys := by
  induction xs generalizing ys ss with
  | nil => cases ys <;> simp_all [FitsPrefix]
  | cons x xs ih =>
    cases ys with
    | nil => simp at h
    | cons y ys =>
      cases ss with
      | nil => contradiction
      | cons s ss =>
        obtain ⟨he, ht⟩ := List.cons.inj h
        exact ⟨le_trans (le_of_eq he.symm) hf.1, ih hf.2 ht⟩

private theorem fits_perm {ys : List (Column P)} (hf : FitsPrefix ss xs)
    (hx : xs.Pairwise earlier) (hy : ys.Pairwise earlier) (hp : xs.Perm ys) :
    FitsPrefix ss ys := by
  apply fits_congr hf
  apply List.Perm.eq_of_pairwise' (r := (· ≥ ·)) _ _ (hp.map Column.runs)
  · exact List.pairwise_map.mpr hx
  · exact List.pairwise_map.mpr hy

/-- A sorted multiset can be assigned in some order precisely when it fits
the prefix in the stated order. Equally long runs may have different patterns. -/
theorem caps_iff [Nonempty P] (hs : Compatible ss) (hsort : xs.Pairwise earlier)
    (hp : ∀ x ∈ xs, 0 < x.runs) :
    (∃ plan, Fits ss plan ∧ (active plan).Perm xs) ↔ FitsPrefix ss xs := by
  constructor
  · rintro ⟨plan, hfit, hperm⟩
    have perm := (List.perm_insertionSort earlier (active plan)).trans hperm
    exact fits_perm (reassign hs hfit).1 (List.pairwise_insertionSort earlier _) hsort perm
  · intro hfit
    obtain ⟨filler⟩ := ‹Nonempty P›
    obtain ⟨ha, hb, _⟩ := fill_prefix filler hfit hp
    exact ⟨_, ha, List.Perm.of_eq hb⟩

/-- A zero-run column contributes nothing, even when the filler pattern
itself has positive content. -/
private theorem sum_active (w : Column P → ℕ) (hz : ∀ x, x.runs = 0 → w x = 0)
    (xs : List (Column P)) : ((active xs).map w).sum = (xs.map w).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    unfold active at *
    by_cases h : 0 < x.runs
    · simp [h, ih]
    · simp [h, hz x (Nat.eq_zero_of_not_pos h), ih]

structure Model (P I : Type*) where
  slots : List Slot
  pieces : P → I → ℕ
  demand : I → ℕ
  rollCost : ℕ → ℚ

namespace Model

variable (M : Model P I)

def output (xs : List (Column P)) (i : I) :=
  (xs.map fun x => x.runs * M.pieces x.pattern i).sum

def Covers (xs : List (Column P)) := ∀ i, M.demand i ≤ M.output xs i

def Feasible (plan : List (Column P)) := Fits M.slots plan ∧ M.Covers plan

def cost (plan : List (Column P)) := M.rollCost (rolls plan) + paid M.slots plan

def Cell (r k : ℕ) : Prop :=
  ∃ xs : List (Column P), xs.Pairwise earlier ∧ (∀ x ∈ xs, 0 < x.runs) ∧
    FitsPrefix M.slots xs ∧ M.Covers xs ∧ rolls xs = r ∧ xs.length = k

def cellCost (r k : ℕ) := M.rollCost r + prefixFee M.slots k

private theorem sameProduction (hp : (active plan).Perm xs) :
    rolls plan = rolls xs ∧ (M.Covers plan ↔ M.Covers xs) := by
  constructor
  · exact (sum_active Column.runs (fun _ h => h) plan).symm.trans (hp.map _).sum_eq
  · unfold Covers
    apply forall_congr'
    intro i
    let w := fun x : Column P => x.runs * M.pieces x.pattern i
    have h : (plan.map w).sum = (xs.map w).sum :=
      (sum_active w (by intro x hx; simp [w, hx]) plan).symm.trans (hp.map w).sum_eq
    exact iff_of_eq (congrArg (fun n => M.demand i ≤ n) h)

/-- Every decoded plan has a feasible cell of no greater cost. -/
theorem project (hs : Compatible M.slots) (hp : M.Feasible plan) :
    M.Cell (rolls plan) (active plan).length ∧
    M.cellCost (rolls plan) (active plan).length ≤ M.cost plan := by
  obtain ⟨hfit, hfee⟩ := reassign hs hp.1
  have perm := (List.perm_insertionSort earlier (active plan)).symm
  obtain ⟨hr, hc⟩ := M.sameProduction perm
  refine ⟨⟨_, List.pairwise_insertionSort earlier _, ?_, hfit, hc.mp hp.2,
    hr.symm, perm.length_eq.symm⟩, add_le_add_right hfee _⟩
  intro x hx
  exact of_decide_eq_true (List.mem_filter.mp (perm.mem_iff.mpr hx)).2

/-- The sorted prefix attains the cell price, with a legal pattern in
every unused slot. This direction requires no ordering of the slot data. -/
theorem lift [Nonempty P] {r k : ℕ} (hc : M.Cell r k) :
    ∃ plan, M.Feasible plan ∧ rolls plan = r ∧ (active plan).length = k ∧
      M.cost plan = M.cellCost r k := by
  obtain ⟨xs, _, hp, hfit, hcov, rfl, rfl⟩ := hc
  obtain ⟨filler⟩ := ‹Nonempty P›
  obtain ⟨ha, hb, hc⟩ := fill_prefix filler hfit hp
  obtain ⟨hr, he⟩ := M.sameProduction (List.Perm.of_eq hb)
  refine ⟨_, ⟨ha, he.mpr hcov⟩, hr, congrArg List.length hb, ?_⟩
  rw [cost, hr, hc, cellCost]

def planValues : Set ℚ := {z | ∃ plan, M.Feasible plan ∧ M.cost plan = z}
def cellValues : Set ℚ := {z | ∃ r k, M.Cell r k ∧ M.cellCost r k = z}

/-- A lower bound remains valid after rejecting any collection of impossible
cells. The retained set may contain infeasible cells. -/
theorem retained_bound (hs : Compatible M.slots) (keep : ℕ → ℕ → Prop)
    (safe : ∀ r k, M.Cell r k → keep r k)
    {z : ℚ} (bound : ∀ r k, keep r k → z ≤ M.cellCost r k) :
    ∀ w ∈ M.planValues, z ≤ w := by
  rintro _ ⟨p, hp, rfl⟩
  obtain ⟨hc, h⟩ := M.project hs hp
  exact le_trans (bound _ _ (safe _ _ hc)) h

/-- The two sets of objective values have exactly the same minimum.
An arbitrary plan need not realize its cell price. -/
theorem cells [Nonempty P] (hs : Compatible M.slots) (z : ℚ) :
    IsLeast M.planValues z ↔ IsLeast M.cellValues z := by
  have sub : M.cellValues ⊆ M.planValues := by
    rintro _ ⟨_, _, hc, rfl⟩
    obtain ⟨p, hp, _, _, he⟩ := M.lift hc
    exact ⟨p, hp, he⟩
  constructor
  · rintro ⟨⟨p, hp, rfl⟩, hb⟩
    obtain ⟨hc, h⟩ := M.project hs hp
    have hm : M.cellCost (rolls p) (active p).length ∈ M.cellValues := ⟨_, _, hc, rfl⟩
    exact ⟨⟨_, _, hc, le_antisymm h (hb (sub hm))⟩, fun _ hw => hb (sub hw)⟩
  · rintro ⟨hm, hb⟩
    have h := M.retained_bound hs M.Cell (fun _ _ h => h) (z := z)
      (fun r k hc => hb (show M.cellCost r k ∈ M.cellValues from ⟨_, _, hc, rfl⟩))
    exact ⟨sub hm, fun _ hw => h _ hw⟩

/-- One frontier entry per possible count suffices when roll cost is monotone.
The entry for a count must be no later than its first feasible cell. -/
theorem frontier_bound (hs : Compatible M.slots) (hm : Monotone M.rollCost)
    (front : ℕ → ℕ → Prop)
    (safe : ∀ r k, M.Cell r k → ∃ t ≤ r, front t k)
    {z : ℚ} (hb : ∀ t k, front t k → z ≤ M.cellCost t k) :
    ∀ w ∈ M.planValues, z ≤ w := by
  apply M.retained_bound hs M.Cell (fun _ _ h => h)
  intro r k hc
  obtain ⟨t, ht, hfront⟩ := safe _ _ hc
  exact le_trans (hb _ _ hfront) (add_le_add_left (hm ht) _)

private theorem candidate_bounds (hf : FitsPrefix ss xs) (hp : ∀ x ∈ xs, 0 < x.runs) :
    xs.length ≤ ss.length ∧ xs.length ≤ rolls xs ∧
      rolls xs ≤ ((ss.take xs.length).map Slot.cap).sum ∧
      rolls xs ≤ (ss.map Slot.cap).sum := by
  induction xs generalizing ss with
  | nil => simp [rolls]
  | cons x xs ih =>
    cases ss with
    | nil => contradiction
    | cons s ss =>
      obtain ⟨h₁, h₂, h₃, h₄⟩ := ih hf.2 (fun y hy => hp y (List.mem_cons_of_mem _ hy))
      have h := hp x List.mem_cons_self
      have he : rolls (x :: xs) = x.runs + rolls xs := by simp [rolls]
      simp only [he, List.length_cons, List.take_succ_cons, List.map_cons, List.sum_cons]
      exact ⟨Nat.succ_le_succ h₁, by omega, Nat.add_le_add hf.1 h₃, Nat.add_le_add hf.1 h₄⟩

/-- Deleting the empty cell requires at least one strictly positive demand. -/
theorem candidates (hd : ∃ i, 0 < M.demand i) {r k : ℕ} (hc : M.Cell r k) :
    1 ≤ k ∧ k ≤ M.slots.length ∧ k ≤ r ∧
      r ≤ ((M.slots.take k).map Slot.cap).sum := by
  obtain ⟨xs, _, hp, hf, hd', rfl, rfl⟩ := hc
  obtain ⟨hl, hr, hb, _⟩ := candidate_bounds hf hp
  refine ⟨?_, hl, hr, hb⟩
  cases xs with
  | cons => simp
  | nil =>
    obtain ⟨i, hi⟩ := hd
    have h := hd' i
    simp [output] at h
    omega

/-- A feasible model has an attained optimum even if the pattern type is infinite. -/
theorem optimum [Nonempty P] (hs : Compatible M.slots) (hp : M.Feasible plan) :
    ∃ z, IsLeast M.planValues z ∧ IsLeast M.cellValues z := by
  have fin : M.cellValues.Finite := by
    apply (Set.Finite.image2 M.cellCost (Set.finite_le_nat (M.slots.map Slot.cap).sum)
      (Set.finite_le_nat M.slots.length)).subset
    rintro z ⟨r, k, ⟨xs, _, hpos, hf, _, rfl, rfl⟩, rfl⟩
    obtain ⟨hl, _, _, hr⟩ := candidate_bounds hf hpos
    exact ⟨_, hr, _, hl, rfl⟩
  have ne : M.cellValues.Nonempty :=
    ⟨_, _, _, (M.project hs hp).1, rfl⟩
  obtain ⟨z, hz, hmin⟩ := Set.exists_min_image M.cellValues id fin ne
  have least : IsLeast M.cellValues z := ⟨hz, fun _ hw => hmin _ hw⟩
  exact ⟨z,(M.cells hs z).mpr least, least⟩

/-! ## Tests for a partial choice of columns -/

def residual (xs : List (Column P)) (i : I) := M.demand i - M.output xs i

def firstCap : List Slot → ℕ
  | [] => 0
  | s :: _ => s.cap

def previous (pre : List (Column P)) :=
  if h : pre = [] then firstCap M.slots else (pre.getLast h).runs

def runLimit (pre : List (Column P)) :=
  min (M.previous pre) (firstCap (M.slots.drop pre.length))

private theorem drop_fits {pre : List (Column P)} (h : FitsPrefix ss (pre ++ xs)) :
    FitsPrefix (ss.drop pre.length) xs := by
  induction pre generalizing ss with
  | nil => simpa using h
  | cons x pre ih =>
    cases ss with
    | nil => contradiction
    | cons s ss => exact ih h.2

private theorem run_bound {a : ℕ} (h : FitsPrefix ss xs) (hc : ∀ s ∈ ss, s.cap ≤ a) :
    ∀ x ∈ xs, x.runs ≤ a := by
  induction xs generalizing ss with
  | nil => simp
  | cons x xs ih =>
    cases ss with
    | nil => contradiction
    | cons s ss =>
      exact List.forall_mem_cons.mpr ⟨le_trans h.1 (hc _ List.mem_cons_self),
        ih h.2 fun t ht => hc _ (List.mem_cons_of_mem _ ht)⟩

private theorem first_bound (h : FitsPrefix ss xs) (hc : Compatible ss) :
    ∀ x ∈ xs, x.runs ≤ firstCap ss := by
  apply run_bound h
  cases ss with
  | nil => simp
  | cons s ss =>
    exact List.forall_mem_cons.mpr ⟨le_rfl, fun t ht => ((List.pairwise_cons.mp hc).1 t ht).1⟩

private theorem suffix_bound {pre : List (Column P)} (hs : Compatible M.slots)
    (hf : FitsPrefix M.slots (pre ++ xs)) (ho : (pre ++ xs).Pairwise earlier) :
    ∀ x ∈ xs, x.runs ≤ M.runLimit pre := by
  intro x hx
  refine le_min ?_ (first_bound (drop_fits hf) (List.Pairwise.drop hs) _ hx)
  unfold previous
  split
  · exact first_bound hf hs _ (List.mem_append_right _ hx)
  · next h =>
    exact (List.pairwise_append.mp ho).2.2 _ (List.getLast_mem h) _ hx

private theorem upper_rolls {a : ℕ} (hf : FitsPrefix ss xs)
    (ha : ∀ x ∈ xs, x.runs ≤ a) :
    rolls xs ≤ ((ss.take xs.length).map fun s => min a s.cap).sum := by
  induction xs generalizing ss with
  | nil => simp [rolls]
  | cons x xs ih =>
    cases ss with
    | nil => contradiction
    | cons s ss =>
      have ht := ih hf.2 (fun y hy => ha _ (List.mem_cons_of_mem _ hy))
      simpa [rolls] using Nat.add_le_add (le_min (ha x List.mem_cons_self) hf.1) ht

variable [Fintype I]

def weight (w d : I → ℕ) := ∑ i, w i * d i

def Bounded (w : I → ℕ) (W : ℕ) := ∀ p, weight w (M.pieces p) ≤ W

private theorem weight_mono {d b : I → ℕ} (w : I → ℕ) (h : ∀ i, d i ≤ b i) :
    weight w d ≤ weight w b :=
  Finset.sum_le_sum (fun i _ => Nat.mul_le_mul_left _ (h i))

private theorem weight_add (w d b : I → ℕ) :
    weight w (fun i => d i + b i) = weight w d + weight w b := by
  simp [weight, mul_add, Finset.sum_add_distrib]

private theorem material {w : I → ℕ} {W : ℕ} (hw : M.Bounded w W) (xs : List (Column P)) :
    weight w (M.output xs) ≤ W * rolls xs := by
  induction xs with
  | nil => simp [weight, output, rolls]
  | cons x xs ih =>
    have e : M.output (x :: xs) =
        fun i => x.runs * M.pieces x.pattern i + M.output xs i := by ext; simp [output]
    have e' : weight w (fun i => x.runs * M.pieces x.pattern i) =
        weight w (M.pieces x.pattern) * x.runs := by
      unfold weight
      rw [Finset.sum_mul]
      exact Finset.sum_congr rfl (by intros; ac_rfl)
    rw [e, weight_add, e']
    simpa [rolls, mul_add] using Nat.add_le_add (Nat.mul_le_mul_right _ (hw x.pattern)) ih

/-- Count each pattern once to bound the support each demand requires. -/
private theorem support {a : ℕ} (ha : 0 < a) (h : ∀ x ∈ xs, x.runs ≤ a)
    {d : I → ℕ} (hd : ∀ i, d i ≤ M.output xs i)
    {w : I → ℕ} {W : ℕ} (hw : M.Bounded w W) :
    weight w (fun i => d i ⌈/⌉ a) ≤ W * xs.length := by
  let count := fun i => (xs.map fun x => M.pieces x.pattern i).sum
  have hle : ∀ i, d i ⌈/⌉ a ≤ count i := by
    intro i
    refine (ceilDiv_le_iff_le_mul ha).2 (le_trans (hd i) ?_)
    unfold count output
    clear hd
    induction xs with
    | nil => simp
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, mul_add]
      exact Nat.add_le_add (Nat.mul_le_mul_right _ (h x List.mem_cons_self))
        (ih fun y hy => h y (List.mem_cons_of_mem _ hy))
  apply le_trans (weight_mono w hle)
  unfold count
  clear hd hle
  induction xs with
  | nil => simp [weight]
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, weight_add, List.length_cons, mul_add, mul_one]
    rw [add_comm]
    exact Nat.add_le_add (ih fun y hy => h y (List.mem_cons_of_mem _ hy)) (hw x.pattern)

/-- The filter charges both waste and overproduction. -/
def excess (w : I → ℕ) (W : ℕ) (x : Column P) :=
  W * x.runs - weight w (fun i => min (x.runs * M.pieces x.pattern i) (M.demand i))

theorem excess_bound {w : I → ℕ} {W : ℕ} (hw : M.Bounded w W)
    (hc : M.Covers xs) {x : Column P} (hx : x ∈ xs) :
    M.excess w W x ≤ W * rolls xs - weight w M.demand := by
  obtain ⟨pre, post, rfl⟩ := List.mem_iff_append.mp hx
  let use := fun i => min (x.runs * M.pieces x.pattern i) (M.demand i)
  have hd : ∀ i, M.demand i ≤ use i + M.output (pre ++ post) i := by
    intro i
    have h := hc i
    simp only [output, use, List.map_append, List.sum_append, List.map_cons, List.sum_cons] at h ⊢
    omega
  have le := weight_mono w hd
  rw [weight_add] at le
  have hm := M.material hw (pre ++ post)
  have hr : rolls (pre ++ x :: post) = x.runs + rolls (pre ++ post) := by
    simp [rolls, add_left_comm]
  rw [hr, mul_add]
  change W * x.runs - weight w use ≤ _
  omega

/-- The tests on a nonterminal prefix. A missing knife limit contributes
no condition. Subtractions on natural numbers truncate at zero. -/
def Passes (w : I → ℕ) (W : ℕ) (knife : Option ℕ) (r k : ℕ)
    (pre : List (Column P)) : Prop :=
  let left := k - pre.length
  let need := r - rolls pre
  let avail := (M.slots.drop pre.length).take left
  let singles := fun i => M.residual pre i ⌈/⌉ M.runLimit pre
  left ≤ need ∧ need ≤ (avail.map fun s => min (M.previous pre) s.cap).sum ∧
  weight w (M.residual pre) ≤ W * need ∧ weight w singles ≤ W * left ∧
    ∀ q ∈ knife, (∑ i, singles i) ≤ q * left

/-- Each proper prefix of a feasible sorted list passes the residual tests. -/
theorem prefix_tests {w : I → ℕ} {W : ℕ} {knife : Option ℕ}
    (hs : Compatible M.slots) (hw : M.Bounded w W)
    (hq : ∀ q ∈ knife, M.Bounded (fun _ => 1) q)
    {pre : List (Column P)} (hne : xs ≠ [])
    (ho : (pre ++ xs).Pairwise earlier) (hp : ∀ x ∈ pre ++ xs, 0 < x.runs)
    (hf : FitsPrefix M.slots (pre ++ xs)) (hc : M.Covers (pre ++ xs)) :
    M.Passes w W knife (rolls (pre ++ xs)) (pre ++ xs).length pre := by
  have hsuf := drop_fits hf
  have hp' : ∀ x ∈ xs, 0 < x.runs := fun x hx => hp x (List.mem_append_right _ hx)
  have ha := M.suffix_bound hs hf ho
  have ha' : 0 < M.runLimit pre :=
    lt_of_lt_of_le (hp' _ (List.getLast_mem hne)) (ha _ (List.getLast_mem hne))
  have hd : ∀ i, M.residual pre i ≤ M.output xs i := by
    intro i
    have h := hc i
    simp only [residual, output, List.map_append, List.sum_append] at h ⊢
    omega
  have hr : rolls (pre ++ xs) = rolls pre + rolls xs := by simp [rolls]
  simp only [Passes, hr, List.length_append, Nat.add_sub_cancel_left]
  refine ⟨(candidate_bounds hsuf hp').2.1, upper_rolls hsuf ?_,
    le_trans (weight_mono w hd) (M.material hw xs), M.support ha' ha hd hw, ?_⟩
  · exact fun x hx => le_trans (ha x hx) (min_le_left _ _)
  · intro q hq'
    simpa [weight] using M.support ha' ha hd (hq q hq')

/-- The smallest roll count passing the aggregate width and activation tests
for a fixed number of active slots. -/
def minRolls (w : I → ℕ) (W k : ℕ) :=
  max k (weight w M.demand ⌈/⌉ W)

/-- The capacity floor need only price one cell for each surviving count.
A larger count can be cheaper because slot fees may be negative. -/
def Survives (w : I → ℕ) (W : ℕ) (knife : Option ℕ) (k : ℕ) : Prop :=
  let needs := fun i => M.demand i ⌈/⌉ firstCap M.slots
  1 ≤ k ∧ k ≤ M.slots.length ∧
  weight w needs ⌈/⌉ W ≤ k ∧ (∀ q ∈ knife, (∑ i, needs i) ⌈/⌉ q ≤ k) ∧
  M.minRolls w W k ≤ ((M.slots.take k).map Slot.cap).sum

theorem capacity_floor {w : I → ℕ} {W : ℕ} {knife : Option ℕ}
    (hs : Compatible M.slots) (hm : Monotone M.rollCost)
    (hd : ∃ i, 0 < M.demand i) (hw : M.Bounded w W) (hW : 0 < W)
    (hq : ∀ q ∈ knife, M.Bounded (fun _ => 1) q ∧ 0 < q)
    {z : ℚ} (bound : ∀ k, M.Survives w W knife k → z ≤ M.cellCost (M.minRolls w W k) k) :
    ∀ v ∈ M.planValues, z ≤ v := by
  apply M.frontier_bound hs hm (fun t k => t = M.minRolls w W k ∧ M.Survives w W knife k)
  · intro r k cell
    obtain ⟨hk, hj, hkr, hu⟩ := M.candidates hd cell
    obtain ⟨xs, ho, hp, hf, hc, rfl, rfl⟩ := cell
    have ne : xs ≠ [] := by intro h; simp [h] at hk
    have test := M.prefix_tests (knife := knife) hs hw (fun q h => (hq q h).1)
      (pre := []) ne ho hp hf hc
    simp only [Passes, List.nil_append, List.length_nil, Nat.sub_zero, List.drop_zero,
      runLimit, previous, dite_eq_left, min_self,
      show M.residual [] = M.demand by ext; simp [residual, output]] at test
    obtain ⟨_, _, hmat, hwidth, hknife⟩ := test
    have hr : M.minRolls w W xs.length ≤ rolls xs :=
      max_le hkr ((ceilDiv_le_iff_le_mul hW).2 (by simpa [rolls] using hmat))
    refine ⟨_, hr, rfl, hk, hj,(ceilDiv_le_iff_le_mul hW).2 hwidth, ?_, le_trans hr hu⟩
    exact fun q h => (ceilDiv_le_iff_le_mul (hq q h).2).2 (hknife q h)
  · rintro _ k ⟨rfl, hk⟩
    exact bound k hk

/-! ## Exhaustion of a cell

A total transitive refinement of decreasing runs allows any prescribed
tie-breaker on excess and pattern. The finite list below specifies the
domain of the search. The tests justify skipping entire branches in it.
-/

/-- One accepted leaf. Its prefix tests do not inspect the unknown suffix. -/
def Accepted (order : Column P → Column P → Prop) (w : I → ℕ) (W : ℕ)
    (knife : Option ℕ) (r k : ℕ) (xs : List (Column P)) : Prop :=
  xs.Pairwise order ∧ (∀ x ∈ xs, 0 < x.runs) ∧ FitsPrefix M.slots xs ∧
  M.Covers xs ∧ rolls xs = r ∧ xs.length = k ∧
  (∀ x ∈ xs, M.excess w W x ≤ W * r - weight w M.demand) ∧
  ∀ pre post, xs = pre ++ post → post ≠ [] → M.Passes w W knife r k pre

def columns (patterns : List P) (limit : ℕ) :=
  (List.range limit).flatMap fun n => patterns.map (fun p => Column.mk (n + 1) p)

/-- Repetition is allowed. An implementation may generate this list lazily. -/
def words (alphabet : List (Column P)) : ℕ → List (List (Column P))
  | 0 => [[]]
  | n + 1 => alphabet.flatMap fun x => (words alphabet n).map (x :: ·)

private theorem mem_words {a : List (Column P)} (h : ∀ x ∈ xs, x ∈ a) :
    xs ∈ words a xs.length := by
  induction xs with
  | nil => simp [words]
  | cons x xs ih =>
    exact List.mem_flatMap.mpr ⟨x, h _ List.mem_cons_self, List.mem_map.mpr
      ⟨_, ih (fun y hy => h _ (List.mem_cons_of_mem _ hy)), rfl⟩⟩

/-- The pruned finite search succeeds exactly for feasible cells.
In particular, exhaustion without a successful leaf certifies infeasibility. -/
theorem search {w : I → ℕ} {W : ℕ} {knife : Option ℕ}
    (hs : Compatible M.slots) (hw : M.Bounded w W)
    (hq : ∀ q ∈ knife, M.Bounded (fun _ => 1) q)
    (patterns : List P) (complete : ∀ p, p ∈ patterns)
    (order : Column P → Column P → Prop) [DecidableRel order]
    [Std.Total order] [IsTrans (Column P) order]
    (refines : ∀ {x y}, order x y → earlier x y) (r k : ℕ) :
    M.Cell r k ↔ ∃ xs ∈ words (columns patterns (firstCap M.slots)) k,
      M.Accepted order w W knife r k xs := by
  constructor
  · rintro ⟨ys, ho, hp, hf, hc, rfl, rfl⟩
    let xs := ys.insertionSort order
    have perm : xs.Perm ys := List.perm_insertionSort order _
    have hsort : xs.Pairwise order := List.pairwise_insertionSort order _
    have hs' := hsort.imp refines
    have hp' : ∀ x ∈ xs, 0 < x.runs := fun x hx => hp x (perm.mem_iff.mp hx)
    have hf' := fits_perm hf ho hs' perm.symm
    have hc' : M.Covers xs := by
      intro i
      unfold output
      rw [(perm.map _).sum_eq]
      exact hc i
    have hr : rolls xs = rolls ys := (perm.map Column.runs).sum_eq
    rw [← perm.length_eq, ← hr]
    refine ⟨xs, mem_words ?_, hsort, hp', hf', hc', rfl, rfl,
      fun _ hx => M.excess_bound hw hc' hx, ?_⟩
    · intro x hx
      have hl := first_bound hf' hs x hx
      have h := hp' x hx
      exact List.mem_flatMap.mpr ⟨x.runs - 1, List.mem_range.mpr (by omega),
        List.mem_map.mpr ⟨x.pattern, complete _, by simp [Nat.sub_add_cancel h]⟩⟩
    · intro pre post h hne
      rw [h] at hs' hp' hf' hc' ⊢
      exact M.prefix_tests hs hw hq hne hs' hp' hf' hc'
  · rintro ⟨xs, _, hord, hp, hf, hc, hr, hk, _⟩
    exact ⟨xs, hord.imp refines, hp, hf, hc, hr, hk⟩

end Model
end Minlp.PatternCells
