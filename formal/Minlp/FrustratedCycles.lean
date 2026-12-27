module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Frustrated cycles on the unit box

A column is an edge multiset with even degree at every vertex and an odd number
of marked edges. We count every incidence. Rounding coordinates proves the row
on the entire box and justifies coefficient lattice rounding independently of
any side constraints. No binary assumption is made on the point being cut.
-/

noncomputable section
namespace Minlp.Frustrated
open Finset Function

variable {V E : Type*}

def Box (x : V → ℝ) : Prop := ∀ i, 0 ≤ x i ∧ x i ≤ 1

def Binary (x : V → ℝ) : Prop := ∀ i, x i = 0 ∨ x i = 1

theorem Binary.box {x : V → ℝ} (h : Binary x) : Box x := by
  intro i
  rcases h i with hi | hi <;> simp [hi]

section Vertex
variable [DecidableEq V]

def Separate (f : (V → ℝ) → ℝ) : Prop :=
  ∀ x i, f x = (1-x i)*f (update x i 0) + x i*f (update x i 1)

/-- Rounding a subset of coordinates while retaining all previous decisions. -/
private theorem part_vertex (f : (V → ℝ) → ℝ) (hf : Separate f)
    (x : V → ℝ) (hx : Box x) (s : Finset V) :
    ∃ y, Box y ∧ (∀ j ∈ s, y j = 0 ∨ y j = 1) ∧ f y ≤ f x := by
  induction s using Finset.induction_on with
  | empty => exact ⟨x,hx,by simp,le_rfl⟩
  | @insert i s hi ih =>
    obtain ⟨y,hy,hb,hcost⟩ := ih
    have step : ∃ a : ℝ, (a = 0 ∨ a = 1) ∧ f (update y i a) ≤ f y := by
      rcases le_total (f (update y i 0)) (f (update y i 1)) with h | h
      · exact ⟨0,Or.inl rfl,by linarith only [hf y i, mul_le_mul_of_nonneg_left h (hy i).1]⟩
      · exact ⟨1,Or.inr rfl,by linarith only [hf y i,
          mul_le_mul_of_nonneg_left h (sub_nonneg.mpr (hy i).2)]⟩
    obtain ⟨a,ha,hf'⟩ := step
    refine ⟨update y i a,?_,?_,hf'.trans hcost⟩
    · intro j
      by_cases hj : j = i
      · rcases ha with ha | ha <;> simp [hj,ha]
      · rw [update_of_ne hj]
        exact hy j
    · intro j hj
      rcases mem_insert.mp hj with rfl | hj
      · simpa using ha
      · rw [update_of_ne (show j ≠ i from fun he => hi (he ▸ hj))]
        exact hb j hj

theorem vertex [Fintype V] {f : (V → ℝ) → ℝ} (hf : Separate f)
    {x : V → ℝ} (hx : Box x) : ∃ y, Binary y ∧ f y ≤ f x := by
  obtain ⟨y,_,h,g⟩ := part_vertex f hf x hx univ
  exact ⟨y,fun j => h j (mem_univ _),g⟩

/-- A product of distinct coordinates interpolates linearly on every axis. -/
theorem pair_separate {i j : V} (h : i ≠ j) :
    Separate fun x => x i * x j := by
  intro x k
  by_cases hi : i = k
  · subst k
    simp [update_of_ne h.symm]
  by_cases hj : j = k
  · subst k
    simp [update_of_ne h,mul_comm]
  simp only [update_of_ne hi,update_of_ne hj]
  ring

theorem axis_separate (i : V) : Separate fun x => x i := by
  intro x k
  by_cases h : i = k
  · simp [h]
  simp only [update_of_ne h]
  ring

theorem separate_sum [Fintype E] {f : E → (V → ℝ) → ℝ}
    (hf : ∀ e, Separate (f e)) : Separate fun x => ∑ e, f e x := by
  intro x i
  rw [mul_sum,mul_sum,← sum_add_distrib]
  exact sum_congr rfl fun e _ => hf e x i

/-- Rounding is applied to a lower bound proved throughout the box.
Only values *at the vertices* have to belong to the lattice. -/
theorem lattice [Fintype V] {f : (V → ℝ) → ℝ} {k g B : ℝ} (hg : 0 < g)
    (hf : Separate f) (grid : ∀ y, Binary y → ∃ z : ℤ, f y = k+g*z)
    (lower : ∀ y, Box y → B ≤ f y) {x : V → ℝ} (hx : Box x) :
    k + g * (⌈(B-k)/g⌉ : ℤ) ≤ f x := by
  obtain ⟨y,hy,h⟩ := vertex hf hx
  obtain ⟨z,hz⟩ := grid y hy
  have he : ⌈(B-k)/g⌉ ≤ z := Int.ceil_le.mpr ((div_le_iff₀ hg).mpr (by
    linarith only [lower y hy.box,hz]))
  apply le_trans _ h
  rw [hz]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (Int.cast_le.mpr he) hg.le)

end Vertex

def mark (b : Bool) : ℝ := if b then -1 else 1

def atom (b : Bool) (t : ℝ) := if b then 1-t else t

def dist (x y p : ℝ) := x + y - 2*p

def Mc (x y p : ℝ) : Prop := 0 ≤ p ∧ x+y-1 ≤ p ∧ p ≤ x ∧ p ≤ y

theorem product_mc {x y : ℝ} (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1) :
    Mc x y (x*y) := by
  refine ⟨mul_nonneg hx.1 hy.1,?_,?_,?_⟩
  · linarith only [mul_nonneg (sub_nonneg.mpr hx.2) (sub_nonneg.mpr hy.2)]
  · simpa using mul_le_mul_of_nonneg_left hy.2 hx.1
  · simpa using mul_le_mul_of_nonneg_right hx.2 hy.1

