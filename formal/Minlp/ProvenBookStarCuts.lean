module

public import Minlp.BandCuts
public import Minlp.BandPricing
public import Minlp.CubicMomentHull
public import Mathlib.Analysis.InnerProductSpace.Positive
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# Pricing and exporting the linearized book cuts

The fixed embedding supplies an affine function for each hub and page.
Its moment columns can come from an arbitrary relaxation point. Expanding
the scaled row identifies the coefficients used in the one-dimensional search.
The last two results justify the rounding allowance and the comparison with
the Shor relaxation for forms with an SPN decomposition.
-/

noncomputable section
namespace Minlp.BandCuts

open BandForms BandPricing

def Line.scale (l : Line) (a : ℝ) : Line := ⟨a * l.c, a * l.k⟩

def Page.scale (p : Page) (a : ℝ) : Page := {p with z := p.z.scale a}

private theorem scaled_square (r s : Line) (t u a b x : ℝ) :
    ((s.scale b).minus x (r.scale a)).sq t u =
      x^2 * a^2 * r.sq t u - 2 * x * a * b * r.cross s t t u + b^2 * s.sq t u := by
  simp only [Line.sq, Line.cross, Line.minus, Line.scale]
  ring

private theorem scaled_page (r s : Line) (p : Page) (t a b c x sign : ℝ) :
    (p.scale c).term ((s.scale b).minus x (r.scale a)) t sign =
      c^2 * p.z.sq p.y p.q + sign * (b * s.cross p.z t p.y p.v -
        x * a * r.cross p.z t p.y p.v) * c := by
  simp only [Page.scale, Page.term, Line.sq, Line.cross, Line.minus, Line.scale]
  ring

/-- The linearization of the two weighted squares gives the paper's
three normalized hub coefficients. -/
theorem hub_moments {A B C D : ℝ} (h : 0 < A ∧ A < B ∧ B < C ∧ C < D) :
    let f := ofThresholds A B C D h
    let μ := mean A B C D
    f.w₁ + f.w₂ = 1 ∧ f.w₁ * A + f.w₂ * C = μ ∧
      f.w₁ * A^2 + f.w₂ * C^2 = (A+C)*μ - A*C := by
  have hca : 0 < C - A := sub_pos.mpr (h.2.1.trans h.2.2.1)
  simp only [ofThresholds]
  refine ⟨?_, ?_, ?_⟩ <;> field_simp <;> ring

