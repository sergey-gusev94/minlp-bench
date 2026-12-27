module

public import Minlp.ProvenBudgetStarOracle

@[expose] public section

/-!
# A cost model for exact arithmetic in the budget-star oracle

An expression is indexed by its rational value, viewed as a real, and a
bound on the exponent needed to encode it. Reading a register requires an
encoding certificate. Each binary gate reserves both input lengths and one
carry bit. We charge a cubic tariff in this reserved length, also for
division and exact comparison. This is an arithmetic model, independent
of the runtime of Lean's number types.
-/

noncomputable section

namespace Minlp.BudgetStar.Model.BitWork

open Finset PolygonMin

/-- Cost of a primitive on a register with exponent bound k. -/
def fee (k : ℕ) := (k+2)^3

/-- Uniform cost of an expression with width at most k. -/
def slot (k : ℕ) := k * fee k

theorem fee_mono {k l : ℕ} (h : k ≤ l) : fee k ≤ fee l :=
  Nat.pow_le_pow_left (Nat.add_le_add_right h _) _

theorem slot_mono {k l : ℕ} (h : k ≤ l) : slot k ≤ slot l :=
  Nat.mul_le_mul h (fee_mono h)

/-- All operations, including division by zero on singular candidate
systems, have the same mathematical semantics as the finite search.
A widen operation only changes a proof annotation. -/
inductive Calc : ℕ → ℝ → Type
  | read {b x} (h : Encoded b x) : Calc (b+1) x
  | widen {b c x} (u : Calc b x) (h : b ≤ c) : Calc c x
  | neg {b x} (u : Calc b x) : Calc (b+1) (-x)
  | abs {b x} (u : Calc b x) : Calc (b+1) |x|
  | add {b c x y} (u : Calc b x) (v : Calc c y) : Calc (b+c+1) (x+y)
  | sub {b c x y} (u : Calc b x) (v : Calc c y) : Calc (b+c+1) (x-y)
  | mul {b c x y} (u : Calc b x) (v : Calc c y) : Calc (b+c+1) (x*y)
  | div {b c x y} (u : Calc b x) (v : Calc c y) : Calc (b+c+1) (x/y)

namespace Calc

variable {b c : ℕ} {x y : ℝ}

def zero : Calc 1 0 := read Encoded.zero
def one : Calc 1 1 := read Encoded.one
def two : Calc 2 2 := read Encoded.two

/-- This bound holds at every subtree of a calculation. -/
theorem encoded (u : Calc b x) : Encoded b x := by
  induction u with
  | read h => exact h.mono (Nat.le_succ _)
  | widen _ h ih => exact ih.mono h
  | neg _ ih => exact ih.neg.mono (Nat.le_succ _)
  | abs _ ih => exact ih.abs.mono (Nat.le_succ _)
  | add _ _ ih ij => exact ih.add ij
  | sub _ _ ih ij => exact ih.sub ij
  | mul _ _ ih ij => exact (ih.mul ij).mono (Nat.le_succ _)
  | div _ _ ih ij => exact (ih.div ij).mono (Nat.le_succ _)

/-- The work of a formula includes a charge at every gate and input.
Repeated subexpressions are charged each time they occur. -/
def work : {b : ℕ} → {x : ℝ} → Calc b x → ℕ
  | _, _, @read k _ _ => fee (k+1)
  | _, _, .widen u _ => work u
  | _, _, @neg k _ u | _, _, @abs k _ u => work u + fee (k+1)
  | _, _, @add k l _ _ u v | _, _, @sub k l _ _ u v
  | _, _, @mul k l _ _ u v | _, _, @div k l _ _ u v =>
      work u + work v + fee (k+l+1)

private theorem unary {a : ℕ} (h : a ≤ slot b) : a + fee (b+1) ≤ slot (b+1) := by
  unfold slot at *
  rw [Nat.succ_mul]
  exact Nat.add_le_add_right (h.trans (Nat.mul_le_mul_left _ (fee_mono (Nat.le_succ _)))) _

private theorem binary {a d : ℕ} (h : a ≤ slot b) (k : d ≤ slot c) :
    a + d + fee (b+c+1) ≤ slot (b+c+1) := by
  unfold slot at *
  rw [Nat.succ_mul,Nat.add_mul]
  exact Nat.add_le_add_right (Nat.add_le_add
    (h.trans (Nat.mul_le_mul_left _ (fee_mono (by omega))))
    (k.trans (Nat.mul_le_mul_left _ (fee_mono (by omega))))) _

