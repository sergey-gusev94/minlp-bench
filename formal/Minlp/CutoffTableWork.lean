module

public import Minlp.ProvenIntegerCutoffEvents
public import Minlp.RationalEliminationBits

@[expose] public section

/-!
# Work for the entire integer cutoff table

The external primitives generate a rational face LP and solve that LP.
The two polynomial bounds on these primitives include their output lengths.
All remaining comparisons, endpoint operations and copies are charged here.
Packed records contain a threshold, a list length and index-value pairs.
-/

noncomputable section
open scoped Classical
open Finset
namespace Minlp.CutoffEvents

variable {ι : Type*}

section Packed

/-- Count individual slots in the first box, the records and the end marker. -/
def slots [Fintype ι] (ds : List (Step ι)) :=
  Fintype.card (Face ι) + (ds.map fun d => 2 + 2*d.2.length).sum + 1

private theorem packed_entries (ds : List (Step ι)) :
    (ds.map fun d => 2 + 2*d.2.length).sum = 2*ds.length + 2*writes ds := by
  induction ds with
  | nil => simp [writes]
  | cons a ds ih =>
    simp only [writes, List.map_cons, List.sum_cons, List.length_cons] at *
    omega

variable [Fintype ι] [Nonempty ι] {Z : Type*} [TopologicalSpace Z] (m : Model ι Z)

/-- Each successful query copies two endpoints per coordinate if the
caller requests full boxes. A failed query has only an empty marker. -/
def copies (ys : List (Option (Box ι))) :=
  (ys.map fun y => if y.isSome then Fintype.card (Face ι) else 0).sum

omit [Nonempty ι] in
theorem copies_bound (ys : List (Option (Box ι))) :
    copies ys ≤ 2 * Fintype.card ι * ys.length := by
  induction ys with
  | nil => simp [copies]
  | cons y ys ih =>
    simp only [copies, List.map_cons, List.sum_cons, List.length_cons, Face,
      Fintype.card_prod, Fintype.card_bool] at *
    have dim : Fintype.card ι * 2 = 2 * Fintype.card ι := Nat.mul_comm _ _
    rw [Nat.mul_succ (2*Fintype.card ι) ys.length, Nat.add_comm (2*Fintype.card ι * ys.length)]
    apply Nat.add_le_add _ ih
    split
    · exact dim.le
    exact Nat.zero_le _

/-- Initialization writes the first box once. A query consumes and emits
one marker. Each comparison reads the threshold and handles the branch.
Each update reads and emits one index-value pair and changes one slot. -/
def streamWork (ds : List (Step ι)) (p : Box ι) (us : List ℝ) :=
  let r := scan p ds us
  Fintype.card (Face ι) + 2*us.length + 3*r.2.1 + 5*r.2.2

theorem Model.storage_and_queries (p : Box ι) (us : List ℝ) (sorted : us.Pairwise (· ≥ ·)) :
    let es := (m.table p).events
    let ds := pack es
    slots ds ≤ 2*Fintype.card ι + 4*width p + 3 ∧
      streamWork ds (front es) us ≤ 2*Fintype.card ι + 5*us.length + 8*width p + 3 ∧
      copies (scan (front es) ds us).1 ≤ 2*Fintype.card ι * us.length := by
  intro es ds
  obtain ⟨len,write,answers,checks,updates⟩ := m.compressed_queries p us sorted
  change ds.length ≤ _ at len
  change writes ds ≤ _ at write
  change (scan (front es) ds us).2.1 ≤ _ at checks
  change (scan (front es) ds us).2.2 ≤ _ at updates
  have dim : Fintype.card (Face ι) = 2*Fintype.card ι := by
    rw [Fintype.card_prod, Fintype.card_bool, Nat.mul_comm]
  refine ⟨?_,?_,?_⟩
  · rw [slots, dim, packed_entries]
    omega
  · simp only [streamWork, dim]
    omega
  · have eq : (scan (front es) ds us).1 = us.map (m.closure p) := answers
    rw [eq]
    simpa using copies_bound (us.map (m.closure p))

