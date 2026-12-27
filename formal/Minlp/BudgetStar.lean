module

public import Minlp.ReachableCurvature
public import Mathlib.LinearAlgebra.Dual.Lemmas
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Topology.Algebra.Ring.Real
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Topology.Order.Compact
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.FunProp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Quadratic stars with a moving budget

The structural part of the exact support oracle in
`report/theory/budget-star-oracle/method.tex`. The center is free to
move, and the signs of the leaf curvatures are unrestricted.
-/

noncomputable section
open Set Finset

namespace Minlp.BudgetStar

structure Model (ι : Type*) where
  L : ℝ
  U : ℝ
  β : ℝ
  γ : ℝ
  a₀ : ℝ
  a₁ : ℝ
  a₂ : ℝ
  w : ι → ℝ
  d : ι → ℝ
  e : ι → ℝ
  f : ι → ℝ
  pos : ∀ i, 0 < w i

namespace Model

variable {ι : Type*} [Fintype ι] (M : Model ι)

def budget (y : ℝ) := M.β + M.γ*y

def weight (x : ι → ℝ) := ∑ i, M.w i*x i

def feasible (y : ℝ) (x : ι → ℝ) : Prop :=
  y ∈ Set.Icc M.L M.U ∧ (∀ i, x i ∈ Set.Icc (0:ℝ) 1) ∧ M.weight x = M.budget y

def domain := {z : ℝ × (ι → ℝ) | M.feasible z.1 z.2}

def linear (y : ℝ) (i : ι) := M.e i*y + M.f i

def leaf (y : ℝ) (i : ι) (u : ℝ) := M.d i*u^2 + M.linear y i*u

def endpoint (y : ℝ) (i : ι) := M.d i + M.linear y i

def obj (y : ℝ) (x : ι → ℝ) := M.a₀ + M.a₁*y + M.a₂*y^2 + ∑ i, M.leaf y i (x i)

def optimal (y : ℝ) (x : ι → ℝ) : Prop :=
  M.feasible y x ∧ ∀ t z, M.feasible t z → M.obj y x ≤ M.obj t z

/-- Feasibility at a center is exactly one interval test on its budget. -/
theorem feasible_iff (y : ℝ) :
    (∃ x, M.feasible y x) ↔ y ∈ Set.Icc M.L M.U ∧ M.budget y ∈ Set.Icc 0 (∑ i, M.w i) := by
  constructor
  · rintro ⟨x,hy,hx,eq⟩
    rw [← eq]
    exact ⟨hy, sum_nonneg (fun i _ => mul_nonneg (M.pos i).le (hx i).1),
      sum_le_sum (fun i _ => mul_le_of_le_one_right (M.pos i).le (hx i).2)⟩
  · rintro ⟨hy,hlo,hhi⟩
    let g := fun t : ℝ => (∑ i, M.w i) * t
    have hc : Continuous g := by unfold g; fun_prop
    obtain ⟨t,ht,he⟩ := intermediate_value_Icc (show (0:ℝ) ≤ 1 from zero_le_one)
      hc.continuousOn (show M.budget y ∈ Set.Icc (g 0) (g 1) by simpa [g] using And.intro hlo hhi)
    exact ⟨fun _ => t,hy,fun _ => ht, by simpa [weight, g, sum_mul] using he⟩

theorem compact : IsCompact M.domain := by
  have hw : Continuous (fun z : ℝ × (ι → ℝ) => M.weight z.2) := by
    unfold weight
    fun_prop
  have hb : Continuous (fun z : ℝ × (ι → ℝ) => M.budget z.1) := by
    unfold budget
    fun_prop
  have h : M.domain = Set.Icc (M.L, fun _ : ι => (0:ℝ)) (M.U, fun _ => 1) ∩
      {z | M.weight z.2 = M.budget z.1} := by
    ext z
    simp only [domain, feasible, Set.mem_ofPred_eq, Set.mem_inter_iff, Set.mem_Icc,
      Prod.le_def, Pi.le_def, forall_and]
    tauto
  rw [h]
  exact isCompact_Icc.inter_right (isClosed_eq hw hb)

private def energy (x : ι → ℝ) := ∑ i, (x i)^2

/-- Maximize a strictly convex tie-breaker on the compact set of minima. -/
private theorem tie_break (hne : M.domain.Nonempty) :
    ∃ y x, M.optimal y x ∧
      ∀ t z, M.feasible t z → M.obj t z = M.obj y x → t^2 + energy z ≤ y^2 + energy x := by
  let g := fun z : ℝ × (ι → ℝ) => M.obj z.1 z.2
  let r := fun z : ℝ × (ι → ℝ) => z.1^2 + energy z.2
  have hg : Continuous g := by unfold g obj leaf linear; fun_prop
  have hr : Continuous r := by unfold r energy; fun_prop
  obtain ⟨p,hp,opt⟩ := M.compact.exists_isMinOn hne hg.continuousOn
  obtain ⟨⟨y,x⟩,⟨hx,he⟩,best⟩ :=
    (M.compact.inter_right (isClosed_eq hg (continuous_const (y := g p)))).exists_isMaxOn
      ⟨p,hp,rfl⟩ hr.continuousOn
  change M.obj y x = g p at he
  exact ⟨y,x,⟨hx,fun t z hz => he.le.trans (isMinOn_iff.mp opt (t,z) hz)⟩,
    fun t z hz eq => isMaxOn_iff.mp best (t,z) ⟨hz,eq.trans he⟩⟩

section Pair

variable [DecidableEq ι] {y : ℝ} {x : ι → ℝ} {i j : ι}

private def changePair (x : ι → ℝ) (i j : ι) (u v : ℝ) :=
  Function.update (Function.update x i u) j v

