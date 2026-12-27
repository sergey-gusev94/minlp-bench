module

public import Minlp.CardinalityCore
public import Minlp.MatchingTable
public import Mathlib.Data.Rat.Floor

@[expose] public section

/-!
# Optimality from bounds on matching products

See `report/topics/matching-certificate/method.tex`. The permutation index
maps columns to rows, as in mathlib's determinant and permanent. We count
permutation products equal to one, allowing ties and arbitrary signed weights.
All source row coefficients and objective weights are rational.
-/

noncomputable section
namespace Minlp.Matching
open Finset Equiv
open Minlp.CardinalityCore (cheapest cheapest_spec)

section Count
variable {V : Type*} [Fintype V]

def literal (neg : V → Bool) (x : V → ℤ) (v : V) : ℤ :=
  if neg v then 1 - x v else x v

omit [Fintype V] in
theorem binary_literal (neg : V → Bool) {x : V → ℤ} (hx : ∀ v, x v = 0 ∨ x v = 1)
    (v : V) : literal neg x v = 0 ∨ literal neg x v = 1 := by
  rcases hx v with h|h <;> cases he : neg v <;> simp [literal, h, he]

def weightedRow (α : ℚ) (neg : V → Bool) (x : V → ℤ) : ℚ :=
  ∑ v, (if neg v then -α else α) * (x v : ℚ)

def negativeCount (neg : V → Bool) : ℕ := #{v | neg v}

/-- Flipping all literals on negative coefficients moves a constant to the RHS. -/
theorem count_row (α : ℚ) (neg : V → Bool) (x : V → ℤ) :
    weightedRow α neg x =
      α * (((∑ v, literal neg x v : ℤ) : ℚ) - negativeCount neg) := by
  unfold weightedRow negativeCount
  rw [← sum_boole, Int.cast_sum, ← sum_sub_distrib, mul_sum]
  refine sum_congr rfl fun v _ => ?_
  cases he : neg v <;> simp [literal, he]

theorem count_interval {α : ℚ} (ha : 0 < α) (neg : V → Bool) (x : V → ℤ) (l u : ℚ) :
    l ≤ weightedRow α neg x ∧ weightedRow α neg x ≤ u ↔
      ⌈l/α + negativeCount neg⌉ ≤ ∑ v, literal neg x v ∧
      (∑ v, literal neg x v) ≤ ⌊u/α + negativeCount neg⌋ := by
  rw [Int.ceil_le, Int.le_floor, count_row, ← div_le_iff₀' ha, ← le_div_iff₀' ha,
    le_sub_iff_add_le, sub_le_iff_le_add]

variable {n : ℕ}

def grid (e : Fin n × Fin n ≃ V) (neg : V → Bool) (x : V → ℤ) :
    Matrix (Fin n) (Fin n) ℤ :=
  Matrix.of fun i j => literal neg x (e (i,j))

theorem grid_count (e : Fin n × Fin n ≃ V) (neg : V → Bool) (x : V → ℤ) :
    ∑ i, ∑ j, grid e neg x i j = ∑ v, literal neg x v := by
  simpa only [Fintype.sum_prod_type, grid, Matrix.of_apply] using e.sum_comp (literal neg x)

end Count

variable {n : ℕ}

/-- The squarefree monomial indexed by a matching. -/
def cells (σ : Perm (Fin n)) := univ.image fun i => (σ i, i)

theorem mem_cells {σ : Perm (Fin n)} {i j : Fin n} :
    (i,j) ∈ cells σ ↔ σ j = i := by simp [cells]

theorem cells_injective : Function.Injective (cells (n := n)) := by
  intro σ τ he
  apply Equiv.ext
  intro i
  exact (mem_cells.mp (show (τ i,i) ∈ cells σ by rw [he]; exact mem_cells.mpr rfl))

theorem support_count :
    (univ.image (cells (n := n))).card = n.factorial := by
  rw [card_image_of_injective _ cells_injective, card_univ, Fintype.card_perm, Fintype.card_fin]

/-- Two distinct literal positions can occur together in a monomial exactly
when they have different rows and different columns. -/
theorem cooccurs {a b c d : Fin n} (ne : (a,b) ≠ (c,d)) :
    (∃ σ : Perm (Fin n), (a,b) ∈ cells σ ∧ (c,d) ∈ cells σ) ↔
      a ≠ c ∧ b ≠ d := by
  simp only [mem_cells]
  constructor
  · rintro ⟨σ,rfl,rfl⟩
    have h : b ≠ d := by rintro rfl; exact ne rfl
    exact ⟨σ.injective.ne h, h⟩
  rintro ⟨hr, hc⟩
  let τ := swap b a
  have hb : τ b = a := swap_apply_left _ _
  have hd : a ≠ τ d := by rw [← hb]; exact τ.injective.ne hc
  refine ⟨τ.trans (swap (τ d) c), ?_, ?_⟩
  · rw [Equiv.trans_apply, hb, swap_apply_of_ne_of_ne hd hr]
  · exact swap_apply_left _ _

