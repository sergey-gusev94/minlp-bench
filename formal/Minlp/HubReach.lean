module

public import Minlp.HubCertificateData
public import Minlp.HubReachLP
public import Mathlib.Algebra.BigOperators.Field

@[expose] public section

/-!
# Reachability of the strict interior in the two-hub test

We maximize the smallest distance of either unconstrained response coordinate
to its two bounds, with the retained variables confined to their box.
The rational dual certificate for a nonpositive maximum uses two multipliers
per coordinate, including the retained coordinates.
-/

namespace Minlp.TwoHub.Data

open Sum Set Finset

variable {ι : Type*} (D : Data ι)

/-- The two rows of the inverse hub block applied to a rational vector. -/
def inverseRow (h : Bool) (d e : ℚ) : ℚ :=
  let a := D.Q (inl false) (inl false)
  let b := D.Q (inl false) (inl true)
  let c := D.Q (inl true) (inl true)
  (if h then a * e - b * d else c * d - b * e) / (a * c - b ^ 2)

def constTerm : Bool ⊕ ι → ℚ :=
  Sum.elim (fun h => D.inverseRow h (D.b (inl false)) (D.b (inl true))) (fun _ => 0)

def marginWeight : Bool ⊕ ι → ℚ := Sum.elim (fun _ => 1) (fun _ => 0)

variable [DecidableEq ι]

def coefficient : Bool ⊕ ι → ι → ℚ :=
  Sum.elim (fun h i => D.inverseRow h (-D.Q (inl false) (inr i)) (-D.Q (inl true) (inr i)))
    (fun j i => if j = i then 1 else 0)

/-- Each index gives a lower bound (false) and an upper bound (true).
Only the four hub inequalities charge the margin. -/
def reachLP : MarginLP ((Bool ⊕ ι) × Bool) ι where
  A j i := if j.2 then -D.coefficient j.1 i else D.coefficient j.1 i
  b j := if j.2 then D.u j.1 - D.constTerm j.1 else D.constTerm j.1
  c j := marginWeight j.1

variable [Fintype ι]

def ReachDual (w : ((Bool ⊕ ι) × Bool) → ℚ) : Prop := D.reachLP.Dual w

instance (w : ((Bool ⊕ ι) × Bool) → ℚ) : Decidable (D.ReachDual w) := by
  unfold ReachDual
  infer_instance

noncomputable def responseAt (x : Vec ι) : Bool ⊕ ι → ℝ :=
  let m := D.problem
  let d := m.d + m.P x
  let e := m.e + m.Q x
  Sum.elim (fun h => if h then m.hub.freeY d e else m.hub.freeX d e) x

private theorem affine_response (x : Vec ι) (j : Bool ⊕ ι) :
    (D.constTerm j : ℝ) + ∑ i, (D.coefficient j i : ℝ) * x i = D.responseAt x j := by
  rcases j with (_ | _) | i
  · simp only [constTerm, coefficient, Sum.elim_inl, inverseRow, responseAt, problem,
      Hub.freeX, lin, LinearMap.coe_mk, AddHom.coe_mk, Bool.false_eq_true, ↓reduceIte]
    push_cast
    simp only [div_mul_eq_mul_div, ← sum_div, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum]
    ring
  · simp only [constTerm, coefficient, Sum.elim_inl, inverseRow, responseAt, problem,
      Hub.freeY, lin, LinearMap.coe_mk, AddHom.coe_mk, ↓reduceIte]
    push_cast
    simp only [div_mul_eq_mul_div, ← sum_div, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum]
    ring
  · simp [constTerm, coefficient, responseAt, apply_ite, ite_mul]

private theorem row_bounds (z : Vec ι × ℝ) :
    D.reachLP.Feasible z ↔ ∀ j, (marginWeight j : ℝ) * z.2 ≤ D.responseAt z.1 j ∧
      (marginWeight j : ℝ) * z.2 ≤ D.u j - D.responseAt z.1 j := by
  have hi (j : Bool ⊕ ι) :
      (D.reachLP.b (j, true) : ℝ) + (∑ i, (D.reachLP.A (j, true) i : ℝ) * z.1 i) =
        D.u j - D.responseAt z.1 j := by
    rw [← affine_response]
    simp only [reachLP, ↓reduceIte, Rat.cast_sub, Rat.cast_neg, neg_mul, sum_neg_distrib]
    ring
  constructor
  · intro h j
    exact ⟨by rw [← affine_response]; exact h (j, false), hi j ▸ h (j, true)⟩
  · rintro h ⟨j, _ | _⟩
    · exact (h j).1.trans_eq (D.affine_response z.1 j).symm
    · rw [hi]
      exact (h j).2

