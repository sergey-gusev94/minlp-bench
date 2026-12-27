module

public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Order.ConditionallyCompleteLattice.Indexed
public import Mathlib.Order.Preorder.Finite
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Rectilinear location and allocation

See `report/topics/location-allocation/method.tex`. Customers, facilities,
coordinates and scenarios have types `C`, `F`, `D` and `Z`. A map `C → F`
encodes a partition with labelled blocks, including unused facilities.
The reduction uses sublevel sets so that it covers infeasible inputs too.
-/

noncomputable section
namespace Minlp.LocationAllocation
open Finset

variable {C F D Z : Type*} [Fintype C]

section Median

/-- Weight exactly at the median counts on neither side. -/
def IsMedian (a w : C → ℝ) (x : ℝ) : Prop :=
  2 * (∑ c with a c < x, w c) ≤ ∑ c, w c ∧
  2 * (∑ c with x < a c, w c) ≤ ∑ c, w c

/-- Select the leftmost customer with at most half the mass to its right.
This also works with repeated coordinates and zero total weight. -/
theorem exists_median [Nonempty C] (a w : C → ℝ) (hw : ∀ c, 0 ≤ w c) :
    ∃ m, IsMedian a w (a m) := by
  classical
  let good := univ.filter fun m ↦ 2 * (∑ c with a m < a c, w c) ≤ ∑ c, w c
  have hW : 0 ≤ ∑ c, w c := sum_nonneg fun c _ ↦ hw c
  have hg : good.Nonempty := by
    obtain ⟨k, _, hk⟩ := exists_max_image univ a univ_nonempty
    refine ⟨k, mem_filter.mpr ⟨mem_univ _, ?_⟩⟩
    have he : (univ.filter fun c ↦ a k < a c) = ∅ := by
      exact filter_eq_empty_iff.mpr fun c hc ↦ not_lt_of_ge (hk c hc)
    simpa [he] using hW
  obtain ⟨m, hm, hmin⟩ := exists_min_image good a hg
  refine ⟨m, ?_, (mem_filter.mp hm).2⟩
  let left := univ.filter fun c ↦ a c < a m
  by_cases hl : left.Nonempty
  · obtain ⟨t, ht, htmax⟩ := exists_max_image left a hl
    let right := univ.filter fun c ↦ a t < a c
    have htbad : (∑ c, w c) < 2 * ∑ c ∈ right, w c := by
      apply lt_of_not_ge
      intro h
      exact (not_le.mpr (mem_filter.mp ht).2) (hmin t (mem_filter.mpr ⟨mem_univ _, h⟩))
    have hd : Disjoint left right :=
      disjoint_left.mpr fun c hc hc' ↦ (not_lt_of_ge (htmax c hc)) (mem_filter.mp hc').2
    have hsum : (∑ c ∈ left, w c) + (∑ c ∈ right, w c) ≤ ∑ c, w c := by
      rw [← sum_union hd]
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun c _ _ ↦ hw c)
    change 2 * (∑ c ∈ left, w c) ≤ ∑ c, w c
    linarith only [hsum, htbad]
  · change 2 * (∑ c ∈ left, w c) ≤ ∑ c, w c
    simpa [not_nonempty_iff_eq_empty.mp hl] using hW

private theorem move_cost (a w : C → ℝ) (hw : ∀ c, 0 ≤ w c)
    (x y : ℝ) (side : C → Prop) [DecidablePred side]
    (half : 2 * (∑ c with side c, w c) ≤ ∑ c, w c)
    (farther : ∀ c, ¬side c → |x - a c| + |x - y| ≤ |y - a c|) :
    (∑ c, w c * |x - a c|) ≤ ∑ c, w c * |y - a c| := by
  have hi (c : C) :
      w c * |x - a c| + w c * |x - y| ≤ w c * |y - a c| +
        (if side c then 2 * w c * |x - y| else 0) := by
    by_cases h : side c
    · rw [ite_eq_left h]
      linarith only [mul_le_mul_of_nonneg_left (abs_sub_le x y (a c)) (hw c)]
    · rw [ite_eq_right h, add_zero, ← mul_add]
      exact mul_le_mul_of_nonneg_left (farther c h) (hw c)
  have h := sum_le_sum (s := univ) fun c _ ↦ hi c
  simp only [sum_add_distrib, ← sum_filter, ← sum_mul, ← mul_sum] at h
  linarith only [h, mul_le_mul_of_nonneg_right half (abs_nonneg (x-y))]

