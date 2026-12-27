module

public import Minlp.EnergyCoverMargins
public import Minlp.IntegerQuadratic

@[expose] public section

/-!
# Sparse quadratic changes and row margins

A diagonal term is a pair with equal indices. Repeated terms and either
order of the indices are allowed. This reuses the uncollected polynomial,
movement and degree bounds of `Minlp.IntegerQuadratic`.
-/

noncomputable section
namespace Minlp.EnergyCover
open Finset IntegerQuadratic

variable {I J : Type*} [Fintype I] [Fintype J] [DecidableEq I]

/-- Contribution of a monomial to the gradient at the center. -/
def partialAt (c : I → ℝ) : Term I → I → ℝ
  | .linear a i => fun k => if k = i then a else 0
  | .pair a i j => fun k =>
      (if k = i then a * c j else 0) + (if k = j then a * c i else 0)

def second (h : I → ℝ) : Term I → ℝ
  | .linear _ _ => 0
  | .pair a i j => a * (h i * h j)

def gradient (p : Row I J) (c : I → ℝ) (k : I) :=
  ∑ j, partialAt c (p.terms j) k

private theorem expand_term (c h : I → ℝ) (t : Term I) :
    Term.eval (c+h) t - Term.eval c t =
      (∑ k, partialAt c t k * h k) + second h t := by
  cases t <;> simp [Term.eval, partialAt, second, add_mul, ite_mul, sum_add_distrib] <;> ring

/-- The exact quadratic expansion for any displacement. -/
theorem expansion (p : Row I J) (c h : I → ℝ) :
    p.eval (c+h) - p.eval c =
      (∑ k, gradient p c k * h k) + ∑ j, second h (p.terms j) := by
  simp only [Row.eval, add_sub_add_left_eq_sub, ← sum_sub_distrib, expand_term,
    sum_add_distrib, gradient, sum_mul]
  rw [sum_comm]

def internalPair (S : Finset I) : Term I → Prop
  | .linear _ _ => False
  | .pair _ i j => i ∈ S ∧ j ∈ S

/-- After computing the gradient once, evaluating a move only needs
its support and the quadratic terms with both endpoints there. -/
theorem sparse_change (p : Row I J) (c h : I → ℝ) (S : Finset I)
    (hs : ∀ i ∉ S, h i = 0) [DecidablePred fun j => internalPair S (p.terms j)] :
    p.eval (c+h) - p.eval c =
      (∑ k ∈ S, gradient p c k * h k) +
        ∑ j with internalPair S (p.terms j), second h (p.terms j) := by
  rw [expansion]
  symm
  congr 1
  · exact sum_subset (subset_univ S) fun i _ hnot => by rw [hs _ hnot, mul_zero]
  apply sum_filter_of_ne
  intro j _ hne
  cases ht : p.terms j with
  | linear => simp [ht, second] at hne
  | pair a i k =>
    simp only [ht, second, mul_ne_zero_iff] at hne
    exact ⟨by_contra (fun hi => hne.2.1 (hs i hi)), by_contra (fun hk => hne.2.2 (hs k hk))⟩

private theorem degree_term (x : I → ℝ) (t : Term I) :
    (∑ k, |partialAt x t k * x k|) ≤ t.degree * |Term.eval x t| := by
  cases t with
  | linear a i => simp [partialAt, ite_mul, abs_ite, Term.degree, Term.eval]
  | pair a i j =>
    simp only [partialAt, add_mul, Term.degree, Term.eval]
    apply le_trans (sum_le_sum fun k _ => abs_add_le _ _)
    rw [sum_add_distrib]
    simp [ite_mul, abs_ite, mul_assoc, mul_comm |x j| |x i|, two_mul]

/-- The degree-weighted verifier scale controls even the sum of all
absolute gradient contributions after cancellation. -/
theorem gradient_bound (p : Row I J) (x : I → ℝ) :
    (∑ k, |gradient p x k * x k|) ≤ p.scale x := by
  unfold gradient Row.scale
  simp only [sum_mul]
  apply le_trans _ (le_max_right _ _)
  apply le_trans (sum_le_sum fun k _ => abs_sum_le_sum_abs _ _)
  rw [sum_comm]
  exact sum_le_sum fun j _ => degree_term x (p.terms j)

/-- The bound also allows the gradient and the verifier test to be
evaluated at a point within integrality tolerance of the integer point. -/
theorem verifier_margin (p : Row I J) (x y : I → ℝ) {ε : ℝ}
    (near : ∀ i, |y i - x i| ≤ ε)
    (accepted : p.eval y ≤ 0.000001 *
      max (max 1 |p.constant|) (∑ i, |gradient p y i * y i|)) :
    p.eval x ≤ 2 * (0.0001 * p.scale x + p.movement x ε) := by
  apply p.degree_allowance near (by norm_num) (by norm_num)
  have le : max (max 1 |p.constant|) (∑ i, |gradient p y i * y i|) ≤ p.scale y :=
    max_le (le_max_left _ _) (gradient_bound p y)
  refine accepted.trans (mul_le_mul (by norm_num) le ?_ (by norm_num))
  exact zero_le_one.trans ((le_max_left _ _).trans (le_max_left _ _))


