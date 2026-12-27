module

public import Minlp.MatchingCertificateSearch

@[expose] public section

/-!
# Matching bounds with arbitrary coefficients

Supplement A, “Determinant and permanent matching certificates”.
The solver reads rational data. The same bounds hold for real coefficients,
with permutations indexed here by the column selected in each row.
For the placement search we count distinct totals even when the ranges
have holes, and prove that a state identifies its layer.
-/

noncomputable section
namespace Minlp.Matching
open Finset Equiv
open Minlp.CardinalityCore (cheapest cheapest_spec)

variable {V R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
variable {n K : ℕ}

section Count
variable [Fintype V]

def signedRow (α : R) (neg : V → Bool) (x : V → ℤ) : R :=
  ∑ v, (if neg v then -α else α) * (x v : R)

omit [LinearOrder R] [IsStrictOrderedRing R] in
theorem literal_identity (α : R) (neg : V → Bool) (x : V → ℤ) :
    signedRow α neg x = α * (((∑ v, literal neg x v : ℤ) : R) - negativeCount neg) := by
  unfold signedRow negativeCount
  rw [← sum_boole, Int.cast_sum, ← sum_sub_distrib, mul_sum]
  refine sum_congr rfl fun v _ => ?_
  cases h : neg v <;> simp [literal, h]

/-- The two sides round independently, so either can be omitted. -/
theorem literal_bounds [FloorRing R] {α : R} (ha : 0 < α)
    (neg : V → Bool) (x : V → ℤ) (l u : R) :
    (l ≤ signedRow α neg x ↔ ⌈l/α + negativeCount neg⌉ ≤ ∑ v, literal neg x v) ∧
    (signedRow α neg x ≤ u ↔ (∑ v, literal neg x v) ≤ ⌊u/α + negativeCount neg⌋) := by
  rw [Int.ceil_le, Int.le_floor, literal_identity, ← div_le_iff₀' ha, ← le_div_iff₀' ha,
    le_sub_iff_add_le, sub_le_iff_le_add]
  exact ⟨Iff.rfl, Iff.rfl⟩

end Count

/-- Take the permitted number of smallest
negative weights, or all negative weights if there are fewer. -/
def negativeSum {T : Type*} [Fintype T] [DecidableEq T] (w : T → R) (p : ℕ) : R :=
  let B := univ.filter fun i => w i < 0
  ∑ i ∈ cheapest B w (min p B.card), w i

private theorem negativeSum_le {T : Type*} [Fintype T] [DecidableEq T]
    (w : T → R) {S : Finset T} {p : ℕ} (h : S.card ≤ p) :
    negativeSum w p ≤ ∑ i ∈ S, w i := by
  let B := univ.filter fun i => w i < 0
  have lo : (S ∩ B).card ≤ min p B.card :=
    le_min ((card_le_card inter_subset_left).trans h) (card_le_card inter_subset_right)
  obtain ⟨U,hu,hb,hcard⟩ := exists_subsuperset_card_eq inter_subset_right lo (min_le_right _ _)
  apply le_trans ((cheapest_spec B w _ (min_le_right p _)).2.2 U hb hcard)
  apply le_trans (sum_le_sum_of_subset_of_nonpos hu fun i hi _ => (mem_filter.mp (hb hi)).2.le)
  refine sum_le_sum_of_subset_of_nonneg inter_subset_left fun i hi hnot => ?_
  exact le_of_not_gt fun hn => hnot (mem_inter.mpr ⟨hi,mem_filter.mpr ⟨mem_univ _,hn⟩⟩)

/-- A count below the order forces both quantities to vanish. -/
theorem few_ones (Y : Matrix (Fin n) (Fin n) ℤ) (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (hc : (∑ i, ∑ j, Y i j) ≤ (K : ℤ)) (hk : K < n) :
    Y.det = 0 ∧ Y.permanent = 0 := by
  obtain ⟨hd,hp⟩ := table Y hb hc (by omega)
  rw [D, ite_eq_left hk] at hd
  rw [P, ite_eq_left hk] at hp
  have hn : 0 ≤ Y.permanent := by rw [active_count hb]; exact Int.natCast_nonneg _
  exact ⟨abs_nonpos_iff.mp hd, le_antisymm hp hn⟩

def permutationSum (Y : Matrix (Fin n) (Fin n) ℤ) (c : R) (w : Perm (Fin n) → R) : R :=
  c + ∑ σ, w σ * ((∏ i, Y i (σ i) : ℤ) : R)

/-- All three bounds, with equality for the constant case and the
determinant identity in the signed case. -/
theorem matching_bounds (Y : Matrix (Fin n) (Fin n) ℤ) (hb : ∀ i j, Y i j = 0 ∨ Y i j = 1)
    (hc : (∑ i, ∑ j, Y i j) ≤ (K : ℤ)) (hk : K ≤ n+5)
    (c : R) (w : Perm (Fin n) → R) :
    (K < n → permutationSum Y c w = c) ∧
    (∀ s : R, (∀ σ, w σ = s * ((Perm.sign σ : ℤ) : R)) →
      permutationSum Y c w = c + s * Y.det ∧ c - |s| * D n K ≤ permutationSum Y c w) ∧
    c + negativeSum w (P n K).toNat ≤ permutationSum Y c w := by
  obtain ⟨hd,hp⟩ := table Y hb hc hk
  have ht : ∀ i j, Y.transpose i j = 0 ∨ Y.transpose i j = 1 := fun _ _ => hb _ _
  have activeValue : permutationSum Y c w = c + ∑ σ ∈ active Y.transpose, w σ := by
    have prod (σ : Perm (Fin n)) : ∏ i, Y i (σ i) = if σ ∈ active Y.transpose then 1 else 0 :=
      product ht σ
    simp [permutationSum, prod]
  rw [← Matrix.permanent_transpose, active_count ht] at hp
  refine ⟨?_, ?_, ?_⟩
  · intro h
    rw [P, ite_eq_left h] at hp
    have e : active Y.transpose = ∅ := card_eq_zero.mp (by omega)
    simp [activeValue, e]
  · intro s hw
    have eq : permutationSum Y c w = c + s * Y.det := by
      rw [← Matrix.det_transpose]
      simp only [permutationSum, hw, Matrix.det_apply', Matrix.transpose_apply,
        Int.cast_sum, Int.cast_mul, Int.cast_id, mul_sum, mul_assoc]
    have h : |(Y.det : R)| ≤ (D n K : R) := by exact_mod_cast hd
    have abs := mul_le_mul_of_nonneg_left h (abs_nonneg s)
    rw [← abs_mul] at abs
    refine ⟨eq, ?_⟩
    rw [eq, sub_eq_add_neg]
    exact add_le_add_right (abs_le.mp abs).1 _
  · rw [activeValue]
    exact add_le_add_right (negativeSum_le w (by omega)) _

/-- Attaining any of the three bounds proves optimality. Domination of
the permutation sum allows the objective to be given by a carrier row. -/
theorem matching_optimum [FloorRing R] {A : Type*} [Fintype V]
    (e : Fin n × Fin n ≃ V) (neg : V → Bool) (x : A → V → ℤ)
    (feasible : A → Prop) (obj : A → R) {α u : R} (ha : 0 < α)
    (hK : ⌊u/α + negativeCount neg⌋ ≤ (K : ℤ)) (hk : K ≤ n+5)
    (binary : ∀ a, feasible a → ∀ v, x a v = 0 ∨ x a v = 1)
    (row : ∀ a, feasible a → signedRow α neg (x a) ≤ u)
    (c : R) (w : Perm (Fin n) → R)
    (model : ∀ a, feasible a → permutationSum (grid e neg (x a)) c w ≤ obj a)
    (a₀ : A) (ok : feasible a₀)
    (value : (K < n ∧ obj a₀ = c) ∨
      (∃ s : R, (∀ σ, w σ = s * ((Perm.sign σ : ℤ) : R)) ∧ obj a₀ = c - |s| * D n K) ∨
      obj a₀ = c + negativeSum w (P n K).toNat) :
    feasible a₀ ∧ ∀ a, feasible a → obj a₀ ≤ obj a := by
  refine ⟨ok, fun a h => ?_⟩
  have hc : (∑ i, ∑ j, grid e neg (x a) i j) ≤ (K : ℤ) := by
    rw [grid_count]
    exact ((literal_bounds ha neg (x a) u u).2.mp (row a h)).trans hK
  obtain ⟨empty,signed,weighted⟩ := matching_bounds (grid e neg (x a))
    (fun i j => binary_literal neg (binary a h) (e (i,j))) hc hk c w
  apply le_trans _ (model a h)
  rcases value with ⟨short,val⟩ | ⟨s,sign,val⟩ | val
  · exact (val.trans (empty short).symm).le
  · exact val.le.trans (signed s sign).2
  · exact val.le.trans weighted

namespace Placement
open scoped Classical

variable (cost : Fin n → Fin n → ℕ × ℕ) (allow : Fin n → Fin n → Prop) (upper : ℕ × ℕ)

/-- Each transition adds a fresh column, so a state cannot recur in a
different layer. -/
theorem layer_index {j : ℕ} {s : State n} (h : s ∈ states cost allow upper j) :
    s.1.card = j := by
  induction j generalizing s with
  | zero =>
    rw [states, Set.mem_singleton_iff] at h
    simp [h]
  | succ j ih =>
    rw [states] at h
    split at h
    · obtain ⟨t,ht,k,fresh,_,rfl,_⟩ := h
      exact (card_insert_of_notMem fresh).trans (congrArg (· + 1) (ih ht))
    · contradiction

def visits : Finset (ℕ × State n) :=
  ((range (n+1)) ×ˢ (univ : Finset (Finset (Fin n))) ×ˢ (univ : Finset ℤˣ) ×ˢ
    range (upper.1+1) ×ˢ range (upper.2+1)).filter fun a =>
      a.2 ∈ states cost allow upper a.1

theorem mem_visits {j : ℕ} {s : State n} :
    (j,s) ∈ visits cost allow upper ↔ j ≤ n ∧ s ∈ states cost allow upper j := by
  constructor
  · intro h
    obtain ⟨h,hs⟩ := mem_filter.mp h
    exact ⟨Nat.le_of_lt_succ (mem_range.mp (mem_product.mp h).1),hs⟩
  · rintro ⟨hj,h⟩
    obtain ⟨_,_,_,ub⟩ := (states_spec cost allow upper hj s).mp h
    exact mem_filter.mpr ⟨by simp [hj,ub.1,ub.2,Int.units_eq_one_or], h⟩

/-- Count the states over all layers of one placement problem. For
each resource use the number of different visited totals, even if its
integer interval has gaps. Trying every column gives the second count. -/
theorem placement_work :
    let S := visits cost allow upper
    let τ₁ := (S.image fun a => a.2.2.2.1).card
    let τ₂ := (S.image fun a => a.2.2.2.2).card
    S.card ≤ 2^n * 2 * τ₁ * τ₂ ∧
      (S ×ˢ (univ : Finset (Fin n))).card ≤ 2^n * 2 * τ₁ * τ₂ * n := by
  intro S τ₁ τ₂
  have inj : Set.InjOn Prod.snd (S : Set (ℕ × State n)) := by
    rintro ⟨i,s⟩ hi ⟨j,t⟩ hj e
    change s = t at e
    subst t
    have h₁ := layer_index cost allow upper ((mem_visits cost allow upper).mp hi).2
    have h₂ := layer_index cost allow upper ((mem_visits cost allow upper).mp hj).2
    exact Prod.ext (h₁.symm.trans h₂) rfl
  let B := (univ : Finset (Finset (Fin n))) ×ˢ (univ : Finset ℤˣ) ×ˢ
    (S.image fun a => a.2.2.2.1) ×ˢ (S.image fun a => a.2.2.2.2)
  have sub : S.image Prod.snd ⊆ B := by
    intro s hs
    obtain ⟨a,ha,rfl⟩ := mem_image.mp hs
    exact mem_product.mpr ⟨mem_univ _,mem_product.mpr ⟨mem_univ _,mem_product.mpr
      ⟨mem_image_of_mem _ ha,mem_image_of_mem _ ha⟩⟩⟩
  have h : S.card ≤ 2^n * 2 * τ₁ * τ₂ := by
    rw [← card_image_of_injOn inj]
    refine (card_le_card sub).trans_eq ?_
    simp only [B, card_product, card_univ, Fintype.card_finset, Fintype.card_fin,
      Fintype.card_units_int, τ₁, τ₂, mul_assoc]
  refine ⟨h, ?_⟩
  rw [card_product, card_univ, Fintype.card_fin]
  exact Nat.mul_le_mul_right n h

end Placement
end Minlp.Matching