theorem IsMedian.minimizes {a w : C → ℝ} {x : ℝ} (h : IsMedian a w x)
    (hw : ∀ c, 0 ≤ w c) (y : ℝ) :
    (∑ c, w c * |x - a c|) ≤ ∑ c, w c * |y - a c| := by
  rcases le_total y x with hxy | hxy
  · refine move_cost a w hw x y (fun c ↦ a c < x) h.1 ?_
    intro c hc
    rw [abs_of_nonpos (sub_nonpos.mpr (le_of_not_gt hc)),
      abs_of_nonneg (sub_nonneg.mpr hxy)]
    linarith only [neg_le_abs (y - a c)]
  · refine move_cost a w hw x y (fun c ↦ x < a c) h.2 ?_
    intro c hc
    rw [abs_of_nonneg (sub_nonneg.mpr (le_of_not_gt hc)),
      abs_of_nonpos (sub_nonpos.mpr hxy)]
    linarith only [le_abs_self (y - a c)]

end Median

variable [Fintype D]

def distance (a y : D → ℝ) : ℝ := ∑ d, |y d - a d|

theorem distance_nonneg (a y : D → ℝ) : 0 ≤ distance a y :=
  sum_nonneg fun _ _ ↦ abs_nonneg _

def Grid (a : C → D → ℝ) (y : D → ℝ) : Prop := ∀ d, ∃ c, y d = a c d

omit [Fintype C] [Fintype D] in
theorem Grid.in_box {a : C → D → ℝ} {y L U : D → ℝ} (hy : Grid a y)
    (h : ∀ c d, a c d ∈ Set.Icc (L d) (U d)) : ∀ d, y d ∈ Set.Icc (L d) (U d) := by
  intro d
  obtain ⟨c, hc⟩ := hy d
  rw [hc]
  exact h c d

/-- Each coordinate can use a different customer's position. -/
theorem grid_minimizer [Nonempty C] (a : C → D → ℝ) (w : C → ℝ) (hw : ∀ c, 0 ≤ w c) :
    ∃ y, Grid a y ∧ ∀ z, (∑ c, w c * distance (a c) y) ≤ ∑ c, w c * distance (a c) z := by
  choose m hm using fun d ↦ exists_median (fun c ↦ a c d) w hw
  refine ⟨fun d ↦ a (m d) d, fun d ↦ ⟨m d, rfl⟩, ?_⟩
  intro z
  simp only [distance, mul_sum]
  conv_lhs => rw [sum_comm]
  conv_rhs => rw [sum_comm]
  exact sum_le_sum fun d _ ↦ (hm d).minimizes hw (z d)

/-- The continuous one-facility cost. Set weights outside a block to zero. -/
def blockCost (a : C → D → ℝ) (w : C → ℝ) : ℝ :=
  ⨅ y : D → ℝ, ∑ c, w c * distance (a c) y

theorem blockCost_le (a : C → D → ℝ) {w : C → ℝ} (hw : ∀ c, 0 ≤ w c) (y : D → ℝ) :
    blockCost a w ≤ ∑ c, w c * distance (a c) y := by
  refine ciInf_le ?_ y
  refine ⟨0, ?_⟩
  rintro _ ⟨z, rfl⟩
  exact sum_nonneg fun c _ ↦ mul_nonneg (hw c) (distance_nonneg _ _)

theorem blockCost_attained [Nonempty C] (a : C → D → ℝ) {w : C → ℝ} (hw : ∀ c, 0 ≤ w c) :
    ∃ y, Grid a y ∧ blockCost a w = ∑ c, w c * distance (a c) y := by
  obtain ⟨y, hg, hy⟩ := grid_minimizer a w hw
  exact ⟨y, hg, le_antisymm (blockCost_le a hw y) (le_ciInf hy)⟩

variable [Fintype F]

def splitCost (a : C → D → ℝ) (w : C → ℝ) (b : C → F → ℝ) (y : F → D → ℝ) : ℝ :=
  ∑ c, ∑ k, w c * b c k * distance (a c) (y k)

def reduced (a : C → D → ℝ) (w : C → ℝ) (b : C → F → ℝ) : ℝ :=
  ∑ k, blockCost a (fun c ↦ w c * b c k)

/-- Fixing even a fractional allocation leaves independent median problems. -/
theorem reduced_le (a : C → D → ℝ) {w : C → ℝ} (hw : ∀ c, 0 ≤ w c)
    {b : C → F → ℝ} (hb : ∀ c k, 0 ≤ b c k) (y : F → D → ℝ) :
    reduced a w b ≤ splitCost a w b y := by
  unfold splitCost
  rw [sum_comm]
  exact sum_le_sum fun k _ ↦ blockCost_le a (fun c ↦ mul_nonneg (hw c) (hb c k)) (y k)

