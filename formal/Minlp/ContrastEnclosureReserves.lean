module

public import Minlp.ContrastAlgorithm

@[expose] public section

/-!
# Rational upper bounds for the pair and stencil reserves

In the appendix to `radial-contrast-bounds` the reserves M, L and Q are
evaluated at rational squared distances. For M and Q, use the rational
axis grid at the two known types of maximizing rays. This avoids interval
division by a potentially small quadratic coefficient. Only the stencil
requires a spacing certificate. Neither search requires convexity in
squared distance. For L, evaluate the profile directly at the midpoint.
-/

namespace Minlp.ContrastEnclosure
open Real Set RadialContrast RadialKernels ContrastAlgorithm ContrastBounds

def pairData (a b s : ℚ) : Data Unit :=
  ⟨{()}, a, b, fun _ => 1, fun _ => 1, 1, s⟩

def stencilData (a b s : ℚ) : Data Bool :=
  ⟨{true, false}, a, b, fun _ => 1, fun i => if i then 1 else -1, 2, s⟩

/-- Upper bound for M, the reserve in either direction of a pair. -/
def pairReserve (a b s ε : ℚ) : ℚ :=
  if s = 0 then 0 else ((pairData a b s).solve ε).U (ε/4)

/-- Upper bound for Q, the maximum centered second difference. -/
def upperReserve (a b s ε : ℚ) : ℚ :=
  if s = 0 then 0 else ((stencilData a b s).solve ε).U (ε/4)

/-- Upper bound for L, the magnitude of the stencil minimum. -/
def lowerReserve (a b s ε : ℚ) : ℚ :=
  if s = 0 then 0 else 2 * (1 - approx a b s (ε/8)) + ε/4

variable {a b s ε : ℚ}

/-- Reduce a known maximum on a ray to the rational grid certificate. -/
private theorem upper_bound {ι E : Type*} {p : Data ι} {d m : ℝ} (h : p.Valid)
    (hd : 0 < d) (hs : d^2 = p.d₂) (he : 0 < ε)
    (F : E → ℝ) (r : ℝ → E) (agree : ∀ x, F (r x) = p.f d x)
    (bound : ∀ z, F z ≤ m) (x : ℝ) (attain : F (r x) = m) :
    m ≤ ((p.solve ε).U (ε/4) : ℝ) ∧ ((p.solve ε).U (ε/4) : ℝ) < m + ε := by
  have hg : IsGreatest (range F) m := ⟨⟨_, attain⟩, by
    rintro _ ⟨z, rfl⟩
    exact bound z⟩
  obtain ⟨hl, hu, gap, _⟩ := Data.certificate h hd hs he F r agree
    (fun z => ⟨x, (bound z).trans_eq (attain.symm.trans (agree x))⟩)
  rw [hg.csSup_eq] at hl hu
  have hw : ((p.solve ε).U (ε/4) : ℝ) - (p.solve ε).L < ε := by exact_mod_cast gap
  exact ⟨hu, by linarith only [hl, hw]⟩

variable {E : Type*} [NormedAddCommGroup E]

