module

public import Minlp.ChordalShor
public import Minlp.Quadratic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

@[expose] public section

/-!
# Shor lower bounds and infeasibility certificates

The model uses residuals with the right side already subtracted. Network
variables can have any domain. Each row carries its own tolerance, which
can be zero. The same trace argument applies to lifted clique matrices
and to the rank-one images of polar and rectangular points.
-/

noncomputable section
namespace Minlp.ChordalShor

open Matrix Finset
open scoped ComplexOrder Classical

variable {ι κ ρ X J : Type*}

/-- Lower endpoint of the image of an interval under squaring. -/
def squareLo (l h : ℝ) : ℝ := if l ≤ 0 ∧ 0 ≤ h then 0 else min (l^2) (h^2)

theorem square_range {l h x : ℝ} (hl : l ≤ x) (hu : x ≤ h) :
    squareLo l h ≤ x^2 ∧ x^2 ≤ max (l^2) (h^2) := by
  constructor
  · unfold squareLo
    split
    · exact sq_nonneg _
    · rename_i hcase
      by_cases hneg : h < 0
      · exact (min_le_right _ _).trans (by nlinarith)
      · have hp : 0 < l := lt_of_not_ge (fun hle => hcase ⟨hle, le_of_not_gt hneg⟩)
        exact (min_le_left _ _).trans (by nlinarith)
  · rcases le_total x 0 with hn|hn
    · exact le_max_of_le_left (by nlinarith)
    · exact le_max_of_le_right (by nlinarith)

def rectangular (v θ : ι → ℝ) (k : ι) : ℂ :=
  ⟨v k * Real.cos (θ k), v k * Real.sin (θ k)⟩

def polar (v θ : ι → ℝ) : Mat ι :=
  Matrix.of fun i j => ⟨v i * v j * Real.cos (θ i - θ j), v i * v j * Real.sin (θ i - θ j)⟩

/-- The image holds for signed magnitudes and permits repeated angles. -/
theorem polar_image (v θ : ι → ℝ) :
    polar v θ = vecMulVec (rectangular v θ) (star (rectangular v θ)) := by
  ext i j
  apply Complex.ext <;>
    simp [polar, vecMulVec_apply, rectangular, Real.sin_sub, Real.cos_sub] <;> ring

theorem polar_signed (v θ : ι → ℝ) (i j : ι) {s : ℝ} (hs : s = -1 ∨ s = 1) :
    v i * v j * Real.cos (s * (θ i - θ j)) = (polar v θ i j).re ∧
    v i * v j * Real.sin (s * (θ i - θ j)) = s * (polar v θ i j).im := by
  rcases hs with rfl|rfl
  · simp only [polar, Matrix.of_apply, neg_one_mul, Real.sin_neg, Real.cos_neg, mul_neg, and_self]
  · simp [polar]

theorem polar_lift (C : κ → Set ι) (v θ l h : ι → ℝ) [Finite ι]
    (hv : ∀ i, v i ∈ Set.Icc (l i) (h i)) :
    LocalPSD C (polar v θ) ∧
      ∀ i, (polar v θ i i).re ∈ Set.Icc (squareLo (l i) (h i)) (max (l i ^ 2) (h i ^ 2)) := by
  constructor
  · rw [polar_image]
    exact local_of_psd _ (posSemidef_vecMulVec_self_star _)
  · intro i
    simpa [polar, pow_two] using square_range (hv i).1 (hv i).2

/-- Network contributions exclude the phasor term. -/
structure Model (ι ρ X : Type*) where
  obj : X → ℝ
  network : ρ → X → ℝ
  matrix : ρ → Mat ι
  equality : ρ → Prop
  domain : Set X
  lo : ι → ℝ
  hi : ι → ℝ

namespace Model
variable (M : Model ι ρ X)

def Signs (m : ρ → ℝ) : Prop := ∀ r, ¬M.equality r → 0 ≤ m r

variable [Fintype ι]

def residual (p : X) (W : Mat ι) (r : ρ) := M.network r p + pair (M.matrix r) W

/-- Network and norm boxes can already include all acceptance allowances. -/
def Accepted (ε : ρ → ℝ) (p : X) (W : Mat ι) : Prop :=
  p ∈ M.domain ∧ (∀ i, (W i i).re ∈ Set.Icc (M.lo i) (M.hi i)) ∧
  ∀ r, if M.equality r then |M.residual p W r| ≤ ε r else M.residual p W r ≤ ε r

