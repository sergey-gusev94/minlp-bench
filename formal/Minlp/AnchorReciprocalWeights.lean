module

public import Minlp.AnchorReciprocal

@[expose] public section

/-!
# Reciprocal separator weights

The harmonic strike in the tangent construction gives the same coefficients
as the closed interval formula in the continuous separator. For a consecutive
integer domain we also derive the discrete call formula and telescope each
run of strikes with a fixed source line. We use natural numbers to index the
positive integers and half-open intervals of strikes.
-/

namespace Minlp.AnchorEnvelope.Reciprocal
noncomputable section
open Finset

/-- Coefficients of a source line on the interval between two atoms. -/
theorem harmonic_weight {u v : ℝ} (hu : 0 < u) (hv : 0 < v) (U V : ℝ) :
    (1/u^2-1/v^2)*(U-V*(2*v*u/(v+u))) =
      U*(1/u^2-1/v^2)-2*V*(1/u-1/v) := by
  field_simp
  ring

/-- Second difference of the reciprocal at an integer strike. -/
def jump (k : ℕ) : ℝ := 1/((k : ℝ)-1)-2/(k : ℝ)+1/((k : ℝ)+1)

theorem jump_pos {k : ℕ} (hk : 1 < k) : 0 < jump k := by
  have hk' : (1 : ℝ) < k := by exact_mod_cast hk
  have hm := sub_pos.mpr hk'
  have hp : 0 < (k : ℝ) := by linarith
  unfold jump
  field_simp
  ring_nf
  norm_num

/-- All strikes of a run have the same source line. Its weighted sum needs
only the first strike and the first strike after the run. -/
theorem run_sum {L R : ℕ} (hl : 1 < L) (hlr : L ≤ R) (U V : ℝ) :
    (∑ k ∈ Ico L R, jump k*(U-V*(k : ℝ))) =
      U*(1/((L : ℝ)-1)-1/(L : ℝ)-1/((R : ℝ)-1)+1/(R : ℝ)) -
      V*(1/((L : ℝ)-1)+1/(L : ℝ)-1/((R : ℝ)-1)-1/(R : ℝ)) := by
  let f (k : ℕ) := V*(1/((k : ℝ)-1)+1/(k : ℝ)) - U*(1/((k : ℝ)-1)-1/(k : ℝ))
  have ht (k : ℕ) (hk : k ∈ Ico L R) : jump k*(U-V*(k : ℝ)) = f (k+1)-f k := by
    have hk' : (1 : ℝ) < k := by exact_mod_cast hl.trans_le (mem_Ico.mp hk).1
    have hm := sub_pos.mpr hk'
    have hp : 0 < (k : ℝ) := by linarith
    unfold f jump
    rw [Nat.cast_add,Nat.cast_one,add_sub_cancel_right]
    field_simp
    ring
  rw [sum_congr rfl ht,sum_Ico_sub f hlr]
  unfold f
  ring

private theorem interpolate {a b x : ℕ} (ha : 0 < a) (hx : a ≤ x) (hb : x ≤ b) :
    1/(x : ℝ) = 1/(a : ℝ)-((x : ℝ)-a)/((a : ℝ)*(a+1)) +
      ∑ k ∈ Ico (a+1) b, jump k*max ((x : ℝ)-k) 0 := by
  have htail : (∑ k ∈ Ico (a+1) x, jump k*max ((x : ℝ)-k) 0) =
      ∑ k ∈ Ico (a+1) b, jump k*max ((x : ℝ)-k) 0 := by
    refine sum_subset (Ico_subset_Ico le_rfl hb) ?_
    intro k hk h
    have hxk : x ≤ k := le_of_not_gt (fun he => h (mem_Ico.mpr ⟨(mem_Ico.mp hk).1,he⟩))
    rw [max_eq_right (sub_nonpos.mpr (Nat.cast_le.mpr hxk)),mul_zero]
  rw [← htail]
  rcases hx.eq_or_lt with rfl | h
  · simp
  have he (k : ℕ) (hk : k ∈ Ico (a+1) x) :
      jump k*max ((x : ℝ)-k) 0 = jump k*((x : ℝ)-1*(k : ℝ)) := by
    rw [max_eq_left (sub_nonneg.mpr (Nat.cast_le.mpr (mem_Ico.mp hk).2.le)), one_mul]
  rw [sum_congr rfl he, run_sum (by omega) h, Nat.cast_succ,add_sub_cancel_right]
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hx' : (1 : ℝ) < x := by exact_mod_cast (by omega : 1 < x)
  have hm := sub_pos.mpr hx'
  have hp : 0 < (x : ℝ) := by linarith
  field_simp
  ring

