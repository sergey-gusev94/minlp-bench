module

public import Mathlib.Data.Int.Interval
public import Mathlib.Analysis.Convex.Hull
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Integer square lifts for pedigree models

The exact and perturbed certificates of `pedigree-lifting` and `pedigree-deep`.
Matrices and budget rows are interpreted over the reals. Any candidate integer
factor or inverse matrix must satisfy the displayed identities exactly.
-/
namespace Minlp.Pedigree

open Matrix Finset
open scoped Matrix
noncomputable section

/-- The chord connecting the square at consecutive integers. -/
def chord (j : ℤ) (u : ℝ) := (2*j+1)*u-j*(j+1)

theorem chord_le (j m : ℤ) : chord j m ≤ (m : ℝ)^2 := by
  unfold chord
  rcases le_or_gt m j with h | h
  · have : (m : ℝ) ≤ j := by exact_mod_cast h
    nlinarith [mul_nonneg (sub_nonneg.mpr this)
      (show 0 ≤ (j : ℝ)+1-m by linarith)]
  · have : (j : ℝ)+1 ≤ m := by exact_mod_cast (show j+1 ≤ m by omega)
    nlinarith [mul_nonneg (show 0 ≤ (m : ℝ)-j by linarith)
      (show 0 ≤ (m : ℝ)-j-1 by linarith)]

theorem chord_excess (j : ℤ) {u : ℝ} (hl : j ≤ u) (hu : u ≤ j+1) :
    chord j u - u^2 = (u-j)*(j+1-u) ∧ 0 ≤ chord j u - u^2 ∧
      chord j u - u^2 ≤ 1/4 := by
  unfold chord
  refine ⟨by ring, ?_, ?_⟩
  · nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu)]
  · nlinarith [sq_nonneg (2*u-2*j-1)]

def Rows (L U : ℤ) (u s : ℝ) : Prop :=
  (L = U → (L : ℝ)^2 ≤ s) ∧ ∀ j : ℤ, L ≤ j → j < U → chord j u ≤ s

theorem rows_iff {L U m : ℤ} (hl : L ≤ m) (hu : m ≤ U) (s : ℝ) :
    Rows L U m s ↔ (m : ℝ)^2 ≤ s := by
  constructor
  · rintro ⟨hs, h⟩
    by_cases h1 : L = m
    · subst L
      by_cases hm : m = U
      · exact hs hm
      · have := h m le_rfl (by omega)
        unfold chord at this
        nlinarith
    · have := h (m-1) (by omega) (by omega)
      unfold chord at this
      push_cast at this
      nlinarith
  · intro h
    exact ⟨fun he => by rwa [show L = m by omega], fun j _ _ => (chord_le j m).trans h⟩

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

def Binary (x : ι → ℝ) := ∀ i, x i = 0 ∨ x i = 1

def quad (A : Matrix ι ι ℝ) (x : ι → ℝ) := x ⬝ᵥ A *ᵥ x

theorem gram [DecidableEq κ] (T : Matrix κ ι ℝ) (D : κ → ℝ) (x : ι → ℝ) :
    quad (Tᵀ * diagonal D * T) x = ∑ k, D k * ((T *ᵥ x) k)^2 := by
  unfold quad
  rw [← mulVec_mulVec, ← mulVec_mulVec, dotProduct_mulVec, vecMul_transpose]
  unfold dotProduct
  apply sum_congr rfl
  intro k _
  rw [mulVec_diagonal]
  ring

/-- Integer coefficients need not be nonnegative. -/
theorem integral_load (E : ι → ℝ) {x : ι → ℝ} (hx : Binary x)
    (hE : ∀ i, ∃ a : ℤ, E i = a) : ∃ m : ℤ, E ⬝ᵥ x = m := by
  choose a ha using hE
  classical
  refine ⟨∑ i, if x i = 1 then a i else 0, ?_⟩
  unfold dotProduct
  rw [Int.cast_sum]
  apply sum_congr rfl
  intro i _
  rcases hx i with h | h <;> simp [h, ha]

theorem box_bounds (E : ι → ℝ) {x : ι → ℝ} (hx : Binary x) :
    E ⬝ᵥ x ∈ Set.Icc (∑ i, min 0 (E i)) (∑ i, max 0 (E i)) := by
  unfold dotProduct
  constructor <;> apply sum_le_sum <;> intro i _ <;>
    rcases hx i with h | h <;> simp [h]

/-- Exact projection for a signed integer Gram certificate with arbitrary
diagonal correction, linear part and constant. -/
theorem exact_projection [DecidableEq ι] [DecidableEq κ]
    {ρ : ℝ} (hρ : 0 < ρ) (A : Matrix ι ι ℝ) (E : Matrix κ ι ℝ) (w : κ → ℝ)
    (d l : ι → ℝ) (c b : ℝ) (L U : κ → ℤ)
    (hint : ∀ k i, ∃ a : ℤ, E k i = a) (hw : ∀ k, 0 ≤ w k)
    (cert : ρ • A = Eᵀ * diagonal w * E + diagonal d)
    {x : ι → ℝ} (hx : Binary x) (bounds : ∀ k, L k ≤ (E *ᵥ x) k ∧ (E *ᵥ x) k ≤ U k) :
    quad A x + l ⬝ᵥ x + c ≤ b ↔
      ∃ s : κ → ℝ, (∀ k, Rows (L k) (U k) ((E *ᵥ x) k) (s k)) ∧
        (∑ k, w k * s k) + (d + ρ • l) ⬝ᵥ x + ρ*c ≤ ρ*b := by
  have identity : ρ * quad A x = (∑ k, w k * ((E *ᵥ x) k)^2) + d ⬝ᵥ x := by
    rw [← gram, show ρ * quad A x = quad (ρ • A) x by
      unfold quad; rw [smul_mulVec, dotProduct_smul]; rfl]
    rw [cert, quad, add_mulVec, dotProduct_add, quad]
    congr 1
    unfold dotProduct
    apply sum_congr rfl
    intro i _
    rw [mulVec_diagonal]
    rcases hx i with h | h <;> simp [h]
  have tight (k : κ) (s : ℝ) :
      Rows (L k) (U k) ((E *ᵥ x) k) s ↔ ((E *ᵥ x) k)^2 ≤ s := by
    obtain ⟨m,hm⟩ := integral_load (E k) hx (hint k)
    change (E *ᵥ x) k = _ at hm
    obtain ⟨hl, hu⟩ := bounds k
    rw [hm] at hl hu ⊢
    exact rows_iff (by exact_mod_cast hl) (by exact_mod_cast hu) s
  rw [← mul_le_mul_iff_right₀ hρ, mul_add, mul_add, identity, add_dotProduct, smul_dotProduct,
    smul_eq_mul]
  constructor
  · intro h
    exact ⟨fun k => ((E *ᵥ x) k)^2, fun k => (tight k _).mpr le_rfl, by linarith⟩
  · rintro ⟨s, hrow, hsum⟩
    have := sum_le_sum (s := univ) fun k _ =>
      mul_le_mul_of_nonneg_left ((tight k _).mp (hrow k)) (hw k)
    linarith

