module

public import Minlp.OneCoreArithmetic
public import Minlp.ScalingCutWork
public import Mathlib.Basic.Real.Basic

@[expose] public section

/-!
# One-core minimization with a polynomial bit charge

At every requested parameter build integer capacities, compute the largest
minimum source side by scaling, and retain only the leaf vertices. The
interval recursion records the queries it makes. The final scan considers
two endpoints and a possible stationary point per distinct mask.
-/

noncomputable section
namespace Minlp.OneCore
open Finset

variable {I : Type*} [Fintype I] [DecidableEq I]

namespace Model
open InputSize

variable (m : Model I ℚ)

/-- Solve one of the rational cut queries at a fixed input width. -/
def answer (L : ℕ) (q : Query I) : Finset I :=
  leaves (ScalingCut.side (network I) (m.prepared q)
    source sink univ.toList (capacityBits (Fintype.card I) L))

def queryCharge (L : ℕ) (q : Query I) :=
  let b := capacityBits (Fintype.card I) L
  let log := ScalingCut.trace (network I) (m.prepared q)
    source sink univ.toList b
  m.buildBits q + ScalingCut.bitCost (Fintype.card (Vertex I)) (Fintype.card (Arc I)) b log

namespace InputSize

def queryBound (n L : ℕ) := buildBound n L +
  ScalingCut.bitBound (2+n) (arcs n) (capacityBits n L)

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

theorem answer_eq (q : Query I) : m.answer L q = m.side (m.parameter q) := by
  rw [answer, h.prepared_eq q]
  let t := m.parameter q
  let c := m.integerCapacity t
  let A := ScalingCut.side (network I) c source sink univ.toList
    (capacityBits (Fintype.card I) L)
  let val := ScalingCut.cut (network I) c
  obtain ⟨hs,ht,least,greatest⟩ := ScalingCut.largest (network I) c source sink univ.toList _
    (by simp [source,sink]) (by simp) (h.integer_width (h.parameter_size q)).2
  have hA : (val A : ℚ) = m.factor t * m.orderedCut t (leaves A) := m.integer_cut t hs ht
  have hf : (0:ℚ) < m.factor t := Nat.cast_pos.mpr (m.factor_pos t)
  have cmp (S : Finset I) :
      val A ≤ val (sourceSet S) ↔ m.orderedCut t (leaves A) ≤ m.orderedCut t S := by
    obtain ⟨hs',ht'⟩ := sourceSet_spec S
    have he : (val (sourceSet S) : ℚ) = m.factor t * m.orderedCut t S := by
      have h' := m.integer_cut t hs' ht'
      rw [leaves_sourceSet] at h'
      exact h'
    rw [← Nat.cast_le (α := ℚ), he, hA, mul_le_mul_iff_right₀ hf]
  have best (S : Finset I) := least _ (sourceSet_spec S).1 (sourceSet_spec S).2
  refine Subset.antisymm ((m.largest_min_cut t).2 _ fun S => (cmp S).mp (best S)) ?_
  have eq : val (sourceSet (m.side t)) = val A := by
    apply Nat.cast_injective (R := ℚ)
    obtain ⟨hs',ht'⟩ := sourceSet_spec (m.side t)
    have h' := m.integer_cut t hs' ht'
    rw [leaves_sourceSet] at h'
    exact h'.trans ((congrArg (fun x => (m.factor t : ℚ) * x)
      (le_antisymm ((m.largest_min_cut t).1 _) ((cmp _).mp (best _)))).trans hA.symm)
  have incl := greatest _ (sourceSet_spec _).1 (sourceSet_spec _).2 eq
  intro i hi
  exact mem_filter.mpr ⟨mem_univ _, incl (by simp [sourceSet,hi,t])⟩

theorem query_work (q : Query I) : m.queryCharge L q ≤ queryBound (Fintype.card I) L := by
  rw [queryCharge, h.prepared_eq q]
  refine Nat.add_le_add (h.build_work q) ?_
  rw [← show Fintype.card (Vertex I) = 2 + Fintype.card I by simp [Vertex]]
  have b := ScalingCut.cost (network I) (m.integerCapacity (m.parameter q)) source sink
    univ.toList _ (by simp [source,sink]) (by simp)
    (h.integer_width (h.parameter_size q)).2 (by simp)
  simpa only [arc_count] using b

end InputSize

