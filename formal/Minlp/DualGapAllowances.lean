module

public import Minlp.DualGapSearch
public import Mathlib.Algebra.QuadraticDiscriminant
public import Mathlib.Analysis.Real.Sqrt

@[expose] public section

/-!
# Allowances and the optional row test for dual-gap budgets

The native feasibility and graph evaluation errors are premises. This file
derives the real box from a positive budget row, bounds the change on rounding,
and combines one affine constraint with the remaining quadratic cost.
-/

namespace Minlp.DualGap
open Matrix Finset
open scoped Matrix
open Minlp.Pedigree (quad quadratic_error)
noncomputable section

variable {n r : ℕ}

/-- Extract an upper bound for each coordinate, even when only a lower
bound and a positive affine budget are declared. -/
theorem budget_box {a y δ : Vec n} {γ D : ℝ} (ha : ∀ i, 0 < a i)
    (hδ : ∀ i, 0 ≤ δ i) (hl : ∀ i, -δ i ≤ y i) (hg : 0 ≤ γ) (h1 : γ < 1)
    (h : a ⬝ᵥ y ≤ D + γ * ∑ j, a j * |y j|) (i : Fin n) :
    y i ≤ ((D + 2 * γ * (a ⬝ᵥ δ)) / (1-γ) + ∑ j ∈ univ.erase i, a j * δ j) / a i := by
  have he : (∑ j, a j * |y j|) ≤ a ⬝ᵥ y + 2 * (a ⬝ᵥ δ) := by
    rw [dotProduct,dotProduct,mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro j _
    have hd := hδ j
    have hy : |y j| ≤ y j + 2 * δ j := by
      rw [abs_le]
      constructor
      · linarith [hl j]
      · linarith
    linarith only [mul_le_mul_of_nonneg_left hy (ha j).le]
  have hb : a ⬝ᵥ y ≤ (D + 2 * γ * (a ⬝ᵥ δ)) / (1-γ) := by
    apply (le_div_iff₀ (sub_pos.mpr h1)).mpr
    linarith only [h, mul_le_mul_of_nonneg_left he hg]
  have hrest : -(∑ j ∈ univ.erase i, a j * δ j) ≤ ∑ j ∈ univ.erase i, a j * y j := by
    rw [← sum_neg_distrib]
    apply sum_le_sum
    intro j _
    simpa only [mul_neg] using mul_le_mul_of_nonneg_left (hl j) (ha j).le
  rw [dotProduct, ← add_sum_erase _ _ (mem_univ i)] at hb
  apply (le_div_iff₀ (ha i)).mpr
  linarith only [hb,hrest]

def energyError (Q : Matrix (Fin n) (Fin n) ℝ) (τ : Vec n) :=
  ∑ i, ∑ j, |Q i j| * τ i * τ j

def shift (Q : Matrix (Fin n) (Fin n) ℝ) (b X τ : Vec n) :=
  2 * (∑ i, ∑ j, |Q i j| * τ i * X j) + energyError Q τ + ∑ i, |b i| * τ i

/-- The exact displacement bound for a polynomial of degree at most two.
No convexity hypothesis is used. -/
theorem displacement (Q : Matrix (Fin n) (Fin n) ℝ) (b : Vec n) (c : ℝ)
    (hs : ∀ i j, Q i j = Q j i) {x y X τ : Vec n}
    (h : ∀ i, |y i - x i| ≤ τ i) (hb : ∀ i, |x i| ≤ X i) :
    |(quad Q x + b ⬝ᵥ x + c) - (quad Q y + b ⬝ᵥ y + c)| ≤ shift Q b X τ := by
  have h1 := quadratic_error Q hs h
  have h2 := quadratic_error (-Q) (fun i j => congrArg Neg.neg (hs i j)) h
  have hneg (i j : Fin n) : (-Q) i j = -Q i j := rfl
  simp only [quad,neg_mulVec,dotProduct_neg,hneg,abs_neg] at h2
  have hq : |quad Q x - quad Q y| ≤
      2 * (∑ i, ∑ j, |Q i j| * τ i * |x j|) + energyError Q τ := by
    rw [abs_le]
    constructor
    · unfold quad energyError
      linarith only [h2]
    · exact h1
  have hlin : |b ⬝ᵥ x - b ⬝ᵥ y| ≤ ∑ i, |b i| * τ i := by
    rw [← dotProduct_sub, dotProduct]
    refine (abs_sum_le_sum_abs _ _).trans ?_
    apply sum_le_sum
    intro i _
    rw [abs_mul,Pi.sub_apply,abs_sub_comm]
    exact mul_le_mul_of_nonneg_left (h i) (abs_nonneg _)
  rw [add_sub_add_right_eq_sub, add_sub_add_comm]
  refine (abs_add_le _ _).trans <| add_le_add (hq.trans ?_) hlin
  refine add_le_add_left (mul_le_mul_of_nonneg_left (sum_le_sum ?_) two_pos.le) _
  intro i _
  apply sum_le_sum
  intro j _
  exact mul_le_mul_of_nonneg_left (hb j) (mul_nonneg (abs_nonneg _) ((abs_nonneg _).trans (h i)))

theorem shift_upper {activity threshold native error D gy gx : ℝ}
    (h : activity ≤ threshold + native) (e : |gy - activity| ≤ error)
    (d : |gx - gy| ≤ D) :
    gx ≤ threshold + (native + error + D) := by
  linarith only [h,(abs_le.mp e).2,(abs_le.mp d).2]

/-- A reported objective z can be the direct evaluation or the epigraph
carrier. The error at y includes the epigraph tolerance in the latter case.
Each extra row has been oriented as a polynomial bounded above. Its right
side includes the native and evaluation errors but no rounding error yet. -/
theorem Trace.paid_of_rounding {B : Budget n r} {P : Proposal B} {T Δ z ε : ℝ}
    {L : Finset (Tuple n)} {x : Tuple n} {X y τ : Vec n}
    {ι : Type*} (Q : ι → Matrix (Fin n) (Fin n) ℝ) (b : ι → Vec n) (rhs : ι → ℝ)
    (tr : Trace P (fun p => ∀ j, quad (Q j) (realTuple p) + b j ⬝ᵥ realTuple p ≤
        rhs j + shift (Q j) (b j) X τ) T Δ L 0 0)
    (sym : ∀ j i k, Q j i k = Q j k i)
    (rounded : ∀ i, |y i - realTuple x i| ≤ τ i)
    (hb : B.inBox (realTuple x)) (hX : ∀ i, |realTuple x i| ≤ X i)
    (ha : ∀ j, B.d j + ∑ i, |B.A j i| * τ i ≤ (B.A *ᵥ y) j)
    (hr : ∀ j, quad (Q j) y + b j ⬝ᵥ y ≤ rhs j)
    (ho : B.obj y ≤ z + ε) (hd : ε + shift B.Q B.b X τ ≤ Δ) :
    capped B T Δ L - Δ ≤ z := by
  apply tr.paid (x := x)
  intro _
  refine ⟨⟨hb, ?_, ?_⟩, ?_⟩
  · intro j
    have hh : (B.A *ᵥ y) j - (B.A *ᵥ realTuple x) j ≤ ∑ i, |B.A j i| * τ i := by
      rw [← Pi.sub_apply, ← mulVec_sub]
      apply (le_abs_self _).trans
      change |∑ i, B.A j i * (y - realTuple x) i| ≤ _
      refine (abs_sum_le_sum_abs _ _).trans ?_
      apply sum_le_sum
      intro i _
      rw [abs_mul, Pi.sub_apply]
      exact mul_le_mul_of_nonneg_left (rounded i) (abs_nonneg _)
    linarith only [ha j, hh]
  · intro j
    have h := displacement (Q j) (b j) 0 (sym j) rounded hX
    linarith only [(abs_le.mp h).2,hr j]
  · have hs : ∀ i j, B.Q i j = B.Q j i := fun i j => congrArg (fun M => M j i) B.symmetric
    have h := displacement B.Q B.b B.c hs rounded hX
    unfold Budget.obj at ho ⊢
    linarith only [(abs_le.mp h).2,ho,hd]

theorem carrier_range {m κ A β z T fy : ℝ} (hb : 0 ≤ β) (h1 : β < 1)
    (hm : m ≤ fy) (hg : fy ≤ z + κ + (A + β * |z|)) (hz : z ≤ T) :
    let Z := max |T| (max 0 (κ+A-m) / (1-β))
    |z| ≤ Z ∧ fy ≤ T + κ + (A + β * Z) := by
  intro Z
  have hh : |z| ≤ Z := by
    rcases le_total 0 z with hn|hn
    · rw [abs_of_nonneg hn]
      exact hz.trans ((le_abs_self T).trans (le_max_left _ _))
    · rw [abs_of_nonpos hn] at hg ⊢
      apply le_trans _ (le_max_right _ _)
      apply (le_div_iff₀ (sub_pos.mpr h1)).mpr
      exact le_trans (by linarith only [hm,hg]) (le_max_right (0 : ℝ) (κ+A-m))
  exact ⟨hh, by linarith only [hz,hg,mul_le_mul_of_nonneg_left hh hb]⟩

namespace Budget
variable (B : Budget n r)

theorem nonneg (v : Vec n) : 0 ≤ quad B.Q v := by
  rw [B.squares]
  exact sum_nonneg fun i _ => mul_nonneg (B.pivot i).le (sq_nonneg _)

theorem expand_energy (y v : Vec n) (t : ℝ) :
    quad B.Q (y + t • v) =
      quad B.Q v * (t*t) + (2 * (v ⬝ᵥ B.Q *ᵥ y)) * t + quad B.Q y := by
  have h : y ⬝ᵥ B.Q *ᵥ v = v ⬝ᵥ B.Q *ᵥ y := by
    rw [← dotProduct_transpose_mulVec, B.symmetric]
  simp only [quad,mulVec_add,mulVec_smul,add_dotProduct,dotProduct_add,smul_dotProduct,
    dotProduct_smul,smul_eq_mul,h]
  ring

/-- Along the rounding segment the discriminant is nonpositive for any
independently certified global lower bound, even a non-tight one. -/
theorem objective_shift {x y τ : Vec n} {m F : ℝ} (hm : ∀ z, m ≤ B.obj z)
    (hf : B.obj y ≤ F) (h : ∀ i, |x i - y i| ≤ τ i) :
    |B.obj x - B.obj y| ≤
      2 * Real.sqrt ((F-m) * energyError B.Q τ) + energyError B.Q τ := by
  let v := x - y
  let d := 2 * (v ⬝ᵥ B.Q *ᵥ y) + B.b ⬝ᵥ v
  have he (t : ℝ) : B.obj (y + t • v) = quad B.Q v * (t*t) + d*t + B.obj y := by
    unfold obj d
    rw [B.expand_energy, dotProduct_add,dotProduct_smul,smul_eq_mul]
    ring
  have hD : discrim (quad B.Q v) d (B.obj y - m) ≤ 0 := by
    apply discrim_le_zero
    intro t
    linarith only [he t,hm (y+t • v)]
  have hE : quad B.Q v ≤ energyError B.Q τ := by
    simp only [quad,dotProduct,mulVec,mul_sum,energyError]
    apply sum_le_sum
    intro i _
    apply sum_le_sum
    intro j _
    refine (le_abs_self _).trans ?_
    rw [abs_mul,abs_mul,mul_comm, mul_right_comm]
    have hi : |v i| ≤ τ i := h i
    have hj : |v j| ≤ τ j := h j
    exact mul_le_mul (mul_le_mul_of_nonneg_left hi (abs_nonneg _)) hj
      (abs_nonneg _) (mul_nonneg (abs_nonneg _) ((abs_nonneg _).trans hi))
  have hq := B.nonneg v
  have hs : d^2 ≤ 4 * ((F-m) * energyError B.Q τ) := by
    unfold discrim at hD
    linarith only [hD, mul_le_mul (sub_le_sub_right hf m) hE hq (sub_nonneg.mpr ((hm y).trans hf))]
  have hd := Real.abs_le_sqrt hs
  rw [Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 4),show Real.sqrt 4 = 2 by
    rw [Real.sqrt_eq_iff_eq_sq (by norm_num) (by norm_num)]
    norm_num] at hd
  have e := he 1
  rw [one_smul, show y + v = x from add_sub_cancel _ _] at e
  rw [abs_le]
  constructor <;> linarith only [e,hq,hE,(abs_le.mp hd).1,(abs_le.mp hd).2]

