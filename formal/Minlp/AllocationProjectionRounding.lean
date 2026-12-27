module

public import Minlp.SafetyAffine
public import Minlp.ProvenAllocationProjection

@[expose] public section

/-!
# Relative error along an allocation price calculation

Each scalar read or arithmetic result satisfies the local rounding
inequality with unit roundoff u. This is required only at operations
actually performed. The range analysis in ProvenAllocationProjection
addresses the normal-number premise.

For nonnegative quantities use symmetric multiplicative bounds with
factor (1-u)^k. Reciprocation exchanges the bounds and multiplication
adds exponents. After subtraction the error is measured against the
sum of magnitudes before cancellation. Clipping at zero never increases
the absolute error.
-/

noncomputable section
namespace Minlp.AllocationProjection.Rounding

open Finset SafetyAffine

structure Unit (u : ℝ) : Prop where
  nonneg : 0 ≤ u
  small : u < 1

variable {u x y a b M N z : ℝ} {k l : ℕ}

def factor (u : ℝ) (k : ℕ) := (1-u)^k

private theorem positive (h : Unit u) (k : ℕ) : 0 < factor u k :=
  pow_pos (sub_pos.mpr h.small) _

private theorem antitone (h : Unit u) (kl : k ≤ l) : factor u l ≤ factor u k :=
  pow_le_pow_of_le_one (sub_pos.mpr h.small).le (sub_le_self _ h.nonneg) kl

private theorem at_most_one (h : Unit u) (k : ℕ) : factor u k ≤ 1 := by
  simpa [factor] using antitone h (Nat.zero_le k)

/-- Symmetric interval for positive arithmetic, including a zero numerator. -/
structure Ratio (u : ℝ) (k : ℕ) (x y : ℝ) : Prop where
  left : 0 ≤ x
  right : 0 ≤ y
  lower : factor u k * x ≤ y
  upper : factor u k * y ≤ x

/-- Signed error, with a separate bound on the exact magnitude. -/
structure Bound (u : ℝ) (k : ℕ) (x M y : ℝ) : Prop where
  size : |x| ≤ M
  error : factor u k * |y-x| ≤ (1-factor u k)*M

namespace Ratio

theorem zero (u : ℝ) (k : ℕ) : Ratio u k 0 0 := by constructor <;> simp

theorem input (h : Unit u) (hx : 0 ≤ x) (op : Rounded u 0 x y) : Ratio u 1 x y := by
  rw [Rounded,abs_of_nonneg hx,add_zero,abs_le] at op
  have lo : (1-u)*x ≤ y := by linarith only [op.1]
  have hi : (1-u)*y ≤ x := calc
    _ ≤ (1-u)*((1+u)*x) :=
      mul_le_mul_of_nonneg_left (by linarith only [op.2]) (sub_pos.mpr h.small).le
    _ ≤ x := by nlinarith only [mul_nonneg (sq_nonneg u) hx]
  exact ⟨hx,(mul_nonneg (sub_pos.mpr h.small).le hx).trans lo,
    by simpa [factor] using lo,by simpa [factor] using hi⟩

theorem pos (r : Ratio u k x y) (h : Unit u) (hx : 0 < x) : 0 < y :=
  (mul_pos (positive h _) hx).trans_le r.lower

theorem mono (r : Ratio u k x y) (h : Unit u) (kl : k ≤ l) : Ratio u l x y :=
  ⟨r.left,r.right,(mul_le_mul_of_nonneg_right (antitone h kl) r.left).trans r.lower,
    (mul_le_mul_of_nonneg_right (antitone h kl) r.right).trans r.upper⟩

theorem add (r : Ratio u k x y) (s : Ratio u k a b) : Ratio u k (x+a) (y+b) :=
  ⟨add_nonneg r.left s.left,add_nonneg r.right s.right,
    by rw [mul_add]; exact add_le_add r.lower s.lower,
    by rw [mul_add]; exact add_le_add r.upper s.upper⟩

theorem mul (r : Ratio u k x y) (s : Ratio u l a b) (h : Unit u) :
    Ratio u (k+l) (x*a) (y*b) := by
  refine ⟨mul_nonneg r.left s.left,mul_nonneg r.right s.right,?_,?_⟩
  · rw [factor,pow_add,mul_mul_mul_comm]
    exact mul_le_mul r.lower s.lower (mul_nonneg (positive h _).le s.left) r.right
  · rw [factor,pow_add,mul_mul_mul_comm]
    exact mul_le_mul r.upper s.upper (mul_nonneg (positive h _).le s.right) r.left

