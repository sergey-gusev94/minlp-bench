module

public import Minlp.PartitionPatternsSafety

@[expose] public section

/-!
# Affine checks and redundancy deletion in SCIP

The direct activity bound counts rounded products and sums in arbitrary
order. Column substitution, comparison paths and one-sided drift on the
deletion box give the allowances of the SCIP affine premises lemma.
-/

noncomputable section
namespace Minlp.SafetyAffine

open Finset

variable {ι : Type*}

section Arithmetic

/-- The error model for a single finite, unclipped operation. -/
def Rounded (u η x y : ℝ) := |y-x| ≤ u * |x| + η

/-- A sum of signed real inputs, indexed by operation count, exact sum,
sum of input magnitudes and computed result. Rounding an input models
a rounded product. Rounding after an exact sum models an add or FMA. -/
inductive SumEval (u η : ℝ) : ℕ → ℝ → ℝ → ℝ → Prop
  | input (x : ℝ) : SumEval u η 0 x |x| x
  | round {k a M x y} (prev : SumEval u η k a M x) (op : Rounded u η x y) :
      SumEval u η (k+1) a M y
  | add {k l a b M N x y} (p : SumEval u η k a M x) (q : SumEval u η l b N y) :
      SumEval u η (k+l) (a+b) (M+N) (x+y)

variable {u η a M x : ℝ} {k : ℕ}

private theorem SumEval.invariant (h : SumEval u η k a M x)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hk : k*u < 1) :
    |a| ≤ M ∧ (1-k*u) * |x-a| ≤ k * (u*M+η) := by
  induction h with
  | input x => simp
  | @round k a M x y prev op ih =>
    push_cast at hk ⊢
    obtain ⟨ha,hx⟩ := ih (by linarith only [hk,hu])
    refine ⟨ha,?_⟩
    have hm := (abs_nonneg _).trans ha
    have hv : |x| ≤ |x-a| + M := by
      simpa only [sub_add_cancel] using
        (abs_add_le (x-a) a).trans (add_le_add_right ha _)
    have hxy : |y-a| ≤ (1+u)*|x-a| + (u*M+η) := by
      unfold Rounded at op
      linarith only [abs_sub_le y x a, op, mul_le_mul_of_nonneg_left hv hu]
    calc
      _ ≤ (1-((k:ℝ)+1)*u) * ((1+u)*|x-a| + (u*M+η)) :=
        mul_le_mul_of_nonneg_left hxy (sub_nonneg.mpr hk.le)
      _ ≤ (1-(k:ℝ)*u) * |x-a| + (u*M+η) := by
        rw [mul_add, ← mul_assoc]
        refine add_le_add (mul_le_mul_of_nonneg_right ?_ (abs_nonneg _))
          (mul_le_of_le_one_left (by positivity) (by nlinarith))
        nlinarith [mul_nonneg (show (0:ℝ) ≤ k by positivity) (sq_nonneg u)]
      _ ≤ _ := by nlinarith only [hx]
  | @add k l a b M N x y p q ih iq =>
    push_cast at hk ⊢
    have hu₁ := mul_nonneg (show (0:ℝ) ≤ k by positivity) hu
    have hu₂ := mul_nonneg (show (0:ℝ) ≤ l by positivity) hu
    obtain ⟨ha,hx⟩ := ih (by linarith only [hk,hu₂])
    obtain ⟨hb,hy⟩ := iq (by linarith only [hk,hu₁])
    have hm := (abs_nonneg _).trans ha
    have hn := (abs_nonneg _).trans hb
    refine ⟨(abs_add_le a b).trans (add_le_add ha hb),?_⟩
    rw [add_sub_add_comm]
    calc
      _ ≤ (1-((k:ℝ)+l)*u) * (|x-a| + |y-b|) :=
        mul_le_mul_of_nonneg_left (abs_add_le _ _) (sub_nonneg.mpr hk.le)
      _ ≤ (1-(k:ℝ)*u) * |x-a| + (1-(l:ℝ)*u) * |y-b| := by
        rw [mul_add]
        exact add_le_add (mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _))
          (mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _))
      _ ≤ _ := by
        linarith only [hx,hy,mul_nonneg hu₁ hn,mul_nonneg hu₂ hm]

private theorem SumEval.estimate {q : ℕ} {B : ℝ} (h : SumEval u η k a M x)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hM : M ≤ B) (count : k ≤ q) (hq : q*u < 1/2) :
    (1-q*u)*|x-a| ≤ k * (u*B+η) := by
  have hle : (k:ℝ) ≤ q := by exact_mod_cast count
  have hku := mul_le_mul_of_nonneg_right hle hu
  have hx := (h.invariant hu he (by linarith)).2
  exact (mul_le_mul_of_nonneg_right (sub_le_sub_left hku _) (abs_nonneg _)).trans <|
    hx.trans (mul_le_mul_of_nonneg_left (add_le_add_left (mul_le_mul_of_nonneg_left hM hu) _)
      (by positivity))