theorem cauchy (u d : Vec n) (hv : 0 < quad B.Q u) :
    (d ⬝ᵥ B.Q *ᵥ u) ^ 2 / quad B.Q u ≤ quad B.Q d := by
  have hd : discrim (quad B.Q d) (2 * (d ⬝ᵥ B.Q *ᵥ u)) (quad B.Q u) ≤ 0 := by
    apply discrim_le_zero
    intro t
    rw [← B.expand_energy]
    exact B.nonneg _
  apply (div_le_iff₀ hv).mpr
  unfold discrim at hd
  linarith only [hd]

end Budget

/-- Optimal extra cost forced by a single relaxed side. -/
def rowFloor (α v ω : ℝ) :=
  if α ≤ ω*v/2 then α^2/v else ω*α - ω^2*v/4

theorem rowFloor_min {α v ω : ℝ} (hv : 0 < v) :
    IsLeast {m : ℝ | ∃ w, 0 ≤ α + w ∧ m = w^2/v + ω*(α+w)} (rowFloor α v ω) := by
  unfold rowFloor
  split
  · next h =>
    refine ⟨⟨-α, by linarith, by ring⟩, ?_⟩
    rintro _ ⟨w,hw,rfl⟩
    have hp := mul_nonneg hw (show 0 ≤ w - α + ω*v by linarith only [hw,h])
    field_simp
    linarith only [hp]
  · next h =>
    refine ⟨⟨-ω*v/2, by linarith, by field_simp; ring⟩, ?_⟩
    rintro _ ⟨w,_,rfl⟩
    field_simp
    linarith only [sq_nonneg (2*w+ω*v)]

