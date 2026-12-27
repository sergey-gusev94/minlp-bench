module

public import Minlp.OptionZonotopes
public import Minlp.OptionZonotopesCert

@[expose] public section

/-!
# Admission from the collected option rows

The interval rows bound every selector slice of the comparison region.
The option generators give its pure supporting points. A separate estimate
uses a finite box to pay the residual of a support multiplier identity.
-/

noncomputable section
namespace Minlp.OptionZonotopes.Cert
open Finset Minlp.FiniteLog

variable {K I R : Type*} [Fintype K] [Fintype I]

/-- On the selector simplex, the right side of each collected row is
the weighted sum of its right sides at the pure options. -/
def region (A : R → (I → ℝ) →ₗ[ℝ] ℝ) (b : R → K → ℝ) (l u : I → K → ℝ) :
    Set ((K → ℝ) × (I → ℝ)) :=
  {p | Weights p.1 ∧ (∀ r, A r p.2 ≤ value (b r) p.1) ∧
    (∀ i, value (l i) p.1 ≤ p.2 i) ∧ ∀ i, p.2 i ≤ value (u i) p.1}

private theorem value_mix (x y z : K → ℝ) (a b : ℝ) :
    value z (a • x + b • y) = a * value z x + b * value z y := by
  simp only [value, Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, sum_add_distrib, mul_sum]
  congr 1 <;> apply sum_congr rfl <;> intros <;> exact mul_left_comm _ _ _

omit [Fintype I] in
private theorem convex_region (A : R → (I → ℝ) →ₗ[ℝ] ℝ)
    (b : R → K → ℝ) (l u : I → K → ℝ) : Convex ℝ (region A b l u) := by
  rintro ⟨y, x⟩ ⟨hy, hA, hl, hu⟩ ⟨z, w⟩ ⟨hz, hB, hL, hU⟩ a c ha hc hac
  refine ⟨convex_simplex K hy hz ha hc hac, fun r => ?_, fun i => ?_, fun i => ?_⟩
  · change A r (a • x + c • w) ≤ value (b r) (a • y + c • z)
    rw [map_add, map_smul, map_smul, value_mix]
    exact add_le_add (mul_le_mul_of_nonneg_left (hA r) ha) (mul_le_mul_of_nonneg_left (hB r) hc)
  · change value (l i) (a • y + c • z) ≤ a * x i + c * w i
    rw [value_mix]
    exact add_le_add (mul_le_mul_of_nonneg_left (hl i) ha) (mul_le_mul_of_nonneg_left (hL i) hc)
  · change a * x i + c * w i ≤ value (u i) (a • y + c • z)
    rw [value_mix]
    exact add_le_add (mul_le_mul_of_nonneg_left (hu i) ha) (mul_le_mul_of_nonneg_left (hU i) hc)

/-- The hypotheses of the barycentre theorem follow from the collected
affine rows and any valid finite coordinate intervals. The pure supports
come from maximizing generators of the option polytopes. -/
theorem comparison_rows {V : K → Set (I → ℝ)} {n : (I → ℝ) →ₗ[ℝ] ℝ} {p : K → I → ℝ}
    (hp : maximizes V p n) {A : R → (I → ℝ) →ₗ[ℝ] ℝ} {b : R → K → ℝ}
    {l u : I → K → ℝ} (hr : ∀ k, ∀ v ∈ V k, ∀ r, A r v ≤ b r k)
    (hb : ∀ k, ∀ v ∈ V k, ∀ i, v i ∈ Set.Icc (l i k) (u i k)) :
    ∃ P : Comparison K (I → ℝ), P.region = region A b l u ∧ P.n = n ∧
      P.support = fun k => n (p k) := by
  refine ⟨⟨region A b l u, convex_region A b l u, n, fun k => n (p k), ?_, ?_⟩,
    rfl, rfl, rfl⟩
  · intro k
    refine ⟨p k, ⟨choice_weights k, fun r => ?_, fun i => ?_, fun i => ?_⟩, rfl⟩
    · simpa using hr k _ (hp.1 k) r
    · simpa using (hb k _ (hp.1 k) i).1
    · simpa using (hb k _ (hp.1 k) i).2
  · intro y hy
    have he : {x | (y, x) ∈ region A b l u} =
        Set.Icc (fun i => value (l i) y) (fun i => value (u i) y) ∩
        ⋂ r, {x | A r x ≤ value (b r) y} := by
      ext x
      simp only [region, Set.mem_ofPred_eq, hy, true_and, Set.mem_inter_iff, Set.mem_Icc,
        Set.mem_iInter, Pi.le_def, and_comm]
    rw [he]
    exact (isCompact_Icc.inter_right (isClosed_iInter fun r =>
      isClosed_le (A r).continuous_of_finiteDimensional continuous_const)).image
        n.continuous_of_finiteDimensional

