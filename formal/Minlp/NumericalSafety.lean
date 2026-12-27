module

public import Minlp.EnergyCoverMargins
public import Minlp.PartitionPatternsSafety
public import Mathlib.Algebra.GCDMonoid.Finset
public import Mathlib.RingTheory.Int.Basic

@[expose] public section

/-!
# Row allowances, integer rounding and multiplier certificates

See `report/chapters/numerical-safety.tex`. The arithmetic is real.
The solver must supply valid effective thresholds and evaluation errors.
-/

noncomputable section
namespace Minlp.NumericalSafety

open Finset

variable {I : Type*}

/-- Maximum absolute contribution, including the convention for an empty row. -/
def largestTerm (s : Finset I) (J x : I → ℝ) : ℝ :=
  if hs : s.Nonempty then s.sup' hs (fun j => |J j * x j|) else 0

/-- The nominal matrix threshold adds the absolute term after bounding the relative part. -/
theorem matrix_terms (s : Finset I) (J x : I → ℝ) (width : s.card ≤ 1000) :
    0.000000001 * (∑ j ∈ s, |J j * x j|) ≤ 0.000001 * largestTerm s J x ∧
    0.000001 + 0.000000001 * (∑ j ∈ s, |J j * x j|) ≤
      0.000001 + 0.000001 * largestTerm s J x := by
  suffices h : 0.000000001 * (∑ j ∈ s, |J j * x j|) ≤ 0.000001 * largestTerm s J x from
    ⟨h, add_le_add le_rfl h⟩
  rcases s.eq_empty_or_nonempty with rfl | hs
  · simp [largestTerm]
  have term : ∀ j ∈ s, |J j * x j| ≤ largestTerm s J x := by
    intro j hj
    rw [largestTerm, dite_eq_left hs]
    exact le_sup' (fun i => |J i * x i|) hj
  obtain ⟨j,hj⟩ := hs
  have nonneg := (abs_nonneg _).trans (term j hj)
  have bound := sum_le_card_nsmul s _ _ term
  rw [nsmul_eq_mul] at bound
  have count : (s.card : ℝ) ≤ 1000 := by exact_mod_cast width
  linarith only [bound.trans (mul_le_mul_of_nonneg_right count nonneg)]

/-- A bound on evaluation error transfers the absolute check to the exact row. -/
theorem absolute_allowance {g computed b τ η : ℝ} (error : |computed - g| ≤ η)
    (check : computed - b ≤ τ) : g ≤ b + τ + η := by
  linarith only [(abs_le.mp error).1, check]

/-- The side alone sets the scale in the allowance for the exact row. -/
theorem relative_allowance {g computed b τ η : ℝ} (error : |computed - g| ≤ η)
    (nonneg : 0 ≤ τ) (small : τ < 1)
    (check : (computed - b) / max (max 1 |b|) |computed| ≤ τ) :
    g ≤ b + τ * max 1 |b| / (1 - τ) + η := by
  apply absolute_allowance error
  apply PatternSafety.relative_upper nonneg small
  exact (div_le_iff₀ (by positivity)).mp check

section Rounding

variable {s : Finset I} {a y ι : I → ℝ} {z : I → ℤ} {b ε δ : ℝ}

/-- At integral points the residual is a multiple of the gcd of the coefficients and side. -/
theorem gcd_lattice (s : Finset I) (a : I → ℤ) (b : ℤ)
    (nonzero : (∃ j ∈ s, a j ≠ 0) ∨ b ≠ 0) :
    let d := Int.gcd (s.gcd a) b
    0 < (d : ℝ) ∧ ∀ z : I → ℤ, ∃ k : ℤ,
      (∑ j ∈ s, (a j : ℝ) * z j) - b = (d : ℝ) * k := by
  intro d
  have pos : 0 < d := Int.gcd_pos_iff.mpr (nonzero.imp_left gcd_ne_zero_iff.mpr)
  refine ⟨by exact_mod_cast pos, fun z => EnergyCover.balance_lattice s z ?_ ?_⟩
  · intro j hj
    obtain ⟨k,hk⟩ := (Int.gcd_dvd_left (s.gcd a) b).trans (gcd_dvd hj)
    exact ⟨k, by exact_mod_cast hk⟩
  · obtain ⟨k,hk⟩ := Int.gcd_dvd_right (s.gcd a) b
    exact ⟨k, by exact_mod_cast hk⟩

