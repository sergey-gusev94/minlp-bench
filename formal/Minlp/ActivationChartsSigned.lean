module

public import Minlp.ActivationCharts
public import Minlp.ActivationThresholdRoots

@[expose] public section

/-!
# Active-set charts for a signed scalar score

Specialization to the fixed-mask objective used in threshold recovery
in `report/theory/indicator-activation-covers/details.tex`.
-/

noncomputable section
namespace Minlp.ActivationCovers.Block

open Finset Components

variable {I : Type*} [Fintype I] [DecidableEq I] (p : Block I)

/-- Rational input data for a signed block supply the entire chart
hypothesis of the threshold construction, including singular Hessians. -/
theorem signed_charts (Q : I → I → ℚ) (lo hi a b c : I → ℚ)
    (hr : ∀ i j, p.r i j = Q i j) (hl : ∀ i, p.lo i = lo i) (hu : ∀ i, p.hi i = hi i)
    (ha : ∀ i, p.a i = a i) (hb : ∀ i, p.b i = b i) (hc : ∀ i, p.c i = c i)
    (symm : ∀ i j, Q i j = Q j i) (psd : BoxRational.PSD Q) :
    ∃ (table : Fin (4^Fintype.card I) → Chart 5 (2*Fintype.card I))
        (ind : Fin (4^Fintype.card I) → Finset I),
      Charts table ind p ∧ (∀ j, ActivationFaces.RationalChart (table j)) ∧
      (∀ j k i, 2 ≤ i.val → ((table j).test k).slope i = 0) := by
  let P : ActivationCharts.Block I := {
    Q, symm, psd, lo, hi, c
    bounds := fun i => Rat.cast_le.mp <| by rw [← hl, ← hu]; exact p.bounds i
    p := fun i h => p.b i + h 0 * p.a i
    affine := fun i => ⟨a i, 0, b i, fun h => by simp [ha, hb]; ring⟩ }
  have eq (s) (A) : P.value (axis s) A = p.value s A := by
    have he : P.objective (axis s) A = p.cost s A := by
      funext x
      simp only [ActivationCharts.Block.objective, ActivationCharts.cost, cost, P,
        axis, ↓reduceIte, hr, hc, Rat.cast_sum, ← sum_filter, filter_mem_eq_inter,
        univ_inter, mul_sub, sum_sub_distrib, sum_add_distrib, mul_sum]
      rw [← add_assoc, sub_eq_add_neg, ← sum_neg_distrib]
      congr 2
      · exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
      · exact sum_congr rfl fun _ _ => by ring
    rw [ActivationCharts.Block.value, value, he]
    simp only [box, hl, hu]
    rfl
  obtain ⟨table,ind,rat,aff,sound,complete⟩ := P.chart_table (m := Fintype.card I) le_rfl
  refine ⟨table, ind, ⟨?_, fun s => complete (axis s)⟩, rat, aff⟩
  exact fun s j hv => (sound _ _ hv).trans (eq _ _)

end Minlp.ActivationCovers.Block
