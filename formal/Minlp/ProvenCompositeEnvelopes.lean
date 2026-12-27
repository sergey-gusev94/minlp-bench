module

public import Minlp.CompactHull
public import Minlp.DiagonalAttainment
public import Minlp.MaternSum
public import Minlp.RationalFeasibility
public import Minlp.ScalarCover
public import Mathlib.Analysis.Convex.Function
public import Mathlib.Analysis.LocallyConvex.Separation

@[expose] public section

/-!
# Scalar envelopes and signed Taylor bounds on a cell

A scalar support with the best intercept at each slope gives the convex
envelope on a compact interval, including endpoints without a supporting
line. For radial sums we bound the second derivative of the signed sum
and transfer the cubic remainder to the finite set of face candidates.
-/

noncomputable section

namespace Minlp.ScalarCover

open Set

/-- The supremum ranges over all real slopes. -/
def envelope (I : Set ℝ) (g : ℝ → ℝ) (t : ℝ) :=
  sSup (range fun s => s*t + best I g s)

variable {I : Set ℝ} {g : ℝ → ℝ}

private theorem bound_slopes (hI : IsCompact I) (hg : ContinuousOn g I)
    {t : ℝ} (ht : t ∈ I) :
    g t ∈ upperBounds (range fun s => s*t + best I g s) := by
  rintro _ ⟨s, rfl⟩
  have h : best I g s ≤ g t - s*t :=
    (best_isLeast hI ⟨t,ht⟩ hg s).2 (mem_image_of_mem _ ht)
  exact add_le_of_le_sub_left h

theorem line_le_envelope (hI : IsCompact I) (hg : ContinuousOn g I)
    {t : ℝ} (ht : t ∈ I) (s : ℝ) : s*t + best I g s ≤ envelope I g t :=
  le_csSup ⟨_, bound_slopes hI hg ht⟩ ⟨s,rfl⟩

