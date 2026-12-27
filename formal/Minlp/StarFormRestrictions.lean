module

public import Minlp.StarFormDefs
public import Minlp.FanHomogeneous
public import Minlp.StarOrders
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Tactic.NormNum

@[expose] public section

/-!
# Restrictions of the six-variable star form

Use the order r, s, a, b, c, e from the four-leaf star argument in
`signed-star-hulls/details.tex`. On each zero branch, varying the opposite
leaf gives a univariate polynomial whose only possible exponents are d
and 2d. The two restrictions agree at the two hub axes.
-/

noncomputable section
namespace Minlp.StarForm
open MvPolynomial

variable {ι : Type*} [Fintype ι] {d : ℕ}

theorem first_zero (hd : 0 < d) (t u v z : ℝ)
    (hu : u^d = 2+t^d) (hv : v^d = 1*(1+u^d)) :
    star (fun i => (![u,t,1,v,0,z] : Fin 6 → ℝ) i ^ d) =
      z^(2*d) + 2*((4*u^d-t^d)/2)*z^d := by
  simp [star, zero_pow hd.ne', Nat.mul_comm 2 d, pow_mul, hv, hu]
  ring

theorem second_zero (hd : 0 < d) (t u v z : ℝ)
    (hu : u^d = 1+t^d) (hv : v^d = 2*(1+u^d)) :
    star (fun i => (![1,v,z,0,u,t] : Fin 6 → ℝ) i ^ d) =
      z^(2*d) + 2*((v^d-1)/2)*z^d := by
  simp [star, zero_pow hd.ne', Nat.mul_comm 2 d, pow_mul, hv, hu]
  ring

theorem leaf_plane (hd : 0 < d) (z : ℝ) :
    star (fun i => (![0,0,1,0,0,z] : Fin 6 → ℝ) i ^ d) = z^(2*d)+1 := by
  simp [star, zero_pow hd.ne', Nat.mul_comm 2 d, pow_mul]
  ring

def First (d : ℕ) (g : MvPolynomial (Fin 6) ℝ) (α β : ℝ) : Prop :=
  ∀ r s a b : ℝ, eval ![r,s,a,b,0,0] g = α*(a^d + (s^d-r^d)/2) + β*(b^d + (s^d-3*r^d)/2)

def Second (d : ℕ) (g : MvPolynomial (Fin 6) ℝ) (γ θ : ℝ) : Prop :=
  ∀ r s c e : ℝ, eval ![r,s,0,0,c,e] g = γ*(c^d + (2*r^d-s^d)/2) + θ*(e^d + (4*r^d-s^d)/2)

/-- Compare the r and s coefficients of the two restrictions. -/
theorem shared_hubs (hd : 0 < d) {g : MvPolynomial (Fin 6) ℝ} {α β γ θ : ℝ}
    (h₁ : First d g α β) (h₂ : Second d g γ θ) : θ = (α-β)/2 := by
  have hr := (h₁ 1 0 0 0).symm.trans (h₂ 1 0 0 0)
  have hs := (h₁ 0 1 0 0).symm.trans (h₂ 0 1 0 0)
  simp only [zero_pow hd.ne', one_pow] at hr hs
  linarith only [hr,hs]

variable (f : ι → MvPolynomial (Fin 6) ℝ)

theorem summands_homogeneous
    (heq : ∀ x : Fin 6 → ℝ, ∑ j, (eval x (f j))^2 = star (fun i => x i ^ d)) :
    ∀ j, (f j).IsHomogeneous d := by
  have h : (∑ j, f j ^ 2) = polynomial d := by
    apply MvPolynomial.funext
    intro x
    rw [map_sum, eval_polynomial, ← heq]
    simp only [map_pow]
  exact Fan.homogeneous_of_sos f d (h.symm ▸ polynomial_homogeneous d)

/-- Three evaluations in the first restriction determine both norms
and the inner product. The relation on the hub axes then fixes α ⋅ θ. -/
theorem leaf_cross (hd : 0 < d)
    (heq : ∀ x : Fin 6 → ℝ, ∑ j, (eval x (f j))^2 = star (fun i => x i ^ d))
    (α β γ θ : ι → ℝ) (h₁ : ∀ j, First d (f j) (α j) (β j))
    (h₂ : ∀ j, Second d (f j) (γ j) (θ j)) :
    ∑ j, α j * θ j = 1/2 := by
  refine cross_terms α β θ ?_ ?_ ?_ fun j => shared_hubs hd (h₁ j) (h₂ j)
  · simpa [fun j => h₁ j 0 0 1 0, zero_pow hd.ne', star] using heq ![0,0,1,0,0,0]
  · simpa [fun j => h₁ j 0 0 0 1, zero_pow hd.ne', star] using heq ![0,0,0,1,0,0]
  · have h := heq ![0,0,1,1,0,0]
    norm_num [fun j => h₁ j 0 0 1 1, zero_pow hd.ne', star] at h
    exact h

end Minlp.StarForm
