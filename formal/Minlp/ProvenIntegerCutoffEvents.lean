module

public import Minlp.CutoffEvents
public import Minlp.RationalPolytopeQP
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Compressed tables for integer cutoff queries

Keep only the first box, the list of thresholds and the endpoint changes
needed to move to the next box. In a nonincreasing sequence of queries,
a failed threshold test discards that record permanently. Count threshold
comparisons and individual endpoint writes, excluding copies of full answers.
-/

noncomputable section
open scoped Classical
open Finset

namespace Minlp.CutoffEvents

variable {ι Z : Type*}

abbrev Patch (ι : Type*) := List (Face ι × ℤ)
abbrev Step (ι : Type*) := Cost × Patch ι

/-- Apply only the stored endpoint changes. -/
def write (p : Box ι) (d : Patch ι) : Box ι :=
  d.foldl (fun q e => Function.update q e.1 e.2) p

private theorem write_eq (p q : Box ι) (d : Patch ι)
    (values : ∀ e ∈ d, e.2 = q e.1)
    (complete : ∀ j, p j ≠ q j → (j, q j) ∈ d) : write p d = q := by
  induction d generalizing p with
  | nil =>
    exact funext fun j => by_contra fun h => List.not_mem_nil (complete j h)
  | cons e d ih =>
    apply ih (Function.update p e.1 e.2) (fun x hx => values x (List.mem_cons_of_mem _ hx))
    intro j hj
    have ne : j ≠ e.1 := by
      rintro rfl
      exact hj ((Function.update_self ..).trans (values e List.mem_cons_self))
    rw [Function.update_of_ne ne] at hj
    exact (List.mem_cons.mp (complete j hj)).resolve_left fun he => ne (congrArg Prod.fst he)

variable [Fintype ι]

def changes (p q : Box ι) : Patch ι :=
  (univ.filter fun j => p j ≠ q j).toList.map fun j => (j, q j)

theorem write_changes (p q : Box ι) : write p (changes p q) = q := by
  apply write_eq
  · intro e he
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp he
    rfl
  · intro j hj
    exact List.mem_map.mpr ⟨j, by simp [hj], rfl⟩

