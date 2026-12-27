module

public import Minlp.Reflection
public import Mathlib.LinearAlgebra.LinearIndependent.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset

@[expose] public section

/-!
# Detecting all reflections of a Boolean polynomial

The full-group criterion of `report/topics/reflection-rescue/method.tex`. A degree
bound d gives integer Walsh coefficients for the scaled objective 2^d f. We use
Dedekind's independence theorem over the integers to detect the translations
preserving this objective, including cancellations between different monomials.
-/

namespace Minlp.Reflection
open Finset Multiplicative

variable {ι : Type*}

def sign (x : ZMod 2) : ℤ := if x = 0 then 1 else -1

theorem sign_add : ∀ a b, sign (a+b) = sign a * sign b := by decide

/-- A row of the Walsh matrix, indexed by its coordinate support. -/
def walsh (S : Finset ι) : Multiplicative (ι → ZMod 2) →* ℤ where
  toFun x := ∏ i ∈ S, sign (x.toAdd i)
  map_one' := by simp [sign]
  map_mul' x y := by simp [sign_add, prod_mul_distrib]

theorem walsh_eq_one (S : Finset ι) (g : ι → ZMod 2) :
    walsh S (ofAdd g) = 1 ↔ ∑ i ∈ S, g i = 0 := by
  have h : ∏ i ∈ S, sign (g i) = sign (∑ i ∈ S, g i) := by
    classical
    induction S using Finset.induction_on with
    | empty => simp [sign]
    | @insert i s hi ih => rw [prod_insert hi, sum_insert hi, ih, sign_add]
  change (∏ i ∈ S, sign (g i)) = 1 ↔ _
  rw [h]
  simp [sign]

theorem walsh_injective : Function.Injective (walsh (ι := ι)) := by
  classical
  intro S T h
  ext i
  let x : ι → ZMod 2 := fun j => if j = i then 1 else 0
  have hx : (∑ j ∈ S, x j = 0) ↔ (∑ j ∈ T, x j = 0) := by
    rw [← walsh_eq_one, ← walsh_eq_one, h]
  apply not_iff_not.mp
  simpa [x] using hx

variable [LinearOrder ι]

/-- A term contributes only to subsets of its support. -/
def coefficient (d : ℕ) (c : Finset ι →₀ ℤ) (S : Finset ι) : ℤ :=
  ∑ M ∈ c.support, if S ⊆ M then (-1)^S.card * (c M * 2^(d-M.card)) else 0

private theorem expand_monomial (M : Finset ι) (x : ι → ZMod 2) :
    (∑ S ∈ M.powerset, (-1 : ℤ)^S.card * walsh S (ofAdd x)) =
      if ∀ i ∈ M, x i ≠ 0 then (2 : ℤ)^M.card else 0 := by
  have h := prod_sub (fun _ : ι => (1 : ℤ)) (fun i => sign (x i)) M
  simp only [prod_const_one, mul_one] at h
  change (∑ S ∈ M.powerset, (-1 : ℤ)^S.card * ∏ i ∈ S, sign (x i)) = _
  rw [← h]
  split
  · next hx =>
    rw [← prod_const]
    exact prod_congr rfl fun i hi => by simp [sign, hx i hi]
  · next hx =>
    push Not at hx
    obtain ⟨i, hi, hz⟩ := hx
    exact prod_eq_zero hi (by simp [hz, sign])

variable [Fintype ι] (d : ℕ) (c : Finset ι →₀ ℤ)

theorem expansion (deg : ∀ M ∈ c.support, M.card ≤ d) (x : ι → ZMod 2) :
    (∑ S, coefficient d c S * walsh S (ofAdd x)) = 2^d * value c x := by
  simp only [coefficient, sum_mul, value, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun M hM => ?_
  rw [← sum_subset (subset_univ M.powerset) (by
    intro S _ hs
    simp [show ¬ S ⊆ M from mt mem_powerset.mpr hs])]
  calc
    _ = (c M * 2^(d-M.card)) * ∑ S ∈ M.powerset, (-1 : ℤ)^S.card * walsh S (ofAdd x) := by
      rw [mul_sum]
      refine sum_congr rfl fun S hS => ?_
      rw [ite_eq_left (mem_powerset.mp hS)]
      ac_rfl
    _ = _ := by
      rw [expand_monomial]
      split
      · rw [mul_assoc, ← pow_add, Nat.sub_add_cancel (deg M hM), mul_comm]
      · simp

/-- For degree at most four take d = 4. Each surviving coefficient gives
one homogeneous linear equation over the two-element field. -/
theorem full_group (deg : ∀ M ∈ c.support, M.card ≤ d) (g : ι → ZMod 2) :
    g ∈ reflections c ↔ ∀ S, coefficient d c S ≠ 0 → ∑ i ∈ S, g i = 0 := by
  let A := Multiplicative (ι → ZMod 2)
  let v : Finset ι → A → ℤ := fun S => walsh S
  have li : LinearIndependent ℤ v :=
    (linearIndependent_monoidHom A ℤ).comp walsh walsh_injective
  let b := fun S => coefficient d c S * walsh S (ofAdd g)
  have translated (x : ι → ZMod 2) :
      (∑ S, b S * walsh S (ofAdd x)) = 2^d * value c (x+g) := by
    rw [← expansion d c deg]
    refine sum_congr rfl fun S _ => ?_
    rw [ofAdd_add, map_mul]
    unfold b
    ac_rfl
  constructor
  · intro hg
    change ∀ x, value c (x+g) = value c x at hg
    have eq : ∑ S, b S • v S = ∑ S, coefficient d c S • v S := by
      funext x
      simp only [sum_apply, Pi.smul_apply, smul_eq_mul]
      exact (translated x.toAdd).trans (by rw [hg, ← expansion d c deg]; rfl)
    intro S hn
    have he := Fintype.linearIndependent_iffₛ.mp li _ _ eq S
    exact (walsh_eq_one S g).mp (mul_left_cancel₀ hn (he.trans (mul_one _).symm))
  · intro h x
    apply mul_left_cancel₀ (show (2:ℤ)^d ≠ 0 by simp)
    rw [← translated, ← expansion d c deg]
    refine sum_congr rfl fun S _ => ?_
    by_cases hn : coefficient d c S = 0
    · simp [b, hn]
    · simp [b, (walsh_eq_one S g).mpr (h S hn)]

end Minlp.Reflection
