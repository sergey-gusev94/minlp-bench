module

public import Minlp.AllocationProjectionQuadratic

@[expose] public section

/-!
# Exact search over openings

For a covered completion the reciprocal formula is finite. For an uncovered
one the search never evaluates the reciprocal. Each pruning rule checks a
lower bound against a common target. A previously held incumbent's upper
price can discharge that comparison whenever it dominates the final target.
-/

noncomputable section
namespace Minlp.AllocationProjection

open Finset

variable {K F J : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- The scalar reciprocal tangent. -/
theorem tangent {s v : K} (hs : 0 < s) (hv : 0 < v) (d : K) :
    2*d^2/v - d^2*s/v^2 ≤ d^2/s := by
  field_simp
  linarith only [sq_nonneg (d * (s-v))]

/-- Total saving from increasing a denominator by a sum is bounded above
by charging each individual increment at the starting denominator. -/
private theorem saving {s : K} (hs : 0 < s) (d : K) (w : F → K)
    (hw : ∀ i, 0 ≤ w i) (T : Finset F) :
    d^2/s - d^2/(s + ∑ i ∈ T, w i) ≤ ∑ i ∈ T, d^2*w i/(s*(s+w i)) := by
  classical
  induction T using Finset.induction_on with
  | empty => simp
  | @insert i T hi ih =>
    rw [sum_insert hi,sum_insert hi]
    let x := s + ∑ j ∈ T, w j
    have hsx : s ≤ x := le_add_of_nonneg_right (sum_nonneg fun j _ => hw j)
    have hx := hs.trans_le hsx
    have hw' := hw i
    have haux : d^2/x - d^2/(x+w i) ≤ d^2*w i/(s*(s+w i)) := by
      rw [show d^2/x - d^2/(x+w i) = d^2*w i/(x*(x+w i)) by
        have h := add_pos_of_pos_of_nonneg hx hw'
        field_simp
        ring]
      exact div_le_div_of_nonneg_left (mul_nonneg (sq_nonneg _) hw')
        (mul_pos hs (add_pos_of_pos_of_nonneg hs hw'))
        (mul_le_mul hsx (add_le_add_left hsx _) (add_nonneg hs.le hw') hx.le)
    rw [show s + (w i + ∑ j ∈ T, w j) = x + w i by dsimp [x]; ring]
    change d^2/s - d^2/x ≤ _ at ih
    linarith only [ih,haux]

private theorem fee_bound {T R : Finset F} (h : T ⊆ R) (f : F → K) :
    ∑ i ∈ R, min 0 (f i) ≤ ∑ i ∈ T, f i := by
  classical
  rw [← sum_sdiff h]
  refine (add_le_of_nonpos_left (sum_nonpos fun i _ => min_le_left _ _)).trans ?_
  exact sum_le_sum fun i _ => min_le_right _ _

structure Opening (K F J : Type*) [LE K] [Zero K] where
  c : K
  fee : F → K
  demand : J → K
  w : J → F → K
  nonneg : ∀ j i, 0 ≤ w j i

namespace Opening
variable [Fintype J] (P : Opening K F J)

def den (O : Finset F) (j : J) := ∑ i ∈ O, P.w j i
def covered (O : Finset F) := ∀ j, 0 < P.den O j
def value (O : Finset F) := P.c + (∑ i ∈ O, P.fee i) + ∑ j, (P.demand j)^2/P.den O j

def coarse (O R : Finset F) [DecidableEq F] :=
  P.c + (∑ i ∈ O, P.fee i) + (∑ i ∈ R, min 0 (P.fee i)) +
    ∑ j, (P.demand j)^2/P.den (O ∪ R) j

def delta (O : Finset F) (i : F) :=
  ∑ j, (P.demand j)^2 * P.w j i / (P.den O j * (P.den O j + P.w j i))

def marginal (O R : Finset F) :=
  P.value O + ∑ i ∈ R, min 0 (P.fee i - P.delta O i)

omit [Fintype J] in
theorem den_mono {O T : Finset F} (h : O ⊆ T) (j : J) : P.den O j ≤ P.den T j :=
  sum_le_sum_of_subset_of_nonneg h fun i _ _ => P.nonneg j i

variable [DecidableEq F]

/-- All-open denominators and the cheapest possible completion fees. -/
theorem coarse_le {O R T : Finset F} (hd : Disjoint O R) (ht : T ⊆ R)
    (hc : P.covered (O ∪ T)) : P.coarse O R ≤ P.value (O ∪ T) := by
  unfold coarse value
  rw [sum_union (hd.mono_right ht), ← add_assoc]
  refine add_le_add (add_le_add_right (fee_bound ht P.fee) _) (sum_le_sum fun j _ => ?_)
  exact div_le_div_of_nonneg_left (sq_nonneg _) (hc j)
    (P.den_mono (union_subset_union_right ht) j)

/-- Charge each possible saving against the current open set. -/
theorem marginal_le {O R T : Finset F} (hd : Disjoint O R) (ht : T ⊆ R)
    (hc : P.covered O) : P.marginal O R ≤ P.value (O ∪ T) := by
  have hs : (∑ j, (P.demand j)^2/P.den O j) - (∑ j, (P.demand j)^2/P.den (O ∪ T) j) ≤
      ∑ i ∈ T, P.delta O i := by
    unfold delta
    rw [← sum_sub_distrib, sum_comm]
    refine sum_le_sum fun j _ => ?_
    rw [show P.den (O ∪ T) j = P.den O j + ∑ i ∈ T, P.w j i from
      sum_union (hd.mono_right ht)]
    exact saving (hc j) _ _ (P.nonneg j) T
  have hf := fee_bound ht (fun i => P.fee i - P.delta O i)
  rw [sum_sub_distrib] at hf
  unfold marginal value
  rw [sum_union (hd.mono_right ht)]
  linarith only [hs,hf]

/-- A tree certifies a common lower price m. Leaf prices may be rounded
down. At a prune one can use either node bound or their maximum. A node
with an uncovered customer at its upper corner needs no price. -/
inductive Trace (m : K) : Finset F → Finset F → Prop
  | impossible {O R} (h : ¬ P.covered (O ∪ R)) : Trace m O R
  | priced {O} (h : m ≤ P.value O) : Trace m O ∅
  | prune {O R} (h : m ≤ P.coarse O R ∨ (P.covered O ∧ m ≤ P.marginal O R)) : Trace m O R
  | split {O R i} (hi : i ∈ R) (closed : Trace m O (R.erase i))
      (opened : Trace m (insert i O) (R.erase i)) : Trace m O R

theorem trace_bound {m : K} {O R : Finset F} (h : P.Trace m O R) (hd : Disjoint O R)
    (T : Finset F) (ht : T ⊆ R) (hc : P.covered (O ∪ T)) : m ≤ P.value (O ∪ T) := by
  induction h generalizing T with
  | impossible hu =>
    exact (hu (fun j => (hc j).trans_le (P.den_mono (union_subset_union_right ht) j))).elim
  | priced hp =>
    simpa [subset_empty.mp ht] using hp
  | prune hp =>
    rcases hp with hp|⟨ho,hp⟩
    · exact hp.trans (P.coarse_le hd ht hc)
    · exact hp.trans (P.marginal_le hd ht ho)
  | @split O R i hi _ _ ihc iho =>
    have hr : Disjoint O (R.erase i) := hd.mono_right (erase_subset _ _)
    by_cases hit : i ∈ T
    · have e : O ∪ T = insert i O ∪ T.erase i := by
        ext j
        simp only [mem_union,mem_insert,mem_erase]
        by_cases hji : j = i
        · simp [hji,hit]
        · simp [hji]
      rw [e] at hc ⊢
      exact iho (disjoint_insert_left.mpr ⟨notMem_erase _ _,hr⟩) _
        (erase_subset_erase _ ht) hc
    exact ihc hr T (subset_erase.mpr ⟨ht,hit⟩) hc

/-- Certification of the whole finite domain is complete. If a bound is
true one always has the fallback of pricing every covered leaf. -/
theorem trace_iff {m : K} {O R : Finset F} (hd : Disjoint O R) :
    P.Trace m O R ↔ ∀ T ⊆ R, P.covered (O ∪ T) → m ≤ P.value (O ∪ T) := by
  constructor
  · exact fun h => P.trace_bound h hd
  intro h
  induction R using Finset.induction_on generalizing O with
  | empty =>
    by_cases hc : P.covered (O ∪ ∅)
    · exact .priced (by simpa using h ∅ (empty_subset _) hc)
    exact .impossible hc
  | @insert i R hi ih =>
    apply Trace.split (mem_insert_self i R)
    · rw [erase_insert hi]
      exact ih (hd.mono_right (subset_insert _ _)) fun T ht => h T (ht.trans (subset_insert _ _))
    · rw [erase_insert hi]
      apply ih (disjoint_insert_left.mpr ⟨hi,hd.mono_right (subset_insert _ _)⟩)
      intro T ht
      simpa only [insert_union,union_insert] using h (insert i T) (insert_subset_insert i ht)

end Opening

section Source

variable [Fintype J] [DecidableEq F] {E : J → Type*} [∀ j, Fintype (E j)]
  (Q : ∀ j, Quads (E j)) (owner : ∀ j, E j → F) (d : J → ℝ) (c : ℝ) (f : F → ℝ)

/-- Collect all arcs controlled by the same opening. Only the balance and
cost coefficients enter the weights of the search. -/
def projected : Opening ℝ F J where
  c := c
  fee := f
  demand := d
  w j i := ∑ e, if owner j e = i then (Q j).weight e else 0
  nonneg j i := sum_nonneg fun e _ => by
    split
    · exact div_nonneg (sq_nonneg _) ((Q j).hq e).le
    · exact le_rfl

def labels (O : Finset F) :=
  ∀ j e, (Q j).z e = if owner j e ∈ O then 1 else 0

omit [Fintype J] [∀ j, Fintype (E j)] in
private theorem labels_binary {O : Finset F} (hz : labels Q owner O) (j : J) :
    (Q j).binary := by
  intro e
  rw [hz]
  split <;> simp

omit [Fintype J] in
theorem projected_den {O : Finset F} (hz : labels Q owner O) (j : J) :
    (projected Q owner d c f).den O j = (Q j).denom := by
  unfold Opening.den projected Quads.denom
  rw [sum_comm]
  refine sum_congr rfl fun e _ => ?_
  rw [hz j e]
  simp [ite_mul]

/-- Transfer a checked tree back to every feasible source point. This
direction needs no lower bound on individual caps and permits additional
restrictions. The priced witness is checked separately. -/
theorem search_bound [Fintype F] {m : ℝ}
    (h : (projected Q owner d c f).Trace m ∅ univ)
    {O : Finset F} (hz : labels Q owner O) (hd : ∀ j, 0 < d j)
    {x : ∀ j, E j → ℝ} (hx : ∀ j, (Q j).source (d j) (x j)) :
    m ≤ c + (∑ i ∈ O, f i) + ∑ j, (Q j).cost (x j) := by
  let P := projected Q owner d c f
  have hden (j : J) : 0 < (Q j).denom :=
    (Q j).denom_pos (hd j) ((Q j).capacity
      ((Q j).normalize (labels_binary Q owner hz j) (hx j)).1)
  have hc : P.covered O := fun j =>
    (projected_den Q owner d c f hz j).symm ▸ hden j
  have hval : m ≤ P.value O := by
    simpa using P.trace_bound h (by simp) O (subset_univ _) (by simpa using hc)
  refine hval.trans (add_le_add_right (sum_le_sum fun j _ => ?_) _)
  have hb := labels_binary Q owner hz j
  obtain ⟨hy,hf⟩ := (Q j).normalize hb (hx j)
  rw [show P.den O j = (Q j).denom from projected_den Q owner d c f hz j,
    ← hf,(Q j).physical hb]
  exact (Q j).reciprocal_bound (hden j) hy.2

/-- Exact lift of a covered leaf. If the candidate also passes retained
opening rows, this gives a matching source point at the projected price. -/
theorem search_recovery {O : Finset F} (hz : labels Q owner O)
    (hd : ∀ j, 0 ≤ d j) (hu : ∀ j e, d j ≤ (Q j).a e * (Q j).u e)
    (hc : (projected Q owner d c f).covered O) :
    ∃ x : ∀ j, E j → ℝ, (∀ j, (Q j).source (d j) (x j)) ∧
      c + (∑ i ∈ O, f i) + (∑ j, (Q j).cost (x j)) =
        (projected Q owner d c f).value O := by
  have hden (j : J) : 0 < (Q j).denom := (projected_den Q owner d c f hz j) ▸ hc j
  have hr (j : J) := (Q j).reciprocal_optimum
    (labels_binary Q owner hz j) (hd j) (hden j) (hu j)
  refine ⟨fun j => (Q j).flow ((Q j).share (d j)),fun j => (hr j).1,?_⟩
  unfold Opening.value
  exact congrArg (c + (∑ i ∈ O, f i) + ·)
    (sum_congr rfl fun j _ => by rw [projected_den Q owner d c f hz]; exact (hr j).2.1)

end Source

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- After rounding the other flows arbitrarily, a single rational correction
restores exact balance. Feasibility of its bounds still needs to be checked. -/
theorem balance_remainder {E : Type*} [Fintype E] [DecidableEq E] (a x : E → K) (d : K)
    (e : E) (ha : a e ≠ 0) :
    let r := (d - ∑ i ∈ univ.erase e, a i * x i) / a e
    ∑ i, a i * Function.update x e r i = d := by
  intro r
  rw [← add_sum_erase _ _ (mem_univ e),Function.update_self]
  have h : (∑ i ∈ univ.erase e, a i * Function.update x e r i) =
      ∑ i ∈ univ.erase e, a i * x i := by
    refine sum_congr rfl fun i hi => ?_
    rw [Function.update_of_ne (mem_erase.mp hi).1]
  rw [h,show a e*r = _ from mul_div_cancel₀ _ ha]
  ring

end Minlp.AllocationProjection
