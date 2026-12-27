module

public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Algebra.Order.Star.Real
public import Mathlib.Analysis.Matrix.PosDef
public import Mathlib.Algebra.Order.Chebyshev
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# The exact side of the eight-leaf budget gap

One coordinate is the center, one is the distinguished leaf, and seven
are exchangeable leaves. A square bound indexed by an arbitrary integer
replaces the argument with vertices. It gives both the budget-square row
and a sharp two-piece estimate when the first leaf is fixed.
-/

noncomputable section

namespace Minlp.BudgetGap

open Finset

abbrev Coord := Option (Option (Fin 7))
abbrev Point := Coord → ℝ

def center : Coord := none
def special : Coord := some none
def leaf (i : Fin 7) : Coord := some (some i)

def feasible (z : Point) :=
  (∀ i, z i ∈ Set.Icc (0:ℝ) 1) ∧ z special + ∑ i, z (leaf i) = 3 + z center

def g (z : Point) := 3 + z center ^ 2 - z special ^ 2 - ∑ i, z (leaf i)^2

def penalty (y t : ℝ) := (t-y/2-1/8)^2/2 + (y-1/2)^2/2

def q (z : Point) := g z + penalty (z center) (z special)

/-- The square bound holds for any finite family in the unit interval
and any integer. In the induction step, shift the integer by one if
the old sum is below it. -/
theorem square_bound {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (h : ∀ i ∈ s, x i ∈ Set.Icc (0:ℝ) 1) (k : ℤ) :
    ∑ i ∈ s, x i^2 ≤ (k : ℝ) + ((∑ i ∈ s, x i) - k)^2 := by
  classical
  induction s using Finset.induction_on generalizing k with
  | empty =>
    simp only [sum_empty,zero_sub,neg_sq]
    have hi : 0 ≤ k*(k+1) := by
      rcases le_or_gt 0 k with hk|hk
      · exact mul_nonneg hk (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos hk.le (by omega)
    have ht : 0 ≤ (k:ℝ)*((k:ℝ)+1) := by exact_mod_cast hi
    linarith
  | @insert i s hi ih =>
    have hx := h i (mem_insert_self _ _)
    have hs := ih (fun j hj => h j (mem_insert_of_mem hj))
    rw [sum_insert hi,sum_insert hi]
    rcases le_total (k:ℝ) (∑ j ∈ s, x j) with hk|hk
    · linarith only [hs k,mul_nonneg hx.1 (sub_nonneg.mpr hk)]
    · have ht := hs (k-1)
      push_cast at ht
      linarith only [ht,mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr hx.2)]

/-- At a fixed first leaf, either adjacent integer gives a valid
quadratic estimate for the sum of the other seven squares. -/
theorem two_pieces {z : Point} (hz : feasible z) :
    2*z special*(z center-z special) ≤ g z ∧
      2*(z special-z center)*(1-z special) ≤ g z := by
  have h (k : ℤ) := square_bound univ (fun i => z (leaf i)) (fun i _ => hz.1 _) k
  have h₂ := h 2
  have h₃ := h 3
  have he : (∑ i, z (leaf i)) = 3 + z center - z special := by linarith only [hz.2]
  rw [he] at h₂ h₃
  push_cast at h₂ h₃
  unfold g
  constructor <;> linarith only [h₂,h₃]

theorem budget_square {z : Point} (hz : feasible z) : 0 ≤ g z := by
  rcases le_total (z special) (z center) with h|h
  · exact (mul_nonneg (mul_nonneg (by norm_num) (hz.1 _).1)
      (sub_nonneg.mpr h)).trans (two_pieces hz).1
  · exact (mul_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr h))
      (sub_nonneg.mpr (hz.1 _).2)).trans (two_pieces hz).2

theorem endpoint_squares (y : ℝ) :
    penalty y 0 = 9/160 + 5/8*(y-7/20)^2 ∧
    penalty y y = 1/160 + 5/8*(y-9/20)^2 ∧
    penalty y 1 = 25/160 + 5/8*(y-3/4)^2 := by
  unfold penalty
  constructor
  · ring
  constructor <;> ring

private theorem interpolate {l t u y a : ℝ} (hl : l ≤ t) (hu : t ≤ u)
    (left : a ≤ penalty y l) (right : a ≤ penalty y u) :
    a ≤ 2*(t-l)*(u-t) + penalty y t := by
  rcases (hl.trans hu).eq_or_lt with h|h
  · have eq := hl.antisymm (hu.trans h.ge)
    simpa only [← eq,sub_self,mul_zero,zero_mul,zero_add] using left
  have A := mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr left)
  have B := mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr right)
  have C := mul_nonneg (sub_nonneg.mpr h.le)
    (mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu))
  apply le_of_mul_le_mul_left _ (sub_pos.mpr h)
  unfold penalty at *
  linarith only [A,B,C]

