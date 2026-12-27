module

public import Minlp.LogSpaceAdapters
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

@[expose] public section

/-!
# Residuals of ordered lifts and bounds under translation

The source variables are fixed while the auxiliary definitions are evaluated
in order. The checked point and the exact point can differ in every coordinate.
The box test is applied to intermediate tuples as well as to the final one.
All error enclosures and positive scale floors refer to the accepted domain.
-/

noncomputable section
namespace Minlp.SafetyLifted
open Finset

section Carrier

/-- Lowering a continuous minimization carrier restores the equality
band. With a finite lower bound, repair is possible exactly when that
bound is at most the upper edge of the band. -/
theorem lower_carrier {z g τ : ℝ} (hτ : 0 ≤ τ) (hz : g - τ ≤ z) :
    |min z (g + τ) - g| ≤ τ ∧ min z (g + τ) ≤ z ∧
      ∀ l ≤ z, ((∃ y, l ≤ y ∧ |y - g| ≤ τ) ↔ l ≤ g + τ) := by
  have h : |min z (g + τ) - g| ≤ τ := by
    have hl := le_min hz (show g - τ ≤ g + τ by linarith)
    exact abs_le.mpr ⟨by linarith only [hl], by linarith only [min_le_right z (g + τ)]⟩
  refine ⟨h, min_le_left _ _, fun l hl => ⟨?_, fun h' =>
    ⟨_, le_min hl h', h⟩⟩⟩
  rintro ⟨y, hy, he⟩
  linarith only [hy, (abs_le.mp he).2]

/-- The maximization repair preserves every lower bound on the carrier. -/
theorem raise_carrier {z g τ : ℝ} (hτ : 0 ≤ τ) (hz : z ≤ g + τ) :
    |max z (g - τ) - g| ≤ τ ∧ z ≤ max z (g - τ) ∧
      ∀ u ≥ z, ((∃ y, y ≤ u ∧ |y - g| ≤ τ) ↔ g - τ ≤ u) := by
  have h : |max z (g - τ) - g| ≤ τ := by
    have hu := max_le hz (show g - τ ≤ g + τ by linarith)
    exact abs_le.mpr ⟨by linarith only [le_max_right z (g - τ)], by linarith only [hu]⟩
  refine ⟨h, le_max_left _ _, fun u hu => ⟨?_, fun h' =>
    ⟨_, max_le hu h', h⟩⟩⟩
  rintro ⟨y, hy, he⟩
  linarith only [hy, (abs_le.mp he).1]

end Carrier

/-- Both orientations of a row use the same absolute discrepancy.
For a negative source residual the one-sided claim uses nonnegativity
of the allowance, since replacing the scale by its floor changes sign. -/
theorem unscale {v r s s₀ b e : ℝ} (hs : 0 < s₀) (hf : s₀ ≤ s)
    (hb : 0 ≤ b) (he : |v - s*r| ≤ e) :
    (v ≤ b → r ≤ (b + e)/s₀) ∧ (|v| ≤ b → |r| ≤ (b + e)/s₀) := by
  constructor
  · intro hv
    by_cases hr : 0 ≤ r
    · rw [le_div_iff₀ hs]
      linarith only [mul_le_mul_of_nonneg_right hf hr, hv, (abs_le.mp he).1]
    · exact (le_of_not_ge hr).trans
        (div_nonneg (add_nonneg hb ((abs_nonneg _).trans he)) hs.le)
  · intro hv
    rw [le_div_iff₀ hs]
    calc
      _ ≤ |r| * s := mul_le_mul_of_nonneg_left hf (abs_nonneg _)
      _ = |s*r| := by rw [abs_mul, abs_of_pos (hs.trans_le hf), mul_comm]
      _ ≤ b + e := by
        rw [show s*r = v - (v - s*r) by ring]
        exact (abs_sub _ _).trans (add_le_add hv he)

