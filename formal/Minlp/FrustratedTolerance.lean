module

public import Minlp.Pedigree
public import Minlp.PolarPairsSafety

@[expose] public section

/-!
# Accepted points in frustrated-cycle certificates

The "Accepted original points" derivation in
`report/topics/frustrated-cycles/details.tex`. The model supplies distances
to projected points, surviving row checks and evaluation error bounds.
The lemmas derive the losses in the lower bound from those witnesses.
-/

noncomputable section
open Finset

namespace Minlp.Frustrated.Acceptance

variable {I V E : Type*}

private theorem abs_product {x y a b : ℝ} (hx : |x| ≤ a) (hy : |y| ≤ b) :
    |x*y| ≤ a*b := by
  rw [abs_mul]
  exact mul_le_mul hx hy (abs_nonneg _) ((abs_nonneg _).trans hx)

/-- Apply once to individual products with their coefficients, and once
to the disjoint factorized blocks with the block coefficients. This also
bounds the movement of a cut after column substitution. -/
theorem weighted [Fintype I] (q : I → ℝ) {x y d : I → ℝ}
    (h : ∀ i, |x i - y i| ≤ d i) :
    |(∑ i, q i*x i) - ∑ i, q i*y i| ≤ ∑ i, |q i| * d i := by
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [← mul_sub, abs_mul]
  exact mul_le_mul_of_nonneg_left (h i) (abs_nonneg _)

/-- The substitution loss on the original polynomial. Endpoints can be
equal for a square. A projected coordinate may be fixed outside the unit box. -/
theorem projection [Fintype V] [Fintype E] (u v : E → V) (L : V → ℝ) (Q : E → ℝ)
    {r x M η : V → ℝ} (h : ∀ i, |x i-r i| ≤ η i) (hm : ∀ i, |r i| ≤ M i) :
    |((∑ i, L i*x i) + ∑ e, Q e*(x (u e)*x (v e))) -
      ((∑ i, L i*r i) + ∑ e, Q e*(r (u e)*r (v e)))| ≤
    (∑ i, |L i| * η i) +
      ∑ e, |Q e| * (M (u e)*η (v e) + M (v e)*η (u e) + η (u e)*η (v e)) := by
  rw [add_sub_add_comm]
  refine (abs_add_le _ _).trans (add_le_add (weighted L h) ?_)
  apply weighted Q (x := fun e => x (u e)*x (v e)) (y := fun e => r (u e)*r (v e))
  intro e
  rw [abs_sub_comm]
  refine (Pedigree.product_error (h (u e)) (h (v e))).trans ?_
  have hη (i : V) := (abs_nonneg _).trans (h i)
  linarith only [mul_le_mul_of_nonneg_right (hm (u e)) (hη (v e)),
    mul_le_mul_of_nonneg_right (hm (v e)) (hη (u e))]

/-! ## Individual AND columns -/

/-- A tighter allowance at all four rounded corners. The resultant may
be continuous. Only its lower bound and the three Fortet rows are used. -/
theorem corner {x y p b c ρ σ δ ε : ℝ}
    (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1)
    (hx : |x-b| ≤ ρ) (hy : |y-c| ≤ σ)
    (low : -δ ≤ p) (first : p ≤ x+ε) (second : p ≤ y+ε) (sum : x+y-1-ε ≤ p) :
    |p-x*y| ≤ max δ ε + max ρ σ + ρ*σ := by
  have hprod := abs_product hx hy
  have hρ := (abs_nonneg _).trans hx
  have hσ := (abs_nonneg _).trans hy
  have h₁ := le_max_left δ ε
  have h₂ := le_max_right δ ε
  have h₃ := le_max_left ρ σ
  have h₄ := le_max_right ρ σ
  have hlinear : |p-(b*y+c*x-b*c)| ≤ max δ ε + max ρ σ := by
    rw [abs_le] at hx hy ⊢
    rcases hb with rfl | rfl <;> rcases hc with rfl | rfl <;>
      constructor <;> linarith
  rw [show p-x*y = (p-(b*y+c*x-b*c)) - (x-b)*(y-c) by ring]
  exact (abs_sub _ _).trans (add_le_add hlinear hprod)

