module

public import Minlp.LogCurvature
public import Minlp.Quadratic
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Inv
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Rational logarithms with a shared affine denominator

For the rational-log blocks of `termwise-convexity`, each endpoint sign test
reduces to one univariate quadratic. The tests in `Minlp.Quadratic` accept any
threshold, including zero, and handle linear and constant polynomials as well.
-/

namespace Minlp.RationalLog
noncomputable section
open Set Filter

structure Affine where
  offset : ℝ
  slope : ℝ

namespace Affine
variable (a q : Affine)

def eval (x : ℝ) : ℝ := a.offset + a.slope*x

def det : ℝ := a.slope*q.offset - a.offset*q.slope

def ratio (x : ℝ) : ℝ := a.eval x / q.eval x

def first (x : ℝ) : ℝ := a.det q / q.eval x ^ 2

def second (x : ℝ) : ℝ := -2*q.slope*a.det q / q.eval x ^ 3

theorem eval_deriv (x : ℝ) : HasDerivAt a.eval a.slope x :=
  (hasDerivAt_const_mul a.slope).const_add a.offset

theorem ratio_deriv {x : ℝ} (hq : q.eval x ≠ 0) :
    HasDerivAt (a.ratio q) (a.first q x) x := by
  convert (a.eval_deriv x).fun_div (q.eval_deriv x) hq using 1 <;> try rfl
  unfold first det eval
  ring

theorem first_deriv {x : ℝ} (hq : q.eval x ≠ 0) :
    HasDerivAt (a.first q) (a.second q x) x := by
  convert (hasDerivAt_const x (a.det q)).fun_div ((q.eval_deriv x).fun_pow 2)
    (pow_ne_zero 2 hq) using 1 <;> try rfl
  unfold second
  norm_num
  field_simp

theorem second_continuousOn {X : Set ℝ} (hq : ∀ x ∈ X, q.eval x ≠ 0) :
    ContinuousOn (a.second q) X :=
  continuousOn_const.div (fun x _ => ((q.eval_deriv x).continuousAt.pow 3).continuousWithinAt)
    (fun x hx => pow_ne_zero 3 (hq x hx))

end Affine

variable (a b q : Affine)

/-- Collect the quadratic, linear and constant coefficients of the
cleared endpoint expression. No division occurs in this step. -/
def endpoint (t : ℝ) : Quadratic ℝ :=
  let α := a.det q
  let β := b.det q
  let w := 2*q.slope*(α+t*β)
  let v := 2*α*β+t*β^2
  ⟨w*b.slope^2,
    2*w*b.slope*b.offset + v*b.slope - β^2*a.slope,
    w*b.offset^2 + v*b.offset - β^2*a.offset⟩

theorem endpoint_eval (t x : ℝ) :
    (endpoint a b q t).eval x =
      2*a.det q*b.det q*b.eval x - a.eval x*b.det q^2 +
        2*q.slope*a.det q*b.eval x^2 +
        t*(b.det q^2*b.eval x + 2*q.slope*b.det q*b.eval x^2) := by
  unfold endpoint Quadratic.eval Affine.eval
  ring

/-- Clearing the fifth power of the common denominator gives the
quadratic evaluated by the endpoint test. -/
theorem clear_denominator (t x : ℝ) (hq : q.eval x ≠ 0) :
    q.eval x^5 * LogCurvature.criterion (a.ratio q x) (b.ratio q x) (a.first q x)
      (b.first q x) (a.second q x) (b.second q x) t = (endpoint a b q t).eval x := by
  rw [endpoint_eval]
  unfold LogCurvature.criterion Affine.first Affine.ratio Affine.second
  field_simp
  ring

