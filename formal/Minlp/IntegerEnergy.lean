module

public import Minlp.Quadratic
public import Mathlib.Algebra.Order.Round
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Order.Filter.AtTopBot.Archimedean
public import Mathlib.Order.Interval.Set.ProjIcc

@[expose] public section

/-!
# Integer energy bounds for quadratic inequalities

The cross coefficients are coefficients of monomials. Each edge contributes
half its absolute coefficient to each endpoint. Dropping the resulting
squares gives a separable lower bound, both at integer points and with an
integrality tolerance. See `report/topics/integer-energy/method.tex`.
-/

noncomputable section
namespace Minlp.IntegerEnergy
open Set Filter

section Univariate

variable (p : Quadratic ℝ)

/-- A positive quadratic or a constant. -/
def Eligible : Prop := 0 < p.a ∨ p.a = 0 ∧ p.b = 0

def integerMin : ℝ := p.eval (round p.vertex)

private theorem vertex_eq (ha : 0 < p.a) : p.vertex * (2*p.a) = -p.b :=
  div_mul_cancel₀ _ (mul_ne_zero two_ne_zero ha.ne')

theorem integer_min (ha : Eligible p) (n : ℤ) : integerMin p ≤ p.eval n := by
  unfold integerMin Quadratic.eval
  rcases ha with ha | ⟨ha,hb⟩
  · have hsq := sq_le_sq.mpr (round_le p.vertex n)
    have hv := vertex_eq p ha
    linarith only [mul_le_mul_of_nonneg_left hsq ha.le,
      congrArg (· * (round p.vertex : ℝ)) hv, congrArg (· * (n : ℝ)) hv]
  · simp [ha,hb]

/-- The two integers bracketing the vertex suffice even when it is integral. -/
theorem integer_min_eq (ha : Eligible p) :
    integerMin p = min (p.eval ⌊p.vertex⌋) (p.eval ((⌊p.vertex⌋ : ℝ)+1)) := by
  have h := integer_min p ha (⌊p.vertex⌋+1)
  push_cast at h
  refine le_antisymm (le_min (integer_min p ha _) h) ?_
  have hf := Int.floor_le_ceil p.vertex
  have hc := Int.ceil_le_floor_add_one p.vertex
  have hr : round p.vertex = ⌊p.vertex⌋ ∨ round p.vertex = ⌊p.vertex⌋ + 1 := by
    unfold round
    split <;> omega
  unfold integerMin
  rcases hr with h|h
  · rw [h]; exact min_le_left _ _
  · rw [h,Int.cast_add,Int.cast_one]; exact min_le_right _ _

private theorem no_lower (h : p.a < 0 ∨ (p.a = 0 ∧ p.b < 0)) (m : ℝ) :
    ∃ n : ℤ, p.eval n < m :=
  ((p.tendsToMinusInfinity h |>.comp tendsto_intCast_atTop_atTop).eventually
    (eventually_lt_atBot m)).exists

/-- These are exactly the cases with a finite lower bound over all integers. -/
theorem integer_lower_iff : (∃ m : ℝ, ∀ n : ℤ, m ≤ p.eval n) ↔ Eligible p := by
  constructor
  · rintro ⟨m,hm⟩
    rcases lt_trichotomy p.a 0 with ha | ha | ha
    · obtain ⟨n,hn⟩ := no_lower p (.inl ha) m
      exact (hn.not_ge (hm n)).elim
    · refine Or.inr ⟨ha,?_⟩
      rcases lt_trichotomy p.b 0 with hb | hb | hb
      · obtain ⟨n,hn⟩ := no_lower p (.inr ⟨ha,hb⟩) m
        exact (hn.not_ge (hm n)).elim
      · exact hb
      · obtain ⟨n,hn⟩ := no_lower ⟨p.a,-p.b,p.c⟩ (.inr ⟨ha,neg_neg_of_pos hb⟩) m
        have h := hm (-n)
        simp only [Quadratic.eval,Int.cast_neg] at h hn
        linarith
    · exact Or.inl ha
  · exact fun h => ⟨_,integer_min p h⟩

/-- Clamp a nearest integer to the interval. The output belongs to it by construction. -/
theorem bounded_min {l u : ℤ} (h : l ≤ u) (ha : 0 < p.a)
    (n : ℤ) (hn : n ∈ Icc l u) :
    p.eval (projIcc l u h (round p.vertex) : ℤ) ≤ p.eval n := by
  have hv := vertex_eq p ha
  have hd := abs_le.mp (abs_sub_round p.vertex)
  rcases lt_or_ge (round p.vertex) l with hl|hl
  · rw [projIcc_of_le_left h hl.le]
    have he : (↑(round p.vertex) : ℝ) + 1 ≤ l := by exact_mod_cast hl
    have hn' : (l : ℝ) ≤ n := by exact_mod_cast hn.1
    apply p.fromLeft hn'
    linarith only [hv,mul_nonneg ha.le (show 0 ≤ (n : ℝ)+l-2*p.vertex by linarith)]
  rcases lt_or_ge u (round p.vertex) with hu|hu
  · rw [projIcc_of_right_le h hu.le]
    have he : (u : ℝ) + 1 ≤ round p.vertex := by exact_mod_cast hu
    have hn' : (n : ℝ) ≤ u := by exact_mod_cast hn.2
    apply p.fromRight hn'
    linarith only [hv,mul_nonpos_of_nonneg_of_nonpos ha.le
      (show (n : ℝ)+u-2*p.vertex ≤ 0 by linarith)]
  rw [projIcc_of_mem h (show round p.vertex ∈ Icc l u from ⟨hl,hu⟩)]
  exact integer_min p (.inl ha) n

/-- In the linear case only the improving endpoint needs to be finite. -/
theorem linear_min (ha : p.a = 0) (t n : ℤ)
    (h : (0 ≤ p.b ∧ t ≤ n) ∨ (p.b ≤ 0 ∧ n ≤ t)) : p.eval t ≤ p.eval n := by
  simp only [Quadratic.eval,ha,zero_mul,zero_add]
  apply add_le_add_left
  rcases h with ⟨hb,ht⟩|⟨hb,ht⟩
  · exact mul_le_mul_of_nonneg_left (by exact_mod_cast ht) hb
  · exact mul_le_mul_of_nonpos_left (by exact_mod_cast ht) hb

def slope (t : ℝ) := 2*p.a*t + p.b

def sensitivity : ℝ :=
  max |slope p ⌊p.vertex⌋| |slope p ((⌊p.vertex⌋ : ℝ)+1)|

private theorem tangent (ha : 0 < p.a) (t x : ℝ) :
    p.eval t + slope p t * (x-t) ≤ p.eval x := by
  unfold Quadratic.eval slope
  linarith only [mul_nonneg ha.le (sq_nonneg (x-t))]

/-- A one-sided tangent suffices for every tolerance. Choose its base by
which side of the vertex contains the nearby integer. -/
theorem integrality_slack (ha : Eligible p) {x δ : ℝ} {n : ℤ} (hx : |x-n| ≤ δ) :
    integerMin p - δ * sensitivity p ≤ p.eval x := by
  rcases ha with ha|⟨ha,hb⟩
  · have hd := (abs_nonneg _).trans hx
    have hv := vertex_eq p ha
    let f := ⌊p.vertex⌋
    rcases le_or_gt n f with h|h
    · have hl : slope p f ≤ 0 := by
        unfold slope
        linarith only [hv, mul_le_mul_of_nonneg_right (Int.floor_le p.vertex) ha.le]
      have hn : (n : ℝ) ≤ f := by exact_mod_cast h
      have hn' : x - f ≤ δ := by linarith [(abs_le.mp hx).2]
      have hs : -slope p f ≤ sensitivity p :=
        (neg_le_abs _).trans (le_max_left _ _)
      exact le_trans (by linarith only [integer_min p (.inl ha) f,
        mul_le_mul_of_nonpos_left hn' hl,mul_le_mul_of_nonneg_left hs hd])
        (tangent p ha f x)
    · have hl : 0 ≤ slope p ((f : ℝ)+1) := by
        unfold slope
        linarith only [hv,mul_le_mul_of_nonneg_right (Int.lt_floor_add_one p.vertex).le ha.le]
      have hn : (f : ℝ)+1 ≤ n := by exact_mod_cast h
      have hn' : -δ ≤ x-((f : ℝ)+1) := by linarith [(abs_le.mp hx).1]
      have hs : slope p ((f : ℝ)+1) ≤ sensitivity p :=
        (le_abs_self _).trans (le_max_right _ _)
      have hm := integer_min p (.inl ha) (f+1)
      push_cast at hm
      exact le_trans (by linarith only [hm, mul_le_mul_of_nonneg_left hn' hl,
        mul_le_mul_of_nonneg_left hs hd]) (tangent p ha ((f : ℝ)+1) x)
  · simp [integerMin,Quadratic.eval,sensitivity,slope,ha,hb]

end Univariate

/-- Each edge indexes a cross term. Repeated pairs are allowed. -/
structure Row (V E : Type*) where
  c : ℝ
  a : V → ℝ
  b : V → ℝ
  left : E → V
  right : E → V
  d : E → ℝ

namespace Row

variable {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V] (q : Row V E)

def eval (x : V → ℝ) :=
  q.c + (∑ i, (q.a i * x i ^ 2 + q.b i * x i)) +
    ∑ e, q.d e * x (q.left e) * x (q.right e)

def weight (e : E) := |q.d e| / 2

def incident (f : E → V) (i : V) := ∑ e, if i = f e then q.weight e else 0

def residual (i : V) := q.a i - (q.incident q.left i + q.incident q.right i)

def term (i : V) : Quadratic ℝ := ⟨q.residual i, q.b i, 0⟩

def edgeEnergy (e : E) (x : V → ℝ) :=
  q.weight e * (x (q.left e) + (if 0 ≤ q.d e then x (q.right e) else -x (q.right e)))^2

omit [Fintype V] in
theorem residual_nonneg_iff (i : V) :
    0 ≤ q.residual i ↔ q.incident q.left i + q.incident q.right i ≤ q.a i :=
  sub_nonneg

private theorem sum_incident (f : E → V) (x : V → ℝ) :
    ∑ i, q.incident f i * x i ^ 2 = ∑ e, q.weight e * x (f e) ^ 2 := by
  simp only [incident, Finset.sum_mul, ite_mul, zero_mul]
  rw [Finset.sum_comm]
  simp

omit [Fintype V] [Fintype E] [DecidableEq V] in
private theorem edge_eq (e : E) (x : V → ℝ) :
    q.edgeEnergy e x = q.weight e * x (q.left e) ^ 2 + q.weight e * x (q.right e) ^ 2 +
      q.d e * x (q.left e) * x (q.right e) := by
  unfold edgeEnergy weight
  split
  · rename_i h
    rw [abs_of_nonneg h]
    ring
  · rename_i h
    rw [abs_of_neg (lt_of_not_ge h)]
    ring

/-- Exact graph-square identity, before restricting any coordinates to integers. -/
theorem decomposition (x : V → ℝ) :
    q.eval x = q.c + (∑ i, (q.term i).eval (x i)) + ∑ e, q.edgeEnergy e x := by
  have hd (i : V) :
      q.a i * x i ^ 2 + q.b i * x i = (q.term i).eval (x i) +
        (q.incident q.left i * x i ^ 2 + q.incident q.right i * x i ^ 2) := by
    simp only [term,Quadratic.eval,residual]
    ring
  simp only [eval,hd,edge_eq,Finset.sum_add_distrib,sum_incident]
  ring

theorem separable_le (x : V → ℝ) :
    q.c + (∑ i, (q.term i).eval (x i)) ≤ q.eval x := by
  rw [q.decomposition]
  exact le_add_of_nonneg_right (Finset.sum_nonneg fun e _ =>
    mul_nonneg (div_nonneg (abs_nonneg _) two_pos.le) (sq_nonneg _))

/-- The domains can strictly contain the values allowed elsewhere in the model. -/
theorem domain_bound (D : V → Set ℤ) (m : V → ℝ)
    (hm : ∀ i, ∀ t ∈ D i, m i ≤ (q.term i).eval t)
    (x : V → ℤ) (hx : ∀ i, x i ∈ D i) :
    q.c + ∑ i, m i ≤ q.eval (fun i => x i) :=
  (add_le_add_right (Finset.sum_le_sum fun i _ => hm i _ (hx i)) q.c).trans (q.separable_le _)

/-- One impossible row suffices to exclude the whole model. -/
theorem infeasible (D : V → Set ℤ) (m : V → ℝ)
    (hm : ∀ i, ∀ t ∈ D i, m i ≤ (q.term i).eval t)
    {β : ℝ} (h : β < q.c + ∑ i, m i) :
    ¬ ∃ x : V → ℤ, (∀ i, x i ∈ D i) ∧ q.eval (fun i => x i) ≤ β := by
  rintro ⟨x,hx,hq⟩
  exact h.not_ge ((q.domain_bound D m hm x hx).trans hq)

def lower := q.c + ∑ i, integerMin (q.term i)

def totalSensitivity := ∑ i, sensitivity (q.term i)

/-- Near-integral bound for the actual real point at which a solver checks the row. -/
theorem near_bound (ha : ∀ i, Eligible (q.term i)) {δ : ℝ} {x : V → ℝ}
    (hx : ∀ i, ∃ n : ℤ, |x i - n| ≤ δ) :
    q.lower - δ*q.totalSensitivity ≤ q.eval x := by
  unfold lower totalSensitivity
  rw [Finset.mul_sum,add_sub_assoc,← Finset.sum_sub_distrib]
  refine (add_le_add_right (Finset.sum_le_sum ?_) q.c).trans (q.separable_le x)
  intro i _
  obtain ⟨n,hn⟩ := hx i
  exact integrality_slack _ (ha i) hn

/-- An integrality allowance and an additive activity allowance exclude every
point satisfying both acceptance checks under the strict margin. -/
theorem no_accepted (ha : ∀ i, Eligible (q.term i)) {β δ ε : ℝ}
    (hm : δ*q.totalSensitivity + ε < q.lower - β) :
    ¬ ∃ x : V → ℝ, (∀ i, ∃ n : ℤ, |x i - n| ≤ δ) ∧ q.eval x ≤ β + ε := by
  rintro ⟨x,hx,hq⟩
  linarith only [q.near_bound ha hx,hq,hm]

/-! ## The box implied by an accepted row

Here `K` bounds evaluation error by a constant times one plus the sum of
squares. The side `s` includes the allowance on the computed violation. -/

def corrected (K : ℝ) (i : V) : Quadratic ℝ :=
  ⟨q.residual i - K, q.b i, 0⟩

def budget (K s : ℝ) (i : V) :=
  s + K - q.c - ∑ j ∈ Finset.univ.erase i, (q.corrected K j).eval (q.corrected K j).vertex

def delta (K s : ℝ) (i : V) :=
  q.b i ^ 2 + 4 * (q.residual i - K) * q.budget K s i

theorem budget_le {K s : ℝ} (ha : ∀ i, K < q.residual i) {x : V → ℝ}
    (hx : q.eval x ≤ s + K*(1 + ∑ i, x i ^ 2)) (i : V) :
    (q.corrected K i).eval (x i) ≤ q.budget K s i := by
  have hsum : (∑ j, (q.corrected K j).eval (x j)) ≤ s + K - q.c := by
    have he (j : V) : (q.corrected K j).eval (x j) = (q.term j).eval (x j) - K*x j^2 := by
      simp only [corrected,term,Quadratic.eval]
      ring
    simp only [he,Finset.sum_sub_distrib,← Finset.mul_sum]
    linarith only [hx,q.separable_le x]
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)] at hsum
  refine le_sub_iff_add_le.mpr ((add_le_add_right (Finset.sum_le_sum ?_) _).trans hsum)
  intro j _
  exact (q.corrected K j).fromVertex (sub_pos.mpr (ha j)) _

/-- A negative discriminant excludes acceptance. Otherwise every accepted point
lies within the indicated radius, even without finite declared bounds. -/
theorem implied_box {K s : ℝ} (ha : ∀ i, K < q.residual i) {x : V → ℝ}
    (hx : q.eval x ≤ s + K*(1 + ∑ i, x i ^ 2)) (i : V) :
    0 ≤ q.delta K s i ∧
    |x i| ≤ (|q.b i| + Real.sqrt (q.delta K s i)) / (2*(q.residual i - K)) := by
  have hr := sub_pos.mpr (ha i)
  have h := q.budget_le ha hx i
  simp only [corrected,Quadratic.eval] at h
  have hs : (2*(q.residual i-K)*x i + q.b i)^2 ≤ q.delta K s i := by
    unfold delta
    linarith only [mul_le_mul_of_nonneg_left h hr.le]
  refine ⟨(sq_nonneg _).trans hs,(le_div_iff₀ (mul_pos two_pos hr)).mpr ?_⟩
  have hu := Real.le_sqrt_of_sq_le hs
  have hl := Real.le_sqrt_of_sq_le ((neg_sq _).le.trans hs)
  rw [mul_comm,← abs_of_pos (mul_pos two_pos hr),← abs_mul]
  exact abs_le.mpr ⟨by linarith only [hl,le_abs_self (q.b i)],
    by linarith only [hu,neg_le_abs (q.b i)]⟩

end Row

/-! ## Error allowances under explicit arithmetic hypotheses -/

/-- The integrality test uses a rounded sum `y` and rounded difference `z`.
The bounds on those operations are assumptions on the arithmetic. -/
theorem integrality_allowance {x y z τ u X : ℝ} (ht : 0 ≤ τ) (hu : 0 ≤ u) (hu' : u ≤ 1/2)
    (hy : |y-(x+τ)| ≤ u*(X+1))
    (hz : |z-(x-⌊y⌋)| ≤ u*|x-⌊y⌋|) (ha : z ≤ τ) :
    |x-⌊y⌋| ≤ τ*(1+2*u) + u*(X+1) := by
  have hX := (abs_nonneg _).trans hy
  rcases le_total (x-⌊y⌋) 0 with h|h
  · rw [abs_of_nonpos h]
    linarith only [(abs_le.mp hy).2,Int.floor_le y,mul_nonneg ht hu]
  rw [abs_of_nonneg h] at hz ⊢
  have h₁ : (1-u)*(x-⌊y⌋) ≤ τ := by linarith only [(abs_le.mp hz).1,ha]
  refine le_add_of_le_of_nonneg ?_ hX
  apply le_of_mul_le_mul_left _ (show 0 < 1-u by linarith)
  linarith only [h₁,mul_nonneg ht (mul_nonneg hu (show 0 ≤ 1-2*u by linarith))]

/-- An absolute square error from a relative error bound on the power function
and an additive underflow allowance. -/
theorem square_error {x y z m e u η : ℝ} (hx : |x| ≤ m) (hy : |y-x| ≤ e) (hu : 0 ≤ u)
    (hz : |z-y^2| ≤ 64*u*y^2 + η) :
    |z-x^2| ≤ 2*m*e + e^2 + 64*u*(m+e)^2 + η := by
  have he := (abs_nonneg _).trans hy
  have hY : |y| ≤ m+e := by
    calc
      _ = |x + (y-x)| := by rw [add_sub_cancel]
      _ ≤ _ := (abs_add_le _ _).trans (add_le_add hx hy)
  have hs : |y^2-x^2| ≤ e*(m+e+m) := by
    rw [sq_sub_sq,abs_mul,mul_comm |y+x|]
    exact mul_le_mul hy ((abs_add_le _ _).trans (add_le_add hY hx)) (abs_nonneg _) he
  have hsq := sq_le_sq.mpr (hY.trans (le_abs_self _))
  linarith only [abs_sub_le z (y^2) (x^2),hs,hz,mul_le_mul_of_nonneg_left hsq hu]

/-- Apply the margin to a computed activity and violation. The evaluation
error can come from any valid analysis of the expression tree. -/
theorem Row.computed_infeasible {V E : Type*} [Fintype V] [Fintype E] [DecidableEq V]
    (q : Row V E) (ha : ∀ i, Eligible (q.term i)) {β δ τ E₀ u : ℝ}
    (hu : u < 1) (ht : 0 ≤ τ)
    (hm : δ*q.totalSensitivity + (τ/(1-u)+E₀) < q.lower - β)
    {x : V → ℝ} (hx : ∀ i, ∃ n : ℤ, |x i - n| ≤ δ)
    {y z : ℝ} (hy : |q.eval x - y| ≤ E₀) (hz : |z-(y-β)| ≤ u*|y-β|) :
    τ < z := by
  by_contra! h
  have hp := sub_pos.mpr hu
  have hact : y-β ≤ τ/(1-u) := by
    rcases le_total (y-β) 0 with hl|hl
    · exact hl.trans (div_nonneg ht hp.le)
    rw [abs_of_nonneg hl] at hz
    exact (le_div_iff₀ hp).mpr (by linarith only [(abs_le.mp hz).1,h])
  exact q.no_accepted ha hm ⟨x,hx,by linarith only [hact,(abs_le.mp hy).2]⟩

end Minlp.IntegerEnergy