private theorem finish_estimate {q : ℕ} {B e : ℝ} (hu : 0 ≤ u) (he : 0 ≤ η)
    (hB : 0 ≤ B) (count : k ≤ q) (hq : q*u < 1/2) (h : (1-q*u)*e ≤ k * (u*B+η)) :
    e ≤ (q*u/(1-q*u))*B + 2*q*η := by
  have hle : (k:ℝ) ≤ q := by exact_mod_cast count
  have hv := h.trans (mul_le_mul_of_nonneg_right hle (by positivity))
  have hd : 0 < 1-q*u := by linarith
  rw [← sub_le_iff_le_add, div_mul_eq_mul_div, le_div_iff₀ hd]
  linarith only [hv,mul_le_mul_of_nonneg_right hq.le (show 0 ≤ q*η by positivity)]

/-- The accumulated underflow term is at most twice the operation count
times the single-operation underflow allowance. -/
theorem SumEval.error {q : ℕ} {B : ℝ} (h : SumEval u η k a M x)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hM : M ≤ B) (count : k ≤ q) (hq : q*u < 1/2) :
    |x-a| ≤ (q*u/(1-q*u))*B + 2*q*η := by
  have hle : (k:ℝ) ≤ q := by exact_mod_cast count
  have hku := mul_le_mul_of_nonneg_right hle hu
  have ha := (h.invariant hu he (by linarith)).1
  exact finish_estimate hu he ((abs_nonneg _).trans (ha.trans hM)) count hq
    (h.estimate hu he hM count hq)

/-- Products or a constant, summed with arbitrary parenthesization. A
leaf may be exact, so a fused multiply-add is covered as well. -/
inductive Direct [DecidableEq ι] (u η : ℝ) (v : ι → ℝ) : Finset ι → ℝ → Prop
  | term (i : ι) {x : ℝ} (h : Rounded u η (v i) x) : Direct u η v {i} x
  | plus {S T x y z} (p : Direct u η v S x) (q : Direct u η v T y)
      (hd : Disjoint S T) (h : Rounded u η (x+y) z) : Direct u η v (S ∪ T) z

variable [DecidableEq ι] {v : ι → ℝ} {S : Finset ι}

theorem Direct.operations (h : Direct u η v S x) :
    ∃ k : ℕ, k+1 ≤ 2*S.card ∧ SumEval u η k (∑ i ∈ S, v i) (∑ i ∈ S, |v i|) x := by
  induction h with
  | term i h =>
    refine ⟨1,by simp,?_⟩
    rw [sum_singleton, sum_singleton]
    exact (SumEval.input _).round h
  | plus p q hd op ih iq =>
    obtain ⟨k,hk,hx⟩ := ih
    obtain ⟨l,hl,hy⟩ := iq
    rw [card_union_of_disjoint hd, sum_union hd, sum_union hd]
    exact ⟨k+l+1,by omega,(hx.add hy).round op⟩

/-- At most n products and one row constant, including the possible
extra rounding of the final activity. A zero constant is permitted. -/
theorem Direct.error {n : ℕ} {y : ℝ} (h : Direct u η v S x)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hm : ∑ i ∈ S, |v i| ≤ M) (hc : S.card ≤ n+1)
    (last : Rounded u η x y) (hq : ((2*n+2 : ℕ) : ℝ)*u < 1/2) :
    |y - ∑ i ∈ S, v i| ≤
      (((2*n+2 : ℕ) : ℝ)*u/(1-((2*n+2 : ℕ) : ℝ)*u))*M + 2*((2*n+2 : ℕ) : ℝ)*η := by
  obtain ⟨k,hk,e⟩ := h.operations
  exact (e.round last).error hu he hm (by omega) hq

/-- For reported LP activities the host supplies the error on the same
column values. The final addition of the row constant is charged here. -/
theorem host_error {g c z A : ℝ} (hu : 0 ≤ u) (h : |x-g| ≤ A)
    (hm : |g| + |c| ≤ M) (last : Rounded u η (x+c) z) :
    |z-(g+c)| ≤ A + u*(M+A) + η := by
  have hsum : |x+c| ≤ M+A := by
    have hx : |x| ≤ |x-g| + |g| := by simpa using abs_add_le (x-g) g
    linarith only [hx, h, hm, abs_add_le x c]
  have hc := abs_sub_le z (x+c) (g+c)
  rw [add_sub_add_right_eq_sub] at hc
  unfold Rounded at last
  linarith only [hc, h, last, mul_le_mul_of_nonneg_left hsum hu]