theorem mc_atom {x y p : ℝ} (h : Mc x y p) (b : Bool) : 0 ≤ atom b (dist x y p) := by
  obtain ⟨a,c,d,e⟩ := h
  cases b <;> simp only [atom,dist,Bool.false_eq_true,ite_false,ite_true] <;> linarith

section Column
variable [Fintype E] [Fintype V] [DecidableEq V]
variable (u v : E → V) (m : E → ℕ) (b : E → Bool)

def degree (i : V) := ∑ e, ((if u e = i then m e else 0) + (if v e = i then m e else 0))

def Eulerian := ∀ i, Even (degree u v m i)

def OddMask := Odd (∑ e, if b e then m e else 0)

def row (t : E → ℝ) : ℝ := ∑ e, (m e : ℝ)*atom (b e) (t e)

theorem odd_prod (h : OddMask m b) : ∏ e, mark (b e) ^ m e = -1 := by
  calc
    _ = ∏ e, (-1 : ℝ) ^ (if b e then m e else 0) :=
      prod_congr rfl fun e _ => by cases he : b e <;> simp [mark]
    _ = -1 := by rw [prod_pow_eq_pow_sum]; exact h.neg_one_pow

theorem pair_prod (z : V → ℝ) :
    ∏ e, (z (u e)*z (v e)) ^ m e = ∏ i, z i ^ degree u v m i := by
  unfold degree
  simp_rw [← prod_pow_eq_pow_sum]
  rw [prod_comm]
  apply prod_congr rfl
  intro e _
  simp only [pow_add,prod_mul_distrib,mul_pow]
  simp [prod_ite_eq]

theorem even_prod (h : Eulerian u v m) (z : V → ℝ) (hz : ∀ i, z i = -1 ∨ z i = 1) :
    ∏ e, (z (u e)*z (v e)) ^ m e = 1 := by
  rw [pair_prod]
  apply prod_eq_one
  intro i _
  rcases hz i with hi | hi
  · rw [hi]
    exact (h i).neg_one_pow
  · simp [hi]

private theorem binary_row (h : Eulerian u v m) (ho : OddMask m b)
    {x : V → ℝ} (hx : Binary x) :
    1 ≤ row m b (fun e => dist (x (u e)) (x (v e)) (x (u e)*x (v e))) := by
  let z : V → ℝ := fun i => 1-2*x i
  have hz (i) : z i = -1 ∨ z i = 1 := by
    rcases hx i with hi | hi <;> norm_num [z,hi]
  have ex : ∃ e, mark (b e) ^ m e ≠ (z (u e)*z (v e)) ^ m e := by
    by_contra! hn
    have eq := prod_congr (s₁ := univ) rfl (fun e _ => hn e)
    rw [odd_prod m b ho,even_prod u v m h z hz] at eq
    norm_num at eq
  obtain ⟨e,he⟩ := ex
  have pos : 1 ≤ (m e : ℝ) := by
    have hm : m e ≠ 0 := fun h0 => he (by simp [h0])
    exact_mod_cast Nat.one_le_iff_ne_zero.mpr hm
  have h1 : mark (b e) ≠ z (u e)*z (v e) := fun h0 => he (by rw [h0])
  have ha : atom (b e) (dist (x (u e)) (x (v e)) (x (u e)*x (v e))) = 1 := by
    rcases hx (u e) with hu|hu <;> rcases hx (v e) with hv|hv <;> cases hb : b e <;>
      norm_num [mark,hb,z,hu,hv] at h1 <;> norm_num [atom,dist,hu,hv]
  unfold row
  refine le_trans ?_ (single_le_sum (fun a _ => mul_nonneg (Nat.cast_nonneg _)
    (mc_atom (product_mc (hx.box (u a)) (hx.box (v a))) (b a))) (mem_univ e))
  rwa [ha,mul_one]

/-- The odd-mask row for *any* even-degree multiset, including simple cycles.
Each occurrence is evaluated using its own pair of distinct coordinates. -/
theorem cycles (distinct : ∀ e, u e ≠ v e) (h : Eulerian u v m) (ho : OddMask m b)
    {x : V → ℝ} (hx : Box x) :
    1 ≤ row m b (fun e => dist (x (u e)) (x (v e)) (x (u e)*x (v e))) := by
  let f (e : E) (y : V → ℝ) :=
    (m e : ℝ)*atom (b e) (dist (y (u e)) (y (v e)) (y (u e)*y (v e)))
  have hf (e) : Separate (f e) := by
    intro y i
    have hu := axis_separate (u e) y i
    have hv := axis_separate (v e) y i
    have hp := pair_separate (distinct e) y i
    have hd : dist (y (u e)) (y (v e)) (y (u e)*y (v e)) =
        (1-y i)*dist (update y i 0 (u e)) (update y i 0 (v e))
          (update y i 0 (u e)*update y i 0 (v e)) +
        y i*dist (update y i 1 (u e)) (update y i 1 (v e))
          (update y i 1 (u e)*update y i 1 (v e)) := by
      unfold dist
      linarith only [hu,hv,hp]
    unfold f
    rw [hd]
    cases b e <;> simp only [atom,Bool.false_eq_true,ite_false,ite_true] <;> ring
  obtain ⟨y,hy,hle⟩ := vertex (separate_sum hf) hx
  exact (binary_row u v m b h ho hy).trans hle

end Column
end Minlp.Frustrated
