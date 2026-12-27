module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Flow prices for variable-speed pumps

The inequalities in `report/topics/pump-floors`. The two polynomial fits can have
arbitrary real coefficients. A single ratio certificate supplies both the individual
flow price and the common-head bound used in station tangents.
-/

namespace Minlp.PumpFloors
noncomputable section

structure Fit where
  a₀ : ℝ
  a₁ : ℝ
  a₂ : ℝ
  a₃ : ℝ
  b₀ : ℝ
  b₁ : ℝ
  b₂ : ℝ

structure Box where
  qL : ℝ
  qU : ℝ
  wL : ℝ
  wU : ℝ
  q_nonneg : 0 ≤ qL
  q_le : qL ≤ qU
  w_pos : 0 < wL
  w_le : wL ≤ wU

variable (F : Fit) (D : Box) {s q w d k c H Δ P : ℝ}

def Fit.power (q w : ℝ) : ℝ :=
  F.a₀ * w ^ 3 + F.a₁ * q * w ^ 2 + F.a₂ * q ^ 2 * w + F.a₃ * q ^ 3

def Fit.head (q w : ℝ) : ℝ := F.b₀ * w ^ 2 + F.b₁ * q * w + F.b₂ * q ^ 2

def Fit.a (s : ℝ) : ℝ := F.a₀ + F.a₁ * s + F.a₂ * s ^ 2 + F.a₃ * s ^ 3

def Fit.b (s : ℝ) : ℝ := F.b₀ + F.b₁ * s + F.b₂ * s ^ 2

theorem Fit.power_ratio (s w : ℝ) : F.power (s*w) w = w ^ 3 * F.a s := by
  unfold power a
  ring

theorem Fit.head_ratio (s w : ℝ) : F.head (s*w) w = w ^ 2 * F.b s := by
  unfold head b
  ring

def Box.InBox (q w : ℝ) : Prop := D.qL ≤ q ∧ q ≤ D.qU ∧ D.wL ≤ w ∧ w ≤ D.wU

def Box.Domain (s : ℝ) : Prop := 0 < s ∧ D.qL / D.wU ≤ s ∧ s ≤ D.qU / D.wL

def Box.top (s : ℝ) := min D.wU (D.qU / s)

def Reachable (d s : ℝ) : Prop := D.Domain s ∧ d ≤ D.top s ^ 2 * F.b s

def Certified (d k c : ℝ) : Prop :=
  ∀ s, Reachable F D d s → 0 ≤ F.a s - k * c * s * F.b s

variable {F D}

theorem Box.speed_iff (hs : 0 < s) :
    D.InBox (s*w) w ↔ max D.wL (D.qL / s) ≤ w ∧ w ≤ D.top s := by
  rw [Box.InBox, Box.top, max_le_iff, le_min_iff, div_le_iff₀ hs, le_div_iff₀ hs, mul_comm w]
  exact ⟨fun ⟨a,b,e,f⟩ => ⟨⟨e,a⟩,f,b⟩, fun ⟨⟨e,a⟩,f,b⟩ => ⟨a,b,e,f⟩⟩

/-- The maximum speed in the ratio test is attained, even at an endpoint. -/
theorem Box.top_mem (hs : D.Domain s) : D.InBox (s * D.top s) (D.top s) := by
  rw [Box.speed_iff hs.1]
  have l := (div_le_iff₀ (D.w_pos.trans_le D.w_le)).mp hs.2.1
  have u := (le_div_iff₀ D.w_pos).mp hs.2.2
  refine ⟨max_le (le_min D.w_le ?_) (le_min ?_ (div_le_div_of_nonneg_right D.q_le hs.1.le)),
    le_rfl⟩
  · rw [le_div_iff₀ hs.1, mul_comm]
    exact u
  · rw [div_le_iff₀ hs.1, mul_comm]
    exact l

