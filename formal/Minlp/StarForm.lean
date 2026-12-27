module

public import Minlp.Fan
public import Minlp.StarBranch
public import Minlp.StarFormRestrictions
public import Minlp.StarPolynomial

@[expose] public section

/-!
# The four-leaf star has no polynomial sum of squares at any positive power

The two positive branches in `signed-star-hulls/details.tex` have different
normalizations. On the first set a = 1, on the second set r = 1. After
restoring homogeneity, comparing the restrictions at the two hubs determines
the inner product of the outer leaf coefficients. One branch alone rules out
all products of distinct intermediate exponents in the middle coefficient.
-/

noncomputable section
namespace Minlp.StarForm
open MvPolynomial

variable {ι : Type*} [Fintype ι] {d : ℕ} (f : ι → MvPolynomial (Fin 6) ℝ)
  (hd : 0 < d)
  (heq : ∀ x : Fin 6 → ℝ, ∑ j, (eval x (f j))^2 = star (fun i => x i ^ d))

section
include hd heq

private theorem first_orders (t u v : ℝ) (hu : u^d = 2+t^d) (hv : v^d = 1*(1+u^d)) :
    ∀ j k, 2*k < d → (slice (f j) false t u v).coeff k = 0 := by
  apply Fan.low_orders (fun j => slice (f j) false t u v) ((4*u^d-t^d)/2)
  intro z
  simp only [slice_eval, heq, first_zero hd t u v z hu hv]

private theorem second_orders (t u v : ℝ) (hu : u^d = 1+t^d) (hv : v^d = 2*(1+u^d)) :
    ∀ j k, 2*k < d → (slice (f j) true t u v).coeff k = 0 := by
  apply Fan.low_orders (fun j => slice (f j) true t u v) ((v^d-1)/2)
  intro z
  simp only [slice_eval_rev, heq, second_zero hd t u v z hu hv]

/-- The power differences defining each positive branch span all degree-d
restrictions of a summand. Express them in the two completed squares. -/
theorem restrictions (j : ι) :
    ∃ α β γ θ : ℝ, First d (f j) α β ∧ Second d (f j) γ θ := by
  have hom := summands_homogeneous f heq j
  obtain ⟨p,q,hpq⟩ := branch hd (by norm_num : (0:ℝ) < 2) (by norm_num : (0:ℝ) < 1)
    (slice_trideg hom.totalDegree_le false 0) (fun t u v _ _ _ hu hv =>
      first_orders f hd heq t u v hu hv j 0 (by omega))
  obtain ⟨w,y,hwy⟩ := branch hd (by norm_num : (0:ℝ) < 1) (by norm_num : (0:ℝ) < 2)
    (slice_trideg hom.totalDegree_le true 0) (fun t u v _ _ _ hu hv =>
      second_orders f hd heq t u v hu hv j 0 (by omega))
  refine ⟨-2*p-q, q, w-2*y, -w, lift_first hom ?_, lift_second hom ?_⟩
  · intro t u v
    rw [hpq]
    ring
  · intro t u v
    rw [hwy]
    ring

private theorem positive_cross :
    ∑ j, (slice (f j) false 0 0 0).coeff 0 * (slice (f j) false 0 0 0).coeff d = 1/2 := by
  choose α β γ θ h using restrictions f hd heq
  rw [← leaf_cross f hd heq α β γ θ (fun j => (h j).1) (fun j => (h j).2)]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [slice_top (summands_homogeneous f heq j), (h j).2 0 0 0 1,
    Polynomial.coeff_zero_eq_eval_zero, slice_eval, (h j).1 0 0 1 0]
  simp [zero_pow hd.ne']

end

/-- The star obstruction holds for all positive powers, including the even
powers giving globally nonnegative forms. -/
theorem not_sos (hd : 0 < d) (f : ι → MvPolynomial (Fin 6) ℝ)
    (heq : ∀ x : Fin 6 → ℝ, ∑ j, (eval x (f j))^2 = star (fun i => x i ^ d)) : False := by
  refine plane_contradiction (fun j => slice (f j) false 0 0 0) hd ?_ (positive_cross f hd heq) ?_
  · intro z
    simp only [slice_eval, heq, leaf_plane hd]
  · intro j k hk hl
    have hb := slice_trideg (summands_homogeneous f heq j).totalDegree_le false k
    exact branch_low (d := d) (by omega : d-k < d)
      (by norm_num : (0:ℝ) < 2) (by norm_num : (0:ℝ) < 1) hb
      (fun t u v _ _ _ hu hv => first_orders f hd heq t u v hu hv j k hl) 0 0 0

theorem not_isSumSq (hd : 0 < d) : ¬ IsSumSq (polynomial d) := by
  intro h
  obtain ⟨_,g,hg⟩ := Fan.finite_squares h
  apply not_sos hd g
  intro x
  rw [← eval_polynomial, hg, map_sum]
  simp only [map_pow]

end Minlp.StarForm
