module

public import Minlp.OneHotRLT
public import Mathlib.Algebra.BigOperators.Field

@[expose] public section

/-!
# Zero-cost witnesses for full and targeted set-row RLT

One block stores the products of two distinct groups in *one* orientation.
Both marginal equations refer to these same entries. Label types may depend
on the group. Uniform masses let every block incident to a group use exactly
the same assignment variables, independently of the chosen matchings.
-/

noncomputable section
namespace Minlp.OneHotRLT
open Finset
open scoped Classical

variable {A B : Type*} [Fintype A] [Fintype B]

/-- The full partition lift. A diagonal block also has yᵢᵢ = xᵢ. -/
structure Full (x : A → ℝ) (t : B → ℝ) (y : A → B → ℝ) : Prop where
  pair : ∀ i j, Pair (x i) (t j) (y i j)
  row : ∀ i, ∑ j, y i j = x i
  col : ∀ j, ∑ i, y i j = t j

/-- The retained entries alone have product inequalities. Every subset
of the retained entries satisfies both projected rows. -/
structure Targeted (x : A → ℝ) (t : B → ℝ) (y : A → B → ℝ) (keep : A → B → Prop) :
    Prop where
  pair : ∀ i j, keep i j → Pair (x i) (t j) (y i j)
  row : ∀ i (K : Finset B), (∀ j ∈ K, keep i j) →
    Target (∑ j ∈ K, t j) (x i) (∑ j ∈ K, y i j)
  col : ∀ j (K : Finset A), (∀ i ∈ K, keep i j) →
    Target (∑ i ∈ K, x i) (t j) (∑ i ∈ K, y i j)

private theorem restrict_row {x y : A → ℝ} {t : ℝ}
    (mass : ∑ i, x i = 1) (total : ∑ i, y i = t)
    (lo : ∀ i, 0 ≤ y i) (hi : ∀ i, y i ≤ x i) (K : Finset A) :
    Target (∑ i ∈ K, x i) t (∑ i ∈ K, y i) := by
  have sub : (∑ i ∈ K, (x i - y i)) ≤ ∑ i, (x i - y i) :=
    sum_le_sum_of_subset_of_nonneg (subset_univ K) fun i _ _ => sub_nonneg.mpr (hi i)
  rw [sum_sub_distrib,sum_sub_distrib,mass,total] at sub
  refine ⟨by linarith,?_⟩
  exact (sum_le_sum_of_subset_of_nonneg (subset_univ K) fun i _ _ => lo i).trans_eq total

theorem Full.targeted {x : A → ℝ} {t : B → ℝ} {y : A → B → ℝ}
    (h : Full x t y) (hx : ∑ i, x i = 1) (ht : ∑ j, t j = 1) (keep : A → B → Prop) :
    Targeted x t y keep := by
  have pair (i j) := pair_iff.mp (h.pair i j)
  exact ⟨fun i j _ => h.pair i j,
    fun i K _ => restrict_row ht (h.row i) (fun j => (pair i j).2.2.1)
      (fun j => (pair i j).2.2.2.2.2) K,
    fun j K _ => restrict_row hx (h.col j) (fun i => (pair i j).2.2.1)
      (fun i => (pair i j).2.2.2.1) K⟩

/-- Arbitrary costs for distinct choices within a group disappear from
the full objective. The targeted lift fixes these products directly. -/
theorem within_zero {x : A → ℝ} {y : A → A → ℝ} (h : Full x x y)
    (diag : ∀ i, y i i = x i) {i j : A} (hne : i ≠ j) : y i j = 0 := by
  have nn (k : A) := (pair_iff.mp (h.pair i k)).2.2.1
  have he : (∑ k ∈ univ.erase i, y i k) + y i i = x i :=
    (sum_erase_add _ _ (mem_univ i)).trans (h.row i)
  have hj : y i j ≤ ∑ k ∈ univ.erase i, y i k :=
    single_le_sum (f := y i) (fun k _ => nn k) (mem_erase.mpr ⟨hne.symm,mem_univ _⟩)
  exact le_antisymm (by linarith [diag i]) (nn j)

def mass (A : Type*) [Fintype A] : ℝ := 1 / Fintype.card A