/-- Reachability is equivalent to the existence of a speed realizing the required head. -/
theorem reachable_iff (hd : 0 < d) :
    Reachable F D d s ↔ 0 < s ∧ ∃ w, D.InBox (s*w) w ∧ d ≤ F.head (s*w) w := by
  constructor
  · rintro ⟨hs, hb⟩
    exact ⟨hs.1, D.top s, Box.top_mem hs, by rwa [Fit.head_ratio]⟩
  rintro ⟨hs, w, hw, hh⟩
  have hw' := D.w_pos.trans_le hw.2.2.1
  rw [Fit.head_ratio] at hh
  have hb := pos_of_mul_pos_right (hd.trans_le hh) (sq_nonneg w)
  have hu := ((Box.speed_iff hs).mp hw).2
  refine ⟨⟨hs, ?_, ?_⟩, hh.trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ hw'.le hu 2) hb.le)⟩
  · rw [div_le_iff₀ (D.w_pos.trans_le D.w_le)]
    exact hw.1.trans (mul_le_mul_of_nonneg_left hw.2.2.2 hs.le)
  · rw [le_div_iff₀ D.w_pos]
    exact (mul_le_mul_of_nonneg_left hw.2.2.1 hs.le).trans hw.2.1

/-- Head feasibility on each side of the change in maximum speed. -/
def Fit.phi (F : Fit) (D : Box) (d s : ℝ) : ℝ :=
  if s ≤ D.qU / D.wU then D.wU ^ 2 * F.b s - d else D.qU ^ 2 * F.b s - d * s ^ 2

theorem reachable_phi (hs : D.Domain s) : Reachable F D d s ↔ 0 ≤ F.phi D d s := by
  rw [Reachable, and_iff_right hs, Fit.phi, Box.top]
  have h : s ≤ D.qU / D.wU ↔ D.wU ≤ D.qU / s := by
    rw [le_div_iff₀ (D.w_pos.trans_le D.w_le), le_div_iff₀ hs.1, mul_comm]
  split
  next he => rw [min_eq_left (h.mp he), sub_nonneg]
  next he =>
    rw [min_eq_right (le_of_not_ge (mt h.mpr he)), sub_nonneg, div_pow, div_mul_eq_mul_div,
      le_div_iff₀ (pow_pos hs.1 2)]

/-- A cover can use closed intervals, overlapping pieces and singletons. -/
theorem certified_of_cover {ι : Type*} {covers : ι → ℝ → Prop}
    (cover : ∀ s, D.Domain s → ∃ i, covers i s)
    (discharge : ∀ i, (∀ s, covers i s → F.phi D d s < 0) ∨
      (∀ s, covers i s → 0 ≤ F.a s - k * c * s * F.b s)) : Certified F D d k c := by
  intro s hs
  obtain ⟨i, hi⟩ := cover s hs.1
  exact (discharge i).resolve_left (fun h => ((reachable_phi hs.1).mp hs).not_gt (h s hi)) s hi

