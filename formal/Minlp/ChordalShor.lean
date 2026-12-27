module

public import Mathlib.Analysis.InnerProductSpace.Positive
public import Mathlib.Analysis.Matrix.PosDef
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Exact repair of a chordal Shor certificate

See `report/topics/chordal-shor/method.tex`. Each clique matrix is embedded
in the full bus index set with zeros outside its clique. A split stores
the positive parts S_c − D_c and the total diagonal correction. Every
entry of the residual, including each bus shift, has a single home.
-/

noncomputable section

namespace Minlp.ChordalShor

open Matrix Finset
open scoped ComplexOrder Classical

variable {ι κ : Type*}

abbrev Mat (ι : Type*) := Matrix ι ι ℂ

def diagR (d : ι → ℝ) : Mat ι := diagonal fun i => (d i : ℂ)

theorem diagR_hermitian (d : ι → ℝ) : (diagR d).IsHermitian :=
  isHermitian_diagonal_of_self_adjoint _ (by ext i; simp)

theorem diagR_add (d g : ι → ℝ) : diagR (d + g) = diagR d + diagR g := by
  ext i j
  by_cases h : i = j <;> simp [diagR, h]

def mass (z : ℂ) : ℝ := |z.re| + |z.im|

lemma mass_nonneg (z : ℂ) : 0 ≤ mass z := add_nonneg (abs_nonneg _) (abs_nonneg _)

@[simp] lemma mass_zero : mass 0 = 0 := by simp [mass]

private lemma edge (z x y : ℂ) :
    -(mass z * (‖x‖^2 + ‖y‖^2) / 2) ≤ (star x * (z * y)).re := by
  have h := (Complex.abs_re_le_norm (star x * (z * y)))
  rw [norm_mul, norm_star, norm_mul] at h
  have h' : ‖z‖ ≤ mass z := Complex.norm_le_abs_re_add_abs_im z
  have hxy := mul_le_mul_of_nonneg_left h' (mul_nonneg (norm_nonneg x) (norm_nonneg y))
  linarith only [(abs_le.mp h).1, hxy, mul_nonneg (mass_nonneg z) (sq_nonneg (‖x‖ - ‖y‖))]

variable [Fintype ι]

def rowMass (A : Mat ι) (i : ι) : ℝ := ∑ j, mass (A i j)

theorem rowMass_nonneg (A : Mat ι) (i : ι) : 0 ≤ rowMass A i :=
  sum_nonneg fun _ _ => mass_nonneg _

def pair (A W : Mat ι) := (A * W).trace.re

theorem pair_add (A B W : Mat ι) : pair (A + B) W = pair A W + pair B W := by
  simp [pair, add_mul]

theorem pair_diag (d : ι → ℝ) (W : Mat ι) :
    pair (diagR d) W = ∑ i, d i * (W i i).re := by
  simp [pair, trace, diagR, diagonal_mul, Complex.re_sum]

theorem pair_rank_one (A : Mat ι) (x : ι → ℂ) :
    pair A (vecMulVec x (star x)) = (star x ⬝ᵥ (A *ᵥ x)).re := by
  rw [pair, mul_vecMulVec, trace_vecMulVec, dotProduct_comm]

omit [Fintype ι] in
@[simp] theorem rank_one_diag (x : ι → ℂ) (i : ι) :
    ((vecMulVec x (star x)) i i).re = ‖x i‖ ^ 2 := by
  simp only [vecMulVec_apply, Pi.star_apply, Complex.star_def, Complex.mul_conj,
    Complex.ofReal_re, Complex.normSq_eq_norm_sq]

theorem pair_nonneg {A W : Mat ι} (ha : A.PosSemidef) (hw : W.PosSemidef) :
    0 ≤ pair A W := by
  obtain ⟨m, v, rfl⟩ := posSemidef_iff_eq_sum_vecMulVec.mp hw
  rw [pair, Matrix.mul_sum, trace_sum, Complex.re_sum]
  apply sum_nonneg
  intro i _
  change 0 ≤ pair A _
  rw [pair_rank_one]
  exact ha.re_dotProduct_nonneg _

/-- Hermitian symmetry lets the two halves of the edge estimate pay
exactly one row mass per bus. -/
theorem residual_bound {A : Mat ι} (ha : A.IsHermitian) (x : ι → ℂ) :
    -(∑ i, rowMass A i * ‖x i‖^2) ≤ (star x ⬝ᵥ (A *ᵥ x)).re := by
  have hs : ∀ i j, mass (A i j) = mass (A j i) := by
    intro i j
    rw [← ha.apply i j]
    simp [mass]
  have swap : (∑ i, ∑ j, mass (A i j) * ‖x j‖^2) =
      ∑ i, ∑ j, mass (A i j) * ‖x i‖^2 := by
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [hs j i]
  simp only [dotProduct, mulVec, Pi.star_apply, Finset.mul_sum, Complex.re_sum]
  calc
    _ = ∑ i, ∑ j, -(mass (A i j) * (‖x i‖^2 + ‖x j‖^2) / 2) := by
      simp only [rowMass, Finset.sum_mul, mul_add, sum_neg_distrib, ← sum_div,
        sum_add_distrib, swap]
      ring
    _ ≤ _ := sum_le_sum fun _ _ => sum_le_sum fun _ _ => edge _ _ _