private theorem change_sum (p : ι → ℝ → ℝ) (x : ι → ℝ) (i : ι) (u : ℝ) :
    (∑ k, p k (Function.update x i u k)) = (∑ k, p k (x k)) - p i (x i) + p i u := by
  rw [← add_sum_erase _ _ (mem_univ i), ← add_sum_erase univ (fun k => p k (x k)) (mem_univ i),
    Function.update_self]
  have h : (∑ k ∈ univ.erase i, p k (Function.update x i u k)) =
      ∑ k ∈ univ.erase i, p k (x k) :=
    sum_congr rfl fun k hk => by rw [Function.update_of_ne (mem_erase.mp hk).1]
  rw [h]
  ring

private theorem change_cost (p : ι → ℝ → ℝ) (x : ι → ℝ) (ij : i ≠ j) (u v : ℝ) :
    (∑ k, p k (changePair x i j u v k)) =
      (∑ k, p k (x k)) - p i (x i) - p j (x j) + p i u + p j v := by
  rw [changePair, change_sum, change_sum, Function.update_of_ne ij.symm]
  ring

private theorem change_feasible (hx : M.feasible y x) (ij : i ≠ j) {u v : ℝ}
    (hu : u ∈ Set.Icc (0:ℝ) 1) (hv : v ∈ Set.Icc (0:ℝ) 1)
    (hw : M.w i*u + M.w j*v = M.w i*x i + M.w j*x j) :
    M.feasible y (changePair x i j u v) := by
  refine ⟨hx.1, fun k => ?_, ?_⟩
  · by_cases hj : k = j
    · simpa [changePair, hj] using hv
    by_cases hi : k = i
    · subst k; simpa [changePair, ij] using hu
    simpa [changePair, hi, hj] using hx.2.1 k
  · rw [← hx.2.2]
    exact (change_cost (fun k t => M.w k*t) x ij u v).trans (by unfold weight; linarith only [hw])

/-- At a minimum, a leaf at one costs no more than a leaf at zero of
the same weight. This comparison even holds across curvature classes. -/
theorem ordered (opt : M.optimal y x) (hi : x i = 1) (hj : x j = 0) (w : M.w i = M.w j) :
    M.endpoint y i ≤ M.endpoint y j := by
  have ij : i ≠ j := by rintro rfl; linarith
  have h := opt.2 y _ (M.change_feasible opt.1 ij (u := 0) (v := 1)
    ⟨le_rfl,zero_le_one⟩ ⟨zero_le_one,le_rfl⟩ (by rw [hi,hj,w]; ring))
  unfold obj at h
  rw [change_cost (M.leaf y) x ij, hi, hj] at h
  unfold endpoint
  simp only [leaf, one_pow, zero_pow (by decide : 2 ≠ 0), mul_one, mul_zero] at h
  linarith only [h]

private theorem room {u w : ℝ} (hu : u ∈ Set.Ioo (0:ℝ) 1) (hw : 0 < w) :
    ∃ a : ℝ, 0 < a ∧ ∀ t, |t| ≤ a → u + t*w ∈ Set.Icc (0:ℝ) 1 := by
  refine ⟨min u (1-u)/w, div_pos (lt_min hu.1 (sub_pos.mpr hu.2)) hw, ?_⟩
  intro t ht
  have hm := (le_div_iff₀ hw).mp ht
  have hlo := mul_le_mul_of_nonneg_right (neg_le_abs t) hw.le
  have hhi := mul_le_mul_of_nonneg_right (le_abs_self t) hw.le
  obtain ⟨a,b⟩ := le_min_iff.mp hm
  constructor <;> linarith

