module

public import Minlp.BorderedZ
public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.Tactic.Positivity
public import Mathlib.Topology.Instances.Rat
public import Mathlib.Topology.DenseEmbedding

@[expose] public section

/-!
# Polynomial-size rational blocks for a bordered Z-matrix

The size bound covers singular private blocks. We choose a small rational
scaling and small solutions of the cross-column equations by selecting
independent tight rows. We bound the resulting entries by tracking the
integer numerators and denominators through the construction. This proves
a size bound on witnesses, independently of how a solver finds them.
-/

noncomputable section

namespace Minlp.BorderedZ

open Matrix Finset

/-- A rational number has a signed numerator and a nonzero signed denominator,
both of magnitude at most `2^L`. The fraction need not be reduced. -/
def Small (L : ℕ) (x : ℚ) : Prop :=
  ∃ a b : ℤ, b ≠ 0 ∧ |a| ≤ 2^L ∧ |b| ≤ 2^L ∧ x = (a : ℚ) / b

variable {L H : ℕ} {x y : ℚ} {V J K : Type*}

namespace Small

private theorem one_le (L : ℕ) : (1 : ℤ) ≤ 2^L :=
  one_le_pow₀ (by decide : (1 : ℤ) ≤ 2)

private theorem product {a b : ℤ} (ha : |a| ≤ 2^L) (hb : |b| ≤ 2^H) :
    |a * b| ≤ 2^(L + H) := by
  rw [abs_mul, pow_add]
  exact mul_le_mul ha hb (abs_nonneg _) (by positivity)

theorem mono (hx : Small L x) (h : L ≤ H) : Small H x := by
  obtain ⟨a, b, ne, ha, hb, eq⟩ := hx
  have le : (2 : ℤ)^L ≤ 2^H := pow_le_pow_right₀ (by decide) h
  exact ⟨a, b, ne, ha.trans le, hb.trans le, eq⟩

theorem zero (L : ℕ) : Small L 0 :=
  ⟨0, 1, one_ne_zero, by simp, by simpa using one_le L, by simp⟩

theorem one (L : ℕ) : Small L 1 :=
  ⟨1, 1, one_ne_zero, by simpa using one_le L, by simpa using one_le L, by simp⟩

theorem neg (hx : Small L x) : Small L (-x) := by
  obtain ⟨a, b, ne, ha, hb, rfl⟩ := hx
  exact ⟨-a, b, ne, by simpa, hb, by simp [neg_div]⟩

theorem mul (hx : Small L x) (hy : Small H y) : Small (L + H) (x * y) := by
  obtain ⟨a, b, nb, ha, hb, rfl⟩ := hx
  obtain ⟨c, d, nd, hc, hd, rfl⟩ := hy
  exact ⟨a * c, b * d, mul_ne_zero nb nd, product ha hc, product hb hd,
    by simp only [Int.cast_mul, div_mul_div_comm]⟩

theorem div (hx : Small L x) (hy : Small H y) : Small (L + H) (x / y) := by
  rw [div_eq_mul_inv]
  apply hx.mul
  by_cases he : y = 0
  · rw [he, _root_.inv_zero]
    exact zero _
  obtain ⟨a, b, nb, ha, hb, rfl⟩ := hy
  exact ⟨b, a, fun h => he (by simp [h]), hb, ha, by rw [inv_div]⟩

theorem add (hx : Small L x) (hy : Small H y) : Small (L + H + 1) (x + y) := by
  obtain ⟨a, b, nb, ha, hb, rfl⟩ := hx
  obtain ⟨c, d, nd, hc, hd, rfl⟩ := hy
  refine ⟨a * d + b * c, b * d, mul_ne_zero nb nd, ?_, ?_, ?_⟩
  · rw [pow_succ, mul_two]
    exact (abs_add_le _ _).trans (add_le_add (product ha hd) (product hb hc))
  · exact (product hb hd).trans (pow_le_pow_right₀ (by decide) (Nat.le_succ _))
  · push_cast
    rw [div_add_div _ _ (Int.cast_ne_zero.mpr nb) (Int.cast_ne_zero.mpr nd)]

theorem sub (hx : Small L x) (hy : Small H y) : Small (L + H + 1) (x - y) := by
  rw [sub_eq_add_neg]
  exact hx.add hy.neg

theorem sum (s : Finset V) {f : V → ℚ} (h : ∀ i ∈ s, Small L (f i)) :
    Small (s.card * (L+1)) (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => rw [sum_empty]; exact zero _
  | @insert a s ha ih =>
    rw [card_insert_of_notMem ha, sum_insert ha, add_comm (f a), Nat.add_mul, one_mul,
      ← Nat.add_assoc]
    exact (ih fun i hi => h i (mem_insert_of_mem hi)).add (h a (mem_insert_self _ _))

theorem sum_all [Fintype V] {f : V → ℚ} (h : ∀ i, Small L (f i)) :
    Small (Fintype.card V * (L+1)) (∑ i, f i) := by
  simpa using sum univ fun i _ => h i

theorem matrix_mul [Fintype V] {A : Matrix J V ℚ} {B : Matrix V K ℚ}
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small H (B i j)) (i : J) (j : K) :
    Small (Fintype.card V * (L+H+1)) ((A * B) i j) :=
  sum_all fun k => (ha i k).mul (hb k j)

private theorem prod_bound (s : Finset J) {f : J → ℤ} (h : ∀ i, |f i| ≤ 2^L) :
    |∏ i ∈ s, f i| ≤ ∏ _ ∈ s, (2 : ℤ)^L := by
  rw [Finset.abs_prod]
  exact prod_le_prod₀ (fun _ _ => abs_nonneg _) fun i _ => h i

