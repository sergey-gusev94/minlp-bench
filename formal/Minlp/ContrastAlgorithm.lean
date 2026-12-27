module

public import Minlp.ContrastAlgorithmGrid
public import Minlp.ContrastEnclosure

@[expose] public section

/-!
# Computing a certified supremum and a nearly optimal point

See the rational bracket in `report/theory/radial-contrast-bounds/method.tex`.
For the rational center offsets and squared direction norm, each grid
value is obtained from a sum of rational profile approximations.
-/

namespace Minlp.ContrastAlgorithm
open Real Set ContrastBounds RadialContrast RadialKernels
open Minlp.ContrastEnclosure

namespace Data
variable {ι : Type*} (P : Data ι)

/-- Allocate a common absolute error to every profile, leaving slack
even for degenerate weight sums. -/
def tolerance (η : ℚ) := η / (2*(1+P.mass))

def evaluate (η x : ℚ) : ℚ :=
  let k := fun v => approx P.a P.b (P.d₂ * (x-v)^2) (P.tolerance η)
  (∑ i ∈ P.I, P.α i * k (P.t i)) - P.β * k 0

def solve (ε : ℚ) : Table := P.table (ε/4) (P.evaluate (ε/4))

variable {P} {D : ℝ} {η ε : ℚ}
theorem evaluation (h : P.Valid) (hd : 0 < D) (hD : D^2 = P.d₂)
    (he : 0 < η) (x : ℚ) :
    |(P.evaluate η x : ℝ) - P.f D x| ≤ (η : ℝ)/2 := by
  let δ := P.tolerance η
  have hm := h.mass_nn
  have hp : 0 < δ := by unfold δ tolerance; positivity
  have hh : P.mass * δ ≤ η / 2 := by
    have h₁ : 0 < 2*(1+P.mass) := by positivity
    have ht : δ * (2*(1+P.mass)) = η := div_mul_cancel₀ _ h₁.ne'
    linarith
  let k := fun v => (approx P.a P.b (P.d₂*(x-v)^2) δ : ℝ)
  let g := fun v : ℚ => profile P.a P.b (D * |(x : ℝ)-v|)
  have err (v : ℚ) : |k v - g v| ≤ δ := by
    have hdist : √((P.d₂*(x-v)^2 : ℚ) : ℝ) = D * |(x : ℝ)-v| := by
      push_cast
      rw [← hD, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hd.le, Real.sqrt_sq_eq_abs]
    have ha := approx_spec P.a P.b (P.d₂*(x-v)^2) δ h.params
      (mul_nonneg h.positive.le (sq_nonneg _)) hp
    rw [hdist] at ha
    exact ha
  have hf : P.f D x = (∑ i ∈ P.I, (P.α i : ℝ) * g (P.t i)) - (P.β : ℝ) * g 0 := by
    simp [f, line, g]
  have hk : (P.evaluate η x : ℝ) =
      (∑ i ∈ P.I, (P.α i : ℝ) * k (P.t i)) - (P.β : ℝ) * k 0 := by
    simp [evaluate, k, δ]
  have hh' : (∑ i ∈ P.I, (P.α i : ℝ)) * δ + (P.β : ℝ)*δ ≤ (η : ℝ)/2 := by
    rw [← add_mul]
    unfold mass at hh
    exact_mod_cast hh
  rw [hk, hf, sub_sub_sub_comm, ← Finset.sum_sub_distrib, ← mul_sub]
  simp only [← mul_sub]
  refine (abs_sub _ _).trans ((add_le_add ?_ ?_).trans hh')
  · rw [Finset.sum_mul]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum ?_)
    intro i hi
    rw [abs_mul, abs_of_nonneg (h.real_weights i hi)]
    exact mul_le_mul_of_nonneg_left (err _) (h.real_weights i hi)
  · rw [abs_mul, abs_of_nonneg h.real_beta]
    exact mul_le_mul_of_nonneg_left (err 0) h.real_beta

/-- A proof that the line dominates the objective suffices for a
two-sided certificate. This includes cases with no convexity assumption. -/
theorem certificate {E : Type*} (h : P.Valid) (hd : 0 < D) (hD : D^2 = P.d₂)
    (he : 0 < ε) (F : E → ℝ) (ray : ℝ → E) (agree : ∀ x, F (ray x) = P.f D x)
    (dominates : ∀ z, ∃ x, F z ≤ P.f D x) :
    let T := P.solve ε
    let S := sSup (range F)
    (T.L : ℝ) ≤ S ∧ S ≤ T.U (ε/4) ∧ T.U (ε/4) - T.L < ε ∧ S - ε < F (ray T.point) := by
  intro T S
  have hη : 0 < ε/4 := by positivity
  obtain ⟨hl, hu, gap⟩ := line_bound h hd hD hη (evaluation h hd hD hη)
  have hb : (T.U (ε/4) : ℝ) ∈ upperBounds (range F) := by
    rintro _ ⟨z, rfl⟩
    obtain ⟨x, hx⟩ := dominates z
    exact hx.trans (hu x)
  have hs : S ≤ T.U (ε/4) := csSup_le ⟨_, mem_range_self (ray 0)⟩ hb
  have hv : (T.L : ℝ) ≤ F (ray T.point) := by rw [agree]; exact hl
  have hwid : T.U (ε/4) - T.L < ε := gap.trans_lt (by linarith)
  refine ⟨hv.trans (le_csSup ⟨_, hb⟩ (mem_range_self _)), hs, hwid, ?_⟩
  have hwid' : (T.U (ε/4) : ℝ) - T.L < ε := by exact_mod_cast hwid
  linarith only [hwid', hs, hv]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The rational algorithm for collinear contrasts. The supplied squared
norm of the direction is enough to evaluate the grid. -/
theorem axis_bracket (h : P.Valid) (hconv : 3*P.b ≤ P.a^2) (q w : E)
    (hw : 0 < ‖w‖) (hD : ‖w‖^2 = P.d₂) (he : 0 < ε) :
    let F := total P.I (fun i => P.α i) (fun i => P.t i) P.β q w (profile P.a P.b)
    let T := P.solve ε
    let S := sSup (range F)
    (T.L : ℝ) ≤ S ∧ S ≤ T.U (ε/4) ∧ T.U (ε/4) - T.L < ε ∧
      S - ε < F (q + (T.point : ℝ) • w) := by
  intro F
  have hc : 3*(P.b : ℝ) ≤ (P.a : ℝ)^2 := by exact_mod_cast hconv
  refine certificate h hw hD he F (fun x => q + x • w)
    (line_value _ _ _ _ _ _ _ _) ?_
  intro z
  obtain ⟨x, _, hx⟩ := axis P.I (fun i => P.α i) (fun i => P.t i) P.β q w
    (profile P.a P.b) h.real_weights hw ((convex_iff h.params).mpr hc) z
  rw [line_value] at hx
  exact ⟨x, hx⟩

end Data
end Minlp.ContrastAlgorithm
