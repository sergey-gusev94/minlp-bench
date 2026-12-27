module

public import Minlp.RationalEliminationBits

@[expose] public section

/-!
# Exact elimination on an augmented table

Use the block A of the augmented table for pivot selection. Each
nonzero pivot updates the entire table, including the auxiliary columns
and rows. A zero residual in the b column gives a solution in the bottom
rows. A nonzero residual gives a left kernel obstruction in the top rows.
The lower left block gives right kernel vectors.

The program carries a trace of operand widths. Its sequential cost is the
sum of the schoolbook charges, including tests, initialization and output.
Each update writes a fresh dense array, visiting each cell once. Finite
index types represent array positions in a fixed enumeration. A different
order can change the particular solution. Indexing and loop control are
outside the arithmetic count.
-/

noncomputable section
namespace Minlp.RationalElimination

open Matrix Finset BorderedZ

/-- One entry per rational operation, comparison or copy. -/
structure Run (α : Type*) where
  result : α
  trace : List ℕ

def bitWork (trace : List ℕ) := (trace.map unitCost).sum

variable {I J V : Type*}

def Run.prepend (r : Run I) (before : List ℕ) : Run I :=
  ⟨r.result, before ++ r.trace⟩

/-- Evaluate every test and retain the first nonzero index. -/
def scanList (f : I → ℚ) : List I → Run (Option I)
  | [] => ⟨none, []⟩
  | i :: is =>
    let rest := scanList f is
    ⟨if f i = 0 then rest.result else some i, width (f i) :: rest.trace⟩

def scan [Fintype I] (f : I → ℚ) := scanList f univ.toList

private theorem scanList_spec (f : I → ℚ) (l : List I) :
    match (scanList f l).result with
    | none => ∀ i ∈ l, f i = 0
    | some i => f i ≠ 0 := by
  induction l with
  | nil => simp [scanList]
  | cons i is ih =>
    by_cases hi : f i = 0
    · simp only [scanList, hi, ↓reduceIte]
      cases h : (scanList f is).result <;> rw [h] at ih <;> simp_all
    · simp [scanList, hi]

theorem scan_none [Fintype I] {f : I → ℚ} (h : (scan f).result = none) (i : I) : f i = 0 := by
  have spec := scanList_spec f univ.toList
  unfold scan at h
  rw [h] at spec
  exact spec i (by simp)

theorem scan_some [Fintype I] {f : I → ℚ} {i : I} (h : (scan f).result = some i) : f i ≠ 0 := by
  have spec := scanList_spec f univ.toList
  unfold scan at h
  rw [h] at spec
  exact spec

def visits [Fintype I] (f : I → List ℕ) := univ.toList.flatMap f

theorem scan_length [Fintype I] (f : I → ℚ) :
    (scan f).trace.length = Fintype.card I := by
  have aux (l : List I) : (scanList f l).trace.length = l.length := by
    induction l with
    | nil => rfl
    | cons i l ih => simp only [scanList, List.length_cons, ih]
  simpa [scan] using aux univ.toList

theorem visits_length [Fintype I] {f : I → List ℕ} {k : ℕ}
    (h : ∀ i, (f i).length = k) : (visits f).length = Fintype.card I * k := by
  have aux (l : List I) : (l.flatMap f).length = l.length * k := by
    induction l with
    | nil => simp
    | cons i l ih =>
      rw [List.flatMap_cons, List.length_append, h, ih, List.length_cons, Nat.succ_mul,
        Nat.add_comm]
  simpa [visits] using aux univ.toList

theorem bitWork_append (s t : List ℕ) :
    bitWork (s ++ t) = bitWork s + bitWork t := by
  simp [bitWork]

theorem bitWork_visits [Fintype I] (f : I → List ℕ) :
    bitWork (visits f) = ∑ i, bitWork (f i) := by
  have visit (l : List I) : bitWork (l.flatMap f) = (l.map fun i => bitWork (f i)).sum := by
    induction l with
    | nil => rfl
    | cons i l ih => simp only [List.flatMap_cons, bitWork_append, ih, List.map_cons, List.sum_cons]
  rw [visits, visit, sum_map_toList]

theorem bitWork_visits_le [Fintype I] {f : I → List ℕ} {b : ℕ}
    (bound : ∀ i, bitWork (f i) ≤ b) : bitWork (visits f) ≤ Fintype.card I * b := by
  rw [bitWork_visits]
  simpa using sum_le_sum (s := univ) (fun i _ => bound i)

/-- One multiplication, one division and one subtraction. The two
intermediate rationals contribute their actual reduced widths. -/
def cell (a l r p : ℚ) : Run ℚ :=
  let t := l*r
  let q := t/p
  ⟨a-q, [max (width l) (width r), max (width t) (width p), max (width a) (width q)]⟩

