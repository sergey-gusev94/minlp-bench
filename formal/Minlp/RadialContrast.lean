module

public import Minlp.Quadratic
public import Minlp.RadialKernels
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Convex.Deriv
public import Mathlib.Analysis.SpecialFunctions.Sqrt

@[expose] public section

/-!
# Contrasts of radial kernels

The metric in `radial-contrast-bounds` is represented by the norm of a
real inner product space. The two-center result only needs a norm.
The profile and its derivatives come from `Minlp.RadialKernels`.
-/

noncomputable section
namespace Minlp.RadialContrast
open Real Set Filter RadialKernels
open scoped RealInnerProductSpace

/-- A quadratic with positive leading term and negative constant changes
sign exactly once on the positive half-line. -/
theorem root_sign (p : Quadratic ℝ) (ha : 0 < p.a) (hc : p.c < 0) :
    ∃ r > 0, p.eval r = 0 ∧
      (∀ x ∈ Ico 0 r, p.eval x < 0) ∧ (∀ x > r, 0 < p.eval x) := by
  have ht : Tendsto p.eval atTop atTop :=
    tendsto_atTop_add_const_right _ p.c <|
      (tendsto_atTop_add_const_right _ p.b (tendsto_id.const_mul_atTop ha)).atTop_mul_atTop₀
        tendsto_id
  obtain ⟨x,hx,hp⟩ := ((eventually_ge_atTop (0 : ℝ)).and
    (ht.eventually (eventually_ge_atTop 0))).exists
  have h0 : p.eval 0 < 0 := by simpa [Quadratic.eval] using hc
  have hcont : Continuous p.eval := by unfold Quadratic.eval; fun_prop
  obtain ⟨r,hr,he⟩ := intermediate_value_Icc hx hcont.continuousOn
    (show 0 ∈ Icc _ _ from ⟨h0.le,hp⟩)
  have hrp : 0 < r := lt_of_le_of_ne hr.1 (by rintro rfl; exact h0.ne he)
  refine ⟨r,hrp,he,?_⟩
  have eq (u : ℝ) : r*p.eval u = (u-r)*(p.a*u*r-p.c) := by
    unfold Quadratic.eval at he ⊢
    linarith only [congrArg (· * u) he]
  have hfac (u : ℝ) (hu : 0 ≤ u) : 0 < p.a*u*r-p.c :=
    sub_pos.mpr (hc.trans_le (mul_nonneg (mul_nonneg ha.le hu) hrp.le))
  constructor
  · rintro u ⟨hu, hur⟩
    apply neg_of_mul_neg_right _ hrp.le
    rw [eq]
    exact mul_neg_of_neg_of_pos (sub_neg.mpr hur) (hfac u hu)
  · intro u hru
    apply pos_of_mul_pos_right _ hrp.le
    rw [eq]
    exact mul_pos (sub_pos.mpr hru) (hfac u (hrp.trans hru).le)

