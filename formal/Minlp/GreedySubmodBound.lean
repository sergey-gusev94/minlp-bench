module

public import Minlp.GreedySubmod
public import Minlp.HubCertificateQP

@[expose] public section

/-!
# Bounding the two-hub epigraph by the input coefficients

The same rational bound applies to every indicator vector, including
those with zero-width coordinates, and to all four branches.
-/

namespace Minlp.TwoHub.Data

open Finset Sum
open scoped Classical

variable {ι : Type*} [Fintype ι] (D : Data ι) (δ : Bool × Bool)

def objectiveBound : ℚ :=
  (∑ i, ∑ j, |D.Q i j| * D.u i * D.u j) +
    (∑ i, 2 * |D.b i| * D.u i) + ∑ i, |D.c i|

private theorem charge_bound (a : ι → Bool) :
    |D.charge δ a| ≤ ∑ i, |D.c i| := by
  have h (p : Bool) (c : ℚ) : |if p then c else 0| ≤ |c| := by
    cases p <;> simp
  rw [Fintype.sum_sum_type, Fintype.sum_bool, add_comm |D.c (inl true)|]
  unfold charge
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · exact (abs_add_le _ _).trans (add_le_add (h _ _) (h _ _))
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun _ _ => h _ _)

omit [Fintype ι] in
private theorem limit_le (a : ι → Bool) : D.limit δ a ≤ D.u := by
  rintro (b|i)
  · cases b <;> simp only [limit] <;> split
    all_goals first | exact le_rfl | exact D.nonneg _
  simp only [limit]
  split
  · exact le_rfl
  exact D.nonneg _

theorem objective_bound (a : ι → Bool) {y : (Bool ⊕ ι) → ℝ}
    (hy : y ∈ Set.Icc 0 (fun i => (D.limit δ a i : ℝ))) :
    |(D.charge δ a : ℝ) + BoxRational.cost D.Q D.b y| ≤ (D.objectiveBound : ℝ) := by
  have hu (i) : |y i| ≤ (D.u i : ℝ) := by
    rw [abs_of_nonneg (show 0 ≤ y i from hy.1 i)]
    exact (hy.2 i).trans (Rat.cast_le.mpr (D.limit_le δ a i))
  rw [objectiveBound, Rat.cast_add, add_comm _ (BoxRational.cost _ _ _)]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · simp only [BoxRational.cost, mul_sub, sum_sub_distrib, Rat.cast_add,
      Rat.cast_sum, Rat.cast_mul, Rat.cast_abs, Rat.cast_ofNat]
    refine (abs_sub _ _).trans (add_le_add ?_ ?_)
    · simp only [mul_sum]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ =>
        (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_))
      rw [abs_mul, abs_mul, ← mul_assoc, mul_comm |y i|]
      exact mul_le_mul (mul_le_mul_of_nonneg_left (hu i) (abs_nonneg _)) (hu j)
        (abs_nonneg _) (mul_nonneg (abs_nonneg _) ((abs_nonneg _).trans (hu i)))
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2), mul_comm |y i|]
    exact mul_le_mul_of_nonneg_left (hu i) (by positivity)
  rw [← Rat.cast_abs]
  exact Rat.cast_le.mpr (D.charge_bound δ a)

theorem branch_bound (A : Set ι) : |D.branch δ A| ≤ (D.objectiveBound : ℝ) := by
  let a : ι → Bool := fun i => decide (i ∈ A)
  rw [← show {i | a i} = A by ext; simp [a]]
  let m := D.problem.activate δ
  obtain ⟨x,hx,e,_⟩ := m.attained D.width (D.fee δ) {i | a i}
  have opt := m.hub.optimum (m.d + m.P x) (m.e + m.Q x)
  have fe := (D.feasible_iff δ a x _ _).mpr ⟨hx,opt.hx,opt.hy⟩
  have h := D.objective_bound δ a fe
  rw [cost_eq] at h
  unfold branch
  rw [e, fee_active]
  exact h

open GreedySubmod

/-- Every point on the top face is feasible, so this also witnesses
tightness of both box bounds in each coordinate. -/
theorem top_face (sub : D.problem.Submodular) {ρ : ι → ℝ}
    (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) (σ : ι ≃ Fin (Fintype.card ι)) :
    plane (D.branch δ) σ ρ < (D.objectiveBound : ℝ) + 1 := by
  have h := upper _ σ (D.branch_submodular δ sub)
    (fun A => (abs_le.mp (D.branch_bound δ A)).2) hρ
  exact h.trans_lt (by linarith)

/-- Each greedy row supports the bounded polytope at the origin in the cube. -/
theorem greedy_face :
    D.branch δ ∅ < (D.objectiveBound : ℝ) + 1 ∧
    ∀ σ, plane (D.branch δ) σ 0 = D.branch δ ∅ :=
  ⟨(abs_le.mp (D.branch_bound δ ∅)).2.trans_lt (by linarith), plane_zero _⟩

theorem branch_lp_lower {v : ℝ} (hv : v ∈ lpValues (D.branch δ)) :
    -(D.objectiveBound : ℝ) ≤ v :=
  lp_lower _ (fun A => (abs_le.mp (D.branch_bound δ A)).1) hv

/-- The explicit cap leaves all branch optima unchanged. -/
theorem branch_lp (sub : D.problem.Submodular) (v : ℝ) :
    IsLeast (lpValues (D.branch δ) ∩ Set.Iic ((D.objectiveBound : ℝ) + 1)) v ↔
      IsLeast (Set.range (D.branch δ)) v := by
  rw [bounded_minimum _ (D.branch_submodular δ sub)
    (fun A => (abs_le.mp (D.branch_bound δ A)).2)]
  exact and_iff_left_of_imp fun opt =>
    (opt.2 (Set.mem_range_self ∅)).trans_lt (D.greedy_face δ).1

end Minlp.TwoHub.Data
