module

public import Minlp.AllocationStationaryCheck

@[expose] public section

/-!
# Finite rational search on an allocation face

For each status, eliminate variables in the stationarity system and
retain the feasible solutions with a uniquely determined allocation.
Completeness follows from a maximizing status with a unique
primal solution. Only the input coefficients and rational arithmetic
enter the search.
-/

namespace Minlp.AllocationStationary

open BoxRational Finset Sum

namespace Elimination

variable {K : Type*} [Fintype K] [DecidableEq K]

def pivot (C : K → K → ℚ) (i k : K) (j m : K) : ℚ :=
  C j m - (C j k / C i k) * C i m

def cancel (C : K → K → ℚ) (r : K → ℚ) (i k : K) (j : K) : ℚ :=
  r j - (C j k / C i k) * r i

def back (C : K → K → ℚ) (r : K → ℚ) (i k : K) (z : K → ℚ) (m : K) : ℚ :=
  z m + if m = k then (r i - ∑ j, C i j * z j) / C i k else 0

/-- A particular solution whenever the equations are consistent. -/
def eliminate (rows : List K) (C : K → K → ℚ) (r : K → ℚ) : List K → K → ℚ
  | [] => 0
  | k :: ks =>
    match rows.find? (fun i => decide (C i k ≠ 0)) with
    | none => eliminate rows C r ks
    | some i =>
      back C r i k (eliminate rows (pivot C i k) (cancel C r i k) ks)

omit [DecidableEq K] in
private theorem reduced (C : K → K → ℚ) (z : K → ℚ) (i k j : K) :
    (∑ m, pivot C i k j m * z m) =
      (∑ m, C j m * z m) - C j k / C i k * (∑ m, C i m * z m) := by
  simp only [pivot, sub_mul, sum_sub_distrib, mul_assoc, ← mul_sum]

