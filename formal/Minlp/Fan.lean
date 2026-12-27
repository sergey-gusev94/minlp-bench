module

public import Minlp.FanDefs
public import Minlp.FanBranch
public import Minlp.FanHomogeneous
public import Minlp.FanOrders
public import Minlp.FanPolynomial
public import Mathlib.Algebra.Ring.SumsOfSquares

@[expose] public section

/-!
# The fan admits no polynomial sum of squares after any positive power

The four-vertex path arguments in `resource-rank-product-hulls` and
`signed-star-hulls` use even powers, which also guarantee nonnegativity.
The obstruction itself works for every positive exponent. The two
restrictions to three consecutive vertices force equal pure coefficients
at the endpoints. Examining the orders of the summands on one of the
zero branches then contradicts the missing mixed term on the endpoint plane.
-/

noncomputable section
namespace Minlp.Fan
open MvPolynomial

variable {ι : Type*} [Fintype ι] {d : ℕ} (f : ι → MvPolynomial (Fin 5) ℝ)

/-- Equality on real points already forces the homogeneous polynomial identity. -/
theorem summands_homogeneous
    (heq : ∀ x : Fin 5 → ℝ, ∑ j, (eval x (f j))^2 = fan (fun i => x i ^ d)) :
    ∀ j, (f j).IsHomogeneous d := by
  have h : (∑ j, f j ^ 2) = polynomial d := by
    apply MvPolynomial.funext
    intro x
    rw [map_sum, eval_polynomial, ← heq]
    simp only [map_pow]
  exact homogeneous_of_sos f d (h.symm ▸ polynomial_homogeneous d)

/-- A line through either zero branch gives the required order bound for
each square separately. -/
private theorem slice_orders (hd : 0 < d)
    (heq : ∀ x : Fin 5 → ℝ, ∑ j, (eval x (f j))^2 = fan (fun i => x i ^ d))
    (rev : Bool) (t u : ℝ) (hu : u^d = 1 + t^d) :
    ∀ j k, 2*k < d → (slice (f j) rev t u).coeff k = 0 := by
  apply low_orders (fun j => slice (f j) rev t u) (t^d)
  intro z
  have h : 1 - u^d + t^d = 0 := by rw [hu]; ring
  cases rev
  · simp only [slice_eval, heq, restrict hd, h, zero_pow (by decide : 2 ≠ 0), zero_add]
  · simp only [slice_eval_rev, heq, restrict_rev hd, h, zero_pow (by decide : 2 ≠ 0), zero_add]

/-- The two restrictions are proportional to the same power difference,
with proportionality fixed by the common middle monomial. -/
private theorem ends_equal (hd : 0 < d)
    (heq : ∀ x : Fin 5 → ℝ, ∑ j, (eval x (f j))^2 = fan (fun i => x i ^ d))
    (j : ι) :
    (slice (f j) false 0 0).coeff 0 = (slice (f j) false 0 0).coeff d := by
  have hom := summands_homogeneous f heq j
  have prop (rev : Bool) : ∃ a : ℝ, ∀ t : ℝ,
      (slice (f j) rev t 0).coeff 0 = a * (1 + t^d) := by
    have hb := slice_bideg hom.totalDegree_le rev 0
    obtain ⟨a, ha⟩ := branch hd hb (fun t u _ _ hu =>
      slice_orders f hd heq rev t u hu j 0 (by omega))
    exact ⟨a, fun t => by simpa [zero_pow hd.ne'] using ha t 0⟩
  obtain ⟨a,ha⟩ := prop false
  obtain ⟨b,hb⟩ := prop true
  rw [slice_reverse hom (le_refl d), Nat.sub_self, ha, hb,
    slice_shared hom.totalDegree_le ha hb hd]

/-- No finite family of real polynomials gives the fan after power substitution.
The only assumption on the family is the proposed pointwise identity. -/
theorem not_sos (hd : 0 < d) (f : ι → MvPolynomial (Fin 5) ℝ)
    (heq : ∀ x : Fin 5 → ℝ, ∑ j, (eval x (f j))^2 = fan (fun i => x i ^ d)) : False := by
  refine plane_contradiction (fun j => slice (f j) false 0 0) hd ?_ (ends_equal f hd heq) ?_
  · intro z
    simp only [slice_eval, heq, restrict hd, zero_pow hd.ne']
    ring
  · intro j k hk hl
    have hb := slice_bideg (summands_homogeneous f heq j).totalDegree_le false k
    exact branch_low (d := d) (by omega : d-k < d) hb
      (fun t u _ _ hu => slice_orders f hd heq false t u hu j k hl) 0 0

theorem finite_squares {R : Type*} [CommSemiring R] {p : R} (h : IsSumSq p) :
    ∃ (n : ℕ) (g : Fin n → R), p = ∑ j, g j ^ 2 := by
  induction h with
  | zero => exact ⟨0, 0, by simp⟩
  | sq_add a _ ih =>
    obtain ⟨n,g,rfl⟩ := ih
    exact ⟨n+1, Fin.cons a g, by simp [Fin.sum_univ_succ, sq]⟩

/-- Ring-theoretic formulation of the obstruction. -/
theorem not_isSumSq (hd : 0 < d) : ¬ IsSumSq (polynomial d) := by
  intro h
  obtain ⟨_,g,hg⟩ := finite_squares h
  apply not_sos hd g
  intro x
  rw [← eval_polynomial, hg, map_sum]
  simp only [map_pow]

end Minlp.Fan
