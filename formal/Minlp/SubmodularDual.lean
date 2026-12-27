module

public import Minlp.GreedySubmod
public import Minlp.RationalFeasibility
public import Minlp.SubmodularDualBox
public import Mathlib.Data.Fintype.Perm
public import Mathlib.Data.Fintype.Sets

@[expose] public section

/-!
# Rational greedy certificates for submodular minimization

See `report/theory/two-hub-indicator-submodularity/details.tex`.
Each distribution on greedy orders certifies a lower bound. For rational
set values there is a distribution with rational weights on at most
one more order than the ground set size that certifies the exact minimum.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.GreedySubmod

/-- Pass a sparse real certificate to rational weights. Preserving the sign
of each coordinate of the average preserves the minimizing cube vertex. -/
private theorem rational_box {I J : Type*} [Fintype I] [Fintype J]
    (w : J → I → ℝ) (hw : ∀ j i, ∃ q : ℚ, w j i = q)
    (d : ℚ) (h : ∀ x : I → ℝ, x ∈ Set.Icc 0 1 → ∃ j, ↑d ≤ ∑ i, w j i * x i) :
    ∃ p : J → ℚ, (∀ j, 0 ≤ p j) ∧ (∑ j, p j = 1) ∧
      (univ.filter fun j => p j ≠ 0).card ≤ Fintype.card I + 1 ∧
      ↑d ≤ ∑ i, min 0 (∑ j, (p j : ℝ) * w j i) := by
  obtain ⟨m, hm, hs, hc, hfloor⟩ := sparse_box w d h
  let t (i : I) := ∑ j, m j * w j i
  have slack : 0 ≤ (∑ i, min 0 (t i)) - (d : ℝ) := by
    let x (i : I) : ℝ := if t i ≤ 0 then 1 else 0
    have hx : x ∈ Set.Icc 0 1 := by
      constructor <;> intro i <;> simp [x] <;> split <;> simp
    apply sub_nonneg.mpr
    refine (hfloor x hx).trans_eq (sum_congr rfl fun i _ => ?_)
    change t i * x i = _
    by_cases hi : t i ≤ 0
    · simp [x, hi]
    · simp [x, hi, min_eq_left (not_le.mp hi).le]
  let z : J ⊕ Option I → ℝ :=
    Sum.elim m (fun o => o.elim ((∑ i, min 0 (t i)) - (d : ℝ)) (fun i => |t i|))
  obtain ⟨L, one, pos⟩ := positive_retraction z (by
    rintro (j|(_|i))
    · exact hm j
    · exact slack
    · exact abs_nonneg _)
  refine ⟨fun j => L (m j), fun j => pos (.inl j), ?_, ?_, ?_⟩
  · rw [← map_sum, hs, one]
  · refine (card_le_card ?_).trans hc
    intro j hj
    exact mem_filter.mpr ⟨mem_univ _, fun he => (mem_filter.mp hj).2 (by simp [he])⟩
  · have step (i : I) : (L (min 0 (t i)) : ℝ) = min 0 (∑ j, (L (m j) : ℝ) * w j i) := by
      have avg : (L (t i) : ℝ) = ∑ j, (L (m j) : ℝ) * w j i := by
        simp only [t, map_sum, Rat.cast_sum]
        refine sum_congr rfl fun j _ => ?_
        obtain ⟨q, hq⟩ := hw j i
        rw [hq, mul_comm, retract_mul, Rat.cast_mul, mul_comm]
      rw [← avg]
      have hp : 0 ≤ L |t i| := pos (.inr (some i))
      rcases le_total 0 (t i) with hi|hi
      · rw [abs_of_nonneg hi] at hp
        rw [min_eq_left hi, map_zero, Rat.cast_zero, min_eq_left (Rat.cast_nonneg.mpr hp)]
      · rw [abs_of_nonpos hi, map_neg, neg_nonneg] at hp
        rw [min_eq_right hi, min_eq_right (Rat.cast_nonpos.mpr hp)]
    have hp : 0 ≤ L ((∑ i, min 0 (t i)) - (d : ℝ)) := pos (.inr none)
    rw [map_sub, map_sum, retract_rat L one, sub_nonneg] at hp
    simpa only [Rat.cast_sum, step] using (Rat.cast_le (K := ℝ)).mpr hp

