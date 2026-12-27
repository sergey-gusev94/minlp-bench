module

public import Minlp.ConditionalService

@[expose] public section

/-!
# Shared-service cuts at points accepted within tolerances

Both shared-service chapters use the same allowances. We take certified
source-row errors, variable margins and forward errors as inputs. In
particular, rounding a selector to one incurs a separate cost in either
conditional form. All inequalities in this file are over the reals.
-/

namespace Minlp.ConditionalService
open Finset StationPatterns
noncomputable section

variable {α c s t y q E k δs δt δy : ℝ} {J : Type*} [Fintype J]

/-- The packing row may have other columns and a nonzero acceptance margin.
`other` is their combined activity and `loss` bounds its possible shortfall. -/
theorem rounded_packing {z y : J → ℝ} {a other loss rhs : ℝ} (ha : 0 < a)
    (hz : ∀ j, z j = 0 ∨ z j = 1) (hy : ∀ j, |y j - z j| ≤ δy)
    (hother : -loss ≤ other) (hrow : a*(∑ j, y j) + other ≤ rhs + E)
    (hgap : rhs + E + loss + a*(∑ _j : J, δy) < 2*a) : ∑ j, z j ≤ 1 := by
  classical
  have hmove : ∑ j, z j ≤ (∑ j, y j) + ∑ _j : J, δy := by
    rw [← sum_add_distrib]
    exact sum_le_sum fun j _ => by linarith only [(abs_le.mp (hy j)).1]
  have hlt : ∑ j, z j < 2 := by
    apply (mul_lt_mul_iff_right₀ ha).mp
    linarith only [hgap, hrow, hother, mul_le_mul_of_nonneg_left hmove ha.le]
  rcases one_or_none hz hlt with h | ⟨j,h⟩ <;> simp [h, Pi.single_apply]

/-- Solve an affine off-link tolerance inequality even when its right
side depends on the magnitude of the unknown load. Use `Y = δy` for
a rounded-off mode and `Y = 1 + δy` for a global load bound. -/
theorem link_bound {a b d ρ A B C Y η : ℝ}
    (hb : 0 ≤ b) (hρ : 0 ≤ ρ) (hB : 0 ≤ B) (hden : 0 < a - ρ*A)
    (hy : |y| ≤ Y) (hlink : a*t - b*y + d ≤ E + ρ*(A*|t| + B*|y| + C))
    (hη : 0 ≤ η) (hallow : (E + ρ*(B*Y+C) + b*Y - d)/(a-ρ*A) ≤ η) :
    max t 0 ≤ η := by
  refine max_le ?_ hη
  rcases le_total t 0 with ht | ht
  · exact ht.trans hη
  rw [abs_of_nonneg ht] at hlink
  refine le_trans ((le_div_iff₀ hden).mpr ?_) hallow
  linarith only [hlink, mul_le_mul_of_nonneg_left ((le_abs_self y).trans hy) hb,
    mul_le_mul_of_nonneg_left hy (mul_nonneg hρ hB)]

/-- Left side of the row before scaling or clearing denominators. -/
def source (form : Form) (α c s t y : ℝ) : ℝ :=
  match form with
  | .ratio => t - α*s/(c+s)
  | .plain => s*t + c*t - α*s
  | .switched => s*t + c*t - α*s*y
  | .perspective => s*t + c*t*y - α*s*y

def clearing (form : Form) (c s : ℝ) : ℝ :=
  match form with
  | .ratio => c+s
  | _ => 1

def selectorSlope (form : Form) (α c s t : ℝ) : ℝ :=
  match form with
  | .ratio | .plain => 0
  | .switched => -α*s
  | .perspective => c*t - α*s

private theorem clip_err {x δ : ℝ} (hδ : 0 ≤ δ) (hx : -δ ≤ x) :
    |max x 0 - x| ≤ δ := by
  rw [abs_of_nonneg (sub_nonneg.mpr (le_max_left _ _)), sub_le_iff_le_add]
  exact max_le (by linarith) (by linarith)

private theorem cost {coef x δ : ℝ} (hx : |x| ≤ δ) : coef*x ≤ |coef| * δ :=
  (le_abs_self _).trans (by rw [abs_mul]; exact mul_le_mul_of_nonneg_left hx (abs_nonneg _))