/-- A change in either orientation consumes at least one unit of width. -/
theorem change_bound {p q : Box ι} (valid : Valid q) (sub : q ≤ p) :
    (changes p q).length + width q ≤ width p := by
  simp only [changes, List.length_map, length_toList, card_filter, Fintype.sum_prod_type,
    Fintype.sum_bool, width, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  have hv := valid i
  have ht : q (i,true) ≤ p (i,true) := sub _
  have hf : q (i,false) ≤ p (i,false) := sub _
  rw [← Int.ofNat_le, Nat.cast_add, Int.toNat_of_nonneg hv,
    Int.toNat_of_nonneg (hv.trans (add_le_add ht hf))]
  split_ifs <;> omega

/-- No box is needed for an empty table. -/
def front : List (Event ι) → Box ι
  | [] => 0
  | (_,p) :: _ => p

def pack : List (Event ι) → List (Step ι)
  | [] => []
  | (s,p) :: es => (s, if es = [] then [] else changes p (front es)) :: pack es

def writes (ds : List (Step ι)) := (ds.map fun d => d.2.length).sum

theorem pack_length (es : List (Event ι)) : (pack es).length = es.length := by
  induction es with
  | nil => rfl
  | cons e es ih => simp [pack, ih]

private theorem writes_le (es : List (Event ι)) (ord : Ordered es)
    (valid : ∀ e ∈ es, Valid e.2) : writes (pack es) ≤ width (front es) := by
  induction es with
  | nil => exact Nat.zero_le _
  | cons e es ih =>
    obtain ⟨s,p⟩ := e
    obtain ⟨le, tail⟩ := List.pairwise_cons.mp ord
    have hv : ∀ e ∈ es, Valid e.2 := fun e h => valid e (List.mem_cons_of_mem _ h)
    have hs := ih tail hv
    cases es with
    | nil => simp [pack, writes]
    | cons a es =>
      have h := change_bound (hv a List.mem_cons_self) (le a List.mem_cons_self).2.le
      simp only [pack, List.cons_ne_nil, ite_false, writes, List.map_cons, List.sum_cons, front]
        at hs ⊢
      exact (Nat.add_le_add_left hs _).trans h

/-- The outputs record the states at query times. The two counters charge
threshold comparisons and applied changes, respectively. -/
def scan (p : Box ι) : List (Step ι) → List ℝ → List (Option (Box ι)) × ℕ × ℕ
  | [], us => (us.map (fun _ => none), 0, 0)
  | _ :: _, [] => ([], 0, 0)
  | (s,d) :: ds, u :: us =>
    if s ≤ ↑u then
      let r := scan p ((s,d) :: ds) us
      (some p :: r.1, r.2.1 + 1, r.2.2)
    else
      let r := scan (write p d) ds (u :: us)
      (r.1, r.2.1 + 1, r.2.2 + d.length)
termination_by ds us => ds.length + us.length

omit [Fintype ι] in
theorem scan_bound (p : Box ι) (ds : List (Step ι)) (us : List ℝ) :
    (scan p ds us).2.1 ≤ us.length + ds.length ∧ (scan p ds us).2.2 ≤ writes ds := by
  induction ds generalizing p us with
  | nil => simp [scan]
  | cons a ds ih =>
    obtain ⟨s,d⟩ := a
    induction us with
    | nil => simp [scan]
    | cons u us step =>
      have skip := ih (write p d) (u :: us)
      rw [scan]
      split <;> simp only [writes, List.length_cons, List.map_cons, List.sum_cons] at * <;> omega

omit [Fintype ι] in
private theorem skip_event {s : Cost} {p : Box ι} {es : List (Event ι)}
    {us : List ℝ} (h : ∀ u ∈ us, ¬ s ≤ ↑u) :
    us.map (fun u => lookup u ((s,p) :: es)) = us.map (fun u => lookup u es) := by
  exact List.map_congr_left fun u hu => by rw [lookup, ite_eq_right (h u hu)]

theorem scan_exact (es : List (Event ι)) (us : List ℝ) (sorted : us.Pairwise (· ≥ ·)) :
    (scan (front es) (pack es) us).1 = us.map (fun u => lookup u es) := by
  induction es generalizing us with
  | nil => simp [pack, scan, lookup]
  | cons e es ih =>
    obtain ⟨s,p⟩ := e
    induction us with
    | nil => simp [pack, scan]
    | cons u us step =>
      obtain ⟨bound, tail⟩ := List.pairwise_cons.mp sorted
      rw [front, pack, scan]
      split
      next h =>
        rw [List.map_cons, lookup, ite_eq_left h]
        exact congrArg (some p :: ·) (step tail)
      next h =>
        rw [skip_event (s := s) (p := p) (es := es) (us := u :: us) (by
          intro x hx
          have le : x ≤ u := (List.mem_cons.mp hx).elim (fun eq => eq.le) (bound x)
          exact fun hx => h (hx.trans (WithTop.coe_le_coe.mpr le)))]
        cases es with
        | nil => simp [pack, scan, lookup]
        | cons a es =>
          rw [ite_eq_right (List.cons_ne_nil _ _), write_changes]
          exact ih _ sorted

variable [Nonempty ι] [TopologicalSpace Z] (m : Model ι Z)

omit [Fintype ι] [Nonempty ι] in
private theorem at_event {es : List (Event ι)} (ord : Ordered es)
    {s : ℝ} {q : Box ι} (mem : (↑s, q) ∈ es) : lookup s es = some q := by
  induction es with
  | nil => cases mem
  | cons e es ih =>
    obtain ⟨t,p⟩ := e
    obtain ⟨le, tail⟩ := List.pairwise_cons.mp ord
    rcases List.mem_cons.mp mem with h | h
    · cases h
      simp [lookup]
    · rw [lookup, ite_eq_right (le _ h).1.not_ge]
      exact ih tail h

/-- Each stored box occurs as a closure at its own finite threshold. -/
theorem Model.record_closure (p : Box ι) (e : Event ι) (he : e ∈ (m.table p).events) :
    ∃ s : ℝ, e.1 = ↑s ∧ m.closure p s = some e.2 := by
  obtain ⟨t,q⟩ := e
  have fin := m.finite_events p _ he
  obtain ⟨s,rfl⟩ := WithTop.ne_top_iff_exists.mp fin.ne
  obtain ⟨ord, _, _, exactness⟩ := m.all_cutoffs p
  exact ⟨s,rfl,(exactness s).symm.trans (at_event ord he)⟩

/-- The first box and at most W changes suffice. A sequence of J decreasing
or repeated queries takes at most J + W + 1 tests and W endpoint writes. -/
theorem Model.compressed_queries (p : Box ι) (us : List ℝ) (sorted : us.Pairwise (· ≥ ·)) :
    let es := (m.table p).events
    let ds := pack es
    let r := scan (front es) ds us
    ds.length ≤ width p + 1 ∧ writes ds ≤ width p ∧
      r.1 = us.map (m.closure p) ∧ r.2.1 ≤ us.length + width p + 1 ∧ r.2.2 ≤ width p := by
  intro es ds r
  obtain ⟨ord, len, _, exactness⟩ := m.all_cutoffs p
  have box (e : Event ι) (he : e ∈ es) : Valid e.2 ∧ e.2 ≤ p := by
    obtain ⟨s,_,h⟩ := m.record_closure p e he
    have c := (m.closure_greatest p s).1 e.2 h
    exact ⟨c.1,c.2.1⟩
  have len' : ds.length ≤ width p + 1 := (pack_length es).le.trans len
  have cost : writes ds ≤ width p := by
    apply (writes_le es ord fun e he => (box e he).1).trans
    cases h : es with
    | nil => simp [front, width]
    | cons e tail =>
      obtain ⟨v,sub⟩ := box e (h.symm ▸ List.mem_cons_self)
      exact (Nat.le_add_left _ _).trans (change_bound v sub)
  obtain ⟨tests, written⟩ := scan_bound (front es) ds us
  refine ⟨len',cost,?_, (tests.trans (Nat.add_le_add_left len' _)).trans_eq
    (Nat.add_assoc _ _ _).symm, written.trans cost⟩
  exact (scan_exact es us sorted).trans (List.map_congr_left fun u _ => exactness u)

