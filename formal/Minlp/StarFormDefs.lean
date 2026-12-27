module

public import Mathlib.Algebra.MvPolynomial.Funext
public import Mathlib.Basic.Real.Basic
public import Mathlib.RingTheory.MvPolynomial.Homogeneous
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# The six-variable form for the four-leaf star

See the four-leaf star in `report/theory/signed-star-hulls/details.tex`.
The coordinates are r, s, a, b, c, e, in that order.
-/

noncomputable section
namespace Minlp.StarForm
open MvPolynomial

def star (x : Fin 6 → ℝ) : ℝ :=
  7*x 0^2 - 5*x 0*x 1 + x 1^2 + x 2^2 + 3*x 3^2 + 3*x 4^2 + x 5^2 +
    (x 1-x 0)*x 2 + 3*(x 1-3*x 0)*x 3 + 3*(2*x 0-x 1)*x 4 + (4*x 0-x 1)*x 5

/-- Completing squares for the two left leaves, the two right leaves,
or the middle pair also handles the boundary r = 0. In the middle region
the residual is r²/4 + (s−2r)(3r−s)/2. -/
theorem copositive {x : Fin 6 → ℝ} (h : ∀ i, 0 ≤ x i) : 0 ≤ star x := by
  unfold star
  rcases le_total (x 1) (2*x 0) with hl | hl
  · linarith only [sq_nonneg (2*x 2+x 1-x 0), sq_nonneg (2*x 3+x 1-3*x 0),
      sq_nonneg (x 4), sq_nonneg (x 5), mul_nonneg (sub_nonneg.mpr hl) (h 4),
      mul_nonneg (show 0 ≤ 4*x 0-x 1 by linarith only [hl, h 0]) (h 5)]
  rcases le_total (3*x 0) (x 1) with hr | hr
  · linarith only [sq_nonneg (2*x 4+2*x 0-x 1), sq_nonneg (2*x 5+4*x 0-x 1),
      sq_nonneg (x 2), sq_nonneg (x 3), mul_nonneg (sub_nonneg.mpr hr) (h 3),
      mul_nonneg (show 0 ≤ x 1-x 0 by linarith only [hr, h 0]) (h 2)]
  · linarith only [sq_nonneg (2*x 3+x 1-3*x 0), sq_nonneg (2*x 4+2*x 0-x 1),
      sq_nonneg (x 0), sq_nonneg (x 2), sq_nonneg (x 5),
      mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hr),
      mul_nonneg (show 0 ≤ x 1-x 0 by linarith only [hl, h 0]) (h 2),
      mul_nonneg (show 0 ≤ 4*x 0-x 1 by linarith only [hr, h 0]) (h 5)]

theorem nonneg {d : ℕ} (he : Even d) (x : Fin 6 → ℝ) :
    0 ≤ star (fun i => x i ^ d) := copositive fun _ => he.pow_nonneg _

/-- Componentwise power substitution in the quadratic form. -/
def polynomial (d : ℕ) : MvPolynomial (Fin 6) ℝ :=
  let y := fun i : Fin 6 => (X i : MvPolynomial (Fin 6) ℝ)^d
  C 7 * y 0^2 - C 5 * (y 0*y 1) + y 1^2 + y 2^2 + C 3*y 3^2 + C 3*y 4^2 + y 5^2 +
    (y 1*y 2 - y 0*y 2) + C 3*(y 1*y 3) - C 9*(y 0*y 3) +
    C 6*(y 0*y 4) - C 3*(y 1*y 4) + C 4*(y 0*y 5) - y 1*y 5

theorem eval_polynomial (d : ℕ) (x : Fin 6 → ℝ) :
    eval x (polynomial d) = star (fun i => x i ^ d) := by
  simp [polynomial, star]
  ring

theorem polynomial_homogeneous (d : ℕ) : (polynomial d).IsHomogeneous (2*d) := by
  have h (i : Fin 6) : ((X i : MvPolynomial (Fin 6) ℝ)^d).IsHomogeneous d :=
    isHomogeneous_X_pow i d
  rw [two_mul]
  simp only [polynomial, sq]
  repeat first
    | apply IsHomogeneous.add
    | apply IsHomogeneous.sub
    | apply IsHomogeneous.C_mul
    | exact (h _).mul (h _)

end Minlp.StarForm
