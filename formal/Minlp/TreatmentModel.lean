module

public import Minlp.TreatmentDecomposition

@[expose] public section

/-!
# From proportional splitters to the treatment history model

An arc has either a source or a unit as tail, and an outlet or a unit
as head. The water channel has concentration and retention one. All
other channels carry contaminant masses. The raw vector `q` records
post-treatment arc quantities, whereas `before` assigns the inlet
quantities to outgoing arcs before applying retention.

The concentration formulation permits units without outgoing arcs.
Water conservation forces their throughput to be zero. No walk with a
positive injection and positive transitions can end at such a unit.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.TreatmentPaths

/-- Fixed data. An absent upper bound imposes no mass row at zero flow. -/
structure Plant (A U S D K : Type*) where
  tail : A → S ⊕ U
  head : A → D ⊕ U
  water : K
  c : S → K → ℝ
  c_nonneg : 0 ≤ c
  c_water : ∀ s, c s water = 1
  α : U → K → ℝ
  lo : ∀ u k, 0 ≤ α u k
  hi : ∀ u k, α u k ≤ 1
  conserve : ∀ u, α u water = 1
  lower : U → K → ℝ
  upper : U → K → Option ℝ

namespace Plant

variable {A U S D K : Type*} [Fintype A] (G : Plant A U S D K)

def incoming (u : U) := univ.filter fun a => G.head a = .inr u
def outgoing (u : U) := univ.filter fun a => G.tail a = .inr u
def first (s : S) := univ.filter fun a => G.tail a = .inl s

def inlet (q : A → K → ℝ) (u : U) (k : K) := ∑ a ∈ G.incoming u, q a k

def Box (u : U) (m : K → ℝ) : Prop :=
  ∀ k, G.lower u k * m G.water ≤ m k ∧
    ∀ h, G.upper u k = some h → m k ≤ h * m G.water

/-- Common rows of the two raw formulations. -/
structure Rows (W : S → ℝ) (q : A → K → ℝ) : Prop where
  nonneg : 0 ≤ q
  supply : ∀ s, (∑ a ∈ G.first s, q a G.water) = W s
  source : ∀ a s, G.tail a = .inl s → ∀ k, q a k = q a G.water * G.c s k
  water : ∀ u, (∑ a ∈ G.outgoing u, q a G.water) = G.inlet q u G.water
  box : ∀ u, G.Box u (G.inlet q u)

/-- The inlet and outgoing product equations in the concentration form. -/
def Concentration (q : A → K → ℝ) (d : U → K → ℝ) : Prop :=
  ∀ u k, G.inlet q u k = d u k * G.inlet q u G.water ∧
    ∀ a ∈ G.outgoing u, q a k = G.α u k * d u k * q a G.water

/-- The split-fraction equations. The empty-split exception is only
needed when converting from the concentration form. -/
structure Split (q : A → K → ℝ) (x : U → A → ℝ) : Prop where
  nonneg : ∀ u a, a ∈ G.outgoing u → 0 ≤ x u a
  total : ∀ u, (G.outgoing u).Nonempty → ∑ a ∈ G.outgoing u, x u a = 1
  arc : ∀ u a, a ∈ G.outgoing u → ∀ k, q a k = x u a * (G.α u k * G.inlet q u k)

variable {G} {W : S → ℝ} {q : A → K → ℝ} {x : U → A → ℝ}

