module

public import Minlp.ProvenAllocationProjection

@[expose] public section

/-!
# Shared opening decisions can strengthen every separate customer hull

Take r+1 customers and as many facilities, with unit demands and caps.
The reciprocal cost coefficient is r at a customer's favored facility
and one elsewhere. Opening a facility costs 2/r. At the half-open point
each individual customer can mix its favored singleton with the
complement, attaining the perspective optimum. Pooling all customers
gives a strict correction for every r > 1. For r = 2 it is 3/64.
-/

noncomputable section
namespace Minlp.AllocationProjection.Separation
open Finset Matrix EqualityDefect

variable {I : Type*} [Fintype I] [DecidableEq I] {r : ℝ}

def row (r : ℝ) (j i : I) := 1 + if i = j then r-1 else 0

def mass (r : ℝ) (j : I) (z : I → ℝ) := ∑ i, z i * row r j i

def fee (r : ℝ) (z : I → ℝ) := (2/r) * ∑ i, z i

def value (r : ℝ) (j : I) (z y : I → ℝ) := ∑ i, z i * ((row r j i)⁻¹ * y i ^ 2)

def total (r : ℝ) (z : I → ℝ) (y : I → I → ℝ) :=
  fee r z + ∑ j, value r j z (y j)

def Feasible (z : I → ℝ) (y : I → I → ℝ) :=
  (∀ i, 0 ≤ z i ∧ z i ≤ 1) ∧
    ∀ j, (∀ i, 0 ≤ y j i ∧ y j i ≤ 1) ∧ ∑ i, z i * y j i = 1

def anchor (_ : I) : ℝ := 1/2

def plan (r : ℝ) (j i : I) := row r j i / r

omit [Fintype I] in
private theorem row_bounds (h : 1 < r) (j i : I) : 1 ≤ row r j i ∧ row r j i ≤ r := by
  unfold row
  split <;> constructor <;> linarith

private def block (h : 1 < r) (j : I) (z : I → ℝ) (hz : ∀ i, 0 ≤ z i) : Quads I :=
  ⟨fun _ => 1,fun _ => 1,fun i => (row r j i)⁻¹,z,fun _ => one_pos,fun _ => zero_le_one,
    fun i => inv_pos.mpr (zero_lt_one.trans_le (row_bounds h j i).1),hz⟩

private theorem denom (h : 1 < r) (j : I) (z : I → ℝ) (hz : ∀ i, 0 ≤ z i) :
    (block h j z hz).denom = mass r j z := by
  simp [Quads.denom,Quads.weight,block,mass]

private theorem mass_eq (r : ℝ) (j : I) (z : I → ℝ) :
    mass r j z = (∑ i, z i) + z j*(r-1) := by
  simp [mass,row,mul_add,mul_ite,sum_add_distrib]

private theorem anchor_mass (card : (Fintype.card I : ℝ) = r+1) (j : I) :
    mass r j anchor = r := by
  rw [mass_eq]
  simp [anchor,card]
  ring

private theorem anchor_plan (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1) :
    Feasible (anchor : I → ℝ) (plan r) ∧
      total r (anchor : I → ℝ) (plan r) = 2*(r+1)/r := by
  have pos := zero_lt_one.trans h
  have nonneg (i : I) : 0 ≤ anchor i := by norm_num [anchor]
  have ident (j : I) : (block h j _ nonneg).share 1 = plan r j := by
    funext i
    rw [Quads.share,denom,anchor_mass card]
    simp [block,plan,div_eq_mul_inv,mul_comm]
  have hs (j : I) : 0 < (block h j _ nonneg).denom := by
    rwa [denom,anchor_mass card]
  constructor
  · refine ⟨fun i => by norm_num [anchor],fun j => ⟨fun i => ?_,?_⟩⟩
    · obtain ⟨lo,hi⟩ := row_bounds h j i
      exact ⟨div_nonneg (zero_le_one.trans lo) pos.le,(div_le_iff₀ pos).mpr (by simpa)⟩
    · have bal := (block h j _ nonneg).share_supply 1 (hs j)
      rw [ident] at bal
      simpa [Quads.supply,block] using bal
  · have val (j : I) : value r j anchor (plan r j) = 1/r := by
      have eq := (block h j _ nonneg).share_value 1 (hs j)
      rw [ident,denom,anchor_mass card,one_pow] at eq
      exact eq
    simp [total,val,fee,anchor,card]
    ring