private theorem correct (rows : List K) (all : ∀ j, j ∈ rows)
    (C : K → K → ℚ) (r : K → ℚ) (ks : List K)
    (supp : ∀ k ∉ ks, ∀ j, C j k = 0)
    (x : K → ℚ) (hx : ∀ j, (∑ m, C j m * x m) = r j) :
    ∀ j, (∑ m, C j m * eliminate rows C r ks m) = r j := by
  induction ks generalizing C r with
  | nil =>
    intro j
    rw [← hx j]
    simp [eliminate, fun k => supp k List.not_mem_nil j]
  | cons k ks ih =>
    intro j
    rw [eliminate]
    cases he : rows.find? (fun i => decide (C i k ≠ 0)) with
    | none =>
      refine ih C r ?_ hx j
      intro m hm i
      by_cases h : m = k
      · subst m
        simpa using (List.find?_eq_none.mp he) i (all i)
      · exact supp m (by simp [h,hm]) i
    | some i =>
      have hn : C i k ≠ 0 := of_decide_eq_true (List.find?_some (p := fun j => decide (C j k ≠ 0)) he)
      have hs : ∀ m ∉ ks, ∀ j, pivot C i k j m = 0 := by
        intro m hm j
        by_cases h : m = k
        · subst m
          simp [pivot, div_mul_cancel₀ _ hn]
        · simp [pivot, supp m (by simp [h,hm])]
      have hr := ih (pivot C i k) (cancel C r i k) hs
        (fun j => by rw [reduced, hx, hx]; rfl) j
      rw [reduced, cancel] at hr
      simp only [back, mul_add, mul_ite, mul_zero, sum_add_distrib, sum_ite_eq', mem_univ, ite_true]
      rw [show ∀ a b : ℚ, a * (b / C i k) = a / C i k * b from fun a b => by ring]
      linarith

end Elimination

variable {V J : Type*} [Fintype V] [Fintype J] [DecidableEq V] [DecidableEq J]
    (A : J → V → ℚ) (h : J → ℚ) (l u : V → ℚ) (Q : V → V → ℚ) (b : V → ℚ)
    (order : List (V ⊕ J))

/-- Solve one system in a supplied ordering of the primal and multiplier indices. -/
def solve (s : V → Option Bool) (i : V) : ℚ :=
  Elimination.eliminate order (matrix A Q s) (rhs h l u b s) order (inl i)

/-- Solve the transposed system once per primal coordinate to certify uniqueness. -/
def witness (s : V → Option Bool) : Witness V J where
  multiplier j := Elimination.eliminate order (matrix A Q s) (rhs h l u b s) order (inr j)
  recovery i := Elimination.eliminate order (fun k j => matrix A Q s j k)
    (fun k => if inl i = k then 1 else 0) order

theorem solve_candidate (all : ∀ i, i ∈ order) {s : V → Option Bool} {y : V → ℚ}
    (hy : Candidate A h l u Q b s y) :
    solve A h l u Q b order s = y ∧ Valid A h l u Q b s y (witness A h l u Q b order s) := by
  obtain ⟨m,hm⟩ := hy.multipliers
  let p : V ⊕ J → ℚ := Sum.elim y m
  let C := matrix A Q s
  let r := rhs h l u b s
  have ep : Solution C r (fun k => (p k : ℝ)) := by
    rw [show (fun k => (p k : ℝ)) = Sum.elim (fun i => (y i : ℝ))
      (fun j => (m j : ℝ)) by ext (i|j) <;> rfl]
    refine (system A h l u Q b s _ _).mpr
      ⟨hy.stationary.lower,hy.stationary.upper,hy.stationary.eqn,fun i hi => ?_⟩
    rw [grad_cast, hm i hi]
    simp
  let z := Elimination.eliminate order C r order
  have ez : Solution C r (fun k => (z k : ℝ)) := by
    have hq : ∀ i, (∑ k, C i k * z k) = r i :=
      Elimination.correct order all C r order (fun k hk => (hk (all k)).elim) p
        fun i => by simpa only [← Rat.cast_mul, ← Rat.cast_sum, Rat.cast_inj] using ep i
    intro i
    simpa using congrArg (Rat.cast : ℚ → ℝ) (hq i)
  rw [show (fun k => (z k : ℝ)) = Sum.elim (fun i => (z (inl i) : ℝ))
    (fun j => (z (inr j) : ℝ)) by ext (i|j) <;> rfl] at ez
  obtain ⟨lo,hi,e,g⟩ := (system A h l u Q b s _ _).mp ez
  have hz : Stationary A h l u Q b s (fun i => (z (inl i) : ℝ)) :=
    ⟨lo,hi,e,fun j => (z (inr j) : ℝ),g⟩
  have zy : (fun i => z (inl i)) = y := funext fun i =>
    Rat.cast_injective (α := ℝ) (congrFun (hy.isolated _ hz) i)
  obtain ⟨w,hc,hb,hl,hu,he,_,hw⟩ := (candidate_iff A h l u Q b s y).mp hy
  refine ⟨zy,hc,hb,hl,hu,he,fun i hfree => ?_,fun i => ?_⟩
  · have hg := g i hfree
    rw [grad_cast, zy] at hg
    change slope Q b y i = ∑ j, A j i * z (inr j)
    simpa only [← Rat.cast_mul, ← Rat.cast_sum, Rat.cast_inj] using hg
  · exact Elimination.correct order all (fun k j => C j k)
      (fun k => if inl i = k then 1 else 0) order (fun k hk => (hk (all k)).elim)
      (w.recovery i) (hw i)

variable (statuses : Finset (V → Option Bool))

/-- Keep exactly the accepted solutions of the supplied systems. -/
def search : Finset (V → ℚ) :=
  (statuses.filter fun s => Valid A h l u Q b s (solve A h l u Q b order s)
    (witness A h l u Q b order s)).image (solve A h l u Q b order)

theorem search_card : (search A h l u Q b order statuses).card ≤ statuses.card :=
  card_image_le.trans (card_filter_le _ _)

theorem mem_search (all : ∀ i, i ∈ order) (y : V → ℚ) :
    y ∈ search A h l u Q b order statuses ↔ ∃ s ∈ statuses, Candidate A h l u Q b s y := by
  constructor
  · intro hy
    obtain ⟨s,hs,rfl⟩ := mem_image.mp hy
    obtain ⟨hs,hv⟩ := mem_filter.mp hs
    exact ⟨s,hs,(candidate_iff A h l u Q b s _).mpr ⟨_,hv⟩⟩
  · rintro ⟨s,hs,hy⟩
    obtain ⟨eq,hv⟩ := solve_candidate A h l u Q b order all hy
    exact mem_image.mpr ⟨s,mem_filter.mpr ⟨hs,by rw [eq]; exact hv⟩,eq⟩

theorem search_exact (symm : ∀ i j, Q i j = Q j i)
    (all : ∀ i, i ∈ order) (cover : ∀ s y, Candidate A h l u Q b s y → s ∈ statuses)
    (hne : ∃ x, Feasible A h l u x) :
    ∃ y ∈ search A h l u Q b order statuses, ∀ x, Feasible A h l u x → cost Q b x ≤ value Q b y := by
  obtain ⟨s,y,hy,opt⟩ := exists_candidate A h l u Q b symm hne
  exact ⟨y,(mem_search A h l u Q b order statuses all y).mpr ⟨s,cover s y hy,hy⟩,
    fun x hx => (opt x hx).trans_eq (cost_cast Q b y)⟩

theorem search_nonempty (symm : ∀ i j, Q i j = Q j i)
    (all : ∀ i, i ∈ order) (cover : ∀ s y, Candidate A h l u Q b s y → s ∈ statuses) :
    (search A h l u Q b order statuses).Nonempty ↔ ∃ x, Feasible A h l u x := by
  constructor
  · rintro ⟨y,hy⟩
    obtain ⟨_,_,hcan⟩ := (mem_search A h l u Q b order statuses all y).mp hy
    exact ⟨_,hcan.feasible⟩
  · intro hne
    obtain ⟨y,hy,_⟩ := search_exact A h l u Q b order statuses symm all cover hne
    exact ⟨y,hy⟩

/-- A finite rational comparison decides the support inequality over
all real feasible points, including when there are none. -/
theorem search_le_iff (symm : ∀ i j, Q i j = Q j i) (all : ∀ i, i ∈ order)
    (cover : ∀ s y, Candidate A h l u Q b s y → s ∈ statuses) (v : ℚ) :
    (∀ y ∈ search A h l u Q b order statuses, value Q b y ≤ v) ↔
      ∀ x, Feasible A h l u x → cost Q b x ≤ v := by
  constructor
  · intro bound x hx
    obtain ⟨y,hy,opt⟩ := search_exact A h l u Q b order statuses symm all cover ⟨x,hx⟩
    exact (opt x hx).trans (Rat.cast_le.mpr (bound y hy))
  · intro bound y hy
    obtain ⟨_,_,hc⟩ := (mem_search A h l u Q b order statuses all y).mp hy
    simpa only [cost_cast, Rat.cast_le] using bound _ hc.feasible

end Minlp.AllocationStationary
