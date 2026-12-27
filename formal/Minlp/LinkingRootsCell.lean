module

public import Minlp.LinkingEmbedding

@[expose] public section

/-! Rationality is preserved when fixing the nonbasic bound choices. -/

noncomputable section
namespace Minlp.LinkingOracle.Cell.Rational
open Minlp.LinkingRoots

variable {I J : Type*} {D : Cell I J} (h : D.Rational)
include h

theorem basis (σ : I ↪ J) (s : J → Prop) [DecidablePred s] :
    RationalBasis (D.basis σ s) :=
  ⟨fun i j => h.M i (σ j), fun i j => h.M i j.val, h.h,
   fun j => RationalPoly.branch _ _ (h.L j.val) (h.U j.val) _,
   fun i => h.c (σ i), fun j => h.c j.val, h.e⟩

theorem red [Fintype I] [DecidableEq I] [Fintype J] (σ : I ↪ J) :
    ∀ p ∈ redTests D.M D.c σ, RationalPoly p :=
  fun _ hp => RationalPoly.red_tests h.M h.c σ hp

end Minlp.LinkingOracle.Cell.Rational
