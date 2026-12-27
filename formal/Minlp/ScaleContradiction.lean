module

public import Minlp.ScaleAsymptotic
public import Minlp.ScaleBasis
public import Minlp.ScaleContradictionLimit
public import Minlp.ScaleFunctional
public import Minlp.ScalePositive
public import Minlp.ScaleProject
public import Minlp.ScaleWeight

@[expose] public section

/-!
# A finite-dimensional obstruction to a semidefinite lift

For each proposed space of Gram factors, separate the form from sums
of squares on a finite family of rational characters. The growth map
transfers this separation to sequences. Only the constant and the
pair products of the basis and coordinate sequences need limits.
-/

noncomputable section
namespace Minlp.Scale
open Filter Topology

variable {D : Type} [Fintype D] [DecidableEq D]
  {A : D → D → ℝ} {b : D} {x : D → Seq}

/-- No single finite-dimensional space of sequences can certify all
positive rescalings of a forbidden form by sums of squares. -/
theorem obstruction (ha : Forbidden A) (hx : Scales b x)
    (V : Submodule ℝ Seq) [FiniteDimensional ℝ V] :
    ∃ (F : Seq →ₗ[ℝ] ℝ) (c : D → ℝ), 0 < F 1 ∧
      (∀ v ∈ V, 0 ≤ F (v * v)) ∧ (∀ i, 0 < c i) ∧
      (∑ i, ∑ j, A i j * c i * c j * F (x i * x j)) < 0 := by
  obtain ⟨k, ⟨a⟩⟩ := adapted V
  obtain ⟨P, hp, hinj⟩ := hx.project a.inj
  obtain ⟨M, hzero, hneg, hpd⟩ := exists_functional ha b hinj
  let xv (p : D × D) := x p.1 * x p.2
  let av (p : Fin k × Fin k) := a.v p.1 * a.v p.2
  let S : Set Seq := insert 1 (Set.range xv ∪ Set.range av)
  have hs : S.Finite := ((Set.finite_range xv).union (Set.finite_range av)).insert _
  let W := Submodule.span ℝ S
  let : FiniteDimensional ℝ W := FiniteDimensional.span_of_finite ℝ hs
  obtain ⟨F, kill, lim⟩ := asymptotic W (M ∘ P)
  apply hx.select V F M hzero hneg
  · apply a.eventually_nonneg F kill _ hpd
    intro i j
    have mem : a.v i * a.v j ∈ W :=
      Submodule.subset_span (Set.mem_insert_of_mem _ (.inr ⟨(i, j), rfl⟩))
    simpa only [Function.comp_apply, wt_mul (a.nz i) (a.nz j), map_add, Matrix.of_apply]
      using lim _ mem ((a.nz i).mul (a.nz j))
  · have mem : (1 : Seq) ∈ W := Submodule.subset_span (Set.mem_insert _ _)
    simpa only [Function.comp_apply, wt_one, map_zero, Pi.one_apply, div_one]
      using lim _ mem nz_one
  · intro i j
    have nz (l : D) : NZ (x l) := (hx.pos l).mono fun _ h => h.ne'
    have mem : x i * x j ∈ W :=
      Submodule.subset_span (Set.mem_insert_of_mem _ (.inl ⟨(i, j), rfl⟩))
    simpa only [Function.comp_apply, wt_mul (nz i) (nz j), map_add, hp]
      using lim _ mem ((nz i).mul (nz j))

end Minlp.Scale
