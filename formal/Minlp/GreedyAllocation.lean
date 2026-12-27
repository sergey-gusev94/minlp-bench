module

public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Greedy allocation for the ordered-grid count problem

The allocation step of Supplement A, "Ordered-grid assignment counts", uses the
classical marginal rule of Gross, Galil and Megiddo, and Federgruen and Groenevelt.
We prove the optimality test independently of a run, then show that every greedy
run satisfies it. Counts, group costs and ties are unrestricted except for the
monotonicity of each group's marginal costs and one total-count constraint.
-/

noncomputable section
open scoped Classical
namespace Minlp.GreedyAllocation

variable {G : Type*}

/-- One unit is assigned to the chosen group. -/
def increment (k : G → ℕ) (i : G) (g : G) : ℕ := k g + if g = i then 1 else 0

/-- Every minimizing group is an allowed choice, including all ties. -/
inductive Run (Δ : G → ℕ → ℝ) : ℕ → (G → ℕ) → Prop
  | zero : Run Δ 0 (fun _ => 0)
  | step {n k} (prev : Run Δ n k) (i : G)
      (least : ∀ j, Δ i (k i) ≤ Δ j (k j)) :
      Run Δ (n + 1) (increment k i)

/-- Every selected last increment is no more expensive than any next increment. -/
def Threshold (Δ : G → ℕ → ℝ) (k : G → ℕ) : Prop :=
  ∀ i j, 0 < k i → Δ i (k i - 1) ≤ Δ j (k j)

variable {Δ C : G → ℕ → ℝ} {n : ℕ} {k : G → ℕ}

theorem Run.threshold (run : Run Δ n k) (mono : ∀ i, Monotone (Δ i)) :
    Threshold Δ k := by
  induction run with
  | zero => intro i j hi; exact absurd hi (Nat.lt_irrefl 0)
  | @step n k prev i least ih =>
    intro g j hg
    calc
      Δ g (increment k i g - 1) ≤ Δ i (k i) := by
        by_cases h : g = i
        · subst g; simp [increment]
        · simp only [increment, ite_eq_right h, Nat.add_zero] at hg ⊢
          exact ih g i hg
      _ ≤ Δ j (k j) := least j
      _ ≤ Δ j (increment k i j) := mono j (Nat.le_add_right _ _)

/-- Subtracting a common price per unit makes the given count individually optimal. -/
private theorem at_price {f d : ℕ → ℝ} {k : ℕ} {p : ℝ}
    (hd : ∀ t, f (t + 1) - f t = d t) (mono : Monotone d)
    (last : 0 < k → d (k - 1) ≤ p) (next : p ≤ d k) (m : ℕ) :
    f k - k * p ≤ f m - m * p := by
  let F (t : ℕ) := f t - t * p
  have step (t : ℕ) : F (t + 1) - F t = d t - p := by
    unfold F
    rw [← hd t, Nat.cast_add, Nat.cast_one]
    ring
  change F k ≤ F m
  rcases le_total k m with h | h
  · apply sub_nonneg.mp
    rw [← Finset.sum_Ico_sub F h]
    refine Finset.sum_nonneg fun t ht => ?_
    rw [step]
    exact sub_nonneg.mpr (next.trans (mono (Finset.mem_Ico.mp ht).1))
  · apply sub_nonpos.mp
    rw [← Finset.sum_Ico_sub F h]
    refine Finset.sum_nonpos fun t ht => ?_
    rw [step]
    have ht' := (Finset.mem_Ico.mp ht).2
    exact sub_nonpos.mpr ((mono (show t ≤ k - 1 by omega)).trans (last (by omega)))

variable [Fintype G]

theorem Run.total (run : Run Δ n k) : ∑ i, k i = n := by
  induction run with
  | zero => simp
  | step _ i _ ih => simp [increment, Finset.sum_add_distrib, ih]

variable [Nonempty G]

theorem run_exists (Δ : G → ℕ → ℝ) (n : ℕ) : ∃ k, Run Δ n k := by
  induction n with
  | zero => exact ⟨_, .zero⟩
  | succ n ih =>
    obtain ⟨k, prev⟩ := ih
    obtain ⟨i, _, least⟩ := Finset.univ.exists_min_image (fun g => Δ g (k g))
      Finset.univ_nonempty
    exact ⟨_, .step prev i fun j => least j (Finset.mem_univ j)⟩

/-- The threshold test also certifies counts supplied by a different algorithm. -/
theorem Threshold.optimal (cert : Threshold Δ k)
    (hd : ∀ i t, C i (t + 1) - C i t = Δ i t) (mono : ∀ i, Monotone (Δ i))
    (m : G → ℕ) (hm : ∑ i, m i = ∑ i, k i) :
    ∑ i, C i (k i) ≤ ∑ i, C i (m i) := by
  obtain ⟨j, _, least⟩ := Finset.univ.exists_min_image (fun g => Δ g (k g))
    Finset.univ_nonempty
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    at_price (hd i) (mono i) (cert i j) (least i (Finset.mem_univ i)) (m i)
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
    ← Finset.sum_mul, ← Nat.cast_sum, ← Nat.cast_sum, hm] at h
  exact (sub_le_sub_iff_right _).mp h

theorem Run.optimal (run : Run Δ n k)
    (hd : ∀ i t, C i (t + 1) - C i t = Δ i t) (mono : ∀ i, Monotone (Δ i))
    (m : G → ℕ) (hm : ∑ i, m i = n) :
    ∑ i, C i (k i) ≤ ∑ i, C i (m i) :=
  (run.threshold mono).optimal hd mono m (hm.trans run.total.symm)

section Grid

def gridCost (a b c : ℝ) (k : ℕ) : ℝ :=
  c * k + a * ((k : ℝ)^3 - k) / 6 + b * k * ((k : ℝ) - 1) / 2

def gridMarginal (a b c : ℝ) (k : ℕ) : ℝ :=
  c + a * k * ((k : ℝ) + 1) / 2 + b * k

theorem gridCost_step (a b c : ℝ) (k : ℕ) :
    gridCost a b c (k + 1) - gridCost a b c k = gridMarginal a b c k := by
  simp only [gridCost, gridMarginal, Nat.cast_add, Nat.cast_one]
  ring

theorem gridMarginal_step (a b c : ℝ) (k : ℕ) :
    gridMarginal a b c (k + 1) - gridMarginal a b c k = a * ((k : ℝ) + 1) + b := by
  simp only [gridMarginal, Nat.cast_add, Nat.cast_one]
  ring

theorem gridMarginal_mono {a b : ℝ} (c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Monotone (gridMarginal a b c) := by
  apply monotone_nat_of_le_succ
  intro t
  rw [← sub_nonneg, gridMarginal_step]
  exact add_nonneg (mul_nonneg ha (add_nonneg (Nat.cast_nonneg _) zero_le_one)) hb

/-- Every run gives feasible and optimal counts for the grid cost. -/
theorem grid_optimal (a b c : G → ℝ) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (run : Run (fun i => gridMarginal (a i) (b i) (c i)) n k) :
    (∑ i, k i) = n ∧ ∀ m : G → ℕ, (∑ i, m i) = n →
      ∑ i, gridCost (a i) (b i) (c i) (k i) ≤ ∑ i, gridCost (a i) (b i) (c i) (m i) :=
  ⟨run.total, run.optimal (C := fun i => gridCost (a i) (b i) (c i))
    (fun i => gridCost_step (a i) (b i) (c i)) (fun i => gridMarginal_mono (c i) (ha i) (hb i))⟩

end Grid
end Minlp.GreedyAllocation
