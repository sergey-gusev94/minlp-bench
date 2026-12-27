module

public import Minlp.ActivationEqualityGadget

@[expose] public section

/-!
# One equality in the activation model

For arbitrary natural selection weights and target, the minimum is zero
exactly when some subset has the prescribed weight. Otherwise compactness
gives a strictly positive minimum in the feasible target range. The same
equality allows the all-free interior hub response from the paper.
-/

noncomputable section
namespace Minlp.ActivationEquality

open Sum Finset
open Set (Icc Ioo)
variable {I : Type*} [Fintype I] [DecidableEq I] (a : I → ℕ) (D : ℕ)

def bit (z : Bool) : ℝ := if z then 1 else 0

theorem bit_nonneg (z : Bool) : 0 ≤ bit z := by cases z <;> simp [bit]

def cap (z : Index I → Bool) (i : Index I) : ℝ := (width i : ℝ) * bit (z i)

/-- The extra equality has zero coefficients on all four added coordinates. -/
def feasible (z : Index I → Bool) : Set (Index I → ℝ) :=
  Icc 0 (cap z) ∩ {x | ∑ i, (a i : ℝ) * x (inr (inr i)) = (D : ℝ)}

def cost (z : Index I → Bool) (x : Index I → ℝ) :=
  BoxRational.cost (model I).Q (model I).b x + ∑ i, bit (z i)

def values : Set ℝ := ⋃ z, cost z '' feasible a D z

def HasSelection : Prop := ∃ S : Finset I, ∑ i ∈ S, a i = D

omit [Fintype I] [DecidableEq I] in
private theorem selection_square {z : Index I → Bool} {x : Index I → ℝ}
    (hx : x ∈ Icc 0 (cap z)) (i : I) :
    let j : Index I := inr (inr i)
    x j ^ 2 - x j * 2 + bit (z j) = (x j - bit (z j)) ^ 2 := by
  dsimp only
  cases e : z (inr (inr i))
  · have hi : x (inr (inr i)) = 0 :=
      le_antisymm (by simpa [cap,e,bit] using hx.2 (inr (inr i))) (hx.1 _)
    simp [hi,bit]
  simp only [bit, ↓reduceIte]
  ring

def addedCharge (z : Index I → Bool) :=
  (bit (z (inl true)) + bit (z (inl false))) +
  (bit (z (inr (inl true))) + bit (z (inr (inl false))))

omit [Fintype I] [DecidableEq I] in
theorem added_nonneg (z : Index I → Bool) : 0 ≤ addedCharge z :=
  add_nonneg (add_nonneg (bit_nonneg _) (bit_nonneg _)) (add_nonneg (bit_nonneg _) (bit_nonneg _))

theorem decompose {z : Index I → Bool} {x : Index I → ℝ} (hx : x ∈ Icc 0 (cap z)) :
    cost z x = block x + addedCharge z +
      ∑ i, (x (inr (inr i)) - bit (z (inr (inr i))))^2 := by
  simp only [cost,BoxRational.cost,model,mul_sub,sum_sub_distrib,quadratic]
  simp [Fintype.sum_sum_type,field,addedCharge]
  simp only [← selection_square hx,sum_add_distrib,sum_sub_distrib]
  ring

omit [DecidableEq I] in
theorem selection_iff (z : Index I → Bool) :
    (∑ i, (a i : ℝ) * bit (z (inr (inr i))) = (D : ℝ)) ↔
    ∑ i ∈ univ.filter (fun i => z (inr (inr i))), a i = D := by
  rw [← Nat.cast_inj (R := ℝ) (m := ∑ i ∈ univ.filter (fun i => z (inr (inr i))), a i)]
  simp [bit,sum_filter,mul_ite,apply_ite Nat.cast]

/-- No continuous feasible point can have negative cost. Equality forces
each selection coordinate to equal its indicator. -/
theorem lower {v : ℝ} (h : v ∈ values a D) :
    0 ≤ v ∧ (v = 0 → HasSelection a D) := by
  obtain ⟨z,x,⟨hx,eq⟩,rfl⟩ := Set.mem_iUnion.mp h
  rw [decompose hx]
  have hb : 0 ≤ block x := gadget_nonneg _ _ _ _
  have hp := add_nonneg hb (added_nonneg z)
  have hs (i : I) (_ : i ∈ univ) :
      0 ≤ (x (inr (inr i)) - bit (z (inr (inr i))))^2 := sq_nonneg _
  refine ⟨add_nonneg hp (sum_nonneg hs),fun e => ?_⟩
  have sum := (add_eq_zero_iff_of_nonneg hp (sum_nonneg hs)).mp e
  have zero := (sum_eq_zero_iff_of_nonneg hs).mp sum.2
  have pick (i : I) := sub_eq_zero.mp (sq_eq_zero_iff.mp (zero i (mem_univ _)))
  refine ⟨_,(selection_iff a D z).mp ?_⟩
  simpa only [Set.mem_ofPred_eq,pick] using eq

def chosen (S : Finset I) : Index I → Bool
  | inr (inr i) => decide (i ∈ S)
  | _ => false

