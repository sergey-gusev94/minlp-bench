module

public import Minlp.ProvenCommonFactorLinkingOracle

@[expose] public section

/-!
# Schoolbook arithmetic for the common-factor search

A formula is a tree. Each node stores an integer polynomial and a single
positive denominator. Addition cross-multiplies and multiplication uses
coefficient convolution. No reduction of fractions is required. The cost
model charges integer operations quadratically in a padded operand width.
-/

noncomputable section

namespace Minlp.LinkingOracle.Work

open Polynomial Finset
open LinkingRoots (RationalPoly)
open scoped Classical

/-- Bounds on a common denominator and on the integer coefficient array. -/
def Height (w : ℕ) (p : ℤ[X]) (q : ℤ) : Prop :=
  0 < q ∧ |q| ≤ 2^w ∧ ∀ i, |p.coeff i| ≤ 2^w

theorem prod_le {a b : ℤ} {u v : ℕ} (h : |a| ≤ 2^u) (g : |b| ≤ 2^v) :
    |a*b| ≤ 2^(u+v) := by
  rw [abs_mul,pow_add]
  exact mul_le_mul h g (abs_nonneg _) (by positivity)

theorem sum_le {a b : ℤ} {u : ℕ} (h : |a| ≤ 2^u) (g : |b| ≤ 2^u) :
    |a+b| ≤ 2^(u+1) := by
  rw [pow_succ,mul_two]
  exact (abs_add_le _ _).trans (add_le_add h g)

/-- This also bounds every partial sum in a convolution. -/
theorem partial_sum {ι : Type*} {s : Finset ι} {f : ι → ℤ} {d u : ℕ}
    (hs : s.card ≤ d) (h : ∀ i ∈ s, |f i| ≤ 2^u) :
    |∑ i ∈ s,f i| ≤ 2^(u+d) := by
  apply (abs_sum_le_sum_abs _ _).trans
  apply (sum_le_sum h).trans
  rw [sum_const,nsmul_eq_mul,pow_add,mul_comm]
  have le : (s.card : ℤ) ≤ 2^d := by exact_mod_cast hs.trans Nat.lt_two_pow_self.le
  exact mul_le_mul_of_nonneg_left le (by positivity)

namespace Height

variable {s t n d : ℕ} {p r : ℤ[X]} {q z : ℤ}

theorem mono (h : Height s p q) (hs : s ≤ n) : Height n p q :=
  let le := pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) hs
  ⟨h.1,h.2.1.trans le,fun i => (h.2.2 i).trans le⟩

theorem neg (h : Height s p q) : Height s (-p) q :=
  ⟨h.1,h.2.1,fun i => by rw [coeff_neg,abs_neg]; exact h.2.2 i⟩

theorem add (h : Height s p q) (g : Height t r z) :
    Height (s+t+1) (p*C z + C q*r) (q*z) := by
  refine ⟨mul_pos h.1 g.1,
    (prod_le h.2.1 g.2.1).trans (pow_le_pow_right₀ (by decide) (Nat.le_succ _)), fun i => ?_⟩
  rw [coeff_add,coeff_mul_C,coeff_C_mul]
  exact sum_le (prod_le (h.2.2 i) g.2.1) (prod_le h.2.1 (g.2.2 i))

theorem mul (h : Height s p q) (g : Height t r z) (hd : (p*r).natDegree ≤ d) :
    Height (s+t+(d+1)) (p*r) (q*z) := by
  refine ⟨mul_pos h.1 g.1,
    (prod_le h.2.1 g.2.1).trans (pow_le_pow_right₀ (by decide) (Nat.le_add_right _ _)),
    fun i => ?_⟩
  by_cases hi : i ≤ d
  · rw [coeff_mul]
    apply partial_sum (by rw [Nat.card_antidiagonal]; omega)
    exact fun _ _ => prod_le (h.2.2 _) (g.2.2 _)
  rw [coeff_eq_zero_of_natDegree_lt (hd.trans_lt (lt_of_not_ge hi)),abs_zero]
  positivity

