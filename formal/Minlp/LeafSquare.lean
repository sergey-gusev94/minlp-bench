module

public import Minlp.LeafMatrixDefs
public import Mathlib.Algebra.QuadraticDiscriminant
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Nonnegative star quadratics on the unrestricted center line

Write the quadratic as `a t² + B(y) t + C(y)`. For any `A > a` the leaf
law certifies the nonnegativity of `4 A C - B²`. The joint moment matrix
certifies the square of `2 A t + B`. Adding the bounds and taking the
limit from above works even if the center coefficient vanishes.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Filter Topology

variable {p z : Data m}

/-- Test the center line at the origin in the leaf cube. -/
private theorem center_nonneg (h : AllReal p) : 0 ≤ a p := by
  have h0 (t : ℝ) : 0 ≤ a p * (t * t) + b p * t + c p := by
    have e := h t 0 (show (0 : X m) ∈ box from ⟨le_rfl, zero_le_one⟩)
    simp [val] at e
    linarith
  have hc := h0 0
  have h1 := discrim_le_zero (a := a p) (b := b p) (c := c p + 1)
    (fun t => by linarith [h0 t])
  rw [discrim] at h1
  by_contra! ha
  nlinarith [mul_neg_of_neg_of_pos ha (show 0 < c p + 1 by linarith)]

private def residual (p : Data m) (A : ℝ) (u : SignedGraph.Point (Fin m)) :=
  4*A*(c p + ∑ i, (l p i*u.1 i + d p i*u.2.2 i)) -
  ((b p)^2 + 2*b p*(∑ i, k p i*u.1 i) +
    ∑ i, ∑ j, k p i*k p j*u.2.1 i j)

/-- The discriminant bound holds on the full moment hull of the leaves. -/
private theorem residual_nonneg (h : AllReal p) {A : ℝ} (hA : a p ≤ A)
    {u : SignedGraph.Point (Fin m)} (hu : u ∈ SignedGraph.moments (Fin m)) :
    0 ≤ residual p A u := by
  have cvx : Convex ℝ {v | 0 ≤ residual p A v} := by
    intro x hx y hy s t hs ht he
    change 0 ≤ residual p A x at hx
    change 0 ≤ residual p A y at hy
    change 0 ≤ residual p A (s • x + t • y)
    have e : residual p A (s • x + t • y) =
        s * residual p A x + t * residual p A y := by
      simp only [residual, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
        Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, mul_left_comm _ s, mul_left_comm _ t,
        Finset.sum_add_distrib, ← Finset.mul_sum]
      linear_combination (b p ^ 2 - 4*A*c p)*he
    rw [e]
    exact add_nonneg (mul_nonneg hs hx) (mul_nonneg ht hy)
  refine convexHull_min ?_ cvx hu
  rintro _ ⟨y,hy,rfl⟩
  have hy' : y ∈ box := ⟨fun i => (hy i).1, fun i => (hy i).2⟩
  have e := discrim_le_zero (a := A) (b := b p + ∑ i, k p i*y i)
    (c := c p + ∑ i, (l p i*y i + d p i*y i^2)) (by
      intro t
      have hv := h t y hy'
      simp only [val, Finset.sum_add_distrib, mul_right_comm _ t, ← Finset.sum_mul] at hv ⊢
      nlinarith only [hv, mul_le_mul_of_nonneg_right hA (sq_nonneg t)])
  change 0 ≤ residual p A (SignedGraph.atom y)
  have hs : (∑ i, ∑ j, k p i*k p j*(y i*y j)) = (∑ i, k p i*y i)^2 := by
    rw [sq, Finset.sum_mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  simp only [residual, discrim, SignedGraph.atom, hs] at e ⊢
  linarith only [e]

private def coeff (p : Data m) (A : ℝ) : Axis m → ℝ
  | none => b p
  | some none => 2*A
  | some (some i) => k p i

private theorem perturbed (h : AllReal p) (hz : z ∈ relax) {A : ℝ} (hA : a p < A) :
    0 ≤ pair p z + (A - a p)*a z := by
  obtain ⟨rows,u,hu,hl,hd,hM⟩ := hz
  have hr := residual_nonneg h hA.le hu
  have hs := hM.dotProduct_mulVec_nonneg (coeff p A)
  have hpos : 0 < 4*A := mul_pos (by norm_num) ((center_nonneg h).trans_lt hA)
  apply nonneg_of_mul_nonneg_right _ hpos
  simp [dotProduct, Matrix.mulVec, Fintype.sum_option, joint, coeff, rows.one] at hs
  simp only [residual, hl, hd, pair, rows.one, Finset.sum_add_distrib] at hr ⊢
  have hleaf :
      (∑ i, k p i * (l z i*b p + (k z i*(2*A) + ∑ j, u.2.1 i j*k p j))) =
      (∑ i, k p i*l z i)*b p + (∑ i, k p i*k z i)*(2*A) +
      ∑ i, ∑ j, k p i*k p j*u.2.1 i j := by
    simp only [Finset.sum_mul, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [mul_add, mul_add, Finset.mul_sum, ← add_assoc, ← mul_assoc, ← mul_assoc]
    congr 1
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [hleaf] at hs
  simp only [mul_comm (l z _) (k p _), mul_comm (k z _) (k p _)] at hs
  linarith only [hr,hs]

theorem AllReal.pair_nonneg (h : AllReal p) (hz : z ∈ relax) : 0 ≤ pair p z := by
  have lim : Tendsto (fun A => pair p z + (A - a p)*a z) (𝓝[>] (a p)) (𝓝 (pair p z)) := by
    have hc : Continuous (fun A : ℝ => pair p z + (A - a p)*a z) :=
      continuous_const.add ((continuous_id.sub continuous_const).mul continuous_const)
    simpa using (hc.tendsto (a p)).mono_left (nhdsWithin_le_nhds (s := Ioi (a p)))
  apply ge_of_tendsto lim
  filter_upwards [self_mem_nhdsWithin] with A hA
  exact perturbed h hz hA

end Minlp.Leaf
