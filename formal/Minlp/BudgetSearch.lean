module

public import Minlp.BudgetSearchForms
public import Minlp.PolygonMin
public import Minlp.LineCellsSearch

@[expose] public section

/-!
# The finite budget-star search

Each cell and discrete choice generates one compact polygon, possibly empty.
Check the finite list of stationary points and intersections on each polygon.
Lifting all accepted proposals gives a finite subset of the original domain
containing a global minimizer whenever the domain is nonempty.
-/

noncomputable section
open Finset Minlp.PolygonMin
open scoped Classical

namespace Minlp.BudgetStar.Model

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (M : Model ι)

def jobs := (univ : Finset ↥M.regions) ×ˢ M.choices

/-- Number of polygon minimizations, before discarding empty polygons. -/
theorem jobs_card :
    M.jobs.card ≤ if M.nonpos.Nonempty then
      M.cellBound * M.nonpos.card * ∏ v ∈ M.groups, (M.classSize v + 1) else M.cellBound := by
  rw [jobs,card_product,card_univ,Fintype.card_coe,M.choices_card]
  split
  · rw [mul_assoc]
    exact Nat.mul_le_mul_right _ M.regions_card
  · rw [mul_one]; exact M.regions_card

/-- Bounding every class by the full nonpositive set displays the dependence
of the polynomial degree on the number of weight types. -/
theorem jobs_fixed_types :
    M.jobs.card ≤ M.cellBound * max 1 M.nonpos.card * (M.nonpos.card + 1)^M.groups.card := by
  apply M.jobs_card.trans
  split
  · apply Nat.mul_le_mul (Nat.mul_le_mul_left _ (le_max_right _ _))
    rw [← prod_const]
    exact prod_le_prod fun v _ => Nat.add_le_add_right (card_filter_le _ _) _
  · exact (Nat.le_mul_of_pos_right M.cellBound (show 0 < max 1 M.nonpos.card from
      lt_of_lt_of_le Nat.zero_lt_one (le_max_left _ _))).trans
      (Nat.le_mul_of_pos_right _ (by positivity))

def proposals (u : ↥M.regions) (c : M.Choice) :=
  (candidates (M.constraints u c) (M.objective u c)).filter
    (fun p => p ∈ polygon (M.constraints u c))

theorem proposals_card (u : ↥M.regions) (c : M.Choice) :
    let n := M.verticals.card + 2*M.positive.card + 4 + 2
    (M.proposals u c).card ≤ n + n^2 + 1 := by
  have h := M.constraints_card u c
  exact (card_filter_le _ _).trans ((candidate_count _ _).trans
    (Nat.add_le_add_right (Nat.add_le_add h (Nat.pow_le_pow_left h _)) _))

def trials : Finset (ℝ × (ι → ℝ)) :=
  M.jobs.biUnion fun t => (M.proposals t.1 t.2).image (fun p => (p.1,M.liftPoint t.1 t.2 p))

theorem mem_trials {z : ℝ × (ι → ℝ)} :
    z ∈ M.trials ↔ ∃ u : ↥M.regions, ∃ c ∈ M.choices, ∃ p ∈ M.proposals u c,
      (p.1,M.liftPoint u c p) = z := by
  constructor
  · intro h
    obtain ⟨⟨u,c⟩,ht,hz⟩ := mem_biUnion.mp h
    exact ⟨u,c,(mem_product.mp ht).2,mem_image.mp hz⟩
  · rintro ⟨u,c,hc,h⟩
    exact mem_biUnion.mpr ⟨(u,c),mem_product.mpr ⟨mem_univ _,hc⟩,mem_image.mpr h⟩

theorem trials_feasible {z : ℝ × (ι → ℝ)} (h : z ∈ M.trials) : M.feasible z.1 z.2 := by
  obtain ⟨u,c,hc,p,hp,rfl⟩ := M.mem_trials.mp h
  exact ((M.constraints_iff u hc p).mp (mem_filter.mp hp).2).2.2