/-- The polynomial with one weight for every permutation. -/
def polynomial (Y : Matrix (Fin n) (Fin n) ℤ) (c : ℚ) (w : Perm (Fin n) → ℚ) : ℚ :=
  c + ∑ σ, w σ * ((∏ i, Y (σ i) i : ℤ) : ℚ)

def support (powers : Fin n × Fin n → ℕ) := univ.filter (fun p => powers p ≠ 0)

/-- On a Boolean grid, positive powers can be replaced by first powers and
terms with identical support can be combined, including cancellations. -/
theorem collect {T : Type*} [Fintype T] (Y : Matrix (Fin n) (Fin n) ℤ)
    (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (a : T → ℚ) (powers : T → Fin n × Fin n → ℕ) :
    (∑ t, a t * ((∏ p, Y p.1 p.2 ^ powers t p : ℤ) : ℚ)) =
      ∑ S, (∑ t with support (powers t) = S, a t) * ((∏ p ∈ S, Y p.1 p.2 : ℤ) : ℚ) := by
  rw [← sum_fiberwise univ (fun t => support (powers t))]
  refine sum_congr rfl fun S _ => ?_
  rw [sum_mul]
  refine sum_congr rfl fun t ht => ?_
  rw [← (mem_filter.mp ht).2, support, prod_filter]
  congr 2
  refine prod_congr rfl fun p _ => ?_
  by_cases hp : powers t p = 0
  · simp [hp]
  rcases hb p.1 p.2 with h|h <;> simp [h, hp]

/-- Comparing coefficients after squarefree reduction suffices to check a
permutation identity. -/
theorem recognize (Y : Matrix (Fin n) (Fin n) ℤ) (c : ℚ) (w : Perm (Fin n) → ℚ)
    (coeff : Finset (Fin n × Fin n) → ℚ)
    (agree : ∀ σ, coeff (cells σ) = w σ)
    (other : ∀ S, S ∉ univ.image cells → coeff S = 0) :
    c + ∑ S, coeff S * ((∏ p ∈ S, Y p.1 p.2 : ℤ) : ℚ) = polynomial Y c w := by
  unfold polynomial
  congr 1
  rw [← sum_subset (subset_univ (univ.image cells)) (fun _ _ h => by rw [other _ h, zero_mul]),
    sum_image cells_injective.injOn]
  refine sum_congr rfl fun σ _ => ?_
  rw [agree, cells, prod_image]
  exact fun _ _ _ _ he => congrArg Prod.snd he

variable {Y : Matrix (Fin n) (Fin n) ℤ}

def active (Y : Matrix (Fin n) (Fin n) ℤ) :=
  univ.filter fun σ : Perm (Fin n) => ∀ i, Y (σ i) i = 1

theorem product (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1) (σ : Perm (Fin n)) :
    ∏ i, Y (σ i) i = if σ ∈ active Y then 1 else 0 := by
  by_cases h : ∀ i, Y (σ i) i = 1
  · simp [active, h]
  obtain ⟨i, hi⟩ := not_forall.mp h
  rw [prod_eq_zero (f := fun j => Y (σ j) j) (mem_univ i) ((hb _ _).resolve_right hi)]
  simp [active, show ¬∀ j, Y (σ j) j = 1 from fun g => hi (g i)]

theorem active_count (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1) :
    Y.permanent = (active Y).card := by
  simp only [Matrix.permanent, product hb, sum_boole, filter_mem_eq_inter, univ_inter]

theorem active_value (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (c : ℚ) (w : Perm (Fin n) → ℚ) :
    polynomial Y c w = c + ∑ σ ∈ active Y, w σ := by
  simp [polynomial, product hb]

/-- Take the smallest negative weights, stopping at the permanent bound. -/
def prefixCost {T : Type*} [Fintype T] [DecidableEq T] (w : T → ℚ) (p : ℕ) : ℚ :=
  let B := univ.filter (fun i => w i < 0)
  ∑ i ∈ cheapest B w (min p B.card), w i

theorem prefix_bound {T : Type*} [Fintype T] [DecidableEq T] (w : T → ℚ)
    (S : Finset T) {p : ℕ} (h : S.card ≤ p) :
    prefixCost w p ≤ ∑ i ∈ S, w i := by
  let B := univ.filter (fun i => w i < 0)
  have lo : (S ∩ B).card ≤ min p B.card :=
    le_min ((card_le_card inter_subset_left).trans h) (card_le_card inter_subset_right)
  obtain ⟨U, hu, hb, hcard⟩ := exists_subsuperset_card_eq inter_subset_right lo (min_le_right _ _)
  apply le_trans ((cheapest_spec B w _ (min_le_right p _)).2.2 U hb hcard)
  apply le_trans (sum_le_sum_of_subset_of_nonpos hu fun i hi _ => (mem_filter.mp (hb hi)).2.le)
  refine sum_le_sum_of_subset_of_nonneg inter_subset_left fun i hi hnot => ?_
  exact le_of_not_gt fun hneg => hnot (mem_inter.mpr ⟨hi, mem_filter.mpr ⟨mem_univ _, hneg⟩⟩)

theorem weighted_bound (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    {p : ℤ} (hp : Y.permanent ≤ p) (c : ℚ) (w : Perm (Fin n) → ℚ) :
    c + prefixCost w p.toNat ≤ polynomial Y c w := by
  rw [active_value hb]
  rw [active_count hb] at hp
  exact add_le_add_right (prefix_bound _ _ (by omega)) _

theorem no_product (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1) (hp : Y.permanent ≤ 0)
    (c : ℚ) (w : Perm (Fin n) → ℚ) : polynomial Y c w = c := by
  rw [active_count hb] at hp
  have empty : active Y = ∅ := card_eq_zero.mp (by omega)
  simp [active_value hb, empty]

theorem signed_value (Y : Matrix (Fin n) (Fin n) ℤ) (c s : ℚ)
    {w : Perm (Fin n) → ℚ} (hw : ∀ σ, w σ = s * ((Perm.sign σ : ℤ) : ℚ)) :
    polynomial Y c w = c + s * Y.det := by
  simp only [polynomial, hw, Matrix.det_apply', Int.cast_sum, Int.cast_mul,
    Int.cast_id, mul_sum, mul_assoc]

theorem signed_bound {d : ℤ} (hd : |Y.det| ≤ d) (c s : ℚ)
    {w : Perm (Fin n) → ℚ} (hw : ∀ σ, w σ = s * ((Perm.sign σ : ℤ) : ℚ)) :
    c - |s| * d ≤ polynomial Y c w := by
  rw [signed_value Y c s hw]
  have h : |(Y.det : ℚ)| ≤ (d : ℚ) := by exact_mod_cast hd
  have step := mul_le_mul_of_nonneg_left h (abs_nonneg s)
  rw [← abs_mul] at step
  linarith [(abs_le.mp step).1]

/-- The optional scalar selects the signed specialization. The general case
uses the permanent even when the coefficients do not have a common magnitude. -/
def lower (c : ℚ) (w : Perm (Fin n) → ℚ) (s : Option ℚ) (K : ℕ) : ℚ :=
  if K < n then c else
    match s with
    | some z => c - |z| * D n K
    | none => c + prefixCost w (P n K).toNat

theorem lower_bound {K : ℕ} (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (hc : (∑ i, ∑ j, Y i j) ≤ (K : ℤ)) (hk : K ≤ n+5)
    (c : ℚ) (w : Perm (Fin n) → ℚ) (s : Option ℚ)
    (hs : ∀ z, s = some z → ∀ σ, w σ = z * ((Perm.sign σ : ℤ) : ℚ)) :
    lower c w s K ≤ polynomial Y c w := by
  obtain ⟨hd, hp⟩ := table Y hb hc hk
  unfold lower
  split
  · rename_i h
    exact (no_product hb (by simpa [P, h] using hp) c w).symm.le
  · cases s with
    | none => exact weighted_bound hb hp c w
    | some z => exact signed_bound hd c z (hs z rfl)

/-- An original feasible point attaining the computed bound is globally
optimal. The normalized objective may equal the grid polynomial or dominate
it via a separate row. The feasible domain can include a real carrier. -/
theorem attainment {V A F : Type*} [Fintype V] [Field F] [LinearOrder F]
    [IsStrictOrderedRing F] (e : Fin n × Fin n ≃ V) (neg : V → Bool)
    (x : A → V → ℤ) (feasible : A → Prop) (obj : A → F) {α u : ℚ}
    (ha : 0 < α) {K : ℕ} (hK : ⌊u/α + negativeCount neg⌋ ≤ (K : ℤ)) (hk : K ≤ n+5)
    (binary : ∀ a, feasible a → ∀ v, x a v = 0 ∨ x a v = 1)
    (row : ∀ a, feasible a → weightedRow α neg (x a) ≤ u)
    (c : ℚ) (w : Perm (Fin n) → ℚ) (s : Option ℚ)
    (hs : ∀ z, s = some z → ∀ σ, w σ = z * ((Perm.sign σ : ℤ) : ℚ))
    (model : ∀ a, feasible a → (polynomial (grid e neg (x a)) c w : F) ≤ obj a)
    (a₀ : A) (ok : feasible a₀) (value : obj a₀ = (lower c w s K : F)) :
    feasible a₀ ∧ ∀ a, feasible a → obj a₀ ≤ obj a := by
  refine ⟨ok, fun a h => ?_⟩
  have hc : (∑ i, ∑ j, grid e neg (x a) i j) ≤ (K : ℤ) := by
    rw [grid_count]
    exact ((count_interval ha neg (x a) (weightedRow α neg (x a)) u).mp
      ⟨le_rfl, row a h⟩).2.trans hK
  rw [value]
  exact (Rat.cast_mono (lower_bound
    (fun i j => binary_literal neg (binary a h) (e (i,j))) hc hk c w s hs)).trans (model a h)

end Minlp.Matching