/-- The lower boundary point at each abscissa lies in the ordinary graph
hull. A strict separator of a point below the graph must have positive
vertical coefficient, since the graph contains a point directly above it. -/
theorem envelope_mem_hull (hI : IsCompact I) (hg : ContinuousOn g I)
    {t : ℝ} (ht : t ∈ I) :
    (t, envelope I g t) ∈ convexHull ℝ ((fun x => (x, g x)) '' I) := by
  let G := (fun x => (x, g x)) '' I
  have hc : IsCompact G := hI.image_of_continuousOn (continuousOn_id.prodMk hg)
  have he : envelope I g t ≤ g t := csSup_le (range_nonempty _) (bound_slopes hI hg ht)
  by_contra hn
  obtain ⟨f, c, hf, sep⟩ := geometric_hahn_banach_point_closed (convex_convexHull _ _)
    (Minlp.isCompact_convexHull hc).isClosed hn
  let a := f (1,0)
  let b := f (0,1)
  have lin (x y : ℝ) : f (x,y) = a*x + b*y := by
    have eq : (x,y) = x • ((1,0) : ℝ × ℝ) + y • ((0,1) : ℝ × ℝ) := by ext <;> simp
    rw [eq, map_add, map_smul, map_smul]
    simp only [a,b,smul_eq_mul,mul_comm]
  have above (x : ℝ) (hx : x ∈ I) : a*t + b * envelope I g t < a*x + b*g x := by
    rw [← lin, ← lin]
    exact hf.trans (sep _ (subset_convexHull ℝ G (mem_image_of_mem _ hx)))
  have bp : 0 < b := by
    by_contra! h
    exact (above t ht).not_ge (add_le_add_right (mul_le_mul_of_nonpos_left he h) _)
  let s := -a/b
  obtain ⟨x,hx,hmin⟩ := (best_isLeast hI ⟨t,ht⟩ hg s).1
  have h := line_le_envelope hI hg ht s
  dsimp only at hmin
  rw [← hmin] at h
  have bs : b*s = -a := mul_div_cancel₀ _ bp.ne'
  have ht' := mul_le_mul_of_nonneg_left h bp.le
  rw [mul_add, mul_sub, ← mul_assoc b s t, ← mul_assoc b s x, bs] at ht'
  linarith only [ht', above x hx]

/-- The pointwise supremum is the greatest convex minorant. A maximizing
slope is unnecessary even at an endpoint of the interval. -/
theorem convex_envelope (hI : IsCompact I) (hi : Convex ℝ I) (hg : ContinuousOn g I) :
    ConvexOn ℝ I (envelope I g) ∧ (∀ x ∈ I, envelope I g x ≤ g x) ∧
      ∀ f : ℝ → ℝ, ConvexOn ℝ I f → (∀ x ∈ I, f x ≤ g x) →
        ∀ x ∈ I, f x ≤ envelope I g x := by
  refine ⟨⟨hi, ?_⟩, fun _ hx => csSup_le (range_nonempty _) (bound_slopes hI hg hx), ?_⟩
  · intro x hx y hy a b ha hb hab
    apply csSup_le (range_nonempty _)
    rintro _ ⟨s,rfl⟩
    simp only [smul_eq_mul]
    have h₁ := mul_le_mul_of_nonneg_left (line_le_envelope hI hg hx s) ha
    have h₂ := mul_le_mul_of_nonneg_left (line_le_envelope hI hg hy s) hb
    linarith only [h₁,h₂,congrArg (fun t => t * best I g s) hab]
  · intro f hf le x hx
    have sub : ((fun x => (x,g x)) '' I) ⊆ {p : ℝ × ℝ | p.1 ∈ I ∧ f p.1 ≤ p.2} := by
      rintro _ ⟨t,ht,rfl⟩
      exact ⟨ht, le t ht⟩
    exact (convexHull_min sub hf.convex_epigraph (envelope_mem_hull hI hg hx)).2

/-- A one-sided bound on the error in the exported linear function
suffices after pulling a support back along an affine carrier. -/
theorem exported_support {x s h offset linear stored reserve : ℝ}
    (valid : s*x + h ≤ g x) (carrier : x = linear + offset)
    (error : stored - s*linear ≤ reserve) :
    stored + (s*offset + h - reserve) ≤ g x := by
  rw [carrier, mul_add] at valid
  rw [carrier]
  linarith only [valid, error]

/-- The row interval and the interval for its remainder can be one-sided.
Pointwise set subtraction and division also handle a negative coefficient. -/
theorem reverse_propagation {T J : Set ℝ} {f S z a : ℝ} (ha : a ≠ 0)
    (accepted : ∃ t ∈ T, |S-t| ≤ f) (other : S-a*z ∈ J) :
    ∃ t ∈ T, ∃ d ∈ Icc (-f) f, ∃ y ∈ J, z = (t+d-y)/a := by
  obtain ⟨t,ht,he⟩ := accepted
  refine ⟨t,ht,S-t,abs_le.mp he,S-a*z,other,?_⟩
  rw [eq_div_iff ha]
  ring

end Minlp.ScalarCover

namespace Minlp.RadialKernels

open Set Real InnerProductSpace
open scoped RealInnerProductSpace

variable {V E ι : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {s : Finset ι} {A B σ : ι → ℝ} {W : ι → V →L[ℝ] E}

/-- Recover the full second derivative by polarizing the signed model. -/
private theorem second_eval (s : Finset ι) (c : ℝ) (l : V →L[ℝ] ℝ)
    (w A B : ι → ℝ) (W : ι → V →L[ℝ] E) (z : ι → E) (x d e : V) :
    let F := objective s c l w A B W z
    fderiv ℝ (fderiv ℝ F) x d e =
      ∑ i ∈ s, w i * ⟪hessian (A i) (B i) (W i x + z i) (W i d), W i e⟫ := by
  intro F
  let Q := model s c l w A B W z x
  have diff : fderiv ℝ (fderiv ℝ F) x d e = Q (d+e) - Q d - Q e + Q 0 := by
    have symm := Matern.objective_symmetric s c l w A B W z x e d
    dsimp only at symm
    simp only [Q, F, Matern.model_eq, map_add, map_zero, add_apply,
      symm]
    ring
  rw [diff]
  simp only [Q, model, map_add, map_zero, add_sub_add_comm, ← Finset.sum_sub_distrib]
  have each (i : ι) :
      w i * quadratic (A i) (B i) (W i x + z i) (W i d + W i e) -
      w i * quadratic (A i) (B i) (W i x + z i) (W i d) -
      w i * quadratic (A i) (B i) (W i x + z i) (W i e) +
      w i * quadratic (A i) (B i) (W i x + z i) 0 =
      w i * ⟪hessian (A i) (B i) (W i x + z i) (W i d), W i e⟫ := by
    simp only [quadratic, map_add, map_zero, inner_add_left, inner_add_right,
      inner_zero_right, Matern.symmetric _ _ _ (W i e) (W i d)]
    ring
  have total := Finset.sum_congr (s₁ := s) rfl (fun i _ => each i)
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib] at total
  rw [← total]
  simp only [Finset.sum_sub_distrib]
  ring

private theorem lambda_nonneg (ha : ∀ i ∈ s, 0 < A i) (hb : ∀ i ∈ s, 0 ≤ B i)
    (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i) (w : ι → ℝ) : 0 ≤ Λ s w A B σ := by
  apply Finset.sum_nonneg
  intro i hi
  have := (norm_nonneg _).trans (hσ i hi)
  have := ha i hi
  have := hb i hi
  unfold L₃
  positivity

/-- The actual second derivative of the signed sum has the chapter's
Lipschitz constant for any family of bounded linear maps and offsets. -/
theorem signed_hessian (ha : ∀ i ∈ s, 0 < A i) (hb : ∀ i ∈ s, 0 ≤ B i)
    (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i) (c : ℝ) (l : V →L[ℝ] ℝ) (w : ι → ℝ)
    (z : ι → E) (x y : V) :
    let F := objective s c l w A B W z
    ‖fderiv ℝ (fderiv ℝ F) y - fderiv ℝ (fderiv ℝ F) x‖ ≤ Λ s w A B σ * ‖y-x‖ := by
  intro F
  have hΛ := lambda_nonneg ha hb hσ w
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro d
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro e
  simp only [F, sub_apply, second_eval, ← Finset.sum_sub_distrib, Λ, Finset.sum_mul]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum ?_)
  intro i hi
  rw [← mul_sub, ← inner_sub_left, norm_mul, Real.norm_eq_abs]
  have hiσ := (norm_nonneg _).trans (hσ i hi)
  have hL : 0 ≤ L₃ (A i) (B i) := by
    have := ha i hi
    have := hb i hi
    unfold L₃
    positivity
  have bound (v : V) : ‖W i v‖ ≤ σ i * ‖v‖ :=
    ((W i).le_opNorm v).trans (mul_le_mul_of_nonneg_right (hσ i hi) (norm_nonneg _))
  let H := hessian (E := E) (A i) (B i)
  let D := H (W i y + z i) - H (W i x + z i)
  have hd : ‖D‖ ≤ L₃ (A i) (B i) * (σ i * ‖y-x‖) := by
    have ht := hessian_bound (ha i hi) (hb i hi) (W i x + z i) (W i y + z i)
    rw [add_sub_add_right_eq_sub, ← map_sub] at ht
    exact ht.trans (mul_le_mul_of_nonneg_left (bound _) hL)
  change |w i| * ‖⟪D (W i d), W i e⟫‖ ≤ _
  calc
    _ ≤ |w i| * (‖D (W i d)‖ * ‖W i e‖) :=
      mul_le_mul_of_nonneg_left (norm_inner_le_norm _ _) (abs_nonneg _)
    _ ≤ |w i| * ((L₃ (A i) (B i) * (σ i * ‖y-x‖) * (σ i * ‖d‖)) * (σ i * ‖e‖)) := by
      gcongr
      · exact (D.le_opNorm _).trans (mul_le_mul hd (bound _) (norm_nonneg _) (by positivity))
      · exact bound _
    _ = _ := by ring