/-! ## Separable upper bound on the row allowance -/

def fixedCharge (ε : ℝ) : Term I → ℝ
  | .linear a _ => |a| * ε
  | .pair a _ _ => |a| * ε^2

def squareCharge (τ : ℝ) : Term I → I → ℝ
  | .linear _ _ => fun _ => 0
  | .pair a i j => fun k =>
      (if k = i then τ * |a| else 0) + (if k = j then τ * |a| else 0)

def linearCharge (τ ε : ℝ) : Term I → I → ℝ
  | .linear a i => fun k => if k = i then τ * |a| else 0
  | .pair a i j => fun k =>
      (if k = i then ε * |a| else 0) + (if k = j then ε * |a| else 0)

private theorem term_charge {τ : ℝ} (ht : 0 ≤ τ) (ε : ℝ) (x : I → ℝ) (t : Term I) :
    τ * (t.degree * |Term.eval x t|) + Term.movement x ε t ≤
      fixedCharge ε t + ∑ k, growth (squareCharge τ t k) (linearCharge τ ε t k) (x k) := by
  cases t with
  | linear a i =>
    simp [Term.eval, Term.movement, Term.degree, fixedCharge, growth, squareCharge,
      linearCharge, ite_mul]
    exact le_of_eq (by ring)
  | pair a i j =>
    have h := mul_nonneg (mul_nonneg ht (abs_nonneg a)) (sq_nonneg (|x i| - |x j|))
    rw [sub_sq, sq_abs, sq_abs] at h
    simp [Term.eval, Term.movement, Term.degree, fixedCharge, growth, squareCharge,
      linearCharge, add_mul, ite_mul, sum_add_distrib]
    linarith only [h]

def baseMargin (p : Row I J) (τ ε : ℝ) :=
  2 * (τ * max 1 |p.constant| + ∑ j, fixedCharge ε (p.terms j))

def squareMargin (p : Row I J) (τ : ℝ) (i : I) :=
  2 * ∑ j, squareCharge τ (p.terms j) i

def linearMargin (p : Row I J) (τ ε : ℝ) (i : I) :=
  2 * ∑ j, linearCharge τ ε (p.terms j) i

omit [Fintype I] in
theorem margin_nonneg (p : Row I J) {τ ε : ℝ} (ht : 0 ≤ τ) (he : 0 ≤ ε) :
    0 ≤ baseMargin p τ ε ∧ (∀ i, 0 ≤ squareMargin p τ i) ∧
      (∀ i, 0 ≤ linearMargin p τ ε i) := by
  refine ⟨?_, fun i => ?_, fun i => ?_⟩
  · unfold baseMargin
    refine mul_nonneg (by norm_num) (add_nonneg (by positivity) (sum_nonneg fun j _ => ?_))
    cases p.terms j <;> simp only [fixedCharge] <;> positivity
  · unfold squareMargin
    refine mul_nonneg (by norm_num) (sum_nonneg fun j _ => ?_)
    cases p.terms j <;> simp only [squareCharge] <;> positivity
  · unfold linearMargin
    refine mul_nonneg (by norm_num) (sum_nonneg fun j _ => ?_)
    cases p.terms j <;> simp only [linearCharge] <;> positivity

/-- This separable upper bound also handles cross terms by charging
each endpoint a square. For a diagonal term that step is exact. -/
theorem margin_envelope (p : Row I J) {τ : ℝ} (ht : 0 ≤ τ) (ε : ℝ) (x : I → ℝ) :
    2 * (τ * p.scale x + p.movement x ε) ≤ baseMargin p τ ε +
      ∑ k, growth (squareMargin p τ k) (linearMargin p τ ε k) (x k) := by
  have h := sum_le_sum (s := univ) fun j _ => term_charge ht ε x (p.terms j)
  rw [sum_add_distrib, ← mul_sum, sum_add_distrib, sum_comm (s := univ) (t := univ)
    (f := fun (j : J) (k : I) => growth (squareCharge τ (p.terms j) k)
      (linearCharge τ ε (p.terms j) k) (x k))] at h
  have scale : p.scale x ≤ max 1 |p.constant| +
      ∑ j, (p.terms j).degree * |Term.eval x (p.terms j)| := by
    apply max_le
    · apply le_add_of_nonneg_right
      exact sum_nonneg fun j _ => by cases p.terms j <;> simp only [Term.degree] <;> positivity
    exact le_add_of_nonneg_left (by positivity)
  simp only [growth, sum_add_distrib, ← sum_mul] at h
  simp only [baseMargin, Row.movement, growth, squareMargin, linearMargin,
    mul_assoc, sum_add_distrib, ← mul_sum]
  linarith only [h, mul_le_mul_of_nonneg_left scale ht]

end Minlp.EnergyCover
