module

public import Minlp.RadialContrast
public import Minlp.ScalarCover

@[expose] public section

/-!
# Rational brackets for a radial contrast

The last proposition of `report/theory/radial-contrast-bounds/method.tex`.
A finite rational table suffices to bound the full-space supremum, even
when no maximizer exists. The bounds are computed from rational data.
Enclosure validity is a mathematical hypothesis of the table checker.
The existence proof does not implement transcendental interval arithmetic.
-/

namespace Minlp.ContrastBounds
open Real Set RadialKernels RadialContrast

/-- A uniform grid with n subintervals and both endpoints. -/
def grid (R : ℚ) (n : ℕ) : Finset ℚ :=
  (Finset.range (n+1)).image fun j : ℕ => -R + 2*R*j/n

theorem endpoint (R : ℚ) (n : ℕ) : -R ∈ grid R n :=
  Finset.mem_image.mpr ⟨0, Finset.mem_range.mpr (Nat.succ_pos _), by simp⟩

/-- Rounding the normalized coordinate to the nearest integer yields
half the grid spacing as the covering radius. -/
theorem grid_cover {R : ℚ} {n : ℕ} (hR : 0 < R) (hn : 0 < n)
    (x : ℝ) (hx : |x| ≤ R) : ∃ u ∈ grid R n, |x - u| ≤ (R : ℝ)/n := by
  have hr : 0 < (R : ℝ) := by exact_mod_cast hR
  have hN : 0 < (n : ℝ) := by exact_mod_cast hn
  let y := (x+R)*n/(2*R)
  have hy : 0 ≤ y := div_nonneg (mul_nonneg (by linarith [(abs_le.mp hx).1]) hN.le)
    (by positivity)
  have hny : y ≤ n := by
    apply (div_le_iff₀ (by positivity : 0 < 2*(R : ℝ))).mpr
    linarith only [mul_le_mul_of_nonneg_right (abs_le.mp hx).2 hN.le]
  let j := ⌊y + 1/2⌋₊
  have hj : (j : ℝ) ≤ y + 1/2 := Nat.floor_le (by positivity)
  have hj' : y + 1/2 < (j : ℝ) + 1 := Nat.lt_floor_add_one _
  have hjn : j < n+1 := by
    exact_mod_cast (show (j : ℝ) < n+1 by linarith)
  refine ⟨_, Finset.mem_image.mpr ⟨j, Finset.mem_range.mpr hjn, rfl⟩, ?_⟩
  push_cast
  have he : y * (2*R) = (x+R)*n := div_mul_cancel₀ _ (by positivity)
  rw [abs_sub_le_iff]
  constructor <;> field_simp <;>
    linarith only [he, mul_le_mul_of_nonneg_right hj hr.le, mul_lt_mul_of_pos_right hj' hr]

/-- Only values on the finite grid are used. -/
structure Table where
  R : ℚ
  n : ℕ
  lo : ℚ → ℚ
  hi : ℚ → ℚ

namespace Table
variable (T : Table)

theorem nonempty : (grid T.R T.n).Nonempty := ⟨_, endpoint _ _⟩

def L := (grid T.R T.n).sup' T.nonempty T.lo

def U (η : ℚ) := max η ((grid T.R T.n).sup' T.nonempty T.hi + η)

def winners := (grid T.R T.n).filter fun u => T.lo u = T.L

theorem winners_nonempty : T.winners.Nonempty := by
  obtain ⟨u, hu, eq⟩ := Finset.exists_mem_eq_sup' T.nonempty T.lo
  exact ⟨u, Finset.mem_filter.mpr ⟨hu, eq.symm⟩⟩

/-- Choose the largest grid coordinate in case of ties. -/
def point := T.winners.max' T.winners_nonempty

theorem point_spec : T.point ∈ grid T.R T.n ∧ T.lo T.point = T.L :=
  Finset.mem_filter.mp (Finset.max'_mem _ T.winners_nonempty)

def Encloses (f : ℝ → ℝ) (η : ℚ) :=
  ∀ u ∈ grid T.R T.n, f u ∈ Icc (T.lo u : ℝ) (T.hi u) ∧ T.hi u - T.lo u ≤ η

/-- The tail estimate at the left endpoint prevents a spurious gap
when the supremum is approached only at infinity. -/
theorem bound {f : ℝ → ℝ} {η : ℚ} {J : ℝ}
    (hR : 0 < T.R) (hn : 0 < T.n) (hJ : 0 ≤ J)
    (lip : ∀ x y, |f x - f y| ≤ J * |x-y|)
    (tail : ∀ x : ℝ, T.R ≤ |x| → |f x| ≤ η)
    (step : J * (T.R / (T.n : ℝ)) ≤ η) (ev : T.Encloses f η) :
    (T.L : ℝ) ≤ f T.point ∧ (∀ x, f x ≤ T.U η) ∧ T.U η - T.L ≤ 3*η := by
  refine ⟨?_, ?_, ?_⟩
  · rw [← T.point_spec.2]
    exact (ev _ T.point_spec.1).1.1
  · intro x
    rcases le_total (T.R : ℝ) |x| with hx | hx
    · exact (le_abs_self _).trans ((tail x hx).trans (by exact_mod_cast
        (le_max_left η ((grid T.R T.n).sup' T.nonempty T.hi + η))))
    let cell (v : ℚ) := {y : ℝ | |y - v| ≤ (T.R : ℝ)/T.n}
    let b (v : ℚ) := -((T.hi v : ℝ) + η)
    have hs := ScalarCover.upper_support T.nonempty {y : ℝ | |y| ≤ T.R} cell f
      (fun _ => 0) b (grid_cover hR hn) (by
        intro v hv y _ hy
        have hnear := (le_abs_self _).trans ((lip y v).trans
          ((mul_le_mul_of_nonneg_left hy hJ).trans step))
        unfold b
        linarith only [hnear, (ev v hv).1.2]) (x := x) hx
    have hb : -(T.U η : ℝ) ≤ (grid T.R T.n).inf' T.nonempty b := by
      apply Finset.le_inf'
      intro v hv
      unfold b
      apply neg_le_neg
      exact_mod_cast (add_le_add_left (Finset.le_sup' T.hi hv) η).trans (le_max_right _ _)
    linarith only [hs,hb]
  · have hleft : -(η : ℝ) ≤ f ((-T.R : ℚ) : ℝ) :=
      (abs_le.mp (tail _ (by simp [abs_of_pos (show 0 < (T.R : ℝ) by exact_mod_cast hR)]))).1
    have hη : -η ≤ T.hi (-T.R) := by exact_mod_cast hleft.trans (ev _ (endpoint _ _)).1.2
    rw [sub_le_iff_le_add, U]
    apply max_le
    · have hl : T.lo (-T.R) ≤ T.L := Finset.le_sup' T.lo (endpoint _ _)
      linarith only [hl,hη,(ev _ (endpoint _ _)).2]
    · obtain ⟨v,hv,eqv⟩ := Finset.exists_mem_eq_sup' T.nonempty T.hi
      rw [eqv]
      have hl : T.lo v ≤ T.L := Finset.le_sup' T.lo hv
      have he : 0 ≤ η := by exact_mod_cast (show (0 : ℝ) ≤ η from
        (abs_nonneg _).trans (tail T.R (le_abs_self _)))
      linarith only [hl,he,(ev _ hv).2]

end Table

noncomputable section

variable {a b r s : ℝ}

def L₀ (a b : ℝ) := max ((a^2-2*b)/a) (2*b/a)

theorem L₀_pos (h : Parameters a b) : 0 < L₀ a b :=
  (div_pos h.hA h.ha).trans_le (le_max_left _ _)

/-- Bound the linear and quadratic terms separately by the corresponding
terms of the exponential series, using the same multiplier. -/
theorem derivative_bound (h : Parameters a b) (hr : 0 ≤ r) :
    |r * P a b r| ≤ L₀ a b := by
  have hc := L₀_pos h
  have ha := h.ha
  have hb := h.hb
  have h₁ : a^2-2*b ≤ L₀ a b * a :=
    (div_le_iff₀ ha).mp (le_max_left _ _)
  have h₂ : 2*b ≤ L₀ a b * a :=
    (div_le_iff₀ ha).mp (le_max_right _ _)
  unfold P
  rw [abs_mul, abs_of_nonneg hr, abs_mul, abs_of_pos (exp_pos _),
    abs_of_nonpos (by linarith only [h.hA, mul_nonneg (mul_pos ha hb).le hr] :
      2*b - a^2 - a*b*r ≤ 0), exp_neg, ← mul_assoc, ← div_eq_mul_inv,
    div_le_iff₀ (exp_pos _)]
  have ht := mul_le_mul_of_nonneg_left
    (quadratic_le_exp_of_nonneg (mul_nonneg ha.le hr)) hc.le
  linarith only [hc, ht, mul_le_mul_of_nonneg_right h₁ hr,
    mul_le_mul_of_nonneg_right h₂ (mul_nonneg ha.le (sq_nonneg r))]

theorem profile_lipschitz (h : Parameters a b) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    |profile a b r - profile a b s| ≤ L₀ a b * |r-s| := by
  have aux (x y : ℝ) (hx : 0 ≤ x) (hxy : x ≤ y) :
      |profile a b y - profile a b x| ≤ L₀ a b * |y-x| := by
    rw [abs_of_nonneg (sub_nonneg.mpr hxy)]
    simpa only [Real.norm_eq_abs] using norm_image_sub_le_of_norm_deriv_le_segment'
      (a := x) (b := y) (C := L₀ a b) (f' := fun t => t * P a b t)
      (fun t _ => (d_profile a b t).hasDerivWithinAt)
      (fun _ ht => Real.norm_eq_abs _ ▸ derivative_bound h (hx.trans ht.1))
      y (right_mem_Icc.mpr hxy)
  rcases le_total s r with hsr | hrs
  · exact aux s r hs hsr
  · rw [abs_sub_comm, abs_sub_comm r]
    exact aux r s hr hrs

def tailConstant (a b : ℝ) := 24*(1+a+b)/a^4

/-- The fourth Taylor term controls both tails of the quadratic profile. -/
theorem profile_tail (h : Parameters a b) (hr : 1 ≤ r) :
    |profile a b r| ≤ tailConstant a b / r^2 := by
  have ha := h.ha
  have hb := h.hb
  have hr' : 0 < r := zero_lt_one.trans_le hr
  have hp : 1 + a*r + b*r^2 ≤ (1+a+b)*r^2 := by
    have hsq : r ≤ r^2 := by nlinarith only [hr]
    linarith only [hr, hsq, mul_le_mul_of_nonneg_left hsq ha.le]
  have he := pow_div_factorial_le_exp (a*r) (mul_pos ha hr').le 4
  norm_num at he
  unfold profile tailConstant
  rw [abs_of_pos (by positivity), exp_neg, ← div_eq_mul_inv]
  calc
    _ ≤ ((1+a+b)*r^2)/((a*r)^4/24) := div_le_div₀ (by positivity) hp (by positivity) he
    _ = _ := by field_simp

variable {ι : Type*} (I : Finset ι) (α t : ι → ℝ) (β : ℝ)

def weight := (∑ i ∈ I, α i) + β

/-- The scalar function on an axis with direction norm D. -/
def line (a b D x : ℝ) :=
  (∑ i ∈ I, α i * profile a b (D * |x-t i|)) - β * profile a b (D * |x|)

private theorem weighted (hα : ∀ i ∈ I, 0 ≤ α i) (hβ : 0 ≤ β)
    (g : ι → ℝ) (c M : ℝ) (hg : ∀ i ∈ I, |g i| ≤ M) (hc : |c| ≤ M) :
    |(∑ i ∈ I, α i * g i) - β*c| ≤ weight I α β * M := by
  rw [weight, add_mul, Finset.sum_mul]
  refine (abs_sub _ _).trans (add_le_add ((Finset.abs_sum_le_sum_abs _ _).trans ?_) ?_)
  · apply Finset.sum_le_sum
    intro i hi
    rw [abs_mul, abs_of_nonneg (hα i hi)]
    exact mul_le_mul_of_nonneg_left (hg i hi) (hα i hi)
  · rw [abs_mul, abs_of_nonneg hβ]
    exact mul_le_mul_of_nonneg_left hc hβ

variable {D : ℝ}

theorem line_lipschitz (h : Parameters a b) (hD : 0 < D)
    (hα : ∀ i ∈ I, 0 ≤ α i) (hβ : 0 ≤ β) (x y : ℝ) :
    |line I α t β a b D x - line I α t β a b D y| ≤
      weight I α β * L₀ a b * D * |x-y| := by
  have aux (v : ℝ) :
      |profile a b (D * |x-v|) - profile a b (D * |y-v|)| ≤
      L₀ a b * (D * |x-y|) := by
    refine (profile_lipschitz h (by positivity) (by positivity)).trans ?_
    apply mul_le_mul_of_nonneg_left _ (L₀_pos h).le
    rw [← mul_sub, abs_mul, abs_of_pos hD]
    apply mul_le_mul_of_nonneg_left _ hD.le
    simpa only [sub_sub_sub_cancel_right] using abs_abs_sub_abs_le_abs_sub (x-v) (y-v)
  unfold line
  rw [sub_sub_sub_comm, ← Finset.sum_sub_distrib, ← mul_sub]
  simp only [← mul_sub]
  rw [mul_assoc, mul_assoc]
  apply weighted I α β hα hβ
  · exact fun i _ => aux (t i)
  · simpa using aux 0

/-- Any radius covering all center offsets with margin ρ/D works. -/
theorem line_tail (h : Parameters a b) (hD : 0 < D)
    (hα : ∀ i ∈ I, 0 ≤ α i) (hβ : 0 ≤ β) {ρ R : ℝ}
    (hρ : 1 ≤ ρ) (hR : ρ/D ≤ R) (ht : ∀ i ∈ I, |t i| + ρ/D ≤ R)
    (x : ℝ) (hx : R ≤ |x|) :
    |line I α t β a b D x| ≤ weight I α β * (tailConstant a b / ρ^2) := by
  have aux (v : ℝ) (hv : |v| + ρ/D ≤ R) :
      |profile a b (D * |x-v|)| ≤ tailConstant a b / ρ^2 := by
    have hd : ρ ≤ D * |x-v| := by
      rw [mul_comm, ← div_le_iff₀ hD]
      linarith only [hv, hx, abs_sub_abs_le_abs_sub x v]
    have hp : 0 < ρ := zero_lt_one.trans_le hρ
    have ha := h.ha
    have hb := h.hb
    exact (profile_tail h (hρ.trans hd)).trans (div_le_div₀
      (by unfold tailConstant; positivity) le_rfl (pow_pos hp 2) (pow_le_pow_left₀ hp.le hd 2))
  exact weighted I α β hα hβ _ _ _ (fun i hi => aux _ (ht i hi))
    (by simpa using aux 0 (by simpa using hR))

/-- Choose rational radii large enough for any prescribed tail tolerance. -/
theorem exists_radius (h : Parameters a b) (hD : 0 < D)
    (hα : ∀ i ∈ I, 0 ≤ α i) (hβ : 0 ≤ β) {η : ℚ} (hη : 0 < η) :
    ∃ R : ℚ, 0 < R ∧ ∀ x : ℝ, R ≤ |x| → |line I α t β a b D x| ≤ η := by
  have he : 0 < (η : ℝ) := by exact_mod_cast hη
  obtain ⟨ρ,hρ⟩ := exists_rat_gt (max 1 (weight I α β * tailConstant a b / η))
  obtain ⟨hρ₁,hρ₂⟩ := max_lt_iff.mp hρ
  have hp : 0 < (ρ : ℝ) := zero_lt_one.trans hρ₁
  have hs : 0 ≤ ∑ i ∈ I, |t i| := Finset.sum_nonneg fun i _ => abs_nonneg _
  obtain ⟨R,hR⟩ := exists_rat_gt ((∑ i ∈ I, |t i|) + (ρ : ℝ)/D)
  have hr : (ρ : ℝ)/D ≤ R := (le_add_of_nonneg_left hs).trans hR.le
  refine ⟨R, by exact_mod_cast (div_pos hp hD).trans_le hr, ?_⟩
  intro x hx
  have ht (i : ι) (hi : i ∈ I) : |t i| + (ρ : ℝ)/D ≤ R :=
    (add_le_add_left (Finset.single_le_sum (f := fun j => |t j|) (fun j _ => abs_nonneg _) hi)
      _).trans hR.le
  refine (line_tail I α t β h hD hα hβ hρ₁.le hr ht x hx).trans ?_
  rw [← mul_div_assoc, div_le_iff₀ (pow_pos hp _)]
  have hsq : (ρ : ℝ) ≤ (ρ : ℝ)^2 := by nlinarith only [hρ₁]
  linarith only [(div_lt_iff₀ he).mp hρ₂, mul_le_mul_of_nonneg_left hsq he.le]

/-- Enclosures exist by density. The checker accepts any sound rationals
of this width, independently of how they were obtained. -/
theorem exists_table (f : ℝ → ℝ) {η : ℚ} (hη : 0 < η) (R : ℚ) (J : ℝ) :
    ∃ T : Table, T.R = R ∧ 0 < T.n ∧ J * (T.R / (T.n : ℝ)) ≤ η ∧ T.Encloses f η := by
  have he : 0 < (η : ℝ) := by exact_mod_cast hη
  let n := max 1 ⌈J * R / η⌉₊
  have hn : 0 < n := lt_of_lt_of_le Nat.zero_lt_one (le_max_left _ _)
  have hceil : J * R / η ≤ (n : ℝ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast (le_max_right 1 ⌈J * R / η⌉₊))
  have heval (u : ℚ) : ∃ l : ℚ, f u - η < l ∧ (l : ℝ) < f u :=
    exists_rat_btwn (sub_lt_self (f u) he)
  choose l hl using heval
  refine ⟨⟨R,n,l,fun u => l u + η⟩, rfl, hn, ?_, ?_⟩
  · change J * ((R : ℝ)/n) ≤ η
    rw [← mul_div_assoc, div_le_iff₀ (by exact_mod_cast hn : 0 < (n : ℝ)), mul_comm (η : ℝ)]
    exact (div_le_iff₀ he).mp hceil
  · intro u _
    change f u ∈ Icc (l u : ℝ) ((l u + η : ℚ) : ℝ) ∧ l u + η - l u ≤ η
    push_cast
    exact ⟨⟨(hl u).2.le, by linarith only [(hl u).1]⟩, by linarith⟩

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (q w : E)

theorem line_value (a b x : ℝ) :
    total I α t β q w (profile a b) (q + x • w) = line I α t β a b ‖w‖ x := by
  simp only [total, line, add_sub_add_left_eq_sub, ← sub_smul, add_sub_cancel_left,
    norm_smul, Real.norm_eq_abs, mul_comm _ ‖w‖]

/-- A table produces rational endpoints and a rational axis coordinate.
With rational q and w, the point q + T.point • w has rational coordinates.
The norm of w need not be rational. -/
theorem axis_bracket (h : Parameters a b) (hconv : 3*b ≤ a^2) (hw : 0 < ‖w‖)
    (hα : ∀ i ∈ I, 0 ≤ α i) (hβ : 0 ≤ β) {ε : ℚ} (hε : 0 < ε) :
    let F := total I α t β q w (profile a b)
    let S := sSup (range F)
    let η := ε/4
    ∃ T : Table, 0 < T.R ∧ 0 < T.n ∧ T.Encloses (line I α t β a b ‖w‖) η ∧
      (T.L : ℝ) ≤ S ∧ S ≤ T.U η ∧ T.U η - T.L < ε ∧
      S - ε < F (q + (T.point : ℝ) • w) := by
  intro F S η
  have he : 0 < η := by unfold η; positivity
  let J := weight I α β * L₀ a b * ‖w‖
  have hJ : 0 ≤ J := mul_nonneg (mul_nonneg
    (add_nonneg (Finset.sum_nonneg hα) hβ) (L₀_pos h).le) hw.le
  let f := line I α t β a b ‖w‖
  obtain ⟨R, hR, tail⟩ := exists_radius I α t β h hw hα hβ he
  obtain ⟨T, rfl, hn, step, ev⟩ := exists_table f he R J
  obtain ⟨hl, hu, gap⟩ := T.bound hR hn hJ (line_lipschitz I α t β h hw hα hβ) tail step ev
  have hb : (T.U η : ℝ) ∈ upperBounds (range F) := by
    rintro _ ⟨z, rfl⟩
    obtain ⟨x, _, hx⟩ := axis I α t β q w (profile a b) hα hw ((convex_iff h).mpr hconv) z
    rw [line_value] at hx
    exact hx.trans (hu x)
  have hs : S ≤ T.U η := csSup_le (range_nonempty F) hb
  have hv : (T.L : ℝ) ≤ F (q + (T.point : ℝ) • w) := by
    unfold F
    rw [line_value]
    exact hl
  have hwid : T.U η - T.L < ε := gap.trans_lt (by unfold η; linarith)
  refine ⟨T,hR,hn,ev,hv.trans (le_csSup ⟨_, hb⟩ (mem_range_self _)),hs,hwid,?_⟩
  have hwid' : (T.U η : ℝ) - T.L < ε := by exact_mod_cast hwid
  linarith only [hwid',hs,hv]

end
end Minlp.ContrastBounds
