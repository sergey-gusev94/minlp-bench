module

public import Minlp.ProvenLocationAllocation
public import Minlp.NumericalSafety
public import Minlp.SafetyAffine
public import Minlp.SafetyHandlers
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul

@[expose] public section

/-!
# Arithmetic allowances for location-allocation rows

The two points in a verifier check are the stored point and the copy with
rounded integer coordinates. Both belong to the expanded box. Evaluation
trees preserve factor occurrences and allow signed terms and cancellation.
The derivative may be evaluated by a different, equivalent tree.
-/

noncomputable section
namespace Minlp.LocationAllocation

open Finset
open SafetyAffine (Rounded Direct)

variable {I : Type*} {u η : ℝ} {x y M ε : I → ℝ}

/-- A stored arithmetic expression, before collecting like terms. -/
inductive RowExpr (I : Type*) where
  | const (c : ℝ)
  | var (i : I)
  | neg (p : RowExpr I)
  | add (p q : RowExpr I)
  | mul (p q : RowExpr I)

namespace RowExpr

def eval : RowExpr I → (I → ℝ) → ℝ
  | const c, _ => c
  | var i, x => x i
  | neg p, x => -p.eval x
  | add p q, x => p.eval x + q.eval x
  | mul p q, x => p.eval x * q.eval x

/-- The unsigned expansion at the coordinate bounds, with duplicates. -/
def major : RowExpr I → (I → ℝ) → ℝ
  | const c, _ => |c|
  | var i, M => M i
  | neg p, M => p.major M
  | add p q, M => p.major M + q.major M
  | mul p q, M => p.major M * q.major M

/-- Each occurrence contributes its movement bound times the bounds of
the other factors in its monomial. Unmoved coordinates have zero charge. -/
def movement : RowExpr I → (I → ℝ) → (I → ℝ) → ℝ
  | const _, _, _ => 0
  | var i, _, ε => ε i
  | neg p, M, ε => p.movement M ε
  | add p q, M, ε => p.movement M ε + q.movement M ε
  | mul p q, M, ε => p.movement M ε * q.major M + p.major M * q.movement M ε

theorem eval_bound (p : RowExpr I) (hx : ∀ i, |x i| ≤ M i) : |p.eval x| ≤ p.major M := by
  induction p with
  | const c => exact le_rfl
  | var i => exact hx i
  | neg p ih => simpa only [eval, major, abs_neg] using ih
  | add p q ih iq => exact (abs_add_le ..).trans (add_le_add ih iq)
  | mul p q ih iq =>
    rw [eval, major, abs_mul]
    exact mul_le_mul ih iq (abs_nonneg _) ((abs_nonneg _).trans ih)

theorem major_nonneg (p : RowExpr I) (hm : ∀ i, 0 ≤ M i) : 0 ≤ p.major M :=
  (abs_nonneg _).trans (p.eval_bound (x := fun _ => 0) (by simpa using hm))

theorem movement_bound (p : RowExpr I) (hx : ∀ i, |x i| ≤ M i) (hy : ∀ i, |y i| ≤ M i)
    (hm : ∀ i, |x i - y i| ≤ ε i) : |p.eval x - p.eval y| ≤ p.movement M ε := by
  induction p with
  | const c => simp [eval, movement]
  | var i => exact hm i
  | neg p ih => simpa only [eval, movement, neg_sub_neg, abs_sub_comm] using ih
  | add p q ih iq =>
    rw [eval, eval, movement, add_sub_add_comm]
    exact (abs_add_le ..).trans (add_le_add ih iq)
  | mul p q ih iq =>
    rw [eval, eval, movement, show p.eval x * q.eval x - p.eval y * q.eval y =
      (p.eval x - p.eval y) * q.eval x + p.eval y * (q.eval x - q.eval y) by ring]
    refine (abs_add_le ..).trans ?_
    rw [abs_mul, abs_mul]
    exact add_le_add (mul_le_mul ih (q.eval_bound hx) (abs_nonneg _) ((abs_nonneg _).trans ih))
      (mul_le_mul (p.eval_bound hy) iq (abs_nonneg _) ((abs_nonneg _).trans (p.eval_bound hy)))

/-- Round only arithmetic operations. Exact intermediates satisfy the
same inequalities, so a fused operation is covered by this model. -/
inductive Computed (u η : ℝ) (x : I → ℝ) : RowExpr I → ℝ → Prop
  | const (c : ℝ) : Computed u η x (.const c) c
  | var (i : I) : Computed u η x (.var i) (x i)
  | neg {p a} (hp : Computed u η x p a) : Computed u η x (.neg p) (-a)
  | add {p q a b r} (hp : Computed u η x p a) (hq : Computed u η x q b)
      (op : Rounded u η (a + b) r) : Computed u η x (.add p q) r
  | mul {p q a b r} (hp : Computed u η x p a) (hq : Computed u η x q b)
      (op : Rounded u η (a * b) r) : Computed u η x (.mul p q) r

