module

public import Mathlib.Analysis.Convex.Function
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Station patterns for shared service

Supplement A, `shared-service-models`. A pattern records the assignment binaries
as a set and the packing row as an optional active mode. The continuous model
keeps the station service and the active utilization. The off links force all
other utilizations to zero. Each result concerns exact real arithmetic.
-/

namespace Minlp.StationPatterns
noncomputable section
open Finset

def response (A c ℓ D : ℝ) := max ℓ (c * D / (A - D))

section Supports

variable {A c ℓ F x y : ℝ}

/-- Tangent to the rational branch. The residual is a nonnegative square
divided by strictly positive factors. -/
theorem rational_tangent (hA : 0 < A) (hc : 0 < c) (hx : x < A) (hy : y < A) :
    c*x/(A-x) + c*A/(A-x)^2 * (y-x) ≤ c*y/(A-y) := by
  have hx' := sub_pos.mpr hx
  have hy' := sub_pos.mpr hy
  apply sub_nonneg.mp
  rw [show c*y/(A-y) - (c*x/(A-x) + c*A/(A-x)^2 * (y-x)) =
    c*A*(y-x)^2 / ((A-x)^2*(A-y)) by field_simp; ring]
  positivity

theorem tangent (hA : 0 < A) (hc : 0 < c) (hF : 0 < F) (hx : x < A) (hy : y < A) :
    F * (c*x/(A-x) - c*A/(A-x)^2 * x) + F * (c*A/(A-x)^2) * y ≤
      F * response A c ℓ y := by
  rw [show F * (c*x/(A-x) - c*A/(A-x)^2 * x) + F * (c*A/(A-x)^2) * y =
    F * (c*x/(A-x) + c*A/(A-x)^2 * (y-x)) by ring]
  exact mul_le_mul_of_nonneg_left
    ((rational_tangent hA hc hx hy).trans (le_max_right _ _)) hF.le

theorem monotone_service (hA : 0 < A) (hc : 0 < c) (hF : 0 < F) :
    MonotoneOn (fun D => F * response A c ℓ D) (Set.Iio A) := by
  intro x hx y hy hxy
  apply mul_le_mul_of_nonneg_left _ hF.le
  apply max_le_max le_rfl
  rw [div_le_div_iff₀ (sub_pos.mpr hx) (sub_pos.mpr hy)]
  nlinarith only [mul_nonneg (mul_pos hc hA).le (sub_nonneg.mpr hxy)]

theorem convex_service (hA : 0 < A) (hc : 0 < c) (hF : 0 < F) :
    ConvexOn ℝ (Set.Iio A) (fun D => F * response A c ℓ D) := by
  have h : ConvexOn ℝ (Set.Iio A) (fun D => c*D/(A-D)) := by
    refine ⟨convex_Iio _, ?_⟩
    intro x hx y hy u v hu hv huv
    have hz : u*x + v*y < A := convex_Iio A hx hy hu hv huv
    let z := u*x + v*y
    let slope := c*A/(A-z)^2
    simp only [smul_eq_mul]
    calc
      c*z/(A-z) = (u+v)*(c*z/(A-z)) + slope*(u*x+v*y - (u+v)*z) := by
        rw [huv]; simp [z]
      _ = u*(c*z/(A-z) + slope*(x-z)) + v*(c*z/(A-z) + slope*(y-z)) := by ring
      _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left (rational_tangent hA hc hz hx) hu)
        (mul_le_mul_of_nonneg_left (rational_tangent hA hc hz hy) hv)
  exact ((convexOn_const ℓ h.1).sup h).smul hF.le

end Supports

/-- The four encodings of the capacity row. -/
inductive Form where
  | ratio | plain | switched | perspective

def capacity (form : Form) (α c s t y : ℝ) : Prop :=
  match form with
  | .ratio => t ≤ α*s/(c+s)
  | .plain => s*t + c*t - α*s ≤ 0
  | .switched => s*t + c*t - α*s*y ≤ 0
  | .perspective => s*t + c*t*y - α*s*y ≤ 0

