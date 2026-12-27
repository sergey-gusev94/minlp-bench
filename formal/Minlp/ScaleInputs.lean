module

public import Minlp.ScaleDefs
public import Mathlib.Analysis.Polynomial.Basic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Independent box scales

Use logarithms that are distinct positive-degree monomials up to sign.
A nontrivial rational combination gives a polynomial that escapes every
bounded interval. The distinguished argument may be constant or the
complement of any other coordinate, so its logarithm stays bounded.
-/

noncomputable section
namespace Minlp.Scale
open Filter Polynomial

variable {k : ℕ}

private def decay (i : Fin k) : Seq := fun n => Real.exp (-((n:ℝ)+1)^(i.val+1))

private theorem decay_bounds (i : Fin k) (n : ℕ) :
    decay i n ∈ Set.Ioc (0:ℝ) (1/2) := by
  refine ⟨Real.exp_pos _, ?_⟩
  have hp : 1 ≤ ((n:ℝ)+1)^(i.val+1) := one_le_pow₀ (by simp)
  unfold decay
  rw [Real.exp_neg, one_div, inv_le_inv₀ (Real.exp_pos _) (by norm_num)]
  exact le_trans (by linarith only [hp]) (Real.add_one_le_exp _)

private theorem decay_independent (b : Fin k) :
    LinearIndependent ℚ (fun i : {i : Fin k // i ≠ b} => wt (decay i.val)) := by
  rw [Fintype.linearIndependent_iff]
  intro a ha i
  by_contra hi
  let p : ℝ[X] := ∑ j, C (a j : ℝ) * X ^ (j.val.val + 1)
  have hcoef : p.coeff (i.val.val+1) ≠ 0 := by
    unfold p
    rw [finsetSum_coeff, Finset.sum_eq_single i]
    · simpa only [coeff_C_mul_X_pow, ite_true] using Rat.cast_ne_zero (α := ℝ) |>.mpr hi
    · intro j _ hji
      rw [coeff_C_mul_X_pow, ite_eq_right]
      exact fun h => hji (Subtype.ext (Fin.ext (Nat.succ.inj h.symm)))
    · simp
  have hdeg : 0 < p.degree :=
    lt_of_lt_of_le (by exact_mod_cast Nat.succ_pos i.val.val) (le_degree_of_ne_zero hcoef)
  have hlim : Tendsto (fun n : ℕ => (n:ℝ)+1) U atTop :=
    (tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop).mono_left
      Nat.hyperfilter_le_atTop
  let f (j : {j : Fin k // j ≠ b}) : Seq := fun n => Real.log |decay j.val n|
  have hf : bounded.mkQ (∑ j, a j • f j) = 0 := by
    rw [map_sum]
    simp only [map_smul]
    exact ha
  obtain ⟨c,hc⟩ := (Submodule.Quotient.mk_eq_zero bounded).mp hf
  obtain ⟨n, hn, hn'⟩ := (hc.and
    (((p.abs_tendsto_atTop hdeg).comp hlim).eventually_gt_atTop c)).exists
  have he : (∑ j, a j • f j) n = -p.eval ((n:ℝ)+1) := by
    simp only [Finset.sum_apply, Pi.smul_apply, Rat.smul_def, f, decay,
      abs_of_pos (Real.exp_pos _), Real.log_exp, p, eval_finsetSum, eval_mul, eval_C,
      eval_pow, eval_X, mul_neg, Finset.sum_neg_distrib]
  rw [he, abs_neg] at hn
  exact (not_lt_of_ge hn) hn'

private theorem assemble (b : Fin k) (y : Seq) (hy : ∀ n, y n ∈ Set.Icc (1/2:ℝ) 1) :
    let x : Fin k → Seq := fun i => if i = b then y else decay i
    Scales b x ∧ ∀ i n, x i n ∈ Set.Ioc (0:ℝ) 1 := by
  intro x
  have h : ∀ i n, x i n ∈ Set.Ioc (0:ℝ) 1 := by
    intro i n
    unfold x
    split
    · exact ⟨lt_of_lt_of_le (by norm_num) (hy n).1, (hy n).2⟩
    · exact ⟨(decay_bounds i n).1, (decay_bounds i n).2.trans (by norm_num)⟩
  refine ⟨⟨fun i => Eventually.of_forall fun n => (h i n).1, ?_, ?_⟩, h⟩
  · simp only [x, ite_true, wt]
    rw [Submodule.Quotient.mk_eq_zero]
    refine ⟨-Real.log (1/2), Eventually.of_forall fun n => ?_⟩
    have hp := lt_of_lt_of_le (by norm_num : (0:ℝ) < 1/2) (hy n).1
    change |Real.log (abs (y n))| ≤ -Real.log (1/2)
    rw [abs_of_pos hp, abs_of_nonpos (Real.log_nonpos hp.le (hy n).2)]
    exact neg_le_neg (Real.log_le_log (by norm_num) (hy n).1)
  · have hx : ∀ i : {i : Fin k // i ≠ b}, x i.val = decay i.val :=
      fun i => ite_eq_right i.property
    simpa only [hx] using decay_independent b

/-- The fan's distinguished argument is fixed at one. -/
theorem one_scales (b : Fin k) :
    ∃ x : Fin k → Seq, Scales b x ∧ x b = 1 ∧ ∀ i n, x i n ∈ Set.Ioc (0:ℝ) 1 := by
  obtain ⟨sc, h⟩ := assemble b 1 (fun _ => by norm_num)
  exact ⟨_, sc, by simp, h⟩

/-- The two hub arguments of the star sum to one at every sample. -/
theorem split_scales (b s : Fin k) (hs : s ≠ b) :
    ∃ x : Fin k → Seq, Scales b x ∧ x b = 1 - x s ∧ ∀ i n, x i n ∈ Set.Ioc (0:ℝ) 1 := by
  have hl (n : ℕ) : (1 - decay s) n ∈ Set.Icc (1/2:ℝ) 1 := by
    obtain ⟨a, c⟩ := decay_bounds s n
    change (1:ℝ)/2 ≤ 1 - decay s n ∧ 1 - decay s n ≤ 1
    constructor <;> linarith
  obtain ⟨sc,h⟩ := assemble b (1-decay s) hl
  exact ⟨_, sc, by simp [hs], h⟩

end Minlp.Scale
