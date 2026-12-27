module

public import Minlp.BudgetBitWorkWitness

@[expose] public section

/-!
# Cost of generating all cells

The insertion recurrence uses exactly the proposals of the rational
enumerator. Only previously retained labels are extended. The bound
counts failed as well as successful extensions at every prefix.
-/

noncomputable section

namespace Minlp.BudgetStar.Model.BitWork.Cells

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {M : Model ι} {b : ℕ}

/-- Rational columns in the same order as the lines of the search. -/
structure Columns (M : Model ι) where
  A : Cut ι → ℚ
  B : Cut ι → ℚ
  C : Cut ι → ℚ
  eq : ∀ t, (A t : ℝ) = (M.boundary t).a ∧ (B t : ℝ) = (M.boundary t).b ∧
    (C t : ℝ) = (M.boundary t).c

variable (d : M.InputBound b) (g : Columns M)

def order (M : Model ι) := (M.verticals ∪ M.breaks).toList

theorem columns_exist (h : M.InputBound b) :
    ∃ l : Columns M, LineCells.enumerate l.A l.B l.C (order M) = M.regions ∧
      LineCells.checks l.A l.B l.C (order M) ≤ lineCount M * (2*M.cellBound) := by
  obtain ⟨A,B,C,e,hen⟩ := M.rational_enumeration (data h)
  refine ⟨⟨A,B,C,e⟩,?_⟩
  simpa [order,lineCount] using hen (order M) (by simp [order])

def orient (u : Finset (Cut ι)) (i : Cut ι) : LineCells.Row :=
  if i ∈ u then ⟨g.A i,g.B i,g.C i,false⟩ else ⟨-g.A i,-g.B i,-g.C i,true⟩

def signedWidth (b : ℕ) := 4*b+5

def signedLine (u : Finset (Cut ι)) (i : Cut ι) :
    Line (signedWidth b) (realRow (orient g u i)) := by
  let l := Line.read (d.boundary i)
  obtain ⟨a,e,c⟩ := g.eq i
  unfold orient
  split
  · simp only [realRow,a,e,c]
    exact l.widen (by unfold signedWidth; omega)
  · simp only [realRow,Rat.cast_neg,a,e,c]
    exact l.opposite

omit [Fintype ι] in
include d in
theorem signedSystem (s u : Finset (Cut ι)) :
    System (signedWidth b) (LineCells.rows g.A g.B g.C s u) := by
  intro r hr
  obtain ⟨i,_,rfl⟩ := mem_image.mp hr
  exact (signedLine d g u i).encoded

/-- Copy the extended label and inspect one sign per inserted line,
form all oriented rows and test their exact rational witness. -/
def passWork (s u : Finset (Cut ι)) :=
  (2*s.card+1) + (∑ i ∈ s, (signedLine d g u i).work) +
    dedup s.card (signedWidth b) + witnessWork (signedSystem d g s u)

def passLimit (m b : ℕ) :=
  (2*m+1) + m*(3*slot (signedWidth b)) +
    dedup m (signedWidth b) + witnessLimit m (signedWidth b)

omit [Fintype ι] in
theorem pass_le (s u : Finset (Cut ι)) {m : ℕ} (le : s.card ≤ m) :
    passWork d g s u ≤ passLimit m b :=
  Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (by omega)
    (scan_le le fun i _ => (signedLine d g u i).work_le)) (dedup_mono le))
    (witness_le (signedSystem d g s u) (card_image_le.trans le))

/-- The cost of extending all prefixes up to and including l. -/
def insertWork : List (Cut ι) → ℕ
  | [] => 0
  | i::l => insertWork l + ∑ u ∈ LineCells.proposals i (LineCells.enumerate g.A g.B g.C l),
      passWork d g (insert i l.toFinset) u

omit [Fintype ι] in
theorem insert_le {l : List (Cut ι)} {m : ℕ} (le : l.length ≤ m) :
    insertWork d g l ≤ LineCells.checks g.A g.B g.C l * passLimit m b := by
  induction l with
  | nil => simp [insertWork,LineCells.checks]
  | cons i l ih =>
    rw [insertWork,LineCells.checks,Nat.add_mul]
    have hs : (insert i l.toFinset).card ≤ m := by
      rw [← List.toFinset_cons]
      exact (List.toFinset_card_le _).trans le
    exact Nat.add_le_add (ih ((Nat.le_succ _).trans le))
      (scan_le le_rfl fun u _ => pass_le d g _ u hs)

def cellWork :=
  (∑ t ∈ M.verticals ∪ M.breaks, (boundary d t).work) + insertWork d g (order M)

def cellLimit (m b R : ℕ) :=
  m*(3*slot (4*b+8)) + m*(2*R)*passLimit m b

theorem cell_le {m R : ℕ} (hl : lineCount M ≤ m) (hr : M.cellBound ≤ R)
    (hc : LineCells.checks g.A g.B g.C (order M) ≤ lineCount M * (2*M.cellBound)) :
    cellWork d g ≤ cellLimit m b R := by
  have h : (order M).length ≤ m := by simpa [order,lineCount] using hl
  exact Nat.add_le_add (scan_le hl fun t _ => (boundary d t).work_le)
    ((insert_le d g h).trans (Nat.mul_le_mul_right _
      (hc.trans (Nat.mul_le_mul hl (Nat.mul_le_mul_left 2 hr)))))

end Minlp.BudgetStar.Model.BitWork.Cells
