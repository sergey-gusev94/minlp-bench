module

public import Minlp.LinkingRoots

@[expose] public section

/-!
# Conditional program on a scalar interval

All conditional row and cost coefficients are affine. The two bounds at
index j are Lⱼ(x)/x and Uⱼ(x)/x on each initial open interval.
-/

namespace Minlp.LinkingOracle
noncomputable section
open Polynomial Set LinkingRoots

structure Cell (I J : Type*) where
  M : I → J → ℝ[X]
  h : I → ℝ[X]
  c : J → ℝ[X]
  e : ℝ[X]
  L : J → ℝ[X]
  U : J → ℝ[X]
  affM : ∀ i j, (M i j).natDegree ≤ 1
  affh : ∀ i, (h i).natDegree ≤ 1
  affc : ∀ j, (c j).natDegree ≤ 1
  affe : e.natDegree ≤ 1
  affL : ∀ j, (L j).natDegree ≤ 1
  affU : ∀ j, (U j).natDegree ≤ 1

namespace Cell

variable {I J : Type*} [Fintype I] [Fintype J] (D : Cell I J)

def Fiber (x v : ℝ) : Prop :=
  ∃ z : J → ℝ, (∀ i, ∑ j, (D.M i j).eval x * z j = (D.h i).eval x) ∧
    (∀ j, z j ∈ Icc ((D.L j).eval x / x) ((D.U j).eval x / x)) ∧
    D.e.eval x + ∑ j, (D.c j).eval x * z j = v

def Rank (x : ℝ) : Prop :=
  ∀ d : I → ℝ, (∀ j, ∑ i, d i * (D.M i j).eval x = 0) → d = 0

structure Rational : Prop where
  M : ∀ i j, RationalPoly (D.M i j)
  h : ∀ i, RationalPoly (D.h i)
  c : ∀ j, RationalPoly (D.c j)
  e : RationalPoly D.e
  L : ∀ j, RationalPoly (D.L j)
  U : ∀ j, RationalPoly (D.U j)

def Ready (I J : Type*) [Fintype I] [Fintype J] (l u : ℝ) (integer : Bool)
    (S : Set (ℝ × ℝ)) : Prop :=
  (∀ x ∈ Ioo l u, ∀ v, (x,v) ∉ S) ∨ ∃ D : Cell I J, D.Rational ∧ ∀ x ∈ Ioo l u,
    x ≠ 0 ∧ D.Rank x ∧ (∀ j, (D.L j).eval x / x ≤ (D.U j).eval x / x) ∧
    (∀ v, (x,v) ∈ S ↔ (integer = true → ∃ n : ℤ, (n : ℝ) = x) ∧ D.Fiber x v)

end Cell
end
end Minlp.LinkingOracle