private theorem single (opt : M.optimal y x)
    (best : ∀ z, M.feasible y z → M.obj y z = M.obj y x → energy z ≤ energy x)
    (di : M.d i ≤ 0) (dj : M.d j ≤ 0)
    (hi : x i ∈ Set.Ioo (0:ℝ) 1) (hj : x j ∈ Set.Ioo (0:ℝ) 1) : i = j := by
  by_contra ij
  obtain ⟨a,ha,hi'⟩ := room hi (M.pos j)
  obtain ⟨b,hb,hj'⟩ := room hj (M.pos i)
  let t := min a b
  have ht : 0 < t := lt_min ha hb
  let z := fun s => changePair x i j (x i + s*M.w j) (x j + (-s)*M.w i)
  have ok (s : ℝ) (hs : |s| ≤ t) : M.feasible y (z s) :=
    M.change_feasible opt.1 ij (hi' s (hs.trans (min_le_left _ _)))
      (hj' (-s) (by rw [abs_neg]; exact hs.trans (min_le_right _ _))) (by ring)
  have ok₁ := ok t (abs_of_pos ht).le
  have ok₂ := ok (-t) (by rw [abs_neg, abs_of_pos ht])
  have gap : M.obj y (z t) + M.obj y (z (-t)) ≤ 2 * M.obj y x := by
    unfold obj z
    rw [change_cost (M.leaf y) x ij, change_cost (M.leaf y) x ij]
    unfold leaf
    linarith only [mul_nonpos_of_nonpos_of_nonneg di (sq_nonneg (t*M.w j)),
      mul_nonpos_of_nonpos_of_nonneg dj (sq_nonneg (t*M.w i))]
  have h₁ := opt.2 _ _ ok₁
  have h₂ := opt.2 _ _ ok₂
  have e₁ := best _ ok₁ (by linarith only [gap,h₁,h₂])
  have e₂ := best _ ok₂ (by linarith only [gap,h₁,h₂])
  unfold energy z at e₁ e₂
  rw [change_cost (fun _ u => u^2) x ij] at e₁ e₂
  linarith only [e₁,e₂,sq_pos_of_pos (mul_pos ht (M.pos i)),sq_nonneg (t*M.w j)]

end Pair

section Price

/-- An upper bound on the absolute price, uniform over all feasible centers.
Using a sum also covers the empty set of strictly convex leaves. -/
def bound : ℝ :=
  ∑ i, (|M.e i| * (|M.L| + |M.U|) + |M.f i| + 2 * |M.d i|) / M.w i

def clip (y μ : ℝ) (i : ι) : ℝ :=
  min 1 (max 0 (-(M.linear y i + M.w i*μ) / (2 * M.d i)))

def priced (y : ℝ) (x : ι → ℝ) (μ : ℝ) (i : ι) :=
  if 0 < M.d i then M.clip y μ i else x i

private theorem bound_nonneg : 0 ≤ M.bound :=
  sum_nonneg fun i _ => div_nonneg (by positivity) (M.pos i).le

private theorem large {y : ℝ} (hy : y ∈ Set.Icc M.L M.U) (i : ι) :
    |M.linear y i| + 2 * M.d i ≤ M.w i * M.bound := by
  have yr : |y| ≤ |M.L| + |M.U| := by
    rw [abs_le]
    constructor <;> linarith [hy.1, hy.2, le_abs_self M.U, neg_le_abs M.L,
      abs_nonneg M.U, abs_nonneg M.L]
  have lr : |M.linear y i| ≤ |M.e i| * (|M.L| + |M.U|) + |M.f i| := by
    apply (abs_add_le _ _).trans
    rw [abs_mul]
    exact add_le_add_left (mul_le_mul_of_nonneg_left yr (abs_nonneg _)) _
  rw [mul_comm (M.w i), ← div_le_iff₀ (M.pos i)]
  exact le_trans (div_le_div_of_nonneg_right (by linarith only [lr, le_abs_self (M.d i)])
    (M.pos i).le) (single_le_sum (f := fun i =>
      (|M.e i| * (|M.L| + |M.U|) + |M.f i| + 2 * |M.d i|) / M.w i)
      (fun j _ => div_nonneg (by positivity) (M.pos j).le) (mem_univ i))

/-- A single bounded price makes the clipped convex leaves satisfy the residual
budget, even if the budget fixes every one of them at an endpoint. -/
theorem price_exists {y : ℝ} {x : ι → ℝ} (hx : M.feasible y x) :
    ∃ μ ∈ Set.Icc (-M.bound) M.bound, M.feasible y (M.priced y x μ) := by
  let g := fun μ => M.weight (M.priced y x μ)
  have hc : Continuous g := by
    unfold g weight
    apply continuous_finsetSum
    intro i _
    unfold priced
    unfold clip; split <;> fun_prop
  have lo : g M.bound ≤ M.weight x := by
    apply sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_left _ (M.pos i).le
    unfold priced
    split
    · next hd =>
      have h : -(M.linear y i + M.w i*M.bound) / (2 * M.d i) ≤ 0 := by
        exact div_nonpos_of_nonpos_of_nonneg
          (by linarith only [hd, M.large hx.1 i, neg_le_abs (M.linear y i)]) (by positivity)
      rw [clip, max_eq_left h, min_eq_right zero_le_one]
      exact (hx.2.1 i).1
    · exact le_rfl
  have hi : M.weight x ≤ g (-M.bound) := by
    apply sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_left _ (M.pos i).le
    unfold priced
    split
    · next hd =>
      have h : 1 ≤ -(M.linear y i + M.w i*(-M.bound)) / (2 * M.d i) := by
        rw [le_div_iff₀ (by positivity : 0 < 2*M.d i)]
        linarith only [M.large hx.1 i, le_abs_self (M.linear y i)]
      rw [clip, min_eq_left (le_max_of_le_right h)]
      exact (hx.2.1 i).2
    · exact le_rfl
  obtain ⟨μ,hμ,eq⟩ := intermediate_value_Icc' (neg_le_self M.bound_nonneg) hc.continuousOn
    (show M.weight x ∈ Set.Icc (g M.bound) (g (-M.bound)) from ⟨lo,hi⟩)
  refine ⟨μ,hμ,hx.1,fun i => ?_,eq.trans hx.2.2⟩
  unfold priced
  split
  · exact ⟨le_min zero_le_one (le_max_left _ _), min_le_left _ _⟩
  · exact hx.2.1 i

/-- Use the scalar quadratic box inequality from the recourse theorem.
Its linear functional is the identity at zero, so the constant coefficient
is the price-adjusted linear term. -/
private theorem scalar_gap {d b u : ℝ} (hd : 0 < d) (hu : u ∈ Set.Icc (0:ℝ) 1) :
    let v := min 1 (max 0 (-b / (2*d)))
    d*v^2 + b*v + d*(u-v)^2 ≤ d*u^2 + b*u := by
  let Q : Minlp.ReachableCurvature.Term ℝ :=
    { b := ContinuousLinearMap.id ℝ ℝ
      a := b
      d := 2*d
      lo := 0
      hi := 1
      pos := by positivity
      bounds := zero_lt_one
      proper := by
        intro h
        have := DFunLike.congr_fun h 1
        simp at this }
  have g := Q.cost_gap 0 hu
  simp only [Minlp.ReachableCurvature.Term.value, Minlp.ReachableCurvature.Term.cost,
    Minlp.ReachableCurvature.Term.opt, Minlp.ReachableCurvature.Term.raw, Q, map_zero, zero_sub] at g
  dsimp only
  linarith only [g]

private def lagrange (y μ : ℝ) (i : ι) (u : ℝ) := M.leaf y i u + μ*(M.w i*u)

private theorem sum_lagrange (y μ : ℝ) (x : ι → ℝ) :
    ∑ i, M.lagrange y μ i (x i) = (∑ i, M.leaf y i (x i)) + μ*M.weight x := by
  simp only [lagrange, sum_add_distrib, weight, mul_sum]

omit [Fintype ι] in
private theorem priced_min (y μ : ℝ) (i : ι) (x : ι → ℝ) (hx : x i ∈ Set.Icc (0:ℝ) 1) :
    M.lagrange y μ i (M.priced y x μ i) ≤ M.lagrange y μ i (x i) ∧
      (M.lagrange y μ i (M.priced y x μ i) = M.lagrange y μ i (x i) →
        M.priced y x μ i = x i) := by
  unfold priced
  split
  · next hd =>
    have h := scalar_gap (b := M.linear y i + M.w i*μ) hd hx
    have gap : M.lagrange y μ i (M.clip y μ i) + M.d i*(x i-M.clip y μ i)^2 ≤
        M.lagrange y μ i (x i) := by
      unfold lagrange leaf clip
      dsimp only at h
      linarith only [h]
    constructor
    · exact (le_add_of_nonneg_right (mul_nonneg hd.le (sq_nonneg _))).trans gap
    · intro eq
      by_contra ne
      have pos := mul_pos hd (sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm ne)))
      linarith only [eq, gap, pos]
  · exact ⟨le_rfl, fun _ => rfl⟩