/-- A common set of fractions works for all channels, even at dry units. -/
theorem Rows.split_of_concentration (h : G.Rows W q) {d : U → K → ℝ}
    (hc : G.Concentration q d) : ∃ x, G.Split q x := by
  have localSplit (u : U) : ∃ y : A → ℝ,
      (∀ a ∈ G.outgoing u, 0 ≤ y a) ∧
      ((G.outgoing u).Nonempty → ∑ a ∈ G.outgoing u, y a = 1) ∧
      ∀ a ∈ G.outgoing u, ∀ k, q a k = y a * (G.α u k * G.inlet q u k) := by
    by_cases hn : (G.outgoing u).Nonempty
    · have : Nonempty ↥(G.outgoing u) := hn.to_subtype
      obtain ⟨z, hz, hs, _, hm⟩ :=
        (point_split (fun a : G.outgoing u => q a G.water) (G.inlet q u G.water)
          (fun a k => q a k) (G.inlet q u) (d u) (G.α u)
          (fun a => h.nonneg a G.water) ((sum_coe_sort _ _).trans (h.water u))
          (fun k => (hc u k).1)).mp (fun a k => (hc u k).2 a a.property)
      let y (a : A) := if ha : a ∈ G.outgoing u then z ⟨a, ha⟩ else 0
      refine ⟨y, fun a ha => ?_, fun _ => ?_, fun a ha k => ?_⟩
      · simpa [y, ha] using hz ⟨a, ha⟩
      · rw [← sum_coe_sort]
        simpa [y] using hs
      · simpa [y, ha] using hm ⟨a, ha⟩ k
    · exact ⟨0, fun _ _ => le_rfl, fun he => (hn he).elim,
        fun a ha => (hn ⟨a,ha⟩).elim⟩
  choose y hy hs hm using localSplit
  exact ⟨y, hy, hs, hm⟩

variable (G)

def keep (a : A) : K → ℝ := (G.tail a).elim (fun _ _ => 1) G.α

def treated (r : A → K → ℝ) (a : A) (k : K) := G.keep a k * r a k

def transition (x : U → A → ℝ) (a b : A) : ℝ :=
  (G.head a).elim (fun _ => 0) fun u => if G.tail b = .inr u then x u b else 0

def injection (q : A → K → ℝ) (a : A) : ℝ :=
  (G.tail a).elim (fun _ => q a G.water) (fun _ => 0)

def composition (a : A) : K → ℝ := (G.tail a).elim G.c (fun _ _ => 1)

def before (x : U → A → ℝ) (q : A → K → ℝ) (a : A) (k : K) : ℝ :=
  (G.tail a).elim (fun _ => q a k) fun u => x u a * G.inlet q u k

variable {G}

theorem transition_row {a : A} {u : U} (ha : G.head a = .inr u) (x : U → A → ℝ) :
    ∑ b, G.transition x a b = ∑ b ∈ G.outgoing u, x u b := by
  simp [transition, ha, outgoing, sum_filter]

def Split.network (h : G.Split q x) : Network A K where
  water := G.water
  P := G.transition x
  pos a b := by
    cases ha : G.head a with
    | inl d => simp [transition, ha]
    | inr u =>
      by_cases hb : G.tail b = .inr u
      · simpa [transition, ha, hb] using h.nonneg u b (by simp [outgoing, hb])
      · simp [transition, ha, hb]
  row a := by
    cases ha : G.head a with
    | inl d => simp [transition, ha]
    | inr u =>
      rw [transition_row ha]
      rcases (G.outgoing u).eq_empty_or_nonempty with he | hn
      · simp [he]
      · exact (h.total u hn).le
  keep := G.keep
  lo a k := by cases ha : G.tail a <;> simp [keep, ha, G.lo]
  hi a k := by cases ha : G.tail a <;> simp [keep, ha, G.hi]
  conserve a := by cases ha : G.tail a <;> simp [keep, ha, G.conserve]

theorem Split.treated_before (h : G.Split q x) : G.treated (G.before x q) = q := by
  funext a k
  cases ha : G.tail a with
  | inl s => simp [treated, keep, before, ha]
  | inr u =>
    simp only [treated, keep, before, ha, Sum.elim_inr]
    exact (mul_left_comm _ _ _).trans (h.arc u a (by simp [outgoing, ha]) k).symm

theorem Split.step_at_unit (h : G.Split q x) (r : A → K → ℝ)
    {b : A} {u : U} (hb : G.tail b = .inr u) (k : K) :
    h.network.step r b k = x u b * G.inlet (G.treated r) u k := by
  unfold Network.step inlet incoming
  rw [sum_filter, mul_sum]
  refine sum_congr rfl fun a _ => ?_
  cases ha : G.head a <;> simp [network, transition, ha, hb, treated, ite_mul, mul_ite, eq_comm]
  split <;> simp_all

