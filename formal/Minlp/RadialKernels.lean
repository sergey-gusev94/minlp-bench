module

public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Analysis.Normed.Module.Normalize
public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Module

@[expose] public section

/-!
# Whole-expression bounds for signed radial kernels

See `report/topics/composite-envelopes/method.tex`. The profile
`(1 + a*r + b*r^2) * exp (-a*r)` need not satisfy the Matérn identity
`3*b = a^2`. We compare rank-one operators directly across the origin,
so no third derivative at the origin is needed.
-/

noncomputable section
open Real Set Filter InnerProductSpace
open scoped RealInnerProductSpace Topology

namespace Minlp.RadialKernels

def profile (a b r : ℝ) : ℝ := (1 + a*r + b*r^2) * exp (-(a*r))

def P (a b r : ℝ) : ℝ := (2*b - a^2 - a*b*r) * exp (-(a*r))

def P' (a b r : ℝ) : ℝ := (a*(a^2-3*b) + a*b*(a*r)) * exp (-(a*r))

private def P'' (a b r : ℝ) : ℝ :=
  (a^2*b - a*(a*(a^2-3*b)) - a^3*b*r) * exp (-(a*r))

private def M (a b : ℝ) := a*|a^2-3*b| + a*b

private def N (a b : ℝ) := a*|a^2-3*b| + 3*a*b

/-- Uniform Hessian Lipschitz bound for a single radial kernel. -/
def L₃ (a b : ℝ) := 5*a*|a^2-3*b| + 7*a*b

