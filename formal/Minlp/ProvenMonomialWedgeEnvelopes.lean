module

public import Minlp.WedgeEnvelopes

@[expose] public section

/-!
# The sign cases for a monomial on a ratio wedge

The two power graphs in WedgeEnvelopes give an interval overlap test.
Here we derive the domain inequalities and each pair of interpolants
in the table of Supplement B directly from that test.
-/

noncomputable section
namespace Minlp.WedgeEnvelopes
open Set

variable {p q l u α k x y : ℝ}

/-- The secant in the slope, multiplied by the first coordinate, is
the linear form through the two boundary rays. -/
theorem linear_secant (hpq : p < q) (hx : 0 < x) (y η : ℝ) :
    secant p q η (y/x) * x = (p^η*(q*x-y) + q^η*(y-p*x))/(q-p) := by
  have h := sub_ne_zero.mpr hpq.ne'
  unfold secant
  field_simp
  ring

private theorem power_secant (hp : 0 < p) {r η : ℝ} (hr : r ∈ Icc p q) :
    0 < secant p q η r ∧
    (0 ≤ η*(1-η) → secant p q η r ≤ r^η) ∧
    (η*(1-η) ≤ 0 → r^η ≤ secant p q η r) := by
  have hq := hp.trans_le (hr.1.trans hr.2)
  have hr' := hp.trans_le hr.1
  obtain ⟨c,d,hc,hd,hcd,e⟩ := (Convex.mem_Icc (hr.1.trans hr.2)).mp hr
  change c*p+d*q = r at e
  have eq : secant p q η r = c*p^η+d*q^η := by
    unfold secant
    by_cases h : q = p
    · subst q
      simp only [sub_self, zero_div, zero_mul, add_zero]
      rw [← add_mul, hcd, one_mul]
    have h' := sub_ne_zero.mpr h
    rw [← e]
    field_simp
    linear_combination p * (q^η-p^η) * hcd - p^η * (q-p) * hcd
  rw [eq, ← e]
  rw [← e] at hr'
  refine ⟨?_, ?_, ?_⟩
  · rcases hc.eq_or_lt with h | h
    · rw [← h, zero_add] at hcd
      simpa [← h, hcd] using Real.rpow_pos_of_pos hq η
    exact add_pos_of_pos_of_nonneg (mul_pos h (Real.rpow_pos_of_pos hp _))
      (mul_nonneg hd (Real.rpow_nonneg hq.le _))
  · intro h
    exact (Real.concaveOn_rpow (by nlinarith [sq_nonneg η] : 0 ≤ η)
      (by nlinarith [sq_nonneg (1-η)])).2 hp.le hq.le hc hd hcd
  · intro h
    rcases le_or_gt 1 η with hη|hη
    · exact (convexOn_rpow hη).2 hp.le hq.le hc hd hcd
    have hn : η ≤ 0 := nonpos_of_mul_nonpos_left h (sub_pos.mpr hη)
    rw [Real.rpow_def_of_pos hr', Real.rpow_def_of_pos hp, Real.rpow_def_of_pos hq]
    calc
      _ ≤ Real.exp ((c*Real.log p+d*Real.log q)*η) :=
        Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_right
          (strictConcaveOn_log_Ioi.concaveOn.2 hp hq hc hd hcd) hn)
      _ = Real.exp (c*(Real.log p*η)+d*(Real.log q*η)) := by congr 1; ring
      _ ≤ _ := convexOn_exp.2 (mem_univ _) (mem_univ _) hc hd hcd

