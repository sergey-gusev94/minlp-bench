module

public import Minlp.ScaleBasisExtract
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

@[expose] public section

/-!
# Linear functionals with prescribed leading multipliers

Extract a dominant sequence g and its leading coefficient L on a finite
space. The residual f − L(f)g belongs to the kernel of L. Multipliers
already constructed on this smaller space contribute an error negligible
relative to g, even when the prescribed multiplier for g is zero.
-/

noncomputable section
namespace Minlp.Scale
open Filter Topology

/-- Prescribe the leading multiplier separately on every growth class.
The functionals are defined on all sequences and respect eventual equality.
Only the test space on which the limits are required must be finite dimensional. -/
theorem asymptotic (W : Submodule ℝ Seq) [FiniteDimensional ℝ W] (M : Γ → ℝ) :
    ∃ F : ℕ → Seq →ₗ[ℝ] ℝ, (∀ n f, f =ᶠ[U] 0 → F n f = 0) ∧
      ∀ f ∈ W, NZ f → Tendsto (fun n => F n f / f n) U (𝓝 (M (wt f))) := by
  induction h : Module.finrank ℝ W using Nat.strong_induction_on generalizing W with
  | h d ih =>
    by_cases active : ∃ f ∈ W, NZ f
    · obtain ⟨g, L, hg, ng, lg, z, l⟩ := extract W active
      have lt : W ⊓ LinearMap.ker L < W := by
        refine lt_of_le_not_ge inf_le_left ?_
        intro hle
        have eq : L g = 0 := (hle hg).2
        exact one_ne_zero (lg.symm.trans eq)
      obtain ⟨G, kG, tG⟩ := ih _ ((Submodule.finrank_lt_finrank_of_lt lt).trans_eq h)
        (W ⊓ LinearMap.ker L) rfl
      let R : Seq →ₗ[ℝ] Seq := LinearMap.id - L.smulRight g
      let F := fun n => (G n).comp R + L.smulRight (M (wt g) * g n)
      have fixed (f : Seq) (hf : L f = 0) (n) : F n f = G n f := by
        simp [F, R, hf]
      refine ⟨F, fun n f e => (fixed f (z f e) n).trans (kG n f e), ?_⟩
      intro f hf nf
      by_cases lf : L f = 0
      · exact (tG f ⟨hf, lf⟩ nf).congr (fun n => by rw [fixed f lf])
      have eq : wt f = wt g := (wt_eq_iff nf ng).mpr ⟨L f, lf, l f hf⟩
      have hr : R f ∈ W ⊓ LinearMap.ker L := by
        refine ⟨W.sub_mem hf (W.smul_mem _ hg), LinearMap.mem_ker.mpr ?_⟩
        simp [R, lg]
      have tr : Tendsto (fun n => G n (R f) / g n) U (𝓝 0) := by
        rcases nz_or_zero (R f) with nr | zr
        · have tl := l (R f) hr.1
          rw [show L (R f) = 0 from hr.2] at tl
          have lim := (tG (R f) hr nr).mul tl
          rw [mul_zero] at lim
          apply lim.congr'
          filter_upwards [nr] with n hn
          exact div_mul_div_cancel₀ hn
        · simp only [kG _ _ zr, zero_div]
          exact tendsto_const_nhds
      have tf : Tendsto (fun n => F n f / g n) U (𝓝 (L f * M (wt g))) := by
        have lim := tr.add (tendsto_const_nhds (x := L f * M (wt g)))
        rw [zero_add] at lim
        apply lim.congr'
        filter_upwards [ng] with n hn
        simp [F, add_div, mul_div_assoc, hn]
      have lim := tf.div (l f hf) lf
      rw [mul_div_cancel_left₀ _ lf, ← eq] at lim
      apply lim.congr'
      filter_upwards [ng] with n hn
      exact div_div_div_cancel_right₀ hn _ _
    · exact ⟨0, fun _ _ _ => rfl, fun f hf nf => (active ⟨f,hf,nf⟩).elim⟩

end Minlp.Scale