/-- One visit to the recursion tests the endpoints and, in a nontrivial
interval, compares a new answer with the upper endpoint. When merging
two lists of distinct masks, compare all pairs crossing the lists. -/
structure Plan (I : Type*) where
  masks : Finset (Finset I)
  requests : List (Query I)
  visits : ℕ
  tests : ℕ

def walk (L : ℕ) : ℕ → Finset I → Finset I → Plan I
  | 0, _, _ => ⟨∅, [], 0, 0⟩
  | d+1, A, B =>
    if A = B then ⟨{A}, [], 1, 1⟩
    else
      let q := Query.crossing A B
      let C := m.answer L q
      if C = B then ⟨{A,B}, [q], 1, 2⟩
      else
        let l := walk L d A C
        let r := walk L d C B
        ⟨l.masks ∪ r.masks, q :: (l.requests ++ r.requests), l.visits + r.visits + 1,
          l.tests + r.tests + (l.masks.card * r.masks.card + 2)⟩

omit [Fintype I] [DecidableEq I] in
theorem constant_iff : m.left = m.right ↔ m.q = 0 := by
  unfold left right
  rcases le_total m.p (m.p + m.q) with h|h
  · rw [min_eq_left h,max_eq_right h]
    constructor <;> intro he <;> linarith
  rw [min_eq_right h,max_eq_left h]
  constructor <;> intro he <;> linarith

/-- The empty and constant cases need zero and one cut, respectively.
In the other cases use both endpoints and keep their answers for the
first interval. The depth allowance exceeds the number of crossings. -/
def search (L : ℕ) : Plan I := by
  classical
  exact if Fintype.card I = 0 then ⟨{∅}, [], 1, 0⟩
    else if m.q = 0 ∨ (∀ i, m.w i = 0) then ⟨{m.answer L .left}, [.left], 1, 0⟩
    else
      let r := m.walk L (2 * Fintype.card I + 2) (m.answer L .left) (m.answer L .right)
      ⟨r.masks, .left :: .right :: r.requests, r.visits + 1, r.tests⟩

namespace InputSize

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

def testBound (k u : ℕ) := (2*k+1)*(u*u+2)

omit h in
theorem testBound_mono {k k' u u' : ℕ} (hk : k ≤ k') (hu : u ≤ u') :
    testBound k u ≤ testBound k' u' :=
  Nat.mul_le_mul (by omega) (Nat.add_le_add_right (Nat.mul_le_mul hu hu) 2)

omit h [Fintype I] in
private theorem merge (k j : ℕ) (D E : Finset (Finset I)) :
    testBound k D.card + testBound j E.card + (D.card * E.card + 2) ≤
      testBound (k+j+1) (D ∪ E).card := by
  have hd := card_le_card (subset_union_left (s₁ := D) (s₂ := E))
  have he := card_le_card (subset_union_right (s₁ := D) (s₂ := E))
  refine (Nat.add_le_add (Nat.add_le_add (testBound_mono le_rfl hd)
    (testBound_mono le_rfl he)) (Nat.add_le_add_right (Nat.mul_le_mul hd he) 2)).trans ?_
  unfold testBound
  exact le_of_eq (by ring)

theorem walk_trace {a b : ℚ} {D k} (tr : m.Trace a b D k) (d : ℕ) (hd : k < d) :
    let w := m.walk L d (m.side a) (m.side b)
    w.masks = D ∧ w.requests.length = k ∧ w.visits ≤ 2*k+1 ∧
    w.tests ≤ testBound k D.card := by
  induction tr generalizing d with
  | same he =>
    cases d with
    | zero => omega
    | succ d => simp [walk, he, testBound]
  | stop hn hg he =>
    cases d with
    | zero => omega
    | succ d =>
      simp only [walk, ite_eq_right hn, h.answer_eq, parameter, ← hg, ite_eq_left he]
      exact ⟨trivial,rfl,by decide,by unfold testBound; omega⟩
  | @split a b g D E n k hn hg he l r ih jh =>
    cases d with
    | zero => omega
    | succ d =>
      obtain ⟨ld,ln,lv,lt⟩ := ih d (by omega)
      obtain ⟨rd,rn,rv,rt⟩ := jh d (by omega)
      simp only [walk, ite_eq_right hn, h.answer_eq, parameter, ← hg, ite_eq_right he, ld, rd,
        List.length_cons, List.length_append, ln, rn]
      exact ⟨trivial,trivial,by omega,
        (Nat.add_le_add_right (Nat.add_le_add lt rt) _).trans (merge ..)⟩