/-- The fixed coordinates are K. A free-block linear solve gives u, supported
on the remaining coordinates, with (Q u)ᵢ = aᵢ there. The free components
of the gradient vanish at x₀. No inverse of the principal block is needed. -/
theorem Proposal.row_test {B : Budget n r} (P : Proposal B) (K : Finset (Fin n))
    (j : Fin r) (x₀ u x : Vec n) (fixed : ∀ i ∈ K, x i = x₀ i)
    (stationary : ∀ i ∉ K, (B.Q *ᵥ (x₀ - P.center)) i = 0)
    (solve : ∀ i ∉ K, (B.Q *ᵥ u) i = B.A j i)
    (hv : 0 < quad B.Q u) (hb : B.inBox x) (hs : B.side x) :
    P.value + quad B.Q (x₀ - P.center) + (∑ i ∈ K, B.boundCost i (x₀ i)) +
      rowFloor ((B.A *ᵥ x₀) j - B.d j) (quad B.Q u) (B.ω j) ≤ B.obj x := by
  let d := x - x₀
  have he : d ⬝ᵥ B.Q *ᵥ (x₀-P.center) = 0 := by
    apply sum_eq_zero
    intro i _
    by_cases h : i ∈ K
    · simp [d, fixed i h]
    · rw [stationary i h, mul_zero]
  have hq : quad B.Q (x - P.center) = quad B.Q (x₀ - P.center) + quad B.Q d := by
    have h := B.expand_energy (x₀-P.center) d 1
    rw [one_smul,he, show x₀ - P.center + d = x - P.center by
      unfold d
      abel] at h
    linarith only [h]
  have hw : d ⬝ᵥ B.Q *ᵥ u = (B.A *ᵥ x) j - (B.A *ᵥ x₀) j := by
    rw [← Pi.sub_apply, ← mulVec_sub]
    change d ⬝ᵥ B.Q *ᵥ u = B.A j ⬝ᵥ d
    rw [dotProduct_comm (B.A j)]
    apply sum_congr rfl
    intro i _
    by_cases h : i ∈ K
    · simp [d, fixed i h]
    · rw [solve i h]
  have hr : B.ω j * ((B.A *ᵥ x) j - B.d j) ≤ B.rowCost x := by
    unfold Budget.rowCost dotProduct
    apply single_le_sum _ (mem_univ j)
    exact fun k _ => mul_nonneg (B.rows k) (sub_nonneg.mpr (hs k))
  have hh : (∑ i ∈ K, B.boundCost i (x₀ i)) ≤ ∑ i, B.boundCost i (x i) := by
    refine le_trans (le_of_eq (sum_congr rfl fun i hi =>
      congrArg (B.boundCost i) (fixed i hi).symm)) ?_
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun i _ _ => B.bound_nonneg hb i)
  have hw' : (B.A *ᵥ x₀) j - B.d j + d ⬝ᵥ B.Q *ᵥ u = (B.A *ᵥ x) j - B.d j := by
    rw [hw]
    ring
  have hl := (rowFloor_min (α := (B.A *ᵥ x₀) j - B.d j) (ω := B.ω j) hv).2
    (show (d ⬝ᵥ B.Q *ᵥ u)^2 / quad B.Q u + B.ω j * ((B.A *ᵥ x) j - B.d j) ∈ _
      from ⟨d ⬝ᵥ B.Q *ᵥ u, hw'.symm ▸ sub_nonneg.mpr (hs j), by rw [hw']⟩)
  rw [P.identity, hq, Budget.slack]
  linarith only [hl, B.cauchy u d hv, hr, hh]

end
end Minlp.DualGap
