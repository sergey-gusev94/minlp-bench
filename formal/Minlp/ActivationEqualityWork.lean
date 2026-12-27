module

public import Minlp.ActivationWorkEncoding

@[expose] public section

/-!
# Cost of the reduction and of the subset-sum table

In the dense quadratic instance each slot takes a fixed literal, the
result of a single index comparison, or an input integer. We charge for
addressing, input reads, comparisons and binary output. The decision
procedure uses two indexed Boolean rows. Its operation count treats a
weight read and comparison as word operations and charges each array
read and write separately.
-/

noncomputable section
namespace Minlp.ActivationEquality.Work
open Finset Sum ActivationWork

variable {I : Type*} (a : I → ℕ) (D : ℕ)

def digits (n : ℕ) := n.log2 + 1

/-- Count the magnitude bits of the target and the given weights. -/
def input [Fintype I] := digits D + ∑ i, digits (a i)

/-- Dense matrix, four vectors (field, charge, width, equality row)
and the right-hand side. -/
abbrev Slot (I : Type*) := (Index I × Index I) ⊕ (Index I × Fin 4) ⊕ Unit

inductive Literal where
  | zero | one | two | negOne | negTenth

def Literal.value : Literal → ℚ
  | .zero => 0
  | .one => 1
  | .two => 2
  | .negOne => -1
  | .negTenth => -1/10

inductive Source (I : Type*) where
  | fixed (q : Literal)
  | diagonal (i j : I)
  | weight (i : I)
  | target

def source : Slot I → Source I
  | inl (inl p, inl q) => .fixed (if p = q then .two else .one)
  | inl (inr (inl p), inr (inl q)) => .fixed (if p = q then .two else .negTenth)
  | inl (inl p, inr (inl q)) | inl (inr (inl p), inl q) =>
      .fixed (if p = q then .negOne else .zero)
  | inl (inr (inr i), inr (inr j)) => .diagonal i j
  | inl _ => .fixed .zero
  | inr (inl (inr (inr _), 0)) => .fixed .one
  | inr (inl (_, 0)) => .fixed .zero
  | inr (inl (_, 1)) => .fixed .one
  | inr (inl (inr (inr _), 2)) => .fixed .one
  | inr (inl (_, 2)) => .fixed .two
  | inr (inl (inr (inr i), 3)) => .weight i
  | inr (inl (_, 3)) => .fixed .zero
  | inr (inr ()) => .target

variable [DecidableEq I]

def emit : Source I → ℚ
  | .fixed q => q.value
  | .diagonal i j => if i = j then 1 else 0
  | .weight i => a i
  | .target => D

def reduction (p : Slot I) := emit a D (source p)

theorem matrix (i j : Index I) : reduction a D (inl (i,j)) = Q i j := by
  rcases i with p|p|i <;> rcases j with q|q|j <;>
    simp [reduction,source,emit,Q,apply_ite Literal.value] <;> rfl

theorem linear (i : Index I) : reduction a D (inr (inl (i,0))) = field i := by
  rcases i with p|p|i <;> rfl

theorem fee (i : Index I) : reduction a D (inr (inl (i,1))) = 1 := by
  rcases i with p|p|i <;> rfl

theorem upper (i : Index I) : reduction a D (inr (inl (i,2))) = width i := by
  rcases i with p|p|i <;> rfl

variable [Fintype I]

omit [DecidableEq I] in
def interpreted (h : Slot I → ℚ) : Set ℝ :=
  ⋃ z : Index I → Bool,
    (fun x => BoxRational.cost (fun i j => h (inl (i,j))) (fun i => h (inr (inl (i,0)))) x +
      ∑ i, (h (inr (inl (i,1))) : ℝ) * bit (z i)) ''
    (Set.Icc 0 (fun i => (h (inr (inl (i,2))) : ℝ) * bit (z i)) ∩
      {x | ∑ i, (h (inr (inl (i,3))) : ℝ) * x i = (h (inr (inr ())) : ℝ)})

