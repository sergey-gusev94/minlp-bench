module

public import Mathlib.LinearAlgebra.Matrix.Irreducible.Defs
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
public import Mathlib.LinearAlgebra.Matrix.DotProduct
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Coordinate caps at critical positive feedback

The critical-feedback-caps chapter of Supplement B uses the left Perron
vector to budget the nonlinear terms and an inverse to bound deviations
from the right Perron vector. All input data may be real.
-/

namespace Minlp.CriticalFeedback
noncomputable section

open Matrix Finset

/-- The linear feedback and two normalized positive Perron vectors. -/
structure System (ι : Type*) [Fintype ι] where
  J : Matrix ι ι ℝ
  v : ι → ℝ
  w : ι → ℝ
  irreducible : J.IsIrreducible
  vpos : ∀ i, 0 < v i
  wpos : ∀ i, 0 < w i
  right : J *ᵥ v = v
  left : w ᵥ* J = w
  norm : w ⬝ᵥ v = 1

/-- Arbitrary finite polynomial rows with nonnegative coefficients.
The selected degree is constrained in the cap theorems. Terms of other
degrees only strengthen the same inequalities. -/
structure Rows (ι κ : Type*) where
  coeff : ι → κ → ℝ
  exp : ι → κ → ι → ℕ
  nonneg : ∀ i k, 0 ≤ coeff i k

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

namespace Rows
variable (Q : Rows ι κ)

def eval (z : ι → ℝ) (i : ι) : ℝ :=
  ∑ k, Q.coeff i k * ∏ j, z j ^ Q.exp i k j

def part (d : ℕ) (z : ι → ℝ) (i : ι) : ℝ :=
  ∑ k with (∑ j, Q.exp i k j) = d, Q.coeff i k * ∏ j, z j ^ Q.exp i k j

def Active (d : ℕ) : Prop :=
  ∃ i k, (∑ j, Q.exp i k j) = d ∧ 0 < Q.coeff i k

theorem eval_nonneg {z : ι → ℝ} (hz : 0 ≤ z) : 0 ≤ Q.eval z :=
  fun i => sum_nonneg fun k _ => mul_nonneg (Q.nonneg i k)
    (prod_nonneg fun j _ => pow_nonneg (hz j) _)

