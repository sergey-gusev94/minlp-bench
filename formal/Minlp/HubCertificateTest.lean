module

public import Minlp.HubReach

@[expose] public section

/-!
# Checking the two-hub submodularity test over the rationals

The sign test skips coordinates of zero width. The model retains their
indicators, so the solve still includes their charges.
-/

namespace Minlp.TwoHub.Data

open Sum Finset
variable {ι : Type*} (D : Data ι)

/-- The determinant times an entry of the Schur complement. -/
def schur (i j : ι) : ℚ :=
  let a := D.Q (inl false) (inl false)
  let b := D.Q (inl false) (inl true)
  let c := D.Q (inl true) (inl true)
  let v := fun h k => -D.Q (inl h) (inr k)
  D.Q (inr i) (inr j) * (a*c-b^2) -
    (v false i * (c*v false j - b*v true j) + v true i * (a*v true j - b*v false j))

def SignTest : Prop :=
  ∀ i j, i ≠ j → 0 < D.u (inr i) → 0 < D.u (inr j) → D.schur i j ≤ 0

variable [Fintype ι]

private theorem schur_sum (x y : Vec ι) :
    D.problem.hub.Schur (D.problem.P x) (D.problem.Q x)
      (D.problem.P y) (D.problem.Q y) (D.problem.R x y) ↔
    (∑ i, ∑ j, x i * y j * (D.schur i j : ℝ)) ≤ 0 := by
  rw [Hub.Schur, ← sub_nonpos]
  simp only [problem,lin,LinearMap.coe_mk,AddHom.coe_mk,block_eq, sum_mul]
  simp only [mul_sum, sum_mul, ← sum_add_distrib, ← sum_sub_distrib]
  refine iff_of_eq (congrArg (· ≤ 0) (sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_))
  unfold schur
  push_cast
  ring

variable [DecidableEq ι]

instance : Decidable D.SignTest := by unfold SignTest; infer_instance

theorem sign_iff : D.problem.Sign ↔ D.SignTest := by
  constructor
  · intro h i j hij hi hj
    have pi : 0 < D.problem.cap i := Rat.cast_pos.mpr hi
    have pj : 0 < D.problem.cap j := Rat.cast_pos.mpr hj
    let a : Vec ι := Pi.single i (D.problem.cap i)
    let b : Vec ι := Pi.single j (D.problem.cap j)
    have sep : Separate a b := by
      refine ⟨fun k => ?_,fun k => ?_,?_⟩
      · by_cases hk : k = i
        · subst k
          simpa [a] using D.width i
        simp [a,hk]
      · by_cases hk : k = j
        · subst k
          simpa [b] using D.width j
        simp [b,hk]
      intro k
      by_cases hk : k = i
      · subst k
        right
        simp [b,hij]
      left
      simp [a,hk]
    have box : a+b ≤ D.problem.cap := by
      intro k
      by_cases hk : k = i
      · subst k
        simp [a,b,hij]
      by_cases hkj : k = j
      · subst k
        simp [a,b,hij.symm]
      simpa [a,b,hk,hkj] using D.width k
    have s := (D.schur_sum a b).mp (h _ _ sep box)
    simp [a,b,Pi.single_apply,ite_mul,mul_ite] at s
    exact Rat.cast_nonpos.mp (nonpos_of_mul_nonpos_right s (mul_pos pi pj))
  intro h x y sep box
  rw [schur_sum]
  refine sum_nonpos fun i _ => sum_nonpos fun j _ => ?_
  rcases (show 0 ≤ x i from sep.left i).eq_or_lt with hx | hx
  · simp [← hx]
  rcases (show 0 ≤ y j from sep.right j).eq_or_lt with hy | hy
  · simp [← hy]
  have hij : i ≠ j := by
    rintro rfl
    exact (sep.apart i).elim hx.ne' hy.ne'
  have hi : 0 < D.problem.cap i := hx.trans_le ((le_add_of_nonneg_right (sep.right i)).trans (box i))
  have hj : 0 < D.problem.cap j := hy.trans_le ((le_add_of_nonneg_left (sep.left j)).trans (box j))
  exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg hx.le hy.le)
    (Rat.cast_nonpos.mpr (h i j hij (Rat.cast_pos.mp hi) (Rat.cast_pos.mp hj)))

/-- The reachability witness can be arbitrary if either width is zero or
the sign test succeeds. -/
def Test (w : ((Bool ⊕ ι) × Bool) → ℚ) : Prop :=
  D.u (inl false) = 0 ∨ D.u (inl true) = 0 ∨ D.SignTest ∨ D.ReachDual w

instance (w : ((Bool ⊕ ι) × Bool) → ℚ) : Decidable (D.Test w) := by
  unfold Test
  infer_instance

theorem test_iff : D.problem.Submodular ↔ ∃ w, D.Test w := by
  constructor
  · intro h
    rcases D.problem.submodular_iff.mp h with sign | unreachable
    · exact ⟨0,.inr (.inr (.inl (D.sign_iff.mp sign)))⟩
    obtain ⟨w,hw⟩ := D.unreachable_iff.mp unreachable
    exact ⟨w,.inr (.inr (.inr hw))⟩
  rintro ⟨w,h | h | h | h⟩
  · exact D.problem.fixed_hub (.inl (Rat.cast_eq_zero.mpr h))
  · exact D.problem.fixed_hub (.inr (Rat.cast_eq_zero.mpr h))
  · exact D.problem.submodular_iff.mpr (.inl (D.sign_iff.mpr h))
  exact D.problem.submodular_iff.mpr (.inr (D.unreachable_iff.mpr ⟨w,h⟩))

end Minlp.TwoHub.Data