/-- Entrywise sums of signed coefficient errors on the selectable submatrix. -/
def allowance (E : Matrix ι ι ℝ) := ∑ i, ∑ j, max 0 (E i j)

theorem defect_upper (E : Matrix ι ι ℝ) {x : ι → ℝ} (hx : Binary x) :
    quad E x ≤ allowance E := by
  simp only [quad, dotProduct, mulVec, Finset.mul_sum, allowance]
  apply sum_le_sum
  intro i _
  apply sum_le_sum
  intro j _
  rcases hx i with hi | hi <;> rcases hx j with hj | hj <;> simp [hi,hj]

theorem rounded (S A : Matrix ι ι ℝ) {x : ι → ℝ} (hx : Binary x) :
    quad A x ≤ quad S x + allowance (A-S) ∧
    quad S x ≤ quad A x + allowance (S-A) := by
  have h (B C : Matrix ι ι ℝ) : quad B x ≤ quad C x + allowance (B-C) := by
    have := defect_upper (B-C) hx
    rw [quad, sub_mulVec, dotProduct_sub] at this
    exact sub_le_iff_le_add'.mp this
  exact ⟨h A S, h S A⟩

omit [Fintype ι] in
/-- The columns of F embed selectable coordinates into the original index
set. This also permits a rectangular map when fixed coordinates are absent. -/
theorem inverse_certificate [DecidableEq κ] (N T A : Matrix κ κ ℝ)
    (F : Matrix κ ι ℝ) (D : κ → ℝ) (inv : T * N = 1)
    (cert : N * A * Nᵀ = diagonal D) :
    Nᵀ * (Tᵀ * F) = F ∧
    Fᵀ * A * F = (Tᵀ * F)ᵀ * diagonal D * (Tᵀ * F) := by
  have h : Nᵀ * (Tᵀ * F) = F := by
    rw [← Matrix.mul_assoc, ← transpose_mul, inv, transpose_one, Matrix.one_mul]
  refine ⟨h, ?_⟩
  have h' := congrArg Matrix.transpose h
  rw [transpose_mul, transpose_transpose] at h'
  rw [← cert, ← Matrix.mul_assoc (Tᵀ * F)ᵀ (N * A) Nᵀ,
      ← Matrix.mul_assoc (Tᵀ * F)ᵀ N A, h', Matrix.mul_assoc _ Nᵀ (Tᵀ * F), h]

def weightedChord (D d : ℝ) (j : ℤ) (y : ℝ) := D/d^2 * chord j (d*y)

theorem weighted_gap {D d y : ℝ} (hd : 0 < d) (j : ℤ) :
    D*y^2 - weightedChord D d j y = D*(d*y-j)*(d*y-j-1)/d^2 := by
  unfold weightedChord chord
  field_simp
  ring

theorem weighted_chord {D d y : ℝ} (hD : 0 ≤ D) (hd : 0 < d)
    (hint : ∃ z : ℤ, d*y = z) (j : ℤ) :
    weightedChord D d j y ≤ D*y^2 := by
  obtain ⟨m,hm⟩ := hint
  unfold weightedChord
  rw [hm]
  exact (mul_le_mul_of_nonneg_left (chord_le j m) (div_nonneg hD (sq_nonneg _))).trans
    (by rw [← hm]; exact le_of_eq (by field_simp))

/-- Nonnegative envelope of any retained family, including an empty one. -/
def charge (D d y : ℝ) (J : Finset ℤ) : ℝ :=
  (insert 0 (J.image fun j => weightedChord D d j y)).max' (by simp)

theorem charge_spec (D d y : ℝ) (J : Finset ℤ) :
    0 ≤ charge D d y J ∧ ∀ j ∈ J, weightedChord D d j y ≤ charge D d y J := by
  exact ⟨le_max' _ _ (mem_insert_self ..), fun j hj =>
    le_max' _ _ (mem_insert_of_mem (mem_image_of_mem (fun j => weightedChord D d j y) hj))⟩

theorem charge_le {D d y u η M : ℝ} (J : Finset ℤ)
    (hD : 0 ≤ D) (hd : 0 < d) (hint : ∃ z : ℤ, d*u = z) (he : |y-u| ≤ η)
    (hM : 0 ≤ M) (slopes : ∀ j ∈ J, D/d^2*(2*j+1)*d ∈ Set.Icc (0:ℝ) M) :
    charge D d y J ≤ D*u^2 + M*η := by
  have hη := (abs_nonneg _).trans he
  apply Finset.max'_le
  intro v hv
  rcases mem_insert.mp hv with rfl | h
  · positivity
  rcases mem_image.mp h with ⟨j,hj,rfl⟩
  have err := mul_le_mul_of_nonneg_left (abs_le.mp he).2 (slopes j hj).1
  have err' := mul_le_mul_of_nonneg_right (slopes j hj).2 hη
  have orig := weighted_chord hD hd hint j
  unfold weightedChord chord at *
  linarith only [err,err',orig]

theorem charge_exact {D d y : ℝ} {U m : ℤ}
    (hD : 0 ≤ D) (hd : 0 < d) (hm : d*y = m) (hl : 0 ≤ m) (hu : m ≤ U) :
    charge D d y (Ico 0 U) = D*y^2 := by
  apply le_antisymm
  · apply Finset.max'_le
    intro v hv
    rcases mem_insert.mp hv with rfl | h
    · positivity
    rcases mem_image.mp h with ⟨j,_,rfl⟩
    exact weighted_chord hD hd ⟨m,hm⟩ j
  · obtain ⟨hz,hj⟩ := charge_spec D d y (Ico 0 U)
    by_cases h0 : U = 0
    · rw [show m = 0 by omega, Int.cast_zero] at hm
      have : y = 0 := (mul_eq_zero.mp hm).resolve_left hd.ne'
      simpa [this] using hz
    have ht : ∃ j ∈ Ico 0 U, chord j m = (m : ℝ)^2 := by
      by_cases he : m = U
      · refine ⟨m-1, mem_Ico.mpr ⟨by omega, by omega⟩, ?_⟩
        unfold chord
        push_cast
        ring
      · exact ⟨m, mem_Ico.mpr ⟨by omega, by omega⟩, by unfold chord; ring⟩
    obtain ⟨j,hj',ht'⟩ := ht
    have := hj j hj'
    rw [weightedChord, hm, ht', ← hm] at this
    exact le_trans (le_of_eq (by field_simp)) this

private theorem column_bounds (T : ι → ℝ) (hT : ∀ i, 0 ≤ T i)
    {x r e : ι → ℝ} (hr : Binary r) (he : ∀ i, |x i - r i| ≤ e i) :
    |T ⬝ᵥ x - T ⬝ᵥ r| ≤ T ⬝ᵥ e ∧ 0 ≤ T ⬝ᵥ r ∧ T ⬝ᵥ r ≤ ∑ i, T i := by
  rw [← dotProduct_sub]
  unfold dotProduct
  refine ⟨(abs_sum_le_sum_abs _ _).trans ?_, sum_nonneg ?_, sum_le_sum ?_⟩
  · apply sum_le_sum
    intro i _
    rw [abs_mul, abs_of_nonneg (hT i)]
    exact mul_le_mul_of_nonneg_left (he i) (hT i)
  · intro i _
    rcases hr i with h | h <;> simp [h, hT i]
  · intro i _
    rcases hr i with h | h <;> simp [h, hT i]

/-- A unit column is exactly affine on the binary grid. It is also
permissible to replace its nonnegative envelope by the signed affine term. -/
theorem unit_le {D y r e : ℝ} (hD : 0 ≤ D) (hr : r = 0 ∨ r = 1)
    (he : |y-r| ≤ e) : D*y ≤ D*r^2 + D*e := by
  have := mul_le_mul_of_nonneg_left (abs_le.mp he).2 hD
  rcases hr with rfl | rfl <;> linarith

/-- Paid extension for arbitrary retained sets, with exact zero columns
allowed. A unit column may use the single chord at zero with d = 1. -/
theorem extension [DecidableEq κ] (S : Matrix ι ι ℝ) (T F : Matrix κ ι ℝ)
    (N : Matrix κ κ ℝ) (D d M : κ → ℝ) (J : κ → Finset ℤ)
    (recurrence : Nᵀ * T = F) (hT : ∀ k i, 0 ≤ T k i)
    (hint : ∀ k i, ∃ m : ℤ, d k * T k i = m) (hd : ∀ k, 0 < d k)
    (hD : ∀ k, 0 ≤ D k) (hM : ∀ k, 0 ≤ M k)
    (slopes : ∀ k, ∀ j ∈ J k, D k/(d k)^2*(2*j+1)*d k ∈ Set.Icc (0:ℝ) (M k))
    {x r e : ι → ℝ} (hr : Binary r) (he : ∀ i, |x i - r i| ≤ e i)
    {θ Γ : ℝ} (accepted : quad S r ≤ θ + Γ) :
    let A := Tᵀ * diagonal D * T
    let y := T *ᵥ x
    let w := fun k => charge (D k) (d k) (y k) (J k)
    let η := T *ᵥ e
    let H := fun k => ∑ i, T k i
    Nᵀ *ᵥ y = F *ᵥ x ∧
    (∀ k, y k ∈ Set.Icc (-η k) (H k + η k) ∧
      w k ∈ Set.Icc 0 (D k*(H k)^2 + M k*η k) ∧
      ∀ j ∈ J k, weightedChord (D k) (d k) j (y k) ≤ w k) ∧
    ∑ k, w k ≤ θ + Γ + allowance (A-S) + ∑ k, M k*η k := by
  intro A y w η H
  have bnd (k : κ) : |y k - (T *ᵥ r) k| ≤ η k ∧
      0 ≤ (T *ᵥ r) k ∧ (T *ᵥ r) k ≤ H k :=
    column_bounds (T k) (hT k) hr he
  have cost (k : κ) : w k ≤ D k*((T *ᵥ r) k)^2 + M k*η k := by
    refine charge_le (J k) (hD k) (hd k) ?_ (bnd k).1 (hM k) (slopes k)
    obtain ⟨m,hm⟩ := integral_load (fun i => d k * T k i) hr (hint k)
    refine ⟨m, ?_⟩
    change d k * (T k ⬝ᵥ r) = _
    rw [← smul_eq_mul, ← smul_dotProduct]
    exact hm
  refine ⟨by unfold y; rw [mulVec_mulVec, recurrence], ?_, ?_⟩
  · intro k
    obtain ⟨he', h0, h1⟩ := bnd k
    obtain ⟨hz,hrow⟩ := charge_spec (D k) (d k) (y k) (J k)
    refine ⟨⟨by linarith [(abs_le.mp he').1], by linarith [(abs_le.mp he').2]⟩,
      ⟨hz, (cost k).trans (add_le_add (mul_le_mul_of_nonneg_left ?_ (hD k)) le_rfl)⟩, hrow⟩
    exact pow_le_pow_left₀ h0 h1 _
  · have h := sum_le_sum (s := univ) fun k _ => cost k
    rw [sum_add_distrib, ← gram] at h
    exact h.trans (add_le_add ((rounded S A hr).1.trans (add_le_add accepted le_rfl)) le_rfl)

theorem slope_bound {D d : ℝ} {j U : ℤ} (hD : 0 ≤ D) (hd : 0 < d)
    (hj : 0 ≤ j) (hu : j < U) :
    D/d^2*(2*j+1)*d ∈ Set.Icc (0:ℝ) (D*(2*U-1)/d) := by
  have h : (j : ℝ)+1 ≤ U := by exact_mod_cast (show j+1 ≤ U by omega)
  refine ⟨by positivity, ?_⟩
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left h hD]

/-- An even column sum suffices. The linear correction is twice an integer. -/
theorem parity (E : Matrix κ ι ℤ) (x : ι → ℤ) (c : ℤ)
    (h : ∀ i, (2:ℤ) ∣ ∑ k, E k i) :
    (2:ℤ) ∣ (∑ k, ((E *ᵥ x) k)^2) + 2*c := by
  have hu : (2:ℤ) ∣ ∑ k, (E *ᵥ x) k := by
    unfold mulVec dotProduct
    rw [sum_comm]
    apply Finset.dvd_sum
    intro i _
    rw [← sum_mul]
    exact dvd_mul_of_dvd_left (h i) _
  have hd : (2:ℤ) ∣ ∑ k, (((E *ᵥ x) k)^2 - (E *ᵥ x) k) := by
    apply Finset.dvd_sum
    intro k _
    rw [pow_two, ← mul_one ((E *ᵥ x) k)] -- factor the difference of consecutive products
    convert (Int.even_mul_pred_self ((E *ᵥ x) k)).two_dvd using 1
    ring
  rw [sum_sub_distrib] at hd
  exact dvd_add ((dvd_sub_left hu).mp hd) (dvd_mul_right _ _)

def budget (b : ℝ) := 2 * (⌊2*b⌋ : ℝ)

theorem budget_le (b : ℝ) : budget b ≤ 4*b := by
  unfold budget
  linarith [Int.floor_le (2*b)]

theorem even_gap {p b : ℝ} (h : ∃ m : ℤ, p = 2*m) (hp : p < budget b + 2) :
    p ≤ budget b := by
  obtain ⟨m,rfl⟩ := h
  unfold budget at *
  have hm : m < ⌊2*b⌋+1 := by
    exact_mod_cast (show (m:ℝ) < (⌊2*b⌋:ℝ)+1 by linarith)
  exact mul_le_mul_of_nonneg_left (by exact_mod_cast (show m ≤ ⌊2*b⌋ by omega)) (by norm_num)

/-- The strict margins are essential on both sides of the parity step. -/
theorem tolerance {b q R H Δ : ℝ} (hlattice : ∃ m : ℤ, 4*q = 2*m)
    (hq : 4*q ≤ 4*b+R) (hR : R < budget b+2-4*b)
    (hH : H ≤ 4*q+Δ) (hΔ : 0 ≤ Δ) (hgap : Δ < 2) :
    q ≤ b ∧ H ≤ budget b+Δ ∧
      ∀ v : ℝ, (∃ m : ℤ, 4*v = 2*m) → (4*v ≤ budget b+Δ ↔ v ≤ b) := by
  have h := even_gap (b := b) hlattice (by linarith)
  refine ⟨by linarith [budget_le b], by linarith, ?_⟩
  intro v hv
  constructor
  · intro he
    have := even_gap (b := b) hv (by linarith)
    linarith [budget_le b]
  · intro he
    have hm : 4*b < budget b + 2 := by
      unfold budget
      linarith [Int.lt_floor_add_one (2*b)]
    have := even_gap (b := b) hv (by linarith)
    linarith

/-- Minimize over both unreduced and cutoff-pruned extensions. -/
theorem final_check {D z E g incumbent : ℝ} (he : |incumbent-z| ≤ E)
    {v : ℝ} (search : D ≤ v ∨ ∃ C : ℝ, incumbent ≤ C ∧ C-g ≤ v) :
    min D (z-E-g) ≤ v := by
  rcases search with hl | ⟨C,hc,hl⟩
  · exact (min_le_left ..).trans hl
  · exact (min_le_right ..).trans (by linarith [(abs_le.mp he).1])

/-- Costs are split into nonnegative positive and negative parts. Fixed
coordinates have separate costs and radii. -/
theorem transport (p n : ι → ℝ) (f : κ → ℝ) (hp : ∀ i, 0 ≤ p i) (hn : ∀ i, 0 ≤ n i)
    {x r : ι → ℝ} (hr : Binary r) {y : κ → ℝ} {τ β ε c Λ z : ℝ}
    (hτ : τ ∈ Set.Ico (0:ℝ) 1) (hβ : 0 ≤ β)
    (hx : ∀ i, |x i-r i| ≤ τ) (hb : ∀ i, -β ≤ x i) (hy : ∀ i, |y i| ≤ β)
    (hl : Λ ≤ (p-n) ⬝ᵥ r) (hz : c + (p-n) ⬝ᵥ x + f ⬝ᵥ y - ε ≤ z) :
    let pos := ∑ i, p i
    let neg := ∑ i, n i
    let fix := ∑ j, |f j|
    c+Λ-τ*min pos (max 0 (Λ+neg))-τ*neg-β*(pos+fix)-ε ≤ z := by
  intro pos neg fix
  have posX : p ⬝ᵥ r - τ*(p ⬝ᵥ r) - β*pos ≤ p ⬝ᵥ x := by
    unfold dotProduct pos
    rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
    apply sum_le_sum
    intro i _
    have h : r i-τ*r i-β ≤ x i := by
      rcases hr i with h | h <;> rw [h] <;> linarith [(abs_le.mp (hx i)).1, hb i]
    linarith only [mul_le_mul_of_nonneg_left h (hp i)]
  have negX : n ⬝ᵥ x ≤ n ⬝ᵥ r + τ*neg := by
    unfold dotProduct neg
    rw [mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    linarith only [mul_le_mul_of_nonneg_left (abs_le.mp (hx i)).2 (hn i)]
  have fixY : -(β*fix) ≤ f ⬝ᵥ y := by
    unfold dotProduct fix
    rw [mul_sum, ← sum_neg_distrib]
    apply sum_le_sum
    intro j _
    have := mul_le_mul_of_nonneg_left (hy j) (abs_nonneg (f j))
    rw [← abs_mul, mul_comm _ β] at this
    exact (abs_le.mp this).1
  have P := (column_bounds p hp hr (x := x) (e := fun _ => τ) hx).2.2
  have N := (column_bounds n hn hr (x := x) (e := fun _ => τ) hx).2.2
  change p ⬝ᵥ r ≤ pos at P
  change n ⬝ᵥ r ≤ neg at N
  rw [sub_dotProduct] at hl hz
  have hs := mul_le_mul_of_nonneg_right hτ.2.le (sub_nonneg.mpr hl)
  rcases le_total pos (max 0 (Λ+neg)) with h | h
  · rw [min_eq_left h]
    linarith [mul_le_mul_of_nonneg_left P hτ.1]
  · rw [min_eq_right h]
    linarith [mul_le_mul_of_nonneg_left N hτ.1,
      mul_le_mul_of_nonneg_left (le_max_right 0 (Λ+neg)) hτ.1]

/-! ## Hull in the founder and child-count coordinates -/

def Grid (n : ℤ) : Set (ℝ × ℝ × ℝ) :=
  {p | (p.1 = 0 ∨ p.1 = 1) ∧ (∃ m : ℤ, 0 ≤ m ∧ m ≤ n ∧ p.2.1 = m) ∧
    (2*p.1+p.2.1)^2 ≤ p.2.2}

def JointRows (n : ℤ) (x N s : ℝ) : Prop :=
  x ∈ Set.Icc (0:ℝ) 1 ∧ 0 ≤ N ∧ N ≤ n ∧
  4*x+N ≤ s ∧ (∀ t : ℤ, 1 ≤ t → t ≤ n → chord t (2*x+N) ≤ s) ∧
  (4*n+4)*x+(2*n+3)*N-n*(n+3) ≤ s

private theorem grid_valid {n : ℤ} {x N s : ℝ} (h : (x,N,s) ∈ Grid n) :
    JointRows n x N s := by
  obtain ⟨hx, ⟨m,hm,hu,he⟩, hs⟩ := h
  change N = _ at he
  change x = 0 ∨ x = 1 at hx
  change (2*x+N)^2 ≤ s at hs
  subst N
  have lm : 0 ≤ (m:ℝ) := by exact_mod_cast hm
  have um : (m:ℝ) ≤ n := by exact_mod_cast hu
  refine ⟨by rcases hx with rfl | rfl <;> simp, lm, um, ?_, ?_, ?_⟩
  · have h0 := chord_le 0 m
    simp [chord] at h0
    rcases hx with rfl | rfl <;> linarith
  · intro t _ _
    refine le_trans ?_ hs
    obtain ⟨k,hk⟩ : ∃ k : ℤ, 2*x+m = (k:ℝ) := by
      rcases hx with rfl | rfl
      · exact ⟨m, by simp⟩
      · exact ⟨2+m, by simp⟩
    rw [hk]
    exact chord_le t k
  · rcases hx with rfl | rfl
    · have := chord_le n m
      unfold chord at this
      linarith
    · have := chord_le (n+1) (m+2)
      unfold chord at this
      push_cast at this
      linarith

private theorem joint_convex (n : ℤ) :
    Convex ℝ {p : ℝ × ℝ × ℝ | JointRows n p.1 p.2.1 p.2.2} := by
  rintro ⟨x,N,s⟩ ⟨⟨hx0,hx1⟩,hN0,hN1,hs0,hs,hs1⟩
    ⟨y,M,r⟩ ⟨⟨hy0,hy1⟩,hM0,hM1,hr0,hr,hr1⟩ a b ha hb hab
  simp only [Set.mem_ofPred_eq, Prod.smul_fst, Prod.smul_snd, Prod.fst_add, Prod.snd_add,
    smul_eq_mul, JointRows, Set.mem_Icc] at *
  have mix {p q u v : ℝ} (h : p ≤ u) (g : q ≤ v) : a*p+b*q ≤ a*u+b*v :=
    add_le_add (mul_le_mul_of_nonneg_left h ha) (mul_le_mul_of_nonneg_left g hb)
  have shift (c : ℝ) : a*c+b*c = c := by rw [← add_mul, hab, one_mul]
  refine ⟨⟨by linarith only [mix hx0 hy0], by linarith only [mix hx1 hy1,hab]⟩,
    by linarith only [mix hN0 hM0], by linarith only [mix hN1 hM1, shift n],
    by linarith only [mix hs0 hr0], ?_, ?_⟩
  · intro t ht hu
    have := mix (hs t ht hu) (hr t ht hu)
    unfold chord at this ⊢
    linarith only [this, shift (t*(t+1))]
  · linarith only [mix hs1 hr1, shift (n*(n+3))]

private theorem interpolate {n : ℤ} {x L U s r u : ℝ}
    (hl : (x,L,s) ∈ convexHull ℝ (Grid n)) (hu : (x,U,r) ∈ convexHull ℝ (Grid n))
    (h : u ∈ Set.Icc L U) {A B : ℝ} (hs : A*L+B = s) (hr : A*U+B = r) :
    (x,u,A*u+B) ∈ convexHull ℝ (Grid n) := by
  rw [← segment_eq_Icc (h.1.trans h.2)] at h
  obtain ⟨a,b,ha,hb,hab,rfl⟩ := h
  convert convex_convexHull ℝ _ hl hu ha hb hab using 1
  simp only [Prod.ext_iff, Prod.smul_fst, Prod.smul_snd, Prod.fst_add, Prod.snd_add, smul_eq_mul]
  exact ⟨by rw [← add_mul,hab,one_mul], trivial, by
    rw [← hs, ← hr]; linarith only [congrArg (fun z => z*B) hab]⟩

/-- Interpolate on a supporting plane between two pairs of tight grid
points. A repeated endpoint is allowed. -/
private theorem strip {n : ℤ} {x N s : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1)
    (a b c : ℝ) (i j k l : ℤ)
    (hi : 0 ≤ i ∧ i ≤ n) (hj : 0 ≤ j ∧ j ≤ n)
    (hk : 0 ≤ k ∧ k ≤ n) (hl : 0 ≤ l ∧ l ≤ n)
    (ei : b*i+c = (i:ℝ)^2) (ej : a+b*j+c = (2+(j:ℝ))^2)
    (ek : b*k+c = (k:ℝ)^2) (el : a+b*l+c = (2+(l:ℝ))^2)
    (hN : N ∈ Set.Icc ((1-x)*i+x*j) ((1-x)*k+x*l))
    (hs : a*x+b*N+c ≤ s) : (x,N,s) ∈ convexHull ℝ (Grid n) := by
  let δ := s - (a*x+b*N+c)
  have mk (m p : ℤ) (hm : 0 ≤ m ∧ m ≤ n) (hp : 0 ≤ p ∧ p ≤ n)
      (em : b*m+c = (m:ℝ)^2) (ep : a+b*p+c = (2+(p:ℝ))^2) :
      (x,(1-x)*m+x*p,b*((1-x)*m+x*p)+(a*x+c+δ)) ∈ convexHull ℝ (Grid n) := by
    have h0 : ((0:ℝ), (m:ℝ), b*m+c+δ) ∈ Grid n :=
      ⟨Or.inl rfl, ⟨m,hm.1,hm.2,rfl⟩, by dsimp [δ]; linarith⟩
    have h1 : ((1:ℝ), (p:ℝ), a+b*p+c+δ) ∈ Grid n :=
      ⟨Or.inr rfl, ⟨p,hp.1,hp.2,rfl⟩, by dsimp [δ]; linarith⟩
    convert convex_convexHull ℝ _ (subset_convexHull ℝ _ h0) (subset_convexHull ℝ _ h1)
      (sub_nonneg.mpr hx.2) hx.1 (sub_add_cancel _ _) using 1
    simp only [Prod.ext_iff, Prod.smul_fst, Prod.smul_snd, Prod.fst_add, Prod.snd_add, smul_eq_mul]
    exact ⟨by ring, trivial, by ring⟩
  have h := interpolate (mk i j hi hj ei ej) (mk k l hk hl ek el) hN
    (A := b) (B := a*x+c+δ) rfl rfl
  rwa [show b*N+(a*x+c+δ) = s by unfold δ; ring] at h

/-- The aggregated founder–child hull, including the degenerate case n = 0.
Each strip is generated explicitly by convex combinations of grid points. -/
theorem joint_hull (n : ℤ) (x N s : ℝ) :
    (x,N,s) ∈ convexHull ℝ (Grid n) ↔ JointRows n x N s := by
  constructor
  · exact convexHull_min (fun p hp => grid_valid hp) (joint_convex n)
      (a := (x,N,s))
  rintro ⟨hx, hN, hn, hf, hm, hl⟩
  have hx0 := hx.1
  have hx1 := hx.2
  have nn : 0 ≤ n := by exact_mod_cast (hN.trans hn)
  by_cases hz : n = 0
  · subst n
    rw [Int.cast_zero] at hn
    apply strip hx 4 1 0 0 0 0 0 <;> norm_num <;> linarith
  by_cases h : N ≤ 1-x
  · apply strip hx 4 1 0 0 0 1 0 <;> first | omega | (norm_num; done) |
      (constructor <;> push_cast <;> linarith) | linarith
  by_cases g : (n:ℝ)-x ≤ N
  · apply strip hx (4*n+4) (2*n+3) (-(n*(n+3))) n (n-1) n n
    all_goals first | omega | (push_cast; ring1) |
      (constructor <;> push_cast <;> linarith)
  have h2 : 2 ≤ n := by
    have : 1 < n := by exact_mod_cast (show 1 < (n:ℝ) by linarith)
    omega
  by_cases ht : 2*x+N ≤ 2
  · have hh := hm 1 (by omega) (by omega)
    unfold chord at hh
    push_cast at hh
    apply strip hx 6 3 (-2) 1 0 2 0
    all_goals first | omega | (norm_num; done) |
      (constructor <;> push_cast <;> linarith) | linarith
  by_cases ht' : n ≤ 2*x+N
  · have hh := hm n (by omega) le_rfl
    unfold chord at hh
    apply strip hx (4*n+2) (2*n+1) (-(n*(n+1))) n (n-2) n (n-1)
    all_goals first | omega | (push_cast; ring1) |
      (constructor <;> push_cast <;> linarith) | linarith
  let t := ⌊2*x+N⌋
  have low : (t:ℝ) ≤ 2*x+N := Int.floor_le _
  have high : 2*x+N < (t:ℝ)+1 := Int.lt_floor_add_one _
  have t0 : 2 ≤ t := by exact_mod_cast (show (1:ℝ) < t by linarith)
  have tn : t < n := by exact_mod_cast (show (t:ℝ) < n by linarith)
  have hh := hm t (by omega) (by omega)
  unfold chord at hh
  apply strip hx (4*t+2) (2*t+1) (-(t*(t+1))) t (t-2) (t+1) (t-1)
  all_goals first | omega | (push_cast; ring1) |
    (constructor <;> push_cast <;> linarith) | linarith

theorem singleton_joint (x N s : ℝ) :
    JointRows 1 x N s ↔ x ∈ Set.Icc (0:ℝ) 1 ∧ N ∈ Set.Icc (0:ℝ) 1 ∧
      4*x+N ≤ s ∧ 8*x+5*N-4 ≤ s := by
  unfold JointRows
  push_cast
  constructor
  · rintro ⟨hx,hN,hu,hf,_,hl⟩
    exact ⟨hx, ⟨hN,hu⟩,hf,by linarith⟩
  · rintro ⟨hx,⟨hN,hu⟩,hf,hl⟩
    refine ⟨hx,hN,hu,hf,?_,by linarith⟩
    intro t ht ht'
    rw [show t = 1 by omega, chord, Int.cast_one]
    linarith

/-! ## One-dimensional hull, allowing signed bounds -/

def SquareGrid (L U : ℤ) : Set (ℝ × ℝ) :=
  {p | ∃ m : ℤ, L ≤ m ∧ m ≤ U ∧ p.1 = m ∧ (m:ℝ)^2 ≤ p.2}

theorem square_hull (L U : ℤ) (u s : ℝ) :
    (u,s) ∈ convexHull ℝ (SquareGrid L U) ↔ L ≤ u ∧ u ≤ U ∧ Rows L U u s := by
  constructor
  · intro h
    refine convexHull_min (t := {p : ℝ × ℝ | L ≤ p.1 ∧ p.1 ≤ U ∧ Rows L U p.1 p.2})
      ?_ ?_ h
    · rintro ⟨x,y⟩ ⟨m,hl,hu,he,hs⟩
      change x = _ at he
      subst x
      exact ⟨by dsimp; exact_mod_cast hl, by dsimp; exact_mod_cast hu, (rows_iff hl hu _).mpr hs⟩
    rintro ⟨x,y⟩ ⟨hl,hu,he,hs⟩ ⟨v,w⟩ ⟨hl',hu',he',hs'⟩ a b ha hb hab
    simp only [Set.mem_ofPred_eq, Prod.smul_fst, Prod.smul_snd, Prod.fst_add, Prod.snd_add,
      smul_eq_mul, Rows] at *
    have mix {p q r t : ℝ} (h : p ≤ r) (g : q ≤ t) : a*p+b*q ≤ a*r+b*t :=
      add_le_add (mul_le_mul_of_nonneg_left h ha) (mul_le_mul_of_nonneg_left g hb)
    have shift (c : ℝ) : a*c+b*c = c := by rw [← add_mul, hab, one_mul]
    refine ⟨by linarith only [mix hl hl',shift L], by linarith only [mix hu hu',shift U],
      fun h => by linarith only [mix (he h) (he' h), shift ((L:ℝ)^2)], ?_⟩
    intro t ht ht'
    have := mix (hs t ht ht') (hs' t ht ht')
    unfold chord at this ⊢
    linarith only [this, shift (t*(t+1))]
  rintro ⟨hl,hu,hs⟩
  by_cases ht : u = U
  · subst u
    have lu : L ≤ U := by exact_mod_cast hl
    exact subset_convexHull ℝ _ ⟨U,lu,le_rfl,rfl,(rows_iff lu le_rfl s).mp hs⟩
  let j := ⌊u⌋
  have hj : L ≤ j := Int.le_floor.mpr hl
  have hu' : j < U := Int.floor_lt.mpr (lt_of_le_of_ne hu ht)
  have a : 0 ≤ (j:ℝ)+1-u := sub_nonneg.mpr (Int.lt_floor_add_one _).le
  have b : 0 ≤ u-(j:ℝ) := sub_nonneg.mpr (Int.floor_le _)
  have δ := sub_nonneg.mpr (hs.2 j hj hu')
  have h0 : ((j:ℝ),(j:ℝ)^2 + (s-chord j u)) ∈ SquareGrid L U :=
    ⟨j,hj,hu'.le,rfl,le_add_of_nonneg_right δ⟩
  have h1 : (((j+1:ℤ):ℝ),((j+1:ℤ):ℝ)^2 + (s-chord j u)) ∈ SquareGrid L U :=
    ⟨j+1,by omega,by omega,rfl,le_add_of_nonneg_right δ⟩
  convert convex_convexHull ℝ _ (subset_convexHull ℝ _ h0) (subset_convexHull ℝ _ h1)
    a b (by ring) using 1
  simp only [Prod.ext_iff, Prod.smul_fst, Prod.smul_snd, Prod.fst_add, Prod.snd_add,
    smul_eq_mul, chord, Int.cast_add, Int.cast_one]
  constructor <;> ring

/-- Inside each grid interval the indicated chord gives the entire envelope. -/
theorem active_chord {L U j : ℤ} {u : ℝ} (hl : L ≤ j) (hu : j < U)
    (h : u ∈ Set.Icc (j:ℝ) (j+1)) (s : ℝ) :
    Rows L U u s ↔ chord j u ≤ s := by
  refine ⟨fun hs => hs.2 j hl hu, ?_⟩
  intro hs
  have a : 0 ≤ (j:ℝ)+1-u := sub_nonneg.mpr h.2
  have b : 0 ≤ u-(j:ℝ) := sub_nonneg.mpr h.1
  refine ⟨by omega, ?_⟩
  intro t _ _
  have h0 := mul_le_mul_of_nonneg_left (chord_le t j) a
  have h1 := mul_le_mul_of_nonneg_left (chord_le t (j+1)) b
  unfold chord at h0 h1 hs ⊢
  push_cast at h1
  linarith only [h0,h1,hs]

/-! ## Recognition in complete two-generation pedigrees -/

section Recognition

open Sum
variable {F C : Type*} [DecidableEq F] [DecidableEq C]

/-- Four times the relationship matrix, in units where all entries are integral.
The left summand indexes founders. The right summand indexes children. -/
def relation (P : C → Finset F) : F ⊕ C → F ⊕ C → ℕ
  | inl f, inl g => if f = g then 4 else 0
  | inl f, inr c | inr c, inl f => if f ∈ P c then 2 else 0
  | inr c, inr d => if c = d then 4 else (P c ∩ P d).card

def coefficient (P : C → Finset F) (f : F) : F ⊕ C → ℕ
  | inl g => if f = g then 2 else 0
  | inr c => if f ∈ P c then 1 else 0

/-- The recognition rule is followed by the entrywise Gram check, including zeros. -/
theorem recognition_gram [Fintype F] (P : C → Finset F) (hp : ∀ c, (P c).card = 2)
    (i j : F ⊕ C) :
    relation P i j = (∑ f, coefficient P f i * coefficient P f j) +
      (if i = j ∧ i.isRight then 2 else 0) := by
  rcases i with f | c <;> rcases j with g | d
  · by_cases h : f = g <;> simp [relation, coefficient, ite_mul, h]
    exact Ne.symm h
  · simp [relation, coefficient]
  · simp [relation, coefficient, mul_ite]
  · have h : (∑ f, coefficient P f (inr c) * coefficient P f (inr d)) = (P c ∩ P d).card := by
      calc
        _ = ∑ f : F, if f ∈ P c ∩ P d then 1 else 0 := by
          apply sum_congr rfl
          intro f _
          by_cases a : f ∈ P c <;> by_cases b : f ∈ P d <;> simp [coefficient,a,b]
        _ = _ := by simp; congr 1; ext; simp
    rw [h]
    by_cases e : c = d <;> simp [relation,e,hp]

def Proposes (P : C → Finset F) (i p q : F ⊕ C) : Prop :=
  relation P i p = 2 ∧ relation P i q = 2 ∧ relation P p q = 0 ∧
    ∀ j, j ≠ i → 2 * relation P i j = relation P p j + relation P q j

private theorem siblings {P : C → Finset F} (hp : ∀ c, (P c).card = 2) {c d : C}
    (h : relation P (inr c) (inr d) = 2) : P c = P d := by
  simp [relation] at h
  split at h
  · contradiction
  have h₁ : P c ∩ P d = P c := eq_of_subset_of_card_le inter_subset_left (by rw [hp, h])
  have h₂ : P c ∩ P d = P d := eq_of_subset_of_card_le inter_subset_right (by rw [hp, h])
  exact h₁.symm.trans h₂

private theorem related {P : C → Finset F} {c d : C} {f : F}
    (hc : f ∈ P c) (hd : f ∈ P d) : relation P (inr c) (inr d) ≠ 0 := by
  have h : (P c ∩ P d).Nonempty := ⟨f,mem_inter.mpr ⟨hc,hd⟩⟩
  simp only [relation]
  split
  · decide
  exact h.card_pos.ne'

/-- In a complete pedigree every proposed pair is the actual pair of a child,
and both orders of that pair are proposed. This includes fixed individuals. -/
theorem proposer (P : C → Finset F) (hp : ∀ c, (P c).card = 2) (i p q : F ⊕ C) :
    Proposes P i p q ↔
      ∃ (c : C) (f g : F), i = inr c ∧ p = inl f ∧ q = inl g ∧ f ≠ g ∧ P c = {f,g} := by
  constructor
  · rintro ⟨hi,hj,hpq,_⟩
    rcases i with a | c
    · rcases p with f | b
      · simp [relation] at hi
        split at hi <;> contradiction
      rcases q with g | d
      · simp [relation] at hj
        split at hj <;> contradiction
      simp [relation] at hi hj
      exact False.elim (related hi hj hpq)
    rcases p with f | b <;> rcases q with g | d
    · simp [relation] at hi hj hpq
      refine ⟨c,f,g,rfl,rfl,rfl,hpq,Eq.symm (eq_of_subset_of_card_le ?_ ?_)⟩
      · intro x hx
        simp at hx
        rcases hx with rfl | rfl <;> assumption
      · simp [hp,hpq]
    · have e := siblings hp hj
      simp [relation,e] at hi hpq
      contradiction
    · have e := siblings hp hi
      simp [relation,e] at hj hpq
      contradiction
    · have e := (siblings hp hi).symm.trans (siblings hp hj)
      simp [relation,e,hp] at hpq
      split at hpq <;> contradiction
  · rintro ⟨c,f,g,rfl,rfl,rfl,hfg,hc⟩
    refine ⟨by simp [relation,hc], by simp [relation,hc], by simp [relation,hfg], ?_⟩
    rintro (k | d) h
    · by_cases a : f = k
      · subst k
        simp [relation,hc,hfg.symm]
      by_cases b : g = k
      · subst k
        simp [relation,hc,hfg]
      simp [relation,hc,a,b,Ne.symm a,Ne.symm b]
    · have hcd : c ≠ d := fun he => h (congrArg inr he.symm)
      by_cases hf : f ∈ P d <;> by_cases hg : g ∈ P d <;>
        simp [relation,hcd,hc,Finset.insert_inter_of_mem, Finset.insert_inter_of_notMem,
          Finset.singleton_inter_of_mem, Finset.singleton_inter_of_notMem,hf,hg,hfg]

end Recognition

theorem joint_exact {n m : ℤ} {x : ℝ} (hx : x = 0 ∨ x = 1)
    (hm : 0 ≤ m) (hu : m ≤ n) (s : ℝ) :
    JointRows n x m s ↔ (2*x+m)^2 ≤ s := by
  constructor
  · rintro ⟨_,_,_,hf,hc,hl⟩
    rcases hx with rfl | rfl
    · by_cases h : m = 0
      · subst m
        simpa using hf
      have h := hc m (by omega) hu
      unfold chord at h
      linarith
    · by_cases h : m = n
      · subst m
        linarith
      have h := hc (m+1) (by omega) (by omega)
      unfold chord at h
      push_cast at h
      linarith
  · intro h
    exact grid_valid ⟨hx,⟨m,hm,hu,rfl⟩,h⟩

/-- The radius for a single affine facet. A common bound on all radii
pays for their maximum as well, including for nonintegral child counts. -/
theorem facet_error {x r N M e d a b c s δ : ℝ} (hx : |x-r| ≤ e) (hn : |N-M| ≤ d)
    (h : a*r + b*M + c ≤ s) (hd : |a| *e + |b| *d ≤ δ) :
    a*x + b*N + c ≤ s+δ := by
  have ha := mul_le_mul_of_nonneg_left hx (abs_nonneg a)
  have hb := mul_le_mul_of_nonneg_left hn (abs_nonneg b)
  rw [← abs_mul] at ha hb
  linarith [(abs_le.mp ha).2,(abs_le.mp hb).2]

private theorem product_error {x y r t e d : ℝ} (hx : |x-r| ≤ e) (hy : |y-t| ≤ d) :
    |r*t - x*y| ≤ e*|t| + d*|r| + e*d := by
  have he := (abs_nonneg _).trans hx
  rw [show r*t - x*y = -((x-r)*t + (y-t)*r + (x-r)*(y-t)) by ring, abs_neg]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans ?_) ?_)
  · rw [abs_mul,abs_mul]
    exact add_le_add (mul_le_mul_of_nonneg_right hx (abs_nonneg _))
      (mul_le_mul_of_nonneg_right hy (abs_nonneg _))
  · rw [abs_mul]
    exact mul_le_mul hx hy (abs_nonneg _) he

/-- Symmetry combines the two first-order terms. Coordinates fixed to zero
may still have nonzero evaluation error radii. -/
theorem quadratic_error (A : Matrix ι ι ℝ) (hs : ∀ i j, A i j = A j i)
    {x r e : ι → ℝ} (hx : ∀ i, |x i-r i| ≤ e i) :
    quad A r - quad A x ≤
      2 * (∑ i, ∑ j, |A i j| *e i*|r j|) + ∑ i, ∑ j, |A i j| *e i*e j := by
  have hsum : (∑ i, ∑ j, |A i j| *e i*|r j|) = ∑ i, ∑ j, |A i j| *e j*|r i| := by
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [hs j i]
  rw [two_mul]
  conv_rhs => lhs; rhs; rw [hsum]
  simp only [quad,mulVec,dotProduct,mul_sum,← sum_sub_distrib,← sum_add_distrib]
  apply sum_le_sum
  intro i _
  apply sum_le_sum
  intro j _
  have h := mul_le_mul_of_nonneg_left (product_error (hx i) (hx j)) (abs_nonneg (A i j))
  rw [← abs_mul] at h
  linarith only [(abs_le.mp h).2]

/-- The unit-column epigraph can be eliminated even when a near-binary
coordinate is slightly negative. -/
theorem fold_unit {D y w : ℝ} (hw : weightedChord D 1 0 y ≤ w) : D*y ≤ w := by
  simpa [weightedChord,chord] using hw

/-- The rounded copy of every accepted point has the backend's lower
bound. P collects copied affine rows. The coefficients c are indexed on
the selectable coordinates only. -/
theorem returned_bound [DecidableEq κ] (S : Matrix ι ι ℝ) (T F : Matrix κ ι ℝ)
    (N : Matrix κ κ ℝ) (D d M : κ → ℝ) (J : κ → Finset ℤ)
    (recurrence : Nᵀ * T = F) (hT : ∀ k i, 0 ≤ T k i)
    (hint : ∀ k i, ∃ m : ℤ, d k * T k i = m) (hd : ∀ k, 0 < d k)
    (hD : ∀ k, 0 ≤ D k) (hM : ∀ k, 0 ≤ M k)
    (slopes : ∀ k, ∀ j ∈ J k, D k/(d k)^2*(2*j+1)*d k ∈ Set.Icc (0:ℝ) (M k))
    {θ Γ L c₀ : ℝ} (P : (ι → ℝ) → Prop) (c : ι → ℝ)
    (backend : ∀ (x : ι → ℝ) (y w : κ → ℝ), Binary x → P x →
      Nᵀ *ᵥ y = F *ᵥ x →
      (∀ k, y k ∈ Set.Icc 0 (∑ i, T k i) ∧
        w k ∈ Set.Icc 0 (D k*(∑ i, T k i)^2) ∧
        ∀ j ∈ J k, weightedChord (D k) (d k) j (y k) ≤ w k) →
      (∑ k, w k) ≤ θ+Γ+allowance (Tᵀ * diagonal D * T-S) →
      L ≤ c ⬝ᵥ x + c₀)
    {r : ι → ℝ} (hr : Binary r) (hp : P r) (accepted : quad S r ≤ θ+Γ) :
    L ≤ c ⬝ᵥ r + c₀ := by
  have h := extension S T F N D d M J recurrence hT hint hd hD hM slopes
    (x := r) (e := 0) hr (by simp) accepted
  dsimp only at h
  obtain ⟨h₁,h₂,h₃⟩ := h
  apply backend r (T *ᵥ r) (fun k => charge (D k) (d k) ((T *ᵥ r) k) (J k)) hr hp h₁
  · simpa using h₂
  · simpa using h₃

/-- Convert the integral Gram expansion into the real step-two lattice
used in the tolerance test. -/
theorem real_parity (E : Matrix κ ι ℤ) (x : ι → ℤ) (c : ℤ)
    (h : ∀ i, (2:ℤ) ∣ ∑ k, E k i) {q : ℝ}
    (heq : 4*q = (∑ k, (((E *ᵥ x) k : ℤ) : ℝ)^2) + 2*c) :
    ∃ m : ℤ, 4*q = 2*m := by
  obtain ⟨m,hm⟩ := parity E x c h
  exact ⟨m, heq.trans (by exact_mod_cast hm)⟩

/-- A family of affine epigraph rows. One-facet families include the
standalone linear contributions of children and childless founders. -/
def Lifted {ν : κ → Type*} (a : ∀ k, ν k → ι → ℝ) (c : ∀ k, ν k → ℝ)
    (x : ι → ℝ) (B : ℝ) : Prop :=
  ∃ s : κ → ℝ, (∀ k j, a k j ⬝ᵥ x + c k j ≤ s k) ∧ ∑ k, s k ≤ B

/-- Compose the quadratic rounding error, the lattice gap and all the
facet errors. Exactness of each family's epigraph on the grid is the
interface supplied by `joint_exact` or `rows_iff`. -/
theorem lifted_tolerance {ν : κ → Type*} (a : ∀ k, ν k → ι → ℝ) (c : ∀ k, ν k → ℝ)
    (A : Matrix ι ι ℝ) (hs : ∀ i j, A i j = A j i) (h : κ → (ι → ℝ) → ℝ)
    (tight : ∀ r, Binary r → ∀ k s, (∀ j, a k j ⬝ᵥ r+c k j ≤ s) ↔ h k r ≤ s)
    (identity : ∀ r, Binary r → (∑ k, h k r) = 4*quad A r)
    (lattice : ∀ r, Binary r → ∃ m : ℤ, 4*quad A r = 2*m)
    {x r e : ι → ℝ} (hr : Binary r) (hx : ∀ i, |x i-r i| ≤ e i)
    {b τ β : ℝ} (accepted : quad A x ≤ b + τ + β)
    (margin : 4*(2 * (∑ i, ∑ j, |A i j| * e i * |r j|) +
      (∑ i, ∑ j, |A i j| * e i * e j) + τ + β) < budget b+2-4*b)
    (δ : κ → ℝ) (hδ : ∀ k j, (∑ i, |a k j i| * e i) ≤ δ k)
    (gap : (∑ k, δ k) ∈ Set.Ico (0:ℝ) 2) :
    quad A r ≤ b ∧ Lifted a c x (budget b + ∑ k, δ k) ∧
      ∀ z, Binary z → (Lifted a c z (budget b + ∑ k, δ k) ↔ quad A z ≤ b) := by
  have err := quadratic_error A hs hx
  have pay : (∑ k, (h k r + δ k)) ≤ 4*quad A r + ∑ k, δ k := by
    rw [sum_add_distrib, identity r hr]
  obtain ⟨hq,hbudget,exact'⟩ := tolerance (lattice r hr) (by linarith only [err, accepted])
    margin pay gap.1 gap.2
  refine ⟨hq, ⟨fun k => h k r + δ k, ?_, hbudget⟩, ?_⟩
  · intro k j
    have bound := (tight r hr k _).mpr le_rfl j
    have hd : a k j ⬝ᵥ x - a k j ⬝ᵥ r ≤ δ k := by
      rw [← dotProduct_sub]
      unfold dotProduct
      refine (sum_le_sum ?_).trans (hδ k j)
      intro i _
      have hi := mul_le_mul_of_nonneg_left (hx i) (abs_nonneg (a k j i))
      rw [← abs_mul] at hi
      exact (abs_le.mp hi).2
    linarith only [bound,hd]
  · intro z hz
    rw [← exact' _ (lattice z hz), ← identity z hz]
    constructor
    · rintro ⟨s,hrow,hsum⟩
      exact (sum_le_sum fun k _ => (tight z hz k _).mp (hrow k)).trans hsum
    · intro hsum
      exact ⟨fun k => h k z, fun k => (tight z hz k _).mpr le_rfl, hsum⟩

end
end Minlp.Pedigree
