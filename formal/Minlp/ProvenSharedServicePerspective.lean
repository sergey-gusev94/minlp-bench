module

public import Minlp.ServiceHullRational
public import Mathlib.Analysis.Convex.Deriv
public import Mathlib.Analysis.Calculus.Deriv.Inv
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow

@[expose] public section

/-!
# Independent supports and a service floor

See `report/topics/shared-service-perspective/method.tex`. Each mode may use
either the service floor or a support of the original cost. The strongest
cut needs derivatives only at positive-weight ratios where the cost exceeds
the floor. The rational capacity model also admits a positive floor when
there is no upper service bound and the active interval ends at a pole.
-/

noncomputable section
namespace Minlp.ServiceHull

open Finset
open Set (Icc)

variable {J : Type*} [Fintype J] {lo hi t y : J → ℝ} {f : J → ℝ → ℝ} {L s : ℝ}

/-- Use minorants of the original cost before adjoining the service floor. -/
private def original (l u : ℝ) (F : ℝ → ℝ) (hne : l ≤ u)
    (hcv : ConvexOn ℝ (Icc l u) F) (hsc : LowerSemicontinuousOn F (Icc l u)) : Mode where
  lo := l
  hi := u
  domain := Icc l u
  cost := F
  lines := {q | ∀ r ∈ Icc l u, q.1 * r + q.2 ≤ F r}
  active := ⟨l, le_rfl, hne⟩
  bounded := Set.Subset.rfl
  available := by
    obtain ⟨a,b,h⟩ := hcv.exists_affine_le_real isClosed_Icc hsc
    exact ⟨(a,b), h⟩
  exact := by
    intro r hr z
    refine ⟨fun h => ⟨hr, ?_⟩, fun h q hq => (hq r hr).trans h.2⟩
    by_contra! hz
    obtain ⟨v, hv, hv'⟩ := exists_between hz
    obtain ⟨a,b,hab,he⟩ := hcv.exists_affine_le_of_lt_real hr hv' isClosed_Icc hsc
    exact hv.not_ge (he ▸ h (a,b) hab)

/-- Choosing the constant floor independently at any subset of modes and
ordinary affine minorants elsewhere suffices. No packing inequality or
finite upper service bound is needed. -/
theorem floor_supports (hne : ∀ j, lo j ≤ hi j)
    (hcv : ∀ j, ConvexOn ℝ (Icc (lo j) (hi j)) (f j))
    (hsc : ∀ j, LowerSemicontinuousOn (f j) (Icc (lo j) (hi j)))
    (links : ∀ j, 0 ≤ y j ∧ lo j * y j ≤ t j ∧ t j ≤ hi j * y j) :
    L * (1 - ∑ j, y j) + ∑ j, y j * max L (f j (t j / y j)) ≤ s ↔
      ∀ q : J → Line, (∀ j, q j = (0,L) ∨
        ∀ r ∈ Icc (lo j) (hi j), (q j).1 * r + (q j).2 ≤ f j r) →
      L + ∑ j, ((q j).1 * t j + ((q j).2 - L) * y j) ≤ s := by
  let m := fun j => (original (lo j) (hi j) (f j) (hne j) (hcv j) (hsc j)).atLeast L
  have hm : Links m t y := links
  have dom (j : J) (hj : 0 < y j) : t j / y j ∈ (m j).domain :=
    ⟨(le_div_iff₀ hj).mpr (links j).2.1, (div_le_iff₀ hj).mpr (links j).2.2⟩
  exact (and_iff_right dom).symm.trans (cut_form hm)

private theorem tangent_minorant {D : Set ℝ} {F : ℝ → ℝ} {z a : ℝ}
    (hcv : ConvexOn ℝ D F) (hz : z ∈ D) (hd : HasDerivWithinAt F a D z) :
    ∀ r ∈ D, a * r + (F z - a * z) ≤ F r := by
  intro r hr
  rcases lt_trichotomy r z with h | h | h
  · have hs := hcv.slope_le_of_hasDerivWithinAt hr hz h hd
    rw [slope_def_field, div_le_iff₀ (sub_pos.mpr h)] at hs
    linarith only [hs]
  · rw [h]
    linarith
  · have hs := hcv.le_slope_of_hasDerivWithinAt hz hr h hd
    rw [slope_def_field, le_div_iff₀ (sub_pos.mpr h)] at hs
    linarith only [hs]

