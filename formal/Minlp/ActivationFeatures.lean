module

public import Minlp.ActivationCovers
public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.Data.Rat.BigOperators

@[expose] public section

/-!
# Recognition of signed activation features

For the supplied core and block partition in
`report/theory/indicator-activation-covers/method.tex`, let `D` be the
negative of the core-to-private block. Its columns are indexed by a
private block and a coordinate in that block. The rank and column
tests characterize the existence of shared rational features in every
dimension, in particular in the plane.
-/

noncomputable section
namespace Minlp.ActivationFeatures
open Matrix Finset
open scoped Classical

variable {C B : Type*} {J : B → Type*}
variable (D : Matrix C (Σ b, J b) ℚ)

/-- A zero block, or nonnegative multiples of one nonzero column. -/
def ColumnTest (b : B) : Prop :=
  (∀ j, D.col ⟨b,j⟩ = 0) ∨
  ∃ i, D.col ⟨b,i⟩ ≠ 0 ∧ ∀ j, ∃ a : ℚ, 0 ≤ a ∧ D.col ⟨b,j⟩ = a • D.col ⟨b,i⟩

/-- The factorization D_b = Tᵀ v_b a_bᵀ, with unrestricted signed directions. -/
structure Features (d : ℕ) where
  T : Matrix (Fin d) C ℚ
  v : B → Fin d → ℚ
  a : ∀ b, J b → ℚ
  nonneg : ∀ b j, 0 ≤ a b j
  column : ∀ b j, D.col ⟨b,j⟩ = a b j • (Tᵀ *ᵥ v b)

variable {D} {d : ℕ}

/-- In any feature representation one may choose *any* nonzero column
of the block as a pivot. -/
theorem Features.multiple (f : Features D d) (b : B) (i : J b) (hi : D.col ⟨b,i⟩ ≠ 0)
    (j : J b) :
    0 ≤ f.a b j / f.a b i ∧ D.col ⟨b,j⟩ = (f.a b j / f.a b i) • D.col ⟨b,i⟩ := by
  have nz : f.a b i ≠ 0 := fun e => hi (by rw [f.column, e, zero_smul])
  refine ⟨div_nonneg (f.nonneg b j) (f.nonneg b i), ?_⟩
  rw [f.column, f.column, smul_smul, div_mul_cancel₀ _ nz]

theorem Features.columnTest (f : Features D d) (b : B) : ColumnTest D b := by
  by_cases z : ∀ j, D.col ⟨b,j⟩ = 0
  · exact .inl z
  obtain ⟨i,hi⟩ := not_forall.mp z
  exact .inr ⟨i,hi,fun j => ⟨_, f.multiple b i hi j⟩⟩

/-- A single nonzero pivot entry suffices to recover and check a multiplier. -/
theorem pivot_iff {x y : C → ℚ} {k : C} (hk : x k ≠ 0) :
    (∃ a : ℚ, 0 ≤ a ∧ y = a • x) ↔ 0 ≤ y k / x k ∧ y = (y k / x k) • x := by
  constructor
  · rintro ⟨a,ha,rfl⟩
    rw [Pi.smul_apply, smul_eq_mul, mul_div_cancel_right₀ _ hk]
    exact ⟨ha,rfl⟩
  · exact fun h => ⟨_,h⟩

theorem Features.matrix_eq (f : Features D d) :
    D = f.Tᵀ * Matrix.of (fun k p => f.a p.1 p.2 * f.v p.1 k) := by
  ext i p
  have e := congrFun (f.column p.1 p.2) i
  simpa only [Matrix.col_apply, Pi.smul_apply, smul_eq_mul, Matrix.mulVec,
    dotProduct, Matrix.mul_apply, Matrix.of_apply, mul_sum, mul_left_comm (f.a p.1 p.2)] using e

variable [Fintype B] [∀ b, Fintype (J b)]

theorem Features.rank_le (f : Features D d) : D.rank ≤ d := by
  rw [f.matrix_eq]
  exact (rank_mul_le_left _ _).trans (rank_le_card_width f.Tᵀ |>.trans_eq (Fintype.card_fin _))

omit [Fintype B] [∀ b, Fintype (J b)] in
/-- One vector of the column space per block. An empty or zero block
uses the zero vector and all of its multipliers are zero. -/
theorem ColumnTest.extract {b : B} (test : ColumnTest D b) :
    ∃ (z : Submodule.span ℚ (Set.range D.col)) (a : J b → ℚ),
      (∀ j, 0 ≤ a j) ∧ (∀ j, D.col ⟨b,j⟩ = a j • z.val) ∧
      (∀ j, D.col ⟨b,j⟩ = 0 → a j = 0) ∧ ((∀ j, D.col ⟨b,j⟩ = 0) → z = 0) := by
  rcases test with zero | ⟨i,hi,mul⟩
  · exact ⟨0, 0, fun _ => le_rfl, fun j => by simp [zero j], fun _ _ => rfl, fun _ => rfl⟩
  · choose a ha he using mul
    refine ⟨⟨D.col ⟨b,i⟩,Submodule.subset_span ⟨_,rfl⟩⟩, a, ha, he, ?_, fun h => (hi (h i)).elim⟩
    intro j hj
    rw [he j] at hj
    exact (smul_eq_zero.mp hj).resolve_right hi