theorem active (form : Form) {α c s t : ℝ} (hc : 0 < c) (hs : 0 ≤ s) :
    capacity form α c s t 1 ↔ (c+s)*t ≤ α*s := by
  cases form <;> simp [capacity, le_div_iff₀ (add_pos_of_pos_of_nonneg hc hs),
    mul_add, add_comm, mul_comm]

theorem inactive (form : Form) {α c s t M : ℝ} (hα : 0 < α) (hc : 0 < c)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hoff : t ≤ M * 0) :
    t = 0 ∧ capacity form α c s t 0 := by
  rw [mul_zero] at hoff
  have h := ht.antisymm' hoff
  subst t
  cases form <;> simp [capacity, mul_nonneg hα.le hs,
    div_nonneg (mul_nonneg hα.le hs) (add_nonneg hc.le hs)]

structure Mode where
  K : ℝ
  α : ℝ
  c : ℝ
  M : ℝ
  b : ℝ
  Kpos : 0 < K
  apos : 0 < α
  cpos : 0 < c
  form : Form

/-- `M` includes the optional utilization bound. The upper bound on service
may be absent, in which case `upper` is the whole real line. -/
structure Station (I M : Type*) where
  d : I → ℝ
  dpos : ∀ i, 0 < d i
  a : I → ℝ
  mode : M → Mode
  ℓ : ℝ
  lower : 0 ≤ ℓ
  upper : Set ℝ
  down : ∀ {x y}, x ≤ y → y ∈ upper → x ∈ upper
  bounds : ℓ ∈ upper
  F : ℝ
  rate : 0 < F
  loadEq : Prop

abbrev Pattern (I M : Type*) := Finset I × Option M

variable {I M J : Type*}

namespace Station

variable (j : Station I M)

def load (S : Finset I) := ∑ i ∈ S, j.d i

theorem load_nonneg (S : Finset I) : 0 ≤ j.load S :=
  sum_nonneg fun i _ => (j.dpos i).le

def feasible (p : Pattern I M) (t s : ℝ) : Prop :=
  j.ℓ ≤ s ∧ s ∈ j.upper ∧ 0 ≤ t ∧
  match p.2 with
  | none => t = 0 ∧ j.load p.1 ≤ 0
  | some k =>
    let m := j.mode k
    t ≤ m.M ∧ j.load p.1 ≤ m.K*t ∧ (j.loadEq → j.load p.1 = m.K*t) ∧
      capacity m.form m.α m.c s t 1

def bestT (p : Pattern I M) : ℝ :=
  match p.2 with
  | none => 0
  | some k => j.load p.1 / (j.mode k).K

def bestS (p : Pattern I M) : ℝ :=
  match p.2 with
  | none => j.ℓ
  | some k =>
    let m := j.mode k
    response (m.K*m.α) m.c j.ℓ (j.load p.1)

def allowed (p : Pattern I M) : Prop :=
  match p.2 with
  | none => p.1 = ∅
  | some k =>
    let m := j.mode k
    j.load p.1 < m.K*m.α ∧ j.bestT p ≤ m.M ∧ j.bestS p ∈ j.upper

def cost (p : Pattern I M) (s : ℝ) :=
  (∑ i ∈ p.1, j.a i) + (match p.2 with | none => 0 | some k => (j.mode k).b) + j.F*s

def value (p : Pattern I M) := j.cost p (j.bestS p)

