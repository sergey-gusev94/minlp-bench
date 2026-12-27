module

public import Minlp.DNNBipartite
public import Minlp.DNNGraph
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Doubly nonnegative matrices of order at most four

The complete positivity step in `resource-rank-product-hulls/details.tex`.
At a column whose positive entries form a clique, subtract its largest
admissible nonnegative outer product. The diagonal ratio keeps the residual
positive semidefinite and some positive entry disappears. If there is no
such column, the support admits a bipartition.
-/

noncomputable section
namespace Minlp.DNN

open Matrix Finset
variable {I : Type*} [Fintype I] {A : Matrix I I ℝ}

private theorem pos_diag (hp : A.PosSemidef) (i j : I) (h : 0 < A i j) :
    0 < A i i := by
  classical
  refine hp.diag_nonneg.lt_of_ne fun he => ?_
  have hz : A *ᵥ Pi.single i 1 = 0 := hp.dotProduct_mulVec_zero_iff.mp (by
    rw [star_trivial,mulVec_single_one,single_dotProduct,one_mul,col_apply,← he])
  rw [mulVec_single_one] at hz
  have symm : A i j = A j i := by simpa using hp.isHermitian.apply j i
  exact h.ne' (symm.trans (congrFun hz j))

/-- The diagonal ratio bounds the amount of a column that can be removed.
Test the quadratic form at x shifted by a multiple of the ith unit vector. -/
private theorem subtract_psd (hp : A.PosSemidef) (i : I) {t : ℝ} (ht : 0 ≤ t)
    (hd : t * A i i ≤ 1) :
    (A - t • vecMulVec (A.col i) (A.col i)).PosSemidef := by
  classical
  have hcol : (vecMulVec (A.col i) (A.col i)).PosSemidef := by
    simpa only [star_trivial] using posSemidef_vecMulVec_self_star (A.col i)
  apply PosSemidef.of_dotProduct_mulVec_nonneg (hp.isHermitian.sub (hcol.smul ht).isHermitian)
  intro x
  let z := x ⬝ᵥ A.col i
  have cross : Pi.single i 1 ⬝ᵥ A *ᵥ x = z := by
    simpa only [star_trivial,mulVec_single_one,z] using
      hp.isHermitian.star_dotProduct_mulVec_comm (Pi.single i 1) x
  have shift := hp.dotProduct_mulVec_nonneg (x - (t*z) • Pi.single i 1)
  simp only [star_trivial,mulVec_sub,mulVec_smul,mulVec_single_one,sub_dotProduct,
    dotProduct_sub,smul_dotProduct,dotProduct_smul,smul_eq_mul,cross,single_dotProduct,
    one_mul,col_apply] at shift
  have nonneg := mul_nonneg (mul_nonneg ht (sq_nonneg z)) (sub_nonneg.mpr hd)
  rw [star_trivial,sub_mulVec,dotProduct_sub,smul_mulVec,dotProduct_smul,
    smul_eq_mul,vecMulVec_mulVec]
  have aux : MulOpposite.op (A.col i ⬝ᵥ x) • A.col i = z • A.col i := by
    ext
    simp [z,dotProduct_comm (A.col i),mul_comm]
  rw [aux,dotProduct_smul,smul_eq_mul]
  unfold z at *
  linarith only [shift,nonneg]

private def entries (A : Matrix I I ℝ) : Finset (I × I) :=
  univ.filter (fun p => 0 < A p.1 p.2)

/-- The minimum positive ratio preserves all entrywise signs and erases
at least one formerly positive entry. -/
private theorem peel (hp : A.PosSemidef) (hn : ∀ i j, 0 ≤ A i j)
    (i : I) (hi : 0 < A i i) (clique : ∀ j k, 0 < A j i → 0 < A k i → 0 < A j k) :
    ∃ B C : Matrix I I ℝ, A = B + C ∧ B.PosSemidef ∧ (∀ j k, 0 ≤ B j k) ∧
      (entries B).card < (entries A).card ∧ CP C := by
  let v := A.col i
  let P := univ.filter (fun p : I × I => 0 < v p.1 * v p.2)
  have diag : (i,i) ∈ P := mem_filter.mpr ⟨mem_univ _,mul_pos hi hi⟩
  let ratio (p : I × I) := A p.1 p.2 / (v p.1 * v p.2)
  obtain ⟨⟨j,k⟩,hjk,hmin⟩ := exists_min_image P ratio ⟨_,diag⟩
  have hv (s) : 0 ≤ v s := hn s i
  have hprod : 0 < v j * v k := (mem_filter.mp hjk).2
  have hpos := clique j k (pos_of_mul_pos_left hprod (hv k)) (pos_of_mul_pos_right hprod (hv j))
  let t := ratio (j,k)
  have ht : 0 < t := div_pos hpos hprod
  have hd : t * A i i ≤ 1 := by
    have h : t * (A i i * A i i) ≤ A i i := (le_div_iff₀ (mul_pos hi hi)).mp (hmin _ diag)
    apply le_of_mul_le_mul_right _ hi
    rwa [mul_assoc,one_mul]
  let C := t • vecMulVec v v
  have hC := (CP.rankOne hv).smul ht.le
  refine ⟨A-C,C,(sub_add_cancel _ _).symm,subtract_psd hp i ht.le hd,fun r s => ?_,?_,hC⟩
  · apply sub_nonneg.mpr
    rcases (mul_nonneg (hv r) (hv s)).eq_or_lt with he|he
    · change t * (v r * v s) ≤ A r s
      rw [← he,mul_zero]
      exact hn r s
    exact (le_div_iff₀ he).mp (hmin (r,s) (mem_filter.mpr ⟨mem_univ _,he⟩))
  · apply card_lt_card
    constructor
    · rintro ⟨r,s⟩ h
      exact mem_filter.mpr ⟨mem_univ _, ((mem_filter.mp h).2).trans_le
        (sub_le_self _ (hC.nonneg r s))⟩
    · intro sub
      have hz : 0 < A j k - t * (v j * v k) :=
        (mem_filter.mp (sub (mem_filter.mpr ⟨mem_univ (j,k),hpos⟩))).2
      exact hz.ne (sub_eq_zero.mpr (div_mul_cancel₀ _ hprod.ne').symm).symm

/-- Every real positive semidefinite, entrywise nonnegative matrix of order
at most four has a finite decomposition into nonnegative outer products. -/
theorem cp_of_card_le_four {A : Matrix I I ℝ}
    (hp : A.PosSemidef) (hn : ∀ i j, 0 ≤ A i j) (hc : Fintype.card I ≤ 4) : CP A := by
  have hs (i j : I) : A i j = A j i := by simpa using hp.isHermitian.apply j i
  rcases graph_dichotomy hs (pos_diag hp) hc with ⟨i,hi,clique⟩ | hb
  · obtain ⟨B,C,e,hB,hbn,lt,hC⟩ := peel hp hn i hi clique
    rw [e]
    exact (cp_of_card_le_four hB hbn hc).add hC
  exact bipartite_cp hp hn hb
termination_by (entries A).card
decreasing_by exact lt

/-- In these dimensions the semidefinite and entrywise constraints describe
the completely positive cone exactly. -/
theorem cp_iff_of_card_le_four (hc : Fintype.card I ≤ 4) :
    CP A ↔ A.PosSemidef ∧ ∀ i j, 0 ≤ A i j :=
  ⟨fun h => ⟨h.psd,h.nonneg⟩,fun h => cp_of_card_le_four h.1 h.2 hc⟩

end Minlp.DNN
