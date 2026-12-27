module

public import Minlp.BoxRational
public import Minlp.HubReachLP

@[expose] public section

/-!
# Exact quadratic minimization on a bounded rational polyhedron

Fixing a mode and an activation mask in `indicator-activation-covers` leaves
a rational quadratic with finitely many affine constraints. Active-row
multipliers exist without independence or strict feasibility assumptions.
Retract a real optimum and its multipliers together to preserve stationarity
and all previously tight rows. The resulting point has the same cost even for an
indefinite symmetric quadratic. For a positive semidefinite quadratic,
the rational stationarity and slack checks suffice to certify optimality.
-/

open Finset Set Filter
open scoped Topology
namespace Minlp.RationalPolytopeQP

/-- A row requires the scalar product with `lhs` to be at least `rhs`. -/
structure Rows (I J : Type*) where
  lhs : J → I → ℚ
  rhs : J → ℚ

namespace Rows

variable {I J K : Type*} [Fintype I] (P : Rows I J)

noncomputable def row (j : J) : (I → ℝ) →ₗ[ℝ] ℝ :=
  ∑ i, (P.lhs j i : ℝ) • LinearMap.proj i

theorem row_apply (j : J) (x : I → ℝ) :
    P.row j x = ∑ i, (P.lhs j i : ℝ) * x i := by
  simp [row, LinearMap.sum_apply]

noncomputable def slack (x : I → ℝ) (j : J) := P.row j x - P.rhs j

def domain : Set (I → ℝ) := {x | ∀ j, (P.rhs j : ℝ) ≤ ∑ i, (P.lhs j i : ℝ) * x i}

theorem mem_domain (x : I → ℝ) : x ∈ P.domain ↔ ∀ j, 0 ≤ P.slack x j := by
  simp [domain, slack, row_apply]

theorem compact (hb : Bornology.IsBounded P.domain) : IsCompact P.domain := by
  apply Metric.isCompact_iff_isClosed_bounded.mpr
  refine ⟨?_,hb⟩
  unfold domain
  rw [ofPred_forall]
  exact isClosed_iInter fun j => isClosed_le continuous_const (by fun_prop)

def residual (x : I → ℚ) (j : J) := (∑ i, P.lhs j i * x i) - P.rhs j

theorem slack_cast (x : I → ℚ) (j : J) :
    P.slack (fun i => (x i : ℝ)) j = (P.residual x j : ℝ) := by
  simp [slack, row_apply, residual]

/-- Equality rows have both orientations, including redundant or zero rows. -/
def withEqualities (E : Rows I K) : Rows I (J ⊕ K ⊕ K) where
  lhs := Sum.elim P.lhs (Sum.elim E.lhs (fun k i => -E.lhs k i))
  rhs := Sum.elim P.rhs (Sum.elim E.rhs (fun k => -E.rhs k))

theorem mem_withEqualities (E : Rows I K) (x : I → ℝ) :
    x ∈ (P.withEqualities E).domain ↔
    x ∈ P.domain ∧ ∀ k, (∑ i, (E.lhs k i : ℝ) * x i) = (E.rhs k : ℝ) := by
  simp only [domain, mem_ofPred_eq, withEqualities, Sum.forall, Sum.elim_inl, Sum.elim_inr,
    Rat.cast_neg, neg_mul, sum_neg_distrib, neg_le_neg_iff]
  exact and_congr_right fun _ => ⟨fun h k => le_antisymm (h.2 k) (h.1 k),
    fun h => ⟨fun k => (h k).ge, fun k => (h k).le⟩⟩

/-- Homogeneous feasibility at margin one recovers the original constraints. -/
def homogeneous : TwoHub.MarginLP J I := ⟨P.lhs, fun _ => 0, P.rhs⟩

variable [Fintype J]