/-- Any budget-matching price reproduces the convex coordinates of
any global optimum. This uses the strict scalar gap at every changed leaf. -/
theorem priced_eq {y μ : ℝ} {x : ι → ℝ} (opt : M.optimal y x)
    (hz : M.feasible y (M.priced y x μ)) : M.priced y x μ = x := by
  have hle : (∑ i, M.lagrange y μ i (x i)) ≤ ∑ i, M.lagrange y μ i (M.priced y x μ i) := by
    have h := opt.2 _ _ hz
    unfold obj at h
    rw [sum_lagrange, sum_lagrange, opt.1.2.2, hz.2.2]
    linarith only [h]
  funext i
  apply (M.priced_min y μ i x (opt.1.2.1 i)).2
  by_contra ne
  exact hle.not_gt (sum_lt_sum (fun j _ => (M.priced_min y μ j x (opt.1.2.1 j)).1)
    ⟨i,mem_univ _, lt_of_le_of_ne (M.priced_min y μ i x (opt.1.2.1 i)).1 ne⟩)

end Price

/-- Every nonpositive-curvature leaf except possibly one is at an endpoint.
Within each weight class the selected endpoints are cheapest, and a
single price determines all the positive-curvature leaves. -/
structure StructureAt (y : ℝ) (x : ι → ℝ) (μ : ℝ) : Prop where
  price : μ ∈ Set.Icc (-M.bound) M.bound
  convex : ∀ i, 0 < M.d i → x i = M.clip y μ i
  single : ∀ i j, M.d i ≤ 0 → M.d j ≤ 0 →
    x i ∈ Set.Ioo (0:ℝ) 1 → x j ∈ Set.Ioo (0:ℝ) 1 → i = j
  ordered : ∀ i j, x i = 1 → x j = 0 → M.w i = M.w j → M.endpoint y i ≤ M.endpoint y j

theorem exists_structured (hne : M.domain.Nonempty) :
    ∃ y x μ, M.optimal y x ∧ M.StructureAt y x μ := by
  classical
  obtain ⟨y,x,opt,best⟩ := M.tie_break hne
  obtain ⟨μ,hμ,hz⟩ := M.price_exists opt.1
  have leafBest : ∀ z, M.feasible y z → M.obj y z = M.obj y x → energy z ≤ energy x :=
    fun z hz eq => le_of_add_le_add_left (best y z hz eq)
  refine ⟨y,x,μ,opt,hμ,?_,fun _ _ => M.single opt leafBest,fun _ _ => M.ordered opt⟩
  intro i hi
  simpa only [priced, ite_eq_left hi] using congrFun (M.priced_eq opt hz).symm i

/-- Without nonpositive curvature, we only have to intersect the price
rectangle with the budget equality. -/
theorem convex_oracle (h : ∀ i, 0 < M.d i) (hne : M.domain.Nonempty) :
    ∃ y μ, μ ∈ Set.Icc (-M.bound) M.bound ∧ M.optimal y (M.clip y μ) := by
  obtain ⟨y,x,μ,opt,s⟩ := M.exists_structured hne
  refine ⟨y, μ, s.price, ?_⟩
  rwa [← show x = M.clip y μ from funext (fun i => s.convex i (h i))]

section Counts

def nonpos := univ.filter (fun i => M.d i ≤ 0)

def groups := M.nonpos.image M.w

def classSize (v : ℝ) := (M.nonpos.filter (fun i => M.w i = v)).card

/-- Count tuples include unused slots, since a designated leaf cannot
be selected in its own class. -/
abbrev Counts := (v : ↥M.groups) → Fin (M.classSize v + 1)

/-- The number of discrete choices to check per cell in the mixed case. -/
theorem num_choices :
    Fintype.card (↥M.nonpos × M.Counts) =
      M.nonpos.card * ∏ v ∈ M.groups, (M.classSize v + 1) := by
  simp only [Counts, Fintype.card_prod, Fintype.card_pi, Fintype.card_fin, Fintype.card_coe]
  rw [← Finset.prod_coe_sort M.groups (fun v => M.classSize v + 1)]

def counts (S : Finset ι) (hS : S ⊆ M.nonpos) : M.Counts := fun v =>
  ⟨(S.filter (fun i => M.w i = ↑v)).card,
    Nat.lt_succ_of_le (card_le_card (Finset.filter_subset_filter _ hS))⟩

