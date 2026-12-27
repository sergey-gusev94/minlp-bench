module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.Ring.Pow
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Rounding charges for a quadratic objective

See the native-error lemma in `report/topics/integer-quadratic/details.tex`.
An evaluation has two majorants. The first follows the absolute sizes of
expanded terms. The second also bounds products in which some factors are
replaced by absolute errors. The statement concerns an evaluator that
admits the given charge accounting. It does not inspect a machine tape.
-/

noncomputable section
namespace Minlp.IntegerQuadratic

/-- `Evaluation u η k x y A R` relates an exact value `x` to a computed
value `y`. The charge count is a maximum across sums (pad with zero
charges) and adds across products. A single operation may consume several
relative charges, including the eight allowed for a library power.
At an absolute error insertion the majorant R is at least one, or the error
itself must carry the same scaling as R. -/
inductive Evaluation (u η : ℝ) : ℕ → ℝ → ℝ → ℝ → ℝ → Prop where
  | input {x A R} (size : |x| ≤ A) (major : A ≤ R) : Evaluation u η 0 x x A R
  | neg {k x y A R} : Evaluation u η k x y A R → Evaluation u η k (-x) (-y) A R
  | add {k x y z w A B R S} :
      Evaluation u η k x y A R → Evaluation u η k z w B S →
      Evaluation u η k (x+z) (y+w) (A+B) (R+S)
  | mul {k l x y z w A B R S} :
      Evaluation u η k x y A R → Evaluation u η l z w B S →
      Evaluation u η (k+l) (x*z) (y*w) (A*B) (R*S)
  | charge {k x y A R δ ζ} (r : ℕ) (pos : 0 < r)
      (prev : Evaluation u η k x y A R)
      (rel : |δ| ≤ r * u) (absolute : |ζ| ≤ 4*η*R) :
      Evaluation u η (k+r) x (y*(1+δ)+ζ) A R

namespace Evaluation

variable {u η x y A R : ℝ} {k : ℕ}

private def err (p q : ℝ) (n : ℕ) (a b : ℝ) :=
  (p^n - 1)*a + (q^n - p^n)*b

/-- Cross terms of two perturbed factors are charged to the larger
majorants. This also counts products of absolute errors. -/
private theorem product_error {p q x z y w B S : ℝ} {l : ℕ}
    (hp : 0 ≤ p) (hpq : p ≤ q)
    (hx : |x| ≤ A) (hz : |z| ≤ B) (ha : A ≤ R) (hb : B ≤ S)
    (ex : |y-x| ≤ err p q k A R) (ez : |w-z| ≤ err p q l B S) :
    |y*w-x*z| ≤ err p q (k+l) (A*B) (R*S) := by
  have hR := (abs_nonneg x).trans (hx.trans ha)
  have hS := (abs_nonneg z).trans (hz.trans hb)
  have hw : |w| ≤ B + err p q l B S := by
    simpa only [add_sub_cancel] using
      (abs_add_le z (w-z)).trans (add_le_add hz ez)
  calc
    _ = |(y-x)*w + x*(w-z)| := by ring_nf
    _ ≤ |(y-x)*w| + |x*(w-z)| := abs_add_le _ _
    _ ≤ err p q k A R * (B + err p q l B S) + A * err p q l B S := by
      rw [abs_mul, abs_mul]
      exact add_le_add (mul_le_mul ex hw (abs_nonneg _) ((abs_nonneg _).trans ex))
        (mul_le_mul hx ez (abs_nonneg _) ((abs_nonneg _).trans hx))
    _ ≤ _ := by
      have h₁ := mul_nonneg
        (mul_nonneg (pow_nonneg hp k) (sub_nonneg.mpr (pow_le_pow_left₀ hp hpq l)))
        (mul_nonneg (sub_nonneg.mpr ha) hS)
      have h₂ := mul_nonneg
        (mul_nonneg (pow_nonneg hp l) (sub_nonneg.mpr (pow_le_pow_left₀ hp hpq k)))
        (mul_nonneg hR (sub_nonneg.mpr hb))
      unfold err
      rw [pow_add, pow_add]
      linarith only [h₁, h₂]