/-- Forward propagation of both relative and absolute operation errors. -/
def error : RowExpr I → (I → ℝ) → ℝ → ℝ → ℝ
  | const _, _, _, _ | var _, _, _, _ => 0
  | neg p, M, u, η => p.error M u η
  | add p q, M, u, η =>
    let e := p.error M u η
    let f := q.error M u η
    e + f + u * (p.major M + q.major M + e + f) + η
  | mul p q, M, u, η =>
    let e := p.error M u η
    let f := q.error M u η
    p.major M * f + q.major M * e + e * f +
      u * (p.major M + e) * (q.major M + f) + η

private theorem size {a b B e : ℝ} (h : |a - b| ≤ e) (hb : |b| ≤ B) : |a| ≤ B + e := by
  have ht := (abs_add_le b (a-b)).trans (add_le_add hb h)
  rwa [add_sub_cancel] at ht

private theorem product {a b s t A B e f r : ℝ}
    (hu : 0 ≤ u) (hs : |s| ≤ A) (ht : |t| ≤ B)
    (ha : |a - s| ≤ e) (hb : |b - t| ≤ f) (op : Rounded u η (a * b) r) :
    |r - s*t| ≤ A*f + B*e + e*f + u*(A+e)*(B+f) + η := by
  have h₁ := size ha hs
  have h₂ := size hb ht
  have h₃ : |a*b - s*t| ≤ A*f + (B+f)*e := by
    rw [show a*b - s*t = s*(b-t) + b*(a-s) by ring]
    refine (abs_add_le ..).trans ?_
    rw [abs_mul, abs_mul]
    exact add_le_add (mul_le_mul hs hb (abs_nonneg _) ((abs_nonneg _).trans hs))
      (mul_le_mul h₂ ha (abs_nonneg _) ((abs_nonneg _).trans h₂))
  have h₄ : |a*b| ≤ (A+e)*(B+f) := by
    rw [abs_mul]
    exact mul_le_mul h₁ h₂ (abs_nonneg _) ((abs_nonneg _).trans h₁)
  unfold Rounded at op
  linarith only [abs_sub_le r (a*b) (s*t), h₃, op, mul_le_mul_of_nonneg_left h₄ hu]

theorem computed_error {p : RowExpr I} {r : ℝ} (h : Computed u η x p r)
    (hu : 0 ≤ u) (hx : ∀ i, |x i| ≤ M i) : |r - p.eval x| ≤ p.error M u η := by
  induction h with
  | const c => simp [eval, error]
  | var i => simp [eval, error]
  | neg hp ih => simpa only [eval, error, neg_sub_neg, abs_sub_comm] using ih
  | @add p q a b r hp hq op ih iq =>
    have h₁ := (abs_add_le a b).trans <| add_le_add (size ih (p.eval_bound hx))
      (size iq (q.eval_bound hx))
    have h₂ : |a + b - (p.eval x + q.eval x)| ≤ p.error M u η + q.error M u η := by
      rw [add_sub_add_comm]
      exact (abs_add_le ..).trans (add_le_add ih iq)
    simp only [eval, error]
    unfold Rounded at op
    linarith only [abs_sub_le r (a+b) (p.eval x + q.eval x), h₂, op,
      mul_le_mul_of_nonneg_left h₁ hu]
  | @mul p q a b r hp hq op ih iq =>
    exact product hu (p.eval_bound hx) (q.eval_bound hx) ih iq op

/-- Structural degree bounds every monomial even before cancellation. -/
def degree : RowExpr I → ℕ
  | const _ => 0
  | var _ => 1
  | neg p => p.degree
  | add p q => max p.degree q.degree
  | mul p q => p.degree + q.degree

section Derivative

variable [DecidableEq I]

def diff : RowExpr I → I → RowExpr I
  | const _, _ => const 0
  | var i, j => const (if i = j then 1 else 0)
  | neg p, j => neg (p.diff j)
  | add p q, j => add (p.diff j) (q.diff j)
  | mul p q, j => add (mul (p.diff j) q) (mul p (q.diff j))