/-- The load row and capacity law bound the service and exclude the pole. -/
theorem least {p : Pattern I M} {t s : ℝ} (h : j.feasible p t s) :
    j.allowed p ∧ j.bestT p ≤ t ∧ j.bestS p ≤ s := by
  obtain ⟨S, _ | k⟩ := p
  · obtain ⟨hs, _, ht, _, hD⟩ := h
    have hS : S = ∅ := by
      by_contra hne
      exact (sum_pos (fun i _ => j.dpos i) (nonempty_iff_ne_empty.mpr hne)).not_ge hD
    exact ⟨hS, ht, hs⟩
  · let m := j.mode k
    let D := j.load S
    obtain ⟨hs, hu, _, ht, hD, _, hrow⟩ := h
    have hs0 := j.lower.trans hs
    have hcap : (m.c+s)*t ≤ m.α*s := (active _ m.cpos hs0).mp hrow
    have h1 := mul_le_mul_of_nonneg_left hD (add_nonneg m.cpos.le hs0)
    have h2 := mul_le_mul_of_nonneg_left hcap m.Kpos.le
    have h3 : m.c*D ≤ s*(m.K*m.α-D) := by
      change (m.c+s)*D ≤ (m.c+s)*(m.K*t) at h1
      nlinarith only [h1, h2]
    have hlt : D < m.K*m.α := by
      by_contra! hle
      have hpos := mul_pos m.cpos ((mul_pos m.Kpos m.apos).trans_le hle)
      exact hpos.not_ge (h3.trans (mul_nonpos_of_nonneg_of_nonpos hs0 (sub_nonpos.mpr hle)))
    have ht' : D / m.K ≤ t := (div_le_iff₀ m.Kpos).mpr (by rw [mul_comm]; exact hD)
    have hs' : response (m.K*m.α) m.c j.ℓ D ≤ s :=
      max_le hs ((div_le_iff₀ (sub_pos.mpr hlt)).mpr h3)
    exact ⟨⟨hlt, ht'.trans ht, j.down hs' hu⟩, ht', hs'⟩

theorem attained {p : Pattern I M} (h : j.allowed p) :
    j.feasible p (j.bestT p) (j.bestS p) := by
  obtain ⟨S, _ | k⟩ := p
  · change S = ∅ at h
    subst S
    exact ⟨le_rfl, j.bounds, le_rfl, rfl, by simp [load]⟩
  · let m := j.mode k
    let D := j.load S
    let s := response (m.K*m.α) m.c j.ℓ D
    let t := D / m.K
    obtain ⟨hlt, ht, hu⟩ := h
    have hs : j.ℓ ≤ s := le_max_left _ _
    have heq : m.K*t = D := mul_div_cancel₀ D m.Kpos.ne'
    refine ⟨hs, hu, div_nonneg (j.load_nonneg S) m.Kpos.le, ht, heq.ge,
      fun _ => heq.symm, (active _ m.cpos (j.lower.trans hs)).mpr ?_⟩
    have h3 : m.c*D ≤ s*(m.K*m.α-D) := (div_le_iff₀ (sub_pos.mpr hlt)).mp (le_max_right _ _)
    apply le_of_mul_le_mul_left _ m.Kpos
    change m.K*((m.c+s)*t) ≤ m.K*(m.α*s)
    rw [mul_left_comm, heq]
    nlinarith only [h3]

theorem exact_value (p : Pattern I M) :
    j.allowed p ↔ (∃ t s, j.feasible p t s ∧ j.cost p s = j.value p) ∧
      ∀ t s, j.feasible p t s → j.value p ≤ j.cost p s := by
  constructor
  · intro h
    refine ⟨⟨_, _, j.attained h, rfl⟩, fun t s h' => ?_⟩
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (j.least h').2.2 j.rate.le)
  · rintro ⟨⟨t, s, h, _⟩, _⟩
    exact (j.least h).1

end Station

/-- Pricing bound for a node with forced items `S` and free items `R`.
The chosen free items `W` can satisfy additional constraints. The estimate
uses any affine lower support, including the constant and tangent supports. -/
theorem pricing [DecidableEq I] (j : Station I M) (k : M) (π : I → ℝ)
    {S W R : Finset I} (hd : Disjoint S W) (hw : W ⊆ R) {A g : ℝ}
    (support : ∀ D, 0 ≤ D → D < (j.mode k).K*(j.mode k).α →
      A + g*D ≤ j.F * response ((j.mode k).K*(j.mode k).α) (j.mode k).c j.ℓ D)
    (h : j.allowed (S ∪ W, some k)) :
    (j.mode k).b + (∑ i ∈ S, (j.a i - π i)) + A + g*j.load S +
      (∑ i ∈ R, min 0 (j.a i - π i + g*j.d i)) ≤
    j.value (S ∪ W, some k) - ∑ i ∈ S ∪ W, π i := by
  have hfree : (∑ i ∈ R, min 0 (j.a i - π i + g*j.d i)) ≤
      ∑ i ∈ W, (j.a i - π i + g*j.d i) :=
    (sum_le_sum_of_subset_of_nonpos hw (fun _ _ _ => min_le_left _ _)).trans
      (sum_le_sum fun _ _ => min_le_right _ _)
  have hs := support _ (j.load_nonneg (S ∪ W)) h.1
  simp only [Station.load, sum_union hd] at hs
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum] at hfree
  simp only [Station.value, Station.cost, Station.bestS, Station.load, sum_sub_distrib,
    sum_union hd]
  linarith only [hfree, hs]