/-- Clearing denominators of an entire table takes at most the sum
of the bounds on their exponents. -/
theorem clear [Fintype J] {f : J → ℚ} (h : ∀ i, Small L (f i)) :
    ∃ (d : ℤ) (g : J → ℤ), d ≠ 0 ∧ |d| ≤ 2^(L * Fintype.card J) ∧
      (∀ i, |g i| ≤ 2^(L * Fintype.card J)) ∧ ∀ i, (g i : ℚ) = d * f i := by
  classical
  choose a b ne ha hb eq using h
  let g (i : J) := (∏ j ∈ univ.erase i, b j) * a i
  refine ⟨∏ i, b i, g, prod_ne_zero_iff.mpr fun i _ => ne i, ?_, fun i => ?_, fun i => ?_⟩
  · simpa [pow_mul] using prod_bound univ hb
  · have e : (2 : ℤ)^(L * Fintype.card J) = ∏ _ : J, (2 : ℤ)^L := by simp [pow_mul]
    rw [e, ← prod_erase_mul _ _ (mem_univ i), show g i = _ from rfl, abs_mul]
    exact mul_le_mul (prod_bound _ hb) (ha i) (abs_nonneg _) (by positivity)
  · rw [eq, ← prod_erase_mul _ _ (mem_univ i)]
    unfold g
    push_cast
    field_simp [ne i]

end Small

/-- An exponent bounding the numerator and denominator of an order-`n`
determinant of rationals of size `L`. -/
def detBits (n L : ℕ) := n*n + L*(n*n)*n

variable [Fintype V] [DecidableEq V]

theorem Small.det {A : Matrix V V ℚ} (h : ∀ i j, Small L (A i j)) :
    Small (detBits (Fintype.card V) L) A.det := by
  let n := Fintype.card V
  obtain ⟨d, g, ne, hd, hg, eq⟩ := Small.clear (J := V × V) fun p => h p.1 p.2
  rw [Fintype.card_prod] at hd hg
  let C : Matrix V V ℤ := of fun i j => g (i,j)
  have eq' : (C.map fun z => (z : ℚ)) = (d : ℚ) • A := by
    ext i j
    exact eq (i,j)
  refine ⟨C.det, d^n, pow_ne_zero _ ne, ?_, ?_, ?_⟩
  · have hf : (n.factorial : ℤ) ≤ 2^(n*n) := by
      have t := n.factorial_le_pow.trans (Nat.pow_le_pow_left n.lt_two_pow_self.le n)
      rw [← pow_mul] at t
      exact_mod_cast t
    rw [detBits, pow_add]
    exact (minor_bound C _ (fun i j => hg (i,j))).trans
      (mul_le_mul_of_nonneg_right hf (by positivity))
  · rw [abs_pow]
    have ht := pow_le_pow_left₀ (abs_nonneg _) hd n
    rw [← pow_mul] at ht
    exact ht.trans (pow_le_pow_right₀ (by decide) (Nat.le_add_left _ _))
  · rw [Int.cast_det, eq', det_smul, Int.cast_pow, mul_div_cancel_left₀]
    exact pow_ne_zero _ (Int.cast_ne_zero.mpr ne)

/-- Cramer's rule uses two determinants per coordinate. -/
def solveBits (n L : ℕ) := detBits n L + detBits n L

private theorem small_cramer {A : Matrix V V ℚ} {b z : V → ℚ}
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i))
    (hu : A.det ≠ 0) (hz : A *ᵥ z = b) (i : V) :
    Small (solveBits (Fintype.card V) L) (z i) := by
  have hc : A.cramer b = A.det • z := by
    rw [cramer_eq_adjugate_mulVec, ← hz, mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec]
  have he : z i = (A.updateCol i b).det / A.det := by
    rw [← cramer_apply, hc, Pi.smul_apply, smul_eq_mul, mul_div_cancel_left₀ _ hu]
  rw [he]
  refine (Small.det ?_).div (Small.det ha)
  intro j k
  rw [updateCol_apply]
  split
  · exact hb j
  · exact ha j k

variable [Fintype J]

