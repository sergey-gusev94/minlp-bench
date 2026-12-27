module

public import Minlp.ActivationCharts
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Algebra.Order.Star.Real

@[expose] public section

/-!
# Splitting a two-hub indicator quadratic

Use two distinguished coordinates and a partition of the remaining
coordinates. The only sparsity condition is that entries between distinct
private components vanish. A missing hub can have upper bound zero.
-/

noncomputable section
namespace Minlp.ActivationCharts

open Finset ActivationCovers

variable {C : Type*} {J : C → Type*}

abbrev Coord (J : C → Type*) := Fin 2 ⊕ Sigma J
abbrev Job (J : C → Type*) := Finset (Fin 2) × (∀ i, Finset (J i))
abbrev Private (J : C → Type*) := ∀ i, J i → ℝ

def atBlock (i : C) (k : J i) : Coord J := .inr ⟨i,k⟩

def join (h : Plane) (x : Private J) : Coord J → ℝ :=
  Sum.elim h fun k => x k.fst k.snd

variable [Fintype C] [∀ i, Fintype (J i)]

structure Model (J : C → Type*) [∀ i, Fintype (J i)] where
  Q : Coord J → Coord J → ℚ
  symm : ∀ i j, Q i j = Q j i
  psd : BoxRational.PSD Q
  separated : ∀ i j, i ≠ j → ∀ (k : J i) (l : J j), Q (atBlock i k) (atBlock j l) = 0
  b : Coord J → ℚ
  c : Coord J → ℚ
  u : Coord J → ℚ
  nonneg : ∀ j, 0 ≤ u j

namespace Model
variable (D : Model J)

theorem principal (i : C) :
    BoxRational.PSD (fun k l : J i => D.Q (atBlock i k) (atBlock i l)) := by
  have h : (Matrix.of fun j k => (D.Q j k : ℝ)).PosSemidef := by
    apply Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
    · ext j k
      simp [D.symm k j]
    · exact D.psd
  exact (h.submatrix (atBlock i)).dotProduct_mulVec_nonneg

def field (i : C) (k : J i) (h : Plane) : ℝ :=
  (D.b (atBlock i k) : ℝ) - ∑ l, (D.Q (atBlock i k) (.inl l) : ℝ) * h l

def block (i : C) : Block (J i) where
  Q k l := D.Q (atBlock i k) (atBlock i l)
  symm _ _ := D.symm _ _
  psd := D.principal i
  lo _ := 0
  hi k := D.u (atBlock i k)
  bounds _ := D.nonneg _
  p := D.field i
  affine k := by
    refine ⟨-D.Q (atBlock i k) (.inl 0), -D.Q (atBlock i k) (.inl 1),
      D.b (atBlock i k), fun h => ?_⟩
    simp [field, Fin.sum_univ_succ]
    ring
  c k := D.c (atBlock i k)

variable [∀ i, DecidableEq (J i)]

def limit (A : Job J) : Coord J → ℚ
  | .inl k => if k ∈ A.1 then D.u (.inl k) else 0
  | .inr ⟨i,k⟩ => if k ∈ A.2 i then D.u (atBlock i k) else 0

theorem limit_nonneg (A : Job J) : 0 ≤ D.limit A := by
  rintro (k|⟨i,k⟩) <;> simp only [limit, Pi.zero_apply] <;> split
  all_goals first | exact D.nonneg _ | exact le_rfl

def feasible (A : Job J) := Set.Icc (0 : Coord J → ℝ) (fun k => (D.limit A k : ℝ))

def charge (A : Job J) : ℚ :=
  (∑ k ∈ A.1, D.c (.inl k)) + ∑ i, ∑ k ∈ A.2 i, D.c (atBlock i k)

def total (A : Job J) (y : Coord J → ℝ) := BoxRational.cost D.Q D.b y + D.charge A

def hubCost (H : Finset (Fin 2)) (h : Plane) : ℝ :=
  (∑ k, h k * ((∑ l, (D.Q (.inl k) (.inl l) : ℝ) * h l) - 2 * D.b (.inl k))) +
  ((∑ k ∈ H, D.c (.inl k) : ℚ) : ℝ)

