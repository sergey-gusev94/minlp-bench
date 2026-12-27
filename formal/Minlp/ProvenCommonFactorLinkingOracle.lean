module

public import Minlp.LinkingModelExact

@[expose] public section

/-!
# Representation sizes in the common-factor linking oracle

For an integer factor, every optimizer produced by a conditional solve has
a rational representation whose size is polynomial in the number of leaves
and the input bit bound, for each fixed number of rows. This includes the
products and the objective. No bound on the number of integers in the box
is needed. The same arithmetic bounds the coefficients used to partition
the scalar domain. Root isolation and its running time lie outside these estimates.
-/

noncomputable section
namespace Minlp.LinkingOracle

/-- Integer numerator and nonzero integer denominator, each of magnitude
at most two to the given power. The fraction need not be reduced. -/
def Fits (b : ℕ) (x : ℝ) : Prop :=
  ∃ a d : ℤ, d ≠ 0 ∧ |a| ≤ 2 ^ b ∧ |d| ≤ 2 ^ b ∧ (a : ℝ) = x * d

namespace Fits

variable {x y : ℝ} {b c : ℕ}

theorem mono (h : Fits b x) (bc : b ≤ c) : Fits c x := by
  obtain ⟨a,d,ne,ha,hd,eq⟩ := h
  have le := pow_le_pow_right₀ (by decide : (1 : ℤ) ≤ 2) bc
  exact ⟨a,d,ne,ha.trans le,hd.trans le,eq⟩

