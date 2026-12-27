module

public import Minlp.PathCuts
public import Mathlib.Algebra.Order.Star.Real

@[expose] public section

/-!
# The fan matrix and the binary path

The fan form is copositive by `PathCuts.copositive`. Its adjacent zeros
exclude a decomposition into a positive semidefinite and an entrywise
nonnegative matrix. For binary paths, the McCormick inequalities suffice
to combine the three edge laws into one joint law. The construction also
works when an internal vertex has a deterministic value.
-/

noncomputable section
namespace Minlp.PathCuts

open Matrix Finset

def fanSymmetric : Moments :=
  !![1,-1,1,0,0; -1,1,-1,1,0; 1,-1,1,-1,1; 0,1,-1,1,-1; 0,0,1,-1,1]

theorem fan_matrix (x : Fin 5 → ℝ) :
    x ⬝ᵥ (fanSymmetric *ᵥ x) = fan (x 0) (x 1) (x 2) (x 3) (x 4) := by
  simp [dotProduct,mulVec,Fin.sum_univ_succ,fanSymmetric,fan]
  ring

/-- On a consecutive pair, the sum of the two unit vectors must
annihilate the semidefinite part. Three such pairs force the first and
last variables to have a strictly positive cross coefficient. -/
theorem not_spn :
    ¬ ∃ P N : Moments, P.PosSemidef ∧ (∀ i j, 0 ≤ N i j) ∧ fanSymmetric = P + N := by
  rintro ⟨P,N,hp,hn,e⟩
  have le (i j) : P i j ≤ fanSymmetric i j := by
    rw [e,Matrix.add_apply]
    exact le_add_of_nonneg_right (hn i j)
  have adj (i j : Fin 5)
      (zero : fanSymmetric i i + fanSymmetric i j + (fanSymmetric j i + fanSymmetric j j) = 0) :
      P 0 i + P 0 j = 0 := by
    let v : Fin 5 → ℝ := Pi.single i 1 + Pi.single j 1
    have hz : P *ᵥ v = 0 := by
      apply hp.dotProduct_mulVec_zero_iff.mp
      refine le_antisymm ?_ (hp.dotProduct_mulVec_nonneg _)
      simp only [v,star_trivial,mulVec_add,mulVec_single_one,add_dotProduct,
        single_dotProduct,one_mul,Pi.add_apply,col_apply]
      exact (add_le_add (add_le_add (le i i) (le i j))
        (add_le_add (le j i) (le j j))).trans_eq zero
    simpa only [v,mulVec_add,mulVec_single_one,Pi.add_apply,col_apply,Pi.zero_apply]
      using congrFun hz 0
  have a := adj 1 2 (by norm_num [fanSymmetric])
  have b := adj 2 3 (by norm_num [fanSymmetric])
  have c := adj 3 4 (by norm_num [fanSymmetric])
  have h₁ : P 0 1 ≤ -1 := le 0 1
  have h₄ : P 0 4 ≤ 0 := le 0 4
  linarith

/-- Probabilities of the binary pair with means x and y and product p. -/
def edgeMass (x y p : ℝ) (i j : Bool) : ℝ :=
  if i then (if j then p else x-p) else (if j then y-p else 1-x-y+p)

theorem edge_nonneg {x y p : ℝ} :
    (∀ i j, 0 ≤ edgeMass x y p i j) ↔
      0 ≤ p ∧ p ≤ x ∧ p ≤ y ∧ x+y ≤ 1+p := by
  constructor
  · intro h
    have a := h true true
    have b := h true false
    have c := h false true
    have d := h false false
    simp [edgeMass] at a b c d
    exact ⟨a,b,c,by linarith⟩
  rintro ⟨a,b,c,d⟩ i j
  cases i <;> cases j <;> simp [edgeMass] <;> linarith