end Packed

namespace LPWork
open RationalPolytopeQP
open RationalElimination (unitCost)

variable {I J : Type*} [Fintype I] [Fintype J]

/-- Two magnitude fields, sign, and a separator, with padding for the
lengths. Explicitly listed rows include the two sides of a face equality. -/
def rationalSize (x : ℚ) := 4 * (RationalElimination.width x + 2)

def size (P : Rows I J) (a : I → ℚ) (c : ℚ) :=
  rationalSize c + (∑ i, rationalSize (a i)) +
    ∑ j, (rationalSize (P.rhs j) + ∑ i, rationalSize (P.lhs j i))

def price : Option ℚ → Cost
  | none => ⊤
  | some r => ↑(r : ℝ)

def outputSize : Option ℚ → ℕ
  | none => 1
  | some r => 1 + rationalSize r

/-- Each returned LP value has a primal-dual certificate or an
infeasibility certificate. Assembly and LP solution are external. -/
structure Engine (ι I J : Type*) [Fintype I] [Fintype J] where
  a : I → ℚ
  c : ℚ
  build : Box ι → Face ι → Rows I J
  generateTime : Box ι → Face ι → ℕ
  solve : Rows I J → Option ℚ
  solveTime : Rows I J → ℕ
  correct : ∀ P : Rows I J, Bornology.IsBounded P.domain →
    (price (solve P) = ⊤ ∧ ∃ w, P.homogeneous.Dual w) ∨
    ∃ x u, EqualValues P a x u ∧
      price (solve P) = ↑((c + ∑ i, a i * x i : ℚ) : ℝ)

def generation (L g : ℕ) := (L+2)^g
def solution (L g s : ℕ) := (generation L g+2)^s
def registers (L g s : ℕ) := 2*L + 4 + solution L g s

/-- Fixed exponents g and s bound generation in the input length L
and exact LP solution in the length of its own list of coefficients. -/
structure Input [Fintype ι] (E : Engine ι I J) (m : Model ι (I → ℝ)) (p : Box ι)
    (L g s : ℕ) : Prop where
  dimension : Fintype.card ι ≤ L
  endpoints : ∀ j, |p j| ≤ 2^L
  affine : ∀ z, m.cost z = (E.c : ℝ) + ∑ i, (E.a i : ℝ) * z i
  faces : ∀ q ≤ p, Valid q → ∀ j, (E.build q j).domain = m.face q j
  build : ∀ q ≤ p, Valid q → ∀ j,
    E.generateTime q j + size (E.build q j) E.a E.c ≤ generation L g
  lp : ∀ P : Rows I J, Bornology.IsBounded P.domain →
    E.solveTime P + outputSize (E.solve P) ≤ (size P E.a E.c + 2)^s

def Fits (H : ℕ) (v : Cost) :=
  v = ⊤ ∨ ∃ r : ℚ, v = ↑(r : ℝ) ∧ RationalElimination.width r ≤ H

variable [Fintype ι] [Nonempty ι] {p : Box ι} {E : Engine ι I J}
  {m : Model ι (I → ℝ)} {L g s : ℕ}

def Engine.values (E : Engine ι I J) (q : Box ι) (j : Face ι) :=
  price (E.solve (E.build q j))

def Engine.job (E : Engine ι I J) (q : Box ι) (j : Face ι) :=
  let P := E.build q j
  E.generateTime q j + size P E.a E.c + (E.solveTime P + outputSize (E.solve P))

