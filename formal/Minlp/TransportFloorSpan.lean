module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Order.Interval.Finset.Nat
public import Mathlib.Logic.Relation
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# A second bound for assignments with line distances

Only connectivity by edges of weight at least the claimed bottleneck is
needed. We count the cuts at occupied labels below the last one. An edge
is charged at most once per unit of its length.
-/

noncomputable section
namespace Minlp.TransportFloor
open Finset

variable {I J : Type*}

/-- Items in one capacity family must collectively use enough labels. -/
theorem occupied (K : Finset I) (x : I → ℕ) (r : I → ℝ) {C : ℝ} (cp : 0 < C)
    (cap : ∀ k ∈ K.image x, ∑ i ∈ K with x i = k, r i ≤ C) :
    ⌈(∑ i ∈ K, r i) / C⌉₊ ≤ (K.image x).card := by
  have h := sum_le_sum cap
  rw [sum_fiberwise_of_maps_to (fun i hi => mem_image_of_mem x hi) r, sum_const, nsmul_eq_mul] at h
  exact Nat.ceil_le.mpr ((div_le_iff₀ cp).mpr h)

/-- Connectivity may be witnessed by a spanning tree or any heavier subgraph. -/
def Link (E : Finset J) (u v : J → I) (w : J → ℝ) (b : ℝ) (i j : I) : Prop :=
  ∃ e ∈ E, b ≤ w e ∧ ((u e = i ∧ v e = j) ∨ (u e = j ∧ v e = i))

def thresholds (k l : ℕ) := Ico (min k l) (max k l)

variable {E : Finset J} {u v : J → I} {w : J → ℝ} {b : ℝ}

private theorem crossing (x : I → ℕ) {k : ℕ} {i j : I}
    (walk : Relation.ReflTransGen (Link E u v w b) i j)
    (hi : x i ≤ k) (hj : k < x j) :
    ∃ e ∈ E, b ≤ w e ∧ k ∈ thresholds (x (u e)) (x (v e)) := by
  induction walk with
  | refl => exact absurd hi hj.not_ge
  | @tail m n _ edge ih =>
    rcases lt_or_ge k (x m) with hm | hm
    · exact ih hm
    obtain ⟨e,he,heavy,h⟩ := edge
    refine ⟨e,he,heavy,?_⟩
    rcases h with ⟨hu,hv⟩ | ⟨hu,hv⟩
    · rw [hu,hv]
      exact mem_Ico.mpr ⟨(min_le_left _ _).trans hm, hj.trans_le (le_max_right _ _)⟩
    · rw [hu,hv]
      exact mem_Ico.mpr ⟨(min_le_right _ _).trans hm, hj.trans_le (le_max_left _ _)⟩

private theorem length (k l : ℕ) :
    ((thresholds k l).card : ℝ) = |(k : ℝ) - l| := by
  unfold thresholds
  rw [Nat.card_Ico]
  rcases le_total k l with h | h
  · rw [min_eq_left h, max_eq_right h, Nat.cast_sub h, abs_sub_comm, abs_of_nonneg]
    exact sub_nonneg.mpr (Nat.cast_le.mpr h)
  · rw [min_eq_right h, max_eq_left h, Nat.cast_sub h, abs_of_nonneg]
    exact sub_nonneg.mpr (Nat.cast_le.mpr h)

theorem span (K : Finset I) (ne : K.Nonempty) (x : I → ℕ) (r : I → ℝ)
    {C : ℝ} (cp : 0 < C) (cap : ∀ k ∈ K.image x, ∑ i ∈ K with x i = k, r i ≤ C)
    (m : J → ℝ) (weight : ∀ e ∈ E, 0 ≤ w e) (hb : 0 ≤ b)
    (paths : ∀ i ∈ K, ∀ j ∈ K, Relation.ReflTransGen (Link E u v w b) i j) :
    (∑ e ∈ E, m e) + b * ((⌈(∑ i ∈ K, r i) / C⌉₊ : ℝ) - 1) ≤
      ∑ e ∈ E, (m e + w e * |(x (u e) : ℝ) - x (v e)|) := by
  let L := K.image x
  have hL : L.Nonempty := ne.image _
  let z := L.max' hL
  have hz : z ∈ L := max'_mem L hL
  let B := L.erase z
  let price (k : ℕ) (e : J) := if k ∈ thresholds (x (u e)) (x (v e)) then w e else 0
  have cut (k : ℕ) (hk : k ∈ B) : b ≤ ∑ e ∈ E, price k e := by
    obtain ⟨hne,hl⟩ := mem_erase.mp hk
    have lt : k < z := lt_of_le_of_ne (le_max' L k hl) hne
    obtain ⟨i,hi,ei⟩ := mem_image.mp hl
    obtain ⟨j,hj,ej⟩ := mem_image.mp hz
    obtain ⟨e,he,heavy,h⟩ := crossing x (paths i hi j hj) ei.le (lt.trans_eq ej.symm)
    have pos (d : J) (hd : d ∈ E) : 0 ≤ price k d := by
      unfold price
      split
      · exact weight d hd
      · exact le_rfl
    exact (show b ≤ price k e by simpa [price,h] using heavy).trans (single_le_sum pos he)
  have charge (e : J) (he : e ∈ E) :
      ∑ k ∈ B, price k e ≤ w e * |(x (u e) : ℝ) - x (v e)| := by
    let D := thresholds (x (u e)) (x (v e))
    have h : B.filter (· ∈ D) ⊆ D := fun _ hi => (mem_filter.mp hi).2
    unfold price
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm, ← length]
    exact mul_le_mul_of_nonneg_left (Nat.cast_le.mpr (card_le_card h)) (weight e he)
  have hB : (⌈(∑ i ∈ K, r i) / C⌉₊ : ℝ) - 1 ≤ B.card := by
    have h : (⌈(∑ i ∈ K, r i) / C⌉₊ : ℝ) ≤ L.card :=
      Nat.cast_le.mpr (occupied K x r cp cap)
    unfold B
    rw [card_erase_of_mem hz, Nat.cast_sub (card_pos.mpr hL), Nat.cast_one]
    exact sub_le_sub h le_rfl
  rw [sum_add_distrib]
  apply add_le_add le_rfl
  refine (mul_le_mul_of_nonneg_left hB hb).trans ?_
  have q := sum_le_sum cut
  rw [sum_const, nsmul_eq_mul, mul_comm, sum_comm] at q
  exact q.trans (sum_le_sum charge)

end Minlp.TransportFloor