private theorem small_tight {A : Matrix J V ℚ} {b : J → ℚ} {z : V → ℚ}
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i))
    (ht : ∀ v : V → ℚ, (∀ j, (A *ᵥ z) j = b j → (A *ᵥ v) j = 0) → v = 0) :
    ∀ i, Small (solveBits (Fintype.card V) L) (z i) := by
  classical
  let Z := {j : J // (A *ᵥ z) j = b j}
  let B : Matrix V Z ℚ := of fun i j => A j.val i
  have hB : LinearIndependent ℚ B.row := by
    rw [← Matrix.vecMul_injective_iff]
    intro v w hvw
    apply sub_eq_zero.mp
    refine ht _ fun j hj => ?_
    have eq := congrFun hvw (⟨j,hj⟩ : Z)
    change v ⬝ᵥ (fun i => A j i) = w ⬝ᵥ (fun i => A j i) at eq
    rw [mulVec_sub, Pi.sub_apply, sub_eq_zero, mulVec, mulVec, dotProduct_comm,
      dotProduct_comm _ w]
    exact eq
  obtain ⟨I, f, hf, hs, hi⟩ := exists_linearIndependent' ℚ B.col
  let : Finite I := Finite.of_injective f hf
  let := Fintype.ofFinite I
  have he : Fintype.card V = Fintype.card I := by
    rw [← hB.rank_matrix, Matrix.rank_eq_finrank_span_cols, ← hs,
      linearIndependent_iff_card_eq_finrank_span.mp hi, Set.finrank]
  let e := Fintype.equivOfCardEq he
  let σ (i : V) := f (e i)
  let F : Matrix V V ℚ := of fun i j => A (σ j).val i
  have hu : F.det ≠ 0 := ((Matrix.isUnit_iff_isUnit_det F).mp
    (Matrix.linearIndependent_col_iff_isUnit.mp (hi.comp e e.injective))).ne_zero
  exact small_cramer (A := Fᵀ) (b := fun i => b (σ i).val)
    (fun i j => ha (σ i).val j) (fun i => hb (σ i).val) (by rwa [det_transpose])
    (funext fun i => (σ i).property)

omit [Fintype V] [DecidableEq V] in
private theorem first_hit (r v : J → ℚ) (hne : ∃ j, v j ≠ 0) :
    ∃ t : ℚ, (∀ j, |t * v j| ≤ |r j|) ∧ ∃ k, v k ≠ 0 ∧ r k = t * v k := by
  obtain ⟨j, hj⟩ := hne
  obtain ⟨k, hk, least⟩ := exists_min_image (univ.filter fun i => v i ≠ 0)
    (fun i => |r i / v i|) ⟨j, mem_filter.mpr ⟨mem_univ _, hj⟩⟩
  have hv := (mem_filter.mp hk).2
  refine ⟨r k / v k, fun i => ?_, k, hv, (div_mul_cancel₀ _ hv).symm⟩
  by_cases hi : v i = 0
  · simp [hi]
  have bound := least i (mem_filter.mpr ⟨mem_univ _, hi⟩)
  rw [abs_mul]
  exact (le_div_iff₀ (abs_pos.mpr hi)).mp (by rwa [← abs_div])

/-- A rational point of bounded size preserves all weak linear inequalities
satisfied by the original point. Include coordinate hyperplanes to ensure
that a maximum set of tight rows determines the new point uniquely. -/
theorem small_point {A : Matrix J V ℚ} {b : J → ℚ}
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i, Small L (b i)) (x : V → ℚ) :
    ∃ z : V → ℚ, (∀ i, Small (solveBits (Fintype.card V) L) (z i)) ∧
      ∀ j, (b j ≤ (A *ᵥ x) j → b j ≤ (A *ᵥ z) j) ∧
        ((A *ᵥ x) j ≤ b j → (A *ᵥ z) j ≤ b j) := by
  classical
  let M := fromRows A (1 : Matrix V V ℚ)
  let c := Sum.elim b (0 : V → ℚ)
  let r (z : V → ℚ) := M *ᵥ z - c
  let nz (z : V → ℚ) := univ.filter fun j => r z j ≠ 0
  let ok (z : V → ℚ) := ∀ j, (0 ≤ r x j → 0 ≤ r z j) ∧ (r x j ≤ 0 → r z j ≤ 0)
  have hex : ∃ n, ∃ z, ok z ∧ (nz z).card = n := ⟨_, x, fun _ => ⟨id, id⟩, rfl⟩
  obtain ⟨z, hz, hsize⟩ := Nat.find_spec hex
  refine ⟨z, ?_, fun j => ?_⟩
  · apply small_tight (A := M) (b := c)
    · rintro (i | i) j
      · exact ha i j
      · simp only [M, fromRows_apply_inr, Matrix.one_apply]
        split
        · exact Small.one _
        · exact Small.zero _
    · rintro (i | i)
      · exact hb i
      · exact Small.zero _
    intro d hd
    by_contra ne
    have hne : ∃ j, (M *ᵥ d) j ≠ 0 := by
      by_contra! h
      exact ne (funext fun i => by simpa [M, fromRows_mulVec] using h (.inr i))
    obtain ⟨t, ht, k, hk, hit⟩ := first_hit (r z) (M *ᵥ d) hne
    let q := z - t • d
    have step (j) : r q j = r z j - t * (M *ᵥ d) j := by
      simp only [r, q, mulVec_sub, mulVec_smul, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have keep (j) (he : r z j = 0) : r q j = 0 := by
      rw [step, he, hd j (sub_eq_zero.mp he), mul_zero, sub_zero]
    have hq : ok q := by
      intro j
      have h := ht j
      rw [step]
      constructor
      · intro h0
        rw [abs_of_nonneg ((hz j).1 h0)] at h
        exact sub_nonneg.mpr (abs_le.mp h).2
      · intro h0
        rw [abs_of_nonpos ((hz j).2 h0)] at h
        exact sub_nonpos.mpr (by simpa using (abs_le.mp h).1)
    have ss : nz q ⊂ nz z := by
      constructor
      · intro j hj
        exact mem_filter.mpr ⟨mem_univ _, mt (keep j) (mem_filter.mp hj).2⟩
      · intro sub
        have mem : k ∈ nz z := mem_filter.mpr
          ⟨mem_univ _, fun e => hk (hd k (sub_eq_zero.mp e))⟩
        exact (mem_filter.mp (sub mem)).2 (by rw [step, hit, sub_self])
    have bound : Nat.find hex ≤ (nz q).card := Nat.find_min' hex ⟨q, hq, rfl⟩
    exact (not_lt_of_ge (hsize ▸ bound)) (card_lt_card ss)
  · simpa [r, M, c, fromRows_mulVec] using hz (.inl j)

variable {A : Matrix V V ℚ} {B : Matrix V K ℚ} {C : Matrix K K ℚ}
  {s : V → ℚ} {E : Finset (V × V)}

private theorem small_scaling (hA : A.PosSemidef) (ha : ∀ i j, Small L (A i j))
    (hs : ∀ i, s i = 1 ∨ s i = -1) (hoff : ∀ i j, i ≠ j → s i * s j * A i j ≤ 0) :
    ∃ w : V → ℚ, (∀ i, Small (solveBits (Fintype.card V) L) (w i)) ∧
      (∀ i, w i ≠ 0) ∧ (∀ i j, i ≠ j → A i j * (w i * w j) ≤ 0) ∧
      ∀ i, 0 ≤ (A *ᵥ w) i * w i := by
  let D := diagonal s * A * diagonal s
  have hD : D.PosSemidef := by simpa [D] using hA.conjTranspose_mul_mul_same (diagonal s)
  have hz (i j : V) (hij : i ≠ j) : D i j ≤ 0 := by
    simpa [D, mul_diagonal, diagonal_mul, mul_assoc, mul_comm, mul_left_comm] using hoff i j hij
  obtain ⟨u, hu, hn⟩ := positive_scaling hD hz
  let t := ∑ i, (u i)⁻¹
  have ht : 0 ≤ t := Finset.sum_nonneg fun i _ => (inv_pos.mpr (hu i)).le
  have big (i : V) : 1 ≤ t * u i := by
    have hi : (u i)⁻¹ ≤ t :=
      single_le_sum (f := fun j => (u j)⁻¹) (fun j _ => (inv_pos.mpr (hu j)).le) (mem_univ i)
    exact (inv_le_iff_one_le_mul₀ (hu i)).mp hi
  let M := fromRows D (1 : Matrix V V ℚ)
  let b := Sum.elim (0 : V → ℚ) (1 : V → ℚ)
  have hm : ∀ i j, Small L (M i j) := by
    rintro (i|i) j
    · simp only [M, fromRows_apply_inl, D, mul_diagonal, diagonal_mul]
      rcases hs i with hi|hi <;> rcases hs j with hj|hj <;> simp [hi, hj, ha, (ha i j).neg]
    · simp only [M, fromRows_apply_inr, Matrix.one_apply]
      split
      · exact Small.one _
      · exact Small.zero _
  have hb : ∀ i, Small L (b i) := by
    rintro (i|i)
    · exact Small.zero _
    · exact Small.one _
  obtain ⟨v, size, ok⟩ := small_point hm hb (t • u)
  have hv (i : V) : 0 < v i := by
    have hi : b (.inr i) ≤ (M *ᵥ (t • u)) (.inr i) := by
      simpa [M, b, fromRows_mulVec] using big i
    have : 1 ≤ v i := by simpa [M, b, fromRows_mulVec] using (ok (.inr i)).1 hi
    exact zero_lt_one.trans_le this
  have hnn : 0 ≤ D *ᵥ v := by
    intro i
    have hi : b (.inl i) ≤ (M *ᵥ (t • u)) (.inl i) := by
      simpa [M, b, fromRows_mulVec, mulVec_smul] using mul_nonneg ht (hn i)
    simpa [M, b, fromRows_mulVec] using (ok (.inl i)).1 hi
  refine ⟨diagonal s *ᵥ v, fun i => ?_, fun i => ?_, fun i j hij => ?_, fun i => ?_⟩
  · rw [mulVec_diagonal]
    rcases hs i with hi|hi
    · simpa [hi] using size i
    · simpa [hi] using (size i).neg
  · rw [mulVec_diagonal]
    exact mul_ne_zero (by rcases hs i with hi|hi <;> simp [hi]) (hv i).ne'
  · rw [mulVec_diagonal, mulVec_diagonal,
      show A i j * (s i * v i * (s j * v j)) = (s i * s j * A i j) * (v i * v j) by ring]
    exact mul_nonpos_of_nonpos_of_nonneg (hoff i j hij) (mul_pos (hv i) (hv j)).le
  · have hi := hnn i
    simp only [D, ← mulVec_mulVec, Pi.zero_apply, mulVec_diagonal] at hi ⊢
    rw [← mul_assoc, mul_comm _ (s i)]
    exact mul_nonneg hi (hv i).le

variable [Fintype K]

omit [DecidableEq V] in
/-- Every solution of the cross-column equations gives the same PSD residual. -/
theorem residual_psd (hM : (fromBlocks A B Bᵀ C).PosSemidef)
    {X : Matrix V K ℚ} (hX : A * X = B) : (C - Bᵀ * X).PosSemidef := by
  obtain ⟨Y, hy, hr⟩ := schur hM
  have hA : A.PosSemidef := hM.submatrix Sum.inl
  have eq : Bᵀ * X = Bᵀ * Y := by
    rw [← hy, transpose_mul, hA.isHermitian.isSymm.eq, Matrix.mul_assoc,
      Matrix.mul_assoc, hX, hy]
  exact eq.symm ▸ hr

/-- Choose solutions of bounded size even when the private block is singular. -/
theorem small_schur (hM : (fromBlocks A B Bᵀ C).PosSemidef)
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j)) :
    ∃ X : Matrix V K ℚ, A * X = B ∧ (C - Bᵀ * X).PosSemidef ∧
      ∀ i j, Small (solveBits (Fintype.card V) L) (X i j) := by
  obtain ⟨Y, hy, _⟩ := schur hM
  have col (j : K) : ∃ x : V → ℚ, (∀ i, Small (solveBits (Fintype.card V) L) (x i)) ∧
      ∀ i, (A *ᵥ x) i = B i j := by
    obtain ⟨x, hsize, hx⟩ := small_point ha (fun i => hb i j) (fun i => Y i j)
    refine ⟨x, hsize, fun i => ?_⟩
    have he : (A *ᵥ fun i => Y i j) i = B i j := congrArg (fun T => T i j) hy
    exact le_antisymm ((hx i).2 he.le) ((hx i).1 he.ge)
  choose x hsize hx using col
  let X := Matrix.of fun i j => x j i
  have hX : A * X = B := by ext i j; exact hx j i
  exact ⟨X, hX, residual_psd hM hX, fun i j => hsize j i⟩