/-- With the exceptional leaf removed, all selected leaves in a class
have cost at most that of each unselected leaf in that class. -/
structure Cheapest (y : ℝ) (j : ι) (S : Finset ι) : Prop where
  sub : S ⊆ M.nonpos
  out : j ∉ S
  le : ∀ i ∈ S, ∀ k ∈ M.nonpos, k ≠ j → k ∉ S → M.w i = M.w k →
    M.endpoint y i ≤ M.endpoint y k

variable [DecidableEq ι]

omit [Fintype ι] in
private theorem exchanged_sum (f : ι → ℝ) (A B : Finset ι) (h : A.card = B.card)
    (swap : ∀ i ∈ A \ B, ∀ k ∈ B \ A, f i = f k) : ∑ i ∈ A, f i = ∑ i ∈ B, f i := by
  rw [← sum_inter_add_sum_sdiff A B f, ← sum_inter_add_sum_sdiff B A f,
    Finset.inter_comm A B]
  congr 1
  let e : ↥(A \ B) ≃ ↥(B \ A) := Fintype.equivOfCardEq (by
    rw [Fintype.card_coe, Fintype.card_coe]
    exact card_sdiff_comm h)
  rw [← sum_coe_sort (A \ B), ← sum_coe_sort (B \ A)]
  exact Fintype.sum_equiv e _ _ fun i => swap _ i.property _ (e i).property

variable {y μ : ℝ} {j : ι} {S T : Finset ι}

