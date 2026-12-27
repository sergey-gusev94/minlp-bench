module

public import Minlp.LeafMatrixDefs
public import Minlp.SignedSmall

@[expose] public section

/-!
# Semidefinite lift of the joint moment relaxation

Combine a lift for the leaf moments with the joint matrix and
the affine constraints on observed coordinates. The leaf block is shared
with the cube lift even though its mixed entries are projected out.
-/

noncomputable section
namespace Minlp.Leaf
open AllocationPath (Liftable)

variable {m : ℕ}

private def linearL : Data m →ᵃ[ℝ] X m :=
  AffineMap.fst.comp (AffineMap.snd.comp (AffineMap.snd.comp AffineMap.snd))

private def linearD : Data m →ᵃ[ℝ] X m :=
  AffineMap.snd.comp (AffineMap.snd.comp (AffineMap.snd.comp
    (AffineMap.snd.comp AffineMap.snd)))

private theorem rows_liftable : Liftable {z : Data m | Rows z} := by
  let one : Data m →ᵃ[ℝ] ℝ := AffineMap.const ℝ (Data m) 1
  let mean : Data m →ᵃ[ℝ] ℝ := AffineMap.fst.comp AffineMap.snd
  let sq : Data m →ᵃ[ℝ] ℝ := AffineMap.fst.comp (AffineMap.snd.comp AffineMap.snd)
  let mixed : Data m →ᵃ[ℝ] X m := AffineMap.fst.comp (AffineMap.snd.comp
    (AffineMap.snd.comp (AffineMap.snd.comp AffineMap.snd)))
  let atI (i : Fin m) : X m →ᵃ[ℝ] ℝ := AffineMap.proj i
  have rows (z : Data m) : Rows z ↔ c z = 1 ∧ a z ≤ b z ∧ (∀ i, d z i ≤ l z i) ∧
      (∀ i, 0 ≤ k z i) ∧ (∀ i, k z i ≤ b z) ∧ (∀ i, k z i ≤ l z i) ∧
      ∀ i, 0 ≤ 1 - b z - l z i + k z i :=
    ⟨fun h => ⟨h.one,h.center,h.leaf,h.low,h.upper₁,h.upper₂,h.high⟩,
     fun ⟨e,m,s,g,r,u,h⟩ => ⟨e,m,s,g,r,u,h⟩⟩
  simp only [rows]
  refine Liftable.and (Liftable.eq AffineMap.fst one) (Liftable.and (Liftable.le sq mean)
    (Liftable.and (Liftable.all fun i => ?_) (Liftable.and (Liftable.all fun i => ?_)
      (Liftable.and (Liftable.all fun i => ?_) (Liftable.and (Liftable.all fun i => ?_)
        (Liftable.all fun i => ?_))))))
  · exact Liftable.le ((atI i).comp linearD) ((atI i).comp linearL)
  · exact Liftable.nonneg ((atI i).comp mixed)
  · exact Liftable.le ((atI i).comp mixed) mean
  · exact Liftable.le ((atI i).comp mixed) ((atI i).comp linearL)
  · exact Liftable.nonneg (one - mean - (atI i).comp linearL + (atI i).comp mixed)

/-- The entire relaxation is an affine image of a finite semidefinite system. -/
theorem liftable_of_moments (hm : Liftable (SignedGraph.moments (Fin m))) :
    Liftable (relax (m := m)) := by
  let W := Data m × SignedGraph.Point (Fin m)
  let z : W →ᵃ[ℝ] Data m := AffineMap.fst
  let u : W →ᵃ[ℝ] SignedGraph.Point (Fin m) := AffineMap.snd
  have h : Liftable {w : W | Rows w.1 ∧ w.2 ∈ SignedGraph.moments (Fin m) ∧
      w.2.1 = l w.1 ∧ w.2.2.2 = d w.1 ∧ (joint w.1 w.2).PosSemidef} := by
    refine Liftable.and (rows_liftable.preimage z)
      (Liftable.and (hm.preimage u)
        (Liftable.and ?_ (Liftable.and ?_ (Liftable.psd jointLinear.toAffineMap))))
    · exact Liftable.eq (AffineMap.fst.comp u) (linearL.comp z)
    · exact Liftable.eq (AffineMap.snd.comp (AffineMap.snd.comp u)) (linearD.comp z)
  convert h.image z using 1
  ext x
  constructor
  · rintro ⟨hr,y,hy,hl,hd,hm⟩
    exact ⟨(x,y),⟨hr,hy,hl,hd,hm⟩,rfl⟩
  · rintro ⟨⟨x,y⟩,⟨hr,hy,hl,hd,hm⟩,rfl⟩
    exact ⟨hr,y,hy,hl,hd,hm⟩

theorem liftable_relax : Liftable (relax (m := 3)) :=
  liftable_of_moments (SignedGraph.moments_small (by simp))

end Minlp.Leaf
