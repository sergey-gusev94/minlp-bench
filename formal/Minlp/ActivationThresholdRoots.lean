module

public import Minlp.ActivationThreshold
public import Minlp.ActivationFacesCover
public import Mathlib.Algebra.Polynomial.Roots

@[expose] public section

/-!
# Exact isolated thresholds from the fixed-mask charts

The family of all validity rows and pairwise cost comparisons is finite.
Its roots are used only to justify the stopping rule. For a sufficiently
short leaf the two charts queried at its left endpoint determine the
threshold, including when the switch is at the right endpoint.
-/

noncomputable section
open Finset Polynomial
namespace Minlp.ActivationCovers.Block
open Components

variable {I D : Type*} [Fintype I] [DecidableEq I] {q : ℕ} {p : Block I}

/-- Specialize the lifted chart to its scalar score. -/
def poly (r : Row 5) : Polynomial ℝ :=
  C (r.slope 2) * X^2 + C (r.slope 0) * X + C r.intercept

theorem eval_poly (r : Row 5) (s : ℝ) :
    (poly r).eval s = r.eval (lift (axis s)) := by
  simp [poly, Row.eval, score, Fin.sum_univ_succ, lift, axis]
  ring

theorem continuous_eval (r : Row 5) : Continuous fun s => r.eval (lift (axis s)) := by
  simp_rw [← eval_poly, poly, eval_add, eval_mul, eval_C, eval_pow, eval_X]
  fun_prop

/-- The zero polynomial cannot cause a change. -/
def rootsOf (P : Polynomial ℝ) := {x | P.eval x = 0 ∧ P ≠ 0}

theorem roots_finite (P : Polynomial ℝ) : (rootsOf P).Finite := by
  by_cases h : P = 0
  · simp [rootsOf, h]
  exact (Polynomial.finite_setOfPred_isRoot h).subset fun _ hx => hx.1

variable (table : D → Chart 5 q) (ind : D → Finset I)

def events : Set ℝ :=
  ⋃ j, (⋃ k, rootsOf (poly ((table j).test k))) ∪
    ⋃ k, rootsOf (poly (table j).cost - poly (table k).cost)

theorem events_finite [Fintype D] : (events table).Finite :=
  Set.finite_iUnion fun _ => (Set.finite_iUnion fun _ => roots_finite _).union
    (Set.finite_iUnion fun _ => roots_finite _)

def Separated (E : Set ℝ) (δ : ℝ) := ∀ x ∈ E, ∀ y ∈ E, x < y → δ ≤ y - x

/-- The bisection proof works for any certified positive separation.
A positive one always exists, even for irrational chart data. -/
theorem spacing {E : Set ℝ} (h : E.Finite) : ∃ δ > 0, Separated E δ := by
  let F := (h.toFinset ×ˢ h.toFinset).filter fun z => z.1 < z.2
  by_cases ne : F.Nonempty
  · obtain ⟨⟨a,b⟩,hab,best⟩ := exists_min_image F (fun z => z.2 - z.1) ne
    exact ⟨b-a,sub_pos.mpr (mem_filter.mp hab).2,fun x hx y hy lt =>
      best (x,y) (by simp [F,hx,hy,lt])⟩
  exact ⟨1,one_pos,fun x hx y hy lt => (ne ⟨(x,y),by simp [F,hx,hy,lt]⟩).elim⟩

theorem persists {l r : ℝ} (h : l ≤ r)
    (none : ∀ x ∈ Set.Ico l r, x ∉ events table)
    (j : D) (a : Valid (table j) (lift (axis l))) :
    Valid (table j) (lift (axis r)) := by
  intro k
  by_contra! neg
  let f := (table j).test k
  obtain ⟨x,hx,e⟩ := intermediate_value_Icc' h (continuous_eval f).continuousOn
    (show (0 : ℝ) ∈ Set.Icc _ _ from ⟨neg.le,a k⟩)
  have lt := hx.2.lt_of_ne (by intro eq; subst x; exact neg.ne e)
  apply none x ⟨hx.1,lt⟩
  refine Set.mem_iUnion.mpr ⟨j, .inl (Set.mem_iUnion.mpr ⟨k,?_,?_⟩)⟩
  · exact (eval_poly f x).trans e
  · intro zero
    exact neg.ne ((eval_poly f r).symm.trans (by rw [zero, eval_zero]))

