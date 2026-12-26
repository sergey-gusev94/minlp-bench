module

public import Minlp.GreedyAllocation
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Algebra.Order.Rearrangement
public import Mathlib.Data.Finset.Sort
public import Mathlib.Order.Hom.Set
public import Mathlib.Order.Fin.Basic
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Ordered assignments with prescribed group counts

The block theorem of `constrained-counts` and its specialization in `grid-counts`.
Each item has exactly one label. An equivalent representation lists the positions of
each group in increasing order. The unary and pair costs have separate lower bounds,
both attained by placing the groups consecutively in label order.
-/

noncomputable section
namespace Minlp.OrderedCounts

open Finset

variable {G N : ℕ} {k : Fin G → ℕ}

/-- For each group and each rank in that group, give the item's position.
Bijectivity means that each position receives exactly one label. -/
abbrev Placement (k : Fin G → ℕ) (N : ℕ) := (Σ g, Fin (k g)) ≃ Fin N

def label (p : Placement k N) (i : Fin N) : Fin G := (p.symm i).1

def Increasing (p : Placement k N) : Prop :=
  ∀ g, StrictMono (fun j : Fin (k g) => (p ⟨g, j⟩).val)

def counts (x : Fin N → Fin G) (g : Fin G) : ℕ := Fintype.card {i // x i = g}

/-- Reading off the positions in increasing order gives a placement for every labeling. -/
def positions (x : Fin N → Fin G) : Placement (counts x) N :=
  (Equiv.sigmaCongrRight (fun g =>
    (Fintype.orderIsoFinOfCardEq {i // x i = g} (rfl : _ = counts x g)).toEquiv)).trans
      (Equiv.sigmaFiberEquiv x)

theorem positions_increasing (x : Fin N → Fin G) : Increasing (positions x) := by
  intro g i j hij
  exact (Fintype.orderIsoFinOfCardEq {i // x i = g} (rfl : _ = counts x g)).strictMono hij

@[simp] theorem label_positions (x : Fin N → Fin G) : label (positions x) = x := rfl

theorem placement_total (p : Placement k N) : ∑ g, k g = N := by
  simpa only [Fintype.card_sigma, Fintype.card_fin] using Fintype.card_congr p

private theorem has_rank (p : Placement k N) {i : Fin N} {g : Fin G} (hi : label p i = g) :
    ∃ j : Fin (k g), p ⟨g,j⟩ = i := by
  subst g
  exact ⟨(p.symm i).2, p.apply_symm_apply i⟩

theorem counts_label (p : Placement k N) : counts (label p) = k := by
  funext g
  let e : Fin (k g) ≃ {i // label p i = g} := Equiv.ofBijective
    (fun j => ⟨p ⟨g,j⟩, by simp [label]⟩) (by
      constructor
      · intro a b hab
        simpa using p.injective (congrArg Subtype.val hab)
      · rintro ⟨i, hi⟩
        obtain ⟨j,hj⟩ := has_rank p hi
        exact ⟨j, Subtype.ext hj⟩)
  simpa [counts] using (Fintype.card_congr e).symm

/-- Number of positions before the block for group g. -/
def start (k : Fin G → ℕ) (g : Fin G) : ℕ := ∑ i : Fin g.val, k (Fin.castLE g.isLt.le i)

def blocks (hk : ∑ g, k g = N) : Placement k N :=
  finSigmaFinEquiv.trans (finCongr hk)

theorem block_position (hk : ∑ g, k g = N) (g : Fin G) (a : Fin (k g)) :
    (blocks hk ⟨g,a⟩).val = start k g + a.val :=
  finSigmaFinEquiv_apply ⟨g,a⟩

theorem blocks_increasing (hk : ∑ g, k g = N) : Increasing (blocks hk) := by
  intro g i j hij
  simp only [block_position]
  exact Nat.add_lt_add_left hij _

private theorem start_le (k : Fin G → ℕ) {g h : Fin G} (lt : g < h) :
    start k g + k g ≤ start k h := by
  let u (i : ℕ) := if hi : i < G then k ⟨i,hi⟩ else 0
  have hs (t : Fin G) : start k t = ∑ i ∈ range t.val, u i := by
    rw [← Fin.sum_univ_eq_sum_range]
    exact sum_congr rfl fun i _ => by simp [u, i.isLt.trans t.isLt, Fin.castLE]
  rw [hs, hs, show k g = u g.val by simp [u], ← sum_range_succ]
  exact sum_le_sum_of_subset (range_mono lt)

theorem blocks_monotone (hk : ∑ g, k g = N) : Monotone (label (blocks hk)) := by
  intro i j hij
  obtain ⟨⟨g,a⟩, rfl⟩ := (blocks hk).surjective i
  obtain ⟨⟨h,b⟩, rfl⟩ := (blocks hk).surjective j
  simp only [label, Equiv.symm_apply_apply]
  by_contra! bad
  have := start_le k bad
  rw [Fin.le_def, block_position, block_position] at hij
  omega

/-- The adjacent-row form suffices. Costs at indices outside the grid are ignored. -/
def Monge (N : ℕ) (c : ℕ → Fin G → ℝ) : Prop :=
  ∀ t, t+1 < N → ∀ g h, g < h → c t g + c (t+1) h ≤ c t h + c (t+1) g

/-- The adjacent two-by-two inequalities suffice for the full column comparison. -/
theorem monge_of_adjacent {c : ℕ → Fin (G+1) → ℝ}
    (adj : ∀ t, t+1 < N → ∀ g : Fin G,
      c t g.castSucc + c (t+1) g.succ ≤ c t g.succ + c (t+1) g.castSucc) :
    Monge N c := by
  intro t ht g h lt
  have anti : Antitone (fun i => c (t+1) i - c t i) := by
    apply Fin.antitone_iff_succ_le.mpr
    intro i
    linarith [adj t ht i]
  linarith [anti lt.le]

private def step (t : ℕ) (i : Fin N) : ℝ := if t < i.val then 1 else 0

private theorem telescoping (f : ℕ → ℝ) (i : Fin N) :
    f i.val = f 0 + ∑ t ∈ range (N-1), step t i * (f (t+1) - f t) := by
  have filter_eq : (range (N-1)).filter (fun t => t < i.val) = range i.val := by
    ext t
    simp only [mem_filter, mem_range]
    omega
  simp only [step, ite_mul, one_mul, zero_mul, ← sum_filter, filter_eq]
  rw [sum_range_sub]
  ring

/-- Telescoping the row differences turns Monge sorting into ordinary
rearrangement inequalities, one per row boundary. -/
theorem unary_min {c : ℕ → Fin G → ℝ} (hc : Monge N c) {x : Fin N → Fin G}
    (hx : Monotone x) (σ : Equiv.Perm (Fin N)) :
    ∑ i, c i.val (x i) ≤ ∑ i, c i.val (x (σ i)) := by
  have expand (y : Fin N → Fin G) :
      ∑ i, c i.val (y i) = (∑ i, c 0 (y i)) +
        ∑ t ∈ range (N-1), ∑ i, step t i * (c (t+1) (y i) - c t (y i)) := by
    rw [sum_comm, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => telescoping (fun t => c t (y i)) i
  rw [expand x, expand (fun i => x (σ i)), Equiv.sum_comp σ (fun i => c 0 (x i))]
  apply add_le_add le_rfl
  refine sum_le_sum fun t ht => ?_
  have hm : Monotone (step (N := N) t) := by
    intro i j h
    unfold step
    split_ifs <;> first | exact le_rfl | exact zero_le_one' ℝ | omega
  have ha : Antitone (fun i => c (t+1) (x i) - c t (x i)) := by
    intro i j hij
    dsimp
    rcases (hx hij).eq_or_lt with eq | lt
    · rw [eq]
    · have h := hc t (by simp only [mem_range] at ht; omega) _ _ lt
      linarith
  exact (hm.antivary ha).sum_mul_le_sum_mul_comp_perm (σ := σ)

/-- Profiles can be signed. The only comparisons used are at strictly positive
distances in the grid. -/
def Profiles (N : ℕ) (h : ℕ → Fin G → ℝ) : Prop :=
  ∀ g, MonotoneOn (fun d => h d g) (Set.Ioo 0 N)

/-- Charge each pair at its higher rank. -/
def pairCost {n : ℕ} (h : ℕ → ℝ) (p : Fin n → ℕ) :=
  ∑ j : Fin n, ∑ i : Fin j.val, h (p j - p (Fin.castLE j.isLt.le i))

def pairFloor (h : ℕ → ℝ) (n : ℕ) :=
  ∑ j ∈ range n, ∑ d ∈ range j, h (d+1)

/-- At distance d+1 a consecutive block has exactly n-(d+1) pairs.
The last summand is zero, including for a one-item block. -/
theorem pairFloor_distance (h : ℕ → ℝ) (n : ℕ) :
    pairFloor h n = ∑ d ∈ range n, (n-(d+1)) • h (d+1) := by
  unfold pairFloor
  simp only [← Nat.Ico_zero_eq_range]
  rw [← sum_Ico_Ico_comm' 0 n (fun i _ => h (i+1))]
  simp only [sum_const, Nat.card_Ico]

/-- Subtracting the rank from a strictly increasing integer list leaves
a nondecreasing list. -/
private theorem displacement {n : ℕ} {p : Fin n → ℤ} (hp : StrictMono p) :
    Monotone (fun i => p i - i.val) := by
  cases n with
  | zero => exact fun i => Fin.elim0 i
  | succ n =>
    apply Fin.monotone_iff_le_succ.mpr
    intro i
    have := Fin.strictMono_iff_lt_succ.mp hp i
    simp only [Fin.val_castSucc, Fin.val_succ]
    omega

private theorem consecutive_sum (h : ℕ → ℝ) (n : ℕ) :
    (∑ j : Fin n, ∑ i : Fin j.val, h (j.val-i.val)) = pairFloor h n := by
  unfold pairFloor
  rw [← Fin.sum_univ_eq_sum_range]
  refine sum_congr rfl fun j _ => ?_
  rw [Fin.sum_univ_eq_sum_range (fun i => h (j.val-i)), ← sum_range_reflect (fun d => h (d+1))]
  exact sum_congr rfl fun i hi => congrArg h (by simp only [mem_range] at hi; omega)

theorem pairFloor_le {n : ℕ} {p : Fin n → ℕ} (hp : StrictMono p) (hb : ∀ i, p i < N)
    {h : ℕ → ℝ} (hh : MonotoneOn h (Set.Ioo 0 N)) :
    pairFloor h n ≤ pairCost h p := by
  rw [← consecutive_sum]
  refine sum_le_sum fun j _ => sum_le_sum fun i _ => ?_
  have mono : StrictMono (fun i => (p i : ℤ)) := fun _ _ lt => Int.ofNat_lt.mpr (hp lt)
  have := displacement mono (show Fin.castLE j.isLt.le i ≤ j from i.isLt.le)
  simp only [Fin.val_castLE] at this
  have pos := i.isLt
  have bound := hb j
  apply hh
  · exact ⟨by omega, by omega⟩
  · exact ⟨by omega, by omega⟩
  · omega

theorem consecutive_pairCost (h : ℕ → ℝ) (m n : ℕ) :
    pairCost h (fun i : Fin n => m+i.val) = pairFloor h n := by
  simp only [pairCost, Fin.val_castLE, Nat.add_sub_add_left]
  exact consecutive_sum h n

/-- Assignment objective. The constant term can be added to both sides. -/
def objective (c h : ℕ → Fin G → ℝ) (p : Placement k N) : ℝ :=
  (∑ i, c i.val (label p i)) +
    ∑ g, pairCost (fun d => h d g) (fun i : Fin (k g) => (p ⟨g,i⟩).val)

/-- Prefix costs allow the unary contribution of any block to be read off by subtraction. -/
def prefixCost (c : ℕ → Fin G → ℝ) (g : Fin G) (t : ℕ) := ∑ i ∈ range t, c i g

def countCost (c h : ℕ → Fin G → ℝ) (k : Fin G → ℕ) : ℝ :=
  ∑ g, (pairFloor (fun d => h d g) (k g) +
    (prefixCost c g (start k g + k g) - prefixCost c g (start k g)))

private theorem block_unary (c : ℕ → Fin G → ℝ) (hk : ∑ g, k g = N) :
    ∑ i, c i.val (label (blocks hk) i) =
      ∑ g, (prefixCost c g (start k g + k g) - prefixCost c g (start k g)) := by
  rw [← Equiv.sum_comp (blocks hk) (fun i => c i.val (label (blocks hk) i)), Fintype.sum_sigma]
  refine sum_congr rfl fun g _ => ?_
  simp only [label, Equiv.symm_apply_apply, block_position, prefixCost, sum_range_add, add_sub_cancel_left]
  exact Fin.sum_univ_eq_sum_range (fun i => c (start k g+i) g) _

theorem blocks_cost (c h : ℕ → Fin G → ℝ) (hk : ∑ g, k g = N) :
    objective c h (blocks hk) = countCost c h k := by
  unfold objective countCost
  rw [block_unary, sum_add_distrib, add_comm]
  apply congrArg (· + _)
  refine sum_congr rfl fun g _ => ?_
  simp only [block_position, consecutive_pairCost]

theorem blocks_min {c h : ℕ → Fin G → ℝ} (hc : Monge N c)
    (hh : Profiles N h) {p : Placement k N} (hp : Increasing p)
    (hk : ∑ g, k g = N) : objective c h (blocks hk) ≤ objective c h p := by
  apply add_le_add
  · have ub := unary_min hc (blocks_monotone hk) (p.symm.trans (blocks hk))
    simpa only [label, Equiv.trans_apply, Equiv.symm_apply_apply] using ub
  · refine sum_le_sum fun g _ => ?_
    simp only [block_position, consecutive_pairCost]
    exact pairFloor_le (hp g) (fun i => (p ⟨g,i⟩).isLt) (hh g)

private theorem placement_range (p : Placement k N) (g : Fin G) :
    Set.range (fun i : Fin (k g) => (p ⟨g,i⟩).val) = Fin.val '' {i | label p i = g} := by
  ext a
  constructor
  · rintro ⟨j, rfl⟩
    exact ⟨p ⟨g,j⟩, by simp [label], rfl⟩
  · rintro ⟨i, hi, rfl⟩
    obtain ⟨j,hj⟩ := has_rank p hi
    exact ⟨j, congrArg Fin.val hj⟩

/-- Increasing enumeration leaves no freedom to change the cost. -/
private theorem same_objective (c h : ℕ → Fin G → ℝ) {l : Fin G → ℕ}
    {p : Placement k N} {q : Placement l N} (hp : Increasing p) (hq : Increasing q)
    (eq : label p = label q) : objective c h p = objective c h q := by
  have eq_counts : k = l := by rw [← counts_label p, ← counts_label q, eq]
  subst l
  have pq : p = q := by
    apply Equiv.ext
    rintro ⟨g,j⟩
    have e := (hp g).eq_of_range_eq (hq g) (by rw [placement_range, placement_range, eq])
    exact Fin.ext (congrFun e j)
  rw [pq]

/-- A side row with item-plus-group coefficients depends only on the counts. -/
theorem side_row (x : Fin N → Fin G) (α : Fin N → ℝ) (β : Fin G → ℝ) :
    ∑ i, (α i + β (x i)) = ∑ i, α i + ∑ g, counts x g * β g := by
  rw [sum_add_distrib, ← Equiv.sum_comp (positions x) (fun i => β (x i)), Fintype.sum_sigma]
  have h (g : Fin G) (j : Fin (counts x g)) : x (positions x ⟨g,j⟩) = g :=
    (Fintype.orderIsoFinOfCardEq {i // x i = g} (rfl : _ = counts x g) j).property
  simp only [h, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]

def assignmentCost (c h : ℕ → Fin G → ℝ) (x : Fin N → Fin G) : ℝ :=
  objective c h (positions x)

/-- At every count vector, the explicit consecutive allocation achieves the
count cost. It requires no sign or convexity assumptions. -/
theorem attain (c h : ℕ → Fin G → ℝ) (hk : ∑ g, k g = N) :
    assignmentCost c h (label (blocks hk)) = countCost c h k := by
  exact (same_objective c h (positions_increasing _) (blocks_increasing hk) rfl).trans
    (blocks_cost c h hk)

theorem assignment_bound {c h : ℕ → Fin G → ℝ} (hc : Monge N c)
    (hh : Profiles N h) (x : Fin N → Fin G) :
    countCost c h (counts x) ≤ assignmentCost c h x := by
  rw [← blocks_cost c h (placement_total (positions x))]
  exact blocks_min hc hh (positions_increasing x) _

/-- The constrained block theorem. Equality of the feasible upper thresholds
implies equality of minima and includes the empty feasible set. -/
theorem block_reduction {c h : ℕ → Fin G → ℝ} (hc : Monge N c) (hh : Profiles N h)
    (ok : (Fin G → ℕ) → Prop) (z : ℝ) :
    (∃ x : Fin N → Fin G, ok (counts x) ∧ assignmentCost c h x ≤ z) ↔
      ∃ k : Fin G → ℕ, ∑ g, k g = N ∧ ok k ∧ countCost c h k ≤ z := by
  constructor
  · rintro ⟨x,hx,hz⟩
    exact ⟨counts x, placement_total (positions x), hx, (assignment_bound hc hh x).trans hz⟩
  · rintro ⟨k,hk,hfeas,hz⟩
    refine ⟨label (blocks hk), ?_, ?_⟩
    · rwa [counts_label]
    · rwa [attain]

section Grid
open Minlp.GreedyAllocation

/-- The grid profile is affine in the distance. Its intercept may have either
sign in the reduction to counts. -/
theorem affine_pairFloor (a b : ℝ) (n : ℕ) :
    pairFloor (fun d => a*d+b) n = a*((n:ℝ)^3-n)/6 + b*n*((n:ℝ)-1)/2 := by
  have step_cost (m : ℕ) :
      ∑ i ∈ range m, (a*((i+1:ℕ):ℝ)+b) = a*m*((m:ℝ)+1)/2 + b*m := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [sum_range_succ, ih]
      push_cast
      ring
  unfold pairFloor
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, step_cost]
    push_cast
    ring

/-- Integer positions need no lower or upper bound. Equality holds exactly
when every pair is separated by its rank distance. -/
theorem integer_distance {n : ℕ} {p : Fin n → ℤ} (hp : StrictMono p) :
    let val := ∑ j : Fin n, ∑ i : Fin j.val, ((p j - p (Fin.castLE j.isLt.le i) : ℤ) : ℝ)
    let floor := ((n:ℝ)^3-n)/6
    floor ≤ val ∧ (floor = val ↔ ∀ j : Fin n, ∀ i : Fin j.val,
      p j - p (Fin.castLE j.isLt.le i) = (j.val : ℤ) - i.val) := by
  have closed := affine_pairFloor 1 0 n
  simp only [one_mul, zero_mul, zero_div, add_zero] at closed
  let a (j : Fin n) (i : Fin j.val) : ℝ := ↑(j.val-i.val)
  let b (j : Fin n) (i : Fin j.val) : ℝ := ↑(p j - p (Fin.castLE j.isLt.le i))
  have gap (j : Fin n) (i : Fin j.val) : a j i ≤ b j i := by
    have := displacement hp (show Fin.castLE j.isLt.le i ≤ j from i.isLt.le)
    simp only [Fin.val_castLE] at this
    unfold a b
    rw [← Int.cast_natCast, Int.cast_le]
    omega
  have row (j : Fin n) : (∑ i, a j i) ≤ ∑ i, b j i := sum_le_sum fun i _ => gap j i
  dsimp only
  rw [← closed, ← consecutive_sum]
  refine ⟨sum_le_sum fun j _ => row j, ?_⟩
  rw [sum_eq_sum_iff_of_le (fun j _ => row j)]
  simp only [mem_univ, forall_const]
  apply forall_congr'
  intro j
  rw [sum_eq_sum_iff_of_le (fun i _ => gap j i)]
  simp only [mem_univ, forall_const]
  apply forall_congr'
  intro i
  unfold a b
  rw [← Int.cast_natCast, Int.cast_inj, Int.ofNat_sub i.isLt.le, eq_comm]

theorem grid_formula (a b c : Fin G → ℝ) (k : Fin G → ℕ) :
    countCost (fun _ => c) (fun d g => a g * d + b g) k =
      ∑ g, gridCost (a g) (b g) (c g) (k g) := by
  refine sum_congr rfl fun g _ => ?_
  rw [affine_pairFloor]
  simp only [prefixCost, sum_const, card_range, nsmul_eq_mul, Nat.cast_add, gridCost]
  ring

private theorem grid_monge (c : Fin G → ℝ) : Monge N (fun _ => c) := by
  intro t _ g h _
  exact (add_comm (c g) (c h)).le

private theorem grid_profiles (a b : Fin G → ℝ) (ha : ∀ g, 0 ≤ a g) :
    Profiles N (fun d g => a g * d + b g) := by
  intro g i _ j _ hij
  exact add_le_add_left (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr hij) (ha g)) _

theorem grid_reduction (a b c : Fin G → ℝ) (ha : ∀ g, 0 ≤ a g) (z : ℝ) :
    (∃ x : Fin N → Fin G, assignmentCost (fun _ => c) (fun d g => a g*d+b g) x ≤ z) ↔
      ∃ k : Fin G → ℕ, ∑ g, k g = N ∧ ∑ g, gridCost (a g) (b g) (c g) (k g) ≤ z := by
  simpa only [true_and, grid_formula] using
    (block_reduction (grid_monge (N := N) c) (grid_profiles a b ha) (fun _ => True) z)

/-- Every greedy run, including every resolution of ties, yields a globally
optimal grid assignment after consecutive placement. -/
theorem greedy_assignment [Nonempty (Fin G)] (a b c : Fin G → ℝ)
    (ha : ∀ g, 0 ≤ a g) (hb : ∀ g, 0 ≤ b g)
    (run : Run (fun g => gridMarginal (a g) (b g) (c g)) N k) (x : Fin N → Fin G) :
    assignmentCost (fun _ => c) (fun d g => a g*d+b g) (label (blocks run.total)) ≤
      assignmentCost (fun _ => c) (fun d g => a g*d+b g) x := by
  rw [attain, grid_formula]
  have lower := assignment_bound (grid_monge c) (grid_profiles a b ha) x
  rw [grid_formula] at lower
  exact ((grid_optimal a b c ha hb run).2 (counts x) (placement_total (positions x))).trans lower

end Grid

/-! ## Overlapping quotas and the prefix frontier

At stage j, entries before j are assigned. A key remembers the used total
and one prefix total per distinct, positive start of an open quota.
The transition cost may be signed and need not be convex in the new count.
-/

namespace Frontier

structure Quota (G : ℕ) where
  first : Fin G
  last : Fin G
  ordered : first ≤ last
  lower : ℕ
  upper : ℕ

variable {Q : Set (Quota G)} {j : ℕ}

/-- Truncated sum of entries before boundary j. -/
def before {A : Type} [AddCommMonoid A] (w : Fin G → A) (j : ℕ) : A :=
  ∑ i ∈ range j, if hi : i < G then w ⟨i,hi⟩ else 0

@[simp] theorem before_zero {A : Type} [AddCommMonoid A] (w : Fin G → A) :
    before w 0 = 0 := by simp [before]

theorem before_succ {A : Type} [AddCommMonoid A] (w : Fin G → A) (hj : j < G) :
    before w (j+1) = before w j + w ⟨j,hj⟩ := by
  simp only [before, sum_range_succ, dite_eq_left hj]

@[simp] theorem before_all {A : Type} [AddCommMonoid A] (w : Fin G → A) :
    before w G = ∑ g, w g := by
  unfold before
  rw [← Fin.sum_univ_eq_sum_range]
  exact sum_congr rfl fun g _ => dite_eq_left g.isLt

theorem before_start (k : Fin G → ℕ) (g : Fin G) : before k g.val = start k g := by
  unfold before start
  rw [← Fin.sum_univ_eq_sum_range]
  exact sum_congr rfl fun i _ => dite_eq_left (i.isLt.trans g.isLt)

private theorem before_congr {A : Type} [AddCommMonoid A] {u v : Fin G → A}
    (he : ∀ i : Fin G, i.val < j → u i = v i) : before u j = before v j := by
  refine sum_congr rfl fun i hi => ?_
  split
  · exact he _ (mem_range.mp hi)
  · rfl

private theorem before_indicator (k : Fin G → ℕ) (hj : j ≤ G) :
    before k j = ∑ g : Fin G, if g.val < j then k g else 0 := by
  induction j with
  | zero => simp
  | succ j ih =>
    have lt : j < G := hj
    rw [before_succ k lt, ih lt.le, show k ⟨j,lt⟩ = ∑ g, if g = (⟨j,lt⟩ : Fin G) then k g else 0 by simp,
      ← sum_add_distrib]
    refine sum_congr rfl fun g _ => ?_
    simp only [Fin.ext_iff]
    split_ifs <;> omega

/-- For a two-level group coefficient row the variable part is exactly
the increment times the remembered interval count. -/
theorem two_level_row (q : Quota G) (hk : ∑ g, k g = N) (base delta : ℝ) :
    ∑ g, (k g : ℝ) * (base + if q.first ≤ g ∧ g ≤ q.last then delta else 0) =
      N*base + ((before k (q.last.val+1) - before k q.first.val : ℕ) : ℝ)*delta := by
  have diff : before k (q.last.val+1) = before k q.first.val +
      ∑ g, if q.first ≤ g ∧ g ≤ q.last then k g else 0 := by
    rw [before_indicator k q.last.isLt, before_indicator k q.first.isLt.le, ← sum_add_distrib]
    refine sum_congr rfl fun g _ => ?_
    have := q.ordered
    split_ifs <;> omega
  rw [diff, Nat.add_sub_cancel_left]
  simp only [mul_add, sum_add_distrib]
  rw [← sum_mul, ← Nat.cast_sum, hk, Nat.cast_sum, sum_mul]
  apply congrArg (fun z : ℝ => N*base + z)
  apply sum_congr rfl
  intro g _
  split <;> simp

/-- Counts in an interval are differences of prefix totals. -/
def Respects (k : Fin G → ℕ) (q : Quota G) : Prop :=
  before k (q.last.val+1) - before k q.first.val ∈ Set.Icc q.lower q.upper

def Valid (Q : Set (Quota G)) (N j : ℕ) (k : Fin G → ℕ) : Prop :=
  before k j ≤ N ∧ ∀ q ∈ Q, q.last.val < j → Respects k q

def Open (Q : Set (Quota G)) (j : ℕ) (a : Fin G) : Prop :=
  0 < a.val ∧ a.val < j ∧ ∃ q ∈ Q, q.first = a ∧ j ≤ q.last.val

def key (Q : Set (Quota G)) (j : ℕ) (k : Fin G → ℕ) :
    ℕ × ({a // Open Q j a} → ℕ) :=
  (before k j, fun a => before k a.val.val)

def cost (D : Fin G → ℕ → ℕ → ℝ) (j : ℕ) (k : Fin G → ℕ) : ℝ :=
  before (fun g => D g (before k g.val) (k g)) j

def extend (j n : ℕ) (y : Fin G → ℕ) (g : Fin G) := if g.val = j then n else y g

private theorem unchanged {a : ℕ} (h : a ≤ j) (n : ℕ) (y : Fin G → ℕ) :
    before (extend j n y) a = before y a :=
  before_congr fun _ lt => ite_eq_right (by omega)

private theorem same_start {y x : Fin G → ℕ} (hk : key Q j y = key Q j x)
    {q : Quota G} (hq : q ∈ Q) (hl : q.first.val ≤ j) (hr : j ≤ q.last.val) :
    before y q.first.val = before x q.first.val := by
  rcases hl.eq_or_lt with hj | hj
  · rw [hj]
    exact congrArg Prod.fst hk
  by_cases ho : 0 < q.first.val
  · exact congrFun (congrArg Prod.snd hk) ⟨q.first, ho, hj, q, hq, rfl, hr⟩
  · rw [show q.first.val = 0 by omega]
    simp

variable {D : Fin G → ℕ → ℕ → ℝ} {x y : Fin G → ℕ}

/-- The same next count preserves the key and the cost comparison, and
meets every newly closed quota. -/
private theorem advance (hj : j < G)
    (hx : Valid Q N (j+1) x) (hy : Valid Q N j y)
    (hk : key Q j y = key Q j x) (hc : cost D j y ≤ cost D j x) :
    let z := extend j (x ⟨j,hj⟩) y
    Valid Q N (j+1) z ∧ key Q (j+1) z = key Q (j+1) x ∧
      cost D (j+1) z ≤ cost D (j+1) x := by
  let z := extend j (x ⟨j,hj⟩) y
  have same : before y j = before x j := congrArg Prod.fst hk
  have old {a : ℕ} (ha : a ≤ j) : before z a = before y a := unchanged ha _ _
  have entry : z ⟨j,hj⟩ = x ⟨j,hj⟩ := ite_eq_left rfl
  have next : before z (j+1) = before x (j+1) := by
    rw [before_succ z hj, before_succ x hj, old le_rfl, same, entry]
  refine ⟨⟨next.le.trans hx.1, ?_⟩, Prod.ext next ?_, ?_⟩
  · intro q hq hclose
    change Respects z q
    have ord : q.first.val ≤ q.last.val := q.ordered
    unfold Respects
    rcases Nat.lt_succ_iff.mp hclose |>.eq_or_lt with eq | lt
    · rw [eq, next, old (by omega), same_start hk hq (by omega) eq.ge]
      simpa only [Respects, eq] using hx.2 q hq hclose
    · rw [old (by omega), old (by omega)]
      exact hy.2 q hq lt
  · funext a
    obtain ⟨a,_,ha,q,hq,rfl,hr⟩ := a
    exact (old (Nat.lt_succ_iff.mp ha)).trans (same_start hk hq (by omega) (by omega))
  · change cost D (j+1) z ≤ cost D (j+1) x
    have prev : cost D j z = cost D j y := by
      refine before_congr fun g hg => ?_
      rw [old hg.le, show z g = y g from ite_eq_right hg.ne]
    unfold cost at *
    rw [before_succ _ hj, before_succ _ hj, prev, entry]
    change _ + D _ (before z j) _ ≤ _
    rw [old le_rfl, same]
    exact add_le_add hc le_rfl

/- The key and price are functions of a count vector. Among vectors with the
same key, choose one with least price. No tie-breaking order is required. -/
section Choice
open scoped Classical

variable {A B : Type}

theorem exists_best (s : Finset A) (f : A → B) (d : A → ℝ)
    (b : ↥(s.image f)) :
    ∃ a ∈ s, f a = b.val ∧ ∀ u ∈ s, f u = b.val → d a ≤ d u := by
  have ne : (s.filter (fun a => f a = b.val)).Nonempty := by
    obtain ⟨a,ha,eq⟩ := mem_image.mp b.property
    exact ⟨a, mem_filter.mpr ⟨ha,eq⟩⟩
  obtain ⟨a,ha,min⟩ := exists_min_image _ d ne
  exact ⟨a, (mem_filter.mp ha).1, (mem_filter.mp ha).2,
    fun u hu eq => min u (mem_filter.mpr ⟨hu,eq⟩)⟩

def prune (s : Finset A) (f : A → B) (d : A → ℝ) : Finset A :=
  (s.image f).attach.image (fun b => (exists_best s f d b).choose)

private theorem prune_subset (s : Finset A) (f : A → B) (d : A → ℝ) :
    prune s f d ⊆ s := by
  intro a ha
  obtain ⟨b,_,rfl⟩ := mem_image.mp ha
  exact (exists_best s f d b).choose_spec.1

private theorem prune_le {s : Finset A} (f : A → B) (d : A → ℝ) {x : A} (h : x ∈ s) :
    ∃ y ∈ prune s f d, f y = f x ∧ d y ≤ d x := by
  let b : ↥(s.image f) := ⟨f x, mem_image_of_mem f h⟩
  let p := exists_best s f d b
  exact ⟨p.choose, mem_image.mpr ⟨b, mem_attach _ b, rfl⟩, p.choose_spec.2.1,
    p.choose_spec.2.2 x h rfl⟩

private theorem prune_unique {s : Finset A} {f : A → B} {d : A → ℝ} {x y : A}
    (hx : x ∈ prune s f d) (hy : y ∈ prune s f d) (eq : f x = f y) : x = y := by
  obtain ⟨a,_,rfl⟩ := mem_image.mp hx
  obtain ⟨b,_,rfl⟩ := mem_image.mp hy
  have same : a = b := Subtype.ext <|
    (exists_best s f d a).choose_spec.2.1.symm.trans
      (eq.trans (exists_best s f d b).choose_spec.2.1)
  rw [same]

end Choice

open scoped Classical

/-- Try every next count up to N and retain only feasible prefixes. -/
def candidates (Q : Set (Quota G)) (N j : ℕ) (s : Finset (Fin G → ℕ)) :=
  (s.biUnion (fun y => (range (N+1)).image (fun n => extend j n y))).filter
    (Valid Q N (j+1))

/-- A mathematical recurrence. The count vector stores a witness for each key.
Singleton quotas handle individual lower and upper bounds. -/
def table (Q : Set (Quota G)) (N : ℕ) (D : Fin G → ℕ → ℕ → ℝ) :
    ℕ → Finset (Fin G → ℕ)
  | 0 => {fun _ => 0}
  | j+1 => prune (candidates Q N j (table Q N D j)) (key Q (j+1)) (cost D (j+1))

theorem table_valid (hy : y ∈ table Q N D j) : Valid Q N j y := by
  cases j with
  | zero => simp [Valid]
  | succ j =>
    rw [table] at hy
    exact (mem_filter.mp (prune_subset _ _ _ hy)).2

theorem table_unique (hx : x ∈ table Q N D j) (hy : y ∈ table Q N D j)
    (eq : key Q j x = key Q j y) : x = y := by
  cases j with
  | zero =>
    simp only [table, mem_singleton] at hx hy
    exact hx.trans hy.symm
  | succ j =>
    rw [table] at hx hy
    exact prune_unique hx hy eq

/-- Every feasible prefix has a retained witness of no higher cost at its key. -/
theorem table_covers (D : Fin G → ℕ → ℕ → ℝ) (hj : j ≤ G) (hx : Valid Q N j x) :
    ∃ y ∈ table Q N D j, key Q j y = key Q j x ∧ cost D j y ≤ cost D j x := by
  induction j with
  | zero =>
    refine ⟨fun _ => 0, by simp [table], Prod.ext (by simp [key]) ?_, by simp [cost]⟩
    funext a
    exact (Nat.not_lt_zero _ a.property.2.1).elim
  | succ j ih =>
    have lt : j < G := hj
    have total := hx.1
    rw [before_succ x lt] at total
    have hprev : Valid Q N j x :=
      ⟨by omega, fun q hq last => hx.2 q hq (Nat.lt_succ_of_lt last)⟩
    obtain ⟨y,hy,eq,le⟩ := ih lt.le hprev
    obtain ⟨valid,same,lower⟩ := advance lt hx (table_valid hy) eq le
    have mem : extend j (x ⟨j,lt⟩) y ∈ candidates Q N j (table Q N D j) := by
      refine mem_filter.mpr ⟨mem_biUnion.mpr ⟨y,hy,?_⟩, valid⟩
      exact mem_image.mpr ⟨x ⟨j,lt⟩, mem_range.mpr (by omega), rfl⟩
    obtain ⟨z,hz,hk,hc⟩ := prune_le (key Q (j+1)) (cost D (j+1)) mem
    rw [table]
    exact ⟨z,hz,hk.trans same,hc.trans lower⟩

/-- Exact prefix frontier for arbitrary signed, possibly nonconvex transition
costs. The terminal key retains only the total, which must equal N. -/
theorem prefix_frontier (D : Fin G → ℕ → ℕ → ℝ) (Q : Set (Quota G)) (N : ℕ) (z : ℝ) :
    (∃ k : Fin G → ℕ, ∑ g, k g = N ∧ (∀ q ∈ Q, Respects k q) ∧ cost D G k ≤ z) ↔
      ∃ k ∈ table Q N D G, ∑ g, k g = N ∧ cost D G k ≤ z := by
  constructor
  · rintro ⟨k,ht,hq,le⟩
    have hv : Valid Q N G k := ⟨by rw [before_all, ht], fun q h _ => hq q h⟩
    obtain ⟨y,hy,eq,lower⟩ := table_covers D le_rfl hv
    have total : before y G = before k G := congrArg Prod.fst eq
    rw [before_all, before_all] at total
    exact ⟨y,hy,total.trans ht,lower.trans le⟩
  · rintro ⟨k,mem,ht,le⟩
    exact ⟨k,ht,fun q hq => (table_valid mem).2 q hq q.last.isLt,le⟩

def transition (c h : ℕ → Fin G → ℝ) (g : Fin G) (t n : ℕ) : ℝ :=
  pairFloor (fun d => h d g) n + (prefixCost c g (t+n) - prefixCost c g t)

theorem full_cost (c h : ℕ → Fin G → ℝ) (k : Fin G → ℕ) :
    cost (transition c h) G k = countCost c h k := by
  simp only [cost, before_all, transition, before_start, countCost]

/-- End-to-end reduction from constrained assignments to the terminal table. -/
theorem constrained_assignment {c h : ℕ → Fin G → ℝ} (hc : Monge N c) (hh : Profiles N h)
    (Q : Set (Quota G)) (z : ℝ) :
    (∃ x : Fin N → Fin G, (∀ q ∈ Q, Respects (counts x) q) ∧ assignmentCost c h x ≤ z) ↔
      ∃ k ∈ table Q N (transition c h) G, ∑ g, k g = N ∧ countCost c h k ≤ z := by
  rw [block_reduction hc hh (fun k => ∀ q ∈ Q, Respects k q) z]
  simpa only [full_cost] using prefix_frontier (transition c h) Q N z

/-- The retained vector of total N reconstructs an optimal feasible assignment. -/
theorem frontier_optimal {c h : ℕ → Fin G → ℝ} (hc : Monge N c) (hh : Profiles N h)
    (mem : k ∈ table Q N (transition c h) G) (hk : ∑ g, k g = N) :
    (∀ q ∈ Q, Respects (counts (label (blocks hk))) q) ∧
    ∀ x : Fin N → Fin G, (∀ q ∈ Q, Respects (counts x) q) →
      assignmentCost c h (label (blocks hk)) ≤ assignmentCost c h x := by
  constructor
  · rw [counts_label]
    exact fun q hq => (table_valid mem).2 q hq q.last.isLt
  intro x hx
  obtain ⟨m,hm,total,le⟩ := (constrained_assignment hc hh Q (assignmentCost c h x)).mp
    ⟨x,hx,le_rfl⟩
  have eq : key Q G m = key Q G k := by
    refine Prod.ext (by simp [key,total,hk]) ?_
    funext a
    obtain ⟨q,_,_,bad⟩ := a.property.2.2
    exact (q.last.isLt.not_ge bad).elim
  rw [attain, ← table_unique hm mem eq]
  exact le

end Frontier
end Minlp.OrderedCounts
