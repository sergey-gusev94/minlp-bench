module

public import Minlp.DiagonalAttainment
public import Minlp.LowBoxSearch
public import Minlp.RadialKernels
public import Mathlib.Analysis.Calculus.FDeriv.Extend
public import Mathlib.Analysis.Complex.Trigonometric
public import Mathlib.Analysis.Convex.Deriv
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

@[expose] public section

/-!
# Box minima, squared-distance variables and analytic error bounds

In a box with a continuous objective, the lower and upper bounds from
the cover bracket an attained minimum. When a row introduces the squared
radius as a separate variable, the derivative of a signed kernel term
remains bounded at zero, but its second derivative can diverge there.
The elementary function bounds concern exact real arithmetic.
-/

noncomputable section
namespace Minlp.LowBox
open Real Set Filter RadialKernels
open scoped Topology

/-- A continuous objective attains the value bracketed by the search. -/
theorem State.Valid.cover_min {ι : Type*} [Fintype ι] {l u : ι → ℝ}
    {F : (ι → ℝ) → ℝ} {s : State (ι → ℝ)}
    (h : s.Valid (Icc l u) F) (hf : ContinuousOn F (Icc l u)) :
    ∃ x ∈ Icc l u, IsMinOn F (Icc l u) x ∧ s.lower ≤ F x ∧ F x ≤ s.upper := by
  obtain ⟨x, hx, hmin⟩ := isCompact_Icc.exists_isMinOn ⟨_, h.feasible⟩ hf
  exact ⟨x, hx, hmin, h.lower_le x hx, (isMinOn_iff.mp hmin _ h.feasible).trans h.witness⟩

/-- A signed kernel term as a function of the squared radius. -/
def squaredProfile (A a b s : ℝ) : ℝ := A * profile a b (√s)

variable {A a b s : ℝ}