/-- Even at a cost crossing, any cheapest choice with the same counts
gives the same weighted sum and objective contribution. -/
private theorem tie_sum (hS : M.Cheapest y j S) (hT : M.Cheapest y j T)
    (eq : M.counts S hS.sub = M.counts T hT.sub) (f : ι → ℝ)
    (congr : ∀ i k, M.w i = M.w k → M.endpoint y i = M.endpoint y k → f i = f k) :
    ∑ i ∈ S, f i = ∑ i ∈ T, f i := by
  have maps (A : Finset ι) (h : A ⊆ M.nonpos) : ∀ i ∈ A, M.w i ∈ M.groups :=
    fun i hi => mem_image_of_mem _ (h hi)
  rw [← sum_fiberwise_of_maps_to (maps S hS.sub), ← sum_fiberwise_of_maps_to (maps T hT.sub)]
  apply sum_congr rfl
  intro v hv
  apply exchanged_sum f _ _ (congrArg Fin.val (congrFun eq ⟨v,hv⟩))
  intro i hi k hk
  obtain ⟨hi,hi'⟩ := mem_sdiff.mp hi
  obtain ⟨hk,hk'⟩ := mem_sdiff.mp hk
  obtain ⟨si,wi⟩ := mem_filter.mp hi
  obtain ⟨tk,wk⟩ := mem_filter.mp hk
  have w := wi.trans wk.symm
  exact congr i k w (le_antisymm
    (hS.le i si k (hT.sub tk) (fun he => hT.out (he ▸ tk))
      (fun hm => hk' (mem_filter.mpr ⟨hm,wk⟩)) w)
    (hT.le k tk i (hS.sub si) (fun he => hS.out (he ▸ si))
      (fun hm => hi' (mem_filter.mpr ⟨hm,wi⟩)) w.symm))

/-- Set the exceptional leaf temporarily to zero. -/
def base (y μ : ℝ) (S : Finset ι) (i : ι) :=
  if 0 < M.d i then M.clip y μ i else if i ∈ S then (1:ℝ) else 0

def residual (y μ : ℝ) (j : ι) (S : Finset ι) :=
  (M.budget y - M.weight (M.base y μ S)) / M.w j

def recover (y μ : ℝ) (j : ι) (S : Finset ι) :=
  Function.update (M.base y μ S) j (M.residual y μ j S)

private theorem sum_base (y μ : ℝ) (hS : S ⊆ M.nonpos) (f : ι → ℝ → ℝ)
    (hz : ∀ i, f i 0 = 0) :
    ∑ i, f i (M.base y μ S i) = (∑ i, f i (M.base y μ ∅ i)) + ∑ i ∈ S, f i 1 := by
  have h : ∑ i ∈ S, f i 1 = ∑ i, if i ∈ S then f i 1 else 0 := by
    rw [sum_ite_mem univ S (fun i => f i 1), Finset.univ_inter]
  rw [h, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  by_cases hi : i ∈ S
  · have hd := not_lt.mpr (mem_filter.mp (hS hi)).2
    simp [base,hi,hd,hz]
  · simp [base,hi]

private theorem base_zero (hj : j ∈ M.nonpos) (hS : M.Cheapest y j S) :
    M.base y μ S j = 0 := by
  simp [base,not_lt.mpr (mem_filter.mp hj).2,hS.out]

private theorem weight_update (μ r : ℝ) (hj : j ∈ M.nonpos) (hS : M.Cheapest y j S) :
    M.weight (Function.update (M.base y μ S) j r) = M.weight (M.base y μ S) + M.w j*r := by
  unfold weight
  rw [change_sum (fun i u => M.w i*u), M.base_zero hj hS, mul_zero, sub_zero]

/-- Every generated point in the center interval is feasible exactly
when the forced exceptional coordinate belongs to its box. -/
theorem feasible_recover_iff (hj : j ∈ M.nonpos) (hS : M.Cheapest y j S) :
    M.feasible y (M.recover y μ j S) ↔
      y ∈ Set.Icc M.L M.U ∧ M.residual y μ j S ∈ Set.Icc (0:ℝ) 1 := by
  constructor
  · intro h
    exact ⟨h.1, by simpa [recover] using h.2.1 j⟩
  rintro ⟨hy,hr⟩
  refine ⟨hy,fun i => ?_,?_⟩
  · by_cases h : i = j
    · simpa [recover,h] using hr
    rw [recover, Function.update_of_ne h]
    unfold base
    split
    · exact ⟨le_min zero_le_one (le_max_left _ _), min_le_left _ _⟩
    · split <;> simp
  · rw [recover, M.weight_update μ _ hj hS, residual, mul_div_cancel₀ _ (M.pos j).ne']
    ring

private theorem transfer (hj : j ∈ M.nonpos) (hS : M.Cheapest y j S) (hT : M.Cheapest y j T)
    (eq : M.counts S hS.sub = M.counts T hT.sub) (opt : M.optimal y (M.recover y μ j S)) :
    M.optimal y (M.recover y μ j T) := by
  have rwgt : M.residual y μ j S = M.residual y μ j T := by
    let p := fun (i : ι) (u : ℝ) => M.w i*u
    have hz : ∀ i, p i 0 = 0 := fun i => mul_zero _
    unfold residual weight
    rw [M.sum_base y μ hS.sub p hz, M.sum_base y μ hT.sub p hz,
      M.tie_sum hS hT eq (fun i => p i 1) (by intro i k w _; simp [p,w])]
  have cost : M.obj y (M.recover y μ j S) = M.obj y (M.recover y μ j T) := by
    have hz : ∀ i, M.leaf y i 0 = 0 := by simp [leaf]
    have he : ∀ i, M.leaf y i 1 = M.endpoint y i := by simp [leaf,endpoint]
    unfold obj recover
    rw [change_sum (M.leaf y), change_sum (M.leaf y) (M.base y μ T), M.base_zero hj hS,
      M.base_zero hj hT, rwgt, M.sum_base y μ hS.sub _ hz, M.sum_base y μ hT.sub _ hz,
      M.tie_sum hS hT eq (fun i => M.leaf y i 1) (by intro i k _ h; rwa [he,he])]
  refine ⟨(M.feasible_recover_iff hj hT).mpr ?_, fun t z hz => cost.symm.trans_le (opt.2 t z hz)⟩
  rw [← rwgt]
  exact (M.feasible_recover_iff hj hS).mp opt.1

omit [DecidableEq ι] in
private theorem choose_exception {x : ι → ℝ} (hn : M.nonpos.Nonempty)
    (opt : M.optimal y x) (s : M.StructureAt y x μ) :
    ∃ j ∈ M.nonpos, ∀ i ∈ M.nonpos, i ≠ j → x i = 0 ∨ x i = 1 := by
  by_cases h : ∃ j ∈ M.nonpos, x j ∈ Set.Ioo (0:ℝ) 1
  · obtain ⟨j,hj,hx⟩ := h
    refine ⟨j,hj,fun i hi ne => ?_⟩
    obtain ⟨lo,up⟩ := opt.1.2.1 i
    by_contra! h
    exact ne (s.single i j (mem_filter.mp hi).2 (mem_filter.mp hj).2
      ⟨lt_of_le_of_ne lo h.1.symm,lt_of_le_of_ne up h.2⟩ hx)
  obtain ⟨j,hj⟩ := hn
  refine ⟨j,hj,fun i hi _ => ?_⟩
  obtain ⟨lo,up⟩ := opt.1.2.1 i
  by_contra! ne
  exact h ⟨i,hi,lt_of_le_of_ne lo ne.1.symm,lt_of_le_of_ne up ne.2⟩

/-- The mixed oracle is exact with only one designated leaf and a
bounded count per weight class. The same center and multiplier work
for every way of breaking ties in the cheapest sets. -/
theorem mixed_oracle (hn : M.nonpos.Nonempty) (hne : M.domain.Nonempty) :
    ∃ y μ, μ ∈ Set.Icc (-M.bound) M.bound ∧
    ∃ j ∈ M.nonpos, ∃ S, ∃ hS : M.Cheapest y j S,
      ∀ T, ∀ hT : M.Cheapest y j T, M.counts S hS.sub = M.counts T hT.sub →
        M.optimal y (M.recover y μ j T) := by
  obtain ⟨y,x,μ,opt,s⟩ := M.exists_structured hne
  obtain ⟨j,hj,hx⟩ := M.choose_exception hn opt s
  let S := M.nonpos.filter (fun i => i ≠ j ∧ x i = 1)
  have off : ∀ i ∈ M.nonpos, i ≠ j → i ∉ S → x i = 0 := by
    intro i hi ne h
    exact (hx i hi ne).resolve_right (fun eq => h (mem_filter.mpr ⟨hi,ne,eq⟩))
  have hS : M.Cheapest y j S :=
    ⟨filter_subset _ _,by simp [S],fun i hi k hk ne out =>
      s.ordered i k (mem_filter.mp hi).2.2 (off k hk ne out)⟩
  have recov : x = Function.update (M.base y μ S) j (x j) := by
    funext i
    by_cases hij : i = j
    · simp [hij]
    rw [Function.update_of_ne hij, base]
    split
    · exact s.convex i ‹_›
    · next hd =>
      split
      · next hi => exact (mem_filter.mp hi).2.2
      · next hi => exact off i (mem_filter.mpr ⟨mem_univ i,not_lt.mp hd⟩) hij hi
  have r : M.residual y μ j S = x j := by
    have eq := opt.1.2.2
    rw [recov, M.weight_update μ _ hj hS] at eq
    apply (div_eq_iff (M.pos j).ne').mpr
    linarith only [eq]
  refine ⟨y,μ,s.price,j,hj,S,hS,fun T hT eq => M.transfer hj hS hT eq ?_⟩
  rwa [recover, r, ← recov]

end Counts

section Rational

open Filter Topology

/-- Rational data embedded in the reals. -/
def rats : Subring ℝ := (algebraMap ℚ ℝ).range

structure RationalData : Prop where
  L : M.L ∈ rats
  U : M.U ∈ rats
  β : M.β ∈ rats
  γ : M.γ ∈ rats
  a₀ : M.a₀ ∈ rats
  a₁ : M.a₁ ∈ rats
  a₂ : M.a₂ ∈ rats
  w : ∀ i, M.w i ∈ rats
  d : ∀ i, M.d i ∈ rats
  e : ∀ i, M.e i ∈ rats
  f : ∀ i, M.f i ∈ rats

/-- A rational linear functional that kills 1 detects any irrational
coordinate. No continuity of this functional is needed. -/
private theorem detect {x : ℝ} (h : x ∉ rats) :
    ∃ φ : ℝ →ₗ[ℚ] ℝ, φ 1 = 0 ∧ (∀ z, φ z ∈ rats) ∧ φ x ≠ 0 := by
  let p := Submodule.span ℚ ({1} : Set ℝ)
  have hx : x ∉ p := by
    intro he
    obtain ⟨q,hq⟩ := Submodule.mem_span_singleton.mp he
    exact h ⟨q, by simpa [Algebra.smul_def] using hq⟩
  obtain ⟨f,hf,hm⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hx inferInstance
  have h1 : f 1 ∈ p.map f := ⟨1,Submodule.mem_span_singleton_self _,rfl⟩
  rw [hm,Submodule.mem_bot] at h1
  refine ⟨f.smulRight (1 : ℝ),by simp [h1],fun z => ⟨f z,?_⟩,?_⟩
  · simp [Algebra.smul_def]
  · simpa [Algebra.smul_def] using hf

private theorem rat_mul (φ : ℝ →ₗ[ℚ] ℝ) {q : ℝ} (hq : q ∈ rats) (x : ℝ) :
    φ (q*x) = q*φ x := by
  obtain ⟨r,rfl⟩ := hq
  simpa only [Algebra.smul_def] using φ.map_smul r x

private theorem annihilate {φ : ℝ →ₗ[ℚ] ℝ} (hφ : φ 1 = 0) {q : ℝ} (hq : q ∈ rats) :
    φ q = 0 := by simpa [hφ] using rat_mul φ hq 1

private theorem inside {l x r : ℝ} {φ : ℝ →ₗ[ℚ] ℝ} (hφ : φ 1 = 0)
    (hl : l ∈ rats) (hr : r ∈ rats) (hx : x ∈ Set.Icc l r) :
    ∀ᶠ t : ℝ in 𝓝 0, x + t*φ x ∈ Set.Icc l r := by
  by_cases he : x ∈ rats
  · exact Eventually.of_forall fun t => by simpa [annihilate hφ he] using hx
  have lo := lt_of_le_of_ne hx.1 (fun e => he (e ▸ hl))
  have hi := lt_of_le_of_ne hx.2 (fun e => he (e.symm ▸ hr))
  have ht : Tendsto (fun t : ℝ => x + t*φ x) (𝓝 0) (𝓝 x) := by
    simpa using! ((continuous_const.add (continuous_id.mul continuous_const) :
      Continuous (fun t : ℝ => x + t*φ x)).tendsto 0)
  exact ht.eventually (Icc_mem_nhds lo hi)

private def slope (y : ℝ) (x : ι → ℝ) (v : ℝ) (u : ι → ℝ) :=
  M.a₁*v + M.a₂*(v*y + v*y) +
  ∑ i, (M.d i*(u i*x i + u i*x i) + M.e i*(u i*y + v*x i) + M.f i*u i)

private def quadratic (v : ℝ) (u : ι → ℝ) :=
  M.a₂*v^2 + ∑ i, (M.d i*(u i)^2 + M.e i*(v*u i))

private theorem expansion (y : ℝ) (x : ι → ℝ) (v : ℝ) (u : ι → ℝ) (t : ℝ) :
    M.obj (y+t*v) (fun i => x i+t*u i) =
      M.obj y x + t * M.slope y x v u + t^2 * M.quadratic v u := by
  have h (i : ι) : M.leaf (y+t*v) i (x i+t*u i) = M.leaf y i (x i) +
      t*(M.d i*(u i*x i+u i*x i) + M.e i*(u i*y+v*x i) + M.f i*u i) +
      t^2*(M.d i*(u i)^2 + M.e i*(v*u i)) := by unfold leaf linear; ring
  simp only [obj,h,slope,quadratic,Finset.mul_sum,Finset.sum_add_distrib,mul_add]
  ring

variable {y : ℝ} {x : ι → ℝ} {φ : ℝ →ₗ[ℚ] ℝ}

private theorem local_feasible (d : M.RationalData) (hx : M.feasible y x) (hφ : φ 1 = 0) :
    ∀ᶠ t : ℝ in 𝓝 0, M.feasible (y+t*φ y) (fun i => x i+t*φ (x i)) := by
  have h := congrArg φ hx.2.2
  simp only [weight,budget,map_sum,map_add,rat_mul φ (d.w _),rat_mul φ d.γ,
    annihilate hφ d.β,zero_add] at h
  filter_upwards [inside hφ d.L d.U hx.1, eventually_all.mpr
    (fun i => inside hφ rats.zero_mem rats.one_mem (hx.2.1 i))] with t ht hu
  refine ⟨ht, hu, ?_⟩
  have hbase := hx.2.2
  unfold weight budget at hbase ⊢
  simp only [mul_add, Finset.sum_add_distrib, hbase, mul_left_comm (M.w _) t,
    ← Finset.mul_sum, h]
  ring

/-- Applying the same functional to the vanishing first derivative
gives twice the quadratic term, since the direction is rational. -/
private theorem transform (d : M.RationalData) (hφ : φ 1 = 0) (hr : ∀ z, φ z ∈ rats) :
    φ (M.slope y x (φ y) (fun i => φ (x i))) =
      2 * M.quadratic (φ y) (fun i => φ (x i)) := by
  simp only [slope, quadratic, map_sum, map_add, rat_mul φ d.a₁, rat_mul φ d.a₂,
    rat_mul φ (d.d _),rat_mul φ (d.e _),rat_mul φ (d.f _),rat_mul φ (hr _),
    annihilate hφ (hr _),mul_zero,add_zero,zero_add]
  rw [mul_add (2:ℝ), Finset.mul_sum]
  congr 1
  · ring
  · apply sum_congr rfl
    intro i _
    ring

private theorem sym_energy (x u : ι → ℝ) (t : ℝ) :
    energy (fun i => x i+t*u i) + energy (fun i => x i+(-t)*u i) =
      2 * energy x + 2 * t^2 * energy u := by
  simp only [energy,Finset.mul_sum,← Finset.sum_add_distrib]
  exact sum_congr rfl (fun i _ => by ring)

private theorem no_motion (d : M.RationalData) (opt : M.optimal y x)
    (best : ∀ t z, M.feasible t z → M.obj t z = M.obj y x → t^2 + energy z ≤ y^2 + energy x)
    (hφ : φ 1 = 0) (hr : ∀ z, φ z ∈ rats) :
    φ y = 0 ∧ ∀ i, φ (x i) = 0 := by
  let v := φ y
  let u := fun i => φ (x i)
  have touch := M.local_feasible d opt.1 hφ
  let g := M.slope y x v u
  let q := M.quadratic v u
  let f := fun t : ℝ => M.obj y x + t*g + t^2*q
  have hm : IsLocalMin f 0 := by
    change ∀ᶠ t in 𝓝 (0 : ℝ), f 0 ≤ f t
    filter_upwards [touch] with t ht
    simpa [f,g,q,v,u,M.expansion] using opt.2 _ _ ht
  have hf : HasDerivAt f g 0 := by
    convert! (((hasDerivAt_id' (0 : ℝ)).mul_const g).const_add (M.obj y x)).add
      (((hasDerivAt_id' (0 : ℝ)).pow 2).mul_const q) using 1
    norm_num
  have hg : g = 0 := hm.hasDerivAt_eq_zero hf
  have hq : q = 0 := by
    have tr : φ g = 2*q := M.transform d hφ hr
    rw [hg,map_zero] at tr
    linarith
  have localBest : ∀ᶠ t : ℝ in 𝓝 0,
      (y+t*v)^2 + energy (fun i => x i+t*u i) ≤ y^2 + energy x := by
    filter_upwards [touch] with t ht
    apply best _ _ ht
    rw [M.expansion]
    change M.obj y x + t*g + t^2*q = _
    simp [hg,hq]
  have neg : Tendsto (fun t : ℝ => -t) (𝓝 0) (𝓝 0) := by
    simpa using (continuous_neg.tendsto (0 : ℝ))
  have hp : ∀ᶠ t : ℝ in 𝓝[>] (0 : ℝ),
      (y+t*v)^2 + energy (fun i => x i+t*u i) ≤ y^2 + energy x ∧
      (y+(-t)*v)^2 + energy (fun i => x i+(-t)*u i) ≤ y^2 + energy x :=
    (localBest.and (neg.eventually localBest)).filter_mono nhdsWithin_le_nhds
  obtain ⟨t,⟨h₁,h₂⟩,ht⟩ := (hp.and (self_mem_nhdsWithin (s := Set.Ioi (0 : ℝ)))).exists
  change 0 < t at ht
  have h : v^2 + energy u ≤ 0 := by
    apply nonpos_of_mul_nonpos_right _ (sq_pos_of_pos ht)
    linarith only [h₁,h₂,sym_energy x u t]
  have hu : 0 ≤ energy u := sum_nonneg fun _ _ => sq_nonneg _
  constructor
  · by_contra ne
    have ht : v ≠ 0 := ne
    linarith only [h,hu,sq_pos_of_ne_zero ht]
  intro i
  by_contra ne
  have he : 0 < energy u := Finset.sum_pos' (fun _ _ => sq_nonneg _)
    ⟨i,mem_univ i,sq_pos_of_ne_zero ne⟩
  linarith only [h,he,sq_nonneg v]

/-- Rational data give a rational attaining point and a rational value.
The argument uses stationarity along rational directions and a strict
tie-breaker, without assuming a nondegenerate Hessian or full dimension. -/
theorem rational_optimum (d : M.RationalData) (hne : M.domain.Nonempty) :
    ∃ y x, M.optimal y x ∧ y ∈ rats ∧ (∀ i, x i ∈ rats) ∧ M.obj y x ∈ rats := by
  obtain ⟨y,x,opt,best⟩ := M.tie_break hne
  have hy : y ∈ rats := by
    by_contra h
    obtain ⟨φ,hφ,hr,ne⟩ := detect h
    exact ne (M.no_motion d opt best hφ hr).1
  have hx (i : ι) : x i ∈ rats := by
    by_contra h
    obtain ⟨φ,hφ,hr,ne⟩ := detect h
    exact ne ((M.no_motion d opt best hφ hr).2 i)
  refine ⟨y,x,opt,hy,hx,rats.add_mem (rats.add_mem (rats.add_mem d.a₀ (rats.mul_mem d.a₁ hy))
    (rats.mul_mem d.a₂ (rats.pow_mem hy 2))) (rats.sum_mem ?_)⟩
  intro i _
  exact rats.add_mem (rats.mul_mem (d.d i) (rats.pow_mem (hx i) 2))
    (rats.mul_mem (rats.add_mem (rats.mul_mem (d.e i) hy) (d.f i)) (hx i))

end Rational
end Model
end Minlp.BudgetStar
