module

public import Mathlib.LinearAlgebra.Basis.VectorSpace
public import Mathlib.Analysis.Normed.Module.FiniteDimension

@[expose] public section

/-!
# Rational witnesses for finitely many linear constraints

Approximate the images of a rational basis of ℝ, then normalize at 1.
All rational linear identities survive. Only a finite set of signs needs
to be preserved. No independence or strict feasibility of the rows is needed.
-/

noncomputable section
namespace Minlp

private theorem positive_map {J B : Type*} [Finite J] (b : Module.Basis B ℚ ℝ)
    (z : J → ℝ) (hz : ∀ j, 0 < z j) :
    ∃ L : ℝ →ₗ[ℚ] ℚ, ∀ j, 0 < L (z j) := by
  let U : J → Set (B → ℝ) := fun j => {g | 0 < b.constr ℚ g (z j)}
  have hopen : IsOpen (⋂ j, U j) := by
    apply isOpen_iInter_of_finite
    intro j
    apply isOpen_lt continuous_const
    simp only [Module.Basis.constr_apply, Finsupp.sum, Rat.smul_def]
    fun_prop
  have hmem : (⇑b) ∈ ⋂ j, U j := by
    refine Set.mem_iInter.mpr fun j => ?_
    change 0 < b.constr ℚ (⇑b) (z j)
    rw [Module.Basis.constr_apply, ← Finsupp.linearCombination_apply, b.linearCombination_repr]
    exact hz j
  have hd : DenseRange (Pi.map (fun _ : B => (Rat.cast : ℚ → ℝ))) :=
    DenseRange.piMap (fun _ => Rat.denseRange_cast)
  obtain ⟨g, hg⟩ := hd.exists_mem_open hopen ⟨_, hmem⟩
  refine ⟨b.constr ℚ g, fun j => ?_⟩
  have hj : 0 < b.constr ℚ (Pi.map (fun _ : B => (Rat.cast : ℚ → ℝ)) g) (z j) :=
    Set.mem_iInter.mp hg j
  rw [← Rat.cast_pos (K := ℝ)]
  simpa [Module.Basis.constr_apply, Finsupp.sum, Pi.map, Rat.smul_def] using hj

/-- A rational linear retraction preserving positivity on a specified finite set. -/
theorem strict_retraction {J : Type*} [Finite J] (z : J → ℝ) (hz : ∀ j, 0 < z j) :
    ∃ L : ℝ →ₗ[ℚ] ℚ, L 1 = 1 ∧ ∀ j, 0 < L (z j) := by
  obtain ⟨L,hL⟩ := positive_map (Module.Basis.ofVectorSpace ℚ ℝ)
    (fun j : Option J => j.elim 1 z) (by rintro (_|j); exact one_pos; exact hz j)
  have hp : 0 < L 1 := hL none
  exact ⟨(L 1)⁻¹ • L, inv_mul_cancel₀ hp.ne', fun j => mul_pos (inv_pos.mpr hp) (hL (some j))⟩

/-- A retraction preserving nonnegative slacks, including tight rows. -/
theorem positive_retraction {J : Type*} [Finite J] (z : J → ℝ) (hz : ∀ j, 0 ≤ z j) :
    ∃ L : ℝ →ₗ[ℚ] ℚ, L 1 = 1 ∧ ∀ j, 0 ≤ L (z j) := by
  obtain ⟨L, hL, pos⟩ := strict_retraction (fun j : {i // 0 < z i} => z j.1) Subtype.property
  refine ⟨L,hL, fun j => ?_⟩
  rcases (hz j).eq_or_lt with he|hp
  · rw [← he, map_zero]
  · exact (pos ⟨j,hp⟩).le

theorem retract_rat (L : ℝ →ₗ[ℚ] ℚ) (one : L 1 = 1) (r : ℚ) :
    L (r : ℝ) = r := by
  simpa [Rat.smul_def, one] using L.map_smul r 1

theorem retract_mul (L : ℝ →ₗ[ℚ] ℚ) (r : ℚ) (x : ℝ) :
    L ((r : ℝ) * x) = r * L x := by
  simpa [Rat.smul_def] using L.map_smul r x

/-- A real solution of a finite rational system gives a rational solution. -/
theorem rational_feasible {I J : Type*} [Fintype I] [Finite J] (a : J → I → ℚ)
    (b : J → ℚ) (x : I → ℝ) (h : ∀ j, (∑ i, (a j i : ℝ) * x i) ≤ (b j : ℝ)) :
    ∃ y : I → ℚ, ∀ j, (∑ i, a j i * y i) ≤ b j := by
  obtain ⟨L, one, ok⟩ := positive_retraction
    (fun j => (b j : ℝ) - ∑ i, (a j i : ℝ) * x i) fun j => sub_nonneg.mpr (h j)
  refine ⟨fun i => L (x i), fun j => ?_⟩
  simpa only [map_sub, map_sum, retract_mul, retract_rat L one, sub_nonneg] using ok j

end Minlp
