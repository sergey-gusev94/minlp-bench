module

public import Minlp.ChordalShorElimination
public import Mathlib.Analysis.Convex.Cone.Extension

@[expose] public section

/-!
# Chordal completion in the trace pairing

The sparse split proves that a locally PSD matrix prices every sparse
PSD matrix nonnegatively. Adding a diagonal makes an arbitrary Hermitian
matrix PSD. The Riesz extension theorem then extends this price to a
positive linear functional on all matrices, giving a dense completion.
-/

noncomputable section
namespace Minlp.ChordalShor

open Matrix Finset
open scoped ComplexOrder Classical

variable {ι κ : Type*}

private def cone (ι : Type*) : PointedCone ℝ (Mat ι) where
  carrier := {A | (A + Aᴴ).PosSemidef}
  zero_mem' := by simp [PosSemidef.zero]
  add_mem' := by
    intro A B ha hb
    change (A + Aᴴ).PosSemidef at ha
    change (B + Bᴴ).PosSemidef at hb
    change (A + B + (A + B)ᴴ).PosSemidef
    rw [conjTranspose_add, add_add_add_comm]
    exact ha.add hb
  smul_mem' := by
    intro r A ha
    change (A + Aᴴ).PosSemidef at ha
    change ((r : ℝ) • A + ((r : ℝ) • A)ᴴ).PosSemidef
    rw [conjTranspose_smul, star_trivial, ← smul_add]
    exact ha.smul r.property

private def pattern (C : κ → Set ι) : Submodule ℝ (Mat ι) where
  carrier := {A | Sparse C A}
  zero_mem' := by simp [Sparse]
  add_mem' := by
    intro A B ha hb i j h
    by_cases hx : A i j = 0
    · exact hb i j (by simpa [hx] using h)
    · exact ha i j hx
  smul_mem' := by
    intro r A ha i j h
    exact ha i j fun he => h (by simp [he])

private def representing (g : Mat ι →ₗ[ℝ] ℝ) : Mat ι :=
  Matrix.of fun i j => ⟨g (single j i 1), -g (single j i Complex.I)⟩

private theorem representing_hermitian {g : Mat ι →ₗ[ℝ] ℝ}
    (hp : ∀ A ∈ cone ι, 0 ≤ g A) : (representing g).IsHermitian := by
  have h (A : Mat ι) : g A ≤ g Aᴴ := by
    rw [← sub_nonneg, ← map_sub]
    apply hp
    change (Aᴴ - A + (Aᴴ - A)ᴴ).PosSemidef
    rw [conjTranspose_sub, conjTranspose_conjTranspose, sub_add_sub_cancel, sub_self]
    exact PosSemidef.zero
  have hstar (A : Mat ι) : g Aᴴ = g A := by
    exact le_antisymm (by simpa using h Aᴴ) (h A)
  apply IsHermitian.ext
  intro i j
  have hr := hstar (single i j 1)
  have hi := hstar (single i j Complex.I)
  simp only [conjTranspose_single, star_one] at hr
  simp [conjTranspose_single, ← single_neg] at hi
  apply Complex.ext <;> simp [representing, hr, hi.symm]

variable [Fintype ι]

private def price (W : Mat ι) : Mat ι →ₗ[ℝ] ℝ where
  toFun A := pair A W
  map_add' A B := pair_add A B W
  map_smul' c A := by simp [pair, trace_smul]

private theorem representing_price (g : Mat ι →ₗ[ℝ] ℝ) (A : Mat ι) :
    pair A (representing g) = g A := by
  change price (representing g) A = g A
  rw [matrix_eq_sum_single A]
  simp only [map_sum]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  have hu (z : ℂ) : single i j z = z.re • single i j (1 : ℂ) + z.im • single i j Complex.I := by
    rw [smul_single, smul_single, ← single_add, Complex.real_smul, Complex.real_smul,
      mul_one, Complex.re_add_im]
  change pair (single i j (A i j)) _ = _
  rw [pair, trace_single_mul, hu, map_add, map_smul, map_smul]
  simp [representing, Complex.mul_re]

private theorem representing_psd {g : Mat ι →ₗ[ℝ] ℝ}
    (hp : ∀ A ∈ cone ι, 0 ≤ g A) : (representing g).PosSemidef := by
  have hh := representing_hermitian hp
  apply PosSemidef.of_dotProduct_mulVec_nonneg hh
  intro x
  apply Complex.nonneg_iff.mpr
  constructor
  · rw [← pair_rank_one, pair, trace_mul_comm]
    change 0 ≤ pair _ (representing g)
    rw [representing_price]
    apply hp
    have h := posSemidef_vecMulVec_self_star x
    change (vecMulVec x (star x) + (vecMulVec x (star x))ᴴ).PosSemidef
    rw [h.isHermitian.eq]
    exact h.add h
  · have h := congrArg Complex.im (hh.star_dotProduct_mulVec_comm x x)
    simp only [Complex.star_def, Complex.conj_im] at h
    linarith only [h]

