module

public import Minlp.AllocationWorkMaximum
public import Minlp.AllocationLiftGraph

@[expose] public section

/-!
# Support by a list of reduced systems

The procedure tries one list of statuses for every upper set and collection
of edges and singletons. It retains repetitions. The final answer is empty,
unbounded or an attained rational maximum.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset AllocationSupport AllocationSupport.Rational Module

variable {V J L : Type*} {E : V → V → Prop} {b : ℕ}
  [DecidableEq V] [DecidableEq J] [Fintype V] [Fintype J] [Fintype L] [DecidableRel E]
  (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ) (D : Direction E L) (ℓ : L → V) (k r : ℕ)

def signs := every fun j => le (read 0) (read (D.square j))

def systems : List Trial :=
  (small (univ : Finset V) k).toList.flatMap fun T =>
    (small (objects E) r).toList.flatMap fun C =>
      let F := C.biUnion id
      (statuses (decide (0 < k)) (changing T F)).toList.map
        (trial (objective A h u D ℓ T F))

def maximize : Run Answer := report (signs D) (systems A h u D ℓ k r)

omit [Fintype L] [DecidableRel E] in
theorem forall_systems (p : Trial → Prop) :
    (∀ t ∈ systems A h u D ℓ k r, p t) ↔
      ∀ T ∈ small (univ : Finset V) k, ∀ C ∈ small (objects E) r,
        ∀ s ∈ statuses (decide (0 < k)) (changing T (C.biUnion id)),
          p (trial (objective A h u D ℓ T (C.biUnion id)) s) := by
  simp [systems,List.mem_flatMap]
  constructor
  · exact fun H T ht C hc s hs => H _ T ht C hc s hs rfl
  · rintro H _ T ht C hc s hs rfl
    exact H T ht C hc s hs

omit [Fintype L] [DecidableRel E] in
theorem systems_length :
    (systems A h u D ℓ k r).length ≤
      choices (Fintype.card V) k * choices (Fintype.card V + (edges E).card) r *
        (if 0 < k then 3 else 2)^(2*r) := by
  simp only [systems,List.length_flatMap,List.length_map,length_toList,sum_map_toList]
  exact unfiltered_count E k r

omit [Fintype L] [DecidableRel E] in
private theorem single_face (P : Problem V J) (S : Finset (V → Option Bool)) (p : Prop) (β : ℚ) :
    (∀ s ∈ S, (trial P s).ok.result = true → p ∧ (trial P s).value.result ≤ β) ↔
      ∀ y ∈ AllocationStationary.search P.rows P.rhs P.lo P.hi P.quad P.lin univ.toList S,
        p ∧ BoxRational.value P.quad P.lin y ≤ β := by
  simp [trial,Problem.keep_eq,Problem.score_eq,AllocationStationary.search]
  constructor
  · rintro H _ s hs hq rfl
    exact H s hs hq
  · exact fun H s hs hq => H _ s hs hq rfl

variable {A h u D ℓ k r}

private theorem on_face (hi : Function.Injective ℓ) (β : ℚ) (T F : Finset V) :
    (∀ s ∈ statuses (decide (0 < k)) (changing T F),
      (trial (objective A h u D ℓ T F) s).ok.result = true →
      (signs D).result = true ∧ (trial (objective A h u D ℓ T F) s).value.result ≤ β) ↔
    ∀ y ∈ faceSearch A h u (D.matrix ℓ) D.linear k T F,
      (∀ j, 0 ≤ D.square j) ∧ faceScore (D.matrix ℓ) D.linear T F y ≤ β := by
  rw [single_face]
  have hq : (objective A h u D ℓ T F).quad =
      (fun i j : Coordinates T F => D.matrix ℓ i j) := funext fun _ => funext fun _ =>
    quadratic_eq hi _ _ _
  have hv : (objective A h u D ℓ T F).lin =
      (fun i : Coordinates T F => D.linear i) := funext fun _ => linear_eq _ _
  simp only [signs,every_result,le_result,read_val,hq,hv]
  rfl

variable (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hi : Function.Injective ℓ) (hu : ∀ i, 0 ≤ u i) (hk : capBound A h u k)
    (hr : finrank ℝ (LinearMap.range (rows A)) ≤ r)
include hc hi hu hk hr

theorem maximize_le (D : Direction E L) (β : ℚ) :
    Answer.below β (maximize A h u D ℓ k r).result ↔
      ∀ z ∈ convexHull ℝ (atoms E ℓ (domain A h u)), D.form z ≤ (β : ℝ) := by
  rw [maximize,report_eq,forall_systems,support_test color hc hu hk hr]
  simp_rw [on_face hi]