/-- The original, more conservative allowance follows from the corner estimate. -/
theorem conservative {x y p b c ρ σ δ ε : ℝ}
    (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1)
    (hx : |x-b| ≤ ρ) (hy : |y-c| ≤ σ)
    (low : -δ ≤ p) (first : p ≤ x+ε) (second : p ≤ y+ε) (sum : x+y-1-ε ≤ p) :
    |p-x*y| ≤ max δ (ρ+σ+ε) + ρ + σ + ρ*σ := by
  have hρ := (abs_nonneg _).trans hx
  have hσ := (abs_nonneg _).trans hy
  have hmax : max ρ σ ≤ ρ+σ :=
    max_le (le_add_of_nonneg_right hσ) (le_add_of_nonneg_left hρ)
  have hε := max_le_max (le_refl δ) (le_add_of_nonneg_left (add_nonneg hρ hσ) (a := ε))
  linarith only [corner hb hc hx hy low first second sum, hmax, hε]

/-! ## Native row acceptance and omitted terms -/

/-- A signed violation before taking the positive part. A positive
multiplier selects a lower side and a negative one selects an upper side. -/
def violation (m t h : ℝ) := if 0 ≤ m then t-h else h-t

theorem pullback {m t h H e : ℝ} (he : |h-H| ≤ e) :
    violation m t h ≤ violation m t H + e := by
  unfold violation
  split <;> linarith [(abs_le.mp he).1, (abs_le.mp he).2]

theorem absolute {ε t H : ℝ} (hε : 0 ≤ ε) : ε ≤ ε * max (max 1 |t|) |H| :=
  le_mul_of_one_le_right hε ((le_max_left _ _).trans (le_max_left _ _))

/-- Pull a relative native check and its arithmetic error back to the
displayed side, without an a priori bound on the activity. -/
theorem relative_row {m t h H e ε : ℝ} (hε : 0 ≤ ε) (heps : ε < 1)
    (native : violation m t H ≤ ε * max (max 1 |t|) |H|) (he : |h-H| ≤ e) :
    violation m t h ≤ ε * max 1 |t| / (1-ε) + e := by
  refine (pullback he).trans (add_le_add_left ?_ _)
  unfold violation at native ⊢
  by_cases hm : 0 ≤ m <;> simp only [hm, ↓reduceIte] at native ⊢
  · exact PolarPairs.relative hε heps native
  · have hh : -t - -H ≤ ε * max (max 1 |-t|) |-H| := by
      simpa only [abs_neg, neg_sub_neg] using native
    simpa only [abs_neg, neg_sub_neg] using PolarPairs.relative hε heps hh

theorem expanded {x i ρ : ℝ} (hi : i = 0 ∨ i = 1) (hx : |x-i| ≤ ρ) :
    |x| ≤ 1+ρ ∧ |1-x| ≤ 1+ρ := by
  rw [abs_le] at hx
  rcases hi with rfl | rfl <;> constructor <;> rw [abs_le] <;> constructor <;> linarith

/-- Pay a dropped coefficient and the missing varbound, including a
nonzero native bound excursion. -/
theorem omitted {x i ρ a b w δ : ℝ} (hi : i = 0 ∨ i = 1) (hx : |x-i| ≤ ρ)
    (lo : a-δ ≤ w) (up : w ≤ b+δ) :
    a*x-w ≤ |a| *(1+ρ)+δ ∧ w-b*x ≤ |b| *(1+ρ)+δ ∧
      ∀ c : ℝ, |c*x| ≤ |c| *(1+ρ) := by
  obtain ⟨h0, h1⟩ := expanded hi hx
  have bound (c : ℝ) := abs_le.mp (abs_product (le_refl |c|) h1)
  exact ⟨by linarith only [lo, (bound a).1], by linarith only [up, (bound b).2],
    fun c => abs_product (le_refl |c|) h0⟩