/-- At a fixed center the three endpoint costs give a lower bound
on the entire slice. -/
theorem lower_of_endpoints {z : Point} (hz : feasible z) {c : ℝ}
    (l : c ≤ penalty (z center) 0) (m : c ≤ penalty (z center) (z center))
    (u : c ≤ penalty (z center) 1) : c ≤ q z := by
  unfold q
  rcases le_total (z special) (z center) with h|h
  · have a := interpolate (hz.1 special).1 h l m
    simp only [sub_zero] at a
    exact a.trans (add_le_add_left (two_pieces hz).1 _)
  · exact (interpolate h (hz.1 special).2 m u).trans (add_le_add_left (two_pieces hz).2 _)

/-- Universal lower bound on the entire continuous slice. -/
theorem exact_lower {z : Point} (hz : feasible z) : 1/160 ≤ q z := by
  let y := z center
  obtain ⟨h₀,hy,h₁⟩ := endpoint_squares y
  have l : 1/160 ≤ penalty y 0 := by rw [h₀]; linarith [sq_nonneg (y-7/20)]
  have m : 1/160 ≤ penalty y y := by rw [hy]; linarith [sq_nonneg (y-9/20)]
  have u : 1/160 ≤ penalty y 1 := by rw [h₁]; linarith [sq_nonneg (y-3/4)]
  exact lower_of_endpoints hz l m u

def point (y t : ℝ) (x : Fin 7 → ℝ) : Point
  | none => y
  | some none => t
  | some (some i) => x i

theorem point_ok {y t : ℝ} {x : Fin 7 → ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1)
    (ht : t ∈ Set.Icc (0:ℝ) 1) (hx : ∀ i, x i ∈ Set.Icc (0:ℝ) 1)
    (hs : t + ∑ i, x i = 3+y) : feasible (point y t x) := by
  refine ⟨?_,hs⟩
  rintro (_|_|i)
  · exact hy
  · exact ht
  · exact hx i

/-- Each of the three endpoint cases has a realization for every
center, including both boundary centers. -/
theorem endpoints {y : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1) {t : ℝ}
    (ht : t = 0 ∨ t = y ∨ t = 1) :
    ∃ z, feasible z ∧ z center = y ∧ z special = t ∧ g z = 0 := by
  rcases ht with rfl|rfl|rfl
  · let x (i : Fin 7) := if i.val < 3 then (1:ℝ) else if i.val = 3 then y else 0
    refine ⟨point y 0 x,point_ok hy (by simp) ?_ ?_,rfl,rfl,?_⟩
    · intro i
      unfold x
      split_ifs <;> simp [hy]
    · simp only [Fin.sum_univ_succ]
      norm_num [x]; ring
    · simp only [g,point,center,leaf,special,Fin.sum_univ_succ]
      norm_num [x]; ring
  · let x (i : Fin 7) := if i.val < 3 then (1:ℝ) else 0
    refine ⟨point _ _ x,point_ok hy hy ?_ ?_,rfl,rfl,?_⟩
    · intro i
      unfold x
      split <;> simp
    · simp only [Fin.sum_univ_succ]
      norm_num [x]; ring
    · simp only [g,point,center,leaf,special,Fin.sum_univ_succ]
      norm_num [x]
  · let x (i : Fin 7) := if i.val < 2 then (1:ℝ) else if i.val = 2 then y else 0
    refine ⟨point y 1 x,point_ok hy (by simp) ?_ ?_,rfl,rfl,?_⟩
    · intro i
      unfold x
      split_ifs <;> simp [hy]
    · simp only [Fin.sum_univ_succ]
      norm_num [x]; ring
    · simp only [g,point,center,leaf,special,Fin.sum_univ_succ]
      norm_num [x]; ring

theorem exact_witness :
    ∃ z, feasible z ∧ z center = 9/20 ∧ z special = 9/20 ∧ q z = 1/160 := by
  obtain ⟨z,hz,hy,ht,hg⟩ := endpoints (y := 9/20) (t := 9/20)
    (by norm_num [Set.mem_Icc]) (Or.inr (Or.inl rfl))
  exact ⟨z,hz,hy,ht,by norm_num [q,hg,ht,hy,penalty]⟩

theorem exact_min : IsLeast (q '' {z | feasible z}) (1/160) := by
  obtain ⟨z,hz,_,_,he⟩ := exact_witness
  refine ⟨⟨z,hz,he⟩,?_⟩
  rintro _ ⟨w,hw,rfl⟩
  exact exact_lower hw

end Minlp.BudgetGap
