module

public import Minlp.PathCuts
public import Mathlib.Algebra.MvPolynomial.Funext
public import Mathlib.RingTheory.MvPolynomial.Homogeneous

@[expose] public section

/-!
# The five-vertex fan and its power substitutions

The same form occurs in the four-vertex path obstructions in
`resource-rank-product-hulls` and `signed-star-hulls`. We index vertices
from zero and use the orthant inequality from the path cuts.
-/

noncomputable section
namespace Minlp.Fan
open MvPolynomial

def fan (x : Fin 5 → ℝ) : ℝ := PathCuts.fan (x 0) (x 1) (x 2) (x 3) (x 4)

theorem copositive {x : Fin 5 → ℝ} (h : ∀ i, 0 ≤ x i) : 0 ≤ fan x :=
  PathCuts.copositive (h 0) (h 1) (h 2) (h 3) (h 4)

theorem nonneg {d : ℕ} (he : Even d) (x : Fin 5 → ℝ) :
    0 ≤ fan (fun i => x i ^ d) := copositive fun _ => he.pow_nonneg _

theorem reverse (a b c r s : ℝ) :
    fan ![s,r,c,b,a] = fan ![a,b,c,r,s] := by
  simp [fan, PathCuts.fan]
  ring

/-- The first three vertices form a square. Varying the last coordinate
adds only a pure square and the interaction with the central vertex. -/
theorem restrict {d : ℕ} (hd : 0 < d) (t u z : ℝ) :
    fan (fun i => (![1,u,t,0,z] : Fin 5 → ℝ) i ^ d) =
      (1 - u^d + t^d)^2 + z^(2*d) + 2*t^d*z^d := by
  simp [fan, PathCuts.fan, zero_pow hd.ne', mul_comm 2 d, pow_mul]
  ring

theorem restrict_rev {d : ℕ} (hd : 0 < d) (t u z : ℝ) :
    fan (fun i => (![z,0,t,u,1] : Fin 5 → ℝ) i ^ d) =
      (1 - u^d + t^d)^2 + z^(2*d) + 2*t^d*z^d := by
  rw [← restrict hd t u z]
  exact reverse (1^d) (u^d) (t^d) (0^d) (z^d)

/-- The homogeneous polynomial corresponding to the componentwise power substitution. -/
def polynomial (d : ℕ) : MvPolynomial (Fin 5) ℝ :=
  let y := fun i : Fin 5 => (X i : MvPolynomial (Fin 5) ℝ)^d
  y 0 ^ 2 + y 1 ^ 2 + y 2 ^ 2 + y 3 ^ 2 + y 4 ^ 2 -
    C 2 * (y 0*y 1 + y 1*y 2 + y 2*y 3 + y 3*y 4) +
    C 2 * (y 0*y 2 + y 1*y 3 + y 2*y 4)

theorem eval_polynomial (d : ℕ) (x : Fin 5 → ℝ) :
    eval x (polynomial d) = fan (fun i => x i ^ d) := by
  simp [polynomial, fan, PathCuts.fan]
  ring

theorem polynomial_homogeneous (d : ℕ) : (polynomial d).IsHomogeneous (2*d) := by
  have h (i : Fin 5) : ((X i : MvPolynomial (Fin 5) ℝ)^d).IsHomogeneous d :=
    isHomogeneous_X_pow i d
  rw [two_mul]
  simp only [polynomial, sq]
  repeat first
    | apply IsHomogeneous.add
    | apply IsHomogeneous.sub
    | apply IsHomogeneous.C_mul
    | exact (h _).mul (h _)

end Minlp.Fan