theorem reduced_attained [Nonempty C] (a : C → D → ℝ) {w : C → ℝ} (hw : ∀ c, 0 ≤ w c)
    {b : C → F → ℝ} (hb : ∀ c k, 0 ≤ b c k) :
    ∃ y, (∀ k, Grid a (y k)) ∧ reduced a w b = splitCost a w b y := by
  choose y hy he using fun k ↦ blockCost_attained a (fun c ↦ mul_nonneg (hw c) (hb c k))
  refine ⟨y, hy, ?_⟩
  unfold splitCost
  rw [sum_comm]
  exact sum_congr rfl fun k _ ↦ he k

def Simplex (b : C → F → ℝ) : Prop :=
  (∀ c k, 0 ≤ b c k) ∧ ∀ c, ∑ k, b c k = 1

def Capacity (q : C → ℝ) (Q : ℝ) (b : C → F → ℝ) : Prop :=
  ∀ k, (∑ c, q c * b c k) ≤ Q

/-- The split model reduces to minimal patterns and a tuple of grid sites.
No injectivity constraint is imposed on the tuple. -/
theorem split_grid [Nonempty C] [Preorder Z] (a : C → D → ℝ) {L U : D → ℝ}
    (hbox : ∀ c d, a c d ∈ Set.Icc (L d) (U d)) (q : C → ℝ) (Q : ℝ)
    (scenarios : Finset Z) (w : Z → C → ℝ)
    (hw : ∀ z c, 0 ≤ w z c) (hmono : Monotone w) (r : ℝ) :
    (∃ z ∈ scenarios, ∃ (b : C → F → ℝ) (y : F → D → ℝ), Simplex b ∧
      Capacity q Q b ∧ (∀ k d, y k d ∈ Set.Icc (L d) (U d)) ∧ splitCost a (w z) b y ≤ r) ↔
    (∃ p, Minimal (· ∈ scenarios) p ∧ ∃ (b : C → F → ℝ) (g : F → D → ℝ),
      Simplex b ∧ Capacity q Q b ∧ (∀ k, Grid a (g k)) ∧ splitCost a (w p) b g ≤ r) := by
  constructor
  · rintro ⟨z, hz, b, y, hb, hcap, _, hr⟩
    obtain ⟨p, hp, hmin⟩ := scenarios.exists_le_minimal hz
    obtain ⟨g, hg, he⟩ := reduced_attained a (hw p) hb.1
    refine ⟨p, hmin, b, g, hb, hcap, hg, he.ge.trans ((reduced_le a (hw p) hb.1 y).trans ?_)⟩
    refine le_trans ?_ hr
    exact sum_le_sum fun c _ ↦ sum_le_sum fun k _ ↦ mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right (hmono hp c) (hb.1 c k)) (distance_nonneg _ _)
  · rintro ⟨p, hp, b, g, hb, hcap, hg, hr⟩
    exact ⟨p, hp.1, b, g, hb, hcap, fun k ↦ (hg k).in_box hbox, hr⟩

/-- A transportation lower bound. Each customer price may be any lower
bound on its cost plus the facility price times its demand. -/
theorem transport_prices (a : C → D → ℝ) (y : F → D → ℝ) (w : C → ℝ)
    {q : C → ℝ} {Q : ℝ} {b : C → F → ℝ} (hb : Simplex b) (hcap : Capacity q Q b)
    (price : F → ℝ) (value : C → ℝ) (hp : ∀ k, 0 ≤ price k)
    (hv : ∀ c k, value c ≤ w c * distance (a c) (y k) + q c * price k) :
    (∑ c, value c) - Q * ∑ k, price k ≤ splitCost a w b y := by
  have h (c) : value c ≤ (∑ k, w c * b c k * distance (a c) (y k)) +
      ∑ k, (q c * b c k) * price k := by
    rw [← sum_add_distrib]
    calc
      _ = ∑ k, value c * b c k := by rw [← mul_sum, hb.2, mul_one]
      _ ≤ _ := sum_le_sum fun k _ ↦ by
        linarith only [mul_le_mul_of_nonneg_right (hv c k) (hb.1 c k)]
  have ht := sum_le_sum (s := univ) fun c _ ↦ h c
  rw [sum_add_distrib] at ht
  refine sub_le_iff_le_add.mpr (ht.trans (add_le_add le_rfl ?_))
  rw [sum_comm, mul_sum]
  exact sum_le_sum fun k _ ↦ by
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (hcap k) (hp k)

