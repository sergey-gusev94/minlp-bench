module

public import Minlp.BudgetBitWorkForms

@[expose] public section

/-!
# Cost of one planar sign test

The feasibility algorithm first projects the rows onto one axis. It
takes the midpoint of the surviving bounds, substitutes that coordinate
in the original rows, then tests both coordinates. Strict and weak rows
use the same arithmetic. We include failed tests and unbounded intervals.
-/

noncomputable section

namespace Minlp.BudgetStar.Model.BitWork.Cells

open Finset LineCells

def realRow (r : Row) : PolygonMin.Row := ⟨r.a,r.b,r.c⟩
def System (k : ℕ) (P : Finset Row) := ∀ r ∈ P, RowBound k (realRow r)

variable {k t : ℕ} {P : Finset Row} {x : ℚ}

def pairWidth (k : ℕ) := 4*(k+1)+3

def pairPlan {l r : Row} (hl : RowBound k (realRow l)) (hr : RowBound k (realRow r)) :
    Line (pairWidth k) (realRow (Row.pair l r)) := by
  let u := Line.read hl
  let v := Line.read hr
  refine ⟨?_,?_,?_⟩
  · simp only [realRow,Row.pair,Rat.cast_zero]
    exact Calc.zero.widen (by unfold pairWidth; omega)
  · simp only [realRow,Row.pair,Rat.cast_sub,Rat.cast_div]
    exact ((u.a.div u.b').sub (v.a.div v.b')).widen (by unfold pairWidth; omega)
  · simp only [realRow,Row.pair,Rat.cast_sub,Rat.cast_div]
    exact ((u.c.div u.b').sub (v.c.div v.b')).widen (by unfold pairWidth; omega)

theorem project (h : System k P) : System (pairWidth k) (Row.project P) := by
  intro r hr
  rcases mem_union.mp hr with ha|hp
  · obtain ⟨l,hl,rfl⟩ := mem_image.mp ha
    have e := h l (mem_filter.mp hl).1
    have le : k ≤ pairWidth k := by unfold pairWidth; omega
    exact ⟨by simp only [realRow,Row.flat,Rat.cast_zero]; exact Encoded.zero,
      e.1.mono le,e.2.2.mono le⟩
  · obtain ⟨⟨l,v⟩,hlv,rfl⟩ := mem_image.mp hp
    obtain ⟨hl,hv⟩ := mem_product.mp hlv
    exact (pairPlan (h l (mem_filter.mp hl).1) (h v (mem_filter.mp hv).1)).encoded

/-- Charge the sign partition and a flat copy for each row, every
ordered pair before filtering, and the removal of duplicate rows.
A flat copy preserves the strictness flag and a pair takes its disjunction. -/
def projectWork (h : System k P) :=
  P.card*(2*fee (k+1) + 3*fee (k+1) + 1) +
    (∑ l : ↥P, ∑ r : ↥P, ((pairPlan (h l l.property) (h r r.property)).work + 1)) +
    dedup (P.card+P.card*P.card) (pairWidth k)

def projectLimit (m k : ℕ) :=
  m*(2*fee (k+1) + 3*fee (k+1) + 1) + m*(m*(3*slot (pairWidth k)+1)) +
    dedup (m+m*m) (pairWidth k)

theorem project_le (h : System k P) {m : ℕ} (le : P.card ≤ m) :
    projectWork h ≤ projectLimit m k := by
  have he : (univ : Finset ↥P).card ≤ m := by simpa using le
  exact Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_right _ le)
    (scan_le he fun l _ => scan_le he fun r _ =>
      Nat.add_le_add_right (pairPlan (h l l.property) (h r r.property)).work_le 1))
    (dedup_mono (Nat.add_le_add le (Nat.mul_le_mul le le)))

def cutWidth (k t : ℕ) := 4*k+t+10