/-- Largest feasible margin for a fixed retained vector in the box. -/
noncomputable def reachMargin (x : Vec ι) : ℝ :=
  min (min (D.responseAt x (inl false)) (D.problem.hub.u - D.responseAt x (inl false)))
      (min (D.responseAt x (inl true)) (D.problem.hub.v - D.responseAt x (inl true)))

theorem reachLP_iff (z : Vec ι × ℝ) :
    D.reachLP.Feasible z ↔ z.1 ∈ Icc 0 D.problem.cap ∧ z.2 ≤ D.reachMargin z.1 := by
  rw [D.row_bounds]
  simp only [reachMargin, le_min_iff]
  constructor
  · intro h
    have bound (i : ι) : 0 ≤ z.1 i ∧ z.1 i ≤ D.problem.cap i := by
      simpa [marginWeight, responseAt, problem, sub_nonneg] using h (inr i)
    refine ⟨⟨fun i => (bound i).1, fun i => (bound i).2⟩, ?_, ?_⟩
    · simpa only [marginWeight, Sum.elim_inl, Rat.cast_one, one_mul, problem] using h (inl false)
    · simpa only [marginWeight, Sum.elim_inl, Rat.cast_one, one_mul, problem] using h (inl true)
  · rintro ⟨hx,hf,ht⟩ ((_ | _) | i)
    · simpa only [marginWeight, Sum.elim_inl, Rat.cast_one, one_mul, problem] using hf
    · simpa only [marginWeight, Sum.elim_inl, Rat.cast_one, one_mul, problem] using ht
    · simpa [marginWeight, responseAt, problem, sub_nonneg] using And.intro (hx.1 i) (hx.2 i)

omit [DecidableEq ι] in
theorem interior_iff_positive :
    D.problem.InteriorReach ↔ ∃ x ∈ Icc 0 D.problem.cap, 0 < D.reachMargin x := by
  simp only [Problem.InteriorReach, Hub.Interior, Set.mem_Ioo, reachMargin, lt_min_iff,
    responseAt, Sum.elim_inl, Bool.false_eq_true, ↓reduceIte, sub_pos]

/-- The LP optimum is attained, including when there are no retained variables. -/
theorem reach_attained :
    ∃ z, D.reachLP.Feasible z ∧ (∀ y, D.reachLP.Feasible y → y.2 ≤ z.2) ∧
      (D.problem.InteriorReach ↔ 0 < z.2) := by
  have hc : Continuous D.reachMargin := by
    have hP := D.problem.P.continuous_of_finiteDimensional
    have hQ := D.problem.Q.continuous_of_finiteDimensional
    unfold reachMargin
    simp only [responseAt, Sum.elim_inl, Bool.false_eq_true, ↓reduceIte,
      Hub.freeX, Hub.freeY]
    fun_prop
  obtain ⟨x, hx, best⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.mpr D.width)
    hc.continuousOn
  refine ⟨(x, D.reachMargin x), (D.reachLP_iff _).mpr ⟨hx, le_rfl⟩, fun y hy => ?_, ?_⟩
  · obtain ⟨hy', h⟩ := (D.reachLP_iff _).mp hy
    exact h.trans (best hy')
  · rw [D.interior_iff_positive]
    exact ⟨fun ⟨_, h, pos⟩ => pos.trans_le (best h), fun h => ⟨x, hx, h⟩⟩

/-- A finite rational certificate is both sufficient and necessary for the
unconstrained response to miss the strict interior of the hub box. -/
theorem unreachable_iff :
    ¬D.problem.InteriorReach ↔ ∃ w : ((Bool ⊕ ι) × Bool) → ℚ, D.ReachDual w := by
  obtain ⟨z, hz, best, pos⟩ := D.reach_attained
  rw [pos, not_lt]
  exact ⟨D.reachLP.dual_exists hz best, fun ⟨_, hw⟩ => D.reachLP.nonpositive hw hz⟩

end Minlp.TwoHub.Data