/-- The count tuple of a structured minimizer need not select the same
leaves on a boundary, but the sorted prefix still attains the optimum. -/
theorem covering_job (hne : M.domain.Nonempty) :
    ∃ u : ↥M.regions, ∃ c ∈ M.choices, ∃ p ∈ polygon (M.constraints u c),
      M.optimal p.1 (M.liftPoint u c p) := by
  by_cases hn : M.nonpos.Nonempty
  · obtain ⟨y,μ,hμ,j,hj,S,hS,ho⟩ := M.mixed_oracle hn hne
    obtain ⟨u,hp⟩ := M.patch_cover (y,μ)
    let k := M.counts S hS.sub
    let c : M.Choice := some (⟨j,hj⟩,k)
    have hc : c ∈ M.choices := by simp [choices,hn,c]
    have h : M.optimal y (M.liftPoint u c (y,μ)) := by
      unfold c
      rw [M.lift_mixed hp]
      exact ho _ (M.cheapest_selected hp j k) (M.selected_counts hp hS)
    exact ⟨u,c,hc,(y,μ),(M.constraints_iff u hc _).mpr ⟨hp,hμ,h.1⟩,h⟩
  · have hc : none ∈ M.choices := by simp [choices,hn]
    obtain ⟨y,μ,hμ,ho⟩ := M.convex_oracle (M.convex_of_none hc) hne
    obtain ⟨u,hp⟩ := M.patch_cover (y,μ)
    have h : M.optimal y (M.liftPoint u none (y,μ)) := by rwa [M.lift_convex hp hc]
    exact ⟨u,none,hc,(y,μ),(M.constraints_iff u hc _).mpr ⟨hp,hμ,h.1⟩,h⟩

theorem trials_complete (hne : M.domain.Nonempty) :
    ∃ z ∈ M.trials, M.optimal z.1 z.2 := by
  obtain ⟨u,c,hc,p,hp,ho⟩ := M.covering_job hne
  obtain ⟨q,hq,hf,hmin⟩ :=
    minimize _ (M.objective u c) (M.polygon_compact u hc) ⟨p,hp⟩
  have le := hmin p hp
  rw [M.objective_eval,M.objective_eval] at le
  exact ⟨(q.1,M.liftPoint u c q),
    M.mem_trials.mpr ⟨u,c,hc,q,mem_filter.mpr ⟨hq,hf⟩,rfl⟩,
    ((M.constraints_iff u hc q).mp hf).2.2,fun t x ht => le.trans (ho.2 t x ht)⟩

theorem trials_nonempty_iff : M.trials.Nonempty ↔ M.domain.Nonempty := by
  constructor
  · rintro ⟨z,h⟩
    exact ⟨z,M.trials_feasible h⟩
  · intro h
    obtain ⟨z,hz,_⟩ := M.trials_complete h
    exact ⟨z,hz⟩

/-- Every least-cost proposal is globally optimal. -/
theorem search_exact {z : ℝ × (ι → ℝ)} (hz : z ∈ M.trials) :
    M.optimal z.1 z.2 ↔ ∀ t ∈ M.trials, M.obj z.1 z.2 ≤ M.obj t.1 t.2 := by
  refine ⟨fun h t ht => h.2 _ _ (M.trials_feasible ht),fun h => ⟨M.trials_feasible hz,?_⟩⟩
  obtain ⟨t,ht,ho⟩ := M.trials_complete ⟨z,M.trials_feasible hz⟩
  exact fun y x hf => (h t ht).trans (ho.2 y x hf)

section Rational

private theorem rat_abs {x : ℝ} (hx : RatReal x) : RatReal |x| := by
  rcases le_total 0 x with h|h
  · rwa [abs_of_nonneg h]
  · rw [abs_of_nonpos h]
    exact hx.neg

omit [DecidableEq ι] in
private theorem rat_sum {f : ι → ℝ} (h : ∀ i, RatReal (f i)) : RatReal (∑ i, f i) := by
  exact rats.sum_mem fun i _ => h i

variable (d : M.RationalData)
include d

omit [DecidableEq ι] in
theorem bound_rational : RatReal M.bound := by
  apply rat_sum
  intro i
  exact ((((rat_abs (d.e i)).mul ((rat_abs d.L).add (rat_abs d.U))).add
    (rat_abs (d.f i))).add (RatReal.two.mul (rat_abs (d.d i)))).div (d.w i)

omit [Fintype ι] [DecidableEq ι] in
theorem boundary_rational (t : Cut ι) : (M.boundary t).Rational := by
  rcases t with ⟨i,k⟩|⟨i,b⟩
  · exact ⟨RatReal.sub (d.e k) (d.e i), RatReal.zero,
      (RatReal.add (d.d k) (d.f k)).sub (RatReal.add (d.d i) (d.f i))⟩
  · refine ⟨d.e i,d.w i,RatReal.add (d.f i) ?_⟩
    split
    · exact RatReal.two.mul (d.d i)
    · exact RatReal.zero

