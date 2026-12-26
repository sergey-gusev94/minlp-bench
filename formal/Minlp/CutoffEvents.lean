module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Dedup
public import Mathlib.Data.Finset.Range
public import Mathlib.Data.Finset.Lattice.Fold
public import Mathlib.Data.Fintype.Prod
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Order.Compact

@[expose] public section

/-!
# Integer bound tightening for every objective cutoff

The event sweep of `report/theory/integer-cutoff-events/method.tex`. Store each
interval as upper bounds on both x and -x. A single pointwise order then represents
inclusion of nonempty boxes, and flooring both maxima rounds both sides inward.
Each event records a threshold inclusive at its lower end. Empty intervals and
infeasible faces are handled without any assumption of feasible corner points.
-/

noncomputable section
open scoped Classical
open Finset

namespace Minlp.CutoffEvents

abbrev Face (ι : Type*) := ι × Bool
abbrev Box (ι : Type*) := Face ι → ℤ
abbrev Cost := WithTop ℝ

variable {ι Z : Type*}

def Valid (p : Box ι) : Prop := ∀ i, 0 ≤ p (i, true) + p (i, false)

private theorem Valid.mono {p q : Box ι} (h : Valid q) (sub : q ≤ p) : Valid p :=
  fun i => (h i).trans (add_le_add (sub _) (sub _))

def width [Fintype ι] (p : Box ι) : ℕ :=
  ∑ i, (p (i, true) + p (i, false)).toNat

private theorem narrower [Fintype ι] {p q : Box ι} (hq : Valid q) (sub : q < p) :
    width q < width p := by
  obtain ⟨⟨i,b⟩, h⟩ := not_forall.mp (show ¬ ∀ j, p j ≤ q j from sub.not_ge)
  refine sum_lt_sum (fun j _ => Int.toNat_le_toNat (add_le_add (sub.le _) (sub.le _)))
    ⟨i, mem_univ _, ?_⟩
  have h1 := sub.le (i,true)
  have h2 := sub.le (i,false)
  have h3 := hq i
  have hs : q (i,true) + q (i,false) < p (i,true) + p (i,false) := by
    cases b
    · exact add_lt_add_of_le_of_lt h1 (lt_of_not_ge h)
    · exact add_lt_add_of_lt_of_le (lt_of_not_ge h) h2
  exact (Int.toNat_lt_toNat (h3.trans_lt hs)).mpr hs

/-- A compact relaxation with a common objective. One may extend the relaxation
by the empty set on invalid boxes and clamp boxes to the original one. -/
structure Model (ι Z : Type*) [TopologicalSpace Z] where
  relax : Box ι → Set Z
  coord : ι → Z → ℝ
  cost : Z → ℝ
  compact : ∀ p, IsCompact (relax p)
  nested : Monotone relax
  coord_cont : ∀ i, Continuous (coord i)
  cost_cont : Continuous cost
  inside : ∀ p z, z ∈ relax p → ∀ i,
    -(p (i,false) : ℝ) ≤ coord i z ∧ coord i z ≤ (p (i,true) : ℝ)

namespace Model
variable [TopologicalSpace Z] (m : Model ι Z)

def side (j : Face ι) (z : Z) : ℝ :=
  if j.2 then m.coord j.1 z else -m.coord j.1 z

private theorem cont (j : Face ι) : Continuous (m.side j) := by
  unfold side
  split <;> first | exact m.coord_cont _ | exact (m.coord_cont _).neg

private theorem bounded {p : Box ι} {z : Z} (h : z ∈ m.relax p) (j : Face ι) :
    m.side j z ≤ (p j : ℝ) := by
  rcases j with ⟨i, b⟩
  obtain ⟨l, u⟩ := m.inside p z h i
  cases b
  · exact neg_le.mp l
  · exact u

def face (p : Box ι) (j : Face ι) : Set Z :=
  m.relax p ∩ {z | m.side j z = (p j : ℝ)}

def cutoff (p : Box ι) (u : ℝ) : Set Z :=
  m.relax p ∩ {z | m.cost z ≤ u}

theorem cheapest {p : Box ι} {j : Face ι} (h : (m.face p j).Nonempty) :
    ∃ z ∈ m.face p j, IsMinOn m.cost (m.face p j) z :=
  ((m.compact p).inter_right (isClosed_eq (m.cont j) continuous_const)).exists_isMinOn
    h m.cost_cont.continuousOn

