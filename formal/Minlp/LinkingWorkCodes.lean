module

public import Minlp.LinkingWorkSize
public import Mathlib.Data.Finset.Sort

@[expose] public section

/-!
# Encoded trials, exact comparison and integer output

An algebraic scalar is named by a polynomial and a distinct real root
index. The polynomial is supplied as an integer coefficient array divided
by one positive integer. Two objective values can be ordered using signs
of their denominators and the sign of one explicit bivariate polynomial.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Polynomial Finset
open Expr
open LinkingRoots (RationalPoly Degree)
open scoped Classical

variable {d w b s : ℕ} {p : Expr} {x : ℝ}

/-- Fixed-degree integer input for isolation and sign evaluation. -/
def ArrayBound (d w : ℕ) (f : ℤ[X]) := f.natDegree ≤ d ∧ ∀ i, |f.coeff i| ≤ 2^w

def asReal (f : ℤ[X]) := f.map (Int.castRingHom ℝ)

def orderedRoots (f : ℤ[X]) := (asReal f).roots.toFinset.sort (· ≤ ·)

theorem root_length {f : ℤ[X]} (h : ArrayBound d w f) : (orderedRoots f).length ≤ d := by
  rw [orderedRoots,Finset.length_sort]
  exact (asReal f).roots.toFinset_card_le.trans
    ((card_roots' _).trans (natDegree_map_le.trans h.1))

theorem integer_sign (h : Height w p.num p.den) (x : ℝ) :
    (0 ≤ (asReal p.num).eval x ↔ 0 ≤ p.poly.eval x) ∧
    ((asReal p.num).eval x ≤ 0 ↔ p.poly.eval x ≤ 0) := by
  have pos : 0 < (p.den : ℝ) := by exact_mod_cast h.1
  rw [asReal,p.numerator,eval_mul,eval_C]
  constructor
  · conv_lhs => lhs; rw [← mul_zero (p.den : ℝ)]
    exact mul_le_mul_iff_right₀ pos
  · conv_lhs => rhs; rw [← mul_zero (p.den : ℝ)]
    exact mul_le_mul_iff_right₀ pos

theorem integer_roots (h : Height w p.num p.den) :
    x ∈ orderedRoots p.num ↔ x ∈ p.poly.roots := by
  have ne : (p.den : ℝ) ≠ 0 := by exact_mod_cast h.1.ne'
  simp [orderedRoots,asReal,p.numerator,mem_roots',IsRoot.def,ne,h.1.ne']

/-- Rationals or an integer array together with the ordinal of one
distinct real root, strictly below the fixed degree bound. -/
def Tag (d w : ℕ) (x : ℝ) := Fits w x ∨
  ∃ f : ℤ[X], ArrayBound d w f ∧ ∃ i : Fin (orderedRoots f).length,
    i.val < d ∧ (orderedRoots f).get i = x

theorem root_tag (hd : p.degree ≤ d) (h : Height w p.num p.den)
    (hx : x ∈ p.poly.roots) : Tag d w x := by
  have bound : ArrayBound d w p.num := ⟨p.num_degree.trans hd,h.2.2⟩
  obtain ⟨i,hi⟩ := List.mem_iff_get.mp ((integer_roots h).mpr hx)
  exact Or.inr ⟨_,bound,i,i.isLt.trans_le (root_length bound),hi⟩

theorem Tag.widen (h : Tag d w x) {v : ℕ} (hv : w ≤ v) : Tag d v x := by
  rcases h with h|⟨q,hd,hq⟩
  · exact Or.inl (h.mono hv)
  exact Or.inr ⟨q,⟨hd.1,fun i => (hd.2 i).trans (pow_le_pow_right₀ (by decide) hv)⟩,hq⟩

theorem Tag.degree (h : Tag d w x) (hd : 1 ≤ d) : Degree d x := by
  rcases h with ⟨a,q,hq,_,_,hx⟩|⟨p,hp,i,_,hi⟩
  · have he : (((a : ℚ) / q : ℚ) : ℝ) = x := by
      push_cast
      exact (div_eq_iff (by exact_mod_cast hq)).mpr hx
    exact he ▸ LinkingRoots.Degree.rat _ hd
  have hx : x ∈ orderedRoots p := List.mem_iff_get.mpr ⟨i,hi⟩
  rw [orderedRoots,Finset.mem_sort,Multiset.mem_toFinset] at hx
  have rat : RationalPoly (asReal p) := by
    refine ⟨p.map (Int.castRingHom ℚ),?_⟩
    ext j
    simp [asReal,coeff_map]
  have ne := ne_zero_of_mem_roots hx
  exact rat.root ne ((mem_roots ne).mp hx) (natDegree_map_le.trans hp.1)

theorem root_count (hp : p.degree ≤ d) : p.poly.roots.toFinset.card ≤ d :=
  p.poly.roots.toFinset_card_le.trans ((card_roots' _).trans (p.poly_degree.trans hp))

def evaluate (d : ℕ) (p : Expr) (z : ℤ) :=
  ∑ i ∈ range (d+1), p.num.coeff i * z^i

theorem array_value (hp : p.degree ≤ d) (x : ℝ) :
    (∑ i ∈ range (d+1), (p.num.coeff i : ℝ) * x^i) = p.den * p.poly.eval x := by
  have hn : (p.num.map (Int.castRingHom ℝ)).natDegree < d+1 :=
    Nat.lt_succ_of_le (natDegree_map_le.trans (p.num_degree.trans hp))
  have eq := eval_eq_sum_range' hn x
  simp only [coeff_map,Int.coe_castRingHom] at eq
  rw [← eq,p.numerator,eval_mul,eval_C]

theorem evaluate_eq (hp : p.degree ≤ d) (z : ℤ) :
    (evaluate d p z : ℝ) = p.den * p.poly.eval (z : ℝ) := by
  unfold evaluate
  push_cast
  exact array_value hp _

theorem power_width {z : ℤ} (hz : |z| ≤ 2^b) {i : ℕ} (hi : i ≤ d) :
    |z^i| ≤ 2^(b*d) := by
  rw [abs_pow]
  have h := pow_le_pow_left₀ (abs_nonneg z) hz i
  rw [← pow_mul] at h
  exact h.trans (pow_le_pow_right₀ (by decide) (Nat.mul_le_mul_left b hi))

theorem evaluation_width (hp : Height w p.num p.den) {z : ℤ} (hz : |z| ≤ 2^b) :
    |evaluate d p z| ≤ 2^(w+b*d+(d+1)) :=
  partial_sum (by simp) fun _ hi =>
    prod_le (hp.2.2 _) (power_width hz (Nat.le_of_lt_succ (mem_range.mp hi)))

def outWidth (b d w : ℕ) := w+b*d+(d+1)+w

/-- Integer output evaluation as an unreduced pair. -/
def fraction (d : ℕ) (p q : Expr) (z : ℤ) : ℤ × ℤ :=
  (evaluate d p z * q.den, evaluate d q z * p.den)

theorem fraction_eq {q : Expr} (dp : p.degree ≤ d) (dq : q.degree ≤ d)
    (hp : Height w p.num p.den) (hq : Height w q.num q.den)
    {z : ℤ} (hz : |z| ≤ 2^b) (hn : q.poly.eval (z : ℝ) ≠ 0) :
    let t := fraction d p q z
    t.2 ≠ 0 ∧ |t.1| ≤ 2^outWidth b d w ∧ |t.2| ≤ 2^outWidth b d w ∧
      (t.1 : ℝ) = p.poly.eval (z : ℝ) / q.poly.eval (z : ℝ) * t.2 := by
  have hq' : (q.den : ℝ) ≠ 0 := by exact_mod_cast hq.1.ne'
  have hd : evaluate d q z ≠ 0 := by
    have : (evaluate d q z : ℝ) ≠ 0 := (evaluate_eq dq z).symm ▸ mul_ne_zero hq' hn
    exact_mod_cast this
  refine ⟨mul_ne_zero hd hp.1.ne',prod_le (evaluation_width hp hz) hq.2.1,
    prod_le (evaluation_width hq hz) hp.2.1,?_⟩
  simp only [fraction,Int.cast_mul,evaluate_eq dp,evaluate_eq dq]
  field_simp

theorem fraction_fits {q : Expr} (dp : p.degree ≤ d) (dq : q.degree ≤ d)
    (hp : Height w p.num p.den) (hq : Height w q.num q.den)
    {z : ℤ} (hz : |z| ≤ 2^b) (hn : q.poly.eval (z : ℝ) ≠ 0) :
    Fits (outWidth b d w) (p.poly.eval (z : ℝ) / q.poly.eval (z : ℝ)) :=
  ⟨_,_,fraction_eq dp dq hp hq hz hn⟩

/-- Integer coefficients for P(x)S(y) - Q(x)R(y), clearing the
denominators of all four integer arrays at once. -/
def cross (P Q R S : Expr) (i j : ℕ) : ℤ :=
  P.num.coeff i * S.num.coeff j * (Q.den*R.den) -
  Q.num.coeff i * R.num.coeff j * (P.den*S.den)

def evalPair (d : ℕ) (F : ℕ → ℕ → ℤ) (x y : ℝ) :=
  ∑ i ∈ range (d+1), ∑ j ∈ range (d+1), (F i j : ℝ) * (x^i*y^j)

variable {P Q R S : Expr} {y : ℝ}

theorem cross_width (hP : Height w P.num P.den) (hQ : Height w Q.num Q.den)
    (hR : Height w R.num R.den) (hS : Height w S.num S.den) (i j : ℕ) :
    |cross P Q R S i j| ≤ 2^(w+w+(w+w)+1) := by
  rw [cross,sub_eq_add_neg]
  refine sum_le (prod_le (prod_le (hP.2.2 _) (hS.2.2 _)) (prod_le hQ.2.1 hR.2.1)) ?_
  rw [abs_neg]
  exact prod_le (prod_le (hQ.2.2 _) (hR.2.2 _)) (prod_le hP.2.1 hS.2.1)

theorem cross_value (dP : P.degree ≤ d) (dQ : Q.degree ≤ d)
    (dR : R.degree ≤ d) (dS : S.degree ≤ d) (x y : ℝ) :
    evalPair d (cross P Q R S) x y =
      ((P.den : ℝ)*Q.den*R.den*S.den) *
        (P.poly.eval x*S.poly.eval y-Q.poly.eval x*R.poly.eval y) := by
  calc
    _ = ((∑ i ∈ range (d+1), (P.num.coeff i : ℝ)*x^i) *
        (∑ j ∈ range (d+1), (S.num.coeff j : ℝ)*y^j)) * ((Q.den : ℝ)*R.den) -
        ((∑ i ∈ range (d+1), (Q.num.coeff i : ℝ)*x^i) *
        (∑ j ∈ range (d+1), (R.num.coeff j : ℝ)*y^j)) * ((P.den : ℝ)*S.den) := by
      simp only [evalPair,sum_mul,mul_sum,← sum_sub_distrib]
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      simp only [cross,Int.cast_sub,Int.cast_mul]
      ring
    _ = _ := by
      rw [array_value dP,array_value dS,array_value dQ,array_value dR]
      ring

/-- The sign of the product of the two denominators is determined by
their individual signs. No root isolation for a difference of payoffs
is needed. -/
theorem compare_values (dP : P.degree ≤ d) (dQ : Q.degree ≤ d)
    (dR : R.degree ≤ d) (dS : S.degree ≤ d)
    (hP : Height w P.num P.den) (hQ : Height w Q.num Q.den)
    (hR : Height w R.num R.den) (hS : Height w S.num S.den)
    (nQ : Q.poly.eval x ≠ 0) (nS : S.poly.eval y ≠ 0) :
    P.poly.eval x / Q.poly.eval x ≤ R.poly.eval y / S.poly.eval y ↔
      if 0 < Q.poly.eval x * S.poly.eval y then evalPair d (cross P Q R S) x y ≤ 0
      else 0 ≤ evalPair d (cross P Q R S) x y := by
  have h : 0 < (P.den : ℝ)*Q.den*R.den*S.den := by
    exact_mod_cast mul_pos (mul_pos (mul_pos hP.1 hQ.1) hR.1) hS.1
  rw [cross_value dP dQ dR dS]
  let a := P.poly.eval x / Q.poly.eval x
  let c := R.poly.eval y / S.poly.eval y
  have eq : P.poly.eval x*S.poly.eval y-Q.poly.eval x*R.poly.eval y =
      (a-c)*(Q.poly.eval x*S.poly.eval y) := by
    unfold a c
    field_simp
  rw [eq]
  change a ≤ c ↔ _
  split
  next hp =>
    rw [← mul_zero ((P.den : ℝ)*Q.den*R.den*S.den),mul_le_mul_iff_right₀ h,
      ← zero_mul (Q.poly.eval x*S.poly.eval y),mul_le_mul_iff_left₀ hp,sub_nonpos]
  next hn =>
    have neg := lt_of_le_of_ne (le_of_not_gt hn) (mul_ne_zero nQ nS)
    rw [← mul_zero ((P.den : ℝ)*Q.den*R.den*S.den),mul_le_mul_iff_right₀ h,
      ← neg_nonpos,← mul_neg,← zero_mul (-(Q.poly.eval x*S.poly.eval y)),
      mul_le_mul_iff_left₀ (neg_pos.mpr neg),sub_nonpos]

end Minlp.LinkingOracle.Work
