module

public import Minlp.ScaleDefs

@[expose] public section

/-!
# Finite bases of sequences up to eventual equality

The coordinate map is defined on all sequences and annihilates those
vanishing along the ultrafilter. Reconstruction is required on the
specified subspace only.
-/

noncomputable section
namespace Minlp.Scale
open Filter

structure Adapted (V : Submodule ℝ Seq) (I : Type) [Fintype I] where
  v : I → Seq
  nz : ∀ i, NZ (v i)
  inj : Function.Injective (fun i => wt (v i))
  mem : ∀ i, v i ∈ V
  coeff : Seq →ₗ[ℝ] (I → ℝ)
  zero : ∀ f : Seq, f =ᶠ[U] 0 → coeff f = 0
  repr : ∀ f ∈ V, f =ᶠ[U] ∑ i, coeff f i • v i

end Minlp.Scale