theorem mass_bounds (h : 2 ≤ Fintype.card A) :
    0 ≤ mass A ∧ mass A ≤ 1/2 ∧ (∑ _ : A, mass A) = 1 := by
  have hc : (2 : ℝ) ≤ Fintype.card A := by exact_mod_cast h
  have hp : (0 : ℝ) < Fintype.card A := by linarith
  unfold mass
  refine ⟨by positivity,one_div_le_one_div_of_le (by norm_num) hc,?_⟩
  rw [sum_const, card_univ, nsmul_eq_mul]
  field_simp

/-- A nonnegative matrix supported on free entries with uniform marginals. -/
structure Transport (cost y : A → B → ℝ) : Prop where
  nn : ∀ i j, 0 ≤ y i j
  free : ∀ i j, cost i j * y i j = 0
  row : ∀ i, ∑ j, y i j = mass A
  col : ∀ j, ∑ i, y i j = mass B

theorem Transport.full {cost y : A → B → ℝ} (h : Transport cost y)
    (ha : 2 ≤ Fintype.card A) (hb : 2 ≤ Fintype.card B) :
    Full (fun _ : A => mass A) (fun _ : B => mass B) y := by
  have ma := mass_bounds ha
  have mb := mass_bounds hb
  refine ⟨fun i j => ?_,h.row,h.col⟩
  have row := (single_le_sum (f := y i) (fun k _ => h.nn i k) (mem_univ j)).trans_eq (h.row i)
  have col := (single_le_sum (f := fun k => y k j) (fun k _ => h.nn k j)
    (mem_univ i)).trans_eq (h.col j)
  exact pair_iff.mpr ⟨⟨ma.1,by linarith [ma.2.1]⟩,⟨mb.1,by linarith [mb.2.1]⟩,
    h.nn i j,row,by linarith [ma.2.1,mb.2.1,h.nn i j],col⟩

/-- A zero-cost perfect matching suffices, whether or not its permutation
agrees with matchings in other blocks. -/
theorem matching {cost : A → B → ℝ} (σ : A ≃ B) (free : ∀ i, cost i (σ i) = 0) :
    Transport cost (fun i j => if σ i = j then mass A else 0) := by
  constructor
  · intro i j
    unfold mass
    split <;> positivity
  · intro i j
    split
    · next hij => rw [← hij, free, zero_mul]
    · simp
  · intro i
    simp
  · intro j
    simp only [← Equiv.eq_symm_apply σ]
    simp [mass,Fintype.card_congr σ]

/-- Uniform assignments extend to the diagonal blocks as well. -/
theorem diagonal (ha : 2 ≤ Fintype.card A) :
    ∃ y, Full (fun _ : A => mass A) (fun _ : A => mass A) y ∧
      (∀ i, y i i = mass A) ∧ (∀ i j, i ≠ j → y i j = 0) := by
  exact ⟨_,(matching (cost := fun _ _ => 0) (Equiv.refl A) fun _ => rfl).full ha ha,
    fun i => by simp, fun i j hij => by simp [hij]⟩

/-- A saturated integer flow, scaled by the total supply, gives the
transport even for different group sizes. -/
theorem flow {cost : A → B → ℝ} (ha : 2 ≤ Fintype.card A) (hb : 2 ≤ Fintype.card B)
    (f : A → B → ℕ) (supply : ∀ i, ∑ j, f i j = Fintype.card B)
    (demand : ∀ j, ∑ i, f i j = Fintype.card A)
    (free : ∀ i j, f i j ≠ 0 → cost i j = 0) :
    Transport cost (fun i j => (f i j : ℝ) / (Fintype.card A * (Fintype.card B : ℝ))) := by
  have ap : (0 : ℝ) < Fintype.card A := by exact_mod_cast (by omega : 0 < Fintype.card A)
  have bp : (0 : ℝ) < Fintype.card B := by exact_mod_cast (by omega : 0 < Fintype.card B)
  constructor
  · intro i j
    positivity
  · intro i j
    by_cases h : f i j = 0
    · simp [h]
    · simp [free i j h]
  · intro i
    rw [← sum_div, ← Nat.cast_sum, supply]
    unfold mass
    field_simp
  · intro j
    rw [← sum_div, ← Nat.cast_sum, demand]
    unfold mass
    field_simp

