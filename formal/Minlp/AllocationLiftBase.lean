module

public import Minlp.AllocationFacesHull
public import Minlp.AllocationSimplex
public import Minlp.AllocationMomentDNN

@[expose] public section

/-!
# Exact lifts from listed allocation faces

The lift records the number and order of the blocks. Every block also
retains a common face for its vertices. This controls sparsity and lets
rational data be handled separately.
-/

namespace Minlp.AllocationSupport
open Finset Module
noncomputable section

variable {V W L I : Type*} [Fintype V] [DecidableEq V] [AddCommGroup W] [Module ℝ W]

/-- Each simplex yields one semidefinite block. There are at most `N`
blocks of order at most `r+1`, each using at most `H` allocation coordinates. -/
structure ExactLift (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (U : V → ℝ)
    (P : (V → ℝ) → Prop) (E : V → V → Prop) (ℓ : L → V) (r N H : ℕ)
    extends SimplexCover P E ℓ r N where
  exact_hull : convexHull ℝ (atoms E ℓ P) = momentSDP simplices E ℓ
  face : ∀ s ∈ simplices, ∃ T F : Finset V, T.card + F.card ≤ H ∧
    ∀ x ∈ s, x ∈ Set.extremePoints ℝ {y | A y = b ∧
      y ∈ Set.Icc (faceLower U T) (faceUpper U T F)}

variable {A : (V → ℝ) →ₗ[ℝ] W} {b : W} {U : V → ℝ} {P : (V → ℝ) → Prop}
  {E : V → V → Prop} {ℓ : L → V} {r N H : ℕ}

omit [Fintype V] in
/-- All coefficient rows involving a coordinate outside the block's
support vanish on that block, even on faces with active upper bounds. -/
theorem ExactLift.sparse (c : ExactLift A b U P E ℓ r N H) (s : Finset (V → ℝ))
    (hs : s ∈ c.simplices) :
    ∃ D : Finset V, D.card ≤ H ∧ ∀ x ∈ s, ∀ i ∉ D, x i = 0 := by
  obtain ⟨T,F,hcard,hface⟩ := c.face s hs
  refine ⟨T ∪ F,(card_union_le _ _).trans hcard,fun x hx i hi => ?_⟩
  have h := (hface x hx).1.2
  rw [mem_union] at hi
  exact le_antisymm (by simpa [faceUpper,hi] using h.2 i)
    (by simpa [faceLower,not_or.mp hi |>.1] using h.1 i)

private theorem from_list (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (U : V → ℝ)
    (P : (V → ℝ) → Prop) (E : V → V → Prop) (ℓ : L → V)
    (D : Finset I) (T F : I → Finset V) (r k n N : ℕ)
    (hr : r ≤ 3) (count : D.card ≤ N) (active : ∀ i ∈ D, (T i).card ≤ k)
    (bounds : ∀ i ∈ D, (F i).card ≤ n ∧ finrank ℝ (LinearMap.ker (columns A (F i))) ≤ r)
    (conv : Convex ℝ {x | P x})
    (valid : ∀ i ∈ D, ∀ x, A x = b →
      x ∈ Set.Icc (faceLower U (T i)) (faceUpper U (T i) (F i)) → P x)
    (hull : convexHull ℝ (atoms E ℓ P) = convexHull ℝ (atoms E ℓ
      (fun x => A x = b ∧ ∃ i ∈ D,
        x ∈ Set.Icc (faceLower U (T i)) (faceUpper U (T i) (F i))))) :
    Nonempty (ExactLift A b U P E ℓ r (N * choices (3^n) (r+1)) (k+n)) := by
  obtain ⟨c,hc⟩ := simplex_cover_extreme A b E ℓ P D F (fun i => faceLower U (T i))
    (fun i => faceUpper U (T i) (F i)) r n N count bounds
    (fun i _ => face_fixed U (T i) (F i)) conv valid hull
  refine ⟨⟨c,c.moment_lift hr,fun s hs => ?_⟩⟩
  obtain ⟨i,hi,h⟩ := hc s hs
  exact ⟨T i,F i,Nat.add_le_add (active i hi) (bounds i hi).1,h⟩

omit [Fintype V] [DecidableEq V] in
private theorem convex_slice (A : (V → ℝ) →ₗ[ℝ] W) (b : W)
    {S : Set (V → ℝ)} (hs : Convex ℝ S) :
    Convex ℝ {x | A x = b ∧ x ∈ S} := by
  rintro x ⟨hx,hx'⟩ y ⟨hy,hy'⟩ a c ha hc hs'
  exact ⟨by rw [map_add,map_smul,map_smul,hx,hy,← add_smul,hs',one_smul],
    hs hx' hy' ha hc hs'⟩

/-- Capped bipartite lift with an arbitrary upper bound on the number of
active caps. The number of vertices is always a valid choice of `k`. -/
theorem capped_lift (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (E : V → V → Prop)
    (ℓ : L → V) (U : V → ℝ) (color : V → Bool)
    (hc : ∀ i j, E i j → color i ≠ color j)
    (hr : finrank ℝ (LinearMap.range A) ≤ 3) (k : ℕ) (hU : ∀ i, 0 ≤ U i)
    (hcap : ∀ x, A x = b → Box U x → (active U x).card ≤ k) :
    let d := finrank ℝ (LinearMap.range A)
    Nonempty (ExactLift A b U (fun x => A x = b ∧ Box U x) E ℓ d
      (choices (Fintype.card V) k * choices (Fintype.card V + (edges E).card) d *
        choices (3^(2*d)) (d+1)) (k+2*d)) := by
  have hconv : Convex ℝ {x | Box U x} := by
    have he : {x | Box U x} = Set.Icc (0 : V → ℝ) U := by
      ext x
      exact forall_and
    rw [he]
    exact convex_Icc _ _
  exact from_list A b U _ E ℓ (faces A E k) Prod.fst Prod.snd _ k _ _ hr
    (card_faces A E k) (fun _ hp => ((mem_faces color hc).mp hp).1)
    (fun _ hp => face_bounds color hc hp) (convex_slice A b hconv)
    (fun _ _ _ hx hu => ⟨hx,face_box hu hU⟩)
    (capped_faces_hull A b E ℓ U color hc k hU hcap)

/-- A uniform cap of two is strictly above every feasible coordinate
by conservation. No upper-active sets need to be enumerated. -/
theorem uncapped_lift_of_list (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (E : V → V → Prop)
    (ℓ : L → V) (hmass : ∀ x, A x = b → (∑ i, x i) = 1)
    (D : Finset (Finset V)) (r n N : ℕ) (hr : r ≤ 3) (count : D.card ≤ N)
    (bounds : ∀ S ∈ D, S.card ≤ n ∧ finrank ℝ (LinearMap.ker (columns A S)) ≤ r)
    (enough : ∀ S, Admissible A E S → S ∈ D) :
    Nonempty (ExactLift A b (fun _ => 2) (fun x => A x = b ∧ ∀ i, 0 ≤ x i)
      E ℓ r (N * choices (3^n) (r+1)) n) := by
  have he : faceLower (fun _ : V => (2 : ℝ)) ∅ = 0 := by ext; simp [faceLower]
  have h := from_list A b (fun _ => 2) (fun x => A x = b ∧ ∀ i, 0 ≤ x i) E ℓ
    D (fun _ => ∅) id r 0 n N hr count (by simp) bounds
    (convex_slice A b (convex_Ici (0 : V → ℝ)))
    (fun _ _ _ hx hu => ⟨hx,by rw [he] at hu; exact hu.1⟩)
    (by simp only [he,id_eq]; exact uncapped_list_hull A b E ℓ hmass D enough)
  rwa [zero_add] at h

end
end Minlp.AllocationSupport
