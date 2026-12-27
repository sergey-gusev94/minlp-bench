module

public import Minlp.ContrastBounds
public import Mathlib.Order.Monotone.Union

@[expose] public section

/-!
# Comparing the radial contrast bounds

The pair reserve strictly improves the global derivative bound. The
triple reserves improve the two-pair relaxation even with a small
displacement of the midpoint. Approximation errors in individual kernel
values enter only through the absolute coefficients of a row.
-/

noncomputable section
namespace Minlp.ContrastAlgorithm
open Real Set RadialKernels RadialContrast ContrastBounds

variable {a b d : ℝ}

/-- The negative derivative of the radial profile. -/
def speed (a b r : ℝ) := -(r * P a b r)

private theorem speed_max (h : Parameters a b) :
    ∃ t > 0, ∀ x ∈ Ici 0, x ≠ t → speed a b x < speed a b t := by
  let p : Quadratic ℝ := ⟨a^2*b, a*(a^2-4*b), -(a^2-2*b)⟩
  obtain ⟨t, ht, _, hneg, hpos⟩ := root_sign p (mul_pos (sq_pos_of_pos h.ha) h.hb)
    (neg_lt_zero.mpr h.hA)
  have deriv_speed (x : ℝ) :
      HasDerivAt (speed a b) (-p.eval x * exp (-(a*x))) x := by
    convert! ((hasDerivAt_id' x).mul (d_P a b x)).neg using 1
    unfold p Quadratic.eval P P'
    ring
  have hc : Continuous (speed a b) :=
    continuous_iff_continuousAt.mpr fun x => (deriv_speed x).continuousAt
  refine ⟨t, ht, ?_⟩
  intro x hx hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have rise : StrictMonoOn (speed a b) (Icc 0 t) := by
      apply strictMonoOn_of_deriv_pos (convex_Icc _ _) hc.continuousOn
      rw [interior_Icc]
      intro y hy
      rw [(deriv_speed y).deriv]
      exact mul_pos (neg_pos.mpr (hneg y ⟨hy.1.le, hy.2⟩)) (exp_pos _)
    exact rise ⟨hx, hlt.le⟩ (right_mem_Icc.mpr ht.le) hlt
  · have fall : StrictAntiOn (speed a b) (Ici t) := by
      apply strictAntiOn_of_deriv_neg (convex_Ici _) hc.continuousOn
      rw [interior_Ici]
      intro y hy
      rw [(deriv_speed y).deriv]
      exact mul_neg_of_neg_of_pos (neg_lt_zero.mpr (hpos y hy)) (exp_pos _)
    exact fall self_mem_Ici (mem_Ici.mpr hgt.le) hgt

/-- Every positive separation improves strictly on the clipped global
derivative estimate, including at the optimal pair radius. -/
theorem strict_pair_bound (h : Parameters a b) :
    ∃ L ≤ L₀ a b, IsGreatest (speed a b '' Ici 0) L ∧
      ∀ d > 0, ∀ r ≥ 0, difference a b d r < min 1 (L*d) := by
  obtain ⟨t, ht, peak⟩ := speed_max h
  let L := speed a b t
  refine ⟨L, (neg_le_abs _).trans (derivative_bound h ht.le), ⟨⟨t, ht.le, rfl⟩, ?_⟩, ?_⟩
  · rintro _ ⟨x, hx, rfl⟩
    rcases eq_or_ne x t with rfl | hn
    · exact le_rfl
    · exact (peak x hx hn).le
  intro d hd r hr
  let f := fun x => profile a b x + L*x
  have deriv_f (x : ℝ) : HasDerivAt f (x*P a b x + L) x :=
    (d_profile a b x).add (hasDerivAt_id' x |>.const_mul L |>.congr_deriv (by ring))
  have hc : Continuous f := continuous_iff_continuousAt.mpr fun x => (deriv_f x).continuousAt
  have rise (x : ℝ) (hx : 0 ≤ x) (hn : x ≠ t) : 0 < deriv f x := by
    rw [(deriv_f x).deriv, add_comm]
    exact neg_lt_iff_pos_add.mp (peak x hx hn)
  have left : StrictMonoOn f (Icc 0 t) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc _ _) hc.continuousOn
    rw [interior_Icc]
    exact fun x hx => rise x hx.1.le hx.2.ne
  have right : StrictMonoOn f (Ici t) := by
    apply strictMonoOn_of_deriv_pos (convex_Ici _) hc.continuousOn
    rw [interior_Ici]
    exact fun x hx => rise x (ht.trans hx).le (mem_Ioi.mp hx).ne'
  have mono := left.union right (isGreatest_Icc ht.le) isLeast_Ici
  have mem (x : ℝ) (hx : 0 ≤ x) : x ∈ Icc 0 t ∪ Ici t :=
    (le_total x t).imp (fun e => ⟨hx, e⟩) id
  have hr' := add_pos_of_nonneg_of_pos hr hd
  have hlt := mono (mem r hr) (mem _ hr'.le) (lt_add_of_pos_right _ hd)
  refine lt_min ?_ ?_
  · have hu := (decreasing h).antitoneOn self_mem_Ici (mem_Ici.mpr hr) hr
    have hp : 0 < profile a b (r+d) := by
      have ha := h.ha
      have hb := h.hb
      unfold profile
      positivity
    have h0 : profile a b 0 = 1 := by simp [profile]
    unfold difference
    linarith
  · unfold f at hlt
    unfold difference
    linarith only [hlt]

/-- At the unique positive roots, both exact reserves beat the
two-pair bound. The upper reserve even beats the single-pair bound. -/
theorem strict_reserves (h : Parameters a b) (hd : 0 < d) (hs : P a b 0 ≤ P a b d)
    {r u : ℝ} (hr : 0 < r) (her : (pairPoly a b d).eval r = 0)
    (hu : 0 < u) (heu : (stencilPoly a b d).eval u = 0) :
    let M := difference a b d r
    let L := 2*(1 - profile a b d)
    let Q := exterior a b d u
    0 < L ∧ L < 2*M ∧ 0 < Q ∧ Q < M := by
  obtain ⟨r', _, _, uniqueR, peakR⟩ := pair_peak h hd
  obtain ⟨u', _, _, uniqueU, peakU⟩ := exterior_peak h hd hs
  obtain rfl := uniqueR r hr her
  obtain rfl := uniqueU u hu heu
  have pos (x : ℝ) (hx : 0 ≤ x) : 0 < difference a b d x :=
    sub_pos.mpr (decreasing h (mem_Ici.mpr hx) (mem_Ici.mpr (add_nonneg hx hd.le))
      (lt_add_of_pos_right _ hd))
  have cmp (x : ℝ) (hx : 0 ≤ x) : difference a b d x ≤ difference a b d r := by
    rcases eq_or_ne x r with rfl | hn
    · exact le_rfl
    · exact (peakR x hx hn).le
  have split (x : ℝ) :
      exterior a b d x = difference a b d x - difference a b d (x+d) := by
    unfold exterior difference
    rw [show x+d+d = x+2*d by ring]
    ring
  have hp : 0 < exterior a b d r := by
    rw [split]
    exact sub_pos.mpr (peakR _ (mem_Ici.mpr (add_pos hr hd).le) (lt_add_of_pos_right r hd).ne')
  have h0 : difference a b d 0 = 1 - profile a b d := by simp [difference, profile]
  dsimp only
  rw [← h0]
  refine ⟨mul_pos (by norm_num) (pos 0 le_rfl),
    mul_lt_mul_of_pos_left (peakR 0 self_mem_Ici hr.ne) (by norm_num), ?_, ?_⟩
  · rcases eq_or_ne r u with rfl | hn
    · exact hp
    · exact hp.trans (peakU _ hr.le hn)
  · rw [split]
    exact (sub_lt_self _ (pos _ (add_pos hu hd).le)).trans_le (cmp u hu.le)

/-- The relaxation allows every value between the two-pair bounds.
The outer pair row is also satisfied by the witnesses. -/
theorem relaxation {M N x : ℝ} (hM : M ∈ Icc (0 : ℝ) 1) (hN : 0 ≤ N) :
    x ∈ Icc (-(2*M)) (2*M) ↔
      ∃ p ∈ Icc (0 : ℝ) 1, ∃ q ∈ Icc (0 : ℝ) 1, ∃ c ∈ Icc (0 : ℝ) 1,
        |p-c| ≤ M ∧ |q-c| ≤ M ∧ |p-q| ≤ N ∧ p+q-2*c = x := by
  constructor
  · rintro ⟨hl, hu⟩
    have ha : |x/2| ≤ M := abs_le.mpr ⟨by linarith, by linarith⟩
    rcases le_total 0 x with hx | hx
    · have hp : x/2 ∈ Icc (0 : ℝ) 1 := ⟨by linarith, by linarith [hM.2]⟩
      refine ⟨_, hp, _, hp, 0, left_mem_Icc.mpr zero_le_one, ?_⟩
      simp only [sub_zero, sub_self, abs_zero]
      exact ⟨ha, ha, hN, by ring⟩
    · have hp : 1+x/2 ∈ Icc (0 : ℝ) 1 := ⟨by linarith [hM.2], by linarith⟩
      refine ⟨_, hp, _, hp, 1, right_mem_Icc.mpr zero_le_one, ?_⟩
      simp only [add_sub_cancel_left, sub_self, abs_zero]
      exact ⟨ha, ha, hN, by ring⟩
  · rintro ⟨p, _, q, _, c, _, hp, hq, _, rfl⟩
    obtain ⟨hp₁, hp₂⟩ := abs_le.mp hp
    obtain ⟨hq₁, hq₂⟩ := abs_le.mp hq
    exact ⟨by linarith, by linarith⟩

/-- Compare a displaced row to any certified upper bounds for the two
actual pair contrasts. Both the sharp midpoint correction and its
Lipschitz majorant strictly improve the combined pair bound. -/
theorem displaced_improvement {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (h : Parameters a b) (hd : 0 < d) (p q c m : E) (hp : ‖p-m‖ = d) (hq : ‖q-m‖ = d)
    {U V R r : ℝ} (hU : ∀ z, pair a b p c z ≤ U) (hV : ∀ z, pair a b q c z ≤ V)
    (hr : 0 ≤ r) (hgap : 4 * L₀ a b * ‖c-m‖ < 2 * difference a b d r - R) :
    R + 2 * (L₀ a b * ‖c-m‖) < U + V ∧
      ∀ s ≥ 0, R + 2 * difference a b ‖c-m‖ s < U + V := by
  have bound (x : E) (hx : ‖x-m‖ = d) (B : ℝ) (hb : ∀ z, pair a b x c z ≤ B) :
      difference a b d r ≤ B + L₀ a b * ‖c-m‖ := by
    let z := x + (r/‖x-m‖) • (x-m)
    have he : pair a b x m z = difference a b d r := by
      rw [ray a b x m hr (by rwa [hx]), hx]
    have hcm : pair a b c m z ≤ L₀ a b * ‖c-m‖ := by
      apply (le_abs_self _).trans
      refine (profile_lipschitz h (norm_nonneg _) (norm_nonneg _)).trans ?_
      refine mul_le_mul_of_nonneg_left ?_ (L₀_pos h).le
      simpa only [sub_sub_sub_cancel_left, norm_sub_rev m c] using
        abs_norm_sub_norm_le (z-c) (z-m)
    rw [← he, show pair a b x m z = pair a b x c z + pair a b c m z by unfold pair; ring]
    exact add_le_add (hb z) hcm
  have hi : R + 2 * (L₀ a b * ‖c-m‖) < U + V := by
    linarith only [bound p hp U hU, bound q hq V hV, hgap]
  refine ⟨hi, ?_⟩
  intro s hs
  have hle := profile_lipschitz h hs (add_nonneg hs (norm_nonneg (c-m)))
  rw [show s-(s+‖c-m‖) = -‖c-m‖ by ring, abs_neg, abs_of_nonneg (norm_nonneg _)] at hle
  exact lt_of_le_of_lt (add_le_add le_rfl
    (mul_le_mul_of_nonneg_left ((le_abs_self _).trans hle) (by norm_num))) hi

/-- A signed row remains valid for approximate kernel auxiliaries after
subtracting the absolute-coefficient weighted error. -/
theorem auxiliary {ι : Type*} (I : Finset ι) (c k y ε : ι → ℝ) {ℓ : ℝ}
    (hrow : ℓ ≤ ∑ i ∈ I, c i * k i) (herr : ∀ i ∈ I, |y i - k i| ≤ ε i) :
    ℓ - ∑ i ∈ I, |c i| * ε i ≤ ∑ i ∈ I, c i * y i := by
  rw [sub_le_iff_le_add, ← Finset.sum_add_distrib]
  refine hrow.trans (Finset.sum_le_sum ?_)
  intro i hi
  rw [add_comm, ← sub_le_iff_le_add, ← mul_sub]
  apply (le_abs_self _).trans
  rw [abs_mul, abs_sub_comm]
  exact mul_le_mul_of_nonneg_left (herr i hi) (abs_nonneg _)

section Axis
variable {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (I : Finset ι) (α t : ι → ℝ) (β : ℝ) (q w : E)

/-- Radius preservation restricts the axis search exactly to the
corresponding segment when the feasible set is a closed ball. -/
theorem axis_ball (k : ℝ → ℝ) (hα : ∀ i ∈ I, 0 ≤ α i) (hw : 0 < ‖w‖)
    (hk : ConvexOn ℝ (Ici 0) (fun x => k (√x))) (R : ℝ) :
    let F := total I α t β q w k
    upperBounds (F '' {z | ‖z-q‖ ≤ R}) =
      upperBounds ((fun x : ℝ => F (q+x • w)) '' {x | |x| * ‖w‖ ≤ R}) := by
  intro F
  ext B
  constructor
  · rintro hb _ ⟨x, hx, rfl⟩
    exact hb ⟨q+x • w, by simpa [norm_smul] using hx, rfl⟩
  · rintro hb _ ⟨z, hz, rfl⟩
    obtain ⟨x, hdist, hx⟩ := axis I α t β q w k hα hw hk z
    refine hx.trans (hb ⟨x, ?_, rfl⟩)
    simpa [norm_smul] using (hdist.le.trans hz)

private theorem unit_profile (h : Parameters a b) (x : ℝ) (hx : 0 ≤ x) :
    0 < profile a b x ∧ profile a b x ≤ 1 := by
  have ha := h.ha
  have hb := h.hb
  refine ⟨by unfold profile; positivity, ?_⟩
  simpa [profile] using (decreasing h).antitoneOn self_mem_Ici (mem_Ici.mpr hx) hx

/-- A positive supremum is attained on the center line. If all centers
coincide, the supremum is explicit and a strict excess of negative mass
prevents attainment. -/
theorem attainment (h : Parameters a b) (hconv : 3*b ≤ a^2)
    (hα : ∀ i ∈ I, 0 ≤ α i) (hβ : 0 ≤ β) (hw : 0 < ‖w‖) :
    let F := total I α t β q w (profile a b)
    let S := sSup (range F)
    let c := (∑ i ∈ I, α i) - β
    0 ≤ S ∧ (0 < S → ∃ x : ℝ, F (q + x • w) = S) ∧
      ((∀ i ∈ I, t i = 0) → S = max 0 c ∧ (c < 0 → ∀ z, F z < S)) := by
  intro F S c
  have bounded : BddAbove (range F) := by
    refine ⟨∑ i ∈ I, α i, ?_⟩
    rintro _ ⟨z, rfl⟩
    refine (sub_le_self _ (mul_nonneg hβ (unit_profile h _ (norm_nonneg _)).1.le)).trans
      (Finset.sum_le_sum ?_)
    intro i hi
    exact mul_le_of_le_one_right (hα i hi) (unit_profile h _ (norm_nonneg _)).2
  have ub (z : E) : F z ≤ S := le_csSup bounded (mem_range_self z)
  have tail {η : ℚ} (hη : 0 < η) :
      ∃ R : ℝ, 0 < R ∧ ∀ x : ℝ, R ≤ |x| → |F (q+x • w)| ≤ η := by
    obtain ⟨R, hR, hd⟩ := exists_radius I α t β h hw hα hβ hη
    refine ⟨R, by exact_mod_cast hR, ?_⟩
    intro x hx
    unfold F
    rw [line_value]
    exact hd x hx
  have nonneg : 0 ≤ S := by
    by_contra! hn
    obtain ⟨η, hη, hη'⟩ := exists_rat_btwn (neg_pos.mpr hn)
    obtain ⟨R, hR, ht⟩ := tail (by exact_mod_cast hη : 0 < η)
    linarith only [(abs_le.mp (ht R (le_abs_self _))).1, ub (q+R • w), hη']
  refine ⟨nonneg, ?_, ?_⟩
  · intro hs
    obtain ⟨η, hη, hη'⟩ := exists_rat_btwn hs
    obtain ⟨R, hR, ht⟩ := tail (by exact_mod_cast hη : 0 < η)
    have hc : Continuous (fun x : ℝ => F (q+x • w)) := by
      unfold F total profile
      fun_prop
    obtain ⟨x, _, hx⟩ := isCompact_Icc.exists_isMaxOn
      (nonempty_Icc.mpr (neg_le_self hR.le)) hc.continuousOn
    have hs' : S ≤ max (η : ℝ) (F (q+x • w)) := by
      apply csSup_le (range_nonempty F)
      rintro _ ⟨z, rfl⟩
      obtain ⟨y, _, hy⟩ := axis I α t β q w _ hα hw ((convex_iff h).mpr hconv) z
      apply hy.trans
      rcases le_total R |y| with hbig | hsmall
      · exact le_max_of_le_left ((le_abs_self _).trans (ht y hbig))
      · exact le_max_of_le_right (hx (abs_le.mp hsmall))
    exact ⟨x, (ub _).antisymm ((le_max_iff.mp hs').resolve_left hη'.not_ge)⟩
  · intro he
    have eq (z : E) : F z = c * profile a b ‖z-q‖ := by
      unfold F total c
      rw [sub_mul, Finset.sum_mul]
      congr 1
      apply Finset.sum_congr rfl
      intro i hi
      rw [he i hi, zero_smul, add_zero]
    have hc : c ≤ S := by simpa [eq, profile] using ub q
    refine ⟨le_antisymm (csSup_le (range_nonempty F) ?_) (max_le nonneg hc), ?_⟩
    · rintro _ ⟨z, rfl⟩
      rw [eq]
      have hu := unit_profile h _ (norm_nonneg (z-q))
      rcases le_total c 0 with hn | hp
      · exact le_max_of_le_left (mul_nonpos_of_nonpos_of_nonneg hn hu.1.le)
      · exact le_max_of_le_right (mul_le_of_le_one_right hp hu.2)
    · intro hn z
      rw [eq]
      exact (mul_neg_of_neg_of_pos hn (unit_profile h _ (norm_nonneg _)).1).trans_le nonneg

end Axis
end Minlp.ContrastAlgorithm