section Private

/-- The first term bounds the pair contributions and the second the
singleton contributions. Here `H` is the exponent for the scaling. -/
def privateBits (n L H : ℕ) := (L+(H+H)+(H+H)) + (n*(L+H+1)+H)

def pairDirection (w : V → ℚ) (e : V × V) : V → ℚ :=
  Pi.single e.1 (w e.2) - Pi.single e.2 (w e.1)

def pairTerm (A : Matrix V V ℚ) (w : V → ℚ) (e : V × V) : Matrix V V ℚ :=
  (-A e.1 e.2 / (w e.1 * w e.2)) • vecMulVec (pairDirection w e) (pairDirection w e)

def singletonTerm (A : Matrix V V ℚ) (w : V → ℚ) (i : V) : Matrix V V ℚ :=
  diagonal (Pi.single i ((A *ᵥ w) i / w i))

omit [Fintype V] in
private theorem pairDirection_zero (w : V → ℚ) (e : V × V) {i : V}
    (hi : i ∉ ({e.1,e.2} : Finset V)) : pairDirection w e i = 0 := by
  simp only [mem_insert, mem_singleton, not_or] at hi
  simp [pairDirection, hi.1, hi.2]

omit [Fintype V] in
private theorem small_pairDirection {w : V → ℚ} (hw : ∀ i, Small H (w i)) (e : V × V) (i : V) :
    Small H (pairDirection w e i) := by
  by_cases h : i = e.1
  · by_cases h' : i = e.2
    · have he : e.1 = e.2 := h.symm.trans h'
      simpa [pairDirection, he] using Small.zero H
    simpa [pairDirection, Pi.single_apply, h, h', show e.1 ≠ e.2 from h ▸ h'] using hw e.2
  by_cases h' : i = e.2
  · simpa [pairDirection, Pi.single_apply, h, h', show e.2 ≠ e.1 from h' ▸ h] using (hw e.1).neg
  rw [pairDirection_zero w e (by simp [h,h'] : i ∉ ({e.1,e.2} : Finset V))]
  exact Small.zero _

omit [Fintype V] in
private theorem offdiag_pairs (hs : A.IsSymm) (hE : Pattern A E)
    {w : V → ℚ} (hw : ∀ i, w i ≠ 0) (i j : V) (hij : i ≠ j) :
    (∑ e ∈ E, pairTerm A w e) i j = A i j := by
  have value (e : V × V) : pairTerm A w e i j =
      (if e = (i,j) then A i j else 0) + (if e = (j,i) then A i j else 0) := by
    by_cases h : e = (i,j)
    · subst e
      simp [pairTerm, pairDirection, vecMulVec_apply, hij, hij.symm]
      field_simp [hw]
    rw [ite_eq_right h, zero_add]
    by_cases h' : e = (j,i)
    · subst e
      simp [pairTerm, pairDirection, vecMulVec_apply, hij, hij.symm, hs.apply i j]
      field_simp [hw]
    rw [ite_eq_right h']
    by_cases hi : i ∈ ({e.1, e.2} : Finset V)
    · have hj : j ∉ ({e.1,e.2} : Finset V) := by
        intro hj
        rcases e with ⟨a,b⟩
        simp only [mem_insert, mem_singleton] at hi hj
        rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;> contradiction
      simp [pairTerm, vecMulVec_apply, pairDirection_zero w e hj]
    simp [pairTerm, vecMulVec_apply, pairDirection_zero w e hi]
  rw [Matrix.sum_apply]
  simp_rw [value]
  rw [sum_add_distrib, sum_ite_eq', sum_ite_eq']
  by_cases h : (i,j) ∈ E
  · rw [ite_eq_left h, ite_eq_right (hE.simple i j h).2, add_zero]
  rw [ite_eq_right h, zero_add]
  exact ite_eq_left_iff.mpr fun h' => (hE.sparse i j hij h h').symm

/-- A nonnegative diagonal remains after the pair terms. Its entries
are ratios of a row applied to the scaling and a scaling coordinate,
so their size bound does not depend on the number of edges. -/
private theorem small_private (hA : A.PosSemidef) (hE : Pattern A E)
    (ha : ∀ i j, Small L (A i j)) {w : V → ℚ}
    (hsize : ∀ i, Small H (w i)) (hw : ∀ i, w i ≠ 0)
    (hoff : ∀ i j, i ≠ j → A i j * (w i * w j) ≤ 0)
    (hp : ∀ i, 0 ≤ (A *ᵥ w) i * w i) :
    let P := pairTerm A w
    let Q := singletonTerm A w
    (∀ e ∈ E, (P e).PosSemidef ∧ (∀ i ∉ ({e.1,e.2} : Finset V), ∀ j, P e i j = 0) ∧
      ∀ i j, Small (privateBits (Fintype.card V) L H) (P e i j)) ∧
    (∀ v, (Q v).PosSemidef ∧ (∀ i ∉ ({v} : Finset V), ∀ j, Q v i j = 0) ∧
      ∀ i j, Small (privateBits (Fintype.card V) L H) (Q v i j)) ∧
    A = (∑ e ∈ E, P e) + ∑ i, Q i := by
  let P := pairTerm A w
  let D := A - ∑ e ∈ E, P e
  let Q (i : V) := diagonal (Pi.single i (D i i))
  have hd (i j : V) (hij : i ≠ j) : D i j = 0 :=
    sub_eq_zero.mpr (offdiag_pairs hA.isHermitian.isSymm hE hw i j hij).symm
  have annihilate (e : V × V) : P e *ᵥ w = 0 := by
    have hz : pairDirection w e ⬝ᵥ w = 0 := by
      rw [pairDirection, sub_dotProduct, single_dotProduct, single_dotProduct, mul_comm, sub_self]
    rw [show P e = pairTerm A w e from rfl, pairTerm, smul_mulVec, vecMulVec_mulVec, hz,
      MulOpposite.op_zero, zero_smul, smul_zero]
  have ratio (i : V) : D i i = (A *ᵥ w) i / w i := by
    have hD : D *ᵥ w = A *ᵥ w := by simp [D, sub_mulVec, sum_mulVec, annihilate]
    rw [eq_div_iff (hw i), ← hD, mulVec, dotProduct]
    symm
    apply sum_eq_single_of_mem i (mem_univ _)
    exact fun j _ hji => by simp [hd i j hji.symm]
  have heq : singletonTerm A w = Q := by
    funext i
    simp only [singletonTerm, Q, ratio]
  dsimp only
  rw [heq]
  refine ⟨?_, fun v => ?_, ?_⟩
  · rintro ⟨i,j⟩ he
    refine ⟨?_, fun k hk l => ?_, fun k l => ?_⟩
    · have hv : (vecMulVec (pairDirection w (i,j)) (pairDirection w (i,j))).PosSemidef := by
        simpa using posSemidef_vecMulVec_self_star (pairDirection w (i,j))
      apply hv.smul
      change 0 ≤ -A i j / (w i * w j)
      rw [show -A i j / (w i * w j) = -(A i j * (w i * w j)) / (w i * w j)^2 by
        field_simp [hw]]
      exact div_nonneg (neg_nonneg.mpr (hoff i j (hE.simple i j he).1)) (sq_nonneg _)
    · simp [pairTerm, vecMulVec_apply, pairDirection_zero w (i,j) hk]
    · exact (((ha i j).neg.div ((hsize i).mul (hsize j))).mul
        ((small_pairDirection hsize (i,j) k).mul (small_pairDirection hsize (i,j) l))).mono
          (Nat.le_add_right _ _)
  · have hnn : 0 ≤ D v v := by
      rw [ratio, div_eq_mul_inv, ← mul_inv_cancel_right₀ (hw v) ((A *ᵥ w) v),
        mul_assoc, ← sq]
      exact mul_nonneg (hp v) (sq_nonneg _)
    have hsmall : Small (privateBits (Fintype.card V) L H) (D v v) := by
      rw [ratio]
      exact ((Small.sum_all fun i => (ha v i).mul (hsize i)).div (hsize v)).mono
        (Nat.le_add_left _ _)
    refine ⟨?_, fun i hi j => ?_, fun i j => ?_⟩
    · apply posSemidef_diagonal_iff.mpr
      intro i
      rw [Pi.single_apply]
      split
      · exact hnn
      · exact le_rfl
    · simp only [mem_singleton] at hi
      simp [Q, diagonal_apply, hi]
    · simp only [Q, diagonal_apply, Pi.single_apply]
      split_ifs <;> first | exact hsmall | exact Small.zero _
  · have hsum : ∑ i, Q i = D := by
      ext i j
      by_cases hij : i = j
      · subst j
        simp [Q, Matrix.sum_apply, Pi.single_apply]
      · simp [Q, Matrix.sum_apply, hij, hd i j hij]
    rw [hsum]
    exact (add_sub_cancel _ A).symm

end Private

/-- The two terms bound the entries of a bordered private summand and
of the Schur residual. This polynomial depends only on the private order
and the input exponent, even for a core of arbitrary size. -/
def entryBits (n L H : ℕ) :=
  let P := privateBits n L H
  n*(n*(H+P+1)+H+1) + (L+n*(L+H+1)+1)

def blockBits (n L : ℕ) := entryBits n L (solveBits n L)

def borderTerm (X : Matrix V K ℚ) (T : Matrix V V ℚ) :=
  (fromCols (1 : Matrix V V ℚ) X)ᵀ * T * fromCols (1 : Matrix V V ℚ) X

omit [Fintype K] in
private theorem border_eq (X : Matrix V K ℚ) (T : Matrix V V ℚ) :
    borderTerm X T = fromBlocks T (T * X) (Xᵀ * T) (Xᵀ * T * X) := by
  rw [borderTerm, transpose_fromCols, fromRows_mul, fromRows_mul_fromCols]
  simp

private theorem small_border {X : Matrix V K ℚ}
    (hx : ∀ i j, Small H (X i j))
    {S : Finset V} {T : Matrix V V ℚ}
    (hT : T.PosSemidef ∧ (∀ i ∉ S, ∀ j, T i j = 0) ∧
      ∀ i j, Small (privateBits (Fintype.card V) L H) (T i j)) :
    Block S (borderTerm X T) ∧ ∀ i j, Small (entryBits (Fintype.card V) L H) (borderTerm X T i j) := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rw [borderTerm, ← conjTranspose_eq_transpose_of_trivial]
    exact hT.1.conjTranspose_mul_mul_same _
  · rw [border_eq]
    rintro i hi (j | j)
    · exact hT.2.1 i hi j
    · simp [mul_apply, hT.2.1 i hi]
  · let U := fromCols (1 : Matrix V V ℚ) X
    have hu : ∀ i j, Small H (U i j) := by
      rintro i (j|j)
      · simp only [U, fromCols_apply_inl, Matrix.one_apply]
        split
        · exact Small.one _
        · exact Small.zero _
      · exact hx i j
    have ht : ∀ i j, Small H (Uᵀ i j) := fun i j => hu j i
    intro i j
    exact (Small.matrix_mul (Small.matrix_mul ht hT.2.2) hu i j).mono (Nat.le_add_right _ _)

variable [DecidableEq K]

/-- The summands before restriction to their supports. -/
def terms (E : Finset (V × V)) (A : Matrix V V ℚ) (B : Matrix V K ℚ) (C : Matrix K K ℚ)
    (w : V → ℚ) (X : Matrix V K ℚ) : Label E → Matrix (V ⊕ K) (V ⊕ K) ℚ :=
  Sum.elim (Sum.elim (fun e => borderTerm X (pairTerm A w e.val))
    (fun i => borderTerm X (singletonTerm A w i)))
    (fun _ => fromBlocks 0 0 0 (C - Bᵀ * X))

def restrictBlock (S : Finset V) (M : Matrix (V ⊕ K) (V ⊕ K) ℚ) :=
  M.submatrix (Sum.map (Subtype.val : ↥S → V) id) (Sum.map (Subtype.val : ↥S → V) id)

private theorem small_selector {S : Finset V} {M : Matrix (V ⊕ K) (V ⊕ K) ℚ}
    (h : Block S M ∧ ∀ i j, Small H (M i j)) :
    let Z := restrictBlock S M
    Z.PosSemidef ∧ (∀ i j, Small H (Z i j)) ∧ M = (selector S)ᵀ * Z * selector S := by
  obtain ⟨Z, hp, eq⟩ := (block_iff_selector S).mp h.1
  let idx : ↥S ⊕ K → V ⊕ K := Sum.map Subtype.val id
  have inj : Function.Injective idx := Subtype.val_injective.sumMap Function.injective_id
  have sel (p q : ↥S ⊕ K) :
      selector (R := ℚ) S p (idx q) = if p = q then 1 else 0 := by
    change (if idx p = idx q then _ else _) = _
    simp only [inj.eq_iff]
  have he : restrictBlock S M = Z := by
    ext i j
    change M (idx i) (idx j) = Z i j
    rw [eq, mul_apply]
    simp [sel, Matrix.mul_apply]
  exact ⟨he.symm ▸ hp, fun i j => h.2 _ _, by rw [he, eq]⟩

/-- Certify the exact blocks computed from any scaling and cross-column solution
with the required properties. No uniqueness assumption on the solution is needed. -/
theorem explicit_assembly (hM : (fromBlocks A B Bᵀ C).PosSemidef) (hE : Pattern A E)
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j))
    (hc : ∀ i j, Small L (C i j))
    {w : V → ℚ} (size : ∀ i, Small H (w i)) (hw : ∀ i, w i ≠ 0)
    (ho : ∀ i j, i ≠ j → A i j * (w i * w j) ≤ 0) (hn : ∀ i, 0 ≤ (A *ᵥ w) i * w i)
    {X : Matrix V K ℚ} (hX : A * X = B) (hx : ∀ i j, Small H (X i j)) :
    let Z := fun b => restrictBlock (support E b) (terms E A B C w X b)
    (∀ b, (Z b).PosSemidef ∧ ∀ i j, Small (entryBits (Fintype.card V) L H) (Z b i j)) ∧
      fromBlocks A B Bᵀ C = ∑ b, (selector (support E b))ᵀ * Z b * selector (support E b) := by
  have hA : A.PosSemidef := hM.submatrix Sum.inl
  let P := pairTerm A w
  let Q := singletonTerm A w
  obtain ⟨hp,hq,hpriv⟩ := small_private hA hE ha size hw ho hn
  have hr := residual_psd hM hX
  let D := fromBlocks (0 : Matrix V V ℚ) 0 0 (C - Bᵀ * X)
  have hd : Block ∅ D ∧ ∀ i j, Small (entryBits (Fintype.card V) L H) (D i j) := by
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · have h := hr.conjTranspose_mul_mul_same (fromCols (0 : Matrix K V ℚ) (1 : Matrix K K ℚ))
      rw [conjTranspose_eq_transpose_of_trivial, transpose_fromCols, fromRows_mul,
        fromRows_mul_fromCols] at h
      simpa [D] using h
    · rintro i _ (j | j) <;> rfl
    · rintro (i|i) (j|j) <;> try exact Small.zero _
      have hbt : ∀ i j, Small L (Bᵀ i j) := fun i j => hb j i
      exact ((hc i j).sub (Small.matrix_mul hbt hx i j)).mono (Nat.le_add_left _ _)
  let T : Label E → Matrix (V ⊕ K) (V ⊕ K) ℚ :=
    Sum.elim (Sum.elim (fun e => borderTerm X (P e.val)) (fun i => borderTerm X (Q i))) (fun _ => D)
  have ht (b : Label E) :
      Block (support E b) (T b) ∧ ∀ i j, Small (entryBits (Fintype.card V) L H) (T b i j) := by
    rcases b with ((e | i) | u)
    · exact small_border hx (hp e.val e.property)
    · exact small_border hx (hq i)
    · exact hd
  have sel (b : Label E) := small_selector (ht b)
  refine ⟨fun b => ⟨(sel b).1, (sel b).2.1⟩, ?_⟩
  have eq (b : Label E) := (sel b).2.2
  change fromBlocks A B Bᵀ C = ∑ b : Label E, (selector (support E b))ᵀ *
    restrictBlock (support E b) (T b) * selector (support E b)
  have hsum : borderTerm X A = (∑ e ∈ E, borderTerm X (P e)) + ∑ i, borderTerm X (Q i) := by
    rw [hpriv]
    unfold P Q
    simp only [borderTerm, Matrix.mul_add, Matrix.add_mul, Matrix.mul_sum, Matrix.sum_mul]
  have cross : Xᵀ * A = Bᵀ := by rw [← hX, transpose_mul, hA.isHermitian.isSymm.eq]
  simp_rw [← eq]
  rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
  simp only [T, Sum.elim_inl, Sum.elim_inr, Finset.univ_eq_attach, Fintype.sum_unique,
    E.sum_attach (fun e => borderTerm X (P e)), ← hsum, border_eq X A, cross, hX]
  unfold D
  rw [fromBlocks_add, add_zero, add_zero, add_zero, add_sub_cancel]

/-- Polynomial-size rational witnesses on exactly the selector supports of
`assembly`, including when the private block is singular. -/
theorem small_assembly (hM : (fromBlocks A B Bᵀ C).PosSemidef)
    (hE : Pattern A E) (hs : ∀ i, s i = 1 ∨ s i = -1)
    (hoff : ∀ i j, i ≠ j → s i * s j * A i j ≤ 0)
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j))
    (hc : ∀ i j, Small L (C i j)) :
    ∃ Z : (b : Label E) → Matrix (↥(support E b) ⊕ K) (↥(support E b) ⊕ K) ℚ,
      (∀ b, (Z b).PosSemidef ∧ ∀ i j, Small (blockBits (Fintype.card V) L) (Z b i j)) ∧
      fromBlocks A B Bᵀ C = ∑ b, (selector (support E b))ᵀ * Z b * selector (support E b) := by
  have hA : A.PosSemidef := hM.submatrix Sum.inl
  obtain ⟨w, size, hw, ho, hn⟩ := small_scaling hA ha hs hoff
  obtain ⟨X,hX,_,hx⟩ := small_schur hM ha hb
  exact ⟨_, explicit_assembly hM hE ha hb hc size hw ho hn hX hx⟩