/-- The derivative tree computes the actual coordinate derivative. -/
theorem coordinate_derivative (p : RowExpr I) (x : I → ℝ) (j : I) :
    HasDerivAt (fun t : ℝ => p.eval (fun i => x i + if i = j then t else 0))
      ((p.diff j).eval x) 0 := by
  induction p with
  | const c => exact hasDerivAt_const _ _
  | var i =>
    by_cases h : i = j
    · simpa [eval, diff, h] using (hasDerivAt_id' (0 : ℝ)).const_add (x j)
    · simpa [eval, diff, h] using hasDerivAt_const (0 : ℝ) (x i)
  | neg p ih => exact ih.neg
  | add p q ih iq => exact ih.add iq
  | mul p q ih iq => simpa only [eval, diff, Pi.mul_def, ite_self, add_zero] using ih.mul iq

/-- At most one copy of a monomial is charged per occurrence of j.
No division by a coordinate or by a coordinate bound is needed. -/
theorem derivative_major (p : RowExpr I) (j : I) (hm : ∀ i, 0 ≤ M i) :
    (p.diff j).major M * M j ≤ p.degree * p.major M := by
  induction p with
  | const c => simp [diff, major, degree]
  | var i =>
    by_cases h : i = j
    · simp [diff, major, degree, h]
    · simp [diff, major, degree, h, hm i]
  | neg p ih => exact ih
  | add p q ih iq =>
    rw [diff, major, degree, major, add_mul, mul_add]
    exact add_le_add (ih.trans (mul_le_mul_of_nonneg_right
      (Nat.cast_le.mpr (le_max_left _ _)) (p.major_nonneg hm)))
      (iq.trans (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (le_max_right _ _)) (q.major_nonneg hm)))
  | mul p q ih iq =>
    simp only [diff, major, degree, Nat.cast_add]
    linarith only [mul_le_mul_of_nonneg_right ih (q.major_nonneg hm),
      mul_le_mul_of_nonneg_right iq (p.major_nonneg hm)]

/-- Derivatives of a stored expression of degree at most three. -/
theorem scaled_derivative (p : RowExpr I) (j : I) (hd : p.degree ≤ 3)
    (hy : ∀ i, |y i| ≤ M i) : |(p.diff j).eval y * y j| ≤ 3 * p.major M := by
  have nn (i) := (abs_nonneg _).trans (hy i)
  have h : (p.degree : ℝ) ≤ 3 := by exact_mod_cast hd
  rw [abs_mul]
  exact (mul_le_mul ((p.diff j).eval_bound hy) (hy j) (abs_nonneg _)
    ((abs_nonneg _).trans ((p.diff j).eval_bound hy))).trans <|
    (p.derivative_major j nn).trans <|
    mul_le_mul_of_nonneg_right h ((abs_nonneg _).trans (p.eval_bound hy))

/-- The evaluation tree for a scaled coordinate derivative includes its
final multiplication. In particular, the error can include underflow in
an intermediate that is later multiplied by a large coordinate. -/
def scaled (g : I → RowExpr I) (j : I) : RowExpr I := (g j).mul (.var j)

variable {p : RowExpr I} {g : I → RowExpr I} {s : Finset I} {r : I → ℝ} {A : ℝ}

