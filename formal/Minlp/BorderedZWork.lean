module

public import Minlp.RationalElimination
public import Mathlib.Combinatorics.SimpleGraph.LapMatrix

@[expose] public section

/-!
# Bit work of constructing a bordered Z-matrix decomposition

Given the private signs and support, the program `construct` uses one
elimination per private and core column. Every rational operation or copy,
including every partial sum, records the width of the largest operand.
The theorem `costed_assembly` bounds the sum of their schoolbook charges and
certifies the actual output blocks. The theorem `polynomial_assembly` derives
the bound directly from the input. The model uses fixed enumerations of finite
arrays, independently of Lean's implementation of those arrays. The final
example applies the algorithm to a complete bipartite private graph.
-/

noncomputable section
namespace Minlp.BorderedZ.Construction

open Matrix Finset RationalElimination

variable {I J V K : Type*} {L H : ℕ}

/-! ## Scalar computations and their polynomial bounds -/

def load (x : ℚ) : Run ℚ := ⟨x, [width x]⟩

def binary (op : Arithmetic) (x y : Run ℚ) : Run ℚ :=
  ⟨op.eval x.result y.result, x.trace ++ y.trace ++ [max (width x.result) (width y.result)]⟩

/-- The last charge of a binary step covers unreduced integer arithmetic,
Euclidean normalization and the two exact divisions. -/
theorem binary_schoolbook (op : Arithmetic) (x y : Run ℚ) :
    bitWork x.trace + bitWork y.trace + op.schoolbook x.result y.result ≤
      bitWork (binary op x y).trace := by
  simp only [binary, bitWork_append]
  apply Nat.add_le_add_left
  simpa [bitWork, charge] using op.schoolbook_le_charge x.result y.result

def times := binary .mul
def quotient := binary .div
def difference := binary .sub
def magnitude (x : Run ℚ) : Run ℚ := ⟨|x.result|, x.trace ++ [width x.result]⟩

def totalList (f : I → Run ℚ) : List I → Run ℚ
  | [] => load 0
  | i :: l => binary .add (totalList f l) (f i)

def total [Fintype I] (f : I → Run ℚ) := totalList f univ.toList

@[simp] theorem total_result [Fintype I] (f : I → Run ℚ) :
    (total f).result = ∑ i, (f i).result := by
  have eq (l : List I) : (totalList f l).result = (l.map fun i => (f i).result).sum := by
    induction l with
    | nil => rfl
    | cons i l ih =>
      simp only [totalList, binary, Arithmetic.eval, ih, List.map_cons, List.sum_cons, add_comm]
  rw [total, eq, sum_map_toList]

/-- A bound on both the result width and the work of obtaining it. -/
structure Limit where
  bits : ℕ
  work : ℕ

namespace Limit

def read (H : ℕ) : Limit := ⟨H, unitCost H⟩
def unary (p : Limit) : Limit := ⟨p.bits, p.work + unitCost p.bits⟩

/-- A product or quotient. -/
def product (p q : Limit) : Limit :=
  ⟨p.bits + q.bits, p.work + q.work + unitCost (p.bits + q.bits)⟩

/-- An addition or subtraction. -/
def plus (p q : Limit) : Limit := ⟨p.bits + q.bits + 1, (p.product q).work⟩

/-- Majorize the width of every partial sum by that for all terms. -/
def sum (p : Limit) (n : ℕ) : Limit :=
  ⟨n * (p.bits + 1), unitCost 0 + n * (p.work + unitCost (n * (p.bits + 1) + p.bits))⟩

/-- Bound either branch using only sums and products in the upper bound. -/
def either (p q : Limit) : Limit := ⟨p.bits + q.bits, p.work + q.work⟩

end Limit

def Within (x : Run ℚ) (p : Limit) := Small p.bits x.result ∧ bitWork x.trace ≤ p.work

namespace Within

variable {p q : Limit} {x y : Run ℚ}

theorem read {a : ℚ} (ha : Small H a) : Within (load a) (Limit.read H) := by
  refine ⟨ha, ?_⟩
  simpa [load, bitWork, Limit.read] using unitCost_mono (width_le ha)

theorem left (hx : Within x p) (q : Limit) : Within x (p.either q) :=
  ⟨hx.1.mono (Nat.le_add_right _ _), hx.2.trans (Nat.le_add_right _ _)⟩

theorem right (hy : Within y q) (p : Limit) : Within y (p.either q) :=
  ⟨hy.1.mono (Nat.le_add_left _ _), hy.2.trans (Nat.le_add_left _ _)⟩

theorem abs (hx : Within x p) : Within (magnitude x) p.unary := by
  refine ⟨?_, ?_⟩
  · rcases le_total 0 x.result with h|h
    · simpa [magnitude, Limit.unary, abs_of_nonneg h] using hx.1
    · simpa [magnitude, Limit.unary, abs_of_nonpos h] using hx.1.neg
  · simp only [magnitude, Limit.unary, bitWork_append]
    apply Nat.add_le_add hx.2
    simpa [bitWork] using unitCost_mono (width_le hx.1)