/-- A minimizing face candidate of the stored polynomial gives both a
lower bound and a point attaining the corresponding upper bound. The
coordinate errors and cubic remainder enter each bound only once. -/
theorem verified_cell {U κ : Type*} [NormedAddCommGroup U] [InnerProductSpace ℝ U]
    [Fintype κ] [DecidableEq κ] (e : OrthonormalBasis κ ℝ U) {W : ι → U →L[ℝ] E}
    (ha : ∀ i ∈ s, 0 < A i) (hb : ∀ i ∈ s, 0 ≤ B i) (hσ : ∀ i ∈ s, ‖W i‖ ≤ σ i)
    (c : ℝ) (l : U →L[ℝ] ℝ) (w : ι → ℝ) (z : ι → E) (m : U)
    (Q : QuadraticBox.Model κ) {ρ δ : κ → ℝ} {D : κ → κ → ℝ} {ε : ℝ}
    (hρ : ∀ i, 0 ≤ ρ i) :
    let F := objective s c l w A B W z
    let r := ε + LowBox.reserve ρ δ D + Λ s w A B σ * (√(∑ i, ρ i^2))^3 / 6
    |F m - Q.c| ≤ ε →
    (∀ i, |fderiv ℝ F m (e i) - Q.g (Pi.single i 1)| ≤ δ i) →
    (∀ i j, |fderiv ℝ (fderiv ℝ F) m (e i) (e j) -
      Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j) →
    ∃ x ∈ QuadraticBox.candidates Q (-ρ) ρ,
      IsMinOn (QuadraticBox.value Q) (Icc (-ρ) ρ) x ∧
      (∀ d : U, (∀ i, |⟪e i, d⟫| ≤ ρ i) → QuadraticBox.value Q x - r ≤ F (m+d)) ∧
      ∃ d : U, (∀ i, ⟪e i, d⟫ = x i) ∧ (∀ i, |⟪e i, d⟫| ≤ ρ i) ∧
        F (m+d) ≤ QuadraticBox.value Q x + r := by
  intro F r hc hg hH
  let T : (κ → ℝ) →L[ℝ] U := ∑ i, (ContinuousLinearMap.proj i).smulRight (e i)
  have col (i : κ) : T (Pi.single i 1) = e i := by
    simp [T, _root_.sum_apply, Pi.single_apply]
  have coord (x : κ → ℝ) (i : κ) : ⟪e i, T x⟫ = x i := by
    simp [T, _root_.sum_apply, inner_sum, real_inner_smul_right, e.inner_eq_ite]
  let g := fderiv ℝ F m
  let H := fderiv ℝ (fderiv ℝ F) m
  let P : QuadraticBox.Model κ :=
    ⟨F m, g.comp T, (ContinuousLinearMap.precomp ℝ T).comp (H.comp T),
      fun x y => Matern.objective_symmetric s c l w A B W z m (T x) (T y)⟩
  have gp (i : κ) : |P.g (Pi.single i 1) - Q.g (Pi.single i 1)| ≤ δ i := by
    simpa only [P, g, ContinuousLinearMap.comp_apply, col] using hg i
  have hp (i j : κ) :
      |P.H (Pi.single i 1) (Pi.single j 1) - Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j := by
    change |H (T (Pi.single i 1)) (T (Pi.single j 1)) - _| ≤ _
    rw [col, col]
    exact hH i j
  have hΛ := lambda_nonneg ha hb hσ w
  have near (x : κ → ℝ) (hx : ∀ i, |x i| ≤ ρ i) :
      |F (m + T x) - QuadraticBox.value Q x| ≤ r := by
    have hcoord : ∀ i, |⟪e i, T x⟫| ≤ ρ i := fun i => (coord x i).symm ▸ hx i
    have rem : |F (m + T x) - QuadraticBox.value P x| ≤
        Λ s w A B σ * (√(∑ i, ρ i^2))^3 / 6 := by
      have h := signed_taylor ha hb hσ c l w z m (T x)
      rw [Matern.model_eq] at h
      apply h.trans
      gcongr
      exact LowBox.box_radius e hcoord
    have coeff := QuadraticBox.coefficient_error P Q hc gp hp hx
    unfold r LowBox.reserve
    exact (abs_sub_le _ (QuadraticBox.value P x) _).trans (by linarith only [rem, coeff])
  obtain ⟨x,hx,hmin⟩ := QuadraticBox.exists_minimizing_candidate Q
    (l := -ρ) (u := ρ) (fun i => (neg_nonpos.mpr (hρ i)).trans (hρ i))
  refine ⟨x,hx,hmin,fun d hd => ?_, T x,coord x,?_,?_⟩
  · let y := fun i => ⟪e i, d⟫
    have hy : y ∈ Icc (-ρ) ρ :=
      ⟨fun i => (abs_le.mp (hd i)).1, fun i => (abs_le.mp (hd i)).2⟩
    have h := (abs_le.mp (near y hd)).1
    have ty : T y = d := by simpa [T, y, _root_.sum_apply] using e.sum_repr' d
    rw [ty] at h
    linarith only [h, isMinOn_iff.mp hmin y hy]
  · intro i
    rw [coord]
    exact abs_le.mpr ⟨hx.1.1 i,hx.1.2 i⟩
  · have h := near x (fun i => abs_le.mpr ⟨hx.1.1 i,hx.1.2 i⟩)
    linarith only [(abs_le.mp h).2]