/-! ## Factorized blocks -/

theorem block_magnitude [Fintype I] (c : I → ℝ) {x b ρ : I → ℝ}
    (hb : ∀ i, b i = 0 ∨ b i = 1) (hx : ∀ i, |x i-b i| ≤ ρ i) :
    |∑ i, c i*x i| ≤ ∑ i, |c i| *(1+ρ i) := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  exact abs_product (le_refl |c i|) (expanded (hb i) (hx i)).1

/-- The four defining inequalities enclose a whole factorized product,
without assuming integrality of the block variable. -/
theorem block {x i ρ S T a b w E₀ E₁ : ℝ} (hi : i = 0 ∨ i = 1)
    (hx : |x-i| ≤ ρ) (hS : |S| ≤ T)
    (up : w-b*x ≤ E₀) (lo : a*x-w ≤ E₀)
    (left : a-(S-w+a*x) ≤ E₁) (right : S-w+b*x-b ≤ E₁) :
    |w-x*S| ≤ (max |a| |b| + T)*ρ + max E₀ E₁ := by
  have ha := abs_le.mp (abs_product (le_max_left |a| |b|) hx)
  have hb := abs_le.mp (abs_product (le_max_right |a| |b|) hx)
  have hw : |w-i*S| ≤ max |a| |b| *ρ + max E₀ E₁ := by
    rw [abs_le]
    rcases hi with rfl|rfl <;> constructor <;>
      linarith [le_max_left E₀ E₁, le_max_right E₀ E₁]
  rw [show w-x*S = (w-i*S) - S*(x-i) by ring]
  exact (abs_sub _ _).trans ((add_le_add hw (abs_product hS hx)).trans (by linarith))

/-! ## Free carriers and objective pricing -/

/-- A native relative check also yields an affine allowance in the
magnitude of the carrier term `az`. The bound `G` includes any discrepancy
between the evaluated activity and the sum represented in the model. -/
theorem affine_allowance {m az t h H e G ε : ℝ}
    (hε : 0 ≤ ε) (hg : |H-az| ≤ G)
    (native : violation m t H ≤ ε * max (max 1 |t|) |H|) (he : |h-H| ≤ e) :
    violation m t h ≤ (ε * (max 1 |t| + G) + e) + ε * |az| := by
  have hG := (abs_nonneg _).trans hg
  have hh : |H| ≤ |az| + G := by
    calc
      _ = |az + (H-az)| := by ring_nf
      _ ≤ _ := (abs_add_le _ _).trans (add_le_add_right hg _)
  have hm : max (max 1 |t|) |H| ≤ (max 1 |t| + G) + |az| := by
    apply max_le
    · linarith [abs_nonneg az]
    · linarith [le_max_left 1 |t|]
  linarith only [pullback (m := m) (t := t) he, native, mul_le_mul_of_nonneg_left hm hε]

/-- Assemble projection, individual products, block products and other
substitutions before relaxing the carrier relation. -/
theorem moved {B f x y w g Dx Dy Dw Ds : ℝ}
    (lower : B ≤ f) (projection : |f-x| ≤ Dx) (columns : |x-y| ≤ Dy)
    (blocks : |y-w| ≤ Dw) (other : |w-g| ≤ Ds) :
    B - (Dx+Dy+Dw+Ds) ≤ g := by
  linarith only [lower, (abs_le.mp projection).2, (abs_le.mp columns).2,
    (abs_le.mp blocks).2, (abs_le.mp other).2]