/-- A true optimum for a binary opening vector, in physical units. -/
def IntegerPlan (r : ℝ) (j : I) (z x : I → ℝ) :=
  (∀ i, z i = 0 ∨ z i = 1) ∧ (∀ i, 0 ≤ x i ∧ x i ≤ z i) ∧
  (∑ i, x i) = 1 ∧ (∑ i, (row r j i)⁻¹ * x i ^ 2) = 1/r ∧
  ∀ u : I → ℝ, (∀ i, 0 ≤ u i ∧ u i ≤ z i) → (∑ i, u i) = 1 →
    1/r ≤ ∑ i, (row r j i)⁻¹ * u i ^ 2

private theorem binary_plan (h : 1 < r) (j : I) (z : I → ℝ)
    (hb : ∀ i, z i = 0 ∨ z i = 1) (m : mass r j z = r) :
    IntegerPlan r j z (fun i => z i * plan r j i) := by
  have hz (i : I) : 0 ≤ z i := by rcases hb i with h|h <;> simp [h]
  let Q := block h j z hz
  have den : Q.denom = r := (denom h j _ hz).trans m
  have share : Q.share 1 = plan r j := by
    funext i
    rw [Quads.share,den]
    simp [Q,block,plan,div_eq_mul_inv,mul_comm]
  obtain ⟨src,cost,best⟩ := Q.reciprocal_optimum hb (zero_le_one : (0:ℝ) ≤ 1)
    (den.symm ▸ zero_lt_one.trans h) (fun i => by simp [Q,block])
  rw [share] at src cost
  rw [den,one_pow] at cost best
  refine ⟨hb,?_,?_,cost,fun u hu bal => ?_⟩
  · simpa [Q,block,Quads.flow] using src.1
  · simpa [Q,block,Quads.flow] using src.2
  · rw [← best]
    exact Q.cost_le (by simpa [Q,block,Quads.source] using And.intro hu bal)

/-- The favored singleton and its complement have the same denominator.
Their midpoint realizes both the opening and the physical flow in the
perspective optimum, each with the same optimal customer cost. -/
theorem independent (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1) (j : I) :
    ∃ b c x y, IntegerPlan r j b x ∧ IntegerPlan r j c y ∧
      ∀ i, (b i + c i)/2 = anchor i ∧ (x i + y i)/2 = anchor i * plan r j i := by
  let b (i : I) : ℝ := if i = j then 1 else 0
  let c (i : I) := 1 - b i
  have first : mass r j b = r := by simp [mass_eq,b]
  have second : mass r j c = r := by simp [mass_eq,c,b,sum_sub_distrib,card]
  have hb (i) : b i = 0 ∨ b i = 1 := by unfold b; split <;> simp
  have hc (i) : c i = 0 ∨ c i = 1 := by rcases hb i with e|e <;> simp [c,e]
  refine ⟨b,c,_,_,binary_plan h j b hb first,binary_plan h j c hc second,fun i => ?_⟩
  unfold c anchor
  constructor <;> ring

private theorem bounds (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1)
    {z : I → ℝ} {y : I → I → ℝ} (ok : Feasible z y) (j : I) :
    0 < mass r j z ∧ mass r j z ≤ 2*r ∧ 1/mass r j z ≤ value r j z (y j) := by
  have nonneg (i) := (ok.1 i).1
  let Q := block h j z nonneg
  have feas : Q.feasible 1 (y j) := by
    refine ⟨⟨fun i => ((ok.2 j).1 i).1,fun i => ((ok.2 j).1 i).2⟩,?_⟩
    simpa [Q,block,Quads.supply] using (ok.2 j).2
  have pos := Q.denom_pos one_pos (Q.capacity feas)
  have lower := Q.reciprocal_bound pos feas.2
  rw [show Q.denom = mass r j z from denom h j _ nonneg,one_pow] at lower
  refine ⟨(denom h j _ nonneg) ▸ pos,?_,lower⟩
  calc
    _ ≤ mass r j (fun _ => 1) := sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_right (ok.1 i).2 (zero_le_one.trans (row_bounds h j i).1)
    _ = _ := by rw [mass_eq]; simp [card]; ring

/-- The shared diagonal is strictly positive. The rest of the Gram matrix
is a nonnegative multiple of the all-ones matrix. -/
def diagonalShare (r : ℝ) := (r-1)^2 / (2*r^3)

def curvature (r : ℝ) (I : Type*) [Fintype I] [DecidableEq I] :=
  gram (fun _ : I => (1:ℝ)^2/(r^2*(2*r))) (row r)

private theorem row_product (card : (Fintype.card I : ℝ) = r+1) (i k : I) :
    ∑ j, row r j i * row r j k = (if i = k then (r-1)^2 else 0) + (3*r-1) := by
  simp [row,add_mul,mul_add,ite_mul,mul_ite,sum_add_distrib,card]
  split <;> ring