/-- Compare the degree-one monomial g with its boundary chord s. The
two implications together give equality when one exponent vanishes. -/
theorem chord_order (hp : 0 < p) (hx : 0 < x) (hr : y/x ∈ Icc p q)
    (hne : α+k ≠ 0) :
    let g := (y/x)^(k/(α+k))*x
    let s := secant p q (k/(α+k)) (y/x)*x
    0 < g ∧ 0 < s ∧ g^(α+k) = x^α*y^k ∧
      (0 ≤ α*k → s ≤ g) ∧ (α*k ≤ 0 → g ≤ s) := by
  have h := hp.trans_le hr.1
  have hy := (div_pos_iff_of_pos_right hx).mp h
  have id : k/(α+k)*(1-k/(α+k)) = α*k/(α+k)^2 := by field_simp; ring
  obtain ⟨hs,lower,upper⟩ := power_secant (η := k/(α+k)) hp hr
  rw [id] at lower upper
  refine ⟨mul_pos (Real.rpow_pos_of_pos h _) hx, mul_pos hs hx, ?_,
    fun h' => mul_le_mul_of_nonneg_right (lower (div_nonneg h' (sq_nonneg _))) hx.le,
    fun h' => mul_le_mul_of_nonneg_right
      (upper (div_nonpos_of_nonpos_of_nonneg h' (sq_nonneg _))) hx.le⟩
  rw [Real.mul_rpow (Real.rpow_nonneg h.le _) hx.le, ← Real.rpow_mul h.le,
    div_mul_cancel₀ _ hne, Real.div_rpow hy.le hx.le, Real.rpow_add hx]
  have h' := Real.rpow_pos_of_pos hx k
  field_simp

/-- The two possible domains. The product of the exponents times the
degree is nonnegative exactly in the rows with f above the chord power,
including the case of equality throughout. -/
theorem domain_cases (hp : 0 < p) (hl : 0 < l) (hlu : l ≤ u)
    (hx : 0 < x) (hr : y/x ∈ Icc p q) (hne : α+k ≠ 0) :
    let f := x^α*y^k
    let φ := (secant p q (k/(α+k)) (y/x)*x)^(α+k)
    (x,y) ∈ convexHull ℝ (domain p q l u α k) ↔
      if 0 ≤ α*k*(α+k) then l ≤ f ∧ φ ≤ u else l ≤ φ ∧ f ≤ u := by
  obtain ⟨hg,hs,eq,left,right⟩ := chord_order hp hx hr hne
  have hu := hl.trans_le hlu
  rw [domain_hull hp (hr.1.trans hr.2) hl hlu hne]
  simp only [mem_ofPred, hx, hr, true_and, ← eq, overlap, max_le_iff, le_min_iff,
    min_le_max, and_true, true_and]
  rcases lt_or_gt_of_ne hne with hn|hn
  · have hl' := Real.rpow_le_rpow_of_nonpos hl hlu (inv_lt_zero.mpr hn).le
    rw [max_eq_left hl', min_eq_right hl']
    split
    · rename_i h
      have h' := right (nonpos_of_mul_nonneg_left h hn)
      rw [min_eq_left h', max_eq_right h', Real.le_rpow_inv_iff_of_neg hg hl hn,
        Real.rpow_inv_le_iff_of_neg hu hs hn, and_comm]
    · rename_i h
      have h' := left (nonneg_of_mul_nonpos_left (le_of_not_ge h) hn)
      rw [min_eq_right h', max_eq_left h', Real.le_rpow_inv_iff_of_neg hs hl hn,
        Real.rpow_inv_le_iff_of_neg hu hg hn, and_comm]
  · have hl' := Real.rpow_le_rpow hl.le hlu (inv_pos.mpr hn).le
    rw [max_eq_right hl', min_eq_left hl']
    split
    · rename_i h
      have h' := left (nonneg_of_mul_nonneg_left h hn)
      rw [min_eq_right h', max_eq_left h', Real.le_rpow_inv_iff_of_pos hs.le hu.le hn,
        Real.rpow_inv_le_iff_of_pos hl.le hg.le hn, and_comm]
    · rename_i h
      have h' := right (nonpos_of_mul_nonpos_left (le_of_not_ge h) hn)
      rw [min_eq_left h', max_eq_right h', Real.le_rpow_inv_iff_of_pos hg.le hu.le hn,
        Real.rpow_inv_le_iff_of_pos hl.le hs.le hn, and_comm]

/-- The six rows of the table, before clipping to the height bounds. -/
def interpolants (α k f φ H L : ℝ) : ℝ × ℝ :=
  if 0 ≤ α*k then
    if α+k < 0 then (f,L) else if α+k < 1 then (L,f) else (φ,H)
  else
    if α+k < 0 then (φ,H) else if α+k < 1 then (H,φ) else (f,L)

/-- At any point of the wedge the fiber is the clipped interval.
The interval is empty outside the input hull. -/
theorem envelope_cases (hp : 0 < p) (hl : 0 < l) (hlu : l < u)
    (hx : 0 < x) (hr : y/x ∈ Icc p q) (hne : α+k ≠ 0) (z : ℝ) :
    let g := (y/x)^(k/(α+k))*x
    let s := secant p q (k/(α+k)) (y/x)*x
    let ends := interpolants α k (x^α*y^k) (s^(α+k)) (chord l u (α+k) g) (chord l u (α+k) s)
    (x,y,z) ∈ convexHull ℝ (graph p q l u α k) ↔
      max l ends.1 ≤ z ∧ z ≤ min u ends.2 := by
  obtain ⟨_,_,eq,left,right⟩ := chord_order hp hx hr hne
  rw [envelopes hp (hr.1.trans hr.2) hl hlu hne]
  simp only [mem_ofPred, hx, hr, true_and, ← eq, heights, interpolants]
  by_cases h : 0 ≤ α*k
  · rw [ite_eq_left h, min_eq_right (left h), max_eq_left (left h)]
    split_ifs <;> rfl
  · have h' := right (le_of_not_ge h)
    rw [ite_eq_right h, min_eq_left h', max_eq_right h']
    split_ifs <;> rfl

theorem zero_exponent (hp : 0 < p) (hpq : p ≤ q) (hl : 0 < l) (hlu : l ≤ u)
    (hne : α+k ≠ 0) (hz : α*k = 0) : Convex ℝ (domain p q l u α k) := by
  apply convexHull_eq_self.mp
  refine Set.Subset.antisymm ?_ (subset_convexHull ..)
  rintro ⟨x,y⟩ h
  have hw := h
  rw [domain_hull hp hpq hl hlu hne] at hw
  obtain ⟨hx,hr,_⟩ := hw
  obtain ⟨_,_,eq,left,right⟩ := chord_order hp hx hr hne
  have e := le_antisymm (left hz.ge) (right hz.le)
  have h' := (domain_cases hp hl hlu hx hr hne).mp h
  rw [e, eq, ite_eq_left (by rw [hz, zero_mul])] at h'
  exact ⟨hx,hr,h'⟩

/-- At an interior slope of a nonconstant degree-zero monomial the
two envelope values are strict limits of attainable heights. -/
theorem interior_envelopes {a b : ℝ} (hp : 0 < p) (hab : a < b)
    (e : ratios p q l u k = Icc a b) (hk : k ≠ 0) (hx : 0 < x)
    (ha : a*x < y) (hb : y < b*x) :
    let heightsAt := {z | (x,y,z) ∈ convexHull ℝ (graph p q l u (-k) k)}
    IsGLB heightsAt (min (a^k) (b^k)) ∧ IsLUB heightsAt (max (a^k) (b^k)) ∧
      min (a^k) (b^k) ∉ heightsAt ∧ max (a^k) (b^k) ∉ heightsAt := by
  have ha' : a ∈ ratios p q l u k := e.symm ▸ left_mem_Icc.mpr hab.le
  have pos := hp.trans_le ha'.1.1
  have ne : a^k ≠ b^k := by
    rcases lt_or_gt_of_ne hk with h|h
    · exact (Real.rpow_lt_rpow_of_neg pos hab h).ne'
    exact (Real.rpow_lt_rpow pos.le hab h).ne
  have lt := min_lt_max.mpr ne
  have fiber : {z | (x,y,z) ∈ convexHull ℝ (graph p q l u (-k) k)} =
      Ioo (min (a^k) (b^k)) (max (a^k) (b^k)) := by
    rw [(degree_zero hp hab.le e).1]
    ext z
    simp [ordinary, hx, ha, hb, ha.ne', hb.ne, openSegment_eq_Ioo' ne]
  rw [fiber]
  exact ⟨isGLB_Ioo lt, isLUB_Ioo lt, fun h => h.1.false, fun h => h.2.false⟩

end Minlp.WedgeEnvelopes