theorem part_lower (d : ℕ) {z v : ι → ℝ} {s : ℝ} (hv : 0 ≤ v) (hs : 0 ≤ s)
    (hz : s • v ≤ z) : (s ^ d) • Q.part d v ≤ Q.eval z := by
  have hz' : 0 ≤ z := le_trans (smul_nonneg hs hv) hz
  intro i
  simp only [Pi.smul_apply, smul_eq_mul, part, eval, mul_sum]
  refine le_trans (sum_le_sum ?_) (sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
    (fun k _ _ => mul_nonneg (Q.nonneg i k) (prod_nonneg fun j _ => pow_nonneg (hz' j) _)))
  intro k hk
  rw [mul_left_comm, ← (mem_filter.mp hk).2, ← prod_pow_eq_pow_sum, ← prod_mul_distrib]
  exact mul_le_mul_of_nonneg_left
    (prod_le_prod₀ (fun j _ => mul_nonneg (pow_nonneg hs _) (pow_nonneg (hv j) _))
      (fun j _ => by
        rw [← mul_pow]
        exact pow_le_pow_left₀ (mul_nonneg hs (hv j)) (hz j) _))
    (Q.nonneg i k)

end Rows

namespace System
variable (S : System ι)

/-- The weighted coefficient of the selected homogeneous part. -/
def gamma (Q : Rows ι κ) (d : ℕ) : ℝ := S.w ⬝ᵥ Q.part d S.v

theorem gamma_pos (Q : Rows ι κ) {d : ℕ} (hd : Q.Active d) : 0 < S.gamma Q d := by
  obtain ⟨i,k,hdeg,hc⟩ := hd
  have hn : ∀ j l, 0 ≤ Q.coeff j l * ∏ m, S.v m ^ Q.exp j l m :=
    fun j l => mul_nonneg (Q.nonneg j l) (prod_nonneg fun m _ => pow_nonneg (S.vpos m).le _)
  apply sum_pos' (fun j _ => mul_nonneg (S.wpos j).le (sum_nonneg fun l _ => hn j l))
  refine ⟨i, mem_univ _, mul_pos (S.wpos i) ?_⟩
  exact sum_pos' (fun l _ => hn i l) ⟨k, mem_filter.mpr ⟨mem_univ _, hdeg⟩,
    mul_pos hc (prod_pos fun m _ => pow_pos (S.vpos m) _)⟩

variable [DecidableEq ι]

/-- A nonnegative fixed vector vanishing in one coordinate vanishes everywhere. -/
private theorem fixed_zero {x : ι → ℝ} (hx : S.J *ᵥ x = x) (hn : 0 ≤ x) (i : ι)
    (hi : x i = 0) : x = 0 := by
  have hp : ∀ k : ℕ, (S.J ^ k) *ᵥ x = x := by
    intro k
    induction k with
    | zero => rw [pow_zero, one_mulVec]
    | succ k ih => rw [pow_succ, ← mulVec_mulVec, hx, ih]
  funext j
  obtain ⟨k, _, hk⟩ := (isIrreducible_iff_exists_pow_pos S.irreducible.nonneg).mp
    S.irreducible i j
  have hle : (S.J ^ k) i j * x j ≤ ((S.J ^ k) *ᵥ x) i :=
    single_le_sum (f := fun a => (S.J ^ k) i a * x a)
      (fun a _ => mul_nonneg (pow_apply_nonneg S.irreducible.nonneg k i a) (hn a))
      (mem_univ j)
  rw [hp k, hi] at hle
  exact le_antisymm (nonpos_of_mul_nonpos_right hle hk) (hn j)

variable [Nonempty ι]

/-- The fixed space of the irreducible linear part is the Perron line. -/
theorem fixed {x : ι → ℝ} (hx : S.J *ᵥ x = x) : x = (S.w ⬝ᵥ x) • S.v := by
  obtain ⟨i, _, hi⟩ := exists_max_image univ (fun j => x j / S.v j) univ_nonempty
  let t := x i / S.v i
  have he : t • S.v - x = 0 := by
    refine S.fixed_zero ?_ ?_ i ?_
    · rw [mulVec_sub, mulVec_smul, S.right, hx]
    · intro j
      exact sub_nonneg.mpr ((div_le_iff₀ (S.vpos j)).mp (hi j (mem_univ _)))
    · simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, t, div_mul_cancel₀ _ (S.vpos i).ne',
        sub_self]
  have eq : x = t • S.v := (sub_eq_zero.mp he).symm
  rw [eq, dotProduct_smul, S.norm, smul_eq_mul, mul_one]

def adjusted : Matrix ι ι ℝ := 1 - S.J + vecMulVec S.v S.w

def K : Matrix ι ι ℝ := S.adjusted⁻¹

omit [Nonempty ι] in
private theorem apply_adjusted (x : ι → ℝ) :
    S.adjusted *ᵥ x = x - S.J *ᵥ x + (S.w ⬝ᵥ x) • S.v := by
  rw [adjusted, add_mulVec, sub_mulVec, one_mulVec]
  congr 1
  funext i
  simp [mulVec, dotProduct, vecMulVec, mul_assoc]
  rw [mul_comm (∑ j, S.w j * x j), mul_sum]

/-- Invertibility of I − J + vwᵀ follows from irreducibility and normalization. -/
theorem adjusted_unit : IsUnit S.adjusted := by
  apply mulVec_injective_iff_isUnit.mp
  intro x y he
  have hz : S.adjusted *ᵥ (x - y) = 0 := by rw [mulVec_sub, he, sub_self]
  rw [apply_adjusted] at hz
  have hd := congrArg (fun z => S.w ⬝ᵥ z) hz
  simp only [dotProduct_add, dotProduct_sub, dotProduct_mulVec, S.left, dotProduct_smul,
    S.norm, smul_eq_mul, mul_one, sub_self, zero_add, dotProduct_zero] at hd
  rw [← dotProduct_sub] at hd
  rw [hd, zero_smul, add_zero] at hz
  have h := S.fixed (sub_eq_zero.mp hz).symm
  rw [hd, zero_smul] at h
  exact sub_eq_zero.mp h

theorem project (z : ι → ℝ) :
    S.K *ᵥ (z - S.J *ᵥ z) = z - (S.w ⬝ᵥ z) • S.v := by
  have he : S.adjusted *ᵥ (z - (S.w ⬝ᵥ z) • S.v) = z - S.J *ᵥ z := by
    rw [apply_adjusted, mulVec_sub, mulVec_smul, S.right, dotProduct_sub, dotProduct_smul,
      S.norm, smul_eq_mul, mul_one, sub_self, zero_smul, add_zero, sub_sub_sub_cancel_right]
  rw [← he, K, mulVec_mulVec, nonsing_inv_mul _ (S.adjusted.isUnit_iff_isUnit_det.mp
    S.adjusted_unit), one_mulVec]

def low (i : ι) : ℝ := univ.inf' univ_nonempty (fun j => S.K i j / S.w j)
def high (i : ι) : ℝ := univ.sup' univ_nonempty (fun j => S.K i j / S.w j)

def radius (η : ι → ℝ) (i : ι) : ℝ :=
  max ((S.K *ᵥ η) i - (S.w ⬝ᵥ η) * S.low i)
    ((S.w ⬝ᵥ η) * S.high i - (S.K *ᵥ η) i) / S.v i

def tau (η : ι → ℝ) : ℝ := univ.sup' univ_nonempty (S.radius η)

def spread : ℝ := univ.sup' univ_nonempty fun i => (S.high i - S.low i) / S.v i

private theorem row_interval {y : ι → ℝ} (hy : 0 ≤ y) (i : ι) :
    (S.w ⬝ᵥ y) * S.low i ≤ (S.K *ᵥ y) i ∧
    (S.K *ᵥ y) i ≤ (S.w ⬝ᵥ y) * S.high i := by
  have h₁ : S.low i • S.w ≤ S.K i :=
    fun j => (le_div_iff₀ (S.wpos j)).mp <|
      inf'_le (fun k => S.K i k / S.w k) (mem_univ j)
  have h₂ : S.K i ≤ S.high i • S.w :=
    fun j => (div_le_iff₀ (S.wpos j)).mp <|
      le_sup' (fun k => S.K i k / S.w k) (mem_univ j)
  have ha := dotProduct_le_dotProduct_of_nonneg_right h₁ hy
  have hb := dotProduct_le_dotProduct_of_nonneg_right h₂ hy
  rw [smul_dotProduct, smul_eq_mul, mul_comm] at ha hb
  exact ⟨ha, hb⟩

theorem spread_nonneg : 0 ≤ S.spread := by
  let i := Classical.arbitrary ι
  have h₁ : S.low i ≤ S.K i i / S.w i := inf'_le (fun k => S.K i k / S.w k) (mem_univ i)
  have h₂ : S.K i i / S.w i ≤ S.high i := le_sup' (fun k => S.K i k / S.w k) (mem_univ i)
  exact (div_nonneg (sub_nonneg.mpr (h₁.trans h₂)) (S.vpos i).le).trans <|
    le_sup' (fun j => (S.high j - S.low j) / S.v j) (mem_univ i)

theorem tau_le {η : ι → ℝ} (hη : 0 ≤ η) : S.tau η ≤ S.spread * (S.w ⬝ᵥ η) := by
  have he := dotProduct_nonneg_of_nonneg (show 0 ≤ S.w from fun j => (S.wpos j).le) hη
  apply sup'_le
  intro i _
  have h := S.row_interval hη i
  have hi : (S.high i - S.low i) / S.v i ≤ S.spread :=
    le_sup' (fun j => (S.high j - S.low j) / S.v j) (mem_univ i)
  have hw := mul_le_mul_of_nonneg_right ((div_le_iff₀ (S.vpos i)).mp hi) he
  rw [radius, div_le_iff₀ (S.vpos i)]
  apply max_le <;> linarith only [hw, h.1, h.2]

/-- A feasible vector for allowance η. The allowance may itself depend on z. -/
def Feasible (Q : Rows ι κ) (η z : ι → ℝ) : Prop :=
  0 ≤ z ∧ S.J *ᵥ z + Q.eval z - η ≤ z

variable {Q : Rows ι κ} {η z : ι → ℝ}

omit [DecidableEq ι] [Nonempty ι] in
private theorem residual (hf : S.Feasible Q η z) :
    Q.eval z ≤ z - S.J *ᵥ z + η ∧ S.w ⬝ᵥ (z - S.J *ᵥ z + η) = S.w ⬝ᵥ η := by
  constructor
  · intro i
    have h := hf.2 i
    simp only [Pi.add_apply, Pi.sub_apply] at h ⊢
    linarith
  · rw [dotProduct_add, dotProduct_sub, dotProduct_mulVec, S.left, sub_self, zero_add]

theorem deviation (hf : S.Feasible Q η z) (i : ι) :
    |z i / S.v i - S.w ⬝ᵥ z| ≤ S.tau η := by
  obtain ⟨hl, he⟩ := S.residual hf
  have h := S.row_interval ((Q.eval_nonneg hf.1).trans hl) i
  rw [he, mulVec_add, S.project] at h
  simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at h
  refine le_trans ?_ (le_sup' (S.radius η) (mem_univ i))
  rw [radius, le_div_iff₀ (S.vpos i)]
  have hm (a : ℝ) : |a| * S.v i = |a * S.v i| := by rw [abs_mul, abs_of_pos (S.vpos i)]
  rw [hm, sub_mul, div_mul_cancel₀ _ (S.vpos i).ne']
  apply abs_le.mpr
  constructor
  · exact le_trans (neg_le_neg (le_max_left _ _)) (by linarith only [h.1])
  · exact le_trans (by linarith only [h.2]) (le_max_right _ _)

/-- The allowance pays for a homogeneous part evaluated on the largest
guaranteed nonnegative multiple of v below z. -/
theorem mass (hf : S.Feasible Q η z) (d : ℕ) :
    S.gamma Q d * (max (S.w ⬝ᵥ z - S.tau η) 0) ^ d ≤ S.w ⬝ᵥ η := by
  let s := max (S.w ⬝ᵥ z - S.tau η) 0
  have hl : s • S.v ≤ z := by
    intro i
    apply (le_div_iff₀ (S.vpos i)).mp
    exact max_le (by linarith only [(abs_le.mp (S.deviation hf i)).1])
      (div_nonneg (hf.1 i) (S.vpos i).le)
  obtain ⟨hq, he⟩ := S.residual hf
  have hsm := Q.part_lower d (fun i => (S.vpos i).le) (le_max_right _ _) hl
  have h := dotProduct_le_dotProduct_of_nonneg_left (hsm.trans hq)
    (show 0 ≤ S.w from fun j => (S.wpos j).le)
  rw [he, dotProduct_smul, smul_eq_mul, mul_comm] at h
  exact h

/-- The constant-allowance bounds with any verified upper approximation R
to the d-th root. All comparisons in the hypotheses can be rational. -/
theorem constant_cap_of_pow (hf : S.Feasible Q η z) {d : ℕ} (hd : d ≠ 0)
    (hq : Q.Active d) {R : ℝ} (hr : 0 ≤ R) (hpow : S.w ⬝ᵥ η ≤ S.gamma Q d * R ^ d) :
    S.w ⬝ᵥ z ≤ S.tau η + R ∧ ∀ i, z i ≤ S.v i * (2 * S.tau η + R) := by
  have h := le_of_pow_le_pow_left₀ hd hr <|
    (mul_le_mul_iff_right₀ (S.gamma_pos Q hq)).mp ((S.mass hf d).trans hpow)
  have ht : S.w ⬝ᵥ z ≤ S.tau η + R := by linarith only [(max_le_iff.mp h).1]
  refine ⟨ht, fun i => ?_⟩
  rw [mul_comm, ← div_le_iff₀ (S.vpos i)]
  linarith only [ht, (abs_le.mp (S.deviation hf i)).2]

/-- Coordinate bounds for every active degree, with the exact nonnegative real root. -/
theorem constant_cap (hf : S.Feasible Q η z) (hη : 0 ≤ η)
    {d : ℕ} (hd : d ≠ 0) (hq : Q.Active d) :
    let R := (S.w ⬝ᵥ η / S.gamma Q d) ^ ((d : ℝ)⁻¹)
    S.w ⬝ᵥ z ≤ S.tau η + R ∧ ∀ i, z i ≤ S.v i * (2 * S.tau η + R) := by
  have he := dotProduct_nonneg_of_nonneg (show 0 ≤ S.w from fun j => (S.wpos j).le) hη
  have hg := S.gamma_pos Q hq
  have hn := div_nonneg he hg.le
  apply S.constant_cap_of_pow hf hd hq (Real.rpow_nonneg hn _)
  rw [Real.rpow_inv_natCast_pow hn hd, mul_div_cancel₀ _ hg.ne']

/-- Without any row allowance, no nonzero state satisfies the feedback inequalities. -/
theorem zero_allowance (hf : S.Feasible Q 0 z) {d : ℕ} (hd : d ≠ 0)
    (hq : Q.Active d) : z = 0 := by
  have cap := S.constant_cap_of_pow hf hd hq (R := 0) le_rfl (by simp [hd])
  have ht := S.tau_le (η := 0) le_rfl
  rw [dotProduct_zero, mul_zero] at ht
  funext i
  apply le_antisymm _ (hf.1 i)
  exact (cap.2 i).trans (mul_nonpos_of_nonneg_of_nonpos (S.vpos i).le (by linarith))

/-- The coefficient a = 1 − Dκ is positive in the affine case.
The identity aE₀ + κβ = E₀ is what removes β from the discriminant. -/
private theorem quadratic {a β γ E₀ κ t τ R : ℝ} (ha : 0 < a) (hg : 0 < γ)
    (hk : 0 ≤ κ) (hid : a * E₀ + κ * β = E₀)
    (hdev : a * t - β ≤ t - τ)
    (hm : γ * max (t - τ) 0 ^ 2 ≤ E₀ + κ * t)
    (hr : 0 ≤ R) (hs : κ ^ 2 + 4 * a * γ * E₀ ≤ R ^ 2) :
    t ≤ β / a + (κ + R) / (2 * a ^ 2 * γ) := by
  by_cases hu : a * t - β ≤ 0
  · have h₁ : t ≤ β / a := (le_div_iff₀ ha).mpr (by linarith)
    exact h₁.trans <| le_add_of_nonneg_right (by positivity)
  let u := a * t - β
  have h₁ : γ * u ^ 2 ≤ E₀ + κ * t := by
    refine le_trans (mul_le_mul_of_nonneg_left ?_ hg.le) hm
    exact pow_le_pow_left₀ (le_of_not_ge hu) (le_max_of_le_left hdev) _
  have h₂ : a * γ * u ^ 2 - κ * u - E₀ ≤ 0 := by
    unfold u at *
    linarith only [mul_le_mul_of_nonneg_left h₁ ha.le, hid]
  have h₃ : (2 * a * γ * u - κ) ^ 2 ≤ R ^ 2 := by
    linarith only [mul_nonpos_of_nonneg_of_nonpos (mul_pos ha hg).le h₂, hs]
  have h₄ := le_of_pow_le_pow_left₀ (by decide : (2 : ℕ) ≠ 0) hr h₃
  unfold u at h₄
  field_simp
  linarith only [h₄]

/-- The upper bound T with a supplied upper bound R for the square root. -/
def limit (D κ E₀ γ R : ℝ) : ℝ :=
  D * E₀ / (1 - D * κ) + (κ + R) / (2 * (1 - D * κ) ^ 2 * γ)

variable {B : Matrix ι ι ℝ} {c : ι → ℝ} {k : ℝ}

/-- Affine-allowance theorem in a form usable with a rational upper square root. -/
theorem affine_cap_of_sq (hf : S.Feasible Q (c + B *ᵥ z) z)
    (hc : 0 ≤ c) (hb : ∀ i j, 0 ≤ B i j) (hq : Q.Active 2)
    (hk : 0 ≤ k) (hB : S.w ᵥ* B ≤ k • S.w) (ha : 0 < 1 - S.spread * k)
    {R : ℝ} (hr : 0 ≤ R)
    (hs : k ^ 2 + 4 * (1 - S.spread * k) * S.gamma Q 2 * (S.w ⬝ᵥ c) ≤ R ^ 2) :
    let T := limit S.spread k (S.w ⬝ᵥ c) (S.gamma Q 2) R
    S.w ⬝ᵥ z ≤ T ∧ ∀ i, z i ≤ S.v i * ((1 + S.spread * k) * T + S.spread * (S.w ⬝ᵥ c)) := by
  have hη : 0 ≤ c + B *ᵥ z := add_nonneg hc
    (fun i => dotProduct_nonneg_of_nonneg (hb i) hf.1)
  have he : S.w ⬝ᵥ (c + B *ᵥ z) ≤ S.w ⬝ᵥ c + k * (S.w ⬝ᵥ z) := by
    have h := dotProduct_le_dotProduct_of_nonneg_right hB hf.1
    rw [smul_dotProduct, smul_eq_mul] at h
    rw [dotProduct_add, dotProduct_mulVec]
    exact add_le_add_right h _
  have hτ := (S.tau_le hη).trans (mul_le_mul_of_nonneg_left he S.spread_nonneg)
  have hT := quadratic (t := S.w ⬝ᵥ z) (β := S.spread * (S.w ⬝ᵥ c))
    ha (S.gamma_pos Q hq) hk (by ring) (by linarith only [hτ]) ((S.mass hf 2).trans he) hr hs
  refine ⟨hT, fun i => ?_⟩
  rw [mul_comm, ← div_le_iff₀ (S.vpos i)]
  apply le_trans _ (add_le_add_left
    (mul_le_mul_of_nonneg_left hT (add_nonneg zero_le_one (mul_nonneg S.spread_nonneg hk))) _)
  linarith only [hτ, (abs_le.mp (S.deviation hf i)).2]

/-- Affine-allowance bounds using the exact nonnegative square root. -/
theorem affine_cap (hf : S.Feasible Q (c + B *ᵥ z) z)
    (hc : 0 ≤ c) (hb : ∀ i j, 0 ≤ B i j) (hq : Q.Active 2)
    (hk : 0 ≤ k) (hB : S.w ᵥ* B ≤ k • S.w) (ha : 0 < 1 - S.spread * k) :
    let R := Real.sqrt (k ^ 2 + 4 * (1 - S.spread * k) * S.gamma Q 2 * (S.w ⬝ᵥ c))
    let T := limit S.spread k (S.w ⬝ᵥ c) (S.gamma Q 2) R
    S.w ⬝ᵥ z ≤ T ∧ ∀ i, z i ≤ S.v i * ((1 + S.spread * k) * T + S.spread * (S.w ⬝ᵥ c)) := by
  apply S.affine_cap_of_sq hf hc hb hq hk hB ha (Real.sqrt_nonneg _)
  have he := dotProduct_nonneg_of_nonneg (show 0 ≤ S.w from fun j => (S.wpos j).le) hc
  have hg := S.gamma_pos Q hq
  exact (Real.sq_sqrt (by positivity)).symm.le

end System

/-- In the scalar critical system with a positive quadratic term,
the square-root estimate describes the whole feasible interval. -/
theorem scalar_sharp {γ η z : ℝ} (hg : 0 < γ) (he : 0 ≤ η) :
    0 ≤ z ∧ z + γ * z ^ 2 - η ≤ z ↔ 0 ≤ z ∧ z ≤ Real.sqrt (η / γ) := by
  refine and_congr_right fun hz => ?_
  rw [Real.le_sqrt hz (div_nonneg he hg.le), le_div_iff₀ hg]
  constructor <;> intro h <;> linarith

/-- Any positive linear estimate fails for every sufficiently small positive allowance. -/
theorem no_linear_estimate {γ M η : ℝ} (hg : 0 < γ) (hm : 0 < M)
    (he : 0 < η) (h : η < 1 / (γ * M ^ 2)) : M * η < Real.sqrt (η / γ) := by
  rw [Real.lt_sqrt (mul_pos hm he).le, lt_div_iff₀ hg]
  rw [lt_div_iff₀ (by positivity : 0 < γ * M ^ 2)] at h
  linarith only [mul_lt_mul_of_pos_right h he]

end
end Minlp.CriticalFeedback
