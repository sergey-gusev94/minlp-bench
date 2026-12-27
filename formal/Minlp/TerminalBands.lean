module

public import Minlp.TerminalBound
public import Mathlib.Algebra.Ring.GeomSum

@[expose] public section

/-!
# Peaking bounds with signed powers and row residuals

The inputs are absolute and relative residual allowances on the physical
rows, as in `report/topics/nuclear-root-bounds/details.tex`. Normalization
bounds total negative power before a fuel cap is available. A positive fuel
floor and a cap then give a finite flux box and a stronger terminal bound.
-/

noncomputable section
namespace Minlp.TerminalBands

open Finset Matrix Minlp.TerminalBound
variable {I : Type*} [Fintype I]

/-- Coefficients of the peaking and normalization bands at one time. -/
structure Bands (I : Type*) where
  W : I → ℝ
  c : I → ℝ
  ε : I → ℝ
  τ : I → ℝ
  εN : ℝ
  τN : ℝ
  weight : ∀ i, 0 < W i
  cap : ∀ i, 0 ≤ c i
  slack : ∀ i, 0 ≤ ε i
  relative : ∀ i, 0 ≤ τ i ∧ τ i < 1
  normRelative : 0 ≤ τN ∧ τN < 1

namespace Bands

variable (b : Bands I) {p : I → ℝ}

def Admits (p : I → ℝ) : Prop :=
  (∀ i, p i - b.c i ≤ b.ε i + b.τ i * (|p i| + b.c i)) ∧
    |b.W ⬝ᵥ p - 1| ≤ b.εN + b.τN * (1 + ∑ i, b.W i * |p i|)

def upper (i : I) := ((1 + b.τ i)*b.c i + b.ε i) / (1 - b.τ i)

def positiveMass (p : I → ℝ) := ∑ i, b.W i * max 0 (p i)

def negativeCap :=
  max 0 (((1+b.τN) * b.positiveMass b.upper - 1 + b.εN + b.τN) / (1-b.τN))

def lower (i : I) := -b.negativeCap / b.W i

omit [Fintype I] in
theorem upper_nonneg (i : I) : 0 ≤ b.upper i :=
  div_nonneg (add_nonneg (mul_nonneg (add_nonneg one_pos.le (b.relative i).1) (b.cap i))
    (b.slack i)) (sub_nonneg.mpr (b.relative i).2.le)

theorem upper_bound (hp : b.Admits p) (i : I) : p i ≤ b.upper i := by
  rcases le_total (p i) 0 with h|h
  · exact h.trans (b.upper_nonneg i)
  have hi := hp.1 i
  rw [abs_of_nonneg h] at hi
  exact (le_div_iff₀ (sub_pos.mpr (b.relative i).2)).mpr (by linarith only [hi])