/-- A rational nonnegative weighted sum of the rows certifies infeasibility.
The weighted right side is normalized to one and the left side vanishes. -/
theorem infeasible_iff : P.domain = ∅ ↔ ∃ w, P.homogeneous.Dual w := by
  constructor
  · intro he
    apply P.homogeneous.dual_exists (z := (0,0)) _ _ le_rfl
    · simp [TwoHub.MarginLP.Feasible, homogeneous]
    · rintro ⟨x,t⟩ hx
      by_contra! ht
      have h : t⁻¹ • x ∈ P.domain := by
        intro j
        rw [← P.row_apply, map_smul, smul_eq_mul, le_inv_mul_iff₀ ht, row_apply]
        simpa [homogeneous, mul_comm t] using hx j
      exact (Set.eq_empty_iff_forall_notMem.mp he _) h
  · rintro ⟨w,hw⟩
    apply Set.eq_empty_iff_forall_notMem.mpr
    intro x hx
    have h : P.homogeneous.Feasible (x,1) := fun j => by
      simpa [homogeneous] using hx j
    exact one_pos.not_ge (P.homogeneous.nonpositive hw h)

open BoxRational

variable (Q : I → I → ℚ) (b : I → ℚ)

/-- Every condition is an equality or inequality on rational data. The
multipliers use the half-gradient convention of `BoxRational`. -/
def Certificate (x : I → ℚ) (u : J → ℚ) : Prop :=
  (∀ j, 0 ≤ P.residual x j) ∧ (∀ j, 0 ≤ u j) ∧ (∀ j, u j * P.residual x j = 0) ∧
    ∀ i, slope Q b x i = ∑ j, P.lhs j i * u j

instance (x : I → ℚ) (u : J → ℚ) : Decidable (P.Certificate Q b x u) := by
  unfold Certificate
  infer_instance

private theorem directional (symm : ∀ i j, Q i j = Q j i) {x : I → ℝ}
    (hx : x ∈ P.domain) (best : ∀ y ∈ P.domain, cost Q b x ≤ cost Q b y)
    (d : I → ℝ) (hd : ∀ j, P.slack x j = 0 → 0 ≤ P.row j d) :
    0 ≤ ∑ i, d i * grad Q b x i := by
  have hstep : ∀ᶠ t : ℝ in 𝓝[>] 0, x + t • d ∈ P.domain := by
    have h := eventually_all.mpr (fun j => small_step _ _ ((P.mem_domain x).mp hx j) (hd j))
    filter_upwards [h] with t ht
    apply (P.mem_domain _).mpr
    intro j
    simpa only [slack, map_add, map_smul, smul_eq_mul, add_sub_right_comm] using ht j
  let a := ∑ i, d i * grad Q b x i
  let r := ∑ i, d i * ∑ j, (Q i j : ℝ) * d j
  have lim : Tendsto (fun t : ℝ => 2*a + t*r) (𝓝[>] 0) (𝓝 (2*a)) := by
    have hc : Continuous (fun t : ℝ => 2*a + t*r) := by fun_prop
    simpa using (hc.continuousWithinAt (x := 0) (s := Ioi 0)).tendsto
  suffices 0 ≤ 2 * a from nonneg_of_mul_nonneg_right this zero_lt_two
  apply ge_of_tendsto lim
  filter_upwards [self_mem_nhdsWithin,hstep] with t ht h
  have hopt := best _ h
  rw [expand Q b symm] at hopt
  have lin : (∑ i, (t • d) i * grad Q b x i) = t*a := by
    simp only [a, mul_sum, Pi.smul_apply, smul_eq_mul, mul_assoc]
  have quad : (∑ i, (t • d) i * ∑ j, (Q i j : ℝ) * (t • d) j) = t^2 * r := by
    simp only [r, mul_sum, Pi.smul_apply, smul_eq_mul]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    ring
  rw [lin,quad] at hopt
  exact nonneg_of_mul_nonneg_right (by linarith) ht

private theorem multipliers (symm : ∀ i j, Q i j = Q j i) {x : I → ℝ}
    (hx : x ∈ P.domain) (best : ∀ y ∈ P.domain, cost Q b x ≤ cost Q b y) :
    ∃ u : J → ℝ, (∀ j, 0 ≤ u j) ∧ (∀ j, u j * P.slack x j = 0) ∧
      ∀ i, grad Q b x i = ∑ j, (P.lhs j i : ℝ) * u j := by
  classical
  let f : (I → ℝ) →ₗ[ℝ] ℝ := ∑ i, grad Q b x i • LinearMap.proj i
  obtain ⟨u,hu,hc,he⟩ := finite_farkas P.row (P.slack x) f (fun d hd => by
    simpa [f, LinearMap.sum_apply, mul_comm] using P.directional Q b symm hx best d hd)
  refine ⟨u,hu,hc,fun i => ?_⟩
  simpa [f, LinearMap.sum_apply, row_apply, Pi.single_apply, mul_comm] using he (Pi.single i 1)

