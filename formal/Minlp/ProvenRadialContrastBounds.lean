module

public import Minlp.ContrastEnclosure

@[expose] public section

/-!
# Centered contrasts and optimal coefficient allocations

Identify the exterior polynomial and its derivative in the centered
second difference. For a finite family of contrasts, the gap in the
allocation bound separates into the slacks of the allocated rows and
the slacks of the unused coefficients. The best allocation exists.
-/

noncomputable section
namespace Minlp.RadialContrast
open Real Set RadialKernels Finset

/-- Polynomial part of the radial profile. -/
def factor (a b u : ℝ) := 1 + a*u + b*u^2

/-- Polynomial remaining after factoring out the exponential at the
nearest of the three centers on the exterior ray. -/
def stencilFactor (a b d u : ℝ) :=
  factor a b u - 2 * exp (-(a*d)) * factor a b (u+d) +
    exp (-(2*a*d)) * factor a b (u+2*d)

private theorem factor_deriv (a b u : ℝ) :
    HasDerivAt (factor a b) (a + 2*b*u) u := by
  convert! ((hasDerivAt_const u (1 : ℝ)).add ((hasDerivAt_id' u).const_mul a)).add
    (((hasDerivAt_id' u).pow 2).const_mul b) using 1
  ring

theorem stencil_factor (a b d u : ℝ) :
    exterior a b d u = exp (-(a*u)) * stencilFactor a b d u ∧
      deriv (stencilFactor a b d) u - a * stencilFactor a b d u =
        -(stencilPoly a b d).eval u := by
  have h₁ := (factor_deriv a b (u+d)).comp u ((hasDerivAt_id' u).add_const d)
  have h₂ := (factor_deriv a b (u+2*d)).comp u ((hasDerivAt_id' u).add_const (2*d))
  have hd : HasDerivAt (stencilFactor a b d)
      (a + 2*b*u - 2*exp (-(a*d))*((a + 2*b*(u+d))*1) +
        exp (-(2*a*d))*((a + 2*b*(u+2*d))*1)) u :=
    ((factor_deriv a b u).sub (h₁.const_mul _)).add (h₂.const_mul _)
  have h (x : ℝ) : exp (-(a*(u+x))) = exp (-(a*u)) * exp (-(a*x)) := by
    rw [← exp_add]
    congr 1
    ring
  have he : exp (-(2*a*d)) = exp (-(a*d)) ^ 2 := by
    rw [sq, ← exp_add]
    congr 1
    ring
  rw [hd.deriv]
  simp only [exterior, profile, stencilFactor, factor, Quadratic.eval, stencilPoly, P,
    h, show a*(2*d) = 2*a*d by ring, he]
  constructor <;> ring

variable {ι κ : Type*} (I : Finset ι) (J : Finset κ)
  (w k : ι → ℝ) (s : ι → κ → ℝ) (θ R : κ → ℝ)

/-- A row of positive weight must be tight. Each unused positive
coefficient requires a zero value and each unused negative coefficient
requires a unit value. These conditions also suffice for equality. -/
theorem allocation_equality (C : ℝ)
    (hk : ∀ i ∈ I, k i ∈ Set.Icc 0 1) (ht : ∀ j ∈ J, 0 ≤ θ j)
    (hcost : ∀ i ∈ I, ∑ j ∈ J, s i j * θ j ≤ |w i|)
    (hrows : ∀ j ∈ J, -R j ≤ ∑ i ∈ I, s i j * (if w i < 0 then -k i else k i)) :
    C + (∑ i ∈ I, w i * k i) = C - (∑ i ∈ I, |w i| * negative (w i)) +
        (∑ j ∈ J, θ j * ((∑ i ∈ I, s i j * negative (w i)) - R j)) ↔
      (∀ j ∈ J, 0 < θ j → ∑ i ∈ I, s i j * (if w i < 0 then -k i else k i) = -R j) ∧
      (∀ i ∈ I, (∑ j ∈ J, s i j * θ j) < |w i| →
        k i = if w i < 0 then 1 else 0) := by
  let val (i : ι) := if w i < 0 then -k i else k i
  let g (i : ι) := negative (w i) + val i
  let row (j : κ) := θ j * ((∑ i ∈ I, s i j * val i) + R j)
  let unused (i : ι) := (|w i| - ∑ j ∈ J, s i j * θ j) * g i
  have hr (j) (hj : j ∈ J) : 0 ≤ row j :=
    mul_nonneg (ht j hj) (neg_le_iff_add_nonneg.mp (hrows j hj))
  have hu (i) (hi : i ∈ I) : 0 ≤ unused i := by
    refine mul_nonneg (sub_nonneg.mpr (hcost i hi)) ?_
    unfold g negative val
    split <;> linarith [(hk i hi).1, (hk i hi).2]
  have box (i : ι) : |w i| * g i = |w i| * negative (w i) + w i*k i := by
    unfold g val
    split
    · rename_i h
      rw [abs_of_neg h]
      ring
    · rename_i h
      rw [abs_of_nonneg (le_of_not_gt h)]
      ring
  have total : (∑ j ∈ J, row j) + (∑ i ∈ I, unused i) =
      C + (∑ i ∈ I, w i * k i) - (C - (∑ i ∈ I, |w i| * negative (w i)) +
        (∑ j ∈ J, θ j * ((∑ i ∈ I, s i j * negative (w i)) - R j))) := by
    have exch : (∑ i ∈ I, (∑ j ∈ J, s i j * θ j) * g i) =
        ∑ j ∈ J, θ j * (∑ i ∈ I, s i j * g i) := by
      simp only [sum_mul, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      exact sum_congr rfl (fun i _ => by ring)
    simp only [unused, sub_mul, sum_sub_distrib, box, sum_add_distrib, exch]
    simp only [row, g, mul_add, mul_sub, sum_add_distrib, sum_sub_distrib]
    ring
  rw [← sub_eq_zero, ← total, add_eq_zero_iff_of_nonneg (sum_nonneg hr) (sum_nonneg hu),
    sum_eq_zero_iff_of_nonneg hr, sum_eq_zero_iff_of_nonneg hu]
  apply and_congr
  · apply forall_congr'
    intro j
    apply forall_congr'
    intro hj
    change θ j * (_ + R j) = 0 ↔ _
    rcases (ht j hj).eq_or_lt with h|h
    · simp [← h]
    · rw [mul_eq_zero, or_iff_right h.ne', add_eq_zero_iff_eq_neg]
      exact iff_of_eq (by simp [val, h])
  · apply forall_congr'
    intro i
    apply forall_congr'
    intro hi
    unfold unused
    rcases (hcost i hi).eq_or_lt with h|h
    · simp [h]
    · rw [mul_eq_zero, or_iff_right (sub_pos.mpr h).ne']
      simp only [h, true_implies, g, negative, val]
      split <;> constructor <;> intro e <;> linarith

variable [Fintype κ]

/-- An allocation is bounded in each coordinate by any term it uses. -/
def Admissible (w : ι → ℝ) (s : ι → κ → ℝ) (θ : κ → ℝ) : Prop :=
  (∀ j, 0 ≤ θ j) ∧ ∀ i, ∑ j, s i j * θ j ≤ |w i|

/-- Each contrast consumes a positive amount of at least one coefficient.
The feasible set is compact, so a linear objective attains its maximum. -/
theorem allocation_optimum (hs : ∀ i j, 0 ≤ s i j) (used : ∀ j, ∃ i, 0 < s i j)
    (gain : κ → ℝ) :
    ∃ θ, Admissible w s θ ∧ ∀ t, Admissible w s t →
      (∑ j, t j * gain j) ≤ ∑ j, θ j * gain j := by
  choose i hi using used
  have compact : IsCompact {θ | Admissible w s θ} := by
    apply (isCompact_Icc (a := fun _ : κ => (0 : ℝ))
      (b := fun j => |w (i j)| / s (i j) j)).of_isClosed_subset
    · simp only [Admissible, Set.ofPred_and, Set.ofPred_forall]
      exact (isClosed_iInter fun _ => isClosed_le continuous_const (continuous_apply _)).inter
        (isClosed_iInter fun _ => isClosed_le (by fun_prop) continuous_const)
    · intro t ht
      refine ⟨ht.1, fun j => (le_div_iff₀ (hi j)).mpr ?_⟩
      rw [mul_comm]
      exact (single_le_sum (f := fun k => s (i j) k * t k)
        (fun k _ => mul_nonneg (hs _ k) (ht.1 k)) (mem_univ j)).trans (ht.2 _)
  have zero : Admissible w s 0 := by simp [Admissible]
  have cont : Continuous fun t : κ → ℝ => ∑ j, t j * gain j := by fun_prop
  obtain ⟨θ, hθ, best⟩ := compact.exists_isMaxOn ⟨0, zero⟩ cont.continuousOn
  exact ⟨θ, hθ, fun _ ht => best ht⟩

/-- A sharp comparison with two independently priced pairs. The two
midpoint contrasts need not reach their common maximum at the same input. -/
theorem combined_reserve {E : Type*} [NormedAddCommGroup E] {a b : ℝ} (p q c m : E)
    {M U V W : ℝ} (hp : M ∈ range (pair a b p m)) (hq : M ∈ range (pair a b q m))
    (hu : ∀ z, pair a b p c z ≤ U) (hv : ∀ z, pair a b q c z ≤ V)
    (hw : ∀ z, pair a b c m z ≤ W) : 2*M - 2*W ≤ U + V := by
  obtain ⟨x, hx⟩ := hp
  obtain ⟨y, hy⟩ := hq
  have hx' := add_le_add (hu x) (hw x)
  have hy' := add_le_add (hv y) (hw y)
  unfold pair at hx hy hx' hy'
  linarith only [hx, hy, hx', hy']

/-! ## Rational enclosures by the quadratic formula

Use the sign convention of the pair and stencil polynomials, with a
positive leading coefficient and a negative constant term. On the
positive ray the root decreases with every coefficient. Thus only two
corners of a coefficient box require evaluation.
-/

namespace Root
open ContrastEnclosure Filter Topology

def value (a b c : ℝ) := (√(b^2-4*a*c)-b) / (2*a)

theorem formula {a b c : ℝ} (ha : 0 < a) (hc : c < 0) :
    let x := value a b c
    0 < x ∧ (a*x+b)*x+c = 0 := by
  intro x
  have lt : b^2 < b^2-4*a*c := by linarith [mul_neg_of_pos_of_neg ha hc]
  have pos := (sq_nonneg b).trans_lt lt
  constructor
  · have h := Real.sqrt_lt_sqrt (sq_nonneg b) lt
    rw [Real.sqrt_sq_eq_abs] at h
    exact div_pos (sub_pos.mpr ((le_abs_self b).trans_lt h)) (by positivity)
  · have eq : 2*a*x+b = √(b^2-4*a*c) := by
      unfold x value
      rw [mul_div_cancel₀ _ (show 2*a ≠ 0 by positivity)]
      ring
    have hs := Real.sq_sqrt pos.le
    rw [← eq] at hs
    apply mul_left_cancel₀ ha.ne'
    linarith only [hs]

theorem antitone {a b c A B C : ℝ} (ha : 0 < a) (hC : C < 0)
    (hlead : a ≤ A) (hlin : b ≤ B) (hconst : c ≤ C) :
    value A B C ≤ value a b c := by
  let x := value A B C
  let y := value a b c
  have hc := hconst.trans_lt hC
  obtain ⟨hx, he⟩ := formula (b := B) (ha.trans_le hlead) hC
  obtain ⟨hy, hy'⟩ := formula (b := b) ha hc
  have nonpos : (a*x+b)*x+c ≤ 0 := by
    refine le_trans ?_ he.le
    exact add_le_add (mul_le_mul_of_nonneg_right
      (add_le_add (mul_le_mul_of_nonneg_right hlead hx.le) hlin) hx.le) hconst
  have eq : y*((a*x+b)*x+c) = (x-y)*(a*x*y-c) := by
    change (a*y+b)*y+c = 0 at hy'
    linarith only [congrArg (· * x) hy']
  have pos : 0 < a*x*y-c := sub_pos.mpr
    (hc.trans_le (mul_nonneg (mul_nonneg ha.le hx.le) hy.le))
  have h := mul_nonpos_of_nonneg_of_nonpos hy.le nonpos
  exact sub_nonpos.mp (nonpos_of_mul_nonpos_left (eq.symm.trans_le h) pos)

/-- With sign -1 or +1 this chooses an endpoint for the square root. -/
def endpoint (a b c δ sign : ℚ) : ℚ :=
  (root (b^2-4*a*c) δ - b + sign * δ) / (2*a)

private theorem encloses {a b c δ : ℚ} (ha : 0 < a) (hc : c < 0) (hd : 0 < δ) :
    value a b c ∈ Set.Icc (endpoint a b c δ (-1) : ℝ) (endpoint a b c δ 1 : ℝ) := by
  have hz : 0 ≤ b^2-4*a*c := by linarith [sq_nonneg b, mul_neg_of_pos_of_neg ha hc]
  have h := abs_le.mp (root_spec hz hd).2
  unfold value endpoint
  push_cast at h ⊢
  have pos : 0 ≤ 2*(a:ℝ) := by positivity
  constructor <;> apply div_le_div_of_nonneg_right _ pos <;> linarith only [h]

theorem enclosure {a b c : ℝ} {l m n u v w δ : ℚ} (hl : 0 < l) (hw : w < 0)
    (ha : a ∈ Set.Icc (l:ℝ) u) (hb : b ∈ Set.Icc (m:ℝ) v) (hc : c ∈ Set.Icc (n:ℝ) w)
    (hd : 0 < δ) :
    value a b c ∈ Set.Icc (endpoint u v w δ (-1) : ℝ) (endpoint l m n δ 1 : ℝ) := by
  have ha' := (show (0:ℝ) < l by exact_mod_cast hl).trans_le ha.1
  have hc' := hc.2.trans_lt (show (w:ℝ) < 0 by exact_mod_cast hw)
  have hu : 0 < u := by exact_mod_cast ha'.trans_le ha.2
  have hn : n < 0 := by exact_mod_cast hc.1.trans_lt hc'
  exact ⟨(encloses hu hw hd).1.trans
    (antitone ha' (by exact_mod_cast hw) ha.2 hb.2 hc.2),
    (antitone (by exact_mod_cast hl) hc' ha.1 hb.1 hc.1).trans (encloses hl hn hd).2⟩

/-- Apply once to the lower bounds and once to the upper bounds on the
coefficients. Both rational root endpoints converge to the same value. -/
theorem refinement {a b c : ℕ → ℚ} {δ : ℕ → ℚ} {A B C : ℝ} (sign : ℚ)
    (ha : Tendsto (fun i => (a i:ℝ)) atTop (𝓝 A))
    (hb : Tendsto (fun i => (b i:ℝ)) atTop (𝓝 B))
    (hc : Tendsto (fun i => (c i:ℝ)) atTop (𝓝 C))
    (hd : Tendsto (fun i => (δ i:ℝ)) atTop (𝓝 0))
    (hA : 0 < A) (hC : C < 0) (hδ : ∀ i, 0 < δ i) :
    Tendsto (fun i => (endpoint (a i) (b i) (c i) (δ i) sign : ℝ)) atTop
      (𝓝 (value A B C)) := by
  let d (i : ℕ) := b i ^ 2 - 4*a i*c i
  have disc : Tendsto (fun i => (d i:ℝ)) atTop (𝓝 (B^2-4*A*C)) := by
    simp only [d, Rat.cast_sub, Rat.cast_mul, Rat.cast_pow, Rat.cast_ofNat]
    exact (hb.pow 2).sub (((tendsto_const_nhds (x := (4:ℝ))).mul ha).mul hc)
  have hpos : 0 < B^2-4*A*C := by linarith [sq_nonneg B, mul_neg_of_pos_of_neg hA hC]
  have h : ∀ᶠ i in atTop, |(root (d i) (δ i):ℝ) - √(d i:ℝ)| ≤ (δ i:ℝ) := by
    filter_upwards [disc.eventually_const_lt hpos] with i hi
    exact (root_spec (show 0 ≤ d i by exact_mod_cast hi.le) (hδ i)).2
  have hroot : Tendsto (fun i => (root (d i) (δ i):ℝ)) atTop (𝓝 (√(B^2-4*A*C))) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
      (by simpa only [sub_zero] using disc.sqrt.sub hd)
      (by simpa only [add_zero] using disc.sqrt.add hd) ?_ ?_
    · filter_upwards [h] with i hi
      linarith only [(abs_le.mp hi).1]
    · filter_upwards [h] with i hi
      linarith only [(abs_le.mp hi).2]
  have result := ((hroot.sub hb).add ((tendsto_const_nhds (x := (sign:ℝ))).mul hd)).div
    ((tendsto_const_nhds (x := (2:ℝ))).mul ha) (by positivity)
  simpa [endpoint, value, d] using! result

end Root
end Minlp.RadialContrast
