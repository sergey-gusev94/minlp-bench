module

public import Mathlib.Analysis.Convex.Hull
public import Mathlib.Analysis.Normed.Module.FiniteDimension

@[expose] public section

/-!
# Quadratics on a star with finitely many leaves

The coefficient and moment spaces use the same coordinate order. A
quadratic has a constant, a center term and its square, then three
vectors for leaf terms, mixed terms and leaf squares.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set

abbrev X (m : ℕ) := Fin m → ℝ
abbrev Data (m : ℕ) := ℝ × ℝ × ℝ × X m × X m × X m

abbrev c (p : Data m) := p.1
abbrev b (p : Data m) := p.2.1
abbrev a (p : Data m) := p.2.2.1
abbrev l (p : Data m) := p.2.2.2.1
abbrev k (p : Data m) := p.2.2.2.2.1
abbrev d (p : Data m) := p.2.2.2.2.2

def pair (p z : Data m) := c p*c z + b p*b z + a p*a z +
  ∑ i, (l p i*l z i + k p i*k z i + d p i*d z i)

def val (p : Data m) (t : ℝ) (y : X m) := c p + b p*t + a p*t^2 +
  ∑ i, (l p i*y i + k p i*t*y i + d p i*y i^2)

def atom (t : ℝ) (y : X m) : Data m := (1,t,t^2,y,fun i => t*y i,fun i => y i^2)
def dt (p : Data m) (t : ℝ) (y : X m) := b p + 2 * a p * t + ∑ i, k p i*y i
def grad (p : Data m) (t : ℝ) (y : X m) (i : Fin m) := l p i + k p i*t + 2*d p i*y i

abbrev box : Set (X m) := Icc 0 1
abbrev cube : Set (ℝ × X m) := (Icc 0 1) ×ˢ box
def hull := convexHull ℝ ((fun w : ℝ × X m => atom w.1 w.2) '' cube)
def Valid (p : Data m) := ∀ t ∈ Icc (0:ℝ) 1, ∀ y ∈ box, 0 ≤ val p t y
def AllReal (p : Data m) := ∀ t : ℝ, ∀ y ∈ box, 0 ≤ val p t y
def Dom (p : Data m) (f : ℝ → X m → ℝ) := ∃ ε : ℝ, 0 < ε ∧
  ∀ t ∈ Icc (0:ℝ) 1, ∀ y ∈ box, ε * f t y ≤ val p t y
def lit (s : Bool) (t : ℝ) := if s then t else 1-t

structure Tight (p : Data m) : Prop where
  valid : Valid p
  center : ¬ Dom p (fun t _ => t*(1-t))
  leaf : ∀ i, ¬ Dom p (fun _ y => y i*(1-y i))
  cross : ∀ (i : Fin m) (s r : Bool), ¬ Dom p (fun t y => lit s t * lit r (y i))

structure Stationary (p : Data m) (r : ℝ) (u : X m) : Prop where
  time : r ∈ Icc (0:ℝ) 1
  point : u ∈ box
  zero : val p r u = 0
  slope : dt p r u = 0

structure Last (p : Data m) (r : ℝ) (u : X m) : Prop extends Stationary p r u where
  last : ∀ s v, Stationary p s v → s ≤ r

structure Rows (z : Data m) : Prop where
  one : c z = 1
  center : a z ≤ b z
  leaf : ∀ i, d z i ≤ l z i
  low : ∀ i, 0 ≤ k z i
  upper₁ : ∀ i, k z i ≤ b z
  upper₂ : ∀ i, k z i ≤ l z i
  high : ∀ i, 0 ≤ 1 - b z - l z i + k z i

end Minlp.Leaf