theorem run_search {D k} (run : m.Run D k) (hk : k ≤ 2 * Fintype.card I + 1) :
    (m.search L).masks = D ∧ (m.search L).requests.length = k ∧
      (m.search L).visits ≤ 2*k+1 ∧ (m.search L).tests ≤ testBound k D.card := by
  cases run with
  | empty he => simp [search, he]
  | one hn he => simp [search, hn, ← m.constant_iff, he, h.answer_eq, parameter]
  | both hn hc tr =>
    obtain ⟨hD,hk,hv,ht⟩ := h.walk_trace tr (2 * Fintype.card I + 2) (by omega)
    simp only [search, ← m.constant_iff, ite_eq_right hn, ite_eq_right hc, h.answer_eq, parameter, hD, List.length_cons, hk]
    exact ⟨trivial,trivial,by omega,ht.trans (testBound_mono (by omega) le_rfl)⟩

theorem search_spec :
    let r := m.search L
    m.Run r.masks r.requests.length ∧ m.Covers m.left m.right r.masks ∧
    r.masks.card ≤ Fintype.card I + 1 ∧ r.requests.length ≤ 2 * Fintype.card I + 1 ∧
    r.visits ≤ 2*r.requests.length+1 ∧ r.tests ≤ testBound r.requests.length r.masks.card := by
  obtain ⟨D,k,run,cov,hd,hk⟩ := m.oracle
  obtain ⟨he,hn,hv,ht⟩ := h.run_search run hk
  dsimp only
  rw [he,hn]
  exact ⟨run,cov,hd,hk,hv,ht⟩

end InputSize

/-- The scoring pass stores each computed value, so comparing a trial
with an incumbent never re-evaluates either objective. -/
structure Trial (I : Type*) where
  mask : Finset I
  position : Position
  x : ℚ
  value : ℚ

def evaluate (a : Finset I × Position) : Trial I :=
  ⟨a.1, a.2, (m.measuredLocation a.1 a.2).value, (m.measuredValue a.1 a.2).value⟩

def trials (L : ℕ) : List (Trial I) :=
  (((m.search L).masks ×ˢ (univ : Finset Position)).toList.map m.evaluate).filter
    (fun a => decide (a.x ∈ Set.Icc (0:ℚ) 1 ∧ (a.position = none → 0 < m.r)))

namespace Trial

/-- Keep a running best trial and count objective comparisons. -/
def scan : List (Trial I) → Option (Trial I) × ℕ
  | [] => (none,0)
  | a :: xs =>
    match scan xs with
    | (none,k) => (some a,k)
    | (some b,k) => if a.value ≤ b.value then (some a,k+1) else (some b,k+1)

omit [Fintype I] [DecidableEq I] in
theorem scan_spec (xs : List (Trial I)) (hn : xs ≠ []) :
    ∃ a k, scan xs = (some a,k) ∧ k+1 = xs.length ∧ a ∈ xs ∧ ∀ b ∈ xs, a.value ≤ b.value := by
  induction xs with
  | nil => contradiction
  | cons a xs ih =>
    by_cases he : xs = []
    · subst xs
      exact ⟨a, 0, rfl, rfl, by simp, by simp⟩
    obtain ⟨b,k,hb,hk,hb',best⟩ := ih he
    simp only [scan, hb]
    split
    next h =>
      refine ⟨a, k+1, rfl, congrArg Nat.succ hk, List.mem_cons_self .., fun c hc => ?_⟩
      rcases List.mem_cons.mp hc with rfl|hc
      · exact le_rfl
      exact h.trans (best c hc)
    next h =>
      refine ⟨b, k+1, rfl, congrArg Nat.succ hk, List.mem_cons_of_mem _ hb', fun c hc => ?_⟩
      rcases List.mem_cons.mp hc with rfl|hc
      · exact (not_le.mp h).le
      exact best c hc

end Trial

def minimum (L : ℕ) := (Trial.scan (m.trials L)).1

def comparisons (L : ℕ) := (Trial.scan (m.trials L)).2

namespace InputSize

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)

private theorem real_cast (x : ℚ) (A : Finset I) :
    (m.cast ℝ).objective x (bit A) = (m.objective x (bit A) : ℝ) := by
  simp [cast, objective, leaf, bit, Rat.cast_sum]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : i ∈ A <;> simp [hi]

include h