/-- Evaluating the emitted coefficients gives the entire feasible value
set from the equality proof, including all charges and all four extra
coordinates. -/
theorem interpreted_eq : interpreted (reduction a D) = values a D := by
  have row (x : Index I → ℝ) :
      ∑ i, (reduction a D (inr (inl (i,3))) : ℝ) * x i =
        ∑ i, (a i : ℝ) * x (inr (inr i)) := by
    simp [Fintype.sum_sum_type,reduction,source,emit,Literal.value]
  have rhs : (reduction a D (inr (inr ())) : ℝ) = D := by
    simp [reduction,source,emit]
  simp only [interpreted,matrix,linear,fee,upper,Rat.cast_one,one_mul,row,rhs]
  rfl

/-- Magnitude bits copied from the input to this slot. -/
def reads : Source I → ℕ
  | .weight i => digits (a i)
  | .target => digits D
  | _ => 0

omit [DecidableEq I] in
theorem reads_once : ∑ p : Slot I, reads a D (source p) = input a D := by
  have mat (p : Index I × Index I) : reads a D (source (inl p)) = 0 := by
    rcases p with ⟨(i|i|i),(j|j|j)⟩ <;> rfl
  have col (i : Index I) :
      ∑ j : Fin 4, reads a D (source (inr (inl (i,j)))) =
        Sum.elim (fun _ => 0) (Sum.elim (fun _ => 0) (fun k => digits (a k))) i := by
    rcases i with i|i|i <;> simp [Fin.sum_univ_succ,reads,source]
  rw [Fintype.sum_sum_type,Fintype.sum_sum_type]
  simp only [mat,sum_const_zero,zero_add]
  rw [Fintype.sum_prod_type]
  simp only [col,sum_const_zero,zero_add,Fintype.sum_sum_type,Sum.elim_inl,Sum.elim_inr]
  simp [source,reads,input,add_comm]

omit [Fintype I] in
theorem emit_bound (s : Source I) : encoded (emit a D s) ≤ 7 + reads a D s := by
  cases s with
  | fixed q => cases q <;> norm_num [emit,reads,Literal.value,encoded,bits]
  | diagonal i j =>
    simp only [emit]
    split <;> norm_num [encoded,bits,reads]
  | weight i | target => simp [emit,reads,digits,encoded,bits]; omega

omit [DecidableEq I] in
theorem slots (I : Type*) [Fintype I] :
    Fintype.card (Slot I) = (Fintype.card I + 4)^2 + 4*(Fintype.card I+4) + 1 := by
  simp [Slot,Index]
  ring

omit [DecidableEq I] in
theorem count_le : Fintype.card I ≤ input a D := by
  have h := sum_le_sum (s := univ) (f := fun _ : I => 1) (g := fun i => digits (a i))
    (fun i _ => show 1 ≤ digits (a i) by unfold digits; omega)
  simpa [input] using h.trans (Nat.le_add_left _ (digits D))

omit [DecidableEq I] in
theorem dimension_le : digits (Fintype.card I) ≤ input a D + 1 :=
  Nat.succ_le_succ ((log_bound Nat.lt_two_pow_self.le).trans (count_le a D))

/-- Give each binary magnitude a length prefix of equal width. The
dimension header specifies the number of selection coordinates. Each
fraction also has fixed sign and separator bits. -/
def output := 2 * digits (Fintype.card I) + ∑ p, 2 * encoded (reduction a D p)

/-- The only variable-length test is equality of two selection indices.
The two tags of a gadget coordinate have constant width. -/
def comparison : Source I → ℕ
  | .diagonal _ _ => 2 * digits (Fintype.card I)
  | _ => 0

/-- Each address contains two indices at most and fixed tags. Count a
binary address and tag dispatch per slot, the comparison, the input
with length prefixes and the output. -/
def assembly := output a D + 2 * digits (Fintype.card I) +
    ∑ p : Slot I, (8 + 2*digits (Fintype.card I) +
      comparison (source p) + 2*reads a D (source p))