variable {ι : Type*} [Fintype ι]

abbrev OrderIndex (ι : Type*) [Fintype ι] := ι ≃ Fin (Fintype.card ι)

def bound (f : Set ι → ℝ) (m : OrderIndex ι → ℚ) : ℝ :=
  f ∅ + ∑ i, min 0 (∑ σ, (m σ : ℝ) * greedy f σ i)

/-- Every real convex combination of greedy rows gives a lower bound. -/
theorem lower_real (f : Set ι → ℝ) (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    (m : OrderIndex ι → ℝ) (hm : ∀ σ, 0 ≤ m σ) (hs : ∑ σ, m σ = 1) (A : Set ι) :
    f ∅ + ∑ i, min 0 (∑ σ, m σ * greedy f σ i) ≤ f A := by
  let x (i : ι) : ℝ := if i ∈ A then 1 else 0
  rw [← le_sub_iff_add_le']
  calc
    _ ≤ ∑ i, (∑ σ, m σ * greedy f σ i) * x i := by
      refine sum_le_sum fun i _ => ?_
      by_cases hi : i ∈ A <;> simp [x, hi]
    _ = ∑ σ, m σ * (∑ i, greedy f σ i * x i) := by
      simp only [sum_mul, mul_sum, mul_assoc]
      rw [sum_comm]
    _ ≤ ∑ σ, m σ * (f A - f ∅) := by
      exact sum_le_sum fun σ _ => mul_le_mul_of_nonneg_left
        (le_sub_iff_add_le'.mpr (row f sub σ A)) (hm σ)
    _ = f A - f ∅ := by rw [← sum_mul, hs, one_mul]

/-- Soundness for certificates with rational weights. -/
theorem lower (f : Set ι → ℝ) (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    (m : OrderIndex ι → ℚ) (hm : ∀ σ, 0 ≤ m σ) (hs : ∑ σ, m σ = 1) (A : Set ι) :
    bound f m ≤ f A := by
  exact lower_real f sub (fun σ => m σ) (fun σ => Rat.cast_nonneg.mpr (hm σ))
    (by exact_mod_cast hs) A

/-- Completeness, including the support bound for the rational certificate.
The ground set may be empty. -/
theorem certificate (f : Set ι → ℝ) (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    (rat : ∀ A, ∃ q : ℚ, f A = q) :
    ∃ m : OrderIndex ι → ℚ, (∀ σ, 0 ≤ m σ) ∧ (∑ σ, m σ = 1) ∧
      (univ.filter fun σ => m σ ≠ 0).card ≤ Fintype.card ι + 1 ∧
      IsLeast (Set.range f) (bound f m) := by
  obtain ⟨A, _, hA⟩ := exists_min_image univ f univ_nonempty
  choose q hq using rat
  have hw (σ : OrderIndex ι) (i : ι) : ∃ r : ℚ, greedy f σ i = r := by
    let S := {j | σ j < σ i}
    exact ⟨q (insert i S) - q S, by rw [Rat.cast_sub, ← hq, ← hq]; rfl⟩
  have cube (x : ι → ℝ) (hx : x ∈ Set.Icc 0 1) :
      ∃ σ : OrderIndex ι, ((q A - q ∅ : ℚ) : ℝ) ≤ ∑ i, greedy f σ i * x i := by
    obtain ⟨σ, B, hB⟩ := ceiling f x (fun i => ⟨hx.1 i, hx.2 i⟩)
    refine ⟨σ, ?_⟩
    rw [Rat.cast_sub, ← hq, ← hq, sub_le_iff_le_add']
    exact (hA B (mem_univ _)).trans hB
  obtain ⟨m, hm, hs, hc, hb⟩ := rational_box (greedy f) hw (q A - q ∅) cube
  rw [Rat.cast_sub, ← hq, ← hq, sub_le_iff_le_add'] at hb
  refine ⟨m, hm, hs, hc, ⟨A, le_antisymm hb (lower f sub m hm hs A)⟩, ?_⟩
  rintro _ ⟨B, rfl⟩
  exact lower f sub m hm hs B

end Minlp.GreedySubmod
