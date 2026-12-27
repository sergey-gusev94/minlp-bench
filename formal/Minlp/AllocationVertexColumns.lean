module

public import Minlp.AllocationVertex
public import Minlp.AllocationFaces

@[expose] public section

/-!
# Independent column systems for allocation vertices

The capped case uses strictly free columns. Under conservation, the
uncapped case only needs the positive support. There are at most two
choices per coordinate then, since no upper bound is needed.
-/

namespace Minlp.AllocationSupport
open Finset

variable {V W : Type*} [Fintype V] [AddCommGroup W] [Module ℝ W]
    (A : (V → ℝ) →ₗ[ℝ] W) (b : W)

omit [Fintype V] in
theorem pinned_iff_columns {x l u : V → ℝ} (hx : A x = b) (S : Finset V)
    (fixed : ∀ i, i ∉ S ↔ x i = l i ∨ x i = u i) :
    pinned A b l u x ↔ Function.Injective (columns A S) := by
  classical
  rw [pinned_iff A b l u hx]
  have outside (v : S → ℝ) (i : V) (hi : i ∉ S) :
      Function.extend (fun j : S => (j : V)) v 0 i = 0 := by
    rw [Function.extend_apply' _ _ _ (by simpa using hi)]
    rfl
  constructor
  · intro h
    apply (LinearMap.ker_eq_bot).mp
    rw [eq_bot_iff]
    intro v hv
    have zero := h (Function.extend (fun j : S => (j : V)) v 0) hv
      (fun i hi => outside v i ((fixed i).mpr hi))
    apply (Submodule.mem_bot ℝ).mpr
    funext j
    exact (Subtype.val_injective.extend_apply v 0 j).symm.trans (congrFun zero j)
  · intro inj d hd hz
    let v (j : S) := d j
    have eq : Function.extend (fun j : S => (j : V)) v 0 = d := by
      funext i
      by_cases hi : i ∈ S
      · exact Subtype.val_injective.extend_apply v 0 ⟨i, hi⟩
      exact (outside v i hi).trans (hz i ((fixed i).mp hi)).symm
    have zero : v = 0 := inj (by
      rw [map_zero]
      change A (Function.extend (fun j : S => (j : V)) v 0) = 0
      rw [eq, hd])
    funext i
    by_cases hi : i ∈ S
    · exact congrFun zero ⟨i, hi⟩
    exact hz i ((fixed i).mp hi)

variable [DecidableEq V]

/-- On a closed capped face, every coordinate outside the potentially
free set is already at one of its original bounds. -/
theorem capped_vertex_iff (U : V → ℝ) (hU : ∀ i, 0 ≤ U i) (T F : Finset V)
    {x : V → ℝ} (hx : A x = b)
    (hb : x ∈ Set.Icc (faceLower U T) (faceUpper U T F)) :
    x ∈ Set.extremePoints ℝ {y | A y = b ∧ y ∈ Set.Icc (faceLower U T) (faceUpper U T F)} ↔
      Function.Injective (columns A (free U x)) := by
  rw [face_extreme_iff, and_iff_right hx, and_iff_right hb]
  refine pinned_iff_columns A b hx _ ?_
  intro i
  have h := face_box hb hU i
  have lo := hb.1 i
  have hi := hb.2 i
  rw [mem_free]
  simp only [faceLower, faceUpper] at lo hi ⊢
  split_ifs at lo hi ⊢ <;> grind

/-- The nonnegative slice supported in F. -/
def allocationSlice (F : Finset V) : Set (V → ℝ) :=
  {x | A x = b ∧ (∀ i, 0 ≤ x i) ∧ support x ⊆ F}

variable (mass : ∀ x, A x = b → (∑ i, x i) = 1)
include mass

omit [DecidableEq V] in
private theorem below_two {x : V → ℝ} (hx : A x = b) (hn : ∀ i, 0 ≤ x i) (i : V) :
    x i < 2 := by
  have h := single_le_sum (f := x) (fun j _ => hn j) (mem_univ i)
  rw [mass x hx] at h
  exact h.trans_lt one_lt_two

theorem allocationSlice_eq (F : Finset V) :
    allocationSlice A b F =
      {x | A x = b ∧ x ∈ Set.Icc (0 : V → ℝ) (faceUpper (fun _ => 2) ∅ F)} := by
  ext x
  constructor
  · rintro ⟨hx, hn, hs⟩
    refine ⟨hx, hn, fun i => ?_⟩
    rcases (hn i).eq_or_lt with hi|hi
    · simp [faceUpper, ← hi]; split <;> simp
    have mem := hs (mem_filter.mpr ⟨mem_univ _, hi⟩)
    simpa [faceUpper, mem] using (below_two A b mass hx hn i).le
  · rintro ⟨hx, lo, hi⟩
    refine ⟨hx, lo, fun i h => ?_⟩
    by_contra no
    exact (mem_filter.mp h).2.not_ge (by simpa [faceUpper, no] using hi i)

/-- For the uncapped slice, the positive support indexes exactly the
columns that must be independent. -/
theorem uncapped_vertex_iff (F : Finset V) {x : V → ℝ} (hx : x ∈ allocationSlice A b F) :
    x ∈ (allocationSlice A b F).extremePoints ℝ ↔
      Function.Injective (columns A (support x)) := by
  have hb := (show x ∈ {y | A y = b ∧ y ∈ Set.Icc (0 : V → ℝ)
      (faceUpper (fun _ => 2) ∅ F)} by rwa [← allocationSlice_eq A b mass])
  rw [allocationSlice_eq A b mass, face_extreme_iff, and_iff_right hb.1, and_iff_right hb.2]
  refine pinned_iff_columns A b hx.1 _ fun i => ?_
  have small := below_two A b mass hx.1 hx.2.1 i
  simp only [support, mem_filter, mem_univ, true_and, Pi.zero_apply, faceUpper]
  split <;> grind [hx.2.1 i]

/-- Only the support has to be enumerated in an uncapped slice. Every
feasible allocation belongs to the convex hull of this finite vertex list. -/
theorem uncapped_vertex_list (F : Finset V) :
    ∃ R : Finset (V → ℝ), R.card ≤ 2 ^ F.card ∧
      (R : Set (V → ℝ)) = (allocationSlice A b F).extremePoints ℝ ∧
      convexHull ℝ (R : Set (V → ℝ)) = allocationSlice A b F := by
  classical
  let upper := faceUpper (fun _ : V => (2 : ℝ)) ∅ F
  obtain ⟨R, _, he, hh⟩ := vertex_list A b 0 upper F (fun i hi => by simp [upper, faceUpper, hi])
  have eq : allocationSlice A b F = {x | A x = b ∧ x ∈ Set.Icc 0 upper} :=
    allocationSlice_eq A b mass F
  refine ⟨R, ?_, by rw [eq]; exact he, hh.trans eq.symm⟩
  have mem (x : V → ℝ) (hx : x ∈ (R : Set (V → ℝ))) : x ∈ allocationSlice A b F := by
    rw [eq]
    exact extremePoints_subset (he ▸ hx)
  have inj : Set.InjOn support (R : Set (V → ℝ)) := by
    intro x hx y hy hs
    have pin := ((face_extreme_iff A b 0 upper x).mp (he ▸ hx)).2.2
    have bx := mem x hx
    have by' := mem y hy
    symm
    refine pin y by'.1 fun i hi => ?_
    have zero : x i = 0 := by
      have lt := below_two A b mass bx.1 bx.2.1 i
      simp only [Pi.zero_apply, upper, faceUpper] at hi
      split_ifs at hi <;> grind
    rw [zero]
    refine le_antisymm (le_of_not_gt fun h => ?_) (by'.2.1 i)
    have hm : i ∈ support x := hs.symm ▸ (show i ∈ support y from mem_filter.mpr ⟨mem_univ _, h⟩)
    exact (mem_filter.mp hm).2.ne' zero
  have sub : R.image support ⊆ F.powerset := by
    intro S hS
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hS
    exact mem_powerset.mpr (mem x hx).2.2
  rw [← card_image_of_injOn inj, ← card_powerset]
  exact card_le_card sub

end Minlp.AllocationSupport