theorem output_bound :
    output a D ≤ 2 * digits (Fintype.card I) + 14 * Fintype.card (Slot I) + 2 * input a D := by
  have h := sum_le_sum (s := univ) (fun (p : Slot I) _ =>
    Nat.mul_le_mul_left 2 (emit_bound a D (source p)))
  rw [add_assoc]
  apply Nat.add_le_add_left
  apply h.trans
  rw [← mul_sum,sum_add_distrib,reads_once,sum_const,card_univ,smul_eq_mul]
  exact le_of_eq (by ring)

theorem assembly_bound :
    assembly a D ≤ output a D + 2 * digits (Fintype.card I) +
      Fintype.card (Slot I) * (8 + 4*digits (Fintype.card I)) + 2*input a D := by
  have each (p : Slot I) (_ : p ∈ univ) :
      8 + 2*digits (Fintype.card I) + comparison (source p) + 2*reads a D (source p) ≤
        8 + 4*digits (Fintype.card I) + 2*reads a D (source p) := by
    cases source p <;> simp only [comparison] <;> omega
  unfold assembly
  rw [add_assoc (output a D + _)]
  apply Nat.add_le_add_left
  apply (sum_le_sum each).trans
  rw [sum_add_distrib,← mul_sum,reads_once,sum_const,card_univ,smul_eq_mul]

/-- The dense output has quadratic length and the charged construction
has cubic cost in the binary input length. Interpreted as the original
quadratic program, this output has exactly the required threshold. -/
theorem reduction_bound (pos : 0 < D) (range : D ≤ ∑ i, a i) :
    output a D ≤ 29 * (input a D + 5)^2 ∧
    assembly a D ≤ 16 * (input a D + 5)^3 ∧
    ∃ v, IsLeast (interpreted (reduction a D)) v ∧ (v ≤ 0 ↔ HasSelection a D) ∧
      (¬ HasSelection a D → 0 < v) := by
  let N := input a D
  have hn : Fintype.card I ≤ N := count_le a D
  have hd : digits (Fintype.card I) ≤ N + 1 := dimension_le a D
  have hs : Fintype.card (Slot I) ≤ 2 * (N+5)^2 := by
    rw [slots]
    calc
      _ ≤ (N+4)^2 + 4*(N+4) + 1 := by gcongr
      _ ≤ _ := by nlinarith
  have ho : output a D ≤ 29 * (N+5)^2 := by
    apply (output_bound a D).trans
    change _ + 2*N ≤ 29 * (N+5)^2
    nlinarith
  refine ⟨ho,?_,?_⟩
  · apply (assembly_bound a D).trans
    calc
      _ ≤ 29*(N+5)^2 + 2*(N+1) + 2*(N+5)^2*(8 + 4*(N+1)) + 2*N := by gcongr
      _ ≤ 16 * (N+5)^3 := by nlinarith
  rw [interpreted_eq]
  exact minimum a D pos range

end Minlp.ActivationEquality.Work
end

namespace Minlp.ActivationEquality.Work
open Finset

variable {I : Type*} (a : I → ℕ) (D : ℕ)

/-- A cell reads its predecessor and possibly one predecessor at a
smaller or equal index. -/
inductive Access (D : ℕ) where
  | copy (d : Fin (D+1))
  | combine (d e : Fin (D+1))

def access (weight : ℕ) (d : Fin (D+1)) : Access D :=
  if weight ≤ d.val then .combine d ⟨d.val-weight,by omega⟩ else .copy d

def entry (row : Vector Bool (D+1)) (d : Fin (D+1)) := row[d.val]

def update (row : Vector Bool (D+1)) : Access D → Bool
  | .copy d => entry D row d
  | .combine d e => entry D row d || entry D row e

/-- Each cell needs one comparison, one read and one write. Combining
two entries also uses a subtraction, a second read and Boolean OR. -/
def steps : Access D → ℕ
  | .copy _ => 3
  | .combine _ _ => 6

theorem update_eq (i : I) (row : Vector Bool (D+1)) (d : Fin (D+1)) :
    update D row (access D (min (a i) (D+1)) d) = mark a D i (entry D row) d := by
  by_cases h : a i ≤ d.val
  · rw [min_eq_left (show a i ≤ D+1 by omega)]
    simp [access,update,mark,h]
  have e : ¬ min (a i) (D+1) ≤ d.val := by omega
  simp [access,update,mark,e,h]

