module

public import Minlp.LeafDefs
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Evaluation and coordinate changes for a star quadratic

The moment pairing recovers the quadratic on every atom. Changing one
leaf gives an exact expansion with no remainder beyond the square term.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Finset

theorem val_atom (p : Data m) (t : ℝ) (y : X m) : pair p (atom t y) = val p t y := by
  simp [pair, val, atom, c, b, a, l, k, d, mul_assoc]

theorem pair_smul (s : ℝ) (p z : Data m) : pair (s • p) z = s * pair p z := by
  simp [pair, c, b, a, l, k, d, smul_eq_mul, mul_add, mul_sum, mul_assoc]

theorem pair_sub (p q z : Data m) : pair (p-q) z = pair p z - pair q z := by
  simp [pair, c, b, a, l, k, d, sub_mul, sum_add_distrib, sum_sub_distrib]
  ring

theorem val_smul (s : ℝ) (p : Data m) (t : ℝ) (y : X m) : val (s • p) t y = s * val p t y := by
  rw [← val_atom, pair_smul, val_atom]

theorem val_sub (p q : Data m) (t : ℝ) (y : X m) : val (p-q) t y = val p t y - val q t y := by
  rw [← val_atom, pair_sub, val_atom, val_atom]

theorem continuous_val (p : Data m) : Continuous fun w : ℝ × X m => val p w.1 w.2 := by
  unfold val
  fun_prop

theorem continuous_dt (p : Data m) : Continuous fun w : ℝ × X m => dt p w.1 w.2 := by
  unfold dt
  fun_prop

theorem continuous_pair (z : Data m) : Continuous fun p => pair p z := by
  unfold pair c b a l k d
  fun_prop

theorem continuous_eval (t : ℝ) (y : X m) : Continuous fun p => val p t y := by
  simpa only [val_atom] using continuous_pair (atom t y)

theorem compact_cube : IsCompact (cube (m := m)) := isCompact_Icc.prod isCompact_Icc

theorem continuous_atom : Continuous fun w : ℝ × X m => atom w.1 w.2 := by
  unfold atom
  fun_prop

theorem leaf_update (p : Data m) (t : ℝ) (y : X m) (i : Fin m) (s : ℝ) :
    val p t (Function.update y i s) = val p t y + grad p t y i * (s-y i) + d p i*(s-y i)^2 := by
  let f (u : X m) (j : Fin m) := l p j*u j + k p j*t*u j + d p j*u j^2
  have eq : ∑ j ∈ univ.erase i, f (Function.update y i s) j = ∑ j ∈ univ.erase i, f y j := by
    apply sum_congr rfl
    intro j hj
    simp only [f, Function.update_of_ne (mem_erase.mp hj).1]
  change _ + ∑ j, f (Function.update y i s) j =
    (_ + ∑ j, f y j) + _ + _
  rw [← sum_erase_add _ _ (mem_univ i), eq, ← sum_erase_add _ (f y) (mem_univ i)]
  simp only [grad, f, Function.update_self]
  ring

end Minlp.Leaf
