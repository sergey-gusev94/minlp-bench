module

public import Minlp.BudgetGap

@[expose] public section

/-!
# Full moment conditions for the eight-leaf example

The extra coordinate of the Shor matrix is the constant one. Thus
a vector represents an arbitrary affine function and the bilinear form
is the moment of a product of two affine functions. A principal block
contains the first and second moments on a coordinate projection.
-/

noncomputable section
namespace Minlp.BudgetGap

open Finset Matrix

abbrev H := Option Coord
abbrev Form := H → ℝ
abbrev Moments := Matrix H H ℝ

def hom (z : Point) : Form := fun j => j.elim 1 z
def lift (z : Point) : Moments := vecMulVec (hom z) (hom z)
def valid (a : Form) := ∀ z, feasible z → 0 ≤ a ⬝ᵥ hom z

def coeff (a b c d : ℝ) : Form
  | none => a
  | some none => b
  | some (some none) => c
  | some (some (some _)) => d

theorem coeff_eval (a b c d : ℝ) (v : Form) :
    coeff a b c d ⬝ᵥ v =
      a*v none + b*v (some center) + c*v (some special) + d*∑ i, v (some (leaf i)) := by
  simp only [dotProduct,Fintype.sum_option,coeff,center,special,leaf,← mul_sum]
  ring

def budget := coeff (-3) (-1) 1 1
def firstSquare := coeff (-1/8) (-1/2) 1 0
def secondSquare := coeff (-1/2) 1 0 0

theorem budget_value (z : Point) :
    budget ⬝ᵥ hom z = z special + (∑ i, z (leaf i)) - (3+z center) := by
  simp only [budget,coeff_eval,hom,Option.elim_none,Option.elim_some]
  ring

def gMoment (R : Moments) :=
  3 * R none none + R (some center) (some center) - R (some special) (some special) -
    ∑ i, R (some (leaf i)) (some (leaf i))

def value (R : Moments) :=
  gMoment R + (firstSquare ⬝ᵥ R *ᵥ firstSquare)/2 + (secondSquare ⬝ᵥ R *ᵥ secondSquare)/2

/-- Keep the constant row and column when restricting a moment matrix. -/
def index (S : Finset Coord) : Option ↥S → H := Option.map Subtype.val
def block (S : Finset Coord) (R : Moments) := R.submatrix (index S) (index S)

def projected (S : Finset Coord) :=
  convexHull ℝ ((fun z => block S (lift z)) '' {z | feasible z})

structure Relaxed (R : Moments) : Prop where
  unit : R none none = 1
  shor : R.PosSemidef
  products : ∀ a b : Form, valid a → valid b → 0 ≤ a ⬝ᵥ R *ᵥ b
  equality : ∀ a : Form, a ⬝ᵥ R *ᵥ budget = 0
  localHull : ∀ S : Finset Coord, S.card ≤ 3 → block S R ∈ projected S
  square : 0 ≤ gMoment R

/-- Dot products with an outer product split into two factors. -/
theorem outer_eval (m a b : Form) :
    a ⬝ᵥ vecMulVec m m *ᵥ b = (a ⬝ᵥ m) * (b ⬝ᵥ m) := by
  have e : vecMulVec m m *ᵥ b = (b ⬝ᵥ m) • m := by
    rw [vecMulVec_mulVec,dotProduct_comm]
    ext i
    simp [mul_comm]
  rw [e,dotProduct_smul,smul_eq_mul,mul_comm]

theorem g_lift (z : Point) : gMoment (lift z) = g z := by
  simp [gMoment,g,lift,vecMulVec_apply,hom,sq]

theorem value_lift (z : Point) : value (lift z) = q z := by
  rw [value,q,g_lift,lift,outer_eval,outer_eval]
  simp only [firstSquare,secondSquare,coeff_eval,hom,Option.elim_none,Option.elim_some,penalty]
  ring

theorem lift_relaxed {z : Point} (hz : feasible z) : Relaxed (lift z) := by
  refine ⟨by simp [lift,vecMulVec_apply,hom],?_,?_,?_,?_,by rw [g_lift]; exact budget_square hz⟩
  · simpa only [lift,star_trivial] using posSemidef_vecMulVec_self_star (hom z)
  · intro a b ha hb
    rw [lift,outer_eval]
    exact mul_nonneg (ha z hz) (hb z hz)
  · intro a
    rw [lift,outer_eval,budget_value,hz.2,sub_self,mul_zero]
  · intro S _
    exact subset_convexHull ℝ _ ⟨z,hz,rfl⟩

theorem relaxed_lower {R : Moments} (h : Relaxed R) : 0 ≤ value R := by
  have ht (a : Form) : 0 ≤ a ⬝ᵥ R *ᵥ a := by
    simpa only [star_trivial] using h.shor.dotProduct_mulVec_nonneg a
  unfold value
  linarith only [ht firstSquare,ht secondSquare,h.square]

theorem value_linear (M N : Moments) (a b : ℝ) :
    value (a • M + b • N) = a * value M + b * value N := by
  simp only [value,gMoment,Matrix.add_apply,Matrix.smul_apply,add_mulVec,smul_mulVec,
    dotProduct_add,dotProduct_smul,smul_eq_mul,sum_add_distrib,← mul_sum]
  ring

/-- The exact inequality holds on the entire true moment hull. -/
theorem hull_lower {R : Moments} (h : R ∈ convexHull ℝ (lift '' {z | feasible z})) :
    1/160 ≤ value R := by
  have hc : Convex ℝ {X | 1/160 ≤ value X} := by
    intro X hx Y hy a b ha hb hab
    change 1/160 ≤ value (a • X + b • Y)
    rw [value_linear]
    change 1/160 ≤ value X at hx
    change 1/160 ≤ value Y at hy
    linarith only [hab,mul_le_mul_of_nonneg_left hx ha,mul_le_mul_of_nonneg_left hy hb]
  refine convexHull_min ?_ hc h
  rintro _ ⟨z,hz,rfl⟩
  exact (exact_lower hz).trans (value_lift z).ge

end Minlp.BudgetGap
