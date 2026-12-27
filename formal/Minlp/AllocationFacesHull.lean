module

public import Minlp.AllocationFaces

@[expose] public section

/-!
# Closed faces generate the allocation hull

The closed faces permit additional coordinates to meet bounds. The cap
of two on an uncapped support is redundant under conservation.
-/

open Finset

namespace Minlp.AllocationSupport

variable {V K W L : Type*} [Fintype V] [DecidableEq V] [Field K] [LinearOrder K]
  [IsStrictOrderedRing K] [AddCommGroup W] [Module K W]
  (A : (V → K) →ₗ[K] W) (b : W) (E : V → V → Prop) (ℓ : L → V)

theorem capped_faces_hull (U : V → K) (color : V → Bool)
    (hc : ∀ i j, E i j → color i ≠ color j) (k : ℕ) (hU : ∀ i, 0 ≤ U i)
    (hcap : ∀ x, A x = b → Box U x → (active U x).card ≤ k) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ Box U x)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∃ p ∈ faces A E k,
      x ∈ Set.Icc (faceLower U p.1) (faceUpper U p.1 p.2))) := by
  apply Set.Subset.antisymm
  · rw [terminal_hull]
    apply convexHull_mono
    rintro _ ⟨x,t,⟨hA,hx,had⟩,ht,rfl⟩
    refine ⟨x,t,⟨hA,⟨active U x,free U x⟩,?_,mem_closed_face hx⟩,ht,rfl⟩
    refine (mem_faces color hc).mpr ⟨hcap x hA hx, had, disjoint_left.mpr ?_⟩
    intro i hi h
    exact (mem_free.mp h).2.ne (mem_filter.mp hi).2
  apply convexHull_mono
  rintro _ ⟨x,t,⟨hA,p,_,hx⟩,ht,rfl⟩
  exact ⟨x,t,⟨hA,face_box hx hU⟩,ht,rfl⟩

theorem uncapped_list_hull (hmass : ∀ x, A x = b → (∑ i, x i) = 1)
    (family : Finset (Finset V)) (enough : ∀ S, Admissible A E S → S ∈ family) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∃ F ∈ family,
      x ∈ Set.Icc (0 : V → K) (faceUpper (fun _ => 2) ∅ F))) := by
  apply Set.Subset.antisymm
  · rw [uncapped_reduction A b E ℓ hmass (· ∈ family) enough]
    apply convexHull_mono
    rintro _ ⟨x,t,⟨hA,hx,mem⟩,ht,rfl⟩
    refine ⟨x,t,⟨hA,support x,mem,hx,?_⟩,ht,rfl⟩
    intro i
    rcases (hx i).eq_or_lt with eq | pos
    · simp [faceUpper,support,← eq]
    have le := single_le_sum (f := x) (fun j _ => hx j) (mem_univ i)
    rw [hmass x hA] at le
    simpa [faceUpper,support,pos] using le.trans (one_le_two (α := K))
  apply convexHull_mono
  rintro _ ⟨x,t,⟨hA,F,_,hx⟩,ht,rfl⟩
  exact ⟨x,t,⟨hA,hx.1⟩,ht,rfl⟩

theorem uncapped_slices_hull (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∃ F ∈ slices A E,
      x ∈ Set.Icc (0 : V → K) (faceUpper (fun _ => 2) ∅ F))) :=
  uncapped_list_hull A b E ℓ hmass (slices A E) fun _ => (mem_slices color hc).mpr

end Minlp.AllocationSupport
