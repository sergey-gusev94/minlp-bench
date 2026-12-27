module

public import Minlp.IntegerEnergy

@[expose] public section

/-!
# A sparse computation of the graph-square bound

One pass subtracts edge weights from the two endpoint entries of the
diagonal. A second pass evaluates each remainder at the two integers
bracketing its vertex. The counts refer to coordinate updates and
quadratic evaluations, with indexed access to the coefficient arrays.
For the bounded-domain method, a separate calculation bounds changes
of an uncollected quadratic under coordinate displacements.
-/

noncomputable section
namespace Minlp.IntegerEnergy
open Finset

variable {V E : Type*}

namespace Row

variable [DecidableEq V] (q : Row V E)

def debit (i : V) (w : ℝ) (d : (V → ℝ) × ℕ) : (V → ℝ) × ℕ :=
  (Function.update d.1 i (d.1 i - w), d.2 + 1)

private theorem debit_at (i j : V) (w : ℝ) (d : (V → ℝ) × ℕ) :
    (debit i w d).1 j = d.1 j - if j = i then w else 0 := by
  by_cases h : j = i <;> simp [debit, h]

/-- The update count includes two subtractions even for coincident endpoints. -/
def subtractEdges : List E → (V → ℝ) × ℕ
  | [] => (q.a, 0)
  | e :: es =>
    let w := q.weight e
    debit (q.right e) w (debit (q.left e) w (subtractEdges es))

private theorem subtractEdges_eq (es : List E) :
    (q.subtractEdges es).1 = (fun i => q.a i -
      ((es.map fun e => if i = q.left e then q.weight e else 0).sum +
       (es.map fun e => if i = q.right e then q.weight e else 0).sum)) ∧
    (q.subtractEdges es).2 = 2 * es.length := by
  induction es with
  | nil => simp [subtractEdges]
  | cons e es ih =>
    constructor
    · funext i
      simp only [subtractEdges, debit_at, ih.1, List.map_cons, List.sum_cons]
      ring
    · simp only [subtractEdges, debit, ih.2, List.length_cons]
      omega

theorem sparse_residual [Fintype E] :
    q.subtractEdges univ.toList = (q.residual, 2 * Fintype.card E) := by
  obtain ⟨h,hc⟩ := q.subtractEdges_eq univ.toList
  apply Prod.ext
  · simpa only [sum_map_toList, funext_iff, residual, incident] using h
  · simpa using hc

/-- The second component counts calls to quadratic evaluation. -/
def sumMinima (r : V → ℝ) : List V → ℝ × ℕ
  | [] => (0,0)
  | i :: is =>
    let p : Quadratic ℝ := ⟨r i, q.b i, 0⟩
    let f : ℝ := ⌊p.vertex⌋
    let tail := sumMinima r is
    (min (p.eval f) (p.eval (f+1)) + tail.1, tail.2 + 2)

private theorem sumMinima_eq [Fintype E] (ha : ∀ i, Eligible (q.term i)) (is : List V) :
    q.sumMinima q.residual is =
      ((is.map fun i => integerMin (q.term i)).sum, 2 * is.length) := by
  induction is with
  | nil => simp [sumMinima]
  | cons i is ih =>
    rw [sumMinima, List.map_cons, List.sum_cons, integer_min_eq _ (ha i)]
    simp only [term, ih, List.length_cons, mul_add, mul_one]

/-- Value, number of endpoint subtractions and number of evaluations. -/
def scan [Fintype V] [Fintype E] : ℝ × ℕ × ℕ :=
  let s := q.subtractEdges univ.toList
  let t := q.sumMinima s.1 univ.toList
  (q.c + t.1, s.2, t.2)

theorem scan_exact [Fintype V] [Fintype E] (ha : ∀ i, Eligible (q.term i)) :
    q.scan = (q.lower, 2 * Fintype.card E, 2 * Fintype.card V) := by
  simp only [scan, q.sparse_residual, q.sumMinima_eq ha, sum_map_toList,
    length_toList, card_univ, lower]

end Row

/-- Terms may be repeated, so cancellation need not reduce the allowance. -/
inductive Shape (V : Type*)
  | constant
  | linear (i : V)
  | product (i j : V)

namespace Shape

def eval (x : V → ℝ) : Shape V → ℝ
  | constant => 1
  | linear i => x i
  | product i j => x i * x j

/-- Sum of magnitudes of the coordinate contributions to the row scale.
A square contributes twice. The constant covers the side. -/
def scale (x : V → ℝ) : Shape V → ℝ
  | constant => 1
  | linear i => |x i|
  | product i j => 2 * |x i * x j|

def allowance (x : V → ℝ) (δ τ : ℝ) : Shape V → ℝ
  | constant => τ
  | linear i => τ * |x i| + δ
  | product i j => τ * (x i ^ 2 + x j ^ 2) + δ * (|x i| + |x j|) + δ ^ 2

variable {δ τ : ℝ} {x y : V → ℝ}