/-- A block absent from the objective needs no matching test. -/
theorem absent {cost : A → B → ℝ} (ha : 2 ≤ Fintype.card A) (hb : 2 ≤ Fintype.card B)
    (zero : ∀ i j, cost i j = 0) :
    Transport cost (fun _ _ => mass A * mass B) := by
  have ma := mass_bounds ha
  have mb := mass_bounds hb
  refine ⟨fun _ _ => mul_nonneg ma.1 mb.1,fun i j => by simp [zero i j],?_,?_⟩
  · intro i
    rw [← mul_sum, mb.2.2, mul_one]
  · intro j
    rw [← sum_mul, ma.2.2, one_mul]

/-! ## Combining the blocks -/

variable {G E : Type*} [Fintype E] {L : G → Type*} [∀ g, Fintype (L g)]
  {u v : E → G}

/-- E indexes unordered pairs of groups, with endpoints u and v. The
within-group products have already been eliminated by `within_zero`. -/
def objective (cost y : ∀ e, L (u e) → L (v e) → ℝ) : ℝ :=
  ∑ e, ∑ i, ∑ j, cost e i j * y e i j

/-- A point feasible for both relaxations with zero value, and a lower
bound for each relaxation. The proof permits arbitrary masks retaining
the objective support and independent transports for different blocks.
Use `matching` for the common-size test and `flow` for unequal sizes. -/
theorem zero_optimum (cost : ∀ e, L (u e) → L (v e) → ℝ)
    (keep : ∀ e, L (u e) → L (v e) → Prop)
    (size : ∀ g, 2 ≤ Fintype.card (L g))
    (nn : ∀ e i j, 0 ≤ cost e i j)
    (support : ∀ e i j, cost e i j ≠ 0 → keep e i j)
    (free : ∀ e, ∃ y, Transport (cost e) y) :
    (∃ (x : ∀ g, L g → ℝ) (y : ∀ e, L (u e) → L (v e) → ℝ),
      (∀ g, (∀ i, x g i ∈ Set.Icc (0 : ℝ) 1) ∧ ∑ i, x g i = 1) ∧
      (∀ e, Full (x (u e)) (x (v e)) (y e)) ∧
      (∀ e, Targeted (x (u e)) (x (v e)) (y e) (keep e)) ∧
      objective cost y = 0) ∧
    (∀ (x : ∀ g, L g → ℝ) y, (∀ e, Full (x (u e)) (x (v e)) (y e)) → 0 ≤ objective cost y) ∧
    (∀ (x : ∀ g, L g → ℝ) y, (∀ e, Targeted (x (u e)) (x (v e)) (y e) (keep e)) →
      0 ≤ objective cost y) := by
  choose y hy using free
  have h (e) := (hy e).full (size (u e)) (size (v e))
  have hm (g) := mass_bounds (size g)
  refine ⟨⟨fun g _ => mass (L g),y,?_,h,?_,?_⟩,?_,?_⟩
  · exact fun g => ⟨fun _ => ⟨(hm g).1,by linarith [(hm g).2.1]⟩,(hm g).2.2⟩
  · exact fun e => (h e).targeted (hm (u e)).2.2 (hm (v e)).2.2 _
  · exact sum_eq_zero fun e _ => sum_eq_zero fun i _ => sum_eq_zero fun j _ => (hy e).free i j
  · intro x z hz
    exact sum_nonneg fun e _ => sum_nonneg fun i _ => sum_nonneg fun j _ =>
      mul_nonneg (nn e i j) (pair_iff.mp ((hz e).pair i j)).2.2.1
  · intro x z hz
    refine sum_nonneg fun e _ => sum_nonneg fun i _ => sum_nonneg fun j _ => ?_
    by_cases hc : cost e i j = 0
    · simp [hc]
    · exact mul_nonneg (nn e i j) (pair_iff.mp ((hz e).pair i j (support e i j hc))).2.2.1

/-- Positive scaling and an equality or epigraph carrier preserve the
zero optimum if the carrier's own domain permits zero. -/
theorem carrier {S D : Set ℝ} {a : ℝ} (ha : 0 < a) (hD : 0 ∈ D)
    (hS : IsLeast S 0) (link : ℝ → ℝ → Prop) (h0 : link 0 0)
    (lower : ∀ x z, link x z → x ≤ z) :
    IsLeast {r | ∃ x ∈ S, ∃ z ∈ D, link x z ∧ r = a*z} 0 :=
  ⟨⟨0,hS.1,0,hD,h0,(mul_zero _).symm⟩,by
    rintro _ ⟨x,hx,z,_,hl,rfl⟩
    exact mul_nonneg ha.le ((hS.2 hx).trans (lower x z hl))⟩

end Minlp.OneHotRLT
