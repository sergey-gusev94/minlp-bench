module

public import Minlp.TransportFloorPath
public import Minlp.ColumnArea
public import Minlp.OneHotRLT

@[expose] public section

/-!
# Assignment bounds under feasibility tolerances

The guard for an integer premise row and the two publication rules for
`onehot-transport-floor`. Native objective and row evaluation errors are
inputs. The carrier rule needs no a priori upper bound on the carrier.
-/

noncomputable section
namespace Minlp.TransportFloor
open Finset

variable {A : Type*} [Fintype A]

/-- Test one oriented side of an integer row. An equality uses both sides. -/
theorem round_row (a : A → ℤ) (x : A → ℤ) (y : A → ℝ) (b : ℤ) {δ τ η act : ℝ}
    (near : ∀ i, |y i - x i| ≤ δ) (check : act ≤ b + τ)
    (eval : |(∑ i, (a i : ℝ) * y i) - act| ≤ η)
    (test : τ + η + δ * (∑ i, |(a i : ℝ)|) < 1) :
    ∑ i, a i * x i ≤ b := by
  have h := ColumnArea.affine_rounding 0 (fun i => (a i : ℝ)) near
  simp only [zero_add] at h
  have bound : ((∑ i, a i * x i : ℤ) : ℝ) < ((b+1 : ℤ) : ℝ) := by
    push_cast
    linarith only [check, (abs_le.mp h).1, (abs_le.mp eval).2, test]
  exact Int.le_of_lt_add_one (Int.cast_lt.mp bound)

namespace Costs

def poly (F : Costs A) (x : A → ℝ) : ℝ :=
  F.c + (∑ i, F.e i * x i) + (∑ i, ∑ j, F.q i j * (x i * x j)) / 2

def allowance (F : Costs A) (δ : ℝ) : ℝ :=
  δ * (∑ i, |F.e i|) + (2 * δ + δ ^ 2) * (∑ i, ∑ j, |F.q i j|) / 2

variable (F : Costs A) [DecidableEq A]

def bit (S : Finset A) (i : A) : ℝ := if i ∈ S then 1 else 0

theorem at_bits (S : Finset A) : F.poly (bit S) = F.value S := by
  have on (f : A → ℝ) : ∑ i, f i * bit S i = ∑ i ∈ S, f i := by
    simp only [bit, mul_ite, mul_one, mul_zero, ← sum_filter]
    simp
  have pair (i : A) :
      ∑ j, F.q i j * (bit S i * bit S j) = F.cross S i * bit S i := by
    rw [cross, ← on (F.q i), sum_mul]
    exact sum_congr rfl fun j _ => by ring
  simp only [poly, pair, on, value]

theorem near_bits (S : Finset A) (y : A → ℝ) {δ : ℝ}
    (near : ∀ i, |y i - bit S i| ≤ δ) :
    F.value S - F.poly y ≤ F.allowance δ := by
  have bit_le (i : A) : |bit S i| ≤ 1 := by unfold bit; split <;> norm_num
  have prod (i j : A) : |y i * y j - bit S i * bit S j| ≤ 2*δ + δ^2 := by
    have hy : |y j| ≤ 1+δ := by
      have h : |y j| ≤ |y j - bit S j| + |bit S j| := by simpa using abs_sub_le (y j) (bit S j) 0
      linarith only [h,near j,bit_le j]
    have h := OneHotRLT.product_error (show |y i * y j - y i * y j| ≤ 0 by simp)
      (near i) (near j) (bit_le i) hy
    linarith only [h]
  have err : (∑ i, ∑ j, F.q i j * (bit S i * bit S j)) -
      (∑ i, ∑ j, F.q i j * (y i * y j)) ≤
      (2*δ + δ^2) * (∑ i, ∑ j, |F.q i j|) := by
    simp only [← sum_sub_distrib, mul_sum]
    refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    rw [← mul_sub]
    apply (le_abs_self _).trans
    rw [abs_mul, abs_sub_comm, mul_comm (2*δ + δ^2)]
    exact mul_le_mul_of_nonneg_left (prod i j) (abs_nonneg _)
  have lin := ColumnArea.affine_rounding F.c F.e near
  rw [← F.at_bits]
  unfold poly allowance
  linarith only [err, (abs_le.mp lin).1]

/-- A certified objective evaluation radius E is added after rounding
the exact bound up to the integer lattice. -/
theorem published (S : Finset A) (y : A → ℝ) {δ L E result : ℝ} {z : ℤ}
    (near : ∀ i, |y i - bit S i| ≤ δ) (exact_bound : L ≤ F.value S)
    (integer : F.value S = z) (eval : F.poly y - E ≤ result) :
    (⌈L⌉ : ℝ) - (F.allowance δ + E) ≤ result := by
  have h : (⌈L⌉ : ℝ) ≤ z := Int.cast_le.mpr (Int.ceil_le.mpr (exact_bound.trans_eq integer))
  linarith only [h, F.near_bits S y near, eval, integer]

end Costs

/-- Absorb the relative error of an unbounded epigraph variable. The
same formula works for negative lower bounds. -/
theorem carrier {n z M g : ℝ} (hg : 0 ≤ g) (small : g < 1) (hm : 0 ≤ M)
    (check : n - g * (M + |z|) ≤ z) :
    n - g * (M + |n|) / (1 - g) ≤ z := by
  rw [sub_le_comm, le_div_iff₀ (sub_pos.mpr small)]
  rcases le_total n z with h | h
  · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h) (sub_nonneg.mpr small.le)).trans
      (mul_nonneg hg (add_nonneg hm (abs_nonneg _)))
  have hz : |z| ≤ |n| + (n-z) := by
    have p : |z| ≤ |z-n| + |n| := by simpa using abs_sub_le z n 0
    rw [abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr h),add_comm] at p
    exact p
  linarith only [check,mul_le_mul_of_nonneg_left hz hg]

/-- For the unbounded carrier the evaluation allowance depends on the
carrier itself. Subtract the feasibility tolerance before solving that
inequality. -/
theorem carrier_published [DecidableEq A] (F : Costs A) (S : Finset A) (y : A → ℝ)
    {δ L ε g M z : ℝ} {k : ℤ} (near : ∀ i, |y i - Costs.bit S i| ≤ δ)
    (exact_bound : L ≤ F.value S) (integer : F.value S = k)
    (hg : 0 ≤ g) (small : g < 1) (hm : 0 ≤ M) (eval : F.poly y - ε - g * (M + |z|) ≤ z) :
    let n := (⌈L⌉ : ℝ) - F.allowance δ - ε
    n - g * (M + |n|) / (1 - g) ≤ z := by
  apply carrier hg small hm
  have h := F.published S y near exact_bound integer (show F.poly y - ε ≤ F.poly y - ε from le_rfl)
  linarith only [h,eval]

end Minlp.TransportFloor