/-- Every item has exactly one owner. Stations may be empty. -/
def Covers (sets : J → Finset I) : Prop := ∀ i, ∃! j, i ∈ sets j

section Covers

variable [Fintype I] [Fintype J] {sets : J → Finset I}

theorem Covers.sum_eq (h : Covers sets) (π : I → ℝ) :
    (∑ j, ∑ i ∈ sets j, π i) = ∑ i, π i := by
  classical
  have hu : univ.biUnion sets = univ := by
    ext i
    simp only [mem_biUnion, mem_univ, true_and, iff_true]
    exact (h i).exists
  have hd : Set.PairwiseDisjoint (↑(univ : Finset J)) sets := by
    intro j _ k _ ne
    exact disjoint_left.mpr fun i hj hk => ne ((h i).unique hj hk)
  rw [← sum_biUnion hd, hu]

def bound (c₀ : ℝ) (π : I → ℝ) (μ : J → ℝ) := c₀ + (∑ i, π i) + ∑ j, μ j

def excess (π : I → ℝ) (μ : J → ℝ) (cost : J → ℝ) (sets : J → Finset I) (j : J) :=
  cost j - (∑ i ∈ sets j, π i) - μ j

/-- Common identity behind station prices and the exact finish for partition
patterns. For partition patterns use corrected prices and zero station prices. -/
theorem decomposition (h : Covers sets) (c₀ : ℝ) (π : I → ℝ) (μ cost : J → ℝ) :
    c₀ + ∑ j, cost j = bound c₀ π μ + ∑ j, excess π μ cost sets j := by
  simp only [excess, bound, sum_sub_distrib, h.sum_eq π]
  ring

/-- A partial choice on `T` gives a bound for every completion. Taking `T`
empty gives the Lagrangian bound. -/
theorem partial_bound (h : Covers sets) (c₀ : ℝ) (π : I → ℝ) (μ cost : J → ℝ)
    (nn : ∀ j, 0 ≤ excess π μ cost sets j) (T : Finset J) :
    bound c₀ π μ + (∑ j ∈ T, excess π μ cost sets j) ≤ c₀ + ∑ j, cost j := by
  rw [decomposition h c₀ π μ cost]
  exact add_le_add le_rfl (sum_le_sum_of_subset_of_nonneg (subset_univ T) fun j _ _ => nn j)

theorem threshold (h : Covers sets) (c₀ : ℝ) (π : I → ℝ) (μ cost : J → ℝ)
    (nn : ∀ j, 0 ≤ excess π μ cost sets j) {U : ℝ} (better : c₀ + ∑ j, cost j < U)
    (j : J) : excess π μ cost sets j < U - bound c₀ π μ := by
  apply lt_sub_iff_add_lt'.mpr
  simpa using (partial_bound h c₀ π μ cost nn {j}).trans_lt better

