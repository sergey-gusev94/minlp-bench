module

public import Minlp.IntegerEnergy
public import Mathlib.Order.Int.LeastGreatest
public import Mathlib.Order.Interval.Set.OrdConnected
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Finite energy covers

The general certificate, the singleton test, row averaging and elimination of a
free objective carrier in `report/topics/finite-energy-cover/method.tex`.
All costs are oriented for minimization. The univariate bounds apply to every
nonempty integer interval, including a ray or the whole line.
-/

noncomputable section
namespace Minlp.EnergyCover
open Finset

section Filter
variable {X : Type*} {S : Set X} {C : Finset X} {F : X → ℝ}

/-- Even a failed minimizer can supply a certified bound for early termination
at another feasible point of the same value. -/
theorem certificate (cover : ∀ x ∈ S, x ∈ C) {u : ℝ} (bound : ∀ x ∈ C, u ≤ F x)
    {y : X} (hy : y ∈ S) (tie : F y = u) :
    IsLeast (F '' S) u :=
  ⟨⟨y, hy, tie⟩, by rintro _ ⟨x, hx, rfl⟩; exact bound x (cover x hx)⟩

/-- The second pass scans the entire cover including points above its
unfiltered minimum. Empty scans correspond exactly to empty feasible sets. -/
theorem filtered [DecidablePred (· ∈ S)] (cover : ∀ x ∈ S, x ∈ C) :
    (C.filter (· ∈ S)).Nonempty ↔ S.Nonempty :=
  ⟨fun ⟨x, hx⟩ => ⟨x, (mem_filter.mp hx).2⟩,
   fun ⟨x, hx⟩ => ⟨x, mem_filter.mpr ⟨cover x hx, hx⟩⟩⟩

theorem scan [DecidablePred (· ∈ S)] (cover : ∀ x ∈ S, x ∈ C) (h : S.Nonempty)
    (F : X → ℝ) :
    ∃ x ∈ C.filter (· ∈ S), IsLeast (F '' S) (F x) := by
  obtain ⟨x, hx, low⟩ := (C.filter (· ∈ S)).exists_min_image F ((filtered cover).mpr h)
  refine ⟨x, hx, certificate (C := C.filter (· ∈ S)) ?_ low (mem_filter.mp hx).2 rfl⟩
  exact fun y hy => mem_filter.mpr ⟨cover y hy, hy⟩
end Filter

section Integer
open Set
variable {D : Set ℤ} {t : ℤ} {p : Quadratic ℝ}