/-- The answer has the expected meaning on the real hull. If finite, it is
attained by a sparse rational allocation with tight square hypographs. -/
theorem maximize_correct (D : Direction E L) :
    match (maximize A h u D ℓ k r).result with
    | .empty => ¬ ∃ x, domain A h u x
    | .unbounded => ∀ B : ℝ, ∃ z ∈ convexHull ℝ (atoms E ℓ (domain A h u)), B < D.form z
    | .finite q => ∃ y, domain A h u (point y) ∧ (support (point y)).card ≤ k+2*r ∧
        score D ℓ y = q ∧ IsGreatest (D.form '' convexHull ℝ (atoms E ℓ (domain A h u))) (q : ℝ) := by
  have test := maximize_le color hc hi hu hk hr D
  by_cases hn : ∃ x, domain A h u x
  · by_cases hs : ∀ j, 0 ≤ D.square j
    · obtain ⟨y,_,hy,hy',hg⟩ := capped_maximum A h u D ℓ k color hc hu hk hn hs
      have eq (β : ℚ) : Answer.below β (maximize A h u D ℓ k r).result ↔ score D ℓ y ≤ β := by
        rw [test]
        constructor
        · intro H
          obtain ⟨z,hz,e⟩ := hg.1
          exact Rat.cast_le.mp (e ▸ H z hz)
        · exact fun H z hz => (hg.2 ⟨z,hz,rfl⟩).trans (Rat.cast_le.mpr H)
      cases e : (maximize A h u D ℓ k r).result with
      | empty =>
        have b := eq (score D ℓ y - 1)
        rw [e] at b
        exact (not_le.mpr (sub_lt_self _ zero_lt_one) (b.mp trivial)).elim
      | unbounded =>
        have b := eq (score D ℓ y)
        rw [e] at b
        exact (b.mpr le_rfl).elim
      | finite q =>
        simp only [e,Answer.below] at eq
        have he := le_antisymm ((eq q).mp le_rfl) ((eq _).mpr le_rfl)
        exact ⟨y,hy,hy'.trans (by omega),he,he ▸ hg⟩
    · push Not at hs
      have ub := D.unbounded ℓ hn hs
      have no (q : ℚ) : ¬Answer.below q (maximize A h u D ℓ k r).result := by
        obtain ⟨z,hz,hb⟩ := ub q
        exact fun hq => hb.not_ge ((test q).mp hq z hz)
      cases e : (maximize A h u D ℓ k r).result with
      | empty => exact ((show ¬Answer.below 0 Answer.empty from e ▸ no 0) trivial).elim
      | unbounded => exact ub
      | finite q => exact ((show ¬Answer.below q (Answer.finite q) from e ▸ no q) le_rfl).elim
  have he := (empty_iff (E := E) ℓ).mpr hn
  have all (q : ℚ) := (test q).mpr (by rw [he]; simp)
  cases e : (maximize A h u D ℓ k r).result with
  | empty => exact hn
  | unbounded => exact (show Answer.below 0 Answer.unbounded from e ▸ all 0).elim
  | finite q =>
    have bad := all (q-1)
    rw [e,Answer.below] at bad
    exact (not_le.mpr (sub_lt_self _ zero_lt_one) bad).elim

omit hc hi hu hk hr

section
omit [DecidableEq V] [DecidableEq J] [Fintype V] [Fintype J] [DecidableRel E]

theorem DirectionSize.signs (hs : DirectionSize D b) :
    Budget (Fintype.card L * 4) (b+1) (AllocationWork.signs D).trace := by
  apply Budget.copies (fun j => 0 :: (le (read 0) (read (D.square j))).trace)
  intro j
  have a := (width_le (Small.zero b)).trans (Nat.le_succ b)
  have c := (width_le (hs.square j)).trans (Nat.le_succ b)
  exact ⟨le_rfl,by simp [le,binary,read,a,c]⟩

variable {n m : ℕ}

def scale (n m k r : ℕ) := n^k * (n+m)^r

theorem scale_ge (hn : 0 < n) (hr : 0 < r) (k m : ℕ) : n ≤ scale n m k r := by
  calc
    n ≤ n + m := Nat.le_add_right _ _
    _ = (n+m)^1 := (pow_one _).symm
    _ ≤ (n+m)^r := Nat.pow_le_pow_right (by omega) hr
    _ ≤ scale n m k r := Nat.le_mul_of_pos_left _ (pow_pos hn k)

theorem choices_product (hn : 0 < n) (k r m : ℕ) :
    choices n k * choices (n+m) r ≤ (k+1)*(r+1)*scale n m k r := by
  refine (Nat.mul_le_mul (choices_le_pow hn _) (choices_le_pow (by omega) _)).trans_eq ?_
  unfold scale
  ac_rfl

def localOrder (k r : ℕ) := k + 2*r + r

def supportFactor (k r : ℕ) :=
  6 + (k+1)*(r+1)*(if 0 < k then 3 else 2)^(2*r)*Trial.nodes (localOrder k r)

def operandBits (b k r : ℕ) := (b+1)*Trial.nodes (localOrder k r)

end