/-- Use the constant line at the floor and when the selector is zero.
Otherwise take the tangent at the normalized load. -/
def tangent (L : ℝ) (F : ℝ → ℝ) (a t y : ℝ) : Line :=
  if 0 < y ∧ L < F (t/y) then (a, F (t/y) - a * (t/y)) else (0,L)

/-- The tangents maximize the right side over *all* affine minorants of
the floored costs. A one-sided derivative at a boundary point suffices. -/
theorem strongest_tangent (a : J → ℝ)
    (hcv : ∀ j, ConvexOn ℝ (Icc (lo j) (hi j)) (f j))
    (links : ∀ j, 0 ≤ y j ∧ lo j * y j ≤ t j ∧ t j ≤ hi j * y j)
    (hd : ∀ j, 0 < y j → L < f j (t j / y j) →
      HasDerivWithinAt (f j) (a j) (Icc (lo j) (hi j)) (t j / y j)) :
    let q := fun j => tangent L (f j) (a j) (t j) (y j)
    let valid := fun p : J → Line =>
      ∀ j, ∀ r ∈ Icc (lo j) (hi j), (p j).1 * r + (p j).2 ≤ max L (f j r)
    let rhs := fun p : J → Line => L + ∑ j, ((p j).1 * t j + ((p j).2 - L) * y j)
    valid q ∧ rhs q = L * (1 - ∑ j, y j) + ∑ j, y j * max L (f j (t j / y j)) ∧
      ∀ p, valid p → rhs p ≤ rhs q := by
  intro q valid rhs
  have dom (j : J) (hj : 0 < y j) : t j / y j ∈ Icc (lo j) (hi j) :=
    ⟨(le_div_iff₀ hj).mpr (links j).2.1, (div_le_iff₀ hj).mpr (links j).2.2⟩
  have validq : valid q := by
    intro j r hr
    unfold q tangent
    split
    · rename_i h
      exact (tangent_minorant (hcv j) (dom j h.1) (hd j h.1 h.2) r hr).trans
        (le_max_right _ _)
    · simp
  have touching (j : J) : (q j).1 * t j + (q j).2 * y j =
      y j * max L (f j (t j / y j)) := by
    unfold q tangent
    rcases (links j).1.eq_or_lt with hz | hp
    · simp [← hz]
    rcases le_or_gt (f j (t j / y j)) L with he | he
    · simp [he.not_gt, max_eq_left he, mul_comm]
    · rw [ite_eq_left ⟨hp,he⟩, max_eq_right he.le]
      dsimp
      field_simp
      ring
  refine ⟨validq, ?_, ?_⟩
  · have eq (j : J) : (q j).1 * t j + ((q j).2 - L) * y j =
        y j * max L (f j (t j / y j)) - L * y j := by
      rw [← touching]
      ring
    simp only [rhs, eq, sum_sub_distrib, ← mul_sum]
    ring
  · intro p hv
    apply add_le_add_right
    refine sum_le_sum fun j _ => ?_
    rcases (links j).1.eq_or_lt with hz | hp
    · have ht : t j = 0 := by
        have h := (links j).2
        rw [← hz] at h
        linarith
      simp [ht, ← hz]
    · have h := mul_le_mul_of_nonneg_left (hv j _ (dom j hp)) hp.le
      rw [mul_add, mul_left_comm, mul_div_cancel₀ _ hp.ne', ← touching] at h
      linarith only [h]

/-- For quadratic modes with ratios `r` and weights `y`, the best common
tangent loses exactly the weighted sum of squared deviations from the mean. -/
theorem common_quadratic {r : J → ℝ} {l b : ℝ}
    (hy : ∀ j, 0 ≤ y j) (hpos : 0 < ∑ j, y j) (hr : ∀ j, r j ∈ Icc l b) :
    let m := (∑ j, y j * r j) / (∑ j, y j)
    let common := fun v : ℝ => ∑ j, y j * (2*v*r j - v^2)
    m ∈ Icc l b ∧ (∀ v, common v ≤ common m) ∧
    (∑ j, y j * r j ^ 2) - common m = ∑ j, y j * (r j - m)^2 ∧
    (common m < ∑ j, y j * r j ^ 2 ↔ ∃ j, 0 < y j ∧ r j ≠ m) := by
  intro m common
  have mean : m * (∑ j, y j) = ∑ j, y j * r j := div_mul_cancel₀ _ hpos.ne'
  have eq (v : ℝ) : common v = (2*v*m - v^2) * (∑ j, y j) := by
    rw [sub_mul, mul_assoc, mean, mul_sum, mul_sum, ← sum_sub_distrib]
    exact sum_congr rfl fun j _ => by ring
  have gap : (∑ j, y j * r j ^ 2) - common m = ∑ j, y j * (r j - m)^2 := by
    unfold common
    rw [← sum_sub_distrib]
    exact sum_congr rfl fun j _ => by ring
  refine ⟨⟨?_, ?_⟩, ?_, gap, ?_⟩
  · apply (le_div_iff₀ hpos).mpr
    rw [mul_comm, sum_mul]
    exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hr j).1 (hy j)
  · apply (div_le_iff₀ hpos).mpr
    rw [mul_comm, sum_mul]
    exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hr j).2 (hy j)
  · intro v
    rw [eq, eq]
    exact mul_le_mul_of_nonneg_right (by linarith only [sq_nonneg (m-v)]) hpos.le
  · rw [← sub_pos, gap, sum_pos_iff_of_nonneg
      (fun j _ => mul_nonneg (hy j) (sq_nonneg (r j - m)))]
    simp only [mem_univ, true_and]
    apply exists_congr
    intro j
    rw [mul_pos_iff, sq_pos_iff, sub_ne_zero]
    exact or_iff_left (fun h => (hy j).not_gt h.1)

