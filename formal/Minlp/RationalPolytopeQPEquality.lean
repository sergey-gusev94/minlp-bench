module

public import Minlp.RationalPolytopeQPMasks

@[expose] public section

/-!
# Rational yes witnesses with additional physical equalities

For the equality variant of `indicator-activation-covers`, a real witness
at a rational threshold can be replaced by a rational witness for the same
mask. This statement allows any finite system of rational equalities.
-/

open Finset
namespace Minlp.RationalPolytopeQP

variable {I K : Type*} [Fintype I] [Fintype K]

omit [Fintype K] in
theorem Program.threshold {J : Type*} [Fintype J] (P : Program I J)
    (symm : ∀ i j, P.Q i j = P.Q j i) (hb : Bornology.IsBounded P.rows.domain) (r : ℚ) :
    (∃ y ∈ P.rows.domain, P.eval y ≤ (r : ℝ)) ↔
      ∃ x : I → ℚ, (∀ j, 0 ≤ P.rows.residual x j) ∧ P.value x ≤ r := by
  constructor
  · rintro ⟨y,hy,hr⟩
    obtain ⟨x,u,hc,h⟩ := P.rows.rational_optimum P.Q P.b symm hb ⟨y,hy⟩
    refine ⟨x,hc.1,Rat.cast_le (K := ℝ) |>.mp ?_⟩
    rw [value, Rat.cast_add]
    exact (add_le_add_left (h y hy) (P.k : ℝ)).trans hr
  · rintro ⟨x,hx,hr⟩
    refine ⟨fun i => (x i : ℝ),?_,by rw [P.eval_cast]; exact Rat.cast_le.mpr hr⟩
    rw [Rows.mem_domain]
    intro j
    rw [Rows.slack_cast]
    exact Rat.cast_nonneg.mpr (hx j)

variable [DecidableEq I]

/-- This equivalence applies separately to each mask, including under
a single aggregate equality and at objective threshold zero. -/
theorem mask_equality_threshold (Q : I → I → ℚ) (b lo hi fee : I → ℚ)
    (E : Rows I K) (symm : ∀ i j, Q i j = Q j i) (M : Finset I) (r : ℚ) :
    (∃ y : I → ℝ, (∀ k, (∑ i, (E.lhs k i : ℝ) * y i) = (E.rhs k : ℝ)) ∧
      (∀ i, y i ∈ Set.Icc (if i ∈ M then (lo i : ℝ) else 0)
        (if i ∈ M then (hi i : ℝ) else 0)) ∧
      BoxRational.cost Q b y + ∑ i ∈ M, (fee i : ℝ) ≤ (r : ℝ)) ↔
    ∃ x : I → ℚ, (∀ k, (∑ i, E.lhs k i * x i) = E.rhs k) ∧
      (∀ i, x i ∈ Set.Icc (if i ∈ M then lo i else 0) (if i ∈ M then hi i else 0)) ∧
      BoxRational.value Q b x + ∑ i ∈ M, fee i ≤ r := by
  let A : Rows I Empty := ⟨Empty.elim, Empty.elim⟩
  let P : Program I (Empty ⊕ K ⊕ K) := ⟨A.withEqualities E,Q,b,0⟩
  let B := P.mask id lo hi fee M
  have mem (y : I → ℝ) : y ∈ B.rows.domain ↔
      (∀ k, (∑ i, (E.lhs k i : ℝ) * y i) = (E.rhs k : ℝ)) ∧
      ∀ i, y i ∈ Set.Icc (if i ∈ M then (lo i : ℝ) else 0)
        (if i ∈ M then (hi i : ℝ) else 0) := by
    rw [show B = P.mask id lo hi fee M from rfl, Program.mask_domain]
    change (_ ∈ (A.withEqualities E).domain ∧ _) ↔ _
    rw [Rows.mem_withEqualities]
    simp [Rows.domain]
  have bound : Bornology.IsBounded B.rows.domain :=
    P.mask_bounded id lo hi fee M (fun i => Or.inr ⟨i,rfl⟩)
  have hr (x : I → ℚ) : (∀ j, 0 ≤ B.rows.residual x j) ↔
      (∀ k, (∑ i, E.lhs k i * x i) = E.rhs k) ∧
      ∀ i, x i ∈ Set.Icc (if i ∈ M then lo i else 0) (if i ∈ M then hi i else 0) := by
    have h := mem (fun i => (x i : ℝ))
    rw [Rows.mem_domain] at h
    simp only [Rows.slack_cast, Rat.cast_nonneg] at h
    rw [h]
    simp only [Set.mem_Icc, ← Rat.cast_mul, ← Rat.cast_sum, Rat.cast_inj,
      ← Rat.cast_zero (α := ℝ), ← apply_ite (Rat.cast : ℚ → ℝ), Rat.cast_le]
  have h := B.threshold symm bound r
  simp only [mem,hr,and_assoc] at h
  simpa [Program.eval,Program.value,B,P,Program.mask] using h

end Minlp.RationalPolytopeQP
