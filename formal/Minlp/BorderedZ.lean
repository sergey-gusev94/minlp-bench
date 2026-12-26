module

public import Mathlib.Algebra.Order.Star.Rat
public import Mathlib.Algebra.Order.Star.Real
public import Mathlib.Combinatorics.SimpleGraph.Clique
public import Mathlib.Data.Fintype.Perm
public import Mathlib.Data.Matrix.ColumnRowPartitioned
public import Mathlib.LinearAlgebra.Basis.VectorSpace
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.LinearAlgebra.Matrix.SchurComplement
public import Mathlib.LinearAlgebra.Matrix.ToLin
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Exact PSD lifts for bordered Z-matrices

This is the pointwise equivalence in `report/theory/bordered-z-matrix-lifts`.
The scalar field can be ℝ or ℚ. Blocks are represented by their zero extensions.
The proof of the scaling lemma handles singular and reducible matrices by
considering each coordinate separately.
-/

noncomputable section

namespace Minlp.BorderedZ

open Matrix

variable {V K R : Type*} [Field R] [Fintype V] {A : Matrix V V R}

private theorem solvable (hs : A.IsSymm) (b : V → R) :
    (∃ x, A *ᵥ x = b) ↔ ∀ z, A *ᵥ z = 0 → z ⬝ᵥ b = 0 := by
  classical
  constructor
  · rintro ⟨x, rfl⟩ z hz
    rw [hs.dotProduct_mulVec_comm, hz, dotProduct_zero]
  intro h
  by_contra hb
  have hmem : b ∉ LinearMap.range A.mulVecLin := hb
  obtain ⟨f, hf, hk⟩ := Submodule.exists_le_ker_of_notMem hmem
  let z := fun i => f (Pi.single i 1)
  have rep (x : V → R) : z ⬝ᵥ x = f x := by
    have hx : ∑ i, x i • Pi.single i (1 : R) = x := by
      ext j
      simp [Finset.sum_apply, Pi.single_apply]
    conv => rhs; rw [← hx, map_sum]
    simp [dotProduct, z, mul_comm]
  have hz : A *ᵥ z = 0 := by
    ext i
    rw [← single_one_dotProduct i (A *ᵥ z), hs.dotProduct_mulVec_comm, rep]
    exact hk ⟨Pi.single i 1, rfl⟩
  exact hf ((rep b).symm.trans (h z hz))

variable [LinearOrder R] [IsOrderedRing R]