omit [Nonempty ι] in
theorem Input.query (h : Input E m p L g s) {q : Box ι} (sub : q ≤ p) (ok : Valid q)
    (j : Face ι) :
    E.values q j = m.prices q j ∧ E.job q j ≤ generation L g + solution L g s ∧
      Fits (registers L g s) (E.values q j) := by
  have rows := h.faces q sub ok j
  have bounded : Bornology.IsBounded (E.build q j).domain :=
    (m.compact q).isBounded.subset (by rw [rows]; exact Set.inter_subset_left)
  have gen := h.build q sub ok j
  have lp := (h.lp _ bounded).trans (Nat.pow_le_pow_left
    (Nat.add_le_add_right ((Nat.le_add_left _ _).trans gen) 2) s)
  refine ⟨(m.face_certificate _ E.a q j E.c rows h.affine _).mpr (E.correct _ bounded),
    Nat.add_le_add gen lp,?_⟩
  unfold Engine.values
  cases eq : E.solve (E.build q j) with
  | none => exact .inl rfl
  | some r =>
    refine .inr ⟨r,rfl,?_⟩
    rw [eq,outputSize] at lp
    unfold rationalSize at lp
    unfold registers solution
    omega

omit [Nonempty ι] in
/-- With signed endpoints, valid subboxes obey the original magnitude
bound on both sides even when their lower endpoints are negative. -/
theorem Input.subbox (h : Input E m p L g s) {q : Box ι} (sub : q ≤ p)
    (ok : Valid q) (j : Face ι) : |q j| ≤ 2^L := by
  obtain ⟨i,b⟩ := j
  have up (k : Bool) : q (i,k) ≤ 2^L := (sub _).trans (abs_le.mp (h.endpoints _)).2
  have low : 0 ≤ q (i,true) + q (i,false) := ok i
  have u := up true
  have v := up false
  cases b <;> rw [abs_le] <;> omega

omit [Nonempty ι] in
theorem Input.counter (h : Input E m p L g s) : width p + 1 ≤ 2^(2*L+2) := by
  have w : width p ≤ Fintype.card ι * 2^(L+1) := by
    have b (i : ι) (_ : i ∈ univ) : (p (i,true) + p (i,false)).toNat ≤ (2 : ℕ)^(L+1) := by
      have up := add_le_add (abs_le.mp (h.endpoints (i,true))).2
        (abs_le.mp (h.endpoints (i,false))).2
      rw [← mul_two, ← pow_succ] at up
      simpa using Int.toNat_le_toNat up
    simpa [width] using sum_le_sum b
  have size := Nat.mul_le_mul_right (2^(L+1)) (h.dimension.trans Nat.lt_two_pow_self.le)
  rw [← pow_add, show L + (L+1) = 2*L+1 by omega] at size
  have pos : 0 < (2 : ℕ)^(2*L+1) := by positivity
  rw [pow_succ]
  omega

/-- Compute a maximum by one pass through the face array. Starting
with the first entry allows one redundant comparison. -/
def maximum : Cost → List Cost → Cost
  | z, [] => z
  | z, v :: vs => maximum (max z v) vs

private theorem maximum_le (z t : Cost) (vs : List Cost) :
    maximum z vs ≤ t ↔ z ≤ t ∧ ∀ v ∈ vs, v ≤ t := by
  induction vs generalizing z with
  | nil => simp [maximum]
  | cons v vs ih => simp only [maximum, ih, max_le_iff, List.forall_mem_cons, and_assoc]

def valuesList (v : Face ι → Cost) := univ.toList.map v

theorem maximum_eq (v : Face ι → Cost) (i : Face ι) :
    maximum (v i) (valuesList v) = highest v := by
  apply le_antisymm
  · rw [maximum_le]
    have h := highest_le.mp (le_refl (highest v))
    refine ⟨h i, ?_⟩
    intro x hx
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp hx
    exact h j
  · rw [highest_le]
    intro j
    exact (maximum_le _ _ _).mp le_rfl |>.2 _ (List.mem_map.mpr ⟨j,by simp,rfl⟩)

private theorem fits_max {v : Face ι → Cost} {H : ℕ} (hv : ∀ j, Fits H (v j)) :
    Fits H (highest v) := by
  obtain ⟨i,_,eq⟩ := exists_mem_eq_sup' univ_nonempty v
  rw [highest,eq]
  exact hv i

