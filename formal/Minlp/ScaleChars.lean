module

public import Minlp.ScaleDefs
public import Mathlib.LinearAlgebra.LinearIndependent.Basic

@[expose] public section

/-!
# Rational characters on the positive orthant

Normalize each coordinate by one distinguished coordinate. The resulting
quadratic is a sum of rational monomial squares only if the original one
is, since multiplication by a coordinate translates every exponent.
-/

noncomputable section
namespace Minlp.Scale

abbrev Orthant (D : Type) := {y : D → ℝ // ∀ i, 0 < y i}

variable {D : Type} [Fintype D]

def character (e : D → ℚ) (y : Orthant D) : ℝ := Mono e y.val

theorem character_add (e f : D → ℚ) :
    character (e+f) = character e * character f := by
  funext y
  simp only [character, Mono, Pi.add_apply, Rat.cast_add, Pi.mul_apply, ← Finset.prod_mul_distrib]
  exact Finset.prod_congr rfl fun i _ => Real.rpow_add (y.property i) _ _

theorem character_zero : character (0 : D → ℚ) = 1 := by
  ext y
  simp [character, Mono]

private def positive (D : Type) : Submonoid (D → ℝ) where
  carrier := {y | ∀ i, 0 < y i}
  one_mem' _ := zero_lt_one
  mul_mem' hf hg i := mul_pos (hf i) (hg i)

private def charHom (e : D → ℚ) : positive D →* ℝ where
  toFun y := character e y
  map_one' := by
    change (∏ i, (1 : ℝ) ^ (e i : ℝ)) = 1
    simp
  map_mul' y z := by
    change (∏ i, (y.val i * z.val i) ^ (e i : ℝ)) = _ * _
    rw [show character e y = ∏ i, y.val i ^ (e i : ℝ) from rfl,
        show character e z = ∏ i, z.val i ^ (e i : ℝ) from rfl, ← Finset.prod_mul_distrib]
    exact Finset.prod_congr rfl fun i _ => Real.mul_rpow (y.property i).le (z.property i).le

private theorem injective_charHom : Function.Injective (charHom (D := D)) := by
  classical
  intro a b he
  funext i
  let x : positive D := ⟨fun j => if j = i then 2 else 1,
    show ∀ j, 0 < (if j = i then (2 : ℝ) else 1) by intro j; split <;> norm_num⟩
  have eval (e : D → ℚ) : charHom e x = 2 ^ (e i : ℝ) := by
    change (∏ j, x.val j ^ (e j : ℝ)) = _
    rw [Finset.prod_eq_single i]
    · simp [x]
    · intro j _ hj
      simp [x,hj]
    · simp
  have h := (eval a).symm.trans ((DFunLike.congr_fun he x).trans (eval b))
  rw [Real.rpow_right_inj (by norm_num) (by norm_num)] at h
  exact Rat.cast_injective h

theorem linearIndependent_character : LinearIndependent ℝ (@character D _) :=
  (linearIndependent_monoidHom (positive D) ℝ).comp charHom injective_charHom

theorem character_independent {I : Type} [Fintype I] {e : I → D → ℚ}
    (he : Function.Injective e) (c : I → ℝ)
    (hc : ∀ x, ∑ i, c i * character (e i) x = 0) : c = 0 := by
  have hi := linearIndependent_character.comp e he
  funext i
  apply Fintype.linearIndependent_iff.mp hi c _ i
  funext x
  simpa only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, Function.comp_apply]
    using hc x

variable [DecidableEq D]

theorem character_single (i : D) (y : Orthant D) :
    character (Pi.single i 1) y = y.val i := by
  unfold character Mono
  rw [Finset.prod_eq_single i]
  · simp
  · intro j _ hj
    simp [Pi.single_eq_of_ne hj]
  · simp

theorem character_diff (b i : D) (y : Orthant D) :
    character (diff b i) y = y.val i / y.val b := by
  rw [eq_div_iff (y.property b).ne', ← character_single b y, ← Pi.mul_apply,
    ← character_add, diff, sub_add_cancel, character_single]

theorem normalized_forbidden {A : D → D → ℝ} (hA : Forbidden A) (b : D)
    {I J : Type} [Fintype I] [Fintype J] (e : I → D → ℚ) (c : J → I → ℝ)
    (he : ∀ y : Orthant D, ∑ j, (∑ i, c j i * character (e i) y)^2 =
      ∑ i, ∑ j, A i j * character (diff b i + diff b j) y) : False := by
  apply hA (J := fun _ : J => I) c (fun _ i => e i + Pi.single b 1)
  intro x hx
  let y : Orthant D := ⟨x,hx⟩
  change (∑ j, (∑ i, c j i * character (e i + Pi.single b 1) y)^2) = form A y.val
  simp only [character_add, Pi.mul_apply, character_single, ← mul_assoc, ← Finset.sum_mul,
    mul_pow, he y]
  unfold form
  simp only [character_diff, Finset.sum_mul]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
    field_simp [(y.property b).ne']

end Minlp.Scale