/-- The literal table for both center orientations. The complementary
hub, the constant hub and the second hub use the same page columns. -/
theorem literal_columns (p u m q v : ℝ) (rev flip : Bool) :
    let s := literal 1 rev
    let r := literal 1 (!rev)
    let z := literal 1 flip
    let t := if rev then 1-p else p
    let w := if rev then 1-2*p+u else u
    let cross := if rev then m-v else v
    r.sq p u = 1-2*t+w ∧ r.cross s p p u = t-w ∧ s.sq p u = w ∧
    r.cross z p m v = (if flip then 1-t-m+cross else m-cross) ∧
    (Line.mk 1 0).cross z p m v = (if flip then 1-m else m) ∧
    s.cross z p m v = (if flip then t-cross else cross) ∧
    z.sq m q = (if flip then 1-2*m+q else q) := by
  cases rev <;> cases flip <;> simp [Line.sq, Line.cross, literal] <;>
    (repeat' constructor) <;> ring

/-- Unscaled substitutions and moment columns for one fixed embedding.
Repeated or complemented leaves are allowed. -/
structure Embedding where
  f : Band ℝ
  r : Line
  s : Line
  t : ℝ
  u : ℝ
  page : Fin 4 → Page
  positive : ∀ j, 0 < (page j).z.sq (page j).y (page j).q

namespace Embedding
variable (E : Embedding)

def scaledRow (a b : ℝ) (g : Fin 4 → ℝ) :=
  row E.f (E.r.scale a) (E.s.scale b) E.t E.u
    ((E.page 0).scale (g 0)) ((E.page 1).scale (g 1))
    ((E.page 2).scale (g 2)) ((E.page 3).scale (g 3))

/-- The cross products are π and ρ, and the page square is σ.
The pages are ordered by the thresholds A, C, B and D. -/
def pricingRow : Row (Fin 4) ℝ where
  rr := (E.f.w₁ * E.f.A^2 + E.f.w₂ * E.f.C^2) * E.r.sq E.t E.u
  rs := -2 * (E.f.w₁ * E.f.A + E.f.w₂ * E.f.C) * E.r.cross E.s E.t E.t E.u
  ss := (E.f.w₁ + E.f.w₂) * E.s.sq E.t E.u
  u j := ![-E.f.w₁*E.f.A,-E.f.w₂*E.f.C,E.f.v₁*E.f.B,E.f.v₂*E.f.D] j *
    E.r.cross (E.page j).z E.t (E.page j).y (E.page j).v
  v j := ![E.f.w₁,E.f.w₂,-E.f.v₁,-E.f.v₂] j *
    E.s.cross (E.page j).z E.t (E.page j).y (E.page j).v
  d j := ![E.f.w₁,E.f.w₂,E.f.v₁,E.f.v₂] j * (E.page j).z.sq (E.page j).y (E.page j).q
  positive j := by
    refine mul_pos ?_ (E.positive j)
    obtain ⟨h₁,h₂,h₃,h₄⟩ := E.f.weights
    fin_cases j <;> simp [h₁,h₂,h₃,h₄]

/-- Identity at every LP point, without assuming the moment columns
agree with their graph values. -/
theorem value_eq_row (a b : ℝ) (g : Fin 4 → ℝ) :
    E.pricingRow.value a b g = E.scaledRow a b g := by
  simp [Row.value, Row.hub, pricingRow, scaledRow, row, Fin.sum_univ_succ,
    scaled_square, scaled_page]
  ring

/-- Minimizing the scaled linearization takes at most eleven candidates.
A negative minimum is equivalent to violation at arbitrary nonnegative scales. -/
theorem exact_pricing :
    E.pricingRow.candidates.card ≤ 11 ∧
    ∃ x ∈ E.pricingRow.candidates, x ∈ Set.Icc (0 : ℝ) 1 ∧
      (∀ j, 0 ≤ E.pricingRow.scales x j) ∧
      E.scaledRow (1-x) x (E.pricingRow.scales x) = E.pricingRow.price x ∧
      (∀ a b g, 0 ≤ a → 0 ≤ b → a + b = 1 → (∀ j, 0 ≤ g j) →
        E.pricingRow.price x ≤ E.scaledRow a b g) ∧
      (E.pricingRow.price x < 0 ↔
        ∃ a b g, 0 ≤ a ∧ 0 ≤ b ∧ (∀ j, 0 ≤ g j) ∧ E.scaledRow a b g < 0) := by
  simp_rw [← E.value_eq_row]
  obtain ⟨x,hx,hi,hg,he,hmin,hopt⟩ := E.pricingRow.pricing
  refine ⟨Row.four_pages, x, hx, hi, hg, he, hopt, ?_⟩
  rw [E.pricingRow.negative_iff]
  exact ⟨fun h => ⟨x,hi,h⟩, fun ⟨y,hy,h⟩ => (hmin y hy).trans_lt h⟩

end Embedding

/-- Rounding on the graph, followed by any increases in square columns
whose final coefficients are nonnegative. -/
theorem exported_row {ι : Type*} [Fintype ι] {a a' l u x y : ι → ℝ} {b b' : ℝ}
    (box : ∀ i, x i ∈ Set.Icc (l i) (u i))
    (graph : b ≤ ∑ i, a i * x i)
    (rounded : b' ≤ b + ∑ i, min ((a' i - a i) * l i) ((a' i - a i) * u i))
    (raised : ∀ i, y i = x i ∨ (x i ≤ y i ∧ 0 ≤ a' i)) :
    b' ≤ ∑ i, a' i * y i := by
  classical
  let endpt := fun i => if 0 ≤ a' i - a i then l i else u i
  have err (i : ι) : CubicMoment.Oriented (a' i - a i) (endpt i) (x i) := by
    dsimp [endpt]
    split
    · exact Or.inl ⟨by assumption, (box i).1⟩
    · exact Or.inr ⟨le_of_not_ge (by assumption), (box i).2⟩
  have slack (i : ι) : CubicMoment.Oriented (a' i) (x i) (y i) := by
    rcases raised i with eq | ⟨up, pos⟩
    · rw [eq]
      rcases le_total 0 (a' i) with h | h
      · exact Or.inl ⟨h, le_rfl⟩
      · exact Or.inr ⟨h, le_rfl⟩
    · exact Or.inl ⟨pos, up⟩
  refine rounded.trans (le_trans ?_ (CubicMoment.stored_row graph err slack))
  exact add_le_add le_rfl (Finset.sum_le_sum fun i _ => by
    dsimp [endpt]
    split
    · exact min_le_left _ _
    · exact min_le_right _ _)

open Matrix

/-- On the full Shor lift, every nonnegative scaling of a constant,
a box variable or its complement has nonnegative products with every
other such scaling. The constant column has index c. -/
theorem spn_implied {I J : Type*} [Fintype I] [Fintype J] [DecidableEq J]
    {P N : Matrix I I ℝ} (psd : P.PosSemidef) (nonneg : ∀ i j, 0 ≤ N i j)
    {M : Matrix J J ℝ} (shor : M.PosSemidef) (c : J) (unit : M c c = 1)
    (mc : ∀ i j, 0 ≤ M i j ∧ M i j ≤ M i c ∧ M i j ≤ M c j ∧ M i c + M c j ≤ 1 + M i j)
    (L : Matrix I J ℝ)
    (lit : ∀ i, ∃ (j : J) (a : ℝ) (flip : Bool), 0 ≤ a ∧
      L i = a • (if flip then Pi.single c 1 - Pi.single j 1 else Pi.single j 1)) :
    0 ≤ ((P + N) * (L * M * Lᴴ)).trace := by
  have products (i j : I) : 0 ≤ (L * M * Lᴴ) i j := by
    have cross : (L * M * Lᴴ) i j = L i ⬝ᵥ (M *ᵥ L j) := by
      rw [Matrix.mul_assoc]
      simp [Matrix.mul_apply, dotProduct, mulVec]
    obtain ⟨k, a, flip, ha, hi⟩ := lit i
    obtain ⟨l, b, rev, hb, hj⟩ := lit j
    rw [cross, hi, hj, mulVec_smul, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
    refine mul_nonneg ha (mul_nonneg hb ?_)
    obtain ⟨lo, ux, uy, diag⟩ := mc k l
    cases flip <;> cases rev <;>
      simp only [Bool.false_eq_true, ↓reduceIte, mulVec_sub, sub_dotProduct,
        dotProduct_sub, single_one_dotProduct, mulVec_single_one, col_apply, unit] <;>
      linarith
  rw [Matrix.add_mul, trace_add]
  refine add_nonneg ?_ ?_
  · obtain ⟨n, v, eq⟩ := posSemidef_iff_eq_sum_vecMulVec.mp
      (shor.mul_mul_conjTranspose_same L)
    rw [eq, Matrix.mul_sum, trace_sum]
    refine Finset.sum_nonneg fun i _ => ?_
    rw [mul_vecMulVec, trace_vecMulVec, dotProduct_comm]
    exact psd.dotProduct_mulVec_nonneg (v i)
  · simp only [trace, diag_apply, Matrix.mul_apply]
    exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
      mul_nonneg (nonneg i j) (products j i)

end Minlp.BandCuts
