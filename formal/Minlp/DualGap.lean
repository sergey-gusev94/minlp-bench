module

public import Minlp.Pedigree
public import Mathlib.LinearAlgebra.Matrix.Block
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

@[expose] public section

/-!
# One multiplier vector for an entire lattice enumeration

The rows below are original affine sides. For the relaxed problem their
right-hand sides already include the allowance. All computations are over
the reals, so any certified rational factorization is admissible. The vector
used to propose a center can be arbitrary, even when no solver has located a
stationary point.
-/

namespace Minlp.DualGap

open Matrix Finset
open scoped Matrix
open Minlp.Pedigree (quad gram)
noncomputable section

abbrev Vec (n : ℕ) := Fin n → ℝ

structure Budget (n r : ℕ) where
  Q : Matrix (Fin n) (Fin n) ℝ
  b : Vec n
  c : ℝ
  M : Matrix (Fin n) (Fin n) ℝ
  D : Vec n
  l : Fin n → ℤ
  u : Fin n → ℤ
  A : Matrix (Fin r) (Fin n) ℝ
  d : Vec r
  ω : Vec r
  lo : Vec n
  hi : Vec n
  factor : Q = Mᵀ * diagonal D * M
  lower : M.IsLowerTriangular
  unit : ∀ i, M i i = 1
  pivot : ∀ i, 0 < D i
  rows : ∀ j, 0 ≤ ω j
  left : ∀ i, 0 ≤ lo i
  right : ∀ i, 0 ≤ hi i

variable {n r : ℕ}

namespace Budget

variable (B : Budget n r)

def obj (x : Vec n) := quad B.Q x + B.b ⬝ᵥ x + B.c

def rowCost (x : Vec n) := B.ω ⬝ᵥ (B.A *ᵥ x - B.d)

def boundCost (i : Fin n) (a : ℝ) := B.lo i * (a - B.l i) + B.hi i * (B.u i - a)

def slack (x : Vec n) := B.rowCost x + ∑ i, B.boundCost i (x i)

def lag (x : Vec n) := B.obj x - B.slack x

def residual (t : Vec n) :=
  (2 : ℝ) • (B.Q *ᵥ t) + B.b - B.Aᵀ *ᵥ B.ω - B.lo + B.hi

def inBox (x : Vec n) := ∀ i, B.l i ≤ x i ∧ x i ≤ B.u i

def side (x : Vec n) := ∀ j, B.d j ≤ (B.A *ᵥ x) j

theorem row_nonneg {x : Vec n} (h : B.side x) : 0 ≤ B.rowCost x := by
  unfold rowCost dotProduct
  apply sum_nonneg
  exact fun j _ => mul_nonneg (B.rows j) (sub_nonneg.mpr (h j))

theorem bound_nonneg {x : Vec n} (h : B.inBox x) (i : Fin n) :
    0 ≤ B.boundCost i (x i) :=
  add_nonneg (mul_nonneg (B.left i) (sub_nonneg.mpr (h i).1))
    (mul_nonneg (B.right i) (sub_nonneg.mpr (h i).2))

theorem slack_nonneg {x : Vec n} (hb : B.inBox x) (hs : B.side x) : 0 ≤ B.slack x :=
  add_nonneg (B.row_nonneg hs) (sum_nonneg fun i _ => B.bound_nonneg hb i)

theorem det_one : B.M.det = 1 := by
  rw [det_of_isLowerTriangular _ B.lower]
  simp [B.unit]

theorem symmetric : B.Qᵀ = B.Q := by
  rw [B.factor, transpose_mul, transpose_mul, diagonal_transpose, transpose_transpose,
    Matrix.mul_assoc]

theorem squares (x : Vec n) :
    quad B.Q x = ∑ i, B.D i * ((B.M *ᵥ x) i)^2 := by
  rw [B.factor, gram]

theorem pos_def {x : Vec n} (hx : x ≠ 0) : 0 < quad B.Q x := by
  have hm : B.M *ᵥ x ≠ 0 := by
    intro hz
    apply hx
    apply Matrix.mulVec_injective_iff_isUnit.mpr (show IsUnit B.M by
      rw [isUnit_iff_isUnit_det, B.det_one]; exact isUnit_one)
    rw [hz, mulVec_zero]
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hm
  rw [B.squares]
  exact sum_pos' (fun j _ => mul_nonneg (B.pivot j).le (sq_nonneg _))
    ⟨i, mem_univ _, mul_pos (B.pivot i) (sq_pos_of_ne_zero hi)⟩

