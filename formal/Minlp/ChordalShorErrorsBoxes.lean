module

public import Minlp.ChordalShorErrorsChecks
public import Minlp.ChordalShorBounds

@[expose] public section

/-!
# Outward solution of the norm and network bounds

The unknown size is kept symbolic in the rounding charges. Constant and
linear terms are separated before division by the remaining positive
coefficient. Thus no expansion uses a box justified only at exact points.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open SafetyActivity (roundoff underflow)
open SafetyAffine

variable {a b c x y z l h A E F τ σ Z S d Δ γ : ℝ}
  {P : Rates}

def normRelative := 3*roundoff + 2*roundoff^2
def normAbsolute := (5+4*roundoff)*underflow

theorem normRelative_lt : normRelative < 1 := by norm_num [normRelative,roundoff]
theorem normRelative_nonneg : 0 ≤ normRelative := by unfold normRelative roundoff; positivity

/-- Each square can use a basic multiplication or the library square. -/
def Squared (a x : ℝ) := Rounded roundoff underflow (a^2) x ∨ Ulps 1 (a^2) x

theorem Squared.trace (h : Squared a x) :
    Binary (a^2) x (a^2) (2*(roundoff*a^2+underflow)) := by
  have e : |x-a^2| ≤ 2*(roundoff*|a^2|+underflow) := by
    rcases h with m|p
    · unfold Rounded at m
      linarith only [m,abs_nonneg (x-a^2)]
    exact p.double_round
  have t := Trace.input (u := roundoff) (η := underflow)
    (show |a^2| ≤ a^2 by rw [abs_of_nonneg (sq_nonneg _)])
  simpa using t.round (k := 2) (y := x) (by simpa using e)

/-- The relative bound comes from the two square charges followed by
one rounded addition. The absolute part propagates all underflow terms. -/
theorem norm_error (hx : Squared a x) (hy : Squared b y)
    (add : Rounded roundoff underflow (x+y) z) :
    |z-(a^2+b^2)| ≤ normRelative*(a^2+b^2)+normAbsolute := by
  apply (binary_enclosure ((hx.trace.add hy.trace).basic add)).error.trans_eq
  unfold normRelative normAbsolute
  ring

def normUpper (h τ : ℝ) := (h+τ+normAbsolute)/(1-normRelative)
def normLower (l σ : ℝ) := max 0 ((l-σ-normAbsolute)/(1+normRelative))

theorem norm_upper (hx : Squared a x) (hy : Squared b y)
    (add : Rounded roundoff underflow (x+y) z) (hi : Pass z h τ) :
    a^2+b^2 ≤ normUpper h τ := by
  apply (le_div_iff₀ (sub_pos.mpr normRelative_lt)).mpr
  linarith only [hi.residual,(abs_le.mp (norm_error hx hy add)).1]

theorem norm_box (hx : Squared a x) (hy : Squared b y)
    (add : Rounded roundoff underflow (x+y) z)
    (lo : Pass (-z) (-l) σ) (hi : Pass z h τ) :
    a^2+b^2 ∈ Set.Icc (normLower l σ) (normUpper h τ) := by
  refine ⟨max_le (by positivity) ?_,norm_upper hx hy add hi⟩
  apply (div_le_iff₀ (add_pos_of_pos_of_nonneg one_pos normRelative_nonneg)).mpr
  linarith only [lo.residual,(abs_le.mp (norm_error hx hy add)).2]

/-- A Jacobian enclosure may depend affinely on the squared norm. Only
the combined slope has to stay below one. -/
def Rates.slope (P : Rates) (d : ℝ) := max P.exitRel P.verify*d

theorem implicit_norm (hx : Squared a x) (hy : Squared b y)
    (add : Rounded roundoff underflow (x+y) z)
    (hd : 0 ≤ d) (hz : Z ≤ S+d*(a^2+b^2))
    (hi : Pass z h (P.threshold h Z+Δ))
    (small : normRelative+P.slope d < 1) :
    a^2+b^2 ≤ (h+P.threshold h S+Δ+normAbsolute)/(1-(normRelative+P.slope d)) := by
  apply (le_div_iff₀ (sub_pos.mpr small)).mpr
  have e := P.affine_threshold (by positivity) hd hz h
  unfold Rates.slope
  linarith only [hi.residual,(abs_le.mp (norm_error hx hy add)).1,e]