/-- The local register test covers all data read by the controller.
A candidate box can overshoot a valid endpoint by one on the final round. -/
def Safe (H : ℕ) (q : Box ι) (t : Cost) :=
  (∀ j, |q j| ≤ 2^(H-1)) ∧ Fits H t

omit [Fintype ι] [Nonempty ι] in
theorem Safe.width_test {H : ℕ} {q : Box ι} {t : Cost} (safe : Safe H q t) (pos : 0 < H)
    (i : ι) : |q (i,true) + q (i,false)| ≤ 2^H := by
  apply (abs_add_le _ _).trans
  apply (add_le_add (safe.1 _) (safe.1 _)).trans
  rw [← mul_two, ← pow_succ, Nat.sub_add_cancel pos]

/-- Add and test the two signed endpoints for every coordinate. -/
def checks (H n : ℕ) := 2*n*unitCost H

/-- Each entry of the maximum pass reads, compares and stores a value.
The threshold test and update take two more operations. Each output
record copies its threshold and box. Its packing pass compares endpoints
and writes at most an index and a value per changed endpoint. Each moved
endpoint needs a test, a subtraction and a write. -/
def control (H : ℕ) (v : Face ι → Cost) (t : Cost) :=
  let next := min t (highest v)
  let record := if highest v < t then 2 + 4*Fintype.card (Face ι) else 0
  let moves := ∑ j, (if next ≤ v j then 3 else 2)
  (3*(valuesList v).length + 2 + record + moves + 3) * unitCost H

/-- The recursion computes the same event table as the mathematical
sweep. The last component records whether every scalar fits. -/
structure Run (ι : Type*) where
  result : Result ι
  bits : ℕ
  bounded : Prop

def Engine.run (E : Engine ι I J) (H : ℕ) : ℕ → Box ι → Cost → Run ι
  | 0, _, _ => ⟨⟨[],0⟩,0,True⟩
  | n+1, q, t =>
    if Valid q then
      let v := E.values q
      let z := maximum (v (Classical.arbitrary (Face ι))) (valuesList v)
      let r := E.run H n (shrink q v (min t z)) (min t z)
      ⟨⟨if z < t then (z,q) :: r.result.events else r.result.events,r.result.rounds+1⟩,
        checks H (Fintype.card ι) + (∑ j, E.job q j) + control H v t + r.bits,
        Safe H q t ∧ (∀ j, Fits H (v j)) ∧ r.bounded⟩
    else ⟨⟨[],0⟩,checks H (Fintype.card ι),Safe H q t⟩

private theorem control_limit (H : ℕ) (v : Face ι → Cost) (t : Cost) :
    control H v t ≤ (20 * Fintype.card ι + 7) * unitCost H := by
  have dim : Fintype.card (Face ι) = 2*Fintype.card ι := by
    rw [Fintype.card_prod, Fintype.card_bool, Nat.mul_comm]
  have move : (∑ j, if min t (highest v) ≤ v j then 3 else 2) ≤ 3*Fintype.card (Face ι) := by
    have aux (j : Face ι) (_ : j ∈ univ) :
        (if min t (highest v) ≤ v j then 3 else 2 : ℕ) ≤ 3 := by split <;> decide
    simpa [Nat.mul_comm] using sum_le_sum aux
  unfold control
  apply Nat.mul_le_mul_right
  simp only [valuesList, List.length_map, length_toList, card_univ, dim] at *
  split <;> omega

/-- A round pays for all 2n LPs and the scalar work on the current box.
The coefficient bounds have already been charged to LP generation. -/
def roundBudget (n L g s : ℕ) :=
  let H := registers L g s
  checks H n + 2*n*(generation L g + solution L g s) + (20*n+7) * unitCost H

