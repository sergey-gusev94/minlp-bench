module

public import Minlp.MatchingCertificate
public import Mathlib.GroupTheory.Perm.Fin

@[expose] public section

/-!
# Seed padding and placement for matching certificates

The placement subproblem in `report/topics/matching-certificate/method.tex`
fixes a seed and a row order. Its only constraints are allowed placements,
permutation sign and two additive resource intervals. The final check of
every original constraint and the objective remains essential.
-/

noncomputable section
namespace Minlp.Matching
open Finset Equiv
variable {n : ℕ} {Y Z : Matrix (Fin n) (Fin n) ℤ}

theorem zero_row {i : Fin n} (h : ∀ j, Y i j = 0) : active Y = ∅ := by
  refine eq_empty_of_forall_notMem fun σ hs => ?_
  have e := (mem_filter.mp hs).2 (σ.symm i)
  simp [h] at e

/-- Each permutation in the union seed contributes a nonzero product.
Other permutations may also contribute. -/
def unionSeed (B : Finset (Perm (Fin n))) : Matrix (Fin n) (Fin n) ℤ :=
  Matrix.of fun i j => if ∃ σ ∈ B, σ j = i then 1 else 0

theorem union_seed_covers (B : Finset (Perm (Fin n))) : B ⊆ active (unionSeed B) := by
  intro σ hσ
  exact mem_filter.mpr ⟨mem_univ _, fun j => ite_eq_left ⟨σ, hσ, rfl⟩⟩