/-- Lower bound for an exact cubic expansion at a midpoint, including a zero radius. -/
theorem cubic_lower {t r : ℝ} (ht : |t| ≤ r) (a b c e : ℝ) :
    a - |b| * r + min 0 c * r ^ 2 - |e| * r ^ 3 ≤ a + b*t + c*t^2 + e*t^3 := by
  have odd (x : ℝ) (n : ℕ) : -(|x| * r ^ n) ≤ x * t ^ n := by
    apply (neg_le_neg _).trans (neg_abs_le _)
    rw [abs_mul, abs_pow]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg t) ht n) (abs_nonneg x)
  have h₁ := odd b 1
  simp only [pow_one] at h₁
  have h₂ : min 0 c * r ^ 2 ≤ c * t ^ 2 :=
    (mul_le_mul_of_nonpos_left (sq_le_sq' (abs_le.mp ht).1 (abs_le.mp ht).2)
      (min_le_left 0 c)).trans (mul_le_mul_of_nonneg_right (min_le_right 0 c) (sq_nonneg t))
  linarith only [h₁, h₂, odd e 3]

/-- Expand a polynomial at m to discharge a whole interval. This applies both to
the price polynomial and to the negative reachability test on either branch. -/
theorem cubic_midpoint {m x r : ℝ} (hx : |x - m| ≤ r) (a b c e : ℝ) :
    a + b*m + c*m^2 + e*m^3 - |b + 2*c*m + 3*e*m^2| * r +
      min 0 (c+3*e*m) * r^2 - |e| * r^3 ≤ a + b*x + c*x^2 + e*x^3 := by
  refine (cubic_lower hx (a + b*m + c*m^2 + e*m^3)
    (b + 2*c*m + 3*e*m^2) (c+3*e*m) e).trans ?_
  exact le_of_eq (by ring)

/-- Use the ratio certificate only at positive flow and with the certified head bound. -/
theorem Certified.bound (h : Certified F D d k c) (hd : 0 < d)
    (hq : 0 < q) (hb : D.InBox q w) (hh : d ≤ F.head q w) :
    k * c * q * F.head q w ≤ F.power q w := by
  have hw := D.w_pos.trans_le hb.2.2.1
  have eq : q / w * w = q := div_mul_cancel₀ _ hw.ne'
  have hr : Reachable F D d (q/w) :=
    (reachable_iff hd).mpr ⟨div_pos hq hw, w, by rwa [eq], by rwa [eq]⟩
  have ht := mul_le_mul_of_nonneg_left (sub_nonneg.mp (h _ hr)) (pow_pos hw 3).le
  calc
    _ = w ^ 3 * (k * c * (q/w) * F.b (q/w)) := by
      nth_rw 2 [← eq]
      rw [Fit.head_ratio]
      field_simp
    _ ≤ _ := ht
    _ = _ := by rw [← Fit.power_ratio, eq]

/-- Exact flow price. The off state needs no link between pump and network head. -/
theorem row (h : Certified F D d k c) (hk : 0 < k) (hc : 0 < c) (hd : 0 < d)
    (hP : 0 ≤ P) (hon : q = 0 ∨ (0 < q ∧ D.InBox q w ∧ F.power q w ≤ c * P ∧
      H ≤ F.head q w ∧ Δ ≤ H ∧ d ≤ Δ)) :
    k * q * H ≤ P ∧ k * q * Δ ≤ P ∧ k * d * q ≤ P := by
  rcases hon with rfl | ⟨hq, hb, hp, hh, hl, hΔ⟩
  · simpa using hP
  have h₁ : k * q * H ≤ P := by
    apply le_of_mul_le_mul_left _ hc
    calc
      _ = k * c * q * H := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hh (by positivity : 0 ≤ k*c*q)
      _ ≤ _ := h.bound hd hq hb (hΔ.trans (hl.trans hh))
      _ ≤ _ := hp
  have h₂ := (mul_le_mul_of_nonneg_left hl (mul_pos hk hq).le).trans h₁
  exact ⟨h₁, h₂, by linarith only [(mul_le_mul_of_nonneg_left hΔ (mul_pos hk hq).le).trans h₂]⟩

/-- A stronger required head only removes ratios from the reachability test. -/
theorem Certified.mono (h : Certified F D d k c) {d' : ℝ} (h' : d ≤ d') :
    Certified F D d' k c := fun s hs => h s ⟨hs.1, h'.trans hs.2⟩

/-- Power per positive flow before applying the nonnegative-power bound. -/
def prices (F : Fit) (D : Box) (d c : ℝ) : Set ℝ :=
  {x | ∃ q w, 0 < q ∧ D.InBox q w ∧ d ≤ F.head q w ∧ x = F.power q w / (c*q)}

def ValidPrice (F : Fit) (D : Box) (d c μ : ℝ) : Prop :=
  ∀ q w P, D.InBox q w → d ≤ F.head q w → 0 ≤ P → F.power q w ≤ c*P → μ*q ≤ P

/-- The exact largest linear price for the isolated pump block when some
positive flow is reachable. Negative power fits are permitted. -/
theorem sharp_price (hc : 0 < c) (hne : (prices F D d c).Nonempty) :
    IsGreatest {μ | ValidPrice F D d c μ} (max 0 (sInf (prices F D d c))) := by
  constructor
  · intro q w P hb hh hP hp
    rcases (D.q_nonneg.trans hb.1).eq_or_lt with hq | hq
    · simpa [← hq] using hP
    rw [← le_div_iff₀ hq]
    have h₀ := div_nonneg hP hq.le
    refine max_le h₀ ?_
    by_cases h : BddBelow (prices F D d c)
    · have hx : F.power q w / (c*q) ∈ prices F D d c := ⟨q, w, hq, hb, hh, rfl⟩
      refine (csInf_le h hx).trans ?_
      rw [← div_div]
      exact div_le_div_of_nonneg_right ((div_le_iff₀ hc).mpr (by rwa [mul_comm P])) hq.le
    · rwa [Real.sInf_of_not_bddBelow h]
  · intro μ hμ
    rcases le_or_gt μ 0 with h | h
    · exact le_max_of_le_left h
    apply le_max_of_le_right
    refine le_csInf hne ?_
    rintro _ ⟨q, w, hq, hb, hh, rfl⟩
    have hp : F.power q w ≤ c * max 0 (F.power q w / c) := by
      rw [mul_comm, ← div_le_iff₀ hc]
      exact le_max_right _ _
    have h₁ := hμ q w _ hb hh (le_max_left _ _) hp
    have h₂ := (le_max_iff.mp h₁).resolve_left (mul_pos h hq).not_ge
    rwa [← div_div, le_div_iff₀ hq]

theorem Certified.price_le (h : Certified F D d k c) (hk : 0 < k) (hc : 0 < c)
    (hd : 0 < d) (hne : (prices F D d c).Nonempty) :
    k*d ≤ max 0 (sInf (prices F D d c)) := by
  apply (sharp_price hc hne).2
  intro q w P hb hh hP hp
  rcases (D.q_nonneg.trans hb.1).eq_or_lt with hq | hq
  · simpa [← hq] using hP
  exact (row (H := d) (Δ := d) h hk hc hd hP
    (Or.inr ⟨hq, hb, hp, hh, le_rfl, le_rfl⟩)).2.2

/-- A network witness with row residuals and a nonnegative remainder. -/
theorem head_witness {ι : Type*} [Fintype ι] {a f R : ι → ℝ}
    (ha : ∀ i, 0 ≤ a i) (hf : ∀ i, -R i ≤ f i)
    (hw : ∑ i, a i * f i ≤ Δ - d) : d - ∑ i, a i * R i ≤ Δ := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (hf i) (ha i))
  simp only [mul_neg, Finset.sum_neg_distrib] at h
  linarith

/-- For an unconditional pump set `off` to zero. The head band includes the link. -/
structure Bands where
  head : ℝ
  power : ℝ
  β : ℝ
  off : ℝ
  head_nn : 0 ≤ head

/-- The box and the certified head threshold both include the acceptance bands.
Only positive flows outside the off-state bound require the on-state rows. -/
structure Accepted (F : Fit) (D : Box) (B : Bands) (d k c Δ E q P : ℝ) : Prop where
  k_pos : 0 < k
  c_pos : 0 < c
  net_nn : 0 ≤ E
  net : d - E ≤ Δ
  reduced_pos : 0 < d - (E + B.head)
  cert : Certified F D (d - (E + B.head)) k c
  lower : -B.β ≤ P
  on : 0 < q → B.off < q → ∃ w, D.InBox q w ∧ Δ - B.head ≤ F.head q w ∧
    F.power q w - B.power ≤ c * P

variable {B : Bands} {E : ℝ}

/-- A common estimate for the flow price and station allowance. -/
private theorem Accepted.on_bound (h : Accepted F D B d k c Δ E q P)
    (hq : 0 < q) (ho : B.off < q) :
    q ≤ D.qU ∧ k*q*(Δ - B.head) - B.power/c ≤ P := by
  obtain ⟨w, hb, hh, hp⟩ := h.on hq ho
  have ht := h.cert.bound h.reduced_pos hq hb (by linarith only [h.net, hh])
  have hm := mul_le_mul_of_nonneg_left hh (mul_pos (mul_pos h.k_pos h.c_pos) hq).le
  refine ⟨hb.2.1, (mul_le_mul_iff_left₀ h.c_pos).mp ?_⟩
  rw [sub_mul, div_mul_cancel₀ _ h.c_pos.ne']
  linarith only [ht, hm, hp]

/-- The accepted flow-price row also allows a downward-rounded slope K. -/
theorem Accepted.row (h : Accepted F D B d k c Δ E q P) {K : ℝ} (hl : 0 ≤ K) (hu : K ≤ k*d) :
    -max (max B.β (k * D.qU * (E + B.head) + B.power/c))
      (k*d * B.off + B.β) ≤ P - K*q := by
  rw [neg_le]
  by_cases hq : 0 < q
  · have hk := mul_le_mul_of_nonneg_right hu hq.le
    by_cases ho : B.off < q
    · obtain ⟨hb, hp⟩ := h.on_bound hq ho
      apply le_max_of_le_left
      apply le_max_of_le_right
      have he := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hb h.k_pos.le)
        (add_nonneg h.net_nn B.head_nn)
      have hd := mul_le_mul_of_nonneg_left h.net (mul_pos h.k_pos hq).le
      linarith only [hk, hp, he, hd]
    · apply le_max_of_le_right
      have he := mul_le_mul_of_nonneg_left (le_of_not_gt ho) (hl.trans hu)
      linarith only [hk, he, h.lower]
  · apply le_max_of_le_left
    apply le_max_of_le_left
    linarith only [h.lower, mul_nonpos_of_nonneg_of_nonpos hl (le_of_not_gt hq)]

/-- Contribution to the station allowance. -/
def stationBand (D : Box) (B : Bands) (k c L ν : ℝ) : ℝ :=
  max (D.qU * B.head + B.power / (c*k)) (B.β/k + L * max ν B.off)

/-- The shared head Δ can be negative at an off or nonpositive-flow pump. -/
theorem Accepted.station_bound (h : Accepted F D B d k c Δ E q P) {L ν : ℝ}
    (hL : |Δ| ≤ L) (hv₀ : 0 ≤ ν) (hn : -ν ≤ q) : q * Δ - stationBand D B k c L ν ≤ P/k := by
  rw [stationBand, sub_le_iff_le_add, add_comm (P/k), ← sub_le_iff_le_add]
  by_cases ha : max 0 B.off < q
  · obtain ⟨hq, ho⟩ := max_lt_iff.mp ha
    obtain ⟨hb, hp⟩ := h.on_bound hq ho
    apply le_max_of_le_left
    have hm := mul_le_mul_of_nonneg_right hb B.head_nn
    have ht := div_le_div_of_nonneg_right hp h.k_pos.le
    rw [sub_div, mul_assoc k, mul_div_cancel_left₀ _ h.k_pos.ne', div_div] at ht
    linarith only [ht, hm]
  · apply le_max_of_le_right
    have hv : 0 ≤ max ν B.off := hv₀.trans (le_max_left _ _)
    have hm : |q| ≤ max ν B.off := abs_le.mpr
      ⟨(neg_le_neg (le_max_left _ _)).trans hn, (le_of_not_gt ha).trans
        (max_le hv (le_max_right _ _))⟩
    have ht : q*Δ ≤ L * max ν B.off := by
      rw [mul_comm L]
      apply (le_abs_self _).trans
      rw [abs_mul]
      exact mul_le_mul hm hL (abs_nonneg _) hv
    have hp := div_le_div_of_nonneg_right h.lower h.k_pos.le
    rw [neg_div] at hp
    linarith only [ht, hp]

variable {ι : Type*} [Fintype ι] {T r Q X t : ℝ}

theorem tangent (hQ : 0 ≤ Q) (hr : 0 ≤ r) (ht : 0 ≤ t) :
    (T + 3*r*t^2)*Q - 2*r*t^3 ≤ T*Q + r*Q^3 := by
  have h : 0 ≤ r * (Q-t)^2 * (Q+2*t) := by positivity
  linarith only [h]

/-- The pumps can have different prices. Their shared head must pay the pipe loss. -/
theorem station {q P k : ι → ℝ}
    (hk : ∀ i, 0 < k i) (hp : ∀ i, k i * q i * Δ ≤ P i) (hQ : 0 ≤ ∑ i, q i)
    (hr : 0 ≤ r) (hx : X = ∑ i, q i) (hh : T + r*X^2 ≤ Δ) :
    let Q := ∑ i, q i
    T*Q + r*Q^3 ≤ Q*Δ ∧ Q*Δ ≤ ∑ i, P i / k i ∧
      ∀ t : ℝ, 0 ≤ t → -2*r*t^3 ≤ (∑ i, P i / k i) - (T + 3*r*t^2)*Q := by
  subst X
  have h₁ : T*(∑ i, q i) + r*(∑ i, q i)^3 ≤ (∑ i, q i)*Δ := by
    linarith only [mul_le_mul_of_nonneg_left hh hQ]
  have h₂ : (∑ i, q i)*Δ ≤ ∑ i, P i / k i := by
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun i _ => (le_div_iff₀ (hk i)).mpr ?_
    linarith only [hp i]
  refine ⟨h₁, h₂, fun t ht => ?_⟩
  linarith only [(tangent hQ hr ht).trans (h₁.trans h₂)]

/-- Cost of the loss witness and the mismatch between total pump and pipe flow.
For negative Q the tangent correction is already nonpositive, so the bound
uses only the linear term T Q in that branch. -/
def stationError (U ν Eg r R BX L T : ℝ) : ℝ :=
  max (U * (Eg + r*R*(BX + max ν U))) (ν * (L + |T|))

variable {U ν Eg R BX L : ℝ}

theorem tangent_accepted (hQ : -ν ≤ Q) (hu : Q ≤ U) (hν : 0 ≤ ν)
    (he : 0 ≤ Eg) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (hl : |Δ| ≤ L) (hx : |X| ≤ BX) (hd : |X-Q| ≤ R) (hh : T + r*X^2 - Eg ≤ Δ) :
    (T + 3*r*t^2)*Q - 2*r*t^3 - stationError U ν Eg r R BX L T ≤ Q*Δ := by
  unfold stationError
  by_cases h : 0 ≤ Q
  · have hb : |Q| ≤ max ν U := by rw [abs_of_nonneg h]; exact hu.trans (le_max_right _ _)
    have hs : Q^2 - X^2 ≤ R * (BX + max ν U) := by
      apply (le_abs_self _).trans
      rw [abs_sub_comm, sq_sub_sq, mul_comm (X+Q), abs_mul]
      exact mul_le_mul hd ((abs_add_le _ _).trans (add_le_add hx hb)) (abs_nonneg _)
        ((abs_nonneg _).trans hd)
    have h₁ := mul_le_mul_of_nonneg_left hs hr
    have h₂ : T + r*Q^2 - (Eg + r*R*(BX + max ν U)) ≤ Δ := by linarith only [h₁, hh]
    have h₃ := mul_le_mul_of_nonneg_right hu (add_nonneg he
      (mul_nonneg (mul_nonneg hr ((abs_nonneg _).trans hd))
        (add_nonneg ((abs_nonneg _).trans hx) ((abs_nonneg _).trans hb))))
    apply le_trans (sub_le_sub_left (le_max_left _ _) _)
    linarith only [tangent (T := T) h hr ht, mul_le_mul_of_nonneg_left h₂ h, h₃]
  · have hn := le_of_not_ge h
    have h₁ : Q * (T-Δ) ≤ ν * (L + |T|) := by
      apply (le_abs_self _).trans
      rw [abs_mul, abs_of_nonpos hn, abs_sub_comm]
      exact mul_le_mul (by linarith only [hQ]) ((abs_sub _ _).trans
        (add_le_add_left hl _)) (abs_nonneg _) hν
    have h₂ : 3*r*t^2 * Q ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by positivity) hn
    have h₃ : 0 ≤ 2*r*t^3 := by positivity
    apply le_trans (sub_le_sub_left (le_max_right _ _) _)
    linarith only [h₁, h₂, h₃]

/-- The accepted station tangent with the tighter negative-flow allowance.
Each term of `hp` follows from `Accepted.station_bound`. -/
theorem station_accepted {q P k B u n : ι → ℝ}
    (hp : ∀ i, q i * Δ - B i ≤ P i / k i)
    (hq : ∀ i, -n i ≤ q i) (hu : ∀ i, q i ≤ u i) (hn : ∀ i, 0 ≤ n i)
    (he : 0 ≤ Eg) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (hl : |Δ| ≤ L) (hx : |X| ≤ BX) (hd : |X - ∑ i, q i| ≤ R) (hh : T + r*X^2 - Eg ≤ Δ) :
    let A := (∑ i, B i) + stationError (∑ i, u i) (∑ i, n i) Eg r R BX L T
    (-2*r*t^3) - A ≤ (∑ i, P i / k i) - (T + 3*r*t^2) * ∑ i, q i := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hp i)
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul] at h
  have hQ := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hq i)
  rw [Finset.sum_neg_distrib] at hQ
  have hu' := Finset.sum_le_sum (s := Finset.univ) (fun i _ => hu i)
  have hn' := Finset.sum_nonneg (s := Finset.univ) (fun i _ => hn i)
  have hf := tangent_accepted hQ hu' hn' he hr ht hl hx hd hh
  dsimp
  linarith only [h, hf]