/-- The binary bound holds for any box whose coordinates have width at most one. -/
theorem Model.binary_bound (p : Box ι) (unit : ∀ i, p (i,true) + p (i,false) ≤ 1) :
    Fintype.card (Face ι) * (m.table p).rounds ≤
      2 * Fintype.card ι * (Fintype.card ι + 1) := by
  have w : width p ≤ Fintype.card ι := by
    have b (i : ι) (_ : i ∈ univ) : (p (i,true) + p (i,false)).toNat ≤ 1 :=
      Int.toNat_le_toNat (unit i)
    simpa [width] using sum_le_sum b
  exact (m.all_cutoffs p).2.2.1.trans (Nat.mul_le_mul_left _ (Nat.succ_le_succ w))

omit [Fintype ι] in
/-- If rounding leaves a nonempty inner box, enlarging the input box
and relaxing the cutoff cannot discard any of its endpoints. -/
theorem Model.tighten_mono {p q : Box ι} {u v : ℝ} (sub : q ≤ p) (le : u ≤ v)
    (valid : Valid (m.tighten u q)) : m.tighten u q ≤ m.tighten v p := by
  have small : (m.cutoff q u).Nonempty := by
    by_contra h
    have hi := valid (Classical.arbitrary ι)
    simp only [Model.tighten, dite_eq_right h] at hi
    omega
  have includeSet : m.cutoff q u ⊆ m.cutoff p v :=
    fun _ hz => ⟨m.nested sub hz.1, hz.2.trans le⟩
  have large := small.mono includeSet
  intro j
  rw [Model.tighten, Model.tighten, dite_eq_left small, dite_eq_left large]
  exact Int.floor_mono ((m.furthest large j).choose_spec.2
    (includeSet (m.furthest small j).choose_spec.1))

section Linear
open RationalPolytopeQP
variable {I J : Type*} [Fintype I] [Fintype J] (P : Rows I J) (a : I → ℚ)

/-- For rows Ax ≥ b, a feasible primal point and a nonnegative dual
vector give a certificate when their objective values agree. -/
def EqualValues (x : I → ℚ) (u : J → ℚ) : Prop :=
  (∀ j, 0 ≤ P.residual x j) ∧ (∀ j, 0 ≤ u j) ∧
    (∀ i, a i = ∑ j, P.lhs j i * u j) ∧
    (∑ i, a i * x i) = ∑ j, P.rhs j * u j

