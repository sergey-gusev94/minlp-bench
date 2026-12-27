module

public import Minlp.PatternEncoding

@[expose] public section

/-!
# From a partially searched pattern table to the reported bound

The next roll count for each slot count is enough to certify a lower
bound. Discarding a failed cell advances one entry. A successful cheapest
entry lifts to an original optimizer. The variation lemmas cover the
direct and square-root products in the demand rows.
-/

namespace Minlp.PatternCells

variable {P I : Type*}

section Caps

/-- The aggregated pattern formulation can count runs above each cap.
There is no need to distinguish repeated copies of a column. -/
def Nested (slots : List Slot) (xs : List (Column P)) : Prop :=
  xs.length ≤ slots.length ∧ ∀ t (ht : t < slots.length), t < xs.length →
    (xs.filter fun x => decide (slots[t].cap < x.runs)).length ≤ t

theorem nested_iff (slots : List Slot) (xs : List (Column P)) (sorted : xs.Pairwise earlier) :
    Nested slots xs ↔ FitsPrefix slots xs := by
  induction xs generalizing slots with
  | nil => simp [Nested, FitsPrefix]
  | cons x xs ih =>
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp sorted
    cases slots with
    | nil => simp [Nested, FitsPrefix]
    | cons s ss =>
      rw [FitsPrefix, ← ih ss tail]
      constructor
      · rintro ⟨hl,h⟩
        refine ⟨?_,Nat.succ_le_succ_iff.mp hl,?_⟩
        · have top : ((x :: xs).filter fun y => decide (s.cap < y.runs)).length ≤ 0 :=
            h 0 (by simp) (by simp)
          exact (show x.runs ≤ s.cap ∧ ∀ y ∈ xs, y.runs ≤ s.cap by simpa using top).1
        · intro t ht hx
          by_cases high : ss[t].cap < x.runs
          · have prev : ((x :: xs).filter fun y => decide (ss[t].cap < y.runs)).length ≤ t+1 :=
              h (t+1) (by simpa using ht) (by simpa using hx)
            simpa [high] using prev
          · have empty := List.filter_eq_nil_iff.mpr
              (show ∀ y ∈ xs, ¬ decide (ss[t].cap < y.runs) = true by
                intro y hy
                exact fun h => high ((of_decide_eq_true h).trans_le (first y hy)))
            simp [empty]
      · rintro ⟨fit,len,h⟩
        refine ⟨Nat.succ_le_succ len,?_⟩
        rintro (_|t) ht hx
        · have empty := List.filter_eq_nil_iff.mpr
            (show ∀ y ∈ x :: xs, ¬ decide (s.cap < y.runs) = true by
              intro y hy
              have le : y.runs ≤ x.runs := (List.mem_cons.mp hy).elim
                (fun eq => eq ▸ le_rfl) (first y)
              exact fun h => (le.trans fit).not_gt (of_decide_eq_true h))
          simpa using congrArg List.length empty
        · have a := h t (by simpa using ht) (by simpa using hx)
          simp only [List.getElem_cons_succ,List.filter_cons]
          split <;> simp_all only [List.length_cons] <;> omega

end Caps

namespace Model

variable (M : Model P I)

/-- The unrefuted counts for each k start at r = front k. -/
def Frontier (front : ℕ → ℕ) := ∀ r k, M.Cell r k → front k ≤ r

def Live (front : ℕ → ℕ) (k : ℕ) :=
  1 ≤ k ∧ k ≤ M.slots.length ∧ front k ≤ ((M.slots.take k).map Slot.cap).sum

theorem start (hd : ∃ i, 0 < M.demand i) : M.Frontier id :=
  fun _ _ hc => (M.candidates hd hc).2.2.1

theorem advance {front : ℕ → ℕ} (safe : M.Frontier front)
    {k : ℕ} (failed : ¬ M.Cell (front k) k) :
    M.Frontier (Function.update front k (front k + 1)) := by
  intro r j cell
  by_cases e : j = k
  · subst j
    rw [Function.update_self]
    exact lt_of_le_of_ne (safe r k cell) (fun eq => failed (eq.symm ▸ cell))
  rw [Function.update_of_ne e]
  exact safe r j cell

theorem heap_bound (hs : Compatible M.slots) (hd : ∃ i, 0 < M.demand i)
    (hm : Monotone M.rollCost) {front : ℕ → ℕ} (safe : M.Frontier front)
    {z : ℚ} (hb : ∀ j, M.Live front j → z ≤ M.cellCost (front j) j) :
    ∀ v ∈ M.planValues, z ≤ v := by
  apply M.frontier_bound hs hm (fun t k => t = front k ∧ M.Live front k)
  · intro r k cell
    have le := safe r k cell
    obtain ⟨lo,hi,_,cap⟩ := M.candidates hd cell
    exact ⟨_,le,rfl,lo,hi,le.trans cap⟩
  · rintro _ j ⟨rfl,hj⟩
    exact hb j hj