theorem diff (h : Height s p q) (hd : p.natDegree ≤ d) :
    Height (s+(d+1)) (derivative p) q := by
  refine ⟨h.1,h.2.1.trans (pow_le_pow_right₀ (by decide) (Nat.le_add_right _ _)), fun i => ?_⟩
  rw [coeff_derivative]
  by_cases hi : i+1 ≤ d
  · refine prod_le (h.2.2 _) ?_
    rw [abs_of_nonneg (by positivity)]
    exact_mod_cast hi.trans ((Nat.le_succ _).trans Nat.lt_two_pow_self.le)
  rw [coeff_eq_zero_of_natDegree_lt (hd.trans_lt (lt_of_not_ge hi)),zero_mul,abs_zero]
  positivity

/-- Input fractions may be reduced. Reduction cannot increase the
denominator, and the magnitude bound then suffices for the numerator. -/
theorem literal {a : ℚ} (h : Fits s a) : Height (s+s) (C a.num) a.den := by
  have small : |(a.den : ℤ)| ≤ 2^s := by
    obtain ⟨b,t,ht,_,hle,he⟩ := h
    have eq : a = Rat.divInt b t := by
      rw [← Rat.intCast_div_eq_divInt]
      apply Rat.cast_injective (α := ℝ)
      push_cast
      exact (eq_div_iff (by exact_mod_cast ht)).mpr he.symm
    have dvd : (a.den : ℤ) ∣ t := eq.symm ▸ Rat.den_dvd b t
    exact (Int.le_of_dvd (abs_pos.mpr ht) ((abs_dvd_abs _ _).mpr dvd)).trans hle
  have hd : 0 < (a.den : ℤ) := by exact_mod_cast a.den_pos
  refine ⟨hd,small.trans (pow_le_pow_right₀ (by decide) (Nat.le_add_right _ _)),fun i => ?_⟩
  rw [coeff_C]
  split
  · have ha : (a.num : ℝ) = (a : ℝ) * a.den := by
      rw [Rat.cast_def a,div_mul_cancel₀ _ (by exact_mod_cast a.den_ne_zero)]
    have hn : |(a.num : ℝ)| ≤ 2^(s+s) := by
      rw [ha,abs_mul,pow_add]
      exact mul_le_mul h.magnitude (by exact_mod_cast small) (abs_nonneg _) (by positivity)
    exact_mod_cast hn
  · rw [abs_zero]; positivity

end Height

/-- The degree bound keeps the entire tree within a fixed number of
coefficient slots. The derivative conservatively keeps all its slots. -/
inductive Expr
  | lit (a : ℚ)
  | indet
  | neg (p : Expr)
  | plus (p q : Expr)
  | times (p q : Expr)
  | diff (p : Expr)

namespace Expr

def poly : Expr → ℝ[X]
  | lit a => C (a : ℝ)
  | indet => X
  | neg p => -p.poly
  | plus p q => p.poly + q.poly
  | times p q => p.poly * q.poly
  | diff p => derivative p.poly

def den : Expr → ℤ
  | lit a => a.den
  | indet => 1
  | neg p | diff p => p.den
  | plus p q | times p q => p.den * q.den

def num : Expr → ℤ[X]
  | lit a => C a.num
  | indet => X
  | neg p => -p.num
  | plus p q => p.num * C q.den + C p.den * q.num
  | times p q => p.num * q.num
  | diff p => derivative p.num

def degree : Expr → ℕ
  | lit _ => 0
  | indet => 1
  | neg p | diff p => p.degree
  | plus p q => max p.degree q.degree
  | times p q => p.degree + q.degree

def size : Expr → ℕ
  | lit _ | indet => 1
  | neg p | diff p => p.size + 1
  | plus p q | times p q => p.size + q.size + 1