theorem inv (r : Ratio u k x y) (h : Unit u) (hx : 0 < x) : Ratio u k x⁻¹ y⁻¹ := by
  have hy := r.pos h hx
  refine ⟨inv_nonneg.mpr r.left,inv_nonneg.mpr r.right,?_,?_⟩
  · rw [← div_eq_mul_inv,← one_div,div_le_div_iff₀ hx hy,one_mul]
    exact r.upper
  · rw [← div_eq_mul_inv,← one_div,div_le_div_iff₀ hy hx,one_mul]
    exact r.lower

theorem round (r : Ratio u k x y) (h : Unit u) (op : Rounded u 0 y z) :
    Ratio u (k+1) x z := by
  have s := input h r.right op
  refine ⟨r.left,s.right,?_,?_⟩
  · have lo := (mul_le_mul_of_nonneg_left r.lower (positive h 1).le).trans s.lower
    rw [factor,pow_add,mul_comm ((1-u)^k),mul_assoc]
    exact lo
  · have hi := (mul_le_mul_of_nonneg_left s.upper (positive h k).le).trans r.upper
    rw [factor,pow_add,mul_assoc]
    exact hi

theorem signed (r : Ratio u k x y) (h : Unit u) : Bound u k x x y := by
  refine ⟨(abs_of_nonneg r.left).le,?_⟩
  rw [← abs_of_pos (positive h k),← abs_mul,abs_le,abs_of_pos (positive h k)]
  constructor
  · linarith only [mul_le_mul_of_nonneg_left r.lower (positive h k).le,
      mul_le_mul_of_nonneg_left (sub_nonneg.mpr (at_most_one h k))
        (sub_nonneg.mpr (mul_le_of_le_one_left r.left (at_most_one h k)))]
  · linarith only [r.upper]

end Ratio

namespace Bound

theorem exact (u x : ℝ) : Bound u 0 x |x| x := ⟨le_rfl,by simp [factor]⟩

theorem zero (u : ℝ) (k : ℕ) : Bound u k 0 0 0 := by constructor <;> simp

theorem nonneg (r : Bound u k x M y) : 0 ≤ M := (abs_nonneg _).trans r.size

theorem mono (r : Bound u k x M y) (h : Unit u) (kl : k ≤ l) : Bound u l x M y :=
  ⟨r.size, (mul_le_mul_of_nonneg_right (antitone h kl) (abs_nonneg _)).trans
    (r.error.trans (mul_le_mul_of_nonneg_right (sub_le_sub_left (antitone h kl) _) r.nonneg))⟩

theorem mapped (r : Bound u k x M y) (h : Unit u) (size : |a| ≤ |x|) (err : |b-a| ≤ |y-x|) :
    Bound u k a M b :=
  ⟨size.trans r.size,(mul_le_mul_of_nonneg_left err (positive h _).le).trans r.error⟩

theorem clip (r : Bound u k x M y) (h : Unit u) : Bound u k (min 0 x) M (min 0 y) := by
  apply r.mapped h
  · rcases le_total 0 x with hx|hx
    · simp [min_eq_left hx]
    · rw [min_eq_right hx]
  · rcases le_total 0 x with hx|hx <;> rcases le_total 0 y with hy|hy
    · rw [min_eq_left hx,min_eq_left hy,sub_self,abs_zero]
      exact abs_nonneg _
    · rw [min_eq_left hx,min_eq_right hy,sub_zero,abs_of_nonpos hy,
        abs_of_nonpos (sub_nonpos.mpr (hy.trans hx))]
      linarith
    · rw [min_eq_right hx,min_eq_left hy,zero_sub,abs_neg,abs_of_nonpos hx,
        abs_of_nonneg (sub_nonneg.mpr (hx.trans hy))]
      linarith
    · rw [min_eq_right hx,min_eq_right hy]

theorem abs (r : Bound u k x M y) (h : Unit u) : Bound u k |x| M |y| :=
  r.mapped h (abs_abs x).le (abs_abs_sub_abs_le_abs_sub y x)

theorem neg (r : Bound u k x M y) (h : Unit u) : Bound u k (-x) M (-y) :=
  r.mapped h (abs_neg _).le (by rw [neg_sub_neg,abs_sub_comm])

theorem add (r : Bound u k x M y) (s : Bound u k a N b) (h : Unit u) :
    Bound u k (x+a) (M+N) (y+b) := by
  refine ⟨(abs_add_le _ _).trans (add_le_add r.size s.size),?_⟩
  rw [add_sub_add_comm,mul_add]
  exact (mul_le_mul_of_nonneg_left (abs_add_le _ _) (positive h k).le).trans
    (by rw [mul_add]; exact add_le_add r.error s.error)