/-- Clip negative entries to zero and normalize each customer's row. -/
def normalize (b : C → F → ℝ) (c : C) (k : F) : ℝ :=
  max (b c k) 0 / ∑ j, max (b c j) 0

omit [Fintype C] in
theorem mass_lower {b : F → ℝ} {η : ℝ} (hs : |(∑ k, b k) - 1| ≤ η) :
    1 - η ≤ ∑ k, max (b k) 0 := by
  refine le_trans (b := ∑ k, b k) (by linarith [(abs_le.mp hs).1]) ?_
  exact sum_le_sum fun _ _ ↦ le_max_left _ _

omit [Fintype C] in
theorem normalized_simplex {b : C → F → ℝ} {η : C → ℝ}
    (hη : ∀ c, η c < 1) (hs : ∀ c, |(∑ k, b c k) - 1| ≤ η c) :
    Simplex (normalize b) := by
  have h (c) := (sub_pos.mpr (hη c)).trans_le (mass_lower (hs c))
  constructor
  · exact fun c k ↦ div_nonneg (le_max_right _ _) (h c).le
  · intro c
    unfold normalize
    rw [← sum_div, div_self (h c).ne']

omit [Fintype D] in
/-- The split capacity Q_S. Here Q already includes the largest accepted
capacity residual and M bounds every simplex residual. -/
theorem normalized_capacity {q : C → ℝ} (hq : ∀ c, 0 ≤ q c) {Q β M : ℝ}
    {b : C → F → ℝ} (hcap : Capacity q Q b) (hβ : 0 ≤ β) (hb : ∀ c k, -β ≤ b c k)
    (hM : M < 1) (hs : ∀ c, |(∑ k, b c k) - 1| ≤ M) :
    Capacity q ((Q + β * ∑ c, q c) / (1-M)) (normalize b) := by
  intro k
  have hm := sub_pos.mpr hM
  have h (c) : q c * normalize b c k ≤ (q c * b c k + β * q c) / (1-M) := by
    unfold normalize
    refine (mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_left (le_max_right _ _) hm (mass_lower (hs c))) (hq c)).trans ?_
    rw [← mul_div_assoc]
    refine div_le_div_of_nonneg_right ?_ hm.le
    have ht : max (b c k) 0 ≤ b c k + β :=
      max_le (le_add_of_nonneg_right hβ) (by linarith [hb c k])
    linarith only [mul_le_mul_of_nonneg_left ht (hq c)]
  refine (sum_le_sum fun c _ ↦ h c).trans ?_
  rw [← sum_div, sum_add_distrib, ← mul_sum]
  exact div_le_div_of_nonneg_right (add_le_add_left (hcap k) _) hm.le

variable [DecidableEq F]

def assign (f : C → F) (c : C) (k : F) : ℝ := if f c = k then 1 else 0

omit [Fintype C] in
theorem assign_simplex (f : C → F) : Simplex (assign f) := by
  constructor
  · intro c k
    unfold assign
    split <;> simp
  · intro c
    simp [assign]

theorem single_cost (a : C → D → ℝ) (w : C → ℝ) (f : C → F) (y : F → D → ℝ) :
    splitCost a w (assign f) y = ∑ c, w c * distance (a c) (y (f c)) := by
  simp [splitCost, assign, mul_ite, ite_mul]

/-- One labelled block per facility. Empty blocks cost zero. -/
def partitionCost (a : C → D → ℝ) (w : C → ℝ) (f : C → F) : ℝ :=
  reduced a w (assign f)