/-- A definition or final row checked in scaled units. Separate errors
cover evaluation, folding the body, and changing the stored side. -/
theorem checked_row {reported body side original bound s s₀ τ η δ σ : ℝ}
    (hs : 0 < s₀) (hf : s₀ ≤ s) (hτ : 0 ≤ τ)
    (he : |reported - body| ≤ η) (hd : |body - s*original| ≤ δ)
    (hb : |side - s*bound| ≤ σ) :
    (reported - side ≤ τ → original - bound ≤ (τ + (η + δ + σ))/s₀) ∧
    (|reported - side| ≤ τ → |original - bound| ≤ (τ + (η + δ + σ))/s₀) := by
  apply unscale hs hf hτ
  rw [show reported - side - s*(original - bound) =
    (reported - body) + (body - s*original) - (side - s*bound) by ring]
  exact (abs_sub _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add he hd)) hb)

/-- An oriented row obtained from one quotient. The inequality must
reverse when the denominator is negative. -/
theorem cleared_fraction {D N b τ : ℝ} (hD : D ≠ 0) (hτ : 0 ≤ τ) :
    let v := if D < 0 then D*b - N else N - D*b
    (v ≤ τ → N/D - b ≤ τ/|D|) ∧ (|v| ≤ τ → |N/D - b| ≤ τ/|D|) := by
  intro v
  have he : |v - |D| * (N/D - b)| ≤ 0 := by
    have h : v = |D| * (N/D - b) := by
      unfold v
      split
      · rw [abs_of_neg ‹D < 0›, neg_mul, mul_sub, mul_div_cancel₀ _ hD]
        ring
      · rw [abs_of_nonneg (le_of_not_gt ‹¬ D < 0›), mul_sub, mul_div_cancel₀ _ hD]
    rw [h, sub_self, abs_zero]
  simpa only [add_zero] using unscale (abs_pos.mpr hD) le_rfl hτ he

/-- Rewriting a squared cone as a norm multiplies the allowed violation
in squared units by at most a bound on the sum of the norm and the side. -/
theorem squared_cone {q t M τ : ℝ} (hq : 0 ≤ q) (ht : 0 ≤ t)
    (hM : q + t ≤ M) (hτ : 0 ≤ τ) (hc : q - t ≤ τ) :
    q^2 - t^2 ≤ M*τ := by
  rw [sq_sub_sq]
  exact (mul_le_mul_of_nonneg_left hc (add_nonneg hq ht)).trans
    (mul_le_mul_of_nonneg_right hM hτ)

/-- Repeated clearing multiplies the residual by the correctly oriented
denominators. Each lower bound is on the magnitude before normalization. -/
theorem clearing_scale {I : Type*} [Fintype I] {D floor : I → ℝ} {a a₀ : ℝ}
    (ha : 0 < a₀) (hf : a₀ ≤ a) (hp : ∀ i, 0 < floor i) (hd : ∀ i, floor i ≤ |D i|)
    (r : ℝ) :
    0 < a₀ * ∏ i, floor i ∧ a₀ * ∏ i, floor i ≤ a * ∏ i, |D i| ∧
    (a * ∏ i, (if D i < 0 then -D i else D i)) * r = (a * ∏ i, |D i|) * r := by
  have hprod := prod_pos (s := univ) fun i _ => hp i
  refine ⟨mul_pos ha hprod, mul_le_mul hf
    (prod_le_prod₀ (fun i _ => (hp i).le) fun i _ => hd i) hprod.le (ha.trans_le hf).le, ?_⟩
  congr 2
  apply prod_congr rfl
  intro i _
  split
  · exact (abs_of_neg ‹D i < 0›).symm
  · exact (abs_of_nonneg (le_of_not_gt ‹¬ D i < 0›)).symm

section Ordered

variable {n : ℕ}

