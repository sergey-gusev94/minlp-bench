module

public import Minlp.Quadratic
public import Minlp.PolarPairs
public import Mathlib.Analysis.Convex.Mul
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Fintype.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Allocation bounds valid under source tolerances

Supplement A, `allocation-projection`, sections 2, 3 and 7. The input error
bounds are real inequalities. In particular a residual may depend on an
unbounded carrier. State costs retain the charge at the closed label.
-/

noncomputable section
open Real Finset
open scoped Classical

namespace Minlp.AllocationProjection.Paid

/-! ## Owned squares -/

variable {x y z w b u a h t r q c : ℝ}

theorem on_off_support {f : ℝ → ℝ} {g : ℝ} (hz : z = 0 ∨ z = 1)
    (hoff : z = 0 → x = 0) (hzero : f 0 = 0) (hw : f x ≤ w)
    (hg : f r + g * (x - r) ≤ f x) :
    g*x + (f r - g*r)*z ≤ w := by
  rcases hz with rfl | rfl
  · simp [hoff rfl, hzero] at hw
    simpa [hoff rfl] using hw
  · linarith only [hw, hg]

theorem square_cut (hz : z = 0 ∨ z = 1) (hx : 0 ≤ x) (hu : x ≤ u*z)
    (hw : x^2 ≤ w) (r : ℝ) : 2*r*x - r^2*z ≤ w := by
  have hl := on_off_support (f := fun v => v^2) (r := r) (g := 2*r) hz
    (by intro hz'; rw [hz', mul_zero] at hu; exact le_antisymm hu hx)
    (by simp) hw (by linarith only [sq_nonneg (x-r)])
  linarith only [hl]

theorem strongest (hz : 0 < z) (x r : ℝ) :
    2*r*x-r^2*z ≤ 2*(x/z)*x-(x/z)^2*z := by
  have he := div_mul_cancel₀ x hz.ne'
  linear_combination (2*(x/z)-2*r) * he + z * sq_nonneg (r - x/z)

theorem epigraph (hz : z = 0 ∨ z = 1) (hoff : z = 0 → x = 0) :
    x^2 ≤ t ↔ 0 ≤ t ∧ x^2 ≤ t*z := by
  rcases hz with rfl | rfl
  · simp [hoff rfl]
  · simpa using (show x^2 ≤ t ↔ 0 ≤ t ∧ x^2 ≤ t from
      ⟨fun h' => ⟨(sq_nonneg x).trans h', h'⟩, And.right⟩)

/-- Absorb a relative error in a bound on the violated side. -/
theorem absorb {d B γ : ℝ} (hg : γ < 1) (hd : d ≤ B + γ*d) :
    d ≤ B/(1-γ) := (le_div_iff₀ (by linarith)).mpr (by linarith)

/-- The same calculation gives the closed and open flow radii by using
`m = τ` or `m = 1+τ` as an upper bound on the observed selector. -/
theorem flow_radius {τ m : ℝ} (ht : τ < 1) (hτ : 0 ≤ τ) (hu : 0 ≤ u) (hm : 0 ≤ m)
    (hneg : -τ ≤ x) (hpos : x ≤ u*m + τ*(1+|x|+u*m)) :
    |x| ≤ (u*m*(1+τ)+τ)/(1-τ) := by
  apply absorb ht
  rcases le_total 0 x with hx | hx
  · rw [abs_of_nonneg hx] at *
    linarith only [hpos]
  rw [abs_of_nonpos hx]
  linarith only [hneg, mul_nonneg (mul_nonneg hu hm) (add_nonneg zero_le_one hτ),
    mul_nonneg hτ (neg_nonneg.mpr hx)]

theorem stored_square {L ε γ σ : ℝ}
    (hb : b = 0 ∨ b = 1) (hy : |y-b| ≤ ε) (hl : b = 0 → |x| ≤ L)
    (hw : x^2 - γ ≤ w) (hσ : 0 ≤ σ) (a d c : ℝ) :
    σ*a*x + σ*d*y - σ*w + c ≤
      σ*(max (a^2/4+d+|d| *ε) (|a| *L+|d| *ε)+γ)+c := by
  have herr : d*(y-b) ≤ |d| *ε := by
    apply (le_abs_self _).trans
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left hy (abs_nonneg _)
  rw [show σ*a*x + σ*d*y - σ*w = σ*(a*x+d*y-w) by ring]
  apply add_le_add_left
  apply mul_le_mul_of_nonneg_left _ hσ
  rw [← max_add_add_right]
  rcases hb with rfl | rfl
  · apply le_max_of_le_right
    have hac : a*x ≤ |a| *L := by
      apply (le_abs_self _).trans
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hl rfl) (abs_nonneg _)
    linarith only [hw, sq_nonneg x, hac, herr]
  · apply le_max_of_le_left
    linarith only [hw, sq_nonneg (x-a/2), herr]

