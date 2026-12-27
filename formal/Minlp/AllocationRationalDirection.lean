module

public import Minlp.AllocationSupport
public import Minlp.BoxRational

@[expose] public section

/-!
# Rational directions on allocation moments

A negative hypograph coefficient makes the support unbounded on any
nonempty domain. Otherwise setting each hypograph to its square maximizes
the direction at a given allocation. The resulting rational quadratic has
a symmetric matrix even when each observed edge occurs only once.
-/

namespace Minlp.AllocationSupport

open Finset

variable {V L : Type*} {E : V → V → Prop}

structure Direction (E : V → V → Prop) (L : Type*) where
  mean : V → ℚ
  edge : {p : V × V // E p.1 p.2} → ℚ
  square : L → ℚ

namespace Direction

variable [Fintype V] [Fintype L] [DecidableRel E] (D : Direction E L) (ℓ : L → V)

noncomputable def form : Moments ℝ L E →ₗ[ℝ] ℝ where
  toFun z := (∑ i, (D.mean i : ℝ) * z.1 i) + (∑ e, (D.edge e : ℝ) * z.2.1 e) +
    ∑ j, (D.square j : ℝ) * z.2.2 j
  map_add' x y := by simp [mul_add, sum_add_distrib]; ring
  map_smul' a x := by simp [mul_add, mul_sum, mul_left_comm]

/-- The atom with each hypograph tight. -/
noncomputable def tight (x : V → ℝ) : Moments ℝ L E := lift E x (fun j => x (ℓ j) ^ 2)

theorem tight_dominates (hs : ∀ j, 0 ≤ D.square j) {x : V → ℝ} {t : L → ℝ}
    (ht : ∀ j, t j ≤ x (ℓ j)^2) : D.form (lift E x t) ≤ D.form (tight ℓ x) := by
  apply add_le_add le_rfl
  exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (ht j) (Rat.cast_nonneg.mpr (hs j))

/-- Recession from a single feasible point; no graph restriction is required. -/
theorem unbounded {P : (V → ℝ) → Prop} (hne : ∃ x, P x) (hn : ∃ j, D.square j < 0)
    (β : ℝ) : ∃ z ∈ convexHull ℝ (atoms E ℓ P), β < D.form z := by
  classical
  obtain ⟨x, hx⟩ := hne
  obtain ⟨j, hj⟩ := hn
  have neg : (D.square j : ℝ) < 0 := by exact_mod_cast hj
  let z : Moments ℝ L E := tight ℓ x
  let a := max 0 ((β - D.form z + 1) / -(D.square j : ℝ))
  have ha : 0 ≤ a := le_max_left _ _
  have inc : β - D.form z + 1 ≤ a * -(D.square j : ℝ) :=
    (div_le_iff₀ (neg_pos.mpr neg)).mp (le_max_right _ _)
  let v : Moments ℝ L E := (0, 0, Pi.single j a)
  refine ⟨z - v, subset_convexHull ℝ _ ⟨x, fun k => x (ℓ k)^2 - (Pi.single j a : L → ℝ) k,
    hx, ?_, ?_⟩, ?_⟩
  · intro k
    apply sub_le_self
    simp only [Pi.single_apply]
    split <;> simp [ha]
  · simp [v, z, tight, lift, Pi.sub_def]
  have ev : D.form v = (D.square j : ℝ) * a := by simp [form, v, Pi.single_apply]
  rw [map_sub, ev]
  linarith

variable [DecidableEq V]

/-- Insert a list of weighted products into a square matrix. Products with
the same ordered endpoints contribute additively. -/
def products {I : Type*} [Fintype I] (p q : I → V) (w : I → ℚ) (i j : V) : ℚ :=
  ∑ k, if p k = i then (if q k = j then w k else 0) else 0

omit [Fintype L] [DecidableRel E] in
private theorem eval_products {I : Type*} [Fintype I] (p q : I → V) (w : I → ℚ)
    (x : V → ℝ) :
    (∑ i, x i * ∑ j, (products p q w i j : ℝ) * x j) =
      ∑ k, (w k : ℝ) * (x (p k) * x (q k)) := by
  simp only [products, Rat.cast_sum, sum_mul, mul_sum]
  simp_rw [sum_comm (s := univ (α := V)) (t := univ (α := I))]
  refine sum_congr rfl fun k _ => ?_
  simp [apply_ite, ite_mul, mul_left_comm]

def raw (i j : V) : ℚ :=
  products (fun e => e.val.1) (fun e => e.val.2) D.edge i j + products ℓ ℓ D.square i j

def matrix (i j : V) : ℚ := (D.raw ℓ i j + D.raw ℓ j i) / 2

theorem symmetric (i j : V) : D.matrix ℓ i j = D.matrix ℓ j i := by
  simp only [matrix, add_comm]

def linear (i : V) : ℚ := -D.mean i / 2

private theorem symmetrize (x : V → ℝ) :
    (∑ i, x i * ∑ j, (D.matrix ℓ i j : ℝ) * x j) =
      ∑ i, x i * ∑ j, (D.raw ℓ i j : ℝ) * x j := by
  have swap : (∑ i, x i * ∑ j, (D.raw ℓ j i : ℝ) * x j) =
      ∑ i, x i * ∑ j, (D.raw ℓ i j : ℝ) * x j := by
    simp only [mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  have h : (∑ i, x i * ∑ j, (D.matrix ℓ i j : ℝ) * x j) * 2 =
      (∑ i, x i * ∑ j, (D.raw ℓ i j : ℝ) * x j) + ∑ i, x i * ∑ j, (D.raw ℓ j i : ℝ) * x j := by
    simp only [mul_sum, sum_mul, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    simp only [matrix, Rat.cast_div, Rat.cast_add, Rat.cast_ofNat]
    ring
  rw [swap] at h
  linarith

/-- The rational quadratic used in every stationary system. -/
theorem cost_eq (x : V → ℝ) :
    BoxRational.cost (D.matrix ℓ) D.linear x = D.form (tight ℓ x) := by
  have lin : (∑ i, x i * (2 * (D.linear i : ℝ))) = -(∑ i, (D.mean i : ℝ) * x i) := by
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun i _ => ?_
    simp only [linear, Rat.cast_div, Rat.cast_neg, Rat.cast_ofNat]
    ring
  simp only [BoxRational.cost, mul_sub, sum_sub_distrib, lin, symmetrize]
  simp only [raw, Rat.cast_add, add_mul, sum_add_distrib, mul_add, eval_products,
    form, tight, lift, LinearMap.coe_mk, AddHom.coe_mk, sq]
  ring

end Direction
end Minlp.AllocationSupport