omit [DecidableEq K] in
/-- Total number of entries when each block is stored as a full square matrix. -/
theorem entry_count (E : Finset (V × V)) :
    (∑ b : Label E, (Fintype.card (↥(support E b) ⊕ K))^2) ≤
      (E.card + Fintype.card V + 1) * (Fintype.card K + 2)^2 := by
  calc
    _ ≤ ∑ _ : Label E, (Fintype.card K + 2)^2 :=
      sum_le_sum fun b _ => Nat.pow_le_pow_left (block_order E b) _
    _ = _ := by simp

omit [DecidableEq V] in
/-- Positive semidefiniteness of a rational matrix is unchanged when
directions in the quadratic form range over all real vectors. -/
theorem cast_posSemidef_iff (A : Matrix V V ℚ) :
    (A.map (Rat.cast : ℚ → ℝ)).PosSemidef ↔ A.PosSemidef := by
  let v (x : V → ℚ) : V → ℝ := fun i => x i
  let R := A.map (Rat.cast : ℚ → ℝ)
  have eq (x : V → ℚ) :
      ((star x ⬝ᵥ A *ᵥ x : ℚ) : ℝ) = star (v x) ⬝ᵥ R *ᵥ v x := by
    simp [v, R, star_trivial, mulVec, dotProduct]
  constructor
  · intro h
    apply PosSemidef.of_dotProduct_mulVec_nonneg
    · ext i j
      apply Rat.cast_injective (α := ℝ)
      simpa using congrArg (fun M => M i j) h.isHermitian.eq
    · intro x
      rw [← Rat.cast_nonneg (K := ℝ), eq]
      exact h.dotProduct_mulVec_nonneg _
  · intro h
    apply PosSemidef.of_dotProduct_mulVec_nonneg
    · ext i j
      simp [h.isHermitian.isSymm.apply i j]
    · intro x
      have dense : DenseRange v :=
        DenseRange.piMap (f := fun _ : V => (Rat.cast : ℚ → ℝ)) (fun _ => Rat.denseRange_cast)
      refine dense.induction_on (p := fun y => 0 ≤ star y ⬝ᵥ R *ᵥ y) x ?_ ?_
      · apply isClosed_le continuous_const
        simp only [star_trivial, mulVec, dotProduct]
        exact continuous_finsetSum _ fun i _ => (continuous_apply i).mul
          (continuous_finsetSum _ fun j _ => continuous_const.mul (continuous_apply j))
      · intro y
        rw [← eq]
        exact Rat.cast_nonneg.mpr (h.dotProduct_mulVec_nonneg y)