omit [Fintype B] [∀ b, Fintype (J b)] in
/-- For a nonzero block the test reduces to rational comparisons and
equalities, using any nonzero entry in any column of that block. -/
theorem columnTest_iff {b : B} {i : J b} {k : C} (nz : D k ⟨b,i⟩ ≠ 0) :
    ColumnTest D b ↔
      ∀ j, 0 ≤ D k ⟨b,j⟩ / D k ⟨b,i⟩ ∧
        D.col ⟨b,j⟩ = (D k ⟨b,j⟩ / D k ⟨b,i⟩) • D.col ⟨b,i⟩ := by
  have ne : D.col ⟨b,i⟩ ≠ 0 := fun h => nz (congrFun h k)
  constructor
  · intro test j
    obtain ⟨z,a,ha,e,_⟩ := test.extract
    have hi : a i ≠ 0 := fun h => ne (by rw [e i, h, zero_smul])
    refine (pivot_iff (x := D.col ⟨b,i⟩) (y := D.col ⟨b,j⟩) (k := k) nz).mp
      ⟨a j / a i, div_nonneg (ha j) (ha i), ?_⟩
    rw [e j, e i, smul_smul, div_mul_cancel₀ _ hi]
  · exact fun h => .inr ⟨i,ne,fun j => ⟨_, h j⟩⟩

omit [Fintype B] [∀ b, Fintype (J b)] in
/-- Construct the feature rows by transposing any supplied rational
column-space basis. This also records the normalization at zero. -/
theorem from_basis (test : ∀ b, ColumnTest D b)
    (basis : Module.Basis (Fin d) ℚ (Submodule.span ℚ (Set.range D.col))) :
    ∃ f : Features D d, (∀ i, f.T i = (basis i).val) ∧
      (∀ b j, D.col ⟨b,j⟩ = 0 → f.a b j = 0) ∧
      (∀ b, (∀ j, D.col ⟨b,j⟩ = 0) → f.v b = 0) := by
  choose z a ha he hz hv using fun b => (test b).extract
  let T := Matrix.of (fun i => (basis i).val)
  let v := fun b i => basis.repr (z b) i
  have rep (b : B) : Tᵀ *ᵥ v b = (z b).val := by
    ext k
    have eq := congrArg (fun u : Submodule.span ℚ (Set.range D.col) => u.val k)
      (basis.sum_repr (z b))
    simpa only [Submodule.coe_sum, Submodule.coe_smul_of_tower, Finset.sum_apply,
      Pi.smul_apply, smul_eq_mul, mul_comm, Matrix.mulVec, dotProduct, Matrix.transpose_apply,
      T, Matrix.of_apply, v] using eq
  have col (b : B) (j : J b) : D.col ⟨b,j⟩ = a b j • (Tᵀ *ᵥ v b) := by
    rw [rep, he]
  refine ⟨⟨T,v,a,ha,col⟩, fun _ => rfl, hz, fun b h => ?_⟩
  change v b = 0
  ext i
  simp [v,hv b h]

variable [Fintype C]

/-- The rank is the smallest possible number of features whenever the
blockwise condition holds. This includes rank zero. -/
theorem minimal (test : ∀ b, ColumnTest D b) :
    ∃ f : Features D D.rank, (∀ b j, D.col ⟨b,j⟩ = 0 → f.a b j = 0) ∧
      (∀ b, (∀ j, D.col ⟨b,j⟩ = 0) → f.v b = 0) := by
  let basis := Module.finBasisOfFinrankEq ℚ _ (Matrix.rank_eq_finrank_span_cols D).symm
  obtain ⟨f,_,h⟩ := from_basis test basis
  exact ⟨f,h⟩

omit [Fintype B] [∀ b, Fintype (J b)] [Fintype C] in
private theorem extra_row (f : Features D d) : Nonempty (Features D (d+1)) := by
  let T : Matrix (Fin (d+1)) C ℚ :=
    Matrix.of (fun i j => Fin.cons (α := fun _ => ℚ) 0 (fun k => f.T k j) i)
  let v := fun b => Fin.cons (α := fun _ => ℚ) 0 (f.v b)
  refine ⟨⟨T, v, f.a, f.nonneg, fun b j => ?_⟩⟩
  rw [f.column]
  apply congrArg (fun x => f.a b j • x)
  ext i
  simp [Matrix.mulVec, dotProduct, T, v, Fin.sum_univ_succ]

/-- Extra zero rows allow any prescribed feature dimension at least
the rank, without assuming nonempty rows or columns. -/
theorem features_iff (d : ℕ) :
    Nonempty (Features D d) ↔ D.rank ≤ d ∧ ∀ b, ColumnTest D b := by
  refine ⟨fun ⟨f⟩ => ⟨f.rank_le, f.columnTest⟩, ?_⟩
  rintro ⟨le,test⟩
  induction le with
  | refl => exact ⟨(minimal test).choose⟩
  | step _ ih => exact extra_row ih.some

theorem planar_iff :
    Nonempty (Features D 2) ↔ D.rank ≤ 2 ∧ ∀ b, ColumnTest D b :=
  features_iff 2

omit [Fintype B] [∀ b, Fintype (J b)] in
/-- The rational factors give the required scalar loading at every real
core point, with the same score function used by the mask bound. -/
theorem Features.score_eq (f : Features D d) (w : C → ℝ) (b : B) (j : J b) :
    (∑ i, (D i ⟨b,j⟩ : ℝ) * w i) = (f.a b j : ℝ) *
      ActivationCovers.score (fun k => f.v b k) (fun k => ∑ i, (f.T k i : ℝ) * w i) := by
  have entry (i : C) : D i ⟨b,j⟩ = f.a b j * ∑ k, f.T k i * f.v b k :=
    congrFun (f.column b j) i
  simp only [entry, ActivationCovers.score, Rat.cast_mul, Rat.cast_sum, sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun k _ => sum_congr rfl fun i _ => ?_
  ring

end Minlp.ActivationFeatures