private theorem squared_deriv (hs : 0 < s) :
    HasDerivAt (squaredProfile A a b) (A * P a b (√s) / 2) s := by
  have h := ((d_profile a b (√s)).comp s (hasDerivAt_sqrt hs.ne')).const_mul A
  convert! h using 1
  have hp := sqrt_pos_of_pos hs
  field_simp

/-- The first derivative extends to the right derivative at zero. -/
theorem squared_deriv_nonneg (A a b : ℝ) (hs : 0 ≤ s) :
    HasDerivWithinAt (squaredProfile A a b) (A * P a b (√s) / 2) (Ici 0) s := by
  rcases hs.eq_or_lt with rfl | hs
  · have hc : Continuous (squaredProfile A a b) := by
      unfold squaredProfile profile
      fun_prop
    have hp : Continuous (fun t : ℝ => A * P a b (√t) / 2) := by
      unfold P
      fun_prop
    refine hasDerivWithinAt_Ici_of_tendsto_deriv (s := Ioi (0 : ℝ))
      (fun t ht => (squared_deriv ht).differentiableAt.differentiableWithinAt)
      hc.continuousWithinAt self_mem_nhdsWithin ?_
    refine ((hp.tendsto 0).mono_left nhdsWithin_le_nhds).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t ht
    exact (squared_deriv ht).deriv.symm
  · exact (squared_deriv hs).hasDerivWithinAt

/-- Uniform derivative bound for either sign of the weight. -/
theorem squared_deriv_bound (A : ℝ) (ha : 0 < a) (hb : 0 ≤ b) (hs : 0 ≤ s) :
    |derivWithin (squaredProfile A a b) (Ici 0) s| ≤
      |A| * (|2*b - a^2| + b/exp 1) / 2 := by
  rw [(squared_deriv_nonneg A a b hs).derivWithin (uniqueDiffOn_Ici 0 s hs),
    abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2), abs_mul]
  apply div_le_div_of_nonneg_right _ (by norm_num)
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  have he := mul_exp_neg_le_exp_neg_one (a * √s)
  rw [exp_neg 1] at he
  have hn := exp_le_one_iff.mpr (neg_nonpos.mpr (mul_nonneg ha.le (sqrt_nonneg s)))
  unfold P
  rw [abs_mul, abs_of_pos (exp_pos _)]
  refine (mul_le_mul_of_nonneg_right (abs_sub _ _) (exp_pos _).le).trans ?_
  rw [add_mul, abs_of_nonneg (show 0 ≤ a*b*√s by positivity), div_eq_mul_inv]
  exact add_le_add (mul_le_of_le_one_right (abs_nonneg _) hn)
    ((by ring : a*b*√s * exp (-(a*√s)) = b * (a*√s * exp (-(a*√s)))).trans_le
      (mul_le_mul_of_nonneg_left he hb))

/-- The second derivative with respect to the squared radius contains
a factor that divides by the radius. -/
theorem squared_second (A a b : ℝ) (hs : 0 < s) :
    HasDerivAt (deriv (squaredProfile A a b)) (A * P' a b (√s) / (4 * √s)) s := by
  have h := (((d_P a b (√s)).comp s (hasDerivAt_sqrt hs.ne')).const_mul A).div_const 2
  have h' : HasDerivAt (fun t : ℝ => A * P a b (√t) / 2)
      (A * P' a b (√s) / (4 * √s)) s := by
    convert! h using 1
    ring
  refine h'.congr_of_eventuallyEq ?_
  filter_upwards [Ioi_mem_nhds hs] with t ht
  exact (squared_deriv ht).deriv

/-- A nonzero mismatch between the rate and the quadratic coefficient
makes the second derivative unbounded as the squared radius tends to zero. -/
theorem squared_second_unbounded (ha : 0 < a) (hA : A ≠ 0) (hm : a^2 ≠ 3*b) :
    Tendsto (fun t => |deriv (deriv (squaredProfile A a b)) t|) (𝓝[>] 0) atTop := by
  apply tendsto_atTop.2
  intro M
  have hl : ContinuousAt (fun t : ℝ => M * (4 * √t)) 0 := by fun_prop
  have hr : ContinuousAt (fun t : ℝ => |A * P' a b (√t)|) 0 := by unfold P'; fun_prop
  have h := hl.eventually_lt hr (by simp [P', abs_pos, hA, ha.ne', sub_ne_zero.mpr hm])
  filter_upwards [h.filter_mono nhdsWithin_le_nhds, self_mem_nhdsWithin] with t hlt ht
  have hs : 0 < t := ht
  have hp : 0 < 4 * √t := by positivity
  rw [(squared_second A a b hs).deriv, abs_div, abs_of_pos hp, le_div_iff₀ hp]
  exact hlt.le

/-- Taylor error after reducing the argument of the exponential. -/
theorem reduced_exp_error {t : ℝ} (ht : |t| ≤ 1/8) :
    |exp t - ∑ j ∈ Finset.range 19, t^j / j.factorial| ≤
      2*(1/8)^19 / (Nat.factorial 19 : ℝ) ∧
    2*(1/8)^19 / (Nat.factorial 19 : ℝ) < 1/2^112 := by
  have h := Real.exp_bound (n := 19) (ht.trans (by norm_num)) (by decide)
  refine ⟨h.trans ?_, by norm_num [Nat.factorial]⟩
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (abs_nonneg t) ht 19)
    (by positivity)).trans ?_
  norm_num [Nat.factorial]

/-- The reduced logarithm tail, including the endpoint m = 2 used for log 2. -/
theorem reduced_log_error {m : ℝ} (hm : 1 ≤ m) (hu : m ≤ 2) (n : ℕ) :
    let z := (m-1)/(m+1)
    z ∈ Icc (0 : ℝ) (1/3) ∧
      log m - 2 * ∑ j ∈ Finset.range (n+1), z^(2*j+1)/(2*(j:ℝ)+1) ∈
        Icc 0 (2*z^(2*n+3) / ((2*(n:ℝ)+3)*(1-z^2))) := by
  intro z
  have hp : 0 < m + 1 := by linarith
  have hz : z ∈ Icc (0 : ℝ) (1/3) :=
    ⟨div_nonneg (sub_nonneg.mpr hm) hp.le, (div_le_iff₀ hp).mpr (by linarith)⟩
  have hlt : z < 1 := hz.2.trans_lt (by norm_num)
  have h : (1+z)/(1-z) = m := by
    rw [div_eq_iff (sub_pos.mpr hlt).ne']
    unfold z
    field_simp
    ring
  have hl := DiagonalAttainment.log_tail hz.1 hlt (n+1)
  rw [h, show 2*(n+1)+1 = 2*n+3 by omega, Nat.cast_add, Nat.cast_one,
    show 2*((n:ℝ)+1)+1 = 2*n+3 by ring] at hl
  exact ⟨hz, hl⟩

/-- The hyperbolic tangent at large positive or negative arguments is
within one binary64 step of the corresponding endpoint. -/
theorem tanh_extremes {x : ℝ} (hx : 20 ≤ x) :
    tanh x ∈ Icc (1 - 1/2^53) 1 ∧ tanh (-x) ∈ Icc (-1) (-1 + 1/2^53) := by
  have h₁ : 8 / 3 ≤ exp 1 := by
    have h := Real.sum_le_exp_of_nonneg (show (0 : ℝ) ≤ 1 by norm_num) 4
    norm_num [Finset.sum_range_succ] at h
    linarith
  have h₂ : 2^54 ≤ exp (x+x) := by
    calc
      (2 : ℝ)^54 ≤ (8/3)^40 := by norm_num
      _ ≤ exp 1 ^ 40 := pow_le_pow_left₀ (by norm_num) h₁ _
      _ = exp (↑(40 : ℕ) * 1) := (exp_nat_mul 1 40).symm
      _ ≤ _ := exp_le_exp.mpr (by norm_num; linarith)
  have eq : tanh x = (exp (x+x)-1) / (exp (x+x)+1) := by
    rw [tanh_eq, exp_add, exp_neg]
    have := exp_pos x
    field_simp
  rw [tanh_neg, eq]
  have hd : 0 < exp (x+x)+1 := by positivity
  have hl : 1-1/2^53 ≤ (exp (x+x)-1)/(exp (x+x)+1) := (le_div_iff₀ hd).mpr (by linarith)
  have hu : (exp (x+x)-1)/(exp (x+x)+1) ≤ 1 := (div_le_iff₀ hd).mpr (by linarith)
  exact ⟨⟨hl, hu⟩, neg_le_neg hu, by linarith⟩

/-- Under the natural range condition the profile decreases from one
to zero. This includes equality and a zero quadratic coefficient. -/
theorem profile_decrease (ha : 0 < a) (hb : 0 ≤ b) (h : 2*b ≤ a^2) :
    profile a b 0 = 1 ∧ StrictAntiOn (profile a b) (Ici 0) ∧
      Tendsto (profile a b) atTop (𝓝 0) := by
  refine ⟨by simp [profile], ?_, ?_⟩
  · have hc : Continuous (profile a b) := by unfold profile; fun_prop
    apply strictAntiOn_of_deriv_neg (convex_Ici _) hc.continuousOn
    rw [interior_Ici]
    intro x hx
    rw [(d_profile a b x).deriv]
    refine mul_neg_of_pos_of_neg hx (mul_neg_of_neg_of_pos ?_ (exp_pos _))
    rcases hb.eq_or_lt with rfl | hp
    · simp [sq_pos_of_pos ha]
    · linarith only [h, mul_pos (mul_pos ha hp) (mem_Ioi.mp hx)]
  · have he (n : ℕ) : Tendsto (fun r : ℝ => r^n * exp (-(a*r))) atTop (𝓝 0) := by
      simpa only [Real.rpow_natCast, neg_mul] using
        tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero (n : ℝ) a ha
    unfold profile
    simpa only [add_mul, one_mul, pow_zero, pow_one, mul_assoc, mul_zero, add_zero]
      using ((he 0).add ((he 1).const_mul a)).add ((he 2).const_mul b)

end Minlp.LowBox