/-- Clamp the rounded vertex. If it is outside the interval, the interval
is entirely on one side and has a finite endpoint there. -/
theorem clamped (ha : 0 < p.a) (hd : D.OrdConnected) (ne : D.Nonempty) :
    ∃ t ∈ D, (t = round p.vertex ∨ IsLeast D t ∨ IsGreatest D t) ∧
      ∀ x ∈ D, p.eval t ≤ p.eval x := by
  by_cases h : round p.vertex ∈ D
  · exact ⟨_, h, Or.inl rfl, fun x _ => IntegerEnergy.integer_min p (Or.inl ha) x⟩
  by_cases l : ∀ x ∈ D, round p.vertex ≤ x
  · obtain ⟨t, ht, hh⟩ := Int.exists_least_of_bdd ⟨_, l⟩ ne
    refine ⟨t, ht, Or.inr (Or.inl ⟨ht, fun _ hn => hh _ hn⟩), fun x hx => ?_⟩
    have he := IntegerEnergy.bounded_min p (hh x hx) ha x ⟨hh x hx, le_rfl⟩
    rw [Set.projIcc_of_le_left _ (l t ht)] at he
    exact he
  push Not at l
  obtain ⟨u, hu, lt⟩ := l
  have r (x : ℤ) (hx : x ∈ D) : x ≤ round p.vertex := by
    by_contra! hx'
    exact h (hd.out hu hx ⟨lt.le, hx'.le⟩)
  obtain ⟨t, ht, hh⟩ := Int.exists_greatest_of_bdd ⟨_, r⟩ ne
  refine ⟨t, ht, Or.inr (Or.inr ⟨ht, fun _ hn => hh _ hn⟩), fun x hx => ?_⟩
  have he := IntegerEnergy.bounded_min p (hh x hx) ha x ⟨le_rfl, hh x hx⟩
  rw [Set.projIcc_of_right_le _ (r t ht)] at he
  exact he

/-- Including ties, every minimum is a clamped floor or ceiling.
A point strictly below both must be the upper endpoint, and conversely
a point strictly above both must be the lower endpoint. -/
theorem minimizers (ha : 0 < p.a) (hd : D.OrdConnected) (ht : t ∈ D)
    (low : ∀ x ∈ D, p.eval t ≤ p.eval x) :
    t = ⌊p.vertex⌋ ∨ t = ⌈p.vertex⌉ ∨
      (t < ⌊p.vertex⌋ ∧ IsGreatest D t) ∨ (⌈p.vertex⌉ < t ∧ IsLeast D t) := by
  have vertex : p.vertex * (2*p.a) = -p.b := div_mul_cancel₀ _ (mul_ne_zero two_ne_zero ha.ne')
  have bound := Int.ceil_le_floor_add_one p.vertex
  by_cases l : t < ⌊p.vertex⌋
  · refine Or.inr (Or.inr (Or.inl ⟨l, ht, ?_⟩))
    intro x hx
    by_contra! lt
    have le := Int.le_floor.mp (show t+1 ≤ ⌊p.vertex⌋ by omega)
    have cmp := low (t+1) (hd.out ht hx ⟨by omega, by omega⟩)
    unfold Quadratic.eval at cmp
    push_cast at le cmp
    linarith only [cmp, mul_le_mul_of_nonneg_left le ha.le, vertex, ha]
  by_cases r : ⌈p.vertex⌉ < t
  · refine Or.inr (Or.inr (Or.inr ⟨r, ht, ?_⟩))
    intro x hx
    by_contra! lt
    have le := Int.ceil_le.mp (show ⌈p.vertex⌉ ≤ t-1 by omega)
    have cmp := low (t-1) (hd.out hx ht ⟨by omega, by omega⟩)
    unfold Quadratic.eval at cmp
    push_cast at le cmp
    linarith only [cmp, mul_le_mul_of_nonneg_left le ha.le, vertex, ha]
  exact (show t = ⌊p.vertex⌋ ∨ t = ⌈p.vertex⌉ by omega).imp_right Or.inl

/-- Every competing integer pays at least the increase at its first step
away from a minimum. No gap is required on a missing side. -/
theorem neighbor (ha : 0 < p.a) (hd : D.OrdConnected) (ht : t ∈ D)
    (low : ∀ x ∈ D, p.eval t ≤ p.eval x) {x : ℤ} (hx : x ∈ D) (ne : x ≠ t) :
    ∃ z ∈ D, (z = t - 1 ∨ z = t + 1) ∧ p.eval z ≤ p.eval x := by
  rcases ne.lt_or_gt with h | h
  · have hz : t - 1 ∈ D := hd.out hx ht ⟨by omega, by omega⟩
    have step := low _ hz
    simp only [Quadratic.eval, Int.cast_sub, Int.cast_one] at step
    have le : (x : ℝ) ≤ ↑(t-1 : ℤ) := by exact_mod_cast (show x ≤ t-1 by omega)
    refine ⟨_, hz, Or.inl rfl, p.fromRight le ?_⟩
    push_cast at le ⊢
    linarith only [step, mul_le_mul_of_nonneg_left le ha.le, ha]
  · have hz : t + 1 ∈ D := hd.out ht hx ⟨by omega, by omega⟩
    have step := low _ hz
    simp only [Quadratic.eval, Int.cast_add, Int.cast_one] at step
    have le : (↑(t+1 : ℤ) : ℝ) ≤ x := by exact_mod_cast (show t+1 ≤ x by omega)
    refine ⟨_, hz, Or.inr rfl, p.fromLeft le ?_⟩
    push_cast at le ⊢
    linarith only [step, mul_le_mul_of_nonneg_left le ha.le, ha]
end Integer

section Singleton
variable {I : Type*} [Fintype I]

def value (c : ℝ) (g : I → ℤ → ℝ) (x : I → ℤ) := c + ∑ i, g i (x i)

/-- The gap condition ranges only over alternatives, so it is vacuous at
a fixed coordinate. It covers any separable energy including signed offsets. -/
theorem singleton {D : I → Set ℤ} {g : I → ℤ → ℝ} {c : ℝ} {t : I → ℤ}
    (ht : ∀ i, t i ∈ D i) (ok : value c g t ≤ 0)
    (gap : ∀ i, ∀ z ∈ D i, z ≠ t i → -value c g t < g i z - g i (t i)) (x : I → ℤ) :
    ((∀ i, x i ∈ D i) ∧ value c g x ≤ 0) ↔ x = t := by
  classical
  refine ⟨?_, fun e => e ▸ And.intro ht ok⟩
  rintro ⟨hx, bound⟩
  have h (i : I) : 0 ≤ g i (x i) - g i (t i) := by
    by_cases eq : x i = t i
    · simp [eq]
    · exact (neg_nonneg.mpr ok).trans (gap i _ (hx i) eq).le
  funext i
  by_contra ne
  have lower := (gap i _ (hx i) ne).trans_le
    (single_le_sum (s := univ) (fun j _ => h j) (mem_univ i))
  rw [sum_sub_distrib] at lower
  unfold value at lower bound
  linarith

/-- It suffices to examine the two neighbors of each clamped minimum. -/
theorem singleton_quadratic {D : I → Set ℤ} {q : I → Quadratic ℝ} {c : ℝ} {t : I → ℤ}
    (ha : ∀ i, 0 < (q i).a) (hd : ∀ i, (D i).OrdConnected) (ht : ∀ i, t i ∈ D i)
    (low : ∀ i, ∀ z ∈ D i, (q i).eval (t i) ≤ (q i).eval z)
    (ok : value c (fun i z => (q i).eval z) t ≤ 0)
    (test : ∀ i, ∀ z ∈ D i, z = t i - 1 ∨ z = t i + 1 →
      -value c (fun j w => (q j).eval w) t < (q i).eval z - (q i).eval (t i)) (x : I → ℤ) :
    ((∀ i, x i ∈ D i) ∧ value c (fun i z => (q i).eval z) x ≤ 0) ↔ x = t := by
  refine singleton ht ok ?_ x
  intro i y hy ne
  obtain ⟨z, hz, side, le⟩ := neighbor (ha i) (hd i) (ht i) (low i) hy ne
  exact (test i z hz side).trans_le (sub_le_sub le le_rfl)

def midpoint (p q : Quadratic ℝ) : Quadratic ℝ :=
  ⟨(p.a + q.a)/2, (p.b + q.b)/2, (p.c + q.c)/2⟩

theorem midpoint_pos {p q : Quadratic ℝ} (hp : 0 < p.a) (hq : 0 < q.a) :
    0 < (midpoint p q).a := half_pos (add_pos hp hq)

/-- The pair of source rows may have different minimizers. The argument
also allows nonzero margins on either row. -/
theorem midpoint_row {c d s t : ℝ} {p q : I → Quadratic ℝ} {x : I → ℤ}
    (hp : value c (fun i z => (p i).eval z) x ≤ s)
    (hq : value d (fun i z => (q i).eval z) x ≤ t) :
    value ((c+d)/2) (fun i z => (midpoint (p i) (q i)).eval z) x ≤ (s+t)/2 := by
  have eq (i : I) : (midpoint (p i) (q i)).eval (x i) =
      ((p i).eval (x i) + (q i).eval (x i))/2 := by unfold midpoint Quadratic.eval; ring
  simp only [value, eq, div_eq_mul_inv, ← sum_mul, sum_add_distrib] at *
  linarith

end Singleton

section Carrier
variable {X : Type*} {a k σ z : ℝ} {Z : Set ℝ}

/-- Choose the finite side dictated by the sign of the oriented slope.
The opposite side can be absent. -/
def Endpoint (a k σ : ℝ) (Z : Set ℝ) (z : ℝ) : Prop :=
  (0 < σ*k/a ∧ IsLeast Z z) ∨ (σ*k/a < 0 ∧ IsGreatest Z z)

theorem fiber (ha : a ≠ 0) (endpt : Endpoint a k σ Z z) (g r : ℝ) :
    let u := (z-r)/a
    a*u + r ∈ Z ∧ σ*(k*u + g) = σ*(g + (k/a)*(z-r)) ∧
      ∀ v : ℝ, a*v + r ∈ Z → σ*(k*u + g) ≤ σ*(k*v + g) ∧
        (σ*(k*u + g) = σ*(k*v + g) → u = v) := by
  intro u
  have tight : a*u + r = z := by unfold u; rw [mul_div_cancel₀ _ ha]; ring
  have hz : z ∈ Z := endpt.elim (fun h => h.2.1) (fun h => h.2.1)
  refine ⟨tight.symm ▸ hz, by unfold u; ring, fun v hv => ?_⟩
  have diff : σ*(k*v + g) - σ*(k*u + g) = σ*k/a * (a*v + r - z) := by
    rw [← tight, add_sub_add_right_eq_sub, ← mul_sub a, ← mul_assoc, div_mul_cancel₀ _ ha]
    ring
  by_cases eq : u = v
  · exact ⟨eq ▸ le_rfl, fun _ => eq⟩
  have ne : a*v + r ≠ z := by
    rw [← tight]
    exact fun h => eq (mul_left_cancel₀ ha (add_right_cancel h)).symm
  have strict : σ*(k*u + g) < σ*(k*v + g) := by
    rw [← sub_pos, diff]
    rcases endpt with ⟨pos, l⟩ | ⟨neg, u⟩
    · exact mul_pos pos (sub_pos.mpr ((l.2 hv).lt_of_ne ne.symm))
    · exact mul_pos_of_neg_of_neg neg (sub_neg.mpr ((u.2 hv).lt_of_ne ne))
  exact ⟨strict.le, fun h => (strict.ne h).elim⟩

/-- The same lower bounds give the same optimal value even if it is
unattained or the objective is unbounded below. -/
theorem carrier_bounds (ha : a ≠ 0) (endpt : Endpoint a k σ Z z)
    (S : Set X) (g r : X → ℝ) :
    lowerBounds ((fun x => σ*(g x + (k/a)*(z-r x))) '' S) =
      lowerBounds {y | ∃ x ∈ S, ∃ u : ℝ, a*u + r x ∈ Z ∧ σ*(k*u + g x) = y} := by
  ext v
  constructor
  · rintro low _ ⟨t, ht, u, hu, rfl⟩
    have e := fiber ha endpt (g t) (r t)
    exact (low ⟨t, ht, rfl⟩).trans (e.2.1.ge.trans (e.2.2 u hu).1)
  · rintro low _ ⟨t, ht, rfl⟩
    have e := fiber ha endpt (g t) (r t)
    exact low ⟨t, ht, _, e.1, e.2.1⟩

/-- The reduced and original optimization problems have exactly the same
attained optimal values, including when the endpoint is the upper side. -/
theorem carrier (ha : a ≠ 0) (endpt : Endpoint a k σ Z z)
    (S : Set X) (g r : X → ℝ) (v : ℝ) :
    IsLeast ((fun x => σ*(g x + (k/a)*(z-r x))) '' S) v ↔
      IsLeast {y | ∃ x ∈ S, ∃ u : ℝ, a*u + r x ∈ Z ∧ σ*(k*u + g x) = y} v := by
  unfold IsLeast
  rw [carrier_bounds ha endpt]
  refine and_congr_left fun low => ?_
  constructor
  · rintro ⟨x, hx, rfl⟩
    have e := fiber ha endpt (g x) (r x)
    exact ⟨x, hx, _, e.1, e.2.1⟩
  · rintro ⟨x, hx, u, hu, rfl⟩
    have e := fiber ha endpt (g x) (r x)
    exact ⟨x, hx, le_antisymm (e.2.1.ge.trans (e.2.2 u hu).1)
      (low ⟨x, hx, _, e.1, e.2.1⟩)⟩

end Carrier
end Minlp.EnergyCover