/-- Length of the unpruned search list, including repetitions. -/
theorem word_count (patterns : List P) (limit k : ℕ) :
    (words (columns patterns limit) k).length = (limit * patterns.length)^k := by
  have size : (columns patterns limit).length = limit * patterns.length := by
    simp [columns]
  induction k with
  | zero => simp [words]
  | succ k ih => simp [words, ih, size, pow_succ']

end Model
end Minlp.PatternCells

namespace Minlp.PatternEncoding.Table
open PatternCells

variable {P I E : Type*} {pieces : P → I → ℕ} (ts : List (Table pieces E))
  (D : I → ℤ) (price : ℕ → ℚ)

/-- A feasible minimum of the live entries gives a witness in the
original encoding, even if some other live entries are infeasible. -/
theorem first_feasible [Nonempty P] (hs : Compatible (ts.map Table.slot))
    (hd : ∃ i, 0 < (model ts D price).demand i) (hm : Monotone price)
    {front : ℕ → ℕ} (safe : (model ts D price).Frontier front)
    {k : ℕ} (hit : (model ts D price).Cell (front k) k)
    (least : ∀ j, (model ts D price).Live front j →
      (model ts D price).cellCost (front k) k ≤ (model ts D price).cellCost (front j) j) :
    ∃ raw, Feasible ts D raw ∧ cost ts price raw = (model ts D price).cellCost (front k) k ∧
      ∀ other, Feasible ts D other → cost ts price raw ≤ cost ts price other := by
  obtain ⟨plan,hp,_,_,eq⟩ := (model ts D price).lift hit
  obtain ⟨raw,⟨hr,he⟩,_⟩ := lift D price hp
  have exactCost := (decode_iff D price hr.1).2.trans ((congrArg _ he).trans eq)
  refine ⟨raw,hr,exactCost,fun other ho => ?_⟩
  rw [exactCost]
  apply (model ts D price).heap_bound hs hd hm safe least
  rw [← values]
  exact ⟨other,ho,rfl⟩

/-- The rounded state supplies the exact objective for a covered point.
The lower bound may come from the capacity floor or the current heap. -/
theorem published {z : ℚ} (lower : ∀ v ∈ (model ts D price).planValues, z ≤ v)
    {raw : List E} (ok : Feasible ts D raw) {native stored δ err bound : ℝ}
    (objective : |native - (cost ts price raw : ℝ)| ≤ δ)
    (conversion : native - err ≤ stored) (down : bound ≤ (z : ℝ) - δ - err) :
    bound ≤ stored := by
  rw [← values] at lower
  have h := Rat.cast_le (K := ℝ) |>.mpr (lower _ ⟨raw,ok,rfl⟩)
  linarith [(abs_le.mp objective).1]

end Minlp.PatternEncoding.Table

namespace Minlp.PatternEncoding

open Finset

/-- Use the reconstructed bounds for both factors. The same estimate
applies to direct products and to products of two square roots. -/
theorem product_variation {x y u v A B s t : ℝ}
    (hx : |x-u| ≤ s) (hy : |y-v| ≤ t) (hu : |u| ≤ A) (hv : |v| ≤ B) :
    |x*y-u*v| ≤ s*(B+t) + A*t := by
  have bound : |y| ≤ B+t := by
    simpa using (abs_add_le v (y-v)).trans (add_le_add hv hy)
  rw [show x*y-u*v = (x-u)*y+u*(y-v) by ring]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · rw [abs_mul]
    exact mul_le_mul hx bound (abs_nonneg _) ((abs_nonneg _).trans hx)
  · rw [abs_mul]
    exact mul_le_mul hu hy (abs_nonneg _) ((abs_nonneg _).trans hu)

theorem positive_root_variation {x u η : ℝ} (hu : 1 ≤ u)
    (h : |x-u| ≤ η) (small : η < 1) :
    |√x - √u| ≤ η / (1 + √(1-η)) := by
  have hx : 1 - η ≤ x := by linarith [(abs_le.mp h).1]
  have pos : 0 ≤ x := by linarith
  rw [le_div_iff₀ (by positivity)]
  refine (mul_le_mul_of_nonneg_left
    (add_le_add (Real.one_le_sqrt.mpr hu) (Real.sqrt_le_sqrt hx)) (abs_nonneg _)).trans ?_
  rw [← abs_of_nonneg (show 0 ≤ √u + √x by positivity), ← abs_mul, add_comm (√u),
    mul_comm (√x - √u), ← sq_sub_sq, Real.sq_sqrt pos, Real.sq_sqrt (by linarith : 0 ≤ u)]
  exact h

theorem root_variation {x u η : ℝ} (hx : 0 ≤ x) (hu : 0 ≤ u) (h : |x-u| ≤ η) :
    |√x - √u| ≤ √η := by
  have small : |√x - √u| ≤ √x + √u := by
    exact abs_le.mpr ⟨by linarith [Real.sqrt_nonneg x],by linarith [Real.sqrt_nonneg u]⟩
  have e := mul_le_mul_of_nonneg_left small (abs_nonneg (√x - √u))
  rw [← sq, ← abs_of_nonneg (show 0 ≤ √x + √u by positivity), ← abs_mul, mul_comm (√x - √u), ← sq_sub_sq,
    Real.sq_sqrt hx, Real.sq_sqrt hu] at e
  exact Real.le_sqrt_of_sq_le (e.trans h)

variable {J : Type*} [Fintype J]

theorem sum_variation {x y η : J → ℝ} (near : ∀ j, |x j - y j| ≤ η j) :
    |(∑ j, x j) - ∑ j, y j| ≤ ∑ j, η j := by
  rw [← sum_sub_distrib]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => near j)

