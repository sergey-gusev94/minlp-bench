module

public import Minlp.ChordalShor

@[expose] public section

/-!
# Sparse positive semidefinite splitting

At each step of a perfect elimination order, a rank-one positive
semidefinite part fits in one clique. The proof uses congruences and
works for singular matrices, including a zero diagonal pivot.
-/

noncomputable section
namespace Minlp.ChordalShor

open Matrix Finset
open scoped ComplexOrder Classical

variable {ι κ : Type*}

def Covered (C : κ → Set ι) (i j : ι) : Prop :=
  ∃ c, i ∈ C c ∧ j ∈ C c

def Sparse (C : κ → Set ι) (A : Mat ι) : Prop := ∀ i j, A i j ≠ 0 → Covered C i j

/-- All later neighbours, together with the vertex being eliminated,
belong to one clique. The rank can skip values. -/
def Perfect (C : κ → Set ι) (rank : ι → ℕ) : Prop :=
  ∀ k, ∃ c, k ∈ C c ∧ ∀ i, rank k ≤ rank i → Covered C i k → i ∈ C c

variable [Fintype ι]

private def step (A : Mat ι) (k : ι) : Mat ι :=
  Matrix.of fun i j => if i = k then (A k k)⁻¹ * A k j else 0

private theorem entry (A : Mat ι) (k i j : ι) :
    (A * step A k) i j = A i k * ((A k k)⁻¹ * A k j) := by
  simp [Matrix.mul_apply, step, mul_ite]

private theorem eliminate_row {A : Mat ι} (ha : A.PosSemidef) (k j : ι) :
    (A * step A k) k j = A k j := by
  rw [entry]
  by_cases h : A k k = 0
  · have hc : A *ᵥ Pi.single k 1 = 0 := by
      apply ha.dotProduct_mulVec_zero_iff.mp
      rw [mulVec_single_one]
      simp [dotProduct, Pi.single_apply, ite_mul, h]
    rw [mulVec_single_one] at hc
    have hj : A j k = 0 := congrFun hc j
    rw [← ha.isHermitian.apply k j, hj, h]
    simp
  · rw [← mul_assoc, mul_inv_cancel₀ h, one_mul]

/-- Pulling back along the pivot projection or its complement gives two
PSD parts. This avoids a nonsingularity assumption on the whole matrix. -/
private theorem peel {A : Mat ι} (ha : A.PosSemidef) (k : ι) :
    (A * step A k).PosSemidef ∧ (A - A * step A k).PosSemidef := by
  have he : (step A k)ᴴ * A = A * step A k := by
    have h : (step A k)ᴴ * A = (A * step A k)ᴴ := by
      rw [conjTranspose_mul, ha.isHermitian.eq]
    ext i j
    rw [h, conjTranspose_apply, entry, entry]
    simp only [star_mul, star_inv₀, ha.isHermitian.apply]
    ring
  have hp : (A * step A k) * step A k = A * step A k := by
    ext i j
    rw [Matrix.mul_apply]
    simp only [step, Matrix.of_apply, mul_ite, mul_zero, sum_ite_eq', mem_univ, ite_true]
    change (A * step A k) i k * _ = (A * step A k) i j
    rw [entry, entry]
    by_cases hz : A k k = 0 <;> simp [hz]
  have hc := ha.conjTranspose_mul_mul_same (step A k)
  rw [he, hp] at hc
  refine ⟨hc, ?_⟩
  have hd := ha.conjTranspose_mul_mul_same (1 - step A k)
  rw [conjTranspose_sub, conjTranspose_one, sub_mul, one_mul, he, mul_sub, mul_one,
    sub_mul, hp, sub_self, sub_zero] at hd
  exact hd

variable [Fintype κ] {C : κ → Set ι} {rank : ι → ℕ}

private theorem eliminate (hc : Perfect C rank) (s : Finset ι) {A : Mat ι}
    (ha : A.PosSemidef) (hs : Supported (s : Set ι) A) (hp : Sparse C A) :
    ∃ B : κ → Mat ι, (∀ c, (B c).PosSemidef ∧ Supported (C c) (B c)) ∧ A = ∑ c, B c := by
  induction s using Finset.strongInductionOn generalizing A with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with rfl|hne
    · refine ⟨fun _ => 0, fun _ => ⟨PosSemidef.zero, by simp [Supported]⟩, ?_⟩
      rw [sum_const_zero]
      ext i j
      by_contra h
      exact (notMem_empty i) (hs i j h).1
    obtain ⟨k, hk, hmin⟩ := s.exists_min_image rank hne
    obtain ⟨c, _, hneigh⟩ := hc k
    let Q := A * step A k
    have hq : Q.PosSemidef ∧ (A - Q).PosSemidef := peel ha k
    have hmem (i : ι) (hi : A i k ≠ 0) : i ∈ s ∧ i ∈ C c :=
      ⟨(hs i k hi).1, hneigh i (hmin i (hs i k hi).1) (hp i k hi)⟩
    have supp : Supported ((s : Set ι) ∩ C c) Q := by
      intro i j hij
      have hi : A i k ≠ 0 := fun h => hij (by simp [Q, entry, h])
      have hj : A j k ≠ 0 := fun h => hij (by
        have h' : A k j = 0 := by rw [← ha.isHermitian.apply k j, h, star_zero]
        simp [Q, entry, h'])
      exact ⟨hmem i hi, hmem j hj⟩
    have small : Supported (↑(s.erase k)) (A - Q) := by
      have hrow (j : ι) : (A - Q) k j = 0 := sub_eq_zero.mpr (eliminate_row ha k j).symm
      intro i j hij
      have hi : i ≠ k := fun h => hij (h.symm ▸ hrow j)
      have hj : j ≠ k := by
        rintro rfl
        exact hij (by rw [← hq.2.isHermitian.apply, hrow, star_zero])
      have h : i ∈ s ∧ j ∈ s := by
        by_cases h' : A i j = 0
        · have hq' := supp i j (by simpa [h'] using hij)
          exact ⟨hq'.1.1, hq'.2.1⟩
        · exact hs i j h'
      exact ⟨mem_erase.mpr ⟨hi, h.1⟩, mem_erase.mpr ⟨hj, h.2⟩⟩
    have sparse : Sparse C (A - Q) := by
      intro i j hij
      by_cases h : A i j = 0
      · have h' := supp i j (by simpa [h] using hij)
        exact ⟨c, h'.1.2, h'.2.2⟩
      · exact hp i j h
    obtain ⟨B, hb, he⟩ := ih _ (erase_ssubset hk) hq.2 small sparse
    refine ⟨fun b => B b + if b = c then Q else 0, ?_, ?_⟩
    · intro b
      dsimp only
      split
      · subst b
        exact ⟨(hb c).1.add hq.1, (hb c).2.add
          (fun i j h => ⟨(supp i j h).1.2, (supp i j h).2.2⟩)⟩
      · rw [add_zero]
        exact hb b
    · rw [sum_add_distrib, ← he]
      simp

/-- The sparse PSD matrix has a zero-shift clique split, even if singular. -/
theorem sparse_split (hc : Perfect C rank) {A : Mat ι} (ha : A.PosSemidef)
    (hp : Sparse C A) : Split C A 0 := by
  obtain ⟨B, hb, he⟩ := eliminate hc univ ha (by simp [Supported]) hp
  refine ⟨B, hb, ?_⟩
  simpa [diagR] using he

end Minlp.ChordalShor