/-- An input to definition i contains only coordinates strictly before i. -/
abbrev Earlier (i : Fin n) := {j : Fin n // j < i}

def before (w : Fin n → ℝ) (i : Fin n) : Earlier i → ℝ := fun j => w j

/-- This recursion is also used to compute the exact error radii. -/
def forward (g : (i : Fin n) → (Earlier i → ℝ) → ℝ) (i : Fin n) : ℝ :=
  g i fun j => forward g j.val
termination_by i.val
decreasing_by exact j.property

theorem forward_eq (g : (i : Fin n) → (Earlier i → ℝ) → ℝ) (i : Fin n) :
    forward g i = g i (before (forward g) i) := by
  rw [forward]
  rfl

def radii (b : Fin n → ℝ) (L : Fin n → Fin n → ℝ) :=
  forward fun i u => b i + ∑ j : Earlier i, L i j * u j

theorem radii_eq (b : Fin n → ℝ) (L : Fin n → Fin n → ℝ) (i : Fin n) :
    radii b L i = b i + ∑ j : Earlier i, L i j * radii b L j := by
  unfold radii
  rw [forward_eq]
  rfl

variable {g : (i : Fin n) → (Earlier i → ℝ) → ℝ}
  {w b d : Fin n → ℝ} {L : Fin n → Fin n → ℝ} {W : Set (Fin n → ℝ)}

/-- Endpoint checks suffice for the required product-box inclusion. -/
theorem box_test {l u : Fin n → ℝ}
    (hl : ∀ i, l i ≤ w i - d i) (hu : ∀ i, w i + d i ≤ u i) :
    ∀ v, (∀ i, |w i - v i| ≤ d i) → v ∈ Set.Icc l u := by
  intro v hv
  exact ⟨fun i => by linarith only [hl i, (abs_le.mp (hv i)).2],
    fun i => by linarith only [hu i, (abs_le.mp (hv i)).1]⟩

/-- The box inclusion applies to a tuple in which just the predecessors
have been replaced. The recurrence may be rounded upward at each step. -/
theorem propagate
    (hdef : ∀ i, |w i - g i (before w i)| ≤ b i)
    (hL : ∀ i, ∀ j : Earlier i, 0 ≤ L i j)
    (hstep : ∀ i, b i + ∑ j : Earlier i, L i j * d j ≤ d i)
    (hbox : ∀ v, (∀ i, |w i - v i| ≤ d i) → v ∈ W)
    (hlip : ∀ i, ∀ u ∈ W, ∀ v ∈ W,
      |g i (before u i) - g i (before v i)| ≤ ∑ j : Earlier i, L i j * |u j - v j|) :
    w ∈ W ∧ forward g ∈ W ∧ ∀ i, |w i - forward g i| ≤ d i := by
  have hd (i : Fin n) : 0 ≤ d i := by
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      exact (add_nonneg ((abs_nonneg _).trans (hdef i))
        (sum_nonneg fun j _ => mul_nonneg (hL i j) (ih j j.property))).trans (hstep i)
  have hw := hbox w fun i => by simpa using hd i
  have he (i : Fin n) : |w i - forward g i| ≤ d i := by
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      let v := fun j => if j < i then forward g j else w j
      have hv (j : Fin n) : |w j - v j| ≤ d j := by
        by_cases hj : j < i
        · simpa [v, hj] using ih j hj
        · simpa [v, hj] using hd j
      have hv' : before v i = before (forward g) i := by
        funext j
        simp [before, v, j.property]
      rw [forward_eq, ← hv']
      exact (abs_sub_le _ (g i (before w i)) _).trans
        ((add_le_add (hdef i) ((hlip i w hw v (hbox v hv)).trans
          (sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hv j) (hL i j)))).trans (hstep i))
  exact ⟨hw, hbox _ he, he⟩

/-- Transfer an accepted inequality or equality back to the source row.
The exact auxiliary values are constructed by forward substitution. -/
theorem lifted {R : (Fin n → ℝ) → ℝ} {M : Fin n → ℝ} {r bR eR s s₀ : ℝ}
    (hdef : ∀ i, |w i - g i (before w i)| ≤ b i)
    (hL : ∀ i, ∀ j : Earlier i, 0 ≤ L i j)
    (hstep : ∀ i, b i + ∑ j : Earlier i, L i j * d j ≤ d i)
    (hbox : ∀ v, (∀ i, |w i - v i| ≤ d i) → v ∈ W)
    (hlip : ∀ i, ∀ u ∈ W, ∀ v ∈ W,
      |g i (before u i) - g i (before v i)| ≤ ∑ j : Earlier i, L i j * |u j - v j|)
    (hM : ∀ j, 0 ≤ M j)
    (hrow : ∀ u ∈ W, ∀ v ∈ W, |R u - R v| ≤ ∑ j, M j * |u j - v j|)
    (hb : 0 ≤ bR) (he : |R (forward g) - s*r| ≤ eR) (hs : 0 < s₀) (hf : s₀ ≤ s) :
    (R w ≤ bR → r ≤ (bR + eR + ∑ j, M j * d j)/s₀) ∧
    (|R w| ≤ bR → |r| ≤ (bR + eR + ∑ j, M j * d j)/s₀) := by
  obtain ⟨hw, hv, hd⟩ := propagate hdef hL hstep hbox hlip
  have hr := (hrow _ hw _ hv).trans
    (sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hd j) (hM j))
  rw [add_assoc bR, add_comm eR]
  exact unscale hs hf hb ((abs_sub_le _ (R (forward g)) _).trans (add_le_add hr he))

