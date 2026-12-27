module

public import Minlp.OneHotRLTWitness
public import Mathlib.Combinatorics.Hall.Basic

@[expose] public section

/-!
# Uniform zero-cost transports and set-row separation

The witness in the set-row RLT chapter needs a transport supported on
zero-cost entries in each block. Hall's theorem gives the converse to
both tests. With unequal group sizes we match copies of the labels and
count the matched copies to obtain an integer flow.
-/

noncomputable section
namespace Minlp.OneHotRLT
open Finset
open scoped Classical

variable {A B : Type*} [Fintype A] [Fintype B]

/-- Equal positive row and column sums force a perfect matching in the support. -/
private theorem support_matching {μ : ℝ} (hμ : 0 < μ)
    (hcard : Fintype.card A = Fintype.card B) (y : A → B → ℝ)
    (hn : ∀ i j, 0 ≤ y i j) (hr : ∀ i, ∑ j, y i j = μ) (hc : ∀ j, ∑ i, y i j = μ) :
    ∃ σ : A ≃ B, ∀ i, 0 < y i (σ i) := by
  let R := fun i j => 0 < y i j
  suffices ∀ I : Finset A, I.card ≤ (univ.filter fun j => ∃ i ∈ I, R i j).card by
    obtain ⟨f, hf, hp⟩ := (Fintype.all_card_le_filter_rel_iff_exists_injective R).mp this
    exact ⟨Equiv.ofBijective f ((Fintype.bijective_iff_injective_and_card f).mpr ⟨hf,hcard⟩),hp⟩
  intro I
  let J := univ.filter fun j => ∃ i ∈ I, R i j
  have bound : (I.card : ℝ) * μ ≤ J.card * μ := by
    calc
      _ = ∑ i ∈ I, ∑ j, y i j := by simp [hr, nsmul_eq_mul]
      _ = ∑ j ∈ J, ∑ i ∈ I, y i j := by
        rw [sum_comm]
        symm
        refine sum_subset (subset_univ _) fun j _ hj => sum_eq_zero fun i hi => ?_
        exact le_antisymm (not_lt.mp fun hp => hj (mem_filter.mpr ⟨mem_univ _,i,hi,hp⟩)) (hn i j)
      _ ≤ ∑ j ∈ J, ∑ i, y i j := sum_le_sum fun j _ =>
        sum_le_sum_of_subset_of_nonneg (subset_univ I) fun i _ _ => hn i j
      _ = _ := by simp [hc, nsmul_eq_mul]
  exact_mod_cast (le_of_mul_le_mul_right bound hμ)

/-- With equally many labels on both sides, a matching is necessary
as well as sufficient for a transport with uniform marginals. -/
theorem transport_iff_matching {cost : A → B → ℝ} (ha : 2 ≤ Fintype.card A)
    (hcard : Fintype.card A = Fintype.card B) :
    (∃ y, Transport cost y) ↔ ∃ σ : A ≃ B, ∀ i, cost i (σ i) = 0 := by
  constructor
  · rintro ⟨y,h⟩
    have hp : 0 < mass A := by
      have hpos : 0 < Fintype.card A := by omega
      unfold mass
      positivity
    have hm : mass B = mass A := by simp [mass,hcard]
    obtain ⟨σ,hσ⟩ := support_matching hp hcard y h.nn h.row (fun j => (h.col j).trans hm)
    exact ⟨σ,fun i => (mul_eq_zero.mp (h.free i _)).resolve_right (hσ i).ne'⟩
  · rintro ⟨σ,hσ⟩
    exact ⟨_,matching σ hσ⟩

/-- A transport with real entries exists exactly when the integer flow
test saturates every supply and demand. No rationality of the costs or
the input transport is required. -/
theorem transport_iff_flow {cost : A → B → ℝ} (ha : 2 ≤ Fintype.card A)
    (hb : 2 ≤ Fintype.card B) :
    (∃ y, Transport cost y) ↔ ∃ f : A → B → ℕ,
      (∀ i, ∑ j, f i j = Fintype.card B) ∧
      (∀ j, ∑ i, f i j = Fintype.card A) ∧
      ∀ i j, f i j ≠ 0 → cost i j = 0 := by
  constructor
  · rintro ⟨y,h⟩
    let z (i : A × B) (j : B × A) := y i.1 j.1
    have hr (i : A × B) : ∑ j, z i j = 1 := by
      rw [Fintype.sum_prod_type_right]
      simp only [z,h.row]
      exact (mass_bounds ha).2.2
    have hc (j : B × A) : ∑ i, z i j = 1 := by
      rw [Fintype.sum_prod_type_right]
      simp only [z,h.col]
      exact (mass_bounds hb).2.2
    obtain ⟨σ,hσ⟩ := support_matching zero_lt_one (by simp [mul_comm]) z
      (fun i j => h.nn i.1 j.1) hr hc
    let f := fun i j => ∑ b : B, if (σ (i,b)).1 = j then (1 : ℕ) else 0
    refine ⟨f,fun i => ?_,fun j => ?_,fun i j hv => ?_⟩
    · unfold f
      rw [sum_comm]
      simp
    · let ind := fun t : B × A => if t.1 = j then (1 : ℕ) else 0
      calc
        _ = ∑ t, ind (σ t) := (Fintype.sum_prod_type _).symm
        _ = ∑ t, ind t := σ.sum_comp ind
        _ = _ := by rw [Fintype.sum_prod_type_right]; simp [ind]
    · by_contra hne
      refine hv (sum_eq_zero fun b _ => ite_eq_right fun he => hne ?_)
      rw [← he]
      exact (mul_eq_zero.mp (h.free i _)).resolve_right (hσ (i,b)).ne'
  · rintro ⟨f,hs,hd,hz⟩
    exact ⟨_,flow ha hb f hs hd hz⟩

