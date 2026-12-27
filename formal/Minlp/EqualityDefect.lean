module

public import Mathlib.Algebra.Order.Star.Real
public import Mathlib.Analysis.Convex.Function
public import Mathlib.Analysis.Matrix.PosDef
public import Mathlib.LinearAlgebra.Eigenspace.Matrix
public import Mathlib.LinearAlgebra.Matrix.Gershgorin
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Quadratic lower bounds from equality defects

The model proposition and factorable majorants in
`report/theory/equality-defect-bounds`. Write every quadratic in its exact
expansion at a fixed anchor. The displacement `d` is measured from that
anchor, which may lie outside the box. All matrices and vectors are real.
-/

noncomputable section

namespace Minlp.EqualityDefect

open Matrix

variable {I J K T : Type*} [Fintype I] [Fintype J] [Fintype K] [Fintype T]

/-- Coefficients of the Lagrangian and of the selected equality rows. -/
structure Data (I J : Type*) where
  L₀ : ℝ
  e : I → ℝ
  H : Matrix I I ℝ
  h₀ : J → ℝ
  jac : Matrix J I ℝ
  A : J → Matrix I I ℝ

/-- Multiplier signs give the Lagrangian bound for feasible row values. -/
theorem lagrangian_le (f : ℝ) (lam g : K → ℝ) (nu a : T → ℝ)
    (hlam : 0 ≤ lam) (hg : g ≤ 0) (ha : a = 0) :
    f + lam ⬝ᵥ g + nu ⬝ᵥ a ≤ f := by
  rw [ha, dotProduct_zero, add_zero, add_le_iff_nonpos_right]
  exact Finset.sum_nonpos fun i _ => mul_nonpos_of_nonneg_of_nonpos (hlam i) (hg i)

namespace Data

variable (m : Data I J) (W : Matrix J J ℝ) (N : Matrix I I ℝ)

/-- The Lagrangian at the displaced point. -/
def lagrangian (d : I → ℝ) : ℝ := m.L₀ + m.e ⬝ᵥ d + d ⬝ᵥ m.H *ᵥ d / 2

/-- The pure quadratic part of each selected equality. -/
def remainder (d : I → ℝ) (j : J) : ℝ := d ⬝ᵥ m.A j *ᵥ d / 2

def rows (d : I → ℝ) : J → ℝ := m.h₀ + m.jac *ᵥ d + m.remainder d

def correction : Matrix I I ℝ := ∑ j, (W *ᵥ m.h₀) j • m.A j

def hessian : Matrix I I ℝ := m.H + m.jacᵀ * W * m.jac - N - m.correction W

def constant : ℝ := m.L₀ - m.h₀ ⬝ᵥ W *ᵥ m.h₀ / 2

def model (d : I → ℝ) : ℝ :=
  m.constant W + m.e ⬝ᵥ d + d ⬝ᵥ m.hessian W N *ᵥ d / 2