private theorem two (op : Arithmetic) (hx : Within x p) (hy : Within y q) :
    bitWork (binary op x y).trace ≤ (p.product q).work := by
  simp only [binary, bitWork_append, Limit.product]
  refine Nat.add_le_add (Nat.add_le_add hx.2 hy.2) ?_
  simp only [bitWork, List.map_singleton, List.sum_singleton]
  exact unitCost_mono (max_le ((width_le hx.1).trans (Nat.le_add_right _ _))
    ((width_le hy.1).trans (Nat.le_add_left _ _)))

theorem mul (hx : Within x p) (hy : Within y q) : Within (times x y) (p.product q) :=
  ⟨hx.1.mul hy.1, two _ hx hy⟩

theorem div (hx : Within x p) (hy : Within y q) : Within (quotient x y) (p.product q) :=
  ⟨hx.1.div hy.1, two _ hx hy⟩

theorem sub (hx : Within x p) (hy : Within y q) : Within (difference x y) (p.plus q) :=
  ⟨hx.1.sub hy.1, two _ hx hy⟩

theorem sum [Fintype I] {f : I → Run ℚ} (hf : ∀ i, Within (f i) p) :
    Within (total f) (p.sum (Fintype.card I)) := by
  have bound (l : List I) : Within (totalList f l) (p.sum l.length) := by
    induction l with
    | nil => simpa [Limit.sum, totalList, Limit.read] using read (Small.zero 0)
    | cons i l ih =>
      rw [totalList, List.length_cons]
      refine ⟨?_, (two _ ih (hf i)).trans ?_⟩
      · have h := ih.1.add (hf i).1
        simpa [binary, Arithmetic.eval, Limit.sum, Nat.succ_mul, add_assoc] using h
      · let a := l.length * (p.bits + 1) + p.bits
        let b := (l.length + 1) * (p.bits + 1) + p.bits
        have hm : unitCost a ≤ unitCost b :=
          unitCost_mono (Nat.add_le_add_right (Nat.mul_le_mul_right _ (Nat.le_succ _)) _)
        change unitCost 0 + l.length * (p.work + unitCost a) + p.work + unitCost a ≤
          unitCost 0 + (l.length + 1) * (p.work + unitCost b)
        rw [Nat.succ_mul, ← add_assoc]
        rw [add_assoc _ p.work]
        gcongr
  simpa [total] using bound (univ : Finset I).toList

end Within

/-! ## Scaling and cross-column solves -/

def array [Fintype I] {α : Type*} (f : I → Run α) : Run (I → α) :=
  ⟨fun i => (f i).result, visits fun i => (f i).trace⟩

def table [Fintype I] [Fintype J] (f : I → J → Run ℚ) : Run (Matrix I J ℚ) :=
  ⟨Matrix.of fun i j => (f i j).result, visits fun p : I × J => (f p.1 p.2).trace⟩

theorem array_cost [Fintype I] {α : Type*} {f : I → Run α}
    (hf : ∀ i, bitWork (f i).trace ≤ H) :
    bitWork (array f).trace ≤ Fintype.card I * H :=
  bitWork_visits_le hf

theorem table_cost [Fintype I] [Fintype J] {f : I → J → Run ℚ} {p : Limit}
    (hf : ∀ i j, Within (f i j) p) :
    bitWork (table f).trace ≤ (Fintype.card I * Fintype.card J) * p.work := by
  rw [← Fintype.card_prod]
  exact bitWork_visits_le fun ij => (hf ij.1 ij.2).2

def switchLimit (L : ℕ) : Limit :=
  (Limit.read L).product ((Limit.read 0).product (Limit.read 0))

def scaleLimit (n L : ℕ) : Limit :=
  ((Limit.read (solveBits (n+1) L)).unary.sum n).product (Limit.read 0)

def scaleWork (n L : ℕ) :=
  (n*n*(switchLimit L).work + n * work n L) + n * (scaleLimit n L).work

def dataBits (n L : ℕ) := (scaleLimit n L).bits + solveBits (n+1) L

variable [Fintype V]

def switchRun (A : Matrix V V ℚ) (s : V → ℚ) : Run (Matrix V V ℚ) :=
  table fun i j => times (load (A i j)) (times (load (s i)) (load (s j)))

variable [DecidableEq V]

def unitRuns (D : Matrix V V ℚ) :=
  array fun i : V => solveRun D (Pi.single i 1)

def combine (s : V → ℚ) (U : V → V → ℚ) (i : V) :=
  times (total fun j => magnitude (load (U j i))) (load (s i))

/-- One unit right-hand side per private coordinate. The returned vector
can be used without testing which of the two alternatives the solver took. -/
def scaleRun (A : Matrix V V ℚ) (s : V → ℚ) : Run (V → ℚ) :=
  let D := switchRun A s
  let U := unitRuns D.result
  (array (combine s U.result)).prepend (D.trace ++ U.trace)

def crossRun [Fintype K] (A : Matrix V V ℚ) (B : Matrix V K ℚ) : Run (Matrix V K ℚ) :=
  let X := array fun j => solveRun A (fun i => B i j)
  ⟨Matrix.of fun i j => X.result j i, X.trace⟩

