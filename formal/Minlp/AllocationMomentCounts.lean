module

public import Minlp.AllocationLiftBase

@[expose] public section

/-!
# Sparse size of the allocation moment formulation

Count the nonzero coefficients of the block entries in the mass,
mean, edge and square rows. Entries are counted before identifying
symmetric positions, so the same bounds hold after identification.
-/

namespace Minlp.AllocationSupport
noncomputable section

open Finset
open scoped Classical

variable {V L : Type*}

/-- Each ordered pair of vertices contributes one matrix entry. -/
def nonzeroEntries (s : Finset (V → ℝ)) (f g : (V → ℝ) → ℝ) : ℕ :=
  ((s ×ˢ s).filter fun p => f p.1 * g p.2 ≠ 0).card

private theorem entry_bound (s : Finset (V → ℝ)) (f g : (V → ℝ) → ℝ) :
    nonzeroEntries s f g ≤ s.card^2 := by
  exact (card_filter_le ..).trans_eq ((card_product s s).trans (sq _).symm)

private theorem entries_zero {s : Finset (V → ℝ)} {f g : (V → ℝ) → ℝ}
    (h : ∀ x ∈ s, ∀ y ∈ s, f x * g y = 0) : nonzeroEntries s f g = 0 := by
  apply card_eq_zero.mpr
  apply filter_eq_empty_iff.mpr
  intro p hp
  obtain ⟨hx, hy⟩ := mem_product.mp hp
  exact not_not.mpr (h _ hx _ hy)

/-- Count only the rows indexed by the block's active coordinates. -/
private theorem sparse_sum {I J : Type*} [Fintype I] (D : Finset J)
    (j : I → J) (hj : Function.Injective j) (c : I → ℕ) (b : ℕ)
    (hb : ∀ i, c i ≤ b) (hz : ∀ i, j i ∉ D → c i = 0) :
    ∑ i, c i ≤ D.card * b := by
  let S := univ.filter fun i => c i ≠ 0
  have h : S.card ≤ D.card := card_le_card_of_injOn j
    (fun i hi => by_contra fun hn => (mem_filter.mp hi).2 (hz i hn)) hj.injOn
  have he : ∑ i ∈ S, c i = ∑ i, c i := sum_filter_of_ne fun _ _ => id
  rw [← he]
  exact (sum_le_card_nsmul S c b (fun i _ => hb i)).trans
    ((Nat.nsmul_eq_mul _ _).trans_le (Nat.mul_le_mul_right _ h))

variable [Fintype V] [Fintype L]

/-- Count all matrix coefficients in the affine rows of `MomentRows` for one block. -/
def momentNonzeros (s : Finset (V → ℝ)) (E : V → V → Prop) (ℓ : L → V) : ℕ :=
  nonzeroEntries s 1 1 +
  (∑ i : V, nonzeroEntries s (fun x => x i) 1) +
  (∑ e : {p : V × V // E p.1 p.2},
    nonzeroEntries s (fun x => x e.val.1) (fun x => x e.val.2)) +
  (∑ j : L, nonzeroEntries s (fun x => x (ℓ j)) (fun x => x (ℓ j)))

variable {W : Type*} [DecidableEq V] [AddCommGroup W] [Module ℝ W]
  {A : (V → ℝ) →ₗ[ℝ] W} {b : W} {U : V → ℝ} {P : (V → ℝ) → Prop}
  {E : V → V → Prop} {ℓ : L → V} {r N H : ℕ}

/-- At most H means, H² ordered edges, H distinct squares and the mass
equation can use a block. Each row uses at most (r+1)² entries there. -/
theorem ExactLift.block_nonzeros (c : ExactLift A b U P E ℓ r N H)
    (hℓ : Function.Injective ℓ) (s : Finset (V → ℝ)) (hs : s ∈ c.simplices) :
    momentNonzeros s E ℓ ≤ (H+1)^2 * (r+1)^2 := by
  obtain ⟨D, hD, hx⟩ := c.sparse s hs
  have rows : (1 + D.card + (D ×ˢ D).card + D.card) = (D.card+1)^2 := by
    rw [card_product]
    ring
  have bound := Nat.mul_le_mul (Nat.pow_le_pow_left (Nat.succ_le_succ hD) 2)
    (Nat.pow_le_pow_left (c.size s hs) 2)
  refine le_trans ?_ bound
  rw [← rows, add_mul, add_mul, add_mul, one_mul]
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (entry_bound s 1 1) ?_) ?_) ?_
  · exact sparse_sum D id Function.injective_id _ _ (fun _ => entry_bound ..)
      (fun i hi => entries_zero fun x h _ _ => by rw [hx x h i hi, zero_mul])
  · refine sparse_sum (D ×ˢ D) Subtype.val Subtype.val_injective _ _
      (fun _ => entry_bound ..) ?_
    intro e he
    apply entries_zero
    intro x h y h'
    by_cases ha : e.val.1 ∈ D
    · have hb : e.val.2 ∉ D := fun hb => he (mem_product.mpr ⟨ha, hb⟩)
      rw [hx y h' _ hb, mul_zero]
    · rw [hx x h _ ha, zero_mul]
  · exact sparse_sum D ℓ hℓ _ _ (fun _ => entry_bound ..)
      (fun i hi => entries_zero fun x h _ _ => by rw [hx x h _ hi, zero_mul])

/-- The affine moment equations and inequalities have at most this many
nonzero coefficients on the block variables across the whole lift. -/
theorem ExactLift.moment_nonzeros (c : ExactLift A b U P E ℓ r N H)
    (hℓ : Function.Injective ℓ) :
    ∑ s ∈ c.simplices, momentNonzeros s E ℓ ≤ N * ((H+1)^2 * (r+1)^2) := by
  exact (sum_le_card_nsmul _ _ _ (c.block_nonzeros hℓ)).trans
    ((Nat.nsmul_eq_mul _ _).trans_le (Nat.mul_le_mul_right _ c.count))

omit [Fintype V] [Fintype L] in
/-- Each matrix entry requires one scalar variable and one nonnegativity row. -/
theorem ExactLift.matrix_entries (c : ExactLift A b U P E ℓ r N H) :
    ∑ s ∈ c.simplices, s.card^2 ≤ N * (r+1)^2 := by
  exact (sum_le_card_nsmul _ _ _ (fun s hs => Nat.pow_le_pow_left (c.size s hs) 2)).trans
    ((Nat.nsmul_eq_mul _ _).trans_le (Nat.mul_le_mul_right _ c.count))

end
end Minlp.AllocationSupport