/-- The same sign argument finds the unique maximizer for both contrasts. -/
private theorem peak (p : Quadratic ℝ) (ha : 0 < p.a) (hc : p.c < 0)
    (h w : ℝ → ℝ) (hw : ∀ x, 0 < w x)
    (hd : ∀ x, HasDerivAt h (-p.eval x * w x) x) :
    ∃ r > 0, p.eval r = 0 ∧ (∀ x > 0, p.eval x = 0 → x = r) ∧
      ∀ x ∈ Ici 0, x ≠ r → h x < h r := by
  obtain ⟨r,hr,he,hneg,hpos⟩ := root_sign p ha hc
  refine ⟨r,hr,he,?_,?_⟩
  · intro x hx hx0
    rcases lt_trichotomy x r with hlt|heq|hgt
    · exact ((hneg x ⟨hx.le,hlt⟩).ne hx0).elim
    · exact heq
    · exact ((hpos x hgt).ne' hx0).elim
  have hh : Continuous h := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  intro x hx hne
  rcases hne.lt_or_gt with hlt|hgt
  · have hm : StrictMonoOn h (Icc 0 r) := by
      apply strictMonoOn_of_deriv_pos (convex_Icc _ _) hh.continuousOn
      rw [interior_Icc]
      intro y hy
      rw [(hd y).deriv]
      exact mul_pos (neg_pos.mpr (hneg y ⟨hy.1.le,hy.2⟩)) (hw y)
    exact hm ⟨hx,hlt.le⟩ (right_mem_Icc.mpr hr.le) hlt
  · have hm : StrictAntiOn h (Ici r) := by
      apply strictAntiOn_of_deriv_neg (convex_Ici _) hh.continuousOn
      rw [interior_Ici]
      intro y hy
      rw [(hd y).deriv]
      exact mul_neg_of_neg_of_pos (neg_neg_of_pos (hpos y hy)) (hw y)
    exact hm self_mem_Ici (mem_Ici.mpr hgt.le) hgt

structure Parameters (a b : ℝ) : Prop where
  ha : 0 < a
  hb : 0 < b
  hA : 0 < a^2-2*b

variable {a b d : ℝ}

private theorem continuous_profile (a b : ℝ) : Continuous (profile a b) :=
  continuous_iff_continuousAt.mpr fun r => (d_profile a b r).continuousAt

theorem decreasing (h : Parameters a b) : StrictAntiOn (profile a b) (Ici 0) := by
  apply strictAntiOn_of_deriv_neg (convex_Ici _) (continuous_profile a b).continuousOn
  rw [interior_Ici]
  intro x hx
  rw [(d_profile a b x).deriv]
  exact mul_neg_of_pos_of_neg hx (mul_neg_of_neg_of_pos
    (by linarith only [h.hA, mul_pos (mul_pos h.ha h.hb) (mem_Ioi.mp hx)]) (exp_pos _))

def pairPoly (a b d : ℝ) : Quadratic ℝ :=
  let A := a^2-2*b
  let B := a*b
  let e := exp (a*d) - 1
  ⟨e*B, e*A-2*B*d, -(d*(A+B*d))⟩

def difference (a b d r : ℝ) : ℝ := profile a b r - profile a b (r+d)

theorem pair_peak (h : Parameters a b) (hd : 0 < d) :
    ∃ r > 0, (pairPoly a b d).eval r = 0 ∧
      (∀ x > 0, (pairPoly a b d).eval x = 0 → x = r) ∧
      ∀ x ∈ Ici 0, x ≠ r → difference a b d x < difference a b d r := by
  refine peak _ (mul_pos (sub_pos.mpr (one_lt_exp_iff.mpr (mul_pos h.ha hd))) (mul_pos h.ha h.hb))
    (neg_neg_of_pos (mul_pos hd (add_pos h.hA (mul_pos (mul_pos h.ha h.hb) hd))))
    _ (fun x => exp (-(a*(x+d)))) (fun _ => exp_pos _) ?_
  intro x
  convert! (d_profile a b x).sub ((d_profile a b (x+d)).comp x
    ((hasDerivAt_id' x).add_const d)) using 1
  have he : exp (-(a*x)) = exp (a*d) * exp (-(a*(x+d))) := by
    rw [← exp_add]
    congr 1
    ring
  unfold P Quadratic.eval pairPoly
  rw [he]
  ring

section Pair
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def pair (a b : ℝ) (p q z : E) := profile a b ‖z-p‖ - profile a b ‖z-q‖

theorem ray (a b : ℝ) (p q : E) {r : ℝ} (hr : 0 ≤ r) (hd : 0 < ‖p-q‖) :
    pair a b p q (p + (r/‖p-q‖) • (p-q)) = difference a b ‖p-q‖ r := by
  have h₁ := div_nonneg hr hd.le
  have h₂ : p + (r/‖p-q‖) • (p-q) - q = (r/‖p-q‖+1) • (p-q) := by
    rw [add_smul, one_smul]
    abel
  unfold pair difference
  rw [h₂, add_sub_cancel_left, norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_nonneg h₁, abs_of_nonneg (add_nonneg h₁ zero_le_one), add_mul, one_mul,
    div_mul_cancel₀ _ hd.ne']

omit [NormedSpace ℝ E] in
private theorem pair_le (h : Parameters a b) {r : ℝ} (p q z : E)
    (hmax : ∀ x ∈ Ici 0, x ≠ r → difference a b ‖p-q‖ x < difference a b ‖p-q‖ r) :
    pair a b p q z ≤ difference a b ‖p-q‖ r := by
  have tr : ‖z-q‖ ≤ ‖z-p‖ + ‖p-q‖ := by
    simpa only [sub_add_sub_cancel] using norm_add_le (z-p) (p-q)
  calc
    _ ≤ difference a b ‖p-q‖ ‖z-p‖ :=
      sub_le_sub_left ((decreasing h).antitoneOn (norm_nonneg _) ((norm_nonneg _).trans tr) tr) _
    _ ≤ _ := by
      rcases eq_or_ne ‖z-p‖ r with he|hne
      · rw [he]
      · exact (hmax _ (norm_nonneg _) hne).le

/-- The range is exact in every real normed space. The two exterior ray
points realizing its endpoints are given by `ray` and its reflection. -/
theorem pair_range (h : Parameters a b) (p q : E) (hd : 0 < ‖p-q‖) :
    ∃ r > 0, (pairPoly a b ‖p-q‖).eval r = 0 ∧
      (∀ x > 0, (pairPoly a b ‖p-q‖).eval x = 0 → x = r) ∧
      range (pair a b p q) = Icc (-difference a b ‖p-q‖ r) (difference a b ‖p-q‖ r) := by
  obtain ⟨r, hr, he, hroot, hm⟩ := pair_peak h hd
  refine ⟨r, hr, he, hroot, le_antisymm ?_ ?_⟩
  · rintro _ ⟨z,rfl⟩
    refine ⟨?_, pair_le h p q z hm⟩
    rw [neg_le, pair, neg_sub]
    simpa only [norm_sub_rev q p, pair] using
      pair_le h (r := r) q p z (by rwa [norm_sub_rev q p])
  · have hc : Continuous (pair a b p q) :=
      ((continuous_profile _ _).comp (continuous_id'.sub continuous_const).norm).sub
        ((continuous_profile _ _).comp (continuous_id'.sub continuous_const).norm)
    have hp := ray a b p q hr.le hd
    have hq := ray a b q p hr.le (by rwa [norm_sub_rev])
    rw [norm_sub_rev q p] at hq
    nth_rw 1 [← hq]
    rw [← hp]
    unfold pair
    rw [neg_sub]
    exact intermediate_value_univ _ _ hc

omit [NormedSpace ℝ E] in
theorem coincident (a b : ℝ) (p : E) : range (pair a b p p) = {0} := by
  simp [pair]

end Pair

section Axis
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*} (I : Finset ι) (α t : ι → ℝ) (β : ℝ) (q w : E) (k : ℝ → ℝ)

/-- Centers share a line through q. -/
def total (z : E) :=
  (∑ i ∈ I, α i * k ‖z-(q+t i • w)‖) - β*k ‖z-q‖

private theorem axis_geom (z : E) (hw : 0 < ‖w‖) (hz : 0 < ‖z-q‖) :
    ∃ c ∈ Icc (0 : ℝ) 1, ∀ u : ℝ,
      ‖z-(q+u • w)‖^2 =
        c * ‖q+(‖z-q‖/‖w‖) • w-(q+u • w)‖^2 +
        (1-c) * ‖q+(-(‖z-q‖/‖w‖)) • w-(q+u • w)‖^2 := by
  let r := ‖z-q‖
  let D := ‖w‖
  let c := (1 + ⟪z-q,w⟫ / (r * D)) / 2
  have hc : |⟪z-q,w⟫ / (r * D)| ≤ 1 :=
    (abs_div _ _).trans_le (by
      rw [abs_of_pos (mul_pos hz hw), div_le_iff₀ (mul_pos hz hw), one_mul]
      exact abs_real_inner_le_norm _ _)
  refine ⟨c, ⟨by unfold c; linarith [(abs_le.mp hc).1],
    by unfold c; linarith [(abs_le.mp hc).2]⟩, ?_⟩
  intro u
  rw [← sub_sub, norm_sub_sq_real, real_inner_smul_right, add_sub_add_left_eq_sub,
    add_sub_add_left_eq_sub, ← sub_smul, ← sub_smul]
  simp only [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  unfold c r D
  field_simp
  ring

/-- For an arbitrary profile convex in squared distance, one of the two
axis points at the original radius attains at least the given value. -/
theorem axis (hα : ∀ i ∈ I, 0 ≤ α i) (hw : 0 < ‖w‖)
    (hk : ConvexOn ℝ (Ici 0) (fun x => k (√x))) (z : E) :
    ∃ u : ℝ, ‖q+u • w-q‖ = ‖z-q‖ ∧
      total I α t β q w k z ≤ total I α t β q w k (q+u • w) := by
  rcases eq_or_ne z q with rfl|hne
  · exact ⟨0, by simp, by simp⟩
  have hz := norm_sub_pos_iff.mpr hne
  let u := ‖z-q‖/‖w‖
  have hp : ‖q+u • w-q‖ = ‖z-q‖ := by
    rw [add_sub_cancel_left, norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos hz hw)]
    exact div_mul_cancel₀ _ hw.ne'
  have hn : ‖q+(-u) • w-q‖ = ‖z-q‖ := by
    rw [add_sub_cancel_left, neg_smul, norm_neg, ← add_sub_cancel_left q (u • w)]
    exact hp
  obtain ⟨c,⟨hc,hc'⟩,he⟩ := axis_geom q w z hw hz
  let f := total I α t β q w k
  have hconv : f z ≤ c*f (q+u • w) + (1-c)*f (q+(-u) • w) := by
    unfold f total
    rw [hp, hn, mul_sub, mul_sub, sub_add_sub_comm, ← add_mul, add_sub_cancel,
      one_mul, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply sub_le_sub <;> try exact le_rfl
    apply Finset.sum_le_sum
    intro i hi
    have hv := hk.2 (mem_Ici.mpr (sq_nonneg ‖q+u • w-(q+t i • w)‖))
      (mem_Ici.mpr (sq_nonneg ‖q+(-u) • w-(q+t i • w)‖)) hc (sub_nonneg.mpr hc') (by ring)
    simp only [u, smul_eq_mul, ← he (t i), Real.sqrt_sq (norm_nonneg _)] at hv
    linarith only [mul_le_mul_of_nonneg_left hv (hα i hi)]
  rcases le_total (f (q+u • w)) (f (q+(-u) • w)) with h|h
  · refine ⟨-u, hn, hconv.trans ?_⟩
    linarith only [mul_le_mul_of_nonneg_left h hc]
  · refine ⟨u, hp, hconv.trans ?_⟩
    linarith only [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hc')]

/-- The sets of upper bounds coincide. This version also covers an
unbounded profile without a convention for infinite suprema. -/
theorem axis_upperBounds (hα : ∀ i ∈ I, 0 ≤ α i) (hw : 0 < ‖w‖)
    (hk : ConvexOn ℝ (Ici 0) (fun x => k (√x))) :
    upperBounds (range (total I α t β q w k)) =
    upperBounds (range fun u : ℝ => total I α t β q w k (q+u • w)) := by
  ext bnd
  constructor
  · rintro h _ ⟨u,rfl⟩
    exact h (mem_range_self _)
  · rintro h _ ⟨z,rfl⟩
    obtain ⟨u,_,hu⟩ := axis I α t β q w k hα hw hk z
    exact hu.trans (h ⟨u,rfl⟩)

end Axis

private theorem contP (a b : ℝ) : Continuous (P a b) :=
  continuous_iff_continuousAt.mpr fun x => (d_P a b x).continuousAt

private theorem P_rise (h : Parameters a b) {u : ℝ} (hu : 3*b ≤ a^2+a*b*u) :
    StrictMonoOn (P a b) (Ici u) := by
  apply strictMonoOn_of_deriv_pos (convex_Ici _) (contP a b).continuousOn
  rw [interior_Ici]
  intro x hx
  rw [(d_P a b x).deriv, P']
  apply mul_pos _ (exp_pos _)
  linarith only [mul_le_mul_of_nonneg_left hu h.ha.le,
    mul_lt_mul_of_pos_left (mem_Ioi.mp hx) (mul_pos h.ha (mul_pos h.ha h.hb))]

private theorem P_fall (h : Parameters a b) {u : ℝ} (hu : a^2+a*b*u ≤ 3*b) :
    StrictAntiOn (P a b) (Icc 0 u) := by
  apply strictAntiOn_of_deriv_neg (convex_Icc _ _) (contP a b).continuousOn
  rw [interior_Icc]
  intro x hx
  rw [(d_P a b x).deriv, P']
  apply mul_neg_of_neg_of_pos _ (exp_pos _)
  linarith only [mul_le_mul_of_nonneg_left hu h.ha.le,
    mul_lt_mul_of_pos_left hx.2 (mul_pos h.ha (mul_pos h.ha h.hb))]

private theorem P_lt (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d)
    {r R : ℝ} (hr : 0 ≤ r) (hrR : r < R) (hdR : d < R) : P a b r < P a b R := by
  rcases le_total (3*b) (a^2+a*b*r) with hi|hi
  · exact P_rise h hi self_mem_Ici hrR.le hrR
  · have h0 := (P_fall h hi).antitoneOn (left_mem_Icc.mpr hr) (right_mem_Icc.mpr hr) hr
    have hd' : 3*b ≤ a^2+a*b*d := by
      by_contra! hbad
      exact hs.not_gt (P_fall h hbad.le (left_mem_Icc.mpr hd.le) (right_mem_Icc.mpr hd.le) hd)
    exact (h0.trans hs).trans_lt (P_rise h hd' self_mem_Ici hdR.le hdR)

def radialSq (a b x : ℝ) := profile a b (√x)

private theorem d_radialSq (a b : ℝ) {x : ℝ} (hx : 0 < x) :
    HasDerivAt (radialSq a b) (P a b (√x)/2) x := by
  convert! (d_profile a b (√x)).comp x (Real.hasDerivAt_sqrt hx.ne') using 1
  field_simp [(sqrt_pos.mpr hx).ne']

theorem convex_iff (h : Parameters a b) :
    ConvexOn ℝ (Ici 0) (radialSq a b) ↔ 3*b ≤ a^2 := by
  constructor
  · intro hc
    have hm := (hc.subset Ioi_subset_Ici_self (convex_Ioi _)).monotoneOn_deriv
      (fun _ hx => (d_radialSq a b hx).differentiableAt)
    by_contra! hlt
    let u := (3*b-a^2)/(a*b)
    have hu : 0 < u := div_pos (sub_pos.mpr hlt) (mul_pos h.ha h.hb)
    have hhalf : 0 < u/2 := half_pos hu
    have hl : a^2+a*b*u ≤ 3*b := by
      unfold u
      rw [mul_div_cancel₀ _ (mul_pos h.ha h.hb).ne']
      linarith
    have han := P_fall h hl ⟨hhalf.le,(half_lt_self hu).le⟩ (right_mem_Icc.mpr hu.le)
      (half_lt_self hu)
    have hmon := hm (mem_Ioi.mpr (pow_pos hhalf 2)) (mem_Ioi.mpr (pow_pos hu 2))
      (pow_le_pow_left₀ hhalf.le (half_lt_self hu).le 2)
    rw [(d_radialSq a b (pow_pos hhalf 2)).deriv, (d_radialSq a b (pow_pos hu 2)).deriv,
      sqrt_sq hhalf.le, sqrt_sq hu.le] at hmon
    linarith
  · intro h3
    apply MonotoneOn.convexOn_of_deriv (convex_Ici _)
      ((continuous_profile a b).comp Real.continuous_sqrt).continuousOn
    · rw [interior_Ici]
      exact fun _ hx => (d_radialSq a b hx).differentiableAt.differentiableWithinAt
    · rw [interior_Ici]
      intro x hx y hy hxy
      change deriv (radialSq a b) x ≤ deriv (radialSq a b) y
      rw [(d_radialSq a b hx).deriv,(d_radialSq a b hy).deriv]
      have hm := P_rise h (u := 0) (by simpa using h3)
      exact div_le_div_of_nonneg_right
        (hm.monotoneOn (sqrt_nonneg _) (sqrt_nonneg _) (sqrt_le_sqrt hxy)) (by norm_num)

section Stencil

private theorem cont_radialSq (a b : ℝ) : Continuous (radialSq a b) :=
  (continuous_profile _ _).comp Real.continuous_sqrt

private def angular (a b d r t : ℝ) :=
  radialSq a b (r^2+d^2-t) + radialSq a b (r^2+d^2+t) - 2*profile a b r

private theorem angular_rise (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d)
    (r : ℝ) : StrictMonoOn (angular a b d r) (Icc 0 (2*r*d)) := by
  have hc := cont_radialSq a b
  apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
  · unfold angular
    fun_prop
  rw [interior_Icc]
  intro t ht
  have hx : 0 < r^2+d^2-t := by linarith [ht.2, sq_nonneg (r-d)]
  have hy : 0 < r^2+d^2+t := by linarith [ht.1]
  have hxy := sqrt_lt_sqrt hx.le (show r^2+d^2-t < r^2+d^2+t by linarith [ht.1])
  have hdy : d < √(r^2+d^2+t) := by
    exact (lt_sqrt hd.le).mpr (by linarith [ht.1, sq_nonneg r])
  have hp := P_lt h hd hs (sqrt_nonneg _) hxy hdy
  have hx' := (d_radialSq a b hx).comp t ((hasDerivAt_id' t).const_sub (r^2+d^2))
  have hy' := (d_radialSq a b hy).comp t ((hasDerivAt_id' t).const_add (r^2+d^2))
  have hd' : HasDerivAt (angular a b d r) _ t :=
    (hx'.add hy').sub_const (2*profile a b r)
  rw [hd'.deriv]
  linarith

private theorem lower_rise (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d) :
    StrictMonoOn (fun r => 2*(radialSq a b (r^2+d^2)-profile a b r)) (Ici 0) := by
  have hc := cont_radialSq a b
  have hc' := continuous_profile a b
  apply strictMonoOn_of_deriv_pos (convex_Ici _)
  · fun_prop
  rw [interior_Ici]
  intro r hr
  have hr' : 0 < r := hr
  have hx : 0 < r^2+d^2 := by positivity
  have hp := P_lt h hd hs hr'.le ((lt_sqrt hr'.le).mpr (lt_add_of_pos_right _ (sq_pos_of_pos hd)))
    ((lt_sqrt hd.le).mpr (lt_add_of_pos_left _ (sq_pos_of_pos hr')))
  have hD := (d_radialSq a b hx).comp r (((hasDerivAt_id' r).pow 2).add_const (d^2))
  have hD' : HasDerivAt (fun x => 2*(radialSq a b (x^2+d^2)-profile a b x)) _ r :=
    (hD.sub (d_profile a b r)).const_mul 2
  rw [hD'.deriv]
  norm_num
  linarith only [mul_lt_mul_of_pos_left hp hr']

private def middle (a b d r : ℝ) :=
  profile a b (d-r) + profile a b (d+r) - 2*profile a b r

private theorem middle_rise (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d) :
    StrictMonoOn (middle a b d) (Icc 0 d) := by
  have hc := continuous_profile a b
  apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
  · unfold middle
    fun_prop
  rw [interior_Icc]
  intro r hr
  have h1 := P_lt h hd hs (sub_pos.mpr hr.2).le (show d-r < d+r by linarith [hr.1])
    (lt_add_of_pos_right _ hr.1)
  have h2 := P_lt h hd hs hr.1.le (lt_add_of_pos_left r hd) (lt_add_of_pos_right _ hr.1)
  have hx := (d_profile a b (d-r)).comp r ((hasDerivAt_id' r).const_sub d)
  have hy := (d_profile a b (d+r)).comp r ((hasDerivAt_id' r).const_add d)
  have hD : HasDerivAt (middle a b d) _ r :=
    (hx.add hy).sub ((d_profile a b r).const_mul 2)
  rw [hD.deriv]
  linarith only [mul_lt_mul_of_pos_left h1 (sub_pos.mpr hr.2),mul_lt_mul_of_pos_left h2 hr.1]

def exterior (a b d u : ℝ) :=
  profile a b u + profile a b (u+2*d) - 2*profile a b (u+d)

/-- The negative of the derivative polynomial after removing the exponential. -/
def stencilPoly (a b d : ℝ) : Quadratic ℝ :=
  let e := exp (-(a*d))
  ⟨a*b*(1-e)^2, (a^2-2*b)*(1-e)^2 + 4*a*b*d*e*(e-1), -2*d*(P a b (2*d)-P a b d)⟩

theorem exterior_peak (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d) :
    ∃ u > 0, (stencilPoly a b d).eval u = 0 ∧
      (∀ x > 0, (stencilPoly a b d).eval x = 0 → x = u) ∧
      ∀ x ∈ Ici 0, x ≠ u → exterior a b d x < exterior a b d u := by
  have hp := P_lt h hd hs hd.le (show d < 2*d by linarith) (by linarith)
  have he := exp_lt_one_iff.mpr (neg_lt_zero.mpr (mul_pos h.ha hd))
  refine peak _ (mul_pos (mul_pos h.ha h.hb) (sq_pos_of_pos (sub_pos.mpr he)))
    (mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by norm_num) hd) (sub_pos.mpr hp))
    _ (fun x => exp (-(a*x))) (fun _ => exp_pos _) ?_
  intro x
  have hx := (d_profile a b (x+d)).comp x ((hasDerivAt_id' x).add_const d)
  have hy := (d_profile a b (x+2*d)).comp x ((hasDerivAt_id' x).add_const (2*d))
  convert! ((d_profile a b x).add hy).sub (hx.const_mul 2) using 1
  have hE (y : ℝ) : exp (-(a*(x+y))) = exp (-(a*x)) * exp (-(a*y)) := by
    rw [← exp_add]
    congr 1
    ring
  have h2 : exp (-(a*(2*d))) = exp (-(a*d)) ^ 2 := by
    rw [sq, ← exp_add]
    congr 1
    ring
  simp only [Quadratic.eval,stencilPoly,P,hE,h2]
  ring

private theorem lower_min (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d)
    {r t : ℝ} (hr : 0 < r) (ht : t ∈ Icc 0 (2*r*d)) :
    2*(profile a b d - 1) < angular a b d r t := by
  have hl := lower_rise h hd hs self_mem_Ici hr.le hr
  simp only [zero_pow (by decide : 2 ≠ 0), zero_add, radialSq, sqrt_sq hd.le] at hl
  have h0 : profile a b 0 = 1 := by simp [profile]
  refine lt_of_lt_of_le ?_ ((angular_rise h hd hs r).monotoneOn
    (left_mem_Icc.mpr (ht.1.trans ht.2)) ht ht.1)
  simp only [angular, sub_zero, add_zero, radialSq]
  linarith

private theorem axial_max (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d)
    {u : ℝ} (hu : 0 < u)
    (hp : ∀ x ∈ Ici 0, x ≠ u → exterior a b d x < exterior a b d u)
    {r : ℝ} (hr : 0 ≤ r) :
    angular a b d r (2*r*d) ≤ exterior a b d u ∧
      (angular a b d r (2*r*d) = exterior a b d u ↔ r = u+d) := by
  unfold angular radialSq
  rw [show r^2+d^2-2*r*d = (r-d)^2 by ring,
    show r^2+d^2+2*r*d = (d+r)^2 by ring, sqrt_sq_eq_abs, sqrt_sq (add_nonneg hd.le hr)]
  rcases le_total d r with hl|hl
  · rw [abs_of_nonneg (sub_nonneg.mpr hl)]
    have he : profile a b (r-d) + profile a b (d+r) - 2*profile a b r =
        exterior a b d (r-d) := by
      unfold exterior
      rw [show r-d+2*d = d+r by ring,sub_add_cancel]
    rw [he]
    rcases eq_or_ne (r-d) u with he|hne
    · rw [he]
      exact ⟨le_rfl,iff_of_true rfl (sub_eq_iff_eq_add.mp he)⟩
    · have hl' := hp (r-d) (sub_nonneg.mpr hl) hne
      exact ⟨hl'.le, iff_of_false hl'.ne (mt sub_eq_iff_eq_add.mpr hne)⟩
  · rw [abs_of_nonpos (sub_nonpos.mpr hl),neg_sub]
    have hm : middle a b d d = exterior a b d 0 := by
      simp [middle, exterior,two_mul]
    have hl' : middle a b d r < exterior a b d u := by
      refine lt_of_le_of_lt ((middle_rise h hd hs).monotoneOn ⟨hr,hl⟩
        (right_mem_Icc.mpr hd.le) hl) ?_
      rw [hm]
      exact hp 0 self_mem_Ici hu.ne
    exact ⟨hl'.le, iff_of_false hl'.ne (by linarith)⟩

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The input is the offset from the midpoint. -/
def stencil (a b : ℝ) (v x : E) : ℝ :=
  profile a b ‖x-v‖ + profile a b ‖x+v‖ - 2*profile a b ‖x‖

omit [InnerProductSpace ℝ E] in
theorem zero_stencil (a b : ℝ) (x : E) : stencil a b 0 x = 0 := by
  simp [stencil,two_mul]

omit [InnerProductSpace ℝ E] in
theorem stencil_min (a b : ℝ) (v : E) : stencil a b v 0 = 2*(profile a b ‖v‖ - 1) := by
  have h0 : profile a b 0 = 1 := by simp [profile]
  simp only [stencil, zero_sub, norm_neg, zero_add, norm_zero, h0]
  ring

private theorem stencil_eq (v x : E) : stencil a b v x =
    angular a b ‖v‖ ‖x‖ (2*|⟪x,v⟫|) := by
  have he : radialSq a b (‖x‖^2+‖v‖^2-2*⟪x,v⟫) = profile a b ‖x-v‖ := by
    rw [add_sub_right_comm, ← norm_sub_sq_real,radialSq,sqrt_sq (norm_nonneg _)]
  have he' : radialSq a b (‖x‖^2+‖v‖^2+2*⟪x,v⟫) = profile a b ‖x+v‖ := by
    rw [add_right_comm, ← norm_add_sq_real,radialSq,sqrt_sq (norm_nonneg _)]
  unfold angular stencil
  rcases le_total 0 ⟪x,v⟫ with hx|hx
  · rw [abs_of_nonneg hx,he,he']
  · rw [abs_of_nonpos hx,mul_neg,sub_neg_eq_add, ← sub_eq_add_neg, he, he', add_comm]

private theorem angle_mem (v x : E) : 2*|⟪x,v⟫| ∈ Icc 0 (2*‖x‖*‖v‖) :=
  ⟨by positivity, by
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (abs_real_inner_le_norm x v) (by norm_num)⟩

theorem unique_min (h : Parameters a b) (v : E) (hd : 0 < ‖v‖)
    (hs : P a b 0 ≤ P a b ‖v‖) {x : E} (hx : x ≠ 0) :
    2*(profile a b ‖v‖ - 1) < stencil a b v x := by
  rw [stencil_eq]
  exact lower_min h hd hs (norm_pos_iff.mpr hx) (angle_mem v x)

private theorem parallel_of_eq (v x : E) (hd : 0 < ‖v‖)
    (he : ⟪x,v⟫ = ‖x‖*‖v‖) : x = (‖x‖/‖v‖) • v := by
  have he' : ‖x - (‖x‖/‖v‖) • v‖ ^ 2 = 0 := by
    rw [norm_sub_sq_real,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs,real_inner_smul_right,he]
    field_simp
    ring
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp he'))

private theorem endpoints (v x : E) (hd : 0 < ‖v‖) {r : ℝ} (hr : 0 ≤ r) :
    (‖x‖ = r ∧ 2*|⟪x,v⟫| = 2*‖x‖*‖v‖) ↔ x = (r/‖v‖) • v ∨ x = -((r/‖v‖) • v) := by
  constructor
  · rintro ⟨rfl,he⟩
    rcases le_total 0 ⟪x,v⟫ with hx|hx
    · rw [abs_of_nonneg hx] at he
      exact Or.inl (parallel_of_eq v x hd (by linarith))
    · rw [abs_of_nonpos hx] at he
      have hpar := parallel_of_eq v (-x) hd (by rw [inner_neg_left,norm_neg]; linarith)
      rw [norm_neg] at hpar
      exact Or.inr (neg_eq_iff_eq_neg.mp hpar)
  · have hr' : 0 ≤ r/‖v‖ := div_nonneg hr hd.le
    rintro (rfl|rfl) <;>
      simp only [norm_neg, inner_neg_left, abs_neg, norm_smul, Real.norm_eq_abs,
        abs_of_nonneg hr', div_mul_cancel₀ _ hd.ne', real_inner_smul_left,
        real_inner_self_eq_norm_mul_norm, ← mul_assoc, abs_of_nonneg (mul_nonneg hr hd.le),
        and_self]

/-- Exact range, unique positive root of the derivative polynomial and both
maximizing offsets. `unique_min` gives strictness at every nonzero offset. -/
theorem stencil_range (h : Parameters a b) (v : E) (hd : 0 < ‖v‖)
    (hs : P a b 0 ≤ P a b ‖v‖) :
    ∃ u > 0, (stencilPoly a b ‖v‖).eval u = 0 ∧
      (∀ x > 0, (stencilPoly a b ‖v‖).eval x = 0 → x = u) ∧
      range (stencil a b v) = Icc (2*(profile a b ‖v‖ - 1)) (exterior a b ‖v‖ u) ∧
      ∀ x, stencil a b v x = exterior a b ‖v‖ u ↔
        x = ((u+‖v‖)/‖v‖) • v ∨ x = -(((u+‖v‖)/‖v‖) • v) := by
  obtain ⟨u,hu,he,hroot,hp⟩ := exterior_peak h hd hs
  refine ⟨u,hu,he,hroot,?_⟩
  have cmp (x : E) :
      stencil a b v x ≤ exterior a b ‖v‖ u ∧
      (stencil a b v x = exterior a b ‖v‖ u ↔
        x = ((u+‖v‖)/‖v‖) • v ∨ x = -(((u+‖v‖)/‖v‖) • v)) := by
    rw [stencil_eq, ← endpoints v x hd (add_pos hu hd).le]
    have ha := angular_rise h hd hs ‖x‖
    have ht := angle_mem v x
    have ht' := right_mem_Icc.mpr (ht.1.trans ht.2)
    have hl := ha.monotoneOn ht ht' ht.2
    obtain ⟨hr,he'⟩ := axial_max h hd hs hu hp (norm_nonneg x)
    refine ⟨hl.trans hr, ?_⟩
    constructor
    · intro hE
      have heq := hl.antisymm (hr.trans hE.ge)
      exact ⟨he'.mp (hr.antisymm (hE.ge.trans hl)),ha.injOn ht ht' heq⟩
    · rintro ⟨hx,htx⟩
      rw [htx]
      exact he'.mpr hx
  refine ⟨le_antisymm ?_ ?_, fun x => (cmp x).2⟩
  · rintro _ ⟨x,rfl⟩
    refine ⟨?_, (cmp x).1⟩
    rcases eq_or_ne x 0 with rfl|hx
    · exact (stencil_min a b v).ge
    · exact (unique_min h v hd hs hx).le
  · have hc : Continuous (stencil a b v) := by
      have hc := continuous_profile a b
      unfold stencil
      fun_prop
    rw [← stencil_min a b v, ← (cmp _).2.mpr (Or.inl rfl)]
    exact intermediate_value_univ _ _ hc

end Stencil

/-- A test using only rational operations on the parameters and spacing. -/
theorem spacing (h : Parameters a b) (hd : 0 < d)
    (hb : 2*(3*b-a^2)/(a*(a^2-2*b)) ≤ d) : P a b 0 ≤ P a b d := by
  have h0 := (div_le_iff₀ (mul_pos h.ha h.hA)).mp hb
  have h1 := mul_le_mul_of_nonneg_left h0 (mul_pos h.ha hd).le
  have h2 := mul_le_mul_of_nonneg_left
    (quadratic_le_exp_of_nonneg (mul_pos h.ha hd).le) h.hA.le
  simp only [P,mul_zero,sub_zero,neg_zero,exp_zero,mul_one,exp_neg,← div_eq_mul_inv]
  rw [le_div_iff₀ (exp_pos _)]
  linarith only [h1,h2]

/-- Moving the central coefficient from the midpoint changes the reserve
by at most twice the pair bound. -/
theorem displaced {p q c m R L M : ℝ} (hs : p+q-2*m ∈ Icc (-L) R)
    (hm : c-m ∈ Icc (-M) M) : p+q-2*c ∈ Icc (-(L+2*M)) (R+2*M) :=
  ⟨by linarith [hs.1, hm.2],by linarith [hs.2, hm.1]⟩

/-- The indicator of a negative coefficient. -/
def negative (w : ℝ) := if w < 0 then (1 : ℝ) else 0

/-- A finite family of signed inequalities can share the coefficient
budget. Rows give lower bounds for terms with their original signs. -/
theorem allocation {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (C : ℝ) (w k : ι → ℝ) (s : ι → κ → ℝ) (θ R : κ → ℝ)
    (hk : ∀ i ∈ I, k i ∈ Icc 0 1) (ht : ∀ j ∈ J, 0 ≤ θ j)
    (hcost : ∀ i ∈ I, ∑ j ∈ J, s i j * θ j ≤ |w i|)
    (hrows : ∀ j ∈ J, -R j ≤ ∑ i ∈ I, s i j * (if w i < 0 then -k i else k i)) :
    C - (∑ i ∈ I, |w i| * negative (w i)) +
        (∑ j ∈ J, θ j * ((∑ i ∈ I, s i j * negative (w i)) - R j))
      ≤ C + ∑ i ∈ I, w i * k i := by
  let g (i : ι) := negative (w i) + (if w i < 0 then -k i else k i)
  have hg (i : ι) (hi : i ∈ I) : 0 ≤ g i := by
    unfold g negative
    split <;> linarith [(hk i hi).1,(hk i hi).2]
  have eq (i : ι) : |w i| * g i = |w i| * negative (w i) + w i * k i := by
    unfold g
    split
    · rename_i h
      rw [abs_of_neg h]
      ring
    · rename_i h
      rw [abs_of_nonneg (le_of_not_gt h)]
      ring
  have hgain : (∑ j ∈ J, θ j * ((∑ i ∈ I, s i j * negative (w i)) - R j)) ≤
      ∑ i ∈ I, |w i| * g i := by
    calc
      _ ≤ ∑ j ∈ J, ∑ i ∈ I, (s i j * θ j) * g i := by
        apply Finset.sum_le_sum
        intro j hj
        have hj' : (∑ i ∈ I, s i j * negative (w i)) - R j ≤ ∑ i ∈ I, s i j * g i := by
          simp only [g,mul_add,Finset.sum_add_distrib,sub_eq_add_neg]
          exact add_le_add le_rfl (hrows j hj)
        refine (mul_le_mul_of_nonneg_left hj' (ht j hj)).trans ?_
        rw [Finset.mul_sum]
        exact Finset.sum_le_sum fun i _ => le_of_eq (by ring)
      _ ≤ _ := by
        rw [Finset.sum_comm]
        apply Finset.sum_le_sum
        intro i hi
        rw [← Finset.sum_mul]
        exact mul_le_mul_of_nonneg_right (hcost i hi) (hg i hi)
  simp only [eq,Finset.sum_add_distrib] at hgain
  linarith only [hgain]

end Minlp.RadialContrast