theorem work_le (u : Calc b x) : u.work ≤ slot b := by
  induction u with
  | read _ => exact Nat.le_mul_of_pos_left _ (Nat.succ_pos _)
  | widen _ h ih => exact ih.trans (slot_mono h)
  | neg _ ih | abs _ ih => exact unary ih
  | add _ _ ih ij | sub _ _ ih ij | mul _ _ ih ij | div _ _ ih ij => exact binary ih ij

variable {ι : Type*} {f : ι → ℝ}

/-- Evaluate the sum by a sequence of scalar additions. -/
def accumulate [DecidableEq ι] (g : ∀ i, Calc b (f i)) (l : List ι) (h : l.Nodup) :
    Calc (l.length * (b+1) + 1) (∑ i ∈ l.toFinset, f i) := by
  induction l with
  | nil => simpa using zero
  | cons i l ih =>
    obtain ⟨hn,ht⟩ := List.nodup_cons.mp h
    rw [List.toFinset_cons,sum_insert (by simpa using hn),List.length_cons,Nat.succ_mul]
    exact ((g i).add (ih ht)).widen (by omega)

def total [Fintype ι] (g : ∀ i, Calc b (f i)) :
    Calc (Fintype.card ι * (b+1) + 1) (∑ i, f i) := by
  classical
  simpa using accumulate g univ.toList univ.nodup_toList

end Calc

/-- Read and compare two computed rational registers. The joint
reservation is large enough for the two cross products. -/
def compare {b c : ℕ} {x y : ℝ} (u : Calc b x) (v : Calc c y) :=
  u.work + v.work + fee (b+c+1)

theorem compare_le {b c : ℕ} {x y : ℝ} (u : Calc b x) (v : Calc c y) :
    compare u v ≤ slot (b+c+1) :=
  (u.sub v).work_le

/-- A bounded loop over finite records. -/
theorem scan_le {α : Type*} {n c : ℕ} {s : Finset α} (h : s.card ≤ n)
    {f : α → ℕ} (hc : ∀ x ∈ s, f x ≤ c) : (∑ x ∈ s, f x) ≤ n*c := by
  refine (sum_le_sum hc).trans ?_
  rw [sum_const,smul_eq_mul]
  exact Nat.mul_le_mul_right _ h

/-- A row is built by three arithmetic expressions. -/
structure Line (b : ℕ) (r : Row) where
  a : Calc b r.a
  b' : Calc b r.b
  c : Calc b r.c

namespace Line

variable {b c : ℕ} {r : Row}

def read (h : RowBound b r) : Line (b+1) r :=
  ⟨.read h.1,.read h.2.1,.read h.2.2⟩

def widen (v : Line b r) (h : b ≤ c) : Line c r :=
  ⟨v.a.widen h,v.b'.widen h,v.c.widen h⟩

def opposite (v : Line b r) : Line (b+1) (Model.opposite r) :=
  ⟨v.a.neg,v.b'.neg,v.c.neg⟩

def work (v : Line b r) := v.a.work + v.b'.work + v.c.work

theorem work_le (v : Line b r) : v.work ≤ 3 * slot b := by
  unfold work
  have := v.a.work_le
  have := v.b'.work_le
  have := v.c.work_le
  omega

theorem encoded (v : Line b r) : RowBound b r :=
  ⟨v.a.encoded,v.b'.encoded,v.c.encoded⟩

end Line

/-- A quadratic has six coefficients. -/
structure Quadratic (b : ℕ) (q : Quad) where
  xx : Calc b q.xx
  xy : Calc b q.xy
  yy : Calc b q.yy
  x : Calc b q.x
  y : Calc b q.y
  c : Calc b q.c

namespace Quadratic

variable {b : ℕ} {q : Quad}

def read (h : QuadBound b q) : Quadratic (b+1) q :=
  ⟨.read h.1,.read h.2.1,.read h.2.2.1,.read h.2.2.2.1,
    .read h.2.2.2.2.1,.read h.2.2.2.2.2⟩

def work (v : Quadratic b q) :=
  v.xx.work + v.xy.work + v.yy.work + v.x.work + v.y.work + v.c.work

theorem work_le (v : Quadratic b q) : v.work ≤ 6 * slot b := by
  unfold work
  have := v.xx.work_le
  have := v.xy.work_le
  have := v.yy.work_le
  have := v.x.work_le
  have := v.y.work_le
  have := v.c.work_le
  omega

end Quadratic

end Minlp.BudgetStar.Model.BitWork