theorem trial_count : (m.trials L).length ≤ (Fintype.card I + 1) * 3 := by
  have card : (univ : Finset Position).card = 3 := by simp [Position]
  rw [trials]
  refine (List.length_filter_le ..).trans ?_
  rw [List.length_map, length_toList, card_product, card]
  exact Nat.mul_le_mul_right 3 h.search_spec.2.2.1

theorem trial_spec (a : Trial I) (ha : a ∈ m.trials L) :
    a.mask ∈ (m.search L).masks ∧ a.x ∈ Set.Icc (0:ℚ) 1 ∧
    (a.x = 0 ∨ a.x = 1 ∨ (0 < m.r ∧ a.x = (m.scalar a.mask).vertex)) ∧
    a.value = m.objective a.x (bit a.mask) := by
  obtain ⟨hslist,hf⟩ := List.mem_filter.mp ha
  obtain ⟨⟨S,k⟩,hs,rfl⟩ := List.mem_map.mp hslist
  have he := of_decide_eq_true hf
  simp only [evaluate, (h.location_fits S k).eq] at he
  simp only [evaluate, (h.location_fits S k).eq, (h.value_fits S k).eq]
  have hm : (S,k) ∈ (m.search L).masks ×ˢ (univ : Finset Position) := mem_toList.mp hs
  refine ⟨(mem_product.mp hm).1, he.1, ?_, trivial⟩
  rcases k with _|(_|_)
  · exact Or.inr (Or.inr ⟨he.2 rfl,rfl⟩)
  · exact Or.inl rfl
  exact Or.inr (Or.inl rfl)

theorem exact_minimum :
    m.comparisons L + 1 = (m.trials L).length ∧
    ∃ a : Trial I, m.minimum L = some a ∧ a.x ∈ Set.Icc (0:ℚ) 1 ∧
    (m.cast ℝ).feasible (bit a.mask) ∧ a.value = m.objective a.x (bit a.mask) ∧
    BorderedZ.Small (vertexBits (Fintype.card I) L) a.x ∧
    BorderedZ.Small (valueBits (Fintype.card I) L) a.value ∧
    ∀ y ∈ Set.Icc (0:ℝ) 1, ∀ z, (m.cast ℝ).feasible z →
      (a.value : ℝ) ≤ (m.cast ℝ).objective y z := by
  classical
  obtain ⟨D,n,run,_,hn,A,ha,x,hx,loc,_,best⟩ := m.rational_optimum ℝ
  have hk : ∃ k : Position, m.eligible A k ∧ m.location A k = x := by
    rcases loc with rfl|rfl|⟨hr,rfl⟩
    · exact ⟨some false, ⟨hx,by simp⟩,rfl⟩
    · exact ⟨some true, ⟨hx,by simp⟩,rfl⟩
    exact ⟨none, ⟨hx,fun _ => hr⟩,rfl⟩
  obtain ⟨k,he,hk⟩ := hk
  have ht : m.evaluate (A,k) ∈ m.trials L := by
    refine List.mem_filter.mpr ⟨List.mem_map.mpr
      ⟨(A,k),mem_toList.mpr (mem_product.mpr ⟨?_,mem_univ _⟩),rfl⟩, ?_⟩
    · rwa [(h.run_search run hn).1]
    apply decide_eq_true
    simp only [evaluate, (h.location_fits A k).eq]
    exact he
  obtain ⟨a,j,eq,hj,ha,least⟩ := Trial.scan_spec _ (List.ne_nil_of_mem ht)
  obtain ⟨hm,hx,hloc,val⟩ := h.trial_spec a ha
  obtain ⟨hx',hv'⟩ := h.scalar_size a.mask hloc
  rw [← val] at hv'
  refine ⟨?_,a,congrArg Prod.fst eq,hx,(m.cast ℝ).feasible_bit (h.search_spec.2.1.1 _ hm),
    val,hx',hv',fun y hy z hz => ?_⟩
  · rw [comparisons, eq]
    exact hj
  have hv := least _ ht
  simp only [evaluate, (h.value_fits A k).eq, hk] at hv
  have hb := best y hy z hz
  rw [real_cast] at hb
  exact (Rat.cast_le.mpr hv).trans hb

end InputSize

/-! ## Combined charge for an indexed-array implementation -/

namespace InputSize

/-- Outside the flow solver an indexed step has a budget for its loop
indices, pointers, and flags. The solver accounts for its own indices. -/
def indexCharge (n L : ℕ) := n + arcs n + capacityBits n L + L + guardBits n L + 8

