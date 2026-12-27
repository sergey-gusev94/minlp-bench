module

public import Minlp.Provenance
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Data.Fintype.Prod

@[expose] public section

/-!
# Bounded circulations and exact source-flow separation

See `report/theory/provenance-circulation-cuts/method.tex`. We fix the flow
of one arc at a time, preserving all cut inequalities. Two cuts separating
the endpoints in opposite directions have enough total slack to absorb
the entire width of that arc. This uncrossing argument works directly for
signed bounds over the rationals as well as the reals.
-/

noncomputable section
namespace Minlp.Provenance
open Finset
open scoped Classical

variable {V E K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
namespace Network

variable (N : Network E V)

private def charge (lo hi : E → K) (W : Set V) (j : E) :=
  (if N.src j ∉ W ∧ N.dst j ∈ W then hi j else 0) -
    (if N.src j ∈ W ∧ N.dst j ∉ W then lo j else 0)

variable [Fintype E]

private theorem outgoing_compl (W : Set V) : N.outgoing Wᶜ = N.incoming W := by
  ext j
  simp [outgoing, incoming]

private theorem incoming_compl (W : Set V) : N.incoming Wᶜ = N.outgoing W := by
  ext j
  simp [outgoing, incoming]

private def slack (lo hi : E → K) (W : Set V) :=
  (∑ j ∈ N.incoming W, hi j) - ∑ j ∈ N.outgoing W, lo j

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem slack_sum (lo hi : E → K) (W : Set V) :
    N.slack lo hi W = ∑ j, N.charge lo hi W j := by
  simp only [slack, outgoing, incoming, sum_filter, charge, sum_sub_distrib]

variable {lo hi : E → K} {e : E} {S T : Set V}

/-- The contribution from a single arc is submodular. For the chosen
arc it drops by precisely its width on replacing two opposite cuts
by their union and intersection. -/
private theorem uncross (box : ∀ j, lo j ≤ hi j)
    (out : e ∈ N.outgoing S) (inc : e ∈ N.incoming T) :
    N.slack lo hi (S ∪ T) + N.slack lo hi (S ∩ T) + (hi e - lo e) ≤
      N.slack lo hi S + N.slack lo hi T := by
  obtain ⟨a,b⟩ := (mem_filter.mp out).2
  obtain ⟨c,d⟩ := (mem_filter.mp inc).2
  have term (j : E) :
      N.charge lo hi (S ∪ T) j + N.charge lo hi (S ∩ T) j +
      (if j = e then hi e - lo e else 0) ≤ N.charge lo hi S j + N.charge lo hi T j := by
    by_cases h : j = e
    · subst j
      simp [charge, a, b, c, d]
    · by_cases p : N.src j ∈ S <;> by_cases q : N.dst j ∈ S <;>
        by_cases r : N.src j ∈ T <;> by_cases s : N.dst j ∈ T <;>
        simp [charge, p, q, r, s, h] <;> linarith [box j]
  simpa only [slack_sum, sum_add_distrib, sum_ite_eq', mem_univ, ↓reduceIte] using
    sum_le_sum (s := univ) fun j _ => term j

omit [IsStrictOrderedRing K] in
/-- The minimum exists even with isolated vertices of an arbitrary type,
since the relevant pairs of crossing arc sets form a finite family. -/
private theorem min_slack (lo hi : E → K) (out : ∃ S, e ∈ N.outgoing S) :
    ∃ S, e ∈ N.outgoing S ∧ ∀ T, e ∈ N.outgoing T → N.slack lo hi S ≤ N.slack lo hi T := by
  let C : Finset (Finset E × Finset E) := univ.filter fun p =>
    ∃ S, e ∈ N.outgoing S ∧ p = (N.incoming S, N.outgoing S)
  have mem (S) (h : e ∈ N.outgoing S) : (N.incoming S, N.outgoing S) ∈ C :=
    mem_filter.mpr ⟨mem_univ _, S, h, rfl⟩
  obtain ⟨W,hW⟩ := out
  obtain ⟨p,hp,hmin⟩ := C.exists_min_image
    (fun p => (∑ j ∈ p.1, hi j) - ∑ j ∈ p.2, lo j) ⟨_, mem W hW⟩
  obtain ⟨S,hS,rfl⟩ := (mem_filter.mp hp).2
  exact ⟨S,hS,fun T hT => hmin _ (mem T hT)⟩

/-- Raise the lower bound by the smallest outgoing slack or until it
reaches the upper bound. Uncrossing ensures that fixing the upper bound
to this same value also respects every incoming cut. -/
private theorem choose_flow (box : ∀ j, lo j ≤ hi j)
    (cuts : ∀ W, 0 ≤ N.slack lo hi W) (e : E) :
    ∃ z, lo e ≤ z ∧ z ≤ hi e ∧
      (∀ S, e ∈ N.outgoing S → z - lo e ≤ N.slack lo hi S) ∧
      (∀ T, e ∈ N.incoming T → hi e - z ≤ N.slack lo hi T) := by
  by_cases out : ∃ S, e ∈ N.outgoing S
  · obtain ⟨S,hS,hmin⟩ := N.min_slack lo hi out
    refine ⟨min (hi e) (lo e + N.slack lo hi S),
      le_min (box e) (le_add_of_nonneg_right (cuts S)), min_le_left _ _, ?_, ?_⟩
    · intro T hT
      exact (sub_le_iff_le_add'.mpr (min_le_right _ _)).trans (hmin T hT)
    · intro T hT
      rw [sub_le_iff_le_add, ← sub_le_iff_le_add', le_min_iff]
      have h := N.uncross box hS hT
      constructor <;> linarith only [h, cuts (S ∪ T), cuts (S ∩ T), cuts T]
  · exact ⟨hi e, box e, le_rfl, fun S h => (out ⟨S,h⟩).elim,
      fun T _ => by simpa using cuts T⟩

omit [LinearOrder K] [IsStrictOrderedRing K] [Fintype E] in
private theorem update_sum (f : E → K) (e : E) (z : K) (s : Finset E) :
    ∑ j ∈ s, Function.update f e z j = (∑ j ∈ s, f j) + if e ∈ s then z - f e else 0 := by
  by_cases h : e ∈ s
  · rw [sum_update_of_mem h, ite_eq_left h]
    have id := sum_update_of_mem h f (f e)
    rw [Function.update_eq_self] at id
    rw [id, add_right_comm, add_sub_cancel]
  · rw [sum_update_of_notMem h, ite_eq_right h, add_zero]

/-- Fix successively the arcs whose bounds may still differ. -/
private theorem freeze (s : Finset E) (fixed : ∀ j ∉ s, lo j = hi j)
    (box : ∀ j, lo j ≤ hi j) (cuts : ∀ W, 0 ≤ N.slack lo hi W) :
    N.circulation lo hi := by
  induction s using Finset.induction_on generalizing lo hi with
  | empty =>
    have eq : lo = hi := funext fun j => fixed j (notMem_empty _)
    subst hi
    refine ⟨lo, fun W => ?_, fun j => ⟨le_rfl,le_rfl⟩⟩
    exact (sub_nonneg.mp (cuts W)).antisymm (by
      simpa only [outgoing_compl, incoming_compl] using sub_nonneg.mp (cuts Wᶜ))
  | @insert e s _ ih =>
    obtain ⟨z,hz,hz',hout,hin⟩ := N.choose_flow box cuts e
    have fixed' (j) (hj : j ∉ s) : Function.update lo e z j = Function.update hi e z j := by
      by_cases h : j = e
      · simp [h]
      · rw [Function.update_of_ne h, Function.update_of_ne h]
        exact fixed j (by simp [h,hj])
    have box' (j) : Function.update lo e z j ≤ Function.update hi e z j := by
      by_cases h : j = e
      · simp [h]
      · simpa only [Function.update_of_ne h] using box j
    have cuts' (W) : 0 ≤ N.slack (Function.update lo e z) (Function.update hi e z) W := by
      rw [slack, update_sum, update_sum]
      by_cases o : e ∈ N.outgoing W
      · have i : e ∉ N.incoming W :=
          fun h => (mem_filter.mp h).2.1 (mem_filter.mp o).2.1
        rw [ite_eq_right i, ite_eq_left o]
        exact sub_nonneg.mpr (by simpa [add_comm] using le_sub_iff_add_le.mp (hout W o))
      rw [ite_eq_right o]
      by_cases i : e ∈ N.incoming W
      · rw [ite_eq_left i]
        have h := hin W i
        unfold slack at h
        linarith only [h]
      · rw [ite_eq_right i, add_zero, add_zero]
        exact cuts W
    obtain ⟨f,bal,b⟩ := ih fixed' box' cuts'
    refine ⟨f,bal,fun j => ?_⟩
    by_cases h : j = e
    · subst j
      have fj : f e = z := by simpa using (b e).2.antisymm (by simpa using (b e).1)
      exact fj.symm ▸ And.intro hz hz'
    · simpa only [Function.update_of_ne h] using b j

/-- Hoffman's criterion, with signed lower and upper bounds and distinct
indices for parallel arcs. -/
theorem hoffman (lo hi : E → K) (box : ∀ e, lo e ≤ hi e)
    (cuts : ∀ W : Set V, ∑ e ∈ N.outgoing W, lo e ≤ ∑ e ∈ N.incoming W, hi e) :
    N.circulation lo hi :=
  N.freeze univ (by simp) box fun W => sub_nonneg.mpr (cuts W)

theorem circulation_iff_cuts (lo hi : E → K) :
    N.circulation lo hi ↔ (∀ e, lo e ≤ hi e) ∧
      ∀ W : Set V, ∑ e ∈ N.outgoing W, lo e ≤ ∑ e ∈ N.incoming W, hi e := by
  constructor
  · rintro ⟨z,bal,box⟩
    refine ⟨fun e => (box e).1.trans (box e).2, fun W => ?_⟩
    exact (sum_le_sum (s := N.outgoing W) (fun e _ => (box e).1)).trans
      ((bal W).trans_le (sum_le_sum fun e _ => (box e).2))
  · exact fun ⟨box,h⟩ => N.hoffman lo hi box h

variable [Fintype V]

/-- A minimum terminal cut tests feasibility. The two bounds on an arc
must be checked before constructing the auxiliary capacities. -/
theorem fullFlow_iff_min_cut (box : ∀ e, lo e ≤ hi e) {S : Finset V}
    (least : ∀ T : Finset V, N.capacity lo hi S ≤ N.capacity lo hi T) :
    N.fullFlow lo hi ↔ N.target lo ≤ N.capacity lo hi S := by
  rw [← circulation_iff_fullFlow, circulation_iff_cuts, and_iff_right box]
  constructor
  · intro h
    have hs := h ((S : Set V)ᶜ)
    rw [outgoing_compl, incoming_compl] at hs
    exact sub_nonneg.mp ((N.capacity_sub_target lo hi S).symm ▸ sub_nonneg.mpr hs)
  · intro ok W
    have hs := sub_nonneg.mpr (ok.trans (least (Wᶜ.toFinset)))
    rw [capacity_sub_target] at hs
    rw [Set.coe_toFinset, outgoing_compl, incoming_compl] at hs
    exact sub_nonneg.mp hs

end Network

namespace Data
variable {J H X : Type*} [AddCommGroup X] [Module K X]
  (m : Data E J H X K) (N : Network E V) [Fintype E] [Fintype J]

/-- A description in the original columns only, with no auxiliary flow. -/
theorem projection_iff_cuts (x : X) :
    m.Lift N x ↔ m.spanRows x ∧ N.balanced (fun e => m.g e x) ∧
      (∀ e, m.fixed x e) ∧ (∀ e, m.lo x e ≤ m.hi x e) ∧
      ∀ W : Set V, ∑ e ∈ N.outgoing W, m.lo x e ≤ ∑ e ∈ N.incoming W, m.hi x e := by
  rw [projection, N.circulation_iff_cuts]

/-- The separation proposition with the circulation criterion discharged. -/
theorem exact_separation (x : X) (intervals : ∀ e, m.lo x e ≤ m.hi x e)
    (infeasible : ¬N.circulation (m.lo x) (m.hi x)) :
    ∃ (W : Set V) (row : X →ₗ[K] K), (∀ y, m.Lift N y → row y ≤ 0) ∧
      row x = (∑ e ∈ N.outgoing W, m.lo x e) - ∑ e ∈ N.incoming W, m.hi x e ∧
      0 < row x :=
  m.separation N N.hoffman x intervals infeasible

/-- Once the native linear checks pass, an infeasible point is separated
by an interval row or by a minimum terminal cut. In the latter case the
violation equals the deficit of that cut. -/
theorem lift_or_separator [Fintype V] (x : X) (span : m.spanRows x)
    (bal : N.balanced (fun e => m.g e x)) (fixed : ∀ e, m.fixed x e) :
    m.Lift N x ∨
    ∃ row : X →ₗ[K] K, (∀ y, m.Lift N y → row y ≤ 0) ∧ 0 < row x ∧
      ((∃ e, row x = m.lo x e - m.hi x e) ∨
       (∃ S, (∀ T, N.capacity (m.lo x) (m.hi x) S ≤ N.capacity (m.lo x) (m.hi x) T) ∧
         row x = N.target (m.lo x) - N.capacity (m.lo x) (m.hi x) S)) := by
  by_cases box : ∀ e, m.lo x e ≤ m.hi x e
  · obtain ⟨S,_,least⟩ := univ.exists_min_image (N.capacity (m.lo x) (m.hi x)) univ_nonempty
    have best := fun T => least T (mem_univ T)
    rcases le_or_gt (N.target (m.lo x)) (N.capacity (m.lo x) (m.hi x) S) with ok|gap
    · exact Or.inl ((m.projection N x).mpr ⟨span,bal,fixed,
        (N.circulation_iff_fullFlow _ _).mpr ((N.fullFlow_iff_min_cut box best).mpr ok)⟩)
    obtain ⟨row,h,eq,pos⟩ := m.separation_of_cut N x S gap
    exact Or.inr ⟨row,h,pos,Or.inr ⟨S,best,eq⟩⟩
  obtain ⟨e,h⟩ := not_forall.mp box
  obtain ⟨row,eq,valid⟩ := m.interval_row N x e
  exact Or.inr ⟨row,valid,eq.symm ▸ sub_pos.mpr (lt_of_not_ge h),Or.inl ⟨e,eq⟩⟩

end Data
end Minlp.Provenance
