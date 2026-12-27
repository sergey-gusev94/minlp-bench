module

public import Minlp.ActivationCharts

@[expose] public section

/-!
# Certified masks for private components

For each lifted face with valid charts, retain one simultaneous minimizer.
This specializes the sign enumeration from the bounded-component argument
in `report/theory/indicator-activation-covers/details.tex` to actual box data.
-/

noncomputable section
namespace Minlp.ActivationCharts
open Finset ActivationCovers ActivationCovers.Components

variable {C : Type*} [Fintype C] {J : C → Type*}
  [∀ i, Fintype (J i)] [∀ i, DecidableEq (J i)] (P : ∀ i, Block (J i))

abbrev Masks (J : C → Type*) := ∀ i, Finset (J i)

def rows (b m : ℕ) := b * (2*m*4^m + 16^m)

def faces (b m : ℕ) := ∑ k ∈ range 6, 2^k * (rows b m).choose k

/-- An enumeration record includes the rational witnesses and rejected
sign extensions. The chart and test indices already account for padding. -/
structure Cover (m : ℕ) where
  table : C → Fin (4^m) → Chart 5 (2*m)
  ind : ∀ i, Fin (4^m) → Finset (J i)
  rat : ∀ i j, ActivationFaces.RationalChart (table i j)
  linear : ∀ b j k i, 2 ≤ i.val → ((table b j).test k).slope i = 0
  sound : ∀ i h j, Valid (table i j) (lift h) →
    (table i j).cost.eval (lift h) = (P i).value h (ind i j)
  complete : ∀ i h A, ∃ j, Valid (table i j) (lift h) ∧ ind i j = A
  record : ActivationFaces.Record table

theorem cover_exists {m : ℕ} (hm : ∀ i, Fintype.card (J i) ≤ m) : Nonempty (Cover P m) := by
  choose table ind rat linear sound complete using fun i => (P i).chart_table (hm i)
  obtain ⟨v⟩ := ActivationFaces.record_exists table rat
  exact ⟨⟨table,ind,rat,linear,sound,complete,v⟩⟩

namespace Cover
variable {P} {m : ℕ} (v : Cover P m)

def masks : Finset (Masks J) := v.record.masks v.ind

private theorem size (n : ℕ) : 4^n * (2*n + 4^n) = 2*n*4^n + 16^n := by
  rw [Nat.mul_add, ← mul_pow, Nat.mul_comm (4^n) (2*n), show (4:ℕ) * 4 = 16 by rfl]

theorem mask_count : v.masks.card ≤ faces (Fintype.card C) m := by
  simpa only [masks, faces, rows, Fintype.card_fin, size] using v.record.mask_count v.ind

theorem test_count : v.record.tests ≤ rows (Fintype.card C) m * (faces (Fintype.card C) m * 3) := by
  classical
  simpa only [faces, rows, Index, Fintype.card_prod, Fintype.card_sum,
    Fintype.card_fin, size] using v.record.test_count

theorem optimal (h : Plane) :
    ∃ A ∈ v.masks, ∀ i B, (P i).value h (A i) ≤ (P i).value h B := by
  refine v.record.mask_cover v.ind lift (fun i => (P i).value) Set.univ
    (fun x _ i j hj => (v.sound i x j hj).ge) ?_ h (Set.mem_univ h)
  intro x _ i A
  obtain ⟨j,hj,rfl⟩ := v.complete i x A
  exact ⟨j,hj,rfl,(v.sound i x j hj).le⟩

end Cover

variable {I : Type*} [Fintype I] [DecidableEq I] (B : Block I)

theorem Block.attained (h : Plane) (A : Finset I) :
    IsLeast (B.objective h A '' Set.Icc (B.lower A) (B.upper A)) (B.value h A) := by
  obtain ⟨s,hs,rfl⟩ := B.complete h A
  obtain ⟨hx,he⟩ := B.sound s h hs
  refine ⟨⟨_,hx,he⟩,?_⟩
  rintro _ ⟨x,hx',rfl⟩
  have hc : Continuous (B.objective h (Block.mask s.val)) := by
    unfold Block.objective cost
    fun_prop
  exact csInf_le (isCompact_Icc.image hc).bddBelow ⟨x,hx',rfl⟩

end Minlp.ActivationCharts