/-- The rounded factor can be arbitrarily inaccurate. The exact residual
plus its diagonal row masses is positive semidefinite. -/
theorem residual_psd {A : Mat ι} (ha : A.IsHermitian) :
    (A + diagR (rowMass A)).PosSemidef := by
  have hm := ha.add (diagR_hermitian (rowMass A))
  apply PosSemidef.of_dotProduct_mulVec_nonneg hm
  intro x
  apply Complex.nonneg_iff.mpr
  constructor
  · rw [← pair_rank_one, pair_add, pair_rank_one, pair_diag]
    simp only [rank_one_diag]
    exact neg_le_iff_add_nonneg.mp (residual_bound ha x)
  · have h := congrArg Complex.im (hm.star_dotProduct_mulVec_comm x x)
    simp only [Complex.star_def, Complex.conj_im] at h
    linarith only [h]

/-- Entries outside the clique vanish after embedding. -/
def Supported (C : Set ι) (A : Mat ι) : Prop :=
  ∀ i j, A i j ≠ 0 → i ∈ C ∧ j ∈ C

omit [Fintype ι] in
theorem Supported.add {C : Set ι} {A B : Mat ι} (ha : Supported C A) (hb : Supported C B) :
    Supported C (A + B) := by
  intro i j hij
  by_cases h : A i j = 0
  · exact hb i j (by simpa [h] using hij)
  · exact ha i j h

theorem Supported.repaired {C : Set ι} {A : Mat ι} (ha : Supported C A) :
    Supported C (A + diagR (rowMass A)) := by
  apply ha.add
  intro i j hij
  by_cases hi : i ∈ C
  · by_cases h : i = j
    · exact ⟨hi, h ▸ hi⟩
    · simp [diagR, h] at hij
  · have hz : ∀ k, A i k = 0 := fun k => by
      by_contra h
      exact hi (ha i k h).1
    by_cases h : i = j
    · simp [diagR, ← h, rowMass, hz] at hij
    · simp [diagR, h] at hij

/-- Absorbing the square roots of retained pivots into factor columns
gives a positive semidefinite matrix with the same clique support. -/
theorem factors {J : Type*} [Fintype J] {C : Set ι} (u : J → ι → ℂ)
    (hu : ∀ a i, i ∉ C → u a i = 0) :
    (∑ a, vecMulVec (u a) (star (u a))).PosSemidef ∧
      Supported C (∑ a, vecMulVec (u a) (star (u a))) := by
  refine ⟨posSemidef_sum _ fun _ _ => posSemidef_vecMulVec_self_star _, ?_⟩
  intro i j hij
  rw [Matrix.sum_apply] at hij
  simp only [vecMulVec_apply, Pi.star_apply] at hij
  constructor
  · by_contra h
    exact hij (sum_eq_zero fun a _ => by simp [hu a i h])
  · by_contra h
    exact hij (sum_eq_zero fun a _ => by simp [hu a j h])

/-- A lifted point has a PSD matrix on each clique. The values elsewhere
in each local witness can be arbitrary, for example zero. -/
def LocalPSD (C : κ → Set ι) (W : Mat ι) : Prop :=
  ∀ c, ∃ V : Mat ι, V.PosSemidef ∧ ∀ i ∈ C c, ∀ j ∈ C c, V i j = W i j

omit [Fintype ι] in
theorem local_of_psd (C : κ → Set ι) {W : Mat ι} (hw : W.PosSemidef) :
    LocalPSD C W := fun _ => ⟨W, hw, by simp⟩

theorem local_pair {C : κ → Set ι} {W A : Mat ι} (hw : LocalPSD C W)
    {c : κ} (hs : Supported (C c) A) (ha : A.PosSemidef) :
    0 ≤ pair A W := by
  obtain ⟨V, hv, he⟩ := hw c
  have heq : pair A W = pair A V := by
    unfold pair
    congr 1
    apply sum_congr rfl
    intro i _
    simp only [diag_apply, Matrix.mul_apply]
    apply sum_congr rfl
    intro j _
    by_cases h : A i j = 0
    · simp [h]
    · rw [he j (hs i j h).2 i (hs i j h).1]
  rw [heq]
  exact pair_nonneg ha hv

variable [Fintype κ]

/-- A checker stores the embedded PSD parts and the diagonal paid over
the full norm intervals. -/
def Split (C : κ → Set ι) (H : Mat ι) (δ : ι → ℝ) : Prop :=
  ∃ A : κ → Mat ι, (∀ c, (A c).PosSemidef ∧ Supported (C c) (A c)) ∧
    H = (∑ c, A c) + diagR δ