/-- Dense coefficient and precedence tables, endpoint and zero-weight
tests, one frame per visit, and elementwise comparisons of masks. -/
def control (n L visits tests : ℕ) :=
  (8 + 7*n + arcs n) * (charge (L+1) + indexCharge n L) +
    (visits * (4*(n+2)) + tests * (n+1)) * indexCharge n L

def oneCall (n L : ℕ) :=
  queryBound n L + (buildSlots n + arcs n + n + 2) * indexCharge n L

def oneScalar (n L : ℕ) :=
  scalarBound n L + scalarSlots n * indexCharge n L

/-- Polynomial in the leaf count and the largest input component width. -/
def bound (n L : ℕ) :=
  let k := 2*n+1
  let u := n+1
  control n L (2*k+1) (testBound k u) + k * oneCall n L + u * oneScalar n L

end InputSize

def costPerQuery (L : ℕ) (q : Query I) :=
  let n := Fintype.card I
  m.queryCharge L q + (m.buildGates q + arcs n + n + 2) * indexCharge n L

def costPerScalar (L : ℕ) (S : Finset I) :=
  m.scalarBits L S + m.scalarGates S * indexCharge (Fintype.card I) L

/-- Each occurrence of a query is charged, even for repeated answers.
The scalar pass sees the union of the distinct returned masks. -/
def bitCharge (L : ℕ) :=
  let r := m.search L
  control (Fintype.card I) L r.visits r.tests +
    (r.requests.map (m.costPerQuery L)).sum + ∑ S ∈ r.masks, m.costPerScalar L S

namespace InputSize

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

theorem calls_work (qs : List (Query I)) :
    (qs.map (m.costPerQuery L)).sum ≤ qs.length * oneCall (Fintype.card I) L := by
  induction qs with
  | nil => simp
  | cons q qs ih =>
    rw [List.map_cons, List.sum_cons, List.length_cons, Nat.add_mul, one_mul, Nat.add_comm]
    exact Nat.add_le_add ih (Nat.add_le_add (h.query_work q)
      (Nat.mul_le_mul_right _ (Nat.add_le_add_right
        (Nat.add_le_add_right (Nat.add_le_add_right (h.build_gates q) _) _) _)))

theorem scalars_work (D : Finset (Finset I)) :
    ∑ S ∈ D, m.costPerScalar L S ≤ D.card * oneScalar (Fintype.card I) L := by
  rw [← Nat.nsmul_eq_mul]
  exact sum_le_card_nsmul _ _ _ fun S _ => Nat.add_le_add (h.scalar_work S)
    (Nat.mul_le_mul_right _ (h.scalar_gates S))

theorem bit_work : m.bitCharge L ≤ bound (Fintype.card I) L := by
  obtain ⟨_,_,hd,hk,hv,ht⟩ := h.search_spec
  exact Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add_left (Nat.mul_le_mul_right _
      (Nat.add_le_add (Nat.mul_le_mul_right _ (hv.trans (by omega)))
        (Nat.mul_le_mul_right _ (ht.trans (testBound_mono hk hd))))) _)
    ((h.calls_work _).trans (Nat.mul_le_mul_right _ hk)))
    ((h.scalars_work _).trans (Nat.mul_le_mul_right _ hd))

end InputSize

/-! ## Input supplied as a list of precedence rows -/

/-- Mark a dense precedence table by successive single-cell writes.
The input can have cycles, duplicate rows and self-orders. -/
def mark : List (I × I) → (I × I → Bool) × ℕ
  | [] => (fun _ => false, 0)
  | p :: ps =>
    let a := mark ps
    (Function.update a.1 p true, a.2 + 1)

omit [Fintype I] in
theorem mark_spec (ps : List (I × I)) :
    (mark ps).2 = ps.length ∧ ∀ p, (mark ps).1 p = true ↔ p ∈ ps := by
  induction ps with
  | nil => simp [mark]
  | cons p ps ih =>
    refine ⟨congrArg Nat.succ ih.1,fun q => ?_⟩
    by_cases h : q = p
    · simp [mark,h]
    simp [mark,h,ih.2 q]

def withRows (ps : List (I × I)) : Model I ℚ :=
  {m with prec := fun i j => (mark ps).1 (i,j)}

