module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Finset.Prod
public import Mathlib.Data.Finset.Card
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.NormNum

@[expose] public section

/-!
# Candidate points for quadratic optimization in the plane

See `report/theory/budget-star-oracle/details.tex`. Each row describes the
nonnegative side of an affine form. The two equations defining a candidate
are either two boundary lines, one line and its tangential derivative,
or the two partial derivatives. Redundant equations are harmless. A pair
with zero determinant proposes the origin and all proposals must pass a
feasibility test.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.PolygonMin

structure Row where
  a : ℝ
  b : ℝ
  c : ℝ

structure Quad where
  xx : ℝ
  xy : ℝ
  yy : ℝ
  x : ℝ
  y : ℝ
  c : ℝ

def Row.eval (r : Row) (p : ℝ × ℝ) := r.a*p.1 + r.b*p.2 + r.c

def polygon (S : Finset Row) := {p | ∀ r ∈ S, 0 ≤ r.eval p}

def Quad.eval (q : Quad) (p : ℝ × ℝ) :=
  q.xx*p.1^2 + q.xy*p.1*p.2 + q.yy*p.2^2 + q.x*p.1 + q.y*p.2 + q.c

def Quad.dx (q : Quad) : Row := ⟨2*q.xx, q.xy, q.x⟩
def Quad.dy (q : Quad) : Row := ⟨q.xy, 2*q.yy, q.y⟩

def Quad.edge (q : Quad) (r : Row) : Row :=
  ⟨2*r.b*q.xx - r.a*q.xy, r.b*q.xy - 2*r.a*q.yy, r.b*q.x - r.a*q.y⟩

def Row.det (r s : Row) := r.a*s.b - r.b*s.a

def intersect (r s : Row) : ℝ × ℝ :=
  ((r.b*s.c - r.c*s.b) / r.det s, (r.c*s.a - r.a*s.c) / r.det s)

def candidates (S : Finset Row) (q : Quad) : Finset (ℝ × ℝ) :=
  insert (intersect q.dx q.dy) (S.image (fun r => intersect r (q.edge r)) ∪
    (S ×ˢ S).image (fun t => intersect t.1 t.2))

def RatReal (z : ℝ) := ∃ a : ℚ, (a : ℝ) = z

def Row.Rational (r : Row) := RatReal r.a ∧ RatReal r.b ∧ RatReal r.c

def Quad.Rational (q : Quad) :=
  RatReal q.xx ∧ RatReal q.xy ∧ RatReal q.yy ∧ RatReal q.x ∧ RatReal q.y ∧ RatReal q.c

namespace RatReal

variable {a b : ℝ}

theorem zero : RatReal 0 := ⟨0, by simp⟩
theorem one : RatReal 1 := ⟨1, by simp⟩
theorem two : RatReal 2 := ⟨2, by norm_num⟩

theorem add (ha : RatReal a) (hb : RatReal b) : RatReal (a+b) := by
  obtain ⟨x,rfl⟩ := ha
  obtain ⟨y,rfl⟩ := hb
  exact ⟨x+y, by simp⟩

theorem mul (ha : RatReal a) (hb : RatReal b) : RatReal (a*b) := by
  obtain ⟨x,rfl⟩ := ha
  obtain ⟨y,rfl⟩ := hb
  exact ⟨x*y, by simp⟩

theorem neg (ha : RatReal a) : RatReal (-a) := by
  obtain ⟨x,rfl⟩ := ha
  exact ⟨-x, by simp⟩

theorem sub (ha : RatReal a) (hb : RatReal b) : RatReal (a-b) := by
  rw [sub_eq_add_neg]
  exact ha.add hb.neg

theorem div (ha : RatReal a) (hb : RatReal b) : RatReal (a/b) := by
  obtain ⟨x,rfl⟩ := ha
  obtain ⟨y,rfl⟩ := hb
  exact ⟨x/y, by simp⟩

end RatReal
end Minlp.PolygonMin