/-- Sufficient majorant even when the unsigned row alone does not cover
the propagated errors of the derivatives. -/
def verifierMajor (p : RowExpr I) (s : Finset I) (g : I → RowExpr I) (M : I → ℝ)
    (u η : ℝ) : ℝ :=
  if h : s.Nonempty then max (p.major M)
    (s.sup' h fun j => (3*p.major M + (scaled g j).error M u η)/4)
  else p.major M

omit [DecidableEq I] in
theorem verifierMajor_le : p.verifierMajor s g M u η ≤ A ↔
    p.major M ≤ A ∧ ∀ j ∈ s, 3*p.major M + (scaled g j).error M u η ≤ 4*A := by
  unfold verifierMajor
  split
  · simp only [max_le_iff, sup'_le_iff, div_le_iff₀ (by norm_num : (0:ℝ) < 4),
      mul_comm A 4]
  · rename_i h
    simp [not_nonempty_iff_eq_empty.mp h]

omit [DecidableEq I] in
theorem verifierMajor_eq (he : ∀ j ∈ s, (scaled g j).error M u η ≤ p.major M) :
    p.verifierMajor s g M u η = p.major M := by
  apply le_antisymm
  · exact verifierMajor_le.mpr ⟨le_rfl, fun j hj => by linarith only [he j hj]⟩
  · exact (verifierMajor_le.mp (le_refl (p.verifierMajor s g M u η))).1

/-- The evaluation order for the derivative may be chosen independently
of the syntax of the row. Its exact value must be the indicated derivative. -/
theorem jacobian_bound (hu : 0 ≤ u) (hy : ∀ i, |y i| ≤ M i) (hd : p.degree ≤ 3)
    (hg : ∀ j ∈ s, (g j).eval y = (p.diff j).eval y)
    (hr : ∀ j ∈ s, Computed u η y (scaled g j) (r j))
    (ha : p.verifierMajor s g M u η ≤ A) : ∀ j ∈ s, |r j| ≤ 4*A := by
  intro j hj
  have e := computed_error (hr j hj) hu hy
  rw [scaled, eval, eval, hg j hj] at e
  exact (size e (p.scaled_derivative j hd hy)).trans ((verifierMajor_le.mp ha).2 j hj)

end Derivative

/-- Count relative factors along one expanded monomial. Both operands
contribute in a product but only the longer path matters at an addition. -/
def rounds : RowExpr I → ℕ
  | const _ | var _ => 0
  | neg p => p.rounds
  | add p q => max p.rounds q.rounds + 1
  | mul p q => p.rounds + q.rounds + 1

private theorem relative_growth (p : RowExpr I) (hu : 0 ≤ u) (hm : ∀ i, 0 ≤ M i) :
    0 ≤ p.major M + p.error M u 0 ∧
    p.major M + p.error M u 0 ≤ (1+u)^p.rounds * p.major M := by
  have one : 1 ≤ 1+u := le_add_of_nonneg_right hu
  induction p with
  | const c => simp [major, error, rounds, abs_nonneg]
  | var i => simp [major, error, rounds, hm i]
  | neg p ih => exact ih
  | add p q ih iq =>
    have hp := ih.2.trans (mul_le_mul_of_nonneg_right
      (pow_le_pow_right₀ one (le_max_left p.rounds q.rounds)) (p.major_nonneg hm))
    have hq := iq.2.trans (mul_le_mul_of_nonneg_right
      (pow_le_pow_right₀ one (le_max_right p.rounds q.rounds)) (q.major_nonneg hm))
    have h := mul_le_mul_of_nonneg_left (add_le_add hp hq) (zero_le_one.trans one)
    have h₀ := mul_nonneg (zero_le_one.trans one) (add_nonneg ih.1 iq.1)
    simp only [major, error, rounds, pow_succ]
    constructor <;> linarith only [h,h₀]
  | mul p q ih iq =>
    have h := mul_le_mul_of_nonneg_left (mul_le_mul ih.2 iq.2 iq.1 (ih.1.trans ih.2))
      (zero_le_one.trans one)
    have h₀ := mul_nonneg (zero_le_one.trans one) (mul_nonneg ih.1 iq.1)
    simp only [major, error, rounds, pow_succ, pow_add]
    constructor <;> linarith only [h,h₀]

/-- For purely relative errors the charge is at most one third of the
unsigned expression when the product of count and unit roundoff is at
most one quarter. -/
theorem relative_error (p : RowExpr I) (hu : 0 ≤ u) (hm : ∀ i, 0 ≤ M i)
    (hq : p.rounds * u ≤ 1/4) : 3 * p.error M u 0 ≤ p.major M := by
  have grow (n : ℕ) : PartitionDP.Evaluation u n 1 ((1+u)^n) := by
    induction n with
    | zero =>
      have h : (1:ℝ) ∈ Set.Icc (0:ℝ) 1 := ⟨zero_le_one,le_rfl⟩
      simpa using (PartitionDP.Evaluation.product (u := u) h h)
    | succ n ih =>
      refine ih.round (by positivity) ?_
      rw [pow_succ', ← mul_assoc]
      exact mul_le_of_le_one_left (by positivity) (by nlinarith [sq_nonneg u])
  obtain ⟨_, hpos, hrate⟩ := (grow p.rounds).error hu hq
  have h : 3 * (1+u)^p.rounds ≤ 4 := by
    linarith only [hrate, mul_le_mul_of_nonneg_right hq hpos]
  linarith only [(p.relative_growth hu hm).2, mul_le_mul_of_nonneg_right h (p.major_nonneg hm)]

/-- With relative rounding alone, the product-rule derivative tree and
the same quarter-budget test justify the uninflated unsigned expansion. -/
theorem cubic_majorant [DecidableEq I] (p : RowExpr I) (s : Finset I)
    (hu : 0 ≤ u) (hm : ∀ i, 0 ≤ M i) (hd : p.degree ≤ 3)
    (hq : ∀ j ∈ s, (scaled p.diff j).rounds * u ≤ 1/4) :
    p.verifierMajor s p.diff M u 0 = p.major M := by
  apply verifierMajor_eq
  intro j hj
  have h := (scaled p.diff j).relative_error hu hm (hq j hj)
  have hd' : (p.degree : ℝ) ≤ 3 := by exact_mod_cast hd
  have h₁ : (scaled p.diff j).major M ≤ 3*p.major M :=
    (p.derivative_major j hm).trans (mul_le_mul_of_nonneg_right hd' (p.major_nonneg hm))
  linarith only [h, h₁]

end RowExpr

section Comparisons

/-- Additional absolute allowance for rounding the threshold and the
subtraction before an absolute comparison. -/
def comparisonError (u η t : ℝ) := (2*u*t + 2*η)/(1-u)

theorem absolute_comparison {d v t T a : ℝ} (hu : 0 ≤ u) (hs : u < 1) (hη : 0 ≤ η)
    (ht : 0 ≤ t) (hT : t ≤ T) (sub : Rounded u η d v) (threshold : Rounded u η t a)
    (check : v ≤ a) : d ≤ T + comparisonError u η T := by
  have hpos := ht.trans hT
  rcases le_total d 0 with hd | hd
  · exact hd.trans (add_nonneg hpos (div_nonneg (by positivity) (sub_nonneg.mpr hs.le)))
  unfold Rounded at sub threshold
  rw [abs_of_nonneg hd] at sub
  rw [abs_of_nonneg ht] at threshold
  rw [comparisonError, ← sub_le_iff_le_add', le_div_iff₀ (sub_pos.mpr hs)]
  linarith only [(abs_le.mp sub).1, (abs_le.mp threshold).2, check, hT,
    mul_le_mul_of_nonneg_left hT hu]

/-- For a rounded subtraction against a stored absolute threshold only
the subtraction needs an error charge. -/
theorem absolute_threshold {d v a : ℝ} (hs : u < 1) (hη : 0 ≤ η) (ha : 0 ≤ a)
    (sub : Rounded u η d v) (check : v ≤ a) : d ≤ (a+η)/(1-u) := by
  rcases le_total d 0 with hd | hd
  · exact hd.trans (div_nonneg (add_nonneg ha hη) (sub_nonneg.mpr hs.le))
  unfold Rounded at sub
  rw [abs_of_nonneg hd] at sub
  rw [le_div_iff₀ (sub_pos.mpr hs)]
  linarith only [(abs_le.mp sub).1, check]

end Comparisons

section Verifier

/-- The side scale includes the reported, possibly rounded products.
A constant row has no derivative terms. -/
def verifierScale (s : Finset I) (b : ℝ) (r : I → ℝ) :=
  if h : s.Nonempty then max (max 1 |b|) (s.sup' h fun j => |r j|) else max 1 |b|

variable [DecidableEq I] {p : RowExpr I} {s : Finset I} {g : I → RowExpr I}
  {r : I → ℝ} {b A val violation rate threshold : ℝ}

/-- Discopt checks the rounded copy. The second inequality transfers
the check back to the stored point, paying for each binary occurrence.
The first is useful for simplex rows checked directly at the rounded copy. -/
theorem verifier_residual (hu : 0 ≤ u) (hs : u < 1) (hη : 0 ≤ η)
    (hx : ∀ i, |x i| ≤ M i) (hy : ∀ i, |y i| ≤ M i) (hm : ∀ i, |x i - y i| ≤ ε i)
    (hd : p.degree ≤ 3) (hg : ∀ j ∈ s, (g j).eval y = (p.diff j).eval y)
    (hr : ∀ j ∈ s, RowExpr.Computed u η y (RowExpr.scaled g j) (r j))
    (ha : p.verifierMajor s g M u η ≤ A) (hv : RowExpr.Computed u η y p val)
    (hsub : Rounded u η (val-b) violation)
    (hpos : 0 ≤ rate) (hload : Rounded u η 0.000001 rate)
    (ht : Rounded u η (rate * verifierScale s b r) threshold)
    (accept : violation ≤ threshold) :
    let S := max (max 1 |b|) (4*A)
    let t := 0.000001 * S
    let f := (u*0.000001 + η) * S
    let E := p.error M u η + f + comparisonError u η (t+f)
    p.eval y - b ≤ t + E ∧ p.eval x - b ≤ max (t + p.movement M ε) 0.0001 + E := by
  intro S t f E
  have hJ := RowExpr.jacobian_bound hu hy hd hg hr ha
  have hscale : 1 ≤ verifierScale s b r ∧ verifierScale s b r ≤ max (max 1 |b|) (4*A) := by
    unfold verifierScale
    split
    · exact ⟨(le_max_left _ _).trans (le_max_left _ _), max_le_max le_rfl (sup'_le _ _ hJ)⟩
    · exact ⟨le_max_left _ _, le_max_left _ _⟩
  have hs₀ := zero_le_one.trans hscale.1
  have hrate : rate * verifierScale s b r ≤ t + f := by
    unfold Rounded at hload
    rw [abs_of_nonneg (by norm_num : (0:ℝ) ≤ 0.000001)] at hload
    unfold t f
    rw [← add_mul]
    exact mul_le_mul (by linarith only [(abs_le.mp hload).2]) hscale.2 hs₀ (by positivity)
  have ht' := absolute_comparison hu hs hη (mul_nonneg hpos hs₀) hrate hsub ht accept
  have hy' : p.eval y - b ≤ t + E := by
    unfold E
    linarith only [ht', (abs_le.mp (RowExpr.computed_error hv hu hy)).1]
  refine ⟨hy', ?_⟩
  linarith only [hy', (abs_le.mp (p.movement_bound hx hy hm)).2,
    le_max_left (t + p.movement M ε) (0.0001 : ℝ)]

end Verifier

section WorkingRows

variable {τ f b E : ℝ} {fl : ℝ → ℝ}

/-- The effective tolerance of the ordinary relative comparison applies
also to a variable bound where the activity has no evaluation error. -/
theorem relative_residual {a : ℝ} (hu : 0 ≤ u) (he : 0 ≤ η)
    (ht : 0 ≤ τ) (hs : τ < 1)
    (budget : f + (2*u + η) + u * (2 + (2*u + η)) + η ≤ τ)
    (sub : Rounded u η (a-b) (fl (a-b))) :
    let q := fl (a-b) / max (max 1 |b|) |a|
    Rounded u η q (fl q) → fl q ≤ f → a-b ≤ τ * max 1 |b| / (1-τ) := by
  intro q div accept
  exact PatternSafety.relative_upper ht hs
    (SafetyHandlers.compared_of_rounding hu he budget sub div accept).effective

/-- Common charge for at most q rounded operations on signed terms
whose absolute values sum to at most B. -/
def sumError (q : ℕ) (u η B : ℝ) := (q*u/(1-q*u))*B + 2*q*η

/-- The ordinary relative affine-row test, including rounding of the
activity, subtraction and division. Negating both sides covers a lower row. -/
theorem affine_residual [DecidableEq I] {s : Finset I} {a : I → ℝ} {B S val : ℝ}
    (hu : 0 ≤ u) (he : 0 ≤ η) (hx : ∀ i ∈ s, |x i| ≤ M i)
    (hB : ∑ i ∈ s, |a i| * M i ≤ B) (hS : |b| ≤ S)
    (ev : Direct u η (fun i => a i * x i) s val)
    (count : ((2*s.card : ℕ) : ℝ)*u < 1/2)
    (herr : sumError (2*s.card) u η B ≤ E)
    (ht : 0 ≤ τ) (hs : τ < 1)
    (budget : f + (2*u + η) + u * (2 + (2*u + η)) + η ≤ τ)
    (sub : Rounded u η (val-b) (fl (val-b))) :
    let q := fl (val-b) / max (max 1 |b|) |val|
    Rounded u η q (fl q) → fl q ≤ f →
    (∑ i ∈ s, a i * x i) - b ≤ τ/(1-τ)*max (max 1 S) (B+E) + E := by
  intro q div accept
  have hM : ∑ i ∈ s, |a i * x i| ≤ B := by
    simp_rw [abs_mul]
    exact (sum_le_sum (s := s) fun i hi =>
      mul_le_mul_of_nonneg_left (hx i hi) (abs_nonneg (a i))).trans hB
  obtain ⟨k,hk,eval⟩ := ev.operations
  have hval := (eval.error hu he hM (by omega) count).trans herr
  have side := relative_residual hu he ht hs budget sub div accept
  have hscale := (max_le_max le_rfl hS : max 1 |b| ≤ max 1 S).trans (le_max_left _ (B+E))
  have h := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hscale ht)
    (sub_nonneg.mpr hs.le)
  rw [div_mul_eq_mul_div]
  linarith only [side, h, (abs_le.mp hval).1]

/-- A rounded nonlinear violation is checked against the configured
absolute tolerance. -/
theorem nonlinear_residual {p : RowExpr I} {val v : ℝ}
    (hu : 0 ≤ u) (hs : u < 1) (he : 0 ≤ η) (hf : 0 ≤ f)
    (hx : ∀ i, |x i| ≤ M i) (ev : RowExpr.Computed u η x p val)
    (sub : Rounded u η (val-b) v) (accept : v ≤ f)
    (ht : (f+η)/(1-u) ≤ τ) (herr : p.error M u η ≤ E) :
    p.eval x - b ≤ τ + E := by
  have h := NumericalSafety.absolute_allowance
    ((RowExpr.computed_error ev hu hx).trans herr)
    ((absolute_threshold hs he hf sub accept).trans ht)
  linarith only [h]

/-- Pull back a working lower row by its scale and the residual of the
substitution. Identity copies need neither extra factor nor extra charge. -/
theorem pullback_residual {original working scale residual ρ : ℝ}
    (map : original = scale * working + residual) (pos : 0 < scale)
    (err : -ρ ≤ residual) (check : -E ≤ working) :
    -(scale*E + ρ) ≤ original := by
  linarith only [map, err, mul_le_mul_of_nonneg_left check pos.le]

end WorkingRows

section Boxes

/-- For the variable-bound test with stored thresholds a and d, rounding
the product, sum and violation changes both the additive and relative
parts. The outer maximum also includes the tree's absolute tolerance. -/
theorem verifier_bound {a d b z product tol v : ℝ}
    (hu : 0 ≤ u) (hs : u < 1) (he : 0 ≤ η) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (mul : Rounded u η (d*|b|) product) (add : Rounded u η (a+product) tol)
    (sub : Rounded u η (z-b) v) (accept : v ≤ tol) :
    z-b ≤ max (((1+u)*(a+η)+2*η)/(1-u) + ((1+u)^2*d/(1-u))*|b|) 0.0001 := by
  unfold Rounded at mul add
  have hn : 0 ≤ d*|b| := mul_nonneg hd (abs_nonneg _)
  rw [abs_of_nonneg hn] at mul
  have hprod : |product| ≤ d*|b| + (u*(d*|b|)+η) := by
    have h := (abs_add_le (d*|b|) (product - d*|b|)).trans
      (add_le_add (le_refl _) mul)
    rwa [add_sub_cancel, abs_of_nonneg hn] at h
  have hsum : |a+product| ≤ a + (d*|b| + (u*(d*|b|)+η)) := by
    simpa only [abs_of_nonneg ha] using (abs_add_le a product).trans
      (add_le_add (le_refl _) hprod)
  let T := (1+u)*(a+η) + (1+u)^2*d*|b| + η
  have htol : tol ≤ T := by
    unfold T
    linarith only [(abs_le.mp add).2, (abs_le.mp mul).2, mul_le_mul_of_nonneg_left hsum hu]
  have hT : 0 ≤ T := by unfold T; positivity
  apply le_max_of_le_left
  refine (absolute_threshold hs he hT sub (accept.trans htol)).trans_eq ?_
  unfold T
  ring

/-- Each endpoint of the expanded interval controls one sign of the
variable. This holds for the unrounded values and the verifier copy. -/
theorem expanded_box {z l b L U : ℝ} (lower : l-z ≤ L) (upper : z-b ≤ U) :
    |z| ≤ max |l-L| |b+U| := by
  rw [abs_le]
  constructor
  · linarith only [lower, neg_le_abs (l-L), le_max_left |l-L| |b+U|]
  · linarith only [upper, le_abs_self (b+U), le_max_right |l-L| |b+U|]

/-- A small bound violation and an integrality check force rounding
of a binary variable into its declared domain. -/
theorem binary_range {z L U e : ℝ} {k : ℤ}
    (lower : -L ≤ z) (upper : z ≤ 1+U) (near : |z - (k:ℝ)| ≤ e)
    (hl : L+e < 1) (hu : U+e < 1) : k = 0 ∨ k = 1 := by
  have h₁ : (-1:ℝ) < k := by linarith only [lower, (abs_le.mp near).2, hl]
  have h₂ : (k:ℝ) < 2 := by linarith only [upper, (abs_le.mp near).1, hu]
  have h₃ : -1 < k := by exact_mod_cast h₁
  have h₄ : k < 2 := by exact_mod_cast h₂
  omega

end Boxes

section Customer

variable {C F D J R : Type*}

/-- In Discopt the simplex is checked on the rounded copy. There is
no additional factor of K in its margin. -/
theorem verifier_assignment [Fintype F] [DecidableEq F]
    {b : C → F → ℝ} {k : C → F → ℤ} {e : ℝ} {t : C → ℝ}
    (hn : ∀ c i, 0 ≤ k c i) (hb : ∀ c i, |b c i - (k c i : ℝ)| ≤ e)
    (hs : ∀ c, |(∑ i, (k c i : ℝ)) - 1| ≤ t c) (ht : ∀ c, t c < 1) :
    ∃ f : C → F, ∀ c i, |b c i - assign f c i| ≤ e := by
  obtain ⟨f,hf⟩ := rounded_allocations (b := fun c i => (k c i : ℝ))
    (ε := 0) hn (by simp) hs (by simpa using ht)
  refine ⟨f, fun c i => ?_⟩
  have eq := sub_eq_zero.mp (abs_nonpos_iff.mp (hf c i))
  simpa only [← eq] using hb c i

/-- The farthest corner realizes the distance constant, including
degenerate intervals. -/
theorem distance_maximum [Fintype D] {a L U : D → ℝ}
    (ha : ∀ d, a d ∈ Set.Icc (L d) (U d)) :
    IsGreatest {t | ∃ y : D → ℝ, (∀ d, y d ∈ Set.Icc (L d) (U d)) ∧ distance a y = t}
      (∑ d, max (a d - L d) (U d - a d)) := by
  constructor
  · let y := fun d => if a d - L d ≤ U d - a d then U d else L d
    refine ⟨y, fun d => ?_, sum_congr rfl fun d _ => ?_⟩
    · have hlu := (ha d).1.trans (ha d).2
      unfold y
      split <;> exact Set.mem_Icc.mpr (by constructor <;> first | exact hlu | exact le_rfl)
    · unfold y
      split
      · rename_i h
        exact (abs_of_nonneg (sub_nonneg.mpr (ha d).2)).trans (max_eq_right h).symm
      · rename_i h
        rw [abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr (ha d).1), max_eq_left (le_of_not_ge h)]
  · rintro t ⟨y,hy,rfl⟩
    refine sum_le_sum fun d _ => abs_le.mpr ⟨?_, ?_⟩
    · linarith only [(hy d).1, le_max_left (a d-L d) (U d-a d)]
    · linarith only [(hy d).2, le_max_right (a d-L d) (U d-a d)]

open Minlp.FiniteLog

variable [Fintype J] [Fintype R] [Nonempty R]

/-- Sum and max weights use the same argument, with one row in the
sum case and a constant lower row among the max rows. The upper bound
at the all-one pattern is independent of the stored upper bound. -/
theorem effective_weights {κ ρ : R → ℝ} {A : R → J → ℝ} {x z δ : J → ℝ}
    {γ w e upper : ℝ} (hg : 0 ≤ γ) (ha : ∀ r j, 0 ≤ A r j)
    (hz : (0 : J → ℝ) ≤ z) (hz' : z ≤ 1) (hm : ∀ j, |x j - z j| ≤ δ j)
    (hr : ∀ r, κ r + value (A r) x ≤ w + ρ r) (hu : w ≤ upper)
    (he : ∀ r, ρ r + ∑ j, A r j * δ j ≤ e)
    (margin : 0 ≤ γ * weight κ A 0 - γ*e) :
    γ * weight κ A 0 ≤ γ * weight κ A z ∧
    γ * weight κ A z ≤ γ * weight κ A 1 ∧
    γ * weight κ A z - γ*e ≤ γ*w ∧ 0 ≤ γ*w ∧ γ*w ≤ γ*upper := by
  have hlo := mul_le_mul_of_nonneg_left (weight_mono κ ha hz) hg
  have hwt : γ * weight κ A z - γ*e ≤ γ*w := by
    rw [← mul_sub]
    apply mul_le_mul_of_nonneg_left _ hg
    refine weight_allowance hm hr fun r => ?_
    simpa only [abs_of_nonneg (ha r _)] using he r
  exact ⟨hlo, mul_le_mul_of_nonneg_left (weight_mono κ ha hz') hg, hwt,
    margin.trans ((sub_le_sub_right hlo _).trans hwt), mul_le_mul_of_nonneg_left hu hg⟩

/-- The optional split floor can charge only the negative parts of the
selectors. In the max case the constant lower row alone suffices, by
taking all coefficients zero. -/
theorem unrounded_base {α z β : J → ℝ} {γ κ w ρ : ℝ} (hg : 0 ≤ γ)
    (ha : ∀ j, 0 ≤ α j) (hz : ∀ j, -β j ≤ z j)
    (hr : κ + value α z ≤ w + ρ) :
    γ*κ - γ*(ρ + ∑ j, α j * β j) ≤ γ*w := by
  have h := sum_le_sum (s := univ) fun j _ => mul_le_mul_of_nonneg_left (hz j) (ha j)
  simp only [mul_neg, sum_neg_distrib] at h
  rw [← mul_sub]
  apply mul_le_mul_of_nonneg_left _ hg
  unfold value at hr
  linarith only [hr,h]

end Customer

/-- A signed objective sum evaluated in any binary tree. The floor may
already be rounded down, and both charges may already be rounded up. -/
theorem paid_objective [Fintype I] [DecidableEq I] {v V : I → ℝ}
    {floor lower charge up objUp published computed : ℝ}
    (paid : floor - charge ≤ ∑ i, v i) (hl : lower ≤ floor) (hc : charge ≤ up)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hv : ∀ i, |v i| ≤ V i)
    (eval : Direct u η v univ computed) (count : ((2*Fintype.card I : ℕ) : ℝ)*u < 1/2)
    (herr : sumError (2*Fintype.card I) u η (∑ i, V i) ≤ objUp)
    (down : published ≤ lower - up - objUp) : published ≤ computed := by
  obtain ⟨k,hk,h⟩ := eval.operations
  rw [card_univ] at hk
  have hv' := sum_le_sum (s := univ) fun i _ => hv i
  have hobj := (h.error hu he hv' (by omega) count).trans herr
  linarith only [paid, hl, hc, down, (abs_le.mp hobj).1]

end Minlp.LocationAllocation