def inputs (b : ℕ) : Expr → Prop
  | lit a => Fits b a
  | indet => True
  | neg p | diff p => p.inputs b
  | plus p q | times p q => p.inputs b ∧ q.inputs b

def Good (b d s : ℕ) (p : Expr) := p.inputs b ∧ p.degree ≤ d ∧ p.size ≤ s

variable (p : Expr)

theorem rational : RationalPoly p.poly := by
  induction p with
  | lit a => exact RationalPoly.const _
  | indet => exact RationalPoly.var
  | plus _ _ h g => exact h.add g
  | times _ _ h g => exact h.mul g
  | diff _ h => exact h.diff
  | neg _ h =>
    simpa only [poly,zero_sub] using RationalPoly.zero.sub h

theorem poly_degree : p.poly.natDegree ≤ p.degree := by
  induction p with
  | lit a => simp [poly,degree]
  | indet => exact natDegree_X_le
  | plus _ _ h g => exact (natDegree_add_le _ _).trans (max_le_max h g)
  | times _ _ h g => exact natDegree_mul_le.trans (Nat.add_le_add h g)
  | diff _ h => exact (natDegree_derivative_le _).trans (Nat.sub_le _ _ |>.trans h)
  | neg _ h => simpa [poly,degree] using h

theorem num_degree : p.num.natDegree ≤ p.degree := by
  induction p with
  | lit a => simp [num,degree]
  | indet => exact natDegree_X_le
  | plus p q h g =>
    refine (natDegree_add_le _ _).trans (max_le_max ?_ ?_)
    · exact (natDegree_mul_C_le _ _).trans h
    · exact (natDegree_C_mul_le _ _).trans g
  | times _ _ h g => exact natDegree_mul_le.trans (Nat.add_le_add h g)
  | diff _ h => exact (natDegree_derivative_le _).trans (Nat.sub_le _ _ |>.trans h)
  | neg _ h => simpa [num,degree] using h

theorem numerator :
    p.num.map (Int.castRingHom ℝ) = C (p.den : ℝ) * p.poly := by
  induction p with
  | lit a =>
    simp only [num,den,poly,map_C,Int.coe_castRingHom,Int.cast_natCast,← C_mul]
    congr 1
    rw [Rat.cast_def a,mul_div_cancel₀ _ (by exact_mod_cast a.den_ne_zero)]
  | indet => simp [num,den,poly]
  | neg p h => simp [num,den,poly,h]
  | times p q h g | plus p q h g =>
    simp only [num,den,poly,Polynomial.map_mul,Polynomial.map_add,map_C,Int.coe_castRingHom,
      Int.cast_mul,C_mul,h,g]
    ring
  | diff p h =>
    rw [num,← derivative_map,h,derivative_C_mul]
    rfl

def width (b d s : ℕ) := s * (b+b+d+2)

variable {p q : Expr} {b d e s t : ℕ}

theorem height (hi : p.inputs b) (hd : p.degree ≤ d) : Height (width b d p.size) p.num p.den := by
  induction p with
  | lit a =>
    simp only [size,num,den,width,one_mul]
    exact (Height.literal hi).mono (by omega)
  | indet =>
    refine ⟨one_pos,by rw [den,abs_one]; exact one_le_pow₀ (by decide),fun i => ?_⟩
    rw [num,coeff_X]
    split
    · rw [abs_one]; exact one_le_pow₀ (by decide)
    · rw [abs_zero]; positivity
  | neg p h =>
    refine (h hi hd).neg.mono ?_
    simp only [width,size,add_mul,one_mul]
    omega
  | diff p h =>
    refine ((h hi hd).diff (p.num_degree.trans hd)).mono ?_
    simp only [width,size,add_mul,one_mul]
    omega
  | plus p q h g =>
    obtain ⟨hp,hq⟩ := max_le_iff.mp hd
    refine ((h hi.1 hp).add (g hi.2 hq)).mono ?_
    simp only [width,size,add_mul,one_mul]
    omega
  | times p q h g =>
    have hp : p.degree ≤ d := le_trans (Nat.le_add_right _ _) hd
    have hq : q.degree ≤ d := le_trans (Nat.le_add_left _ _) hd
    refine ((h hi.1 hp).mul (g hi.2 hq) ((times p q).num_degree.trans hd)).mono ?_
    simp only [width,size,add_mul,one_mul]
    omega

