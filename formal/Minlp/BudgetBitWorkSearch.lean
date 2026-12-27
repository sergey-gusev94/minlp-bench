module

public import Minlp.BudgetBitWorkChoices
public import Minlp.BudgetBitWorkCells
public import Mathlib.Data.Nat.Choose.Bounds

@[expose] public section

/-!
# A costed budget-star search

The program scans the accepted probes in any enumeration of the jobs
and retains a least-cost record. Arithmetic on failed probes is charged
as if it had succeeded. Counting duplicates before taking the minimum
avoids assuming a free operation for identifying equal candidates.
-/

noncomputable section
open Finset Minlp.PolygonMin
open scoped Classical

namespace Minlp.BudgetStar.Model.BitWork

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {M : Model ι}
local notation "N" => Fintype.card ι

abbrev Entry (ι : Type*) := (ℝ × (ι → ℝ)) × ℝ

def entries (u : ↥M.regions) (c : M.Choice) : List (Entry ι) :=
  let S := M.constraints u c
  let q := M.objective u c
  ((univ : Finset (Probe S)).toList.filter
    fun k => decide (probe q k ∈ polygon S)).map fun k =>
      let p := probe q k
      ((p.1,M.liftPoint u c p),q.eval p)

def records (M : Model ι) := M.jobs.toList.flatMap fun j => entries j.1 j.2

theorem records_iff {z : Entry ι} :
    z ∈ records M ↔ z.1 ∈ M.trials ∧ z.2 = M.obj z.1.1 z.1.2 := by
  rcases z with ⟨w,v⟩
  rw [records,List.mem_flatMap,probes_exact]
  constructor
  · rintro ⟨⟨u,c⟩,hj,h⟩
    obtain ⟨k,hk,he⟩ := List.mem_map.mp h
    obtain ⟨rfl,rfl⟩ := Prod.mk.inj he
    exact ⟨⟨u,c,(mem_product.mp (mem_toList.mp hj)).2,k,
      of_decide_eq_true (List.mem_filter.mp hk).2,rfl⟩,M.objective_eval _ _ _⟩
  · rintro ⟨⟨u,c,hc,k,hf,he⟩,hv⟩
    refine ⟨(u,c),mem_toList.mpr (mem_product.mpr ⟨mem_univ _,hc⟩),
      List.mem_map.mpr ⟨k,List.mem_filter.mpr ⟨mem_toList.mpr (mem_univ _),decide_eq_true hf⟩,
      Prod.ext he ?_⟩⟩
    change (M.objective u c).eval (probe (M.objective u c) k) = v
    change v = M.obj w.1 w.2 at hv
    rw [M.objective_eval,hv]
    exact congrArg (fun t => M.obj t.1 t.2) he

/-- At most one price comparison per record, all covered by the
comparison slot of the corresponding probe. -/
theorem records_length (M : Model ι) :
    (records M).length ≤ ∑ j ∈ M.jobs, Fintype.card (Probe (M.constraints j.1 j.2)) := by
  rw [records,List.length_flatMap,sum_map_toList]
  refine sum_le_sum fun j _ => ?_
  rw [entries,List.length_map]
  exact (List.length_filter_le _ _).trans (by simp)

def best : List (Entry ι) → Option (Entry ι)
  | [] => none
  | x::l => match best l with
    | none => some x
    | some y => if x.2 ≤ y.2 then some x else some y

omit [Fintype ι] [DecidableEq ι] in
theorem best_none {l : List (Entry ι)} : best l = none ↔ l = [] := by
  cases l with
  | nil => simp [best]
  | cons x l => rw [best]; split <;> simp; split <;> simp

omit [Fintype ι] [DecidableEq ι] in
theorem best_spec {l : List (Entry ι)} {z : Entry ι} (h : best l = some z) :
    z ∈ l ∧ ∀ w ∈ l, z.2 ≤ w.2 := by
  induction l generalizing z with
  | nil => simp [best] at h
  | cons x l ih =>
    rw [best] at h
    cases he : best l with
    | none =>
      rw [he] at h
      cases h
      simp [best_none.mp he]
    | some y =>
      obtain ⟨hy,le⟩ := ih he
      rw [he] at h
      by_cases lt : x.2 ≤ y.2
      · simp only [lt,↓reduceIte,Option.some.injEq] at h
        subst z
        exact ⟨List.mem_cons_self,fun w hw => (List.mem_cons.mp hw).elim
          (fun e => e ▸ le_rfl) (fun k => lt.trans (le w k))⟩
      · simp only [lt,↓reduceIte,Option.some.injEq] at h
        subst z
        exact ⟨List.mem_cons_of_mem _ hy,fun w hw => (List.mem_cons.mp hw).elim
          (fun e => e ▸ le_of_not_ge lt) (le w)⟩

