module

public import Minlp.ContrastBounds

@[expose] public section

/-!
# Choosing a rational grid for collinear contrasts

See the rational bracket in `report/theory/radial-contrast-bounds/method.tex`.
The squared direction norm is rational even if the norm is irrational.
The two estimates min(1, D²) ≤ D ≤ max(1, D²) suffice to compute both
the tail radius and the mesh size with rational arithmetic.
-/

namespace Minlp.ContrastAlgorithm
open Real Set ContrastBounds RadialContrast RadialKernels

structure Data (ι : Type*) where
  I : Finset ι
  a : ℚ
  b : ℚ
  α : ι → ℚ
  t : ι → ℚ
  β : ℚ
  d₂ : ℚ

namespace Data
variable {ι : Type*} (P : Data ι)

structure Valid : Prop where
  params : Parameters P.a P.b
  positive : 0 < P.d₂
  weights : ∀ i ∈ P.I, 0 ≤ P.α i
  beta : 0 ≤ P.β

def mass := (∑ i ∈ P.I, P.α i) + P.β

def slope := P.mass * max ((P.a^2-2*P.b)/P.a) (2*P.b/P.a) * max 1 P.d₂

def cutoff (η : ℚ) := max 1 (P.mass * (24*(1+P.a+P.b)/P.a^4) / η)

def radius (η : ℚ) := (∑ i ∈ P.I, |P.t i|) + P.cutoff η / min 1 P.d₂

def steps (η : ℚ) := max 1 ⌈P.slope * P.radius η / η⌉₊

/-- Symmetric error of at most η/2 at a grid point gives an interval of width η. -/
def table (η : ℚ) (g : ℚ → ℚ) : Table :=
  ⟨P.radius η, P.steps η, fun x => g x - η/2, fun x => g x + η/2⟩

noncomputable def f (D : ℝ) :=
  line P.I (fun i => P.α i) (fun i => P.t i) P.β P.a P.b D

theorem mass_cast : (P.mass : ℝ) = weight P.I (fun i => P.α i) P.β := by
  simp [mass, weight]

theorem Valid.mass_nn {P : Data ι} (h : P.Valid) : 0 ≤ P.mass :=
  add_nonneg (Finset.sum_nonneg h.weights) h.beta

theorem Valid.real_weights {P : Data ι} (h : P.Valid) (i) (hi : i ∈ P.I) :
    0 ≤ (P.α i : ℝ) := by exact_mod_cast h.weights i hi

theorem Valid.real_beta {P : Data ι} (h : P.Valid) : 0 ≤ (P.β : ℝ) := by
  exact_mod_cast h.beta

variable {P} {D : ℝ} {η : ℚ}

private theorem bounds (hd : 0 < D) (hD : D^2 = P.d₂) :
    min 1 (P.d₂ : ℝ) ≤ D ∧ D ≤ max 1 (P.d₂ : ℝ) := by
  rw [← hD]
  rcases le_total D 1 with h|h
  · exact ⟨min_le_of_right_le (by nlinarith), le_max_of_le_left h⟩
  · exact ⟨min_le_of_left_le h, le_max_of_le_right (by nlinarith)⟩

theorem slope_bound (h : P.Valid) (hd : 0 < D) (hD : D^2 = P.d₂) :
    weight P.I (fun i => P.α i) P.β * L₀ P.a P.b * D ≤ P.slope := by
  have hM : 0 ≤ (P.mass : ℝ) := by exact_mod_cast h.mass_nn
  unfold slope
  push_cast
  rw [← mass_cast P]
  exact mul_le_mul_of_nonneg_left (bounds hd hD).2 (mul_nonneg hM (L₀_pos h.params).le)

theorem radius_pos (h : P.Valid) (η : ℚ) : 0 < P.radius η :=
  add_pos_of_nonneg_of_pos (Finset.sum_nonneg fun _ _ => abs_nonneg _)
    (div_pos (zero_lt_one.trans_le (le_max_left _ _)) (lt_min one_pos h.positive))

theorem steps_pos (P : Data ι) (η : ℚ) : 0 < P.steps η :=
  zero_lt_one.trans_le (le_max_left _ _)