/-- Schoolbook operations on signed integers padded to magnitude at most
two to the given power. Two extra bits allow the sign and the endpoint. -/
def school (w : ℕ) := (w+2)^2

/-- At most two integer operations per pair for a convolution, three per
slot for an addition, one for the denominator. We also charge for copying
the arrays and reading the operator. -/
def charge (d w : ℕ) := 16 * (d+2)^2 * school w

def cost (b d : ℕ) (p : Expr) := p.size * charge d (width b d p.size)

theorem school_mono (h : s ≤ t) : school s ≤ school t := by
  unfold school
  gcongr

theorem width_mono (h : s ≤ t) : width b d s ≤ width b d t :=
  Nat.mul_le_mul_right _ h

theorem cost_bound (h : Good b d s p) : cost b d p ≤ s * charge d (width b d s) := by
  exact Nat.mul_le_mul h.2.2
    (Nat.mul_le_mul_left _ (school_mono (width_mono h.2.2)))

theorem Good.packet (h : Good b d s p) : Height (width b d s) p.num p.den :=
  (height h.1 h.2.1).mono (width_mono h.2.2)

/-- Width sufficient for every node of the tree and for every operand
of a convolution partial sum. -/
inductive Stored (w : ℕ) : Expr → Prop
  | lit {a : ℚ} (h : Height w (lit a).num (lit a).den) : Stored w (lit a)
  | indet (h : Height w indet.num indet.den) : Stored w indet
  | neg {p : Expr} (hp : Stored w p) (h : Height w p.neg.num p.neg.den) : Stored w p.neg
  | diff {p : Expr} (hp : Stored w p) (h : Height w p.diff.num p.diff.den) : Stored w p.diff
  | plus {p q : Expr} (hp : Stored w p) (hq : Stored w q)
      (h : Height w (p.plus q).num (p.plus q).den)
      (term : ∀ i, |p.num.coeff i * q.den| ≤ 2^w ∧ |p.den * q.num.coeff i| ≤ 2^w) :
      Stored w (p.plus q)
  | times {p q : Expr} (hp : Stored w p) (hq : Stored w q)
      (h : Height w (p.times q).num (p.times q).den)
      (term : ∀ i ≤ (p.times q).degree, ∀ S ⊆ antidiagonal i,
        |∑ t ∈ S, p.num.coeff t.1 * q.num.coeff t.2| ≤ 2^w) : Stored w (p.times q)

