module

public import Std

@[expose] public section

/-!
Band forms on the four-page book graph. Supplement A, "Book cuts for
bounded quadratic stars", Lemma (copositivity) and Proposition (not SPN).

The two general proofs work over linearly ordered commutative rings. The explicit
normalized formula at the end uses a linearly ordered field.
The two expressions for the hub are the invariant shared by both proofs.
No restriction to a particular set of coefficients or test instance is used.
-/

open Std Lean.Grind
open OrderedRing (mul_pos mul_nonneg sq_nonneg)

namespace Minlp.BandForms

/-- Two hub variables, followed by pages at A, C, B and D in that order. -/
structure Point (R : Type) where
  r : R
  s : R
  a : R
  c : R
  b : R
  d : R

variable {R : Type} [CommRing R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

def cone (x : Point R) : Prop :=
  0 ≤ x.r ∧ 0 ≤ x.s ∧ 0 ≤ x.a ∧ 0 ≤ x.c ∧ 0 ≤ x.b ∧ 0 ≤ x.d

structure Band (R : Type) [CommRing R] [LE R] [LT R] where
  A : R
  B : R
  C : R
  D : R
  w₁ : R
  w₂ : R
  v₁ : R
  v₂ : R
  ordered : 0 < A ∧ A < B ∧ B < C ∧ C < D
  weights : 0 < w₁ ∧ 0 < w₂ ∧ 0 < v₁ ∧ 0 < v₂
  hub : ∀ r s : R, w₁*(s-A*r)^2 + w₂*(s-C*r)^2 = v₁*(s-B*r)^2 + v₂*(s-D*r)^2

def form (f : Band R) (x : Point R) : R :=
  f.w₁*(x.s-f.A*x.r)^2 + f.w₂*(x.s-f.C*x.r)^2 +
  f.w₁*(x.a^2 + 2*(x.s-f.A*x.r)*x.a) +
  f.w₂*(x.c^2 + 2*(x.s-f.C*x.r)*x.c) +
  f.v₁*(x.b^2 + 2*(f.B*x.r-x.s)*x.b) +
  f.v₂*(x.d^2 + 2*(f.D*x.r-x.s)*x.d)

private theorem square_mono {a b : R} (ha : 0 ≤ a) (hab : a ≤ b) : a^2 ≤ b^2 := by
  have := mul_nonneg (show 0 ≤ b-a by grind) (show 0 ≤ b+a by grind)
  grind

/-- Compare with the hub at (1,C). Between B and C the ratio of the
two active distances is controlled by its endpoint value. Cross
multiplication avoids division, even when both hub coordinates vanish. -/
private theorem middle (f : Band R) (r s : R) (lo : f.B*r ≤ s) (hi : s ≤ f.C*r) :
    f.v₁*(s-f.B*r)^2 ≤ f.w₁*(s-f.A*r)^2 := by
  have ord := f.ordered
  have wt := f.weights
  have endpoint : f.v₁*(f.C-f.B)^2 ≤ f.w₁*(f.C-f.A)^2 := by
    have hub := f.hub 1 f.C
    have := mul_nonneg (show 0 ≤ f.v₂ by grind) (sq_nonneg (a := f.C-f.D))
    grind
  have comp : (f.C-f.A)*(s-f.B*r) ≤ (f.C-f.B)*(s-f.A*r) := by
    have := mul_nonneg (show 0 ≤ f.B-f.A by grind) (show 0 ≤ f.C*r-s by grind)
    grind
  have sqcomp : ((f.C-f.A)*(s-f.B*r))^2 ≤ ((f.C-f.B)*(s-f.A*r))^2 := by
    have := mul_nonneg (show 0 ≤ f.C-f.A by grind) (show 0 ≤ s-f.B*r by grind)
    exact square_mono this comp
  have e1 := OrderedRing.mul_le_mul_of_nonneg_left sqcomp (show 0 ≤ f.v₁ by grind)
  have e2 := OrderedRing.mul_le_mul_of_nonneg_left endpoint (sq_nonneg (a := s-f.A*r))
  apply Classical.byContradiction
  intro bad
  have := OrderedRing.mul_lt_mul_of_pos_left
    (show f.w₁*(s-f.A*r)^2 < f.v₁*(s-f.B*r)^2 by grind)
    (OrderedRing.sq_pos (show f.C-f.A ≠ 0 by grind))
  grind

private theorem page {w t z : R} (hw : 0 < w) (ht : 0 ≤ t) (hz : 0 ≤ z) :
    0 ≤ w*(z^2+2*t*z) := by
  have := mul_nonneg ht hz
  have := sq_nonneg (a := z)
  apply mul_nonneg <;> grind

private theorem complete {w : R} (hw : 0 < w) (t z : R) :
    0 ≤ w*t^2 + w*(z^2+2*t*z) := by
  have := mul_nonneg (show 0 ≤ w by grind) (sq_nonneg (a := t+z))
  grind

/-- Every band form is copositive. The outer two regions each use one
expression for the hub. In the middle, two different pages need a square. -/
theorem copositive (f : Band R) (x : Point R) (hx : cone x) : 0 ≤ form f x := by
  obtain ⟨hr, _, ha, hc, hb, hd⟩ := hx
  obtain ⟨w₁,w₂,v₁,v₂⟩ := f.weights
  have ord := f.ordered
  have ab := mul_nonneg (show 0 ≤ f.B-f.A by grind) hr
  have cd := mul_nonneg (show 0 ≤ f.D-f.C by grind) hr
  have bc := mul_nonneg (show 0 ≤ f.C-f.B by grind) hr
  unfold form
  by_cases lo : x.s ≤ f.B*x.r
  · have := complete w₁ (x.s-f.A*x.r) x.a
    have := complete w₂ (x.s-f.C*x.r) x.c
    have := page v₁ (show 0 ≤ f.B*x.r-x.s by grind) hb
    have := page v₂ (show 0 ≤ f.D*x.r-x.s by grind) hd
    grind
  have := page w₁ (show 0 ≤ x.s-f.A*x.r by grind) ha
  have := complete v₁ (f.B*x.r-x.s) x.b
  by_cases hi : f.C*x.r ≤ x.s
  · have := page w₂ (show 0 ≤ x.s-f.C*x.r by grind) hc
    have := complete v₂ (f.D*x.r-x.s) x.d
    have := f.hub x.r x.s
    grind
  have := complete w₂ (x.s-f.C*x.r) x.c
  have := page v₂ (show 0 ≤ f.D*x.r-x.s by grind) hd
  have := middle f x.r x.s (by grind) (by grind)
  grind

/- A symmetric bilinear form on six coordinates. Entrywise nonnegativity
is expressed equivalently by nonnegativity on pairs of nonnegative vectors. -/
def mix (k : R) (x : Point R) (l : R) (y : Point R) : Point R :=
  ⟨k*x.r+l*y.r, k*x.s+l*y.s, k*x.a+l*y.a, k*x.c+l*y.c, k*x.b+l*y.b, k*x.d+l*y.d⟩

structure Sym (R : Type) [CommRing R] where
  val : Point R → Point R → R
  symm : ∀ x y, val x y = val y x
  lin : ∀ k x l y z, val (mix k x l y) z = k*val x z + l*val y z

def PSD (p : Sym R) := ∀ x, 0 ≤ p.val x x
def Nonnegative (n : Sym R) := ∀ x y, cone x → cone y → 0 ≤ n.val x y
def SPN (h : Point R → R) : Prop :=
  ∃ p n : Sym R, PSD p ∧ Nonnegative n ∧ ∀ x, h x = p.val x x + n.val x x

omit [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R] in
private theorem expand (p : Sym R) (k : R) (x : Point R) (l : R) (y : Point R) :
    p.val (mix k x l y) (mix k x l y) =
      k^2*p.val x x + 2*k*l*p.val x y + l^2*p.val y y := by
  rw [p.lin, p.symm x (mix ..), p.symm y (mix ..), p.lin, p.lin, p.symm y x]
  grind

/-- A PSD form annihilates each of its zeros. The chosen linear
combination gives a contradiction without dividing by the cross term. -/
private theorem kernel {p : Sym R} (hp : PSD p) {x : Point R} (hx : p.val x x = 0)
    (y : Point R) : p.val x y = 0 := by
  apply Classical.byContradiction
  intro bad
  have neg := hp (mix (-(p.val y y + 1)) x (p.val x y) y)
  rw [expand, hx] at neg
  have := OrderedRing.sq_pos bad
  have := mul_nonneg (hp y) (sq_nonneg (a := p.val x y))
  grind

private theorem zeros {p n : Sym R} {h : Point R → R} (hp : PSD p) (hn : Nonnegative n)
    (split : ∀ x, h x = p.val x x + n.val x x)
    {x : Point R} (hx : cone x) (zero : h x = 0) :
    p.val x x = 0 ∧ n.val x x = 0 := by
  have := hp x
  have := hn x x hx hx
  rw [split] at zero
  grind

private theorem cone_add {x y : Point R} (hx : cone x) (hy : cone y) :
    cone (mix 1 x 1 y) := by
  simp only [cone, mix] at *
  grind

private theorem supported {n : Sym R} (hn : Nonnegative n) {u e t : Point R}
    (hu : cone u) (he : cone e) (ht : cone t)
    (hz : let z := mix 1 (mix 1 u 1 e) 1 t; n.val z z = 0) :
    n.val u e = 0 := by
  have := hn (mix 1 u 1 e) t (cone_add hu he) ht
  have := hn t t ht ht
  have := hn u e hu he
  have := hn u u hu hu
  have := hn e e he he
  dsimp only at hz
  rw [expand, expand] at hz
  grind

private def unitA : Point R := ⟨0,0,1,0,0,0⟩
private def unitD : Point R := ⟨0,0,0,0,0,1⟩
private def hubC (f : Band R) : Point R := ⟨1,f.C,0,0,0,0⟩
private def left (f : Band R) : Point R := ⟨1,0,f.A,f.C,0,0⟩
private def mid (f : Band R) : Point R := ⟨1,f.A,0,f.C-f.A,0,0⟩
private def tail (f : Band R) : Point R := ⟨0,f.D+1-f.C,0,0,f.D+1-f.B,0⟩
private def right (f : Band R) : Point R := mix 1 (mix 1 (hubC f) 1 unitD) 1 (tail f)

omit [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R] in
private theorem right_zero (f : Band R) : form f (right f) = 0 := by
  have := f.hub 1 (f.D+1)
  simp only [form, right, mix, hubC, unitD, tail]
  grind

omit [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R] in
/-- The cross coefficient obtained by polarization for any proposed split. -/
private theorem cross {p n : Sym R} {h : Point R → R}
    (split : ∀ x, h x = p.val x x + n.val x x) (x y : Point R) :
    h (mix 1 x 1 y) - h x - h y = 2*(p.val x y + n.val x y) := by
  rw [split, split x, split y, expand, expand]
  grind

private theorem link {p n : Sym R} (f : Band R)
    (split : ∀ x, form f x = p.val x x + n.val x x) :
    p.val (hubC f) unitD + n.val (hubC f) unitD = f.v₂*(f.D-f.C) ∧
    p.val unitA unitD + n.val unitA unitD = 0 := by
  have h₁ := cross split (hubC f) unitD
  have h₂ := cross split unitA unitD
  simp only [form, mix, hubC, unitD, unitA] at h₁ h₂ ⊢
  grind

omit [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R] in
private theorem dependence (f : Band R) (p : Sym R)
    (hx : p.val (left f) unitD = 0) (hy : p.val (mid f) unitD = 0) :
    f.A*p.val (hubC f) unitD = f.A*(f.C-f.A)*p.val unitA unitD := by
  have eq : mix f.A (hubC f) (f.C-f.A) (left f) =
      mix f.C (mid f) (f.A*(f.C-f.A)) unitA := by
    simp only [mix, hubC, left, mid, unitA, Point.mk.injEq]
    grind
  have := congrArg (fun x => p.val x unitD) eq
  rw [p.lin, p.lin, hx, hy] at this
  grind

/-- No band form is a sum of a positive semidefinite form and an
entrywise nonnegative form. Two zeros constrain the PSD part. A third
zero forces agreement on a cross term with incompatible sign. -/
theorem not_spn (f : Band R) : ¬ SPN (form f) := by
  rintro ⟨p,n,hp,hn,split⟩
  have ord := f.ordered
  have weights := f.weights
  have hu : cone (hubC f) := by simp only [cone, hubC]; grind
  have he : cone (unitD (R := R)) := by simp only [cone, unitD]; grind
  have ha : cone (unitA (R := R)) := by simp only [cone, unitA]; grind
  have ht : cone (tail f) := by simp only [cone, tail]; grind
  have hx : cone (left f) := by simp only [cone, left]; grind
  have hy : cone (mid f) := by simp only [cone, mid]; grind
  have hz : cone (right f) := cone_add (cone_add hu he) ht
  have zx : form f (left f) = 0 := by simp only [form, left]; grind
  have zy : form f (mid f) = 0 := by simp only [form, mid]; grind
  have px := kernel hp (zeros hp hn split hx zx).1 unitD
  have py := kernel hp (zeros hp hn split hy zy).1 unitD
  have nz := supported hn hu he ht (zeros hp hn split hz (right_zero f)).2
  have dep := dependence f p px py
  obtain ⟨pos,zero⟩ := link f split
  have hpU : 0 < p.val (hubC f) unitD := by
    have := mul_pos weights.2.2.2 (show 0 < f.D-f.C by grind)
    grind
  have hpA : p.val unitA unitD ≤ 0 := by
    have := hn unitA unitD ha he
    grind
  have positive := mul_pos ord.1 hpU
  have negative := OrderedRing.mul_nonpos_of_nonpos_of_nonneg hpA
    (mul_nonneg (show 0 ≤ f.A by grind) (show 0 ≤ f.C-f.A by grind))
  grind

section Normalization
variable {K : Type} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

private theorem positive {x y : K} (hy : 0 < y) (h : 0 < x * y) : 0 < x := by
  apply Classical.byContradiction
  intro bad
  have := OrderedRing.mul_nonpos_of_nonpos_of_nonneg (show x ≤ 0 by grind) (show 0 ≤ y by grind)
  grind

private theorem ratio_pos {x y : K} (hx : 0 < x) (hy : 0 < y) : 0 < x/y := by
  apply positive hy
  have eq : x/y*y = x := by grind
  rw [eq]
  exact hx

/-- Either two-point law gives the same quadratic when its two moments agree. -/
private theorem pair (a c μ r s : K) (h : a < c) :
    (c-μ)/(c-a)*(s-a*r)^2 + (μ-a)/(c-a)*(s-c*r)^2 =
      ((a+c)*μ-a*c)*r^2 - 2*μ*r*s + s^2 := by
  have hm : (c-a)⁻¹ * (c-a) = 1 := Field.inv_mul_cancel (by grind)
  simp only [Field.div_eq_mul_inv]
  grind

def mean (A B C D : K) : K := (B*D-A*C)/(B-A+D-C)

private theorem mean_eq {A B C D : K} (h : 0 < A ∧ A < B ∧ B < C ∧ C < D) :
    mean A B C D * (B-A+D-C) = B*D-A*C := by
  unfold mean
  grind

private theorem interior {A B C D : K} (h : 0 < A ∧ A < B ∧ B < C ∧ C < D) :
    B < mean A B C D ∧ mean A B C D < C := by
  have hm := mean_eq h
  have hden : 0 < B-A+D-C := by grind
  have d₁ := mul_pos (show 0 < B-A by grind) (show 0 < C-B by grind)
  have d₂ := mul_pos (show 0 < D-C by grind) (show 0 < C-B by grind)
  have p₁ := positive (x := mean A B C D - B) hden (by grind)
  have p₂ := positive (x := C - mean A B C D) hden (by grind)
  grind

/-- The normalized weights of the paper, with no extra hypotheses on the moments. -/
def ofThresholds (A B C D : K) (h : 0 < A ∧ A < B ∧ B < C ∧ C < D) : Band K where
  A := A
  B := B
  C := C
  D := D
  w₁ := (C-mean A B C D)/(C-A)
  w₂ := (mean A B C D-A)/(C-A)
  v₁ := (D-mean A B C D)/(D-B)
  v₂ := (mean A B C D-B)/(D-B)
  ordered := h
  weights := by
    have := interior h
    refine ⟨?_, ?_, ?_, ?_⟩ <;> apply ratio_pos <;> grind
  hub := by
    intro r s
    rw [pair A C _ r s (by grind), pair B D _ r s (by grind)]
    have := mean_eq h
    grind

/-- The two properties together for the explicit four-parameter family. -/
theorem band_family (A B C D : K) (h : 0 < A ∧ A < B ∧ B < C ∧ C < D) :
    let H := form (ofThresholds A B C D h)
    (∀ x, cone x → 0 ≤ H x) ∧ ¬ SPN H :=
  ⟨copositive _, not_spn _⟩

end Normalization
end Minlp.BandForms
