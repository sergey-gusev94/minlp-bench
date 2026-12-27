module

public import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# Signed blocks and entropy terms

The sum rule and entropy application in `report/topics/termwise-convexity/method.tex`.
The signed functions may share input coordinates. All log arguments here are
strictly positive, even where Mathlib's underlying theorem extends to zero.
-/

namespace Minlp.SignedBlocks

variable {E : Type*} [AddCommGroup E] [Module ℝ E] {B : Set E} {ι : Type*} [Fintype ι]

private theorem affine (hB : Convex ℝ B) (a : E →ᵃ[ℝ] ℝ) : ConvexOn ℝ B a :=
  ((convexOn_id (convex_univ : Convex ℝ (Set.univ : Set ℝ))).comp_affineMap a).subset
    (fun _ _ => Set.mem_univ _) hB

private theorem add_sum (hB : Convex ℝ B) (a : E →ᵃ[ℝ] ℝ)
    (f : ι → E → ℝ) (hf : ∀ i, ConvexOn ℝ B (f i)) :
    ConvexOn ℝ B (fun x => a x + ∑ i, f i x) := by
  have h : ConvexOn ℝ B (∑ i, f i) :=
    Finset.sum_induction f (ConvexOn ℝ B) (fun _ _ => .add) (convexOn_const 0 hB)
      (fun i _ => hf i)
  simpa only [Pi.add_def, Finset.sum_apply] using (affine hB a).add h

section Blocks

variable {Z : ι → Type*} [∀ i, AddCommGroup (Z i)] [∀ i, Module ℝ (Z i)]

/-- Convexity is tested on the actual image of each projection. -/
theorem sum_convex (hB : Convex ℝ B) (a : E →ᵃ[ℝ] ℝ)
    (P : ∀ i, E →ᵃ[ℝ] Z i) (g : ∀ i, Z i → ℝ)
    (hg : ∀ i, ConvexOn ℝ (P i '' B) (g i)) :
    ConvexOn ℝ B (fun x => a x + ∑ i, g i (P i x)) :=
  add_sum hB a (fun i => g i ∘ P i) fun i =>
    ((hg i).comp_affineMap (P i)).subset (Set.subset_preimage_image _ _) hB

/-- Changing the sign of the entire sum gives the concave rule. -/
theorem sum_concave (hB : Convex ℝ B) (a : E →ᵃ[ℝ] ℝ)
    (P : ∀ i, E →ᵃ[ℝ] Z i) (g : ∀ i, Z i → ℝ)
    (hg : ∀ i, ConcaveOn ℝ (P i '' B) (g i)) :
    ConcaveOn ℝ B (fun x => a x + ∑ i, g i (P i x)) := by
  apply neg_convexOn_iff.mp
  simpa only [Pi.neg_def, AffineMap.coe_neg, Finset.sum_neg_distrib, neg_add]
    using sum_convex hB (-a) P (fun i => -g i) (fun i => (hg i).neg)

end Blocks

/-- The single positive affine entropy term. -/
theorem mul_log (hB : Convex ℝ B) (p : E →ᵃ[ℝ] ℝ) (hp : ∀ x ∈ B, 0 < p x) :
    ConvexOn ℝ B (fun x => p x * Real.log (p x)) :=
  (Real.convexOn_mul_log.comp_affineMap p).subset (fun x hx => (hp x hx).le) hB

/-- Apply Mathlib's convexity of x log x at ratios, weighting by the
denominators. This is the affine pullback of relative entropy. -/
theorem relative_entropy (hB : Convex ℝ B) (p q : E →ᵃ[ℝ] ℝ)
    (hp : ∀ x ∈ B, 0 < p x) (hq : ∀ x ∈ B, 0 < q x) :
    ConvexOn ℝ B (fun x => p x * Real.log (p x / q x)) := by
  refine ⟨hB, ?_⟩
  intro x hx y hy a b ha hb hab
  have hx' := hq x hx
  have hy' := hq y hy
  have hq' := hq _ (hB hx hy ha hb hab)
  rw [Convex.combo_affine_apply hab, smul_eq_mul, smul_eq_mul] at hq'
  have h := (convexOn_iff_div.mp Real.convexOn_mul_log).2
    (div_pos (hp x hx) hx').le (div_pos (hp y hy) hy').le
    (mul_nonneg ha hx'.le) (mul_nonneg hb hy'.le) hq'
  simp only [smul_eq_mul] at h
  have eq : a*q x / (a*q x + b*q y) * (p x / q x) +
      b*q y / (a*q x + b*q y) * (p y / q y) =
      (a*p x + b*p y) / (a*q x + b*q y) := by field_simp
  rw [eq] at h
  simp only [Convex.combo_affine_apply hab, smul_eq_mul]
  field_simp at h
  simpa only [mul_assoc] using h

/-- The full block with a common positive affine numerator, arbitrary affine
denominators, constant offset c, and positive argument scales κ. -/
theorem entropy (hB : Convex ℝ B) (p : E →ᵃ[ℝ] ℝ) (q : ι → E →ᵃ[ℝ] ℝ)
    (ρ κ : ι → ℝ) (c : ℝ) (hp : ∀ x ∈ B, 0 < p x)
    (hq : ∀ i x, x ∈ B → 0 < q i x) (hρ : ∀ i, 0 ≤ ρ i) (hκ : ∀ i, 0 < κ i) :
    ConvexOn ℝ B (fun x => p x * (c + ∑ i, ρ i * Real.log (κ i * p x / q i x))) := by
  let f (i : ι) (x : E) := ρ i * (p x * Real.log (p x / ((κ i)⁻¹ * q i x)))
  have hf (i : ι) : ConvexOn ℝ B (f i) :=
    (relative_entropy hB p ((κ i)⁻¹ • q i) hp
      (fun x hx => mul_pos (inv_pos.mpr (hκ i)) (hq i x hx))).smul (hρ i)
  apply (add_sum hB (c • p) f hf).congr
  intro x _
  simp only [f, mul_add, Finset.mul_sum]
  congr 1
  · exact mul_comm _ _
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [inv_mul_eq_div, div_div_eq_mul_div, mul_comm (p x) (κ i), mul_left_comm]

end Minlp.SignedBlocks
