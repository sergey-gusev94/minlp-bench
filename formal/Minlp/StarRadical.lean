module

public import Minlp.StarMultiplicity
public import Minlp.StarIndependence
public import Mathlib.Analysis.Calculus.FDeriv.Pow

public import Mathlib.Algebra.Polynomial.RingDivision
public import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Independence of the radical monomials on the positive star branch

For the algebraic observation in `signed-star-hulls/details.tex`, use t
for the d-th power of the free positive variable. After normalization
the two dependent powers are positive multiples of t - x and t - y
for distinct negative x and y. The three exponent residues can therefore
be read off at the three different roots 0, x and y.
-/

noncomputable section
namespace Minlp.StarForm

open Polynomial Finset

variable {d : ℕ} {a b x y : ℝ}

abbrev Triple (d : ℕ) := Fin d × Fin d × Fin d

def radical (d : ℕ) (a b x y : ℝ) (v : Triple d) (t : ℝ) : ℝ :=
  (t ^ (d : ℝ)⁻¹)^v.1.val * ((a*(t-x)) ^ (d : ℝ)⁻¹)^v.2.1.val *
    ((b*(t-y)) ^ (d : ℝ)⁻¹)^v.2.2.val

private def power (a b x y : ℝ) (v : Triple d) : ℝ[X] :=
  C (a ^ v.2.1.val * b ^ v.2.2.val) *
    (X - C 0) ^ v.1.val * (X - C x) ^ v.2.1.val * (X - C y) ^ v.2.2.val

private theorem power_ne (ha : 0 < a) (hb : 0 < b) (x y : ℝ) (v : Triple d) :
    power a b x y v ≠ 0 := by
  unfold power
  apply mul_ne_zero _ (pow_ne_zero _ (X_sub_C_ne_zero _))
  apply mul_ne_zero _ (pow_ne_zero _ (X_sub_C_ne_zero _))
  apply mul_ne_zero _ (pow_ne_zero _ (X_sub_C_ne_zero _))
  exact C_ne_zero.mpr (mul_ne_zero (pow_ne_zero _ ha.ne') (pow_ne_zero _ hb.ne'))

