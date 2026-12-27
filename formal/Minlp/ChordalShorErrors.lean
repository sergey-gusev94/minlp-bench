module

public import Minlp.SafetyActivity
public import Minlp.SafetyAffine
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

@[expose] public section

/-!
# Evaluation error on a chordal Shor row

A trace follows the stored computation. Exact internal steps allow a single
rounding after a fused operation. Reordered sums use the arbitrary addition
tree bound from SafetyAffine. Library calls have separate local premises.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open Finset SafetyAffine

variable {a b x y z A B E F u η : ℝ}

/-- A bound on the exact magnitude and on the discrepancy of the native value. -/
structure Encl (a x A E : ℝ) : Prop where
  size : |a| ≤ A
  error : |x-a| ≤ E

theorem Encl.native (h : Encl a x A E) : |x| ≤ A+E := by
  calc
    |x| = |a + (x-a)| := by rw [add_sub_cancel]
    _ ≤ |a|+|x-a| := abs_add_le _ _
    _ ≤ A+E := add_le_add h.size h.error

theorem Encl.nonneg (h : Encl a x A E) : 0 ≤ A ∧ 0 ≤ E :=
  ⟨(abs_nonneg _).trans h.size,(abs_nonneg _).trans h.error⟩

def productError (A B E F : ℝ) := A*F+B*E+E*F

theorem Encl.product (h : Encl a x A E) (g : Encl b y B F) :
    Encl (a*b) (x*y) (A*B) (productError A B E F) := by
  refine ⟨by rw [abs_mul]; exact mul_le_mul h.size g.size (abs_nonneg _) h.nonneg.1,?_⟩
  have e : x*y-a*b = a*(y-b)+b*(x-a)+(x-a)*(y-b) := by ring
  rw [e]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans ?_) ?_)
  · rw [abs_mul,abs_mul]
    exact add_le_add (mul_le_mul h.size g.error (abs_nonneg _) h.nonneg.1)
      (mul_le_mul g.size h.error (abs_nonneg _) g.nonneg.1)
  rw [abs_mul]
  exact mul_le_mul h.error g.error (abs_nonneg _) h.nonneg.2

def sumError (u η : ℝ) (n : ℕ) (A E : ℝ) :=
  E + (n*u/(1-n*u))*(A+E)+2*n*η

/-- The summands are the already evaluated children. The exact term
magnitudes and the child errors are both charged before summation. -/
theorem flat_sum {n k : ℕ} {a x A E : Fin n → ℝ}
    (h : ∀ i, Encl (a i) (x i) (A i) (E i)) (hu : 0 ≤ u) (he : 0 ≤ η)
    (r : SumEval u η k (∑ i, x i) (∑ i, |x i|) y)
    (count : k ≤ n) (small : n*u < 1/2) :
    Encl (∑ i, a i) y (∑ i, A i) (sumError u η n (∑ i, A i) (∑ i, E i)) := by
  have M : (∑ i, |x i|) ≤ (∑ i, A i)+(∑ i, E i) := by
    rw [← sum_add_distrib]
    exact sum_le_sum fun i _ => (h i).native
  have D : |(∑ i, x i) - ∑ i, a i| ≤ ∑ i, E i := by
    rw [← sum_sub_distrib]
    exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => (h i).error)
  refine ⟨(abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => (h i).size),?_⟩
  unfold sumError
  linarith only [abs_sub_le y (∑ i, x i) (∑ i, a i),D,r.error hu he M count small]

