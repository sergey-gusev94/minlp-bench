module

public import Minlp.PartitionPatternsLP
public import Minlp.PartitionPatternsBlock

@[expose] public section

/-!
# Dominance of the pattern relaxation

An affine row in any list of private coordinates (including product
coordinates) passes to its average. In the pair encoding two centres
share the same separation, and the projected point satisfies all triangle
rows. Private coordinates need no consistency between different centres.
-/

noncomputable section
namespace Minlp.PartitionPatterns
open Finset

variable {I J : Type*} [Fintype J]

def average (q y : J → ℝ) := ∑ j, q j * y j

private theorem monotone_avg {q x y : J → ℝ} (hn : ∀ j, 0 ≤ q j)
    (le : ∀ j, x j ≤ y j) : average q x ≤ average q y :=
  sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (le j) (hn j)

theorem affine_average {A : Type*} [Fintype A] (q : J → ℝ) (hs : ∑ j, q j = 1)
    (y : A → J → ℝ) (a : A → ℝ) (b : ℝ) :
    b + ∑ k, a k * average q (y k) = average q (fun j => b + ∑ k, a k * y k j) := by
  unfold average
  simp only [mul_add, mul_sum, sum_add_distrib]
  rw [← sum_mul, hs, one_mul, sum_comm (f := fun k j => a k * (q j * y k j))]
  exact congrArg (b + ·) (sum_congr rfl fun j _ => sum_congr rfl fun k _ => by ring)

theorem private_row {A : Type*} [Fintype A] {q : J → ℝ} (hn : ∀ j, 0 ≤ q j)
    (hs : ∑ j, q j = 1) (y : A → J → ℝ) (a : A → ℝ) (b : ℝ)
    (valid : ∀ j, q j ≠ 0 → b + (∑ k, a k * y k j) ≤ 0) :
    b + (∑ k, a k * average q (y k)) ≤ 0 := by
  rw [affine_average q hs]
  refine sum_nonpos fun j _ => ?_
  by_cases z : q j = 0
  · rw [z, zero_mul]
  · exact mul_nonpos_of_nonneg_of_nonpos (hn j) (valid j z)

theorem block_row {B A : Type*} [Fintype B] [Fintype A] [DecidableEq I]
    {s : B → J → Finset I} {ok : B → J → Prop} {q : B → J → ℝ}
    (hq : Block.Full ok s q) (u : B) (y : A → J → ℝ) (a : A → ℝ) (b : ℝ)
    (valid : ∀ j, ok u j → b + (∑ k, a k * y k j) ≤ 0) :
    b + (∑ k, a k * average (q u) (y k)) ≤ 0 :=
  private_row (hq.1.1 u) (hq.2 u) y a b fun j hj =>
    valid j (by by_contra h; exact hj (hq.1.2.1 u j h))

section Pair
variable [DecidableEq I] {s : J → Finset I} {p : J → ℝ}

def mass (s : J → Finset I) (p : J → ℝ) (u : I) (j : J) :=
  if u ∈ s j then p j else 0

def bit (s : J → Finset I) (u : I) (j : J) : ℝ :=
  if u ∈ s j then 0 else 1

def separation (s : J → Finset I) (p : J → ℝ) (u v : I) :=
  average (mass s p u) (bit s v)

def product (s : J → Finset I) (p : J → ℝ) (u v w : I) :=
  average (mass s p u) (fun j => bit s v j * bit s w j)

variable (hp : Fractional s p)
include hp

private theorem nonneg (u : I) (j : J) : 0 ≤ mass s p u j := by
  unfold mass
  split
  · exact hp.1 j
  · exact le_rfl

theorem normalized (u : I) : ∑ j, mass s p u j = 1 := by
  simpa [sum_filter, mass] using hp.2 u