theorem rat (q : ℚ) (hn : |q.num| ≤ 2 ^ b) (hd : q.den ≤ 2 ^ b) : Fits b q := by
  have pos : (0 : ℝ) < q.den := by exact_mod_cast q.den_pos
  refine ⟨q.num,q.den,by exact_mod_cast q.den_ne_zero,hn,?_,?_⟩
  · rw [abs_of_nonneg (by positivity)]
    exact_mod_cast hd
  rw [Rat.cast_def q,Int.cast_natCast,div_mul_cancel₀ _ pos.ne']

theorem integer (a : ℤ) (ha : |a| ≤ 2 ^ b) : Fits b a :=
  ⟨a,1,one_ne_zero,ha,by rw [abs_one]; exact one_le_pow₀ (by decide),by simp⟩

theorem zero : Fits b 0 := by
  simpa using integer 0 (b := b) (by simp)

theorem one : Fits b 1 := by
  simpa using integer 1 (b := b) (by rw [abs_one]; exact one_le_pow₀ (by decide))

theorem magnitude (h : Fits b x) : |x| ≤ 2 ^ b := by
  obtain ⟨a,d,ne,ha,_,eq⟩ := h
  have hd : (1 : ℝ) ≤ |(d : ℝ)| := by exact_mod_cast Int.one_le_abs ne
  apply (le_mul_of_one_le_right (abs_nonneg x) hd).trans
  rw [← abs_mul, ← eq]
  exact_mod_cast ha

theorem neg (h : Fits b x) : Fits b (-x) := by
  obtain ⟨a,d,ne,ha,hd,eq⟩ := h
  exact ⟨-a,d,ne,by rwa [abs_neg],hd,by rw [Int.cast_neg,eq,neg_mul]⟩

theorem abs (h : Fits b x) : Fits b |x| := by
  rcases le_total 0 x with he|he
  · rwa [abs_of_nonneg he]
  rw [abs_of_nonpos he]
  exact h.neg

theorem min (h : Fits b x) (g : Fits b y) : Fits b (min x y) := by
  rcases min_choice x y with eq|eq <;> rwa [eq]

theorem max (h : Fits b x) (g : Fits b y) : Fits b (max x y) := by
  rcases max_choice x y with eq|eq <;> rwa [eq]

private theorem prod_le {a d : ℤ} (ha : |a| ≤ 2 ^ b) (hd : |d| ≤ 2 ^ c) :
    |a*d| ≤ 2 ^ (b+c) := by
  rw [abs_mul,pow_add]
  exact mul_le_mul ha hd (abs_nonneg _) (by positivity)

theorem add (h : Fits b x) (g : Fits c y) : Fits (b+c+1) (x+y) := by
  obtain ⟨a,d,hd,ha,hd',hx⟩ := h
  obtain ⟨u,v,hv,hu,hv',hy⟩ := g
  refine ⟨a*v+d*u,d*v,mul_ne_zero hd hv,?_,?_,?_⟩
  · apply (abs_add_le _ _).trans
    rw [pow_succ,mul_two]
    exact add_le_add (prod_le ha hv') (prod_le hd' hu)
  · exact (prod_le hd' hv').trans (pow_le_pow_right₀ (by decide) (Nat.le_succ _))
  · push_cast
    rw [hx,hy]
    ring

theorem sub (h : Fits b x) (g : Fits c y) : Fits (b+c+1) (x-y) := by
  rw [sub_eq_add_neg]
  exact h.add g.neg

theorem mul (h : Fits b x) (g : Fits c y) : Fits (b+c) (x*y) := by
  obtain ⟨a,d,hd,ha,hd',hx⟩ := h
  obtain ⟨u,v,hv,hu,hv',hy⟩ := g
  refine ⟨a*u,d*v,mul_ne_zero hd hv,prod_le ha hu,prod_le hd' hv',?_⟩
  push_cast
  rw [hx,hy]
  ring

theorem div (h : Fits b x) (g : Fits c y) : Fits (b+c) (x/y) := by
  by_cases hy : y = 0
  · rw [hy,div_zero]
    exact zero
  obtain ⟨a,d,hd,ha,hd',hx⟩ := h
  obtain ⟨u,v,hv,hu,hv',he⟩ := g
  have hn : u ≠ 0 := by
    have : (u : ℝ) ≠ 0 := he.symm ▸ mul_ne_zero hy (by exact_mod_cast hv)
    exact_mod_cast this
  refine ⟨a*v,d*u,mul_ne_zero hd hn,prod_le ha hv',prod_le hd' hu,?_⟩
  push_cast
  rw [hx,he]
  field_simp

variable {ι : Type*}

theorem sum (s : Finset ι) {f : ι → ℝ} (h : ∀ i ∈ s, Fits b (f i)) :
    Fits (s.card * (b+1)) (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => rw [Finset.sum_empty]; exact zero
  | @insert i s hi ih =>
    rw [Finset.sum_insert hi,Finset.card_insert_of_notMem hi,Nat.succ_mul]
    exact ((h i (Finset.mem_insert_self _ _)).add
      (ih fun j hj => h j (Finset.mem_insert_of_mem hj))).mono (by omega)

theorem total [Fintype ι] {f : ι → ℝ} (h : ∀ i, Fits b (f i)) :
    Fits (Fintype.card ι * (b+1)) (∑ i, f i) := by
  simpa only [Finset.card_univ] using sum Finset.univ (fun i _ => h i)

private theorem prod (s : Finset ι) {f : ι → ℝ} (h : ∀ i, Fits b (f i)) :
    Fits (s.card * b) (∏ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => rw [Finset.prod_empty]; exact one
  | @insert i s hi ih =>
    rw [Finset.prod_insert hi,Finset.card_insert_of_notMem hi,Nat.succ_mul]
    exact ((h i).mul ih).mono (by omega)

def detBits (k h : ℕ) := k.factorial * (k*h+1)

theorem det [Fintype ι] [DecidableEq ι] {A : Matrix ι ι ℝ}
    (h : ∀ i j, Fits b (A i j)) : Fits (detBits (Fintype.card ι) b) A.det := by
  rw [Matrix.det_apply,detBits,← Fintype.card_perm]
  apply total
  intro σ
  have hm := prod Finset.univ (fun i => h (σ i) i)
  rw [Finset.card_univ] at hm
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hs|hs
  · simpa [hs] using hm
  · simpa [hs] using hm.neg

end Fits

namespace Model

variable {I J : Type*} {m : Model I J} {b : ℕ} {x : ℝ}

/-- An input size bound for the rational data. -/
structure DataSize (m : Model I J) (b : ℕ) : Prop where
  a : Fits b m.a
  bnd : Fits b m.b
  l : ∀ j, Fits b (m.l j)
  u : ∀ j, Fits b (m.u j)
  p : ∀ j, Fits b (m.p j)
  q : ∀ j, Fits b (m.q j)
  A : ∀ i j, Fits b (m.A i j)
  B : ∀ i j, Fits b (m.B i j)
  c : ∀ i, Fits b (m.c i)
  d : ∀ i, Fits b (m.d i)
  α : Fits b m.α
  β : ∀ j, Fits b (m.β j)
  γ : ∀ j, Fits b (m.γ j)

/-- Includes the slack bounds, which sum the contributions of all leaves. -/
def boxBits (n b : ℕ) := b + (b+b) + 1 + n * (b+b+(b+b)+1+1) + 1 + 0 + 1

def rhsBits (n k b : ℕ) :=
  let r := boxBits n b
  r + (n+k) * (r+r+1) + 1

def leafBits (n k b : ℕ) :=
  let d := Fits.detBits k (rhsBits n k b)
  boxBits n b + (d+d)

def outputBits (n k b : ℕ) :=
  let w := b + leafBits n k b
  w + (b+b + n * (b+w+(b+w)+1+1) + 1)

namespace DataSize

theorem int_factor (h : m.DataSize b) (hx : x ∈ Set.Icc (m.a : ℝ) m.b)
    (hi : allowed true x) : Fits b x := by
  obtain ⟨z,rfl⟩ := hi rfl
  apply Fits.integer
  have : |(z : ℝ)| ≤ 2^b := (abs_le_max_abs_abs hx.1 hx.2).trans
    (max_le h.a.magnitude h.bnd.magnitude)
  exact_mod_cast this

variable [Fintype J]

theorem slack (h : m.DataSize b) (i : I) : Fits (boxBits (Fintype.card J) b) (m.cap i) := by
  simp only [cap, Rat.cast_add, Rat.cast_mul, Rat.cast_sum, Rat.cast_abs,
    Rat.cast_max, Rat.cast_one]
  exact (((h.c i).abs.add ((h.d i).abs.mul (h.a.abs.max h.bnd.abs))).add
    (Fits.total fun j => ((h.A i j).abs.mul ((h.l j).abs.max (h.u j).abs)).add
      ((h.B i j).abs.mul ((h.p j).abs.max (h.q j).abs)))).add (Fits.one (b := 0))

theorem box (h : m.DataSize b) (hx : Fits b x) (j : J ⊕ I) :
    Fits (boxBits (Fintype.card J) b) (m.lo x j) ∧
    Fits (boxBits (Fintype.card J) b) (m.hi x j) := by
  cases j with
  | inr i => exact ⟨Fits.zero,h.slack i⟩
  | inl j =>
    have le : b+b ≤ boxBits (Fintype.card J) b := by unfold boxBits; omega
    have hl := (h.l j).mono ((Nat.le_add_right b b).trans le)
    have hu := (h.u j).mono ((Nat.le_add_right b b).trans le)
    have hp := ((h.p j).div hx).mono le
    have hq := ((h.q j).div hx).mono le
    simp only [lo,hi,Sum.elim_inl,lower,upper]
    split
    · exact ⟨hl,hu⟩
    exact ⟨hl.max (hp.min hq),hu.min (hp.max hq)⟩

variable [Fintype I] [DecidableEq I]

theorem solution (h : m.DataSize b) (hx : Fits b x) {z : J ⊕ I → ℝ}
    (hz : z ∈ candidates m.M m.cost x (fun i => (m.h i).eval x) (m.lo x) (m.hi x)) :
    ∀ j, Fits (leafBits (Fintype.card J) (Fintype.card I) b) (z j) := by
  obtain ⟨σ, _, rfl⟩ := Finset.mem_image.mp hz
  let n := Fintype.card J
  let k := Fintype.card I
  let r := boxBits n b
  let R := rhsBits n k b
  let B := basisMat (fun i j => (m.M i j).eval x) σ
  let v := fixedBounds m.M m.cost x (m.lo x) (m.hi x) σ
  let rhs := fun i => (m.h i).eval x - ∑ j, (m.M i j).eval x * v j
  have low : b + (b+b) + 1 ≤ r := by unfold r boxBits; omega
  have le : r ≤ R := (Nat.le_add_right r _).trans (Nat.le_succ _)
  have hm (i : I) (j : J ⊕ I) : Fits r ((m.M i j).eval x) := by
    cases j with
    | inl j =>
      simp only [M,Sum.elim_inl,eval_affine]
      exact ((h.A i j).add ((h.B i j).mul hx)).mono low
    | inr j =>
      simp only [M,Sum.elim_inr]
      split
      · rw [Polynomial.eval_one]; exact Fits.one
      rw [Polynomial.eval_zero]; exact Fits.zero
  have hv (j : J ⊕ I) : Fits r (v j) := by
    unfold v fixedBounds
    split
    · exact Fits.zero
    split
    · exact (h.box hx j).1
    exact (h.box hx j).2
  have hr (i : I) : Fits R (rhs i) := by
    have hb : Fits r ((m.h i).eval x) := by
      rw [Model.h,eval_affine]
      exact ((h.c i).add ((h.d i).mul hx)).mono low
    have hs := Fits.total fun j => (hm i j).mul (hv j)
    rw [Fintype.card_sum] at hs
    exact hb.sub hs
  have hB (i j : I) : Fits R (B i j) := (hm i (σ j)).mono le
  intro j
  change Fits _ (Function.extend σ (fun a => B.cramer rhs a / B.det) v j)
  by_cases hj : j ∈ Set.range σ
  · obtain ⟨a,rfl⟩ := hj
    rw [σ.injective.extend_apply,Matrix.cramer_apply]
    have hc (i j : I) : Fits R (B.updateCol a rhs i j) := by
      rw [Matrix.updateCol_apply]
      split
      · exact hr i
      exact hB i j
    exact ((Fits.det hc).div (Fits.det hB)).mono (Nat.le_add_left _ _)
  rw [Function.extend_apply' _ _ _ hj]
  exact (hv j).mono (Nat.le_add_right _ _)

/-- The size estimate holds at any rational scalar of the given size,
including a rational sample from a constant interval. -/
theorem solve_size (h : m.DataSize b) (hx : Fits b x)
    {t : Point J} (ht : t ∈ m.solveAt x) :
    m.values (Fits (outputBits (Fintype.card J) (Fintype.card I) b)) t := by
  unfold solveAt at ht
  split at ht
  next =>
    obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp ht
    let n := Fintype.card J
    let k := Fintype.card I
    let w := b + leafBits n k b
    have hw (j : J) : Fits w (x * z (.inl j)) := hx.mul (h.solution hx hz _)
    have hy (j : J) : Fits w (z (.inl j)) :=
      (h.solution hx hz _).mono (Nat.le_add_left _ _)
    have le : w ≤ outputBits n k b := Nat.le_add_right _ _
    exact ⟨hx.mono ((Nat.le_add_right _ _).trans le),fun j => (hy j).mono le,
      fun j => (hw j).mono le, ((h.α.mul hx).add (Fits.total fun j =>
        ((h.β j).mul (hy j)).add ((h.γ j).mul (hw j)))).mono (Nat.le_add_left _ _)⟩
  simp at ht

/-- Integers inside the encoded box need no more bits than the endpoint
bound. Apply the size estimate to every point returned by the oracle. -/
theorem integer_optimum (h : m.DataSize b) :
    m.original true = ∅ ∨ ∃ t ∈ m.original true,
      m.values (Fits (outputBits (Fintype.card J) (Fintype.card I) b)) t ∧
      IsMinOn m.pay (m.original true) t ∧
      IsMinOn m.pay (convexHull ℝ (m.original true)) t := by
  obtain ⟨B,E,cover,_,_,valid,empty,opt⟩ := m.oracle true
  rcases (m.pool (tests B E true)).eq_empty_or_nonempty with he|hn
  · exact .inl (empty.mp he)
  obtain ⟨t,ht,best⟩ := Finset.exists_min_image _ m.pay hn
  obtain ⟨p,hp,hs⟩ := Finset.mem_biUnion.mp ht
  have a := cover.valid hp
  exact .inr ⟨t,(valid t ht).1,h.solve_size (h.int_factor a.1 a.2.1) hs,opt t ht best⟩

end DataSize
end Model

open Polynomial

/-- Coefficients through order d. Truncation allows a uniform bound on the
number of terms in every convolution, including intermediate products. -/
def Sized (d b : ℕ) (p : ℝ[X]) := ∀ i ≤ d, Fits b (p.coeff i)

namespace Sized

variable {b c d : ℕ} {p q : ℝ[X]}

theorem all (h : Sized d b p) (hp : p.natDegree ≤ d) (i : ℕ) : Fits b (p.coeff i) := by
  rcases le_or_gt i d with le|gt
  · exact h i le
  rw [coeff_eq_zero_of_natDegree_lt (hp.trans_lt gt)]
  exact Fits.zero

theorem mono (h : Sized d b p) (bc : b ≤ c) : Sized d c p :=
  fun i hi => (h i hi).mono bc

theorem trunc (h : Sized (d+1) b p) : Sized d b p :=
  fun i hi => h i (hi.trans (Nat.le_succ _))

theorem zero : Sized d b 0 := by
  intro i _
  rw [coeff_zero]
  exact Fits.zero

theorem one : Sized d b 1 := by
  intro i _
  rw [coeff_one]
  split
  · exact Fits.one
  exact Fits.zero

theorem var : Sized d b X := by
  intro i _
  rw [coeff_X]
  split
  · exact Fits.one
  exact Fits.zero

theorem affine {r s : ℚ} (hr : Fits b r) (hs : Fits b s) :
    Sized d b (Model.affine r s) := by
  intro i _
  rw [Model.affine,coeff_add,coeff_C,coeff_C_mul_X]
  split_ifs <;> simp_all only [zero_add, add_zero] <;> first | omega | exact Fits.zero

theorem add (h : Sized d b p) (g : Sized d c q) : Sized d (b+c+1) (p+q) := by
  intro i hi
  rw [coeff_add]
  exact (h i hi).add (g i hi)

theorem sub (h : Sized d b p) (g : Sized d c q) : Sized d (b+c+1) (p-q) := by
  intro i hi
  rw [coeff_sub]
  exact (h i hi).sub (g i hi)

theorem neg (h : Sized d b p) : Sized d b (-p) := by
  intro i hi
  rw [coeff_neg]
  exact (h i hi).neg

def conv (d b c : ℕ) := (d+1)*(b+c+1)

theorem mul (h : Sized d b p) (g : Sized d c q) : Sized d (conv d b c) (p*q) := by
  intro i hi
  rw [coeff_mul]
  refine (Fits.sum _ (b := b+c) ?_).mono ?_
  · intro t ht
    have eq := Finset.mem_antidiagonal.mp ht
    exact (h t.1 (by omega)).mul (g t.2 (by omega))
  rw [Finset.Nat.card_antidiagonal]
  exact Nat.mul_le_mul_right _ (Nat.succ_le_succ hi)

theorem diff (h : Sized (d+1) b p) : Sized d (b+(d+1)) (derivative p) := by
  intro i hi
  rw [coeff_derivative]
  apply (h (i+1) (Nat.succ_le_succ hi)).mul
  have le : i+1 ≤ (2 : ℕ)^(d+1) := (Nat.succ_le_succ hi).trans (Nat.lt_two_pow_self).le
  have he : |((i+1 : ℕ) : ℤ)| ≤ 2^(d+1) := by
    rw [abs_of_nonneg (by positivity)]
    exact_mod_cast le
  simpa using Fits.integer _ he

variable {ι : Type*}

theorem total [Fintype ι] {f : ι → ℝ[X]} (h : ∀ i, Sized d b (f i)) :
    Sized d (Fintype.card ι * (b+1)) (∑ i, f i) := by
  intro j hj
  rw [finsetSum_coeff]
  exact Fits.total fun i => h i j hj

def prodBits (d b : ℕ) : ℕ → ℕ
  | 0 => 0
  | k+1 => conv d b (prodBits d b k)

private theorem prod (s : Finset ι) {f : ι → ℝ[X]} (h : ∀ i, Sized d b (f i)) :
    Sized d (prodBits d b s.card) (∏ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => rw [Finset.prod_empty]; exact one
  | @insert i s hi ih =>
    rw [Finset.prod_insert hi,Finset.card_insert_of_notMem hi,prodBits]
    exact (h i).mul ih

def detBits (d k b : ℕ) := k.factorial * (prodBits d b k + 1)

theorem det [Fintype ι] [DecidableEq ι] {A : Matrix ι ι ℝ[X]}
    (h : ∀ i j, Sized d b (A i j)) : Sized d (detBits d (Fintype.card ι) b) A.det := by
  rw [Matrix.det_apply,detBits,← Fintype.card_perm]
  apply total
  intro σ
  have hm := prod Finset.univ (fun i => h (σ i) i)
  rw [Finset.card_univ] at hm
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hs|hs
  · simpa [hs] using hm
  · simpa [hs] using hm.neg

theorem cramer [Fintype ι] [DecidableEq ι] {A : Matrix ι ι ℝ[X]} {r : ι → ℝ[X]}
    (h : ∀ i j, Sized d b (A i j)) (hr : ∀ i, Sized d b (r i)) (j : ι) :
    Sized d (detBits d (Fintype.card ι) b) (A.cramer r j) := by
  rw [Matrix.cramer_apply]
  apply det
  intro i a
  rw [Matrix.updateCol_apply]
  split
  · exact hr i
  exact h i a

end Sized

namespace Model

open Sized
open scoped Classical
variable {I J : Type*} [Fintype J] {m : Model I J} {b d : ℕ}

omit [Fintype J] in
private theorem DataSize.form (h : m.DataSize b) (j : J)
    {p : ℝ[X]} (hp : p ∈ m.forms j) : Sized d b p := by
  have hz : Fits b ((0 : ℚ) : ℝ) := by rw [Rat.cast_zero]; exact Fits.zero
  simp only [forms, Finset.mem_insert, Finset.mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl
  · exact Sized.affine hz (h.l j)
  · exact Sized.affine hz (h.u j)
  · exact Sized.affine (h.p j) hz
  exact Sized.affine (h.q j) hz

theorem DataSize.initial_coefficients (h : m.DataSize b) {p : ℝ[X]}
    (hp : p ∈ m.initialTests) (i : ℕ) : Fits (b+b+1) (p.coeff i) := by
  refine Sized.all ?_ (m.test_props p hp).1 i
  rcases Finset.mem_insert.mp hp with rfl|hp
  · exact Sized.var
  obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hp
  obtain ⟨⟨f,g⟩,hg,rfl⟩ := Finset.mem_image.mp hj
  obtain ⟨hf,hg⟩ := Finset.mem_product.mp hg
  exact (h.form j hf).sub (h.form j hg)

/-- The numerators of the bounds selected on an initial open interval. -/
def choice (m : Model I J) (L : J ⊕ I → ℝ[X]) : Prop :=
  (∀ j, L (.inl j) ∈ m.forms j) ∧
  ∀ i, L (.inr i) = 0 ∨ L (.inr i) = affine 0 (m.cap i)

private theorem DataSize.choice_size (h : m.DataSize b)
    {L : J ⊕ I → ℝ[X]} (hl : m.choice L) (j : J ⊕ I) :
    Sized d (boxBits (Fintype.card J) b) (L j) := by
  cases j with
  | inl j => exact (h.form j (hl.1 j)).mono (by unfold boxBits; omega)
  | inr i =>
    rcases hl.2 i with eq|eq
    · rw [eq]; exact Sized.zero
    rw [eq]
    exact Sized.affine (by rw [Rat.cast_zero]; exact Fits.zero) (h.slack i)

variable [Fintype I] [DecidableEq I]

omit [Fintype J] [Fintype I] in
private theorem DataSize.matrix_size (h : m.DataSize b) (i : I) (j : J ⊕ I) :
    Sized d b (m.M i j) := by
  cases j with
  | inl j => exact Sized.affine (h.A i j) (h.B i j)
  | inr j =>
    simp only [M,Sum.elim_inr]
    split
    · exact Sized.one
    exact Sized.zero

omit [Fintype J] [Fintype I] [DecidableEq I] in
private theorem DataSize.cost_size (h : m.DataSize b) (j : J ⊕ I) :
    Sized d b (m.cost j) := by
  cases j with
  | inl j => exact Sized.affine (h.β j) (h.γ j)
  | inr => exact Sized.zero

def signBits (k b : ℕ) :=
  let a := detBits (k+1) k b
  let t := conv (k+1) a (b+0+1)
  a + (t + k*(t+1) + 1)

/-- Includes all perturbation orders, even for a degenerate basis. -/
theorem DataSize.sign_coefficients (h : m.DataSize b) (σ : I ↪ J ⊕ I)
    {p : ℝ[X]} (hp : p ∈ redTests m.M m.cost σ) (i : ℕ) :
    Fits (signBits (Fintype.card I) b) (p.coeff i) := by
  have hm (i : I) (j : J ⊕ I) : (m.M i j).natDegree ≤ 1 := by
    cases j with
    | inl => exact degree_affine _ _
    | inr =>
      simp only [M,Sum.elim_inr]
      split <;> simp
  have hc (j : J ⊕ I) : (m.cost j).natDegree ≤ 1 := by
    cases j with
    | inl => exact degree_affine _ _
    | inr => simp [cost]
  refine Sized.all ?_ (redTests_degree _ _ _ hm hc p hp) i
  let d := Fintype.card I + 1
  have hb (i a : I) : Sized d b (basisMat m.M σ i a) := h.matrix_size i (σ a)
  rcases Finset.mem_insert.mp hp with rfl|hj
  · exact (Sized.det hb).mono (Nat.le_add_right _ _)
  obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hj
  obtain ⟨t,_,rfl⟩ := Finset.mem_image.mp hj
  have ht (a : J ⊕ I) : Sized d (b+0+1) (costCoeff m.cost a t) := by
    unfold costCoeff
    apply Sized.add (b := b) (c := 0)
    · split
      · exact h.cost_size a
      exact Sized.zero
    split
    · exact Sized.one
    exact Sized.zero
  exact (((Sized.det hb).mul (ht j)).sub (Sized.total fun a =>
    (Sized.cramer hb (fun i => h.matrix_size i j) a).mul (ht (σ a)))).mono (Nat.le_add_left _ _)

def basicBits (d k n b : ℕ) :=
  let r := conv d 0 b + n * (conv d b b + 1) + 1
  detBits d k (b+r)

def testBits (d k n b : ℕ) :=
  let a := detBits d k b
  conv d 0 a + (basicBits d k n b + conv d a b + 1)

def valueBits (d k n b : ℕ) :=
  let a := detBits d k b
  let e := conv d b (conv d 0 a)
  let y := conv d b (basicBits d k n b)
  let z := conv d b (conv d a b)
  e + k * (y+1) + 1 + n * (z+1) + 1

def stationaryBits (k n b : ℕ) :=
  let d := 2*k+2
  let P := valueBits (d+1) k n b
  let Q := conv (d+1) 0 (detBits (d+1) k b)
  conv d (P+(d+1)) Q + conv d P (Q+(d+1)) + 1

private theorem bound_sizes {K : Type*} [Fintype K] (D : Cell I K) (σ : I ↪ K)
    (s : K → Prop) (hd : Fintype.card I + 1 ≤ d)
    (den : Sized d b (D.basis σ s).denominator)
    (lo : ∀ i, Sized d b ((D.basis σ s).residual i (D.L (σ i))))
    (hi : ∀ i, Sized d b ((D.basis σ s).residual i (D.U (σ i)))) :
    ∀ p ∈ D.boundTests σ s, ∀ i, Fits b (p.coeff i) := by
  intro p hp i
  refine Sized.all ?_ ((D.boundTests_degree σ s p hp).trans hd) i
  rcases Finset.mem_insert.mp hp with rfl|hp
  · exact den
  rcases Finset.mem_union.mp hp with l|u
  · obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp l
    exact lo a
  obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp u
  exact hi a

/-- Explicit coefficient bounds for the feasibility tests, basic
coordinates, objective and stationary polynomial of a basis. -/
def BasisSize {K : Type*} [Fintype K] (D : Cell I K) (σ : I ↪ K) (s : K → Prop) (r : ℕ) :=
    let k := Fintype.card I
    let n := Fintype.card {j : K // j ∉ Set.range σ}
    let B := D.basis σ s
    let d := 2*k+2+1
    (∀ p ∈ D.boundTests σ s, ∀ i, Fits (testBits d k n r) (p.coeff i)) ∧
    (∀ a i, Fits (basicBits d k n r) ((B.basic a).coeff i)) ∧
    (∀ i, Fits (valueBits d k n r) (B.numerator.coeff i)) ∧
    ∀ l u (reg : ∀ x ∈ Set.Ioo l u, B.denominator.eval x ≠ 0) i,
      Fits (stationaryBits k n r) ((B.piece l u reg).stationary.coeff i)

private theorem basis_size {K : Type*} [Fintype K] (D : Cell I K) (σ : I ↪ K)
    (s : K → Prop) (r : ℕ) :
    let d := 2*Fintype.card I+2+1
    (∀ i j, Sized d r (D.M i j)) → (∀ j, Sized d r (D.c j)) →
    (∀ i, Sized d r (D.h i)) → Sized d r D.e →
    (∀ j, Sized d r (D.L j)) → (∀ j, Sized d r (D.U j)) →
    BasisSize D σ s r := by
  intro d mat cost hh he hl hu
  unfold BasisSize
  intro k n B _
  have hb (i a : I) : Sized d r (B.M i a) := mat i (σ a)
  have hr (j : {j : K // j ∉ Set.range σ}) : Sized d r (B.r j) := by
    simp only [B,Cell.basis]
    split
    · exact hl _
    exact hu _
  have ha := Sized.det hb
  have den : Sized d (conv d 0 (detBits d k r)) B.denominator := Sized.var.mul ha
  have basic (i : I) : Sized d (basicBits d k n r) (B.basic i) := by
    refine Sized.cramer (fun i a => (hb i a).mono (Nat.le_add_right _ _)) (fun i => ?_) i
    have rhs : Sized d r (B.h i) := hh i
    exact (((Sized.var (b := 0)).mul rhs).sub (Sized.total fun j =>
      (mat i j.val).mul (hr j))).mono (Nat.le_add_left _ _)
  have hd : Fintype.card I + 2 ≤ d := by unfold d; omega
  have residual (a : I) {p : ℝ[X]} (hp : Sized d r p) :
      Sized d (testBits d k n r) (B.residual a p) := by
    unfold Basis.residual testBits
    exact ((basic a).sub (ha.mul hp)).mono (Nat.le_add_left _ (conv d 0 (detBits d k r)))
  refine ⟨bound_sizes D σ s ((Nat.le_succ _).trans hd)
    (den.mono (Nat.le_add_right _ _))
    (fun a => residual a (hl (σ a)))
    (fun a => residual a (hu (σ a))),
    fun a => (basic a).all ((B.basic_degree a).trans ((Nat.le_succ _).trans hd)), ?_⟩
  have e : Sized d r B.e := he
  have num : Sized d (valueBits d k n r) B.numerator :=
    ((e.mul den).add (Sized.total fun i => (cost (σ i)).mul (basic i))).add
      (Sized.total fun j => (cost j.val).mul (ha.mul (hr j)))
  refine ⟨num.all (B.numerator_degree.trans hd), ?_⟩
  intro l u reg i
  refine Sized.all ?_ ((B.piece l u reg).degree_bound B.numerator_degree B.denominator_degree) i
  exact (num.diff.mul den.trunc).sub (num.trunc.mul den.diff)

/-- For every choice of affine bound numerators from the model, the
feasibility tests and derivative numerator have bounded coefficients.
The determinant expansion depends on k and the convolution orders are
at most 2k+3. All remaining sums have at most n+k terms. -/
theorem DataSize.basis_coefficients (h : m.DataSize b) (D : Cell I (J ⊕ I))
    (hm : D.M = m.M) (hc : D.c = m.cost) (he : D.e = m.offset) (hh : D.h = m.h)
    (hl : m.choice D.L) (hu : m.choice D.U)
    (σ : I ↪ J ⊕ I) (s : J ⊕ I → Prop) :
    BasisSize D σ s (boxBits (Fintype.card J) b) := by
  have le : b ≤ boxBits (Fintype.card J) b := by unfold boxBits; omega
  refine basis_size D σ s _ ?_ ?_ ?_ ?_ (h.choice_size hl) (h.choice_size hu)
  · intro i j
    rw [hm]
    exact (h.matrix_size i j).mono le
  · intro j
    rw [hc]
    exact (h.cost_size j).mono le
  · intro i
    rw [hh]
    exact (Sized.affine (h.c i) (h.d i)).mono le
  · rw [he]
    exact (Sized.affine (by rw [Rat.cast_zero]; exact Fits.zero) h.α).mono le

end Model
end Minlp.LinkingOracle
