module

public import Minlp.ScaleDefs

@[expose] public section

/-!
# A negative rescaled test

A strict sign in the limiting quadratic expression holds at a finite
index. At that index we rescale each coordinate by its reciprocal.
All the positive tests must hold at the same index.
-/

noncomputable section
namespace Minlp.Scale
open Filter Topology

variable {D : Type} [Fintype D] [DecidableEq D]
  {A : D → D → ℝ} {b : D} {x : D → Seq}

omit [DecidableEq D] in
theorem map_form (F : Seq →ₗ[ℝ] ℝ) (A : D → D → ℝ) (x : D → Seq) (c : D → ℝ) :
    F (fun n => form A (fun i => c i * x i n)) =
      ∑ i, ∑ j, A i j * c i * c j * F (x i * x j) := by
  have eq : (fun n => form A (fun i => c i * x i n)) =
      ∑ i, ∑ j, (A i j * c i * c j) • (x i * x j) := by
    funext n
    simp only [form, Finset.sum_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [mul_left_comm, mul_comm]
  simp only [eq, map_sum, map_smul, smul_eq_mul]

theorem Scales.select (hx : Scales b x) (V : Submodule ℝ Seq)
    (F : ℕ → Seq →ₗ[ℝ] ℝ) (M : (D → ℚ) → ℝ)
    (hone : 0 < M 0)
    (hneg : (∑ i, ∑ j, A i j * M (diff b i + diff b j)) < 0)
    (hsq : ∀ᶠ n in U, ∀ v ∈ V, 0 ≤ F n (v * v))
    (hunit : Tendsto (fun n => F n 1) U (𝓝 (M 0)))
    (hpair : ∀ i j, Tendsto (fun n => F n (x i * x j) / (x i * x j) n)
      U (𝓝 (M (diff b i + diff b j)))) :
    ∃ (F : Seq →ₗ[ℝ] ℝ) (c : D → ℝ), 0 < F 1 ∧
      (∀ v ∈ V, 0 ≤ F (v * v)) ∧ (∀ i, 0 < c i) ∧
      (∑ i, ∑ j, A i j * c i * c j * F (x i * x j)) < 0 := by
  have hlim : Tendsto (fun n => ∑ i, ∑ j, A i j * (F n (x i * x j) / (x i * x j) n))
      U (𝓝 (∑ i, ∑ j, A i j * M (diff b i + diff b j))) := by
    refine tendsto_finsetSum _ fun i _ => tendsto_finsetSum _ fun j _ => ?_
    exact (hpair i j).const_mul (A i j)
  have hpos : ∀ᶠ n in U, ∀ i, 0 < x i n := eventually_all.mpr hx.pos
  obtain ⟨n, hn, hs, hp, hn'⟩ := ((hunit.eventually (lt_mem_nhds hone)).and
    (hsq.and (hpos.and (hlim.eventually (gt_mem_nhds hneg))))).exists
  refine ⟨F n, fun i => (x i n)⁻¹, hn, hs, fun i => inv_pos.mpr (hp i), ?_⟩
  simpa only [Pi.mul_apply, div_eq_mul_inv, mul_inv_rev, mul_assoc, mul_left_comm, mul_comm]
    using hn'

end Minlp.Scale
