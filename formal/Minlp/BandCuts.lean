module

public import Minlp.BandForms
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Validity of band cuts for quadratic stars

The theorem on cuts in `report/topics/book-star-cuts/method.tex`. The hub and
page arguments can be arbitrary affine functions nonnegative at the point of
evaluation. This includes constant or complemented hubs and repeated leaves.
-/

namespace Minlp.BandCuts

open BandForms

/-- Affine substitution of one variable. -/
structure Line where
  c : ℝ
  k : ℝ

namespace Line

def eval (l : Line) (t : ℝ) := l.c + l.k*t

/-- Square linearized with the column u for t². -/
def sq (l : Line) (t u : ℝ) := l.c^2 + 2*l.c*l.k*t + l.k^2*u

theorem square_le (l : Line) {t u : ℝ} (hu : t^2 ≤ u) :
    (l.eval t)^2 ≤ l.sq t u := by
  unfold eval sq
  linarith only [mul_le_mul_of_nonneg_left hu (sq_nonneg l.k)]

/-- Product linearized with the column v for ty. -/
def cross (l z : Line) (t y v : ℝ) :=
  l.c*z.c + l.k*z.c*t + l.c*z.k*y + l.k*z.k*v

@[simp] theorem cross_eq (l z : Line) (t y : ℝ) :
    l.cross z t y (t*y) = l.eval t * z.eval y := by
  unfold cross eval
  ring

def minus (s : Line) (a : ℝ) (r : Line) : Line := ⟨s.c-a*r.c,s.k-a*r.k⟩

@[simp] theorem minus_eq (s : Line) (a : ℝ) (r : Line) (t : ℝ) :
    (s.minus a r).eval t = s.eval t - a*r.eval t := by
  simp only [minus, eval]
  ring

end Line

/-- One leaf with its affine substitution and its three columns. -/
structure Page where
  z : Line
  y : ℝ
  q : ℝ
  v : ℝ

def Page.valid (p : Page) (t : ℝ) :=
  0 ≤ p.z.eval p.y ∧ p.y^2 ≤ p.q ∧ p.v = t*p.y

def Page.term (p : Page) (l : Line) (t sign : ℝ) :=
  p.z.sq p.y p.q + sign * l.cross p.z t p.y p.v

theorem Page.term_le {p : Page} {t : ℝ} (hp : p.valid t) (l : Line) (sign : ℝ) :
    (p.z.eval p.y)^2 + sign*(l.eval t * p.z.eval p.y) ≤ p.term l t sign := by
  rw [Page.term, hp.2.2, Line.cross_eq]
  exact add_le_add (p.z.square_le hp.2.1) le_rfl

/-- Each page occurs only with its own columns. In particular there is no
product between distinct leaves. The page order follows A, C, B, D. -/
def row (f : Band ℝ) (r s : Line) (t u : ℝ) (a c b d : Page) : ℝ :=
  f.w₁ * ((s.minus f.A r).sq t u + a.term (s.minus f.A r) t 2) +
  f.w₂ * ((s.minus f.C r).sq t u + c.term (s.minus f.C r) t 2) +
  f.v₁ * b.term (s.minus f.B r) t (-2) +
  f.v₂ * d.term (s.minus f.D r) t (-2)

/-- Linearization preserves validity when squares are raised independently,
provided the center–leaf products remain exact. -/
theorem valid (f : Band ℝ) (r s : Line) {t u : ℝ} {a c b d : Page}
    (hr : 0 ≤ r.eval t) (hs : 0 ≤ s.eval t) (hu : t^2 ≤ u)
    (ha : a.valid t) (hc : c.valid t) (hb : b.valid t) (hd : d.valid t) :
    0 ≤ row f r s t u a c b d := by
  have h := copositive f
    ⟨r.eval t, s.eval t, a.z.eval a.y, c.z.eval c.y, b.z.eval b.y, d.z.eval d.y⟩
    ⟨hr,hs,ha.1,hc.1,hb.1,hd.1⟩
  obtain ⟨w₁,w₂,v₁,v₂⟩ := f.weights
  have A := mul_le_mul_of_nonneg_left (add_le_add
    ((s.minus f.A r).square_le hu) (Page.term_le ha (s.minus f.A r) 2)) w₁.le
  have C := mul_le_mul_of_nonneg_left (add_le_add
    ((s.minus f.C r).square_le hu) (Page.term_le hc (s.minus f.C r) 2)) w₂.le
  have B := mul_le_mul_of_nonneg_left (Page.term_le hb (s.minus f.B r) (-2)) v₁.le
  have D := mul_le_mul_of_nonneg_left (Page.term_le hd (s.minus f.D r) (-2)) v₂.le
  refine le_trans ?_ (add_le_add (add_le_add (add_le_add A C) B) D)
  simp only [form, Line.minus_eq] at h ⊢
  linarith only [h]

/-- A scaled positive literal or its complement. -/
def literal (α : ℝ) (flip : Bool) : Line :=
  if flip then ⟨α,-α⟩ else ⟨0,α⟩

theorem literal_nonneg {α x : ℝ} (hα : 0 ≤ α) (hx : 0 ≤ x ∧ x ≤ 1) (flip : Bool) :
    0 ≤ (literal α flip).eval x := by
  cases flip <;> simp only [literal, Line.eval, Bool.false_eq_true, ↓reduceIte] <;>
    nlinarith [mul_nonneg hα hx.1, mul_le_of_le_one_right hα hx.2]

/-- Both hub substitutions at either orientation of the center, with arbitrary
nonnegative scales. The page assumptions allow scaled literals by `literal_nonneg`. -/
theorem both_families (f : Band ℝ) {α β t u : ℝ} (flip : Bool) {a c b d : Page}
    (hα : 0 ≤ α) (hβ : 0 ≤ β) (ht : 0 ≤ t ∧ t ≤ 1) (hu : t^2 ≤ u)
    (ha : a.valid t) (hc : c.valid t) (hb : b.valid t) (hd : d.valid t) :
    0 ≤ row f (literal α (!flip)) (literal β flip) t u a c b d ∧
    0 ≤ row f ⟨α,0⟩ (literal β flip) t u a c b d := by
  have hs := literal_nonneg hβ ht flip
  exact ⟨valid f _ _ (literal_nonneg hα ht _) hs hu ha hc hb hd,
    valid f _ _ (by simpa [Line.eval] using hα) hs hu ha hc hb hd⟩

end Minlp.BandCuts