/-- Telescope the exact polynomial from the source point to the clipped
point with selector one. The three coefficients are partial derivatives
evaluated along the three coordinate segments. -/
theorem project_active (form : Form) (hq : 0 < q) (hd : 0 < clearing form c s)
    (hδs : 0 ≤ δs) (hδt : 0 ≤ δt) (hs : -δs ≤ s) (ht : -δt ≤ t)
    (hy : |y - 1| ≤ δy) (hsrc : q * source form α c s t y ≤ E) :
    q*((max s 0 + c)*max t 0 - α*max s 0) ≤
      clearing form c s * E + q*(|max t 0 - α| * δs + |s+c| * δt +
        |selectorSlope form α c s t| * δy) := by
  have hbase : clearing form c s * source form α c s t y =
      (s+c)*t - α*s + selectorSlope form α c s t * (y-1) := by
    cases form <;> simp only [clearing, source, selectorSlope] at hd ⊢
    · rw [mul_sub, mul_div_cancel₀ _ hd.ne']
      ring
    all_goals ring
  have hm := mul_le_mul_of_nonneg_left hsrc hd.le
  rw [mul_left_comm, hbase] at hm
  have h1 := cost (coef := max t 0 - α) (clip_err hδs hs)
  have h2 := cost (coef := s+c) (clip_err hδt ht)
  have h3 := cost (coef := selectorSlope form α c s t)
    (show |1-y| ≤ δy by rw [abs_sub_comm]; exact hy)
  linarith only [hm, mul_le_mul_of_nonneg_left (add_le_add (add_le_add h1 h2) h3) hq.le]

def slope (α c k : ℝ) := (c/α)*k^2
def penalty (c k : ℝ) := c*(k-1)^2

theorem residual {r : ℝ} (ha : 0 < α) (hp : r < α) :
    c*r/(α-r) - (slope α c k*r + -(penalty c k)) =
      c*(α-k*(α-r))^2/(α*(α-r)) := by
  have hd := sub_pos.mpr hp
  unfold slope penalty
  field_simp
  ring

/-- The best parameter for one mode is the reciprocal of its unused
capacity fraction. -/
theorem tight {α c r : ℝ} (ha : 0 < α) (hc : 0 < c) (hr : 0 ≤ r) (hp : r < α) :
    1 ≤ α/(α-r) ∧ IsGreatest (Set.range fun k : ℝ => slope α c k * r + -(penalty c k))
      (c*r/(α-r)) := by
  have hd := sub_pos.mpr hp
  refine ⟨(one_le_div hd).mpr (sub_le_self _ hr), ⟨α/(α-r), ?_⟩, ?_⟩
  · apply Eq.symm
    apply sub_eq_zero.mp
    rw [residual ha hp, div_mul_cancel₀ _ hd.ne']
    simp
  · rintro _ ⟨k,rfl⟩
    apply sub_nonneg.mp
    rw [residual ha hp]
    positivity

/-- A squared residual pays for the discrepancy between the support
and the cleared capacity, regardless of how the parameter was chosen. -/
theorem support_identity (hα : 0 < α) :
    (s+c)*(slope α c k*t - penalty c k - s) =
    slope α c k*((s+c)*t-α*s) - (s-c*(k-1))^2 := by
  unfold slope penalty
  field_simp
  ring

theorem support_error {η : ℝ} (hα : 0 < α) (hc : 0 < c) (hs : 0 ≤ s) (hq : 0 < q)
    (hrow : q*((s+c)*t-α*s) ≤ E) (hη : E/(q*(s+c)) ≤ η) :
    slope α c k*t - penalty c k - s ≤ slope α c k*η := by
  have hd := add_pos_of_nonneg_of_pos hs hc
  have hr : (s+c)*t-α*s ≤ (s+c)*η := by
    apply (mul_le_mul_iff_right₀ hq).mp
    linarith only [hrow, (div_le_iff₀ (mul_pos hq hd)).mp hη]
  apply (mul_le_mul_iff_right₀ hd).mp
  rw [support_identity hα]
  have ha : 0 ≤ slope α c k := by unfold slope; positivity
  linarith only [sq_nonneg (s-c*(k-1)), mul_le_mul_of_nonneg_left hr ha]

/-- The two constants used to limit the service range. -/
theorem parameter_bounds (hα : 0 < α) (hc : 0 < c) (hk : 1 ≤ k) (hu : k ≤ 128) :
    slope α c k ≤ 16384*c/α ∧ penalty c k ≤ 16129*c := by
  unfold slope penalty
  constructor
  · rw [div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right (by
      nlinarith only [mul_nonneg hc.le (mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ 128+k by linarith))])
      hα.le
  · nlinarith only [mul_nonneg hc.le (mul_nonneg (sub_nonneg.mpr hu)
      (show 0 ≤ 126+k by linarith))]

/-- Above the radius no capacity or packing row needs to be evaluated. -/
theorem above_radius {t y a b am bm U : J → ℝ}
    (hδ : 0 ≤ δy) (ha : ∀ j, 0 ≤ a j) (hb : ∀ j, 0 ≤ b j)
    (hma : ∀ j, a j ≤ am j) (hmb : ∀ j, b j ≤ bm j)
    (hu : ∀ j, max (t j) 0 ≤ U j) (hy : ∀ j, -δy ≤ y j)
    (hr : ∑ j, (am j*U j + bm j*δy) ≤ s) :
    ∑ j, (a j*t j - b j*y j) ≤ s := by
  refine le_trans (sum_le_sum fun j _ => ?_) hr
  have h := mul_le_mul_of_nonneg_left ((le_max_left _ _).trans (hu j)) (ha j)
  linarith only [h, mul_le_mul_of_nonneg_left (hy j) (hb j),
    mul_le_mul_of_nonneg_right (hma j) ((le_max_right _ _).trans (hu j)),
    mul_le_mul_of_nonneg_right (hmb j) hδ]

/-- The allowance covers the active and off estimates, the displacement
of integral selectors, and service that can be slightly negative. -/
theorem accepted {A C t y z k q E off onCost : J → ℝ}
    (hA : ∀ j, 0 < A j) (hC : ∀ j, 0 < C j) (hδs : 0 ≤ δs) (hs : -δs ≤ s)
    (hy : ∀ j, |y j - z j| ≤ δy) (hz : ∀ j, z j = 0 ∨ z j = 1) (pack : ∑ j, z j ≤ 1)
    (off0 : ∀ j, 0 ≤ off j) (on0 : ∀ j, 0 ≤ onCost j)
    (hoff : ∀ j, z j = 0 → max (t j) 0 ≤ off j)
    (hon : ∀ j, z j = 1 → 0 < q j ∧
      q j*((max s 0 + C j)*max (t j) 0 - A j*max s 0) ≤ E j ∧
      E j / (q j*(max s 0 + C j)) ≤ onCost j) :
    ∑ j, (slope (A j) (C j) (k j)*t j - penalty (C j) (k j)*y j) ≤
      s + (δs + ∑ j, (slope (A j) (C j) (k j)*(off j + onCost j) +
        penalty (C j) (k j)*δy)) := by
  let a := fun j => slope (A j) (C j) (k j)
  let b := fun j => penalty (C j) (k j)
  have term (j : J) : a j*t j - b j*y j ≤
      max s 0*z j + (a j*(off j + onCost j) + b j*δy) := by
    have ha : 0 ≤ a j := mul_nonneg (div_nonneg (hC j).le (hA j).le) (sq_nonneg _)
    have hb : 0 ≤ b j := mul_nonneg (hC j).le (sq_nonneg _)
    have hmove := mul_le_mul_of_nonneg_left (abs_le.mp (hy j)).1 hb
    rcases hz j with hj | hj
    · have h := mul_le_mul_of_nonneg_left ((le_max_left _ _).trans (hoff j hj)) ha
      rw [hj] at hmove ⊢
      linarith only [hmove, h, mul_nonneg ha (on0 j)]
    · obtain ⟨hq,hr,hη⟩ := hon j hj
      have h : a j * max (t j) 0 - b j - max s 0 ≤ a j * onCost j :=
        support_error (hA j) (hC j) (le_max_right _ _) hq hr hη
      rw [hj] at hmove ⊢
      linarith only [hmove, h, mul_nonneg ha (off0 j),
        mul_le_mul_of_nonneg_left (le_max_left (t j) 0) ha]
  have h := sum_le_sum (s := univ) fun j _ => term j
  rw [sum_add_distrib, ← mul_sum] at h
  have hservice : max s 0 * (∑ j, z j) ≤ s + δs := by
    exact (mul_le_of_le_one_right (le_max_right _ _) pack).trans
      (max_le (by linarith only [hδs]) (by linarith only [hs]))
  rw [← add_assoc]
  exact h.trans (add_le_add_left hservice _)

/-- Set all margins to zero to recover the exact cut for any real
parameters and any mix of the capacity encodings. -/
theorem exact_cut (form : J → Form) {A C M t y : J → ℝ} (k : J → ℝ)
    (hA : ∀ j, 0 < A j) (hC : ∀ j, 0 < C j) (hs : 0 ≤ s)
    (pack : ∑ j, y j ≤ 1) (hy : ∀ j, y j = 0 ∨ y j = 1)
    (ht : ∀ j, 0 ≤ t j) (link : ∀ j, t j ≤ M j*y j)
    (h : ∀ j, capacity (form j) (A j) (C j) s (t j) (y j)) :
    ∑ j, (slope (A j) (C j) (k j)*t j - penalty (C j) (k j)*y j) ≤ s := by
  have hoff (j : J) (hj : y j = 0) : max (t j) 0 ≤ 0 := by
    exact max_le (by simpa [hj] using link j) le_rfl
  have hon (j : J) (hj : y j = 1) :
      0 < (1 : ℝ) ∧ 1*((max s 0 + C j)*max (t j) 0 - A j*max s 0) ≤ 0 ∧
        0/(1*(max s 0 + C j)) ≤ 0 := by
    have hr := h j
    rw [hj, active (form j) (hC j) hs] at hr
    simpa [max_eq_left hs, max_eq_left (ht j), sub_nonpos, add_comm] using hr
  simpa using accepted (k := k) (t := t) (q := fun _ => 1) (E := fun _ => 0)
    (off := fun _ => 0) (onCost := fun _ => 0) (y := y) (δy := 0) (δs := 0)
    hA hC le_rfl (by simpa using hs) (by simp) hy pack
    (fun _ => le_rfl) (fun _ => le_rfl) hoff hon

/-- Both solvers halve the exact row before rounding coefficients down.
Negative loads and selectors may then increase its activity, by at most
the two payments shown below. The stored side covers these payments and
the forward error of the new row. -/
theorem stored {t y a b a' d' δt : J → ℝ} {Δ err computed side : ℝ}
    (hcut : ∑ j, (a j*t j - b j*y j) ≤ s + Δ)
    (ht : ∀ j, -(δt j) ≤ t j) (hy : ∀ j, -δy ≤ y j)
    (ha : ∀ j, a' j ≤ a j/2) (hd : ∀ j, d' j ≤ -b j/2)
    (heval : computed ≤ (∑ j, (a' j*t j + d' j*y j)) - s/2 + err)
    (hside : Δ/2 + (∑ j, ((a j/2-a' j)*δt j + (-b j/2-d' j)*δy)) + err ≤ side) :
    computed ≤ side := by
  have term (j : J) : a' j*t j + d' j*y j ≤
      (a j*t j - b j*y j)/2 + ((a j/2-a' j)*δt j + (-b j/2-d' j)*δy) := by
    linarith only [mul_le_mul_of_nonneg_left (ht j) (sub_nonneg.mpr (ha j)),
      mul_le_mul_of_nonneg_left (hy j) (sub_nonneg.mpr (hd j))]
  have h := sum_le_sum (s := univ) fun j _ => term j
  conv_rhs at h =>
    rw [sum_add_distrib]
    lhs
    simp only [div_eq_mul_inv, ← sum_mul]
    rw [← div_eq_mul_inv]
  linarith only [hcut, heval, hside, h]

/-- At selectors (1/2, 1/2) and loads (0, α/4), every common parameter
gives at most c/3. Independent parameters (1, 2) give c/2. -/
theorem common_weak (hα : 0 < α) (hc : 0 < c) :
    let rhs := fun u v => (slope α c u*0 - penalty c u*(1/2)) +
      (slope α c v*(α/4) - penalty c v*(1/2))
    (∀ k : ℝ, rhs k k ≤ c/3) ∧ c/3 < rhs 1 2 ∧ rhs 1 2 = c/2 := by
  intro rhs
  have h (k : ℝ) : c/3 - rhs k k = c*(3*k-4)^2/12 := by
    unfold rhs slope penalty
    field_simp
    ring
  have hi : rhs 1 2 = c/2 := by
    unfold rhs slope penalty
    field_simp
    ring
  refine ⟨fun k => sub_nonneg.mp ?_, by linarith only [hc, hi], hi⟩
  rw [h]
  positivity

/-- Two identical modes at half weight and load α/4 each satisfy both
individual perspective rows at service c/2. The summed cut demands c. -/
theorem separate_weak (hα : 0 < α) (hc : 0 < c) :
    capacity .perspective α c (c/2) (α/4) (1/2) ∧
    c/2 < 2*(slope α c 2*(α/4) - penalty c 2*(1/2)) ∧
    2*(slope α c 2*(α/4) - penalty c 2*(1/2)) = c := by
  have h : 2*(slope α c 2*(α/4) - penalty c 2*(1/2)) = c := by
    unfold slope penalty
    field_simp
    ring
  refine ⟨?_, by linarith only [hc,h], h⟩
  simp only [capacity]
  linarith

end
end Minlp.ConditionalService
