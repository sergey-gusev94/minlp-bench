module

public import Mathlib.Order.Filter.AtTopBot.Field
public import Mathlib.Order.Interval.Set.Basic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Exact lower bounds for univariate quadratics

The tests work over an arbitrary linearly ordered field, including the
rational coefficients used in separation and the reals used in log curvature.
-/

namespace Minlp
open Set Filter

structure Quadratic (K : Type*) where
  a : K
  b : K
  c : K

namespace Quadratic
variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K] (p : Quadratic K)

def eval (x : K) : K := (p.a*x + p.b)*x + p.c

def vertex : K := -p.b / (2*p.a)

theorem fromLeft {x l : K} (hx : l ≤ x) (hd : 0 ≤ p.a*(x+l) + p.b) :
    p.eval l ≤ p.eval x := by
  unfold eval
  linarith only [mul_nonneg (sub_nonneg.mpr hx) hd]

theorem fromRight {x u : K} (hx : x ≤ u) (hd : p.a*(x+u) + p.b ≤ 0) :
    p.eval u ≤ p.eval x := by
  unfold eval
  linarith only [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hx) hd]

theorem fromVertex (ha : 0 < p.a) (x : K) : p.eval p.vertex ≤ p.eval x := by
  have h : p.vertex * (2*p.a) = -p.b :=
    div_mul_cancel₀ _ (mul_ne_zero two_ne_zero ha.ne')
  unfold eval
  linarith only [mul_nonneg ha.le (sq_nonneg (x-p.vertex)), congrArg (· * x) h,
    congrArg (· * p.vertex) h]

/-- The lower endpoint and any included vertex suffice on a convex ray. -/
private theorem lower_convex {m l x : K} (ha : 0 < p.a) (hl : m ≤ p.eval l)
    (hx : l ≤ x) (hv : l ≤ p.vertex → m ≤ p.eval p.vertex) : m ≤ p.eval x := by
  rcases le_total l p.vertex with h|h
  · exact (hv h).trans (p.fromVertex ha x)
  · have hr := (div_le_iff₀ (mul_pos two_pos ha)).mp h
    apply hl.trans (p.fromLeft hx _)
    linarith only [hr, mul_nonneg ha.le (sub_nonneg.mpr hx)]

/-- Exact lower-bound test for a finite interval. -/
theorem lower_Icc_iff {l u : K} (h : l ≤ u) (m : K) :
    (∀ x ∈ Icc l u, m ≤ p.eval x) ↔
      m ≤ p.eval l ∧ m ≤ p.eval u ∧
        (0 < p.a → p.vertex ∈ Icc l u → m ≤ p.eval p.vertex) := by
  constructor
  · exact fun hall => ⟨hall _ (left_mem_Icc.mpr h), hall _ (right_mem_Icc.mpr h),
      fun _ hv => hall _ hv⟩
  rintro ⟨hl, hu, hv⟩ x ⟨hxl, hxu⟩
  rcases le_or_gt p.a 0 with ha|ha
  · rcases le_total 0 (p.a*(x+l)+p.b) with hd|hd
    · exact hl.trans (p.fromLeft hxl hd)
    · apply hu.trans (p.fromRight hxu _)
      linarith only [hd, mul_nonpos_of_nonpos_of_nonneg ha (sub_nonneg.mpr h)]
  · rcases le_total p.vertex u with hvu|hvu
    · exact p.lower_convex ha hl hxl (fun hvl => hv ha ⟨hvl,hvu⟩)
    · have hr := (le_div_iff₀ (mul_pos two_pos ha)).mp hvu
      apply hu.trans (p.fromRight hxu _)
      linarith only [hr, mul_nonneg ha.le (sub_nonneg.mpr hxu)]

/-- The two cases in which no lower bound can hold on a right ray. -/
theorem tendsToMinusInfinity (h : p.a < 0 ∨ (p.a = 0 ∧ p.b < 0)) :
    Tendsto p.eval atTop atBot := by
  unfold eval
  rcases h with ha|⟨ha, hb⟩
  · exact tendsto_atBot_add_const_right _ p.c <|
      (tendsto_atBot_add_const_right _ p.b (tendsto_id.const_mul_atTop_of_neg ha)).atBot_mul_atTop₀
        tendsto_id
  · simp only [ha, zero_mul, zero_add]
    exact tendsto_atBot_add_const_right _ _ (tendsto_id.const_mul_atTop_of_neg hb)

/-- Exact lower-bound test for a ray, with no artificial upper endpoint. -/
theorem lower_Ici_iff (l m : K) :
    (∀ x ∈ Ici l, m ≤ p.eval x) ↔
      (0 < p.a ∨ (p.a = 0 ∧ 0 ≤ p.b)) ∧ m ≤ p.eval l ∧
        (0 < p.a → l ≤ p.vertex → m ≤ p.eval p.vertex) := by
  constructor
  · intro hall
    refine ⟨?_, hall l (mem_Ici.mpr le_rfl), fun _ hv => hall _ hv⟩
    by_contra h
    have hbad : p.a < 0 ∨ (p.a = 0 ∧ p.b < 0) := by grind
    obtain ⟨x, hx, hn⟩ := ((eventually_ge_atTop l).and
      ((p.tendsToMinusInfinity hbad).eventually (eventually_lt_atBot m))).exists
    exact hn.not_ge (hall x hx)
  rintro ⟨ha, hl, hv⟩ x hx
  rcases ha with ha|⟨ha,hb⟩
  · exact p.lower_convex ha hl hx (hv ha)
  · exact hl.trans (p.fromLeft hx (by simpa only [ha, zero_mul, zero_add] using hb))

end Quadratic
end Minlp