theorem furthest {p : Box ι} {u : ℝ} (h : (m.cutoff p u).Nonempty) (j : Face ι) :
    ∃ z ∈ m.cutoff p u, IsMaxOn (m.side j) (m.cutoff p u) z :=
  ((m.compact p).inter_right (isClosed_le m.cost_cont continuous_const)).exists_isMaxOn
    h (m.cont j).continuousOn

/-- The face oracle is exact, including the infinite value on an empty face. -/
def prices (p : Box ι) (j : Face ι) : Cost :=
  if h : (m.face p j).Nonempty then ↑(m.cost (m.cheapest h).choose) else ⊤

theorem price_le {p : Box ι} {u : ℝ} {j : Face ι} :
    m.prices p j ≤ ↑u ↔ ∃ z ∈ m.cutoff p u, m.side j z = (p j : ℝ) := by
  unfold prices
  split
  next h =>
    obtain ⟨hz, hzmin⟩ := (m.cheapest h).choose_spec
    rw [WithTop.coe_le_coe]
    exact ⟨fun hc => ⟨_, ⟨hz.1,hc⟩, hz.2⟩,
      fun ⟨_,hx,hj⟩ => (hzmin ⟨hx.1,hj⟩).trans hx.2⟩
  next h =>
    exact ⟨fun he => (WithTop.not_top_le_coe u he).elim,
      fun ⟨x,hx,hj⟩ => (h ⟨x,hx.1,hj⟩).elim⟩

/-- One conventional bound-tightening pass. On empty relaxations both oriented
bounds are set to at most -1, yielding an invalid box in every positive dimension. -/
def tighten (u : ℝ) (p : Box ι) (j : Face ι) : ℤ :=
  if h : (m.cutoff p u).Nonempty then ⌊m.side j (m.furthest h j).choose⌋ else min (p j) (-1)

theorem tightens (p : Box ι) (u : ℝ) : m.tighten u p ≤ p := by
  intro j
  unfold tighten
  split
  next h =>
    exact Int.floor_mono (m.bounded (m.furthest h j).choose_spec.1.1 j) |>.trans
      (le_of_eq (Int.floor_intCast _))
  next => exact min_le_left _ _

private theorem retain {p : Box ι} {u : ℝ} {j : Face ι} {z : Z}
    (hz : z ∈ m.cutoff p u) {k : ℤ} (hk : (k : ℝ) ≤ m.side j z) :
    k ≤ m.tighten u p j := by
  have h : (m.cutoff p u).Nonempty := ⟨_,hz⟩
  rw [tighten, dite_eq_left h]
  exact Int.le_floor.mpr (hk.trans ((m.furthest h j).choose_spec.2 hz))

end Model

def highest [Fintype ι] [Nonempty ι] (v : Face ι → Cost) : Cost :=
  univ.sup' univ_nonempty v