/-- A derivation from inputs, each local arithmetic rounding, library
premises and the actual arithmetic tree. A positive integer scale allows
one or two outward rounding terms. -/
inductive Trace (u η : ℝ) : ℝ → ℝ → ℝ → ℝ → Prop
  | input {a A : ℝ} (h : |a| ≤ A) : Trace u η a a A 0
  | fixed {a c l h : ℝ} (ha : a ∈ Set.Icc l h) :
      Trace u η a c (max |l| |h|) (max |c-l| |c-h|)
  | neg {a x A E : ℝ} (h : Trace u η a x A E) : Trace u η (-a) (-x) A E
  | add {a b x y A B E F : ℝ} (h : Trace u η a x A E) (g : Trace u η b y B F) :
      Trace u η (a+b) (x+y) (A+B) (E+F)
  | mul {a b x y A B E F : ℝ} (h : Trace u η a x A E) (g : Trace u η b y B F) :
      Trace u η (a*b) (x*y) (A*B) (productError A B E F)
  | round {a x y A E : ℝ} {k : ℕ} (h : Trace u η a x A E)
      (op : |y-x| ≤ k*(u*|x|+η)) :
      Trace u η a y A (E+k*(u*(A+E)+η))
  | trig {a x y A E δ : ℝ} {f : ℝ → ℝ} (h : Trace u η a x A E)
      (mag : ∀ v, |f v| ≤ 1) (lip : ∀ v w, |f v-f w| ≤ |v-w|)
      (op : |y-f x| ≤ δ) : Trace u η (f a) y 1 (E+δ)
  | flat {n k : ℕ} {a x A E : Fin n → ℝ} {y : ℝ}
      (h : ∀ i, Trace u η (a i) (x i) (A i) (E i))
      (r : SumEval u η k (∑ i, x i) (∑ i, |x i|) y)
      (count : k ≤ n) (small : n*u < 1/2) :
      Trace u η (∑ i, a i) y (∑ i, A i) (sumError u η n (∑ i, A i) (∑ i, E i))
  | widen {a x A E B F : ℝ} (h : Trace u η a x A E) (ha : A ≤ B) (he : E ≤ F) :
      Trace u η a x B F

theorem Trace.enclosure (h : Trace u η a x A E) (hu : 0 ≤ u) (he : 0 ≤ η) :
    Encl a x A E := by
  induction h with
  | input h => exact ⟨h,by simp⟩
  | @fixed a c l h ha =>
    obtain ⟨lo,hi⟩ := ha
    exact ⟨abs_le.mpr ⟨by linarith only [lo,neg_le_abs l,le_max_left |l| |h|],
      hi.trans ((le_abs_self h).trans (le_max_right _ _))⟩,
      abs_le.mpr ⟨by linarith only [hi,neg_le_abs (c-h),le_max_right |c-l| |c-h|],
        (sub_le_sub_left lo _).trans ((le_abs_self _).trans (le_max_left _ _))⟩⟩
  | neg _ i =>
    refine ⟨by rw [abs_neg]; exact i.size,?_⟩
    rw [neg_sub_neg,abs_sub_comm]
    exact i.error
  | add _ _ i j =>
    refine ⟨(abs_add_le _ _).trans (add_le_add i.size j.size),?_⟩
    rw [add_sub_add_comm]
    exact (abs_add_le _ _).trans (add_le_add i.error j.error)
  | mul _ _ i j => exact i.product j
  | @round a x y A E k _ op i =>
    have le := mul_le_mul_of_nonneg_left
      (add_le_add_left (mul_le_mul_of_nonneg_left i.native hu) η)
      (Nat.cast_nonneg (α := ℝ) k)
    exact ⟨i.size,by linarith only [op,le,i.error,abs_sub_le y x a]⟩
  | @trig a x y A E δ f _ mag lip op i =>
    exact ⟨mag a,by linarith only [op,i.error,lip x a,abs_sub_le y (f x) (f a)]⟩
  | flat _ r cnt small ih => exact flat_sum ih hu he r cnt small
  | widen _ e f i => exact ⟨i.size.trans e,i.error.trans f⟩

theorem Trace.basic (h : Trace u η a x A E) (op : Rounded u η x y) :
    Trace u η a y A (E+u*(A+E)+η) := by
  simpa only [Nat.cast_one,one_mul,add_assoc] using
    h.round (k := 1) (y := y) (by simpa [Rounded] using op)

theorem Trace.minus (h : Trace u η a x A E) (g : Trace u η b y B F) :
    Trace u η (a-b) (x-y) (A+B) (E+F) := by
  simpa only [sub_eq_add_neg] using h.add g.neg

theorem Trace.product_step (h : Trace u η a x A E) (g : Trace u η b y B F)
    (op : Rounded u η (x*y) z) :
    Trace u η (a*b) z (A*B) (productError A B E F+u*(A+E)*(B+F)+η) := by
  convert (h.mul g).basic op using 1
  unfold productError
  ring

/-- Division by a literal on the scalar tape uses the rounded reciprocal
as the second multiplicand. -/
theorem Trace.literal_div (h : Trace u η a x A E) {d r : ℝ}
    (rcp : Rounded u η (1/d) r) (mul : Rounded u η (x*r) y) :
    let B := |1/d|
    let F := u*B+η
    Trace u η (a/d) y (A*B) (productError A B E F + u*(A+E)*(B+F)+η) := by
  have g : Trace u η (1/d) r |1/d| (u*|1/d|+η) := by
    simpa using (Trace.input (u := u) (η := η) (le_refl |1/d|)).basic rcp
  simpa only [mul_one_div] using h.product_step g mul