private theorem tail (h : P.Valid) (hd : 0 < D) (hD : D^2 = P.d₂) (he : 0 < η)
    (x : ℝ) (hx : P.radius η ≤ |x|) : |P.f D x| ≤ η := by
  have he' : 0 < (η : ℝ) := by exact_mod_cast he
  have hρ : (1 : ℝ) ≤ P.cutoff η := by exact_mod_cast (le_max_left _ _ : 1 ≤ P.cutoff η)
  have hρ' := zero_lt_one.trans_le hρ
  have hmin : (0 : ℝ) < min 1 (P.d₂ : ℝ) := lt_min one_pos (by exact_mod_cast h.positive)
  have m := div_le_div_of_nonneg_left hρ'.le hmin (bounds hd hD).1
  have hr : (P.cutoff η : ℝ)/D ≤ P.radius η := by
    unfold radius
    push_cast
    exact m.trans (le_add_of_nonneg_left (Finset.sum_nonneg fun _ _ => abs_nonneg _))
  have ht (i) (hi : i ∈ P.I) : |(P.t i : ℝ)| + (P.cutoff η : ℝ)/D ≤ P.radius η := by
    unfold radius
    push_cast
    exact add_le_add
      (Finset.single_le_sum (f := fun j => |(P.t j : ℝ)|) (fun _ _ => abs_nonneg _) hi) m
  refine (line_tail _ _ _ _ h.params hd h.real_weights h.real_beta hρ hr ht x hx).trans ?_
  have hp : weight P.I (fun i => (P.α i : ℝ)) P.β * tailConstant P.a P.b / η ≤
      (P.cutoff η : ℝ) := by
    rw [← P.mass_cast]
    unfold tailConstant cutoff
    push_cast
    exact le_max_right _ _
  rw [← mul_div_assoc, div_le_iff₀ (pow_pos hρ' _), mul_comm (η : ℝ)]
  exact (div_le_iff₀ he').mp hp |>.trans <|
    mul_le_mul_of_nonneg_right (by nlinarith only [hρ]) he'.le

private theorem mesh (h : P.Valid) (hd : 0 < D) (hD : D^2 = P.d₂) (he : 0 < η) :
    weight P.I (fun i => (P.α i : ℝ)) P.β * L₀ P.a P.b * D *
      ((P.radius η : ℝ) / P.steps η) ≤ η := by
  have n := P.steps_pos η
  have hj : P.slope * P.radius η / η ≤ (P.steps η : ℚ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast le_max_right _ _)
  have hr := radius_pos h η
  refine (mul_le_mul_of_nonneg_right (slope_bound h hd hD) (by positivity :
    0 ≤ (P.radius η : ℝ) / P.steps η)).trans ?_
  rw [← mul_div_assoc, div_le_iff₀ (by exact_mod_cast n : 0 < (P.steps η : ℝ)),
    mul_comm (η : ℝ)]
  exact_mod_cast (div_le_iff₀ he).mp hj

/-- The calibrated table certifies a rational near-maximizer on the
entire line even if no point attains the supremum. -/
theorem line_bound (h : P.Valid) (hd : 0 < D) (hD : D^2 = P.d₂) (he : 0 < η)
    {g : ℚ → ℚ} (hg : ∀ x, |(g x : ℝ) - P.f D x| ≤ (η : ℝ)/2) :
    let T := P.table η g
    (T.L : ℝ) ≤ P.f D T.point ∧ (∀ x, P.f D x ≤ T.U η) ∧ T.U η - T.L ≤ 3*η := by
  intro T
  have hj : 0 ≤ weight P.I (fun i => (P.α i : ℝ)) P.β * L₀ P.a P.b * D :=
    mul_nonneg (mul_nonneg (add_nonneg (Finset.sum_nonneg h.real_weights) h.real_beta)
      (L₀_pos h.params).le) hd.le
  refine T.bound (radius_pos h η) (P.steps_pos η) hj
    (line_lipschitz _ _ _ _ h.params hd h.real_weights h.real_beta)
    (tail h hd hD he) (mesh h hd hD he) ?_
  intro u _
  change P.f D u ∈ Icc ((g u - η/2 : ℚ) : ℝ) ((g u + η/2 : ℚ) : ℝ) ∧
    g u + η/2 - (g u - η/2) ≤ η
  push_cast
  obtain ⟨lo, hi⟩ := abs_le.mp (hg u)
  exact ⟨⟨by linarith, by linarith⟩, by linarith⟩

end Data
end Minlp.ContrastAlgorithm
