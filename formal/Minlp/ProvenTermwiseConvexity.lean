module

public import Minlp.RationalLog
public import Minlp.SignedBlocks
public import Minlp.DiagonalAttainment
public import Mathlib.Analysis.Calculus.Deriv.AffineMap
public import Mathlib.Analysis.Convex.Extrema
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Data.Matrix.Mul

@[expose] public section

/-!
# Verified supporting planes and lower bounds for signed blocks

Supplement A, termwise convexity. Convexity on the proof box and a derivative
within that box suffice, including at boundary anchors. Value, gradient and
evaluation error enclosures are inputs to the bounds. The logarithmic series
estimate is independent of a choice of arithmetic.
-/

noncomputable section
namespace Minlp.TermwiseConvexity
open Matrix Set

section Support
variable {I : Type*} [Fintype I] {B : Set (I → ℝ)} {g : (I → ℝ) → ℝ}
  {x y d a : I → ℝ} {D : (I → ℝ) →L[ℝ] ℝ} {v : ℝ}

/-- Along the segment from the anchor to any point in the box, the
derivative at zero is bounded by the slope between zero and one. -/
theorem tangent (hc : ConvexOn ℝ B g) (hx : x ∈ B) (hy : y ∈ B)
    (hd : HasFDerivWithinAt g D B x) :
    g x + D (y-x) ≤ g y := by
  let M := AffineMap.lineMap (k := ℝ) x y
  have h0 : 0 ∈ M ⁻¹' B := by simpa [M] using hx
  have h1 : 1 ∈ M ⁻¹' B := by simpa [M] using hy
  have hD : HasFDerivWithinAt g D B (M 0) := by simpa [M] using hd
  have h := (hc.comp_affineMap M).le_slope_of_hasDerivWithinAt h0 h1 zero_lt_one
    (hD.comp_hasDerivWithinAt 0 AffineMap.hasDerivWithinAt_lineMap
      (show MapsTo M (M ⁻¹' B) B from fun _ hm => hm))
  simp only [slope_def_field, M, Function.comp_apply, AffineMap.lineMap_apply_zero,
    AffineMap.lineMap_apply_one, sub_zero, div_one] at h
  linarith only [h]

/-- The error of a candidate slope over one coordinate. Both the gradient
range and the set of coordinate values may have missing endpoints. -/
def products (G Y : Set ℝ) (a x : ℝ) : Set ℝ :=
  {z | ∃ r ∈ G, ∃ t ∈ Y, z = (r-a)*(t-x)}

theorem corrected_plane (hc : ConvexOn ℝ B g) (hx : x ∈ B) (hy : y ∈ B)
    (hd : HasFDerivWithinAt g D B x) (hdot : ∀ w, D w = d ⬝ᵥ w) (hv : v ≤ g x)
    {e : I → ℝ} (he : ∀ i, e i ≤ (d i - a i) * (y i - x i)) :
    a ⬝ᵥ y + v - a ⬝ᵥ x + ∑ i, e i ≤ g y := by
  have ht := tangent hc hx hy hd
  rw [hdot] at ht
  have hs : (∑ i, e i) ≤ (d-a) ⬝ᵥ (y-x) := Finset.sum_le_sum (fun i _ => he i)
  rw [sub_dotProduct, dotProduct_sub, dotProduct_sub] at hs
  rw [dotProduct_sub] at ht
  linarith only [hs, ht, hv]

/-- This uses the infimum of all interval products in each coordinate.
A lower bound must exist for each set of products. -/
theorem verified_plane (hc : ConvexOn ℝ B g) (hx : x ∈ B) (hy : y ∈ B)
    (hd : HasFDerivWithinAt g D B x) (hdot : ∀ w, D w = d ⬝ᵥ w) (hv : v ≤ g x)
    {G Y : I → Set ℝ} (hG : ∀ i, d i ∈ G i) (hY : ∀ i, y i ∈ Y i)
    (hfinite : ∀ i, BddBelow (products (G i) (Y i) (a i) (x i))) :
    a ⬝ᵥ y + v - a ⬝ᵥ x + ∑ i, sInf (products (G i) (Y i) (a i) (x i)) ≤ g y :=
  corrected_plane hc hx hy hd hdot hv fun i =>
    csInf_le (hfinite i) ⟨d i,hG i,y i,hY i,rfl⟩

theorem finite_plane (hc : ConvexOn ℝ B g) (hx : x ∈ B) (hy : y ∈ B)
    (hd : HasFDerivWithinAt g D B x) (hdot : ∀ w, D w = d ⬝ᵥ w) (hv : v ≤ g x)
    {l u e : I → ℝ} (hl : l ≤ y) (hu : y ≤ u) (he : ∀ i, |d i - a i| ≤ e i) :
    a ⬝ᵥ y + v - a ⬝ᵥ x + ∑ i, -(e i * max |l i - x i| |u i - x i|) ≤ g y := by
  apply corrected_plane hc hx hy hd hdot hv
  intro i
  have hr : |y i - x i| ≤ max |l i - x i| |u i - x i| := by
    rw [abs_le]
    constructor
    · linarith only [hl i, (neg_le_abs (l i - x i)).trans (le_max_left _ |u i - x i|)]
    · exact (sub_le_sub_right (hu i) (x i)).trans
        ((le_abs_self _).trans (le_max_right ..))
  have h := mul_le_mul (he i) hr (abs_nonneg _) ((abs_nonneg _).trans (he i))
  rw [← abs_mul] at h
  exact (abs_le.mp h).1

/-- For a lower bounded axis, rounding the candidate slope down to the
bottom of the gradient interval gives a finite correction. -/
theorem ray_product {p q a l x : ℝ} (ha : a ≤ p) (hx : l ≤ x) :
    (q-a)*(l-x) ∈ lowerBounds (products (Icc p q) (Ici l) a x) := by
  rintro _ ⟨r,hr,t,ht,rfl⟩
  exact (mul_le_mul_of_nonpos_right (sub_le_sub_right hr.2 a) (sub_nonpos.mpr hx)).trans
    (mul_le_mul_of_nonneg_left (sub_le_sub_right ht x) (sub_nonneg.mpr (ha.trans hr.1)))

theorem free_product_iff {G : Set ℝ} (a x : ℝ) :
    BddBelow (products G univ a x) ↔ ∀ r ∈ G, r = a := by
  constructor
  · rintro ⟨m,hm⟩ r hr
    by_contra ne
    have h := hm (show (r-a)*((x+(m-1)/(r-a))-x) ∈ products G univ a x from
      ⟨r,hr,_,mem_univ _,rfl⟩)
    rw [add_sub_cancel_left, mul_div_cancel₀ _ (sub_ne_zero.mpr ne)] at h
    linarith
  · intro he
    refine ⟨0, ?_⟩
    rintro _ ⟨r,hr,t,_,rfl⟩
    simp [he r hr]

/-- On positive axes the analytic entropy plane needs no upper bound. -/
theorem entropy_plane {p q r c : ℝ} (hp : 0 < p) (hq : 0 < q) (hr : 0 < r)
    (hc : c ≤ 1 + Real.log r) :
    c * p - r * q ≤ p * Real.log (p / q) := by
  have h := Real.log_le_sub_one_of_pos (div_pos (mul_pos hr hq) hp)
  rw [Real.log_div (mul_pos hr hq).ne' hp.ne', Real.log_mul hr.ne' hq.ne'] at h
  have hl := mul_le_mul_of_nonneg_right h hp.le
  rw [sub_mul, sub_mul, div_mul_cancel₀ _ hp.ne'] at hl
  rw [Real.log_div hp.ne' hq.ne']
  linarith only [hl, mul_le_mul_of_nonneg_right hc hp.le]

end Support

section Bound
variable {I J K : Type*} [Fintype I] [Fintype J] [Fintype K]

/-- Each signed block may use its own anchor. Extend each slope by zero
outside the coordinates of that block. -/
theorem sum_planes {f b : K → ℝ} {d : K → I → ℝ} {y : I → ℝ}
    (h : ∀ k, d k ⬝ᵥ y + b k ≤ f k) (a : I → ℝ) (a₀ : ℝ) :
    (a + ∑ k, d k) ⬝ᵥ y + (a₀ + ∑ k, b k) ≤ a₀ + a ⬝ᵥ y + ∑ k, f k := by
  rw [add_dotProduct, sum_dotProduct]
  have hs := Finset.sum_le_sum (s := Finset.univ) (fun k _ => h k)
  rw [Finset.sum_add_distrib] at hs
  linarith only [hs]

/-- An accepted point need only belong to the relaxed rows and box.
The proposed multipliers can have any nonnegative values. -/
theorem safe_bound {A : Matrix J I ℝ} {u μ : J → ℝ} {B : Set (I → ℝ)}
    {c y : I → ℝ} {β value live err : ℝ} (hy : y ∈ B) (hA : A *ᵥ y ≤ u) (hμ : 0 ≤ μ)
    (support : c ⬝ᵥ y + β ≤ value) (evaluation : |live - value| ≤ err)
    (hfinite : BddBelow ((fun t => (c + Aᵀ *ᵥ μ) ⬝ᵥ t) '' B)) :
    β - μ ⬝ᵥ u + sInf ((fun t => (c + Aᵀ *ᵥ μ) ⬝ᵥ t) '' B) - err ≤ live := by
  have hprice : μ ⬝ᵥ A *ᵥ y ≤ μ ⬝ᵥ u :=
    Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hA j) (hμ j)
  have h := csInf_le hfinite (mem_image_of_mem _ hy)
  rw [add_dotProduct, dotProduct_comm (Aᵀ *ᵥ μ), dotProduct_transpose_mulVec] at h
  linarith only [hprice, h, support, (abs_le.mp evaluation).1]

/-- Endpoint minimization also works on one-sided axes. When the
coefficient is zero, no finite endpoint is needed in either direction. -/
theorem box_infimum {axis : I → Set ℝ} {z c : I → ℝ} (hz : ∀ i, z i ∈ axis i)
    (low : ∀ i, 0 < c i → ∀ t ∈ axis i, z i ≤ t)
    (high : ∀ i, c i < 0 → ∀ t ∈ axis i, t ≤ z i) :
    IsLeast ((fun t => c ⬝ᵥ t) '' {t | ∀ i, t i ∈ axis i}) (c ⬝ᵥ z) := by
  refine ⟨⟨z,hz,rfl⟩, ?_⟩
  rintro _ ⟨y,hy,rfl⟩
  refine Finset.sum_le_sum fun i _ => ?_
  rcases lt_trichotomy (c i) 0 with hi|hi|hi
  · exact mul_le_mul_of_nonpos_left (high i hi _ (hy i)) hi.le
  · simp [hi]
  · exact mul_le_mul_of_nonneg_left (low i hi _ (hy i)) hi.le

omit [Fintype I] [Fintype J] in
/-- Negate lower rows and include both sides of each affine equality. -/
theorem local_global {B : Set (I → ℝ)} {f : (I → ℝ) → ℝ} {g : J → (I → ℝ) → ℝ}
    (hf : ConvexOn ℝ B f) (hg : ∀ j, ConvexOn ℝ B (g j))
    {x : I → ℝ} (hx : x ∈ {y | y ∈ B ∧ ∀ j, g j y ≤ 0})
    (hmin : IsLocalMinOn f {y | y ∈ B ∧ ∀ j, g j y ≤ 0} x) :
    IsMinOn f {y | y ∈ B ∧ ∀ j, g j y ≤ 0} x := by
  apply IsMinOn.of_isLocalMinOn_of_convexOn hx hmin
  refine hf.subset (fun _ h => h.1) ?_
  intro y hy z hz a b ha hb hab
  refine ⟨hf.1 hy.1 hz.1 ha hb hab, fun j => ?_⟩
  exact ((hg j).2 hy.1 hz.1 ha hb hab).trans
    (add_nonpos (mul_nonpos_of_nonneg_of_nonpos ha (hy.2 j))
      (mul_nonpos_of_nonneg_of_nonpos hb (hz.2 j)))

end Bound

section Enclosures
open Real Finset

/-- Reduction by any integer power of two leaves the same tail estimate.
The separate estimate for log 2 uses z = 1/3. -/
theorem log_series (k : ℤ) (n : ℕ) {u : ℝ} (hu : 1 ≤ u) (hu' : u < 2) :
    let z := (u-1)/(u+1)
    0 ≤ z ∧ z < 1/3 ∧
    log (2^k * u) - (k * log 2 + 2 * ∑ i ∈ range n, z^(2*i+1)/(2*(i:ℝ)+1)) ∈
      Set.Icc 0 (2 * z^(2*n+1) / ((2*(n:ℝ)+1)*(1-z^2))) := by
  let z := (u-1)/(u+1)
  have hp : 0 < u := by linarith
  have hz : 0 ≤ z := div_nonneg (sub_nonneg.mpr hu) (by positivity)
  have ht : z < 1/3 := (div_lt_iff₀ (by positivity : 0 < u+1)).mpr (by linarith)
  refine ⟨hz,ht,?_⟩
  have hn : z < 1 := by linarith
  have he : (1+z)/(1-z) = u := by
    apply (div_eq_iff (sub_pos.mpr hn).ne').mpr
    unfold z
    field_simp
    ring
  have h := DiagonalAttainment.log_tail hz hn n
  rw [he] at h
  rw [log_mul (by positivity) hp.ne', log_zpow, add_sub_add_left_eq_sub]
  exact h

theorem quotient_error {a b x y : ℝ} (hb : b ≠ 0) (hy : y ≠ 0) :
    |x/y - a/b| ≤ (|x-a| + |a/b| * |y-b|) / |y| := by
  rw [show x/y - a/b = ((x-a) - a/b*(y-b))/y by field_simp; ring, abs_div, ← abs_mul]
  exact div_le_div_of_nonneg_right (abs_sub _ _) (abs_nonneg _)

theorem log_width {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    log x - log y ≤ (x-y)/y := by
  rw [← log_div hx.ne' hy.ne', sub_div, div_self hy.ne']
  exact log_le_sub_one_of_pos (div_pos hx hy)

private theorem log_error {x y e d : ℝ} (hd : 0 < d) (hx : d ≤ x) (hy : d ≤ y)
    (err : |x-y| ≤ e) : |log x - log y| ≤ e / d := by
  have px := hd.trans_le hx
  have py := hd.trans_le hy
  have he := (abs_nonneg _).trans err
  have h₁ := (log_width px py).trans (div_le_div_of_nonneg_right (abs_le.mp err).2 py.le)
  have h₂ := (log_width py px).trans
    (div_le_div_of_nonneg_right (by linarith [(abs_le.mp err).1] : y-x ≤ e) px.le)
  rw [abs_le]
  exact ⟨by linarith only [h₂.trans (div_le_div_of_nonneg_left he hd hx)],
    h₁.trans (div_le_div_of_nonneg_left he hd hy)⟩

/-- Propagate the tighter of an absolute and a relative error certificate
through a logarithm. -/
theorem log_argument_error {x y e r l : ℝ} (hl : l ≤ x) (he : e < l) (hr : r < 1)
    (ha : |x-y| ≤ e) (hb : |x-y| ≤ r*x) :
    |log x - log y| ≤ min (e/(l-e)) (r/(1-r)) := by
  have hn := (abs_nonneg _).trans ha
  have hx : 0 < x := hn.trans_lt (he.trans_le hl)
  refine le_min (log_error (sub_pos.mpr he) (by linarith)
    (by linarith [(abs_le.mp ha).2]) ha) ?_
  have ht := (abs_nonneg _).trans hb
  have h := log_error (mul_pos (sub_pos.mpr hr) hx)
    (by linarith only [ht]) (by linarith only [(abs_le.mp hb).2]) hb
  rwa [mul_div_mul_right _ _ hx.ne'] at h

end Enclosures

section Curvature

open scoped Topology

private theorem convex_flat {X : Set ℝ} {a b : ℝ → ℝ} {l u x da db : ℝ}
    (hlu : l < u) (hx : x ∈ interior X) (ha : HasDerivAt a da x) (hb : HasDerivAt b db x)
    (hc : ConvexOn ℝ (Icc l u ×ˢ X) (fun p => a p.2 + b p.2 * p.1)) :
    db = 0 := by
  let f (d : ℝ) := a (x+d) + b (x+d)*l + (a (x-d) + b (x-d)*u)
  have plus := (hasDerivAt_id' (0:ℝ)).const_add x
  have minus := (hasDerivAt_id' (0:ℝ)).const_sub x
  have df : HasDerivAt f ((l-u)*db) 0 := by
    have left := ha.add (hb.mul_const l)
    have right := ha.add (hb.mul_const u)
    rw [← add_zero x] at left
    rw [← sub_zero x] at right
    refine ((left.comp 0 plus).add (right.comp 0 minus)).congr_deriv ?_
    ring
  have hp : ∀ᶠ d : ℝ in 𝓝 0, x+d ∈ X := plus.continuousAt.preimage_mem_nhds
    (by simpa using mem_interior_iff_mem_nhds.mp hx)
  have hm : ∀ᶠ d : ℝ in 𝓝 0, x-d ∈ X := minus.continuousAt.preimage_mem_nhds
    (by simpa using mem_interior_iff_mem_nhds.mp hx)
  have ext : IsLocalMin f 0 := by
    have half : (0:ℝ) ≤ 1/2 := by norm_num
    filter_upwards [hp,hm] with d hd he
    change f 0 ≤ f d
    have h := hc.2
      (show (l,x+d) ∈ Icc l u ×ˢ X from ⟨left_mem_Icc.mpr hlu.le, hd⟩)
      (show (u,x-d) ∈ Icc l u ×ˢ X from ⟨right_mem_Icc.mpr hlu.le, he⟩)
      half half (by norm_num)
    simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
      smul_eq_mul, show (1:ℝ)/2 * (x+d) + 1/2 * (x-d) = x by ring] at h
    simp only [f, add_zero, sub_zero]
    linarith only [h]
  exact (mul_eq_zero.mp (ext.hasDerivAt_eq_zero df)).resolve_left (sub_ne_zero.mpr hlu.ne)

/-- If the operand itself is jointly convex or concave then the coefficient
of its affine coordinate has zero derivative at every interior point. The
proof varies the other coordinates of two endpoints in opposite directions,
keeping their midpoint fixed. It needs only first derivatives. -/
theorem operand_flat {X : Set ℝ} {a b : ℝ → ℝ} {l u x da db : ℝ}
    (hlu : l < u) (hx : x ∈ interior X) (ha : HasDerivAt a da x) (hb : HasDerivAt b db x)
    (hc : ConvexOn ℝ (Icc l u ×ˢ X) (fun p => a p.2 + b p.2 * p.1) ∨
      ConcaveOn ℝ (Icc l u ×ˢ X) (fun p => a p.2 + b p.2 * p.1)) :
    db = 0 := by
  rcases hc with h|h
  · exact convex_flat hlu hx ha hb h
  · apply neg_eq_zero.mp
    apply convex_flat hlu hx ha.neg hb.neg
    simpa only [Pi.neg_def, neg_mul, neg_add] using h.neg

theorem rational_operand (a b q : RationalLog.Affine) {X : Set ℝ} {l u x : ℝ}
    (hlu : l < u) (hx : x ∈ interior X) (hq : q.eval x ≠ 0) (hm : b.det q ≠ 0) :
    ¬(ConvexOn ℝ (Icc l u ×ˢ X) (fun p => a.ratio q p.2 + b.ratio q p.2 * p.1) ∨
      ConcaveOn ℝ (Icc l u ×ˢ X) (fun p => a.ratio q p.2 + b.ratio q p.2 * p.1)) :=
  fun hc => div_ne_zero hm (pow_ne_zero 2 hq)
    (operand_flat hlu hx (a.ratio_deriv q hq) (b.ratio_deriv q hq) hc)

/-- The second derivative along (u,v) is the square given by the
rank-one Hessian of relative entropy. -/
theorem entropy_curvature {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (u v : ℝ) :
    HasDerivAt (fun t : ℝ => (p+t*u) * Real.log ((p+t*u)/(q+t*v)))
      (u * (1 + Real.log (p/q)) - p*v/q) 0 ∧
    HasDerivAt (fun t : ℝ => u * (1 + Real.log ((p+t*u)/(q+t*v))) - (p+t*u)*v/(q+t*v))
      ((u - p/q*v)^2 / p) 0 := by
  have hP := ((hasDerivAt_id' (0:ℝ)).mul_const u).const_add p
  have hQ := ((hasDerivAt_id' (0:ℝ)).mul_const v).const_add q
  have h₁ : q+0*v ≠ 0 := by simpa using hq.ne'
  have h₂ : (p+0*u)/(q+0*v) ≠ 0 := by simpa using (div_pos hp hq).ne'
  have hlog := (hP.fun_div hQ h₁).log h₂
  constructor
  · refine (hP.mul hlog).congr_deriv ?_
    simp only [zero_mul, add_zero, one_mul]
    field_simp
    ring
  · refine (((hlog.const_add 1).const_mul u).sub ((hP.mul_const v).fun_div hQ h₁)).congr_deriv ?_
    simp only [zero_mul, add_zero, one_mul]
    field_simp

/-- Multiplication of the determinant by R⁴ leaves R times the affine
criterion. R is positive throughout the admitted domain. -/
theorem determinant (a b da db dda ddb t : ℝ) (h : 0 < a + b*t) :
    let R := a + b*t
    let h₁₁ := -b^2/R^2
    let h₁₂ := (R*db - b*(da+t*db))/R^2
    let h₂₂ := (R*(dda+t*ddb) - (da+t*db)^2)/R^2
    h₁₁ * h₂₂ - h₁₂^2 = LogCurvature.criterion a b da db dda ddb t / R^3 := by
  dsimp only
  field_simp
  unfold LogCurvature.criterion
  ring

open RationalLog.Saturation

/-- The uncancelled determinant polynomial has an extra factor, the
normalized operand. -/
theorem saturation_factor (γ w s : ℝ) :
    w*(1-s)^2*(2-w*(2-γ-s)) - γ + s = (1-w*(1-s))*M γ w s := by
  unfold M
  ring

/-- Above the threshold the witness to a negative determinant lies
strictly inside the transformed interval, with positive log operand. -/
theorem saturation_witness {γ : ℝ} (h : 2*Real.sqrt 2 - 2 < γ) (hu : γ < 1) :
    let y := 1-γ/2
    y ∈ Ioo 0 γ ∧ 0 < 1 - 1 * (1-y) ∧ M γ 1 y = 1-γ-γ^2/4 ∧ M γ 1 y < 0 ∧
      ∀ z, M γ 1 y ≤ M γ 1 z := by
  have hsq := Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)
  have hgt : 2/3 < γ := by
    have := Real.sqrt_nonneg 2
    by_contra! hh
    nlinarith
  have hlt : (2*Real.sqrt 2)^2 < (γ+2)^2 := by
    rw [sq_lt_sq₀ (by positivity) (by linarith)]
    linarith
  dsimp only
  refine ⟨⟨by linarith, by linarith⟩,by linarith,?_,?_,?_⟩
  · unfold M
    ring
  · unfold M
    linarith only [hsq,hlt]
  · intro z
    unfold M
    linarith only [sq_nonneg (z-(1-γ/2))]

end Curvature

/-- Solving the cancellation allowance outward gives the singleton
radius when an accepted point can deviate from its nominal endpoint. -/
theorem singleton_radius {t b c ε ν : ℝ} (hn : 0 ≤ ν) (hu : ν < 1)
    (h : t-b ≤ ε + ν * (1 + |t| + |c|)) (ht : b ≤ t) :
    t-b ≤ (ε + ν * (1 + |b| + |c|))/(1-ν) := by
  have ha : |t| ≤ |b| + (t-b) := by
    have h' := abs_add_le b (t-b)
    rwa [add_sub_cancel, abs_of_nonneg (sub_nonneg.mpr ht)] at h'
  rw [le_div_iff₀ (sub_pos.mpr hu)]
  linarith only [h, mul_le_mul_of_nonneg_left ha hn]

end Minlp.TermwiseConvexity