theorem Split.balance (h : G.Split q x) (hr : G.Rows W q) :
    h.network.Balance (G.injection q) G.composition (G.before x q) where
  weights a := by
    cases ha : G.tail a <;> simp [injection, ha]
    exact hr.nonneg a G.water
  sources a k := by
    cases ha : G.tail a <;> simp [composition, ha]
    exact G.c_nonneg _ k
  unit a := by cases ha : G.tail a <;> simp [composition, ha, network, G.c_water]
  nonneg a k := by
    cases ha : G.tail a with
    | inl s => simpa [before, ha] using hr.nonneg a k
    | inr u =>
      simp only [before, ha, Sum.elim_inr, Pi.zero_apply]
      exact mul_nonneg (h.nonneg u a (by simp [outgoing, ha]))
        (sum_nonneg fun b _ => hr.nonneg b k)
  eq a k := by
    cases ha : G.tail a with
    | inl s =>
      have hz (b : A) : h.network.P b a = 0 := by
        cases hb : G.head b <;> simp [network, transition, ha, hb]
      simpa [Network.step, hz, before, injection, composition, ha] using hr.source a s ha k
    | inr u => simp [h.step_at_unit _ ha, h.treated_before, before, injection, ha]

theorem Split.water_before (h : G.Split q x) (a : A) :
    G.before x q a G.water = q a G.water := by
  have eq := congrFun (congrFun h.treated_before a) G.water
  change G.keep a G.water * _ = _ at eq
  simpa only [show G.keep a G.water = 1 from h.network.conserve a, one_mul] using eq

/-- Pre-treatment bounds also hold on every outgoing allocation, including
mass on a zero-water arc with an absent upper bound. -/
theorem Split.box_before (h : G.Split q x) (hr : G.Rows W q)
    {u : U} {a : A} (ha : a ∈ G.outgoing u) : G.Box u (G.before x q a) := by
  have ht : G.tail a = .inr u := (mem_filter.mp ha).2
  intro k
  simp only [before, ht, Sum.elim_inr]
  have hx := h.nonneg u a ha
  have hb := hr.box u k
  constructor
  · rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left hb.1 hx
  · intro b he
    rw [mul_left_comm b]
    exact mul_le_mul_of_nonneg_left (hb.2 b he) hx

/-- Outlet bounds after retention. The two final rows are independent, so
the lower bound still applies when the upper bound is absent. -/
theorem Split.outlet (h : G.Split q x) (hr : G.Rows W q)
    {u : U} {a : A} (ha : a ∈ G.outgoing u) (k : K) :
    G.α u k * G.lower u k * q a G.water ≤ q a k ∧
    ∀ b, G.upper u k = some b → q a k ≤ G.α u k * b * q a G.water := by
  have ht : G.tail a = .inr u := (mem_filter.mp ha).2
  have eq : G.α u k * G.before x q a k = q a k := by
    simpa [treated, keep, ht] using congrFun (congrFun h.treated_before a) k
  have hb := h.box_before hr ha k
  rw [← h.water_before a]
  rw [← eq, mul_assoc]
  refine ⟨mul_le_mul_of_nonneg_left hb.1 (G.lo u k), fun b he => ?_⟩
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (hb.2 b he) (G.lo u k)

/-- The actual circulation cone, written before treatment on the arcs.
There is no split constraint on circulation columns. -/
structure Closed (G : Plant A U S D K) (r : A → K → ℝ) : Prop where
  nonneg : 0 ≤ r
  source : ∀ a s, G.tail a = .inl s → r a = 0
  discharge : ∀ a d, G.head a = .inl d → r a = 0
  balance : ∀ u k, (∑ b ∈ G.outgoing u, r b k) = G.inlet (G.treated r) u k
  box : ∀ u a, a ∈ G.outgoing u → G.Box u (r a)