theorem stored (hi : p.inputs b) (hd : p.degree ≤ d) (hs : p.size ≤ s) :
    Stored (width b d s) p := by
  induction p with
  | lit a => exact .lit (Good.packet ⟨hi,hd,hs⟩)
  | indet => exact .indet (Good.packet ⟨hi,hd,hs⟩)
  | neg p h =>
    exact .neg (h hi hd (le_trans (Nat.le_succ _) hs)) (Good.packet ⟨hi,hd,hs⟩)
  | diff p h =>
    exact .diff (h hi hd (le_trans (Nat.le_succ _) hs)) (Good.packet ⟨hi,hd,hs⟩)
  | plus p q h g =>
    obtain ⟨hp,hq⟩ := max_le_iff.mp hd
    have sz : p.size + q.size + 1 ≤ s := hs
    refine .plus (h hi.1 hp (by omega)) (g hi.2 hq (by omega)) (Good.packet ⟨hi,hd,hs⟩) ?_
    have le : width b d p.size + width b d q.size ≤ width b d s := by
      rw [width,width,← add_mul]
      exact Nat.mul_le_mul_right _ (by omega)
    have bound := pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) le
    have u := height hi.1 hp
    have v := height hi.2 hq
    exact fun i => ⟨(prod_le (u.2.2 i) v.2.1).trans bound,(prod_le u.2.1 (v.2.2 i)).trans bound⟩
  | times p q h g =>
    have hp : p.degree ≤ d := le_trans (Nat.le_add_right _ _) hd
    have hq : q.degree ≤ d := le_trans (Nat.le_add_left _ _) hd
    have sz : p.size + q.size + 1 ≤ s := hs
    refine .times (h hi.1 hp (by omega)) (g hi.2 hq (by omega)) (Good.packet ⟨hi,hd,hs⟩) ?_
    intro i hdi S hS
    have le : width b d p.size + width b d q.size + (d+1) ≤ width b d s := by
      apply le_trans _ (width_mono sz)
      simp only [width,add_mul,one_mul]
      omega
    apply le_trans _ (pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) le)
    have card : S.card ≤ d+1 :=
      (card_le_card hS).trans (by rw [Nat.card_antidiagonal]; exact Nat.succ_le_succ (hdi.trans hd))
    exact partial_sum card fun _ _ => prod_le ((height hi.1 hp).2.2 _) ((height hi.2 hq).2.2 _)

theorem Good.widen (hp : Good b d s p) (hd : d ≤ e) (hs : s ≤ t) :
    Good b e t p := ⟨hp.1,hp.2.1.trans hd,hp.2.2.trans hs⟩

theorem literal {a : ℚ} (h : Fits b a) : Good b 0 1 (lit a) := ⟨h,le_rfl,le_rfl⟩
theorem zero : Good b 0 1 (lit 0) := literal (by simpa using (Fits.zero (b := b)))
theorem one : Good b 0 1 (lit 1) := literal (by simpa using (Fits.one (b := b)))
theorem variable_good : Good b 1 1 indet := ⟨trivial,le_rfl,le_rfl⟩

theorem Good.plus (hp : Good b d s p) (hq : Good b d t q) : Good b d (s+t+1) (p.plus q) :=
  ⟨⟨hp.1,hq.1⟩,max_le hp.2.1 hq.2.1,Nat.succ_le_succ (Nat.add_le_add hp.2.2 hq.2.2)⟩
theorem Good.times (hp : Good b d s p) (hq : Good b e t q) :
    Good b (d+e) (s+t+1) (p.times q) :=
  ⟨⟨hp.1,hq.1⟩,Nat.add_le_add hp.2.1 hq.2.1,Nat.succ_le_succ (Nat.add_le_add hp.2.2 hq.2.2)⟩
theorem Good.neg (hp : Good b d s p) : Good b d (s+1) p.neg :=
  ⟨hp.1,hp.2.1,Nat.succ_le_succ hp.2.2⟩
theorem Good.diff (hp : Good b d s p) : Good b d (s+1) p.diff :=
  ⟨hp.1,hp.2.1,Nat.succ_le_succ hp.2.2⟩

def sub (p q : Expr) := p.plus q.neg

theorem Good.sub (hp : Good b d s p) (hq : Good b d t q) :
    Good b d (s+(t+1)+1) (p.sub q) :=
  hp.plus hq.neg

variable {ι : Type*} (f : ι → Expr)

def plusList : List ι → Expr
  | [] => lit 0
  | i::xs => (f i).plus (plusList xs)

def timesList : List ι → Expr
  | [] => lit 1
  | i::xs => (f i).times (timesList xs)

theorem plusList_good (h : ∀ i, Good b d s (f i)) (xs : List ι) :
    Good b d (xs.length * (s+1) + 1) (plusList f xs) := by
  induction xs with
  | nil => exact zero.widen (Nat.zero_le _) (by simp)
  | cons i xs ih =>
    refine ((h i).plus ih).widen le_rfl ?_
    rw [List.length_cons,Nat.succ_mul]
    omega