theorem round (r : Bound u k x M y) (h : Unit u) (op : Rounded u 0 y z) :
    Bound u (k+1) x M z := by
  have hu := h.nonneg
  have hm := r.nonneg
  have hy : |y| ≤ |y-x|+M := by
    simpa only [sub_add_cancel] using (abs_add_le (y-x) x).trans (add_le_add_right r.size _)
  rw [Rounded,add_zero] at op
  have hz : |z-x| ≤ (1+u)*|y-x| + u*M := by
    linarith only [abs_sub_le z y x,op,mul_le_mul_of_nonneg_left hy hu]
  have shrink : (1-u)*|z-x| ≤ |y-x| + u*M := by
    have a := mul_le_mul_of_nonneg_left hz (sub_pos.mpr h.small).le
    linarith only [a,mul_nonneg (sq_nonneg u) (abs_nonneg (y-x)),mul_nonneg (sq_nonneg u) hm]
  refine ⟨r.size,?_⟩
  rw [show factor u (k+1) = factor u k * (1-u) from pow_succ _ _,mul_assoc]
  linarith only [mul_le_mul_of_nonneg_left shrink (positive h k).le,r.error]

theorem input (h : Unit u) (op : Rounded u 0 x y) : Bound u 1 x |x| y :=
  (exact u x).round h op

/-- Bernoulli's inequality recovers the usual gamma bound from the
multiplicative factor. The two chains of a product may share operands. -/
theorem gamma (r : Bound u k x M y) (h : Unit u) (small : k*u < 1) :
    |y-x| ≤ (k*u/(1-k*u))*M := by
  have f : 1-k*u ≤ factor u k := by
    simpa [factor,sub_eq_add_neg] using one_add_mul_le_pow
      (show -2 ≤ -u by linarith [h.small]) k
  rw [div_mul_eq_mul_div,le_div_iff₀ (sub_pos.mpr small),mul_comm]
  exact (mul_le_mul_of_nonneg_right f (abs_nonneg _)).trans
    (r.error.trans (mul_le_mul_of_nonneg_right (by linarith only [f]) r.nonneg))

end Bound

section Sums

variable {I : Type*} [DecidableEq I]

/-- Arbitrary binary parenthesization. The empty and singleton cases
use no additions. The leaves can themselves be computed quantities. -/
inductive Sum (u : ℝ) (leaf : I → ℝ → Prop) : Finset I → ℝ → Prop
  | empty : Sum u leaf ∅ 0
  | one (i : I) {x : ℝ} (h : leaf i x) : Sum u leaf {i} x
  | plus {A B : Finset I} {x y z : ℝ} (ha : A.Nonempty) (hb : B.Nonempty)
      (dis : Disjoint A B) (p : Sum u leaf A x) (q : Sum u leaf B y)
      (op : Rounded u 0 (x+y) z) : Sum u leaf (A ∪ B) z

variable {leaf : I → ℝ → Prop} {s : Finset I} {f m : I → ℝ}

theorem Sum.signed (t : Sum u leaf s y) (h : Unit u)
    (ok : ∀ i ∈ s, ∀ z, leaf i z → Bound u k (f i) (m i) z) :
    Bound u (k+(s.card-1)) (∑ i ∈ s, f i) (∑ i ∈ s, m i) y := by
  induction t with
  | empty => simpa using Bound.zero u k
  | one i op => simpa using ok i (mem_singleton_self _) _ op
  | plus ha hb dis p q op ih ip =>
    have a := ih fun i hi => ok i (mem_union_left _ hi)
    have b := ip fun i hi => ok i (mem_union_right _ hi)
    have := card_pos.mpr ha
    have := card_pos.mpr hb
    rw [card_union_of_disjoint dis,sum_union dis,sum_union dis]
    exact ((a.mono h (le_max_left _ _)).add (b.mono h (le_max_right _ _)) h).round h op
      |>.mono h (by omega)

theorem Sum.positive (t : Sum u leaf s y) (h : Unit u)
    (ok : ∀ i ∈ s, ∀ z, leaf i z → Ratio u k (f i) z) :
    Ratio u (k+(s.card-1)) (∑ i ∈ s, f i) y := by
  induction t with
  | empty => simpa using Ratio.zero u k
  | one i op => simpa using ok i (mem_singleton_self _) _ op
  | plus ha hb dis p q op ih ip =>
    have a := ih fun i hi => ok i (mem_union_left _ hi)
    have b := ip fun i hi => ok i (mem_union_right _ hi)
    have := card_pos.mpr ha
    have := card_pos.mpr hb
    rw [card_union_of_disjoint dis,sum_union dis]
    exact ((a.mono h (le_max_left _ _)).add (b.mono h (le_max_right _ _))).round h op
      |>.mono h (by omega)

end Sums
end Minlp.AllocationProjection.Rounding