private theorem product_move (hδ : 0 ≤ δ) (hx : ∀ i, |y i - x i| ≤ δ) (i j : V) :
    |y i * y j - x i * x j| ≤ δ * (|x i| + |x j|) + δ ^ 2 := by
  rw [show y i * y j - x i * x j =
    (y j - x j) * x i + (y i - x i) * x j + (y i - x i) * (y j - x j) by ring,
    mul_add, sq]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans ?_) ?_)
  · rw [abs_mul, abs_mul]
    exact add_le_add (mul_le_mul_of_nonneg_right (hx j) (abs_nonneg _))
      (mul_le_mul_of_nonneg_right (hx i) (abs_nonneg _))
  · rw [abs_mul]
    exact mul_le_mul (hx i) (hx j) (abs_nonneg _) hδ

/-- The allowance before doubling covers a move from x to y, plus
a relative tolerance evaluated at x. -/
theorem allowance_bound (hδ : 0 ≤ δ) (hτ : 0 ≤ τ)
    (hx : ∀ i, |y i - x i| ≤ δ) (t : Shape V) :
    |eval y t - eval x t| + τ * scale x t ≤ allowance x δ τ t := by
  cases t with
  | constant => simp [eval, scale, allowance]
  | linear i => simp only [eval, scale, allowance]; linarith only [hx i]
  | product i j =>
    have hs : 2 * |x i * x j| ≤ x i ^ 2 + x j ^ 2 := by
      rw [abs_mul]
      have h := sq_nonneg (|x i| - |x j|)
      rw [sub_sq, sq_abs, sq_abs] at h
      linarith
    simp only [eval, scale, allowance]
    linarith only [product_move hδ hx i j, mul_le_mul_of_nonneg_left hs hτ]

/-- If the tolerance is evaluated at the moved point, only the
displacement part of the bound needs the factor 1 + 2τ. -/
theorem moved_allowance (hδ : 0 ≤ δ) (hτ : 0 ≤ τ)
    (hx : ∀ i, |y i - x i| ≤ δ) (t : Shape V) :
    |eval y t - eval x t| + τ * scale y t ≤ (1+2*τ) * allowance x δ τ t := by
  have h : scale y t - scale x t ≤ 2 * |eval y t - eval x t| := by
    cases t with
    | constant => simp [eval, scale]
    | linear i =>
      simp only [eval, scale]
      linarith only [abs_sub_abs_le_abs_sub (y i) (x i), abs_nonneg (y i - x i)]
    | product i j =>
      simp only [eval, scale]
      linarith only [abs_sub_abs_le_abs_sub (y i * y j) (x i * x j)]
  have hn : 0 ≤ scale x t := by cases t <;> simp only [scale] <;> positivity
  have hbase := allowance_bound hδ hτ hx t
  have hm := (le_add_of_nonneg_right (mul_nonneg hτ hn)).trans hbase
  linarith only [hbase, mul_le_mul_of_nonneg_left h hτ, mul_le_mul_of_nonneg_left hm hτ]

/-- The undoubled margin, with an absolute tolerance α, a relative
tolerance τ and coefficient majorants γ, in exact arithmetic. -/
theorem row_margin [Fintype E] (t : E → Shape V) (c γ : E → ℝ)
    (hc : ∀ k, |c k| ≤ γ k) (α : ℝ) (hδ : 0 ≤ δ) (hτ : 0 ≤ τ)
    (hx : ∀ i, |y i - x i| ≤ δ) :
    |(∑ k, c k * eval y (t k)) - ∑ k, c k * eval x (t k)| +
      (α + τ * (1 + ∑ k, γ k * scale x (t k))) ≤
      α + τ + ∑ k, γ k * allowance x δ τ (t k) := by
  rw [← sum_sub_distrib, mul_add, mul_one, mul_sum]
  have hp (k : E) := (abs_nonneg _).trans (hc k)
  have hb : (∑ k, |c k * eval y (t k) - c k * eval x (t k)|) +
      (∑ k, τ * (γ k * scale x (t k))) ≤ ∑ k, γ k * allowance x δ τ (t k) := by
    rw [← sum_add_distrib]
    apply sum_le_sum
    intro k _
    rw [← mul_sub, abs_mul]
    linarith only [mul_le_mul_of_nonneg_right (hc k) (abs_nonneg (eval y (t k) - eval x (t k))),
      mul_le_mul_of_nonneg_left (allowance_bound hδ hτ hx (t k)) (hp k)]
  linarith only [hb, abs_sum_le_sum_abs (fun k => c k * eval y (t k) - c k * eval x (t k)) univ]

/-- A linear absolute-value charge can use a box bound or this
quadratic majorant when a finite endpoint is unavailable. -/
theorem absolute_majorant (u : ℝ) : |u| ≤ (u^2+1)/2 := by
  have h := sq_nonneg (|u| - 1)
  rw [sub_sq, sq_abs] at h
  linarith

end Shape
end Minlp.IntegerEnergy
