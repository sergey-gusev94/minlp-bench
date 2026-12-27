module

public import Minlp.EqualityDefect
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow

@[expose] public section

/-!
# Degree-four certificates for the equality-defect bounds

The box part of the certificate in Supplement B is a sum of nonnegative
multiples of affine squares times at most two of the original bound literals.
The identities below hold at every displacement, including infeasible ones.
-/

noncomputable section
namespace Minlp.EqualityDefect
open Matrix

variable {I J K : Type*} [Fintype I] [Fintype J] [Fintype K] {l u : I → ℝ}

/-- A missing factor denotes the constant one. -/
def literal (l u : I → ℝ) : Option (I × Bool) → (I → ℝ) → ℝ
  | none, _ => 1
  | some (i, true), d => d i - l i
  | some (i, false), d => u i - d i

/-- A subcone of the degree-four preordering of the box. Two equal
literals give a square, so a repeated factor needs no extra generator. -/
inductive Box4 (l u : I → ℝ) : ((I → ℝ) → ℝ) → Prop where
  | zero : Box4 l u (fun _ => 0)
  | term (a : ℝ) (v : I → ℝ) (i j : Option (I × Bool)) :
      Box4 l u (fun d => (a + v ⬝ᵥ d)^2 * literal l u i d * literal l u j d)
  | scale {f : (I → ℝ) → ℝ} {c : ℝ} (hc : 0 ≤ c) (hf : Box4 l u f) :
      Box4 l u (fun d => c * f d)
  | add {f g : (I → ℝ) → ℝ} (hf : Box4 l u f) (hg : Box4 l u g) :
      Box4 l u (fun d => f d + g d)

namespace Box4

theorem nonneg {f : (I → ℝ) → ℝ} (h : Box4 l u f) {d : I → ℝ} (hl : l ≤ d) (hu : d ≤ u) :
    0 ≤ f d := by
  have valid (x : Option (I × Bool)) : 0 ≤ literal l u x d := by
    match x with
    | none => exact zero_le_one
    | some (i,true) => exact sub_nonneg.mpr (hl i)
    | some (i,false) => exact sub_nonneg.mpr (hu i)
  induction h with
  | zero => exact le_rfl
  | term _ _ i j => exact mul_nonneg (mul_nonneg (sq_nonneg _) (valid i)) (valid j)
  | scale hc _ ih => exact mul_nonneg hc ih
  | add _ _ i j => exact add_nonneg i j

theorem sum {T : Type*} (s : Finset T) (f : T → (I → ℝ) → ℝ)
    (hf : ∀ t, Box4 l u (f t)) : Box4 l u (fun d => ∑ t ∈ s, f t d) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using (zero (l := l) (u := u))
  | @insert t s ht ih =>
    simp only [Finset.sum_insert ht]
    exact (hf t).add ih

private theorem expand (hle : l ≤ u) (f : (I → ℝ) → ℝ)
    (hf : ∀ i, Box4 l u (fun d => f d * literal l u i d))
    (c : ℝ) (v : I → ℝ) (h : ∀ d, l ≤ d → d ≤ u → 0 ≤ c + v ⬝ᵥ d) :
    Box4 l u (fun d => f d * (c + v ⬝ᵥ d)) := by
  obtain ⟨b,hb,eq⟩ := affine_literals l u v c hle h
  have lit (i : I) : Box4 l u (fun d =>
      |v i| * (f d * (if 0 ≤ v i then d i - l i else u i - d i))) := by
    apply scale (abs_nonneg _)
    by_cases hi : 0 ≤ v i
    · simpa [literal,hi] using hf (some (i,true))
    · simpa [literal,hi] using hf (some (i,false))
  have hc : Box4 l u (fun d => b * f d) := scale hb (by simpa [literal] using hf none)
  convert hc.add (sum Finset.univ _ lit) using 1
  funext d
  rw [eq, mul_add, Finset.mul_sum, mul_comm (f d) b]
  exact congrArg (b * f d + ·) (Finset.sum_congr rfl fun i _ => mul_left_comm ..)

/-- Two nonnegative affine factors can be expanded separately, even on
a box with some fixed coordinates. -/
theorem affine_product (hle : l ≤ u) (v : I → ℝ) (c : ℝ) (b : I → ℝ)
    (h : ∀ d, l ≤ d → d ≤ u → |b ⬝ᵥ d| ≤ c) :
    Box4 l u (fun d => (v ⬝ᵥ d)^2 * (c - b ⬝ᵥ d) * (c + b ⬝ᵥ d)) := by
  refine expand hle _ (fun i => ?_) _ _ (fun d hd he => by linarith [(abs_le.mp (h d hd he)).1])
  have ht := expand hle (fun d => (v ⬝ᵥ d)^2 * literal l u i d)
    (fun j => by simpa using term (l := l) (u := u) 0 v i j) c (-b)
    (fun d hd he => by rw [neg_dotProduct]; linarith [(abs_le.mp (h d hd he)).2])
  simpa only [neg_dotProduct, ← sub_eq_add_neg, mul_right_comm _ (literal l u i _)] using ht