/-- The lattice condition need only hold at the proposed rounded point. -/
theorem rounding (pos : 0 < δ)
    (lattice : ∃ k : ℤ, (∑ j ∈ s, a j * z j) - b = δ * k)
    (accepted : (∑ j ∈ s, a j * y j) ≤ b + ε)
    (near : ∀ j ∈ s, |y j - z j| ≤ ι j)
    (margin : 0 < δ - ε - ∑ j ∈ s, |a j| * ι j) :
    (∑ j ∈ s, a j * z j) ≤ b := by
  have moved : (∑ j ∈ s, a j * z j) - (∑ j ∈ s, a j * y j) ≤
      ∑ j ∈ s, |a j| * ι j := by
    rw [← sum_sub_distrib]
    refine sum_le_sum fun j hj => (le_abs_self _).trans ?_
    rw [← mul_sub, abs_mul, abs_sub_comm]
    exact mul_le_mul_of_nonneg_left (near j hj) (abs_nonneg _)
  obtain ⟨k,hk⟩ := lattice
  apply sub_nonpos.mp
  rw [hk]
  rcases le_or_gt k 0 with h | h
  · exact mul_nonpos_of_nonneg_of_nonpos pos.le (by exact_mod_cast h)
  have one : (1 : ℝ) ≤ k := by exact_mod_cast Int.add_one_le_of_lt h
  linarith only [moved, accepted, margin, hk, le_mul_of_one_le_right pos.le one]

/-- Unequal allowances on the two sides of an equality are permitted. -/
theorem rounding_equality {lo hi : ℝ} (pos : 0 < δ)
    (lattice : ∃ k : ℤ, (∑ j ∈ s, a j * z j) - b = δ * k)
    (accepted : b - lo ≤ (∑ j ∈ s, a j * y j) ∧ (∑ j ∈ s, a j * y j) ≤ b + hi)
    (near : ∀ j ∈ s, |y j - z j| ≤ ι j)
    (lower : 0 < δ - lo - ∑ j ∈ s, |a j| * ι j)
    (upper : 0 < δ - hi - ∑ j ∈ s, |a j| * ι j) :
    (∑ j ∈ s, a j * z j) = b := by
  refine le_antisymm (rounding pos lattice accepted.2 near upper) ?_
  obtain ⟨k,hk⟩ := lattice
  have lat : ∃ m : ℤ, (∑ j ∈ s, -a j * z j) - -b = δ * m := by
    refine ⟨-k, ?_⟩
    rw [Int.cast_neg, mul_neg, ← hk]
    simp only [neg_mul, sum_neg_distrib, neg_sub_neg, neg_sub]
  have low : (∑ j ∈ s, -a j * y j) ≤ -b + lo := by
    simp only [neg_mul, sum_neg_distrib]
    linarith only [accepted.1]
  simpa only [neg_mul, sum_neg_distrib, neg_le_neg_iff] using
    rounding (a := fun j => -a j) pos lat low near (by simpa only [abs_neg] using lower)