theorem correction_value (d : I → ℝ) :
    d ⬝ᵥ m.correction W *ᵥ d = 2 * ((W *ᵥ m.h₀) ⬝ᵥ m.remainder d) := by
  rw [correction, sum_mulVec, dotProduct_sum]
  conv_rhs => rw [dotProduct, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [smul_mulVec, dotProduct_smul, smul_eq_mul, remainder]
  ring

/-- The degree-four identity before imposing the equalities. -/
theorem defect_identity (hW : W.IsSymm) (d : I → ℝ) :
    2 * (m.lagrangian d - m.model W N d) =
      d ⬝ᵥ N *ᵥ d - m.remainder d ⬝ᵥ W *ᵥ m.remainder d +
        m.rows d ⬝ᵥ W *ᵥ (m.h₀ + m.remainder d - m.jac *ᵥ d) := by
  have gram : d ⬝ᵥ (m.jacᵀ * W * m.jac) *ᵥ d =
      (m.jac *ᵥ d) ⬝ᵥ W *ᵥ (m.jac *ᵥ d) := by
    rw [← mulVec_mulVec, ← mulVec_mulVec, dotProduct_transpose_mulVec, dotProduct_comm]
  simp only [lagrangian, model, constant, hessian, sub_mulVec, add_mulVec, dotProduct_sub,
    dotProduct_add, gram, correction_value, rows, mulVec_sub, mulVec_add, add_dotProduct]
  rw [dotProduct_comm (W *ᵥ m.h₀) (m.remainder d),
    hW.dotProduct_mulVec_comm (x := m.h₀) (y := m.remainder d),
    hW.dotProduct_mulVec_comm (x := m.h₀) (y := m.jac *ᵥ d),
    hW.dotProduct_mulVec_comm (x := m.remainder d) (y := m.jac *ᵥ d)]
  ring

/-- Valid at any feasible displacement. The second hypothesis is automatic
for feasible rows and signed multipliers by `lagrangian_le`. -/
theorem model_le (hW : W.PosSemidef) {d : I → ℝ} {f : ℝ}
    (hrows : m.rows d = 0) (hL : m.lagrangian d ≤ f)
    (hN : m.remainder d ⬝ᵥ W *ᵥ m.remainder d ≤ d ⬝ᵥ N *ᵥ d) :
    m.model W N d ≤ f := by
  have h := m.defect_identity W N hW.isHermitian.isSymm d
  rw [hrows, zero_dotProduct] at h
  linarith

theorem convex_model (hM : (m.hessian W N).PosSemidef) :
    ConvexOn ℝ Set.univ (m.model W N) := by
  refine ⟨convex_univ, ?_⟩
  intro x _ y _ a b ha hb hab
  have h := hM.dotProduct_mulVec_nonneg (x-y)
  rw [star_trivial] at h
  have gap : a • m.model W N x + b • m.model W N y - m.model W N (a • x + b • y) =
      a*b*((x-y) ⬝ᵥ m.hessian W N *ᵥ (x-y)) / 2 := by
    rw [show b = 1 - a by linarith]
    simp only [model, smul_eq_mul, mulVec_add, mulVec_smul, mulVec_sub, add_dotProduct,
      dotProduct_add, dotProduct_sub, sub_dotProduct, dotProduct_smul, smul_dotProduct]
    ring
  exact sub_nonneg.mp (gap.ge.trans' (div_nonneg (mul_nonneg (mul_nonneg ha hb) h) (by norm_num)))

/-- Closed-form box floor. Bounds `l` and `u` are in displacement coordinates. -/
theorem box_floor (hM : (m.hessian W N).PosSemidef) {l u d : I → ℝ}
    (hl : l ≤ d) (hu : d ≤ u) :
    m.constant W + (∑ i, min (m.e i * l i) (m.e i * u i)) ≤ m.model W N d := by
  have hlin : (∑ i, min (m.e i * l i) (m.e i * u i)) ≤ m.e ⬝ᵥ d := by
    refine Finset.sum_le_sum fun i _ => ?_
    rcases le_total 0 (m.e i) with h | h
    · exact (min_le_left ..).trans (mul_le_mul_of_nonneg_left (hl i) h)
    · exact (min_le_right ..).trans (mul_le_mul_of_nonpos_left (hu i) h)
  have h := hM.dotProduct_mulVec_nonneg d
  rw [star_trivial] at h
  unfold model
  linarith

/-- A stationary feasible anchor with zero multiplier gap certifies optimality. -/
theorem anchor_minimizes (hW : W.PosSemidef) (hM : (m.hessian W N).PosSemidef)
    (S : Set (I → ℝ)) (f : (I → ℝ) → ℝ) (hzero : (0 : I → ℝ) ∈ S)
    (hrows : ∀ d ∈ S, m.rows d = 0) (hL : ∀ d ∈ S, m.lagrangian d ≤ f d)
    (hN : ∀ d ∈ S, m.remainder d ⬝ᵥ W *ᵥ m.remainder d ≤ d ⬝ᵥ N *ᵥ d)
    (he : m.e = 0) (hgap : m.L₀ = f 0) :
    IsMinOn f S 0 := by
  have hh : m.h₀ = 0 := by
    have hz : m.remainder 0 = 0 := by ext; simp [remainder]
    simpa [rows, hz] using hrows 0 hzero
  intro d hd
  apply le_trans _ (m.model_le W N hW (hrows d hd) (hL d hd) (hN d hd))
  have h := hM.dotProduct_mulVec_nonneg d
  rw [star_trivial] at h
  simp [model, constant, he, hh, hgap]
  exact div_nonneg h (by norm_num)

end Data

/-- The optional linear test for positive semidefiniteness. -/
theorem psd_of_dominance [DecidableEq I] {M : Matrix I I ℝ} (hs : M.IsSymm)
    (hd : ∀ i, (∑ j ∈ Finset.univ.erase i, |M i j|) ≤ M i i) : M.PosSemidef := by
  have hm := isHermitian_iff_isSymm.mpr hs
  rw [hm.posSemidef_iff_eigenvalues_nonneg]
  intro i
  change (0 : ℝ) ≤ hm.eigenvalues i
  have hev := hm.eigenvalues_mem_spectrum_real i
  rw [← Matrix.spectrum_toLin'] at hev
  obtain ⟨k, hk⟩ := eigenvalue_mem_ball (Module.End.HasEigenvalue.of_mem_spectrum hev)
  simp only [mem_closedBall_iff_norm', Real.norm_eq_abs] at hk
  linarith [le_abs_self (M k k - hm.eigenvalues i), hd k]

/-! ## Factorable combinations of equality remainders -/

/-- Weighted sum of outer products. -/
def gram (w : K → ℝ) (v : K → I → ℝ) : Matrix I I ℝ :=
  ∑ k, w k • vecMulVec (v k) (v k)

theorem gram_psd {w : K → ℝ} (hw : 0 ≤ w) (v : K → I → ℝ) :
    (gram w v).PosSemidef := by
  apply posSemidef_sum
  intro k _
  have hp : (vecMulVec (v k) (v k)).PosSemidef := by
    simpa only [star_trivial] using posSemidef_vecMulVec_self_star (v k)
  exact hp.smul (hw k)

theorem gram_value (w : K → ℝ) (v : K → I → ℝ) (x : I → ℝ) :
    x ⬝ᵥ gram w v *ᵥ x = ∑ k, w k * (v k ⬝ᵥ x)^2 := by
  rw [gram, sum_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [smul_mulVec, dotProduct_smul, smul_eq_mul, vecMulVec_mulVec]
  have aux : MulOpposite.op (v k ⬝ᵥ x) • v k = (v k ⬝ᵥ x) • v k := by
    ext
    simp [mul_comm]
  rw [aux, dotProduct_smul, smul_eq_mul, dotProduct_comm x, sq]

/-- A single factor's contribution to the degree-four certificate. -/
theorem factor_gap (α β x y rx ry : ℝ) :
    α * ry^2 * x^2 + β * rx^2 * y^2 - (α+β) * (x*y)^2 =
      α * x^2 * (ry-y) * (ry+y) + β * y^2 * (rx-x) * (rx+x) := by ring

theorem factor_bound {α β x y rx ry : ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (hx : |x| ≤ rx) (hy : |y| ≤ ry) :
    (α+β) * (x*y)^2 ≤ α * ry^2 * x^2 + β * rx^2 * y^2 := by
  rw [← sub_nonneg, factor_gap]
  obtain ⟨hx₁, hx₂⟩ := abs_le.mp hx
  obtain ⟨hy₁, hy₂⟩ := abs_le.mp hy
  exact add_nonneg
    (mul_nonneg (mul_nonneg (mul_nonneg hα (sq_nonneg _)) (sub_nonneg.mpr hy₂))
      (by linarith only [hy₁]))
    (mul_nonneg (mul_nonneg (mul_nonneg hβ (sq_nonneg _)) (sub_nonneg.mpr hx₂))
      (by linarith only [hx₁]))

/-- Quadratic majorant for possibly overlapping factorizations. The left factor
receives the right factor's radius and conversely. -/
def majorant (α β rb rc : K → ℝ) (b c : K → I → ℝ) : Matrix I I ℝ :=
  gram (fun k => α k * (rc k)^2) b + gram (fun k => β k * (rb k)^2) c

theorem factorable_majorant {α β rb rc : K → ℝ} {b c : K → I → ℝ}
    {v : K → J → ℝ} {d : I → ℝ} {q : J → ℝ}
    (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (hfac : ∀ k, v k ⬝ᵥ q = (b k ⬝ᵥ d) * (c k ⬝ᵥ d))
    (hb : ∀ k, |b k ⬝ᵥ d| ≤ rb k) (hc : ∀ k, |c k ⬝ᵥ d| ≤ rc k) :
    q ⬝ᵥ gram (α + β) v *ᵥ q ≤ d ⬝ᵥ majorant α β rb rc b c *ᵥ d := by
  rw [majorant, add_mulVec, dotProduct_add, gram_value, gram_value, gram_value, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun k _ => ?_
  rw [Pi.add_apply, hfac]
  exact factor_bound (hα k) (hβ k) (hb k) (hc k)

/-! ## Diagonal majorant for scaled product and square equalities -/

def radius (l u p : I → ℝ) (i : I) : ℝ := max |l i - p i| |u i - p i|

omit [Fintype I] in
theorem radius_bound {l u p x : I → ℝ} (hl : l ≤ x) (hu : x ≤ u) (i : I) :
    |(x - p) i| ≤ radius l u p i := by
  have a := (neg_le_abs (l i - p i)).trans (le_max_left _ |u i - p i|)
  have b := (le_abs_self (u i - p i)).trans (le_max_right |l i - p i| _)
  rw [Pi.sub_apply, radius, abs_le]
  constructor <;> linarith [hl i, hu i]

/-- Each row contributes at both of its input indices. Repeated indices cover
squares, and a common input may receive contributions from many rows. -/
def diagonalEntries [DecidableEq I] (α β scale : J → ℝ) (i k : J → I) (r : I → ℝ) :
    I → ℝ := fun t => ∑ j,
  ((if i j = t then α j * (scale j)^2 * (r (k j))^2 else 0) +
   (if k j = t then β j * (scale j)^2 * (r (i j))^2 else 0))

theorem product_majorant [DecidableEq I] [DecidableEq J]
    {α β scale : J → ℝ} {i k : J → I} {r d : I → ℝ} {q : J → ℝ}
    (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (hfac : ∀ j, q j = -(scale j * d (i j) * d (k j)))
    (hr : ∀ t, |d t| ≤ r t) :
    q ⬝ᵥ diagonal (α + β) *ᵥ q ≤
      d ⬝ᵥ diagonal (diagonalEntries α β scale i k r) *ᵥ d := by
  simp only [dotProduct, mulVec_diagonal, Pi.add_apply, diagonalEntries]
  simp only [Finset.sum_mul, Finset.mul_sum]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_le_sum fun j _ => ?_
  simp only [add_mul, mul_add, ite_mul, mul_ite, mul_zero, zero_mul, Finset.sum_add_distrib,
    Finset.sum_ite_eq, Finset.mem_univ, ite_true, hfac]
  have h := factor_bound (mul_nonneg (hα j) (sq_nonneg (scale j)))
    (mul_nonneg (hβ j) (sq_nonneg (scale j))) (hr (i j)) (hr (k j))
  linarith only [h]

omit [Fintype I] in
/-- Exact expansion of a scaled product link about an arbitrary anchor.
Taking `i = k` includes the square case. -/
theorem product_expansion (scale : ℝ) (p d : I → ℝ) (z i k : I) :
    scale * ((p+d) z - (p+d) i * (p+d) k) =
    scale * (p z - p i * p k) + scale * (d z - d i * p k - p i * d k) -
      scale * d i * d k := by
  simp only [Pi.add_apply]
  ring

omit [Fintype I] in
theorem radius_mono {l u l' u' p : I → ℝ} (hl : l ≤ l') (hu : u' ≤ u) (hne : l' ≤ u') :
    radius l' u' p ≤ radius l u p := fun i =>
  max_le (radius_bound hl (hne.trans hu) i) (radius_bound (hl.trans hne) hu i)

omit [Fintype I] in
theorem diagonal_mono [DecidableEq I] {α β scale : J → ℝ} {i k : J → I}
    {r r' : I → ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β) (hr' : 0 ≤ r') (hr : r' ≤ r) :
    diagonalEntries α β scale i k r' ≤ diagonalEntries α β scale i k r := by
  intro t
  refine Finset.sum_le_sum fun j _ => add_le_add ?_ ?_
  · split
    · exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (hr' _) (hr _) _)
        (mul_nonneg (hα j) (sq_nonneg _))
    · exact le_rfl
  · split
    · exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (hr' _) (hr _) _)
        (mul_nonneg (hβ j) (sq_nonneg _))
    · exact le_rfl

namespace Data

variable (m : Data I J) (W : Matrix J J ℝ)

/-- A pointwise reduction of the diagonal majorant strengthens the model and
preserves any established positive semidefiniteness of its Hessian. -/
theorem restrict_diagonal [DecidableEq I] {n n' : I → ℝ} (h : n' ≤ n) :
    (∀ d, m.model W (diagonal n) d ≤ m.model W (diagonal n') d) ∧
    ((m.hessian W (diagonal n)).PosSemidef → (m.hessian W (diagonal n')).PosSemidef) := by
  have eq : m.hessian W (diagonal n') = m.hessian W (diagonal n) + diagonal (n - n') := by
    have sub : diagonal (n - n') = diagonal n - diagonal n' := (diagonal_sub n n').symm
    rw [hessian, hessian, sub]
    abel
  have hN : (diagonal (n - n')).PosSemidef := .diagonal (sub_nonneg.mpr h)
  constructor
  · intro d
    have hn := hN.dotProduct_mulVec_nonneg d
    rw [star_trivial] at hn
    unfold model
    rw [eq, add_mulVec, dotProduct_add]
    linarith
  · intro hm
    rw [eq]
    exact hm.add hN

/-- The complete diagonal certificate in original coordinates. The link
indices may coincide. Both the residual vector and the Jacobian include
the row scales, whose squares enter the diagonal entries. -/
theorem product_floor [DecidableEq I] [DecidableEq J]
    {α β scale : J → ℝ} {i k : J → I} {l u p x : I → ℝ} {f : ℝ}
    (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (hfac : ∀ j, m.remainder (x-p) j = -(scale j * (x-p) (i j) * (x-p) (k j)))
    (hl : l ≤ x) (hu : x ≤ u) (hrows : m.rows (x-p) = 0) (hL : m.lagrangian (x-p) ≤ f)
    (hm : (m.hessian (diagonal (α+β))
      (diagonal (diagonalEntries α β scale i k (radius l u p)))).PosSemidef) :
    m.constant (diagonal (α+β)) +
      (∑ t, min (m.e t * (l t - p t)) (m.e t * (u t - p t))) ≤ f := by
  have hN := product_majorant hα hβ hfac (radius_bound (p := p) hl hu)
  have hW : (diagonal (α + β)).PosSemidef := .diagonal (add_nonneg hα hβ)
  exact (m.box_floor _ _ hm (sub_le_sub hl (le_refl p)) (sub_le_sub hu (le_refl p))).trans
    (m.model_le _ _ hW hrows hL hN)

end Data

/-! ## Certificate in bound literals -/

/-- Expand a nonnegative affine factor as a nonnegative constant and a
nonnegative combination of the box literals. This applies separately to
each affine factor in `factor_gap`. Singleton intervals are allowed. -/
theorem affine_literals (l u v : I → ℝ) (c : ℝ) (hle : l ≤ u)
    (h : ∀ x, l ≤ x → x ≤ u → 0 ≤ c + v ⬝ᵥ x) :
    ∃ b : ℝ, 0 ≤ b ∧ ∀ d, c + v ⬝ᵥ d =
      b + ∑ i, |v i| * (if 0 ≤ v i then d i - l i else u i - d i) := by
  let x := fun i => if 0 ≤ v i then l i else u i
  have hlo : l ≤ x := fun i => by unfold x; split <;> first | exact le_rfl | exact hle i
  have hup : x ≤ u := fun i => by unfold x; split <;> first | exact le_rfl | exact hle i
  refine ⟨_, h x hlo hup, fun d => ?_⟩
  rw [add_assoc, add_right_inj, dotProduct, dotProduct, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold x
  split
  · rename_i hi
    rw [abs_of_nonneg hi]
    ring
  · rename_i hi
    rw [abs_of_neg (lt_of_not_ge hi)]
    ring

/-- The scalar floor leaves a sum of weighted squares and one bound literal
per coordinate. The weights come directly from the spectral theorem. -/
theorem Data.floor_gap (m : Data I J) (W : Matrix J J ℝ) (N : Matrix I I ℝ)
    (hm : (m.hessian W N).PosSemidef) (l u : I → ℝ) (hle : l ≤ u) :
    ∃ (U : Matrix I I ℝ) (w : I → ℝ), 0 ≤ w ∧ ∀ d,
      m.model W N d - (m.constant W + ∑ i, min (m.e i * l i) (m.e i * u i)) =
        (∑ i, |m.e i| * (if 0 ≤ m.e i then d i-l i else u i-d i)) +
        (∑ i, w i * ((U *ᵥ d) i)^2) / 2 := by
  classical
  let U : Matrix I I ℝ := hm.1.eigenvectorUnitary
  have spec : m.hessian W N = U * diagonal hm.1.eigenvalues * Uᵀ := by
    have e := hm.1.spectral_theorem
    rw [Unitary.conjStarAlgAut_apply, RCLike.ofReal_real_eq_id, Function.id_comp] at e
    simpa only [U, Matrix.star_eq_conjTranspose, conjTranspose_eq_transpose_of_trivial] using e
  refine ⟨Uᵀ, hm.1.eigenvalues, hm.eigenvalues_nonneg, fun d => ?_⟩
  have sqs : d ⬝ᵥ m.hessian W N *ᵥ d =
      ∑ i, hm.1.eigenvalues i * ((Uᵀ *ᵥ d) i)^2 := by
    conv_lhs => rw [spec, ← mulVec_mulVec, ← mulVec_mulVec, dotProduct_mulVec,
      ← mulVec_transpose]
    rw [dotProduct]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [mulVec_diagonal]
    ring
  have lin : m.e ⬝ᵥ d - (∑ i, min (m.e i * l i) (m.e i * u i)) =
      ∑ i, |m.e i| * (if 0 ≤ m.e i then d i-l i else u i-d i) := by
    rw [dotProduct, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    split
    · rename_i hi
      rw [abs_of_nonneg hi, min_eq_left (mul_le_mul_of_nonneg_left (hle i) hi)]
      ring
    · rename_i hi
      rw [abs_of_neg (lt_of_not_ge hi), min_eq_right (mul_le_mul_of_nonpos_left (hle i)
        (lt_of_not_ge hi).le)]
      ring
  rw [model, sqs, ← lin]
  ring

end Minlp.EqualityDefect
