module

public import Minlp.HubReachLP
public import Minlp.RecourseArrangement

@[expose] public section

/-!
# Rational certificates for all three branches of a sign test

The bounded-component algorithm of `indicator-activation-covers` retains
a prefix exactly when all its affine signs hold simultaneously. Homogenize
the point with one extra coordinate t. Require t and every strict signed
row to be at least the common margin, and each equality in both directions.
The origin is feasible at margin zero, so even an inconsistent system of
equalities admits a zero-margin dual certificate. A positive margin can be
normalized to one. This avoids assuming that a strict system is closed.
-/

noncomputable section
open Finset

namespace Minlp.ActivationFaces

variable {I : Type*} {d : ℕ}

structure Row (d : ℕ) where
  slope : Fin d → ℚ
  offset : ℚ

def Row.eval (r : Row d) (x : Fin d → ℝ) :=
  (∑ j, (r.slope j : ℝ) * x j) + r.offset

def signs (r : I → Row d) (x : Fin d → ℝ) := fun i => compare ((r i).eval x) 0

def orient (o : Ordering) (side : Bool) : ℚ :=
  match o with
  | .lt => -1
  | .eq => if side then 1 else -1
  | .gt => 1

def coeff (r : Row d) (o : Ordering) (side : Bool) (j : Option (Fin d)) :=
  orient o side * j.elim r.offset r.slope

/-- The first row imposes the lower bound on the homogeneous scale.
The two rows for a strict sign coincide. -/
def margin (r : I → Row d) (s : I → Ordering) : TwoHub.MarginLP (Option (I × Bool)) (Option (Fin d)) where
  A j := match j with
    | none => fun k => k.elim 1 (fun _ => 0)
    | some (i, side) => coeff (r i) (s i) side
  b _ := 0
  c j := match j with
    | none => 1
    | some (i, _) => if s i = .eq then 0 else 1

variable (r : I → Row d) (s : I → Ordering)

private def scaled (x : Fin d → ℝ) (t : ℝ) : Option (Fin d) → ℝ :=
  fun k => k.elim t (fun j => t * x j)

private theorem dot (x : Fin d → ℝ) (t : ℝ) (i : I) (u : Bool) :
    (∑ k, ((margin r s).A (some (i,u)) k : ℝ) * scaled x t k) =
      (orient (s i) u : ℝ) * (t * (r i).eval x) := by
  simp only [Fintype.sum_option, margin, scaled, coeff, Option.elim_none, Option.elim_some,
    Rat.cast_mul, Row.eval, mul_add, mul_sum]
  rw [add_comm]
  congr 1
  · exact sum_congr rfl fun j _ => by ring
  ring

private theorem feasible (x : Fin d → ℝ) (t : ℝ) :
    (margin r s).Feasible (scaled x t, 1) ↔
      1 ≤ t ∧ ∀ i u, (if s i = .eq then (0:ℝ) else 1) ≤
        (orient (s i) u : ℝ) * (t * (r i).eval x) := by
  have sc : (∑ k, ((margin r s).A none k : ℝ) * scaled x t k) = t := by
    simp [Fintype.sum_option, margin, scaled]
  simp only [TwoHub.MarginLP.Feasible, Option.forall, Prod.forall, sc, dot]
  simp [margin, apply_ite (Rat.cast : ℚ → ℝ)]

