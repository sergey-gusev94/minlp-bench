module

public import Minlp.ScaleDefs
public import Minlp.AllocationPath
public import Mathlib.Analysis.Matrix.Order

@[expose] public section

/-!
# Transferring a sequence of lifted points

For a fixed finite lift, take one witness per point and factor each
positive semidefinite block as a Gram matrix. The factor entries span
a finite-dimensional space of real sequences. A normalized linear
functional that is nonnegative on squares from that space preserves the
lift. Thus it preserves every valid affine inequality on the projected set.
-/

noncomputable section
namespace Minlp.Scale
open Matrix Finset
open scoped MatrixOrder

variable {d k : ℕ}

/-- A normalized functional on sequences commutes with finite-dimensional
affine coordinates. -/
private theorem affine_eval (F : Seq →ₗ[ℝ] ℝ) (hone : F 1 = 1)
    (x : ℕ → Fin d → ℝ) (g : (Fin d → ℝ) →ᵃ[ℝ] ℝ) :
    g (fun i => F (fun n => x n i)) = F (fun n => g (x n)) := by
  have expand (y : Fin d → ℝ) :
      g y = (∑ i, g.linear (Pi.single i 1) * y i) + g 0 := by
    have he : y = ∑ i, y i • (Pi.single i (1 : ℝ) : Fin d → ℝ) := by
      simp only [← Pi.single_smul', smul_eq_mul, mul_one, univ_sum_single]
    have h : g y = g.linear y + g 0 := by simpa using g.map_vadd 0 y
    rw [h]
    conv_lhs => rw [he, map_sum]
    congr 1
    refine sum_congr rfl fun i _ => ?_
    rw [map_smul, smul_eq_mul, mul_comm]
  have en : (fun n => g (x n)) =
      (∑ i, g.linear (Pi.single i 1) • (fun n => x n i)) + g 0 • (1 : Seq) := by
    ext n
    simp [expand (x n), Finset.sum_apply]
  rw [en, map_add, map_sum, map_smul, hone, expand]
  simp only [map_smul, smul_eq_mul, mul_one]

/-- Applying the functional to the entries of a Gram matrix preserves
positive semidefiniteness if it preserves the squares of the row combinations. -/
private theorem gram_eval (V : Submodule ℝ Seq) (F : Seq →ₗ[ℝ] ℝ)
    (hf : ∀ v ∈ V, 0 ≤ F (v * v))
    (C : ℕ → Matrix (Fin k) (Fin k) ℝ)
    (hc : ∀ i j, (fun n => C n i j) ∈ V)
    (M : Matrix (Fin k) (Fin k) ℝ)
    (hm : ∀ i j, M i j = F (fun n => (star (C n) * C n) i j)) :
    M.PosSemidef := by
  apply PosSemidef.of_dotProduct_mulVec_nonneg
  · ext i j
    rw [conjTranspose_apply, star_trivial, hm, hm]
    simp [Matrix.mul_apply, mul_comm]
  intro y
  let q (i : Fin k) : Seq := fun n => (C n *ᵥ y) i
  have hq (i) : q i ∈ V := by
    have e : q i = ∑ j, y j • (fun n => C n i j) := by
      ext n
      simp [q, mulVec, dotProduct, Finset.sum_apply, mul_comm]
    rw [e]
    exact V.sum_mem fun j _ => V.smul_mem _ (hc i j)
  have expand : (∑ i, q i * q i) =
      ∑ i, y i • (∑ j, y j • (fun n => (star (C n) * C n) i j)) := by
    ext n
    have eq := dotProduct_transpose_mulVec (C n) y (C n *ᵥ y)
    rw [mulVec_mulVec] at eq
    simpa [q, mulVec, dotProduct, Finset.sum_apply, mul_comm, star_eq_conjTranspose,
      conjTranspose_eq_transpose_of_trivial] using eq.symm
  have hp : 0 ≤ F (∑ i, q i * q i) := by
    rw [map_sum]
    exact sum_nonneg fun i _ => hf _ (hq i)
  rw [expand] at hp
  simpa only [map_sum, map_smul, smul_eq_mul, dotProduct, mulVec, Pi.star_apply,
    star_trivial, hm, mul_comm] using hp

/-- Any finite semidefinite lift gives a common finite space of sequences
certifying positivity for every valid affine row, independently of the row. -/
theorem lift_preserves {E : Type*} [AddCommGroup E] [Module ℝ E] {S : Set E}
    (h : AllocationPath.Liftable S) (z : ℕ → E) (hz : ∀ n, z n ∈ S) :
    ∃ V : Submodule ℝ Seq, FiniteDimensional ℝ V ∧
      ∀ F : Seq →ₗ[ℝ] ℝ, 0 < F 1 → (∀ v ∈ V, 0 ≤ F (v * v)) →
      ∀ g : E →ᵃ[ℝ] ℝ, (∀ x ∈ S, 0 ≤ g x) → 0 ≤ F (fun n => g (z n)) := by
  obtain ⟨d,k,r,s,A,B,p,rfl⟩ := h
  choose x hx hpx using hz
  have fac (j : Fin r) (n : ℕ) : ∃ C, A j (x n) = star C * C :=
    CStarAlgebra.nonneg_iff_eq_star_mul_self.mp ((hx n).2 j).nonneg
  choose C hC using fac
  let entries : (Σ j, Fin (s j) × Fin (s j)) → Seq :=
    fun ⟨j,i,l⟩ n => C j n i l
  let V := Submodule.span ℝ (Set.range entries)
  refine ⟨V, FiniteDimensional.span_of_finite ℝ (Set.finite_range entries), ?_⟩
  intro F hF hf g hg
  let G : Seq →ₗ[ℝ] ℝ := (F 1)⁻¹ • F
  have hG : G 1 = 1 := inv_mul_cancel₀ hF.ne'
  have pos (v) (hv : v ∈ V) : 0 ≤ G (v * v) :=
    mul_nonneg (inv_nonneg.mpr hF.le) (hf _ hv)
  let u : Fin d → ℝ := fun i => G (fun n => x n i)
  have hu : B u = 0 := by
    ext i
    let proj : (Fin k → ℝ) →ₗ[ℝ] ℝ := LinearMap.proj i
    have he := affine_eval G hG x (proj.toAffineMap.comp B)
    change B u i = G (fun n => B (x n) i) at he
    rw [he]
    simp only [fun n => (hx n).1]
    exact map_zero G
  have ha (j : Fin r) : (A j u).PosSemidef := by
    refine gram_eval V G pos (C j) (fun i l => ?_) _ (fun i l => ?_)
    · exact Submodule.subset_span ⟨⟨j,i,l⟩,rfl⟩
    · simp_rw [← hC]
      exact affine_eval G hG x ((entryLinearMap ℝ ℝ i l).toAffineMap.comp (A j))
  have hw := hg (p u) ⟨u,⟨hu,ha⟩,rfl⟩
  have he := affine_eval G hG x (g.comp p)
  change g (p u) = (F 1)⁻¹ * F (fun n => g (p (x n))) at he
  simp_rw [hpx] at he
  rw [he] at hw
  exact nonneg_of_mul_nonneg_right hw (inv_pos.mpr hF)

end Minlp.Scale
