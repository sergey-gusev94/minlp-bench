module

public import Minlp.PolygonMinData
public import Minlp.FiniteFarkas
public import Mathlib.Topology.Order.Compact

@[expose] public section

/-!
# Exact quadratic search on compact polygons

The budget-star oracle uses closed cells which may be segments or points.
Among minimizers, maximize the squared norm as in `QuadraticBox`. A direction
parallel to every tight row permits small steps of either sign. The objective
has zero slope in each such direction. It cannot also have zero quadratic
coefficient in a nonzero parallel direction, since then one of the two steps
would increase the tie breaker at the same minimum.
-/

noncomputable section
open Finset Filter
open scoped Classical Topology

namespace Minlp.PolygonMin
variable {S : Finset Row} {q : Quad} {p d : ℝ × ℝ}

private def tangent (S : Finset Row) (p d : ℝ × ℝ) :=
  ∀ r ∈ S, r.eval p = 0 → r.a*d.1 + r.b*d.2 = 0

private def step (p d : ℝ × ℝ) (t : ℝ) := (p.1+t*d.1, p.2+t*d.2)

private theorem nearby (hp : p ∈ polygon S) (hd : tangent S p d) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ), step p d t ∈ polygon S := by
  have h : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ r : S,
      0 ≤ r.val.eval p + t*(r.val.a*d.1 + r.val.b*d.2) :=
    eventually_all.mpr fun r => small_step _ _ (hp _ r.property)
      (fun he => (hd _ r.property he).ge)
  filter_upwards [h] with t ht
  intro r hr
  rw [show r.eval (step p d t) = r.eval p + t*(r.a*d.1 + r.b*d.2) by
    unfold Row.eval step; dsimp; ring]
  exact ht ⟨r,hr⟩

private def slope (q : Quad) (p d : ℝ × ℝ) :=
  q.dx.eval p * d.1 + q.dy.eval p * d.2

private def bend (q : Quad) (d : ℝ × ℝ) := q.xx*d.1^2 + q.xy*d.1*d.2 + q.yy*d.2^2

private theorem along (q : Quad) (p d : ℝ × ℝ) (t : ℝ) :
    q.eval (step p d t) = q.eval p + t*(slope q p d + t*bend q d) := by
  simp only [Quad.eval, step, slope, Quad.dx, Quad.dy, Row.eval, bend]
  ring

private theorem slope_nonneg (hp : p ∈ polygon S) (opt : ∀ z ∈ polygon S, q.eval p ≤ q.eval z)
    (hd : tangent S p d) : 0 ≤ slope q p d := by
  by_contra! h
  have neg := small_step (-(slope q p d)/2) (-(bend q d)) (by linarith) (by
    intro he; linarith)
  obtain ⟨t, ⟨ht,hr⟩, hpos⟩ := (((nearby hp hd).and neg).and
    (self_mem_nhdsWithin (s := Set.Ioi (0:ℝ)))).exists
  have sl : slope q p d + t*bend q d < 0 := by linarith
  have red := opt _ ht
  rw [along] at red
  exact (add_lt_of_neg_right _ (mul_neg_of_pos_of_neg hpos sl)).not_ge red

private theorem opposite (hd : tangent S p d) : tangent S p (-d) := by
  intro r hr he
  simp only [Prod.fst_neg, Prod.snd_neg, mul_neg, ← neg_add, hd r hr he, neg_zero]

private theorem stationary (hp : p ∈ polygon S) (opt : ∀ z ∈ polygon S, q.eval p ≤ q.eval z)
    (hd : tangent S p d) : slope q p d = 0 := by
  have hl := slope_nonneg hp opt (opposite hd)
  simp only [slope, Prod.fst_neg, Prod.snd_neg, mul_neg, ← neg_add] at hl
  exact le_antisymm (neg_nonneg.mp hl) (slope_nonneg hp opt hd)

private def normSq (z : ℝ × ℝ) := z.1^2 + z.2^2