private theorem d_exp (a r : ℝ) :
    HasDerivAt (fun u => exp (-(a*u))) (-(a*exp (-(a*r)))) r := by
  convert! (((hasDerivAt_id' r).const_mul a).neg.exp) using 1
  simp [Pi.neg_apply, mul_comm]

theorem d_profile (a b r : ℝ) : HasDerivAt (profile a b) (r * P a b r) r := by
  have h := ((hasDerivAt_const r (1 : ℝ)).add ((hasDerivAt_id' r).const_mul a)).add
    (((hasDerivAt_id' r).pow 2).const_mul b)
  convert! h.mul (d_exp a r) using 1
  simp [P, Pi.pow_apply, Pi.add_apply]
  ring

theorem d_P (a b r : ℝ) : HasDerivAt (P a b) (P' a b r) r := by
  have h := (hasDerivAt_const r (2*b - a^2)).sub ((hasDerivAt_id' r).const_mul (a*b))
  convert! h.mul (d_exp a r) using 1
  simp [P', Pi.sub_apply]
  ring

private theorem d_P' (a b r : ℝ) : HasDerivAt (P' a b) (P'' a b r) r := by
  have h := (hasDerivAt_const r (a*(a^2-3*b))).add
    (((hasDerivAt_id' r).const_mul a).const_mul (a*b))
  convert! h.mul (d_exp a r) using 1
  simp [P'', Pi.add_apply]
  ring

variable {a b : ℝ}

private theorem exp_bounds {u : ℝ} (hu : 0 ≤ u) :
    u * exp (-u) ≤ 1 ∧ u^2 * exp (-u) ≤ 2 := by
  rw [exp_neg, ← div_eq_mul_inv, ← div_eq_mul_inv, div_le_iff₀ (exp_pos u),
    div_le_iff₀ (exp_pos u)]
  have h := Real.pow_div_factorial_le_exp u hu 2
  norm_num at h
  constructor
  · linarith [Real.add_one_le_exp u]
  · linarith

private theorem P'_bound (ha : 0 < a) (hb : 0 ≤ b) {r : ℝ} (hr : 0 ≤ r) :
    |P' a b r| ≤ M a b := by
  have hu := mul_nonneg ha.le hr
  have he := (exp_bounds hu).1
  have he' : exp (-(a*r)) ≤ 1 := Real.exp_le_one_iff.mpr (neg_nonpos.mpr hu)
  unfold P' M
  rw [abs_mul, abs_of_pos (exp_pos _)]
  calc
    _ ≤ (|a*(a^2-3*b)| + |a*b*(a*r)|) * exp (-(a*r)) :=
      mul_le_mul_of_nonneg_right (abs_add_le _ _) (exp_pos _).le
    _ = a*|a^2-3*b| * exp (-(a*r)) + a*b * (a*r * exp (-(a*r))) := by
      rw [abs_of_nonneg (show 0 ≤ a*b*(a*r) by positivity), abs_mul, abs_of_pos ha]
      ring
    _ ≤ _ := add_le_add (mul_le_of_le_one_right (by positivity) he')
      (mul_le_of_le_one_right (by positivity) he)

private theorem P''_bound (ha : 0 < a) (hb : 0 ≤ b) {r : ℝ} (hr : 0 ≤ r) :
    r * |P'' a b r| ≤ N a b := by
  obtain ⟨h₁,h₂⟩ := exp_bounds (mul_nonneg ha.le hr)
  have he := exp_pos (-(a*r))
  rw [← abs_of_nonneg hr, ← abs_mul]
  rw [abs_of_nonneg hr]
  have eq : r * P'' a b r =
      a*b * (a*r * exp (-(a*r))) - a*(a^2-3*b) * (a*r * exp (-(a*r))) -
      a*b * ((a*r)^2 * exp (-(a*r))) := by unfold P''; ring
  rw [eq]
  refine (abs_sub _ _).trans ((add_le_add_left (abs_sub _ _) _).trans ?_)
  rw [abs_of_nonneg (show 0 ≤ a*b*(a*r*exp (-(a*r))) by positivity),
    abs_of_nonneg (show 0 ≤ a*b*((a*r)^2*exp (-(a*r))) by positivity),
    abs_mul (a * (a^2-3*b)), abs_of_nonneg (show 0 ≤ a*r*exp (-(a*r)) by positivity),
    abs_mul a, abs_of_pos ha]
  unfold N
  linarith only [mul_le_mul_of_nonneg_left h₁ (show 0 ≤ a*b by positivity),
    mul_le_mul_of_nonneg_left h₁ (show 0 ≤ a*|a^2-3*b| by positivity),
    mul_le_mul_of_nonneg_left h₂ (show 0 ≤ a*b by positivity)]

private theorem profile_diff (ha : 0 < a) (hb : 0 ≤ b) {r s : ℝ}
    (hr : 0 ≤ r) (hrs : r ≤ s) :
    |P a b s - P a b r| ≤ M a b * (s-r) ∧
    r * |P' a b s - P' a b r| ≤ N a b * (s-r) := by
  constructor
  · simpa only [Real.norm_eq_abs] using norm_image_sub_le_of_norm_deriv_le_segment'
      (a := r) (b := s) (C := M a b) (f' := P' a b)
      (fun x _ => (d_P a b x).hasDerivWithinAt)
      (fun _ hx => Real.norm_eq_abs _ ▸ P'_bound ha hb (hr.trans hx.1))
      s (right_mem_Icc.mpr hrs)
  · have hd : ∀ t ∈ Ico r s, ‖r * P'' a b t‖ ≤ N a b := by
      intro t ht
      rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg hr]
      exact (mul_le_mul_of_nonneg_right ht.1 (abs_nonneg _)).trans (P''_bound ha hb (hr.trans ht.1))
    have h := norm_image_sub_le_of_norm_deriv_le_segment'
      (f := fun t => r * P' a b t) (f' := fun t => r * P'' a b t)
      (fun x _ => ((d_P' a b x).const_mul r).hasDerivWithinAt)
      hd s (right_mem_Icc.mpr hrs)
    rwa [Real.norm_eq_abs, ← mul_sub, abs_mul, abs_of_nonneg hr] at h

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def kernel (a b : ℝ) (x : E) : ℝ := profile a b ‖x‖

def gradient (a b : ℝ) (x : E) : E := P a b ‖x‖ • x

def radial (x : E) : E →L[ℝ] E := rankOne ℝ x (NormedSpace.normalize x)

def hessian (a b : ℝ) (x : E) : E →L[ℝ] E :=
  P a b ‖x‖ • ContinuousLinearMap.id ℝ E + P' a b ‖x‖ • radial x

theorem norm_deriv {x : E} (hx : x ≠ 0) :
    HasFDerivAt (fun y : E => ‖y‖) (innerSL ℝ (NormedSpace.normalize x)) x := by
  have h := (hasStrictFDerivAt_norm_sq x).hasFDerivAt.sqrt (by simp [hx])
  simp only [Real.sqrt_sq (norm_nonneg _)] at h
  convert! h using 1
  ext d
  simp [NormedSpace.normalize, two_smul]
  field_simp
  ring

theorem kernel_deriv (a b : ℝ) (x : E) :
    HasFDerivAt (kernel a b) (innerSL ℝ (gradient a b x)) x := by
  by_cases hx : x = 0
  · subst x
    have hk := hasFDerivAt_iff_tendsto.mp (d_profile a b 0).hasFDerivAt
    have ht : Tendsto (fun x : E => ‖x‖) (𝓝 0) (𝓝 0) := by
      simpa using (continuous_norm.continuousAt (x := (0 : E))).tendsto
    rw [hasFDerivAt_iff_tendsto]
    simpa [Function.comp_def, kernel, gradient] using hk.comp ht
  · convert! (d_profile a b ‖x‖).comp_hasFDerivAt x (norm_deriv hx) using 1
    ext d
    simp [gradient, NormedSpace.normalize]
    field_simp

theorem gradient_deriv (a b : ℝ) (x : E) :
    HasFDerivAt (gradient a b) (hessian a b x) x := by
  by_cases hx : x = 0
  · subst x
    rw [hasFDerivAt_iff_tendsto]
    have ht : Tendsto (fun x : E => ‖x‖) (𝓝 0) (𝓝 0) := by
      simpa using (continuous_norm.continuousAt (x := (0 : E))).tendsto
    have h := (((d_P a b 0).continuousAt.tendsto.comp ht).sub_const (P a b 0)).norm
    rw [sub_self, norm_zero] at h
    refine h.congr' (Eventually.of_forall ?_)
    intro y
    by_cases hy : y = 0
    · simp [hy, hessian, gradient]
    · simp [hessian, gradient, radial, ← sub_smul, norm_smul]
      field_simp
  · convert! ((d_P a b ‖x‖).comp_hasFDerivAt x (norm_deriv hx)).smul
      (hasFDerivAt_id (𝕜 := ℝ) x) using 1
    ext d
    simp [hessian, radial, mul_smul]

private theorem unit_le (x : E) : ‖NormedSpace.normalize x‖ ≤ 1 := by
  by_cases hx : x = 0
  · simp [hx]
  · exact (NormedSpace.norm_normalize hx).le

private theorem radial_norm (x : E) : ‖radial x‖ ≤ ‖x‖ := by
  rw [radial, norm_rankOne]
  exact mul_le_of_le_one_right (norm_nonneg _) (unit_le _)

private theorem radial_diff (x y : E) : ‖radial y - radial x‖ ≤ 3 * ‖y - x‖ := by
  let u := NormedSpace.normalize (V := E)
  have hu : ‖x‖ * ‖u y - u x‖ ≤ 2 * ‖y - x‖ := by
    have eq : ‖x‖ • (u y - u x) = (y - x) - (‖y‖-‖x‖) • u y := by
      rw [smul_sub, sub_smul]
      simp only [u, NormedSpace.norm_smul_normalize]
      abel
    have h := norm_sub_le (y-x) ((‖y‖-‖x‖) • u y)
    rw [← eq, norm_smul, norm_smul, Real.norm_eq_abs, abs_of_nonneg (norm_nonneg _),
      Real.norm_eq_abs] at h
    have h' := (mul_le_of_le_one_right (abs_nonneg (‖y‖-‖x‖)) (unit_le y)).trans
      (abs_norm_sub_norm_le y x)
    exact h.trans (by rw [two_mul]; exact add_le_add le_rfl h')
  have eq : radial y - radial x = rankOne ℝ (y-x) (u y) + rankOne ℝ x (u y-u x) := by
    simp only [radial, u, map_sub, sub_apply]
    abel
  rw [eq]
  refine (norm_add_le _ _).trans ?_
  rw [norm_rankOne, norm_rankOne]
  have h : ‖y-x‖ * ‖u y‖ ≤ ‖y-x‖ := mul_le_of_le_one_right (norm_nonneg _) (unit_le y)
  linarith only [h,hu]

private theorem hessian_bound_aux (ha : 0 < a) (hb : 0 ≤ b) (x y : E) (h : ‖x‖ ≤ ‖y‖) :
    ‖hessian a b y - hessian a b x‖ ≤ L₃ a b * ‖y - x‖ := by
  have hM : 0 ≤ M a b := by unfold M; positivity
  have hN : 0 ≤ N a b := by unfold N; positivity
  obtain ⟨hp, hp'⟩ := profile_diff ha hb (norm_nonneg x) h
  let I := ContinuousLinearMap.id ℝ E
  have hI : ‖(P a b ‖y‖ - P a b ‖x‖) • I‖ ≤ M a b * ‖y-x‖ := by
    rw [norm_smul, Real.norm_eq_abs]
    exact (mul_le_of_le_one_right (abs_nonneg _) ContinuousLinearMap.norm_id_le).trans
      (hp.trans (mul_le_mul_of_nonneg_left (norm_sub_norm_le y x) hM))
  have hr : ‖(P' a b ‖y‖ - P' a b ‖x‖) • radial x‖ ≤ N a b * ‖y-x‖ := by
    rw [norm_smul, Real.norm_eq_abs, mul_comm]
    exact (mul_le_mul_of_nonneg_right (radial_norm x) (abs_nonneg _)).trans
      (hp'.trans (mul_le_mul_of_nonneg_left (norm_sub_norm_le y x) hN))
  have hd : ‖P' a b ‖y‖ • (radial y - radial x)‖ ≤ M a b * (3 * ‖y-x‖) := by
    rw [norm_smul, Real.norm_eq_abs]
    exact mul_le_mul (P'_bound ha hb (norm_nonneg y)) (radial_diff x y) (norm_nonneg _) hM
  have eq : hessian a b y - hessian a b x =
      (P a b ‖y‖ - P a b ‖x‖) • I + (P' a b ‖y‖ - P' a b ‖x‖) • radial x +
      P' a b ‖y‖ • (radial y - radial x) := by
    simp only [hessian, I, sub_smul, smul_sub]
    abel
  rw [eq]
  refine (norm_add_le _ _).trans ((add_le_add
    ((norm_add_le _ _).trans (add_le_add hI hr)) hd).trans ?_)
  unfold L₃ M N
  exact le_of_eq (by ring)

/-- The bound is global in operator norm, including segments through zero. -/
theorem hessian_bound (ha : 0 < a) (hb : 0 ≤ b) (x y : E) :
    ‖hessian a b y - hessian a b x‖ ≤ L₃ a b * ‖y - x‖ := by
  rcases le_total ‖x‖ ‖y‖ with h | h
  · exact hessian_bound_aux ha hb x y h
  · rw [norm_sub_rev, norm_sub_rev y x]
    exact hessian_bound_aux ha hb y x h

/-- Compare the derivative error with a quadratic, then the function error
with a cubic, using only the first two derivatives along the segment. -/
private theorem cubic {f g q : ℝ → ℝ} {C : ℝ}
    (df : ∀ t, HasDerivAt f (g t) t) (dg : ∀ t, HasDerivAt g (q t) t)
    (hq : ∀ t ∈ Ico (0 : ℝ) 1, ‖q t - q 0‖ ≤ C*t) :
    |f 1 - (f 0 + g 0 + q 0/2)| ≤ C/6 := by
  let e₁ := fun t => g t - (g 0 + t*q 0)
  have de₁ (t : ℝ) : HasDerivAt e₁ (q t - q 0) t := by
    simpa [e₁] using! (dg t).sub (((hasDerivAt_id' t).mul_const (q 0)).const_add (g 0))
  have d₂ (t : ℝ) : HasDerivAt (fun u => C*u^2/2) (C*t) t := by
    convert! ((((hasDerivAt_id' t).pow 2).const_mul C).div_const 2) using 1
    norm_num
    ring
  have h₁ := image_norm_le_of_norm_deriv_right_le_deriv_boundary
    (f := e₁) (f' := fun t => q t - q 0)
    (fun t _ => (de₁ t).continuousAt.continuousWithinAt)
    (fun t _ => (de₁ t).hasDerivWithinAt) (by simp [e₁]) d₂ hq
  let e₀ := fun t => f t - (f 0 + g 0*t + q 0*t^2/2)
  have de₀ (t : ℝ) : HasDerivAt e₀ (e₁ t) t := by
    convert! (df t).sub ((((hasDerivAt_id' t).const_mul (g 0)).const_add (f 0)).add
      ((((hasDerivAt_id' t).pow 2).const_mul (q 0)).div_const 2)) using 1
    simp [e₁]
    ring
  have d₃ (t : ℝ) : HasDerivAt (fun u => C*u^3/6) (C*t^2/2) t := by
    convert! ((((hasDerivAt_id' t).pow 3).const_mul C).div_const 6) using 1
    norm_num
    ring
  have h₀ := image_norm_le_of_norm_deriv_right_le_deriv_boundary
    (a := 0) (b := 1) (f := e₀) (f' := e₁)
    (fun t _ => (de₀ t).continuousAt.continuousWithinAt)
    (fun t _ => (de₀ t).hasDerivWithinAt) (by simp [e₀]) d₃
    (fun _ ht => h₁ (Ico_subset_Icc_self ht)) (x := 1) (by simp)
  simpa [e₀, Real.norm_eq_abs] using h₀

/-- The quadratic part of a single atom at the midpoint. -/
def quadratic (a b : ℝ) (x d : E) : ℝ :=
  kernel a b x + ⟪gradient a b x, d⟫ + ⟪hessian a b x d, d⟫ / 2

theorem atom_taylor_of_bound {L : ℝ}
    (bound : ∀ x y : E, ‖hessian a b y - hessian a b x‖ ≤ L * ‖y-x‖)
    (x d : E) :
    |kernel a b (x+d) - quadratic a b x d| ≤ L * ‖d‖^3 / 6 := by
  let u := fun t : ℝ => x + t • d
  have du (t : ℝ) : HasDerivAt u d t := by
    simpa [u] using ((hasDerivAt_id' t).smul_const d).const_add x
  let g := fun t => ⟪gradient a b (u t), d⟫
  let q := fun t => ⟪hessian a b (u t) d, d⟫
  have df (t : ℝ) : HasDerivAt (kernel a b ∘ u) (g t) t :=
    (kernel_deriv a b (u t)).comp_hasDerivAt t (du t)
  have dg (t : ℝ) : HasDerivAt g (q t) t := by
    have h := ((gradient_deriv a b (u t)).comp_hasDerivAt t (du t)).inner ℝ (hasDerivAt_const t d)
    simpa only [g, q, inner_zero_right, zero_add, Function.comp_apply] using h
  have hq (t : ℝ) (ht : t ∈ Ico (0 : ℝ) 1) : ‖q t - q 0‖ ≤ L * ‖d‖^3 * t := by
    let T := hessian a b (u t) - hessian a b (u 0)
    have h := bound (u 0) (u t)
    have hv : ‖u t - u 0‖ = t * ‖d‖ := by simp [u, norm_smul, abs_of_nonneg ht.1]
    rw [hv] at h
    change ‖T‖ ≤ _ at h
    unfold q
    rw [← inner_sub_left]
    change ‖⟪T d, d⟫‖ ≤ _
    refine (norm_inner_le_norm _ _).trans ?_
    calc
      _ ≤ (L * (t * ‖d‖)) * ‖d‖ * ‖d‖ := by
        gcongr
        exact (T.le_opNorm d).trans (mul_le_mul_of_nonneg_right h (norm_nonneg _))
      _ = _ := by ring
  simpa [u, g, q, quadratic] using cubic df dg hq

theorem atom_taylor (ha : 0 < a) (hb : 0 ≤ b) (x d : E) :
    |kernel a b (x+d) - quadratic a b x d| ≤ L₃ a b * ‖d‖^3 / 6 :=
  atom_taylor_of_bound (hessian_bound ha hb) x d

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] {ι : Type*}

/-- The coordinates of each affine image may have their own metric and offset.
Subtracting a chosen support slope is absorbed in the linear part `l`. -/
def objective (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ) (w a b : ι → ℝ)
    (W : ι → V →L[ℝ] E) (z : ι → E) (x : V) : ℝ :=
  c + l x + ∑ i ∈ s, w i * kernel (a i) (b i) (W i x + z i)

/-- This is one signed quadratic. Its coefficients retain cancellation. -/
def model (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ) (w a b : ι → ℝ)
    (W : ι → V →L[ℝ] E) (z : ι → E) (m d : V) : ℝ :=
  c + l (m+d) + ∑ i ∈ s, w i * quadratic (a i) (b i) (W i m + z i) (W i d)

def Λ (s : Finset ι) (w a b σ : ι → ℝ) : ℝ :=
  ∑ i ∈ s, |w i| * σ i ^ 3 * L₃ (a i) (b i)

variable {s : Finset ι} {A B σ : ι → ℝ} {W : ι → V →L[ℝ] E}

/-- The sum can have arbitrary signs and singular affine maps. -/
theorem signed_taylor_of_bound {L : ι → ℝ}
    (nonneg : ∀ i ∈ s, 0 ≤ L i)
    (bound : ∀ i ∈ s, ∀ x y : E, ‖hessian (A i) (B i) y - hessian (A i) (B i) x‖ ≤ L i * ‖y-x‖)
    (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i) (c : ℝ) (l : V →L[ℝ] ℝ) (w : ι → ℝ) (z : ι → E)
    (m d : V) :
    |objective s c l w A B W z (m+d) - model s c l w A B W z m d| ≤
      (∑ i ∈ s, |w i| * σ i ^ 3 * L i) * ‖d‖^3 / 6 := by
  unfold objective model
  rw [add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib, Finset.sum_mul, Finset.sum_div]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum ?_)
  intro i hi
  rw [← mul_sub, abs_mul, map_add, add_right_comm (W i m)]
  have h := atom_taylor_of_bound (bound i hi) (W i m + z i) (W i d)
  have hd := ((W i).le_opNorm d).trans (mul_le_mul_of_nonneg_right (hσ i hi) (norm_nonneg _))
  have hL := nonneg i hi
  refine (mul_le_mul_of_nonneg_left h (abs_nonneg (w i))).trans ?_
  calc
    _ ≤ |w i| * (L i * (σ i * ‖d‖)^3 / 6) := by gcongr
    _ = _ := by ring

theorem signed_taylor (ha : ∀ i ∈ s, 0 < A i) (hb : ∀ i ∈ s, 0 ≤ B i)
    (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i) (c : ℝ) (l : V →L[ℝ] ℝ) (w : ι → ℝ) (z : ι → E)
    (m d : V) :
    |objective s c l w A B W z (m+d) - model s c l w A B W z m d| ≤
      Λ s w A B σ * ‖d‖^3 / 6 := by
  refine signed_taylor_of_bound (L := fun i => L₃ (A i) (B i)) ?_
    (fun i hi => hessian_bound (ha i hi) (hb i hi)) hσ c l w z m d
  intro i hi
  have := ha i hi
  have := hb i hi
  unfold L₃
  positivity

/-- A lower bound on the stored quadratic gives a cell lower bound after
deducting a uniform coefficient error reserve and the analytic remainder. -/
theorem cell_bound (ha : ∀ i ∈ s, 0 < A i) (hb : ∀ i ∈ s, 0 ≤ B i)
    (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i) (c : ℝ) (l : V →L[ℝ] ℝ) (w : ι → ℝ) (z : ι → E)
    (m : V) (D : Set V) (Q : V → ℝ) (R ε v : ℝ)
    (radius : ∀ d ∈ D, ‖d‖ ≤ R)
    (reserve : ∀ d ∈ D, |Q d - model s c l w A B W z m d| ≤ ε)
    (lower : ∀ d ∈ D, v ≤ Q d) {d : V} (hd : d ∈ D) :
    v - ε - Λ s w A B σ * R^3 / 6 ≤ objective s c l w A B W z (m+d) := by
  have hΛ : 0 ≤ Λ s w A B σ := by
    apply Finset.sum_nonneg
    intro i hi
    have := (norm_nonneg _).trans (hσ i hi)
    have := ha i hi
    have := hb i hi
    unfold L₃
    positivity
  have eq := (abs_le.mp (signed_taylor ha hb hσ c l w z m d)).1
  have h : Λ s w A B σ * ‖d‖^3 / 6 ≤ Λ s w A B σ * R^3 / 6 := by
    gcongr
    exact radius d hd
  linarith only [eq, h, (abs_le.mp (reserve d hd)).2, lower d hd]

end Minlp.RadialKernels