theorem pair_row {A : Type*} [Fintype A] (u : I) (y : A → J → ℝ) (a : A → ℝ) (b : ℝ)
    (valid : ∀ j, u ∈ s j → b + (∑ k, a k * y k j) ≤ 0) :
    b + (∑ k, a k * average (mass s p u) (y k)) ≤ 0 :=
  private_row (nonneg hp u) (normalized hp u) y a b fun j hj =>
    valid j (by by_contra h; simp [mass, h] at hj)

theorem unit (u v : I) : separation s p u v ∈ Set.Icc (0 : ℝ) 1 := by
  constructor
  · exact sum_nonneg fun j _ => mul_nonneg (nonneg hp u j) (by unfold bit; split <;> simp)
  · rw [← normalized hp u]
    refine sum_le_sum fun j _ => mul_le_of_le_one_right (nonneg hp u j) ?_
    unfold bit
    split <;> simp

theorem symmetric (u v : I) : separation s p u v = separation s p v u := by
  have eq : separation s p u v - ∑ j, mass s p u j =
      separation s p v u - ∑ j, mass s p v j := by
    unfold separation average
    rw [← sum_sub_distrib, ← sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    by_cases hu : u ∈ s j <;> by_cases hv : v ∈ s j <;> simp [mass, bit, hu, hv]
  rw [normalized hp, normalized hp] at eq
  linarith only [eq]

theorem triangle (u v w : I) : separation s p u w ≤ separation s p u v + separation s p v w := by
  unfold separation average
  rw [← sum_add_distrib]
  refine sum_le_sum fun j _ => ?_
  by_cases hu : u ∈ s j <;> by_cases hv : v ∈ s j <;> by_cases hw : w ∈ s j <;>
    simp [mass, bit, hu, hv, hw, hp.1 j]

theorem mccormick (u v w : I) :
    0 ≤ product s p u v w ∧ product s p u v w ≤ separation s p u v ∧
    product s p u v w ≤ separation s p u w ∧
    separation s p u v + separation s p u w - 1 ≤ product s p u v w := by
  refine ⟨sum_nonneg (fun j _ => ?_), monotone_avg (nonneg hp u) (fun j => ?_),
    monotone_avg (nonneg hp u) (fun j => ?_), ?_⟩
  · by_cases hv : v ∈ s j <;> by_cases hw : w ∈ s j <;>
      simp [bit, hv, hw, nonneg hp u j]
  · by_cases hv : v ∈ s j <;> by_cases hw : w ∈ s j <;> simp [bit, hv, hw]
  · by_cases hv : v ∈ s j <;> by_cases hw : w ∈ s j <;> simp [bit, hv, hw]
  · unfold separation product average
    rw [← normalized hp u, ← sum_add_distrib, ← sum_sub_distrib]
    refine sum_le_sum fun j _ => ?_
    by_cases hv : v ∈ s j <;> by_cases hw : w ∈ s j <;>
      simp [bit, hv, hw]
    linarith only [nonneg hp u j]

omit hp in
/-- Sum the average private objective at each centre. The result is
the master objective for the column costs obtained by summing over
their centres, including the half costs for the separated pairs. -/
theorem average_cost [Fintype I] (z : I → J → ℝ) :
    (∑ u, average (mass s p u) (z u)) = ∑ j, p j * ∑ u ∈ s j, z u j := by
  unfold average mass
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  simp [ite_mul, mul_sum]

theorem linear_cost [Fintype I] (c : I → I → ℝ) :
    (∑ u, ∑ v, c u v / 2 * separation s p u v) =
      ∑ j, p j * ∑ u ∈ s j, ∑ v, c u v / 2 * bit s v j := by
  rw [← average_cost (s := s) (p := p) (fun u j => ∑ v, c u v / 2 * bit s v j)]
  refine sum_congr rfl fun u _ => ?_
  simpa only [separation, zero_add] using
    affine_average _ (normalized hp u) (bit s) (fun v => c u v / 2) 0

end Pair
end Minlp.PartitionPatterns
