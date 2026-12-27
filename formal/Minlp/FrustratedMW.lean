module

public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Multiplicative weights for frustrated-cycle packing

See `report/topics/frustrated-cycles/details.tex`, "The fractional long-cycle
packing and its factor". The argument works for any finite nonempty family
of nonempty edge sets, in particular the frustrated cycles retained after
the capacity test. The oracle may choose any cycle below the phase cutoff.
An exhausted pass means that no cycle remains below that cutoff.
-/

noncomputable section
open Finset Real
open scoped Classical

namespace Minlp.FrustratedMW

/-- Positive lower and upper bounds suffice in place of exact extrema. -/
structure Network (E C : Type*) where
  edges : C → Finset E
  cycle : Nonempty C
  used : ∀ k, (edges k).Nonempty
  cap : E → ℝ
  lo : ℝ
  hi : ℝ
  pos : 0 < lo
  lower : ∀ e, lo ≤ cap e
  upper : ∀ e, cap e ≤ hi
  ε : ℝ
  eps : 0 < ε
  small : ε < 1

variable {E C : Type*}

def value [Fintype C] (θ : C → ℝ) := ∑ k, θ k

namespace Network

variable (G : Network E C)

include G in
theorem hasEdge : Nonempty E :=
  let ⟨k⟩ := G.cycle
  let ⟨e, _⟩ := G.used k
  ⟨e⟩

theorem positive (e : E) : 0 < G.cap e := G.pos.trans_le (G.lower e)

theorem bounds : G.lo ≤ G.hi :=
  let ⟨e⟩ := G.hasEdge
  (G.lower e).trans (G.upper e)

def length (d : E → ℝ) (k : C) := ∑ e ∈ G.edges k, d e

def load [Fintype C] (θ : C → ℝ) (e : E) :=
  ∑ k, if e ∈ G.edges k then θ k else 0

def Packing [Fintype C] (θ : C → ℝ) :=
  (∀ k, 0 ≤ θ k) ∧ ∀ e, G.load θ e ≤ G.cap e

def cost [Fintype E] (d : E → ℝ) := ∑ e, G.cap e * d e

section Packing
variable [Fintype C]

private theorem weight_le_load {θ : C → ℝ} (h : ∀ k, 0 ≤ θ k)
    {k : C} {e : E} (he : e ∈ G.edges k) : θ k ≤ G.load θ e := by
  have hi := single_le_sum (f := fun j => if e ∈ G.edges j then θ j else 0)
    (fun j _ => ite_nonneg (h j) le_rfl) (mem_univ k)
  simpa only [load, ite_eq_left he] using hi

/-- The optimum is attained and at least the weight of one cycle at the lower capacity. -/
theorem optimum : ∃ θ : C → ℝ, G.Packing θ ∧ G.lo ≤ value θ ∧
    ∀ w, G.Packing w → value w ≤ value θ := by
  obtain ⟨k⟩ := G.cycle
  let w := fun j => if j = k then G.lo else 0
  have hw : G.Packing w := by
    refine ⟨fun _ => ite_nonneg G.pos.le le_rfl, fun e => ?_⟩
    unfold load
    rw [sum_eq_single_of_mem k (mem_univ k)]
    · split
      · simpa [w] using G.lower e
      · exact (G.positive e).le
    · intro j _ hj
      simp [w, hj]
  have compact : IsCompact {θ | G.Packing θ} := by
    have closed : IsClosed {θ | G.Packing θ} := by
      simp only [Packing, Set.ofPred_and, Set.ofPred_forall]
      refine (isClosed_iInter fun _ => isClosed_le continuous_const (continuous_apply _)).inter
        (isClosed_iInter fun e => isClosed_le ?_ continuous_const)
      unfold load
      apply continuous_finsetSum
      intro j _
      by_cases hj : e ∈ G.edges j
      · simp only [ite_eq_left hj]
        exact continuous_apply j
      · simp only [ite_eq_right hj]
        exact continuous_const
    refine (isCompact_Icc (a := fun _ : C => (0 : ℝ)) (b := fun _ => G.hi)).of_isClosed_subset
      closed ?_
    intro x hx
    refine ⟨hx.1, fun j => ?_⟩
    obtain ⟨e, he⟩ := G.used j
    exact (G.weight_le_load hx.1 he).trans ((hx.2 e).trans (G.upper e))
  have cv : Continuous (value (C := C)) :=
    continuous_finsetSum univ fun j _ => continuous_apply j
  obtain ⟨θ, hθ, best⟩ := compact.exists_isMaxOn ⟨w, hw⟩ cv.continuousOn
  refine ⟨θ, hθ, ?_, fun _ h => best h⟩
  simpa [value, w] using (show value w ≤ value θ from best hw)