private theorem invariant (ev : Evaluation u η k x y A R) (hu : 0 ≤ u) (he : 0 ≤ η) :
    |x| ≤ A ∧ A ≤ R ∧ |y-x| ≤ err (1+u) (1+u+4*η) k A R := by
  have hp : 0 ≤ 1+u := by positivity
  have hpq : 1+u ≤ 1+u+4*η := by linarith
  induction ev with
  | input size major => exact ⟨size, major, by simp [err]⟩
  | neg _ ih =>
    obtain ⟨hx, ha, ex⟩ := ih
    exact ⟨by rwa [abs_neg], ha, by rw [← neg_sub_neg, neg_neg, neg_neg, abs_sub_comm]; exact ex⟩
  | @add n x y z w a b r s _ _ ix iz =>
    obtain ⟨hx, ha, ex⟩ := ix
    obtain ⟨hz, hb, ez⟩ := iz
    refine ⟨(abs_add_le _ _).trans (add_le_add hx hz), add_le_add ha hb, ?_⟩
    rw [show y+w-(x+z) = y-x+(w-z) by ring]
    refine ((abs_add_le _ _).trans (add_le_add ex ez)).trans_eq ?_
    unfold err
    ring
  | mul _ _ ix iz =>
    obtain ⟨hx, ha, ex⟩ := ix
    obtain ⟨hz, hb, ez⟩ := iz
    exact ⟨by rw [abs_mul]; exact mul_le_mul hx hz (abs_nonneg _) ((abs_nonneg _).trans hx),
      mul_le_mul ha hb ((abs_nonneg _).trans hz) ((abs_nonneg _).trans (hx.trans ha)),
      product_error hp hpq hx hz ha hb ex ez⟩
  | @charge n x y a b δ ζ r pos _ rel absolute ih =>
    obtain ⟨hx, ha, ex⟩ := ih
    have hb := (abs_nonneg x).trans (hx.trans ha)
    have hd : |δ| ≤ (1+u)^r - 1 := by
      linarith only [rel, one_add_mul_le_pow (by linarith : -2 ≤ u) r]
    have h₁ : |1+δ| ≤ (1+u)^r := by
      have h := abs_add_le (1:ℝ) δ
      rw [abs_one] at h
      linarith only [hd, h]
    have h₂ : 4*η ≤ (1+u+4*η)^r - (1+u)^r := by
      obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero pos.ne'
      rw [pow_succ, pow_succ]
      have hq := one_le_pow₀ (by linarith : 1 ≤ 1+u+4*η) (n := m)
      linarith only [mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hp hpq m) hp,
        mul_le_mul_of_nonneg_right hq (by positivity : 0 ≤ 4*η)]
    have h₃ : 4*η ≤ (1+u+4*η)^n * ((1+u+4*η)^r - (1+u)^r) :=
      h₂.trans (le_mul_of_one_le_left (by linarith only [h₂, he])
        (one_le_pow₀ (by linarith)))
    refine ⟨hx, ha, ?_⟩
    rw [show y*(1+δ)+ζ-x = (y-x)*(1+δ)+x*δ+ζ by ring]
    refine ((abs_add_le _ _).trans (add_le_add (abs_add_le _ _) absolute)).trans ?_
    rw [abs_mul, abs_mul]
    have h₄ := mul_le_mul ex h₁ (abs_nonneg _) ((abs_nonneg _).trans ex)
    have h₅ := mul_le_mul hx hd (abs_nonneg _) ((abs_nonneg _).trans hx)
    refine (add_le_add (add_le_add h₄ h₅) (mul_le_mul_of_nonneg_right h₃ hb)).trans_eq ?_
    unfold err
    rw [pow_add, pow_add]
    ring

private theorem growth (h : 0 ≤ u) (n : ℕ) : (1 - n*u)*(1+u)^n ≤ 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ, pow_succ, mul_comm ((1+u)^n), ← mul_assoc]
    have aux : (1 - (n+1 : ℝ)*u)*(1+u) ≤ 1 - n*u := by
      linarith only [mul_nonneg (by positivity : 0 ≤ (n:ℝ)+1) (sq_nonneg u)]
    exact (mul_le_mul_of_nonneg_right aux (by positivity)).trans ih

/-- Absolute and relative contributions to the error remain separate.
The bound also covers multiplication of perturbed subexpressions, including
two occurrences of the same factor in a square. -/
theorem native_error (ev : Evaluation u η k x y A R) (he : 0 ≤ η)
    (small : 4*η ≤ u) (budget : (k:ℝ)*u < 1/2) :
    |y - x| ≤ k / (1 - k*u) * (u*A + 256*η*R) := by
  have hu : 0 ≤ u := by linarith
  obtain ⟨hx, ha, ex⟩ := ev.invariant hu he
  have hA := (abs_nonneg x).trans hx
  have hR := hA.trans ha
  have hd : 0 < 1 - k*u := by linarith
  have h₁ : (1-k*u)*((1+u)^k-1) ≤ k*u := by linarith only [growth hu k]
  have h₂ : (1+4*η)^k - 1 ≤ 8*k*η := by
    have hk := mul_le_mul_of_nonneg_left small (Nat.cast_nonneg k)
    have hs : 0 ≤ (1+4*η)^k - 1 := sub_nonneg.mpr (one_le_pow₀ (by linarith))
    have hhalf : 1/2 ≤ 1 - k*(4*η) := by linarith only [hk, budget]
    linarith only [mul_le_mul_of_nonneg_right hhalf hs, growth (by positivity : 0 ≤ 4*η) k]
  have h₃ : (1-k*u)*((1+u+4*η)^k - (1+u)^k) ≤ 8*k*η := by
    have hpow : (1+u+4*η)^k ≤ (1+u)^k*(1+4*η)^k := by
      rw [← mul_pow]
      exact pow_le_pow_left₀ (by positivity) (by linarith only [mul_nonneg hu he]) k
    have hdif : (1+u+4*η)^k - (1+u)^k ≤ (1+u)^k * (8*k*η) := by
      linarith only [hpow, mul_le_mul_of_nonneg_left h₂ (by positivity : 0 ≤ (1+u)^k)]
    refine (mul_le_mul_of_nonneg_left hdif hd.le).trans ?_
    rw [← mul_assoc]
    exact mul_le_of_le_one_left (by positivity) (growth hu k)
  rw [div_mul_eq_mul_div, le_div_iff₀ hd]
  refine (mul_le_mul_of_nonneg_right ex hd.le).trans ?_
  unfold err
  linarith only [mul_le_mul_of_nonneg_right h₁ hA, mul_le_mul_of_nonneg_right h₃ hR,
    show 0 ≤ (k:ℝ)*η*R by positivity]

end Evaluation
end Minlp.IntegerQuadratic