/-- Every block that charges only equal labels admits the witness. -/
theorem potts_transport {cost : A → A → ℝ} (ha : 2 ≤ Fintype.card A)
    (hoff : ∀ i j, i ≠ j → cost i j = 0) : ∃ y, Transport cost y := by
  let y (i j : A) : ℝ := if i = j then 0 else 1
  have hpos : 0 < ((Fintype.card A : ℝ) - 1) := by
    have h : (2 : ℝ) ≤ Fintype.card A := by exact_mod_cast ha
    linarith
  have hr (i : A) : ∑ j, y i j = (Fintype.card A : ℝ) - 1 := by
    rw [← sum_erase_add _ _ (mem_univ i), sum_congr rfl
      (show ∀ j ∈ univ.erase i, y i j = (1 : ℝ) from
        fun j hj => ite_eq_right (mem_erase.mp hj).1.symm)]
    simp [y, Nat.cast_sub (by omega : 1 ≤ Fintype.card A)]
  have hc (j : A) : ∑ i, y i j = (Fintype.card A : ℝ) - 1 := by
    simpa [y,eq_comm] using hr j
  obtain ⟨σ,hσ⟩ := support_matching hpos rfl y (fun i j => by
    unfold y
    split <;> simp) hr hc
  exact ⟨_, matching σ fun i => hoff i _ fun he => (hσ i).ne' (ite_eq_left he)⟩

section Separation

variable {V R : Type*} (rows : V → Finset R) (products : Finset (V × V))

/-- Each represented product is listed in one orientation. Both endpoints
propose the rows which separate them. The union removes duplicate proposals. -/
def candidates : Finset (R × V) :=
  products.biUnion fun e =>
    ((rows e.1 \ rows e.2).image fun r => (r,e.2)) ∪
    ((rows e.2 \ rows e.1).image fun r => (r,e.1))

theorem mem_candidates (r : R) (j : V) :
    (r,j) ∈ candidates rows products ↔
      r ∉ rows j ∧ ∃ i, r ∈ rows i ∧ ((i,j) ∈ products ∨ (j,i) ∈ products) := by
  simp only [candidates, mem_biUnion, Prod.exists, mem_union, mem_image, mem_sdiff, Prod.mk.injEq]
  constructor
  · rintro ⟨i,k,h,⟨s,⟨hs,hn⟩,rfl,rfl⟩|⟨s,⟨hs,hn⟩,rfl,rfl⟩⟩
    · exact ⟨hn,i,hs,.inl h⟩
    · exact ⟨hn,k,hs,.inr h⟩
  · rintro ⟨hn,i,hi,h|h⟩
    · exact ⟨i,j,h,.inl ⟨r,⟨hi,hn⟩,rfl,rfl⟩⟩
    · exact ⟨j,i,h,.inr ⟨r,⟨hi,hn⟩,rfl,rfl⟩⟩

/-- The number of distinct row and multiplier pairs cannot exceed the
total number of incident rows scanned from the product endpoints. -/
theorem candidate_bound :
    (candidates rows products).card ≤ ∑ e ∈ products, ((rows e.1).card + (rows e.2).card) := by
  refine card_biUnion_le.trans (sum_le_sum fun e _ => (card_union_le _ _).trans ?_)
  exact Nat.add_le_add (card_image_le.trans (card_le_card sdiff_subset))
    (card_image_le.trans (card_le_card sdiff_subset))

end Separation

/-- Only the side selected by the sign of a nonzero reduced cost is
needed for an LP lower bound, even on a one-sided column. -/
theorem lp_selected_sides (d : ℝ) (M : A → B → ℝ) (π side : A → ℝ) (c z r bound : B → ℝ)
    (pos : ∀ i, 0 < π i → side i ≤ ∑ j, M i j * z j)
    (neg : ∀ i, π i < 0 → (∑ j, M i j * z j) ≤ side i)
    (lo : ∀ j, 0 < r j → bound j ≤ z j) (hi : ∀ j, r j < 0 → z j ≤ bound j)
    (residual : ∀ j, r j = c j - ∑ i, π i * M i j) :
    d + (∑ i, π i * side i) + ∑ j, r j * bound j ≤ d + ∑ j, c j * z j := by
  let l := fun j => if 0 < r j then bound j else z j
  let u := fun j => if r j < 0 then bound j else z j
  have box (j) (_ : r j ≠ 0) : z j ∈ Set.Icc (l j) (u j) := by
    constructor
    · unfold l
      split
      · exact lo j ‹_›
      · exact le_rfl
    · unfold u
      split
      · exact hi j ‹_›
      · exact le_rfl
  have selected (j) : min (r j * l j) (r j * u j) = r j * bound j := by
    rcases lt_trichotomy (r j) 0 with h|h|h
    · simp only [l,u,ite_eq_left h,ite_eq_right h.not_gt]
      exact min_eq_right (mul_le_mul_of_nonpos_left (hi j h) h.le)
    · simp [h]
    · simp only [l,u,ite_eq_left h,ite_eq_right h.not_gt]
      exact min_eq_left (mul_le_mul_of_nonneg_left (lo j h) h.le)
  simpa only [selected] using lp_bound d M π side c z r l u pos neg box residual

end Minlp.OneHotRLT