theorem expand (t v : Vec n) :
    B.lag (t + v) = B.lag t + B.residual t ⬝ᵥ v + quad B.Q v := by
  have hb : (∑ i, B.boundCost i ((t+v) i)) =
      (∑ i, B.boundCost i (t i)) + B.lo ⬝ᵥ v - B.hi ⬝ᵥ v := by
    rw [dotProduct, dotProduct, ← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    simp only [Pi.add_apply, boundCost]
    ring
  have hs : t ⬝ᵥ B.Q *ᵥ v = (B.Q *ᵥ t) ⬝ᵥ v := by
    rw [dotProduct_comm (B.Q *ᵥ t), ← dotProduct_transpose_mulVec, B.symmetric]
  have ha : (B.Aᵀ *ᵥ B.ω) ⬝ᵥ v = B.ω ⬝ᵥ B.A *ᵥ v := by
    rw [dotProduct_comm, dotProduct_transpose_mulVec]
  simp only [lag, slack, obj, quad, rowCost, hb, residual, mulVec_add, add_dotProduct,
    dotProduct_add, sub_dotProduct, dotProduct_sub, smul_dotProduct, smul_eq_mul, hs, ha]
  rw [dotProduct_comm v (B.Q *ᵥ t)]
  ring

end Budget

/-- The residual solve, expressed without an inverse or division by an
approximate pivot. -/
structure Proposal (B : Budget n r) where
  t : Vec n
  ζ : Vec n
  solve : B.Mᵀ *ᵥ ζ = B.residual t

theorem proposal_exists (B : Budget n r) (t : Vec n) : ∃ P : Proposal B, P.t = t := by
  have hh : IsUnit B.Mᵀ := by
    rw [isUnit_iff_isUnit_det, det_transpose, B.det_one]
    exact isUnit_one
  obtain ⟨ζ,h⟩ := (mulVec_surjective_iff_isUnit.mpr hh) (B.residual t)
  exact ⟨⟨t,ζ,h⟩,rfl⟩

namespace Proposal

variable {B : Budget n r} (P : Proposal B)

def correction := ∑ i, (P.ζ i)^2 / (4 * B.D i)

def value := B.lag P.t - P.correction

theorem certified {C : ℝ} (h : P.correction ≤ C) : B.lag P.t - C ≤ P.value :=
  sub_le_sub_left h _

/-- The center is the solution of a unit triangular system. -/
theorem exists_center : ∃ h : Vec n, B.M *ᵥ h =
    fun i => (B.M *ᵥ P.t) i - P.ζ i / (2 * B.D i) := by
  apply mulVec_surjective_iff_isUnit.mpr
  rw [isUnit_iff_isUnit_det, B.det_one]
  exact isUnit_one

def center := P.exists_center.choose

theorem transformed (i : Fin n) :
    (B.M *ᵥ P.center) i = (B.M *ᵥ P.t) i - P.ζ i / (2 * B.D i) :=
  congrFun P.exists_center.choose_spec i

private theorem scalar (a z d : ℝ) (hd : 0 < d) :
    z * a + d * a ^ 2 = d * (a + z / (2 * d)) ^ 2 - z ^ 2 / (4 * d) := by
  field_simp
  ring

/-- Exact completion of the Lagrangian square from the residual at any proposal. -/
theorem identity (x : Vec n) :
    B.obj x = P.value + quad B.Q (x - P.center) + B.slack x := by
  have e := B.expand P.t (x - P.t)
  rw [add_sub_cancel, ← P.solve, dotProduct_comm, dotProduct_transpose_mulVec,
    B.squares] at e
  have h : P.ζ ⬝ᵥ B.M *ᵥ (x - P.t) + (∑ i, B.D i * (B.M *ᵥ (x - P.t)) i ^ 2)
      = quad B.Q (x - P.center) - P.correction := by
    rw [B.squares, dotProduct, correction, ← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    simp only [mulVec_sub, Pi.sub_apply, P.transformed, scalar _ _ _ (B.pivot i)]
    ring
  rw [add_assoc, h] at e
  unfold value
  unfold Budget.lag at *
  linarith only [e]

theorem lag_minimum (x : Vec n) :
    B.lag P.center = P.value ∧ P.value ≤ B.lag x := by
  constructor
  · rw [Budget.lag, P.identity, sub_self, quad, zero_dotProduct]
    ring
  · rw [Budget.lag, P.identity, B.squares, add_sub_cancel_right]
    exact le_add_of_nonneg_right (sum_nonneg fun i _ => mul_nonneg (B.pivot i).le (sq_nonneg _))

theorem lower_bound {x : Vec n} (hb : B.inBox x) (hs : B.side x) :
    P.value ≤ B.obj x :=
  (P.lag_minimum x).2.trans (sub_le_self _ (B.slack_nonneg hb hs))

theorem cutoff (x : Vec n) (T : ℝ) :
    B.obj x < T ↔ quad B.Q (x - P.center) + B.slack x < T - P.value := by
  rw [P.identity]
  constructor <;> intro h <;> linarith only [h]

end Proposal
end
end Minlp.DualGap