/-- The smaller allowance implies the one in the appendix. -/
theorem stationError_le (hν : 0 ≤ ν) (hr : 0 ≤ r) :
    stationError U ν Eg r R BX L T ≤
      max (U * (Eg + r*R*(BX + max ν U))) (ν * (L + |T| + r*ν^2)) + r*ν^3 := by
  refine le_trans ?_ (le_add_of_nonneg_right (by positivity : 0 ≤ r*ν^3))
  exact max_le_max le_rfl (mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (by positivity)) hν)

section Windows
variable {τ J : Type*} [Fintype τ] [Fintype J] [DecidableEq τ]

/-- A window index can be a pair of a tariff layer and a maximal run in that
layer. Only the resulting pointwise decomposition of the tariff is needed. -/
theorem weighted_volume {w f : τ → ℝ} {W : J → Finset τ} {a V : J → ℝ} {v : ℝ}
    (hw : ∀ t, w t = 1 + ∑ j, if t ∈ W j then a j else 0)
    (ha : ∀ j, 0 ≤ a j) (hv : v ≤ ∑ t, f t) (hV : ∀ j, V j ≤ ∑ t ∈ W j, f t) :
    v + ∑ j, a j * V j ≤ ∑ t, w t * f t := by
  simp_rw [hw, add_mul, one_mul, Finset.sum_mul, ite_mul, zero_mul]
  rw [Finset.sum_add_distrib, Finset.sum_comm (f := fun t j => if t ∈ W j then a j * f t else 0)]
  refine add_le_add hv (Finset.sum_le_sum fun j _ => ?_)
  rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter, ← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left (hV j) (ha j)