open Minlp.CardinalityCore in
/-- If the union uses the entire permanent budget in distinct matchings
and meets the count cap, it has no additional matching. The cheapest
negative permutations then attain the weight bound before side constraints. -/
theorem union_attains {K : ℕ} (hk : K ≤ n + 5) (c : ℚ) (w : Perm (Fin n) → ℚ)
    (enough : (P n K).toNat ≤ #{σ | w σ < 0}) :
    let B := cheapest (univ.filter fun σ => w σ < 0) w (P n K).toNat
    (∑ i, ∑ j, unionSeed B i j) ≤ (K : ℤ) →
      polynomial (unionSeed B) c w = c + prefixCost w (P n K).toNat := by
  intro B count
  have binary : ∀ i j, unionSeed B i j = 0 ∨ unionSeed B i j = 1 := by
    intro i j
    simp only [unionSeed, Matrix.of_apply]
    split <;> simp
  have cap := (table _ binary count hk).2
  rw [active_count binary] at cap
  have size : B.card = (P n K).toNat := (cheapest_spec _ w _ enough).2.1
  have ha := eq_of_subset_of_card_le (union_seed_covers B) (by omega)
  rw [active_value binary, ← ha, prefixCost, min_eq_left enough]

/-- Every edge of an active permutation lies on a directed cycle.
Deleting or adding edges outside all cycles preserves every product. -/
theorem pad_acyclic (preserve : ∀ i j, Y i j = 1 → Z i j = 1)
    (acyclic : ∀ i j, Z i j = 1 → Y i j ≠ 1 →
      ¬Relation.ReflTransGen (fun a b => Z b a = 1) i j) :
    active Z = active Y := by
  ext σ
  simp only [active, mem_filter, mem_univ, true_and]
  refine ⟨fun h j => ?_, fun h i => preserve _ _ (h i)⟩
  have path (m : ℕ) : Relation.ReflTransGen (fun a b => Z b a = 1) (σ j)
      ((σ ^ m) (σ j)) := by
    induction m with
    | zero => rw [pow_zero, Perm.one_apply]
    | succ m ih =>
      rw [pow_succ', Perm.mul_apply]
      exact ih.tail (h _)
  have loop := path (orderOf σ).pred
  rw [← Perm.mul_apply, ← pow_succ, ← Nat.succ_eq_add_one, Nat.succ_pred_eq_of_pos (orderOf_pos σ),
    pow_orderOf_eq_one, Perm.one_apply] at loop
  exact Classical.byContradiction fun hn => acyclic _ _ (h j) hn loop

/-- A topological rank can be constant within each strongly connected
component. Every new edge must increase it strictly. -/
theorem pad_active (rank : Fin n → ℕ)
    (preserve : ∀ i j, Y i j = 1 → Z i j = 1)
    (ordered : ∀ i j, Z i j = 1 → rank j ≤ rank i)
    (strict : ∀ i j, Z i j = 1 → Y i j ≠ 1 → rank j < rank i) :
    active Z = active Y := by
  refine pad_acyclic preserve fun i j hZ hY path => ?_
  apply (strict i j hZ hY).not_ge
  clear hZ hY
  induction path with
  | refl => exact le_rfl
  | tail _ e ih => exact ih.trans (ordered _ _ e)

theorem pad_preserves (hY : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (hZ : ∀ i j, Z i j = 0 ∨ Z i j = 1) (e : active Z = active Y) :
    Z.det = Y.det ∧ Z.permanent = Y.permanent ∧
      ∀ c w, polynomial Z c w = polynomial Y c w := by
  simp only [Matrix.det_apply', product hY, product hZ, active_count hY,
    active_count hZ, active_value hY, active_value hZ, e, and_self, forall_const]

theorem row_swap_det {a b : Fin n} (ne : a ≠ b) :
    (Y.submatrix (swap a b) id).det = -Y.det := by
  simp [Matrix.det_permute, Perm.sign_swap ne]

theorem placement (ρ κ : Perm (Fin n)) (hs : Perm.sign ρ = Perm.sign κ) :
    (Y.submatrix ρ κ).det = Y.det ∧ (Y.submatrix ρ κ).permanent = Y.permanent := by
  change ((Y.submatrix ρ id).submatrix id κ).det = _ ∧
    ((Y.submatrix ρ id).submatrix id κ).permanent = _
  rw [Matrix.det_permute', Matrix.det_permute, Matrix.permanent_permute_rows,
    Matrix.permanent_permute_cols, hs, ← mul_assoc, ← Int.cast_mul, ← Units.val_mul,
    Int.units_mul_self]
  simp

namespace Placement

abbrev State (n : ℕ) := Finset (Fin n) × ℤˣ × ℕ × ℕ

/-- Sign factor for inserting an unused column. -/
def parity (M : Finset (Fin n)) (k : Fin n) : ℤˣ :=
  (-1) ^ (#{u ∈ M | k < u} % 2)

def earlier (n j : ℕ) := univ.filter fun i : Fin n => i.val < j

theorem mem_earlier {i : Fin n} {j : ℕ} : i ∈ earlier n j ↔ i.val < j := by
  simp [earlier]

theorem earlier_succ (j : Fin n) : earlier n (j.val+1) = insert j (earlier n j.val) := by
  ext i
  rw [mem_earlier, mem_insert, mem_earlier, Fin.ext_iff]
  omega

def inversions (σ : Perm (Fin n)) (j : Fin n) : ℤˣ :=
  ∏ i < j, if σ i < σ j then 1 else -1

theorem parity_step (σ : Perm (Fin n)) (j : Fin n) :
    parity ((earlier n j.val).image σ) (σ j) = inversions σ j := by
  have hm (m : ℕ) : (-1 : ℤˣ) ^ (m % 2) = (-1) ^ m := by
    apply Units.ext
    simpa using (neg_one_pow_eq_pow_mod_two (R := ℤ) m).symm
  have he : earlier n j.val = Iio j := by ext i; rw [mem_earlier, mem_Iio]; rfl
  rw [parity, hm, ← prod_const, prod_filter, prod_image σ.injective.injOn, he]
  apply prod_congr rfl
  intro i hi
  rcases lt_or_gt_of_ne (σ.injective.ne (mem_Iio.mp hi).ne) with lt | gt
  · simp [lt, not_lt.mpr lt.le]
  · simp [gt, not_lt.mpr gt.le]

variable (cost : Fin n → Fin n → ℕ × ℕ)

def extend (s : State n) (j k : Fin n) : State n :=
  (insert k s.1, parity s.1 k * s.2.1, cost j k + s.2.2)

def history (σ : Perm (Fin n)) (j : ℕ) : State n :=
  ((earlier n j).image σ, ∏ i ∈ earlier n j, inversions σ i,
    ∑ i ∈ earlier n j, cost i (σ i))

theorem history_zero (σ : Perm (Fin n)) : history cost σ 0 = (∅, 1, 0) := by
  simp [history, earlier]

theorem history_succ (σ : Perm (Fin n)) (j : Fin n) :
    history cost σ (j.val+1) = extend cost (history cost σ j.val) j (σ j) := by
  have hn : j ∉ earlier n j.val := by simp [mem_earlier]
  simp only [history, earlier_succ, image_insert, prod_insert hn, sum_insert hn,
    extend, parity_step]

theorem history_end (σ : Perm (Fin n)) :
    history cost σ n = (univ, Perm.sign σ, ∑ i, cost i (σ i)) := by
  have he : earlier n n = univ := by ext i; simp [mem_earlier, i.isLt]
  simp [history, he, inversions, Perm.sign_eq_prod_prod_Iio]

/-- Choosing any unused seed column extends the same state, even if the
retained history used a different order to reach it. -/
theorem choose (σ : Perm (Fin n)) (j k : Fin n) (fresh : k ∉ (history cost σ j.val).1) :
    ∃ τ : Perm (Fin n), τ j = k ∧ (∀ i < j, τ i = σ i) ∧
      history cost τ j.val = history cost σ j.val := by
  let τ := σ.trans (swap (σ j) k)
  have eq (i : Fin n) (hi : i < j) : τ i = σ i := by
    apply swap_apply_of_ne_of_ne (σ.injective.ne hi.ne)
    intro he
    exact fresh (mem_image.mpr ⟨i, mem_earlier.mpr hi, he⟩)
  refine ⟨τ, swap_apply_left _ _, eq, ?_⟩
  have h (i : Fin n) (hi : i ∈ earlier n j.val) := eq i (mem_earlier.mp hi)
  unfold history
  simp only [Prod.mk.injEq]
  refine ⟨image_congr (fun i hi => h i hi), ?_, ?_⟩
  · apply prod_congr rfl
    intro i hi
    unfold inversions
    apply prod_congr rfl
    intro a ha
    rw [eq a (lt_trans (mem_Iio.mp ha) (show i < j from mem_earlier.mp hi)), h i hi]
  · exact sum_congr rfl fun i hi => congrArg (cost i) (h i hi)

variable (allow : Fin n → Fin n → Prop) (upper : ℕ × ℕ)

/-- The DP stores each state once. Each transition sees only that state
and the next grid column. It may choose any of the unused seed columns. -/
def states : ℕ → Set (State n)
  | 0 => {(∅,1,0)}
  | i+1 =>
    if hi : i < n then
      {s | ∃ t ∈ states i, ∃ k, k ∉ t.1 ∧ allow ⟨i,hi⟩ k ∧
        s = extend cost t ⟨i,hi⟩ k ∧ s.2.2 ≤ upper}
    else ∅

theorem states_spec {j : ℕ} (hj : j ≤ n) (s : State n) :
    s ∈ states cost allow upper j ↔
      ∃ σ : Perm (Fin n), s = history cost σ j ∧
        (∀ i : Fin n, i.val < j → allow i (σ i)) ∧ s.2.2 ≤ upper := by
  induction j generalizing s with
  | zero =>
    simp only [states, Set.mem_singleton_iff, history_zero]
    constructor
    · rintro rfl
      exact ⟨1, rfl, fun _ h => by omega, Nat.zero_le _, Nat.zero_le _⟩
    · rintro ⟨σ, he, _⟩
      exact he
  | succ i ih =>
    let j : Fin n := ⟨i,hj⟩
    rw [states, dite_eq_left (show i < n from hj)]
    constructor
    · rintro ⟨t, ht, k, fresh, ok, eq, ub⟩
      obtain ⟨σ, rfl, old, _⟩ := (ih (by omega) t).mp ht
      obtain ⟨τ, e, earlierEq, same⟩ := choose cost σ j k fresh
      refine ⟨τ, ?_, ?_, ub⟩
      · change s = history cost τ (j.val+1)
        rw [history_succ, same, e]
        exact eq
      intro a ha
      rcases lt_or_eq_of_le (show a ≤ j from Nat.le_of_lt_succ ha) with lt|rfl
      · rw [earlierEq a lt]
        exact old _ lt
      · rwa [e]
    · rintro ⟨σ, eq, ok, ub⟩
      have step : s = extend cost (history cost σ i) j (σ j) :=
        eq.trans (history_succ cost σ j)
      refine ⟨history cost σ i, (ih (by omega) _).mpr ⟨σ, rfl,
        fun a ha => ok a (by omega), ?_⟩, σ j, ?_, ok j (Nat.lt_succ_self i), step, ub⟩
      · rw [step] at ub
        exact ⟨(Nat.le_add_left _ _).trans ub.1, (Nat.le_add_left _ _).trans ub.2⟩
      · change σ j ∉ (earlier n i).image σ
        simp [σ.injective.eq_iff, mem_earlier, j]

/-- The final DP test is complete for exactly the specified placement
subproblem. In particular it can require the row sign for determinant seeds. -/
theorem complete (lowerSide : ℕ × ℕ) (signOK : ℤˣ → Prop) :
    (∃ s ∈ states cost allow upper n, signOK s.2.1 ∧ lowerSide ≤ s.2.2) ↔
      ∃ σ : Perm (Fin n), (∀ i, allow i (σ i)) ∧ signOK (Perm.sign σ) ∧
        lowerSide ≤ (∑ i, cost i (σ i)) ∧ (∑ i, cost i (σ i)) ≤ upper := by
  constructor
  · rintro ⟨s, hs, b, lo⟩
    obtain ⟨σ, e, ok, hi⟩ := (states_spec cost allow upper le_rfl s).mp hs
    rw [e, history_end] at b lo hi
    exact ⟨σ, fun i => ok i i.isLt, b, lo, hi⟩
  · rintro ⟨σ, ok, b, lo, hi⟩
    refine ⟨history cost σ n, ?_, ?_⟩
    · refine (states_spec cost allow upper le_rfl _).mpr ⟨σ, rfl, fun i _ => ok i, ?_⟩
      rw [history_end]
      exact hi
    rw [history_end]
    exact ⟨b, lo⟩

/-- All layers together fit the product of the subset, parity and
resource ranges. There are only n possible seed columns at each state. -/
theorem state_bound :
    {s | ∃ j ≤ n, s ∈ states cost allow upper j}.ncard ≤
      2 ^ n * 2 * (upper.1 + 1) * (upper.2 + 1) := by
  let B : Finset (State n) := univ ×ˢ univ ×ˢ range (upper.1+1) ×ˢ range (upper.2+1)
  have h : {s | ∃ j ≤ n, s ∈ states cost allow upper j} ⊆ (B : Set (State n)) := by
    rintro s ⟨j,hj,hs⟩
    obtain ⟨σ,e,ok,u⟩ := (states_spec cost allow upper hj s).mp hs
    simp [B, u.1, u.2, Int.units_eq_one_or]
  apply le_trans (Set.ncard_le_ncard h B.finite_toSet)
  rw [Set.ncard_coe_finset]
  simp only [B, card_product, card_univ, card_range, Fintype.card_finset,
    Fintype.card_fin, Fintype.card_units_int, mul_assoc, le_refl]

theorem order_bound (hn : n ≤ 6) : Fintype.card (Perm (Fin n)) ≤ 720 := by
  rw [Fintype.card_perm, Fintype.card_fin]
  exact (Nat.factorial_le hn).trans (by decide)

end Placement
end Minlp.Matching