private theorem rad_pow (hd : 0 < d) (ha : 0 < a) (hb : 0 < b) (hx : x < 0) (hy : y < 0)
    (v : Triple d) (t : ℝ) (ht : 0 < t) :
    (radical d a b x y v t)^d = (power a b x y v).eval t := by
  have factor (z : ℝ) (hz : 0 < z) (i : ℕ) : ((z ^ (d : ℝ)⁻¹)^i)^d = z^i := by
    rw [← pow_mul, mul_comm i d, pow_mul, Real.rpow_inv_natCast_pow hz.le hd.ne']
  have hax := mul_pos ha (sub_pos.mpr (hx.trans ht))
  have hby := mul_pos hb (sub_pos.mpr (hy.trans ht))
  unfold radical power
  rw [mul_pow, mul_pow, factor _ ht, factor _ hax, factor _ hby]
  simp only [eval_mul, eval_pow, eval_sub, eval_C, eval_X, sub_zero, mul_pow]
  ring

private theorem rad_diff (ha : 0 < a) (hb : 0 < b) (hx : x < 0) (hy : y < 0)
    (v : Triple d) (t : ℝ) (ht : 0 < t) :
    DifferentiableAt ℝ (radical d a b x y v) t := by
  have h₁ : DifferentiableAt ℝ (fun s : ℝ => s ^ (d : ℝ)⁻¹) t :=
    Real.differentiableAt_rpow_const_of_ne _ ht.ne'
  have h₂ : DifferentiableAt ℝ (fun s : ℝ => (a * (s-x)) ^ (d : ℝ)⁻¹) t :=
    DifferentiableAt.rpow_const (by fun_prop) (Or.inl (mul_pos ha (sub_pos.mpr (hx.trans ht))).ne')
  have h₃ : DifferentiableAt ℝ (fun s : ℝ => (b * (s-y)) ^ (d : ℝ)⁻¹) t :=
    DifferentiableAt.rpow_const (by fun_prop) (Or.inl (mul_pos hb (sub_pos.mpr (hy.trans ht))).ne')
  exact ((h₁.pow _).mul (h₂.pow _)).mul (h₃.pow _)

private theorem mult_pow {p : ℝ[X]} (hp : p ≠ 0) (r : ℝ) (n : ℕ) :
    (p ^ n).rootMultiplicity r = n * p.rootMultiplicity r := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, rootMultiplicity_mul (mul_ne_zero (pow_ne_zero n hp) hp), ih, Nat.succ_mul]

private theorem orders (ha : 0 < a) (hb : 0 < b) {p : ℝ[X]} (hp : p ≠ 0)
    (x y r : ℝ) (v : Triple d) :
    (p ^ d * power a b x y v).rootMultiplicity r =
      d * p.rootMultiplicity r +
        (v.1.val * (if r = 0 then 1 else 0) + v.2.1.val * (if r = x then 1 else 0) +
          v.2.2.val * (if r = y then 1 else 0)) := by
  rw [rootMultiplicity_mul (mul_ne_zero (pow_ne_zero _ hp) (power_ne ha hb x y v)), mult_pow hp]
  have h₃ := power_ne ha hb x y v
  unfold power at h₃ ⊢
  have h₂ := left_ne_zero_of_mul h₃
  have h₁ := left_ne_zero_of_mul h₂
  rw [rootMultiplicity_mul h₃, rootMultiplicity_mul h₂, rootMultiplicity_mul h₁,
    rootMultiplicity_C, zero_add]
  simp only [mult_pow (X_sub_C_ne_zero _), rootMultiplicity_X_sub_C]

private theorem residue {m n : ℕ} (i j : Fin d) (h : d*m + i.val = d*n + j.val) : i = j := by
  apply Fin.ext
  have e := congrArg (fun a => a % d) h
  simpa only [Nat.mul_add_mod, Nat.mod_eq_of_lt i.isLt, Nat.mod_eq_of_lt j.isLt] using e

/-- Polynomial factors add multiples of d to each multiplicity. The residues
at the three distinct roots therefore determine the whole index. -/
private theorem separate (ha : 0 < a) (hb : 0 < b) (hx : x < 0) (hy : y < 0) (hxy : x ≠ y)
    (v w : Triple d) (hne : v ≠ w) (p q : ℝ[X]) (hp : p ≠ 0) (hq : q ≠ 0) :
    derivative (p^d * power a b x y v) * (q^d * power a b x y w) ≠
      (p^d * power a b x y v) * derivative (q^d * power a b x y w) := by
  intro eq
  have h := StarMultiplicity.rootMultiplicity_eq
    (mul_ne_zero (pow_ne_zero d hp) (power_ne ha hb x y v))
    (mul_ne_zero (pow_ne_zero d hq) (power_ne ha hb x y w)) eq
  apply hne
  refine Prod.ext (residue _ _ (m := p.rootMultiplicity 0) (n := q.rootMultiplicity 0) ?_)
    (Prod.ext (residue _ _ (m := p.rootMultiplicity x) (n := q.rootMultiplicity x) ?_)
      (residue _ _ (m := p.rootMultiplicity y) (n := q.rootMultiplicity y) ?_))
  · simpa [orders ha hb hp, orders ha hb hq, hx.ne', hy.ne'] using h 0
  · simpa [orders ha hb hp, orders ha hb hq, hx.ne, hxy] using h x
  · simpa [orders ha hb hp, orders ha hb hq, hy.ne, hxy.symm] using h y

/-- The normalized radical monomials are linearly independent over ℝ[X]
on the positive real branch. This allows arbitrary distinct negative
shifts and positive scales for the two affine powers. -/
theorem radical_polynomial_independent (hd : 0 < d) (ha : 0 < a) (hb : 0 < b)
    (hx : x < 0) (hy : y < 0) (hxy : x ≠ y) (p : Triple d → ℝ[X])
    (hz : ∀ t : ℝ, 0 < t → ∑ v, (p v).eval t * radical d a b x y v t = 0) :
    ∀ v, p v = 0 :=
  StarIndependence.independent hd _ (power_ne ha hb x y) _ (rad_diff ha hb hx hy)
    (rad_pow hd ha hb hx hy) (separate ha hb hx hy hxy) p hz

/-- Treat the pure d-th power of the first radical as the linear
coefficient of the term with residue zero. -/
private def pack (d : ℕ) (c : ℕ → ℕ → ℕ → ℝ) (v : Triple d) : ℝ[X] :=
  C (c v.1.val v.2.1.val v.2.2.val) +
    if v.1.val = 0 then C (c d v.2.1.val v.2.2.val) * X else 0

private theorem regroup (hd : 0 < d) (c : ℕ → ℕ → ℕ → ℝ) (r s w t : ℝ) (hr : r ^ d = t) :
    (∑ v, (pack d c v).eval t * (r ^ v.1.val * s ^ v.2.1.val * w ^ v.2.2.val)) =
      ∑ i ∈ range (d + 1), ∑ j ∈ range d, ∑ k ∈ range d,
        c i j k * r^i * s^j * w^k := by
  rw [sum_range_succ]
  simp only [Triple, Fintype.sum_prod_type, pack, eval_add, eval_C, add_mul,
    sum_add_distrib, ← Fin.sum_univ_eq_sum_range]
  congr 1
  · refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
    ring
  · rw [sum_eq_single_of_mem (⟨0,hd⟩ : Fin d) (mem_univ _)]
    · refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
      simp [hr]
      ring
    · intro i _ hi
      have hn : i.val ≠ 0 := fun e => hi (Fin.ext e)
      simp [hn]

theorem radical_independent (hd : 0 < d) {A B : ℝ} (hA : 0 < A) (hB : 0 < B)
    (c : ℕ → ℕ → ℕ → ℝ)
    (hz : ∀ t : ℝ, 0 < t → ∑ i ∈ range (d+1), ∑ j ∈ range d, ∑ k ∈ range d,
      c i j k * (t ^ (d : ℝ)⁻¹)^i * ((t+A) ^ (d : ℝ)⁻¹)^j *
        ((B*(1+A+t)) ^ (d : ℝ)⁻¹)^k = 0) :
    ∀ i < d+1, ∀ j < d, ∀ k < d, c i j k = 0 := by
  have h : ∀ v, pack d c v = 0 := by
    apply radical_polynomial_independent hd zero_lt_one hB (neg_neg_of_pos hA)
      (show -(1+A) < 0 by linarith) (by linarith)
    intro t ht
    simp only [radical, one_mul, sub_neg_eq_add, add_comm t (1+A)]
    rw [regroup hd c _ _ _ _ (Real.rpow_inv_natCast_pow ht.le hd.ne')]
    exact hz t ht
  intro i hi j hj k hk
  have low (r : ℕ) (hr : r < d) : c r j k = 0 := by
    have e := congrArg (Polynomial.eval (0:ℝ)) (h (⟨r,hr⟩,⟨j,hj⟩,⟨k,hk⟩))
    by_cases he : r = 0 <;> simpa [pack, he] using e
  rcases lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
  · exact low _ hlt
  have e := congrArg (Polynomial.eval (1:ℝ)) (h (⟨0,hd⟩,⟨j,hj⟩,⟨k,hk⟩))
  simpa [pack, low 0 hd] using e

end Minlp.StarForm
