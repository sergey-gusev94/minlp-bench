module

public import Minlp.RectangleLayout
public import Mathlib.Basic.Real.Basic

@[expose] public section

/-!
# From epigraph stationarity to an exact rectangle axis certificate

The two multipliers of each absolute difference give its signed dual variable.
The box multipliers disappear when the scalar minimizers are clipped to the box.
This argument allows fixed coordinates, coincident endpoints and zero weights.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.RectangleLayout.Axis

private theorem clip_of_stationarity {a b x lo hi l u : ℝ}
    (ha : 0 < a) (h : lo ≤ hi) (hx : x ∈ Set.Icc lo hi)
    (hl : 0 ≤ l) (hu : 0 ≤ u) (cl : l * (x - lo) = 0) (cu : u * (hi - x) = 0)
    (stat : 2 * a * x + b = l - u) :
    (Set.projIcc lo hi h (-b / (2 * a)) : ℝ) = x := by
  have hp := mul_pos two_pos ha
  rcases lt_trichotomy l u with hlt | heq | hgt
  · have hux := sub_eq_zero.mp ((mul_eq_zero.mp cu).resolve_left (hl.trans_lt hlt).ne')
    subst hi
    rw [Set.projIcc_of_right_le h ((le_div_iff₀ hp).mpr (by linarith))]
  · have hv : -b / (2 * a) = x := (div_eq_iff hp.ne').mpr (by linarith)
    rw [hv, Set.projIcc_of_mem h hx]
  · have hlx := sub_eq_zero.mp ((mul_eq_zero.mp cl).resolve_left (hu.trans_lt hgt).ne')
    subst lo
    rw [Set.projIcc_of_le_left h ((div_le_iff₀ hp).mpr (by linarith))]

variable {V E R : Type*} [Fintype V] [Fintype E] [Fintype R] (A : Axis ℝ V E R)

/-- The finite epigraph KKT system implies attainment of the clipped dual at
the value of the supplied primal point. Test the stationarity identity on
one auxiliary coordinate and one spatial coordinate at a time. -/
theorem of_kkt {p : V → ℝ} (hp : A.feasible p) (l u : V → ℝ) (s t : E → ℝ) (m : R → ℝ)
    (hl : ∀ i, 0 ≤ l i) (hu : ∀ i, 0 ≤ u i) (hs : ∀ e, 0 ≤ s e)
    (ht : ∀ e, 0 ≤ t e) (hm : ∀ r, 0 ≤ m r)
    (cl : ∀ i, l i * (p i - A.lo i) = 0) (cu : ∀ i, u i * (A.hi i - p i) = 0)
    (cs : ∀ e, s e * (|p (A.src e) - p (A.dst e)| - (p (A.src e) - p (A.dst e))) = 0)
    (ct : ∀ e, t e * (|p (A.src e) - p (A.dst e)| + (p (A.src e) - p (A.dst e))) = 0)
    (cm : ∀ r, m r * (p (A.head r) - p (A.tail r) - A.gap r) = 0)
    (station : ∀ (x : V → ℝ) (y : E → ℝ),
      (∑ i, (2 * A.quad i * p i + A.linear i) * x i) + (∑ e, A.weight e * y e) =
        (∑ i, l i * x i) + ((∑ i, u i * (-x i)) +
        ((∑ e, s e * (y e - (x (A.src e) - x (A.dst e)))) +
        ((∑ e, t e * (y e + (x (A.src e) - x (A.dst e)))) +
        ∑ r, m r * (x (A.head r) - x (A.tail r)))))) :
    ∃ τ μ, A.admissible τ μ ∧ A.dual τ μ = A.value p := by
  have hw (e : E) : A.weight e = s e + t e := by
    simpa [mul_ite] using station (fun _ => 0) (fun f => if f = e then 1 else 0)
  let τ := fun e => s e - t e
  have ha : A.admissible τ m := by
    refine ⟨fun e => ?_, hm⟩
    rw [hw]
    unfold τ
    exact abs_le.mpr ⟨by linarith [hs e], by linarith [ht e]⟩
  have hclip : A.proposal τ m = p := by
    funext i
    apply clip_of_stationarity (A.positive i) (A.ordered i) (hp.1 i) (hl i) (hu i) (cl i) (cu i)
    have h := station (fun j => if j = i then 1 else 0) (fun _ => 0)
    simp [mul_neg, mul_sub, mul_ite, sum_sub_distrib] at h
    have hsub (q : Prop) [Decidable q] (a b : ℝ) :
        (if q then a - b else 0) = (if q then a else 0) - (if q then b else 0) := by
      by_cases hq : q <;> simp [hq]
    simp only [term, incidence, τ, hsub, sum_sub_distrib]
    linarith only [h]
  have htight (e : E) : τ e * (p (A.src e) - p (A.dst e)) =
      A.weight e * |p (A.src e) - p (A.dst e)| := by
    rw [hw]
    unfold τ
    linarith only [cs e, ct e]
  have hslack (r : R) : m r * (A.gap r - (p (A.head r) - p (A.tail r))) = 0 := by
    linarith only [cm r]
  exact ⟨τ, m, ha, (A.exact_of_complementarity hp ha hclip htight hslack).1⟩

end Minlp.RectangleLayout.Axis