theorem timesList_good (h : ∀ i, Good b d s (f i)) (xs : List ι) :
    Good b (xs.length*d) (xs.length * (s+1) + 1) (timesList f xs) := by
  induction xs with
  | nil => exact one.widen (Nat.zero_le _) (by simp)
  | cons i xs ih =>
    refine ((h i).times ih).widen ?_ ?_ <;> rw [List.length_cons,Nat.succ_mul] <;> omega

variable [Fintype ι]

def total := plusList f univ.toList
def product := timesList f univ.toList

theorem total_poly : (total f).poly = ∑ i, (f i).poly := by
  have h (xs : List ι) : (plusList f xs).poly = (xs.map fun i => (f i).poly).sum := by
    induction xs <;> simp [plusList,poly, *]
  rw [total,h,← List.sum_toFinset _ (nodup_toList univ),toList_toFinset]

theorem product_poly : (product f).poly = ∏ i, (f i).poly := by
  have h (xs : List ι) : (timesList f xs).poly = (xs.map fun i => (f i).poly).prod := by
    induction xs <;> simp [timesList,poly, *]
  rw [product,h,← List.prod_toFinset _ (nodup_toList univ),toList_toFinset]

theorem total_good (h : ∀ i, Good b d s (f i)) :
    Good b d (Fintype.card ι * (s+1) + 1) (total f) := by
  simpa only [total,length_toList,card_univ] using plusList_good f h univ.toList

theorem product_good (h : ∀ i, Good b d s (f i)) :
    Good b (Fintype.card ι*d) (Fintype.card ι * (s+1) + 1) (product f) := by
  simpa only [product,length_toList,card_univ] using timesList_good f h univ.toList

variable [DecidableEq ι] (M : ι → ι → Expr)

def det := total fun π : Equiv.Perm ι =>
  let a := product fun i => M (π i) i
  if Equiv.Perm.sign π = 1 then a else a.neg

def detSize (k u : ℕ) := k.factorial * (k*(u+1)+1+1+1) + 1

theorem det_poly :
    (det M).poly = (Matrix.of (fun i j => (M i j).poly)).det := by
  rw [det,total_poly,Matrix.det_apply]
  refine sum_congr rfl fun π _ => ?_
  rcases Int.units_eq_one_or (Equiv.Perm.sign π) with h|h <;>
    simp [h,poly,product_poly]

theorem det_good (h : ∀ i j, Good b d s (M i j)) :
    Good b (Fintype.card ι*d) (detSize (Fintype.card ι) s) (det M) := by
  rw [det,detSize,← Fintype.card_perm]
  apply total_good
  intro π
  have hp := product_good (fun i => M (π i) i) (fun _ => h _ _)
  dsimp only
  split
  · exact hp.widen le_rfl (Nat.le_succ _)
  · exact hp.neg

def cramer (r : ι → Expr) (j : ι) := det fun i a => if a = j then r i else M i a

theorem cramer_poly (r : ι → Expr) (j : ι) :
    (cramer M r j).poly =
      (Matrix.of (fun i a => (M i a).poly)).cramer (fun i => (r i).poly) j := by
  rw [cramer,det_poly,Matrix.cramer_apply]
  congr 1
  ext i a
  rw [Matrix.of_apply,Matrix.updateCol_apply,Matrix.of_apply]
  split <;> rfl

theorem cramer_good {r : ι → Expr} (h : ∀ i j, Good b d s (M i j))
    (g : ∀ i, Good b d s (r i)) (j : ι) :
    Good b (Fintype.card ι*d) (detSize (Fintype.card ι) s) (cramer M r j) := by
  apply det_good
  intro i a
  split
  · exact g i
  · exact h i a

end Expr

end Minlp.LinkingOracle.Work
