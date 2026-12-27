module

public import Minlp.LinkingModelOutput
public import Minlp.LinkingPerturbSolve

@[expose] public section

/-!
# From scalar tests to optimizers of the original model

At each tested factor, enumerate the basic solutions to the conditional LP
and restore the products. This includes zero and singular endpoints.
-/

noncomputable section
namespace Minlp.LinkingOracle.Model
open Set
open scoped Classical

variable {I J : Type*} (m : Model I J) [Fintype I] [DecidableEq I] [Fintype J]

/-- Solve at a scalar in the original domain. At zero the original
product boxes must be checked separately. -/
def solveAt (x : ℝ) : Finset (Point J) :=
  if m.zeroOK x then
    (candidates m.M m.cost x (fun i => (m.h i).eval x) (m.lo x) (m.hi x)).image (lift x)
  else ∅

theorem solveAt_spec {integer : Bool} {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b)
    (hi : allowed integer x) :
    (m.solveAt x).Nonempty ↔ ∃ v, (x,v) ∈ m.attained integer := by
  obtain ⟨_,complete,sound⟩ := candidates_spec m.M m.cost x (fun i => (m.h i).eval x)
    (m.lo x) (m.hi x) (m.rank x)
  unfold solveAt
  constructor
  · rintro ⟨t,ht⟩
    split at ht
    next hz =>
      obtain ⟨z,hz',rfl⟩ := Finset.mem_image.mp ht
      exact ⟨_,m.projects (m.lift_feasible hx hi hz (sound z hz').1).1⟩
    simp at ht
  · rintro ⟨v,_,_,hv⟩
    obtain ⟨hz,z,hr,hb,_⟩ := (m.conditional hx v).mp hv
    rw [ite_eq_left hz]
    exact (complete.mpr ⟨z,hr,hb⟩).image _

theorem solveAt_optimal {integer : Bool} {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b)
    (hi : allowed integer x) {t : Point J} (ht : t ∈ m.solveAt x) :
    t.1 = x ∧ t ∈ m.original integer ∧ ∀ v, m.fiber x v → m.pay t ≤ v := by
  unfold solveAt at ht
  split at ht
  next hz =>
    obtain ⟨z,hz',rfl⟩ := Finset.mem_image.mp ht
    have s := (candidates_spec m.M m.cost x (fun i => (m.h i).eval x)
      (m.lo x) (m.hi x) (m.rank x)).2.2 z hz'
    obtain ⟨ok,cost⟩ := m.lift_feasible hx hi hz s.1
    refine ⟨rfl, ok, fun v hv => ?_⟩
    obtain ⟨_,y,hr,hb,eq⟩ := (m.conditional hx v).mp hv
    rw [cost, ← eq]
    exact add_le_add_right (s.2 y ⟨hr,hb⟩) _
  simp at ht

def pool (T : Finset (ℝ × ℝ)) : Finset (Point J) :=
  T.biUnion fun t => m.solveAt t.1

theorem pool_count (T : Finset (ℝ × ℝ)) :
    (m.pool T).card ≤ T.card * (Fintype.card J + Fintype.card I)^Fintype.card I := by
  refine Finset.card_biUnion_le_card_mul _ _ _ fun t _ => ?_
  unfold solveAt
  split
  · rw [← Fintype.card_sum]
    exact Finset.card_image_le.trans (candidates_spec _ _ _ _ _ _ (m.rank _)).1
  exact Nat.zero_le _

variable {B : Finset Piece} {E : Finset (ℝ × ℝ)} {integer : Bool}

/-- Every tested scalar is feasible. The pool is empty exactly for an
empty original model. Otherwise any minimizer on this finite pool solves
both the original model and its convex hull. -/
theorem pool_spec (cover : Cover B E integer (m.attained integer)) :
    let T := m.pool (tests B E integer)
    (T : Set (Point J)) ⊆ m.original integer ∧
    (T = ∅ ↔ m.original integer = ∅) ∧
    ∀ t ∈ T, (∀ s ∈ T, m.pay t ≤ m.pay s) →
      IsMinOn m.pay (m.original integer) t ∧
      IsMinOn m.pay (convexHull ℝ (m.original integer)) t := by
  intro T
  have valid : (T : Set (Point J)) ⊆ m.original integer := by
    intro t ht
    obtain ⟨p,hp,h⟩ := Finset.mem_biUnion.mp ht
    have a := cover.valid hp
    exact (m.solveAt_optimal a.1 a.2.1 h).2.1
  have hit (s : Point J) (hs : s ∈ m.original integer) : ∃ t ∈ T, m.pay t ≤ m.pay s := by
    rcases cover.search (m.compact integer) with ⟨he,_⟩|⟨p,hp,a,best⟩
    · have h := m.projects hs
      rw [he] at h
      exact h.elim
    obtain ⟨t,ht⟩ := (m.solveAt_spec a.1 a.2.1).mpr ⟨p.2,a⟩
    exact ⟨t,Finset.mem_biUnion.mpr ⟨p,hp,ht⟩,
      ((m.solveAt_optimal a.1 a.2.1 ht).2.2 _ a.2.2).trans (best (m.projects hs))⟩
  refine ⟨valid, ⟨fun ht => ?_,fun hs => ?_⟩,fun t _ best => ?_⟩
  · refine Set.eq_empty_iff_forall_notMem.mpr fun s hs => ?_
    obtain ⟨v,hv,_⟩ := hit s hs
    simp [ht] at hv
  · exact Finset.eq_empty_iff_forall_notMem.mpr fun t ht =>
      (Set.eq_empty_iff_forall_notMem.mp hs t) (valid ht)
  · have opt : IsMinOn m.pay (m.original integer) t := by
      intro s hs
      obtain ⟨v,hv,le⟩ := hit s hs
      exact (best v hv).trans le
    exact ⟨opt,m.hull_minimum opt⟩

end Minlp.LinkingOracle.Model