theorem single_floor (a : C → D → ℝ) {w w' : C → ℝ}
    (hw : ∀ c, 0 ≤ w c) (hle : w ≤ w') (f : C → F) (y : F → D → ℝ) :
    partitionCost a w f ≤ splitCost a w' (assign f) y := by
  refine (reduced_le a hw (assign_simplex f).1 y).trans ?_
  rw [single_cost, single_cost]
  exact sum_le_sum fun c _ ↦ mul_le_mul_of_nonneg_right (hle c) (distance_nonneg _ _)

/-- A sublevel of the single-source model is nonempty exactly when the
finite search over minimal feasible scenarios and admissible partitions
finds such a point. The feasible scenario family need not be upward closed. -/
theorem single_source [Nonempty C] [Preorder Z] (a : C → D → ℝ) {L U : D → ℝ}
    (hbox : ∀ c d, a c d ∈ Set.Icc (L d) (U d)) (q : C → ℝ) (Q : ℝ)
    (scenarios : Finset Z) (w : Z → C → ℝ)
    (hw : ∀ z c, 0 ≤ w z c) (hmono : Monotone w) (r : ℝ) :
    (∃ z ∈ scenarios, ∃ (f : C → F) (y : F → D → ℝ),
      Capacity q Q (assign f) ∧ (∀ k d, y k d ∈ Set.Icc (L d) (U d)) ∧
      splitCost a (w z) (assign f) y ≤ r) ↔
    (∃ p, Minimal (· ∈ scenarios) p ∧ ∃ f : C → F,
      Capacity q Q (assign f) ∧ partitionCost a (w p) f ≤ r) := by
  constructor
  · rintro ⟨z, hz, f, y, hcap, _, hr⟩
    obtain ⟨p, hp, hmin⟩ := scenarios.exists_le_minimal hz
    exact ⟨p, hmin, f, hcap, (single_floor a (hw p) (hmono hp) f y).trans hr⟩
  · rintro ⟨p, hp, f, hcap, hr⟩
    obtain ⟨y, hy, he⟩ := reduced_attained a (hw p) (assign_simplex f).1
    exact ⟨p, hp.1, f, y, hcap, fun k ↦ (hy k).in_box hbox, he.ge.trans hr⟩

/-- Sending each customer to a nearest facility proves the cluster floor.
There is no capacity guarantee on the resulting partition. -/
theorem split_floor [Nonempty F] (a : C → D → ℝ) {w w' : C → ℝ}
    (hw : ∀ c, 0 ≤ w c) (hle : w ≤ w') {b : C → F → ℝ} (hb : Simplex b)
    (y : F → D → ℝ) : ∃ f : C → F, partitionCost a w f ≤ splitCost a w' b y := by
  choose f _ hf using fun c ↦ exists_min_image univ
    (fun k ↦ distance (a c) (y k)) univ_nonempty
  refine ⟨f, (single_floor a hw hle f y).trans ?_⟩
  rw [single_cost]
  refine sum_le_sum fun c _ ↦ ?_
  calc
    _ = ∑ k, w' c * b c k * distance (a c) (y (f c)) := by
      rw [← sum_mul, ← mul_sum, hb.2, mul_one]
    _ ≤ _ := sum_le_sum fun k _ ↦ mul_le_mul_of_nonneg_left (hf c k (mem_univ k))
      (mul_nonneg ((hw c).trans (hle c)) (hb.1 c k))

/-- Without capacities the cluster floor is exact, even with split demand. -/
theorem uncapacitated [Nonempty C] [Nonempty F] (a : C → D → ℝ) {L U : D → ℝ}
    (hbox : ∀ c d, a c d ∈ Set.Icc (L d) (U d)) {w : C → ℝ}
    (hw : ∀ c, 0 ≤ w c) (r : ℝ) :
    (∃ (b : C → F → ℝ) (y : F → D → ℝ), Simplex b ∧
      (∀ k d, y k d ∈ Set.Icc (L d) (U d)) ∧ splitCost a w b y ≤ r) ↔
    (∃ f : C → F, partitionCost a w f ≤ r) := by
  constructor
  · rintro ⟨b, y, hb, _, hr⟩
    obtain ⟨f, hf⟩ := split_floor a hw le_rfl hb y
    exact ⟨f, hf.trans hr⟩
  · rintro ⟨f, hf⟩
    obtain ⟨y, hy, he⟩ := reduced_attained a hw (assign_simplex f).1
    exact ⟨assign f, y, assign_simplex f, fun k ↦ (hy k).in_box hbox, he.ge.trans hf⟩

section Acceptance

/-! The following bounds start with a rounded feasible scenario, projected
positions, and the residual bounds of `details.tex`. No sign assumption on the
accepted distance variable is needed. -/

/-- Per-customer bounds for a model weight `w`. The cost and link row
allowances are combined in `rowLoss`. -/
structure Allowance (w : ℝ) where
  raw : ℝ
  W : ℝ
  Ω : ℝ
  D : ℝ
  e : ℝ
  σ : ℝ
  rowLoss : ℝ
  nonneg : 0 ≤ w
  weightUpper : w ≤ W
  rawNonneg : 0 ≤ raw
  rawUpper : raw ≤ Ω
  weightLower : w - e ≤ raw
  weightError : 0 ≤ e
  distanceError : 0 ≤ σ

namespace Allowance
variable {w : ℝ} (u : Allowance w)

/-- If a fraction `η` of the mass may be missing and the weighted sum of
distances can lose `gap`, this is the charge against the model cost. -/
def loss (η gap : ℝ) : ℝ := u.D * (η * u.W + u.e) + u.Ω * gap + u.rowLoss

private theorem pay {η gap d s t v : ℝ} (hη : η ∈ Set.Icc (0:ℝ) 1)
    (hd : d ∈ Set.Icc (0:ℝ) u.D) (hs : 1 - η ≤ s)
    (hgap : 0 ≤ gap) (ht : s * d - gap ≤ t) (hv : u.raw * t ≤ v + u.rowLoss) :
    w * d - u.loss η gap ≤ v := by
  have hm : w - (η * u.W + u.e) ≤ u.raw * s := by
    linarith only [mul_le_mul_of_nonneg_left hs u.rawNonneg,
      mul_le_mul_of_nonneg_right u.weightLower (sub_nonneg.mpr hη.2),
      mul_le_mul_of_nonneg_left u.weightUpper hη.1, mul_nonneg hη.1 u.weightError]
  have he := add_nonneg (mul_nonneg hη.1 (u.nonneg.trans u.weightUpper)) u.weightError
  unfold loss
  linarith only [hv, mul_le_mul_of_nonneg_right hm hd.1, mul_le_mul_of_nonneg_right hd.2 he,
    mul_le_mul_of_nonneg_left ht u.rawNonneg, mul_le_mul_of_nonneg_right u.rawUpper hgap]

/-- One active entry of the binary allocation. -/
theorem binary_charge {ε d b δ v : ℝ} (hε : ε ∈ Set.Icc (0:ℝ) 1)
    (hd : d ∈ Set.Icc (0:ℝ) u.D) (hb : |b - 1| ≤ ε)
    (hδ : d - u.σ ≤ δ) (hv : u.raw * b * δ ≤ v + u.rowLoss) :
    w * d - u.loss ε ((1+ε) * u.σ) ≤ v := by
  obtain ⟨hl, hu⟩ := abs_le.mp hb
  rw [mul_assoc] at hv
  refine u.pay hε hd (show 1 - ε ≤ b by linarith) ?_ ?_ hv
  · exact mul_nonneg (by linarith [hε.1]) u.distanceError
  · linarith only [mul_le_mul_of_nonneg_left hδ (show 0 ≤ b by linarith [hε.2]),
      mul_le_mul_of_nonneg_right hu u.distanceError]

omit [DecidableEq F] in
/-- For split demand, charge the negative entries separately. The reference
distance can be any lower bound on the average for the clipped allocation. -/
theorem split_charge {η β A d v : ℝ} (hη : η ∈ Set.Icc (0:ℝ) 1)
    (hβ : 0 ≤ β) (hA : 0 ≤ A) (hd : d ∈ Set.Icc (0:ℝ) u.D)
    {b δ : F → ℝ} (hb : ∀ k, -β ≤ b k) (hs : |(∑ k, b k) - 1| ≤ η)
    {dist : F → ℝ} (hmass : (∑ k, max (b k) 0) * d ≤ ∑ k, max (b k) 0 * dist k)
    (hδ : ∀ k, dist k - u.σ ≤ δ k) (hu : ∀ k, δ k ≤ A)
    (hv : u.raw * (∑ k, b k * δ k) ≤ v + u.rowLoss) :
    w * d - u.loss η ((1 + η + Fintype.card F * β) * u.σ + Fintype.card F * β * A) ≤ v := by
  let pos := fun k ↦ max (b k) 0
  have hp (k) : 0 ≤ pos k := le_max_right _ _
  have ht (k) : pos k ≤ b k + β := max_le (le_add_of_nonneg_right hβ) (by linarith [hb k])
  have hsu := (abs_le.mp hs).2
  have hm : 1 - η ≤ ∑ k, pos k := mass_lower hs
  have hB : (∑ k, pos k) ≤ 1 + η + Fintype.card F * β := by
    refine (sum_le_sum (s := univ) fun k _ ↦ ht k).trans ?_
    rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul]
    exact add_le_add_left (by linarith) _
  refine u.pay hη hd hm ?_ ?_ hv
  · have hk : 0 ≤ (Fintype.card F : ℝ) * β := mul_nonneg (Nat.cast_nonneg _) hβ
    exact add_nonneg (mul_nonneg (by linarith [hη.1]) u.distanceError) (mul_nonneg hk hA)
  · have term (k) : pos k * dist k - pos k * u.σ - β * A ≤ b k * δ k := by
      have hn : 0 ≤ pos k - b k := sub_nonneg.mpr (le_max_left _ _)
      linarith only [mul_le_mul_of_nonneg_left (hδ k) (hp k),
        mul_le_mul_of_nonneg_left (hu k) hn, mul_le_mul_of_nonneg_right (ht k) hA]
    have hsum := sum_le_sum (s := univ) fun k _ ↦ term k
    rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, sum_const, card_univ, nsmul_eq_mul] at hsum
    change (∑ k, pos k) * d ≤ ∑ k, pos k * dist k at hmass
    linarith only [hsum, hmass, mul_le_mul_of_nonneg_right hB u.distanceError]

end Allowance

omit [Fintype D] [Fintype F] in
/-- A uniform bound on the rounded load, using the raw capacity row with
its allowance already included in `Q`. -/
theorem rounded_capacity {q : C → ℝ} (hq : ∀ c, 0 ≤ q c) {Q ε : ℝ}
    {b : C → F → ℝ} (hcap : Capacity q Q b) {f : C → F}
    (herr : ∀ c k, |b c k - assign f c k| ≤ ε) :
    Capacity q (Q + ε * ∑ c, q c) (assign f) := by
  intro k
  have h (c) : q c * assign f c k ≤ q c * b c k + ε * q c := by
    linarith only [mul_le_mul_of_nonneg_left (abs_le.mp (herr c k)).1 (hq c)]
  refine (sum_le_sum fun c _ ↦ h c).trans ?_
  rw [sum_add_distrib, ← mul_sum]
  exact add_le_add_left (hcap k) _

/-- The rounded single-source assignment fits the enlarged capacity.
A minimal scenario and any base weight vector below the rounded scenario
both give bounds after the same objective charge. -/
theorem accepted_binary [Preorder Z] (a : C → D → ℝ) (y : F → D → ℝ)
    {q : C → ℝ} (hq : ∀ c, 0 ≤ q c) {Q ε : ℝ} (hε : ε ∈ Set.Icc (0:ℝ) 1)
    {b δ : C → F → ℝ} (hcap : Capacity q Q b) {f : C → F}
    (herr : ∀ c k, |b c k - assign f c k| ≤ ε)
    {scenarios : Finset Z} {z : Z} (hz : z ∈ scenarios) {w : Z → C → ℝ}
    (hw : ∀ p c, 0 ≤ w p c) (hmono : Monotone w)
    {base : C → ℝ} (hbase : ∀ c, 0 ≤ base c) (hle : base ≤ w z)
    (u : ∀ c, Allowance (w z c)) (v : C → ℝ)
    (hd : ∀ c, distance (a c) (y (f c)) ≤ (u c).D)
    (hδ : ∀ c, distance (a c) (y (f c)) - (u c).σ ≤ δ c (f c))
    (hv : ∀ c, (u c).raw * b c (f c) * δ c (f c) ≤ v c + (u c).rowLoss) :
    Capacity q (Q + ε * ∑ c, q c) (assign f) ∧
    ∃ p, Minimal (· ∈ scenarios) p ∧
      max (partitionCost a (w p) f) (partitionCost a base f) -
        (∑ c, (u c).loss ε ((1+ε) * (u c).σ)) ≤ ∑ c, v c := by
  obtain ⟨p, hp, hmin⟩ := scenarios.exists_le_minimal hz
  refine ⟨rounded_capacity hq hcap herr, p, hmin, ?_⟩
  have hpart := max_le (single_floor a (hw p) (hmono hp) f y)
    (single_floor a hbase hle f y)
  refine (sub_le_sub_right hpart _).trans ?_
  rw [single_cost, ← sum_sub_distrib]
  refine sum_le_sum fun c _ ↦ (u c).binary_charge hε
    ⟨distance_nonneg _ _, hd c⟩ ?_ (hδ c) (hv c)
  simpa [assign] using herr c (f c)

/-- A split point also pays for an entire partition after accounting for
negative entries, but its nearest-facility assignment may violate capacities. -/
theorem accepted_split [Nonempty F] (a : C → D → ℝ) (y : F → D → ℝ)
    {w base : C → ℝ} (hbase : ∀ c, 0 ≤ base c) (hle : base ≤ w)
    (u : ∀ c, Allowance (w c)) (v : C → ℝ)
    {b δ : C → F → ℝ} {η A : C → ℝ} {β : ℝ}
    (hη : ∀ c, η c ∈ Set.Icc (0:ℝ) 1) (hβ : 0 ≤ β) (hA : ∀ c, 0 ≤ A c)
    (hd : ∀ c k, distance (a c) (y k) ≤ (u c).D)
    (hb : ∀ c k, -β ≤ b c k) (hs : ∀ c, |(∑ k, b c k) - 1| ≤ η c)
    (hδ : ∀ c k, distance (a c) (y k) - (u c).σ ≤ δ c k)
    (hu : ∀ c k, δ c k ≤ A c)
    (hv : ∀ c, (u c).raw * (∑ k, b c k * δ c k) ≤ v c + (u c).rowLoss) :
    ∃ f : C → F, partitionCost a base f -
      (∑ c, (u c).loss (η c) ((1 + η c + Fintype.card F * β) * (u c).σ +
        Fintype.card F * β * A c)) ≤ ∑ c, v c := by
  choose f _ hf using fun c ↦ exists_min_image univ
    (fun k ↦ distance (a c) (y k)) univ_nonempty
  refine ⟨f, (sub_le_sub_right (single_floor a hbase hle f y) _).trans ?_⟩
  rw [single_cost, ← sum_sub_distrib]
  refine sum_le_sum fun c _ ↦ (u c).split_charge (hη c) hβ (hA c)
    ⟨distance_nonneg _ _, hd c _⟩ (hb c) (hs c) ?_ (hδ c) (hu c) (hv c)
  rw [sum_mul]
  exact sum_le_sum fun k _ ↦ mul_le_mul_of_nonneg_left (hf c k (mem_univ k)) (le_max_right _ _)

omit [DecidableEq F] in
/-- Normalizing the positive entries also proves the split bound with
capacities. Apply `split_grid` to this feasible allocation to restrict the
locations and scenarios while preserving the bound. -/
theorem accepted_transport (a : C → D → ℝ) (y : F → D → ℝ)
    {w : C → ℝ} (u : ∀ c, Allowance (w c)) (v : C → ℝ)
    {b δ : C → F → ℝ} {η A q : C → ℝ} {β Q M : ℝ}
    (hq : ∀ c, 0 ≤ q c) (hcap : Capacity q Q b) (hM : M < 1)
    (hη : ∀ c, η c ∈ Set.Icc (0:ℝ) M) (hβ : 0 ≤ β) (hA : ∀ c, 0 ≤ A c)
    (hd : ∀ c k, distance (a c) (y k) ≤ (u c).D)
    (hb : ∀ c k, -β ≤ b c k) (hs : ∀ c, |(∑ k, b c k) - 1| ≤ η c)
    (hδ : ∀ c k, distance (a c) (y k) - (u c).σ ≤ δ c k)
    (hu : ∀ c k, δ c k ≤ A c)
    (hv : ∀ c, (u c).raw * (∑ k, b c k * δ c k) ≤ v c + (u c).rowLoss) :
    Simplex (normalize b) ∧ Capacity q ((Q + β * ∑ c, q c) / (1-M)) (normalize b) ∧
    splitCost a w (normalize b) y -
      (∑ c, (u c).loss (η c) ((1 + η c + Fintype.card F * β) * (u c).σ +
        Fintype.card F * β * A c)) ≤ ∑ c, v c := by
  have hlt (c) := (hη c).2.trans_lt hM
  have ha := normalized_simplex hlt hs
  refine ⟨ha, normalized_capacity hq hcap hβ hb hM (fun c ↦ (hs c).trans (hη c).2), ?_⟩
  unfold splitCost
  rw [← sum_sub_distrib]
  refine sum_le_sum fun c _ ↦ ?_
  simp only [mul_assoc (w c), ← mul_sum]
  refine (u c).split_charge ⟨(hη c).1, (hlt c).le⟩ hβ (hA c) ⟨?_, ?_⟩
    (hb c) (hs c) ?_ (hδ c) (hu c) (hv c)
  · exact sum_nonneg fun k _ ↦ mul_nonneg (ha.1 c k) (distance_nonneg _ _)
  · calc
      _ ≤ ∑ k, normalize b c k * (u c).D :=
        sum_le_sum fun k _ ↦ mul_le_mul_of_nonneg_left (hd c k) (ha.1 c k)
      _ = _ := by rw [← sum_mul, ha.2, one_mul]
  · have hm := (sub_pos.mpr (hlt c)).trans_le (mass_lower (hs c))
    rw [mul_sum]
    exact sum_le_sum fun k _ ↦ by
      rw [← mul_assoc, normalize, mul_div_cancel₀ _ hm.ne']

end Acceptance

end Minlp.LocationAllocation
