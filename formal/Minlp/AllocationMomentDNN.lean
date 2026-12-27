module

public import Minlp.AllocationMoment
public import Minlp.AllocationSimplexData
public import Minlp.DNN

@[expose] public section

/-!
# Exact semidefinite projection for allocation moments

On simplices of dimension at most three the two matrix constraints are
equivalent to complete positivity. A cover of the terminal faces suffices
because the support reduction preserves the convex hull of all atoms.
-/

namespace Minlp.AllocationSupport

variable {V L : Type*}

/-- One matrix for each vertex set, with no closure on the convex hull. -/
theorem exact_blocks (C : Finset (Finset (V → ℝ))) (h : ∀ s ∈ C, s.card ≤ 4)
    (E : V → V → Prop) (ℓ : L → V) :
    convexHull ℝ (atoms E ℓ (fun x => ∃ s ∈ C, x ∈ convexHull ℝ (s : Set (V → ℝ)))) =
    momentSDP C E ℓ := by
  rw [exact_cp_blocks]
  ext p
  refine exists_congr fun W => and_congr_left' (forall_congr' fun s => ?_)
  exact DNN.cp_iff_of_card_le_four ((Fintype.card_coe s.val).trans_le (h _ s.property))

/-- A terminal cover uses at most N blocks, each of order at most r+1.
The construction also works for an empty feasible region. -/
theorem SimplexCover.moment_lift {P : (V → ℝ) → Prop} {E : V → V → Prop}
    {ℓ : L → V} {r N : ℕ} (c : SimplexCover P E ℓ r N) (hr : r ≤ 3) :
    convexHull ℝ (atoms E ℓ P) = momentSDP c.simplices E ℓ := by
  have hs : ∀ s ∈ c.simplices, s.card ≤ 4 :=
    fun s h => (c.size s h).trans (Nat.succ_le_succ hr)
  rw [← exact_blocks c.simplices hs]
  refine Set.Subset.antisymm c.cover (convexHull_mono ?_)
  rintro _ ⟨x, t, ⟨s, hs, hx⟩, ht, rfl⟩
  have hsub : (s : Set (V → ℝ)) ⊆ {x | P x} := fun y hy => c.valid s hs y hy
  exact ⟨x, t, convexHull_min hsub c.conv hx, ht, rfl⟩

end Minlp.AllocationSupport
