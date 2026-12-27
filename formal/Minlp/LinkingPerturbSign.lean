module

public import Minlp.LinkingOracle

@[expose] public section

/-!
# Formal signs for infinitesimal cost perturbations

A nonzero real polynomial has the sign of its first nonzero coefficient
on a sufficiently small right neighborhood of zero.
-/

noncomputable section

namespace Minlp.LinkingOracle

open Polynomial Set Filter Topology

/-- The conditional equality system and the full box at a fixed scalar. -/
def feasible {I J : Type*} [Fintype J] (M : I → J → ℝ[X]) (x : ℝ) (b : I → ℝ)
    (l u z : J → ℝ) : Prop :=
  (∀ i, ∑ j, (M i j).eval x * z j = b i) ∧ ∀ j, z j ∈ Icc (l j) (u j)

/-- The first nonzero coefficient of the polynomial in ε is positive. -/
def FirstPositive (n : ℕ) (r : ℕ → ℝ) : Prop :=
  ∃ t ≤ n, 0 < r t ∧ ∀ s < t, r s = 0

theorem firstPositive_iff {n k : ℕ} {r : ℕ → ℝ}
    (hk : k ≤ n) (hn : r k ≠ 0) (h0 : ∀ s < k, r s = 0) :
    FirstPositive n r ↔ 0 < r k := by
  refine ⟨?_, fun hp => ⟨k, hk, hp, h0⟩⟩
  rintro ⟨t, _, ht, hz⟩
  rcases lt_trichotomy t k with h | rfl | h
  · exact (ht.ne' (h0 t h)).elim
  · exact ht
  · exact (hn (hz k h)).elim

/-- Divide out the least nonzero power. The remaining polynomial is
continuous and has a nonzero value at zero. -/
theorem eventually_firstPositive {n : ℕ} {r : ℕ → ℝ} (hne : ∃ t ≤ n, r t ≠ 0) :
    ∀ᶠ ε in 𝓝[>] (0 : ℝ),
      let v := ∑ t ∈ Finset.range (n+1), r t * ε^t
      (0 < v ↔ FirstPositive n r) ∧ (v < 0 ↔ ¬FirstPositive n r) := by
  classical
  let S := (Finset.range (n+1)).filter (fun t => r t ≠ 0)
  have hS : S.Nonempty := by
    obtain ⟨t, ht, hn⟩ := hne
    exact ⟨t, Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.lt_succ_of_le ht), hn⟩⟩
  let k := S.min' hS
  obtain ⟨hk, hn⟩ := Finset.mem_filter.mp (S.min'_mem hS)
  have h0 (s : ℕ) (hs : s < k) : r s = 0 := by
    by_contra he
    have hs' : s ∈ S :=
      Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (hs.trans (Finset.mem_range.mp hk)), he⟩
    exact hs.not_ge (Finset.min'_le _ _ hs')
  have hi := firstPositive_iff (Nat.le_of_lt_succ (Finset.mem_range.mp hk)) hn h0
  let f := fun ε : ℝ => ∑ t ∈ Finset.range (n+1), r t * ε^(t-k)
  have hfactor (ε : ℝ) :
      (∑ t ∈ Finset.range (n+1), r t * ε^t) = ε^k * f ε := by
    unfold f
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl ?_
    intro t _
    rcases lt_or_ge t k with h | h
    · simp [h0 t h]
    · rw [mul_left_comm, ← pow_add, Nat.add_sub_of_le h]
  have he : f 0 = r k := by
    unfold f
    rw [Finset.sum_eq_single_of_mem k hk, Nat.sub_self, pow_zero, mul_one]
    intro t _ ht
    rcases lt_or_gt_of_ne ht with h | h
    · simp [h0 t h]
    · simp [zero_pow (Nat.sub_pos_of_lt h).ne']
  have hc : Continuous f := by unfold f; fun_prop
  have ht : Tendsto f (𝓝[>] 0) (𝓝 (r k)) :=
    he ▸ (hc.continuousWithinAt (x := 0) (s := Ioi 0)).tendsto
  rcases lt_or_gt_of_ne hn with h | h
  · filter_upwards [self_mem_nhdsWithin, ht.eventually (eventually_lt_nhds h)] with ε hε hs
    have hv := mul_neg_of_pos_of_neg (pow_pos (mem_Ioi.mp hε) k) hs
    dsimp only
    rw [hfactor, hi]
    exact ⟨iff_of_false hv.not_gt h.not_gt, iff_of_true hv h.not_gt⟩
  · filter_upwards [self_mem_nhdsWithin, ht.eventually (eventually_gt_nhds h)] with ε hε hs
    have hv := mul_pos (pow_pos (mem_Ioi.mp hε) k) hs
    dsimp only
    rw [hfactor, hi]
    exact ⟨iff_of_true hv h, iff_of_false hv.not_gt (not_not.mpr h)⟩

end Minlp.LinkingOracle