/-- Cost subtotal after summing the individual pump rows within station and period. -/
theorem volume {w : τ → ℝ} {W : J → Finset τ} {a : J → ℝ}
    {μ v : ι → ℝ} {V : ι → J → ℝ} {Q A C : ι → τ → ℝ}
    (hw : ∀ t, w t = 1 + ∑ j, if t ∈ W j then a j else 0)
    (ha : ∀ j, 0 ≤ a j) (hμ : ∀ g, 0 ≤ μ g)
    (hv : ∀ g, v g ≤ ∑ t, Q g t) (hV : ∀ g j, V g j ≤ ∑ t ∈ W j, Q g t)
    (hC : ∀ g t, w t * μ g * Q g t - A g t ≤ C g t) :
    (∑ g, μ g * (v g + ∑ j, a j * V g j)) - (∑ g, ∑ t, A g t) ≤ ∑ g, ∑ t, C g t := by
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_le_sum fun g _ => ?_
  apply le_trans (sub_le_sub_right (mul_le_mul_of_nonneg_left
    (weighted_volume hw ha (hv g) (hV g)) (hμ g)) _)
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_le_sum fun t _ => ?_
  rw [← mul_assoc, mul_comm (μ g)]
  exact hC g t

end Windows
end
end Minlp.PumpFloors
