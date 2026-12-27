module

public import Minlp.LeafBasic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Leaf coordinate tests at a star zero

Interpolation at the two endpoints excludes negative leaf curvature
for a tight polynomial. At every stationary zero the leaf derivative
is nonnegative in each feasible direction.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Filter Topology

variable {p : Data m} {r : ℝ} {u : X m}

theorem update_box (hu : u ∈ box) (i : Fin m) {v : ℝ} (hv : v ∈ Icc (0 : ℝ) 1) :
    Function.update u i v ∈ box := by
  have mem (j : Fin m) : Function.update u i v j ∈ Icc (0 : ℝ) 1 := by
    by_cases e : j = i
    · simpa [e] using hv
    · rw [Function.update_of_ne e]
      exact ⟨hu.1 j, hu.2 j⟩
  exact ⟨fun j => (mem j).1, fun j => (mem j).2⟩

theorem Tight.d_nonneg (h : Tight p) (i : Fin m) : 0 ≤ d p i := by
  by_contra! hd
  apply h.leaf i
  refine ⟨-d p i, neg_pos.mpr hd, ?_⟩
  intro t ht y hy
  have h₀ := h.valid t ht _ (update_box hy i (left_mem_Icc.mpr zero_le_one))
  have h₁ := h.valid t ht _ (update_box hy i (right_mem_Icc.mpr zero_le_one))
  rw [leaf_update] at h₀ h₁
  have lo : 0 ≤ y i := hy.1 i
  have hi : y i ≤ 1 := hy.2 i
  linarith only [mul_nonneg (sub_nonneg.mpr hi) h₀, mul_nonneg lo h₁]

theorem Stationary.grad_nonneg (s : Stationary p r u) (h : Valid p)
    (i : Fin m) (v : ℝ) (hv : v ∈ Icc (0 : ℝ) 1) :
    0 ≤ grad p r u i * (v-u i) := by
  let A := grad p r u i * (v-u i)
  let B := d p i * (v-u i)^2
  have lim : Tendsto (fun t : ℝ => A + t*B) (𝓝[>] 0) (𝓝 A) := by
    have hc : Continuous (fun t : ℝ => A + t*B) := by fun_prop
    simpa using (hc.continuousWithinAt (x := 0) (s := Ioi 0)).tendsto
  apply ge_of_tendsto lim
  filter_upwards [Ioc_mem_nhdsGT (zero_lt_one : (0:ℝ) < 1)] with t ht
  have hi : u i ∈ Icc (0 : ℝ) 1 := ⟨s.point.1 i, s.point.2 i⟩
  have hm := (convex_Icc (0 : ℝ) 1).add_smul_sub_mem hi hv (Ioc_subset_Icc_self ht)
  have H := h r s.time _ (update_box s.point i hm)
  rw [leaf_update, s.zero, smul_eq_mul] at H
  apply nonneg_of_mul_nonneg_right _ ht.1
  dsimp only [A, B]
  linarith only [H]

theorem Stationary.grad_zero (s : Stationary p r u) (h : Valid p)
    (i : Fin m) (hi : u i ∈ Ioo (0 : ℝ) 1) : grad p r u i = 0 := by
  have h₀ := s.grad_nonneg h i 0 (left_mem_Icc.mpr zero_le_one)
  have h₁ := s.grad_nonneg h i 1 (right_mem_Icc.mpr zero_le_one)
  rw [zero_sub, mul_neg, neg_nonneg] at h₀
  exact le_antisymm (nonpos_of_mul_nonpos_left h₀ hi.1)
    (nonneg_of_mul_nonneg_left h₁ (sub_pos.mpr hi.2))

end Minlp.Leaf
