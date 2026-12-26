module

public import Mathlib.Analysis.Convex.Caratheodory
public import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
public import Mathlib.Topology.Algebra.Module.Basic
public import Mathlib.Topology.Instances.Real.Lemmas

@[expose] public section

/-!
# Convex hulls of compact sets in finite dimension

See Brandon Weeks' `Cslib.ForMathlib.isCompact_convexHull` in
[CSLib Frontier](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Analysis/Convex/CompactConvexHull.html).
Here the compact parameter spaces use each possible support size separately.
This also handles the empty set and needs no padding by arbitrary points.
-/

namespace Minlp
open Set

/-- In a finite-dimensional real vector space, the ordinary convex hull
of a compact set is compact. -/
theorem isCompact_convexHull {E : Type*} [TopologicalSpace E] [AddCommGroup E]
    [Module ℝ E] [FiniteDimensional ℝ E] [ContinuousAdd E] [ContinuousSMul ℝ E]
    {S : Set E} (hs : IsCompact S) : IsCompact (convexHull ℝ S) := by
  let weights (n : ℕ) : Set (Fin n → ℝ) :=
    Icc 0 1 ∩ {w | ∑ i, w i = 1}
  let params (n : ℕ) := weights n ×ˢ ((univ : Set (Fin n)).pi fun _ => S)
  let avg (n : ℕ) (p : (Fin n → ℝ) × (Fin n → E)) := ∑ i, p.1 i • p.2 i
  have compact (n : ℕ) : IsCompact (avg n '' params n) := by
    have hw : IsCompact (weights n) :=
      isCompact_Icc.inter_right (isClosed_eq (by fun_prop) continuous_const)
    exact (hw.prod (isCompact_univ_pi fun _ => hs)).image (by unfold avg; fun_prop)
  suffices convexHull ℝ S = ⋃ n ≤ Module.finrank ℝ E + 1, avg n '' params n by
    rw [this]
    exact (finite_le_nat _).isCompact_biUnion fun n _ => compact n
  apply Subset.antisymm
  · intro x hx
    obtain ⟨ι, inst, z, w, hz, hi, hw, hsum, hval⟩ :=
      eq_pos_convex_span_of_mem_convexHull hx
    let e := (Fintype.equivFin ι).symm
    refine mem_iUnion₂.mpr ⟨Fintype.card ι, hi.card_le_finrank_succ.trans
      (Nat.succ_le_succ (Submodule.finrank_le _)), (w ∘ e, z ∘ e), ?_, ?_⟩
    · refine ⟨⟨⟨fun i => (hw (e i)).le, fun i => ?_⟩, (e.sum_comp w).trans hsum⟩,
        fun i _ => hz ⟨e i, rfl⟩⟩
      exact (Finset.single_le_sum (f := w) (fun j _ => (hw j).le)
        (Finset.mem_univ (e i))).trans_eq hsum
    · exact (e.sum_comp (fun i => w i • z i)).trans hval
  · intro x hx
    obtain ⟨n, _, ⟨w,z⟩, ⟨⟨hw,hsum⟩, hz⟩, hval⟩ := mem_iUnion₂.mp hx
    exact mem_convexHull_of_exists_fintype w z hw.1 hsum (fun i => hz i trivial) hval

end Minlp