/-- `az` denotes the carrier term in the row, `m = b/a` is its multiplier
and `r` is the noncarrier part of the normalized objective. Applying the
multiplier first avoids dividing by the objective coefficient. -/
theorem carrier {m az t g r φ B D A R M : ℝ}
    (price : φ = m*az+r) (hr : |r| ≤ M)
    (floor : B-D ≤ m*(t-g)+r) (hR : 0 ≤ R)
    (accepted : violation m t (az+g) ≤ A + R*|az|) :
    B-D-|m| *A-R*M ≤ φ + R*|φ| := by
  have hcost : |m| * |az| ≤ |φ| + M := by
    rw [← abs_mul, show m*az = φ-r by linarith only [price]]
    exact (abs_sub _ _).trans (add_le_add_right hr _)
  have hgap : m*(t-(az+g)) = |m| * violation m t (az+g) := by
    unfold violation
    split
    · rename_i hm
      rw [abs_of_nonneg hm]
    · rename_i hm
      rw [abs_of_neg (lt_of_not_ge hm)]
      ring
  linarith only [price, floor, hgap, mul_le_mul_of_nonneg_left hcost hR,
    mul_le_mul_of_nonneg_left accepted (abs_nonneg m)]

/-- Objective evaluation can enlarge both the additive and relative terms.
The final relative coefficient must still be below one for inversion. -/
theorem pricing {φ y δ γ R L : ℝ} (hR : 0 ≤ R)
    (lower : L ≤ φ + R*|φ|) (error : |φ-y| ≤ δ + γ*|y|) :
    L-(1+R)*δ ≤ y + (R+(1+R)*γ)*|y| := by
  have hφ : |φ| ≤ |y| + (δ + γ*|y|) := by
    calc
      _ = |y + (φ-y)| := by ring_nf
      _ ≤ _ := (abs_add_le _ _).trans (add_le_add_right error _)
  linarith only [lower, (abs_le.mp error).2, mul_le_mul_of_nonneg_left hφ hR]

def published (B α β : ℝ) :=
  if 0 ≤ B-α then (B-α)/(1+β) else (B-α)/(1-β)

theorem increasing {β : ℝ} (hβ : 0 ≤ β) (h1 : β < 1) :
    StrictMono (fun r : ℝ => r + β*|r|) := by
  intro x y h
  have hdiff := (le_abs_self _).trans (abs_abs_sub_abs_le_abs_sub x y)
  rw [abs_of_neg (sub_neg.mpr h)] at hdiff
  dsimp
  linarith only [mul_le_mul_of_nonneg_left hdiff hβ,
    mul_pos (sub_pos.mpr h1) (sub_pos.mpr h)]

/-- Exact inversion of the relative objective allowance, including
negative lower bounds. -/
theorem inversion {β : ℝ} (hβ : 0 ≤ β) (h1 : β < 1) (B α y : ℝ) :
    published B α β ≤ y ↔ B-α ≤ y+β*|y| := by
  have inv : published B α β + β * |published B α β| = B-α := by
    unfold published
    split
    · rename_i h
      have hp : 0 < 1+β := by linarith
      rw [abs_of_nonneg (div_nonneg h hp.le)]
      field_simp
    · rename_i h
      have hm := sub_pos.mpr h1
      rw [abs_of_neg (div_neg_of_neg_of_pos (lt_of_not_ge h) hm)]
      field_simp
      rw [← sub_eq_add_neg]
  rw [← (increasing hβ h1).le_iff_le]
  rw [inv]

/-- Publish the lower bound after the native carrier residual and the
error in the objective value used for comparison have both been paid. -/
theorem safe_bound {m az t g r φ y B D A R M δ γ : ℝ}
    (price : φ = m*az+r) (hr : |r| ≤ M)
    (floor : B-D ≤ m*(t-g)+r) (hR : 0 ≤ R)
    (accepted : violation m t (az+g) ≤ A + R*|az|)
    (error : |φ-y| ≤ δ + γ*|y|) (hγ : 0 ≤ γ) (h1 : R+(1+R)*γ < 1) :
    published B (D+|m| *A+R*M+(1+R)*δ) (R+(1+R)*γ) ≤ y := by
  rw [inversion (by positivity) h1]
  linarith only [pricing hR (carrier price hr floor hR accepted) error]

end Minlp.Frustrated.Acceptance
