module

public import Minlp.LinkingPerturb
public import Minlp.LinkingBasis
public import Minlp.LinkingDual

@[expose] public section

/-!
# Exact fixed-scalar enumeration for the common-factor linking oracle

All nonsingular bases at the given scalar use the same sufficiently
small perturbation. This supplies a basis covering an optimal solution
even with degeneracy or coincident bounds. Soundness needs only the
constant coefficients and holds for every feasible enumerated point.
-/

noncomputable section
namespace Minlp.LinkingOracle

open Polynomial Set Filter Topology
open scoped Classical

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]
    (M : I → J → ℝ[X]) (c : J → ℝ[X]) (x : ℝ)

private theorem scaled (σ : I ↪ J) (ε : ℝ) (p : I → ℝ)
    (hb : ∀ a, (c (σ a)).eval x + ε ^ perturbIndex (σ a) -
      ∑ i, p i * (M i (σ a)).eval x = 0) (j : J) :
    (∑ t ∈ Finset.range (Fintype.card J + 1), signs M c σ x j t * ε^t) =
      (basisMat M σ).det.eval x ^ 2 *
        ((c j).eval x + ε ^ perturbIndex j - ∑ i, p i * (M i j).eval x) := by
  rw [sq, mul_assoc, red_eq M c σ x ε p hb, Finset.mul_sum]
  simp only [signs, mul_assoc]

/-- The same perturbation works for all nonsingular bases at the fixed
scalar and for every dual price vector solving the basic equations. -/
theorem simultaneous :
    ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ (σ : I ↪ J) (j : J),
      (basisMat M σ).det.eval x ≠ 0 → j ∉ range σ →
      ∀ p : I → ℝ, (∀ a, (c (σ a)).eval x + ε ^ perturbIndex (σ a) -
        ∑ i, p i * (M i (σ a)).eval x = 0) →
      let r := (c j).eval x + ε ^ perturbIndex j - ∑ i, p i * (M i j).eval x
      (0 < r ↔ chooseLower M c σ x j) ∧ (r < 0 ↔ ¬chooseLower M c σ x j) := by
  apply eventually_all.mpr
  intro σ
  apply eventually_all.mpr
  intro j
  by_cases eligible : (basisMat M σ).det.eval x ≠ 0 ∧ j ∉ range σ
  · have hd := sq_pos_of_ne_zero eligible.1
    have hn : signs M c σ x j (perturbIndex j) ≠ 0 := by
      rw [signs, redCoeff_j M c σ j eligible.2, ← sq]
      exact hd.ne'
    filter_upwards [eventually_firstPositive ⟨_, perturbIndex_le j, hn⟩] with ε hs
    intro _ _ p hb
    dsimp only at hs
    rw [scaled M c x σ ε p hb j, mul_pos_iff_of_pos_left hd] at hs
    simpa only [chooseLower, ← neg_pos, ← mul_neg, mul_pos_iff_of_pos_left hd] using hs
  · exact Eventually.of_forall fun _ hn hj => (eligible ⟨hn, hj⟩).elim

/-- Every feasible conditional system of full row rank has a basis whose
lexicographically selected nonbasic bounds admit a feasible point. -/
theorem lex_complete (b : I → ℝ) (l u : J → ℝ)
    (rank : ∀ d : I → ℝ, (∀ j, ∑ i, d i * (M i j).eval x = 0) → d = 0)
    (feas : ∃ z, feasible M x b l u z) :
    ∃ (σ : I ↪ J) (z : J → ℝ), (basisMat M σ).det.eval x ≠ 0 ∧
      feasible M x b l u z ∧ ∀ j, j ∉ range σ →
        z j = if chooseLower M c σ x j then l j else u j := by
  obtain ⟨ε, hs⟩ := (simultaneous M c x).exists
  let A := Matrix.of fun i j => (M i j).eval x
  let d := fun j => (c j).eval x + ε ^ perturbIndex j
  obtain ⟨z, p, rows, box, lo, hi, full⟩ := fixed_complete A b d l u rank feas
  obtain ⟨σ, hn, hb⟩ := extract_basis A d p full
  have hd : (basisMat M σ).det.eval x ≠ 0 := by rw [eval_basis_det]; exact hn
  refine ⟨σ, z, hd, ⟨rows, box⟩, ?_⟩
  intro j hj
  have hsign := hs σ j hd hj p hb
  split
  · next h => exact lo j (hsign.1.mpr h)
  · next h => exact hi j (hsign.2.mpr h)

/-- The lexicographic tie-breaker leaves every nonzero original reduced
cost sign unchanged. A feasible candidate therefore minimizes the
original objective at the fixed scalar. -/
theorem lex_optimal (b : I → ℝ) (l u : J → ℝ) (σ : I ↪ J) (z y : J → ℝ)
    (hn : (basisMat M σ).det.eval x ≠ 0) (hz : feasible M x b l u z)
    (hsel : ∀ j, j ∉ range σ → z j = if chooseLower M c σ x j then l j else u j)
    (hy : feasible M x b l u y) :
    ∑ j, (c j).eval x * z j ≤ ∑ j, (c j).eval x * y j := by
  obtain ⟨p, hp⟩ := basis_dual (fun i j => (M i j).eval x) (fun j => (c j).eval x) σ
    (by rwa [← eval_basis_det])
  have hb (a : I) : (c (σ a)).eval x + (0 : ℝ) ^ perturbIndex (σ a) -
      ∑ i, p i * (M i (σ a)).eval x = 0 := by
    rw [zero_pow (perturbIndex_pos _).ne', add_zero]
    exact hp a
  let r (j : J) := (c j).eval x - ∑ i, p i * (M i j).eval x
  have nonbasic (j : J) (hr : r j ≠ 0) : j ∉ range σ := by
    rintro ⟨a, rfl⟩
    exact hr (hp a)
  have sign (j : J) (hr : r j ≠ 0) : chooseLower M c σ x j ↔ 0 < r j := by
    have he : signs M c σ x j 0 = (basisMat M σ).det.eval x ^ 2 * r j := by
      have hs := scaled M c x σ 0 p hb j
      rw [Finset.sum_eq_single_of_mem 0 (Finset.mem_range.mpr (Nat.succ_pos _)),
        pow_zero, mul_one, zero_pow (perturbIndex_pos _).ne', add_zero] at hs
      · exact hs
      · intro t _ ht
        rw [zero_pow ht, mul_zero]
    have hd := sq_pos_of_ne_zero hn
    have h0 : signs M c σ x j 0 ≠ 0 := he.symm ▸ mul_ne_zero hd.ne' hr
    unfold chooseLower
    rw [firstPositive_iff (Nat.zero_le _) h0 (by simp), he, mul_pos_iff_of_pos_left hd]
  refine fixed_optimal (fun i j => (M i j).eval x) p (fun j => (c j).eval x) l u z y
    (fun i => (hy.1 i).trans (hz.1 i).symm) hy.2 ?_ ?_
  · intro j hj
    rw [hsel j (nonbasic j hj.ne'), ite_eq_left ((sign j hj.ne').mpr hj)]
  · intro j hj
    rw [hsel j (nonbasic j hj.ne), ite_eq_right (mt (sign j hj.ne).mp hj.not_gt)]

end Minlp.LinkingOracle