private theorem normalized_signs (y : Option (Fin d) → ℝ) (h : (margin r s).Feasible (y, 1)) :
    signs r (fun j => y (some j) / y none) = s := by
  have ht : 1 ≤ y none := by simpa [margin, Fintype.sum_option] using h none
  have pos : 0 < y none := lt_of_lt_of_le one_pos ht
  let x := fun j => y (some j) / y none
  have hy : y = scaled x (y none) := by
    funext k
    cases k
    · rfl
    · simp [scaled, x, mul_div_cancel₀ _ pos.ne']
  rw [hy] at h
  have tests := ((feasible r s _ _).mp h).2
  refine funext fun i => ?_
  have left := tests i false
  have right := tests i true
  unfold signs
  cases hi : s i <;> simp [hi, orient] at left right
  · exact compare_lt_iff_lt.mpr (neg_of_mul_neg_right (by linarith) pos.le)
  · exact compare_eq_iff_eq.mpr ((mul_eq_zero.mp (by linarith :
      y none * (r i).eval x = 0)).resolve_left pos.ne')
  · exact compare_gt_iff_gt.mpr (pos_of_mul_pos_right (by linarith) pos.le)

variable [Fintype I]

/-- Exact equivalence, including the empty family and equality-only faces. -/
theorem normalize :
    (∃ x, signs r x = s) ↔ ∃ y, (margin r s).Feasible (y, 1) := by
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨e, ⟨ep,ele⟩, h⟩ :=
      (Arrangement.margin_iff (fun i => (r i).eval x) s).mp (congrFun hx)
    refine ⟨scaled x e⁻¹, (feasible r s _ _).mpr ⟨(one_le_inv₀ ep).mpr ele, fun i u => ?_⟩⟩
    have hi := h i
    cases ho : s i <;> rw [ho] at hi
    · change (r i).eval x ≤ -e at hi
      simp [orient, ← mul_neg, le_inv_mul_iff₀ ep]
      linarith
    · change (r i).eval x = 0 at hi
      simp [hi]
    · simpa [orient, le_inv_mul_iff₀ ep] using (show e ≤ (r i).eval x from hi)
  rintro ⟨y,h⟩
  exact ⟨_, normalized_signs r s y h⟩

/-- A rational point passing the normalized margin test. -/
def Primal (y : Option (Fin d) → ℚ) :=
  ∀ j, (margin r s).c j ≤ ∑ k, (margin r s).A j k * y k

instance (y : Option (Fin d) → ℚ) : Decidable (Primal r s y) := by
  unfold Primal
  infer_instance

omit [Fintype I] in
/-- Dehomogenization gives a rational representative of each certified face. -/
theorem sample {y : Option (Fin d) → ℚ} (hy : Primal r s y) :
    signs r (fun j => ((y (some j) / y none : ℚ) : ℝ)) = s := by
  simp only [Rat.cast_div]
  apply normalized_signs r s (fun k => (y k : ℝ))
  intro j
  have h : ((margin r s).c j : ℝ) ≤ ∑ k, ((margin r s).A j k : ℝ) * y k := by
    exact_mod_cast hy j
  simpa [margin] using h

theorem accepted : (∃ y, Primal r s y) ↔ ∃ x, signs r x = s := by
  constructor
  · rintro ⟨y,hy⟩
    exact ⟨_, sample r s hy⟩
  rw [normalize]
  rintro ⟨y,hy⟩
  obtain ⟨z,hz⟩ := rational_feasible (fun j k => -(margin r s).A j k)
    (fun j => -(margin r s).c j) y (fun j => by
      simpa [neg_mul, sum_neg_distrib, margin] using hy j)
  exact ⟨z, fun j => by simpa [neg_mul, sum_neg_distrib] using hz j⟩

/-- Every rejected extension has a rational certificate of nonpositive margin. -/
theorem rejected : (∃ w, (margin r s).Dual w) ↔ ¬ ∃ x, signs r x = s := by
  rw [normalize]
  constructor
  · rintro ⟨w,hw⟩ ⟨y,hy⟩
    exact one_pos.not_ge ((margin r s).nonpositive hw hy)
  intro h
  apply (margin r s).dual_exists (z := (0,0)) (fun j => by simp [margin]) _ le_rfl
  rintro ⟨y,t⟩ ht
  by_contra! hp
  refine h ⟨fun k => y k / t, fun j => ?_⟩
  have pos : 0 < t := hp
  have hj := ht j
  simp only [margin, Rat.cast_zero, zero_add, mul_one, div_eq_mul_inv, ← mul_assoc, ← sum_mul] at hj ⊢
  simp only [← div_eq_mul_inv, le_div_iff₀ pos]
  exact hj

end Minlp.ActivationFaces
