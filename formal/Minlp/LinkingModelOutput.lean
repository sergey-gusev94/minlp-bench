module

public import Minlp.LinkingModel
public import Minlp.LinkingPerturbSign
public import Mathlib.Analysis.Convex.Hull

@[expose] public section

/-!
# Recovering the original products

A conditional LP witness gives a point in the original model by dropping
the slacks and restoring the products. The same optimizer works on the
convex hull for the original linear objective.
-/

noncomputable section
namespace Minlp.LinkingOracle.Model
open Polynomial Set
variable {I J : Type*} (m : Model I J)

abbrev Point (J : Type*) := ℝ × (J → ℝ) × (J → ℝ)

def lift (x : ℝ) (z : J ⊕ I → ℝ) : Point J :=
  (x,fun j => z (.inl j),fun j => x * z (.inl j))

variable [Fintype J]

def pay (t : Point J) : ℝ := m.obj t.1 t.2.1 t.2.2

theorem projects {integer : Bool} {t : Point J} (ht : t ∈ m.original integer) :
    (t.1,m.pay t) ∈ m.attained integer :=
  ⟨ht.1, ht.2.1, t.2.1, t.2.2, ht.2.2.1, ht.2.2.2, rfl⟩

theorem pay_linear : IsLinearMap ℝ m.pay := by
  constructor
  · intro t s
    simp only [pay, obj, Prod.fst_add, Prod.snd_add, Pi.add_apply, mul_add]
    rw [← add_add_add_comm, ← Finset.sum_add_distrib]
    congr 1
    exact Finset.sum_congr rfl fun _ _ => add_add_add_comm ..
  · intro r t
    simp only [pay, obj, Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul,
      mul_add, Finset.mul_sum]
    congr 1
    · ring
    · exact Finset.sum_congr rfl fun _ _ => by ring

theorem hull_minimum {integer : Bool} {t : Point J}
    (h : IsMinOn m.pay (m.original integer) t) :
    IsMinOn m.pay (convexHull ℝ (m.original integer)) t :=
  fun _ hs => convexHull_min (fun _ hw => h hw) (convex_halfSpace_ge m.pay_linear _) hs

variable [Fintype I] [DecidableEq I]

/-- A witness of the fixed-scalar system, including the compatibility
test at zero, lifts back to the same scalar and objective. -/
theorem lift_feasible {integer : Bool} {x : ℝ} {z : J ⊕ I → ℝ}
    (hx : x ∈ Icc (m.a : ℝ) m.b) (hi : allowed integer x) (hz : m.zeroOK x)
    (hf : feasible m.M x (fun i => (m.h i).eval x) (m.lo x) (m.hi x) z) :
    lift x z ∈ m.original integer ∧
    m.pay (lift x z) = m.offset.eval x + ∑ j, (m.cost j).eval x * z j := by
  refine ⟨⟨hx,hi, m.leaves.mpr ⟨hz,fun j => hf.2 (.inl j)⟩, fun i => ?_⟩,
    (m.obj_value x z).symm⟩
  have eq := hf.1 i
  simp only [row_value, h, eval_affine] at eq
  exact (le_add_of_nonneg_right (show 0 ≤ z (.inr i) from (hf.2 (.inr i)).1)).trans_eq eq

end Minlp.LinkingOracle.Model