variable {A : Matrix V V ℚ} {s : V → ℚ} {B : Matrix V K ℚ} {C : Matrix K K ℚ}
  {w : V → ℚ} {X : Matrix V K ℚ}

omit [DecidableEq V] in
/-- Taking absolute values preserves a nonnegative image under a PSD
Z-matrix. The form of the difference is both nonpositive and nonnegative. -/
private theorem abs_image (hA : A.PosSemidef) (hoff : ∀ i j, i ≠ j → A i j ≤ 0)
    {x : V → ℚ} (hx : 0 ≤ A *ᵥ x) : A *ᵥ |x| = A *ᵥ x := by
  have hcross : x ⬝ᵥ A *ᵥ x ≤ |x| ⬝ᵥ A *ᵥ x :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (le_abs_self _) (hx i)
  have habs : |x| ⬝ᵥ A *ᵥ |x| ≤ x ⬝ᵥ A *ᵥ x := by
    simp only [dotProduct, mulVec, Pi.abs_apply, Finset.mul_sum]
    refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    rw [mul_left_comm, mul_left_comm (x i)]
    by_cases hij : i = j
    · subst j
      simp [← sq]
    exact mul_le_mul_of_nonpos_left (by simpa [abs_mul] using le_abs_self (x i * x j))
      (hoff i j hij)
  apply sub_eq_zero.mp
  rw [← mulVec_sub, ← hA.dotProduct_mulVec_zero_iff]
  refine le_antisymm ?_ (hA.dotProduct_mulVec_nonneg _)
  rw [star_trivial, mulVec_sub, sub_dotProduct, dotProduct_sub, dotProduct_sub,
    hA.isHermitian.isSymm.dotProduct_mulVec_comm (x := x) (y := |x|)]
  linarith only [hcross, habs]

private theorem unit_spec (hA : A.PosSemidef) (i : V) :
    (unitRuns A).result i i ≠ 0 ∧ 0 ≤ A *ᵥ (unitRuns A).result i := by
  let x := solve A (Pi.single i 1)
  change x i ≠ 0 ∧ 0 ≤ A *ᵥ x
  rcases solve_spec A (Pi.single i 1) with h | ⟨h, hn⟩
  · change A *ᵥ x = Pi.single i 1 at h
    refine ⟨?_, ?_⟩
    · intro he
      have hz : A *ᵥ x = 0 := hA.dotProduct_mulVec_zero_iff.mp (by
        rw [star_trivial, h, dotProduct_single_one, he])
      simpa [h] using congrFun hz i
    · rw [h]
      intro j
      simp [Pi.single_apply]
      split <;> simp
  · rw [hA.isHermitian.isSymm.eq] at h
    rw [dotProduct_single_one] at hn
    exact ⟨hn, h.ge⟩

theorem scale_spec (hA : A.PosSemidef) (hs : ∀ i, s i = 1 ∨ s i = -1)
    (hoff : ∀ i j, i ≠ j → s i * s j * A i j ≤ 0) :
    let z := (scaleRun A s).result
    (∀ i, z i ≠ 0) ∧ (∀ i j, i ≠ j → A i j * (z i * z j) ≤ 0) ∧
      ∀ i, 0 ≤ (A *ᵥ z) i * z i := by
  let D := (switchRun A s).result
  have eq : D = diagonal s * A * diagonal s := by
    ext i j
    simp [D, switchRun, table, times, binary, Arithmetic.eval, load, mul_diagonal, diagonal_mul,
      mul_comm, mul_left_comm]
  have hd : D.PosSemidef := by simpa [eq] using hA.conjTranspose_mul_mul_same (diagonal s)
  have hz (i j : V) (hij : i ≠ j) : D i j ≤ 0 := by
    rw [eq, mul_diagonal, diagonal_mul]
    simpa [mul_assoc, mul_comm, mul_left_comm] using hoff i j hij
  let v := ∑ i, |(unitRuns D).result i|
  have hv (i : V) : 0 < v i := by
    unfold v
    rw [Finset.sum_apply]
    exact sum_pos' (fun j _ => abs_nonneg _)
      ⟨i, mem_univ _, abs_pos.mpr (unit_spec hd i).1⟩
  have hp : 0 ≤ D *ᵥ v := by
    unfold v
    rw [mulVec_sum]
    exact sum_nonneg fun i _ => by
      rw [abs_image hd hz (unit_spec hd i).2]
      exact (unit_spec hd i).2
  have he : (scaleRun A s).result = diagonal s *ᵥ v := by
    ext i
    change (combine s (unitRuns D).result i).result = _
    simp only [combine, times, binary, Arithmetic.eval, total_result, magnitude, load,
      mulVec_diagonal, v, Finset.sum_apply, Pi.abs_apply, mul_comm]
  dsimp only
  rw [he]
  refine ⟨fun i => ?_, fun i j hij => ?_, fun i => ?_⟩
  · rw [mulVec_diagonal]
    exact mul_ne_zero (by rcases hs i with hi|hi <;> simp [hi]) (hv i).ne'
  · rw [mulVec_diagonal, mulVec_diagonal,
      show A i j * (s i * v i * (s j * v j)) = (s i * s j * A i j) * (v i * v j) by ring]
    exact mul_nonpos_of_nonpos_of_nonneg (hoff i j hij) (mul_pos (hv i) (hv j)).le
  · have hi := hp i
    simp only [eq, ← mulVec_mulVec, Pi.zero_apply, mulVec_diagonal] at hi ⊢
    rw [← mul_assoc, mul_comm _ (s i)]
    exact mul_nonneg hi (hv i).le