omit [Fintype I] in
theorem rows_iff (ps : List (I × I)) (z : I → ℝ) :
    ((m.withRows ps).cast ℝ).feasible z ↔
      (∀ i, z i ∈ Set.Icc (0:ℝ) 1) ∧ (∀ p ∈ ps, z p.1 ≤ z p.2) := by
  simp only [feasible,cast,withRows,(mark_spec ps).2,Prod.forall]

def rowCharge (L : ℕ) (ps : List (I × I)) :=
  (mark ps).2 * indexCharge (Fintype.card I) L + (m.withRows ps).bitCharge L

namespace InputSize

def rowBound (n L h : ℕ) := h * indexCharge n L + bound n L

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

omit [Fintype I] in
theorem rows_size (ps : List (I × I)) : (m.withRows ps).InputSize L :=
  ⟨h.r,h.v,h.c,h.p,h.q,h.a,h.d,h.w,h.pair⟩

/-- A rational optimum for the real problem, the two call counts and
the charge for the entire search, including input precedence rows. -/
theorem solve_rows (ps : List (I × I)) :
    let N := m.withRows ps
    let n := Fintype.card I
    (N.search L).requests.length ≤ 2*n+1 ∧ (N.search L).masks.card ≤ n+1 ∧
    N.comparisons L + 1 ≤ (n+1)*3 ∧ m.rowCharge L ps ≤ rowBound n L ps.length ∧
    ∃ a : Trial I, N.minimum L = some a ∧ a.x ∈ Set.Icc (0:ℚ) 1 ∧
    (∀ p ∈ ps, (bit a.mask p.1 : ℝ) ≤ bit a.mask p.2) ∧
    a.value = m.objective a.x (bit a.mask) ∧
    (a.value : ℝ) = (m.cast ℝ).objective a.x (bit a.mask) ∧
    BorderedZ.Small (vertexBits n L) a.x ∧ BorderedZ.Small (valueBits n L) a.value ∧
    ∀ y ∈ Set.Icc (0:ℝ) 1, ∀ z : I → ℝ, (∀ i, z i ∈ Set.Icc (0:ℝ) 1) →
      (∀ p ∈ ps, z p.1 ≤ z p.2) → (a.value : ℝ) ≤ (m.cast ℝ).objective y z := by
  have hm := h.rows_size ps
  obtain ⟨_,_,hd,hk,_⟩ := hm.search_spec
  obtain ⟨hc,a,eq,hx,feas,val,hx',hv',least⟩ := hm.exact_minimum
  refine ⟨hk,hd,hc.le.trans hm.trial_count,?_,a,eq,hx,((m.rows_iff ps _).mp feas).2,val,
    ?_,hx',hv',fun y hy z hz hp => ?_⟩
  · rw [rowCharge, (mark_spec ps).1]
    exact Nat.add_le_add_left hm.bit_work _
  · rw [real_cast,val]
    rfl
  exact least y hy z ((m.rows_iff ps z).mpr ⟨hz,hp⟩)

end InputSize

/-! ## A uniform degree bound -/

namespace InputSize

/-- Polynomial growth relative to the same expression on fixed positive inputs. -/
structure Growth (r x c d : ℕ) : Prop where
  le : x ≤ c * (r+1)^d

namespace Growth

variable {r x y a b d e : ℕ}

private theorem const (r a : ℕ) : Growth r a a 0 := ⟨by simp⟩

private theorem more (h : Growth r x a d) (hd : d ≤ e) : Growth r x a e :=
  ⟨Nat.le_trans h.le (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) hd))⟩

private theorem add (h : Growth r x a d) (k : Growth r y b e) :
    Growth r (x+y) (a+b) (max d e) := by
  constructor
  rw [Nat.add_mul]
  exact Nat.add_le_add (h.more (le_max_left ..)).le (k.more (le_max_right ..)).le

private theorem larger (h : Growth r x a d) (k : Growth r y b e) :
    Growth r (max x y) (max a b) (max d e) := by
  constructor
  exact max_le
    (Nat.le_trans (h.more (le_max_left ..)).le (Nat.mul_le_mul_right _ (le_max_left ..)))
    (Nat.le_trans (k.more (le_max_right ..)).le (Nat.mul_le_mul_right _ (le_max_right ..)))

private theorem mul (h : Growth r x a d) (k : Growth r y b e) :
    Growth r (x*y) (a*b) (d+e) := by
  constructor
  rw [pow_add, mul_mul_mul_comm]
  exact Nat.mul_le_mul h.le k.le

