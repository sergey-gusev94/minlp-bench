module

public import Minlp.ResourceBand
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Nat.Choose.Cast
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Uniform-clique assignment

In `report/topics/assignment-flow/method.tex` each selected item in a
group pays its own unary cost. An unordered pair of selected items in that
group incurs the same nonnegative charge. Group prices certify global
optimality without a flow optimality assumption.
-/

noncomputable section
namespace Minlp.AssignmentFlow
open Finset
open scoped Classical

structure Model (I G : Type*) where
  allowed : I → Finset G
  unary : I → G → ℚ
  pair : G → ℚ
  constant : ℚ
  options : ∀ i, (allowed i).Nonempty
  nonneg : ∀ g, 0 ≤ pair g

namespace Model

variable {I G : Type*} (M : Model I G)

def valid (x : I → G) : Prop := ∀ i, x i ∈ M.allowed i

variable [Fintype I] [Fintype G]

def cap (g : G) : ℕ := #{i | g ∈ M.allowed i}

def count (x : I → G) (g : G) : ℕ := #{i | x i = g}

omit [Fintype G] in
theorem capacity {x : I → G} (hx : M.valid x) (g : G) : count x g ≤ M.cap g := by
  refine card_le_card fun i hi => ?_
  have e := (mem_filter.mp hi).2
  exact mem_filter.mpr ⟨mem_univ _, e ▸ hx i⟩

def H (g : G) (k : ℕ) : ℚ := M.pair g * k * ((k : ℚ)-1) / 2

omit [Fintype I] [Fintype G] in
theorem uniform (g : G) (S : Finset I) :
    (∑ _ ∈ S.powersetCard 2, M.pair g) = M.H g S.card := by
  rw [sum_const, nsmul_eq_mul, card_powersetCard, Nat.cast_choose_two, H]
  ring

omit [Fintype I] [Fintype G] in
theorem marginal (g : G) (k : ℕ) :
    (∑ j ∈ range k, M.pair g * j) = M.H g k := by
  induction k with
  | zero => simp [H]
  | succ k ih =>
    rw [sum_range_succ, ih]
    simp only [H, Nat.cast_add, Nat.cast_one]
    ring

def value (x : I → G) := M.constant + (∑ i, M.unary i (x i)) + ∑ g, M.H g (count x g)

theorem minimizer : ∃ x, M.valid x ∧ ∀ y, M.valid y → M.value x ≤ M.value y := by
  choose x hx using M.options
  have hne : (univ.filter M.valid).Nonempty := ⟨x, mem_filter.mpr ⟨mem_univ _, hx⟩⟩
  obtain ⟨y, hy, h⟩ := exists_min_image _ M.value hne
  exact ⟨y, (mem_filter.mp hy).2, fun z hz => h z (mem_filter.mpr ⟨mem_univ _, hz⟩)⟩

/-- All groups can be priced independently. -/
def alpha (p : G → ℚ) (i : I) :=
  (M.allowed i).inf' (M.options i) (fun g => M.unary i g + p g)

def beta (p : G → ℚ) (g : G) :=
  (range (M.cap g + 1)).inf' ⟨0, mem_range.mpr (Nat.succ_pos _)⟩ (fun k => M.H g k - p g * k)

def bound (p : G → ℚ) :=
  M.constant + (∑ i, M.alpha p i) + ∑ g, M.beta p g

theorem price_sum (x : I → G) (p : G → ℚ) :
    ∑ i, p (x i) = ∑ g, p g * (count x g : ℚ) := by
  rw [← sum_fiberwise univ x (fun i => p (x i))]
  refine sum_congr rfl fun g _ => ?_
  rw [sum_congr (g := fun _ => p g) rfl
    (fun i hi => congrArg p (mem_filter.mp hi).2), sum_const, nsmul_eq_mul, mul_comm]
  rfl

theorem split (x : I → G) (p : G → ℚ) :
    M.value x = M.constant + (∑ i, (M.unary i (x i) + p (x i))) +
      ∑ g, (M.H g (count x g) - p g * count x g) := by
  rw [value, sum_add_distrib, sum_sub_distrib, price_sum]
  ring

theorem lower_bound {x : I → G} (hx : M.valid x) (p : G → ℚ) : M.bound p ≤ M.value x := by
  rw [M.split x p]
  refine add_le_add (add_le_add le_rfl (sum_le_sum fun i _ => ?_)) (sum_le_sum fun g _ => ?_)
  · exact inf'_le _ (hx i)
  · exact inf'_le _ (mem_range.mpr (Nat.lt_succ_of_le (M.capacity hx g)))

structure Certificate (x : I → G) (p : G → ℚ) : Prop where
  unary : ∀ i g, g ∈ M.allowed i → M.unary i (x i) + p (x i) ≤ M.unary i g + p g
  down : ∀ g, 0 < count x g → M.pair g * (count x g - 1 : ℚ) ≤ p g
  up : ∀ g, count x g < M.cap g → p g ≤ M.pair g * count x g

omit [Fintype G] in
/-- Adjacent comparisons suffice by monotonicity of the marginal charges.
This also handles empty and full groups. -/
theorem group_min {x : I → G} {p : G → ℚ} (cert : M.Certificate x p) (g : G)
    (j : ℕ) (hj : j ≤ M.cap g) :
    M.H g (count x g) - p g * count x g ≤ M.H g j - p g * j := by
  rcases lt_trichotomy j (count x g) with h | h | h
  · have h' : (j : ℚ) + 1 ≤ count x g := by exact_mod_cast h
    have m := cert.down g (Nat.zero_lt_of_lt h)
    have u := mul_nonneg (sub_nonneg.mpr m)
      (sub_nonneg.mpr (show (j : ℚ) ≤ count x g by linarith))
    have v := mul_nonneg (M.nonneg g)
      (mul_nonneg (sub_nonneg.mpr (show (j : ℚ) ≤ count x g by linarith)) (sub_nonneg.mpr h'))
    unfold H
    linarith
  · rw [h]
  · have h' : (count x g : ℚ) + 1 ≤ j := by exact_mod_cast h
    have m := cert.up g (h.trans_le hj)
    have u := mul_nonneg (sub_nonneg.mpr m)
      (sub_nonneg.mpr (show (count x g : ℚ) ≤ j by linarith))
    have v := mul_nonneg (M.nonneg g)
      (mul_nonneg (sub_nonneg.mpr (show (count x g : ℚ) ≤ j by linarith)) (sub_nonneg.mpr h'))
    unfold H
    linarith

theorem certificate {x : I → G} (hx : M.valid x) {p : G → ℚ} (cert : M.Certificate x p) :
    M.value x = M.bound p ∧ ∀ y, M.valid y → M.value x ≤ M.value y := by
  have eq : M.value x = M.bound p := by
    refine le_antisymm ?_ (M.lower_bound hx p)
    rw [M.split x p]
    apply add_le_add (add_le_add le_rfl (sum_le_sum fun i _ => ?_)) (sum_le_sum fun g _ => ?_)
    · exact le_inf' _ _ (cert.unary i)
    · exact le_inf' _ _ fun j hj => M.group_min cert g j (Nat.le_of_lt_succ (mem_range.mp hj))
  exact ⟨eq, fun y hy => eq.le.trans (M.lower_bound hy p)⟩

end Model
end Minlp.AssignmentFlow