theorem split_gap (hle : l ≤ u) (b c : I → ℝ) {α β rb rc : ℝ} (ha : 0 ≤ α) (hb : 0 ≤ β)
    (hrb : ∀ d, l ≤ d → d ≤ u → |b ⬝ᵥ d| ≤ rb)
    (hrc : ∀ d, l ≤ d → d ≤ u → |c ⬝ᵥ d| ≤ rc) :
    Box4 l u (fun d => α * rc^2 * (b ⬝ᵥ d)^2 + β * rb^2 * (c ⬝ᵥ d)^2 -
      (α + β) * ((b ⬝ᵥ d) * (c ⬝ᵥ d))^2) := by
  convert (scale ha (affine_product hle b rc c hrc)).add
    (scale hb (affine_product hle c rb b hrb)) using 1
  funext d
  ring

end Box4

/-- Every linear combination of remainders sharing a linear factor
retains that factor. Row scales may be absorbed into the other vectors. -/
theorem common_factor (v : J → ℝ) (b : I → ℝ) (c : J → I → ℝ) (d : I → ℝ) :
    v ⬝ᵥ (fun j => (b ⬝ᵥ d) * (c j ⬝ᵥ d)) =
      (b ⬝ᵥ d) * ((∑ j, v j • c j) ⬝ᵥ d) := by
  rw [sum_dotProduct, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [smul_dotProduct, smul_eq_mul, mul_left_comm]

/-- The factorization is an identity for all displacements. Only the
two radius estimates need to hold on the box. -/
theorem factorable_preordering (hle : l ≤ u) {α β rb rc : K → ℝ} {b c : K → I → ℝ}
    {v : K → J → ℝ} {q : (I → ℝ) → J → ℝ} (ha : 0 ≤ α) (hb : 0 ≤ β)
    (hfac : ∀ d k, v k ⬝ᵥ q d = (b k ⬝ᵥ d) * (c k ⬝ᵥ d))
    (hrb : ∀ k d, l ≤ d → d ≤ u → |b k ⬝ᵥ d| ≤ rb k)
    (hrc : ∀ k d, l ≤ d → d ≤ u → |c k ⬝ᵥ d| ≤ rc k) :
    Box4 l u (fun d => d ⬝ᵥ majorant α β rb rc b c *ᵥ d -
      q d ⬝ᵥ gram (α + β) v *ᵥ q d) := by
  convert Box4.sum Finset.univ _ (fun k => Box4.split_gap hle (b k) (c k)
    (ha k) (hb k) (hrb k) (hrc k)) using 1
  funext d
  simp only [majorant, add_mulVec, dotProduct_add, gram_value, Finset.sum_sub_distrib,
    Finset.sum_add_distrib, Pi.add_apply, hfac]

/-- Scaled coordinate products include square rows and shared inputs. -/
theorem product_preordering [DecidableEq I] [DecidableEq J] (hle : l ≤ u)
    {α β scale : J → ℝ} {i k : J → I} {r : I → ℝ} {q : (I → ℝ) → J → ℝ}
    (ha : 0 ≤ α) (hb : 0 ≤ β)
    (hfac : ∀ d j, q d j = -(scale j * d (i j) * d (k j)))
    (hr : ∀ d, l ≤ d → d ≤ u → ∀ t, |d t| ≤ r t) :
    Box4 l u (fun d => d ⬝ᵥ diagonal (diagonalEntries α β scale i k r) *ᵥ d -
      q d ⬝ᵥ diagonal (α + β) *ᵥ q d) := by
  have rad (t : I) (d : I → ℝ) (hd : l ≤ d) (he : d ≤ u) :
      |Pi.single t (1 : ℝ) ⬝ᵥ d| ≤ r t := by
    simpa [single_dotProduct] using hr d hd he t
  convert Box4.sum Finset.univ _ (fun j => Box4.split_gap hle _ _
    (mul_nonneg (ha j) (sq_nonneg (scale j))) (mul_nonneg (hb j) (sq_nonneg (scale j)))
    (rad (i j)) (rad (k j))) using 1
  funext d
  simp only [single_dotProduct, one_mul]
  simp only [dotProduct, mulVec_diagonal, Pi.add_apply, diagonalEntries]
  conv_lhs => lhs; simp only [Finset.sum_mul, Finset.mul_sum]; rw [Finset.sum_comm]
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [add_mul, mul_add, ite_mul, mul_ite, mul_zero, zero_mul, Finset.sum_add_distrib,
    Finset.sum_ite_eq, Finset.mem_univ, ite_true, hfac]
  ring

namespace Data
variable (m : Data I J) (W : Matrix J J ℝ) (N : Matrix I I ℝ)

/-- Subtract the selected equalities with the explicit quadratic multiplier.
The Lagrangian already includes the constant row multipliers. -/
def remainderAfterRows (bound : (I → ℝ) → ℝ) (d : I → ℝ) : ℝ :=
  2 * (m.lagrangian d - bound d) -
    m.rows d ⬝ᵥ W *ᵥ (m.h₀ + m.remainder d - m.jac *ᵥ d)

/-- Recover the full identity for the objective with the two types of
row multipliers. The signs of the inequality multipliers are needed only
when using the identity as a lower bound. -/
theorem objective_gap {T : Type*} [Fintype T]
    (bound : (I → ℝ) → ℝ) (d : I → ℝ) (f : ℝ) (lam g : K → ℝ) (nu a : T → ℝ)
    (hL : m.lagrangian d = f + lam ⬝ᵥ g + nu ⬝ᵥ a) :
    2 * (f - bound d) =
      m.remainderAfterRows W bound d + m.rows d ⬝ᵥ W *ᵥ (m.h₀ + m.remainder d - m.jac *ᵥ d)
      - 2 * (lam ⬝ᵥ g) - 2 * (nu ⬝ᵥ a) := by
  rw [remainderAfterRows, hL]
  ring

/-- The degree-four representation of twice the model gap, modulo the
row terms. This only needs symmetry of the weight matrix. -/
theorem model_preordering (hs : W.IsSymm)
    (hg : Box4 l u (fun d => d ⬝ᵥ N *ᵥ d - m.remainder d ⬝ᵥ W *ᵥ m.remainder d)) :
    Box4 l u (m.remainderAfterRows W (m.model W N)) := by
  convert hg using 1
  funext d
  rw [remainderAfterRows, m.defect_identity W N hs, add_sub_cancel_right]

/-- The scalar floor uses one literal per coordinate and the spectral
squares of the Hessian in addition to the model certificate. -/
theorem floor_preordering (hs : W.IsSymm) (hle : l ≤ u)
    (hm : (m.hessian W N).PosSemidef)
    (hg : Box4 l u (fun d => d ⬝ᵥ N *ᵥ d - m.remainder d ⬝ᵥ W *ᵥ m.remainder d)) :
    Box4 l u (m.remainderAfterRows W
      (fun _ => m.constant W + ∑ i, min (m.e i * l i) (m.e i * u i))) := by
  obtain ⟨U,w,hw,eq⟩ := m.floor_gap W N hm l u hle
  have squares (i : I) : Box4 l u (fun d => w i * ((U *ᵥ d) i)^2) := by
    apply Box4.scale (hw i)
    simpa [literal, mulVec] using Box4.term (l := l) (u := u) 0 (U i) none none
  have linear (i : I) : Box4 l u (fun d =>
      |m.e i| * (if 0 ≤ m.e i then d i - l i else u i - d i)) := by
    apply Box4.scale (abs_nonneg _)
    by_cases hi : 0 ≤ m.e i
    · simpa [hi,literal] using Box4.term (l := l) (u := u) 1 0 (some (i,true)) none
    · simpa [hi,literal] using Box4.term (l := l) (u := u) 1 0 (some (i,false)) none
  convert (m.model_preordering W N hs hg).add
    ((Box4.scale (show (0 : ℝ) ≤ 2 by norm_num) (Box4.sum Finset.univ _ linear)).add
      (Box4.sum Finset.univ _ squares)) using 1
  funext d
  unfold remainderAfterRows
  linarith only [eq d]

end Data

/-! ## Separation from scalar augmented Lagrangians -/

/-- The lower model for a square row is sharp at the origin for every
radius whose square is less than one. -/
theorem square_model {a t z : ℝ} (h : |t| ≤ a) (ha : a^2 < 1) (hz : z = t^2) :
    (1 - a^2) * t^2 ≤ t^2 - z^2 ∧ (t^2 - z^2 ≤ 0 ↔ t = 0 ∧ z = 0) := by
  have ht : t^2 ≤ a^2 := by simpa using pow_le_pow_left₀ (abs_nonneg _) h 2
  have lower : (1 - a^2) * t^2 ≤ t^2 - z^2 := by
    rw [hz]
    linarith only [mul_le_mul_of_nonneg_right ht (sq_nonneg t)]
  refine ⟨lower, ⟨fun hc => ?_, ?_⟩⟩
  · have ht0 : t = 0 := by
      by_contra ne
      exact (mul_pos (sub_pos.mpr ha) (sq_pos_of_ne_zero ne)).not_ge (lower.trans hc)
    exact ⟨ht0, by simp [hz,ht0]⟩
  · rintro ⟨rfl,rfl⟩
    simp

def augmented (ν ω : ℝ) (p : ℝ × ℝ) : ℝ :=
  p.1^2 - p.2^2 + ν * (p.2 - p.1^2) + ω * (p.2 - p.1^2)^2 / 2

/-- On a box with a² > 1/2, convexity would force a positive penalty
and a negative row multiplier, incompatible with stationarity at zero.
Two midpoint inequalities suffice. -/
theorem augmentation_obstruction {a ν ω : ℝ} (ha : 0 < a) (hh : 1/2 < a^2)
    (hc : ConvexOn ℝ (Set.Icc (-a) a ×ˢ Set.Icc 0 (a^2)) (augmented ν ω)) :
    2 ≤ ω ∧ ν < 0 := by
  have mid (t z t' z' : ℝ) (ht : |t| ≤ a) (hz : z ∈ Set.Icc 0 (a^2))
      (ht' : |t'| ≤ a) (hz' : z' ∈ Set.Icc 0 (a^2)) :
      2 * augmented ν ω ((t+t')/2, (z+z')/2) ≤
      augmented ν ω (t,z) + augmented ν ω (t',z') := by
    let S := Set.Icc (-a) a ×ˢ Set.Icc 0 (a^2)
    have h := hc.2 (show (t,z) ∈ S from ⟨abs_le.mp ht,hz⟩)
      (show (t',z') ∈ S from ⟨abs_le.mp ht',hz'⟩)
      (show (0:ℝ) ≤ 1/2 by norm_num) (show (0:ℝ) ≤ 1/2 by norm_num) (by norm_num)
    simp only [augmented, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
      smul_eq_mul] at h ⊢
    linarith only [h]
  have ht0 : |(0:ℝ)| ≤ a := by simpa using ha.le
  have edge := Set.right_mem_Icc.mpr (sq_nonneg a)
  have hz := mid 0 0 0 (a^2) ht0 (Set.left_mem_Icc.mpr (sq_nonneg a)) ht0 edge
  have hw : 2 ≤ ω := by
    apply le_of_mul_le_mul_right _ (pow_pos ha 4)
    unfold augmented at hz
    linarith only [hz]
  obtain ⟨r,hr,hr'⟩ := exists_between (show 0 < min (a^2) (2*a^2-1) by
    exact lt_min (sq_pos_of_pos ha) (by linarith))
  obtain ⟨ha',hs⟩ := lt_min_iff.mp hr'
  have ht : |Real.sqrt r| ≤ a := by
    rw [abs_of_nonneg (Real.sqrt_nonneg _)]
    exact (Real.sqrt_le_iff.mpr ⟨ha.le,ha'.le⟩)
  have h := mid (Real.sqrt r) (a^2) (-Real.sqrt r) (a^2) ht edge
    (by rwa [abs_neg]) edge
  simp only [augmented, add_neg_cancel, zero_div, zero_pow (by decide : 2 ≠ 0),
    neg_sq, Real.sq_sqrt hr.le] at h
  refine ⟨hw, ?_⟩
  by_contra! hn
  have hpos : 0 < 2*a^2 - r := by linarith
  have hu : 2 < ω * (2*a^2 - r) := by
    exact lt_of_lt_of_le (by linarith) (mul_le_mul_of_nonneg_right hw hpos.le)
  linarith only [h, mul_lt_mul_of_pos_right hu hr, mul_nonneg hn hr.le]

/-- Convexity forces a negative derivative along the feasible vertical
direction at the origin of the box. -/
theorem negative_vertical_derivative {a ν ω : ℝ} (ha : 0 < a) (hh : 1/2 < a^2)
    (hc : ConvexOn ℝ (Set.Icc (-a) a ×ˢ Set.Icc 0 (a^2)) (augmented ν ω)) :
    deriv (fun z => augmented ν ω (0,z)) 0 < 0 := by
  have hd := hasDerivAt_id' (0 : ℝ)
  have hq := hd.fun_pow 2
  have h := ((hq.neg.add (hd.const_mul ν)).add ((hq.const_mul ω).div_const 2)).deriv
  simpa [augmented,Pi.add_def,Pi.neg_def] using
    h.trans_lt (show _ < (0 : ℝ) by simpa using (augmentation_obstruction ha hh hc).2)

end Minlp.EqualityDefect