omit [Fintype I] in
/-- The corrected prices of `partition-patterns` are dual feasible even
when each correction is rounded down. -/
theorem corrected_column {S : Finset I} (hS : S.Nonempty) (π e : I → ℝ) (f : ℝ)
    (corr : ∀ i ∈ S, e i ≤ (f - ∑ k ∈ S, π k) / S.card) :
    (∑ i ∈ S, (π i + e i)) ≤ f := by
  have h := sum_le_sum corr
  have hcard : (0 : ℝ) < S.card := by exact_mod_cast card_pos.mpr hS
  rw [sum_const, nsmul_eq_mul, mul_div_cancel₀ _ hcard.ne'] at h
  rw [sum_add_distrib]
  exact le_sub_iff_add_le'.mp h

theorem partition_bound (h : Covers sets) (hn : ∀ j, (sets j).Nonempty)
    (π e : I → ℝ) (f : J → ℝ)
    (corr : ∀ j, ∀ i ∈ sets j, e i ≤ (f j - ∑ k ∈ sets j, π k) / (sets j).card) :
    (∑ i, (π i + e i)) ≤ ∑ j, f j := by
  rw [← h.sum_eq (fun i => π i + e i)]
  exact sum_le_sum fun j _ => corrected_column (hn j) π e _ (corr j)

private theorem transpose_sum [DecidableEq I] (sets : J → Finset I) (p : J → ℝ) (w : I → ℝ) :
    (∑ j, ∑ i ∈ sets j, p j * w i) = ∑ i, (∑ j with i ∈ sets j, p j) * w i := by
  simp only [sum_mul, sum_filter, ite_mul, zero_mul]
  rw [sum_comm (f := fun i j => if i ∈ sets j then p j * w i else 0)]
  simp_rw [← sum_filter]
  simp

/-- Weak duality for every fractional cover, using columns from the complete pool. -/
theorem fractional_bound [DecidableEq I] (w : I → ℝ) (f p : J → ℝ) (hp : ∀ j, 0 ≤ p j)
    (h : ∀ i, (∑ j with i ∈ sets j, p j) = 1)
    (dual : ∀ j, (∑ i ∈ sets j, w i) ≤ f j) :
    (∑ i, w i) ≤ ∑ j, p j * f j := by
  classical
  calc
    (∑ i, w i) = ∑ i, (∑ j with i ∈ sets j, p j) * w i := by simp_rw [h, one_mul]
    _ = ∑ j, p j * (∑ i ∈ sets j, w i) := by
      simp_rw [mul_sum]
      exact (transpose_sum sets p w).symm
    _ ≤ _ := sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (dual j) (hp j)
end Covers

section Partition

variable [Fintype I] {sets : J → Finset I} {f : J → ℝ}
  {m : (I → ℝ) → I → ℝ}

/-- Reduced cost per element of column `j`. -/
def share (sets : J → Finset I) (f : J → ℝ) (π : I → ℝ) (j : J) :=
  (f j - ∑ i ∈ sets j, π i) / (sets j).card

/-- At every proposed price vector each correction is the least share
among all columns containing its element. -/
def ExactShares (sets : J → Finset I) (f : J → ℝ) (m : (I → ℝ) → I → ℝ) :=
  ∀ π i, IsLeast {r | ∃ j, i ∈ sets j ∧ share sets f π j = r} (m π i)

def corrected (m : (I → ℝ) → I → ℝ) (π : I → ℝ) := ∑ i, (π i + m π i)

/-- Given matching primal and dual solutions of the finite LP, the best
corrected bound attains their objective. The matching pair is the only
input needed from the LP strong duality theorem. -/
theorem partition_supremum [Fintype J] [DecidableEq I] (hn : ∀ j, (sets j).Nonempty)
    (hm : ExactShares sets f m) (p : J → ℝ) (w : I → ℝ) (hp : ∀ j, 0 ≤ p j)
    (cover : ∀ i, (∑ j with i ∈ sets j, p j) = 1)
    (dual : ∀ j, (∑ i ∈ sets j, w i) ≤ f j)
    (matchValue : (∑ i, w i) = ∑ j, p j * f j) :
    IsGreatest (Set.range (corrected m)) (∑ j, p j * f j) := by
  have hu (π : I → ℝ) : corrected m π ≤ ∑ j, p j * f j :=
    fractional_bound (fun i => π i + m π i) f p hp cover fun j =>
      corrected_column (hn j) π (m π) _ fun i hi => (hm π i).2 ⟨j, hi, rfl⟩
  refine ⟨⟨w, (hu w).antisymm ?_⟩, ?_⟩
  · rw [← matchValue]
    apply sum_le_sum
    intro i _
    obtain ⟨j, _, eq⟩ := (hm w i).1
    rw [← eq]
    exact le_add_of_nonneg_right (div_nonneg (sub_nonneg.mpr (dual j)) (by positivity))
  · rintro _ ⟨π, rfl⟩
    exact hu π

/-- Choosing a minimizing column at the mixed prices bounds both endpoint
corrections by affine expressions. -/
theorem concave_corrected (hm : ExactShares sets f m) :
    ConcaveOn ℝ Set.univ (corrected m) := by
  refine ⟨convex_univ, ?_⟩
  intro x _ y _ a b ha hb hab
  let z := a • x + b • y
  simp only [corrected, smul_eq_mul, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  obtain ⟨j, hi, eq⟩ := (hm z i).1
  have hx : m x i ≤ share sets f x j := (hm x i).2 ⟨j, hi, rfl⟩
  have hy : m y i ≤ share sets f y j := (hm y i).2 ⟨j, hi, rfl⟩
  refine (add_le_add (mul_le_mul_of_nonneg_left (add_le_add le_rfl hx) ha)
    (mul_le_mul_of_nonneg_left (add_le_add le_rfl hy) hb)).trans ?_
  rw [← eq]
  have h : a * f j + b * f j = f j := by rw [← add_mul, hab, one_mul]
  simp only [share, z, Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, ← mul_sum]
  rw [show f j - (a * (∑ k ∈ sets j, x k) + b * ∑ k ∈ sets j, y k) =
    a * (f j - ∑ k ∈ sets j, x k) + b * (f j - ∑ k ∈ sets j, y k) by linarith only [h]]
  exact le_of_eq (by ring)

/-- Each minimizing column gives one term of the ascent supergradient.
Any tie can be broken independently. -/
theorem supergradient [DecidableEq I] (hm : ExactShares sets f m) (π ρ : I → ℝ)
    (C : I → J) (mem : ∀ i, i ∈ sets (C i))
    (active : ∀ i, share sets f π (C i) = m π i) :
    corrected m ρ ≤ corrected m π +
      ∑ i, (1 - ∑ k with i ∈ sets (C k), 1 / ((sets (C k)).card : ℝ)) * (ρ i - π i) := by
  have he (i : I) :
      ρ i + m ρ i ≤ π i + m π i + (ρ i - π i) -
        ∑ k ∈ sets (C i), 1 / ((sets (C i)).card : ℝ) * (ρ k - π k) := by
    have h : m ρ i ≤ share sets f ρ (C i) := (hm ρ i).2 ⟨C i, mem i, rfl⟩
    rw [← active i, ← mul_sum, sum_sub_distrib]
    refine (add_le_add le_rfl h).trans ?_
    unfold share
    exact le_of_eq (by ring)
  have hs := sum_le_sum (s := univ) (fun i _ => he i)
  have swap := transpose_sum (fun i => sets (C i))
    (fun i => 1 / ((sets (C i)).card : ℝ)) (fun k => ρ k - π k)
  rw [sum_sub_distrib, swap] at hs
  simp only [sum_add_distrib, sum_sub_distrib] at hs
  simp only [corrected, sub_mul, one_mul, sum_add_distrib, sum_sub_distrib]
  linarith only [hs]

end Partition

abbrev Choice (I M J : Type*) := J → Pattern I M

def admissible (a : J → Station I M) (p : Choice I M J) :=
  Covers (fun j => (p j).1) ∧ ∀ j, (a j).allowed (p j)

def feasible (a : J → Station I M) (p : Choice I M J) (t s : J → ℝ) :=
  Covers (fun j => (p j).1) ∧ ∀ j, (a j).feasible (p j) (t j) (s j)

/-- If every remaining pattern of a station contains the item, no other
station in any surviving cover can use it. -/
theorem forced {p : Choice I M J} (h : Covers (fun j => (p j).1))
    {T : J → Set (Pattern I M)} (listed : ∀ j, p j ∈ T j)
    {i : I} {j : J} (needed : ∀ q ∈ T j, i ∈ q.1) {k : J} (hne : k ≠ j) :
    i ∉ (p k).1 := fun hi => hne ((h i).unique hi (needed _ (listed j)))

/-- An uncovered item has a compatible station in every completion. -/
theorem compatible {p : Choice I M J} (h : Covers (fun j => (p j).1))
    {T : Finset J} {i : I} (new : ∀ j ∈ T, i ∉ (p j).1) :
    ∃ k ∉ T, i ∈ (p k).1 ∧ ∀ j ∈ T, Disjoint (p k).1 (p j).1 := by
  obtain ⟨k, hk⟩ := (h i).exists
  have fresh : k ∉ T := fun h' => new k h' hk
  refine ⟨k, fresh, hk, fun j hj => disjoint_left.mpr ?_⟩
  intro x hx hy
  exact fresh (((h x).unique hx hy).symm ▸ hj)

section Certificate

variable [Fintype J]

def total (a : J → Station I M) (c₀ : ℝ) (p : Choice I M J) :=
  c₀ + ∑ j, (a j).value (p j)

def objective (a : J → Station I M) (c₀ : ℝ) (p : Choice I M J) (s : J → ℝ) :=
  c₀ + ∑ j, (a j).cost (p j) (s j)

/-- The cover model retains the exact optimum, including empty open modes
with negative fees. Each continuous point maps to a no dearer cover. -/
theorem reduction (a : J → Station I M) (c₀ : ℝ) (p : Choice I M J) :
    admissible a p ↔ (∃ t s, feasible a p t s ∧ objective a c₀ p s = total a c₀ p) ∧
      ∀ t s, feasible a p t s → total a c₀ p ≤ objective a c₀ p s := by
  constructor
  · rintro ⟨h, ha⟩
    refine ⟨⟨fun j => (a j).bestT (p j), fun j => (a j).bestS (p j),
      ⟨h, fun j => (a j).attained (ha j)⟩, rfl⟩, fun t s h' => ?_⟩
    exact add_le_add le_rfl (sum_le_sum fun j _ =>
      (((a j).exact_value _).mp (ha j)).2 (t j) (s j) (h'.2 j))
  · rintro ⟨⟨t, s, h, _⟩, _⟩
    exact ⟨h.1, fun j => ((a j).least (h.2 j)).1⟩

variable [Fintype I]

/-- A complete threshold list and a minimum over listed covers certify a
global optimum of the continuous model. The station prices need only be
lower bounds. The incumbent may itself be absent from the strict lists. -/
theorem certificate (a : J → Station I M) (c₀ U : ℝ) (π : I → ℝ) (μ : J → ℝ)
    (T : J → Set (Pattern I M)) (q : Choice I M J)
    (priced : ∀ j p, (a j).allowed p → μ j ≤ (a j).value p - ∑ i ∈ p.1, π i)
    (complete : ∀ j p, (a j).allowed p →
      (a j).value p - (∑ i ∈ p.1, π i) - μ j < U - bound c₀ π μ → p ∈ T j)
    (hq : admissible a q) (hu : total a c₀ q ≤ U)
    (best : ∀ p, admissible a p → (∀ j, p j ∈ T j) → total a c₀ q ≤ total a c₀ p) :
    (∃ t s, feasible a q t s ∧ objective a c₀ q s = total a c₀ q) ∧
    ∀ p t s, feasible a p t s → total a c₀ q ≤ objective a c₀ p s := by
  refine ⟨((reduction a c₀ q).mp hq).1, ?_⟩
  intro p t s hp
  have ha : admissible a p := ⟨hp.1, fun j => ((a j).least (hp.2 j)).1⟩
  refine le_trans ?_ (((reduction a c₀ p).mp ha).2 t s hp)
  rcases lt_or_ge (total a c₀ p) U with h|h
  · apply best p ha
    intro j
    exact complete j (p j) (ha.2 j)
      (threshold ha.1 c₀ π μ (fun k => (a k).value (p k))
        (fun k => sub_nonneg.mpr (priced k (p k) (ha.2 k))) h j)
  · exact hu.trans h

end Certificate
end
end Minlp.StationPatterns