theorem coordinate_bounds (e : a^2+b^2 ≤ h) :
    |a| ≤ Real.sqrt h ∧ |b| ≤ Real.sqrt h := by
  exact ⟨(Real.sqrt_sq_eq_abs a).symm.trans_le
    (Real.sqrt_le_sqrt ((le_add_of_nonneg_right (sq_nonneg _)).trans e)),
    (Real.sqrt_sq_eq_abs b).symm.trans_le
    (Real.sqrt_le_sqrt ((le_add_of_nonneg_left (sq_nonneg _)).trans e))⟩

/-- A signed magnitude from a singleton row can cross zero. -/
theorem polar_singleton (value : Binary a x A E)
    (lo : Pass (-x) (-l) σ) (hi : Pass x h τ) :
    let L := l-(σ+E)
    let H := h+(τ+E)
    a^2 ∈ Set.Icc (squareLo L H) (max (L^2) (H^2)) :=
  square_range (singleton_box value lo hi).1 (singleton_box value lo hi).2

def linearRate (c : ℝ) := (2*roundoff+roundoff^2)* |c|

def linearError (A E : ℝ) :=
  underflow+E+roundoff*(A+underflow+E)+underflow

/-- A defining row c x + a first multiplies the unknown by c and then
adds the other terms. The error is affine in the unknown magnitude. -/
theorem defining_error (mul : Rounded roundoff underflow (c*x) y)
    (other : Binary a z A E) {r : ℝ} (add : Rounded roundoff underflow (y+z) r) :
    |r-(c*x+a)| ≤ linearRate c* |x|+linearError A E := by
  have scaled := (Trace.input (u := roundoff) (η := underflow) (le_refl |c*x|)).basic mul
  apply (binary_enclosure ((scaled.add other).basic add)).error.trans_eq
  unfold linearRate linearError
  rw [abs_mul]
  ring

/-- Solve an equality allowance for an unbounded flow or generator.
The gap condition excludes circular deductions. -/
theorem solve_linear {r : ℝ} (ha : |a| ≤ A)
    (err : |r-(c*x+a)| ≤ γ* |x|+E) (check : |r-b| ≤ τ+d* |x|)
    (gap : γ+d < |c|) :
    |x| ≤ (|b|+A+τ+E)/(|c|-(γ+d)) := by
  apply (le_div_iff₀ (sub_pos.mpr gap)).mpr
  have le : |c*x| ≤ |r-(c*x+a)|+|r-b|+|b|+|a| := by
    have e : c*x = -(r-(c*x+a))+(r-b)+b+(-a) := by ring
    conv_lhs => rw [e]
    refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans
      (add_le_add ((abs_add_le _ _).trans ?_) le_rfl)) ?_)
    · rw [abs_neg]
    rw [abs_neg]
  rw [abs_mul] at le
  linarith only [le,ha,err,check]

theorem defining_box {r : ℝ} (mul : Rounded roundoff underflow (c*x) y)
    (other : Binary a z A E) (add : Rounded roundoff underflow (y+z) r)
    (lo : Pass (-r) (-b) τ) (hi : Pass r b τ) (gap : linearRate c < |c|) :
    |x| ≤ (|b|+A+τ+linearError A E)/(|c|-linearRate c) := by
  have check : |r-b| ≤ τ+0* |x| := by
    rw [zero_mul,add_zero]
    exact abs_le.mpr ⟨by linarith only [lo.residual],hi.residual⟩
  simpa using solve_linear (binary_enclosure other).size (defining_error mul other add)
    check (by simpa)

theorem implicit_definition {r : ℝ} (mul : Rounded roundoff underflow (c*x) y)
    (other : Binary a z A E) (add : Rounded roundoff underflow (y+z) r)
    (hd : 0 ≤ d) (hz : Z ≤ S+d* |x|)
    (lo : Pass (-r) (-b) (P.threshold (-b) Z+Δ))
    (hi : Pass r b (P.threshold b Z+Δ)) (gap : linearRate c+P.slope d < |c|) :
    |x| ≤ (|b|+A+(P.threshold b S+Δ)+linearError A E)/(|c|-(linearRate c+P.slope d)) := by
  refine solve_linear (binary_enclosure other).size (defining_error mul other add) ?_ gap
  have e := P.affine_threshold (abs_nonneg _) hd hz b
  have k := lo.residual
  rw [show P.threshold (-b) Z = P.threshold b Z by simp [Rates.threshold]] at k
  unfold Rates.slope
  exact abs_le.mpr ⟨by linarith only [k,e],by linarith only [hi.residual,e]⟩

end Minlp.ChordalShor.Error