private theorem curved (hp : p ∈ polygon S) (opt : ∀ z ∈ polygon S, q.eval p ≤ q.eval z)
    (best : ∀ z ∈ polygon S, q.eval z = q.eval p → normSq z ≤ normSq p)
    (hd : tangent S p d) (ne : d.1 ≠ 0 ∨ d.2 ≠ 0) : bend q d ≠ 0 := by
  intro hz
  obtain ⟨t, ⟨ht,hr⟩, hpos⟩ := (((nearby hp hd).and (nearby hp (opposite hd))).and
    (self_mem_nhdsWithin (s := Set.Ioi (0:ℝ)))).exists
  have plus := best _ ht (by simp [along, stationary hp opt hd, hz])
  have minus := best _ hr (by
    have hz' : bend q (-d) = 0 := by simpa [bend] using hz
    simp [along, stationary hp opt (opposite hd), hz'])
  have hpos' : 0 < normSq d := by
    rcases ne with h|h
    · exact add_pos_of_pos_of_nonneg (sq_pos_of_ne_zero h) (sq_nonneg _)
    · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero h)
  have strict := mul_pos (sq_pos_of_pos (show 0 < t from hpos)) hpos'
  simp only [normSq, step, Prod.fst_neg, Prod.snd_neg] at plus minus strict
  linarith only [plus, minus, strict]

private theorem intersect_eq {r s : Row} (hr : r.eval p = 0) (hs : s.eval p = 0)
    (hne : r.det s ≠ 0) : intersect r s = p := by
  unfold Row.eval at hr hs
  refine Prod.ext ((div_eq_iff hne).mpr ?_) ((div_eq_iff hne).mpr ?_)
  · unfold Row.det
    linarith only [congrArg (fun t => t*s.b) hr, congrArg (fun t => t*r.b) hs]
  · unfold Row.det
    linarith only [congrArg (fun t => t*s.a) hr, congrArg (fun t => t*r.a) hs]

private theorem candidate (hp : p ∈ polygon S) (opt : ∀ z ∈ polygon S, q.eval p ≤ q.eval z)
    (best : ∀ z ∈ polygon S, q.eval z = q.eval p → normSq z ≤ normSq p) :
    p ∈ candidates S q := by
  by_cases active : ∃ r ∈ S, r.eval p = 0 ∧ (r.a ≠ 0 ∨ r.b ≠ 0)
  · obtain ⟨r, hr, hrp, nz⟩ := active
    apply mem_insert_of_mem
    by_cases vertex : ∃ s ∈ S, s.eval p = 0 ∧ r.det s ≠ 0
    · obtain ⟨s, hs, hsp, det⟩ := vertex
      exact mem_union_right _ (mem_image.mpr
        ⟨(r,s), mem_product.mpr ⟨hr,hs⟩, intersect_eq hrp hsp det⟩)
    have par : tangent S p (r.b, -r.a) := by
      intro s hs hsp
      have parallel : r.det s = 0 := by_contra fun ne => vertex ⟨s, hs, hsp, ne⟩
      unfold Row.det at parallel
      dsimp
      linarith
    have deriv : (q.edge r).eval p = 0 := by
      have h := stationary hp opt par
      simp only [slope, Quad.dx, Quad.dy, Row.eval] at h
      simp only [Quad.edge, Row.eval]
      linarith
    have det : r.det (q.edge r) ≠ 0 := by
      have ns := curved hp opt best par (by simpa [or_comm] using nz)
      have eq : r.det (q.edge r) = -2 * bend q (r.b, -r.a) := by
        simp only [Row.det, Quad.edge, bend]; ring
      rw [eq]
      exact mul_ne_zero (by norm_num) ns
    exact mem_union_left _ (mem_image.mpr ⟨r, hr, intersect_eq hrp deriv det⟩)
  · have free (d : ℝ × ℝ) : tangent S p d := by
      intro r hr h
      have ha : r.a = 0 := by_contra fun ne => active ⟨r, hr, h, Or.inl ne⟩
      have hb : r.b = 0 := by_contra fun ne => active ⟨r, hr, h, Or.inr ne⟩
      simp [ha,hb]
    have hx : q.dx.eval p = 0 := by simpa [slope] using stationary hp opt (free (1,0))
    have hy : q.dy.eval p = 0 := by simpa [slope] using stationary hp opt (free (0,1))
    have hxx : q.xx ≠ 0 := by
      simpa [bend] using curved hp opt best (free (1,0)) (Or.inl one_ne_zero)
    have det : q.dx.det q.dy ≠ 0 := by
      have eq : bend q (q.xy, -2*q.xx) = q.xx * q.dx.det q.dy := by
        simp only [bend, Quad.dx, Quad.dy, Row.det]; ring
      have nz := curved hp opt best (free (q.xy, -2*q.xx))
        (Or.inr (mul_ne_zero (by norm_num) hxx))
      exact fun he => nz (by rw [eq, he, mul_zero])
    exact mem_insert.mpr (Or.inl (intersect_eq hx hy det).symm)

/-- Every nonempty compact polygon has an optimal point in the finite list.
This also handles a segment, a point and a singular objective Hessian. -/
theorem minimize (S : Finset Row) (q : Quad) (hc : IsCompact (polygon S))
    (hne : (polygon S).Nonempty) :
    ∃ p ∈ candidates S q, p ∈ polygon S ∧ ∀ u ∈ polygon S, q.eval p ≤ q.eval u := by
  have hq : Continuous q.eval := by unfold Quad.eval; fun_prop
  have hn : Continuous normSq := by unfold normSq; fun_prop
  obtain ⟨z,hz,opt⟩ := hc.exists_isMinOn hne hq.continuousOn
  obtain ⟨p,⟨hp,he⟩,best⟩ :=
    (hc.inter_right (isClosed_eq hq (continuous_const (y := q.eval z)))).exists_isMaxOn
      ⟨z,hz,rfl⟩ hn.continuousOn
  change q.eval p = q.eval z at he
  have ho : ∀ u ∈ polygon S, q.eval p ≤ q.eval u :=
    fun u hu => he.le.trans (isMinOn_iff.mp opt u hu)
  exact ⟨p, candidate hp ho (fun u hu eq => isMaxOn_iff.mp best u ⟨hu,eq.trans he⟩), hp, ho⟩

/-- A test for an empty polygon and a bound for the work on one polygon. -/
theorem empty_iff (hc : IsCompact (polygon S)) (q : Quad) :
    polygon S = ∅ ↔ ∀ p ∈ candidates S q, p ∉ polygon S := by
  constructor
  · intro h
    simp [h]
  intro h
  by_contra ne
  obtain ⟨p, hm, hp, _⟩ := minimize S q hc (Set.nonempty_iff_ne_empty.mpr ne)
  exact h p hm hp

theorem candidate_count (S : Finset Row) (q : Quad) :
    (candidates S q).card ≤ S.card + S.card^2 + 1 := by
  unfold candidates
  refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
  apply (card_union_le _ _).trans
  apply Nat.add_le_add card_image_le
  exact card_image_le.trans (by rw [card_product, sq])

private theorem rational_intersect {r s : Row} (hr : r.Rational) (hs : s.Rational) :
    RatReal (intersect r s).1 ∧ RatReal (intersect r s).2 := by
  obtain ⟨ra,rb,rc⟩ := hr
  obtain ⟨sa,sb,sc⟩ := hs
  have hd : RatReal (r.det s) := (ra.mul sb).sub (rb.mul sa)
  exact ⟨((rb.mul sc).sub (rc.mul sb)).div hd, ((rc.mul sa).sub (ra.mul sc)).div hd⟩

/-- Every proposal uses rational operations on the input coefficients. -/
theorem rational (hS : ∀ r ∈ S, Row.Rational r) (hq : Quad.Rational q)
    (hp : p ∈ candidates S q) : RatReal p.1 ∧ RatReal p.2 := by
  obtain ⟨xx,xy,yy,x,y,_⟩ := hq
  rcases mem_insert.mp hp with rfl | hp
  · exact rational_intersect (r := q.dx) (s := q.dy)
      ⟨RatReal.two.mul xx, xy, x⟩ ⟨xy, RatReal.two.mul yy, y⟩
  rcases mem_union.mp hp with edge | vertex
  · obtain ⟨r, hr, rfl⟩ := mem_image.mp edge
    obtain ⟨a,b,_⟩ := hS r hr
    exact rational_intersect (s := q.edge r) (hS r hr)
      ⟨((RatReal.two.mul b).mul xx).sub (a.mul xy),
        (b.mul xy).sub ((RatReal.two.mul a).mul yy), (b.mul x).sub (a.mul y)⟩
  · obtain ⟨⟨r,s⟩, hs, rfl⟩ := mem_image.mp vertex
    exact rational_intersect (hS r (mem_product.mp hs).1) (hS s (mem_product.mp hs).2)

end Minlp.PolygonMin