theorem pairReserve_spec [NormedSpace ℝ E] (h : Parameters a b)
    (p q : E) (hs : ‖p-q‖^2 = s) (he : 0 < ε) :
    ∃ M : ℝ, range (pair a b p q) = Icc (-M) M ∧
      M ≤ pairReserve a b s ε ∧ (pairReserve a b s ε : ℝ) < M + ε := by
  by_cases h0 : p = q
  · subst p
    have hz : s = 0 := by simpa using hs.symm
    refine ⟨0, ?_, ?_⟩
    · simp [coincident]
    simp [pairReserve, hz, he]
  have hd := norm_sub_pos_iff.mpr h0
  have hp : 0 < s := by exact_mod_cast hs ▸ sq_pos_of_pos hd
  obtain ⟨r, hr, _, _, hrange⟩ := pair_range h p q hd
  refine ⟨_, hrange, ?_⟩
  rw [pairReserve, ite_eq_right hp.ne']
  have hv : (pairData a b s).Valid := ⟨h, hp, by simp [pairData], by simp [pairData]⟩
  refine upper_bound hv hd hs he (pair a b p q) (fun x => q + x • (p-q)) ?_
    (fun z => (show pair a b p q z ∈ Icc _ _ from hrange ▸ mem_range_self z).2)
    (1+r/‖p-q‖) ?_
  · intro x
    have hx : q + x • (p-q) - p = (x-1) • (p-q) := by
      rw [sub_smul, one_smul]
      abel
    rw [pair, hx, add_sub_cancel_left, norm_smul, norm_smul]
    simp [Data.f, pairData, line, norm_eq_abs, mul_comm]
  · rw [add_smul, one_smul, ← add_assoc, add_sub_cancel, ray _ _ _ _ hr.le hd]

private theorem lower_bound (h : Parameters a b) {d : ℝ} (hd : 0 < d)
    (hs : d^2 = s) (he : 0 < ε) :
    2*(1-profile a b d) ≤ lowerReserve a b s ε ∧
      (lowerReserve a b s ε : ℝ) < 2*(1-profile a b d) + ε := by
  have hp : 0 < s := by exact_mod_cast hs ▸ sq_pos_of_pos hd
  have ha := abs_le.mp (approx_spec a b s (ε/8) h hp.le (by positivity))
  rw [← hs, Real.sqrt_sq hd.le] at ha
  rw [lowerReserve, ite_eq_right hp.ne']
  push_cast at ha ⊢
  have he' : (0 : ℝ) < ε := by exact_mod_cast he
  constructor <;> linarith

theorem stencilReserves_spec [InnerProductSpace ℝ E] (h : Parameters a b)
    (v : E) (hs : ‖v‖^2 = s) (hspace : P a b 0 ≤ P a b ‖v‖) (he : 0 < ε) :
    ∃ L Q : ℝ, range (stencil a b v) = Icc (-L) Q ∧
      L ≤ lowerReserve a b s ε ∧ (lowerReserve a b s ε : ℝ) < L + ε ∧
      Q ≤ upperReserve a b s ε ∧ (upperReserve a b s ε : ℝ) < Q + ε := by
  by_cases h0 : v = 0
  · subst v
    have hz : s = 0 := by simpa using hs.symm
    refine ⟨0, 0, ?_, ?_⟩
    · ext x
      simp [mem_range, zero_stencil, eq_comm]
    simp [lowerReserve, upperReserve, hz, he]
  have hd := norm_pos_iff.mpr h0
  have hp : 0 < s := by exact_mod_cast hs ▸ sq_pos_of_pos hd
  obtain ⟨u, _, _, _, hrange, hmax⟩ := stencil_range h v hd hspace
  obtain ⟨hl, hl'⟩ := lower_bound h hd hs he
  refine ⟨_, exterior a b ‖v‖ u, hrange.trans ?_, hl, hl', ?_⟩
  · rw [show -(2*(1-profile a b ‖v‖)) = 2*(profile a b ‖v‖-1) by ring]
  rw [upperReserve, ite_eq_right hp.ne']
  have hv : (stencilData a b s).Valid :=
    ⟨h, hp, by simp [stencilData], by simp [stencilData]⟩
  refine upper_bound hv hd hs he (stencil a b v) (fun x => x • v) ?_
    (fun z => (show stencil a b v z ∈ Icc _ _ from hrange ▸ mem_range_self z).2)
    ((u+‖v‖)/‖v‖) ((hmax _).mpr (.inl rfl))
  intro x
  rw [stencil, show x • v - v = (x-1) • v by rw [sub_smul, one_smul],
    show x • v + v = (x+1) • v by rw [add_smul, one_smul],
    norm_smul, norm_smul, norm_smul]
  simp [Data.f, stencilData, line, norm_eq_abs, mul_comm, sub_neg_eq_add]

/-- With a displaced center, combine a stencil and two copies of a
pair. Evaluating both at tolerance ε/3 keeps the total rounding loss
below ε on each side of the resulting affine row. -/
theorem displaced_reserves [InnerProductSpace ℝ E] {e : ℚ} (h : Parameters a b)
    (m c v : E) (hs : ‖v‖^2 = s) (hc : ‖c-m‖^2 = e)
    (hspace : P a b 0 ≤ P a b ‖v‖) (he : 0 < ε) :
    let lo := lowerReserve a b s (ε/3) + 2 * pairReserve a b e (ε/3)
    let hi := upperReserve a b s (ε/3) + 2 * pairReserve a b e (ε/3)
    ∃ L Q M : ℝ, range (stencil a b v) = Icc (-L) Q ∧ range (pair a b c m) = Icc (-M) M ∧
      (lo : ℝ) < L + 2*M + ε ∧ (hi : ℝ) < Q + 2*M + ε ∧
      ∀ z : E, profile a b ‖z-(m+v)‖ + profile a b ‖z-(m-v)‖ - 2*profile a b ‖z-c‖ ∈
        Icc (-(lo : ℝ)) (hi : ℝ) := by
  have hδ : 0 < ε/3 := by positivity
  obtain ⟨L, Q, hS, hl, hl', hq, hq'⟩ := stencilReserves_spec h v hs hspace hδ
  obtain ⟨M, hP, hm, hm'⟩ := pairReserve_spec h c m hc hδ
  refine ⟨L, Q, M, hS, hP, ?_, ?_, ?_⟩
  · push_cast at hl' hm' ⊢
    linarith only [hl', hm']
  · push_cast at hq' hm' ⊢
    linarith only [hq', hm']
  intro z
  have hv := mem_range_self (f := stencil a b v) (z-m)
  have hz := mem_range_self (f := pair a b c m) z
  rw [hS, stencil] at hv
  rw [hP, pair] at hz
  rw [← sub_sub, show z-(m-v) = z-m+v by abel]
  push_cast
  exact Icc_subset_Icc (by linarith only [hl, hm]) (by linarith only [hq, hm])
    (displaced hv hz)

end Minlp.ContrastEnclosure