/-- Every exact selection gives a feasible zero-cost point with the four
added coordinates and their indicators set to zero. -/
theorem zero_iff : 0 ∈ values a D ↔ HasSelection a D := by
  refine ⟨fun h => (lower a D h).2 rfl,?_⟩
  rintro ⟨S,e⟩
  let z := chosen S
  let x := fun i => bit (z i)
  have hx : x ∈ Icc 0 (cap z) := by
    refine ⟨fun i => bit_nonneg _,?_⟩
    rintro (p|p|i) <;> simp [x,z,cap,chosen,width,bit]
  refine Set.mem_iUnion.mpr ⟨z,x,⟨hx,(selection_iff a D z).mpr ?_⟩,?_⟩
  · simpa [z,chosen] using e
  rw [decompose hx]
  simp [x,z,chosen,bit,block,gadget,hub,addedCharge]

theorem compact : IsCompact (values a D) := by
  apply isCompact_iUnion
  intro z
  have con : Continuous (cost z) := by
    unfold cost BoxRational.cost
    fun_prop
  apply IsCompact.image _ con
  apply isCompact_Icc.inter_right
  exact isClosed_eq (by fun_prop) continuous_const

/-- The common selection value is the target divided by the total
weight. The private neighbors are both one. -/
def interiorPoint : Index I → ℝ
  | inl _ => 1/3
  | inr (inl _) => 1
  | inr (inr _) => (D : ℝ) / ∑ i, (a i : ℝ)

omit [DecidableEq I] in
theorem interior_feasible (pos : 0 < D) (range : D ≤ ∑ i, a i) :
    interiorPoint a D ∈ feasible a D (fun _ => true) := by
  have pd : 0 < (D : ℝ) := by exact_mod_cast pos
  have bd : (D : ℝ) ≤ ∑ i, (a i : ℝ) := by exact_mod_cast range
  have pt := pd.trans_le bd
  refine ⟨⟨?_,?_⟩,?_⟩
  · rintro (p|p|i) <;> norm_num [interiorPoint]
    exact (div_pos pd pt).le
  · rintro (p|p|i) <;> norm_num [interiorPoint,cap,width,bit]
    exact (div_le_one pt).mpr bd
  simp only [Set.mem_ofPred_eq,interiorPoint,← sum_mul]
  exact mul_div_cancel₀ _ pt.ne'

/-- At the feasible point the all-free minimizer agrees with the given
hub values and is strictly interior to both on-state intervals. -/
theorem interior_response (pos : 0 < D) (range : D ≤ ∑ i, a i) :
    let x := interiorPoint a D
    let m := (model I).problem
    let t := fun i => x (inr i)
    let d := m.d + m.P t
    let e := m.e + m.Q t
    x ∈ feasible a D (fun _ => true) ∧
    m.hub.freeX d e = x (inl false) ∧ m.hub.freeY d e = x (inl true) ∧
    m.hub.Interior d e := by
  refine ⟨interior_feasible a D pos range,?_⟩
  norm_num [model,TwoHub.Data.problem,TwoHub.Data.lin,TwoHub.Hub.Interior,TwoHub.Hub.freeX,
    TwoHub.Hub.freeY,field,width,Q,Fintype.sum_sum_type,interiorPoint,Set.mem_Ioo]

/-- The sign and reachability tests both fail for the unrestricted
two-hub marginal, even though the response witness satisfies the extra row. -/
theorem fails_test (pos : 0 < D) (range : D ≤ ∑ i, a i) : ¬ (model I).problem.Submodular := by
  intro sub
  rcases (model I).problem.submodular_iff.mp sub with sign | avoid
  · have s := (model I).sign_iff.mp sign (inl false) (inl true) (by simp)
      (by norm_num [model,width]) (by norm_num [model,width])
    norm_num [model,TwoHub.Data.schur,Q] at s
  obtain ⟨fe,_,_,inside⟩ := interior_response a D pos range
  refine avoid ⟨_,⟨fun i => fe.1.1 (inr i),fun i => ?_⟩,inside⟩
  simpa [cap,bit,model,TwoHub.Data.problem] using fe.1.2 (inr i)

/-- The threshold statement includes attainment and a strictly positive
minimum when no subset has the required weight. -/
theorem minimum (pos : 0 < D) (range : D ≤ ∑ i, a i) :
    ∃ v, IsLeast (values a D) v ∧ (v ≤ 0 ↔ HasSelection a D) ∧
      (¬ HasSelection a D → 0 < v) := by
  have ne : (values a D).Nonempty :=
    ⟨_,Set.mem_iUnion.mpr ⟨_,_,interior_feasible a D pos range,rfl⟩⟩
  obtain ⟨v,hv⟩ := (compact a D).exists_isLeast ne
  have lo := lower a D hv.1
  have iff : v ≤ 0 ↔ HasSelection a D :=
    ⟨fun h => lo.2 (le_antisymm h lo.1),fun h => hv.2 ((zero_iff a D).mpr h)⟩
  exact ⟨v,hv,iff,fun no => lt_of_not_ge (mt iff.mp no)⟩

end Minlp.ActivationEquality