theorem feasible_iff (A : Job J) (h : Plane) (x : Private J) :
    join h x ∈ D.feasible A ↔
      (∀ k, h k ∈ Set.Icc 0 (if k ∈ A.1 then (D.u (.inl k) : ℝ) else 0)) ∧
      ∀ i, x i ∈ Set.Icc ((D.block i).lower (A.2 i)) ((D.block i).upper (A.2 i)) := by
  simp [feasible, Set.mem_Icc, Pi.le_def, Sum.forall, Sigma.forall,
    join, limit, block, Block.lower, Block.upper, atBlock, apply_ite (Rat.cast : ℚ → ℝ),
    forall_and, and_assoc, and_left_comm]

omit [∀ i, DecidableEq (J i)] in
private theorem private_row (h : Plane) (x : Private J) (i : C) (k : J i) :
    (∑ l, (D.Q (atBlock i k) l : ℝ) * join h x l) =
      (∑ t, (D.Q (atBlock i k) (.inl t) : ℝ) * h t) +
      ∑ l, (D.Q (atBlock i k) (atBlock i l) : ℝ) * x i l := by
  rw [Fintype.sum_sum_type, Fintype.sum_sigma]
  congr 1
  rw [sum_eq_single i]
  · rfl
  · intro j _ hji
    exact sum_eq_zero fun l _ => by
      change (D.Q (atBlock i k) (atBlock j l) : ℝ) * _ = 0
      rw [D.separated i j hji.symm, Rat.cast_zero, zero_mul]
  · simp

omit [∀ i, DecidableEq (J i)] in
private theorem cross (h : Plane) (x : Private J) :
    (∑ t, h t * ∑ i, ∑ k, (D.Q (.inl t) (atBlock i k) : ℝ) * x i k) =
      ∑ i, ∑ k, x i k * ∑ t, (D.Q (atBlock i k) (.inl t) : ℝ) * h t := by
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun k _ => sum_congr rfl fun t _ => ?_
  rw [D.symm]
  ring

omit [∀ i, DecidableEq (J i)] in
/-- Fixing the two hub values leaves independent private objectives with
field `b - Q_private,hub h`. The indicator charges remain in their own blocks. -/
theorem split_total (A : Job J) (h : Plane) (x : Private J) :
    D.total A (join h x) = D.hubCost A.1 h +
      ∑ i, (D.block i).objective h (A.2 i) (x i) := by
  unfold total BoxRational.cost
  rw [Fintype.sum_sum_type, Fintype.sum_sigma]
  have eh : (∑ k, join h x (.inl k) *
      ((∑ j, (D.Q (.inl k) j : ℝ) * join h x j) - 2 * (D.b (.inl k) : ℝ))) =
      (∑ k, h k * ((∑ l, (D.Q (.inl k) (.inl l) : ℝ) * h l) - 2 * D.b (.inl k))) +
      ∑ i, ∑ k, x i k * ∑ t, (D.Q (atBlock i k) (.inl t) : ℝ) * h t := by
    rw [← D.cross, ← sum_add_distrib]
    refine sum_congr rfl fun k _ => ?_
    rw [Fintype.sum_sum_type, Fintype.sum_sigma]
    simp only [join, Sum.elim_inl, Sum.elim_inr, atBlock]
    ring
  rw [eh]
  have ep (i : C) (k : J i) :
      x i k * (∑ t, (D.Q (atBlock i k) (.inl t) : ℝ) * h t) +
        join h x (atBlock i k) * ((∑ j, (D.Q (atBlock i k) j : ℝ) * join h x j) -
          2 * D.b (atBlock i k)) =
        x i k * ((∑ l, ((D.block i).Q k l : ℝ) * x i l) - 2 * (D.block i).p k h) := by
    rw [D.private_row]
    simp only [block, field, join, atBlock, Sum.elim_inr]
    ring
  simp only [hubCost, Block.objective, cost, charge, Rat.cast_add,
    Rat.cast_sum, sum_add_distrib, block, atBlock]
  rw [add_assoc, add_assoc]
  have eq := sum_congr (s₁ := univ) rfl fun i _ => sum_congr (s₁ := univ) rfl fun k _ => ep i k
  simp only [sum_add_distrib, atBlock, block] at eq
  linarith

end Model
end Minlp.ActivationCharts
