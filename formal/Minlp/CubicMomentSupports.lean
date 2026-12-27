module

public import Mathlib.Analysis.Convex.Caratheodory
public import Mathlib.Analysis.LocallyConvex.Separation
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional

@[expose] public section

/-!
# Supports of a joint graph on a compact interval

The continuous-function extension in `report/topics/shared-scalar-graphs/details.tex`.
For k functions of one variable take n = k+1 and include the variable itself
as the first coordinate of the continuous map.
-/

noncomputable section

namespace Minlp.CubicMoment

open Set

variable {n : ℕ}

private abbrev P (n : ℕ) := Fin n → ℝ

def weights (d : ℕ) : Set (Fin d → ℝ) := {w | (∀ i, 0 ≤ w i) ∧ ∑ i, w i = 1}

private theorem compact_weights (d : ℕ) : IsCompact (weights d) := by
  have closed : IsClosed (weights d) := by
    exact (isClosed_le (continuous_const (y := (0 : Fin d → ℝ))) continuous_id).inter
      (isClosed_eq (continuous_finsetSum _ fun i _ => continuous_apply i) continuous_const)
  refine (isCompact_Icc (a := (0 : Fin d → ℝ)) (b := 1)).of_isClosed_subset closed ?_
  intro w hw
  refine ⟨hw.1, fun i => ?_⟩
  exact (Finset.single_le_sum (f := w) (fun j _ => hw.1 j) (Finset.mem_univ i)).trans_eq hw.2

private def mix (d : ℕ) (S : Set (P n)) : Set (P n) :=
  (fun x : (Fin d → ℝ) × (Fin d → P n) => ∑ i, x.1 i • x.2 i) ''
    (weights d ×ˢ {z | ∀ i, z i ∈ S})

/-- At most n+1 atoms suffice in n coordinates. -/
theorem finite_support {S : Set (Fin n → ℝ)} {x : Fin n → ℝ} :
    x ∈ convexHull ℝ S ↔ ∃ d ≤ n+1, ∃ (w : Fin d → ℝ) (z : Fin d → Fin n → ℝ),
      w ∈ weights d ∧ (∀ i, z i ∈ S) ∧ ∑ i, w i • z i = x := by
  constructor
  · intro hx
    obtain ⟨ι,_,z,w,hz,hi,hw,hw₁,hx⟩ := eq_pos_convex_span_of_mem_convexHull hx
    let e := (Fintype.equivFin ι).symm
    have bound := hi.card_le_finrank_succ.trans (Nat.add_le_add_right
      (vectorSpan ℝ (range z)).finrank_le 1)
    rw [Module.finrank_pi, Fintype.card_fin] at bound
    exact ⟨Fintype.card ι, bound, w ∘ e, z ∘ e, ⟨fun i => (hw _).le,
      (e.sum_comp w).trans hw₁⟩, fun i => hz (mem_range_self (e i)),
      (e.sum_comp (fun i => w i • z i)).trans hx⟩
  · rintro ⟨d,_,w,z,hw,hz,hx⟩
    exact mem_convexHull_of_exists_fintype w z hw.1 hw.2 hz hx

theorem compact_hull {S : Set (Fin n → ℝ)} (h : IsCompact S) :
    IsCompact (convexHull ℝ S) := by
  have rep : convexHull ℝ S = ⋃ d ∈ {d | d ≤ n+1}, mix d S := by
    ext x
    rw [finite_support]
    simp only [mem_iUnion, mix, mem_ofPred_eq, mem_image, Prod.exists, mem_prod,
      and_assoc, exists_prop]
  rw [rep]
  apply (finite_le_nat _).isCompact_biUnion
  intro d _
  have hZ : IsCompact {z : Fin d → P n | ∀ i, z i ∈ S} :=
    isCompact_pi_infinite (s := fun _ => S) fun _ => h
  exact ((compact_weights d).prod hZ).image
    (continuous_finsetSum _ fun i _ =>
      ((continuous_apply i).comp continuous_fst).smul ((continuous_apply i).comp continuous_snd))

/-- A lower support certified on the graph holds on its full convex hull. -/
theorem support {S : Set (Fin n → ℝ)} {x : Fin n → ℝ} (hx : x ∈ convexHull ℝ S)
    (c : StrongDual ℝ (Fin n → ℝ)) {L : ℝ} (h : ∀ y ∈ S, L ≤ c y) : L ≤ c x := by
  obtain ⟨d,_,w,z,hw,hz,rfl⟩ := finite_support.mp hx
  calc
    L = ∑ i, w i * L := by rw [← Finset.sum_mul, hw.2, one_mul]
    _ ≤ ∑ i, w i * c (z i) := Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (h _ (hz i)) (hw.1 i)
    _ = _ := by simp [map_sum]

/-- All exact support minima characterize the hull. In particular they
are attained even if only continuity on the interval is known. -/
theorem supports_iff {l u : ℝ} (hle : l ≤ u) {φ : ℝ → Fin n → ℝ}
    (hφ : ContinuousOn φ (Icc l u)) {x : Fin n → ℝ} :
    x ∈ convexHull ℝ (φ '' Icc l u) ↔
      ∀ c : StrongDual ℝ (Fin n → ℝ), ∃ s ∈ Icc l u,
        IsMinOn (fun t => c (φ t)) (Icc l u) s ∧ c (φ s) ≤ c x := by
  constructor
  · intro hx c
    obtain ⟨s,hs,hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.mpr hle)
      (c.continuous.comp_continuousOn hφ)
    refine ⟨s,hs,hmin,support hx c ?_⟩
    rintro _ ⟨t,ht,rfl⟩
    exact hmin ht
  · intro h
    by_contra hnot
    obtain ⟨c,L,hc,hsep⟩ := geometric_hahn_banach_point_closed (convex_convexHull _ _)
      (compact_hull (isCompact_Icc.image_of_continuousOn hφ)).isClosed hnot
    obtain ⟨s,hs,_,hsx⟩ := h c
    exact (hc.trans (hsep (φ s) (subset_convexHull ℝ _ (mem_image_of_mem _ hs)))).not_ge hsx

end Minlp.CubicMoment