/-- The linear term of the quadratic expansion is the multiplier-weighted
change of slacks. -/
private theorem first_order (x y : I → ℝ) (u : J → ℝ)
    (h : ∀ i, grad Q b x i = ∑ j, (P.lhs j i : ℝ) * u j) :
    (∑ i, (y-x) i * grad Q b x i) = ∑ j, u j * (P.slack y j - P.slack x j) := by
  simp only [h, slack, sub_sub_sub_cancel_right, ← map_sub]
  simp only [row_apply, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => sum_congr rfl fun i _ => ?_
  ring

variable {P Q b} {x : I → ℚ} {u : J → ℚ}

theorem Certificate.feasible (h : P.Certificate Q b x u) :
    (fun i => (x i : ℝ)) ∈ P.domain := by
  rw [mem_domain]
  intro j
  rw [slack_cast]
  exact Rat.cast_nonneg.mpr (h.1 j)

private theorem Certificate.stationary (h : P.Certificate Q b x u) (i : I) :
    grad Q b (fun k => (x k : ℝ)) i = ∑ j, (P.lhs j i : ℝ) * u j := by
  rw [grad_cast, h.2.2.2]
  simp

theorem Certificate.sound (h : P.Certificate Q b x u)
    (symm : ∀ i j, Q i j = Q j i) (psd : PSD Q) {y : I → ℝ} (hy : y ∈ P.domain) :
    (value Q b x : ℝ) ≤ cost Q b y := by
  let z := fun i => (x i : ℝ)
  have lin : 0 ≤ ∑ i, (y-z) i * grad Q b z i := by
    rw [P.first_order Q b z y _ h.stationary]
    refine sum_nonneg fun j _ => ?_
    have hc : (u j : ℝ) * P.slack z j = 0 := by
      rw [show P.slack z j = _ from P.slack_cast x j]
      exact_mod_cast h.2.2.1 j
    rw [mul_sub, hc, sub_zero]
    exact mul_nonneg (Rat.cast_nonneg.mpr (h.2.1 j)) ((P.mem_domain y).mp hy j)
  have he := expand Q b symm z (y-z)
  rw [add_sub_cancel, show cost Q b z = _ from cost_cast Q b x] at he
  rw [he]
  exact le_add_of_le_of_nonneg (le_add_of_nonneg_right (mul_nonneg zero_le_two lin)) (psd _)

variable (P Q b)

/-- An optimum retracts to a rational certificate with the same value. For
a symmetric objective the difference of the two costs vanishes by expanding
in both directions along the displacement within the original face. -/
theorem retract_optimum (symm : ∀ i j, Q i j = Q j i) {z : I → ℝ}
    (hz : z ∈ P.domain) (best : ∀ y ∈ P.domain, cost Q b z ≤ cost Q b y) :
    ∃ (L : ℝ →ₗ[ℚ] ℚ) (u : J → ℚ), L 1 = 1 ∧
      P.Certificate Q b (fun i => L (z i)) u ∧
      (value Q b (fun i => L (z i)) : ℝ) = cost Q b z := by
  obtain ⟨m,hm,hc,hs⟩ := P.multipliers Q b symm hz best
  obtain ⟨L,hL,hp⟩ := positive_retraction (Sum.elim (P.slack z) m : J ⊕ J → ℝ)
    (by rintro (j|j); exact (P.mem_domain z).mp hz j; exact hm j)
  let v : I → ℚ := fun i => L (z i)
  let w : I → ℝ := fun i => v i
  let u : J → ℚ := fun j => L (m j)
  have res (j) : P.residual v j = L (P.slack z j) := by
    simp only [residual, v, slack, row_apply, map_sub, map_sum, retract_mul, retract_rat L hL]
  have cert : P.Certificate Q b v u := by
    refine ⟨fun j => ?_,fun j => hp (.inr j),fun j => ?_,fun i => ?_⟩
    · rw [res]
      exact hp (.inl j)
    · rw [res]
      rcases mul_eq_zero.mp (hc j) with h|h
      · simp [u,h]
      · simp [h]
    · simpa only [grad, slope, v, u, map_sub, map_sum, retract_mul, retract_rat L hL] using
        congrArg L (hs i)
  refine ⟨L,u,hL,cert,?_⟩
  have cross (j) : m j * P.slack w j = 0 ∧ (u j : ℝ) * P.slack z j = 0 := by
    rw [show P.slack w j = _ from P.slack_cast v j, res]
    rcases mul_eq_zero.mp (hc j) with h|h <;> simp [h,u]
  have hz₀ : (∑ i, (w-z) i * grad Q b z i) = 0 := by
    rw [P.first_order Q b z w m hs]
    exact sum_eq_zero fun j _ => by rw [mul_sub, (cross j).1, hc j, sub_zero]
  have hw₀ : (∑ i, (z-w) i * grad Q b w i) = 0 := by
    rw [P.first_order Q b w z _ cert.stationary]
    exact sum_eq_zero fun j _ => by
      rw [mul_sub, (cross j).2, show P.slack w j = _ from P.slack_cast v j]
      simp only [← Rat.cast_mul, cert.2.2.1, Rat.cast_zero, sub_zero]
  have h₁ := expand Q b symm z (w-z)
  have h₂ := expand Q b symm w (z-w)
  rw [add_sub_cancel, hz₀] at h₁
  rw [add_sub_cancel, hw₀, ← neg_sub w z] at h₂
  simp only [Pi.neg_apply, mul_neg, sum_neg_distrib, neg_mul, neg_neg] at h₂
  change (value Q b v : ℝ) = _
  rw [← cost_cast]
  change cost Q b w = _
  linarith only [h₁,h₂]

/-- An independently checkable certificate characterizes optimality of
any proposed rational point of a convex program. -/
theorem certificate_iff (symm : ∀ i j, Q i j = Q j i) (psd : PSD Q) (x : I → ℚ) :
    (∃ u, P.Certificate Q b x u) ↔ (fun i => (x i : ℝ)) ∈ P.domain ∧
      ∀ y ∈ P.domain, (value Q b x : ℝ) ≤ cost Q b y := by
  constructor
  · rintro ⟨u,h⟩
    exact ⟨h.feasible, fun _ hy => h.sound symm psd hy⟩
  · rintro ⟨hx,hm⟩
    obtain ⟨L,u,hL,h,_⟩ := P.retract_optimum Q b symm hx (fun y hy => by
      rw [cost_cast]
      exact hm y hy)
    exact ⟨u,by simpa only [retract_rat L hL] using h⟩

/-- No convexity assumption is needed for existence of an exact rational
optimal point and value. Boundedness includes lower-dimensional polytopes. -/
theorem rational_optimum (symm : ∀ i j, Q i j = Q j i)
    (hb : Bornology.IsBounded P.domain) (hne : P.domain.Nonempty) :
    ∃ (x : I → ℚ) (u : J → ℚ), P.Certificate Q b x u ∧
      ∀ y ∈ P.domain, (value Q b x : ℝ) ≤ cost Q b y := by
  obtain ⟨z,hz,hm⟩ := (P.compact hb).exists_isMinOn hne
    (show Continuous (cost Q b) by unfold cost; fun_prop).continuousOn
  obtain ⟨L,u,_,h,he⟩ := P.retract_optimum Q b symm hz (isMinOn_iff.mp hm)
  exact ⟨_,u,h,fun y hy => he.le.trans (hm hy)⟩

/-- A bounded subproblem always has either an infeasibility witness or
an optimal feasible point with a stationarity witness. -/
theorem alternatives (symm : ∀ i j, Q i j = Q j i) (hb : Bornology.IsBounded P.domain) :
    (∃ w, P.homogeneous.Dual w) ∨
      ∃ (x : I → ℚ) (u : J → ℚ), P.Certificate Q b x u ∧
        ∀ y ∈ P.domain, (value Q b x : ℝ) ≤ cost Q b y := by
  rcases P.domain.eq_empty_or_nonempty with he|hne
  · exact Or.inl (P.infeasible_iff.mp he)
  · exact Or.inr (P.rational_optimum Q b symm hb hne)

end Rows
end Minlp.RationalPolytopeQP