/-- An affine definition or objective with a given evaluation allowance. -/
theorem affine_variation {x y η : J → ℝ} (a : J → ℝ) (near : ∀ j, |x j - y j| ≤ η j)
    {b native err : ℝ} (eval : |native - (b + ∑ j, a j * x j)| ≤ err) :
    |native - (b + ∑ j, a j * y j)| ≤ err + ∑ j, |a j| * η j := by
  refine (abs_sub_le _ _ _).trans (add_le_add eval ?_)
  rw [add_sub_add_left_eq_sub]
  refine sum_variation fun j => ?_
  rw [← mul_sub, abs_mul]
  exact mul_le_mul_of_nonneg_left (near j) (abs_nonneg _)

/-- Only the reconstructed total and the row side have to be integers.
The summands can include both root products and signed linear terms. -/
theorem rounded_row {x y η : J → ℝ} (near : ∀ j, |x j - y j| ≤ η j)
    {d z : ℤ} (integral : (∑ j, y j) = (z : ℝ))
    {native τ err : ℝ} (eval : |native - ∑ j, x j| ≤ err) (pass : (d : ℝ) ≤ native + τ)
    (margin : τ + err + ∑ j, η j < 1) : d ≤ z := by
  have h := sum_variation near
  rw [integral] at h
  by_contra! lt
  have gap : (z : ℝ) + 1 ≤ d := by exact_mod_cast Int.add_one_le_of_lt lt
  linarith [(abs_le.mp eval).2, (abs_le.mp h).2]

/-- A loss from downward conversion can be included in the error budget. -/
theorem cutoff {s δ γ z n lower : ℝ} (scale : 0 < s)
    (paid : z - δ / s ≤ lower)
    (aligned : δ + s * max 0 (n - z) < s * (1 - γ)) (incumbent : ℝ) :
    min incumbent (n - (1 - γ)) < lower := by
  apply (min_le_right _ _).trans_lt
  apply lt_of_lt_of_le _ paid
  rw [lt_sub_comm, div_lt_iff₀ scale]
  linarith [mul_le_mul_of_nonneg_left (le_max_right 0 (n-z)) scale.le]

end Minlp.PatternEncoding

namespace Minlp.PatternCells
variable {P I : Type*} {slots : List Slot} {plan xs : List (Column P)}

/-- An activation chain requires every used slot to follow only used slots. -/
def UsedPrefix (plan : List (Column P)) :=
  plan.Pairwise fun x y => 0 < y.runs → 0 < x.runs