/-- Every valid chart has the optimum value for its own mask, and
every mask has at least one valid description at every score. -/
structure Charts (p : Block I) : Prop where
  sound : ∀ s j, Valid (table j) (lift (axis s)) →
    (table j).cost.eval (lift (axis s)) = p.value s (ind j)
  complete : ∀ s A, ∃ j, Valid (table j) (lift (axis s)) ∧ ind j = A

variable {table ind}

theorem cheaper {l r : ℝ} (h : (p.switches l r).Nonempty) :
    p.value l (p.greatest l) < p.value l (p.greatest r) := by
  obtain ⟨i,hi⟩ := h
  obtain ⟨on,off⟩ := mem_sdiff.mp hi
  refine (p.greatest_optimal l _).lt_of_ne fun eq => off ?_
  exact (p.exists_greatest l).choose_spec.2 _
    (fun A => eq.symm.trans_le (p.greatest_optimal l A)) on

theorem comparison_event {j k : D} {l x : ℝ}
    (strict : (table j).cost.eval (lift (axis l)) < (table k).cost.eval (lift (axis l)))
    (tie : (table j).cost.eval (lift (axis x)) = (table k).cost.eval (lift (axis x))) :
    x ∈ events table := by
  refine Set.mem_iUnion.mpr ⟨j, .inr (Set.mem_iUnion.mpr ⟨k,?_,?_⟩)⟩
  · rw [eval_sub, eval_poly, eval_poly, tie, sub_self]
  intro zero
  apply strict.ne
  rw [← eval_poly, ← eval_poly, sub_eq_zero.mp zero]

theorem Charts.event_between (T : Charts table ind p) {l r : ℝ} (h : l ≤ r)
    (ne : (p.switches l r).Nonempty) : ∃ x ∈ Set.Icc l r, x ∈ events table := by
  by_contra! none
  obtain ⟨j,hj,a⟩ := T.complete l (p.greatest l)
  obtain ⟨k,hk,b⟩ := T.complete l (p.greatest r)
  have persist := persists table h (fun x hx => none x ⟨hx.1,hx.2.le⟩)
  have strict : (table j).cost.eval (lift (axis l)) < (table k).cost.eval (lift (axis l)) := by
    rw [T.sound l j hj, T.sound l k hk, a,b]
    exact cheaper ne
  have le : (table k).cost.eval (lift (axis r)) ≤ (table j).cost.eval (lift (axis r)) := by
    rw [T.sound r j (persist j hj), T.sound r k (persist k hk), a,b]
    exact p.greatest_optimal r _
  obtain ⟨x,hx,e⟩ := intermediate_value_Icc h
    ((continuous_eval (table j).cost).sub (continuous_eval (table k).cost)).continuousOn
    (show (0 : ℝ) ∈ Set.Icc _ _ from ⟨sub_nonpos.mpr strict.le, sub_nonneg.mpr le⟩)
  exact none x hx (comparison_event strict (sub_eq_zero.mp e))

theorem Charts.switch_event [Fintype D] (T : Charts table ind p) {i : I} {θ : ℝ}
    (a : ∀ s, i ∈ p.greatest s ↔ θ ≤ s) : θ ∈ events table := by
  obtain ⟨δ,pos,sep⟩ := spacing ((events_finite table).insert θ)
  have lt : θ-δ/2 < θ := by linarith
  obtain ⟨x,hx,e⟩ := T.event_between lt.le
    ⟨i,(p.switch_iff).mpr ⟨θ,⟨lt,le_rfl⟩,a⟩⟩
  rcases hx.2.eq_or_lt with eq|h
  · exact eq ▸ e
  have bound := sep x (Set.mem_insert_of_mem _ e) θ (Set.mem_insert _ _) h
  linarith [hx.1]