def cutPlan {r : Row} (h : RowBound k (realRow r)) (hx : Encoded t (x : ℝ)) :
    Calc (cutWidth k t) ((r.cut x : ℚ) : ℝ) := by
  let v := Line.read h
  simp only [Row.cut,Rat.cast_neg,Rat.cast_add,Rat.cast_mul,Rat.cast_div]
  exact (((v.a.div v.b').mul (.read hx)).add
    (v.c.div v.b')).neg.widen (by unfold cutWidth; omega)

def middle {L U : Finset ℚ} (hl : ∀ r ∈ L, Encoded k (r : ℝ))
    (hu : ∀ r ∈ U, Encoded k (r : ℝ)) : Calc (2*k+6) ((Row.mid L U : ℚ) : ℝ) := by
  unfold Row.mid
  split
  next h =>
    let a := Calc.read (hl _ (max'_mem _ h))
    split
    next g =>
      push_cast
      exact ((a.add (.read (hu _ (min'_mem _ g)))).div .two).widen (by omega)
    next =>
      push_cast
      exact (a.add .one).widen (by omega)
  next =>
    split
    next g =>
      push_cast
      exact ((Calc.read (hu _ (min'_mem _ g))).sub .one).widen (by omega)
    next =>
      push_cast
      exact Calc.zero.widen (by omega)

def pickWidth (k t : ℕ) := 2*cutWidth k t+6

def pick (h : System k P) (hx : Encoded t (x : ℝ)) :
    Calc (pickWidth k t) ((Row.pick P x : ℚ) : ℝ) := by
  apply middle
  · intro r hr
    obtain ⟨l,hl,rfl⟩ := mem_image.mp hr
    exact (cutPlan (h l (mem_filter.mp hl).1) hx).encoded
  · intro r hr
    obtain ⟨l,hl,rfl⟩ := mem_image.mp hr
    exact (cutPlan (h l (mem_filter.mp hl).1) hx).encoded

/-- Two sign tests and two comparisons against running extremes per
row suffice, including the case of an empty set on either side. -/
def pickWork (h : System k P) (hx : Encoded t (x : ℝ)) :=
  (∑ r : ↥P, (cutPlan (h r r.property) hx).work) +
    P.card*(2*fee (k+1)+2*fee (cutWidth k t+cutWidth k t+1)) + (pick h hx).work

def pickLimit (m k t : ℕ) :=
  m*slot (cutWidth k t) + m*(2*fee (k+1)+2*fee (cutWidth k t+cutWidth k t+1)) +
    slot (pickWidth k t)

theorem pick_le (h : System k P) (hx : Encoded t (x : ℝ)) {m : ℕ} (le : P.card ≤ m) :
    pickWork h hx ≤ pickLimit m k t := by
  have he : (univ : Finset ↥P).card ≤ m := by simpa using le
  exact Nat.add_le_add (Nat.add_le_add (scan_le he fun r _ => (cutPlan (h r r.property) hx).work_le)
    (Nat.mul_le_mul_right _ le)) (pick h hx).work_le

def xWidth (k : ℕ) := pickWidth (pairWidth k) 0
def yWidth (k : ℕ) := pickWidth k (xWidth k)

def first (h : System k P) : Calc (xWidth k) ((Row.witness P).1 : ℝ) :=
  pick (project h) (x := 0) (t := 0) (by rw [Rat.cast_zero]; exact Encoded.zero)

def second (h : System k P) : Calc (yWidth k) ((Row.witness P).2 : ℝ) :=
  pick h (first h).encoded

def testPlan (h : System k P) (r : ↥P) :
    Calc (3*(k+1)+(xWidth k+1)+(yWidth k+1)+4)
      ((r.val.a : ℝ) * (Row.witness P).1 + (r.val.b : ℝ) * (Row.witness P).2 + r.val.c) :=
  let v := Line.read (h r r.property)
  (((v.a.mul (.read (first h).encoded)).add
    (v.b'.mul (.read (second h).encoded))).add v.c).widen (by omega)

def witnessWork (h : System k P) :=
  projectWork h +
    pickWork (project h) (x := 0) (t := 0) (by rw [Rat.cast_zero]; exact Encoded.zero) +
    pickWork h (first h).encoded + ∑ r : ↥P, compare Calc.zero (testPlan h r)

def witnessLimit (m k : ℕ) :=
  projectLimit m k + pickLimit (m+m*m) (pairWidth k) 0 + pickLimit m k (xWidth k) +
    m*slot (1+(3*(k+1)+(xWidth k+1)+(yWidth k+1)+4)+1)

theorem witness_le (h : System k P) {m : ℕ} (le : P.card ≤ m) :
    witnessWork h ≤ witnessLimit m k := by
  have he : (univ : Finset ↥P).card ≤ m := by simpa using le
  have hp := (Row.project_size P).trans (Nat.add_le_add le (Nat.mul_le_mul le le))
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (project_le h le)
    (pick_le (project h) (x := 0) (t := 0) (by rw [Rat.cast_zero]; exact Encoded.zero) hp))
    (pick_le h (first h).encoded le))
    (scan_le he fun r _ => compare_le Calc.zero (testPlan h r))

end Minlp.BudgetStar.Model.BitWork.Cells
