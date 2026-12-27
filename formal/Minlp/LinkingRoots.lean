module

public import Minlp.LinkingBasisDefs

@[expose] public section

/-!
# Rational polynomial data of a linking basis

The real-polynomial formulas in `Minlp.LinkingOracle` lift from rational
coefficients. This includes the determinant, perturbation coefficients,
Cramer numerators, feasibility tests and stationary polynomial.
-/

noncomputable section
namespace Minlp.LinkingRoots
open LinkingOracle Polynomial

def RationalPoly (p : ℝ[X]) : Prop := ∃ q : ℚ[X], q.map (algebraMap ℚ ℝ) = p

namespace RationalPoly
variable {p q : ℝ[X]}

theorem zero : RationalPoly 0 := ⟨0, by simp⟩
theorem one : RationalPoly 1 := ⟨1, by simp⟩
theorem var : RationalPoly X := ⟨X, by simp⟩
theorem const (r : ℚ) : RationalPoly (C (r : ℝ)) := ⟨C r, by simp⟩

theorem add (hp : RationalPoly p) (hq : RationalPoly q) : RationalPoly (p+q) := by
  obtain ⟨a, rfl⟩ := hp
  obtain ⟨b, rfl⟩ := hq
  exact ⟨a+b, Polynomial.map_add _⟩

theorem sub (hp : RationalPoly p) (hq : RationalPoly q) : RationalPoly (p-q) := by
  obtain ⟨a, rfl⟩ := hp
  obtain ⟨b, rfl⟩ := hq
  exact ⟨a-b, Polynomial.map_sub _⟩

theorem mul (hp : RationalPoly p) (hq : RationalPoly q) : RationalPoly (p*q) := by
  obtain ⟨a, rfl⟩ := hp
  obtain ⟨b, rfl⟩ := hq
  exact ⟨a*b, Polynomial.map_mul _⟩

theorem diff (hp : RationalPoly p) : RationalPoly (derivative p) := by
  obtain ⟨a, rfl⟩ := hp
  exact ⟨derivative a, (derivative_map a _).symm⟩

theorem sum {J : Type*} [Fintype J] {f : J → ℝ[X]} (hf : ∀ j, RationalPoly (f j)) :
    RationalPoly (∑ j, f j) := by
  choose g hg using hf
  exact ⟨∑ j, g j, by rw [Polynomial.map_sum]; simp_rw [hg]⟩

theorem branch (p q : ℝ[X]) (hp : RationalPoly p) (hq : RationalPoly q)
    (cond : Prop) [Decidable cond] : RationalPoly (if cond then p else q) := by
  split <;> assumption

variable {I J : Type*} [Fintype I] [DecidableEq I] {M : Matrix I I ℝ[X]}

theorem det (h : ∀ i j, RationalPoly (M i j)) : RationalPoly M.det := by
  choose f hf using h
  let d := mapRingHom (algebraMap ℚ ℝ)
  have eq : d.mapMatrix (Matrix.of f) = M := by ext i j : 1; exact hf i j
  exact ⟨(Matrix.of f).det, (d.map_det _).trans (congrArg Matrix.det eq)⟩

theorem cramer (h : ∀ i j, RationalPoly (M i j)) {b : I → ℝ[X]}
    (hb : ∀ i, RationalPoly (b i)) (a : I) : RationalPoly (M.cramer b a) := by
  rw [Matrix.cramer_apply]
  apply det
  intro i j
  rw [Matrix.updateCol_apply]
  split
  · exact hb i
  · exact h i j

variable [Fintype J] {c : J → ℝ[X]} {A : I → J → ℝ[X]}

theorem cost (hc : ∀ j, RationalPoly (c j)) (j : J) (t : ℕ) :
    RationalPoly (costCoeff c j t) :=
  (branch _ _ (hc j) zero _).add (branch _ _ one zero _)

theorem reduced (h : ∀ i j, RationalPoly (A i j)) (hc : ∀ j, RationalPoly (c j))
    (σ : I ↪ J) (j : J) (t : ℕ) : RationalPoly (redCoeff A c σ j t) := by
  have hm : ∀ i a, RationalPoly (basisMat A σ i a) := fun i a => h i (σ a)
  refine ((det hm).mul (cost hc j t)).sub (sum fun a => ?_)
  exact (cramer hm (fun i => h i j) a).mul (cost hc _ _)

theorem red_tests (h : ∀ i j, RationalPoly (A i j)) (hc : ∀ j, RationalPoly (c j))
    (σ : I ↪ J) (hmem : p ∈ redTests A c σ) : RationalPoly p := by
  rcases Finset.mem_insert.mp hmem with rfl | hj
  · exact det (fun i a => h i (σ a))
  obtain ⟨j, _, hj⟩ := Finset.mem_biUnion.mp hj
  obtain ⟨t, _, rfl⟩ := Finset.mem_image.mp hj
  exact reduced h hc σ j t

end RationalPoly

structure RationalPiece (b : Piece) : Prop where
  P : RationalPoly b.P
  Q : RationalPoly b.Q

theorem RationalPiece.stationary {b : Piece} (h : RationalPiece b) :
    RationalPoly b.stationary :=
  (h.P.diff.mul h.Q).sub (h.P.mul h.Q.diff)

variable {I J : Type*}

structure RationalBasis (b : Basis I J) : Prop where
  M : ∀ i j, RationalPoly (b.M i j)
  N : ∀ i j, RationalPoly (b.N i j)
  h : ∀ i, RationalPoly (b.h i)
  r : ∀ j, RationalPoly (b.r j)
  c : ∀ i, RationalPoly (b.c i)
  d : ∀ j, RationalPoly (b.d j)
  e : RationalPoly b.e

namespace RationalBasis
open RationalPoly
variable [Fintype I] [DecidableEq I] {b : Basis I J} (hb : RationalBasis b)
include hb

theorem det : RationalPoly b.M.det := RationalPoly.det hb.M

theorem denominator : RationalPoly b.denominator := var.mul hb.det

theorem nonbasic (j : J) : RationalPoly (b.nonbasic j) := hb.det.mul (hb.r j)

variable [Fintype J]

theorem basic (i : I) : RationalPoly (b.basic i) :=
  cramer hb.M (b := b.rhs) (fun k => (var.mul (hb.h k)).sub
    (RationalPoly.sum fun j => (hb.N k j).mul (hb.r j))) i

theorem residual (i : I) {p : ℝ[X]} (hp : RationalPoly p) : RationalPoly (b.residual i p) :=
  (hb.basic i).sub (hb.det.mul hp)

theorem numerator : RationalPoly b.numerator :=
  ((hb.e.mul hb.denominator).add (RationalPoly.sum fun i => (hb.c i).mul (hb.basic i))).add
    (RationalPoly.sum fun j => (hb.d j).mul (hb.nonbasic j))

theorem piece (l u : ℝ) (h : ∀ x ∈ Set.Ioo l u, b.denominator.eval x ≠ 0) :
    RationalPiece (b.piece l u h) := ⟨hb.numerator, hb.denominator⟩

end RationalBasis
end Minlp.LinkingRoots