private theorem pow (h : Growth r x a d) (e : ℕ) :
    Growth r (x^e) (a^e) (d*e) := by
  constructor
  rw [pow_mul, ← mul_pow]
  exact Nat.pow_le_pow_left h.le e

private theorem charged (h : Growth r x a d) :
    Growth r (charge x) (charge a) (d*3) := by
  simpa [charge] using (const r 128).mul ((h.add (const r 2)).pow 3)

private theorem budgeted (h : Growth r x a d) (k : Growth r y b e) :
    Growth r (Meter.budget x y) (Meter.budget a b) (e+(e+d)*3) := by
  simpa [Meter.budget] using k.mul ((k.mul (h.add (const r 1))).add (const r 1)).charged

variable {n L base : ℕ} (hn : Growth r n base 1) (hl : Growth r L base 1)

include hn hl in
private theorem parameters : Growth r (queryBits n L) (queryBits base base) 3 := by
  let c := const r
  have hw : Growth r (weightBits n L) (weightBits base base) 2 := hn.mul (hl.add (c 1))
  have ht : Growth r (termBits L 0) (termBits base 0) 1 :=
    (((hl.add hl).add (c 1)).add ((c 0).add hl)).add (c 1)
  have hc : Growth r (costBits n L 0) (costBits base base 0) 3 :=
    ((hn.mul (ht.add (c 1))).add (hn.mul (hw.add (c 1)))).add (c 1)
  exact ((hl.add hl).add (c 1)).larger (((hc.add hc).add (c 1)).add ((hw.add hw).add (c 1)))

include hn in
private theorem edges : Growth r (arcs n) (arcs base) 2 :=
  (hn.add hn).add ((hn.mul hn).add (hn.mul hn))

include hn hl in
private theorem capacities : Growth r (capacityBits n L) (capacityBits base base) 6 := by
  let c := const r
  have ht : Growth r (termBits L (queryBits n L)) (termBits base (queryBits base base)) 3 :=
    (((hl.add hl).add (c 1)).add ((hn.parameters hl).add hl)).add (c 1)
  have hu : Growth r (unaryBits n L) (unaryBits base base) 3 :=
    (ht.add (hn.mul (hl.add (c 1)))).add (c 1)
  have ha : Growth r (arcBits n L) (arcBits base base) 4 :=
    hu.larger (hl.larger ((hn.mul (hu.add (c 1))).add (c 1)))
  exact (ha.mul hn.edges).add (c 1)

include hn

private theorem weights : Growth r (weightOps n) (weightOps base) 1 :=
  (hn.mul (const r 4)).add (const r 1)

private theorem objective : Growth r (costOps n) (costOps base) 2 := by
  let c := const r
  exact (((hn.mul (c 10)).add (c 1)).add
    ((hn.mul (((hn.mul (c 6)).add (c 1)).add (c 1))).add (c 1))).add (c 1)

private theorem parameterOps : Growth r (queryOps n) (queryOps base) 2 := by
  let u := const r 1
  exact (((hn.objective.add hn.objective).add u).add ((hn.weights.add hn.weights).add u)).add u

private theorem capacityOps : Growth r (arcOps n) (arcOps base) 2 := by
  let c := const r
  have h : Growth r (unaryOps n + 4) (unaryOps base + 4) 1 :=
    (((c 7).add ((hn.mul (c 2)).add (c 1))).add (c 1)).add (c 4)
  exact h.add ((((hn.mul (h.add (c 1))).add (c 1)).add (c 1)).add (c 1))

private theorem slope : Growth r (slopeOps n) (slopeOps base) 1 := by
  let u := const r 1
  exact (u.add ((u.add hn.weights).add u)).add u

private theorem vertex : Growth r (vertexOps n) (vertexOps base) 1 := by
  let u := const r 1
  exact (((u.add hn.slope).add u).add (const r 3)).add u

private theorem value : Growth r (valueOps n) (valueOps base) 2 := by
  let u := const r 1
  have a := (((u.add hn.vertex).add u).add hn.slope).add u
  exact (((a.add hn.vertex).add u).add ((u.add hn.objective).add u)).add u

include hl

private theorem guards : Growth r (guardBits n L) (guardBits base base) 3 :=
  (hn.value.mul (hl.add (const r 1))).add (const r 1)

private theorem indices : Growth r (indexCharge n L) (indexCharge base base) 6 :=
  ((((hn.add hn.edges).add (hn.capacities hl)).add hl).add (hn.guards hl)).add (const r 8)