/-- In a real PSD row with rational data, the exact selector equality
can use rational blocks of polynomial size. The PSD tests on both sides
are over the reals. -/
theorem real_assembly (hE : Pattern A E) (hs : ∀ i, s i = 1 ∨ s i = -1)
    (hoff : ∀ i j, i ≠ j → s i * s j * A i j ≤ 0)
    (ha : ∀ i j, Small L (A i j)) (hb : ∀ i j, Small L (B i j))
    (hc : ∀ i j, Small L (C i j)) :
    ((fromBlocks A B Bᵀ C).map (Rat.cast : ℚ → ℝ)).PosSemidef ↔
    ∃ Z : (b : Label E) → Matrix (↥(support E b) ⊕ K) (↥(support E b) ⊕ K) ℚ,
      (∀ b, ((Z b).map (Rat.cast : ℚ → ℝ)).PosSemidef ∧
        ∀ i j, Small (blockBits (Fintype.card V) L) (Z b i j)) ∧
      (fromBlocks A B Bᵀ C).map (Rat.cast : ℚ → ℝ) =
        ∑ b, (selector (support E b))ᵀ * (Z b).map (Rat.cast : ℚ → ℝ) * selector (support E b) := by
  constructor
  · intro hM
    obtain ⟨Z, hz, eq⟩ := small_assembly ((cast_posSemidef_iff _).mp hM) hE hs hoff ha hb hc
    refine ⟨Z, fun b => ⟨(cast_posSemidef_iff _).mpr (hz b).1, (hz b).2⟩, ?_⟩
    rw [eq]
    ext i j
    have sel (S : Finset V) (p : ↥S ⊕ K) (j : V ⊕ K) :
        ((selector (R := ℚ) S p j : ℚ) : ℝ) = selector S p j := by
      simp only [selector, of_apply]
      split <;> simp
    simp only [Matrix.map_apply, Matrix.sum_apply, mul_apply, transpose_apply,
      Rat.cast_sum, Rat.cast_mul, sel]
  · rintro ⟨Z, hz, eq⟩
    rw [eq]
    apply posSemidef_sum
    intro b _
    rw [← conjTranspose_eq_transpose_of_trivial]
    exact (hz b).1.conjTranspose_mul_mul_same _

end Minlp.BorderedZ
