module

public import Minlp.LowBox
public import Minlp.RadialKernels
public import Mathlib.Analysis.InnerProductSpace.PiL2

@[expose] public section

/-!
# Radial interval bounds on a cell

The columns of an affine map are `W (e i)` in an orthonormal basis. The
Gram matrix entries used by the low-dimensional search are the inner
products of these columns. There is no full-rank assumption.
-/

noncomputable section
namespace Minlp.LowBox
open Real InnerProductSpace RadialKernels
open scoped RealInnerProductSpace

variable {V E : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] {ι : Type*} [Fintype ι]

/-- The square root of the trace of the Gram matrix bounds the operator
norm used in the cubic error estimate. -/
theorem trace_bound (W : V →L[ℝ] E) (e : OrthonormalBasis ι ℝ V) :
    ‖W‖ ≤ √(∑ i, ⟪W (e i), W (e i)⟫) := by
  simp only [real_inner_self_eq_norm_sq]
  apply W.opNorm_le_bound (sqrt_nonneg _)
  intro x
  calc
    ‖W x‖ = ‖∑ i, ⟪e i, x⟫ • W (e i)‖ := by
      nth_rw 1 [← e.sum_repr' x]
      simp only [map_sum, map_smul]
    _ ≤ ∑ i, ‖⟪e i, x⟫ • W (e i)‖ := norm_sum_le _ _
    _ = ∑ i, ‖W (e i)‖ * ‖⟪e i, x⟫‖ := by simp only [norm_smul, mul_comm]
    _ ≤ _ := by
      simpa only [e.sum_sq_norm_inner_right, sqrt_sq (norm_nonneg _)] using
        sum_mul_le_sqrt_mul_sqrt Finset.univ (fun i => ‖W (e i)‖) (fun i => ‖⟪e i, x⟫‖)

/-- A centered box with coordinate radii `ρ` lies in its Euclidean
circumball, as required to use a uniform cubic remainder. -/
theorem box_radius (e : OrthonormalBasis ι ℝ V) {d : V} {ρ : ι → ℝ}
    (h : ∀ i, |⟪e i, d⟫| ≤ ρ i) : ‖d‖ ≤ √(∑ i, ρ i ^ 2) := by
  rw [← sqrt_sq (norm_nonneg d), ← e.sum_sq_norm_inner_right]
  apply sqrt_le_sqrt
  apply Finset.sum_le_sum
  intro i _
  exact pow_le_pow_left₀ (norm_nonneg _) (by simpa only [Real.norm_eq_abs] using h i) _

/-- With `2 b ≤ a²`, the natural enclosure of a radial profile is [0,1]. -/
theorem profile_range {a b r : ℝ} (ha : 0 < a) (hb : 0 ≤ b)
    (h : 2*b ≤ a^2) (hr : 0 ≤ r) : profile a b r ∈ Set.Icc (0 : ℝ) 1 := by
  have h₂ := Real.sum_le_exp_of_nonneg (mul_nonneg ha.le hr) 3
  norm_num [Finset.sum_range_succ] at h₂
  unfold profile
  refine ⟨by positivity, ?_⟩
  rw [exp_neg, ← div_eq_mul_inv, div_le_iff₀ (exp_pos _), one_mul]
  nlinarith only [h₂, mul_le_mul_of_nonneg_right h (sq_nonneg r)]

/-- Entries of the gradient and Hessian pulled back along two columns.
The quotient at zero is the continuous extension, as its numerator and
the limiting value both vanish. -/
theorem radial_entries (a b : ℝ) (x u v : E) :
    ⟪gradient a b x, u⟫ = P a b ‖x‖ * ⟪x, u⟫ ∧
    ⟪hessian a b x u, v⟫ = P a b ‖x‖ * ⟪u, v⟫ + exp (-(a*‖x‖)) *
      (a*(a^2-3*b) * (⟪x, u⟫ * ⟪x, v⟫ / ‖x‖) + a^2*b * (⟪x, u⟫ * ⟪x, v⟫)) := by
  refine ⟨real_inner_smul_left _ _ _, ?_⟩
  by_cases hx : x = 0
  · subst x
    simp [hessian, radial, real_inner_smul_left]
  have hnorm := norm_ne_zero_iff.mpr hx
  simp only [hessian, radial, add_apply, smul_apply,
    ContinuousLinearMap.id_apply, rankOne_apply, NormedSpace.normalize, inner_add_left,
    real_inner_smul_left, P']
  field_simp

/-- The quotient bound used instead of division when the interval for
the radius touches zero. Here `u` and `v` are any two columns of `W`. -/
theorem radial_quotient (x u v : E) :
    |⟪x, u⟫ * ⟪x, v⟫| / ‖x‖ ≤
      min (|⟪x, u⟫| * √⟪v, v⟫) (|⟪x, v⟫| * √⟪u, u⟫) := by
  simp only [real_inner_self_eq_norm_sq, sqrt_sq (norm_nonneg _), abs_mul]
  by_cases hx : x = 0
  · simp [hx]
  have bound (w : E) : |⟪x, w⟫| ≤ ‖x‖ * ‖w‖ := by
    simpa only [Real.norm_eq_abs] using (norm_inner_le_norm (𝕜 := ℝ) x w)
  apply le_min <;> rw [div_le_iff₀ (norm_pos_iff.mpr hx)]
  · exact (mul_le_mul_of_nonneg_left (bound v) (abs_nonneg ⟪x, u⟫)).trans_eq (by ring)
  · exact (mul_le_mul_of_nonneg_right (bound u) (abs_nonneg ⟪x, v⟫)).trans_eq (by ring)

/-- Transfer a cubic remainder in Euclidean norm to a bound computed by
enumerating faces in box coordinates. Both coefficient enclosures are
taken at the midpoint. The radial sum theorem supplies `remainder`. -/
theorem cubic_cell [DecidableEq ι] (e : OrthonormalBasis ι ℝ V)
    {F : V → ℝ} {m : V} {g : V →L[ℝ] ℝ} {H : V →L[ℝ] V →L[ℝ] ℝ}
    (symm : ∀ u v, H u v = H v u) {L : ℝ} (hL : 0 ≤ L)
    (remainder : ∀ d, |F (m+d) - (F m + g d + H d d / 2)| ≤ L * ‖d‖^3 / 6)
    {Q : QuadraticBox.Model ι} (zero : Q.c = 0)
    {ρ δ : ι → ℝ} {D : ι → ι → ℝ} (hρ : ∀ i, 0 ≤ ρ i)
    (hg : ∀ i, |g (e i) - Q.g (Pi.single i 1)| ≤ δ i)
    (hH : ∀ i j, |H (e i) (e j) - Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j)
    (A : FaceBounds Q (-ρ) ρ) {a : ℝ} (ha : a ≤ F m) :
    ∃ h : A.values.Nonempty, ∀ d : V, (∀ i, |⟪e i, d⟫| ≤ ρ i) →
      a + A.values.min' h - reserve ρ δ D - L * (√(∑ i, ρ i^2))^3 / 6 ≤ F (m+d) := by
  obtain ⟨h, hl⟩ := faces A (fun i => (neg_nonpos.mpr (hρ i)).trans (hρ i))
  let T : (ι → ℝ) →L[ℝ] V := ∑ i, (ContinuousLinearMap.proj i).smulRight (e i)
  have col (i : ι) : T (Pi.single i 1) = e i := by
    simp [T, _root_.sum_apply, Pi.single_apply]
  let P : QuadraticBox.Model ι :=
    ⟨0, g.comp T, (ContinuousLinearMap.precomp ℝ T).comp (H.comp T),
      fun x y => symm (T x) (T y)⟩
  have gp (i : ι) : |P.g (Pi.single i 1) - Q.g (Pi.single i 1)| ≤ δ i := by
    simpa only [P, ContinuousLinearMap.comp_apply, col] using hg i
  have hp (i j : ι) :
      |P.H (Pi.single i 1) (Pi.single j 1) - Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j := by
    change |H (T (Pi.single i 1)) (T (Pi.single j 1)) - _| ≤ _
    rw [col, col]
    exact hH i j
  refine ⟨h, fun d hd => ?_⟩
  let x := fun i => ⟪e i, d⟫
  have tx : T x = d := by
    simpa [T, x, _root_.sum_apply] using e.sum_repr' d
  have hR : L * ‖d‖^3 / 6 ≤ L * (√(∑ i, ρ i^2))^3 / 6 := by
    gcongr
    exact box_radius e hd
  have model : F (m + T 0) + QuadraticBox.value P (x-0) - P.c -
      L * (√(∑ i, ρ i^2))^3 / 6 ≤ F (m + T x) := by
    simp only [P, QuadraticBox.value, ContinuousLinearMap.comp_apply,
      ContinuousLinearMap.precomp_apply, sub_zero, map_zero, add_zero, tx, zero_add]
    linarith only [hR, (abs_le.mp (remainder d)).1]
  have z : a ≤ F (m + T 0) := by simpa using ha
  have r : ∀ i, |(x-0) i| ≤ ρ i := by simpa using hd
  simpa only [tx, zero, sub_zero] using
    with_reserve (F := fun v => F (m + T v)) P r gp hp z model hl

end Minlp.LowBox