private theorem abs_decreases (hoff : ∀ i j, i ≠ j → A i j ≤ 0) (x : V → R) :
    |x| ⬝ᵥ A *ᵥ |x| ≤ x ⬝ᵥ A *ᵥ x := by
  simp only [dotProduct, mulVec, Pi.abs_apply, Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
  rw [mul_left_comm, mul_left_comm (x i)]
  by_cases hij : i = j
  · subst j
    simp [← sq]
  · exact mul_le_mul_of_nonpos_left (by simpa [abs_mul] using le_abs_self (x i * x j))
      (hoff i j hij)

variable [StarRing R] [TrivialStar R] [StarOrderedRing R]

private theorem abs_solution (hA : A.PosSemidef) (hoff : ∀ i j, i ≠ j → A i j ≤ 0)
    {x : V → R} (hx : 0 ≤ A *ᵥ x) : A *ᵥ |x| = A *ᵥ x := by
  have hcross : x ⬝ᵥ A *ᵥ x ≤ |x| ⬝ᵥ A *ᵥ x :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (le_abs_self _) (hx i)
  apply sub_eq_zero.mp
  rw [← mulVec_sub, ← hA.dotProduct_mulVec_zero_iff]
  refine (le_antisymm ?_ (hA.dotProduct_mulVec_nonneg _))
  rw [star_trivial, mulVec_sub, sub_dotProduct, dotProduct_sub, dotProduct_sub,
    hA.isHermitian.isSymm.dotProduct_mulVec_comm (x := x) (y := |x|)]
  linarith only [hcross, abs_decreases hoff x]

/-- A PSD Z-matrix has a strictly positive scaling with nonnegative image.
For each coordinate solve against its unit vector if possible. Otherwise,
a kernel vector is nonzero there. In either case take absolute values and sum. -/
theorem positive_scaling (hA : A.PosSemidef) (hoff : ∀ i j, i ≠ j → A i j ≤ 0) :
    ∃ v : V → R, (∀ i, 0 < v i) ∧ 0 ≤ A *ᵥ v := by
  classical
  have aux (i : V) : ∃ x : V → R, x i ≠ 0 ∧ 0 ≤ A *ᵥ x := by
    by_cases h : ∃ x, A *ᵥ x = Pi.single i 1
    · obtain ⟨x, hx⟩ := h
      refine ⟨x, ?_, ?_⟩
      · intro heq
        have hz : A *ᵥ x = 0 := hA.dotProduct_mulVec_zero_iff.mp (by
          rw [star_trivial, hx, dotProduct_single_one, heq])
        simpa [hx] using congrFun hz i
      · rw [hx]
        intro j
        simp [Pi.single_apply]
        split <;> simp
    · rw [solvable hA.isHermitian.isSymm] at h
      push Not at h
      obtain ⟨x, hx, hxi⟩ := h
      exact ⟨x, by simpa using hxi, hx.ge⟩
  choose x hxi hx using aux
  refine ⟨∑ i, |x i|, fun i => ?_, ?_⟩
  · rw [Finset.sum_apply]
    exact Finset.sum_pos' (fun j _ => abs_nonneg _) ⟨i, Finset.mem_univ _, abs_pos.mpr (hxi i)⟩
  · rw [mulVec_sum]
    exact Finset.sum_nonneg fun i _ => by rw [abs_solution hA hoff (hx i)]; exact hx i

/-- Each unordered edge is stored in just one orientation. -/
structure Pattern (A : Matrix V V R) (E : Finset (V × V)) : Prop where
  simple : ∀ i j, (i,j) ∈ E → i ≠ j ∧ (j,i) ∉ E
  sparse : ∀ i j, i ≠ j → (i,j) ∉ E → (j,i) ∉ E → A i j = 0

/-- Diagonal congruence only needs nonzero multipliers. This includes signs. -/
def Switchable (A : Matrix V V R) : Prop :=
  ∃ s : V → R, (∀ i, s i ≠ 0) ∧ ∀ i j, i ≠ j → s i * s j * A i j ≤ 0

private theorem signedScaling (hA : A.PosSemidef) (hs : Switchable A) :
    ∃ w : V → R, (∀ i, w i ≠ 0) ∧ (∀ i j, i ≠ j → A i j * (w i * w j) ≤ 0) ∧
      ∀ i, 0 ≤ (A *ᵥ w) i * w i := by
  classical
  obtain ⟨s, hs, hoff⟩ := hs
  have hD : (diagonal s * A * diagonal s).PosSemidef := by
    simpa using hA.conjTranspose_mul_mul_same (diagonal s)
  have hz (i j : V) (hij : i ≠ j) : (diagonal s * A * diagonal s) i j ≤ 0 := by
    simpa [mul_diagonal, diagonal_mul, mul_assoc, mul_comm, mul_left_comm] using hoff i j hij
  obtain ⟨v, hv, ha⟩ := positive_scaling hD hz
  refine ⟨diagonal s *ᵥ v, fun i => ?_, fun i j hij => ?_, fun i => ?_⟩
  · rw [mulVec_diagonal]
    exact mul_ne_zero (hs i) (hv i).ne'
  · rw [mulVec_diagonal, mulVec_diagonal,
      show A i j * (s i * v i * (s j * v j)) = (s i * s j * A i j) * (v i * v j) by ring]
    exact mul_nonpos_of_nonpos_of_nonneg (hoff i j hij) (mul_pos (hv i) (hv j)).le
  · rw [← mulVec_mulVec, ← mulVec_mulVec] at ha
    have hi := ha i
    simp only [Pi.zero_apply, mulVec_diagonal] at hi ⊢
    rw [← mul_assoc, mul_comm _ (s i)]
    exact mul_nonneg hi (hv i).le

variable [DecidableEq V]

private def edgeVec (w : V → R) (e : V × V) : V → R :=
  Pi.single e.1 (w e.2) - Pi.single e.2 (w e.1)

private def edge (A : Matrix V V R) (w : V → R) (e : V × V) : Matrix V V R :=
  (-A e.1 e.2 / (w e.1 * w e.2)) • vecMulVec (edgeVec w e) (edgeVec w e)

omit [Fintype V] [LinearOrder R] [IsOrderedRing R] [StarRing R] [TrivialStar R] [StarOrderedRing R] in
private theorem edge_zero (w : V → R) (e : V × V) (i : V) (hi : i ∉ ({e.1, e.2} : Finset V))
    (j : V) : edge A w e i j = 0 := by
  simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
  simp [edge, edgeVec, vecMulVec_apply, Pi.single_apply, hi.1, hi.2]

omit [LinearOrder R] [IsOrderedRing R] [StarRing R] [TrivialStar R] [StarOrderedRing R] in
private theorem edge_annihilates (A : Matrix V V R) (w : V → R) (e : V × V) :
    edge A w e *ᵥ w = 0 := by
  have h : edgeVec w e ⬝ᵥ w = 0 := by
    rw [edgeVec, sub_dotProduct, single_dotProduct, single_dotProduct, mul_comm, sub_self]
  rw [edge, smul_mulVec, vecMulVec_mulVec, h, MulOpposite.op_zero, zero_smul, smul_zero]

private theorem edge_psd (A : Matrix V V R) {w : V → R} (hw : ∀ i, w i ≠ 0)
    (hoff : ∀ i j, i ≠ j → A i j * (w i * w j) ≤ 0) (i j : V) (hij : i ≠ j) :
    (edge A w (i,j)).PosSemidef := by
  have hp : (vecMulVec (edgeVec w (i,j)) (edgeVec w (i,j))).PosSemidef := by
    simpa using posSemidef_vecMulVec_self_star (edgeVec w (i,j))
  apply hp.smul
  change 0 ≤ -A i j / (w i * w j)
  rw [show -A i j / (w i * w j) = -(A i j * (w i * w j)) / (w i * w j)^2 by
    field_simp [hw]]
  exact div_nonneg (neg_nonneg.mpr (hoff i j hij)) (sq_nonneg _)

variable {E : Finset (V × V)}

omit [Fintype V] [LinearOrder R] [IsOrderedRing R] [StarRing R] [TrivialStar R] [StarOrderedRing R] in
private theorem edge_sum (hs : A.IsSymm) (hE : Pattern A E) {w : V → R} (hw : ∀ i, w i ≠ 0)
    (i j : V) (hij : i ≠ j) : (∑ e ∈ E, edge A w e) i j = A i j := by
  have entry (e : V × V) : edge A w e i j =
      (if e = (i,j) then A i j else 0) + (if e = (j,i) then A i j else 0) := by
    by_cases h : e = (i,j)
    · subst e
      simp [edge, edgeVec, vecMulVec_apply, hij, hij.symm]
      field_simp [hw]
    rw [ite_eq_right h, zero_add]
    by_cases h' : e = (j,i)
    · subst e
      simp [edge, edgeVec, vecMulVec_apply, hij, hij.symm, hs.apply i j]
      field_simp [hw]
    rw [ite_eq_right h']
    by_cases hi : i ∈ ({e.1, e.2} : Finset V)
    · have hj : j ∉ ({e.1, e.2} : Finset V) := by
        intro hj
        rcases e with ⟨a,b⟩
        simp only [Finset.mem_insert, Finset.mem_singleton] at hi hj
        rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;> contradiction
      have he : edge A w e i j = edge A w e j i := by
        simp only [edge, Matrix.smul_apply, vecMulVec_apply, mul_comm (edgeVec w e i)]
      rw [he, edge_zero w e j hj]
    exact edge_zero w e i hi j
  rw [Matrix.sum_apply]
  simp_rw [entry]
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.sum_ite_eq']
  by_cases h : (i,j) ∈ E
  · rw [ite_eq_left h, ite_eq_right (hE.simple i j h).2, add_zero]
  rw [ite_eq_right h, zero_add]
  exact ite_eq_left_iff.mpr fun h' => (hE.sparse i j hij h h').symm

private def vertex (A : Matrix V V R) (i : V) :=
  diagonal (Pi.single i (A i i))

/-- Private decomposition into one PSD matrix per allowed edge and one per vertex.
The diagonal residual is nonnegative because the pair matrices kill the scaling. -/
theorem private_decomposition (hA : A.PosSemidef) (hs : Switchable A) (hE : Pattern A E) :
    ∃ (P : V × V → Matrix V V R) (Q : V → Matrix V V R),
      (∀ e ∈ E, (P e).PosSemidef ∧ ∀ i ∉ ({e.1, e.2} : Finset V), ∀ j, P e i j = 0) ∧
      (∀ v, (Q v).PosSemidef ∧ ∀ i ∉ ({v} : Finset V), ∀ j, Q v i j = 0) ∧
      A = (∑ e ∈ E, P e) + ∑ i, Q i := by
  obtain ⟨w, hw, hoff, hp⟩ := signedScaling hA hs
  let T := ∑ e ∈ E, edge A w e
  let D := A - T
  have hd (i j : V) (hij : i ≠ j) : D i j = 0 :=
    sub_eq_zero.mpr (edge_sum hA.isHermitian.isSymm hE hw i j hij).symm
  have hnn (i : V) : 0 ≤ D i i := by
    have hD : D *ᵥ w = A *ᵥ w := by
      simp [D, T, sub_mulVec, sum_mulVec, edge_annihilates]
    have hrow : (D *ᵥ w) i = D i i * w i := by
      apply Finset.sum_eq_single_of_mem i (Finset.mem_univ _)
      exact fun j _ hji => by simp [hd i j hji.symm]
    have hi := hp i
    rw [← hD, hrow, mul_assoc, ← sq] at hi
    exact nonneg_of_mul_nonneg_left hi (sq_pos_of_ne_zero (hw i))
  refine ⟨edge A w, vertex D, ?_, ?_, ?_⟩
  · rintro ⟨i,j⟩ he
    exact ⟨edge_psd A hw hoff i j (hE.simple i j he).1, edge_zero w _⟩
  · intro v
    constructor
    · apply posSemidef_diagonal_iff.mpr
      intro i
      rw [Pi.single_apply]
      split
      · exact hnn v
      · exact le_rfl
    · intro i hi j
      simp only [Finset.mem_singleton] at hi
      simp [vertex, diagonal_apply, hi]
  · have hsum : ∑ i, vertex D i = D := by
      ext i j
      by_cases hij : i = j
      · subst j
        simp [vertex, Matrix.sum_apply, Pi.single_apply]
      · simp [vertex, Matrix.sum_apply, hij, hd i j hij]
    rw [hsum]
    exact (add_sub_cancel T A).symm

variable [Fintype K] {B : Matrix V K R} {C : Matrix K K R}

omit [DecidableEq V] in
/-- The private PSD block may be singular. The kernel test yields a solution
of each cross-column equation, and a congruence proves the residual PSD. -/
theorem schur (hM : (fromBlocks A B Bᵀ C).PosSemidef) :
    ∃ X : Matrix V K R, A * X = B ∧ (C - Bᵀ * X).PosSemidef := by
  classical
  have hA : A.PosSemidef := hM.submatrix Sum.inl
  have col (j : K) : ∃ x, A *ᵥ x = fun i => B i j := by
    rw [solvable hA.isHermitian.isSymm]
    intro z hz
    let v := Sum.elim z (0 : K → R)
    have mv : fromBlocks A B Bᵀ C *ᵥ v = Sum.elim (0 : V → R) (Bᵀ *ᵥ z) := by
      rw [fromBlocks_mulVec]
      change Sum.elim (A *ᵥ z + B *ᵥ 0) (Bᵀ *ᵥ z + C *ᵥ 0) = _
      simp [hz]
    have hz' : fromBlocks A B Bᵀ C *ᵥ v = 0 := by
      apply hM.dotProduct_mulVec_zero_iff.mp
      rw [star_trivial, mv]
      simp [v, sumElim_dotProduct_sumElim]
    rw [mv] at hz'
    rw [dotProduct_comm]
    exact congrFun hz' (.inr j)
  choose x hx using col
  let X := Matrix.of fun i j => x j i
  have hX : A * X = B := by
    ext i j
    exact congrFun (hx j) i
  refine ⟨X, hX, ?_⟩
  have hr := hM.conjTranspose_mul_mul_same (fromRows (-X) (1 : Matrix K K R))
  rw [conjTranspose_eq_transpose_of_trivial, transpose_fromRows, Matrix.mul_assoc,
      fromBlocks_mul_fromRows, fromCols_mul_fromRows] at hr
  simpa [hX, sub_eq_neg_add] using hr

/-- A PSD block extended by zero outside the core and the private set `S`.
Symmetry forces the same zero pattern in its columns. -/
def Block (S : Finset V) (M : Matrix (V ⊕ K) (V ⊕ K) R) : Prop :=
  M.PosSemidef ∧ ∀ i ∉ S, ∀ j, M (.inl i) j = 0

private def attach (X : Matrix V K R) (T : Matrix V V R) :=
  (fromCols (1 : Matrix V V R) X)ᵀ * T * fromCols (1 : Matrix V V R) X

omit [Fintype K] [LinearOrder R] [IsOrderedRing R] [StarRing R] [TrivialStar R] [StarOrderedRing R] in
private theorem attach_eq (X : Matrix V K R) (T : Matrix V V R) :
    attach X T = fromBlocks T (T * X) (Xᵀ * T) (Xᵀ * T * X) := by
  rw [attach, transpose_fromCols, fromRows_mul, fromRows_mul_fromCols]
  simp

omit [IsOrderedRing R] [StarOrderedRing R] in
private theorem attach_block (X : Matrix V K R) {S : Finset V} {T : Matrix V V R}
    (hT : T.PosSemidef ∧ ∀ i ∉ S, ∀ j, T i j = 0) : Block S (attach X T) := by
  constructor
  · rw [attach, ← conjTranspose_eq_transpose_of_trivial]
    exact hT.1.conjTranspose_mul_mul_same _
  · rw [attach_eq]
    rintro i hi (j | j)
    · exact hT.2 i hi j
    · simp [mul_apply, hT.2 i hi]

/-- A fixed lift uses one block per edge, one per vertex,
and a core residual (zero when the core is empty). -/
def Lift (E : Finset (V × V)) (M : Matrix (V ⊕ K) (V ⊕ K) R) : Prop :=
  ∃ (P : V × V → Matrix (V ⊕ K) (V ⊕ K) R)
    (Q : V → Matrix (V ⊕ K) (V ⊕ K) R) (D : Matrix (V ⊕ K) (V ⊕ K) R),
    (∀ e ∈ E, Block {e.1, e.2} (P e)) ∧ (∀ i, Block {i} (Q i)) ∧ Block ∅ D ∧
    M = (∑ e ∈ E, P e) + (∑ i, Q i) + D

/-- The exact assembly theorem. It holds over the rationals as well as the
reals, including singular private blocks and empty index sets. -/
theorem exact_lift (hs : Switchable A) (hE : Pattern A E) :
    (fromBlocks A B Bᵀ C).PosSemidef ↔ Lift E (fromBlocks A B Bᵀ C) := by
  classical
  constructor
  · intro hM
    have hA : A.PosSemidef := hM.submatrix Sum.inl
    obtain ⟨X, hX, hr⟩ := schur hM
    obtain ⟨P, Q, hp, hq, ha⟩ := private_decomposition hA hs hE
    let D := fromBlocks (0 : Matrix V V R) 0 0 (C - Bᵀ * X)
    refine ⟨fun e => attach X (P e), fun i => attach X (Q i), D,
      fun e he => attach_block X (hp e he), fun i => attach_block X (hq i), ?_, ?_⟩
    · constructor
      · have h := hr.conjTranspose_mul_mul_same (fromCols (0 : Matrix K V R) (1 : Matrix K K R))
        rw [conjTranspose_eq_transpose_of_trivial, transpose_fromCols, fromRows_mul,
          fromRows_mul_fromCols] at h
        simpa [D] using h
      · rintro i _ (j | j) <;> rfl
    · have ht : Xᵀ * A = Bᵀ := by rw [← hX, transpose_mul, hA.isHermitian.isSymm.eq]
      have hsum : attach X A = (∑ e ∈ E, attach X (P e)) + ∑ i, attach X (Q i) := by
        rw [ha]
        simp only [attach, Matrix.mul_add, Matrix.add_mul, Matrix.mul_sum, Matrix.sum_mul]
      rw [← hsum, attach_eq, ht, hX]
      unfold D
      rw [fromBlocks_add, add_zero, add_zero, add_zero, add_sub_cancel]
  · rintro ⟨P, Q, D, hp, hq, hd, ha⟩
    rw [ha]
    exact ((posSemidef_sum E fun e he => (hp e he).1).add
      (posSemidef_sum Finset.univ fun i _ => (hq i).1)).add hd.1

section Selector

variable [DecidableEq K] {M : Matrix (V ⊕ K) (V ⊕ K) R}

/-- Select the private entries of `S` and all core entries. -/
def selector (S : Finset V) : Matrix (↥S ⊕ K) (V ⊕ K) R :=
  of fun p j => if Sum.map Subtype.val id p = j then 1 else 0

omit [LinearOrder R] [IsOrderedRing R] [StarRing R] [TrivialStar R] [StarOrderedRing R] in
private theorem project {S : Finset V} (h : ∀ i ∉ S, ∀ j, M (.inl i) j = 0) :
    (selector S)ᵀ * (selector S * M) = M := by
  let idx : ↥S ⊕ K → V ⊕ K := Sum.map Subtype.val id
  have inj : Function.Injective idx := Subtype.val_injective.sumMap Function.injective_id
  have row (p : ↥S ⊕ K) (j : V ⊕ K) : (selector (R := R) (K := K) S * M) p j = M (idx p) j := by
    rw [mul_apply]
    simp only [selector, of_apply, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, idx]
  ext i j
  rw [mul_apply]
  by_cases hi : ∃ p, idx p = i
  · obtain ⟨p, rfl⟩ := hi
    rw [Finset.sum_eq_single_of_mem p (Finset.mem_univ _)]
    · rw [row]
      simp [selector, idx]
    · intro q _ hq
      have hne : idx q ≠ idx p := fun he => hq (inj he)
      dsimp [idx] at hne
      simp only [transpose_apply, selector, of_apply, idx, ite_eq_right hne, zero_mul]
  · have hz : M i j = 0 := by
      cases i with
      | inl i => exact h i (fun hi' => hi ⟨.inl ⟨i, hi'⟩, rfl⟩) j
      | inr k => exact (hi ⟨.inr k, rfl⟩).elim
    rw [hz]
    refine Finset.sum_eq_zero fun p _ => ?_
    have hne : idx p ≠ i := fun he => hi ⟨p, he⟩
    dsimp [idx] at hne
    simp only [transpose_apply, selector, of_apply, ite_eq_right hne, zero_mul]

omit [IsOrderedRing R] [StarOrderedRing R] in
/-- The zero-extended representation is equivalent to an explicit PSD matrix
of order `S.card + Fintype.card K` assembled by the fixed selector. -/
theorem block_iff_selector (S : Finset V) : Block S M ↔
    ∃ Z : Matrix (↥S ⊕ K) (↥S ⊕ K) R, Z.PosSemidef ∧ M = (selector S)ᵀ * Z * selector S := by
  constructor
  · rintro ⟨hp, hs⟩
    refine ⟨selector S * M * (selector S)ᵀ, ?_, ?_⟩
    · rw [← conjTranspose_eq_transpose_of_trivial]
      exact hp.mul_mul_conjTranspose_same _
    · have ht := congrArg Matrix.transpose (project hs)
      simp only [transpose_mul, transpose_transpose, hp.isHermitian.isSymm.eq] at ht
      rw [← Matrix.mul_assoc, project hs]
      exact ht.symm
  · rintro ⟨Z, hp, rfl⟩
    constructor
    · rw [← conjTranspose_eq_transpose_of_trivial]
      exact hp.conjTranspose_mul_mul_same _
    · intro i hi j
      have hz (p : ↥S ⊕ K) : (selector S)ᵀ (.inl i) p = (0 : R) := by
        cases p with
        | inl v =>
          have hne : v.val ≠ i := fun he => hi (he ▸ v.property)
          simp [selector, hne]
        | inr k => simp [selector]
      rw [Matrix.mul_assoc, mul_apply]
      exact Finset.sum_eq_zero fun p _ => by rw [hz p, zero_mul]

end Selector

/-- Sharpness for sums on principal supports. Every nonzero PSD summand of
a rank-one PSD matrix is a positive multiple of the whole, so no index
with a nonzero coordinate can be omitted from such a summand. -/
theorem rank_one_sharp {I : Type*} {s : Finset I} {P : I → Matrix V V R} {a : V → R}
    {p : V} (ha : a p ≠ 0) (hp : ∀ t ∈ s, (P t).PosSemidef)
    (hs : ∑ t ∈ s, P t = vecMulVec a a) {t : I} (ht : t ∈ s) (hne : P t ≠ 0) :
    ∃ c : R, 0 < c ∧ P t = c • vecMulVec a a := by
  have hker (z : V → R) (hz : a ⬝ᵥ z = 0) : P t *ᵥ z = 0 := by
    apply (hp t ht).dotProduct_mulVec_zero_iff.mp
    have hsum : ∑ b ∈ s, star z ⬝ᵥ P b *ᵥ z = 0 := by
      rw [← dotProduct_sum, ← sum_mulVec, hs, vecMulVec_mulVec, hz, MulOpposite.op_zero,
          zero_smul, dotProduct_zero]
    exact (Finset.sum_eq_zero_iff_of_nonneg
      (fun b hb => (hp b hb).dotProduct_mulVec_nonneg z)).mp hsum t ht
  have hcol (i j : V) : P t i j * a p = P t i p * a j := by
    have hz := hker (Pi.single j (a p) - Pi.single p (a j)) (by
      rw [dotProduct_sub, dotProduct_single, dotProduct_single, mul_comm, sub_self])
    have h : (fun k => P t i k) ⬝ᵥ (Pi.single j (a p) - Pi.single p (a j)) = 0 :=
      congrFun hz i
    rwa [dotProduct_sub, dotProduct_single, dotProduct_single, sub_eq_zero] at h
  let c := P t p p / (a p)^2
  have heq : P t = c • vecMulVec a a := by
    ext i j
    have hi := hcol p i
    rw [(hp t ht).isHermitian.isSymm.apply i p] at hi
    rw [Matrix.smul_apply, smul_eq_mul, vecMulVec_apply]
    unfold c
    field_simp [ha]
    linear_combination a p * (hcol i j) + a j * hi
  refine ⟨c, ?_, heq⟩
  have hc : 0 ≤ c := div_nonneg (hp t ht).diag_nonneg (sq_nonneg _)
  exact hc.lt_of_ne fun hz => hne (by rw [heq, ← hz, zero_smul])

/-- Labels for the edge, vertex and core blocks. -/
abbrev Label (E : Finset (V × V)) := (↥E ⊕ V) ⊕ Unit

def support (E : Finset (V × V)) : Label E → Finset V
  | .inl (.inl e) => {e.val.1, e.val.2}
  | .inl (.inr i) => {i}
  | .inr _ => ∅

omit [DecidableEq V] in
theorem block_count (E : Finset (V × V)) :
    Fintype.card (Label E) = E.card + Fintype.card V + 1 := by
  simp [Label]

omit [Fintype V] in
theorem block_order (E : Finset (V × V)) (b : Label E) :
    Fintype.card (↥(support E b) ⊕ K) ≤ Fintype.card K + 2 := by
  rw [Fintype.card_sum, Fintype.card_coe, Nat.add_comm]
  apply Nat.add_le_add_left
  rcases b with ((e | i) | u)
  · exact Finset.card_le_two
  · simp [support]
  · simp [support]

/-- Selector form of the assembly theorem. All indices and sizes depend only
on the given graph and core, even if an allowed entry vanishes. -/
theorem assembly [DecidableEq K] (hs : Switchable A) (hE : Pattern A E) :
    (fromBlocks A B Bᵀ C).PosSemidef ↔
    ∃ Z : (b : Label E) → Matrix (↥(support E b) ⊕ K) (↥(support E b) ⊕ K) R,
      (∀ b, (Z b).PosSemidef) ∧ fromBlocks A B Bᵀ C =
        ∑ b, (selector (support E b))ᵀ * Z b * selector (support E b) := by
  constructor
  · intro hM
    obtain ⟨P, Q, D, hp, hq, hd, hsum⟩ := (exact_lift hs hE).mp hM
    let T : Label E → Matrix (V ⊕ K) (V ⊕ K) R :=
      Sum.elim (Sum.elim (fun e => P e.val) Q) (fun _ => D)
    have hb (b : Label E) : Block (support E b) (T b) := by
      rcases b with ((e | i) | u)
      · exact hp e.val e.property
      · exact hq i
      · exact hd
    choose Z hz heq using fun b => (block_iff_selector _).mp (hb b)
    refine ⟨Z, hz, ?_⟩
    simp_rw [← heq]
    rw [Fintype.sum_sum_type, Fintype.sum_sum_type, hsum]
    simp [T, Finset.univ_eq_attach, E.sum_attach P]
  · rintro ⟨Z, hz, hM⟩
    rw [hM]
    apply posSemidef_sum
    intro b _
    rw [← conjTranspose_eq_transpose_of_trivial]
    exact (hz b).conjTranspose_mul_mul_same _

/-- Clique lower bound for the complete bipartite comparison. The only
property of a chordal extension needed here is that each four-cycle has a chord.
The core `S` is universal, and `L` and `U` are the two private parts. -/
theorem chordal_comparison {I : Type*} (G : SimpleGraph I) {S L U : Finset I}
    (hl : L.Nonempty) (hu : U.Nonempty) (hsize : L.card = U.card)
    (hsl : Disjoint S L) (hsu : Disjoint S U)
    (hcore : ∀ i ∈ S, ∀ j, i ≠ j → G.Adj i j)
    (hcross : ∀ i ∈ L, ∀ j ∈ U, G.Adj i j)
    (hchord : ∀ i j k l, i ≠ j → k ≠ l →
      G.Adj i k → G.Adj i l → G.Adj j k → G.Adj j l → G.Adj i j ∨ G.Adj k l) :
    ∃ T : Finset I, T.card = L.card + S.card + 1 ∧ G.IsClique T := by
  classical
  have extend {D : Finset I} (hd : D.card = L.card) (hs : Disjoint S D)
      (hc : G.IsClique D) (x : I) (hx : x ∉ S) (ha : ∀ i ∈ D, G.Adj x i) :
      ∃ T : Finset I, T.card = L.card + S.card + 1 ∧ G.IsClique T := by
    have hxd : x ∉ D := fun h => (ha x h).ne rfl
    refine ⟨insert x (D ∪ S), ?_, ?_⟩
    · rw [Finset.card_insert_of_notMem (by simp [hx, hxd]),
        Finset.card_union_of_disjoint hs.symm, hd]
    · rw [Finset.coe_insert]
      apply SimpleGraph.IsClique.insert
      · intro i hi j hj hij
        rcases Finset.mem_union.mp hi with hi | hi
        · rcases Finset.mem_union.mp hj with hj | hj
          · exact hc hi hj hij
          · exact (hcore j hj i hij.symm).symm
        · exact hcore i hi j hij
      · intro i hi hxi
        rcases Finset.mem_union.mp hi with hi | hi
        · exact ha i hi
        · exact (hcore i hi x hxi.symm).symm
  by_cases hc : G.IsClique L
  · obtain ⟨x, hx⟩ := hu
    exact extend rfl hsl hc x (Finset.disjoint_left.mp hsu.symm hx)
      fun i hi => (hcross i hi x hx).symm
  obtain ⟨i, j, hij, hmissing⟩ := (G.not_isClique_iff).mp hc
  have hU : G.IsClique U := by
    intro k hk l hh hkl
    exact (hchord i j k l (fun he => hij (Subtype.ext he)) hkl
      (hcross i i.property k hk) (hcross i i.property l hh)
      (hcross j j.property k hk) (hcross j j.property l hh)).resolve_left hmissing
  obtain ⟨x, hx⟩ := hl
  exact extend hsize.symm hsu hU x (Finset.disjoint_left.mp hsl.symm hx) (hcross x hx)

/-- A scalar elimination update is a ratio of minors. -/
theorem pivot_ratio (F : Matrix V V ℚ) [Invertible F] (b : Matrix V Unit ℚ)
    (c : Matrix Unit V ℚ) (d : Matrix Unit Unit ℚ) :
    (d - c * ⅟F * b) () () = (fromBlocks F b c d).det / F.det := by
  apply (eq_div_iff (isUnit_det_of_invertible F).ne_zero).mpr
  rw [det_fromBlocks₁₁, det_unique (d - c * ⅟F * b), mul_comm]

/-- Size bound for an integer minor after clearing denominators. -/
theorem minor_bound (F : Matrix V V ℤ) (L : ℕ) (h : ∀ i j, |F i j| ≤ 2^L) :
    |F.det| ≤ (Fintype.card V).factorial * (2 : ℤ)^(L * Fintype.card V) := by
  rw [det_apply']
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _ : Equiv.Perm V, ∏ _ : V, (2 : ℤ)^L := by
      refine Finset.sum_le_sum fun σ _ => ?_
      rw [abs_mul, abs_unit_intCast, one_mul, Finset.abs_prod]
      exact Finset.prod_le_prod₀ (fun _ _ => abs_nonneg _) fun i _ => h (σ i) i
    _ = _ := by simp [Fintype.card_perm, pow_mul]

end Minlp.BorderedZ