theorem cross_spec [Fintype K] (hM : (fromBlocks A B Bᵀ C).PosSemidef) :
    A * (crossRun A B).result = B := by
  obtain ⟨Y, hy, _⟩ := schur hM
  ext i j
  have h : A *ᵥ (fun u => Y u j) = (fun u => B u j) :=
    funext fun u => congrArg (fun T => T u j) hy
  exact congrFun (solve_consistent A _ ⟨_, h⟩) i

theorem scale_bound (ha : ∀ i j, Small L (A i j)) (hs : ∀ i, s i = 1 ∨ s i = -1) :
    (∀ i, Small (dataBits (Fintype.card V) L) ((scaleRun A s).result i)) ∧
      bitWork (scaleRun A s).trace ≤ scaleWork (Fintype.card V) L := by
  let D := switchRun A s
  let U := unitRuns D.result
  have signs (i : V) : Small 0 (s i) := by
    rcases hs i with h|h
    · rw [h]
      exact Small.one 0
    · rw [h]
      exact (Small.one 0).neg
  have switched (i j : V) :
      Within (times (load (A i j)) (times (load (s i)) (load (s j)))) (switchLimit L) :=
    (Within.read (ha i j)).mul ((Within.read (signs i)).mul (Within.read (signs j)))
  have hd (i j : V) : Small L (D.result i j) := (switched i j).1
  have unit (i j : V) : Small L ((Pi.single i 1 : V → ℚ) j) := by
    rw [Pi.single_apply]
    split
    · exact Small.one _
    · exact Small.zero _
  have hu (j i : V) : Small (solveBits (Fintype.card V + 1) L) (U.result j i) :=
    solve_small hd (unit j) i
  have hv (i : V) : Within (combine s U.result i) (scaleLimit (Fintype.card V) L) :=
    (Within.sum (fun j => (Within.read (hu j i)).abs)).mul (Within.read (signs i))
  refine ⟨fun i => (hv i).1.mono (Nat.le_add_right _ _), ?_⟩
  change bitWork ((D.trace ++ U.trace) ++ (array (combine s U.result)).trace) ≤ _
  rw [bitWork_append, bitWork_append]
  refine Nat.add_le_add (Nat.add_le_add (table_cost switched) ?_) (array_cost fun i => (hv i).2)
  exact array_cost (f := fun i => solveRun D.result (Pi.single i 1)) fun i => cost_le hd (unit i)

theorem cross_bound [Fintype K] (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j)) :
    (∀ i j, Small (dataBits (Fintype.card V) L) ((crossRun A B).result i j)) ∧
      bitWork (crossRun A B).trace ≤ Fintype.card K * work (Fintype.card V) L := by
  refine ⟨fun i j => ?_, ?_⟩
  · exact (solve_small ha (fun u => hb u j) i).mono (Nat.le_add_left _ _)
  exact array_cost (f := fun j => solveRun A (fun i => B i j)) fun j => cost_le ha (fun i => hb i j)

/-! ## Evaluating the summands on the selected indices -/

def pairRun (A : Matrix V V ℚ) (w : V → ℚ) (e : V × V) (i j : V) :=
  let r (u : V) :=
    difference (load ((Pi.single e.1 (w e.2) : V → ℚ) u)) (load ((Pi.single e.2 (w e.1) : V → ℚ) u))
  let ω := quotient (difference (load 0) (load (A e.1 e.2))) (times (load (w e.1)) (load (w e.2)))
  times ω (times (r i) (r j))

def pairLimit (L H : ℕ) : Limit :=
  let r := (Limit.read H).plus (Limit.read H)
  let ω := ((Limit.read 0).plus (Limit.read L)).product ((Limit.read H).product (Limit.read H))
  ω.product (r.product r)

omit [Fintype V] in
theorem pair_result (A : Matrix V V ℚ) (w : V → ℚ) (e : V × V) (i j : V) :
    (pairRun A w e i j).result = pairTerm A w e i j := by
  simp only [pairRun, times, difference, quotient, binary, Arithmetic.eval, load, zero_sub,
    pairTerm, Matrix.smul_apply, smul_eq_mul, vecMulVec_apply, pairDirection, Pi.sub_apply]