theorem joint_diagonal (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1) :
    (curvature r I - diagonal (fun _ => diagonalShare r)).PosSemidef := by
  let e := fun _ : I => (1:ℝ)
  have same : curvature r I - diagonal (fun _ => diagonalShare r) =
      ((3*r-1)/(2*r^3)) • vecMulVec e e := by
    ext i k
    simp only [Matrix.sub_apply,curvature,gram,Matrix.sum_apply,Matrix.smul_apply,
      smul_eq_mul,Matrix.vecMulVec,Matrix.of_apply,← mul_sum,diagonal_apply,
      row_product card,e,diagonalShare]
    split <;> ring
  rw [same]
  have base : (vecMulVec e e).PosSemidef := by
    simpa only [star_trivial] using posSemidef_vecMulVec_self_star e
  have pos := zero_lt_one.trans h
  exact base.smul (div_nonneg (by linarith) (by positivity))

private theorem tangent (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1) (z : I → ℝ) :
    fee r z + (∑ j, (2*(1:ℝ)^2/r - 1^2*mass r j z/r^2)) = 2*(r+1)/r := by
  have pos := zero_lt_one.trans h
  simp only [fee,one_pow,one_mul,mul_one,sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul,
    card,← sum_div,mass_eq,sum_add_distrib,← sum_mul]
  field_simp
  ring

private theorem lower (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1)
    {z : I → ℝ} {y : I → I → ℝ} (ok : Feasible z y) :
    2*(r+1)/r + (z-anchor) ⬝ᵥ curvature r I *ᵥ (z-anchor) ≤ total r z y := by
  have pos := zero_lt_one.trans h
  have diff (j : I) : mass r j z - r = row r j ⬝ᵥ (z-anchor) := by
    conv_lhs => rhs; rw [← anchor_mass card j]
    simp only [mass,← sum_sub_distrib,dotProduct,Pi.sub_apply]
    exact sum_congr rfl fun _ _ => by ring
  have pool := pooled_reciprocal (row r) (z-anchor) (fun _ => 1) (fun _ => r)
    (fun j => mass r j z) (fun _ => 2*r) (fun _ => pos)
    (fun j => (bounds h card ok j).1) (fun j => (bounds h card ok j).2.1) diff
  rw [← tangent h card z,add_assoc]
  exact add_le_add_right (pool.trans (sum_le_sum fun j _ => by
    rw [one_pow]
    exact (bounds h card ok j).2.2)) _

/-- The half-open point attains the global perspective minimum. Together
with `independent`, this also proves exactness of that point for the
intersection of all separate customer hulls. -/
theorem perspective_optimum (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1) :
    Feasible (anchor : I → ℝ) (plan r) ∧
    total r (anchor : I → ℝ) (plan r) = 2*(r+1)/r ∧
    ∀ (z : I → ℝ) y, Feasible z y → 2*(r+1)/r ≤ total r z y := by
  obtain ⟨feas,val⟩ := anchor_plan h card
  refine ⟨feas,val,fun z y ok => ?_⟩
  apply le_trans _ (lower h card ok)
  apply le_add_of_nonneg_right
  have pos := zero_lt_one.trans h
  have psd : (curvature r I).PosSemidef := gram_psd (fun _ => by dsimp; positivity) _
  simpa only [star_trivial] using psd.dotProduct_mulVec_nonneg (z-anchor)

/-- The pooled cut is a strictly higher constant objective bound.
The diagonal term is constant because every anchor entry is one half. -/
theorem strict_strength (h : 1 < r) (card : (Fintype.card I : ℝ) = r+1) :
    0 < (r+1)*(r-1)^2/(8*r^3) ∧
    ∀ (z : I → ℝ) y, Feasible z y → (∀ i, z i = 0 ∨ z i = 1) →
      2*(r+1)/r + (r+1)*(r-1)^2/(8*r^3) ≤ total r z y := by
  have pos := zero_lt_one.trans h
  have gap := sub_pos.mpr h
  refine ⟨by positivity,fun z y ok hz => ?_⟩
  apply le_trans _ (lower h card ok)
  apply add_le_add_right
  apply le_trans _ (diagonal_correction (joint_diagonal h card) anchor z hz)
  refine le_of_eq ?_
  have affine (i : I) :
      diagonalShare r * ((1-2*anchor i)*z i + anchor i^2) = diagonalShare r / 4 := by
    unfold anchor
    ring
  simp only [affine,sum_const,card_univ,nsmul_eq_mul,card]
  unfold diagonalShare
  ring

end Minlp.AllocationProjection.Separation