theorem row_bound (weight : ℕ) :
    ∑ d, steps D (access D weight d) ≤ 6 * (D+1) := by
  have h (d : Fin (D+1)) (_ : d ∈ univ) : steps D (access D weight d) ≤ 6 := by
    cases access D weight d <;> simp [steps]
  simpa [mul_comm] using sum_le_card_nsmul univ (fun d => steps D (access D weight d)) 6 h

/-- The counters describe the work of writing the current and preceding
rows. Only the current row is needed to compute its successor. -/
structure State (D : ℕ) where
  row : Vector Bool (D+1)
  visits : ℕ
  operations : ℕ

/-- One read and comparison clip the current weight. The cell loop then
uses integers bounded by D+1. -/
def advance (i : I) (s : State D) : State D :=
  let weight := min (a i) (D+1)
  ⟨Vector.ofFn (fun d => update D s.row (access D weight d)),
   s.visits + (D+1),
   s.operations + 2 + ∑ d, steps D (access D weight d)⟩

/-- Initial cells require a comparison with zero and a write. -/
def execute (xs : List I) : State D :=
  xs.foldr (advance a D) ⟨Vector.ofFn (initial D),D+1,2*(D+1)⟩

theorem execute_eq (xs : List I) :
    entry D (execute a D xs).row = xs.foldr (mark a D) (initial D) := by
  induction xs with
  | nil =>
    funext d
    simp [execute,entry]
  | cons i xs ih =>
    rw [List.foldr_cons,← ih]
    change entry D (advance a D i (execute a D xs)).row = _
    funext d
    simp only [advance,entry,Vector.getElem_ofFn]
    exact update_eq a D i _ d

theorem execute_bound (xs : List I) :
    (execute a D xs).visits = (xs.length+1)*(D+1) ∧
    (execute a D xs).operations ≤ 2*(D+1) + xs.length*(2 + 6*(D+1)) := by
  induction xs with
  | nil => simp [execute]
  | cons i xs ih =>
    change (advance a D i (execute a D xs)).visits = _ ∧
      (advance a D i (execute a D xs)).operations ≤ _
    simp only [advance,ih.1,List.length_cons]
    constructor
    · ring
    have h := row_bound D (min (a i) (D+1))
    nlinarith [ih.2]

variable [Fintype I] [DecidableEq I]

/-- With a positive target in the attainable interval the table makes
exactly (n+1)(D+1) cell visits. The operation count includes initialization,
weight reads and clipping, each cell choice and the final target read. -/
theorem indexed_decision (pos : 0 < D) (range : D ≤ ∑ i, a i) :
    let s := execute a D (univ : Finset I).toList
    s.visits = (Fintype.card I + 1)*(D+1) ∧
    s.operations + 1 ≤ 19 * Fintype.card I * D ∧
    (entry D s.row ⟨D,by omega⟩ = true ↔ ∃ v ∈ interpreted (reduction a D), v ≤ 0) := by
  have hn : 0 < Fintype.card I := by
    by_contra! h
    have := Fintype.card_eq_zero_iff.mp (Nat.eq_zero_of_le_zero h)
    simp at range
    omega
  have h := execute_bound a D (univ : Finset I).toList
  rw [length_toList,card_univ] at h
  refine ⟨h.1,?_,?_⟩
  · have h₁ := Nat.mul_le_mul_right D (show 1 ≤ Fintype.card I from hn)
    have h₂ := Nat.mul_le_mul_left (Fintype.card I) (show 1 ≤ D from pos)
    nlinarith [h.2]
  have first : (table a D).head (by simp [table]) =
      (univ : Finset I).toList.foldr (mark a D) (initial D) :=
    List.head_scanr (f := mark a D) (l := (univ : Finset I).toList) (b := initial D)
      List.scanr_ne_nil
  rw [interpreted_eq,execute_eq,← first]
  exact table_decides a D

end Minlp.ActivationEquality.Work