end Ordered

section Derivatives

open FiniteLog
variable {I : Type*} [Fintype I] {x y M e : I → ℝ}
  {f : (I → ℝ) → ℝ} {D : (I → ℝ) → (I → ℝ) →L[ℝ] ℝ}

/-- On a convex box the component bounds on a derivative control
differences. The set may also be just the segment of interest. -/
theorem derivative_bound {W : Set (I → ℝ)} (hc : Convex ℝ W) (hx : x ∈ W) (hy : y ∈ W)
    (hd : ∀ z ∈ W, HasFDerivWithinAt f (D z) W z)
    (hM : ∀ z ∈ W, ∀ i, |D z (choice i)| ≤ M i) (he : ∀ i, |y i - x i| ≤ e i) :
    |f y - f x| ≤ ∑ i, M i * e i := by
  obtain ⟨z, hz, hm⟩ := domain_mvt hd hc hx hy
  have hb := hM _ (hc.segment_subset hx hy hz)
  have hv : y - x = ∑ i, (y i - x i) • choice i := by
    funext j
    classical
    simp [Finset.sum_apply, choice]
  rw [hm, hv, map_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [map_smul, smul_eq_mul, mul_comm, abs_mul]
  exact mul_le_mul (hb i) (he i) (abs_nonneg _) ((abs_nonneg _).trans (hb i))

/-- At one unscaled level, x is the vector of defining values and y
is the stored vector. Each evaluation error is charged separately. -/
theorem one_level {τ η δ r : ℝ}
    (hd : ∀ z ∈ segment ℝ x y, DifferentiableAt ℝ f z)
    (hM : ∀ z ∈ segment ℝ x y, ∀ i, |fderiv ℝ f z (choice i)| ≤ M i)
    (hdef : ∀ i, |y i - x i| ≤ τ + e i) (hr : f y ≤ τ + η)
    (he : |f x - r| ≤ δ) :
    r ≤ (1 + ∑ i, M i)*τ + η + δ + ∑ i, M i * e i := by
  have h := derivative_bound (convex_segment x y) (left_mem_segment ℝ x y)
    (right_mem_segment ℝ x y) (fun z hz => (hd z hz).hasFDerivAt.hasFDerivWithinAt)
    hM hdef
  simp only [mul_add, sum_add_distrib, ← sum_mul] at h
  linarith only [hr, (abs_le.mp he).1, (abs_le.mp h).1]

/-- A single auxiliary with true value zero and stored value τ can
saturate both tests and still violate the source tolerance. -/
theorem one_level_sharp {τ m : ℝ} (ht : 0 < τ) (hm : 0 < m) :
    ∃ (R : ℝ → ℝ) (w : ℝ), |w - 0| = τ ∧ R w = τ ∧
      (∀ u v, |R u - R v| = m * |u - v|) ∧ R 0 = (1 + m)*τ ∧ τ < R 0 := by
  refine ⟨fun t => (1 + m)*τ - m*t, τ, by simp [abs_of_pos ht], by ring, ?_,
    by ring, by linarith only [mul_pos hm ht]⟩
  intro u v
  rw [show (1 + m)*τ - m*u - ((1 + m)*τ - m*v) = -(m*(u-v)) by ring,
    abs_neg, abs_mul, abs_of_pos hm]

/-- Every nondegenerate interval starting at zero violates any proposed
finite difference constant for a fractional power. -/
theorem fractional_power {p h : ℝ} (hp : 0 < p) (hp' : p < 1) (hh : 0 < h) (L : ℝ) :
    ∃ x ∈ Set.Ioo 0 h, L * |x - 0| < |x ^ p - (0 : ℝ) ^ p| := by
  have hlim := tendsto_rpow_neg_nhdsGT_zero (sub_neg.mpr hp')
  obtain ⟨x, hx, hx'⟩ := ((Filter.eventually_mem_set.mpr (Ioo_mem_nhdsGT hh)).and
    (hlim.eventually (Filter.eventually_gt_atTop L))).exists
  refine ⟨x, hx, ?_⟩
  change L < x ^ (p - 1) at hx'
  rw [Real.rpow_sub_one hx.1.ne'] at hx'
  rw [Real.zero_rpow hp.ne', sub_zero, sub_zero, abs_of_pos hx.1,
    abs_of_pos (Real.rpow_pos_of_pos hx.1 _)]
  exact (lt_div_iff₀ hx.1).mp hx'

end Derivatives

section Logarithmic

open Real FiniteLog
variable {n : ℕ}

/-- The fixed source factors have been absorbed in each positive coefficient. -/
def logDefinitions (m : (i : Fin n) → LogSpace.Atom (Earlier i))
    (i : Fin n) : (Earlier i → ℝ) → ℝ := (m i).lin

def definingValue (m : (i : Fin n) → LogSpace.Atom (Earlier i))
    (w : Fin n → ℝ) (i : Fin n) := (m i).eval (fun j => exp (w j))

/-- Start from mixed absolute and relative checks in physical units.
The logarithmic lifting recurrence bounds every later monomial ratio,
including terms whose exponents have different signs. -/
theorem log_lift {m : (i : Fin n) → LogSpace.Atom (Earlier i)}
    {w d floor b β q : Fin n → ℝ}
    (hp : ∀ i, 0 < floor i) (hf : ∀ i, floor i ≤ definingValue m w i)
    (hb : ∀ i, 0 ≤ b i) (hβ : ∀ i, 0 ≤ β i) (hβ' : ∀ i, β i < 1)
    (hc : ∀ i, |exp (w i) - definingValue m w i| ≤
      b i + β i * (exp (w i) + definingValue m w i))
    (hq : ∀ i, (b i / floor i + 2 * β i) / (1 - β i) ≤ q i) (hq' : ∀ i, q i < 1)
    (hd : ∀ i, -log (1 - q i) + ∑ j : Earlier i, |(m i).power j| * d j ≤ d i) :
    let u := forward (logDefinitions m)
    (∀ i, |w i - u i| ≤ d i) ∧
    ∀ a : LogSpace.Atom (Fin n), a.eval (fun i => exp (w i)) / a.eval (fun i => exp (u i)) ∈
      Set.Icc (exp (-(∑ i, |a.power i| * d i))) (exp (∑ i, |a.power i| * d i)) := by
  intro u
  let L (i j : Fin n) := if hj : j < i then |(m i).power ⟨j, hj⟩| else 0
  have hL (i : Fin n) (j : Earlier i) : L i j = |(m i).power j| := by simp [L, j.property]
  have he (i : Fin n) : |w i - logDefinitions m i (before w i)| ≤ -log (1 - q i) := by
    have h := LogSpace.log_residual ((LogSpace.definition_error (hp i) (hf i)
      (hb i) (hβ i) (hβ' i) (hc i)).trans (hq i)) (hq' i)
    rw [log_div (exp_pos _).ne' ((hp i).trans_le (hf i)).ne', log_exp,
      definingValue, LogSpace.Atom.eval_exp, log_exp] at h
    exact h
  have hu : ∀ i, |w i - u i| ≤ d i := by
    refine (propagate (W := Set.univ) (L := L) he (fun i j => ?_) (fun i => ?_)
      (fun v _ => Set.mem_univ v) ?_).2.2
    · rw [hL]
      exact abs_nonneg _
    · simpa only [hL] using hd i
    · intro i v _ z _
      simp only [hL, logDefinitions, LogSpace.Atom.lin, LogSpace.affine, add_sub_add_left_eq_sub]
      exact value_error (m i).power (x := before v i) (k := before z i) (fun j => le_rfl)
  refine ⟨hu, fun a => ?_⟩
  rw [LogSpace.Atom.eval_exp, LogSpace.Atom.eval_exp, ← exp_sub]
  have h := abs_le.mp (value_error a.power hu)
  simp only [LogSpace.Atom.lin, LogSpace.affine, add_sub_add_left_eq_sub]
  exact ⟨exp_le_exp.mpr h.1, exp_le_exp.mpr h.2⟩

end Logarithmic

section Translation

open FiniteLog

/-- A common one-sided price error suffices even when the translation
is a relation. The published bound may be rounded down arbitrarily. -/
theorem recentred_bound {X Z : Type*} {A : Set X} {S : Set Z} {p : X → ℝ} {q : Z → ℝ}
    {E : ℝ} (h : ∀ x ∈ A, ∃ z ∈ S, q z ≤ p x + E) :
    (∀ L B, (∀ z ∈ S, L ≤ q z) → B ≤ L - E → ∀ x ∈ A, B ≤ p x) ∧
    (S = ∅ → A = ∅) := by
  constructor
  · intro L B hL hB x hx
    obtain ⟨z, hz, he⟩ := h x hx
    linarith only [hL z hz, hB, he]
  · intro hS
    apply Set.eq_empty_iff_forall_notMem.mpr
    intro x hx
    obtain ⟨z, hz, _⟩ := h x hx
    rw [hS] at hz
    exact hz

/-- The row checks may snap integer coordinates on either side of
the translation. Their effects add to the rounding of the point map. -/
theorem mapped_coordinate {x x' z z' c μ α β : ℝ} (hmap : |z - (x - c)| ≤ μ)
    (hx : |x' - x| ≤ α) (hz : |z' - z| ≤ β) :
    |z' - (x' - c)| ≤ μ + α + β := by
  rw [show z' - (x' - c) = z - (x - c) - (x' - x) + (z' - z) by ring]
  exact (abs_add_le _ _).trans (add_le_add ((abs_sub _ _).trans (add_le_add hmap hx)) hz)

variable {I : Type*} [Fintype I]

/-- A rounded product with the shift pays the magnitude of the shift.
The sum enclosure is for the actual list of rounded products. -/
theorem folded_constant {a c p : I → ℝ} {u η k t σ : ℝ}
    (hprod : ∀ i, |p i - a i*c i| ≤ u * |a i*c i| + η)
    (hsum : |t - (k + ∑ i, p i)| ≤ σ) :
    |t - (k + value a c)| ≤ σ + ∑ i, (u * |a i| * |c i| + η) := by
  apply (abs_sub_le _ (k + ∑ i, p i) _).trans
  refine add_le_add hsum ?_
  rw [add_sub_add_left_eq_sub, value, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  simpa only [abs_mul, ← mul_assoc] using hprod i

/-- An affine residual includes the negative of the side in its constant.
The same data describe an affine objective in minimization units. -/
structure ShiftedForm (I : Type*) where
  a : I → ℝ
  k : ℝ
  t : ℝ
  original : (I → ℝ) → ℝ
  twin : (I → ℝ) → ℝ
  foldError : ℝ
  originalError : ℝ
  twinError : ℝ

def ShiftedForm.checked (f : ShiftedForm I) (c x z : I → ℝ) : Prop :=
  |f.t - (f.k + value f.a c)| ≤ f.foldError ∧
  |f.original x - (f.k + value f.a x)| ≤ f.originalError ∧
  |f.twin z - (f.t + value f.a z)| ≤ f.twinError

def ShiftedForm.budget (f : ShiftedForm I) (e : I → ℝ) :=
  f.originalError + f.twinError + f.foldError + ∑ i, |f.a i| * e i

/-- Pay the two evaluation errors, the rounded constant, and the
coordinate errors before comparing the two computed values. -/
theorem translated_affine {f : ShiftedForm I} {x z c e : I → ℝ}
    (hc : f.checked c x z) (hm : ∀ i, |z i - (x i - c i)| ≤ e i) :
    |f.twin z - f.original x| ≤ f.budget e := by
  obtain ⟨hfold, ho, ht⟩ := hc
  have h := value_error f.a (x := z) (k := fun i => x i - c i) hm
  have he : value f.a (fun i => x i - c i) = value f.a x - value f.a c := by
    simp only [value, mul_sub, sum_sub_distrib]
  rw [he] at h
  unfold ShiftedForm.budget
  exact abs_le.mpr ⟨by linarith only [(abs_le.mp hfold).1, (abs_le.mp ho).2,
    (abs_le.mp ht).1, (abs_le.mp h).1], by linarith only [(abs_le.mp hfold).2,
    (abs_le.mp ho).1, (abs_le.mp ht).2, (abs_le.mp h).2]⟩

/-- For an affine model, derive both coverage and the price comparison
from row thresholds and arithmetic checks. Bounds are included as rows. -/
theorem recentred_affine {R : Type*} {row : R → ShiftedForm I} {obj : ShiftedForm I}
    {A : Set (I → ℝ)} {τ τ' : R → ℝ} {e c : I → ℝ}
    (ht : ∀ j, τ j + (row j).budget e ≤ τ' j)
    (ha : ∀ x ∈ A, ∀ j, (row j).original x ≤ τ j)
    (hm : ∀ x ∈ A, ∃ z, (∀ i, |z i - (x i - c i)| ≤ e i) ∧
      obj.checked c x z ∧ ∀ j, (row j).checked c x z) :
    let S := {z | ∀ j, (row j).twin z ≤ τ' j}
    (∀ L B, (∀ z ∈ S, L ≤ obj.twin z) → B ≤ L - obj.budget e →
      ∀ x ∈ A, B ≤ obj.original x) ∧ (S = ∅ → A = ∅) := by
  intro S
  apply recentred_bound
  intro x hx
  obtain ⟨z, hz, ho, hr⟩ := hm x hx
  refine ⟨z, fun j => ?_, ?_⟩
  · linarith only [ha x hx j, ht j, (abs_le.mp (translated_affine (hr j) hz)).2]
  · linarith only [(abs_le.mp (translated_affine ho hz)).2]

/-- Moving a nonzero lower bound to zero shrinks a side-scaled
allowance. Some point passes both original bound tests and fails
the translated lower bound test even under exact subtraction. -/
theorem narrower_bound {l u α β : ℝ} (hl : l ≠ 0) (hu : l ≤ u)
    (ha : 0 ≤ α) (hb : 0 < β) :
    ∃ x, l - x ≤ α + β * |l| ∧ x - u ≤ α + β * |u| ∧
      α + β * |(0 : ℝ)| < 0 - (x - l) := by
  have h := mul_pos hb (abs_pos.mpr hl)
  refine ⟨l - (α + β * |l| / 2), ?_, ?_, ?_⟩
  · linarith only [h]
  · linarith only [h, ha, hu, mul_nonneg hb.le (abs_nonneg u)]
  · rw [abs_zero, mul_zero]
    linarith only [h]

end Translation

end Minlp.SafetyLifted