omit [Fintype V] in
theorem pair_bound (ha : ∀ i j, Small L (A i j)) (hw : ∀ i, Small H (w i))
    (e : V × V) (i j : V) : Within (pairRun A w e i j) (pairLimit L H) := by
  have h (u v a : V) : Small H ((Pi.single a (w v) : V → ℚ) u) := by
    rw [Pi.single_apply]
    split
    · exact hw v
    · exact Small.zero _
  have r (u : V) := (Within.read (h u e.2 e.1)).sub (Within.read (h u e.1 e.2))
  exact (((Within.read (Small.zero 0)).sub (Within.read (ha e.1 e.2))).div
    ((Within.read (hw e.1)).mul (Within.read (hw e.2)))).mul ((r i).mul (r j))

def singletonRun (A : Matrix V V ℚ) (w : V → ℚ) (v i j : V) :=
  if i = j ∧ i = v then
    quotient (total fun u => times (load (A v u)) (load (w u))) (load (w v))
  else load 0

def singletonLimit (n L H : ℕ) : Limit :=
  let dot := ((Limit.read L).product (Limit.read H)).sum n
  (dot.product (Limit.read H)).either (Limit.read 0)

theorem singleton_result (A : Matrix V V ℚ) (w : V → ℚ) (v i j : V) :
    (singletonRun A w v i j).result = singletonTerm A w v i j := by
  by_cases hij : i = j
  · subst j
    by_cases hiv : i = v
    · subst i
      simp [singletonRun, quotient, times, binary, Arithmetic.eval, load, singletonTerm,
        mulVec, dotProduct]
    simp [singletonRun, hiv, singletonTerm, load]
  simp [singletonRun, hij, singletonTerm, load]

theorem singleton_bound (ha : ∀ i j, Small L (A i j)) (hw : ∀ i, Small H (w i))
    (v i j : V) : Within (singletonRun A w v i j) (singletonLimit (Fintype.card V) L H) := by
  unfold singletonRun
  split
  · exact ((Within.sum fun u => (Within.read (ha v u)).mul (Within.read (hw u))).div
      (Within.read (hw v))).left _
  exact (Within.read (Small.zero 0)).right _

def borderRun (X : Matrix V K ℚ) (T : V → V → Run ℚ) (i j : V ⊕ K) :=
  let U := fromCols (1 : Matrix V V ℚ) X
  total fun v => times (total fun u => times (load (U u i)) (T u v)) (load (U v j))

def borderLimit (n H : ℕ) (p : Limit) : Limit :=
  ((((Limit.read H).product p).sum n).product (Limit.read H)).sum n

theorem border_result {T : V → V → Run ℚ} {R : Matrix V V ℚ}
    (h : ∀ i j, (T i j).result = R i j) (X : Matrix V K ℚ) (i j : V ⊕ K) :
    (borderRun X T i j).result = borderTerm X R i j := by
  simp only [borderRun, total_result, times, binary, Arithmetic.eval, load, h, borderTerm,
    mul_apply, transpose_apply]

theorem border_bound (hx : ∀ i j, Small H (X i j)) {T : V → V → Run ℚ} {p : Limit}
    (ht : ∀ u v, Within (T u v) p) (i j : V ⊕ K) :
    Within (borderRun X T i j) (borderLimit (Fintype.card V) H p) := by
  have hu (u : V) (a : V ⊕ K) : Small H (fromCols (1 : Matrix V V ℚ) X u a) := by
    rcases a with a|a
    · rw [fromCols_apply_inl, Matrix.one_apply]
      split
      · exact Small.one _
      · exact Small.zero _
    exact hx _ _
  exact Within.sum fun v => (Within.sum fun u => (Within.read (hu u i)).mul (ht u v)).mul
    (Within.read (hu v j))

def coreRun (B : Matrix V K ℚ) (C : Matrix K K ℚ) (X : Matrix V K ℚ) :
    (V ⊕ K) → (V ⊕ K) → Run ℚ
  | .inr i, .inr j => difference (load (C i j)) (total fun u => times (load (B u i)) (load (X u j)))
  | _, _ => load 0

def coreLimit (n L H : ℕ) : Limit :=
  let dot := ((Limit.read L).product (Limit.read H)).sum n
  ((Limit.read L).plus dot).either (Limit.read 0)

omit [DecidableEq V] in
theorem core_result (B : Matrix V K ℚ) (C : Matrix K K ℚ) (X : Matrix V K ℚ) (i j : V ⊕ K) :
    (coreRun B C X i j).result = (fromBlocks 0 0 0 (C - Bᵀ * X)) i j := by
  rcases i with i|i <;> rcases j with j|j <;> try rfl
  simp only [coreRun, difference, binary, Arithmetic.eval, load, total_result, times,
    fromBlocks_apply₂₂, Matrix.sub_apply, mul_apply, transpose_apply]

omit [DecidableEq V] in
theorem core_bound (hb : ∀ i j, Small L (B i j)) (hc : ∀ i j, Small L (C i j))
    (hx : ∀ i j, Small H (X i j)) (i j : V ⊕ K) :
    Within (coreRun B C X i j) (coreLimit (Fintype.card V) L H) := by
  rcases i with i|i <;> rcases j with j|j <;> try exact (Within.read (Small.zero 0)).right _
  exact ((Within.read (hc i j)).sub
    (Within.sum fun u => (Within.read (hb u i)).mul (Within.read (hx u j)))).left _