open SafetyActivity (roundoff underflow)

/-- The spacing of the binade containing the exact output, with a constant
step for subnormals. A library premise is local to a call at its rounded
argument. -/
def Spacing (a d : ℝ) : Prop :=
  (|a| < (2:ℝ)^(-1022:ℤ) ∧ d = underflow) ∨
    ∃ e : ℤ, -1022 ≤ e ∧ e ≤ 1023 ∧ (2:ℝ)^e ≤ |a| ∧
      |a| < (2:ℝ)^(e+1) ∧ d = (2:ℝ)^e*(1/2^52)

def Ulps (k : ℕ) (a x : ℝ) : Prop := ∃ d, Spacing a d ∧ |x-a| ≤ k*d

theorem roundoff_nonneg : 0 ≤ roundoff := by unfold roundoff; positivity
theorem underflow_nonneg : 0 ≤ underflow := by unfold underflow; positivity

private theorem Spacing.bound {d : ℝ} (h : Spacing a d) :
    d = underflow ∨ d ≤ |a| * (1/2^52) := by
  rcases h with ⟨_,e⟩|⟨e,_,_,lo,_,rfl⟩
  · exact Or.inl e
  exact Or.inr (mul_le_mul_of_nonneg_right lo (by positivity))

theorem Ulps.unit_range (h : Ulps 4 a x) (ha : |a| ≤ 1) :
    |x-a| ≤ 4*(1/2^52) := by
  obtain ⟨d,e,h⟩ := h
  have hd : d ≤ 1/2^52 := by
    rcases e.bound with rfl|he
    · unfold underflow
      exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
        (by decide))
    exact he.trans (mul_le_of_le_one_left (by positivity) ha)
  exact h.trans (by norm_num; linarith)

theorem Ulps.double_round (h : Ulps 1 a x) :
    |x-a| ≤ 2*(roundoff*|a|+underflow) := by
  obtain ⟨d,e,h⟩ := h
  rw [Nat.cast_one,one_mul] at h
  have n := mul_nonneg roundoff_nonneg (abs_nonneg a)
  rcases e.bound with rfl|he
  · linarith only [h,n,underflow_nonneg]
  have e : (1:ℝ)/2^52 = 2*roundoff := by norm_num [roundoff]
  rw [e] at he
  linarith only [h,he,underflow_nonneg]

abbrev Binary := Trace roundoff underflow

theorem binary_enclosure (h : Binary a x A E) : Encl a x A E :=
  h.enclosure roundoff_nonneg underflow_nonneg

/-- The argument error and the call error are additive. -/
theorem Trace.sine (h : Trace u η a x A E) (op : Ulps 4 (Real.sin x) y) :
    Trace u η (Real.sin a) y 1 (E+4*(1/2^52)) :=
  h.trig Real.abs_sin_le_one Real.abs_sin_sub_sin_le (op.unit_range (Real.abs_sin_le_one _))

theorem Trace.cosine (h : Trace u η a x A E) (op : Ulps 4 (Real.cos x) y) :
    Trace u η (Real.cos a) y 1 (E+4*(1/2^52)) :=
  h.trig Real.abs_cos_le_one Real.abs_cos_sub_cos_le (op.unit_range (Real.abs_cos_le_one _))

/-- A one-ulp square needs at most two local rounding charges. -/
theorem library_square (h : Binary a x A E) (op : Ulps 1 (x^2) y) :
    Binary (a^2) y (A^2)
      (productError A A E E + 2*(roundoff*(A+E)^2+underflow)) := by
  have e := (h.mul h).round (k := 2) (y := y)
    (by simpa only [sq,Nat.cast_ofNat] using op.double_round)
  simp only [Nat.cast_ofNat] at e
  convert e using 1 <;> simp only [sq,productError]
  ring

/-- The supported literal range is closed under taking reciprocals.
Actual arithmetic steps must still meet their rounding premises. -/
theorem literal_range {d : ℝ} (h : |d| ∈ Set.Icc (1/2^1000) (2^1000)) :
    d ≠ 0 ∧ |1/d| ∈ Set.Icc (1/2^1000) (2^1000) := by
  have p : 0 < |d| := lt_of_lt_of_le (by positivity) h.1
  rw [abs_div,abs_one]
  exact ⟨abs_pos.mp p,one_div_le_one_div_of_le p h.2,by
    simpa using (one_div_le_one_div_of_le (by positivity) h.1)⟩

end Minlp.ChordalShor.Error