end Minlp.RadialKernels

namespace Minlp.ScalarCover

open Real Set Filter Topology

/-- The two bounds from a cell, such as those in `verified_cell`, differ
by twice its error reserve. A uniform reserve tending to zero gives
convergence of the cover bound without nested partitions. -/
theorem cover_limit {X ι : Type*} {D : Set X} {F : X → ℝ}
    (hd : D.Nonempty) (P : ℕ → Finset ι) (ne : ∀ n, (P n).Nonempty)
    (C : ℕ → ι → Set X) (b : ℕ → ι → ℝ) (r : ℕ → ℝ)
    (cover : ∀ n, ∀ x ∈ D, ∃ i ∈ P n, x ∈ C n i)
    (lo : ∀ n, ∀ i ∈ P n, ∀ x ∈ D, x ∈ C n i → b n i - r n ≤ F x)
    (hi : ∀ n, ∀ i ∈ P n, ∃ x ∈ D, F x ≤ b n i + r n)
    (hr : Tendsto r atTop (𝓝 0)) :
    Tendsto (fun n => (P n).inf' (ne n) (b n) - r n) atTop (𝓝 (sInf (F '' D))) := by
  have below (n : ℕ) :
      (P n).inf' (ne n) (b n) - r n ∈ lowerBounds (F '' D) := by
    rintro _ ⟨x,hx,rfl⟩
    obtain ⟨i,hi,hxi⟩ := cover n x hx
    exact (sub_le_sub_right ((P n).inf'_le (b n) hi) (r n)).trans
      (lo n i hi x hx hxi)
  have lim : Tendsto (fun n => sInf (F '' D) - (r n + r n)) atTop (𝓝 (sInf (F '' D))) := by
    simpa using (tendsto_const_nhds (x := sInf (F '' D))).sub (hr.add hr)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le lim tendsto_const_nhds (fun n => ?_)
    (fun n => le_csInf (hd.image _) (below n))
  obtain ⟨i,hi',eq⟩ := Finset.exists_mem_eq_inf' (ne n) (b n)
  obtain ⟨x,hx,h⟩ := hi n i hi'
  rw [eq]
  linarith only [h, csInf_le ⟨_,below n⟩ (mem_image_of_mem F hx)]

/-- Truncating the exponential after degree twenty on the reduced
interval requires less than the absolute reserve in the chapter. -/
theorem exp_reserve {t : ℝ} (ht : |t| ≤ 1/8) :
    |exp t - ∑ i ∈ Finset.range 21, t^i / i.factorial| < 1/2^120 := by
  refine (Real.exp_bound (ht.trans (by norm_num)) (by decide : 0 < 21)).trans_lt ?_
  apply lt_of_le_of_lt
    (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (abs_nonneg _) ht 21) (by positivity))
  norm_num [Nat.factorial]

/-- The logarithm series on the closed reduced interval also certifies
the value at two, used for undoing the binary exponent reduction. -/
theorem log_reserve {m : ℝ} (hm : m ∈ Icc (1 : ℝ) 2) :
    let u := (m-1)/(m+1)
    log m - 2 * ∑ i ∈ Finset.range 40, u^(2*i+1)/(2*(i:ℝ)+1) ∈ Ico 0 (1/2^120) := by
  intro u
  have hp : 0 < m+1 := by linarith only [hm.1]
  have hu : 0 ≤ u := div_nonneg (sub_nonneg.mpr hm.1) hp.le
  have hb : u ≤ 1/3 := (div_le_iff₀ hp).mpr (by linarith only [hm.2])
  have hn : u < 1 := hb.trans_lt (by norm_num)
  have he : (1+u)/(1-u) = m := by
    apply (div_eq_iff (sub_pos.mpr hn).ne').mpr
    dsimp [u]
    field_simp
    ring
  have h := DiagonalAttainment.log_tail hu hn 40
  rw [he] at h
  refine ⟨h.1, h.2.trans_lt ?_⟩
  calc
    _ ≤ 2 * (1/3 : ℝ)^(2*40+1) / ((2*40+1)*(1-(1/3)^2)) := by
      rw [show (↑(40:ℕ) : ℝ) = 40 by norm_num]
      apply div_le_div₀ (by positivity) _ (by norm_num)
      · exact mul_le_mul_of_nonneg_left (sub_le_sub_left (pow_le_pow_left₀ hu hb 2) _)
          (by norm_num)
      · exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hu hb _) (by norm_num)
    _ < _ := by norm_num

end Minlp.ScalarCover

namespace Minlp.QuadraticBox

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem coordinates (f : (ι → ℝ) →L[ℝ] ℝ) (x : ι → ℝ) :
    f x = ∑ i, f (Pi.single i 1) * x i := by
  have eq : ∑ i, x i • (Pi.single i (1 : ℝ) : ι → ℝ) = x := by
    simp only [← Pi.single_smul', smul_eq_mul, mul_one, Finset.univ_sum_single]
  exact (congrArg f eq.symm).trans (by simp [map_sum, mul_comm])

/-- For rational box endpoints and coefficients, every candidate and
its value are rational, even for an indefinite quadratic. A rational
linear retraction preserves the free stationarity equations, whose
unique solution must therefore already have rational coordinates. -/
theorem rational_candidate (Q : Model ι) {l u g : ι → ℚ} {H : ι → ι → ℚ} {c : ℚ}
    (hc : Q.c = (c : ℝ)) (hg : ∀ i, Q.g (Pi.single i 1) = (g i : ℝ))
    (hH : ∀ i j, Q.H (Pi.single i 1) (Pi.single j 1) = (H i j : ℝ))
    {x : ι → ℝ} (hx : x ∈ candidates Q (fun i => l i) (fun i => u i)) :
    ∃ y : ι → ℚ, (∀ i, x i = (y i : ℝ)) ∧
      value Q x = ((c + (∑ i, g i * y i) + (∑ i, (∑ j, H i j * y j) * y i)/2 : ℚ) : ℝ) := by
  obtain ⟨L,one,_⟩ := strict_retraction (fun _ : Empty => (0:ℝ)) (fun i => nomatch i)
  let y (i : ι) := L (x i)
  let z (i : ι) : ℝ := y i
  let fixed (i : ι) := x i = l i ∨ x i = u i
  let e (i : ι) := (Pi.single i (1:ℝ) : ι → ℝ)
  have hz : tangent (fun i => l i) (fun i => u i) x (x-z) := by
    intro i hi
    rw [Pi.sub_apply, sub_eq_zero]
    rcases hi with hi|hi <;> simp [z, y, hi, retract_rat L one]
  have entry (v : ι → ℝ) (i : ι) :
      Q.H v (e i) = ∑ j, (H i j : ℝ) * v j := by
    rw [Q.symm, coordinates]
    simp only [e,hH]
  have same : x = z := by
    apply sub_eq_zero.mp
    apply hx.2.2 _ hz
    intro v hv
    rw [coordinates]
    refine Finset.sum_eq_zero fun i _ => ?_
    by_cases h : fixed i
    · exact mul_eq_zero_of_right _ (hv i h)
    have he : tangent (fun j => l j) (fun j => u j) x (e i) := by
      intro j hj
      have ne : j ≠ i := fun eq => h (eq ▸ hj)
      simp [e,ne]
    have eq := hx.2.1 (e i) he
    have eq' := eq
    rw [entry, show Q.g (e i) = _ from hg i] at eq'
    have rat := congrArg L eq'
    simp only [map_add, map_sum, retract_mul, retract_rat L one, map_zero] at rat
    have rat' : Q.g (e i) + Q.H z (e i) = 0 := by
      rw [entry, show Q.g (e i) = _ from hg i]
      simpa [z,y] using congrArg (Rat.cast : ℚ → ℝ) rat
    change Q.H (x-z) (e i) * v i = 0
    rw [map_sub, sub_apply]
    exact mul_eq_zero_of_left (by linarith only [eq,rat']) _
  refine ⟨y, fun i => congrFun same i, ?_⟩
  rw [value, hc, coordinates Q.g, coordinates (Q.H x)]
  simp only [hg, show ∀ i, Q.H x (Pi.single i 1) = _ from entry x]
  simp only [same, z,
    Rat.cast_add, Rat.cast_sum, Rat.cast_mul, Rat.cast_div, Rat.cast_ofNat]

end Minlp.QuadraticBox