/-- Bound the weighted negative mass without assuming the sign of any product. -/
theorem negative_mass (hp : b.Admits p) :
    b.positiveMass p - b.W ⬝ᵥ p ≤ b.negativeCap := by
  have hm : b.positiveMass p ≤ b.positiveMass b.upper := by
    exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
      (max_le_max le_rfl (b.upper_bound hp i)) (b.weight i).le
  have habs : (∑ i, b.W i * |p i|) = 2*b.positiveMass p - b.W ⬝ᵥ p := by
    rw [positiveMass,dotProduct,mul_sum,← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    rcases le_total (p i) 0 with h|h
    · rw [abs_of_nonpos h,max_eq_left h]; ring
    · rw [abs_of_nonneg h,max_eq_right h]; ring
  have h := (abs_le.mp hp.2).1
  rw [habs] at h
  refine le_trans ((le_div_iff₀ (sub_pos.mpr b.normRelative.2)).mpr ?_) (le_max_right _ _)
  linarith only [h, mul_le_mul_of_nonneg_left hm (add_nonneg one_pos.le b.normRelative.1)]

theorem lower_bound (hp : b.Admits p) (i : I) : b.lower i ≤ p i := by
  have hm : b.W i * max 0 (p i) - b.W i * p i ≤ b.positiveMass p - b.W ⬝ᵥ p := by
    rw [positiveMass,dotProduct,← sum_sub_distrib]
    exact single_le_sum (f := fun j => b.W j * max 0 (p j) - b.W j * p j)
      (fun j _ => sub_nonneg.mpr
        (mul_le_mul_of_nonneg_left (le_max_right _ _) (b.weight j).le)) (mem_univ i)
  rw [lower,div_le_iff₀ (b.weight i)]
  linarith only [hm.trans (b.negative_mass hp), mul_nonneg (b.weight i).le (le_max_left 0 (p i))]

theorem magnitude (hp : b.Admits p) (i : I) :
    |p i| ≤ max |b.lower i| |b.upper i| :=
  abs_le_max_abs_abs (b.lower_bound hp i) (b.upper_bound hp i)

/-- The extra lower bound `r` can come from a terminal fuel cap and a flux floor. -/
def lo (r : ℝ) (i : I) := max (b.lower i) r

def radius (r : ℝ) (i : I) := max |b.lo r i| |b.upper i|

def η (r : ℝ) := b.εN + b.τN * (1 + b.W ⬝ᵥ b.radius r)

def enlarged (r : ℝ) : Set (I → ℝ) :=
  Set.Icc (b.lo r) b.upper ∩ {p | b.W ⬝ᵥ p ∈ Set.Icc (1-b.η r) (1+b.η r)}

theorem member {r : ℝ} (hp : b.Admits p) (hr : ∀ i, r ≤ p i) :
    p ∈ b.enlarged r := by
  have hl (i : I) : b.lo r i ≤ p i := max_le (b.lower_bound hp i) (hr i)
  have hu := b.upper_bound hp
  have h : |b.W ⬝ᵥ p - 1| ≤ b.η r := by
    refine hp.2.trans (add_le_add_right (mul_le_mul_of_nonneg_left
      (add_le_add_right (sum_le_sum ?_) _) b.normRelative.1) _)
    exact fun i _ => mul_le_mul_of_nonneg_left (abs_le_max_abs_abs (hl i) (hu i)) (b.weight i).le
  exact ⟨⟨hl,hu⟩,by linarith only [(abs_le.mp h).1],by linarith only [(abs_le.mp h).2]⟩

theorem compact (r : ℝ) : IsCompact (b.enlarged r) :=
  isCompact_Icc.inter_right (isClosed_Icc.preimage (continuous_const.dotProduct continuous_id))

/-- The price charges the more expensive endpoint of each signed interval,
including the interval of admissible total mass. -/
def price (r : ℝ) (h : I → ℝ) (β : ℝ) :=
  max (β*(1-b.η r)) (β*(1+b.η r)) +
  ∑ i, max ((h i-β*b.W i) * b.lo r i) ((h i-β*b.W i) * b.upper i)

private theorem interval_price {l u x : ℝ} (a : ℝ) (hl : l ≤ x) (hu : x ≤ u) :
    a*x ≤ max (a*l) (a*u) := by
  rcases le_total a 0 with h|h
  · exact (mul_le_mul_of_nonpos_left hl h).trans (le_max_left _ _)
  · exact (mul_le_mul_of_nonneg_left hu h).trans (le_max_right _ _)

theorem price_bound {r : ℝ} (h : I → ℝ) (β : ℝ) (hp : p ∈ b.enlarged r) :
    h ⬝ᵥ p ≤ b.price r h β := by
  calc
    _ = β * (b.W ⬝ᵥ p) + ∑ i, (h i - β*b.W i) * p i := by
      simp only [dotProduct,mul_sum,← sum_add_distrib]
      exact sum_congr rfl fun i _ => by ring
    _ ≤ _ := add_le_add (interval_price β hp.2.1 hp.2.2)
      (sum_le_sum fun i _ => interval_price _ (hp.1.1 i) (hp.1.2 i))

end Bands

/-- Additional terminal data. The positive fuel floor can be inferred from
a reload calculation or supplied by a relaxed declared bound. -/
structure Terminal (I : Type*) where
  b : Bands I
  G : Matrix I I ℝ
  ε : I → ℝ
  τ : I → ℝ
  K : ℝ
  ℓ : ℝ
  δk : ℝ
  δφ : ℝ
  pos : 0 < ℓ
  cap : 0 ≤ K
  fuelSlack : 0 ≤ δk
  fluxSlack : 0 ≤ δφ
  entries : ∀ i j, 0 ≤ G i j
  relative : 0 ≤ τ

namespace Terminal

variable (t : Terminal I) {μ U : ℝ} {k φ p y : I → ℝ}

structure Accepted (μ : ℝ) (k φ p : I → ℝ) : Prop where
  power : t.b.Admits p
  fuel : ∀ i, t.ℓ ≤ k i ∧ k i ≤ t.K
  flux : ∀ i, -t.δφ ≤ φ i
  product : ∀ i, p i = k i * φ i
  eigen : ∀ i, |μ * φ i - (t.G *ᵥ p) i| ≤
    t.ε i + t.τ i * (|μ * φ i| + ∑ j, |t.G i j * p j|)

def floorPower := -t.K * t.δφ

def Φ (i : I) := max t.δφ (|t.b.upper i| / t.ℓ)

def e₀ (i : I) := t.ε i + t.τ i * (t.G *ᵥ t.b.radius t.floorPower) i

def e₁ (i : I) := t.τ i * t.Φ i

def extra (y : I → ℝ) := y ⬝ᵥ t.e₀

def loss (y : I → ℝ) :=
  (t.K + t.δk) * t.δφ * ∑ i, y i + t.K * (y ⬝ᵥ t.e₁)

def polytope := t.b.enlarged t.floorPower

theorem member (h : t.Accepted μ k φ p) : p ∈ t.polytope := by
  apply t.b.member h.power
  intro i
  rw [h.product, floorPower]
  linarith only [mul_le_mul_of_nonneg_left (h.flux i) (t.pos.le.trans (h.fuel i).1),
    mul_le_mul_of_nonneg_right (h.fuel i).2 t.fluxSlack]

theorem flux_bound (h : t.Accepted μ k φ p) (i : I) : |φ i| ≤ t.Φ i := by
  rcases le_total (φ i) 0 with hl|hl
  · rw [abs_of_nonpos hl]
    exact (neg_le.mp (h.flux i)).trans (le_max_left _ _)
  rw [abs_of_nonneg hl]
  apply le_trans _ (le_max_right _ _)
  rw [le_div_iff₀ t.pos,mul_comm]
  exact (mul_le_mul_of_nonneg_right (h.fuel i).1 hl).trans
    ((h.product i).symm.le.trans ((t.b.upper_bound h.power i).trans (le_abs_self _)))

/-- Combine the power and flux enclosures with the balanced eigenvalue row. -/
theorem weighted (h : t.Accepted μ k φ p) (hμ : 0 ≤ μ) (hy : 0 ≤ y) :
    μ * (y ⬝ᵥ p - t.loss y) ≤ t.K * (y ⬝ᵥ (t.G *ᵥ p) + t.extra y) := by
  have hp := t.member h
  have hP (i : I) : |p i| ≤ t.b.radius t.floorPower i :=
    abs_le_max_abs_abs (hp.1.1 i) (hp.1.2 i)
  exact weighted_allowance t.e₀ t.e₁ t.cap hμ hy t.fluxSlack
    (fun i => ⟨(neg_nonpos.mpr t.fuelSlack).trans (t.pos.le.trans (h.fuel i).1), (h.fuel i).2⟩)
    h.flux h.product (eigen_allowance hμ t.entries t.relative hP (t.flux_bound h) h.eigen)

/-- The robust peaking theorem applies to either sign of the terminal eigenvalue.
A zero denominator reserve cannot certify the bound. -/
theorem robust_peak (h : t.Accepted μ k φ p) (hy : 0 ≤ y) (hU : 0 ≤ U)
    (reserve : ∀ q ∈ t.polytope, t.loss y < y ⬝ᵥ q)
    (support : ∀ q ∈ t.polytope,
      (t.K • (t.Gᵀ *ᵥ y) - U • y) ⬝ᵥ q + t.K * t.extra y + U * t.loss y ≤ 0) :
    μ ≤ U := by
  rcases le_total μ 0 with hμ|hμ
  · exact hμ.trans hU
  exact support_certificate (t.weighted h hμ hy) (reserve _ (t.member h)) (support _ (t.member h))

/-- Two prices suffice for a certificate on the signed box and both mass bounds. -/
theorem priced_peak (h : t.Accepted μ k φ p) (hy : 0 ≤ y) (hU : 0 ≤ U)
    {β γ : ℝ}
    (reserve : t.b.price t.floorPower (-y) β < -t.loss y)
    (support : t.b.price t.floorPower (t.K • (t.Gᵀ *ᵥ y) - U • y) γ +
      t.K * t.extra y + U * t.loss y ≤ 0) : μ ≤ U := by
  apply t.robust_peak h hy hU
  · intro q hq
    simpa using (t.b.price_bound (-y) β hq).trans_lt reserve
  · intro q hq
    exact le_trans (add_le_add_left (add_le_add_left (t.b.price_bound _ γ hq) _) _) support

end Terminal

section Rounding

/-- The widened box and a distance below one half force a unique binary selector. -/
theorem binary_selector {x ι : ℝ} (hl : -1/2 < x) (hu : x < 3/2) (hi : ι < 1/2)
    (hn : ∃ n : ℤ, |x - n| ≤ ι) :
    ∃! n : ℤ, (n = 0 ∨ n = 1) ∧ |x - n| ≤ ι := by
  obtain ⟨n,hn⟩ := hn
  have h₁ : (-1:ℤ) < n := by
    exact_mod_cast (show (-1:ℝ) < n by linarith [(abs_le.mp hn).2])
  have h₂ : n < (2:ℤ) := by
    exact_mod_cast (show (n:ℝ) < 2 by linarith [(abs_le.mp hn).1])
  refine ⟨n,⟨by omega,hn⟩,?_⟩
  rintro m ⟨_,hm⟩
  have hmn := abs_sub_le (m : ℝ) x n
  rw [abs_sub_comm (m : ℝ) x] at hmn
  have hdist : |m-n| < (1:ℤ) := by
    exact_mod_cast (show |(m:ℝ)-n| < 1 by linarith)
  obtain ⟨_,_⟩ := abs_lt.mp hdist
  omega

theorem alias_error {x y z ε τ D ι : ℝ} (ht : 0 ≤ τ) (hu : τ < 1)
    (hy : |y| ≤ D) (hz : |y-z| ≤ ι) (h : |x-y| ≤ ε + τ*(|x|+|y|)) :
    |x-z| ≤ ι + (ε+2*τ*D)/(1-τ) := by
  have hx : |x| ≤ |x-y| + |y| := by simpa using abs_sub_le x y 0
  have hd : |x-y| ≤ (ε+2*τ*D)/(1-τ) := by
    rw [le_div_iff₀ (sub_pos.mpr hu)]
    linarith only [h,mul_le_mul_of_nonneg_left hx ht,mul_le_mul_of_nonneg_left hy ht]
  linarith only [abs_sub_le x y z,hz,hd]

/-- A spacing bound on the rounded row converts a strict residual test
to an exact equality. This applies to the node and type-volume equations. -/
theorem rounded_exact {c y z ρ : I → ℝ} {s ε d : ℝ}
    (h : |c ⬝ᵥ y - s| ≤ ε) (hr : ∀ i, |y i-z i| ≤ ρ i)
    (lattice : c ⬝ᵥ z ≠ s → d ≤ |c ⬝ᵥ z - s|)
    (test : ε + ∑ i, |c i| * ρ i < d) : c ⬝ᵥ z = s := by
  have he : |c ⬝ᵥ y - c ⬝ᵥ z| ≤ ∑ i, |c i| * ρ i := by
    rw [← dotProduct_sub]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (hr i) (abs_nonneg _)
  by_contra hne
  have ht := abs_sub_le (c ⬝ᵥ z) (c ⬝ᵥ y) s
  rw [abs_sub_comm (c ⬝ᵥ z) (c ⬝ᵥ y)] at ht
  linarith only [ht,h,he,test,lattice hne]

end Rounding

section Burns

/-- Residual bound on a burn from `k` to `k'`. -/
def Burn (k k' p a ε τ : ℝ) : Prop :=
  |k' - k + a*p| ≤ ε + τ*(|k'| + |k| + a*|p|)

variable {k k' p a ε τ P : ℝ}

/-- A node-specific affine step, including a possibly negative flux floor. -/
theorem burn_step (h : Burn k k' p a ε τ) (ha : 0 ≤ a) (hτ : 0 ≤ τ)
    (hu : τ < 1) (hb : |p| ≤ P) (hk : 0 ≤ k) (hk' : 0 ≤ k')
    {φ f : ℝ} (hp : p = k * φ) (hf : f ≤ φ) :
    k' ≤ ((1+τ-a*f)/(1-τ))*k + (ε+τ*a*P)/(1-τ) := by
  unfold Burn at h
  rw [abs_of_nonneg hk,abs_of_nonneg hk'] at h
  have hl : k*f ≤ p := hp ▸ mul_le_mul_of_nonneg_left hf hk
  rw [div_mul_eq_mul_div,← add_div,le_div_iff₀ (sub_pos.mpr hu)]
  linarith only [(abs_le.mp h).2,mul_le_mul_of_nonneg_left hl ha,
    mul_le_mul_of_nonneg_left hb (mul_nonneg hτ ha)]

/-- A signed burn stays inside an affine envelope. The floor `A` covers
the case where the preceding fuel is negative. -/
theorem signed_burn (h : Burn k k' p a ε τ) (ha : 0 ≤ a) (hτ : 0 ≤ τ)
    (hu : τ < 1) (hb : |p| ≤ P) {ℓ φ δ δφ A B q e : ℝ}
    (hk : -δ ≤ k) (hk' : -δ ≤ k') (hp : p = k*φ) (hl : ℓ ≤ p) (hf : -δφ ≤ φ)
    (hδ : δ ≤ A) (hc : (a*(-ℓ)+ε+τ*(δ+a*P))/(1-τ) ≤ A)
    (hq : (1+τ+a*δφ)/(1-τ) ≤ q) (he : (ε+τ*a*P)/(1-τ) ≤ e)
    (hB : |k| ≤ B) (hb' : A ≤ q*B+e) (hqn : 0 ≤ q) :
    |k'| ≤ q*B+e := by
  rcases le_total k' 0 with hs|hs
  · rw [abs_of_nonpos hs]
    linarith only [hk',hδ,hb']
  rw [abs_of_nonneg hs]
  rcases le_total k 0 with ht|ht
  · unfold Burn at h
    rw [abs_of_nonneg hs,abs_of_nonpos ht] at h
    refine le_trans (le_trans ?_ hc) hb'
    rw [le_div_iff₀ (sub_pos.mpr hu)]
    linarith only [(abs_le.mp h).2,ht,mul_le_mul_of_nonneg_left hl ha,
      mul_le_mul_of_nonneg_left hk hτ,mul_le_mul_of_nonneg_left hb (mul_nonneg hτ ha)]
  have hstep := burn_step h ha hτ hu hb ht hs hp hf
  rw [mul_neg,sub_neg_eq_add] at hstep
  exact hstep.trans (add_le_add ((mul_le_mul_of_nonneg_right hq ht).trans
    (mul_le_mul_of_nonneg_left ((le_abs_self _).trans hB) hqn)) he)

/-- Compose time-dependent affine bounds, including time zero and all partial cycles. -/
theorem propagate {T : ℕ} {x q e Q E : ℕ → ℝ} {M : ℝ}
    (h₀ : x 0 ≤ M) (hQ : Q 0 = 1) (hE : E 0 = 0)
    (step : ∀ t < T, x (t+1) ≤ q t*x t + e t)
    (hq : ∀ t < T, 0 ≤ q t) (mul : ∀ t < T, Q (t+1) = q t*Q t)
    (add : ∀ t < T, E (t+1) = q t*E t + e t) (t : ℕ) (ht : t ≤ T) :
    x t ≤ Q t*M + E t := by
  induction t with
  | zero => simpa [hQ,hE] using h₀
  | succ t ih =>
    have h : t < T := ht
    rw [mul t h, add t h, mul_assoc,← add_assoc,← mul_add]
    exact (step t h).trans (add_le_add_left (mul_le_mul_of_nonneg_left (ih h.le) (hq t h)) _)

/-- A per-burn debit for the F1 fuel floor. -/
theorem burn_loss (h : Burn k k' p a ε τ) (ha : 0 ≤ a) (hτ : 0 ≤ τ)
    (hb : |p| ≤ P) {u K : ℝ} (hp : p ≤ u) (hk : |k| ≤ K) (hk' : |k'| ≤ K) :
    k - k' ≤ a*u + ε + τ*(2*K + a*P) := by
  unfold Burn at h
  have hm := mul_le_mul_of_nonneg_left
    (add_le_add (add_le_add hk' hk) (mul_le_mul_of_nonneg_left hb ha)) hτ
  linarith only [(abs_le.mp h).1,hm,mul_le_mul_of_nonneg_left hp ha]

end Burns

section Reload

variable {x ε τ D B : ℝ}

private theorem abs_slack (hd : 0 ≤ D) (h : -D ≤ x) : |x| ≤ x + 2*D := by
  apply abs_le.mpr
  constructor <;> linarith

/-- The assignment band and negative selector slacks control the absolute
mass of the actual selectors, including unselected donors. -/
theorem assignment_mass {y δ : I → ℝ} (hd : ∀ i, 0 ≤ δ i) (hδ : ∀ i, -δ i ≤ y i) (ht : τ < 1)
    (h : |(∑ i, y i) - 1| ≤ ε + τ*(1 + ∑ i, |y i|)) :
    ∑ i, |y i| ≤ (1+ε+τ+2*∑ i, δ i)/(1-τ) := by
  have he := sum_le_sum (s := univ) (fun i _ => abs_slack (hd i) (hδ i))
  rw [sum_add_distrib,← mul_sum] at he
  rw [le_div_iff₀ (sub_pos.mpr ht)]
  linarith only [he,(abs_le.mp h).2]

/-- The alternative selector mass bound uses the exact rounded node equation. -/
theorem rounded_mass {y z ρ : I → ℝ} (hz : ∀ i, 0 ≤ z i)
    (hrow : ∑ i, z i = 1) (hd : ∀ i, |y i-z i| ≤ ρ i) :
    ∑ i, |y i| ≤ 1 + ∑ i, ρ i := by
  rw [← hrow, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  have h : |y i| ≤ |y i-z i| + |z i| := by simpa using abs_sub_le (y i) (z i) 0
  rw [abs_of_nonneg (hz i)] at h
  linarith only [h,hd i]

/-- F2. Weighted source values can include the fresh source and all donors.
The common bound `B` can depend on the unknown maximum initial fuel. -/
theorem copy_reload {y v : I → ℝ} {S : ℝ} (hτ : 0 ≤ τ) (ht : τ < 1)
    (hb : 0 ≤ B) (hm : ∑ i, |y i| ≤ S) (hv : ∀ i, |v i| ≤ B)
    (h : |x - y ⬝ᵥ v| ≤ ε + τ*(|x| + ∑ i, |y i*v i|)) :
    |x| ≤ ((1+τ)*S/(1-τ))*B + ε/(1-τ) := by
  have hs : (∑ i, |y i*v i|) ≤ S*B := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_right hm hb)
    rw [sum_mul]
    refine sum_le_sum fun i _ => ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (hv i) (abs_nonneg _)
  have hxy : |x| ≤ |x-y ⬝ᵥ v| + |y ⬝ᵥ v| := by simpa using abs_sub_le x (y ⬝ᵥ v) 0
  have hy : |y ⬝ᵥ v| ≤ S*B := (abs_sum_le_sum_abs _ _).trans hs
  rw [div_mul_eq_mul_div,← add_div,le_div_iff₀ (sub_pos.mpr ht)]
  linarith only [hxy,hy,h,mul_le_mul_of_nonneg_left hs hτ]

/-- F2. The two cases are fresh reload and donor contraction. -/
theorem copy_contraction {M K q E g h : ℝ}
    (hm : M ≤ g * max K (q*M+E) + h) (test : g*q < 1) :
    M ≤ max (g*K+h) ((g*E+h)/(1-g*q)) := by
  rcases le_total K (q*M+E) with hl|hl
  · rw [max_eq_right hl] at hm
    exact le_trans ((le_div_iff₀ (sub_pos.mpr test)).mpr (by linarith only [hm])) (le_max_right _ _)
  · rw [max_eq_left hl] at hm
    exact hm.trans (le_max_left _ _)

/-- F3. Each amount uses the rounded value of its own selector. -/
theorem amount_bound {z K y r ρ : ℝ} (hK : 0 ≤ K) (hr : 0 ≤ r)
    (hd : |y-r| ≤ ρ) (he : 0 ≤ ε) (hτ : 0 ≤ τ) (ht : τ < 1)
    (h : z - K*y ≤ ε + τ*(|z| + K*|y|)) :
    z ≤ K*((1+τ)/(1-τ))*r + (K*(1+τ)*ρ+ε)/(1-τ) := by
  rw [← mul_div_assoc,div_mul_eq_mul_div,← add_div,le_div_iff₀ (sub_pos.mpr ht)]
  rcases le_total z 0 with hz|hz
  · have hρ := (abs_nonneg _).trans hd
    exact (mul_nonpos_of_nonpos_of_nonneg hz (sub_nonneg.mpr ht.le)).trans
      (add_nonneg (mul_nonneg (mul_nonneg hK (by linarith)) hr)
        (add_nonneg (mul_nonneg (mul_nonneg hK (by linarith)) hρ) he))
  rw [abs_of_nonneg hz] at h
  have hy : |y| ≤ r+ρ := by
    have h₁ : |y| ≤ |y-r| + |r| := by simpa using abs_sub_le y r 0
    rw [abs_of_nonneg hr] at h₁
    linarith only [h₁,hd]
  linarith only [h,mul_le_mul_of_nonneg_left ((le_abs_self _).trans hy) hK,
    mul_le_mul_of_nonneg_left hy (mul_nonneg hτ hK)]

/-- F3. The rounded row charges each distinct selector once. -/
theorem amount_sources {K f r χ ρ : ℝ} {z y d : I → ℝ}
    (hK : 0 ≤ K) (hr : 0 ≤ r) (hf : |f-r| ≤ ρ) (hc : 1 ≤ χ)
    (hrow : r + ∑ i, y i = 1) (hz : ∀ i, z i ≤ K*χ*y i + d i) :
    K*f + ∑ i, z i ≤ K*χ + K*ρ + ∑ i, d i := by
  have hsum := sum_le_sum (s := univ) (fun i _ => hz i)
  rw [sum_add_distrib,← mul_sum] at hsum
  linarith only [hsum,congrArg (K*χ * ·) hrow,mul_le_mul_of_nonneg_left (abs_le.mp hf).2 hK,
    mul_le_mul_of_nonneg_left hc (mul_nonneg hK hr)]

/-- F3. A reload band gives an initial cap even if some amounts are negative. -/
theorem amount_reload {K f δ : ℝ} {z d : I → ℝ}
    (hK : 0 ≤ K) (hδ : 0 ≤ δ) (hd : ∀ i, 0 ≤ d i) (hf : -δ ≤ f) (hz : ∀ i, -d i ≤ z i)
    (hτ : 0 ≤ τ) (ht : τ < 1) (hk : 0 ≤ x)
    (hb : K*f + ∑ i, z i ≤ B)
    (h : |x - (K*f + ∑ i, z i)| ≤ ε + τ*(|x| + K*|f| + ∑ i, |z i|)) :
    x ≤ ((1+τ)*B + ε + 2*τ*(K*δ+∑ i, d i))/(1-τ) := by
  have hs := sum_le_sum (s := univ) (fun i _ => abs_slack (hd i) (hz i))
  rw [sum_add_distrib,← mul_sum] at hs
  rw [abs_of_nonneg hk] at h
  rw [le_div_iff₀ (sub_pos.mpr ht)]
  linarith only [(abs_le.mp h).2,hb,mul_le_mul_of_nonneg_left hb hτ,
    mul_le_mul_of_nonneg_left hs hτ,mul_le_mul_of_nonneg_left (abs_slack hδ hf) (mul_nonneg hτ hK)]

end Reload

section Types

variable {J : Type*}

/-- F1. The same discrepancy estimate applies to reload and volume-weighted
average rows. Use the weighted distances for the latter. -/
theorem type_discrepancy {x ε τ H : ℝ} {y z ρ v : I → ℝ}
    (hτ : 0 ≤ τ) (ht : τ < 1) (hv : ∀ i, |v i| ≤ H)
    (hz : ∀ i, 0 ≤ z i) (hm : ∑ i, z i = 1) (hd : ∀ i, |y i-z i| ≤ ρ i)
    (h : |x-y ⬝ᵥ v| ≤ ε + τ*(|x| + ∑ i, |y i*v i|)) :
    |x-z ⬝ᵥ v| ≤ ε/(1-τ) + ((2*τ+(1+τ)*∑ i, ρ i)/(1-τ))*H := by
  have main : ∑ i, |z i*v i| ≤ H := by
    calc
      _ ≤ ∑ i, z i*H := sum_le_sum fun i _ => by
        rw [abs_mul,abs_of_nonneg (hz i)]
        exact mul_le_mul_of_nonneg_left (hv i) (hz i)
      _ = H := by rw [← sum_mul,hm,one_mul]
  have err : ∑ i, |y i*v i - z i*v i| ≤ (∑ i, ρ i)*H := by
    rw [sum_mul]
    refine sum_le_sum fun i _ => ?_
    rw [← sub_mul,abs_mul]
    exact mul_le_mul (hd i) (hv i) (abs_nonneg _) ((abs_nonneg _).trans (hd i))
  have diff : |y ⬝ᵥ v - z ⬝ᵥ v| ≤ (∑ i, ρ i)*H := by
    rw [dotProduct,dotProduct,← sum_sub_distrib]
    exact (abs_sum_le_sum_abs _ _).trans err
  have he : ∑ i, |y i*v i| ≤ (∑ i, ρ i)*H + H := by
    refine le_trans ?_ (add_le_add err main)
    rw [← sum_add_distrib]
    exact sum_le_sum fun i _ => by simpa using abs_sub_le (y i*v i) (z i*v i) 0
  have hx : |x| ≤ |x-z ⬝ᵥ v| + H := by
    have hr : |x| ≤ |x-z ⬝ᵥ v| + |z ⬝ᵥ v| := by simpa using abs_sub_le x (z ⬝ᵥ v) 0
    exact hr.trans (add_le_add_right ((abs_sum_le_sum_abs _ _).trans main) _)
  rw [div_mul_eq_mul_div,← add_div,le_div_iff₀ (sub_pos.mpr ht)]
  linarith only [abs_sub_le x (y ⬝ᵥ v) (z ⬝ᵥ v),diff,h,
    mul_le_mul_of_nonneg_left (add_le_add hx he) hτ]

/-- F1. Pay one reload discrepancy, the burn envelope, and one average
discrepancy along a predecessor edge. -/
theorem type_edge {w k₀ kT : I → ℝ} {A q E dr da pred v : ℝ}
    (hw : ∀ i, 0 ≤ w i) (hm : ∑ i, w i = 1) (hq : 0 ≤ q) (hd : 0 ≤ dr)
    (hr : ∀ i, 0 < w i → |k₀ i-pred| ≤ dr)
    (hb : ∀ i, |kT i| ≤ q * max A |k₀ i| + E)
    (ha : |v - w ⬝ᵥ kT| ≤ da) :
    |v| ≤ q * max A |pred| + (q*dr+E+da) := by
  let B := q * (max A |pred| + dr) + E
  have hsum : |w ⬝ᵥ kT| ≤ B := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    calc
      _ ≤ ∑ i, w i*B := by
        refine sum_le_sum fun i _ => ?_
        rw [abs_mul,abs_of_nonneg (hw i)]
        rcases (hw i).eq_or_lt with h|h
        · rw [← h,zero_mul,zero_mul]
        apply mul_le_mul_of_nonneg_left _ h.le
        refine (hb i).trans (add_le_add_left (mul_le_mul_of_nonneg_left (max_le ?_ ?_) hq) _)
        · exact (le_max_left _ _).trans (le_add_of_nonneg_right hd)
        · have hx : |k₀ i| ≤ |k₀ i-pred| + |pred| := by simpa using abs_sub_le (k₀ i) pred 0
          linarith only [hx,hr i h,le_max_right A |pred|]
      _ = B := by rw [← sum_mul,hm,one_mul]
  have hv : |v| ≤ |v-w ⬝ᵥ kT| + |w ⬝ᵥ kT| := by simpa using abs_sub_le v (w ⬝ᵥ kT) 0
  unfold B at hsum
  linarith only [hv,hsum,ha]

/-- F1. Depth counts old edges, with fresh types at zero. The gain `b`
includes off-support terms. The conclusion also covers zero old edges. -/
theorem type_contraction {v : J → ℝ} {depth : J → ℕ} {n : ℕ} {A H q a b : ℝ}
    (hA : 0 ≤ A) (hq : 1 ≤ q) (ha : 0 ≤ a+b*H)
    (hdepth : ∀ j, depth j ≤ n)
    (step : ∀ j, |v j| ≤ A ∨ ∃ g, depth g < depth j ∧
      |v j| ≤ q * max A |v g| + (a + b*H))
    (maximum : ∀ U, A ≤ U → (∀ j, |v j| ≤ U) → H ≤ U)
    (test : (∑ i ∈ range n, q^i)*b < 1) :
    H ≤ (q^n*A + (∑ i ∈ range n, q^i)*a) / (1-(∑ i ∈ range n, q^i)*b) := by
  let cap (m : ℕ) := q^m*A + (∑ i ∈ range m, q^i)*(a+b*H)
  have hq' := zero_le_one.trans hq
  have fresh (m : ℕ) : A ≤ cap m := le_add_of_le_of_nonneg
    (le_mul_of_one_le_left hA (one_le_pow₀ hq))
    (mul_nonneg (sum_nonneg fun i _ => pow_nonneg hq' i) ha)
  have bound (m : ℕ) (j : J) (h : depth j ≤ m) : |v j| ≤ cap m := by
    induction m generalizing j with
    | zero =>
      rcases step j with hj|⟨g,hg,_⟩
      · exact hj.trans (fresh _)
      · omega
    | succ m ih =>
      rcases step j with hj|⟨g,hg,hb⟩
      · exact hj.trans (fresh _)
      have h₁ := max_le (fresh m) (ih g (by omega))
      refine (hb.trans (add_le_add_left (mul_le_mul_of_nonneg_left h₁ hq') _)).trans_eq ?_
      unfold cap
      rw [geom_sum_succ,pow_succ]
      ring
  have h := maximum (cap n) (fresh n) (fun j => bound n j (hdepth j))
  unfold cap at h
  rw [le_div_iff₀ (sub_pos.mpr test)]
  linarith only [h]

/-- F1. An error debit at each predecessor and each burn cycle gives a
uniform fuel floor. A positive result supplies the terminal flux bound. -/
theorem type_floor {v : J → ℝ} {depth : J → ℕ} {n : ℕ} {K dr da Q x : ℝ}
    (hdepth : ∀ j, depth j ≤ n) (hd : 0 ≤ dr+Q+da)
    (step : ∀ j, v j = K ∨ ∃ g, depth g < depth j ∧ v g - (dr+Q+da) ≤ v j)
    (j : J) (hx : v j - (dr+Q) ≤ x) :
    K - (n+1 : ℝ)*(dr+Q) - n*da ≤ x := by
  have bound (m : ℕ) (g : J) (h : depth g ≤ m) : K-m*(dr+Q+da) ≤ v g := by
    induction m generalizing g with
    | zero =>
      rcases step g with hg|⟨a,ha,_⟩
      · simp [hg]
      · omega
    | succ m ih =>
      push_cast
      rcases step g with hg|⟨a,ha,he⟩
      · exact hg.symm ▸ sub_le_self _ (mul_nonneg (by positivity) hd)
      · linarith only [ih a (by omega),he]
  linarith only [hx,bound n j (hdepth j)]

/-- Upper bounds on the burn and discrepancy coefficients in F1. -/
structure TypeLimits where
  q : ℝ
  E : ℝ
  αr : ℝ
  βr : ℝ
  αa : ℝ
  βa : ℝ
  growth : 1 ≤ q
  burn : 0 ≤ E
  reload : 0 ≤ αr ∧ 0 ≤ βr
  average : 0 ≤ αa ∧ 0 ≤ βa

namespace TypeLimits

variable (d : TypeLimits)

def c := d.q * (1+d.βr)
def offset := d.q*d.αr + d.E
def a := d.offset + d.αa + d.βa*d.offset
def b := d.q*d.βr + d.βa*d.c

def typeCap (n : ℕ) (A : ℝ) :=
  (d.q^n*A + (∑ i ∈ range n, d.q^i)*d.a) / (1-(∑ i ∈ range n, d.q^i)*d.b)

/-- Combine rounded selections, predecessor averages and the signed burn
envelope. The maxima `M` and `H` belong to an arbitrary accepted point.
The conclusion bounds them using only the row coefficients and depth. -/
theorem cap {A H M : ℝ} {n T : ℕ} {v : J → ℝ} {s : I → J}
    {k : ℕ → I → ℝ} {depth : J → ℕ} (hA : 0 ≤ A)
    (hdepth : ∀ j, depth j ≤ n) (hH : A ≤ H) (hv : ∀ j, |v j| ≤ H)
    (hmax : ∀ U, A ≤ U → (∀ j, |v j| ≤ U) → H ≤ U)
    (hM : ∀ U, (∀ i, ∀ t ≤ T, |k t i| ≤ U) → M ≤ U)
    (reload : ∀ i, |k 0 i-v (s i)| ≤ d.αr+d.βr*H)
    (burn : ∀ i, ∀ t ≤ T, |k t i| ≤ d.q * max A |k 0 i| + d.E)
    (source : ∀ j, |v j| ≤ A ∨ ∃ (g : J) (w : I → ℝ), depth g < depth j ∧
      (∀ i, 0 ≤ w i) ∧ (∑ i, w i = 1) ∧ (∀ i, 0 < w i → s i = g) ∧
      |v j - w ⬝ᵥ k T| ≤ d.αa+d.βa*M)
    (test : (∑ i ∈ range n, d.q^i)*d.b < 1) :
    H ≤ d.typeCap n A ∧ M ≤ d.c*d.typeCap n A + d.offset := by
  have hq := zero_le_one.trans d.growth
  have h₀ := hA.trans hH
  have hr := add_nonneg d.reload.1 (mul_nonneg d.reload.2 h₀)
  have hc : 0 ≤ d.c := mul_nonneg hq (add_nonneg zero_le_one d.reload.2)
  have ho : 0 ≤ d.offset := add_nonneg (mul_nonneg hq d.reload.1) d.burn
  have hm : M ≤ d.c*H + d.offset := by
    apply hM
    intro i t ht
    have hu : |k 0 i| ≤ |k 0 i-v (s i)| + |v (s i)| := by
      simpa using abs_sub_le (k 0 i) (v (s i)) 0
    have hb : max A |k 0 i| ≤ H+(d.αr+d.βr*H) :=
      max_le (hH.trans (le_add_of_nonneg_right hr)) (by linarith only [hu,reload i,hv (s i)])
    refine (burn i t ht).trans ((add_le_add_left (mul_le_mul_of_nonneg_left hb hq) _).trans_eq ?_)
    unfold c offset
    ring
  suffices h : H ≤ d.typeCap n A from
    ⟨h,hm.trans (add_le_add_left (mul_le_mul_of_nonneg_left h hc) _)⟩
  have ha : 0 ≤ d.a+d.b*H := add_nonneg
    (add_nonneg (add_nonneg ho d.average.1) (mul_nonneg d.average.2 ho))
    (mul_nonneg (add_nonneg (mul_nonneg hq d.reload.2) (mul_nonneg d.average.2 hc)) h₀)
  refine type_contraction hA d.growth ha hdepth ?_ hmax test
  intro j
  rcases source j with h|⟨g,w,hg,hw,hs,hj,havg⟩
  · exact Or.inl h
  refine Or.inr ⟨g,hg,?_⟩
  have r (i : I) (hi : 0 < w i) : |k 0 i-v g| ≤ d.αr+d.βr*H := by
    rw [← hj i hi]
    exact reload i
  have h := type_edge hw hs hq hr r (fun i => burn i T le_rfl) havg
  have h' := mul_le_mul_of_nonneg_left hm d.average.2
  unfold a b offset at *
  linarith only [h,h']

end TypeLimits
end Types
end Minlp.TerminalBands