private theorem equal_values {x : I → ℚ} {u : J → ℚ} (h : P.Certificate 0 (-a) x u) :
    EqualValues P a x u := by
  have station (i : I) : a i = ∑ j, P.lhs j i * u j := by
    simpa [BoxRational.slope] using h.2.2.2 i
  refine ⟨h.1,h.2.1,station,?_⟩
  simp only [station, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  have e := h.2.2.1 j
  simp only [Rows.residual, mul_sub, mul_sum] at e
  rw [mul_comm (P.rhs j), ← sub_eq_zero.mp e]
  exact sum_congr rfl fun i _ => by ring

/-- The lower bound by itself works without any primal witness. -/
theorem dual_lower (u : J → ℚ) (nonneg : ∀ j, 0 ≤ u j)
    (station : ∀ i, a i = ∑ j, P.lhs j i * u j) {z : I → ℝ} (hz : z ∈ P.domain) :
    ((∑ j, P.rhs j * u j : ℚ) : ℝ) ≤ ∑ i, (a i : ℝ) * z i := by
  simp only [station, Rat.cast_sum, Rat.cast_mul, sum_mul]
  rw [sum_comm (s := univ) (t := univ)
    (f := fun i j => (P.lhs j i : ℝ) * (u j : ℝ) * z i)]
  refine sum_le_sum fun j _ => ?_
  apply (mul_le_mul_of_nonneg_right (hz j) (Rat.cast_nonneg.mpr (nonneg j))).trans_eq
  rw [sum_mul]
  exact sum_congr rfl fun i _ => by ring

omit [Fintype ι] [Nonempty ι] in
/-- On any face presented by rational linear rows, exact face prices are
equivalent to rational certificates. An empty face has a Farkas witness. -/
theorem Model.face_certificate (model : Model ι (I → ℝ)) (p : Box ι) (j : Face ι)
    (c : ℚ) (rows : P.domain = model.face p j)
    (affine : ∀ z, model.cost z = (c : ℝ) + ∑ i, (a i : ℝ) * z i) (v : Cost) :
    v = model.prices p j ↔
      (v = ⊤ ∧ ∃ w, P.homogeneous.Dual w) ∨
        ∃ x u, EqualValues P a x u ∧ v = ↑((c + ∑ i, a i * x i : ℚ) : ℝ) := by
  have exactValue {x : I → ℚ} {u : J → ℚ} (h : EqualValues P a x u) :
      model.prices p j = ↑((c + ∑ i, a i * x i : ℚ) : ℝ) := by
    have feasible : (fun i => (x i : ℝ)) ∈ model.face p j := by
      rw [← rows, P.mem_domain]
      exact fun k => (P.slack_cast x k).symm ▸ Rat.cast_nonneg.mpr (h.1 k)
    refine le_antisymm (model.price_le.mpr ⟨_,⟨feasible.1,?_⟩,feasible.2⟩) ?_
    · simp [affine]
    have nonempty := Set.nonempty_of_mem feasible
    have hz := (model.cheapest nonempty).choose_spec.1
    rw [Model.prices, dite_eq_left nonempty, WithTop.coe_le_coe, affine, Rat.cast_add,
      h.2.2.2]
    exact add_le_add le_rfl (dual_lower P a u h.2.1 h.2.2.1 (rows.symm ▸ hz))
  have infinite (empty : P.domain = ∅) : model.prices p j = ⊤ := by
    have h : ¬(model.face p j).Nonempty := by simp [← rows, empty]
    rw [Model.prices,dite_eq_right h]
  constructor
  · rintro rfl
    rcases P.domain.eq_empty_or_nonempty with he | hn
    · exact .inl ⟨infinite he, P.infeasible_iff.mp he⟩
    have bounded : Bornology.IsBounded P.domain :=
      (model.compact p).isBounded.subset (by rw [rows]; exact Set.inter_subset_left)
    obtain ⟨x,u,cert,_⟩ := P.rational_optimum 0 (-a) (fun _ _ => rfl) bounded hn
    have h := equal_values P a cert
    exact .inr ⟨x,u,h,exactValue h⟩
  · rintro (⟨rfl,h⟩ | ⟨x,u,h,rfl⟩)
    · exact (infinite (P.infeasible_iff.mpr h)).symm
    exact (exactValue h).symm

end Linear
end Minlp.CutoffEvents