/-- Rational input lines can be inserted in any order. Construct the complete
label set by testing only the two possible extensions of each prior label. -/
theorem rational_enumeration :
    ∃ a b c : Cut ι → ℚ,
      (∀ t, (a t : ℝ) = (M.boundary t).a ∧ (b t : ℝ) = (M.boundary t).b ∧
        (c t : ℝ) = (M.boundary t).c) ∧
      ∀ l : List (Cut ι), l.toFinset = M.verticals ∪ M.breaks →
        LineCells.enumerate a b c l = M.regions ∧
        LineCells.checks a b c l ≤ l.length * (2 * M.cellBound) := by
  let a (t : Cut ι) := (M.boundary_rational d t).1.choose
  let b (t : Cut ι) := (M.boundary_rational d t).2.1.choose
  let c (t : Cut ι) := (M.boundary_rational d t).2.2.choose
  have ha (t : Cut ι) : (a t : ℝ) = (M.boundary t).a := (M.boundary_rational d t).1.choose_spec
  have hb (t : Cut ι) : (b t : ℝ) = (M.boundary t).b := (M.boundary_rational d t).2.1.choose_spec
  have hc (t : Cut ι) : (c t : ℝ) = (M.boundary t).c := (M.boundary_rational d t).2.2.choose_spec
  refine ⟨a,b,c,fun t => ⟨ha t,hb t,hc t⟩,fun l hl => ⟨?_,?_⟩⟩
  · simp only [LineCells.enumerate_eq,hl,ha,hb,hc,regions]
  · have h : M.breaks.card = 2*M.positive.card := by simp [breaks,mul_comm]
    unfold cellBound
    rw [← h]
    apply LineCells.checks_bound a b c l M.verticals M.breaks _ hl.subset
    intro t ht
    obtain ⟨⟨i,k⟩,_,rfl⟩ := mem_map.mp ht
    exact_mod_cast (show (b (.inl (i,k)) : ℝ) = 0 from hb (.inl (i,k)))

private theorem clipRow_rat (u : ↥M.regions) (i : ι) : (M.clipRow u i).Rational := by
  unfold clipRow
  split
  · exact ⟨RatReal.zero,RatReal.zero,RatReal.zero⟩
  split
  · have h := RatReal.two.mul (d.d i)
    exact ⟨(RatReal.neg (d.e i)).div h,(RatReal.neg (d.w i)).div h,(RatReal.neg (d.f i)).div h⟩
  · exact ⟨RatReal.zero,RatReal.zero,RatReal.one⟩

private theorem baseRows_rat (u : ↥M.regions) (S : Finset ι) (i : ι) :
    (M.baseRows u S i).Rational := by
  unfold baseRows
  split
  · exact M.clipRow_rat d u i
  refine ⟨RatReal.zero,RatReal.zero,?_⟩
  split
  · exact RatReal.one
  · exact RatReal.zero

omit [DecidableEq ι] in
private theorem gap_rat {X : ι → Row} (h : ∀ i, (X i).Rational) : (M.gap X).Rational :=
  ⟨RatReal.sub d.γ (rat_sum fun i => RatReal.mul (d.w i) (h i).1),
    (rat_sum fun i => RatReal.mul (d.w i) (h i).2.1).neg,
    RatReal.sub d.β (rat_sum fun i => RatReal.mul (d.w i) (h i).2.2)⟩

omit [DecidableEq ι] in
private theorem forced_rat (j : ι) {X : ι → Row} (h : ∀ i, (X i).Rational) :
    (M.forced j X).Rational := by
  obtain ⟨a,b,c⟩ := M.gap_rat d h
  exact ⟨a.div (d.w j),b.div (d.w j),c.div (d.w j)⟩

theorem leafRows_rational (u : ↥M.regions) (c : M.Choice) (i : ι) :
    (M.leafRows u c i).Rational := by
  rcases c with _|⟨j,k⟩
  · exact M.clipRow_rat d u i
  simp only [leafRows]
  by_cases he : i = j.val
  · rw [he,Function.update_self]
    exact M.forced_rat d _ (M.baseRows_rat d _ _)
  · rw [Function.update_of_ne he]
    exact M.baseRows_rat d _ _ _