private theorem integer_expect {a b : ℕ} (ha : 0 < a) {ν : Law}
    (hv : ν.Valid a b) (ht : ν.total = 1) (hi : ν.Integral) :
    ν.expect (fun x => 1/x) =
      1/(a : ℝ)-(ν.mean-a)/((a : ℝ)*(a+1)) + ∑ k ∈ Ico (a+1) b, jump k*ν.call k := by
  have point (i : Fin ν.size) :
      ν.p i * (1/ν.x i) =
      ν.p i * (1/(a : ℝ)) - (ν.p i * ν.x i - ν.p i*a)/((a : ℝ)*(a+1)) +
        ∑ k ∈ Ico (a+1) b, jump k*(ν.p i * max (ν.x i-k) 0) := by
    obtain ⟨r,hr⟩ := hi i
    have hr' : (0 : ℝ) ≤ (r : ℝ) := by
      rw [← hr]
      exact (Nat.cast_nonneg _).trans (hv i).2.1
    have hx : (r.toNat : ℝ) = ν.x i := by
      rw [hr]
      exact_mod_cast Int.toNat_of_nonneg (show 0 ≤ r by exact_mod_cast hr')
    have hl : (a : ℝ) ≤ r.toNat := by rw [hx]; exact (hv i).2.1
    have hu : (r.toNat : ℝ) ≤ b := by rw [hx]; exact (hv i).2.2
    have ht' := interpolate ha (Nat.cast_le.mp hl) (Nat.cast_le.mp hu)
    rw [hx] at ht'
    rw [ht',mul_add,mul_sum]
    congr 1
    · ring
    · exact sum_congr rfl (fun k _ => by ring)
  unfold Law.expect Law.mean Law.call
  unfold Law.total at ht
  simp_rw [point, div_eq_mul_inv]
  rw [sum_add_distrib,sum_sub_distrib,← sum_mul,← sum_mul,sum_sub_distrib,← sum_mul,
    ht,sum_comm]
  simp only [one_mul,mul_sum]

/-- The expected reciprocal of the rounded continuous minimizing law is the
discrete lower bound evaluated on the original envelope's integer calls. -/
theorem rounded_reciprocal {n a b : ℕ} {m : ℝ} {q w : Fin n → ℝ}
    (ha : 0 < a) {μ : Law} (hf : μ.Fits a b m q w) :
    μ.rounded.expect (fun x => 1/x) =
      1/(a : ℝ)-(m-a)/((a : ℝ)*(a+1)) + ∑ k ∈ Ico (a+1) b, jump k*μ.call k := by
  have hv : μ.Fits (a : ℤ) (b : ℤ) m q w := by simpa using hf
  have hvr : μ.rounded.Fits a b m q w := by simpa using hv.rounded
  rw [integer_expect ha hvr.1 hvr.2.1 μ.rounded_integral,hvr.2.2.1]
  congr 1
  refine sum_congr rfl fun k _ => ?_
  have hk : μ.rounded.call k = μ.call k := by simpa using (Law.rounded_call hf.1).2 k
  rw [hk]

end
end Minlp.AnchorEnvelope.Reciprocal
