module

public import Minlp.OrderedCounts

@[expose] public section

/-!
# From the binary grid objective to optimal counts

Exactly-one binary rows encode item labels. Reindexing both sums of the
quadratic objective by the ranks of the selected items gives the placement
cost. A single transfer between groups proves the converse of the marginal
test, so the test characterizes every optimal count vector.
-/

namespace Minlp.OrderedCounts.Grid
open Minlp.GreedyAllocation Finset
noncomputable section

variable {N G : ℕ} {k : Fin G → ℕ}

abbrev Choices (N G : ℕ) := Fin N → Fin G → ℝ

def feasible (X : Choices N G) : Prop :=
  ∀ i, (∀ g, X i g = 0 ∨ X i g = 1) ∧ ∑ g, X i g = 1

def encode (x : Fin N → Fin G) : Choices N G :=
  fun i g => if x i = g then 1 else 0

/-- The binary row sums are equivalent to choosing one group per item. -/
theorem feasible_iff {X : Choices N G} : feasible X ↔ ∃ x, X = encode x := by
  constructor
  · intro h
    have row (i : Fin N) : ∃ g, ∀ j, X i j = if g = j then 1 else 0 := by
      let S := univ.filter (fun g => X i g = 1)
      have eq : ∑ g, X i g = ∑ g, if X i g = 1 then (1 : ℝ) else 0 := by
        refine sum_congr rfl fun g _ => ?_
        rcases (h i).1 g with e|e <;> simp [e]
      rw [(h i).2,← sum_filter,sum_const,nsmul_eq_mul,mul_one] at eq
      have card : S.card = 1 := by exact_mod_cast eq.symm
      obtain ⟨g,hg⟩ := card_eq_one.mp card
      refine ⟨g,fun j => ?_⟩
      have hj : X i j = 1 ↔ g = j := by
        have hm : j ∈ S ↔ j ∈ ({g} : Finset _) := by rw [hg]
        simpa [S,eq_comm] using hm
      rcases (h i).1 j with e|e <;> simp [← hj,e]
    choose x hx using row
    exact ⟨x,funext fun i => funext (hx i)⟩
  · rintro ⟨x,rfl⟩ i
    simp [encode]
    exact fun g => (em (x i = g)).symm

/-- The pair sum runs over the item indices, with the product of both bits. -/
def quadratic (C : ℝ) (a b c : Fin G → ℝ) (X : Choices N G) : ℝ :=
  C + ∑ g, (c g * (∑ i, X i g) + ∑ j, ∑ i,
    (if i < j then a g * ((j.val-i.val : ℕ) : ℝ) + b g else 0) * X i g * X j g)

private theorem group_sum (p : Placement k N) (g : Fin G) (f : Fin N → ℝ) :
    ∑ i, f i * encode (label p) i g = ∑ i : Fin (k g), f (p ⟨g,i⟩) := by
  rw [← Equiv.sum_comp p (fun i => f i * encode (label p) i g),Fintype.sum_sigma]
  simp only [encode,label,Equiv.symm_apply_apply]
  rw [sum_eq_single_of_mem g (mem_univ g)]
  · simp
  · intro h _ e
    simp [e]

theorem group_size (p : Placement k N) (g : Fin G) :
    ∑ i, encode (label p) i g = (k g : ℝ) := by
  simpa using group_sum p g (fun _ => 1)

private theorem before {n : ℕ} (j : Fin n) (f : Fin n → ℝ) :
    (∑ i, if i < j then f i else 0) =
      ∑ i : Fin j.val, f (Fin.castLE j.isLt.le i) := by
  rw [← sum_filter]
  refine sum_bij (fun i hi => (⟨i.val,(mem_filter.mp hi).2⟩ : Fin j.val))
    (fun _ _ => mem_univ _) ?_ ?_ ?_
  · intro i _ i' _ he
    exact Fin.ext (congrArg (@Fin.val j.val) he)
  · intro i _
    exact ⟨Fin.castLE j.isLt.le i,mem_filter.mpr ⟨mem_univ _,i.isLt⟩,rfl⟩
  · intro i _
    rfl