theorem prefix_paid (hf : Fits slots plan) (used : UsedPrefix plan) :
    paid slots plan = prefixFee slots (active plan).length := by
  induction hf with
  | nil => simp [active, paid, prefixFee]
  | @cons s x ss xs _ _ ih =>
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp used
    have eq := ih tail
    by_cases hx : 0 < x.runs
    · simp [paid,hx,eq,prefixFee,active]
    have off : active xs = [] := List.filter_eq_nil_iff.mpr
      fun y hy h => hx (first y hy (of_decide_eq_true h))
    rw [off] at eq
    have off' : active (x :: xs) = [] := by simpa [active,hx] using off
    rw [off',paid,ite_eq_right hx,eq]
    simp [prefixFee]

private def unpriced (s : Slot) : Slot := ⟨s.cap,0⟩

/-- Decreasing caps suffice to sort the plan if a chain already fixes the fees. -/
theorem sort_runs (caps : slots.Pairwise (fun s t => t.cap ≤ s.cap))
    (hf : Fits slots plan) :
    FitsPrefix slots ((active plan).insertionSort earlier) := by
  have comp : Compatible (slots.map unpriced) := by
    simpa [Compatible, List.pairwise_map, unpriced] using caps
  have fit : Fits (slots.map unpriced) plan := by
    clear comp caps
    induction hf with
    | nil => exact .nil
    | cons head _ ih => exact .cons head ih
  have remove (ss : List Slot) (ys : List (Column P))
      (h : FitsPrefix (ss.map unpriced) ys) : FitsPrefix ss ys := by
    induction ss generalizing ys with
    | nil => exact h
    | cons s ss ih =>
      cases ys with
      | nil => trivial
      | cons _ _ => exact ⟨h.1, ih _ h.2⟩
  exact remove _ _ (reassign comp fit).1

namespace Model
variable (M : Model P I)

private theorem active_totals (plan : List (Column P)) :
    rolls (active plan) = rolls plan ∧ M.output (active plan) = M.output plan := by
  induction plan with
  | nil => exact ⟨rfl,rfl⟩
  | cons x xs ih =>
    obtain ⟨runs,out⟩ := ih
    by_cases h : 0 < x.runs
    · have e : active (x :: xs) = x :: active xs := by simp [active,h]
      rw [e]
      refine ⟨?_,funext fun i => ?_⟩
      · simpa [rolls] using congrArg (x.runs + ·) runs
      · simpa [output] using congrArg (x.runs * M.pieces x.pattern i + ·) (congrFun out i)
    have e : active (x :: xs) = active xs := by simp [active,h]
    rw [e]
    refine ⟨?_,funext fun i => ?_⟩
    · simpa [rolls,Nat.eq_zero_of_not_pos h] using runs
    · simpa [output,Nat.eq_zero_of_not_pos h] using congrFun out i

/-- The same cell reduction also handles equality demands. The extra
test on total output is arbitrary. A chain may force a prefix with
unsorted fees, provided that every sorted plan respects the chain. -/
theorem extended_cells [Nonempty P] (caps : M.slots.Pairwise (fun s t => t.cap ≤ s.cap))
    (chain : List (Column P) → Prop) (sorted : ∀ p, p.Pairwise earlier → chain p)
    (fees : Compatible M.slots ∨ ∀ p, chain p → UsedPrefix p)
    (keep : (I → ℕ) → Prop) (z : ℚ) :
    (∃ p, M.Feasible p ∧ chain p ∧ keep (M.output p) ∧ M.cost p ≤ z) ↔
      ∃ ys : List (Column P), ys.Pairwise earlier ∧ (∀ y ∈ ys, 0 < y.runs) ∧
        FitsPrefix M.slots ys ∧ M.Covers ys ∧ keep (M.output ys) ∧
        M.cellCost (rolls ys) ys.length ≤ z := by
  constructor
  · rintro ⟨p,⟨hf,hc⟩,hp,hk,hz⟩
    let ys := (active p).insertionSort earlier
    have perm : ys.Perm (active p) := List.perm_insertionSort earlier _
    obtain ⟨r,o⟩ := M.active_totals p
    have runs : rolls ys = rolls p := (perm.map Column.runs).sum_eq.trans r
    have out : M.output ys = M.output p :=
      funext fun i => (perm.map _).sum_eq.trans (congrFun o i)
    have fee : prefixFee M.slots (active p).length ≤ paid M.slots p :=
      fees.elim (fun h => (reassign h hf).2) (fun h => (prefix_paid hf (h p hp)).ge)
    refine ⟨ys,List.pairwise_insertionSort earlier _,fun x hx =>
      of_decide_eq_true (List.mem_filter.mp (perm.mem_iff.mp hx)).2,sort_runs caps hf,
      ?_,out.symm ▸ hk,?_⟩
    · unfold Covers at *
      rwa [out]
    rw [cellCost, runs, perm.length_eq]
    exact (add_le_add_right fee _).trans hz
  · rintro ⟨ys,ord,pos,fit,hc,hk,hz⟩
    obtain ⟨filler⟩ := ‹Nonempty P›
    let p := fill filler M.slots ys
    obtain ⟨hf,e,fee⟩ := fill_prefix filler fit pos
    have order : p.Pairwise earlier := by
      refine List.pairwise_append.mpr ⟨ord,List.pairwise_replicate.mpr (.inr le_rfl),?_⟩
      intro _ _ y hy
      rw [(List.mem_replicate.mp hy).2]
      exact Nat.zero_le _
    obtain ⟨r,o⟩ := M.active_totals p
    rw [show active p = ys from e] at r o
    refine ⟨p,⟨hf,?_⟩,sorted p order, o ▸ hk, ?_⟩
    · unfold Covers at *
      rwa [← o]
    rw [cost, ← r, show paid M.slots p = _ from fee]
    exact hz

theorem no_excess {pre post : List (Column P)} (exactDemand : M.output (pre ++ post) = M.demand)
    (i : I) : M.output pre i ≤ M.demand i := by
  rw [← exactDemand]
  simp [output]

end Model
end Minlp.PatternCells