private theorem scalar : Growth r (oneScalar n L) (oneScalar base base) 11 := by
  let c := const r
  have calcCost : Growth r (scalarBound n L) (scalarBound base base) 11 :=
    (c 3).mul (((hl.budgeted hn.vertex).add (hl.budgeted hn.value)).add
      ((c 4).mul (hn.guards hl).charged))
  have slots : Growth r (scalarSlots n) (scalarSlots base) 2 :=
    (c 3).mul ((hn.vertex.add hn.value).add (c 4))
  exact calcCost.add (slots.mul (hn.indices hl))

open ScalingCut in
private theorem scaling :
    Growth r (bitBound (2+n) (arcs n) (capacityBits n L))
      (bitBound (2+base) (arcs base) (capacityBits base base)) 17 := by
  let c := const r
  have b := hn.capacities hl
  have m := hn.edges
  have v := (c 2).add hn
  have s : Growth r (searchSteps (2+n) (arcs n)) (searchSteps (2+base) (arcs base)) 3 :=
    (v.add (c 1)).add (v.mul (((c 2).mul m).add (c 1)))
  have p : Growth r (phaseSteps (2+n) (arcs n)) (phaseSteps (2+base) (arcs base)) 5 :=
    (c 1).add (m.mul (((c 1).add s).add (v.add (c 1))))
  have o : Growth r (operations (2+n) (arcs n) (capacityBits n L))
      (operations (2+base) (arcs base) (capacityBits base base)) 11 :=
    (((m.add (c 1)).add (b.mul ((((c 1).add m).add m).add p))).add s).add v
  exact o.mul ((((v.add m).add b).add (c 4)).add b)

private theorem call : Growth r (oneCall n L) (oneCall base base) 22 := by
  have calcCost : Growth r (buildBound n L) (buildBound base base) 22 :=
    (hl.budgeted hn.parameterOps).add (hn.edges.mul
      (((hn.parameters hl).budgeted hn.capacityOps).add (hn.edges.mul (hn.capacities hl).charged)))
  have g : Growth r (buildSlots n) (buildSlots base) 4 :=
    hn.parameterOps.add (hn.edges.mul (hn.capacityOps.add hn.edges))
  exact (calcCost.add (hn.scaling hl)).add
    ((((g.add hn.edges).add hn).add (const r 2)).mul (hn.indices hl))

private theorem total : Growth r (bound n L) (bound base base) 23 := by
  let c := const r
  have k := ((c 2).mul hn).add (c 1)
  have u := hn.add (c 1)
  have v := ((c 2).mul k).add (c 1)
  have t := v.mul ((u.mul u).add (c 2))
  have addr := hn.indices hl
  have setup := (((c 8).add ((c 7).mul hn)).add hn.edges).mul ((hl.add (c 1)).charged.add addr)
  have masks := ((v.mul ((c 4).mul (hn.add (c 2)))).add (t.mul u)).mul addr
  exact ((setup.add masks).add (k.mul (hn.call hl))).add (u.mul (hn.scalar hl))

end Growth

/-- A single monomial, with the constant obtained by evaluating the
explicit budget on fixed inputs, for instance base = 1. -/
private theorem polynomial_base (n L p base : ℕ) (hb : 1 ≤ base) :
    rowBound n L p ≤ rowBound base base base * (n+L+p+1)^23 := by
  have hn : Growth (n+L+p) n base 1 := by
    constructor
    exact Nat.le_trans (show n ≤ 1 * (n+L+p+1)^1 by simp; omega) (Nat.mul_le_mul_right _ hb)
  have hl : Growth (n+L+p) L base 1 := by
    constructor
    exact Nat.le_trans (show L ≤ 1 * (n+L+p+1)^1 by simp; omega) (Nat.mul_le_mul_right _ hb)
  have hp : Growth (n+L+p) p base 1 := by
    constructor
    exact Nat.le_trans (show p ≤ 1 * (n+L+p+1)^1 by simp; omega) (Nat.mul_le_mul_right _ hb)
  exact ((hp.mul (hn.indices hl)).add (hn.total hl)).le

/-- The charged work grows at most as the twenty-third power of the
combined leaf count, coefficient width and number of input rows. -/
theorem polynomial (n L p : ℕ) :
    rowBound n L p ≤ rowBound 1 1 1 * (n+L+p+1)^23 :=
  polynomial_base n L p 1 le_rfl

end InputSize

end Model
end Minlp.OneCore