omit d in
private theorem opposite_rat {r : Row} (h : r.Rational) : (opposite r).Rational :=
  ⟨h.1.neg,h.2.1.neg,h.2.2.neg⟩

theorem constraints_rational (u : ↥M.regions) (c : M.Choice) :
    ∀ r ∈ M.constraints u c, r.Rational := by
  rw [constraints,forall_mem_union,forall_mem_union,forall_mem_image]
  refine ⟨⟨?_,?_⟩,?_⟩
  · intro t _
    unfold side
    split
    · exact M.boundary_rational d t
    · exact opposite_rat (M.boundary_rational d t)
  · simp only [rectangle,forall_mem_insert,mem_singleton,forall_eq]
    exact ⟨⟨RatReal.one,RatReal.zero,RatReal.neg d.L⟩,
      ⟨RatReal.one.neg,RatReal.zero,d.U⟩,⟨RatReal.zero,RatReal.one,M.bound_rational d⟩,
      ⟨RatReal.zero,RatReal.one.neg,M.bound_rational d⟩⟩
  · rcases c with _|⟨j,k⟩ <;> simp only [budgetRows,forall_mem_insert,mem_singleton,forall_eq]
    · have h := M.gap_rat d (M.clipRow_rat d u)
      exact ⟨h,opposite_rat h⟩
    · have h := M.forced_rat d j (M.baseRows_rat d u (M.selected u j k))
      exact ⟨h,h.1.neg,h.2.1.neg,RatReal.one.sub h.2.2⟩

omit [Fintype ι] [DecidableEq ι] in
private theorem leafQuad_rat (i : ι) {r : Row} (h : r.Rational) :
    (M.leafQuad i r).Rational := by
  obtain ⟨a,b,c⟩ := h
  have hd : RatReal (M.d i) := d.d i
  have he : RatReal (M.e i) := d.e i
  have hf : RatReal (M.f i) := d.f i
  have h₂ := RatReal.two.mul hd
  exact ⟨((hd.mul a).mul a).add (he.mul a), ((h₂.mul a).mul b).add (he.mul b), (hd.mul b).mul b,
    (((h₂.mul a).mul c).add (he.mul c)).add (hf.mul a), ((h₂.mul b).mul c).add (hf.mul b),
    ((hd.mul c).mul c).add (hf.mul c)⟩

theorem objective_rational (u : ↥M.regions) (c : M.Choice) : (M.objective u c).Rational := by
  have h (i : ι) := M.leafQuad_rat d i (M.leafRows_rational d u c i)
  exact ⟨RatReal.add d.a₂ (rat_sum fun i => (h i).1), rat_sum fun i => (h i).2.1,
    rat_sum fun i => (h i).2.2.1, RatReal.add d.a₁ (rat_sum fun i => (h i).2.2.2.1),
    rat_sum fun i => (h i).2.2.2.2.1, RatReal.add d.a₀ (rat_sum fun i => (h i).2.2.2.2.2)⟩

/-- All feasible proposals have rational coordinates and rational cost. -/
theorem trials_rational {z : ℝ × (ι → ℝ)} (h : z ∈ M.trials) :
    RatReal z.1 ∧ (∀ i, RatReal (z.2 i)) ∧ RatReal (M.obj z.1 z.2) := by
  obtain ⟨u,c,_,p,hp,rfl⟩ := M.mem_trials.mp h
  have hq := M.objective_rational d u c
  obtain ⟨hx,hy⟩ := rational (M.constraints_rational d u c) hq (mem_filter.mp hp).1
  refine ⟨hx,fun i => ?_,?_⟩
  · obtain ⟨a,b,e⟩ := M.leafRows_rational d u c i
    exact ((a.mul hx).add (b.mul hy)).add e
  · change RatReal (M.obj p.1 (M.liftPoint u c p))
    rw [← M.objective_eval,Quad.eval,sq,sq]
    obtain ⟨xx,xy,yy,x,y,e⟩ := hq
    exact (((((xx.mul (hx.mul hx)).add ((xy.mul hx).mul hy)).add (yy.mul (hy.mul hy))).add
      (x.mul hx)).add (y.mul hy)).add e

end Rational
end Minlp.BudgetStar.Model