end Arithmetic

/-- Effective tolerances include the rounding of the comparisons. -/
structure Settings where
  τ : ℝ
  ε : ℝ
  epsilon_nonneg : 0 ≤ ε
  epsilon_le : ε ≤ τ
  tau_lt : τ < 1

namespace Settings

variable (s : Settings)

theorem tau_nonneg : 0 ≤ s.τ := s.epsilon_nonneg.trans s.epsilon_le

def relative (y b : ℝ) := y - b ≤ s.τ * max (max 1 |b|) |y|

def β (m : ℝ) := s.τ * max 1 m / (1-s.τ)

theorem beta_nonneg (m : ℝ) : 0 ≤ s.β m :=
  div_nonneg (mul_nonneg s.tau_nonneg ((zero_le_one' ℝ).trans (le_max_left _ _)))
    (sub_nonneg.mpr s.tau_lt.le)

/-- The comparisons are against actual lower and upper bounds. The
outer radius m bounds those endpoints and can vary by column. -/
structure Bounds (m x l r : ℝ) : Prop where
  ordered : l ≤ r
  left : |l| ≤ m
  right : |r| ≤ m
  lower : s.relative (-x) (-l)
  upper : s.relative x r

variable {s} {m x l r : ℝ}

private theorem side {y b : ℝ} (h : s.relative y b) (hb : |b| ≤ m) :
    y-b ≤ s.β m :=
  (PatternSafety.relative_upper s.tau_nonneg s.tau_lt h).trans
    (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (max_le_max le_rfl hb)
      s.tau_nonneg) (sub_nonneg.mpr s.tau_lt.le))

theorem Bounds.deviation (h : s.Bounds m x l r) :
    l-x ≤ s.β m ∧ x-r ≤ s.β m := by
  have hl := side h.lower (by rw [abs_neg]; exact h.left : |-l| ≤ m)
  rw [neg_sub_neg] at hl
  exact ⟨hl,side h.upper h.right⟩

theorem Bounds.substitution (h : s.Bounds m x l r) :
    |x-l| ≤ s.β m + (r-l) := by
  obtain ⟨hl,hr⟩ := h.deviation
  rw [abs_le]
  constructor <;> linarith only [hl,hr,h.ordered]

def IntegerEndpoints (l r : ℝ) := ∃ a b : ℤ, l = a ∧ r = b

theorem Bounds.integer_equal (h : s.Bounds m x l r) (hwidth : r-l ≤ s.ε)
    (hint : IntegerEndpoints l r) : r = l := by
  obtain ⟨a,b,rfl,rfl⟩ := hint
  have hab : a ≤ b := by exact_mod_cast h.ordered
  have hba : b-a < 1 := by
    exact_mod_cast hwidth.trans_lt (s.epsilon_le.trans_lt s.tau_lt)
  exact congrArg Int.cast (show b = a by omega)

/-- If the combined movement is strictly less than a unit, the
rounded coordinate must be the substituted integral endpoint. -/
theorem Bounds.rounded_fixed {z : ℤ} {ρ : ℝ} (h : s.Bounds m x l r) (hwidth : r-l ≤ s.ε)
    (hint : IntegerEndpoints l r) (margin : s.β m + ρ < 1) (hr : |x-z| ≤ ρ) :
    (z : ℝ) = l := by
  have he := h.integer_equal hwidth hint
  obtain ⟨a,b,rfl,rfl⟩ := hint
  have hx := h.substitution
  rw [he,sub_self,add_zero] at hx
  have dist := abs_sub_le (z : ℝ) x a
  rw [abs_sub_comm _ x] at dist
  have hlt : |z-a| < 1 := by
    exact_mod_cast (show |(z : ℝ)-a| < 1 by linarith only [dist,hr,hx,margin])
  obtain ⟨_,_⟩ := abs_lt.mp hlt
  exact congrArg Int.cast (show z = a by omega)

/-- Compare either the actual point or its rounding with each possible
LP representation. One movement radius suffices for either path. -/
structure Target (s : Settings) (continuous : Prop) (m x z ρ : ℝ) : Prop where
  close : |z-x| ≤ ρ
  loose : ∀ l r, s.Bounds m x l r → r-l ≤ s.ε →
    (¬continuous → IntegerEndpoints l r) → |z-l| ≤ ρ+(r-l)

theorem Target.raw (s : Settings) (continuous : Prop) (m x : ℝ) :
    s.Target continuous m x x (s.β m) :=
  ⟨by simpa using s.beta_nonneg m, fun _ _ h _ _ => h.substitution⟩

theorem Target.integer {continuous : Prop} {z : ℤ} {ρ : ℝ}
    (hint : ¬continuous) (margin : s.β m + ρ < 1) (hr : |x-z| ≤ ρ) :
    s.Target continuous m x z ρ := by
  refine ⟨by rwa [abs_sub_comm],?_⟩
  intro l r h width integral
  rw [h.rounded_fixed width (integral hint) margin hr,sub_self,abs_zero]
  exact add_nonneg ((abs_nonneg _).trans hr) (sub_nonneg.mpr h.ordered)

/-- An active coefficient or a substituted loose column. The side is
oriented before the conversion. The formed constant p can incur arithmetic
error e, and its zero comparison can discard it on a continuous column.
An integral column discarded as zero is a coefficient change or part of
the separate exact substitution error. -/
inductive Column (s : Settings) (continuous : Prop) (a m δ x : ℝ) : ℝ → ℝ → Prop
  | active (a' : ℝ) (change : |a'-a| ≤ δ) : Column s continuous a m δ x (a'*x) 0
  | loose {l r a' p e t : ℝ} (bounds : s.Bounds m x l r)
      (width : r-l ≤ s.ε) (integral : ¬continuous → IntegerEndpoints l r)
      (change : |a'-a| ≤ δ) (formed : |p-a'*l| ≤ e)
      (keep : t = p ∨ (continuous ∧ |p| ≤ s.ε ∧ t = 0)) :
      Column s continuous a m δ x t e

theorem signed_change {a plus minus δ : ℝ} (h : max |plus-a| |minus-(-a)| ≤ δ)
    (negated : Bool) : |(if negated then -minus else plus) - a| ≤ δ := by
  rcases max_le_iff.mp h with ⟨hp,hm⟩
  cases negated
  · exact hp
  · change |-minus-a| ≤ δ
    rw [show -minus-a = -(minus-(-a)) by ring, abs_neg]
    exact hm

/-- The extra absolute tolerance on the width and dropped constant is
needed only for a continuous column. -/
theorem Column.cost {continuous : Prop} [Decidable continuous] {a δ t e z ρ : ℝ}
    (h : s.Column continuous a m δ x t e) (hx : |x| ≤ m)
    (target : s.Target continuous m x z ρ) :
    |a*z-t| ≤ δ*m + |a| * ρ + (if continuous then s.ε*(|a|+1) else 0) + e := by
  have hh (y v : ℝ) (hv : |v-a| ≤ δ) (hy : |y| ≤ m) :
      |a*y-v*y| ≤ δ*m := by
    rw [← sub_mul, abs_mul, abs_sub_comm]
    exact mul_le_mul hv hy (abs_nonneg _) ((abs_nonneg _).trans hv)
  cases h with
  | active v hc =>
    have hb := abs_sub_le (a*z) (a*x) (v*x)
    rw [← mul_sub, abs_mul] at hb
    have ht : 0 ≤ if continuous then s.ε*(|a|+1) else 0 := by
      split
      · exact mul_nonneg s.epsilon_nonneg (by positivity)
      · exact le_rfl
    linarith only [hh x v hc hx,hb,ht,mul_le_mul_of_nonneg_left target.close (abs_nonneg a)]
  | @loose l r v p e t hb hw hi hc hf hk =>
    have hz := hh l v hc hb.left
    have h₁ := abs_sub_le (a*z) (a*l) (v*l)
    rw [← mul_sub, abs_mul] at h₁
    have h₂ := abs_sub_le (a*z) (v*l) p
    rw [abs_sub_comm (v*l) p] at h₂
    have h₃ := abs_sub_le (a*z) p t
    have h₄ := mul_le_mul_of_nonneg_left (target.loose l r hb hw hi) (abs_nonneg a)
    by_cases hcont : continuous
    · have ht : |p-t| ≤ s.ε := by
        rcases hk with rfl|⟨_,hp,rfl⟩
        · simpa using s.epsilon_nonneg
        · simpa using hp
      rw [ite_eq_left hcont]
      linarith only [hz,h₁,h₂,h₃,h₄,hf,ht,mul_le_mul_of_nonneg_left hw (abs_nonneg a)]
    · have heq := hb.integer_equal hw (hi hcont)
      have ht : t = p := hk.resolve_right (fun h => hcont h.1)
      rw [ite_eq_right hcont,ht]
      rw [heq] at h₄
      linarith only [hz,h₁,h₂,h₄,hf]

end Settings

/-- Distinct active columns of one oriented side. The conversion
allowances apply after any negation of the row or active columns. -/
structure Side (ι : Type*) where
  s : Settings
  a : ι → ℝ
  b : ℝ
  m : ι → ℝ
  δ : ι → ℝ
  continuous : Finset ι
  C : ℝ
  E : ℝ
  change_nonneg : ∀ i, 0 ≤ δ i
  exact_nonneg : 0 ≤ C
  error_nonneg : 0 ≤ E

namespace Side

variable [Fintype ι] (A : Side ι)

def value (x : ι → ℝ) := ∑ i, A.a i * x i

def displacement (ρ : ι → ℝ) := ∑ i, |A.a i| * ρ i

def costFor (ρ : ι → ℝ) := A.C + (∑ i, A.δ i * A.m i) + A.displacement ρ +
    A.s.ε * ∑ i ∈ A.continuous, (|A.a i| + 1)

def R := A.costFor (fun i => A.s.β (A.m i))

def comparison := max (A.s.β |A.b|) (A.s.τ + A.s.ε)

def H := A.comparison + A.R + A.E

def heuristicH (M : ℝ) := max A.comparison (A.s.τ * max (max 1 |A.b|) M) + A.R + A.E

def J (D : ℝ) := A.s.ε + D + A.displacement (fun i => A.s.β (A.m i))

variable {A} {x z ρ : ι → ℝ} {y : ℝ}

theorem movement (A : Side ι) (h : ∀ i, |z i-x i| ≤ ρ i) :
    |A.value z - A.value x| ≤ A.displacement ρ := by
  rw [value, value, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i _
  rw [← mul_sub,abs_mul]
  exact mul_le_mul_of_nonneg_left (h i) (abs_nonneg _)

private theorem displacement_le (hx : ∀ i, |x i| ≤ A.m i) :
    A.displacement ρ ≤ A.costFor ρ := by
  have hm (i : ι) := (abs_nonneg _).trans (hx i)
  exact (le_add_of_nonneg_left (add_nonneg A.exact_nonneg
    (sum_nonneg fun i _ => mul_nonneg (A.change_nonneg i) (hm i)))).trans
    (le_add_of_nonneg_right (mul_nonneg A.s.epsilon_nonneg (sum_nonneg fun _ _ => by positivity)))

def Target (A : Side ι) (x z ρ : ι → ℝ) :=
  ∀ i, A.s.Target (i ∈ A.continuous) (A.m i) (x i) (z i) (ρ i)

omit [Fintype ι] in
private theorem raw (A : Side ι) (x : ι → ℝ) :
    A.Target x x (fun i => A.s.β (A.m i)) :=
  fun _ => Settings.Target.raw _ _ _ _

/-- Each t is an active LP term or a formed constant. The exact
substitution error C covers the representation change left after these
column operations. Arithmetic includes formation and activity errors. -/
def LP (A : Side ι) (x : ι → ℝ) (y : ℝ) :=
  ∃ (t e : ι → ℝ) (g : ℝ),
    (∀ i, A.s.Column (i ∈ A.continuous) (A.a i) (A.m i) (A.δ i) (x i) (t i) (e i)) ∧
    |(∑ i, t i) - g| ≤ A.C ∧ |g-y| + ∑ i, e i ≤ A.E

/-- The same operation budget covers both forming constants and
evaluating the LP activity. Count each rounded operation once, even
when the resulting constant is discarded after a zero test. -/
theorem LP.direct {t p f m : ι → ℝ} {g u η M B : ℝ} {ops : ι → ℕ} {k q : ℕ}
    (columns : ∀ i, A.s.Column (i ∈ A.continuous) (A.a i) (A.m i) (A.δ i)
      (x i) (t i) |p i-f i|)
    (subst : |(∑ i, t i) - g| ≤ A.C)
    (formation : ∀ i, SumEval u η (ops i) (f i) (m i) (p i))
    (activity : SumEval u η k g M y)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hM : M ≤ B) (hm : ∀ i, m i ≤ B)
    (count : k + ∑ i, ops i ≤ q) (hq : q*u < 1/2)
    (budget : (q*u/(1-q*u))*B + 2*q*η ≤ A.E) : A.LP x y := by
  refine ⟨t,fun i => |p i-f i|,g,columns,subst,le_trans ?_ budget⟩
  have hk : k ≤ q := by omega
  have hle : (k:ℝ) ≤ q := by exact_mod_cast hk
  have hku := mul_le_mul_of_nonneg_right hle hu
  have ha := (activity.invariant hu he (by linarith)).1
  apply finish_estimate hu he ((abs_nonneg _).trans (ha.trans hM)) count hq
  rw [mul_add, abs_sub_comm g y, Nat.cast_add, add_mul, mul_sum, Nat.cast_sum, sum_mul]
  refine add_le_add (activity.estimate hu he hM hk hq) (sum_le_sum ?_)
  intro i _
  have hi : ops i ≤ ∑ j, ops j := single_le_sum (fun _ _ => Nat.zero_le _) (mem_univ i)
  exact (formation i).estimate hu he (hm i) (by omega) hq

theorem LP.transfer (h : A.LP x y) (hx : ∀ i, |x i| ≤ A.m i)
    (target : A.Target x z ρ) : |A.value z - y| ≤ A.costFor ρ + A.E := by
  classical
  obtain ⟨t,e,g,columns,subst,error⟩ := h
  have hc : |A.value z - ∑ i, t i| ≤ (∑ i, A.δ i * A.m i) + A.displacement ρ +
      A.s.ε * (∑ i ∈ A.continuous, (|A.a i| + 1)) + ∑ i, e i := by
    rw [value, ← sum_sub_distrib, displacement, mul_sum]
    have hset : univ.filter (fun i => i ∈ A.continuous) = A.continuous := by ext; simp
    rw [← hset, sum_filter, ← sum_add_distrib, ← sum_add_distrib, ← sum_add_distrib]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
    intro i _
    exact (columns i).cost (hx i) (target i)
  unfold costFor
  linarith only [hc,subst,error,abs_sub_le (A.value z) (∑ i, t i) g,
    abs_sub_le (A.value z) g y]

/-- The linear handler can read either the stored activity or the LP
row. Both use the same column values as the point under consideration. -/
def Read (A : Side ι) (x : ι → ℝ) (y : ℝ) :=
  |A.value x - y| ≤ A.E ∨ A.LP x y

theorem Read.direct {u η M B : ℝ} {k q : ℕ} (h : SumEval u η k (A.value x) M y)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hM : M ≤ B) (count : k ≤ q) (hq : q*u < 1/2)
    (budget : (q*u/(1-q*u))*B + 2*q*η ≤ A.E) : A.Read x y :=
  Or.inl (by rw [abs_sub_comm]; exact (h.error hu he hM count hq).trans budget)

theorem Read.transfer (h : A.Read x y) (hx : ∀ i, |x i| ≤ A.m i)
    (target : A.Target x z ρ) : |A.value z - y| ≤ A.costFor ρ + A.E := by
  rcases h with direct|lp
  · exact (abs_sub_le _ (A.value x) _).trans (add_le_add
      ((A.movement fun i => (target i).close).trans (displacement_le hx)) direct)
  · exact lp.transfer hx target

/-- The default relative handler, the absolute handler for an upgraded
nonlinear row and the enabled absolute primal check on an LP solution. -/
inductive Checked (A : Side ι) (x : ι → ℝ) : Prop
  | relative (y : ℝ) (read : A.Read x y) (test : A.s.relative y A.b)
  | upgraded (y r : ℝ) (read : A.Read x y) (comparison : |(y-A.b)-r| ≤ A.s.ε)
      (test : r ≤ A.s.τ)
  | primal (y : ℝ) (read : A.LP x y) (test : y-A.b ≤ A.s.τ)

theorem Checked.bound_at (h : A.Checked x) (hx : ∀ i, |x i| ≤ A.m i)
    (target : A.Target x z ρ) :
    A.value z ≤ A.b + (A.comparison + A.costFor ρ + A.E) := by
  suffices ∃ y, A.Read x y ∧ y-A.b ≤ A.comparison by
    obtain ⟨y,hy,ht⟩ := this
    linarith only [ht,(abs_le.mp (hy.transfer hx target)).2]
  cases h with
  | relative y read test =>
    exact ⟨y, read, (PatternSafety.relative_upper A.s.tau_nonneg A.s.tau_lt test).trans
      (le_max_left _ _)⟩
  | upgraded y r read comparison test =>
    refine ⟨y,read,le_trans ?_ (le_max_right _ _)⟩
    linarith only [(abs_le.mp comparison).2, test]
  | primal y read test =>
    exact ⟨y, Or.inr read, (test.trans (le_add_of_nonneg_right A.s.epsilon_nonneg)).trans
      (le_max_right _ _)⟩

theorem Checked.bound (h : A.Checked x) (hx : ∀ i, |x i| ≤ A.m i) :
    A.value x ≤ A.b + A.H :=
  h.bound_at hx (A.raw x)

/-- In a test on rounded integer coordinates, use the rounding allowance
once in place of the bound displacement. Continuous coordinates retain
the original substitution allowance. -/
theorem Checked.rounded [DecidableEq ι] (h : A.Checked x) (hx : ∀ i, |x i| ≤ A.m i)
    (keep : ∀ i ∈ A.continuous, z i = x i)
    (integral : ∀ i ∉ A.continuous, ∃ j : ℤ, z i = j)
    (near : ∀ i ∉ A.continuous, |x i-z i| ≤ ρ i)
    (margin : ∀ i ∉ A.continuous, A.s.β (A.m i) + ρ i < 1) :
    A.value z ≤ A.b + (A.comparison + A.costFor
      (fun i => if i ∈ A.continuous then A.s.β (A.m i) else ρ i) + A.E) := by
  apply h.bound_at hx
  intro i
  dsimp only
  by_cases hi : i ∈ A.continuous
  · rw [keep i hi,ite_eq_left hi]
    exact Settings.Target.raw _ _ _ _
  · obtain ⟨j,hj⟩ := integral i hi
    rw [hj,ite_eq_right hi]
    exact Settings.Target.integer hi (margin i hi) (by rw [← hj]; exact near i hi)

/-- A heuristic that omits the LP check after changing a point must
supply a bound on the final residual for this estimate. -/
theorem heuristic (M : ℝ) (hx : ∀ i, |x i| ≤ A.m i)
    (h : A.Checked x ∨ ∃ y, A.LP x y ∧ y-A.b ≤ A.s.τ * max (max 1 |A.b|) M) :
    A.value x ≤ A.b + A.heuristicH M := by
  unfold heuristicH
  rcases h with hc|⟨y,hp,hr⟩
  · exact (hc.bound hx).trans (by unfold H; gcongr; exact le_max_left _ _)
  · have hy := hr.trans (le_max_right A.comparison _)
    unfold R
    linarith only [hy,(abs_le.mp (hp.transfer hx (A.raw x))).2]

end Side

def Bit (v : ℝ) := v = 0 ∨ v = 1

namespace Settings.Bounds

variable {s : Settings} {m x l r : ℝ}

theorem projection (h : s.Bounds m x l r) :
    l ≤ max l (min x r) ∧ max l (min x r) ≤ r ∧ |x - max l (min x r)| ≤ s.β m := by
  obtain ⟨hl,hr⟩ := h.deviation
  refine ⟨le_max_left _ _, max_le h.ordered (min_le_right _ _), abs_le.mpr ⟨?_,?_⟩⟩
  · have : max l (min x r) ≤ x + s.β m :=
      max_le (by linarith only [hl])
        ((min_le_left _ _).trans (le_add_of_nonneg_right (s.beta_nonneg m)))
    linarith only [this]
  · have : x - s.β m ≤ min x r :=
      le_min (sub_le_self _ (s.beta_nonneg m)) (by linarith only [hr])
    linarith only [this,le_max_right l (min x r)]

/-- For binary endpoints, a relative bound comparison and a rounding
radius whose sum is less than one preserve every binary fixing. -/
theorem binary_inside {z ρ : ℝ} (h : s.Bounds m x l r)
    (hl : Bit l) (hr : Bit r) (hz : Bit z) (hnear : |x-z| ≤ ρ) (margin : s.τ + ρ < 1) :
    l ≤ z ∧ z ≤ r := by
  have hρ : ρ < 1 := by linarith only [s.tau_nonneg,margin]
  constructor
  · by_contra! hlt
    have el : l = 1 := hl.resolve_left (fun e => by rcases hz with rfl|rfl <;> linarith)
    have ez : z = 0 := hz.resolve_right (fun e => by linarith)
    rw [ez,sub_zero] at hnear
    have hh := h.lower
    unfold relative at hh
    rw [el, abs_neg, abs_one, max_self, abs_neg, max_eq_left (hnear.trans hρ.le)] at hh
    linarith only [hh,margin,(abs_le.mp hnear).2]
  · by_contra! hlt
    have er : r = 0 := hr.resolve_right (fun e => by rcases hz with rfl|rfl <;> linarith)
    have ez : z = 1 := hz.resolve_left (fun e => by linarith)
    rw [ez] at hnear
    have hpos : s.τ < x := by linarith only [margin,(abs_le.mp hnear).1]
    have hx := s.tau_nonneg.trans_lt hpos
    have hh := h.upper
    unfold relative at hh
    rw [er, sub_zero, abs_zero, max_eq_left zero_le_one, abs_of_pos hx] at hh
    rcases le_total x 1 with h₁|h₁
    · rw [max_eq_left h₁, mul_one] at hh
      exact hpos.not_ge hh
    · rw [max_eq_right h₁] at hh
      exact (mul_lt_of_lt_one_left hx s.tau_lt).not_ge hh

end Settings.Bounds

namespace Side

variable [Fintype ι] (A : Side ι)

/-- Exact upper activity on the deletion box. -/
def upper (l r : ι → ℝ) := ∑ i, max (A.a i*l i) (A.a i*r i)

theorem upper_exact {l r : ι → ℝ} (bounds : l ≤ r) :
    IsGreatest (A.value '' Set.Icc l r) (A.upper l r) := by
  let y (i : ι) := if 0 ≤ A.a i then r i else l i
  constructor
  · refine ⟨y,⟨?_,?_⟩,?_⟩
    · intro i
      unfold y
      split
      · exact bounds i
      · exact le_rfl
    · intro i
      unfold y
      split
      · exact le_rfl
      · exact bounds i
    · apply sum_congr rfl
      intro i _
      unfold y
      split
      · rename_i h
        exact (max_eq_right (mul_le_mul_of_nonneg_left (bounds i) h)).symm
      · rename_i h
        exact (max_eq_left (mul_le_mul_of_nonpos_left (bounds i) (le_of_not_ge h))).symm
  · rintro _ ⟨z,hz,rfl⟩
    apply sum_le_sum
    intro i _
    rcases le_total 0 (A.a i) with h|h
    · exact (mul_le_mul_of_nonneg_left (hz.2 i) h).trans (le_max_right _ _)
    · exact (mul_le_mul_of_nonpos_left (hz.1 i) h).trans (le_max_left _ _)

/-- Node solutions must pass both bound checks for the local box.
For a deletion promoted to the effective root these must be global
bounds. Either way the maintained activity is compared to the side. -/
structure Deleted (A : Side ι) (x l r : ι → ℝ) (reported D : ℝ) : Prop where
  bounds : ∀ i, A.s.Bounds (A.m i) (x i) (l i) (r i)
  drift : A.upper l r - reported ≤ D
  test : reported - A.b ≤ A.s.ε

variable {A} {x l r : ι → ℝ} {reported D : ℝ}

theorem Deleted.of_drift (bounds : ∀ i, A.s.Bounds (A.m i) (x i) (l i) (r i))
    (drift : |reported - A.upper l r| ≤ D) (test : reported - A.b ≤ A.s.ε) :
    A.Deleted x l r reported D :=
  ⟨bounds,by linarith only [(abs_le.mp drift).1],test⟩

theorem Deleted.bound (h : A.Deleted x l r reported D) : A.value x ≤ A.b + A.J D := by
  let y (i : ι) := max (l i) (min (x i) (r i))
  have hy : y ∈ Set.Icc l r :=
    ⟨fun i => (h.bounds i).projection.1, fun i => (h.bounds i).projection.2.1⟩
  have hu := (A.upper_exact (l := l) (r := r) fun i => (h.bounds i).ordered).2
    (Set.mem_image_of_mem A.value hy)
  have change := (abs_le.mp (A.movement (z := x) (x := y)
    (fun i => (h.bounds i).projection.2.2))).2
  unfold J
  linarith only [hu,h.drift,h.test,change]

/-- When only rounded binary assignments are used, there is no payment
for displacement from the deletion box. -/
theorem Deleted.binary {z ρ : ι → ℝ} (h : A.Deleted x l r reported D)
    (bits : ∀ i, Bit (l i) ∧ Bit (r i) ∧ Bit (z i))
    (near : ∀ i, |x i-z i| ≤ ρ i) (margin : ∀ i, A.s.τ + ρ i < 1) :
    A.value z ≤ A.b + (A.s.ε + D) := by
  have hz (i : ι) : l i ≤ z i ∧ z i ≤ r i :=
    (h.bounds i).binary_inside (bits i).1 (bits i).2.1 (bits i).2.2 (near i) (margin i)
  have hu := (A.upper_exact (l := l) (r := r) fun i => (h.bounds i).ordered).2
    (show A.value z ∈ _ from ⟨z,⟨fun i => (hz i).1,fun i => (hz i).2⟩,rfl⟩)
  linarith only [hu,h.drift,h.test]

/-- After a local disabling, a separately checked point uses the first
alternative if its global bounds do not imply the local bound tests. -/
def Covered (A : Side ι) (x : ι → ℝ) (D : ℝ) :=
  A.Checked x ∨ ∃ l r reported, A.Deleted x l r reported D

theorem allowance (h : A.Covered x D) (hx : ∀ i, |x i| ≤ A.m i) :
    A.value x ≤ A.b + max A.H (A.J D) := by
  rcases h with check|⟨l,r,z,del⟩
  · exact (check.bound hx).trans (add_le_add_right (le_max_left _ _) _)
  · exact del.bound.trans (add_le_add_right (le_max_right _ _) _)

/-- The lower side uses its own conversion and one-sided drift premises
on the negated representation. -/
def negative (A : Side ι) : Side ι := { A with a := -A.a, b := -A.b }

theorem lower_allowance (h : A.negative.Covered x D) (hx : ∀ i, |x i| ≤ A.m i) :
    A.b - max A.H (A.J D) ≤ A.value x := by
  have h' := allowance h hx
  have hv : A.negative.value x = -A.value x := by simp [negative, value]
  have he : A.negative.H = A.H := by simp [negative,H,comparison,R,costFor,displacement]
  have hj : A.negative.J D = A.J D := by simp [negative,J,displacement]
  rw [hv,he,hj] at h'
  change -A.value x ≤ -A.b + _ at h'
  linarith only [h']

end Side

end Minlp.SafetyAffine