omit [Fintype ι] in
theorem split_of_blocks {C : κ → Set ι} {H : Mat ι} (S : κ → Mat ι) (D : κ → ι → ℝ)
    (he : H = ∑ c, S c) (hp : ∀ c, (S c - diagR (D c)).PosSemidef)
    (hs : ∀ c, Supported (C c) (S c - diagR (D c))) :
    Split C H (fun i => ∑ c, D c i) := by
  refine ⟨fun c => S c - diagR (D c), fun c => ⟨hp c, hs c⟩, ?_⟩
  have hd : (∑ c, diagR (D c)) = diagR (fun i => ∑ c, D c i) := by
    ext i j
    by_cases h : i = j <;> simp [Matrix.sum_apply, diagR, h]
  rw [he, sum_sub_distrib, hd, sub_add_cancel]

theorem Split.lower {C : κ → Set ι} {H W : Mat ι} {δ : ι → ℝ}
    (hs : Split C H δ) (hw : LocalPSD C W) :
    ∑ i, δ i * (W i i).re ≤ pair H W := by
  obtain ⟨A, ha, rfl⟩ := hs
  rw [pair_add, pair_diag]
  apply le_add_of_nonneg_left
  rw [pair, Matrix.sum_mul, trace_sum, Complex.re_sum]
  exact sum_nonneg fun c _ => local_pair hw (ha c).2 (ha c).1

/-- Assign both orientations of an entry to the same home. A home for a
zero entry has no effect. -/
def piece (home : ι → ι → κ) (R : Mat ι) (c : κ) : Mat ι :=
  Matrix.of fun i j => if home i j = c then R i j else 0

omit [Fintype ι] [Fintype κ] in
theorem piece_hermitian {R : Mat ι} (hr : R.IsHermitian)
    {home : ι → ι → κ} (hs : ∀ i j, home j i = home i j) (c : κ) :
    (piece home R c).IsHermitian := by
  apply IsHermitian.ext
  intro i j
  by_cases h : home i j = c <;> simp [piece, hs i j, h, hr.apply]

/-- No overlap multiplicity occurs, regardless of the number of cliques
containing a bus pair. -/
theorem charge_once (home : ι → ι → κ) (R : Mat ι) (i : ι) :
    ∑ c, rowMass (piece home R c) i = rowMass R i := by
  unfold rowMass
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  rw [sum_eq_single (home i j)]
  · simp [piece]
  · intro c _ h
    simp [piece, Ne.symm h]
  · simp

/-- Repair a proposed factorization of H − diag(d − t). The equation
defining R is exact, and has no smallness hypothesis. The diagonal shift
can be assigned to the home of each diagonal entry. -/
theorem repair {C : κ → Set ι} {Z : κ → Mat ι} {H R : Mat ι}
    {d : ι → ℝ} {t : ℝ} {home : ι → ι → κ}
    (hz : ∀ c, (Z c).PosSemidef ∧ Supported (C c) (Z c))
    (hr : R.IsHermitian)
    (he : R = H - diagR (fun i => d i - t) - ∑ c, Z c)
    (hs : ∀ i j, home j i = home i j)
    (hc : ∀ i j, R i j ≠ 0 → i ∈ C (home i j) ∧ j ∈ C (home i j)) :
    Split C H (fun i => d i - t - rowMass R i) := by
  let R' := piece home R
  have supp (c : κ) : Supported (C c) (R' c) := by
    intro i j hij
    by_cases h : home i j = c
    · subst c
      exact hc i j (by simpa [R', piece] using hij)
    · simp [R', piece, h] at hij
  refine ⟨fun c => Z c + (R' c + diagR (rowMass (R' c))), fun c => ⟨?_, ?_⟩, ?_⟩
  · exact (hz c).1.add (residual_psd (piece_hermitian hr hs c))
  · exact (hz c).2.add (supp c).repaired
  have rsum : ∑ c, R' c = R := by
    ext i j
    simp [R', piece, Matrix.sum_apply]
  have dsum : ∑ c, diagR (rowMass (R' c)) = diagR (rowMass R) := by
    ext i j
    by_cases h : i = j
    · subst j
      simp only [Matrix.sum_apply, diagR, diagonal_apply_eq, ← Complex.ofReal_sum,
        R', charge_once]
    · simp [Matrix.sum_apply, diagR, h]
  have dsub : diagR (fun i => d i - t - rowMass R i) =
      diagR (fun i => d i - t) - diagR (rowMass R) := by
    ext i j
    by_cases h : i = j <;> simp [diagR, h]
  rw [sum_add_distrib, sum_add_distrib, rsum, dsum, dsub]
  have hrec := sub_eq_iff_eq_add.mp he.symm
  rw [sub_eq_iff_eq_add.mp hrec] -- reconstructed from the exact residual
  abel

end Minlp.ChordalShor