/-- The three charges for one update pay for all integer operations
including normalization of both intermediate fractions and the result. -/
theorem cell_schoolbook (a l r p : ℚ) :
    Arithmetic.mul.schoolbook l r +
      (Arithmetic.div.schoolbook (l*r) p + Arithmetic.sub.schoolbook a (l*r/p)) ≤
        bitWork (cell a l r p).trace := by
  simp only [bitWork, cell, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
  exact Nat.add_le_add (Arithmetic.schoolbook_le_charge .mul l r) (Nat.add_le_add
    (Arithmetic.schoolbook_le_charge .div (l*r) p) (Arithmetic.schoolbook_le_charge .sub a (l*r/p)))

def update (M : Matrix I J ℚ) (i : I) (j : J) : Matrix I J ℚ :=
  Matrix.of fun u v => (cell (M u v) (M u j) (M i v) (M i j)).result

theorem update_apply (M : Matrix I J ℚ) (i u : I) (j v : J) :
    update M i j u v = M u v - M u j * M i v / M i j := rfl

def updateTrace [Fintype I] [Fintype J] (M : Matrix I J ℚ) (i : I) (j : J) :=
  visits (fun q : I × J => (cell (M q.1 q.2) (M q.1 j) (M i q.2) (M i j)).trace)

abbrev Table (V : Type*) := Matrix (V ⊕ V) (V ⊕ Option V) ℚ

def original (A : Matrix V V ℚ) (b : V → ℚ) [DecidableEq V] (i : V) :
    V ⊕ Option V → ℚ
  | .inl j => A i j
  | .inr none => b i
  | .inr (some j) => if i = j then 1 else 0

def initial [DecidableEq V] (A : Matrix V V ℚ) (b : V → ℚ) : Table V :=
  Matrix.of fun i j =>
    match i, j with
    | .inl u, c => original A b u c
    | .inr u, .inl v => if u = v then 1 else 0
    | .inr _, .inr _ => 0

def residual (M : Table V) (p : V × V) := M (.inl p.1) (.inl p.2)
def rhs (M : Table V) (i : V) := M (.inl i) (.inr none)
def left (M : Table V) (i k : V) := M (.inl i) (.inr (some k))
def bottom (M : Table V) (c : V ⊕ Option V) (i : V) := M (.inr i) c

variable [Fintype V]

/-- The recursion has enough fuel because each pivot clears an entire
previously nonzero row and keeps every cleared row zero. -/
def eliminate : ℕ → Table V → Run (Table V)
  | 0, M => ⟨M, []⟩
  | fuel+1, M =>
    let test := scan (residual M)
    match test.result with
    | none => ⟨M, test.trace⟩
    | some p =>
      let i := Sum.inl p.1
      let j := Sum.inl p.2
      (eliminate fuel (update M i j)).prepend (test.trace ++ updateTrace M i j)

def extract (M : Table V) : Run (V → ℚ) :=
  let test := scan (rhs M)
  let v := match test.result with
    | none => -bottom M (.inr none)
    | some i => left M i
  ⟨v, test.trace ++ visits (fun i => [width (v i)])⟩

def extractKernel (M : Table V) : Run (V → ℚ) :=
  let test := scan (fun p : V × V => bottom M (.inl p.2) p.1)
  let v := match test.result with
    | none => 0
    | some p => bottom M (.inl p.2)
  ⟨v, test.trace ++ visits (fun i => [width (v i)])⟩

variable [DecidableEq V]

def reduce (A : Matrix V V ℚ) (b : V → ℚ) : Run (Table V) :=
  let M := initial A b
  (eliminate (Fintype.card V) M).prepend
    (visits (fun p : (V ⊕ V) × (V ⊕ Option V) => [width (M p.1 p.2)]))

def solveRun (A : Matrix V V ℚ) (b : V → ℚ) : Run (V → ℚ) :=
  let r := reduce A b
  (extract r.result).prepend r.trace

def solve (A : Matrix V V ℚ) (b : V → ℚ) := (solveRun A b).result

def cost (A : Matrix V V ℚ) (b : V → ℚ) := bitWork (solveRun A b).trace

def kernelRun (A : Matrix V V ℚ) : Run (V → ℚ) :=
  let r := reduce A 0
  (extractKernel r.result).prepend r.trace

def kernel (A : Matrix V V ℚ) := (kernelRun A).result

def kernelCost (A : Matrix V V ℚ) := bitWork (kernelRun A).trace

/-- Upper bound on the rational operations including scans and copies.
The final scan has n entries for a solve and n² for a kernel search. -/
def operationBound (n : ℕ) :=
  let cells := (n+n)*(n+(n+1))
  cells + n*(n*n + 3*cells) + (n*n+n+n)

/-- All table entries have the size of a ratio of minors of order at
most n+1. A multiply followed by division triples this exponent. -/
def work (n L : ℕ) := operationBound n * unitCost (3 * solveBits (n+1) L)

theorem operationBound_eq (n : ℕ) : operationBound n = 13*n^3 + 11*n^2 + 4*n := by
  unfold operationBound
  ring

theorem work_eq (n L : ℕ) :
    work n L = (13*n^3 + 11*n^2 + 4*n) *
      (1000 * (6 * ((n+1)^2 + L*(n+1)^3) + 2)^3) := by
  have h : 3 * solveBits (n+1) L = 6 * ((n+1)^2 + L*(n+1)^3) := by
    unfold solveBits detBits
    ring
  rw [work, operationBound_eq, h, unitCost]

end Minlp.RationalElimination
