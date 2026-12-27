module

public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Geometry.Convex.Cone.Pointed

@[expose] public section

/-!
# Finite support for treatment histories

In the decomposition of `report/theory/treatment-path-cuts`, the vector for
one length is a conical combination of walk vectors. A convergent series of
these contributions remains in the conical hull even when the hull fails to
be closed. The coordinates of the tail in a basis of contributions tend to
zero, so adding them to the unit weights of those terms preserves positivity.
-/

noncomputable section
open Filter Topology Finset Module
namespace Minlp.TreatmentPaths

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {s : Set E} {x : E}

/-- Extract finitely many histories with nonnegative weights. -/
theorem finite_walks (hx : x ∈ PointedCone.hull ℝ s) :
    ∃ (F : Finset E) (w : E → ℝ), (∀ y ∈ F, y ∈ s) ∧ (∀ y, 0 ≤ w y) ∧
      ∑ y ∈ F, w y • y = x := by
  obtain ⟨c, hc, hw, eq⟩ := PointedCone.mem_hull_set.mp hx
  exact ⟨c.support, c, fun _ hy => hc hy, hw, eq⟩

/-- The terms may already combine many walks. No absolute convergence or
transience hypothesis is needed once the ordered partial sums converge. -/
theorem sum_mem_hull [FiniteDimensional ℝ E] {u : ℕ → E}
    (h : Tendsto (fun n => ∑ j ∈ range n, u j) atTop (𝓝 x))
    (hu : ∀ n, u n ∈ PointedCone.hull ℝ s) : x ∈ PointedCone.hull ℝ s := by
  classical
  obtain ⟨ι, a, ha, hspan, hli⟩ := exists_linearIndependent' ℝ u
  let : Finite ι := hli.finite
  let := Fintype.ofFinite ι
  let V := Submodule.span ℝ (Set.range (u ∘ a))
  let B : Basis ι ℝ V := Basis.span hli
  have partial_mem (n : ℕ) : ∑ j ∈ range n, u j ∈ V := by
    unfold V
    rw [hspan]
    exact Submodule.sum_mem _ fun j _ => Submodule.subset_span (Set.mem_range_self j)
  have hx : x ∈ V :=
    V.closed_of_finiteDimensional.mem_of_tendsto h (Eventually.of_forall partial_mem)
  let tail (n : ℕ) : V := ⟨x - ∑ j ∈ range n, u j, V.sub_mem hx (partial_mem n)⟩
  have ht : Tendsto tail atTop (𝓝 0) := by
    rw [tendsto_subtype_rng]
    change Tendsto (fun n => x - ∑ j ∈ range n, u j) atTop (𝓝 (0 : E))
    simpa only [sub_self] using (tendsto_const_nhds (x := x)).sub h
  have pos : ∀ᶠ n in atTop, ∀ i, -1 < B.repr (tail n) i := by
    apply eventually_all.mpr
    intro i
    have hc := (B.coord i).continuous_of_finiteDimensional.continuousAt.tendsto.comp ht
    exact hc.eventually (eventually_gt_nhds (by simp))
  have inc := tendsto_finset_range.eventually (eventually_ge_atTop (univ.image a))
  obtain ⟨n, hn, hsub⟩ := (pos.and inc).exists
  have small : (∑ j ∈ univ.image a, u j) + (tail n : E) ∈ PointedCone.hull ℝ s := by
    have eq : (∑ i, B.repr (tail n) i • u (a i)) = (tail n : E) := by
      have e := congrArg V.subtype (B.sum_repr (tail n))
      change _ = V.subtype (tail n)
      have bv (i : ι) : V.subtype (B i) = u (a i) := Basis.coe_span_apply hli i
      simpa only [map_sum, map_smul, bv] using e
    rw [← eq, sum_image ha.injOn, ← sum_add_distrib]
    apply Submodule.sum_mem
    intro i _
    rw [← one_smul ℝ (u (a i)), smul_smul, mul_one, ← add_smul]
    rw [add_comm (1 : ℝ)]
    exact PointedCone.smul_mem _ (neg_le_iff_add_nonneg.mp (hn i).le) (hu _)
  have rest : (∑ j ∈ range n \ univ.image a, u j) ∈ PointedCone.hull ℝ s :=
    Submodule.sum_mem _ fun j _ => hu j
  have result := Submodule.add_mem _ rest small
  rw [← add_assoc, sum_sdiff hsub] at result
  simpa only [tail, add_sub_cancel] using result

end Minlp.TreatmentPaths