theorem highest_le [Fintype ι] [Nonempty ι] {v : Face ι → Cost} {s : Cost} :
    highest v ≤ s ↔ ∀ j, v j ≤ s := by simp [highest, sup'_le_iff]

namespace Model
variable [TopologicalSpace Z] (m : Model ι Z)

theorem fixed_iff [Fintype ι] [Nonempty ι] {p : Box ι} (hp : Valid p) (u : ℝ) :
    m.tighten u p = p ↔ highest (m.prices p) ≤ ↑u := by
  rw [highest_le]
  constructor
  · intro he j
    have h : (m.cutoff p u).Nonempty := by
      by_contra hx
      have e (k) := congrFun he k
      simp only [tighten, dite_eq_right hx] at e
      have := e (j.1,true)
      have := e (j.1,false)
      have := hp j.1
      omega
    apply m.price_le.mpr
    have e := congrFun he j
    rw [tighten, dite_eq_left h] at e
    have hz := (m.furthest h j).choose_spec.1
    exact ⟨_, hz, le_antisymm (m.bounded hz.1 j) (Int.le_floor.mp e.ge)⟩
  · intro h
    refine le_antisymm (m.tightens p u) ?_
    intro j
    obtain ⟨_,hz,hj⟩ := m.price_le.mp (h j)
    exact m.retain hz hj.ge

/-- A candidate is a nonempty fixed box inside the box currently under consideration. -/
def Candidate (p : Box ι) (u : ℝ) (q : Box ι) : Prop :=
  Valid q ∧ q ≤ p ∧ m.tighten u q = q

/-- A successful lookup is itself a candidate and contains every candidate.
A failed lookup means there is no nonempty fixed box. -/
def Greatest (p : Box ι) (u : ℝ) (a : Option (Box ι)) : Prop :=
  (∀ r, a = some r → m.Candidate p u r) ∧
  ∀ q, m.Candidate p u q → ∃ r, a = some r ∧ q ≤ r

private theorem unique {p : Box ι} {u : ℝ} {a b : Option (Box ι)}
    (ha : m.Greatest p u a) (hb : m.Greatest p u b) : a = b := by
  cases a with
  | none =>
    cases b with
    | none => rfl
    | some r =>
      obtain ⟨_,h,_⟩ := ha.2 r (hb.1 r rfl)
      cases h
  | some r =>
    obtain ⟨s,rfl,hrs⟩ := hb.2 r (ha.1 r rfl)
    obtain ⟨t,e,hst⟩ := ha.2 s (hb.1 s rfl)
    cases e
    exact congrArg some (le_antisymm hrs hst)

private theorem changeBox {p s : Box ι} {u : ℝ} {a : Option (Box ι)}
    (sub : s ≤ p) (keep : ∀ q, m.Candidate p u q → q ≤ s)
    (hs : m.Greatest s u a) : m.Greatest p u a := by
  constructor
  · intro r hr
    obtain ⟨v,h,e⟩ := hs.1 r hr
    exact ⟨v,h.trans sub,e⟩
  · intro q h
    exact hs.2 q ⟨h.1,keep q h,h.2.2⟩

private theorem empty {p : Box ι} {u : ℝ} (h : ¬Valid p) :
    m.Greatest p u none :=
  ⟨by simp, fun _ hq => (h (hq.1.mono hq.2.1)).elim⟩

private theorem self {p : Box ι} {u : ℝ} (hp : Valid p) (he : m.tighten u p = p) :
    m.Greatest p u (some p) :=
  ⟨by rintro r hr; cases hr; exact ⟨hp, le_rfl, he⟩, fun _ hq => ⟨p,rfl,hq.2.1⟩⟩

/-- The conventional procedure. Stop at an empty box or a fixed point. -/
def iterate (u : ℝ) : ℕ → Box ι → Option (Box ι)
  | 0, _ => none
  | n+1, p =>
    if Valid p then
      if m.tighten u p = p then some p else iterate u n (m.tighten u p)
    else none

variable [Fintype ι] [Nonempty ι]

private theorem iteration (u : ℝ) (n : ℕ) (p : Box ι)
    (budget : Valid p → width p < n) : m.Greatest p u (m.iterate u n p) := by
  induction n generalizing p with
  | zero => exact m.empty (fun h => Nat.not_lt_zero _ (budget h))
  | succ n ih =>
    rw [iterate]
    split
    next hp =>
      split
      next he => exact m.self hp he
      next he =>
        have sub := m.tightens p u
        apply m.changeBox sub
        · intro q hq j
          have hj := (highest_le.mp ((m.fixed_iff hq.1 u).mp hq.2.2)) j
          obtain ⟨z, ⟨hz, hu⟩,e⟩ := m.price_le.mp hj
          exact m.retain (z := z) ⟨m.nested hq.2.1 hz,hu⟩ e.ge
        · exact ih _ fun hv => (narrower hv (lt_of_le_of_ne sub he)).trans_le
            (Nat.le_of_lt_succ (budget hp))
    next h => exact m.empty h

def closure (p : Box ι) (u : ℝ) := m.iterate u (width p + 1) p

theorem closure_greatest (p : Box ι) (u : ℝ) : m.Greatest p u (m.closure p u) :=
  m.iteration u _ p fun _ => Nat.lt_succ_self _

end Model

/-- Decrease every oriented bound with a face value at least the new threshold. -/
def shrink (p : Box ι) (v : Face ι → Cost) (t : Cost) : Box ι :=
  fun j => if t ≤ v j then p j - 1 else p j

variable [Fintype ι] [Nonempty ι]

private theorem strict (p : Box ι) (v : Face ι → Cost) (t : Cost) :
    shrink p v (min t (highest v)) < p := by
  refine lt_of_le_not_ge (fun j => ?_) ?_
  · unfold shrink
    split
    · exact (sub_lt_self _ zero_lt_one).le
    · exact le_rfl
  · obtain ⟨j,_,e⟩ := exists_mem_eq_sup' univ_nonempty v
    have le : min t (highest v) ≤ v j := (min_le_right ..).trans_eq e
    intro bad
    have hj := bad j
    rw [shrink, ite_eq_left le] at hj
    exact (sub_lt_self _ zero_lt_one).not_ge hj

namespace Model
variable [TopologicalSpace Z] (m : Model ι Z)

private theorem survive {p q : Box ι} {u : ℝ} {t : Cost}
    (hu : ↑u < t) (hq : m.Candidate p u q) : q ≤ shrink p (m.prices p) t := by
  intro j
  have le := hq.2.1 j
  rw [shrink]
  split
  next bad =>
    have neq : q j ≠ p j := by
      intro eq
      have hj := (highest_le.mp ((m.fixed_iff hq.1 u).mp hq.2.2)) j
      obtain ⟨z, ⟨hz, hcost⟩, hf⟩ := m.price_le.mp hj
      rw [eq] at hf
      exact hu.not_ge (bad.trans (m.price_le.mpr ⟨z, ⟨m.nested hq.2.1 hz, hcost⟩, hf⟩))
    exact Int.le_sub_one_of_lt (lt_of_le_of_ne le neq)
  next => exact le

end Model

abbrev Event (ι : Type*) := Cost × Box ι

/-- Return the first eligible box. Equality belongs to the event itself. -/
def lookup (u : ℝ) : List (Event ι) → Option (Box ι)
  | [] => none
  | (s,p) :: es => if s ≤ ↑u then some p else lookup u es

/-- One round evaluates a vector of face prices, charging one minimization
for every oriented bound. The same vector supplies the event and all deletions. -/
structure Result (ι : Type*) where
  events : List (Event ι)
  rounds : ℕ

def sweep (oracle : Box ι → Face ι → Cost) : ℕ → Box ι → Cost → Result ι
  | 0, _, _ => ⟨[],0⟩
  | n+1, p, t =>
    if Valid p then
      let v := oracle p
      let s := highest v
      let next := min t s
      let r := sweep oracle n (shrink p v next) next
      ⟨if s < t then (s,p) :: r.events else r.events, r.rounds + 1⟩
    else ⟨[],0⟩

/-- Every later event has a strictly smaller threshold and a strict subbox. -/
def Ordered (es : List (Event ι)) :=
  es.Pairwise (fun a b => b.1 < a.1 ∧ b.2 < a.2)

namespace Model
variable [TopologicalSpace Z] (m : Model ι Z)

private structure Correct (n : ℕ) (p : Box ι) (t : Cost) (r : Result ι) : Prop where
  length : r.events.length ≤ r.rounds
  budget : r.rounds ≤ n
  bounded : ∀ a ∈ r.events, a.1 < t ∧ a.2 ≤ p
  ordered : Ordered r.events
  query : ∀ u : ℝ, ↑u < t → m.Greatest p u (lookup u r.events)

omit [Fintype ι] [Nonempty ι] in
private theorem noEvents {n : ℕ} {p : Box ι} {t : Cost} (hp : ¬Valid p) :
    m.Correct n p t ⟨[],0⟩ :=
  ⟨le_rfl, Nat.zero_le _, by simp, by simp [Ordered], fun _ _ => m.empty hp⟩

private theorem sweep_correct (n : ℕ) (p : Box ι) (t : Cost)
    (budget : Valid p → width p < n) :
    m.Correct n p t (sweep m.prices n p t) := by
  induction n generalizing p t with
  | zero => exact m.noEvents (fun h => Nat.not_lt_zero _ (budget h))
  | succ n ih =>
    rw [sweep]
    split
    next hp =>
      let v := m.prices p
      let s := highest v
      let t' := min t s
      let q := shrink p v t'
      let r := sweep m.prices n q t'
      have sub : q < p := strict p v t
      have recOk : m.Correct n q t' r := ih q t' fun h =>
        (narrower h sub).trans_le (Nat.le_of_lt_succ (budget hp))
      have rest (u : ℝ) (hu : ↑u < t') :
          m.Greatest p u (lookup u r.events) :=
        m.changeBox sub.le (fun _ h => m.survive hu h) (recOk.query u hu)
      change m.Correct (n+1) p t
        ⟨if s < t then (s,p) :: r.events else r.events, r.rounds + 1⟩
      by_cases h : s < t
      · rw [ite_eq_left h]
        refine ⟨Nat.succ_le_succ recOk.length, Nat.succ_le_succ recOk.budget, ?_, ?_, ?_⟩
        · intro a ha
          rcases List.mem_cons.mp ha with rfl | ha
          · exact ⟨h,le_rfl⟩
          obtain ⟨h₁,h₂⟩ := recOk.bounded a ha
          exact ⟨h₁.trans_le (min_le_left ..),h₂.trans sub.le⟩
        · apply List.pairwise_cons.mpr
          refine ⟨?_,recOk.ordered⟩
          intro a ha
          obtain ⟨h₁,h₂⟩ := recOk.bounded a ha
          exact ⟨h₁.trans_le (min_le_right ..),h₂.trans_lt sub⟩
        · intro u hu
          change m.Greatest p u (lookup u ((s,p) :: r.events))
          rw [lookup]
          split
          next he => exact m.self hp ((m.fixed_iff hp u).mpr he)
          next he => exact rest u (lt_min hu (lt_of_not_ge he))
      · rw [ite_eq_right h]
        refine ⟨recOk.length.trans (Nat.le_succ _), Nat.succ_le_succ recOk.budget,
          ?_, recOk.ordered, ?_⟩
        · intro a ha
          obtain ⟨h₁,h₂⟩ := recOk.bounded a ha
          exact ⟨h₁.trans_le (min_le_left ..),h₂.trans sub.le⟩
        · exact fun u hu => rest u (lt_min hu (hu.trans_le (le_of_not_gt h)))
    next hp => exact m.noEvents hp

def table (p : Box ι) := sweep m.prices (width p + 1) p ⊤

/-- One path answers all finite cutoffs, including the breakpoints. The
minimization count charges exactly two faces per coordinate per visited box. -/
theorem all_cutoffs (p : Box ι) :
    let r := m.table p
    Ordered r.events ∧ r.events.length ≤ width p + 1 ∧
      Fintype.card (Face ι) * r.rounds ≤ 2 * Fintype.card ι * (width p + 1) ∧
      ∀ u : ℝ, lookup u r.events = m.closure p u := by
  have ok := m.sweep_correct (width p + 1) p ⊤ (fun _ => Nat.lt_succ_self _)
  refine ⟨ok.ordered, ok.length.trans ok.budget, ?_, ?_⟩
  · have c : Fintype.card (Face ι) = 2 * Fintype.card ι := by
      rw [Fintype.card_prod, Fintype.card_bool, Nat.mul_comm]
    rw [c]
    exact Nat.mul_le_mul_left _ ok.budget
  · intro u
    exact m.unique (ok.query u (WithTop.coe_lt_top _)) (m.closure_greatest p u)

/-- All recorded thresholds are finite, even when some faces are infeasible. -/
theorem finite_events (p : Box ι) (a : Event ι) (ha : a ∈ (m.table p).events) :
    a.1 < ⊤ :=
  ((m.sweep_correct (width p + 1) p ⊤ (fun _ => Nat.lt_succ_self _)).bounded a ha).1

/-- An integer point that lifts at the cutoff on its singleton box survives.
In particular a failed lookup excludes every point with this lifting property. -/
theorem preserves_point (u : ℝ) (p : Box ι) (x : ι → ℤ)
    (inside : ∀ i, -p (i,false) ≤ x i ∧ x i ≤ p (i,true))
    (lift : (m.cutoff (fun j => if j.2 then x j.1 else -x j.1) u).Nonempty) :
    ∃ q, lookup u (m.table p).events = some q ∧
      ∀ i, -q (i,false) ≤ x i ∧ x i ≤ q (i,true) := by
  let s : Box ι := fun j => if j.2 then x j.1 else -x j.1
  have sv : Valid s := by simp [s, Valid]
  have sp : s ≤ p := by
    rintro ⟨i,b⟩
    cases b
    · exact neg_le.mp (inside i).1
    · exact (inside i).2
  obtain ⟨z,hz⟩ := lift
  have fixed : m.tighten u s = s := by
    refine le_antisymm (m.tightens _ _) ?_
    rintro ⟨i,b⟩
    have box := m.inside s z hz.1 i
    simp [s] at box
    apply m.retain (z := z) hz
    cases b
    · simpa [s,side] using box.2
    · exact box.1
  obtain ⟨q,hq,sub⟩ := (m.closure_greatest p u).2 s ⟨sv, sp, fixed⟩
  rw [(m.all_cutoffs p).2.2.2 u]
  exact ⟨q,hq,fun i => ⟨neg_le.mp (sub (i,false)),sub (i,true)⟩⟩

end Model

namespace Sharpness

/-- With one variable and the identity objective every integer upper bound
is reached by its own cutoff. -/
def identity : Model Unit ℝ where
  relax p := Set.Icc (-(p ((),false) : ℝ)) (p ((),true) : ℝ)
  coord _ := id
  cost := id
  compact _ := isCompact_Icc
  nested := by
    intro p q hpq
    exact Set.Icc_subset_Icc (neg_le_neg (Int.cast_le.mpr (hpq _))) (Int.cast_le.mpr (hpq _))
  coord_cont _ := continuous_id
  cost_cont := continuous_id
  inside _ _ h _ := h

def interval (n : ℕ) : Box Unit := fun j => if j.2 then n else 0

theorem at_integer {k n : ℕ} (h : k ≤ n) :
    lookup k (identity.table (interval n)).events = some (interval k) := by
  have sub : interval k ≤ interval n := by
    intro j
    unfold interval
    split
    · exact Int.ofNat_le.mpr h
    · exact le_rfl
  have val : Valid (interval k) := by simp [Valid,interval]
  have fixed : identity.tighten k (interval k) = interval k := by
    rw [identity.fixed_iff val, highest_le]
    rintro ⟨_,b⟩
    apply identity.price_le.mpr
    cases b
    · exact ⟨0,by simp [identity,interval,Model.cutoff],by simp [identity,interval,Model.side]⟩
    · exact ⟨k,by simp [identity,interval,Model.cutoff],by simp [identity,interval,Model.side]⟩
  rw [(identity.all_cutoffs (interval n)).2.2.2 k]
  apply identity.unique (identity.closure_greatest _ _)
  refine ⟨?_,?_⟩
  · intro r e
    cases e
    exact ⟨val,sub,fixed⟩
  · intro q hq
    refine ⟨interval k, rfl, ?_⟩
    rintro ⟨i,b⟩
    cases b
    · exact hq.2.1 (i,false)
    · have mx := highest_le.mp ((identity.fixed_iff hq.1 k).mp hq.2.2) (i,true)
      obtain ⟨z,hz,eq⟩ := identity.price_le.mp mx
      have he : z = (q (i,true) : ℝ) := eq
      have le : z ≤ (k : ℝ) := hz.2
      change q (i,true) ≤ (k : ℤ)
      rw [he] at le
      exact_mod_cast le

omit [Fintype ι] [Nonempty ι] in
private theorem returned {es : List (Event ι)} {u : ℝ} {q : Box ι}
    (h : lookup u es = some q) : q ∈ es.map Prod.snd := by
  induction es with
  | nil => cases h
  | cons a es ih =>
    rcases a with ⟨s,p⟩
    rw [lookup] at h
    split at h
    next => cases h; exact List.mem_cons_self
    next => exact List.mem_cons_of_mem _ (ih h)

theorem sharp (n : ℕ) : (identity.table (interval n)).events.length = n + 1 := by
  let boxes := (identity.table (interval n)).events.map Prod.snd
  have inj : Function.Injective interval := by
    intro i j h
    simpa [interval] using congrFun h ((),true)
  have subset : (range (n+1)).image interval ⊆ boxes.toFinset := by
    intro p hp
    obtain ⟨k,hk,rfl⟩ := mem_image.mp hp
    exact List.mem_toFinset.mpr (returned (at_integer (Nat.le_of_lt_succ (mem_range.mp hk))))
  have lower := (card_le_card subset).trans boxes.toFinset_card_le
  rw [card_image_of_injective _ inj, card_range] at lower
  have upper := (identity.all_cutoffs (interval n)).2.1
  have wid : width (interval n) = n := by simp [width,interval]
  rw [wid] at upper
  exact le_antisymm upper (by simpa [boxes] using lower)

end Sharpness
end Minlp.CutoffEvents
