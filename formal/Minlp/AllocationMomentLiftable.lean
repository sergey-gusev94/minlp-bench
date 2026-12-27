module

public import Minlp.AllocationMoment
public import Minlp.SignedLiftClosure
public import Mathlib.LinearAlgebra.Matrix.Reindex

@[expose] public section

/-!
# The allocation moment projection is a finite semidefinite lift

Reindexing handles arbitrary finite vertex sets. The mass, means, edge
products and square bounds are affine in the blocks and the output tuple.
This result concerns the formulation itself in every block size. Exactness
for blocks of order at most four is proved in `AllocationMomentDNN`.
-/

noncomputable section

namespace Minlp.AllocationPath.Liftable

variable {X I : Type*} [Finite I] [AddCommGroup X] [Module ℝ X] [FiniteDimensional ℝ X]

/-- A single affine positive semidefinite constraint with any finite index type. -/
theorem psd (A : X →ᵃ[ℝ] Matrix I I ℝ) : Liftable {x | (A x).PosSemidef} := by
  let _ := Fintype.ofFinite I
  let e := Fintype.equivFin I
  let B := (Matrix.reindexLinearEquiv ℝ ℝ e e).toLinearMap.toAffineMap.comp A
  have h := of_system (fun _ : Unit => Fintype.card I) (fun _ => B)
    (0 : X →ᵃ[ℝ] ℝ) (AffineMap.id ℝ X)
  have test (x : X) : (B x).PosSemidef ↔ (A x).PosSemidef :=
    Matrix.posSemidef_submatrix_equiv e.symm
  simpa [test] using h

theorem doubly_nonnegative (A : X →ᵃ[ℝ] Matrix I I ℝ) :
    Liftable {x | (A x).PosSemidef ∧ ∀ i j, 0 ≤ A x i j} := by
  refine and (psd A) (all fun i => all fun j => ?_)
  exact nonneg ((Matrix.entryLinearMap ℝ ℝ i j).toAffineMap.comp A)

end Minlp.AllocationPath.Liftable

namespace Minlp.AllocationSupport

open AllocationPath (Liftable)

variable {V L : Type*} {C : Finset (Finset (V → ℝ))}

/-- Each moment entry is a linear functional of the matrix tuple. -/
def blockMomentLinear (C : Finset (Finset (V → ℝ))) (f g : (V → ℝ) → ℝ) :
    MomentBlocks C →ₗ[ℝ] ℝ where
  toFun W := blockMoment W f g
  map_add' W Z := by
    simp only [blockMoment, Pi.add_apply, Matrix.add_apply, add_mul, Finset.sum_add_distrib]
  map_smul' a W := by
    simp only [blockMoment, Pi.smul_apply, Matrix.smul_apply, RingHom.id_apply, smul_eq_mul,
      mul_assoc, Finset.mul_sum]

private def coord {I : Type*} (i : I) : (I → ℝ) →ᵃ[ℝ] ℝ := AffineMap.proj i

/-- The projection has a finite semidefinite lift even for empty families
of blocks, edges or hypographs. -/
theorem liftable_momentSDP [Finite V] [Finite L] (C : Finset (Finset (V → ℝ)))
    (E : V → V → Prop) (ℓ : L → V) : Liftable (momentSDP C E ℓ) := by
  let X := MomentBlocks C × Moments ℝ L E
  let p : X →ᵃ[ℝ] Moments ℝ L E := AffineMap.snd
  let A (s : C) : X →ᵃ[ℝ] Matrix s.val s.val ℝ :=
    (AffineMap.proj (P := fun i : C => Matrix i.val i.val ℝ) s).comp AffineMap.fst
  let m (f g : (V → ℝ) → ℝ) : X →ᵃ[ℝ] ℝ :=
    (blockMomentLinear C f g).toAffineMap.comp AffineMap.fst
  have hm : Liftable {z : X | MomentRows z.1 E ℓ z.2} := by
    unfold MomentRows
    refine Liftable.and (Liftable.eq (m 1 1) (AffineMap.const ℝ X 1))
      (Liftable.and (Liftable.all fun i => ?_)
        (Liftable.and (Liftable.all fun e => ?_) (Liftable.all fun j => ?_)))
    · exact Liftable.eq (m (fun x => x i) 1) ((coord i).comp (AffineMap.fst.comp p))
    · exact Liftable.eq (m (fun x => x e.val.1) (fun x => x e.val.2))
        ((coord e).comp (AffineMap.fst.comp (AffineMap.snd.comp p)))
    · exact Liftable.le ((coord j).comp (AffineMap.snd.comp (AffineMap.snd.comp p)))
        (m (fun x => x (ℓ j)) (fun x => x (ℓ j)))
  have h := (Liftable.and (Liftable.all fun s => Liftable.doubly_nonnegative (A s)) hm).image p
  convert h using 1
  ext y
  constructor
  · rintro ⟨W, hw, hy⟩
    exact ⟨(W, y), ⟨hw, hy⟩, rfl⟩
  · rintro ⟨⟨W, y⟩, ⟨hw, hy⟩, rfl⟩
    exact ⟨W, hw, hy⟩

end Minlp.AllocationSupport