private theorem run_spec (h : Input E m p L g s) (n : ℕ) (q : Box ι) (t : Cost)
    (sub : q ≤ p) (fit : Safe (registers L g s) q t) :
    let r := E.run (registers L g s) n q t
    r.result = sweep m.prices n q t ∧ r.bounded ∧
      r.bits ≤ n * roundBudget (Fintype.card ι) L g s := by
  induction n generalizing q t with
  | zero => simp [Engine.run,sweep]
  | succ n ih =>
    rw [Engine.run,sweep]
    split
    next ok =>
      let H := registers L g s
      let v := E.values q
      have eq : v = m.prices q := funext fun j => (h.query sub ok j).1
      have hv : ∀ j, Fits H (v j) := fun j => (h.query sub ok j).2.2
      have next : Fits H (min t (highest v)) := by
        rcases le_total t (highest v) with le | le
        · rw [min_eq_left le]
          exact fit.2
        rw [min_eq_right le]
        exact fits_max hv
      have move : shrink q v (min t (highest v)) ≤ q := by
        intro j
        rw [shrink]
        split
        · exact sub_le_self _ zero_le_one
        exact le_rfl
      have small : Safe H (shrink q v (min t (highest v))) (min t (highest v)) := by
        refine ⟨fun j => ?_,next⟩
        have prev := h.subbox sub ok j
        have cap : (2 : ℤ)^L + 1 ≤ 2^(H-1) := by
          apply le_trans _ (pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2)
            (show L+1 ≤ H-1 by unfold H registers; omega))
          rw [pow_succ]
          have pos : 0 < (2 : ℤ)^L := by positivity
          omega
        rw [shrink]
        split
        · exact ((abs_sub _ _).trans (add_le_add prev (abs_one.le))).trans cap
        omega
      obtain ⟨res,rest,cost⟩ := ih _ _ (move.trans sub) small
      have jobs : (∑ j, E.job q j) ≤ 2*Fintype.card ι*(generation L g + solution L g s) := by
        have dim : Fintype.card (Face ι) = 2*Fintype.card ι := by
          rw [Fintype.card_prod, Fintype.card_bool, Nat.mul_comm]
        simpa only [sum_const,card_univ,smul_eq_mul,dim] using
          sum_le_sum (s := univ) fun j _ => (h.query sub ok j).2.1
      dsimp only
      rw [maximum_eq]
      refine ⟨?_, ⟨fit,hv,rest⟩,?_⟩
      · rw [← eq, res]
      rw [Nat.succ_mul, Nat.add_comm (n * _)]
      exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add le_rfl jobs)
        (control_limit H v t)) cost
    next bad =>
      refine ⟨rfl,fit,?_⟩
      apply le_trans _ (Nat.le_mul_of_pos_left _ (Nat.succ_pos n))
      exact (Nat.le_add_right _ _).trans (Nat.le_add_right _ _)

/-- Two passes initialize the width counter and retain the original box.
One marker terminates the table. -/
def Engine.construct (E : Engine ι I J) (H : ℕ) (p : Box ι) : Run ι :=
  let r := E.run H (width p + 1) p ⊤
  ⟨r.result,(4*Fintype.card ι+2)*unitCost H + r.bits,r.bounded⟩

/-- In the padded schoolbook model, construction takes a fixed polynomial
in input length per unit of initial integer width, plus initialization.
Only LP generation and exact LP solution have external time bounds. -/
theorem construction (h : Input E m p L g s) :
    let H := registers L g s
    let r := E.construct H p
    r.result = m.table p ∧ r.bounded ∧ width p + 1 ≤ 2^H ∧
      r.bits ≤ (4*Fintype.card ι+2)*unitCost H +
        (width p+1)*roundBudget (Fintype.card ι) L g s := by
  let H := registers L g s
  have init : Safe H p ⊤ :=
    ⟨fun j => (h.endpoints j).trans (pow_le_pow_right₀ (by decide)
      (by unfold H registers; omega)), .inl rfl⟩
  obtain ⟨res,safe,cost⟩ := run_spec h (width p+1) p ⊤ le_rfl init
  exact ⟨res,safe,h.counter.trans (Nat.pow_le_pow_right (by decide)
    (by unfold registers; omega)),Nat.add_le_add_left cost _⟩

end LPWork
end Minlp.CutoffEvents