/-- Nonnegative integer coordinates suffice for the assignment example. -/
theorem rounded_assignment {lo hi : ℝ} (nonneg : ∀ j ∈ s, 0 ≤ z j)
    (accepted : 1 - lo ≤ (∑ j ∈ s, y j) ∧ (∑ j ∈ s, y j) ≤ 1 + hi)
    (near : ∀ j ∈ s, |y j - z j| ≤ ι j)
    (lower : 0 < 1 - lo - ∑ j ∈ s, ι j) (upper : 0 < 1 - hi - ∑ j ∈ s, ι j) :
    ∃ j ∈ s, z j = 1 ∧ ∀ k ∈ s, k ≠ j → z k = 0 := by
  classical
  have total : (∑ j ∈ s, (z j : ℝ)) = 1 := by
    simpa only [one_mul] using
      rounding_equality (a := fun _ => 1) (b := 1) (lo := lo) (hi := hi) zero_lt_one
        ⟨(∑ j ∈ s, z j) - 1, by simp⟩ (by simpa using accepted) near
        (by simpa using lower) (by simpa using upper)
  have sum_one : (∑ j ∈ s, z j) = 1 := by exact_mod_cast total
  obtain ⟨j,hj,hz⟩ := exists_ne_zero_of_sum_ne_zero (sum_one.trans_ne one_ne_zero)
  have top := (single_le_sum nonneg hj).trans_eq sum_one
  have chosen : z j = 1 := top.antisymm (Int.add_one_le_of_lt (lt_of_le_of_ne
    (nonneg j hj) (Ne.symm hz)))
  refine ⟨j,hj,chosen,fun k hk hkj => ?_⟩
  have rest : (∑ i ∈ s.erase j, z i) = 0 := by
    rw [← sum_erase_add _ _ hj, chosen] at sum_one
    exact add_right_cancel (sum_one.trans (zero_add _).symm)
  exact (sum_eq_zero_iff_of_nonneg (fun i hi => nonneg i (mem_of_mem_erase hi))).mp
    rest k (mem_erase.mpr ⟨hkj,hk⟩)

end Rounding

section Multipliers

variable {X : Type*} {A B : Set X} {s : Finset I} {g : I → X → ℝ} {b μ ε : I → ℝ}

/-- A one-sided allowance requires a nonnegative multiplier.
An absolute residual bound permits either sign. -/
def RowAllowances (s : Finset I) (A : Set X) (g : I → X → ℝ) (b μ ε : I → ℝ) : Prop :=
  ∀ r ∈ s, (0 ≤ μ r ∧ ∀ x ∈ A, g r x ≤ b r + ε r) ∨
    (∀ x ∈ A, |g r x - b r| ≤ ε r)

theorem multiplier_sum (rows : RowAllowances s A g b μ ε) {x : X} (hx : x ∈ A) :
    (∑ r ∈ s, μ r * (g r x - b r)) ≤ ∑ r ∈ s, |μ r| * ε r := by
  refine sum_le_sum fun r hr => ?_
  rcases rows r hr with ⟨sign,upper⟩ | both
  · rw [abs_of_nonneg sign]
    exact mul_le_mul_of_nonneg_left (by linarith only [upper x hx]) sign
  · refine (le_abs_self _).trans ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (both x hx) (abs_nonneg _)

/-- The certificate may cover any set containing the accepted points. -/
theorem paid_bound {f : X → ℝ} {L : ℝ} (rows : RowAllowances s A g b μ ε)
    (covered : A ⊆ B)
    (bound : ∀ x ∈ B, L ≤ f x + ∑ r ∈ s, μ r * (g r x - b r)) :
    ∀ x ∈ A, L - (∑ r ∈ s, |μ r| * ε r) ≤ f x := by
  intro x hx
  exact sub_le_iff_le_add.mpr ((bound x (covered hx)).trans
    (add_le_add le_rfl (multiplier_sum rows hx)))

/-- A strictly positive paid bound for the zero objective excludes acceptance. -/
theorem infeasible {C : ℝ} (rows : RowAllowances s A g b μ ε) (covered : A ⊆ B)
    (bound : ∀ x ∈ B, C ≤ ∑ r ∈ s, μ r * (g r x - b r))
    (margin : 0 < C - ∑ r ∈ s, |μ r| * ε r) : ¬ A.Nonempty := by
  rintro ⟨x,hx⟩
  exact margin.not_ge (paid_bound (f := fun _ => 0) rows covered (by simpa using bound) x hx)

end Multipliers

end Minlp.NumericalSafety
