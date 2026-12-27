module

public import Minlp.EnergyCycle

@[expose] public section

/-!
# Sharpness of the energy cutoffs

On unit-weight edges the sum on any subset is its cardinality. A rectangle
has no six-edge subset, and every four-edge subset of a six-cycle gives
the second threshold 16. Thus each construction reaches one threshold
while remaining strictly below the other.
-/

noncomputable section
namespace Minlp.EnergyCycle
open Finset
open scoped Classical

variable {U V : Type*} {E : Finset (U × V)} {B : ℝ}

/-- A balanced point exactly at the budget, missed by the center and unit moves. -/
def Missed (E : Finset (U × V)) (B : ℝ) :=
  ∃ h, Balanced E h ∧ energy E (fun _ => 1) h = B ∧
    ¬ (h = 0 ∨ ∃ u v k l, Eligible E (fun _ => 1) B u v k l ∧ h = move u v k l)

private theorem missed_of_gt {h : U × V → ℤ} (bh : Balanced E h)
    (cost : energy E (fun _ => 1) h = B) (big : 4 < B) : Missed E B := by
  refine ⟨h,bh,cost,?_⟩
  rintro (rfl|⟨u,v,k,l,⟨hu,hk,sub,_⟩,rfl⟩)
  · simp [energy] at cost
    linarith
  · rw [energy_move hu hk sub] at cost
    simp only [charge] at cost
    linarith

variable {u v r : U} {k l m : V}

/-- At `4E₄` a double move becomes available. -/
theorem sharp_four (hu : u ≠ v) (hk : k ≠ l) :
    let E := ({u,v} : Finset U) ×ˢ {k,l}
    E.card = 4 ∧ Missed E 16 := by
  let E := ({u,v} : Finset U) ×ˢ {k,l}
  let g := move u v k l
  have b : Balanced E g := balanced_move hu hk Subset.rfl
  change E.card = 4 ∧ Missed E 16
  refine ⟨by rw [card_product,card_pair hu,card_pair hk],missed_of_gt (h := g+g) ?_ ?_
    (by norm_num)⟩
  · constructor
    · intro e he
      rw [Pi.add_apply,b.outside e he,add_zero]
    · intro i
      simp only [Pi.add_apply,sum_add_distrib,b.rows,add_zero]
    · intro j
      simp only [Pi.add_apply,sum_add_distrib,b.cols,add_zero]
  · rw [energy,sum_rectangle _ hu hk]
    norm_num [g,move,signPair,hu.symm,hk.symm]

/-- At `E₆` the alternating displacement around a six-cycle becomes available. -/
theorem sharp_six (hu : u ≠ v) (hv : v ≠ r) (hr : u ≠ r)
    (hk : k ≠ l) (hl : l ≠ m) (hm : k ≠ m) :
    let E : Finset (U × V) := {(u,k),(v,k),(v,l),(r,l),(r,m),(u,m)}
    E.card = 6 ∧ Missed E 6 := by
  let E : Finset (U × V) := {(u,k),(v,k),(v,l),(r,l),(r,m),(u,m)}
  let h : U × V → ℤ := fun e => if e ∈ E then
    (if e ∈ ({(u,k),(v,l),(r,m)} : Finset (U × V)) then 1 else -1) else 0
  have size : E.card = 6 := by
    simp [E,hu,hv,hr,hu.symm,hr.symm,hk,hl,hm]
  change E.card = 6 ∧ Missed E 6
  refine ⟨size,missed_of_gt (h := h) ?_ ?_ (by norm_num)⟩
  · constructor
    · intro e he
      simp [h,he]
    · intro i
      rw [sum_filter]
      simp [h,E,hu,hv,hr,hu.symm,hv.symm,hr.symm,hk,hl,hm,hk.symm,hl.symm,hm.symm]
      split_ifs <;> norm_num
    · intro j
      rw [sum_filter]
      simp [h,E,hu,hv,hr,hu.symm,hv.symm,hr.symm,hk,hl,hm,hk.symm,hl.symm,hm.symm]
      split_ifs <;> norm_num
  · unfold energy
    have one (e : U × V) (he : e ∈ E) : (1:ℝ) * (h e : ℝ)^2 = 1 := by
      simp only [h,ite_eq_left he]
      split <;> norm_num
    rw [sum_congr rfl one]
    simp [size]

end Minlp.EnergyCycle