theorem empty_iff (M : Model ι) : best (records M) = none ↔ ¬ M.domain.Nonempty := by
  rw [best_none,← M.trials_nonempty_iff]
  constructor
  · rintro h ⟨z,hz⟩
    have hm : (z,M.obj z.1 z.2) ∈ records M := records_iff.mpr ⟨hz,rfl⟩
    simp [h] at hm
  · intro h
    by_contra hn
    obtain ⟨z,hz⟩ := List.exists_mem_of_ne_nil _ hn
    exact h ⟨_,(records_iff.mp hz).1⟩

theorem result_optimal {z : Entry ι} (h : best (records M) = some z) :
    M.optimal z.1.1 z.1.2 ∧ z.2 = M.obj z.1.1 z.1.2 := by
  obtain ⟨hz,le⟩ := best_spec h
  obtain ⟨hm,he⟩ := records_iff.mp hz
  refine ⟨(M.search_exact hm).mpr fun t ht => ?_,he⟩
  rw [← he]
  exact le (t,M.obj t.1 t.2) (records_iff.mpr ⟨ht,rfl⟩)

def maxLines (n : ℕ) := n*n+2*n

def maxCells (n : ℕ) := 1 + n*n + 2*n + (2*n)^2 + 2*n*(n*n)

def maxJobs (n t : ℕ) := maxCells n * (n+1) * (n+1)^t

omit [DecidableEq ι] in
theorem vertical_le (M : Model ι) : M.verticals.card ≤ N*N := by
  rw [verticals,card_map]
  refine (card_filter_le _ _).trans ?_
  rw [card_product]
  exact Nat.mul_le_mul (nonpos_le M) (nonpos_le M)

theorem lines_le (M : Model ι) : lineCount M ≤ maxLines N := by
  refine (card_union_le _ _).trans (Nat.add_le_add (vertical_le M) ?_)
  rw [breaks,card_map,card_product,card_univ,Fintype.card_bool,Nat.mul_comm]
  exact Nat.mul_le_mul_left _ (card_le_univ _)

omit [DecidableEq ι] in
theorem cells_le (M : Model ι) : M.cellBound ≤ maxCells N := by
  have v := vertical_le M
  have p := Nat.mul_le_mul_left 2 (card_le_univ M.positive)
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add_left v 1) p)
    ((Nat.choose_le_pow _ _).trans (Nat.pow_le_pow_left p _))) (Nat.mul_le_mul p v)

theorem jobs_le {t : ℕ} (ht : M.groups.card ≤ t) : M.jobs.card ≤ maxJobs N t := by
  have hm := nonpos_le M
  exact M.jobs_fixed_types.trans (Nat.mul_le_mul
    (Nat.mul_le_mul (cells_le M) (max_le (Nat.succ_pos _) (hm.trans (Nat.le_succ _))))
    ((Nat.pow_le_pow_left (Nat.add_le_add_right hm 1) _).trans
      (Nat.pow_le_pow_right (Nat.succ_pos _) ht)))

variable {b : ℕ} (d : M.InputBound b) (g : Cells.Columns M)

/-- Tuple generation is charged for each cell. Counters and label
indices have the padded tariff for the leaf count and line count. -/
def jobWork :=
  let control := fee (N + lineCount M + 1)
  M.regions.card * choiceVisits M * control +
    ∑ j ∈ M.jobs, (selectionSteps M j.2 * control + polygonWork d j.1 j.2)

def jobLimit (n b t : ℕ) :=
  let m := maxLines n
  let control := fee (n + m + 1)
  (n+1) * maxJobs n t * control +
    maxJobs n t * (selectionLimit n m * control + polygonLimit n b (m+6))

theorem job_le {t : ℕ} (ht : M.groups.card ≤ t) : jobWork d ≤ jobLimit N b t := by
  have hl := lines_le M
  have hj := jobs_le ht
  have hc := fee_mono (Nat.add_le_add_right (Nat.add_le_add_left hl N) 1)
  refine Nat.add_le_add (Nat.mul_le_mul
    ((all_choices_le M).trans (Nat.mul_le_mul (Nat.add_le_add_right (groups_le M) 1) hj))
    hc) (scan_le hj ?_)
  intro j _
  exact Nat.add_le_add (Nat.mul_le_mul (selection_le j.2 hl) hc)
    (polygon_le d j.1 j.2 (Nat.add_le_add_right hl 6))

def work := endpointWork d + classify d + Cells.cellWork d g + jobWork d

def limit (n b t : ℕ) :=
  endpointLimit n b + classifyLimit n b + Cells.cellLimit (maxLines n) b (maxCells n) +
    jobLimit n b t

theorem work_le {t : ℕ} (ht : M.groups.card ≤ t)
    (h : LineCells.checks g.A g.B g.C (Cells.order M) ≤ lineCount M * (2*M.cellBound)) :
    work d g ≤ limit N b t :=
  Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (endpoint_le d) (classify_le d))
    (Cells.cell_le d g (lines_le M) (cells_le M) h)) (job_le d ht)

end Minlp.BudgetStar.Model.BitWork