/-- Scaling by an upper bound on every load ratio gives a feasible prefix. -/
theorem scale {θ : C → ℝ} (hθ : ∀ k, 0 ≤ θ k) {q : ℝ}
    (hq : 0 < q) (hload : ∀ e, G.load θ e / G.cap e ≤ q) :
    G.Packing (fun k => θ k / q) ∧ value (fun k => θ k / q) = value θ / q := by
  refine ⟨⟨fun k => div_nonneg (hθ k) hq.le, fun e => ?_⟩, ?_⟩
  · have h := (div_le_iff₀ (G.positive e)).mp (hload e)
    rw [mul_comm] at h
    have := (div_le_iff₀ hq).mpr h
    simpa only [load, div_eq_mul_inv, sum_mul, ite_mul, zero_mul] using this
  · simp only [value, div_eq_mul_inv, sum_mul]

variable [Fintype E]

/-- Weak duality proved directly by counting incidences in both orders. -/
theorem cover {d : E → ℝ} {a : ℝ} {w : C → ℝ} (hw : G.Packing w)
    (hd : ∀ e, 0 < d e) (ha : ∀ k, a ≤ G.length d k) :
    value w * a ≤ G.cost d := by
  unfold value
  rw [sum_mul]
  calc
    _ ≤ ∑ k, w k * G.length d k :=
      sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (ha k) (hw.1 k)
    _ = ∑ e, G.load w e * d e := by
      simp only [load, sum_mul, ite_mul, zero_mul]
      rw [sum_comm (s := univ (α := E))]
      simp only [sum_ite_mem, univ_inter, length, mul_sum]
    _ ≤ _ := sum_le_sum fun e _ => mul_le_mul_of_nonneg_right (hw.2 e) (hd e).le

end Packing

section Initialization
variable [Fintype E]

/-- Number of edges times the capacity ratio. -/
def M := (Fintype.card E : ℝ) * (G.hi / G.lo)

def δ := (1 + G.ε) * ((1 + G.ε) * G.M) ^ (-1 / G.ε)

def initial (e : E) := G.δ * G.hi / G.cap e

omit [Fintype E] in
private theorem ratio_one : 1 ≤ G.hi / G.lo :=
  (one_le_div G.pos).mpr G.bounds

private theorem ratio_le : G.hi / G.lo ≤ G.M := by
  let _ := G.hasEdge
  have hc : (1 : ℝ) ≤ Fintype.card E := by exact_mod_cast Fintype.card_pos (α := E)
  exact le_mul_of_one_le_left (zero_le_one.trans G.ratio_one) hc

private theorem M_one : 1 ≤ G.M := G.ratio_one.trans G.ratio_le

private theorem base_gt : 1 < (1 + G.ε) * G.M :=
  (lt_add_of_pos_right 1 G.eps).trans_le
    (le_mul_of_one_le_right (by linarith [G.eps]) G.M_one)

theorem δ_pos : 0 < G.δ :=
  mul_pos (by linarith [G.eps]) (rpow_pos_of_pos (zero_lt_one.trans G.base_gt) _)

/-- The log budget used by a single edge. -/
def budget := log (1 + G.ε) - log G.δ

