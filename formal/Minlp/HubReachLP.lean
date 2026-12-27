module

public import Minlp.FiniteFarkas
public import Minlp.RationalFeasibility

@[expose] public section

/-!
# Rational certificates for nonpositive LP margins

The two-hub reachability LP maximizes a margin r subject to finitely many
inequalities b + A x ≥ c r. An attained nonpositive optimum has a rational
dual witness, even when the maximizing point is real and the face is degenerate.
-/

namespace Minlp.TwoHub

open Filter Finset
open scoped Topology

structure MarginLP (J ι : Type*) where
  A : J → ι → ℚ
  b : J → ℚ
  c : J → ℚ

namespace MarginLP

variable {J ι : Type*} [Fintype J] [Fintype ι] (p : MarginLP J ι)

def Feasible (z : (ι → ℝ) × ℝ) : Prop :=
  ∀ j, (p.c j : ℝ) * z.2 ≤ p.b j + ∑ i, (p.A j i : ℝ) * z.1 i

/-- A normalized combination of inequalities eliminates x and bounds r by zero. -/
def Dual (w : J → ℚ) : Prop :=
  (∀ j, 0 ≤ w j) ∧ (∑ j, p.c j * w j) = 1 ∧
  (∀ i, (∑ j, p.A j i * w j) = 0) ∧ (∑ j, p.b j * w j) ≤ 0

instance (w : J → ℚ) : Decidable (p.Dual w) := by
  unfold Dual
  infer_instance

/-- Weak duality, with a real primal point and rational multipliers. -/
theorem nonpositive {w : J → ℚ} (hw : p.Dual w)
    {z : (ι → ℝ) × ℝ} (hz : p.Feasible z) : z.2 ≤ 0 := by
  have unit : (∑ j, (p.c j : ℝ) * w j) = 1 := by exact_mod_cast hw.2.1
  have vanish (i : ι) : (∑ j, (p.A j i : ℝ) * w j) = 0 := by
    exact_mod_cast hw.2.2.1 i
  have bound : (∑ j, (p.b j : ℝ) * w j) ≤ 0 := by exact_mod_cast hw.2.2.2
  have h : (∑ j, (p.c j : ℝ) * w j * z.2) ≤
      ∑ j, ((p.b j : ℝ) * w j + ∑ i, (p.A j i : ℝ) * w j * z.1 i) := by
    apply sum_le_sum
    intro j _
    have pos : (0 : ℝ) ≤ w j := by exact_mod_cast hw.1 j
    have step := mul_le_mul_of_nonneg_right (hz j) pos
    rw [add_mul, sum_mul] at step
    simpa only [mul_right_comm _ _ (w j : ℝ)] using step
  rw [← sum_mul, unit, one_mul, sum_add_distrib, sum_comm
    (f := fun j i => (p.A j i : ℝ) * w j * z.1 i)] at h
  simp only [← sum_mul, vanish, zero_mul, sum_const_zero, add_zero] at h
  exact h.trans bound

private noncomputable def row (j : J) : ((ι → ℝ) × ℝ) →ₗ[ℝ] ℝ :=
  (∑ i, (p.A j i : ℝ) • (LinearMap.proj i).comp (LinearMap.fst ℝ _ _)) -
    (p.c j : ℝ) • LinearMap.snd ℝ _ _

omit [Fintype J] in
private theorem row_apply (j : J) (x : (ι → ℝ) × ℝ) :
    p.row j x = (∑ i, (p.A j i : ℝ) * x.1 i) - p.c j * x.2 := by
  simp [row, LinearMap.sum_apply]

omit [Fintype J] in
private theorem feasible_iff (x : (ι → ℝ) × ℝ) :
    p.Feasible x ↔ ∀ j, 0 ≤ (p.b j : ℝ) + p.row j x := by
  simp only [Feasible, row_apply, ← add_sub_assoc, sub_nonneg]

private theorem first_order {z : (ι → ℝ) × ℝ} (hz : p.Feasible z)
    (best : ∀ x, p.Feasible x → x.2 ≤ z.2)
    (d : (ι → ℝ) × ℝ) (hd : ∀ j, (p.b j : ℝ) + p.row j z = 0 → 0 ≤ p.row j d) :
    0 ≤ -d.2 := by
  have he : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ j, 0 ≤ (p.b j : ℝ) + p.row j z + t * p.row j d :=
    eventually_all.mpr fun j => small_step _ _ ((p.feasible_iff z).mp hz j) (hd j)
  obtain ⟨t, ht, pos⟩ := (he.and
    (show ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t from self_mem_nhdsWithin)).exists
  have h := best (z + t • d) ((p.feasible_iff _).mpr fun j => by
    rw [map_add, map_smul, smul_eq_mul, ← add_assoc]
    exact ht j)
  change z.2 + t * d.2 ≤ z.2 at h
  exact neg_nonneg.mpr (nonpos_of_mul_nonpos_right (by linarith : t * d.2 ≤ 0) pos)

/-- Complementary slackness gives a real dual optimum. Retracting its
coordinates together with the objective slack gives an exact rational witness. -/
theorem dual_exists {z : (ι → ℝ) × ℝ} (hz : p.Feasible z)
    (best : ∀ x, p.Feasible x → x.2 ≤ z.2) (hn : z.2 ≤ 0) :
    ∃ w, p.Dual w := by
  classical
  obtain ⟨m, hm, comp, eq⟩ := finite_farkas p.row (fun j => (p.b j : ℝ) + p.row j z)
    (-LinearMap.snd ℝ _ _) (p.first_order hz best)
  have rep (x : (ι → ℝ) × ℝ) : -x.2 = ∑ j, m j * p.row j x := eq x
  have value : (∑ j, (p.b j : ℝ) * m j) = z.2 := by
    have s : ∑ j, m j * ((p.b j : ℝ) + p.row j z) = 0 := sum_eq_zero fun j _ => comp j
    simp only [mul_add, sum_add_distrib, ← rep, mul_comm _ (p.b _ : ℝ)] at s
    linarith
  have unit : (∑ j, (p.c j : ℝ) * m j) = 1 := by
    simpa [row_apply, mul_comm] using (rep (0, 1)).symm
  have vanish (i : ι) : (∑ j, (p.A j i : ℝ) * m j) = 0 := by
    simpa [row_apply, Pi.single_apply, mul_comm] using (rep (Pi.single i 1, 0)).symm
  obtain ⟨L, one, pos⟩ := positive_retraction (fun j : Option J => j.elim (-z.2) m)
    (by rintro (_|j); exact neg_nonneg.mpr hn; exact hm j)
  refine ⟨fun j => L (m j), fun j => pos (some j), ?_, fun i => ?_, ?_⟩
  · simpa only [map_sum, retract_mul, one] using congrArg L unit
  · simpa only [map_sum, retract_mul, map_zero] using congrArg L (vanish i)
  · have bound : 0 ≤ L (-z.2) := pos none
    simpa only [← value, map_neg, map_sum, retract_mul, neg_nonneg] using bound

end MarginLP
end Minlp.TwoHub