/-- An isolated change specifies all bits moving together, as well as
the exact tie test for *any* valid descriptions at the left endpoint. -/
structure Isolated (table : D → Chart 5 q) (ind : D → Finset I) (p : Block I)
    (l r θ : ℝ) : Prop where
  bounds : θ ∈ Set.Ioc l r
  changes : ∀ i ∈ p.switches l r, ∀ s, i ∈ p.greatest s ↔ θ ≤ s
  atSwitch : p.greatest θ = p.greatest r
  root : ∀ j k, Valid (table j) (lift (axis l)) → ind j = p.greatest l →
    Valid (table k) (lift (axis l)) → ind k = p.greatest r →
    (table j).cost.eval (lift (axis l)) < (table k).cost.eval (lift (axis l)) ∧
    ∀ x ∈ Set.Icc l r,
      (table j).cost.eval (lift (axis x)) = (table k).cost.eval (lift (axis x)) ↔ x = θ

theorem Charts.isolate [Fintype D] (T : Charts table ind p)
    {l r δ : ℝ} (sep : Separated (events table) δ) (short : r-l < δ)
    (ne : (p.switches l r).Nonempty) : ∃ θ, Isolated table ind p l r θ := by
  obtain ⟨i,hi⟩ := ne
  obtain ⟨θ,⟨a,b⟩,cut⟩ := p.switch_iff.mp hi
  have ev := T.switch_event cut
  have only (x) (hx : x ∈ Set.Icc l r) (he : x ∈ events table) : x = θ := by
    rcases lt_trichotomy x θ with lt|eq|gt
    · linarith [sep x he θ ev lt,hx.1]
    · exact eq
    · linarith [sep θ ev x he gt,hx.2]
  have all : ∀ j ∈ p.switches l r, ∀ s, j ∈ p.greatest s ↔ θ ≤ s := by
    intro j hj
    obtain ⟨x,⟨c,d⟩,e⟩ := p.switch_iff.mp hj
    rwa [← only x ⟨c.le,d⟩ (T.switch_event e)]
  have before (t) (ht : t ∈ Set.Ico l θ) : p.greatest t = p.greatest l := by
    apply Subset.antisymm _ (p.greatest_mono ht.1)
    intro j hj
    by_contra off
    exact ht.2.not_ge ((all j (mem_sdiff.mpr
      ⟨p.greatest_mono (ht.2.le.trans b) hj,off⟩) t).mp hj)
  have after : p.greatest θ = p.greatest r := by
    apply Subset.antisymm (p.greatest_mono b)
    intro j hj
    by_cases on : j ∈ p.greatest l
    · exact p.greatest_mono a.le on
    exact (all j (mem_sdiff.mpr ⟨hj,on⟩) θ).mpr le_rfl
  have left : p.Optimal θ (p.greatest l) := by
    intro B
    have close := isClosed_le (p.continuous_value (p.greatest l)) (p.continuous_value B)
    have sub : Set.Ico l θ ⊆ {x | p.value x (p.greatest l) ≤ p.value x B} := by
      intro x hx
      exact (before x hx) ▸ p.greatest_optimal x B
    have mem : θ ∈ closure (Set.Ico l θ) := (closure_Ico a.ne).symm ▸ ⟨a.le,le_rfl⟩
    exact close.closure_subset (closure_mono sub mem)
  refine ⟨θ,⟨a,b⟩,all,after,?_⟩
  intro j k hj ej hk ek
  have strict : (table j).cost.eval (lift (axis l)) < (table k).cost.eval (lift (axis l)) := by
    rw [T.sound l j hj,T.sound l k hk,ej,ek]
    exact cheaper ⟨i,hi⟩
  refine ⟨strict,fun x hx => ⟨fun tie => only x hx (comparison_event strict tie),?_⟩⟩
  rintro rfl
  have keep := persists table a.le fun y hy e =>
    hy.2.ne (only y ⟨hy.1,hy.2.le.trans b⟩ e)
  rw [T.sound _ _ (keep _ hj), T.sound _ _ (keep _ hk), ej, ek, ← after]
  exact (left _).antisymm (p.greatest_optimal _ _)