def entry (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ)
    (w : V → ℚ) (X : Matrix V K ℚ) : Label E → (V ⊕ K) → (V ⊕ K) → Run ℚ
  | .inl (.inl e) => borderRun X (pairRun A w e.val)
  | .inl (.inr v) => borderRun X (singletonRun A w v)
  | .inr _ => coreRun B C X

def entryLimit (n L H : ℕ) : Limit :=
  let privatePart := (pairLimit L H).either (singletonLimit n L H)
  (borderLimit n H privatePart).either (coreLimit n L H)

theorem entry_result (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ)
    (w : V → ℚ) (X : Matrix V K ℚ) (b : Label E) (i j : V ⊕ K) :
    (entry E A B C w X b i j).result = terms E A B C w X b i j := by
  rcases b with ((e | v) | u)
  · exact border_result (pair_result A w e.val) X i j
  · exact border_result (singleton_result A w v) X i j
  · exact core_result B C X i j

theorem entry_bound (E : Finset (V × V))
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j)) (hc : ∀ i j, Small L (C i j))
    (hw : ∀ i, Small H (w i)) (hx : ∀ i j, Small H (X i j)) (b : Label E) (i j : V ⊕ K) :
    Within (entry E A B C w X b i j) (entryLimit (Fintype.card V) L H) := by
  rcases b with ((e | v) | u)
  · exact (border_bound hx (fun a d => (pair_bound ha hw e.val a d).left _) i j).left _
  · exact (border_bound hx (fun a d => (singleton_bound ha hw v a d).right _) i j).left _
  · exact (core_bound hb hc hx i j).right _

variable [Fintype K]

/-- Compute only the entries on the support of this block. -/
def blockRun (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ)
    (w : V → ℚ) (X : Matrix V K ℚ) (b : Label E) :=
  let idx : ↥(support E b) ⊕ K → V ⊕ K := Sum.map Subtype.val id
  table fun i j => entry E A B C w X b (idx i) (idx j)

def output (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ)
    (w : V → ℚ) (X : Matrix V K ℚ) :
    Run ((b : Label E) → Matrix (↥(support E b) ⊕ K) (↥(support E b) ⊕ K) ℚ) :=
  let Z := blockRun E A B C w X
  ⟨fun b => (Z b).result, visits fun b => (Z b).trace⟩

theorem output_result (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ)
    (w : V → ℚ) (X : Matrix V K ℚ) :
    (output E A B C w X).result = fun b => restrictBlock (support E b) (terms E A B C w X b) := by
  funext b
  ext i j
  exact entry_result E A B C w X b _ _

def outputWork (n k m L H : ℕ) :=
  (m+n+1) * ((k+2)^2 * (entryLimit n L H).work)

theorem output_cost (E : Finset (V × V))
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j)) (hc : ∀ i j, Small L (C i j))
    (hw : ∀ i, Small H (w i)) (hx : ∀ i j, Small H (X i j)) :
    bitWork (output E A B C w X).trace ≤
      outputWork (Fintype.card V) (Fintype.card K) E.card L H := by
  unfold outputWork
  rw [← block_count E]
  refine bitWork_visits_le (f := fun b => (blockRun E A B C w X b).trace) fun b => ?_
  let idx : ↥(support E b) ⊕ K → V ⊕ K := Sum.map Subtype.val id
  have h := table_cost (fun i j => entry_bound E ha hb hc hw hx b (idx i) (idx j))
  refine h.trans (Nat.mul_le_mul_right _ ?_)
  rw [← sq]
  exact Nat.pow_le_pow_left (block_order E b) 2

/-! ## The complete construction -/

/-- Reuse the computed scaling and cross-column solutions in all output entries. -/
def construct (E : Finset (V × V)) (s : V → ℚ)
    (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ) :=
  let v := scaleRun A s
  let Y := crossRun A B
  (output E A B C v.result Y.result).prepend (v.trace ++ Y.trace)

/-- An explicit polynomial in the private and core orders, the edge count,
and the maximum numerator or denominator exponent in the input. -/
def assemblyWork (n k m L : ℕ) :=
  (scaleWork n L + k * work n L) + outputWork n k m L (dataBits n L)

variable [DecidableEq K] {E : Finset (V × V)}

/-- The blocks actually computed are PSD, assemble to the input matrix,
and use polynomial bit work in the schoolbook rational arithmetic model.
The supplied signs and support are valid for this point. -/
theorem costed_assembly (hM : (fromBlocks A B Bᵀ C).PosSemidef)
    (hE : Pattern A E) (hs : ∀ i, s i = 1 ∨ s i = -1)
    (hoff : ∀ i j, i ≠ j → s i * s j * A i j ≤ 0)
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j)) (hc : ∀ i j, Small L (C i j)) :
    let n := Fintype.card V
    let r := construct E s A B C
    (∀ b, (r.result b).PosSemidef ∧
      ∀ i j, Small (entryBits n L (dataBits n L)) (r.result b i j)) ∧
    fromBlocks A B Bᵀ C = ∑ b, (selector (support E b))ᵀ * r.result b * selector (support E b) ∧
    bitWork r.trace ≤ assemblyWork n (Fintype.card K) E.card L := by
  have hA : A.PosSemidef := hM.submatrix Sum.inl
  obtain ⟨hw, ho, hn⟩ := scale_spec hA hs hoff
  obtain ⟨size, sw⟩ := scale_bound ha hs
  obtain ⟨hx, cx⟩ := cross_bound ha hb
  have spec := explicit_assembly hM hE ha hb hc size hw ho hn (cross_spec hM) hx
  simp only [construct, Run.prepend, bitWork_append, output_result]
  refine ⟨spec.1, spec.2, ?_⟩
  exact Nat.add_le_add (Nat.add_le_add sw cx) (output_cost E ha hb hc size hx)