theorem endpoint_nonneg_iff (t x : ℝ) (hq : 0 < q.eval x) :
    0 ≤ LogCurvature.criterion (a.ratio q x) (b.ratio q x) (a.first q x)
      (b.first q x) (a.second q x) (b.second q x) t ↔
      0 ≤ (endpoint a b q t).eval x := by
  rw [← clear_denominator a b q t x hq.ne']
  exact (mul_nonneg_iff_of_pos_left (pow_pos hq 5)).symm

private theorem smooth {X : Set ℝ} (hq : ∀ x ∈ X, 0 < q.eval x) :
    LogCurvature.SmoothOn (a.ratio q) (a.first q) (a.second q) X where
  first x hx := (a.ratio_deriv q (hq x hx).ne').hasDerivWithinAt
  second x hx := (a.first_deriv q (hq x hx).ne').hasDerivWithinAt
  continuous := a.second_continuousOn q (fun x hx => (hq x hx).ne')

/-- Joint concavity is equivalent to nonnegativity of two quadratics
on the second interval, with no pole or sign test left implicit. -/
theorem concaveOn_iff {X : Set ℝ} {l u : ℝ}
    (hlu : l < u) (hx : Convex ℝ X) (hclosed : IsClosed X) (hint : (interior X).Nonempty)
    (hq : ∀ x ∈ X, 0 < q.eval x) (hb : ∀ x ∈ X, b.eval x ≠ 0)
    (hp : ∀ p ∈ Icc l u ×ˢ X, 0 < a.eval p.2 + b.eval p.2 * p.1) :
    ConcaveOn ℝ (Icc l u ×ˢ X)
        (fun p => Real.log ((a.eval p.2 + b.eval p.2 * p.1) / q.eval p.2)) ↔
      (∀ x ∈ X, 0 ≤ (endpoint a b q l).eval x) ∧
      (∀ x ∈ X, 0 ≤ (endpoint a b q u).eval x) := by
  have eq : (fun p : ℝ × ℝ => (a.eval p.2 + b.eval p.2 * p.1) / q.eval p.2) =
      (fun p => a.ratio q p.2 + b.ratio q p.2 * p.1) := by
    funext p
    rw [add_div, mul_div_right_comm]
    rfl
  have hpos : ∀ p ∈ Icc l u ×ˢ X, 0 < a.ratio q p.2 + b.ratio q p.2 * p.1 :=
    fun p h => (congrFun eq p) ▸ div_pos (hp p h) (hq _ h.2)
  have hn : ∀ x ∈ X, b.ratio q x ≠ 0 :=
    fun x h => div_ne_zero (hb x h) (hq _ h).ne'
  have hlog : (fun p : ℝ × ℝ => Real.log ((a.eval p.2 + b.eval p.2 * p.1) / q.eval p.2)) =
      LogCurvature.block (a.ratio q) (b.ratio q) :=
    funext (fun p => congrArg Real.log (congrFun eq p))
  rw [hlog, LogCurvature.concaveOn_iff (smooth a q hq) (smooth b q hq) hlu hx hclosed hint hpos hn]
  constructor
  · intro h
    exact ⟨fun x hX => (endpoint_nonneg_iff a b q l x (hq x hX)).mp (h x hX).1,
      fun x hX => (endpoint_nonneg_iff a b q u x (hq x hX)).mp (h x hX).2⟩
  · rintro ⟨hl, hu⟩ x hX
    exact ⟨(endpoint_nonneg_iff a b q l x (hq x hX)).mpr (hl x hX),
      (endpoint_nonneg_iff a b q u x (hq x hX)).mpr (hu x hX)⟩

namespace Affine

/-- Numerator for a fixed first coordinate. -/
def numerator (t : ℝ) : Affine := ⟨a.offset + b.offset*t, a.slope + b.slope*t⟩

theorem numerator_eval (t x : ℝ) :
    (a.numerator b t).eval x = a.eval x + b.eval x*t := by
  unfold eval numerator
  ring

def opposite : Affine := ⟨-a.offset, -a.slope⟩

theorem opposite_eval (x : ℝ) : a.opposite.eval x = -a.eval x := by
  unfold eval opposite
  ring

theorem positive_Icc_iff {l u : ℝ} (hle : l ≤ u) :
    (∀ x ∈ Icc l u, 0 < a.eval x) ↔ 0 < a.eval l ∧ 0 < a.eval u := by
  constructor
  · exact fun h => ⟨h _ (left_mem_Icc.mpr hle), h _ (right_mem_Icc.mpr hle)⟩
  rintro ⟨hl, hu⟩ x ⟨hxl,hxu⟩
  unfold eval at *
  rcases le_total 0 a.slope with hs|hs
  · exact hl.trans_le (add_le_add_right (mul_le_mul_of_nonneg_left hxl hs) _)
  · exact hu.trans_le (add_le_add_right (mul_le_mul_of_nonpos_left hxu hs) _)

theorem positive_Ici_iff (l : ℝ) :
    (∀ x ∈ Ici l, 0 < a.eval x) ↔ 0 < a.eval l ∧ 0 ≤ a.slope := by
  constructor
  · intro h
    refine ⟨h _ self_mem_Ici, ?_⟩
    by_contra! hs
    have lim : Tendsto a.eval atTop atBot :=
      tendsto_atBot_add_const_left _ _ (tendsto_id.const_mul_atTop_of_neg hs)
    obtain ⟨x, hx, hneg⟩ :=
      ((eventually_ge_atTop l).and (lim.eventually (eventually_lt_atBot 0))).exists
    exact hneg.not_ge (h x hx).le
  rintro ⟨hl,hs⟩ x hx
  exact hl.trans_le (add_le_add_right (mul_le_mul_of_nonneg_left (mem_Ici.mp hx) hs) _)

/-- If an affine function has no zero on an interval then its sign is fixed. -/
theorem ne_iff {X : Set ℝ} (hx : IsPreconnected X) :
    (∀ x ∈ X, a.eval x ≠ 0) ↔
      (∀ x ∈ X, 0 < a.eval x) ∨ (∀ x ∈ X, 0 < a.opposite.eval x) := by
  simp only [opposite_eval, neg_pos]
  constructor
  · intro h
    by_cases hall : ∀ x ∈ X, 0 < a.eval x
    · exact Or.inl hall
    right
    push Not at hall
    obtain ⟨x,hx',hneg⟩ := hall
    intro y hy
    by_contra! hpos
    have hc : ContinuousOn a.eval X :=
      fun t _ => (a.eval_deriv t).continuousAt.continuousWithinAt
    obtain ⟨z,hz,hzero⟩ := hx.intermediate_value hx' hy hc (show 0 ∈ Icc _ _ from ⟨hneg,hpos⟩)
    exact h z hz hzero
  · rintro (h|h) x hx'
    · exact (h x hx').ne'
    · exact (h x hx').ne

theorem numerator_pos_iff {l u : ℝ} {X : Set ℝ} (hlu : l ≤ u) :
    (∀ p ∈ Icc l u ×ˢ X, 0 < a.eval p.2 + b.eval p.2 * p.1) ↔
      (∀ x ∈ X, 0 < (a.numerator b l).eval x) ∧ (∀ x ∈ X, 0 < (a.numerator b u).eval x) := by
  simp only [numerator_eval]
  constructor
  · exact fun h => ⟨fun x hX => h (l, x) ⟨left_mem_Icc.mpr hlu, hX⟩,
      fun x hX => h (u, x) ⟨right_mem_Icc.mpr hlu, hX⟩⟩
  rintro ⟨hl, hu⟩ ⟨t,x⟩ ⟨ht,hX⟩
  exact ((Affine.mk (a.eval x) (b.eval x)).positive_Icc_iff hlu).mpr ⟨hl x hX, hu x hX⟩ t ht

end Affine

/-- All domain hypotheses of the rational-log rule, together with the
joint concavity conclusion. Failure outside these hypotheses does not
imply nonconcavity. -/
def admissibleConcave (l u : ℝ) (X : Set ℝ) : Prop :=
  (∀ x ∈ X, 0 < q.eval x) ∧ (∀ x ∈ X, b.eval x ≠ 0) ∧
    (∀ p ∈ Icc l u ×ˢ X, 0 < a.eval p.2 + b.eval p.2 * p.1) ∧
    ConcaveOn ℝ (Icc l u ×ˢ X)
      (fun p => Real.log ((a.eval p.2 + b.eval p.2 * p.1) / q.eval p.2))

/-- The tests for affine positivity and quadratic nonnegativity depend
on whether the second interval is bounded. -/
def certificate (l u : ℝ) (pos : Affine → Prop) (nonneg : Quadratic ℝ → Prop) : Prop :=
  pos q ∧ (pos b ∨ pos b.opposite) ∧
  pos (a.numerator b l) ∧ pos (a.numerator b u) ∧
  nonneg (endpoint a b q l) ∧ nonneg (endpoint a b q u)

private theorem certificate_iff {l u : ℝ} {X : Set ℝ} (hlu : l < u)
    (hx : Convex ℝ X) (hclosed : IsClosed X) (hint : (interior X).Nonempty)
    (pos : Affine → Prop) (nonneg : Quadratic ℝ → Prop)
    (hpos : ∀ f, (∀ x ∈ X, 0 < f.eval x) ↔ pos f)
    (hnonneg : ∀ p, (∀ x ∈ X, 0 ≤ p.eval x) ↔ nonneg p) :
    admissibleConcave a b q l u X ↔ certificate a b q l u pos nonneg := by
  unfold admissibleConcave certificate
  simp only [← hpos, ← hnonneg, ← b.ne_iff hx.isPreconnected]
  constructor
  · rintro ⟨hd,hb,hp,hc⟩
    obtain ⟨hl,hu⟩ := (a.numerator_pos_iff b hlu.le).mp hp
    exact ⟨hd, hb, hl, hu, (concaveOn_iff a b q hlu hx hclosed hint hd hb hp).mp hc⟩
  · rintro ⟨hd,hb,hl,hu,he⟩
    have hp := (a.numerator_pos_iff b hlu.le).mpr ⟨hl,hu⟩
    exact ⟨hd, hb, hp, (concaveOn_iff a b q hlu hx hclosed hint hd hb hp).mpr he⟩

/-- Finite rectangle. The univariate tests reduce to evaluations
at the two endpoints and at most two interior vertices. -/
theorem finite_box {l u L U : ℝ} (hlu : l < u) (hLU : L < U) :
    admissibleConcave a b q l u (Icc L U) ↔
      certificate a b q l u (fun f => 0 < f.eval L ∧ 0 < f.eval U)
        (fun p => 0 ≤ p.eval L ∧ 0 ≤ p.eval U ∧
          (0 < p.a → p.vertex ∈ Icc L U → 0 ≤ p.eval p.vertex)) := by
  apply certificate_iff a b q hlu (convex_Icc L U) isClosed_Icc
    (by rw [interior_Icc]; exact nonempty_Ioo.mpr hLU)
  · exact fun f => f.positive_Icc_iff hLU.le
  · exact fun p => p.lower_Icc_iff hLU.le 0

/-- Right-unbounded rectangle. Sign tests on the leading terms replace
evaluation at the missing upper endpoint. -/
theorem right_ray {l u : ℝ} (hlu : l < u) (L : ℝ) :
    admissibleConcave a b q l u (Ici L) ↔
      certificate a b q l u (fun f => 0 < f.eval L ∧ 0 ≤ f.slope)
        (fun p => (0 < p.a ∨ (p.a = 0 ∧ 0 ≤ p.b)) ∧ 0 ≤ p.eval L ∧
          (0 < p.a → L ≤ p.vertex → 0 ≤ p.eval p.vertex)) := by
  apply certificate_iff a b q hlu (convex_Ici L) isClosed_Ici
    (by rw [interior_Ici]; exact nonempty_Ioi)
  · exact fun f => f.positive_Ici_iff L
  · exact fun p => p.lower_Ici_iff L 0

namespace Saturation

/-! The saturation family is a change of variables in the one-pole result.
Here R₀ has numerators B d + (B + γ A) x and −d + (γ − 1) x. -/

def s (d γ x : ℝ) : ℝ := γ*x/(d+x)

def operand (A B d γ t x : ℝ) : ℝ := B-t + (A+t)*s d γ x

def M (γ w y : ℝ) : ℝ := w*y^2 + (γ*w - 3*w + 1)*y + 2*w - γ*w - γ

def numA (A B d γ : ℝ) : Affine := ⟨B*d, B+γ*A⟩
def numB (d γ : ℝ) : Affine := ⟨-d, γ-1⟩
def den (d : ℝ) : Affine := ⟨d, 1⟩

variable {A B d γ l u L U : ℝ}

private theorem operand_eq (A B d γ t x : ℝ) (h : d+x ≠ 0) :
    operand A B d γ t x =
      ((numA A B d γ).eval x + (numB d γ).eval x * t) / (den d).eval x := by
  unfold operand s numA numB den Affine.eval
  simp only [one_mul]
  field_simp
  ring

/-- The two sign polynomials differ by a strictly positive factor on the domain. -/
theorem endpoint_identity (hK : 0 < A+B) (t x : ℝ) (hv : d+x ≠ 0) :
    (endpoint (numA A B d γ) (numB d γ) (den d) t).eval x =
      γ*d*(A+B)*(d+x)^2 * M γ ((A+t)/(A+B)) (s d γ x) := by
  rw [endpoint_eval]
  unfold numA numB den Affine.det Affine.eval M s
  field_simp
  ring

private theorem mono (hd : 0 < d) (hg : 0 < γ) : MonotoneOn (s d γ) (Ici 0) := by
  intro x hx y hy hxy
  apply (div_le_div_iff₀ (add_pos_of_pos_of_nonneg hd hx)
    (add_pos_of_pos_of_nonneg hd hy)).mpr
  linarith only [mul_nonneg (mul_pos hd hg).le (sub_nonneg.mpr hxy)]

private theorem below (hd : 0 < d) (hg : 0 < γ) {x : ℝ} (hx : 0 ≤ x) : s d γ x < γ := by
  apply (div_lt_iff₀ (add_pos_of_pos_of_nonneg hd hx)).mpr
  linarith only [mul_pos hd hg]

/-- Positivity on the whole box is decided at the upper t and lower x. -/
theorem positive_iff {X : Set ℝ} (hd : 0 < d) (hg : 0 < γ) (hg1 : γ < 1)
    (hL : 0 ≤ L) (hl : 0 < A+l) (htu : l ≤ u) (hmin : IsLeast X L) :
    (∀ p ∈ Icc l u ×ˢ X, 0 < operand A B d γ p.1 p.2) ↔
      0 < operand A B d γ u L := by
  constructor
  · exact fun h => h (u,L) ⟨right_mem_Icc.mpr htu, hmin.1⟩
  rintro h ⟨t,x⟩ ⟨⟨ht,hu⟩, hx⟩
  have hLx := hmin.2 hx
  have hs := mono hd hg (mem_Ici.mpr hL) (mem_Ici.mpr (hL.trans hLx)) hLx
  change 0 < operand A B d γ t x
  unfold operand at *
  linarith only [h, mul_nonneg (show 0 ≤ A+t by linarith) (sub_nonneg.mpr hs),
    mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr ((below hd hg hL).trans hg1).le)]

theorem image_Icc (hd : 0 < d) (hg : 0 < γ) (hL : 0 ≤ L) (hLU : L ≤ U) :
    s d γ '' Icc L U = Icc (s d γ L) (s d γ U) := by
  apply ContinuousOn.image_Icc_of_monotoneOn hLU
  · exact (continuous_const.mul continuous_id').continuousOn.div
      (continuous_const.add continuous_id').continuousOn
      (fun _ hx => (add_pos_of_pos_of_nonneg hd (hL.trans hx.1)).ne')
  · exact (mono hd hg).mono (fun _ hx => hL.trans hx.1)

theorem image_Ici (hd : 0 < d) (hg : 0 < γ) (hL : 0 ≤ L) :
    s d γ '' Ici L = Ico (s d γ L) γ := by
  ext y
  constructor
  · rintro ⟨x,hx,rfl⟩
    exact ⟨mono hd hg (mem_Ici.mpr hL) (mem_Ici.mpr (hL.trans hx)) hx,
      below hd hg (hL.trans hx)⟩
  rintro ⟨hl,hu⟩
  have hden := sub_pos.mpr hu
  have hxl : L ≤ d*y/(γ-y) := by
    apply (le_div_iff₀ hden).mpr
    linarith only [(div_le_iff₀ (add_pos_of_pos_of_nonneg hd hL)).mp hl]
  refine ⟨d*y/(γ-y), hxl, ?_⟩
  apply (div_eq_iff (add_pos_of_pos_of_nonneg hd (hL.trans hxl)).ne').mpr
  field_simp
  ring

/-- Failure of the full-range test at w = 1 starts exactly at this threshold. -/
theorem threshold (hg : 0 < γ) (hg1 : γ < 1) :
    (∃ y ∈ Icc 0 γ, M γ 1 y < 0) ↔ 2*Real.sqrt 2 - 2 < γ := by
  have hsq := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have hroot := Real.sqrt_nonneg 2
  have he : (2*Real.sqrt 2)^2 < (γ+2)^2 ↔ 2*Real.sqrt 2 - 2 < γ := by
    rw [sq_lt_sq₀ (by positivity) (by positivity)]
    constructor <;> intro <;> linarith
  rw [← he]
  constructor
  · rintro ⟨y, _, hm⟩
    unfold M at hm
    linarith only [hm, hsq, sq_nonneg (2*y-2+γ)]
  · intro h
    have hγ : 2/3 < γ := by
      by_contra! h'
      nlinarith
    refine ⟨1-γ/2, ⟨by linarith, by linarith⟩, ?_⟩
    unfold M
    linarith only [h,hsq]

private theorem transformed_endpoint {X : Set ℝ} (hK : 0 < A+B)
    (hd : 0 < d) (hg : 0 < γ) (hX : ∀ x ∈ X, 0 ≤ x) (t : ℝ) :
    (∀ x ∈ X, 0 ≤ (endpoint (numA A B d γ) (numB d γ) (den d) t).eval x) ↔
      ∀ y ∈ closure (s d γ '' X), 0 ≤ M γ ((A+t)/(A+B)) y := by
  have point (x : ℝ) (hx : x ∈ X) := add_pos_of_pos_of_nonneg hd (hX x hx)
  have heq (x : ℝ) (hx : x ∈ X) :
      0 ≤ (endpoint (numA A B d γ) (numB d γ) (den d) t).eval x ↔
      0 ≤ M γ ((A+t)/(A+B)) (s d γ x) := by
    rw [endpoint_identity hK t x (point x hx).ne']
    exact mul_nonneg_iff_of_pos_left
      (mul_pos (mul_pos (mul_pos hg hd) hK) (sq_pos_of_pos (point x hx)))
  constructor
  · intro h
    refine le_on_closure ?_ continuousOn_const ?_
    · exact forall_mem_image.mpr (fun x hx => (heq x hx).mp (h x hx))
    · unfold M
      fun_prop
  · exact fun h x hx => (heq x hx).mpr (h _ (subset_closure (mem_image_of_mem _ hx)))

/-- The exact saturation test. The transformed interval is computed by
`image_Icc` or `image_Ici`. Closure includes the limiting endpoint γ in
the unbounded case by `closure_Ico` and `below`. -/
theorem concavity_iff {X : Set ℝ} (hK : 0 < A+B)
    (hd : 0 < d) (hg : 0 < γ) (hg1 : γ < 1) (hL : 0 ≤ L) (hl : 0 < A+l) (hlu : l < u)
    (hx : Convex ℝ X) (hclosed : IsClosed X) (hint : (interior X).Nonempty)
    (hmin : IsLeast X L) :
    ((∀ p ∈ Icc l u ×ˢ X, 0 < operand A B d γ p.1 p.2) ∧
      ConcaveOn ℝ (Icc l u ×ˢ X) (fun p => Real.log (operand A B d γ p.1 p.2))) ↔
      0 < operand A B d γ u L ∧
      (∀ y ∈ closure (s d γ '' X), 0 ≤ M γ ((A+l)/(A+B)) y) ∧
      (∀ y ∈ closure (s d γ '' X), 0 ≤ M γ ((A+u)/(A+B)) y) := by
  have hX : ∀ x ∈ X, 0 ≤ x := fun _ h => hL.trans (hmin.2 h)
  have hdX (x : ℝ) (h : x ∈ X) : 0 < d+x := add_pos_of_pos_of_nonneg hd (hX x h)
  have hq (x : ℝ) (h : x ∈ X) : 0 < (den d).eval x := by
    simpa only [den, Affine.eval, one_mul] using hdX x h
  have hb (x : ℝ) (h : x ∈ X) : (numB d γ).eval x ≠ 0 := by
    unfold numB Affine.eval
    exact ne_of_lt (add_neg_of_neg_of_nonpos (neg_neg_of_pos hd)
      (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hg1.le) (hX x h)))
  rw [← positive_iff hd hg hg1 hL hl hlu.le hmin,
    ← transformed_endpoint hK hd hg hX l, ← transformed_endpoint hK hd hg hX u]
  apply and_congr_right
  intro hp
  have hnum (p : ℝ × ℝ) (h : p ∈ Icc l u ×ˢ X) :
      0 < (numA A B d γ).eval p.2 + (numB d γ).eval p.2 * p.1 := by
    have hi := hp p h
    rw [operand_eq A B d γ p.1 p.2 (hdX _ h.2).ne'] at hi
    exact (div_pos_iff_of_pos_right (hq _ h.2)).mp hi
  rw [← concaveOn_iff _ _ _ hlu hx hclosed hint hq hb hnum]
  have heq : EqOn (fun p : ℝ × ℝ => Real.log (operand A B d γ p.1 p.2))
      (fun p => Real.log (((numA A B d γ).eval p.2 + (numB d γ).eval p.2 * p.1) /
        (den d).eval p.2)) (Icc l u ×ˢ X) :=
    fun p h => congrArg Real.log (operand_eq A B d γ p.1 p.2 (hdX _ h.2).ne')
  exact ⟨fun h => h.congr heq, fun h => h.congr heq.symm⟩

end Saturation
end
end Minlp.RationalLog