/-! ## Rational congestion with a floor -/

theorem congestion_derivatives {α c x : ℝ} (ha : 0 < α) (hc : 0 < c) (hx : x < α) :
    HasDerivAt (fun r => c*r/(α-r)) (c*α/(α-x)^2) x ∧
    HasDerivAt (fun r => c*α/(α-r)^2) (2*c*α/(α-x)^3) x ∧ 0 < 2*c*α/(α-x)^3 := by
  have hp := sub_pos.mpr hx
  have h := (hasDerivAt_id' x).const_sub α
  refine ⟨?_, ?_, by positivity⟩
  · convert! ((hasDerivAt_id' x).const_mul c).div h hp.ne' using 1
    ring
  · convert! (hasDerivAt_const x (c*α)).div (h.pow 2) (pow_ne_zero 2 hp.ne') using 1
    dsimp
    field_simp
    ring

variable {U : Option ℝ} {A C B : J → ℝ}

/-- Intersect the original binary capacity model with the floor before
taking its hull. With no service cap, a positive selector still requires
a ratio strictly below the capacity. -/
theorem floored_capacity_hull (form : J → StationPatterns.Form)
    (h0 : 0 ≤ L) (hu : Under U L)
    (ha : ∀ j, 0 < A j) (hc : ∀ j, 0 < C j) (hb : ∀ j, 0 ≤ B j) :
    let D := capacities U form A C B ∩ {p | L ≤ p.1}
    IsClosed (convexHull ℝ D) ∧
    ∀ s t y, (s,t,y) ∈ convexHull ℝ D ↔
      Under U s ∧ CapLinks U A C B t y ∧ ∑ j, y j ≤ 1 ∧
      (∀ j, 0 < y j → t j / y j < A j) ∧
      L * (1 - ∑ j, y j) + ∑ j, y j * max L (C j * (t j / y j) / (A j - t j / y j)) ≤ s := by
  classical
  intro D
  have hcap : Under U 0 := fun u h => h0.trans (hu u h)
  let m := fun j => (modes hcap ha hc hb j).atLeast L
  have under (j : J) (r : ℝ) (hr : r ∈ (m j).domain) : Under U ((m j).cost r) := by
    intro u h
    have hf := ((limit_iff hcap (hc j) hr.2.2).mp hr.2.1).2
    exact max_le (hu u h) (hf u h)
  have eq : D = block L U m := by
    ext ⟨s,t,y⟩
    simp only [D, capacities, Set.mem_inter_iff, Set.mem_ofPred_eq,
      ConditionalService.block_iff form ha hc, block]
    constructor
    · rintro ⟨⟨hs, h⟩, hl⟩
      refine ⟨hs, ?_⟩
      rcases h with ⟨_, ht, hy⟩ | ⟨j,r,⟨hr,hm,hp⟩,hf,ht,hy⟩
      · exact .inl ⟨hl, ht, hy⟩
      · have hlim := (limit_iff hcap (hc j) hp).mpr ⟨hm, fun u h => hf.trans (hs u h)⟩
        exact .inr ⟨j,r,⟨hr,hlim,hp⟩,max_le hl hf,ht,hy⟩
    · rintro ⟨hs, (⟨hl,ht,hy⟩ | ⟨j,r,⟨hr,hm,hp⟩,hf,ht,hy⟩)⟩
      · exact ⟨⟨hs, .inl ⟨h0.trans hl,ht,hy⟩⟩,hl⟩
      · have hlim := (limit_iff hcap (hc j) hp).mp hm
        exact ⟨⟨hs, .inr ⟨j,r,⟨hr,hlim.1,hp⟩,(max_le_iff.mp hf).2,ht,hy⟩⟩,(max_le_iff.mp hf).1⟩
  rw [eq]
  refine ⟨closed hu under, fun s t y => ?_⟩
  have link : Links m t y ↔ CapLinks U A C B t y := by
    simp [Links, CapLinks, m, modes, Mode.atLeast, rational]
  rw [hull hu under, link]
  refine and_congr_right fun _ => and_congr_right fun hl => and_congr_right fun _ =>
    ⟨fun h => ⟨fun j hj => (h.1 j hj).2.2, h.2⟩, fun h => ⟨?_, h.2⟩⟩
  exact fun j hj => ⟨div_nonneg (hl j).2.1 hj.le, (div_le_iff₀ hj).mpr (hl j).2.2, h.1 j hj⟩

end Minlp.ServiceHull

/-! ## Forward errors for the source expressions

The arithmetic hypothesis for an individual operation on the supplied
operands is a relative error at most `u` plus an absolute error at most `h`.
The proofs propagate these hypotheses over the reals.
-/

namespace Minlp.ServiceHull.Arithmetic

variable {u h x y p q z A B e f l : ℝ}

private lemma magnitude (hx : |x| ≤ A) (hp : |p-x| ≤ e) : |p| ≤ A + e := by
  calc
    _ = |x + (p-x)| := by rw [add_sub_cancel]
    _ ≤ _ := (abs_add_le _ _).trans (add_le_add hx hp)

theorem add_error (hu : 0 ≤ u) (hx : |x| ≤ A) (hy : |y| ≤ B)
    (hp : |p-x| ≤ e) (hq : |q-y| ≤ f) (hz : |z-(p+q)| ≤ u*|p+q| + h) :
    |z-(x+y)| ≤ e + f + u*(A+B+e+f) + h := by
  have base : |p+q-(x+y)| ≤ e+f := by
    rw [add_sub_add_comm]
    exact (abs_add_le _ _).trans (add_le_add hp hq)
  have mag : |p+q| ≤ A+B+e+f := by
    linarith only [abs_add_le p q, magnitude hx hp, magnitude hy hq]
  linarith only [abs_sub_le z (p+q) (x+y), hz, base, mul_le_mul_of_nonneg_left mag hu]

/-- The product estimate also applies to a square. -/
theorem mul_error (hu : 0 ≤ u) (hx : |x| ≤ A) (hy : |y| ≤ B)
    (hp : |p-x| ≤ e) (hq : |q-y| ≤ f) (hz : |z-p*q| ≤ u*|p*q| + h) :
    |z-x*y| ≤ A*f + B*e + e*f + u*(A+e)*(B+f) + h := by
  have mp := magnitude hx hp
  have base : |p*q-x*y| ≤ (A+e)*f + e*B := by
    rw [show p*q-x*y = p*(q-y)+(p-x)*y by ring]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_mul]
    exact add_le_add (mul_le_mul mp hq (abs_nonneg _) ((abs_nonneg _).trans mp))
      (mul_le_mul hp hy (abs_nonneg _) ((abs_nonneg _).trans hp))
  have mag : |p*q| ≤ (A+e)*(B+f) := by
    rw [abs_mul]
    exact mul_le_mul mp (magnitude hy hq) (abs_nonneg _) ((abs_nonneg _).trans mp)
  linarith only [abs_sub_le z (p*q) (x*y), hz, base, mul_le_mul_of_nonneg_left mag hu]

theorem reciprocal_error (hu : 0 ≤ u) (hx : l ≤ |x|) (hp : |p-x| ≤ e) (hl : e < l)
    (hz : |z-p⁻¹| ≤ u*|p⁻¹| + h) :
    |z-x⁻¹| ≤ e/(l*(l-e)) + u/(l-e) + h := by
  have h₀ := sub_pos.mpr hl
  have h₁ := lt_of_le_of_lt ((abs_nonneg _).trans hp) hl
  have low : l-e ≤ |p| := by
    linarith only [hx, hp, (neg_le_abs (|p|-|x|)).trans (abs_abs_sub_abs_le_abs_sub p x)]
  have base : |p⁻¹-x⁻¹| ≤ e/(l*(l-e)) := by
    rw [inv_sub_inv (abs_pos.mp (h₀.trans_le low)) (abs_pos.mp (h₁.trans_le hx)),
      abs_div, abs_mul, abs_sub_comm, mul_comm |p|]
    exact div_le_div₀ ((abs_nonneg _).trans hp) hp (mul_pos h₁ h₀)
      (mul_le_mul hx low h₀.le (abs_nonneg _))
  have mag : u * |p⁻¹| ≤ u / (l-e) := by
    rw [abs_inv, ← div_eq_mul_inv]
    exact div_le_div_of_nonneg_left hu h₀ low
  linarith only [abs_sub_le z p⁻¹ x⁻¹, hz, base, mag]

/-- A binary addition tree with `n` additions and `n+1` supplied operands.
The real indices are their exact sum, their absolute sum and the computed value. -/
inductive RoundedSum (u h : ℝ) : ℕ → ℝ → ℝ → ℝ → Prop
  | leaf (x : ℝ) : RoundedSum u h 0 x |x| x
  | add {m n : ℕ} {x y A B p q z : ℝ} (left : RoundedSum u h m x A p)
      (right : RoundedSum u h n y B q) (step : |z-(p+q)| ≤ u*|p+q| + h) :
      RoundedSum u h (m+n+1) (x+y) (A+B) z

private lemma RoundedSum.scaled {n : ℕ} (tree : RoundedSum u h n x A p)
    (hu : 0 ≤ u) (hh : 0 ≤ h) (small : n*u < 1) :
    |x| ≤ A ∧ (1-n*u)*|p-x| ≤ n*u*A + n*h := by
  induction tree with
  | leaf x => simp
  | @add m n x y A B p q z left right step ihl ihr =>
    rw [Nat.cast_succ, Nat.cast_add] at small ⊢
    have mu := mul_nonneg (Nat.cast_nonneg m) hu
    have nu := mul_nonneg (Nat.cast_nonneg n) hu
    obtain ⟨hx, el⟩ := ihl (by linarith only [small, nu, hu])
    obtain ⟨hy, er⟩ := ihr (by linarith only [small, mu, hu])
    have ha := (abs_nonneg _).trans hx
    have hb := (abs_nonneg _).trans hy
    refine ⟨(abs_add_le _ _).trans (add_le_add hx hy), ?_⟩
    have before : (1-((m:ℝ)+n)*u)*(|p-x|+|q-y|) ≤ ((m:ℝ)+n)*u*(A+B) + ((m:ℝ)+n)*h := by
      linarith only [el, er, mul_nonneg mu (abs_nonneg (q-y)), mul_nonneg nu (abs_nonneg (p-x)),
        mul_nonneg mu hb, mul_nonneg nu ha]
    have next := add_error hu hx hy (le_refl |p-x|) (le_refl |q-y|) step
    have extra : 0 ≤ ((m:ℝ)+n+1)*u * (u*(A+B+|p-x|+|q-y|)+h) := by positivity
    linarith only [before, mul_le_mul_of_nonneg_left next (sub_nonneg.mpr small.le), extra]

/-- The relative summation term applies in any evaluation order. The second
size bound ensures that one absolute allowance per operand covers underflow. -/
theorem RoundedSum.error {n : ℕ} (tree : RoundedSum u h n x A p)
    (hu : 0 ≤ u) (hh : 0 ≤ h) (small : n*u < 1) (budget : (n+1:ℝ)*n*u ≤ 1) :
    |p-x| ≤ n*u/(1-n*u)*A + (n+1:ℝ)*h := by
  have hpos := sub_pos.mpr small
  apply le_of_mul_le_mul_left _ hpos
  rw [mul_add, ← mul_assoc, mul_div_cancel₀ _ hpos.ne']
  linarith only [(tree.scaled hu hh small).2, mul_le_mul_of_nonneg_right budget hh]

end Minlp.ServiceHull.Arithmetic