/-! ## A bound in one input-size parameter -/

private theorem charge_mono {a b : ℕ} (h : a ≤ b) : unitCost a ≤ unitCost b := unitCost_mono h

attribute [local gcongr] charge_mono

private theorem larger {n k m N : ℕ} (hn : n ≤ N) (hk : k ≤ N) (hm : m ≤ N) :
    assemblyWork n k m N ≤ assemblyWork N N N N := by
  have hsolve : solveBits (n+1) N ≤ solveBits (N+1) N := by
    unfold solveBits detBits
    gcongr
  have hwork : work n N ≤ work N N := by
    dsimp only [work, operationBound]
    gcongr
  have hbits : dataBits n N ≤ dataBits N N := by
    dsimp only [dataBits, scaleLimit, Limit.product, Limit.sum, Limit.unary, Limit.read]
    gcongr
  have hscale : scaleWork n N ≤ scaleWork N N := by
    dsimp only [scaleWork, scaleLimit, Limit.product, Limit.sum, Limit.unary, Limit.read]
    gcongr
  have hout : (entryLimit n N (dataBits n N)).work ≤ (entryLimit N N (dataBits N N)).work := by
    dsimp only [entryLimit, borderLimit, coreLimit, pairLimit, singletonLimit, Limit.either,
      Limit.plus, Limit.product, Limit.sum, Limit.read]
    gcongr
  unfold assemblyWork outputWork
  gcongr

/-- Count the vertices, edges and one plus the width of every entry in
the explicit full matrix. This is bounded by a constant times the binary
length of a dense representation with the signs and edge list. -/
def inputSize (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ) :=
  Fintype.card V + Fintype.card K + E.card + 1 +
    ∑ p : (V ⊕ K) × (V ⊕ K), (width (fromBlocks A B Bᵀ C p.1 p.2) + 1)

/-- The size and work parameters can be obtained directly from the data.
The right side of the work bound uses only fixed powers, sums and products. -/
theorem polynomial_assembly (hM : (fromBlocks A B Bᵀ C).PosSemidef)
    (hE : Pattern A E) (hs : ∀ i, s i = 1 ∨ s i = -1)
    (hoff : ∀ i j, i ≠ j → s i * s j * A i j ≤ 0) :
    let N := inputSize E A B C
    let r := construct E s A B C
    (∀ b, (r.result b).PosSemidef) ∧
    fromBlocks A B Bᵀ C = ∑ b, (selector (support E b))ᵀ * r.result b * selector (support E b) ∧
    bitWork r.trace ≤ assemblyWork N N N N := by
  let N := inputSize E A B C
  have hsmall (i j : V ⊕ K) : Small N (fromBlocks A B Bᵀ C i j) := by
    apply width_iff.mp
    have h := single_le_sum
      (f := fun p : (V ⊕ K) × (V ⊕ K) => width (fromBlocks A B Bᵀ C p.1 p.2) + 1)
      (fun _ _ => Nat.zero_le _) (mem_univ (i,j))
    exact (Nat.le_succ _).trans (h.trans (Nat.le_add_left _ _))
  have ha (i j : V) : Small N (A i j) := hsmall (.inl i) (.inl j)
  have hb (i : V) (j : K) : Small N (B i j) := hsmall (.inl i) (.inr j)
  have hc (i j : K) : Small N (C i j) := hsmall (.inr i) (.inr j)
  obtain ⟨psd, eq, cost⟩ := costed_assembly hM hE hs hoff ha hb hc
  exact ⟨fun b => (psd b).1, eq, cost.trans (larger
    (by unfold N inputSize; omega) (by unfold N inputSize; omega) (by unfold N inputSize; omega))⟩

end Minlp.BorderedZ.Construction

namespace Minlp.BorderedZ

open Matrix Finset

variable {V : Type*} [Fintype V] [DecidableEq V] [Nonempty V]