/-! ## Rotated-cone rows -/

def gap (a h x t z : ℝ) := √(4*a*x^2+(h*t-z)^2) - (h*t+z)

theorem norm_iff (ht : 0 ≤ t) (hz : 0 ≤ z) (hh : 0 ≤ h) :
    gap a h x t z ≤ 0 ↔ a*x^2 ≤ h*t*z := by
  rw [gap, sub_nonpos, Real.sqrt_le_iff, and_iff_right (add_nonneg (mul_nonneg hh ht) hz)]
  constructor <;> intro hyp <;> linarith only [hyp]

private theorem gap_eq (ha : 0 ≤ a) (h x t z : ℝ) :
    gap a h x t z = √((2*√a*x)^2+(0:ℝ)^2+(h*t-z)^2) - (h*t+z) := by
  rw [gap, mul_pow, mul_pow, Real.sq_sqrt ha]
  ring_nf

/-- Convexity of the actual gap used by the norm oracle, including the apex. -/
theorem gap_convex (ha : 0 ≤ a) {α β : ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (h x t z x' t' z' : ℝ) :
    gap a h (α*x+β*x') (α*t+β*t') (α*z+β*z') ≤
      α*gap a h x t z + β*gap a h x' t' z' := by
  simp only [gap_eq ha]
  obtain ⟨hd, he, _⟩ := PolarPairs.best_direction
    (2*√a*(α*x+β*x')) 0 (h*(α*t+β*t')-(α*z+β*z'))
  have hu := (PolarPairs.best_direction (2*√a*x) 0 (h*t-z)).2.2 _ _ _ hd
  have hv := (PolarPairs.best_direction (2*√a*x') 0 (h*t'-z')).2.2 _ _ _ hd
  rw [← he]
  linear_combination α * hu + β * hv

/-- Shifting both cone factors pays the residual, without bounding the carrier. -/
theorem shift {n m η κ g : ℝ} (hh : 0 < h) (hn : 0 ≤ n) (ht : -n ≤ t)
    (hy : -m ≤ y) (hb : y ≤ b+η)
    (hr : a*x^2 - h*t*y ≤ g+κ*(t+n)) :
    a*x^2 ≤ h*(t+n)*(b+η+κ/h) + (g+h*n*m) := by
  have hk : h*(t+n)*(κ/h) = (t+n)*κ := by field_simp
  have hT : 0 ≤ t+n := by linarith
  rw [mul_add, hk]
  linear_combination hr + h*(t+n)*hb + h*n*hy

theorem gap_paid {G : ℝ} (hh : 0 ≤ h) (ht : 0 ≤ t) (hz : 0 ≤ z)
    (hG : 0 ≤ G) (hr : a*x^2 ≤ h*t*z + G) :
    gap a h x t z ≤ 2*√G := by
  rw [gap, sub_le_iff_le_add, Real.sqrt_le_iff]
  refine ⟨by positivity, ?_⟩
  linarith only [hr, Real.sq_sqrt hG,
    mul_nonneg (Real.sqrt_nonneg G) (add_nonneg (mul_nonneg hh ht) hz)]

/-- An inexact proposal is valid whenever its stored dual norm passes. -/
theorem cone_support {p s δ : ℝ} (ha : 0 < a) (hd : p^2/(4*a)+s^2 ≤ 1)
    (hr : gap a h x t z ≤ δ) :
    p*x + h*(s-1)*t + (-s-1)*z ≤ δ := by
  have hn : (2*√a)^2 = 4*a := by rw [mul_pow, Real.sq_sqrt ha.le]; ring
  have hdir : PolarPairs.UnitBall (p/(2*√a)) 0 s := by
    simpa [PolarPairs.UnitBall, div_pow, hn] using hd
  have hrow := (PolarPairs.best_direction (2*√a*x) 0 (h*t-z)).2.2 _ _ _ hdir
  rw [← mul_assoc, div_mul_cancel₀ _ (by positivity)] at hrow
  rw [gap_eq ha.le] at hr
  linarith only [hrow, hr]

theorem linked_support {L D G : ℝ} (hb : b = 0 ∨ b = 1) (ha : 0 ≤ a)
    (hD : 0 ≤ D) (ht : 0 ≤ t) (hoff : b = 0 → |x| ≤ L)
    (hon : b = 1 → a*x^2 ≤ D*t+G) (r : ℝ) :
    2*a*r*x + (-a*r^2-G+2*a*|r| *L)*b - D*t ≤ 2*a*|r| *L := by
  rcases hb with rfl | rfl
  · have hx : r*x ≤ |r| *L := by
      apply (le_abs_self _).trans
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hoff rfl) (abs_nonneg _)
    linarith only [mul_nonneg hD ht, mul_le_mul_of_nonneg_left hx ha]
  · linarith only [hon rfl, mul_nonneg ha (sq_nonneg (x-r))]

theorem round_support {p s s' d d' δ δ' : ℝ}
    (ht : 0 ≤ t) (hz : 0 ≤ z) (hs : s' ≤ s) (hd : d' ≤ d) (hδ : δ ≤ δ')
    (hr : p*x + s*t + d*z ≤ δ) : p*x + s'*t + d'*z ≤ δ' := by
  linarith only [mul_le_mul_of_nonneg_right hs ht, mul_le_mul_of_nonneg_right hd hz, hr, hδ]

/-! ## Passing from accepted rows to finite allowances -/

/-- The acceptance envelope is the maximum of three tests. The residual
of the exact affine row pays an additional evaluation error. The same
argument applied to the negative row gives the other side of equality. -/
theorem demand {d v native ρ e S m₀ m₁ γ B E : ℝ}
    (hg : 0 ≤ γ) (hB : 0 ≤ B)
    (hacc : native ≤ ρ ∨ native ≤ e*(1+γ)*S ∨ native ≤ m₀+m₁*(1+γ)*B)
    (herr : |d-v-native| ≤ γ*(|d|+B)+E) :
    d - (max ρ (max (e*(1+γ)*S) (m₀+m₁*(1+γ)*B)) + 4*γ*(1+|d|+B)+E) ≤ v := by
  have h : native ≤ max ρ (max (e*(1+γ)*S) (m₀+m₁*(1+γ)*B)) := by
    simpa only [le_max_iff] using hacc
  linarith only [h, (le_abs_self _).trans herr, hg,
    mul_nonneg hg (add_nonneg (abs_nonneg d) hB)]

/-- Recover a cap even when the original box has no finite upper side.
`W` bounds the absolute non-flow term. The two inequalities correspond
to the absolute and scaled acceptance tests, after evaluation error. -/
theorem link_cap {α W γ E ρ H l : ℝ} (hα : 0 < α)
    (hγ : γ < 1) (hd : 0 < 1-γ-l*(1+γ)) (hn : 0 ≤ (1+γ)*W+E+ρ)
    (hr : 0 ≤ x →
      α*x ≤ W+γ*(α*x+W)+E+ρ ∨ α*x ≤ W+γ*(α*x+W)+E+H+l*(1+γ)*(α*x)) :
    x ≤ max (((1+γ)*W+E+ρ)/(1-γ)) (((1+γ)*W+E+H)/(1-γ-l*(1+γ))) / α := by
  rw [le_div_iff₀ hα, mul_comm x α]
  rcases le_total x 0 with hx | hx
  · exact le_max_of_le_left ((mul_nonpos_of_nonneg_of_nonpos hα.le hx).trans
      (div_nonneg hn (by linarith)))
  rcases hr hx with h' | h'
  · apply le_max_of_le_left
    apply absorb hγ
    linarith only [h']
  · apply le_max_of_le_right
    apply (le_div_iff₀ hd).mpr
    linarith only [h']

theorem unit_link {β v γ E ρ : ℝ} (hg : γ < 1) (hβ : 0 ≤ β)
    (hy : y ≤ v) (hn : 0 ≤ β*(1+γ)*v+ρ+γ+E)
    (hr : 0 ≤ x → x-β*y ≤ ρ+γ*(1+x+β*v)+E) :
    x ≤ (β*(1+γ)*v+ρ+γ+E)/(1-γ) := by
  rcases le_total x 0 with hx | hx
  · exact hx.trans (div_nonneg hn (by linarith))
  apply absorb hg
  linarith only [hr hx, mul_le_mul_of_nonneg_left hy hβ]

/-- The Jacobian scale and evaluation sum on the violated side of the
cone row. No upper bound on the magnitude of `q = h*t*y` is needed. -/
theorem cone_scales {p B : ℝ} (hp : 0 ≤ p) (hB : p ≤ B) (hr : 0 < p-q) :
    p+|q| ≤ 2*B+(p-q) ∧ max (max 1 (2*p)) |q| ≤ max 1 (2*B)+(p-q) := by
  have hq : |q| ≤ B+(p-q) :=
    abs_le.mpr ⟨by linarith, by linarith⟩
  have h₁ := le_max_left (1:ℝ) (2*B)
  have h₂ := le_max_right (1:ℝ) (2*B)
  exact ⟨by linarith, max_le (max_le (by linarith) (by linarith)) (by linarith)⟩

/-- When the two tests have different slopes, divide each constant by
its own denominator. The coefficient of the unbounded part may be
charged at the smaller denominator in both cases. -/
theorem cone_residual {n B γ ε E ρ r : ℝ}
    (ht : -n ≤ t) (he : 0 ≤ ε) (hE : 0 ≤ E) (hγ : 0 ≤ γ) (hB : 0 ≤ B)
    (hn : 0 ≤ n) (hρ : 0 ≤ ρ) (hd : 0 < 1-γ-ε*(1+γ))
    (hr : 0 < r → r ≤ ρ+γ*(2*B+r)+E*(1+|t|) ∨
      r ≤ ε*((1+γ)*(max 1 (2*B)+r)+E*(1+|t|))+γ*(2*B+r)+E*(1+|t|)) :
    let d := 1-γ-ε*(1+γ)
    let E' := (1+ε)*E
    r ≤ max ((ρ+2*γ*B+E'*(1+n))/(1-γ))
      ((ε*(1+γ)*max 1 (2*B)+2*γ*B+E'*(1+n))/d) + E'/d*(t+n) := by
  intro d E'
  have hT : 0 ≤ t+n := by linarith
  have hl : |t| ≤ t+n+n := abs_le.mpr ⟨by linarith, by linarith⟩
  have hd' : d ≤ 1-γ := sub_le_self _ (by positivity)
  have hg := hd.trans_le hd'
  have hE' : 0 ≤ E' := by unfold E'; positivity
  have hE₁ : E*(1+|t|) ≤ E'*(1+(t+n)+n) := by
    apply mul_le_mul _ (by linarith) (by positivity) hE'
    unfold E'
    linarith only [mul_nonneg he hE]
  rw [← max_add_add_right]
  rcases le_or_gt r 0 with hr' | hr'
  · apply le_max_of_le_left
    exact hr'.trans (add_nonneg (div_nonneg (by positivity) hg.le)
      (mul_nonneg (div_nonneg hE' hd.le) hT))
  rcases hr hr' with hr₁ | hr₂
  · apply le_max_of_le_left
    apply le_trans _ (add_le_add_right
      (mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_left hE' hd hd') hT) _)
    rw [div_mul_eq_mul_div, ← add_div, le_div_iff₀ hg]
    linarith only [hr₁,hE₁]
  · apply le_max_of_le_right
    rw [div_mul_eq_mul_div, ← add_div, le_div_iff₀ hd]
    have hh := mul_le_mul_of_nonneg_left (show 1+|t| ≤ 1+(t+n)+n by linarith) hE'
    unfold E' at hh ⊢
    linarith only [hr₂,hh]

/-- A slope reduction handles an unbounded nonnegative-cost carrier.
The constant pays for its possible negative part. -/
theorem carrier_slope {n γ E : ℝ} (hn : 0 ≤ n) (ht : -n ≤ t) (hγ : 0 ≤ γ) (hc : 0 ≤ c)
    (hE : 0 ≤ E) :
    ((1-γ)*c-E)*t - 2*n*(γ*c+E) ≤ c*t-(γ*c+E)*|t| := by
  have hl : |t| ≤ t+2*n := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith only [mul_le_mul_of_nonneg_left hl (show 0 ≤ γ*c+E by positivity)]

theorem selector_band {l v η : ℝ} (hy : y ∈ Set.Icc l v) (hb : |y-b| ≤ η) :
    y ∈ Set.Icc (max l (b-η)) (min v (b+η)) := by
  rw [abs_le] at hb
  exact ⟨max_le hy.1 (by linarith), le_min hy.2 (by linarith)⟩

theorem cost_factor {n l v : ℝ} (hn : 0 ≤ n) (ht : -n ≤ t) (hy : y ∈ Set.Icc l v) :
    t*y ≤ (t+n)*v - n*l := by
  linarith only [mul_le_mul_of_nonneg_left hy.2 (show 0 ≤ t+n by linarith),
    mul_le_mul_of_nonneg_left hy.1 hn]

theorem state_cost {n l v k g : ℝ} (hk : 0 < k) (hc : 0 ≤ c) (hv : 0 < v)
    (hn : 0 ≤ n) (ht : -n ≤ t) (hy : y ∈ Set.Icc l v) (hr : h*x^2-k*t*y ≤ g) :
    c*max 0 ((h*x^2-g+k*n*l)/(k*v)) - c*n ≤ c*t := by
  rw [sub_le_iff_le_add, ← mul_add]
  apply mul_le_mul_of_nonneg_left _ hc
  apply max_le (by linarith) ((div_le_iff₀ (mul_pos hk hv)).mpr _)
  linarith only [hr, mul_le_mul_of_nonneg_left (cost_factor hn ht hy) hk.le]

theorem state_zero {n k g : ℝ} (hc : 0 ≤ c)
    (ht : -n ≤ t) (hy : y = 0) (hr : h*x^2-k*t*y ≤ g) :
    h*x^2 ≤ g ∧ -(c*n) ≤ c*t := by
  subst y
  exact ⟨by simpa using hr, by simpa using mul_le_mul_of_nonneg_left ht hc⟩


/-- Solve the unbounded-carrier residual inequality with the scaled and
absolute allowances combined. The factor `Y` must be rounded up. -/
theorem widened_cone {n l v k γ ρ E : ℝ} (hk : 0 < k)
    (hn : 0 ≤ n) (ht : -n ≤ t) (hy : y ∈ Set.Icc l v) (hv : 0 ≤ v)
    (hg : 0 ≤ γ) (hE : 0 ≤ E)
    (hr : h*x^2-k*t*y ≤ ρ+γ*(1+2*h*x^2+k*|t| *v)+E*(1+|t|)) :
    (1-2*γ)*h*x^2 ≤ k*((1+γ)*v+E/k)*(t+n) + ρ+γ+E+n*(γ*k*v+E-k*l) := by
  have ht' : |t| ≤ t+2*n := abs_le.mpr ⟨by linarith, by linarith⟩
  rw [mul_add k, mul_div_cancel₀ _ hk.ne']
  linear_combination hr + k * (cost_factor hn ht hy) + (γ*k*v+E) * ht'

theorem clipped_cost {n Y G k H : ℝ} (hH : 0 < H) (hk : 0 < k) (hY : 0 < Y)
    (hc : 0 ≤ c) (ht : -n ≤ t) (hr : H*x^2 ≤ k*Y*(t+n)+H*G) :
    c*H/k * max 0 ((x^2-G)/Y) - c*n ≤ c*t := by
  rw [sub_le_iff_le_add, ← mul_add, mul_div_assoc, mul_assoc]
  apply mul_le_mul_of_nonneg_left _ hc
  rw [div_mul_eq_mul_div, div_le_iff₀ hk, mul_comm, ← le_div_iff₀ hH]
  apply max_le (div_nonneg (mul_nonneg (by linarith) hk.le) hH.le)
  rw [div_le_div_iff₀ hY hH]
  linarith only [hr]

/-! ## A finite test for the clipped quadratics

Direct square costs have `G = c = 0`. For a shifted cone cost,
absorb its positive divisor into `q`. `G` may have either sign. -/

def clipped (q G c x : ℝ) := q * max 0 (x^2-G) - c

/-- The clipped costs meet the per-unit hypotheses of
`AllocationProjection.Block.complete_bank`, for masses `1-b` and `b`. -/
theorem clipped_regular (hq : 0 ≤ q) (G c l u : ℝ) :
    ContinuousOn (clipped q G c) (Set.Icc l u) ∧
    ConvexOn ℝ (Set.Icc l u) (clipped q G c) := by
  constructor
  · unfold clipped
    fun_prop
  have hs : ConvexOn ℝ (Set.Icc l u) (fun x : ℝ => x^2) :=
    (Even.convexOn_pow (𝕜 := ℝ) even_two).subset (Set.subset_univ _) (convex_Icc _ _)
  have hm := (convexOn_const 0 hs.1).sup (hs.add_const (-G))
  exact (hm.smul hq).add_const (-c)

theorem direct (q x : ℝ) : clipped q 0 0 x = q*x^2 := by
  simp [clipped, max_eq_right (sq_nonneg x)]

/-- Outward rounding the two factors preserves validity even when the
cutoff `G` of the flat interval is negative. -/
theorem rounded_clipped {n Y Y' G G' k H : ℝ} (hH : 0 < H) (hk : 0 < k)
    (hY : 0 < Y') (hc : 0 ≤ c) (ht : -n ≤ t) (hr : H*x^2 ≤ k*Y*(t+n)+H*G)
    (h₁ : Y ≤ Y') (h₂ : G ≤ G') : clipped (c*H/(k*Y')) G' (c*n) x ≤ c*t := by
  have hr' : H*x^2 ≤ k*Y'*(t+n)+H*G' := by
    apply hr.trans
    exact add_le_add (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h₁ hk.le)
      (by linarith)) (mul_le_mul_of_nonneg_left h₂ hH.le)
  have h := clipped_cost hH hk hY hc ht hr'
  have he := max_div_div_right hY.le 0 (x^2-G')
  rw [zero_div] at he
  rw [he, div_mul_div_comm] at h
  rw [clipped, div_mul_eq_mul_div]
  exact h

private theorem piece {l u p H : ℝ} {g : ℝ → ℝ} (P : Quadratic ℝ)
    (he : ∀ x ∈ Set.Icc l u, P.eval x = g x - p*x)
    (hl : p*l-g l ≤ H) (hu : p*u-g u ≤ H)
    (hv : 0 < P.a → P.vertex ∈ Set.Icc l u → p*P.vertex-g P.vertex ≤ H)
    (hx : x ∈ Set.Icc l u) : p*x-g x ≤ H := by
  have h := hx.1.trans hx.2
  have hb : ∀ y ∈ Set.Icc l u, -H ≤ P.eval y := by
    apply (P.lower_Icc_iff h _).mpr
    refine ⟨?_, ?_, fun ha h' => ?_⟩
    · rw [he _ ⟨le_rfl,h⟩]
      linarith
    · rw [he _ ⟨h,le_rfl⟩]
      linarith
    · rw [he _ h']
      linarith only [hv ha h']
  have h' := hb x hx
  rw [he _ hx] at h'
  linarith only [h']

def Candidate (l u p q G y : ℝ) :=
  y = l ∨ y = u ∨ y = -√G ∨ y = √G ∨ y = p/(2*q)

/-- No stationarity assumption on the proposed price. It suffices to
check at most five arguments that lie in the widened flow interval. -/
theorem clipped_conjugate {l u p H G : ℝ} (hx : x ∈ Set.Icc l u)
    (hcert : ∀ y ∈ Set.Icc l u,
      Candidate l u p q G y → p*y-clipped q G c y ≤ H) :
    p*x-clipped q G c x ≤ H := by
  unfold Candidate at hcert
  have hquad (s t : ℝ) (hl : l ≤ s) (hu : t ≤ u)
      (hs : s = l ∨ s = √G) (ht : t = u ∨ t = -√G)
      (ha : ∀ y ∈ Set.Icc s t, G ≤ y^2) (h : x ∈ Set.Icc s t) :
      p*x-clipped q G c x ≤ H := by
    have hst := h.1.trans h.2
    apply piece (g := clipped q G c) (p := p) (H := H)
      ⟨q,-p,-q*G-c⟩ _ _ _ _ h
    · intro y hy
      rw [Quadratic.eval, clipped, max_eq_right (sub_nonneg.mpr (ha y hy))]
      ring
    · exact hcert _ ⟨hl,hst.trans hu⟩ (by tauto)
    · exact hcert _ ⟨hl.trans hst,hu⟩ (by tauto)
    · intro _ hv
      apply hcert _ ⟨hl.trans hv.1,hv.2.trans hu⟩
      simp [Quadratic.vertex]
  rcases le_or_gt G 0 with hn | hn
  · exact hquad _ _ le_rfl le_rfl (.inl rfl) (.inl rfl)
      (fun y _ => hn.trans (sq_nonneg y)) hx
  have hr := Real.sq_sqrt hn.le
  have h0 := Real.sqrt_nonneg G
  rcases le_or_gt x (-√G) with hl | hl
  · exact hquad l (min u (-√G)) le_rfl (min_le_left _ _) (.inl rfl) (min_choice _ _)
      (fun y hy => by nlinarith only [hr,h0,hy.2.trans (min_le_right _ _)])
      ⟨hx.1,le_min hx.2 hl⟩
  rcases le_or_gt (√G) x with hu | hu
  · exact hquad (max l (√G)) u (le_max_left _ _) le_rfl (max_choice _ _) (.inl rfl)
      (fun y hy => by nlinarith only [hr,h0,(le_max_right _ _).trans hy.1])
      ⟨max_le hx.1 hu,hx.2⟩
  have h : x ∈ Set.Icc (max l (-√G)) (min u (√G)) :=
    ⟨max_le hx.1 hl.le, le_min hx.2 hu.le⟩
  apply piece (g := clipped q G c) (p := p) (H := H)
    ⟨0,-p,-c⟩ _ _ _ _ h
  · intro y hy
    have hy' := (le_max_right _ _).trans hy.1
    have hy'' := hy.2.trans (min_le_right _ _)
    have hsq : y^2-G ≤ 0 := by nlinarith only [hr,hy',hy'']
    rw [Quadratic.eval, clipped, max_eq_left hsq]
    ring
  · apply hcert _ ⟨le_max_left _ _,h.1.trans hx.2⟩
    rcases max_choice l (-√G) with e | e <;> simp [e]
  · apply hcert _ ⟨hx.1.trans h.2,min_le_left _ _⟩
    rcases min_choice u (√G) with e | e <;> simp [e]
  · exact fun h' => (lt_irrefl _ h').elim


/-! ## State cuts, shared openings and publication -/

variable {I J E : Type*} [Fintype I] [Fintype J]

/-- Affine interpolation at the two labels. -/
def pick (d₀ d₁ b : ℝ) : ℝ := d₀ + (d₁-d₀)*b

@[simp] theorem pick_zero (d₀ d₁ : ℝ) : pick d₀ d₁ 0 = d₀ := by simp [pick]
@[simp] theorem pick_one (d₀ d₁ : ℝ) : pick d₀ d₁ 1 = d₁ := by simp [pick]

theorem fee (f l v y : ℝ) (hy : y ∈ Set.Icc l v) :
    min (f*l) (f*v) ≤ f*y := by
  rcases le_total 0 f with hp | hn
  · exact min_le_of_left_le (mul_le_mul_of_nonneg_left hy.1 hp)
  · exact min_le_of_right_le (mul_le_mul_of_nonpos_left hy.2 hn)

theorem label_fee {l₀ v₀ l₁ v₁ : ℝ} (f : ℝ) (hb : b = 0 ∨ b = 1)
    (hy : y ∈ Set.Icc (pick l₀ l₁ b) (pick v₀ v₁ b)) :
    pick (min (f*l₀) (f*v₀)) (min (f*l₁) (f*v₁)) b ≤ f*y := by
  rcases hb with rfl | rfl <;> simp only [pick_zero, pick_one] at hy ⊢ <;>
    exact fee f _ _ y hy

/-- Move an upper conjugate certificate through a lower state cost. -/
theorem arc_bound {l v H cost : ℝ} {g : ℝ → ℝ}
    (hx : x ∈ Set.Icc l v) (hcost : g x ≤ cost)
    (hH : ∀ y ∈ Set.Icc l v, r*y-g y ≤ H) :
    r*x-cost ≤ H := (sub_le_sub_left hcost _).trans (hH x hx)

/-- Each customer gets its own nonnegative price. `cost` may be negative
on closed arcs because the source carrier can be slightly negative. -/
theorem state_cut {s : Finset E} {a x H cost : E → ℝ} {p d : ℝ}
    (hp : 0 ≤ p) (hd : d ≤ ∑ e ∈ s, a e * x e)
    (hH : ∀ e ∈ s, p*a e*x e - cost e ≤ H e) :
    p*d - ∑ e ∈ s, H e ≤ ∑ e ∈ s, cost e := by
  apply le_trans (sub_le_sub_left (sum_le_sum hH) _)
  rw [sum_sub_distrib]
  have h := mul_le_mul_of_nonneg_left hd hp
  rw [mul_sum] at h
  simp only [mul_assoc]
  linarith only [h]

/-- A cover is useful only after testing the capacities at the widened
closed state. One deficient customer suffices. -/
theorem cover {s : Finset E} {a x U : E → ℝ} {d : ℝ} {b : I → ℝ} (owner : E → I)
    (hb : ∀ i, b i = 0 ∨ b i = 1)
    (ha : ∀ e ∈ s, 0 ≤ a e) (hu : ∀ e ∈ s, b (owner e) = 0 → x e ≤ U e)
    (hd : d ≤ ∑ e ∈ s, a e * x e) (hdef : ∑ e ∈ s, a e * U e < d) :
    ∃ i, b i = 1 := by
  by_contra! hn
  apply hdef.not_ge
  exact hd.trans (sum_le_sum fun e he => mul_le_mul_of_nonneg_left
    (hu e he ((hb _).resolve_right (hn _))) (ha e he))

/-- Rounding or weakening an upper conjugate can only lower the
corresponding price cut. Statewise upper enclosures are sufficient. -/
theorem selected_upper {A A₀ A₁ B₀ B₁ : ℝ} (hb : b = 0 ∨ b = 1)
    (h₀ : A₀ ≤ B₀) (h₁ : A₁ ≤ B₁) (h : A ≤ pick A₀ A₁ b) :
    A ≤ pick B₀ B₁ b := by
  apply h.trans
  rcases hb with rfl | rfl <;> simp [h₀,h₁]

/-- A cut for a customer may have many arcs controlled by one opening. -/
def charge (s : Finset E) (owner : E → I) (H₀ H₁ : E → ℝ) (i : I) :=
  ∑ e ∈ s, if owner e = i then H₁ e-H₀ e else 0

theorem collect (s : Finset E) (owner : E → I) (H₀ H₁ : E → ℝ) (b : I → ℝ) :
    (∑ e ∈ s, pick (H₀ e) (H₁ e) (b (owner e))) =
      (∑ e ∈ s, H₀ e) + ∑ i, charge s owner H₀ H₁ i * b i := by
  simp only [pick, sum_add_distrib, charge, sum_mul]
  rw [sum_comm (f := fun i e => (if owner e = i then H₁ e-H₀ e else 0) * b i)]
  simp [ite_mul]

/-- Constant after substituting the selector bands and the closed-state
conjugates. `c` includes the downward objective error payment. -/
def intercept (s : J → Finset E) (c : ℝ) (φ₀ : I → ℝ) (p d : J → ℝ) (H₀ : E → ℝ) :=
  c + (∑ i, φ₀ i) + ∑ j, (p j * d j - ∑ e ∈ s j, H₀ e)

def slope (s : J → Finset E) (owner : E → I) (φ₀ φ₁ : I → ℝ) (H₀ H₁ : E → ℝ) (i : I) :=
  φ₁ i - φ₀ i - ∑ j, charge (s j) owner H₀ H₁ i

theorem minorant {s : J → Finset E} {owner : E → I}
    {φ₀ φ₁ f y b : I → ℝ} {p d : J → ℝ} {H₀ H₁ a x cost : E → ℝ} {c F : ℝ}
    (hf : ∀ i, pick (φ₀ i) (φ₁ i) (b i) ≤ f i * y i)
    (hp : ∀ j, 0 ≤ p j) (hd : ∀ j, d j ≤ ∑ e ∈ s j, a e * x e)
    (hH : ∀ j, ∀ e ∈ s j, p j * a e * x e - cost e ≤ pick (H₀ e) (H₁ e) (b (owner e)))
    (hobj : c + (∑ i, f i * y i) + (∑ j, ∑ e ∈ s j, cost e) ≤ F) :
    intercept s c φ₀ p d H₀ + (∑ i, slope s owner φ₀ φ₁ H₀ H₁ i * b i) ≤ F := by
  have h₁ := sum_le_sum (s := univ) (fun i _ => hf i)
  have h₂ := sum_le_sum (s := univ) (fun j _ =>
    state_cut (H := fun e => pick (H₀ e) (H₁ e) (b (owner e))) (hp j) (hd j) (hH j))
  simp only [pick, sum_add_distrib, sub_mul, sum_sub_distrib] at h₁
  simp only [collect, sum_add_distrib, sum_sub_distrib] at h₂
  unfold intercept slope
  simp only [sub_mul, sum_mul, sum_sub_distrib]
  rw [sum_comm (f := fun i j => charge (s j) owner H₀ H₁ i * b i)]
  linarith only [h₁, h₂, hobj]

/-- Valid for every completed price round, hence also for the maximum
of completed bounds on interruption. -/
theorem root {K F : ℝ} {r b : I → ℝ} (hb : ∀ i, b i = 0 ∨ b i = 1)
    (hl : K + (∑ i, r i * b i) ≤ F) : K + (∑ i, min 0 (r i)) ≤ F := by
  apply le_trans _ hl
  apply add_le_add_right
  refine sum_le_sum fun i _ => ?_
  rcases hb i with h' | h' <;> simp [h']

theorem covered_root {K F m : ℝ} {r b : I → ℝ} (hb : ∀ i, b i = 0 ∨ b i = 1)
    (hl : K + (∑ i, r i * b i) ≤ F) (hc : ∃ i, b i = 1)
    (hr : ∀ i, 0 ≤ r i) (hm : ∀ i, m ≤ r i) : K + m ≤ F := by
  obtain ⟨i, hi⟩ := hc
  apply le_trans _ hl
  apply add_le_add_right
  apply le_trans _ (single_le_sum (f := fun j => r j * b j) _ (mem_univ i))
  · simpa [hi] using hm i
  exact fun j _ => mul_nonneg (hr j) (by rcases hb j with e | e <;> simp [e])

/-- From the accepted source bands to a bound independent of the accepted
point. `l, u, q, G, k` are the interval and clipped costs for the state
of each arc at this point. Tests performed for both labels in advance
therefore suffice. `d` is the paid lower demand. -/
theorem paid_root {s : J → Finset E} {owner : E → I}
    {l₀ v₀ l₁ v₁ f y b : I → ℝ} {p d : J → ℝ}
    {H₀ H₁ a x cost l u q G k : E → ℝ} {c F : ℝ}
    (hb : ∀ i, b i = 0 ∨ b i = 1)
    (hy : ∀ i, y i ∈ Set.Icc (pick (l₀ i) (l₁ i) (b i)) (pick (v₀ i) (v₁ i) (b i)))
    (hp : ∀ j, 0 ≤ p j) (hd : ∀ j, d j ≤ ∑ e ∈ s j, a e * x e)
    (hx : ∀ e, x e ∈ Set.Icc (l e) (u e))
    (hc : ∀ e, clipped (q e) (G e) (k e) (x e) ≤ cost e)
    (htest : ∀ j, ∀ e ∈ s j, ∀ v ∈ Set.Icc (l e) (u e),
      Candidate (l e) (u e) (p j * a e) (q e) (G e) v →
      p j * a e * v - clipped (q e) (G e) (k e) v ≤ pick (H₀ e) (H₁ e) (b (owner e)))
    (hobj : c + (∑ i, f i * y i) + (∑ j, ∑ e ∈ s j, cost e) ≤ F) :
    let φ₀ := fun i => min (f i * l₀ i) (f i * v₀ i)
    let φ₁ := fun i => min (f i * l₁ i) (f i * v₁ i)
    intercept s c φ₀ p d H₀ + (∑ i, min 0 (slope s owner φ₀ φ₁ H₀ H₁ i)) ≤ F := by
  intro φ₀ φ₁
  apply root hb
  apply minorant (fun i => label_fee (f i) (hb i) (hy i)) hp hd _ hobj
  intro j e he
  exact arc_bound (hx e) (hc e) (fun _ hv => clipped_conjugate hv (htest j e he))

end Minlp.AllocationProjection.Paid