theorem weighted {ε m : ρ → ℝ} {p : X} {W : Mat ι} (hs : M.Signs m)
    (hp : M.Accepted ε p W) (r : ρ) : m r * M.residual p W r ≤ |m r| * ε r := by
  have h := hp.2.2 r
  split at h
  · exact (le_abs_self _).trans (by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left h (abs_nonneg _))
  · rename_i he
    rw [abs_of_nonneg (hs r he)]
    exact mul_le_mul_of_nonneg_left h (hs r he)

variable [Fintype ρ]

def H (m : ρ → ℝ) : Mat ι := ∑ r, (m r : ℂ) • M.matrix r

def F (m : ρ → ℝ) (p : X) := M.obj p + ∑ r, m r * M.network r p

theorem lagrangian (m : ρ → ℝ) (p : X) (W : Mat ι) :
    M.F m p + pair (M.H m) W = M.obj p + ∑ r, m r * M.residual p W r := by
  simp only [H, F, residual, pair, Matrix.sum_mul, Matrix.smul_mul, trace_sum,
    trace_smul, smul_eq_mul, Complex.re_sum, Complex.mul_re, Complex.ofReal_re,
    Complex.ofReal_im, zero_mul, sub_zero, mul_add, sum_add_distrib, add_assoc]

def omega (δ : ι → ℝ) := ∑ i, min (δ i * M.lo i) (δ i * M.hi i)

def payment (m ε : ρ → ℝ) := ∑ r, |m r| * ε r

variable [Fintype κ] {C : κ → Set ι} {p : X} {W : Mat ι} {δ : ι → ℝ}
  {ε m : ρ → ℝ} {φ : ℝ}

theorem acceptance (hs : M.Signs m) (hp : M.Accepted ε p W) (hw : LocalPSD C W)
    (hφ : ∀ q ∈ M.domain, φ ≤ M.F m q) (hc : Split C (M.H m) δ) :
    φ + M.omega δ - payment m ε ≤ M.obj p := by
  have ho : M.omega δ ≤ pair (M.H m) W := by
    refine le_trans (sum_le_sum fun i _ => ?_) (hc.lower hw)
    rcases le_total 0 (δ i) with h|h
    · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_left (hp.2.1 i).1 h)
    · exact (min_le_right _ _).trans (mul_le_mul_of_nonpos_left (hp.2.1 i).2 h)
  have hr : ∑ r, m r * M.residual p W r ≤ payment m ε :=
    sum_le_sum fun r _ => M.weighted hs hp r
  linarith only [hφ p hp.1, ho, hr, M.lagrangian m p W]

theorem checked_bound (hs : M.Signs m) (hp : M.Accepted 0 p W) (hw : LocalPSD C W)
    (hφ : ∀ q ∈ M.domain, φ ≤ M.F m q) (hc : Split C (M.H m) δ) :
    φ + M.omega δ ≤ M.obj p := by
  simpa [payment] using M.acceptance hs hp hw hφ hc

theorem infeasible (hzero : ∀ q, M.obj q = 0) (hs : M.Signs m)
    (hφ : ∀ q ∈ M.domain, φ ≤ M.F m q) (hc : Split C (M.H m) δ)
    (hpos : 0 < φ + M.omega δ - payment m ε) :
    ¬ ∃ q V, M.Accepted ε q V ∧ LocalPSD C V := by
  rintro ⟨q, V, hp, hw⟩
  exact hpos.not_ge ((M.acceptance hs hp hw hφ hc).trans_eq (hzero q))