variable {C : κ → Set ι} {rank : ι → ℕ}

/-- A diagonal is always available in the known pattern. -/
private theorem majorize (hc : Perfect C rank) (Y : Mat ι) :
    ∃ X : pattern C, (X : Mat ι) + Y ∈ cone ι := by
  let A := Y + Yᴴ
  have ha : A.IsHermitian := by
    unfold A IsHermitian
    rw [conjTranspose_add, conjTranspose_conjTranspose, add_comm]
  let D := diagR (rowMass A)
  have hd : D.PosSemidef := by
    apply PosSemidef.diagonal
    intro i
    exact Complex.nonneg_iff.mpr ⟨rowMass_nonneg A i, by simp⟩
  have hs : Sparse C D := by
    intro i j hij
    by_cases h : i = j
    · subst j
      obtain ⟨c, hi, _⟩ := hc i
      exact ⟨c, hi, hi⟩
    · simp [D, diagR, h] at hij
  refine ⟨⟨D, hs⟩, ?_⟩
  change (D + Y + (D + Y)ᴴ).PosSemidef
  rw [conjTranspose_add, hd.isHermitian.eq, show D + Y + (D + Yᴴ) = A + D + D by
    unfold A; abel]
  exact (residual_psd ha).add hd

variable [Fintype κ]

private theorem positive_price (hc : Perfect C rank) {W : Mat ι} (hw : LocalPSD C W)
    (hh : W.IsHermitian) (A : Mat ι) (hs : Sparse C A) (ha : A ∈ cone ι) :
    0 ≤ pair A W := by
  have hs' : Sparse C (A + Aᴴ) := by
    intro i j hij
    by_cases h : A i j = 0
    · have h' : A j i ≠ 0 := fun he => hij (by simp [h, he])
      obtain ⟨c, hj, hi⟩ := hs j i h'
      exact ⟨c, hi, hj⟩
    · exact hs i j h
  have hp := (sparse_split hc (A := A + Aᴴ) ha hs').lower hw
  have he : pair Aᴴ W = pair A W := by
    have h : Aᴴ * W = (W * A)ᴴ := by rw [conjTranspose_mul, hh.eq]
    rw [pair, pair, h, trace_conjTranspose, trace_mul_comm]
    simp
  simp only [Pi.zero_apply, zero_mul, sum_const_zero, pair_add, he] at hp
  linarith

/-- A Hermitian matrix has a PSD completion agreeing on every clique
exactly when all its clique restrictions are PSD. In particular, the
completion preserves the trace of every row supported on the pattern. -/
theorem completion (hc : Perfect C rank) {W : Mat ι} (hh : W.IsHermitian) :
    LocalPSD C W ↔ ∃ V : Mat ι, V.PosSemidef ∧
      (∀ i j, Covered C i j → V i j = W i j) ∧
      ∀ A : Mat ι, Sparse C A → pair A V = pair A W := by
  constructor
  · intro hw
    obtain ⟨g, he, hp⟩ := riesz_extension (cone ι) ((price W).toPMap (pattern C))
      (fun X hX => positive_price hc hw hh X X.property hX) (majorize hc)
    have agree (A : Mat ι) (ha : Sparse C A) : pair A (representing g) = pair A W := by
      rw [representing_price]
      exact he ⟨A, ha⟩
    refine ⟨representing g, representing_psd hp, ?_, agree⟩
    intro i j hij
    have h (z : ℂ) : (z * representing g i j).re = (z * W i j).re := by
      have hs : Sparse C (single j i z) := by
        intro a b hab
        obtain ⟨c, hi, hj⟩ := hij
        by_cases h : j = a ∧ i = b
        · obtain ⟨rfl, rfl⟩ := h
          exact ⟨c, hj, hi⟩
        · simp [h] at hab
      simpa only [pair, trace_single_mul, smul_eq_mul] using agree _ hs
    exact Complex.ext (by simpa using h 1) (by simpa using h Complex.I)
  · rintro ⟨V, hv, he, _⟩ c
    exact ⟨V, hv, fun i hi j hj => he i j ⟨c, hi, hj⟩⟩

end Minlp.ChordalShor