/-- The rational Laplacian example works for any nonempty private graph,
including the complete bipartite graph. Its private off-diagonal pattern is
the given graph and the core and cross blocks have no zero entries. -/
theorem laplacian_example (G : SimpleGraph V) [DecidableRel G.Adj]
    (K : Type*) [Fintype K] [DecidableEq K] :
    let A := G.lapMatrix ℚ + 1
    let B : Matrix V K ℚ := Matrix.of fun _ _ => 1
    let C := Bᵀ * A⁻¹ * B + 1
    A.PosDef ∧ (∀ i j, i ≠ j → A i j = if G.Adj i j then -1 else 0) ∧
      A *ᵥ 1 = 1 ∧ A⁻¹ * B = B ∧ (∀ i j, 0 < C i j) ∧ C - Bᵀ * A⁻¹ * B = 1 ∧
      (fromBlocks A B Bᵀ C).PosSemidef := by
  let A := G.lapMatrix ℚ + 1
  let B : Matrix V K ℚ := Matrix.of fun _ _ => 1
  let C := Bᵀ * A⁻¹ * B + 1
  have ha : A.PosDef := PosDef.posSemidef_add (G.posSemidef_lapMatrix ℚ) PosDef.one
  let := ha.isUnit.invertible
  have fixed : A *ᵥ 1 = 1 := by
    rw [show A = G.lapMatrix ℚ + 1 from rfl, add_mulVec, G.lapMatrix_mulVec_one_eq_zero ℚ,
      one_mulVec, zero_add]
  have hB : A * B = B := by
    ext i j
    exact congrFun fixed i
  have hX : A⁻¹ * B = B := by
    calc
      A⁻¹ * B = A⁻¹ * (A * B) := by rw [hB]
      _ = B := by rw [← Matrix.mul_assoc, inv_mul_of_invertible, Matrix.one_mul]
  have hr : C - Bᵀ * A⁻¹ * B = 1 := add_sub_cancel_left _ _
  refine ⟨ha, fun i j hij => ?_, fixed, hX, fun i j => ?_, hr, ?_⟩
  · by_cases adj : G.Adj i j <;>
      simp [SimpleGraph.lapMatrix, SimpleGraph.degMatrix, hij, adj]
  · change 0 < C i j
    rw [show C = Bᵀ * A⁻¹ * B + 1 from rfl, Matrix.mul_assoc, hX]
    simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.transpose_apply, B, Matrix.of_apply,
      Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one, Matrix.one_apply]
    have pos : 0 < (Fintype.card V : ℚ) := by exact_mod_cast Fintype.card_pos
    split <;> linarith
  · change (fromBlocks A B Bᵀ C).PosSemidef
    have h := PosDef.fromBlocks₁₁ B C ha
    rw [conjTranspose_eq_transpose_of_trivial, hr] at h
    exact h.mpr PosSemidef.one

open scoped Classical in
/-- On the complete bipartite private graph, the actual algorithm uses
the claimed number and order of blocks. Store every edge left to right. -/
theorem bipartite_assembly (V K : Type*) [Fintype V] [DecidableEq V] [Nonempty V]
    [Fintype K] [DecidableEq K] :
    let m := Fintype.card V
    let G := completeBipartiteGraph V V
    let E : Finset ((V ⊕ V) × (V ⊕ V)) :=
      (univ : Finset (V × V)).image fun p => (Sum.inl p.1, Sum.inr p.2)
    let A := G.lapMatrix ℚ + 1
    let B : Matrix (V ⊕ V) K ℚ := Matrix.of fun _ _ => 1
    let C := Bᵀ * A⁻¹ * B + 1
    let Z := (Construction.construct E (fun _ => 1) A B C).result
    Fintype.card (Label E) = m^2 + 2*m + 1 ∧
      (∀ b, Fintype.card (↥(support E b) ⊕ K) ≤ Fintype.card K + 2 ∧ (Z b).PosSemidef) ∧
      fromBlocks A B Bᵀ C =
        ∑ b, (selector (K := K) (R := ℚ) (support E b))ᵀ * Z b *
          selector (K := K) (R := ℚ) (support E b) := by
  let G := completeBipartiteGraph V V
  let f (p : V × V) : (V ⊕ V) × (V ⊕ V) := (Sum.inl p.1, Sum.inr p.2)
  let E := univ.image f
  let A := G.lapMatrix ℚ + 1
  obtain ⟨_, off, _, _, _, _, psd⟩ := laplacian_example G K
  have hE : Pattern A E := by
    constructor
    · rintro (i|i) (j|j) <;> simp [E, f]
    · intro i j hij h₁ h₂
      unfold A
      rw [off i j hij, ite_eq_right]
      rcases i with i|i <;> rcases j with j|j <;>
        simp [G, E, f, completeBipartiteGraph_adj] at h₁ h₂ ⊢
  have sign (i j : V ⊕ V) (h : i ≠ j) : 1 * 1 * A i j ≤ 0 := by
    unfold A
    rw [off i j h]
    split <;> norm_num
  obtain ⟨hz, eq, _⟩ := Construction.polynomial_assembly psd hE
    (s := fun _ => 1) (fun _ => .inl rfl) sign
  refine ⟨?_, fun b => ⟨block_order E b, hz b⟩, eq⟩
  have inj : Function.Injective f := by
    rintro ⟨a,b⟩ ⟨c,d⟩ h
    simpa [f] using h
  change Fintype.card (Label E) = _
  rw [block_count, show E.card = _ from card_image_of_injective univ inj,
    card_univ, Fintype.card_prod, Fintype.card_sum, sq, two_mul]

end Minlp.BorderedZ