/-- At zero shift the exact duality gap vanishes precisely when the
network minimum is attained, the PSD term vanishes on the voltage, and
every signed residual is complementary. -/
theorem tight_iff {u : ι → ℂ} (hs : M.Signs m)
    (hp : M.Accepted 0 p (vecMulVec u (star u))) (hh : (M.H m).PosSemidef)
    (hφ : ∀ q ∈ M.domain, φ ≤ M.F m q) :
    M.obj p = φ ↔ M.F m p = φ ∧ M.H m *ᵥ u = 0 ∧
      ∀ r, m r * M.residual p (vecMulVec u (star u)) r = 0 := by
  have hl := M.lagrangian m p (vecMulVec u (star u))
  rw [pair_rank_one] at hl
  have hz (r : ρ) : m r * M.residual p (vecMulVec u (star u)) r ≤ 0 := by
    simpa using M.weighted hs hp r
  have hq := Complex.nonneg_iff.mp (hh.dotProduct_mulVec_nonneg u)
  constructor
  · intro ho
    have hn := sum_nonpos (s := univ) (fun r _ => hz r)
    have hf := hφ p hp.1
    refine ⟨by linarith only [ho, hl, hn, hf, hq.1], ?_, ?_⟩
    · apply hh.dotProduct_mulVec_zero_iff.mp
      exact Complex.ext (by simp only [Complex.zero_re]; linarith only [ho, hl, hn, hf, hq.1])
        hq.2.symm
    · have hsum : ∑ r, m r * M.residual p (vecMulVec u (star u)) r = 0 := by
        linarith only [ho, hl, hn, hf, hq.1]
      exact fun r => (sum_eq_zero_iff_of_nonpos (fun i _ => hz i)).mp hsum r (mem_univ _)
  · rintro ⟨hf, hu, he⟩
    simpa [he, hf, hu] using hl.symm

end Model

/-! ## Separable minimization and cancellation -/

/-- A vertex or a finite active endpoint. For a constant term the last
case permits an arbitrary point on any domain, including an unbounded one. -/
def Site (q : Quadratic ℝ) (D : Set ℝ) (z : ℝ) : Prop :=
  z ∈ D ∧ 0 ≤ q.a ∧
    ((0 < q.a ∧ z = q.vertex) ∨
    ((∀ x ∈ D, z ≤ x) ∧ 0 ≤ 2 * q.a * z + q.b) ∨
    ((∀ x ∈ D, x ≤ z) ∧ 2 * q.a * z + q.b ≤ 0) ∨
    (q.a = 0 ∧ q.b = 0))

theorem Site.minimum {q : Quadratic ℝ} {D : Set ℝ} {z : ℝ}
    (h : Site q D z) {x : ℝ} (hx : x ∈ D) : q.eval z ≤ q.eval x := by
  rcases h with ⟨_, ha, ⟨hp, rfl⟩|⟨hl, hd⟩|⟨hu, hd⟩|⟨hz, hb⟩⟩
  · exact q.fromVertex hp x
  · have h := hl x hx
    exact q.fromLeft h (by linarith only [hd, mul_le_mul_of_nonneg_left h ha])
  · have h := hu x hx
    exact q.fromRight h (by linarith only [hd, mul_le_mul_of_nonneg_left h ha])
  · simp [Quadratic.eval, hz, hb]

theorem clipped_vertex {q : Quadratic ℝ} {l h : ℝ} (ha : 0 < q.a) (hl : l ≤ h) :
    Site q (Set.Icc l h) (Set.projIcc l h hl q.vertex) := by
  refine ⟨Subtype.property _, ha.le, ?_⟩
  rcases le_or_gt q.vertex l with h₁|h₁
  · rw [Set.projIcc_of_le_left hl h₁]
    refine Or.inr (Or.inl ⟨fun x hx => hx.1, ?_⟩)
    change 0 ≤ 2 * q.a * l + q.b
    linarith only [(div_le_iff₀ (mul_pos two_pos ha)).mp h₁]
  rcases le_or_gt h q.vertex with h₂|h₂
  · rw [Set.projIcc_of_right_le hl h₂]
    refine Or.inr (Or.inr (Or.inl ⟨fun x hx => hx.2, ?_⟩))
    change 2 * q.a * h + q.b ≤ 0
    linarith only [(le_div_iff₀ (mul_pos two_pos ha)).mp h₂]
  rw [Set.projIcc_of_mem hl ⟨h₁.le,h₂.le⟩]
  exact Or.inl ⟨ha,rfl⟩

/-- Rounding a minimum downward before summing is safe. The point of
evaluation, as opposed to its rounded value, is an exact minimizer. -/
theorem network_minimum [Fintype J] {D : J → Set ℝ} {q : J → Quadratic ℝ}
    {z m : J → ℝ} {F : (J → ℝ) → ℝ} {b : ℝ}
    (he : ∀ x, F x = b + ∑ j, (q j).eval (x j)) (hs : ∀ j, Site (q j) (D j) (z j))
    (hm : ∀ j, m j ≤ (q j).eval (z j)) :
    (∀ j, z j ∈ D j) ∧ b + ∑ j, m j ≤ F z ∧
      ∀ x, (∀ j, x j ∈ D j) → F z ≤ F x := by
  refine ⟨fun j => (hs j).1, ?_, ?_⟩
  · rw [he]
    exact add_le_add_right (sum_le_sum fun j _ => hm j) _
  · intro x hx
    rw [he, he]
    exact add_le_add_right (sum_le_sum fun j _ => (hs j).minimum (hx j)) _