/-- A rational chart cost, evaluated along the score axis. -/
theorem rational_poly {r : Row 5} (hr : ActivationFaces.RationalRow r) :
    ∃ a b c : ℚ, ∀ x, r.eval (lift (axis x)) = (a : ℝ) * x^2 + b*x + c := by
  obtain ⟨a,ha⟩ := hr.1 2
  obtain ⟨b,hb⟩ := hr.1 0
  obtain ⟨c,hc⟩ := hr.2
  refine ⟨a,b,c,fun x => ?_⟩
  rw [← eval_poly,ha,hb,hc]
  simp [poly]

/-- The two chart queries give a nonzero rational quadratic or linear
polynomial with the required score as its only root in the closed leaf. -/
theorem Isolated.quadratic (T : Charts table ind p)
    (rat : ∀ j, ActivationFaces.RationalChart (table j)) {l r θ : ℝ}
    (iso : Isolated table ind p l r θ) :
    ∃ a b c : ℚ, (a : ℝ) * l^2 + b*l + c < 0 ∧
      ∀ x ∈ Set.Icc l r, (a : ℝ) * x^2 + b*x + c = 0 ↔ x = θ := by
  obtain ⟨j,hj,ej⟩ := T.complete l (p.greatest l)
  obtain ⟨k,hk,ek⟩ := T.complete l (p.greatest r)
  obtain ⟨strict,tie⟩ := iso.root j k hj ej hk ek
  obtain ⟨a,b,c,h⟩ := rational_poly (rat j).1
  obtain ⟨d,e,f,g⟩ := rational_poly (rat k).1
  refine ⟨a-d,b-e,c-f,?_,fun x hx => ?_⟩
  · rw [h,g] at strict
    push_cast
    linarith
  · rw [← tie x hx,h,g]
    push_cast
    constructor <;> intro eq <;> linarith

/-- Stop at any depth that makes the leaves shorter than the separation. -/
theorem Charts.recover [Fintype D] (T : Charts table ind p)
    {l r : ℚ} (h : l ≤ r) {n : ℕ} {δ : ℝ} (sep : Separated (events table) δ)
    (deep : (r : ℝ)-l < δ*2^n) :
    ∀ w ∈ (p.bisect l r n).leaves, ∃ θ, Isolated table ind p w.1 w.2 θ := by
  intro w hw
  obtain ⟨_,_,eq,ne⟩ := p.leaf n h hw
  have width : ((w.2 : ℝ)-w.1)*2^n = (r : ℝ)-l := by exact_mod_cast eq
  exact T.isolate sep (lt_of_mul_lt_mul_right (width.trans_lt deep) (by positivity)) ne

/-- Every switching coordinate gets an exact rational isolating interval.
Bisection uses the same finite depth for all of them. -/
theorem Charts.construct [Fintype D] (T : Charts table ind p) {l r : ℚ} (h : l ≤ r) :
    ∃ n, ∀ i ∈ p.switches l r, ∃ w ∈ (p.bisect l r n).leaves,
      i ∈ p.switches w.1 w.2 ∧ ∃ θ, Isolated table ind p w.1 w.2 θ := by
  obtain ⟨δ,pos,sep⟩ := spacing (events_finite table)
  obtain ⟨n,deep⟩ := pow_unbounded_of_one_lt (((r : ℝ)-l)/δ) (by norm_num : (1:ℝ) < 2)
  refine ⟨n,fun i hi => ?_⟩
  obtain ⟨w,hw,e⟩ := p.covers_switch n h hi
  rw [div_lt_iff₀ pos,mul_comm] at deep
  exact ⟨w,hw,e,T.recover h sep deep w hw⟩

end Minlp.ActivationCovers.Block
