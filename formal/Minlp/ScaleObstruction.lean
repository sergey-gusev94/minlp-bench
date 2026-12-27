module

public import Minlp.ScaleContradiction
public import Minlp.ScaleGram
public import Minlp.ScaleProblem

@[expose] public section

/-!
# Nonliftability from rescaled valid inequalities

This proof uses only real sequences. A lift provides a finite-dimensional
space of Gram entries for any chosen sequence of feasible points. Applying a
linear functional positive on their squares preserves the matrix constraints
and hence every valid affine inequality.

The obstruction chooses sequences with independent logarithmic growth
classes. The space of Gram entries has a basis with pairwise distinct
classes after quotienting out sequences vanishing along the ultrafilter.
Project those classes to rational exponents, preserving their distinctness
and the prescribed coordinate exponents. Separation from squares on this
finite set of monomials gives a positive definite matrix. Matching its
entries to leading terms makes the sequence functional positive on every
Gram square while sending one rescaled inequality to a negative value.
-/

namespace Minlp.Scale

open AllocationPath

theorem Obstruction.not_liftable {D E : Type} [Fintype D] [DecidableEq D]
    [AddCommGroup E] [Module ℝ E] {S : Set E} {A : D → D → ℝ} {b : D}
    (w : Obstruction A b S) (ha : Forbidden A) : ¬ Liftable S := by
  intro h
  obtain ⟨V, hV, preserve⟩ := lift_preserves h w.z w.mem
  obtain ⟨F, c, unit, squares, pos, neg⟩ := obstruction ha w.scales V
  obtain ⟨g, valid, row⟩ := w.rows c pos
  apply neg.not_ge
  rw [← map_form F A w.x c]
  simpa only [row] using preserve F unit squares g valid

end Minlp.Scale