omit [DecidableRel E] in
/-- This count includes all primal and transposed solves, checks, scores,
sign tests and comparisons. At most r equality rows are supplied. -/
theorem maximize_budget [Nonempty V] (ha : DataSize A h u b) (hs : DirectionSize D b)
    (hin : Function.Injective ℓ) (k : ℕ) (hp : 0 < r) (hj : Fintype.card J ≤ r) :
    Budget (supportFactor k r * scale (Fintype.card V) (edges E).card k r)
      (operandBits b k r) (maximize A h u D ℓ k r).trace := by
  have hsys : ∀ t ∈ systems A h u D ℓ k r, Trial.Fits b (localOrder k r) t := by
    rw [forall_systems]
    intro T ht C hC s _
    exact Trial.fits (ha.objective _ _ hs ℓ)
      ((system_order ht hC).trans (Nat.add_le_add_left hj _)) s
  refine (report_size hs.signs hsys).mono ?_ le_rfl
  have hn : 0 < Fintype.card V := Fintype.card_pos
  have hn' := scale_ge hn hp k (edges E).card
  have hl := Fintype.card_le_of_injective ℓ hin
  have hc := choices_product hn k r (edges E).card
  have ht := (systems_length A h u D ℓ k r).trans (Nat.mul_le_mul_right _ hc)
  unfold supportFactor
  rw [Nat.add_mul]
  have hc' : (systems A h u D ℓ k r).length * Trial.nodes (localOrder k r) ≤
      (k+1)*(r+1)*(if 0 < k then 3 else 2)^(2*r)*Trial.nodes (localOrder k r) *
        scale (Fintype.card V) (edges E).card k r := by
    refine (Nat.mul_le_mul_right _ ht).trans_eq ?_
    ac_rfl
  omega

omit [DecidableRel E] in
/-- For fixed k and r the number of rational operations is bounded by a
constant times n^k (n+m)^r. The bit charge is cubic in input width. -/
theorem maximize_work [Nonempty V] (ha : DataSize A h u b) (hs : DirectionSize D b)
    (hin : Function.Injective ℓ) (k : ℕ) (hp : 0 < r) (hj : Fintype.card J ≤ r) :
    let trace := (maximize A h u D ℓ k r).trace
    let count := supportFactor k r * scale (Fintype.card V) (edges E).card k r
    trace.length ≤ count ∧ bitWork trace ≤ count * (1000*(operandBits b k r+2)^3) := by
  have hb := maximize_budget ha hs hin k hp hj
  exact ⟨hb.count,hb.bits⟩

def uncappedMax (A : J → V → ℚ) (h : J → ℚ) (D : Direction E L) (ℓ : L → V) (r : ℕ) :=
  maximize A h (fun _ => 2) D ℓ 0 r

include hc hi hr in
theorem uncapped_le (hm : ∀ x, rows A x = point h → (∑ i, x i) = 1)
    (D : Direction E L) (β : ℚ) :
    Answer.below β (uncappedMax A h D ℓ r).result ↔
      ∀ z ∈ convexHull ℝ (atoms E ℓ (uncapped A h)), D.form z ≤ (β : ℝ) := by
  obtain ⟨he,hk'⟩ := redundant A h hm
  rw [← he]
  exact maximize_le color hc hi (fun _ => by norm_num) hk' hr D β

omit [DecidableRel E] in
theorem uncapped_work [Nonempty V] (hb : 1 ≤ b) (ha : ∀ j i, Small b (A j i))
    (hh : ∀ j, Small b (h j)) (hs : DirectionSize D b)
    (hin : Function.Injective ℓ) (hp : 0 < r) (hj : Fintype.card J ≤ r) :
    let trace := (uncappedMax A h D ℓ r).trace
    let count := supportFactor 0 r * (Fintype.card V + (edges E).card)^r
    trace.length ≤ count ∧ bitWork trace ≤ count * (1000*(operandBits b 0 r+2)^3) := by
  have hd : DataSize A h (fun _ => 2) b := ⟨hb,ha,hh,fun _ => Problem.two hb⟩
  simpa only [scale,pow_zero,one_mul,uncappedMax] using maximize_work hd hs hin 0 hp hj

theorem forest_work [Nonempty V] {G : SimpleGraph V}
    (hg : G.IsAcyclic) {D : Direction G.Adj L} (hb : 1 ≤ b)
    (ha : ∀ j i, Small b (A j i)) (hh : ∀ j, Small b (h j)) (hs : DirectionSize D b)
    (hin : Function.Injective ℓ) (hj : Fintype.card J ≤ 2) :
    (uncappedMax A h D ℓ 2).trace.length ≤ supportFactor 0 2 * (2*Fintype.card V)^2 := by
  obtain ⟨_,_,he⟩ := forest_bounds hg
  exact (uncapped_work hb ha hh hs hin (by decide : 0 < 2) hj).1.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) 2))

end Minlp.AllocationWork
