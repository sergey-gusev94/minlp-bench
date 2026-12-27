module

public import Minlp.LocationAllocation
public import Mathlib.Data.Finset.Interval
public import Mathlib.Order.Interval.Finset.Nat

@[expose] public section

/-!
# Anchored partition dynamic programming

The recurrence in `report/topics/location-allocation/method.tex` is stated
at an arbitrary real threshold. An infeasible state therefore has no finite
threshold, as required for a minimum of positive infinity. Each transition
selects the block containing the smallest remaining customer. We compare
this search directly with the labelled partitions of `LocationAllocation`.
-/

noncomputable section
namespace Minlp.PartitionDP

open Finset Minlp.LocationAllocation

variable {C F D : Type*} [LinearOrder C]

/-- All anchor-containing blocks before the load test. -/
def candidates (T : Finset C) : Finset (Finset C) :=
  if h : T.Nonempty then Icc {T.min' h} T else ∅

theorem mem_candidates {T S : Finset C} (h : T.Nonempty) :
    S ∈ candidates T ↔ T.min' h ∈ S ∧ S ⊆ T := by
  simp [candidates, h, singleton_subset_iff]

theorem candidate_count {T : Finset C} (h : T.Nonempty) :
    (candidates T).card = 2 ^ (T.card - 1) := by
  have hs : ({T.min' h} : Finset C) ⊆ T := singleton_subset_iff.mpr (min'_mem T h)
  simpa [candidates, h] using card_Icc_finset hs

/-- The empty state contributes no anchored candidate. -/
theorem level_count (U : Finset C) :
    (∑ T ∈ U.powerset, (candidates T).card) = (3 ^ U.card - 1) / 2 := by
  have he (T : Finset C) : 2 ^ T.card =
      2 * (candidates T).card + (if T = ∅ then 1 else 0) := by
    by_cases h : T.Nonempty
    · rw [candidate_count h, ite_eq_right h.ne_empty, add_zero, mul_comm,
        ← pow_succ, Nat.sub_add_cancel (card_pos.mpr h)]
    · simp [not_nonempty_iff_eq_empty.mp h, candidates]
  have htotal : (∑ T ∈ U.powerset, 2 ^ T.card) = 3 ^ U.card := by
    simpa using sum_pow_mul_eq_add_pow (2 : ℕ) 1 U
  simp_rw [he] at htotal
  rw [sum_add_distrib, ← mul_sum] at htotal
  simp only [sum_ite_eq', mem_powerset, empty_subset, ↓reduceIte] at htotal
  omega

/-- Levels two through K-1 use all subsets. The final level uses only U. -/
def work (U : Finset C) (K : ℕ) : ℕ :=
  if 2 ≤ K then
    (∑ _j ∈ Ico 2 K, ∑ T ∈ U.powerset, (candidates T).card) + (candidates U).card
  else 0

@[simp] theorem work_one (U : Finset C) : work U 1 = 0 := by simp [work]

theorem work_count {U : Finset C} (h : U.Nonempty) (K : ℕ) (hK : 2 ≤ K) :
    work U K =
      (K - 2) * ((3 ^ U.card - 1) / 2) + 2 ^ (U.card - 1) := by
  rw [work, ite_eq_left hK, level_count, candidate_count h, sum_const, Nat.card_Ico, smul_eq_mul]

section Recurrence

variable (allowed : Finset C → Prop) (cost : Finset C → ℝ)

/-- A zero-facility boundary makes the one-facility case automatic. -/
def reaches : ℕ → Finset C → ℝ → Prop
  | 0, T, r => T = ∅ ∧ 0 ≤ r
  | k+1, T, r => (T = ∅ ∧ 0 ≤ r) ∨
      ∃ S ∈ candidates T, allowed S ∧ reaches k (T \ S) (r - cost S)

@[simp] theorem reaches_empty (k : ℕ) (r : ℝ) :
    reaches allowed cost k ∅ r ↔ 0 ≤ r := by
  cases k <;> simp [reaches, candidates]

theorem one_facility (ha : allowed ∅) (hc : cost ∅ = 0) (T : Finset C) (r : ℝ) :
    reaches allowed cost 1 T r ↔ allowed T ∧ cost T ≤ r := by
  by_cases h : T.Nonempty
  · rw [reaches]
    constructor
    · rintro (⟨he, _⟩ | ⟨S, hS, hs, hr⟩)
      · exact (h.ne_empty he).elim
      · rw [reaches] at hr
        have he := Subset.antisymm ((mem_candidates h).mp hS).2
          (sdiff_eq_empty_iff_subset.mp hr.1)
        subst S
        exact ⟨hs, sub_nonneg.mp hr.2⟩
    · rintro ⟨ht, hr⟩
      exact Or.inr ⟨T, (mem_candidates h).mpr ⟨min'_mem T h, Subset.rfl⟩, ht,
        by simpa [reaches] using sub_nonneg.mpr hr⟩
  · simp [not_nonempty_iff_eq_empty.mp h, ha, hc]

variable [DecidableEq F]

def block (T : Finset C) (f : C → F) (i : F) := T.filter fun c ↦ f c = i

/-- A labelled assignment using the available facilities in J. -/
def labelled (J : Finset F) (T : Finset C) (r : ℝ) : Prop :=
  ∃ f : C → F, (∀ c ∈ T, f c ∈ J) ∧ (∀ i ∈ J, allowed (block T f i)) ∧
    (∑ i ∈ J, cost (block T f i)) ≤ r

private theorem split_cost {T S : Finset C} {J : Finset F} {i : F} (hi : i ∈ J)
    {f g : C → F} (hiS : block T f i = S)
    (hrest : ∀ j ∈ J.erase i, block T f j = block (T \ S) g j) :
    (∑ j ∈ J, cost (block T f j)) =
      (∑ j ∈ J.erase i, cost (block (T \ S) g j)) + cost S := by
  rw [← sum_erase_add _ _ hi, hiS]
  exact congrArg (· + cost S) (sum_congr rfl fun j hj ↦ congrArg cost (hrest j hj))

/-- Every search path gives a labelled partition by assigning its chosen
block to an unused label. Conversely the label of the anchor identifies
the unique first block of any given partition. -/
theorem reaches_iff_labelled [Nonempty F] (ha : allowed ∅) (hc : cost ∅ = 0)
    (J : Finset F) (T : Finset C) (r : ℝ) :
    reaches allowed cost J.card T r ↔ labelled allowed cost J T r := by
  induction J using Finset.strongInductionOn generalizing T r with
  | _ J ih =>
    by_cases h : T.Nonempty
    · by_cases hj : J.Nonempty
      · have step (i : F) (hi : i ∈ J) :
            reaches allowed cost J.card T r ↔
            ∃ S ∈ candidates T, allowed S ∧ labelled allowed cost (J.erase i) (T \ S) (r - cost S) := by
          rw [← card_erase_add_one hi, reaches]
          simp only [h.ne_empty, false_and, false_or, ih _ (erase_ssubset hi)]
        constructor
        · intro hr
          obtain ⟨i, hi⟩ := hj
          obtain ⟨S, hS, hs, g, hg, hga, hgr⟩ := (step i hi).mp hr
          let f := fun c ↦ if c ∈ S then i else g c
          have hfi : block T f i = S := by
            ext c
            by_cases hcS : c ∈ S
            · simp [block, f, hcS, ((mem_candidates h).mp hS).2 hcS]
            · simp only [block, mem_filter, f, ite_eq_right hcS]
              exact iff_of_false (fun hh ↦ (mem_erase.mp (hg c
                (mem_sdiff.mpr ⟨hh.1, hcS⟩))).1 hh.2) hcS
          have hrst (j) (hj' : j ∈ J.erase i) : block T f j = block (T \ S) g j := by
            have hne := (mem_erase.mp hj').1.symm
            ext c
            by_cases hcS : c ∈ S <;> simp [block, f, hcS, hne]
          refine ⟨f, ?_, ?_, ?_⟩
          · intro c hct
            by_cases hcS : c ∈ S
            · simpa [f, hcS] using hi
            · simpa [f, hcS] using (mem_erase.mp (hg c (mem_sdiff.mpr ⟨hct, hcS⟩))).2
          · intro j hj'
            by_cases he : j = i
            · rwa [he, hfi]
            · have hm := mem_erase.mpr ⟨he, hj'⟩
              rw [hrst j hm]
              exact hga j hm
          · rw [split_cost cost hi hfi hrst]
            exact le_sub_iff_add_le.mp hgr
        · rintro ⟨f, hf, hfa, hfr⟩
          let i := f (T.min' h)
          have hi : i ∈ J := hf _ (min'_mem T h)
          let S := block T f i
          have hs : S ∈ candidates T := (mem_candidates h).mpr
            ⟨mem_filter.mpr ⟨min'_mem T h, rfl⟩, filter_subset _ _⟩
          have hrst (j) (hj' : j ∈ J.erase i) : block T f j = block (T \ S) f j := by
            ext c
            simp only [block, mem_filter, mem_sdiff]
            constructor
            · rintro ⟨hct, he⟩
              exact ⟨⟨hct, fun hcs ↦ (mem_erase.mp hj').1
                (he.symm.trans (mem_filter.mp hcs).2)⟩, he⟩
            · exact fun hc' ↦ ⟨hc'.1.1, hc'.2⟩
          refine (step i hi).mpr ⟨S, hs, hfa i hi, f, ?_, ?_, ?_⟩
          · intro c hct
            obtain ⟨ht, hn⟩ := mem_sdiff.mp hct
            exact mem_erase.mpr ⟨fun he ↦ hn (mem_filter.mpr ⟨ht, he⟩), hf c ht⟩
          · intro j hj'
            rw [← hrst j hj']
            exact hfa j (mem_erase.mp hj').2
          · rw [split_cost cost hi (show block T f i = S from rfl) hrst] at hfr
            exact le_sub_iff_add_le.mpr hfr
      · rw [not_nonempty_iff_eq_empty.mp hj, card_empty, reaches]
        refine iff_of_false (fun he ↦ h.ne_empty he.1) ?_
        rintro ⟨f, hf, _⟩
        exact notMem_empty _ (hf _ (min'_mem T h))
    · simp [not_nonempty_iff_eq_empty.mp h, labelled, block, ha, hc]

end Recurrence


section Allocation

variable [Fintype C] [Fintype D] (a : C → D → ℝ) (w : C → ℝ)

/-- The one-facility median cost on a subset, with zero weights elsewhere. -/
def medianCost (S : Finset C) : ℝ := blockCost a (fun c ↦ if c ∈ S then w c else 0)

@[simp] theorem medianCost_empty : medianCost a w ∅ = 0 := by
  simp [medianCost, blockCost]

variable (F : Type*) [Fintype F] [Nonempty F] [DecidableEq F]

omit [Nonempty F] in
private theorem total (f : C → F) :
    (∑ i, medianCost a w (block univ f i)) = partitionCost a w f := by
  simp [medianCost, block, partitionCost, reduced, assign, mul_ite]

/-- This is the partition side of the uncapacitated split-demand
equivalence in `LocationAllocation.uncapacitated`. -/
theorem cluster_floor (r : ℝ) :
    reaches (fun _ ↦ True) (medianCost a w) (Fintype.card F) univ r ↔
      ∃ f : C → F, partitionCost a w f ≤ r := by
  simpa [labelled, total] using reaches_iff_labelled (fun _ ↦ True) (medianCost a w)
    trivial (medianCost_empty a w) (univ : Finset F) univ r

/-- The same recurrence with a load test computes the single-source
partition optimum for each scenario, including at enlarged capacities. -/
theorem capacitated_floor (q : C → ℝ) {Q : ℝ} (hQ : 0 ≤ Q) (r : ℝ) :
    reaches (fun S ↦ (∑ c ∈ S, q c) ≤ Q) (medianCost a w) (Fintype.card F) univ r ↔
      ∃ f : C → F, Capacity q Q (assign f) ∧ partitionCost a w f ≤ r := by
  have hload (f : C → F) : (∀ i, (∑ c ∈ block univ f i, q c) ≤ Q) ↔
      Capacity q Q (assign f) := by
    simp [Capacity, block, assign, sum_filter, mul_ite]
  simpa [labelled, total, hload] using reaches_iff_labelled
    (fun S ↦ (∑ c ∈ S, q c) ≤ Q) (medianCost a w) (by simpa using hQ)
    (medianCost_empty a w) (univ : Finset F) univ r

end Allocation

section Rounding

/-! A compositional relative-error model for the floating minimum in
`method.tex`. The arithmetic interface takes outward input bounds and
one-sided rounding bounds on individual operations. It does not assume
an error estimate on a whole path. -/

/-- A candidate with exact value x evaluates to y with at most r rounding
steps along any path. Multiplication of two downward inputs uses `product`
followed by `round`. Rounded summation uses `add` followed by `round`.
The relative allowance is measured at the rounded result, so it covers
the midpoint directly below the least normal number. -/
inductive Evaluation (u : ℝ) : ℕ → ℝ → ℝ → Prop where
  | product {a b c d : ℝ} (ha : a ∈ Set.Icc (0:ℝ) c) (hb : b ∈ Set.Icc (0:ℝ) d) :
      Evaluation u 0 (c * d) (a * b)
  | add {r : ℕ} {x y a b : ℝ} (left : Evaluation u r x a) (right : Evaluation u r y b) :
      Evaluation u r (x + y) (a + b)
  | round {r : ℕ} {x y z : ℝ} (prev : Evaluation u r x y)
      (hz : 0 ≤ z) (hu : (1-u) * z ≤ y) : Evaluation u (r+1) x z
  | extend {k r : ℕ} {x y : ℝ} (prev : Evaluation u k x y) (hk : k ≤ r) :
      Evaluation u r x y
  | select {r : ℕ} {x y z : ℝ} (prev : Evaluation u r x y)
      (hz : 0 ≤ z) (hle : z ≤ y) : Evaluation u r x z

namespace Evaluation
variable {u x y : ℝ} {r : ℕ}

/-- A nearest normal result is at least as close as its predecessor.
The gap bound includes the least normal number with a subnormal
predecessor. Equality of the distances permits either tie direction. -/
theorem nearest_bound {z : ℝ} (hy : 0 ≤ y)
    (h : z = 0 ∨ ∃ p : ℝ, p < z ∧ z-p ≤ 2*u*z ∧ |y-z| ≤ |y-p|) :
    (1-u)*z ≤ y := by
  rcases h with rfl | ⟨p,hp,hgap,hnear⟩
  · simpa using hy
  rcases le_total p y with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)] at hnear
    linarith only [hnear, neg_le_abs (y-z), hgap]
  · rw [abs_of_nonpos (sub_nonpos.mpr h)] at hnear
    linarith only [hnear, neg_le_abs (y-z), hp]

/-- Every exact candidate is evaluated. The floating computation can also
include extra candidates, for example when a load comparison is uncertain. -/
theorem minimum {I : Type*} {S : Set I} {f g : I → ℝ}
    (hx : IsLeast (f '' S) x) (hy : 0 ≤ y) (hle : ∀ i ∈ S, y ≤ g i)
    (hev : ∀ i ∈ S, Evaluation u r (f i) (g i)) : Evaluation u r x y := by
  obtain ⟨i, hi, rfl⟩ := hx.1
  exact (hev i hi).select hy (hle i hi)

/-- The equivalent product form of the usual gamma bound avoids division. -/
theorem error (ev : Evaluation u r x y) (hu : 0 ≤ u) (hr : r * u ≤ 1/4) :
    0 ≤ x ∧ 0 ≤ y ∧ (1 - r * u) * y ≤ x := by
  induction ev with
  | product ha hb =>
    exact ⟨mul_nonneg (ha.1.trans ha.2) (hb.1.trans hb.2), mul_nonneg ha.1 hb.1,
      by simpa using mul_le_mul ha.2 hb.2 hb.1 (ha.1.trans ha.2)⟩
  | add _ _ ih il =>
    obtain ⟨hx, ha, hxa⟩ := ih hr
    obtain ⟨hy, hb, hyb⟩ := il hr
    exact ⟨add_nonneg hx hy, add_nonneg ha hb, by rw [mul_add]; exact add_le_add hxa hyb⟩
  | @round k x y z _ hz hround ih =>
    rw [Nat.cast_succ] at hr ⊢
    obtain ⟨hx, _, he⟩ := ih (by linarith)
    have hf : 1 - ((k : ℝ)+1)*u ≤ (1 - k*u) * (1-u) := by
      linarith only [mul_nonneg (Nat.cast_nonneg k) (sq_nonneg u)]
    refine ⟨hx, hz, (mul_le_mul_of_nonneg_right hf hz).trans ?_⟩
    rw [mul_assoc]
    exact (mul_le_mul_of_nonneg_left hround (by linarith)).trans he
  | extend _ hk ih =>
    have h := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hk) hu
    obtain ⟨hx, hy, he⟩ := ih (h.trans hr)
    exact ⟨hx, hy, (mul_le_mul_of_nonneg_right (sub_le_sub_left h 1) hy).trans he⟩
  | select _ hz hle ih =>
    obtain ⟨hx, _, he⟩ := ih hr
    exact ⟨hx, hz, (mul_le_mul_of_nonneg_left hle (by linarith)).trans he⟩

end Evaluation

/-- The final outward correction is valid at every minimum in the search.
The depth bound depends on the longest arithmetic path, independently of
the number of candidates compared. -/
theorem float_minimum {u x y down : ℝ} {r : ℕ} (hu : 0 ≤ u) (hr : r * u ≤ 1/4)
    (ev : Evaluation u r x y) (hd : down ≤ (1 - 2 * r * u) * y) :
    max 0 down ≤ x := by
  obtain ⟨hx, hy, he⟩ := ev.error hu hr
  exact max_le hx (hd.trans ((mul_le_mul_of_nonneg_right
    (by linarith [mul_nonneg (Nat.cast_nonneg r) hu]) hy).trans he))

end Rounding

end Minlp.PartitionDP