theorem Split.closed (h : G.Split q x) (hr : G.Rows W q) {r : A → K → ℝ}
    (hn : 0 ≤ r) (he : h.network.step r = r)
    (hv : ∀ a, r a = 0 ∨ r a = G.before x q a) : G.Closed r := by
  refine ⟨hn, ?_, ?_, ?_, ?_⟩
  · intro a s ha
    apply Network.stationary_internal hn he (Or.inl ?_)
    intro b
    cases hb : G.head b <;> simp [network, transition, ha, hb]
  · intro a d ha
    exact Network.stationary_internal hn he (Or.inr (by simp [network, transition, ha]))
  · intro u k
    rcases (G.outgoing u).eq_empty_or_nonempty with hz | hp
    · rw [hz, sum_empty]
      symm
      apply sum_eq_zero
      intro a ha
      have hd : ∑ b, h.network.P a b < 1 := by
        change ∑ b, G.transition x a b < 1
        rw [transition_row (G := G) (u := u) (mem_filter.mp ha).2, hz]
        simp
      simp [treated, Network.stationary_internal hn he (Or.inr hd)]
    calc
      _ = ∑ b ∈ G.outgoing u, x u b * G.inlet (G.treated r) u k := by
        refine sum_congr rfl fun b hb => ?_
        exact (congrFun (congrFun he b) k).symm.trans (h.step_at_unit r (mem_filter.mp hb).2 k)
      _ = _ := by rw [← sum_mul, h.total u hp, one_mul]
  · intro u a ha
    rcases hv a with hz | hf
    · simp [Box, hz]
    · rw [hf]
      exact h.box_before hr ha

theorem Split.residual_closed (h : G.Split q x) (hr : G.Rows W q) :
    G.Closed (h.network.residual (G.before x q)) := by
  have hb := h.balance hr
  obtain ⟨hn, he⟩ := h.network.circulation hb.nonneg hb.decreases
  exact h.closed hr hn he (fun a => (hb.residual_vectors a).imp_right And.left)


variable (G)

/-- A physical walk with the actual flows and masses on its traversed arcs.
This definition does not depend on the chosen splits or the given point. -/
inductive History : A → (K → ℝ) → (A → K → ℝ) → Prop
  | exit (a γ) (d : D) (hd : G.head a = .inl d) :
      History a γ (Pi.single a (fun k => G.keep a k * γ k))
  | next {a b γ y} (u : U) (ha : G.head a = .inr u) (hb : G.tail b = .inr u)
      (hy : History b (fun k => G.keep a k * γ k) y) :
      History a γ (Pi.single a (fun k => G.keep a k * γ k) + y)

/-- Sum arc tags at each source. -/
def origin (f : A → ℝ) (s : S) := ∑ a ∈ G.first s, f a

/-- The finite lifted relaxation, before imposing inlet, outlet or side rows.
The first coordinate indexes a walk by its pre-treatment inventory, and the
second is its tag on the originating arc. -/
def Lift (W : S → ℝ) (q : A → K → ℝ) : Prop :=
  ∃ (r : A → K → ℝ) (F : Finset ((A → K → ℝ) × (A → ℝ)))
    (w : ((A → K → ℝ) × (A → ℝ)) → ℝ),
    G.Closed r ∧
    (∀ y ∈ F, ∃ s a, G.tail a = .inl s ∧ G.History a (G.c s) (G.treated y.1) ∧
      y.2 = Pi.single a 1) ∧
    (∀ y ∈ F, 0 ≤ w y) ∧
    q = G.treated r + ∑ y ∈ F, w y • G.treated y.1 ∧
    W = ∑ y ∈ F, w y • G.origin y.2

variable {G}

private theorem Rows.positive_inlet (hr : G.Rows W q) {a : A} {u : U}
    (ha : G.head a = .inr u) (hp : 0 < q a G.water) :
    0 < G.inlet q u G.water :=
  hp.trans_le (single_le_sum (f := fun b => q b G.water) (fun b _ => hr.nonneg b G.water)
    (by simp [incoming, ha]))

private theorem Split.retained_single (h : G.Split q x) (a : A) (γ : K → ℝ) :
    h.network.retained (Pi.single a γ) = Pi.single a (fun k => G.keep a k * γ k) := by
  funext b k
  change G.keep b k * (Pi.single a γ : A → K → ℝ) b k = _
  by_cases he : b = a <;> simp [he]