/-- A selector b inherits at least a fraction t of the gap at y whenever
it dominates t times y componentwise. This includes the coefficient
1 / (K max y) at the barycentre. -/
theorem gap_scaling {E : Type*} [AddCommGroup E] [Module ℝ E] (P : Comparison K E)
    {y b : K → ℝ} (hy : Weights y) (hb : Weights b) {t : ℝ} (ht : 0 ≤ t)
    (hle : ∀ i, t * y i ≤ b i) : t * P.gap y ≤ P.gap b := by
  have h₁ := sum_le_sum (s := univ) fun i _ => hle i
  rw [← mul_sum, hy.2, hb.2, mul_one] at h₁
  rcases h₁.eq_or_lt with he | hlt
  · subst t
    simp only [one_mul] at hle ⊢
    have h : y = b := funext fun i => (sum_eq_sum_iff_of_le
      (s := univ) fun j _ => hle j).mp (hy.2.trans hb.2.symm) i (mem_univ _)
    exact h ▸ le_rfl
  have hpos := sub_pos.mpr hlt
  let z := fun i => (b i - t * y i) / (1 - t)
  have hz : Weights z := by
    refine ⟨fun i => div_nonneg (sub_nonneg.mpr (hle i)) hpos.le, ?_⟩
    simp only [z, div_eq_mul_inv, ← sum_mul, sum_sub_distrib, ← mul_sum, hb.2, hy.2, mul_one,
      mul_inv_cancel₀ hpos.ne']
  have eq : t • y + (1 - t) • z = b := by
    ext i
    change t * y i + (1 - t) * ((b i - t * y i) / (1 - t)) = b i
    rw [mul_div_cancel₀ _ hpos.ne', add_sub_cancel]
  have h := P.gap_concave.2 hy hz ht hpos.le (by ring)
  rw [eq, smul_eq_mul, smul_eq_mul] at h
  exact (le_add_of_nonneg_right (mul_nonneg hpos.le (P.gap_nonneg hz))).trans h

/-- An arbitrary nonnegative multiplier vector gives a support bound
when each residual coefficient is charged at its worse box endpoint. -/
theorem residual_support [Fintype R] {A : R → I → ℝ} {b μ : R → ℝ} {x n l u : I → ℝ}
    (hx : ∀ r, value (A r) x ≤ b r) (hb : ∀ i, x i ∈ Set.Icc (l i) (u i))
    (hm : ∀ r, 0 ≤ μ r) :
    value n x ≤ value μ b + ∑ i, let d := n i - ∑ r, μ r * A r i
      max (d * l i) (d * u i) := by
  let d (i) := n i - ∑ r, μ r * A r i
  have eq : value n x = (∑ r, μ r * value (A r) x) + ∑ i, d i * x i := by
    simp only [value, d, sub_mul, sum_mul, sum_sub_distrib, mul_sum, mul_assoc]
    rw [sum_comm (s := univ) (t := (univ : Finset R)) (f := fun i r => μ r * (A r i * x i))]
    exact (add_sub_cancel _ _).symm
  rw [eq]
  refine add_le_add (sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (hx r) (hm r))
    (sum_le_sum fun i _ => ?_)
  rcases le_total 0 (d i) with h | h
  · exact le_max_of_le_right (mul_le_mul_of_nonneg_left (hb i).2 h)
  · exact le_max_of_le_left (mul_le_mul_of_nonpos_left (hb i).1 h)

end Minlp.OptionZonotopes.Cert
