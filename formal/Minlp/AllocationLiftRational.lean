module

public import Minlp.AllocationLiftBase
public import Minlp.AllocationVertexRational

@[expose] public section

/-! # Rational coefficients of the allocation lifts -/

namespace Minlp.AllocationSupport
open Rational

variable {V J L : Type*} [Fintype V] [DecidableEq V]
  {A : J → V → ℚ} {b : J → ℚ} {U : V → ℝ} {P : (V → ℝ) → Prop}
  {E : V → V → Prop} {ℓ : L → V} {r N H : ℕ}
  (c : ExactLift (rows A) (point b) U P E ℓ r N H)

/-- The vertices of each simplex are rational on rational box slices.
For the uncapped lifts the redundant upper bound is the constant two. -/
theorem ExactLift.rational_vertices (hU : ∀ i, ∃ q : ℚ, U i = q)
    (s : c.simplices) (x : s.val) : ∃ y : V → ℚ, x.val = point y := by
  choose u hu using hU
  obtain ⟨T,F,_,he⟩ := c.face s.val s.property
  have h := he x.val x.property
  have heq : U = point u := funext hu
  subst U
  exact face_vertex A b u T F h

/-- The same rational coefficient array works for every matrix input.
Using a missing coordinate for the constant one includes the mass and
mean equations, as well as all product and square rows. -/
theorem ExactLift.rational_coefficients (hU : ∀ i, ∃ q : ℚ, U i = q) (a d : Option V) :
    ∃ C : (s : c.simplices) → s.val → s.val → ℚ, ∀ W : MomentBlocks c.simplices,
      blockMoment W (probe a) (probe d) =
        ∑ s : c.simplices, ∑ i : s.val, ∑ j : s.val, W s i j * (C s i j : ℝ) := by
  choose y hy using c.rational_vertices hU
  let v (k : Option V) (s : c.simplices) (i : s.val) := k.elim 1 (y s i)
  have hv (k : Option V) (s : c.simplices) (i : s.val) :
      probe k i.val = (v k s i : ℝ) := by
    rw [hy s i]
    cases k <;> simp [probe,v,point]
  refine ⟨fun s i j => v a s i * v d s j,fun W => ?_⟩
  simp only [blockMoment,hv,Rat.cast_mul,mul_assoc]

end Minlp.AllocationSupport