private theorem conditional (f : Bool → ℝ) (hf : ∀ i, 0 ≤ f i) :
    ∃ p : Bool → ℝ, (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧
      ∀ i, p i * (∑ j, f j) = f i := by
  by_cases h : ∑ j, f j = 0
  · refine ⟨fun i => if i then 1 else 0, fun i => by cases i <;> simp,
      by simp, fun i => ?_⟩
    rw [h,mul_zero]
    exact (hf i).antisymm ((single_le_sum (fun k _ => hf k) (mem_univ i)).trans_eq h)
  exact ⟨fun i => f i / ∑ j, f j,fun i => div_nonneg (hf i) (sum_nonneg fun j _ => hf j),
    by simp only [div_eq_mul_inv,← sum_mul,mul_inv_cancel₀ h],fun i => div_mul_cancel₀ _ h⟩

/-- The middle edge is sampled first. Given its two ends, the outer
vertices are conditionally independent. All three original laws are recovered. -/
theorem binary_path {a b c d p q r : ℝ}
    (h₁ : ∀ i j, 0 ≤ edgeMass a b p i j) (h₂ : ∀ j k, 0 ≤ edgeMass b c q j k)
    (h₃ : ∀ k l, 0 ≤ edgeMass c d r k l) :
    ∃ w : Bool → Bool → Bool → Bool → ℝ, (∀ i j k l, 0 ≤ w i j k l) ∧
      (∑ i, ∑ j, ∑ k, ∑ l, w i j k l) = 1 ∧
      (∀ i j, (∑ k, ∑ l, w i j k l) = edgeMass a b p i j) ∧
      (∀ j k, (∑ i, ∑ l, w i j k l) = edgeMass b c q j k) ∧
      (∀ k l, (∑ i, ∑ j, w i j k l) = edgeMass c d r k l) := by
  choose L hL sL mL using fun j => conditional (fun i => edgeMass a b p i j) (fun i => h₁ i j)
  choose R hR sR mR using fun k => conditional (edgeMass c d r k) (h₃ k)
  let w (i j k l) := L j i * edgeMass b c q j k * R k l
  have left (i j) : (∑ k, ∑ l, w i j k l) = edgeMass a b p i j := by
    have e : (∑ k, edgeMass b c q j k) = ∑ x, edgeMass a b p x j := by
      cases j <;> simp [edgeMass]
      ring
    simp only [w,← mul_sum,sR,mul_one,e]
    exact mL j i
  refine ⟨w,fun i j k l => mul_nonneg (mul_nonneg (hL j i) (h₂ j k)) (hR k l),?_,
    left,fun j k => ?_,fun k l => ?_⟩
  · simp only [left]
    simp [edgeMass]
  · simp only [w,← mul_sum,sR,mul_one,← sum_mul,sL,one_mul]
  rw [sum_comm]
  have e : (∑ j, edgeMass b c q j k) = ∑ x, edgeMass c d r k x := by
    cases k <;> simp [edgeMass]
    ring
  simp only [w,← sum_mul,sL,one_mul,e]
  rw [mul_comm]
  exact mR k l

/-- The expectation uses just the two means and the edge product. On a
binary path with square coordinates equal to the means, every linear
row in the retained coordinates is a sum of such edge functions. -/
theorem edge_expectation (x y p C L R S : ℝ) :
    (∑ i, ∑ j, edgeMass x y p i j *
      (C + L * (if i then 1 else 0) + R * (if j then 1 else 0) +
        S * (if i then 1 else 0) * (if j then 1 else 0))) = C + L*x + R*y + S*p := by
  simp [edgeMass]
  ring

/-- Every valid sum of edge functions stays nonnegative under the three
edge laws, even when an internal marginal has a zero probability. -/
theorem binary_support {a b c d p q r : ℝ}
    (h₁ : ∀ i j, 0 ≤ edgeMass a b p i j) (h₂ : ∀ j k, 0 ≤ edgeMass b c q j k)
    (h₃ : ∀ k l, 0 ≤ edgeMass c d r k l) (f g h : Bool → Bool → ℝ)
    (valid : ∀ i j k l, 0 ≤ f i j + g j k + h k l) :
    0 ≤ (∑ i, ∑ j, edgeMass a b p i j * f i j) +
      (∑ j, ∑ k, edgeMass b c q j k * g j k) + (∑ k, ∑ l, edgeMass c d r k l * h k l) := by
  obtain ⟨w,hw,_,left,mid,right⟩ := binary_path h₁ h₂ h₃
  have pos : 0 ≤ ∑ i, ∑ j, ∑ k, ∑ l, w i j k l * (f i j + g j k + h k l) :=
    sum_nonneg fun i _ => sum_nonneg fun j _ => sum_nonneg fun k _ => sum_nonneg fun l _ =>
      mul_nonneg (hw i j k l) (valid i j k l)
  refine pos.trans_eq ?_
  simp only [mul_add,sum_add_distrib]
  have middle :
      (∑ i, ∑ j, ∑ k, ∑ l, w i j k l * g j k) = ∑ j, ∑ k, edgeMass b c q j k * g j k := by
    rw [sum_comm]
    refine sum_congr rfl fun j _ => ?_
    rw [sum_comm]
    simp only [← sum_mul,mid]
  have last :
      (∑ i, ∑ j, ∑ k, ∑ l, w i j k l * h k l) = ∑ k, ∑ l, edgeMass c d r k l * h k l := by
    rw [← Fintype.sum_prod_type' (f := fun i j => ∑ k, ∑ l, w i j k l * h k l)]
    rw [sum_comm]
    refine sum_congr rfl fun k _ => ?_
    rw [sum_comm]
    simp only [Fintype.sum_prod_type,← sum_mul,right]
  rw [last,middle]
  simp only [← sum_mul,left]

end Minlp.PathCuts
