module

public import Minlp.BudgetBitWorkBound
public import Minlp.BudgetSearchSupport

@[expose] public section

/-!
# Directional optimization over the joint moment hull

An input direction is given by its coordinate coefficients. The number
of weight classes for that direction is bounded by the total number of
different weights. Besides the optimizer and value, we can return all
first moments, squares and center-leaf products at polynomial extra cost.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.BudgetStar.Model.BitWork

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {M : Model ι} {b : ℕ}
local notation "N" => Fintype.card ι

omit [DecidableEq ι] in
/-- An explicit constant in the cell estimate, valid also when one
of the two sets of leaves is empty. -/
theorem cell_shape (M : Model ι) :
    let p := M.positive.card
    let m := M.nonpos.card
    M.cellBound ≤ 4*(p^2+(p+1)*(m^2+1)) := by
  intro p m
  have h : M.verticals.card ≤ m^2 := M.verticals_card.trans (Nat.choose_le_pow _ _)
  have h' : M.cellBound ≤ 1+m^2+2*p+(2*p)^2+2*p*m^2 :=
    Nat.add_le_add (Nat.add_le_add (Nat.add_le_add_right (Nat.add_le_add_left h 1) _)
      (Nat.choose_le_pow _ _)) (Nat.mul_le_mul_left _ h)
  exact h'.trans (by ring_nf; omega)

variable (φ : (MomentIndex ι → ℝ) →ₗ[ℝ] ℝ)

omit [Fintype ι] in
theorem direction_data (d : M.InputBound b) (hr : ∀ i, Encoded b (coefficient φ i)) :
    (M.direction φ).InputBound b :=
  ⟨d.L,d.U,d.β,d.γ,Encoded.zero,hr _,hr _,d.w,fun _ => hr _,fun _ => hr _,fun _ => hr _⟩

theorem support_result {z : Entry ι} (h : best (records (M.direction φ)) = some z) :
    moments z.1 ∈ M.momentHull ∧ z.2 = φ (moments z.1) ∧
      ∀ v ∈ M.momentHull, z.2 ≤ φ v := by
  obtain ⟨ho,he⟩ := result_optimal h
  have hm : z.1 ∈ M.domain := ho.1
  refine ⟨subset_convexHull ℝ _ ⟨z.1,hm,rfl⟩,he.trans (M.direction_obj φ z.1),?_⟩
  obtain ⟨w,hw,_,low⟩ := M.hull_support φ ⟨_,hm⟩
  intro v hv
  apply le_trans _ (low v hv)
  rw [he,← M.direction_obj]
  exact ho.2 _ _ ((M.direction φ).trials_feasible hw)

def momentPlan {z : ℝ × (ι → ℝ)} {s : ℕ}
    (hy : Encoded s z.1) (hx : ∀ i, Encoded s (z.2 i)) (t : MomentIndex ι) :
    Calc (2*(s+1)+1) (moments z t) := by
  rcases t with (_|_)|i|i|i
  · exact (Calc.read hy).widen (by omega)
  · rw [moments,sq]
    exact ((Calc.read hy).mul (.read hy)).widen (by omega)
  · exact (Calc.read (hx i)).widen (by omega)
  · rw [moments,sq]
    exact ((Calc.read (hx i)).mul (.read (hx i))).widen (by omega)
  · exact ((Calc.read hy).mul (.read (hx i))).widen (by omega)

def momentLimit (n b : ℕ) :=
  (3*n+2)*slot (2*(3216*(n+1)^2*(b+1)+1)+1)

theorem moment_poly : Poly momentLimit :=
  let a := ((Poly.const 3).mul Poly.n).add (Poly.const 2)
  let s := ((Poly.const 3216).mul (Poly.pow 2 (Poly.n.add (Poly.const 1)))).mul
    (Poly.b.add (Poly.const 1))
  a.mul (((Poly.const 2).mul (s.add (Poly.const 1))).add (Poly.const 1)).slot_bound

omit [DecidableEq ι] in
theorem moment_le {z : ℝ × (ι → ℝ)}
    (hy : Encoded (3216*(N+1)^2*(b+1)) z.1)
    (hx : ∀ i, Encoded (3216*(N+1)^2*(b+1)) (z.2 i)) :
    (∑ t, (momentPlan hy hx t).work) ≤ momentLimit N b := by
  refine scan_le ?_ (fun t _ => (momentPlan hy hx t).work_le)
  simp only [MomentIndex,card_univ,Fintype.card_sum,Fintype.card_bool]
  omega

universe u

/-- The bound includes forming the entire optimizing moment vector.
It holds uniformly over directions with the stated encoding bound. -/
theorem polynomial_support :
    ∃ C k : ℕ, ∀ {ι : Type u} [Fintype ι] [DecidableEq ι] {M : Model ι} {b : ℕ}
      (d : M.InputBound b) (φ : (MomentIndex ι → ℝ) →ₗ[ℝ] ℝ)
      (hr : ∀ i, Encoded b (coefficient φ i)), M.domain.Nonempty →
      ∃ g : Cells.Columns (M.direction φ), ∃ z : Entry ι,
        LineCells.enumerate g.A g.B g.C (Cells.order (M.direction φ)) =
          (M.direction φ).regions ∧
        best (records (M.direction φ)) = some z ∧
        moments z.1 ∈ M.momentHull ∧ z.2 = φ (moments z.1) ∧
        (∀ v ∈ M.momentHull, z.2 ≤ φ v) ∧
        ∃ hy : Encoded (3216*(Fintype.card ι+1)^2*(b+1)) z.1.1,
        ∃ hx : ∀ i, Encoded (3216*(Fintype.card ι+1)^2*(b+1)) (z.1.2 i),
          work (direction_data φ d hr) g + (∑ t, (momentPlan hy hx t).work) ≤
            C*(Fintype.card ι+b+1)^k*(Fintype.card ι+1)^(univ.image M.w).card := by
  obtain ⟨C,k,h⟩ := base_poly.add moment_poly
  refine ⟨C,k,?_⟩
  intro ι _ _ M b d φ hr hd
  let D := M.direction φ
  let e := direction_data φ d hr
  obtain ⟨g,eq,hc⟩ := Cells.columns_exist e
  have ne : best (records D) ≠ none := fun hn => (empty_iff D).mp hn hd
  obtain ⟨z,hz⟩ := Option.ne_none_iff_exists'.mp ne
  obtain ⟨hm,hp,hv⟩ := support_result φ hz
  obtain ⟨hy,hx,_⟩ := D.trial_size e (records_iff.mp (best_spec hz).1).1
  refine ⟨g,z,eq,hz,hm,hp,hv,hy,hx,?_⟩
  let n := Fintype.card ι
  let t := (univ.image M.w).card
  have hw := work_le e g (card_le_card (M.direction_groups φ)) hc
  apply le_trans _ (Nat.mul_le_mul_right ((n+1)^t) (h n b))
  rw [Nat.add_mul]
  exact Nat.add_le_add (hw.trans (limit_scale n b t))
    ((moment_le hy hx).trans (Nat.le_mul_of_pos_right _ (by positivity)))

end Minlp.BudgetStar.Model.BitWork