private theorem group_pairs (p : Placement k N) (hp : Increasing p) (g : Fin G)
    (h : ℕ → ℝ) :
    (∑ j, ∑ i, (if i < j then h (j.val-i.val) else 0) *
      encode (label p) i g * encode (label p) j g) =
      pairCost h (fun i : Fin (k g) => (p ⟨g,i⟩).val) := by
  simp only [← sum_mul]
  rw [group_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [group_sum]
  have lt (i : Fin (k g)) : p ⟨g,i⟩ < p ⟨g,j⟩ ↔ i < j := (hp g).lt_iff_lt
  simp_rw [lt]
  exact before j (fun i => h ((p ⟨g,j⟩).val - (p ⟨g,i⟩).val))

/-- The rank-based placement cost is the binary polynomial, up to its constant. -/
theorem binary_cost (C : ℝ) (a b c : Fin G → ℝ) (x : Fin N → Fin G) :
    quadratic C a b c (encode x) =
      C + assignmentCost (fun _ => c) (fun d g => a g * d + b g) x := by
  unfold quadratic assignmentCost objective
  rw [sum_add_distrib]
  congr 2
  · have unary := side_row x (fun _ => 0) c
    have size (g : Fin G) := group_size (positions x) g
    simp only [zero_add,sum_const_zero] at unary
    simp only [label_positions] at size ⊢
    simp_rw [size]
    rw [unary]
    exact sum_congr rfl fun _ _ => mul_comm _ _
  · refine sum_congr rfl fun g _ => ?_
    exact group_pairs (positions x) (positions_increasing x) g (fun d => a g*d + b g)

/-- The assignment from disjoint consecutive blocks has the prescribed
column sums and the cubic cost, including the original constant. -/
theorem binary_blocks (C : ℝ) (a b c : Fin G → ℝ) (hk : ∑ g, k g = N) :
    let X := encode (label (blocks hk))
    feasible X ∧ (∀ g, ∑ i, X i g = (k g : ℝ)) ∧
    quadratic C a b c X = C + ∑ g, gridCost (a g) (b g) (c g) (k g) :=
  ⟨feasible_iff.mpr ⟨_,rfl⟩,group_size (blocks hk),
    by rw [binary_cost,attain,grid_formula]⟩

/-- The two attained minima agree for nonnegative distance coefficients.
The intercepts and unary costs can have either sign. -/
theorem binary_minimum [Nonempty (Fin G)] (N : ℕ)
    (C : ℝ) (a b c : Fin G → ℝ) (ha : ∀ g, 0 ≤ a g) :
    ∃ z, IsLeast {y | ∃ l : Fin G → ℕ, ∑ g, l g = N ∧
        ∑ g, gridCost (a g) (b g) (c g) (l g) = y} z ∧
      IsLeast {y | ∃ X : Choices N G, feasible X ∧ quadratic C a b c X = y} (C + z) := by
  let f := assignmentCost (N := N) (fun _ => c) (fun d g => a g*d+b g)
  obtain ⟨x,_,hx⟩ := univ.exists_min_image f univ_nonempty
  obtain ⟨l,hl,hle⟩ := (grid_reduction (N := N) a b c ha (f x)).mp ⟨x,le_rfl⟩
  have lower (k : Fin G → ℕ) (hk : ∑ g, k g = N) :
      f x ≤ ∑ g, gridCost (a g) (b g) (c g) (k g) := by
    exact (hx (label (blocks hk)) (mem_univ _)).trans_eq
      ((attain _ _ hk).trans (grid_formula a b c k))
  refine ⟨f x,⟨⟨l,hl,hle.antisymm (lower l hl)⟩,?_⟩,
    ⟨⟨encode x,feasible_iff.mpr ⟨x,rfl⟩,binary_cost C a b c x⟩,?_⟩⟩
  · rintro _ ⟨k,hk,rfl⟩
    exact lower k hk
  · rintro _ ⟨X,hX,rfl⟩
    obtain ⟨y,rfl⟩ := feasible_iff.mp hX
    rw [binary_cost]
    exact add_le_add_right (hx y (mem_univ _)) _

/-- An optimal allocation cannot improve by moving a single item from a
nonempty group to another group. This proves necessity of the marginal test. -/
theorem threshold_iff {I : Type*} [Fintype I] [Nonempty I]
    {C Δ : I → ℕ → ℝ} (step : ∀ i t, C i (t+1) - C i t = Δ i t)
    (mono : ∀ i, Monotone (Δ i)) (k : I → ℕ) :
    Threshold Δ k ↔ ∀ l : I → ℕ, ∑ i, l i = ∑ i, k i →
      ∑ i, C i (k i) ≤ ∑ i, C i (l i) := by
  classical
  refine ⟨fun h => h.optimal step mono,fun best i j hi => ?_⟩
  by_cases e : i = j
  · subst j
    exact mono i (Nat.sub_le _ _)
  let r := Function.update k i (k i - 1)
  have old : increment r i = k := by
    funext g
    by_cases hg : g = i
    · subst g
      simp [increment,r,Nat.sub_add_cancel hi]
    simp [increment,r,hg]
  have total (g) : ∑ h, increment r g h = (∑ h, r h) + 1 := by
    simp [increment,sum_add_distrib]
  have value (g) : ∑ h, C h (increment r g h) = (∑ h, C h (r h)) + Δ g (r g) := by
    have eq (h) : C h (increment r g h) = C h (r h) + if h = g then Δ g (r g) else 0 := by
      by_cases hg : h = g
      · subst h
        simp [increment,← step]
      simp [increment,hg]
    simp_rw [eq]
    simp [sum_add_distrib]
  have h := best (increment r j) (by rw [total,← total i,old])
  rw [← old,value,value,add_le_add_iff_left] at h
  simpa [r,Ne.symm e] using h

/-- Any sequence of minimizing choices, including ties, solves the original
binary model when translated to consecutive blocks. -/
theorem greedy_binary [Nonempty (Fin G)] (C : ℝ) (a b c : Fin G → ℝ)
    (ha : ∀ g, 0 ≤ a g) (hb : ∀ g, 0 ≤ b g)
    (run : Run (fun g => gridMarginal (a g) (b g) (c g)) N k) :
    let X := encode (label (blocks run.total))
    feasible X ∧ ∀ Y : Choices N G, feasible Y →
      quadratic C a b c X ≤ quadratic C a b c Y := by
  refine ⟨(binary_blocks C a b c run.total).1,fun Y hy => ?_⟩
  obtain ⟨y,rfl⟩ := feasible_iff.mp hy
  rw [binary_cost,binary_cost]
  exact add_le_add_right (greedy_assignment a b c ha hb run y) _

end
end Minlp.OrderedCounts.Grid