/-- Along a positively injected walk, each visited arc has positive water.
Thus a deficient transition row signals a genuine outlet. -/
theorem Split.history (h : G.Split q x) (hr : G.Rows W q)
    {a : A} {γ : K → ℝ} {y : A → K → ℝ} (hp : 0 < q a G.water)
    (hy : h.network.History a γ y) :
    G.History a γ (h.network.retained y) := by
  induction hy with
  | exit a γ he =>
    rw [h.retained_single]
    cases ha : G.head a with
    | inl d => exact .exit a γ d ha
    | inr u =>
      have ho : (G.outgoing u).Nonempty := by
        have hf := hr.positive_inlet ha hp
        rw [← hr.water u] at hf
        by_contra hn
        simp [not_nonempty_iff_eq_empty.mp hn] at hf
      change ∑ b, G.transition x a b < 1 at he
      rw [transition_row ha, h.total u ho] at he
      exact (lt_irrefl _ he).elim
  | @next a b γ y ht _ ih =>
    rw [map_add, h.retained_single]
    cases ha : G.head a with
    | inl d => simp [network, transition, ha] at ht
    | inr u =>
      by_cases hb : G.tail b = .inr u
      · have hx : 0 < x u b := by simpa [network, transition, ha, hb] using ht
        apply History.next u ha hb
        apply ih
        rw [h.arc u b (by simp [outgoing, hb]), G.conserve, one_mul]
        exact mul_pos hx (hr.positive_inlet ha hp)
      · simp [network, transition, ha, hb] at ht

/-- Finite-support decomposition into physical walks and a closed circulation
with the prescribed boxes. The source totals are recovered individually. -/
theorem Split.decomposition [Fintype K] (h : G.Split q x) (hr : G.Rows W q) :
    G.Lift W q := by
  obtain ⟨F,w,hw,hn,he,hs⟩ := (h.balance hr).decomposition
  refine ⟨_, F, w, h.residual_closed hr, ?_, fun y _ => hn y, ?_, ?_⟩
  · intro y hy
    obtain ⟨a, hp, ha, ht⟩ := hw y hy
    cases hs : G.tail a with
    | inl s =>
      simp only [injection, hs, Sum.elim_inl] at hp
      refine ⟨s, a, hs, ?_, ht⟩
      change G.History a (G.c s) (h.network.retained y.1)
      simpa [composition, hs] using h.history hr hp ha
    | inr u => simp [injection, hs] at hp
  · have ht := congrArg h.network.retained he
    rw [map_add, map_sum] at ht
    simp only [map_smul] at ht
    exact h.treated_before.symm.trans ht
  · funext s
    have hi : W s = G.origin (G.injection q) s := by
      refine (hr.supply s).symm.trans (sum_congr rfl fun a ha => ?_)
      have ha' : G.tail a = .inl s := (mem_filter.mp ha).2
      simp [injection, ha']
    rw [hi, hs]
    simp only [origin, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mul_sum]
    rw [sum_comm]

theorem origin_single {a : A} {s : S} (ha : G.tail a = .inl s) :
    G.origin (Pi.single a 1) = Pi.single s 1 := by
  funext t
  simp [origin, first, Pi.single_apply, ha, eq_comm]

/-- Price both the physical arc columns and the supply columns. Every
source gets its own lower bound, including sources with no outlet route. -/
theorem Lift.pricing [Fintype S] (h : G.Lift W q)
    (p : ((A → K → ℝ) × (S → ℝ)) →ₗ[ℝ] ℝ) (η : S → ℝ)
    (hc : ∀ r, G.Closed r → 0 ≤ p (G.treated r, 0))
    (hw : ∀ s a y, G.tail a = .inl s → G.History a (G.c s) y →
      η s ≤ p (y, Pi.single s 1)) :
    ∑ s, W s * η s ≤ p (q, W) := by
  obtain ⟨r,F,w,hr,hf,hn,hq,hs⟩ := h
  have he : (q,W) = (G.treated r, (0 : S → ℝ)) +
      ∑ y ∈ F, w y • (G.treated y.1, G.origin y.2) := by
    exact Prod.ext (by simpa only [Prod.fst_add, Prod.fst_sum, Prod.smul_fst] using hq)
      (by simpa only [Prod.snd_add, Prod.snd_sum, Prod.smul_snd, zero_add] using hs)
  rw [he, map_add, map_sum]
  refine le_add_of_nonneg_of_le (hc r hr) ?_
  rw [hs]
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, sum_mul, map_smul]
  rw [sum_comm]
  refine sum_le_sum fun y hy => ?_
  obtain ⟨s,a,ha,hh,ht⟩ := hf y hy
  rw [ht, origin_single ha]
  simpa [Pi.single_apply] using mul_le_mul_of_nonneg_left (hw s a _ ha hh) (hn y hy)

end Plant
end Minlp.TreatmentPaths