theorem cancellation (k : ℝ) {c : ℝ} (hc : c ≠ 0) : k + (-k / c) * c = 0 := by
  rw [div_mul_cancel₀ _ hc, add_neg_cancel]

theorem epigraph {c a : ℝ} (hc : 0 ≤ c) (ha : 0 < a) :
    0 ≤ c / a ∧ c + (c / a) * (-a) = 0 := by
  exact ⟨div_nonneg hc ha.le, by rw [mul_neg, div_mul_cancel₀ _ ha.ne', add_neg_cancel]⟩

/-- The zero objective projection discards an epigraph row only when the
remaining weighted residual is independent of the epigraph coordinate. -/
theorem project_epigraph [Fintype ρ] {q : ρ → X → ℝ → ℝ} {m : ρ → ℝ}
    {D : Set X} {φ : ℝ} (defining : ρ) (hz : m defining = 0)
    (hfree : ∀ i, i ≠ defining → ∀ x t, q i x t = q i x 0)
    (hφ : ∀ x ∈ D, φ ≤ ∑ i, m i * q i x 0) :
    ∀ x ∈ D, ∀ t, φ ≤ ∑ i, m i * q i x t := by
  intro x hx t
  refine (hφ x hx).trans_eq (sum_congr rfl fun i _ => ?_)
  by_cases h : i = defining
  · simp [h,hz]
  · rw [hfree i h x t]

/-- On two real coordinates per bus, pay the larger coordinate correction
within each clique, then add the charges. Taking one maximum after summing
could underestimate the prescribed allowance. -/
theorem real_bus_bound [Fintype ι] [Fintype κ] {C : κ → Set (ι × Bool)}
    {H W : Mat (ι × Bool)} {s l h : ι → ℝ} {g : κ → ι → Bool → ℝ}
    (hs : Split C H (fun p => s p.1 - ∑ c, g c p.1 p.2))
    (hw : LocalPSD C W) (hn : ∀ p, 0 ≤ (W p p).re)
    (hb : ∀ i, (W (i,true) (i,true)).re + (W (i,false) (i,false)).re ∈ Set.Icc (l i) (h i)) :
    let d (i : ι) := s i - ∑ c, max (g c i true) (g c i false)
    ∑ i, min (d i * l i) (d i * h i) ≤ pair H W := by
  intro d
  refine le_trans ?_ (hs.lower hw)
  rw [Fintype.sum_prod_type]
  apply sum_le_sum
  intro i _
  rw [Fintype.sum_bool]
  have ht : d i ≤ s i - ∑ c, g c i true :=
    sub_le_sub_left (sum_le_sum fun _ _ => le_max_left _ _) _
  have hf : d i ≤ s i - ∑ c, g c i false :=
    sub_le_sub_left (sum_le_sum fun _ _ => le_max_right _ _) _
  apply le_trans _ (add_le_add (mul_le_mul_of_nonneg_right ht (hn (i,true)))
    (mul_le_mul_of_nonneg_right hf (hn (i,false))))
  rw [← mul_add]
  rcases le_total 0 (d i) with h'|h'
  · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_left (hb i).1 h')
  · exact (min_le_right _ _).trans (mul_le_mul_of_nonpos_left (hb i).2 h')

theorem zero_shift [Fintype ι] (M : Model ι ρ X) (R : Mat ι) {t : ℝ} (ht : 0 ≤ t)
    (h : ∀ i, M.lo i ≤ M.hi i) :
    M.omega (fun i => 0 - t - rowMass R i) =
      -t * (∑ i, M.hi i) - ∑ i, M.hi i * rowMass R i := by
  rw [Model.omega, Finset.mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  have hv : 0 - t - rowMass R i ≤ 0 := by linarith only [ht, rowMass_nonneg R i]
  rw [min_eq_right (mul_le_mul_of_nonpos_left (h i) hv)]
  ring

end Minlp.ChordalShor