private theorem budget_eq : G.budget = log ((1 + G.ε) * G.M) / G.ε := by
  unfold budget δ
  have h := zero_lt_one.trans G.base_gt
  rw [log_mul (by linarith [G.eps]) (rpow_pos_of_pos h _).ne', log_rpow h]
  ring

theorem budget_pos : 0 < G.budget := by
  rw [budget_eq]
  exact div_pos (log_pos G.base_gt) G.eps

private theorem log_initial : log (G.M * G.δ) = -(1 - G.ε) * G.budget := by
  have hM := zero_lt_one.trans_le G.M_one
  have h : G.ε * G.budget = log (1 + G.ε) + log G.M := by
    rw [budget_eq, mul_div_cancel₀ _ G.eps.ne', log_mul (by linarith [G.eps]) hM.ne']
  rw [log_mul hM.ne' G.δ_pos.ne']
  unfold budget at *
  linarith only [h]

private theorem small_initial : G.M * G.δ < 1 := by
  apply (log_neg_iff (mul_pos (zero_lt_one.trans_le G.M_one) G.δ_pos)).mp
  rw [log_initial]
  exact mul_neg_of_neg_of_pos (neg_neg_of_pos (sub_pos.mpr G.small)) G.budget_pos

private theorem initial_lower (e : E) : G.δ ≤ G.initial e :=
  (le_div_iff₀ (G.positive e)).mpr (mul_le_mul_of_nonneg_left (G.upper e) G.δ_pos.le)

private theorem initial_upper (e : E) : G.initial e < 1 := by
  have h : G.hi / G.cap e ≤ G.M :=
    (div_le_div_of_nonneg_left (G.pos.trans_le G.bounds).le G.pos (G.lower e)).trans G.ratio_le
  rw [initial, mul_comm, mul_div_right_comm]
  exact (mul_le_mul_of_nonneg_right h G.δ_pos.le).trans_lt G.small_initial

private theorem cost_initial {P : ℝ} (hP : G.lo ≤ P) :
    G.cost G.initial ≤ P * (G.M * G.δ) := by
  unfold cost initial
  simp only [mul_div_cancel₀ _ (G.positive _).ne', sum_const, card_univ, nsmul_eq_mul]
  calc
    _ = G.lo * (G.M * G.δ) := by
      unfold M
      have := G.pos
      field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_right hP
      (mul_pos (zero_lt_one.trans_le G.M_one) G.δ_pos).le

end Initialization

/-! ## Exact routing steps and completed passes -/

def bump (θ : C → ℝ) (k : C) (γ : ℝ) (j : C) := θ j + if j = k then γ else 0

def charge (k : C) (γ : ℝ) (e : E) := if e ∈ G.edges k then γ else 0

def update (d : E → ℝ) (k : C) (γ : ℝ) (e : E) :=
  d e * (1 + G.ε * (G.charge k γ e / G.cap e))

/-- The prescription in the paper is the largest permitted increment. -/
theorem increment (k : C) :
    ∃ γ : ℝ, 0 < γ ∧ (∀ e ∈ G.edges k, γ ≤ G.cap e) ∧ ∃ e ∈ G.edges k, γ = G.cap e := by
  obtain ⟨e, he, h⟩ := exists_min_image (G.edges k) G.cap (G.used k)
  exact ⟨_, G.positive e, h, e, he, rfl⟩

private theorem value_bump [Fintype C] (θ : C → ℝ) (k : C) (γ : ℝ) :
    value (bump θ k γ) = value θ + γ := by
  simp [value, bump, sum_add_distrib]

private theorem load_bump [Fintype C] (θ : C → ℝ) (k : C) (γ : ℝ) (e : E) :
    G.load (bump θ k γ) e = G.load θ e + G.charge k γ e := by
  simp only [load, bump, charge]
  rw [← sum_ite_eq' (s := univ) k (fun j => if e ∈ G.edges j then γ else 0) |>.trans
    (ite_eq_left (mem_univ k)), ← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  by_cases h : j = k
  · subst j
    by_cases he : e ∈ G.edges k <;> simp [he]
  · simp [h]

private theorem cost_update [Fintype E] (d : E → ℝ) (k : C) (γ : ℝ) :
    G.cost (G.update d k γ) = G.cost d + G.ε * γ * G.length d k := by
  have term (e : E) : G.cap e * G.update d k γ e =
      G.cap e * d e + G.ε * γ * (if e ∈ G.edges k then d e else 0) := by
    unfold update charge
    split
    · have := G.positive e
      field_simp
    · ring
  simp only [cost, term, sum_add_distrib, ← mul_sum, sum_ite_mem, univ_inter, length]

private theorem log_factor {x : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1) :
    x * log (1 + G.ε) ≤ log (1 + G.ε * x) := by
  have conc := strictConcaveOn_log_Ioi.concaveOn.2
    (show 1 + G.ε ∈ Set.Ioi (0 : ℝ) from by change 0 < _; linarith [G.eps])
    (show (1 : ℝ) ∈ Set.Ioi (0 : ℝ) from one_pos) hx (sub_nonneg.mpr hx')
    (by ring : x + (1 - x) = 1)
  simpa only [smul_eq_mul, log_one, mul_zero, add_zero,
    show x * (1 + G.ε) + (1 - x) * 1 = 1 + G.ε * x by ring] using conc

private theorem cost_pos [Fintype E] {d : E → ℝ} (hd : ∀ e, 0 < d e) :
    0 < G.cost d := by
  let _ := G.hasEdge
  exact sum_pos (fun i _ => mul_pos (G.positive i) (hd i)) univ_nonempty

/-- One multiplicative update only changes the lengths of the chosen edges. -/
private theorem edge_step {d : E → ℝ} {k : C} {γ : ℝ} (hd : ∀ e, 0 < d e)
    (hsmall : ∀ e, d e < 1 + G.ε) (hγ : 0 < γ) (hcap : ∀ e ∈ G.edges k, γ ≤ G.cap e)
    (hshort : G.length d k < 1) (e : E) :
    d e ≤ G.update d k γ e ∧ G.update d k γ e < 1 + G.ε ∧
      log (d e) + G.charge k γ e / G.cap e * log (1 + G.ε) ≤ log (G.update d k γ e) := by
  by_cases he : e ∈ G.edges k
  · have hde : d e < 1 :=
      (single_le_sum (fun i _ => (hd i).le) he).trans_lt hshort
    have hx := div_pos hγ (G.positive e)
    have hx' := (div_le_one (G.positive e)).mpr (hcap e he)
    have hf := mul_pos G.eps hx
    have hf' := mul_le_of_le_one_right G.eps.le hx'
    simp only [update, charge, ite_eq_left he]
    refine ⟨le_mul_of_one_le_right (hd e).le (by linarith), ?_, ?_⟩
    · exact (mul_lt_of_lt_one_left (by linarith) hde).trans_le (by linarith)
    · rw [log_mul (hd e).ne' (by linarith)]
      exact add_le_add_right (G.log_factor hx.le hx') _
  · simp [update, charge, he, hsmall e]

variable [Fintype E]

/-- A run records exactly the information needed of the cycle oracle.
A route may send any positive amount up to the minimum capacity.
A pass raises the threshold only after exhausting all eligible cycles. -/
inductive Run : ℝ → (E → ℝ) → (C → ℝ) → Prop
  | start : Run G.δ G.initial (fun _ => 0)
  | route {a d θ k γ} (prev : Run a d θ) (active : a < 1)
      (hγ : 0 < γ) (cap : ∀ e ∈ G.edges k, γ ≤ G.cap e)
      (short : G.length d k < min 1 ((1 + G.ε) * a)) :
      Run a (G.update d k γ) (bump θ k γ)
  | pass {a d θ} (prev : Run a d θ)
      (exhausted : ∀ k, min 1 ((1 + G.ε) * a) ≤ G.length d k) :
      Run ((1 + G.ε) * a) d θ

variable [Fintype C]

private theorem growth {w : C → ℝ} (hw : G.Packing w) (hP : 0 < value w)
    {d d' : E → ℝ} {k : C} {a γ : ℝ}
    (hd : ∀ e, 0 < d e) (hd' : ∀ e, 0 < d' e)
    (covering : ∀ j, a ≤ G.length d j)
    (hγ : 0 < γ) (hshort : G.length d k < (1 + G.ε) * a)
    (step : d' = G.update d k γ) :
    value w * (log (G.cost d') - log (G.cost d)) ≤ G.ε * (1 + G.ε) * γ := by
  have hc := G.cost_pos hd
  have hc' := G.cost_pos hd'
  have hlog := log_le_sub_one_of_pos (div_pos hc' hc)
  rw [log_div hc'.ne' hc.ne'] at hlog
  refine (mul_le_mul_of_nonneg_left hlog hP.le).trans ?_
  have hs : value w * G.length d k ≤ (1 + G.ε) * G.cost d := by
    calc
      _ ≤ value w * ((1 + G.ε) * a) := mul_le_mul_of_nonneg_left hshort.le hP.le
      _ = (1 + G.ε) * (value w * a) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (G.cover hw hd covering) (by linarith [G.eps])
  have h := mul_le_mul_of_nonneg_left hs (mul_pos G.eps hγ).le
  rw [step, cost_update]
  field_simp
  linarith only [h]

/-- Simultaneous bounds for the load on each edge and for the total dual cost. -/
private structure Invariant (w : C → ℝ) (a : ℝ) (d : E → ℝ) (θ : C → ℝ) : Prop where
  pos : ∀ e, 0 < d e
  small : ∀ e, d e < 1 + G.ε
  lower : ∀ k, min 1 a ≤ G.length d k
  nonneg : ∀ k, 0 ≤ θ k
  edge : ∀ e, log G.δ + G.load θ e / G.cap e * log (1 + G.ε) ≤ log (d e)
  total : value w * (log (G.cost d) - log (value w) + (1 - G.ε) * G.budget) ≤
    G.ε * (1 + G.ε) * value θ

private theorem invariant {w : C → ℝ} (hw : G.Packing w) (hlo : G.lo ≤ value w)
    {a : ℝ} {d : E → ℝ} {θ : C → ℝ} (run : G.Run a d θ) : G.Invariant w a d θ := by
  have hP := G.pos.trans_le hlo
  induction run with
  | start =>
    have hd (e : E) := G.δ_pos.trans_le (G.initial_lower e)
    refine ⟨hd, fun e => (G.initial_upper e).trans (lt_add_of_pos_right _ G.eps),
      fun k => ?_, fun _ => le_rfl, fun e => ?_, ?_⟩
    · obtain ⟨e, he⟩ := G.used k
      exact (min_le_right _ _).trans ((G.initial_lower e).trans
        (single_le_sum (fun i _ => (hd i).le) he))
    · simpa [load] using log_le_log G.δ_pos (G.initial_lower e)
    · have h := log_le_log (G.cost_pos hd) (G.cost_initial hlo)
      rw [log_mul hP.ne' (mul_pos (zero_lt_one.trans_le G.M_one) G.δ_pos).ne', log_initial] at h
      simp only [value, sum_const_zero, mul_zero]
      exact mul_nonpos_of_nonneg_of_nonpos hP.le (by unfold value at h; linarith only [h])
  | pass _ exhausted ih => exact { ih with lower := exhausted }
  | @route a d θ k γ _ active hγ cap short ih =>
    obtain ⟨h1, h2⟩ := lt_min_iff.mp short
    have step := G.edge_step ih.pos ih.small hγ cap h1
    have hd (e : E) := (ih.pos e).trans_le (step e).1
    refine ⟨hd, fun e => (step e).2.1, fun j => ?_, fun j => ?_, fun e => ?_, ?_⟩
    · exact (ih.lower j).trans (sum_le_sum fun e _ => (step e).1)
    · exact add_nonneg (ih.nonneg j) (ite_nonneg hγ.le le_rfl)
    · rw [load_bump, add_div]
      linarith only [ih.edge e, (step e).2.2]
    · have ha : ∀ j, a ≤ G.length d j := by
        simpa only [min_eq_right active.le] using ih.lower
      have hg := G.growth hw hP ih.pos hd ha hγ h2 rfl
      rw [value_bump]
      linarith only [hg, ih.total]

/-- The returned scale is the largest load ratio. -/
def congestion (θ : C → ℝ) : ℝ :=
  univ.sup' (by let _ := G.hasEdge; exact univ_nonempty) (fun e => G.load θ e / G.cap e)

private theorem congestion_ge (θ : C → ℝ) (e : E) :
    G.load θ e / G.cap e ≤ G.congestion θ :=
  le_sup' (f := fun e => G.load θ e / G.cap e) (mem_univ e)

private theorem congestion_pos {θ : C → ℝ} (hn : ∀ k, 0 ≤ θ k) (hF : 0 < value θ) :
    0 < G.congestion θ := by
  by_contra! h
  refine hF.not_ge (sum_nonpos fun k _ => ?_)
  obtain ⟨e, he⟩ := G.used k
  have ht := (div_le_iff₀ (G.positive e)).mp ((G.congestion_ge θ e).trans h)
  rw [zero_mul] at ht
  exact (G.weight_le_load hn he).trans ht

/-- Every prefix yields a feasible packing, including the empty one.
At zero weight the formula gives the zero packing by totalized division. -/
theorem prefix_packing {a : ℝ} {d : E → ℝ} {θ : C → ℝ} (run : G.Run a d θ) :
    G.Packing (fun k => θ k / G.congestion θ) := by
  obtain ⟨_, hw, hlo, _⟩ := G.optimum
  have hn := (G.invariant hw hlo run).nonneg
  rcases lt_or_ge 0 (value θ) with hF | hF
  · exact (G.scale hn (G.congestion_pos hn hF) (G.congestion_ge θ)).1
  have hz (k : C) : θ k = 0 :=
    le_antisymm ((single_le_sum (fun j _ => hn j) (mem_univ k)).trans hF) (hn k)
  refine ⟨fun k => by simp [hz], fun e => ?_⟩
  simpa [load, hz] using (G.positive e).le

/-- The factor for a complete exact run, without a floating point search assumption. -/
def factor := (1 - G.ε) * log (1 + G.ε) / (G.ε * (1 + G.ε))

/-- Proposition "packing". The objective of the normalized packing strictly
exceeds the claimed fraction of every feasible packing, including the
attained optimum of the retained family. The proof does not require that
the chosen eligible cycle be the shortest one. -/
theorem approximation {a : ℝ} {d : E → ℝ} {θ : C → ℝ} (run : G.Run a d θ) (done : 1 ≤ a) :
    0 < G.congestion θ ∧ G.Packing (fun k => θ k / G.congestion θ) ∧
    ∀ v, G.Packing v → G.factor * value v < value (fun k => θ k / G.congestion θ) := by
  obtain ⟨w, hw, hlo, best⟩ := G.optimum
  have hP := G.pos.trans_le hlo
  have I := G.invariant hw hlo run
  have cover1 : ∀ k, 1 ≤ G.length d k := by
    simpa only [min_eq_left done] using I.lower
  have hcost := G.cover hw I.pos cover1
  rw [mul_one] at hcost
  have heps := sub_pos.mpr G.small
  have hr := lt_add_of_pos_right (1 : ℝ) G.eps
  have hden := mul_pos G.eps (zero_lt_one.trans hr)
  have lower : value w * ((1 - G.ε) * G.budget) ≤ G.ε * (1 + G.ε) * value θ := by
    refine le_trans ?_ I.total
    exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_left
      (sub_nonneg.mpr (log_le_log hP hcost))) hP.le
  have hF := pos_of_mul_pos_right
    ((mul_pos hP (mul_pos heps G.budget_pos)).trans_le lower) hden.le
  have hq := G.congestion_pos I.nonneg hF
  obtain ⟨packing, eq⟩ := G.scale I.nonneg hq (G.congestion_ge θ)
  refine ⟨hq, packing, fun v hv => ?_⟩
  have hfactor := div_pos (mul_pos heps (log_pos hr)) hden
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_left (best v hv) hfactor.le) ?_
  have upper : G.congestion θ * log (1 + G.ε) < G.budget := by
    unfold congestion budget
    obtain ⟨e, _, he⟩ := exists_mem_eq_sup' (s := univ)
      (by let _ := G.hasEdge; exact univ_nonempty) (fun e => G.load θ e / G.cap e)
    rw [he]
    linarith only [I.edge e, log_lt_log (I.pos e) (I.small e)]
  have strict := mul_lt_mul_of_pos_left upper (mul_pos hP heps)
  rw [eq, factor, div_mul_eq_mul_div, div_lt_div_iff₀ hden hq]
  linarith only [lower, strict]

end Network
end Minlp.FrustratedMW
