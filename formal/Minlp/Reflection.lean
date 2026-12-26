module

public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Data.Finset.Sort
public import Mathlib.Data.List.Lex
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Order.Prod.Lex.Basic
public import Mathlib.Order.Interval.Finset.Fin

@[expose] public section

/-!
# Choosing a coordinate section of minimum reach

The coordinate sections in `report/topics/reflection-rescue/method.tex`.
We use the translation subspace directly. The polynomial may have any
degree. Computing a basis by a Walsh transform is a separate question.
-/

namespace Minlp.Reflection

open Finset Function

variable {ι : Type*} [Fintype ι]
variable {K : Type*} [Field K]

/-- Restrict a translation to the proposed pivot coordinates. -/
def restrict (G : Submodule K (ι → K)) (P : Finset ι) : G →ₗ[K] (P → K) where
  toFun g i := g.val i.val
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Full rank on exactly as many coordinates as the dimension of the group.
Bijectivity is independent of the chosen basis. -/
def FullRank (G : Submodule K (ι → K)) (P : Finset ι) : Prop :=
  Bijective (restrict G P)

omit [Fintype ι] in
theorem FullRank.card {G : Submodule K (ι → K)} {P : Finset ι} (h : FullRank G P) :
    P.card = Module.finrank K G := by
  simpa [Module.finrank_pi] using (LinearEquiv.ofBijective (restrict G P) h).finrank_eq.symm

/-- A smallest set of coordinates distinguishing all translations is full rank.
Each coordinate is indispensable, so the image contains every coordinate vector. -/
theorem exists_fullRank (G : Submodule K (ι → K)) : ∃ P, FullRank G P := by
  classical
  let separates (P : Finset ι) := ∀ g : G, (∀ i ∈ P, g.val i = 0) → g = 0
  have hall : separates univ := by
    intro g hg
    exact Subtype.ext (funext fun i => hg i (mem_univ _))
  obtain ⟨P,hP,hmin⟩ := exists_min_image (univ.filter separates) card
    ⟨univ, mem_filter.mpr ⟨mem_univ _, hall⟩⟩
  have sep := (mem_filter.mp hP).2
  refine ⟨P, ?_, ?_⟩
  · apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro g e
    exact sep g fun i hi => congrFun e ⟨i,hi⟩
  · apply LinearMap.range_eq_top.mp
    apply top_unique
    rw [← LinearMap.iSup_range_single K (fun _ : P => K)]
    apply iSup_le
    intro i
    have critical : ¬ separates (P.erase i.val) := by
      intro h
      exact (not_le.mpr (card_erase_lt_of_mem i.property))
        (hmin _ (mem_filter.mpr ⟨mem_univ _, h⟩))
    unfold separates at critical
    push Not at critical
    obtain ⟨g,hg,ne⟩ := critical
    have nz : g.val i.val ≠ 0 := by
      intro hi
      apply ne
      apply sep
      intro j hj
      by_cases hji : j = i.val
      · exact hji.symm ▸ hi
      · exact hg j (mem_erase.mpr ⟨hji,hj⟩)
    rintro _ ⟨a,rfl⟩
    refine ⟨(a / g.val i.val) • g, ?_⟩
    funext j
    change (a / g.val i.val) * g.val j.val = (Pi.single i a : P → K) j
    by_cases e : j = i
    · subst j
      simp [nz]
    · rw [Pi.single_eq_of_ne e, hg _ (mem_erase.mpr ⟨fun h => e (Subtype.ext h),j.property⟩),
        mul_zero]

/-- The set visited by the search. Only subsets of the required size are tested. -/
noncomputable def candidates (G : Submodule K (ι → K)) : Finset (Finset ι) := by
  classical
  exact (univ.powersetCard (Module.finrank K G)).filter (FullRank G)

theorem mem_candidates (G : Submodule K (ι → K)) (P : Finset ι) :
    P ∈ candidates G ↔ FullRank G P := by
  classical
  rw [candidates, mem_filter, mem_powersetCard]
  exact ⟨And.right, fun h => ⟨⟨subset_univ _, h.card⟩, h⟩⟩

theorem search_bound (G : Submodule K (ι → K)) :
    (candidates G).card ≤ (Fintype.card ι).choose (Module.finrank K G) := by
  classical
  unfold candidates
  exact (card_filter_le ..).trans_eq (by rw [card_powersetCard, card_univ])

omit [Fintype ι] in
/-- There is precisely one translation bringing a given point to the section. -/
theorem FullRank.zero_pivots {G : Submodule K (ι → K)} {P : Finset ι} (h : FullRank G P)
    (x : ι → K) : ∃! g : G, ∀ i ∈ P, (x + g.val) i = 0 := by
  obtain ⟨g, hg⟩ := h.surjective (fun i => -x i.val)
  refine ⟨g, ?_, ?_⟩
  · intro i hi
    have hg' : g.val i = -x i := congrFun hg ⟨i, hi⟩
    simp [hg']
  · intro k hk
    apply h.injective
    rw [hg]
    funext i
    exact eq_neg_of_add_eq_zero_right (hk i.val i.property)

variable [LinearOrder ι]

/-- A sparse multilinear polynomial, including its constant as the empty key.
On the Boolean cube a monomial contributes exactly when all its bits are set. -/
def value (c : Finset ι →₀ ℤ) (x : ι → ZMod 2) : ℤ :=
  ∑ M ∈ c.support, if ∀ i ∈ M, x i ≠ 0 then c M else 0

/-- The full reflection group defined without choosing generators. -/
def reflections (c : Finset ι →₀ ℤ) : Submodule (ZMod 2) (ι → ZMod 2) where
  carrier := {g | ∀ x, value c (x + g) = value c x}
  zero_mem' := by intro x; rw [add_zero]
  add_mem' := by
    intro g h hg hh x
    rw [← add_assoc, hh, hg]
  smul_mem' := by
    intro a g hg x
    have binary : ∀ u : ZMod 2, u = 0 ∨ u = 1 := by decide
    rcases binary a with rfl | rfl
    · rw [zero_smul, add_zero]
    · rw [one_smul, hg]

def surviving (c : Finset ι →₀ ℤ) (P : Finset ι) : Finset (Finset ι) :=
  c.support.filter (fun M => Disjoint M P)

/-- Insert zero pivots, keeping the original order of all remaining coordinates. -/
def lift (P : Finset ι) (y : Fin Pᶜ.card → ZMod 2) (i : ι) : ZMod 2 :=
  if hi : i ∈ Pᶜ then y ((Pᶜ.orderIsoOfFin rfl).symm ⟨i,hi⟩) else 0

def reduced (c : Finset ι →₀ ℤ) (P : Finset ι) (y : Fin Pᶜ.card → ZMod 2) : ℤ :=
  ∑ M ∈ surviving c P, if ∀ i ∈ M, lift P y i ≠ 0 then c M else 0

theorem reduced_eq (c : Finset ι →₀ ℤ) (P : Finset ι) (y : Fin Pᶜ.card → ZMod 2) :
    reduced c P y = value c (lift P y) := by
  apply sum_filter_of_ne
  intro M _ hm
  rw [disjoint_left]
  intro i hi hip
  have : ¬ ∀ j ∈ M, lift P y j ≠ 0 := fun h => h i hi (by simp [lift, hip])
  exact hm (by simp [this])

/-- An invariant polynomial attains exactly the same values on the compressed cube.
Thus each optimizer of the reduced problem lifts to an optimizer of the original. -/
theorem FullRank.preserve {G : Submodule (ZMod 2) (ι → ZMod 2)} {P : Finset ι}
    (h : FullRank G P) {c : Finset ι →₀ ℤ}
    (inv : ∀ (x : ι → ZMod 2) (g : G), value c (x + g.val) = value c x) :
    Set.range (reduced c P) = Set.range (value c) := by
  ext v
  constructor
  · rintro ⟨y, rfl⟩
    exact ⟨lift P y, (reduced_eq c P y).symm⟩
  · rintro ⟨x, rfl⟩
    obtain ⟨g, hg, _⟩ := h.zero_pivots x
    let z := x + g.val
    let y := fun j : Fin Pᶜ.card => z ((Pᶜ.orderIsoOfFin rfl) j).val
    have hy : lift P y = z := by
      funext i
      unfold lift
      split
      · simp only [y, OrderIso.apply_symm_apply]
      · rename_i hi
        exact (hg i (by simpa using hi)).symm
    exact ⟨y, (reduced_eq c P y).trans (by rw [hy]; exact inv x g)⟩

/-- Number of remaining coordinates in the original closed interval. -/
def width (P : Finset ι) (i j : ι) : ℕ :=
  (Pᶜ.filter fun k => i ≤ k ∧ k ≤ j).card

/-- This count is the exact span in renumbered coordinates, using the
same order isomorphism as the lift. Reversed endpoints give zero. -/
theorem width_eq (P : Finset ι) (i j : ↥(Pᶜ : Finset ι)) :
    width P i.val j.val =
      ((Pᶜ.orderIsoOfFin rfl).symm j).val + 1 - ((Pᶜ.orderIsoOfFin rfl).symm i).val := by
  let e := Pᶜ.orderIsoOfFin rfl
  rw [← Fin.card_Icc]
  symm
  refine card_bij (fun k _ => (e k).val) ?_ ?_ ?_
  · intro k hk
    obtain ⟨l,r⟩ := mem_Icc.mp hk
    exact mem_filter.mpr ⟨(e k).property, e.symm_apply_le.mp l, e.le_symm_apply.mp r⟩
  · intro k _ l _ h
    exact e.injective (Subtype.ext h)
  · intro k hk
    obtain ⟨h,l,r⟩ := mem_filter.mp hk
    refine ⟨e.symm ⟨k,h⟩, mem_Icc.mpr ⟨e.symm.monotone l, e.symm.monotone r⟩, ?_⟩
    rw [e.apply_symm_apply]

def span (P M : Finset ι) := M.sup fun i => M.sup (width P i)

/-- Only the extreme endpoints matter. For the constant monomial the
definition of span gives zero without choosing endpoints. -/
theorem span_eq (P M : Finset ι) (h : M.Nonempty) :
    span P M = width P (M.min' h) (M.max' h) := by
  apply le_antisymm
  · refine Finset.sup_le fun i hi => Finset.sup_le fun j hj => card_le_card ?_
    intro k hk
    obtain ⟨hm,l,r⟩ := mem_filter.mp hk
    exact mem_filter.mpr ⟨hm,(M.min'_le i hi).trans l,r.trans (M.le_max' j hj)⟩
  · exact le_trans (le_sup (f := width P (M.min' h)) (M.max'_mem h))
      (le_sup (f := fun i => M.sup (width P i)) (M.min'_mem h))

def reach (c : Finset ι →₀ ℤ) (P : Finset ι) : ℕ :=
  (surviving c P).sup (span P)

/-- A complete test for a target reach. A monomial meeting a pivot vanishes.
For each surviving term every pivot in its interval shaves one position off
the span, including pivots absent from the term itself. -/
theorem reach_le_iff (c : Finset ι →₀ ℤ) (P : Finset ι) (W : ℕ) :
    reach c P ≤ W ↔ ∀ M ∈ c.support, Disjoint M P → ∀ i ∈ M, ∀ j ∈ M,
      width ∅ i j ≤ W + (P.filter fun k => i ≤ k ∧ k ≤ j).card := by
  have count (i j : ι) : width ∅ i j =
      width P i j + (P.filter fun k => i ≤ k ∧ k ≤ j).card := by
    let S := univ.filter (fun k => i ≤ k ∧ k ≤ j)
    have h₁ : S \ P = Pᶜ.filter fun k => i ≤ k ∧ k ≤ j := by
      ext k
      simp [S, and_comm]
    have h₂ : S ∩ P = P.filter fun k => i ≤ k ∧ k ≤ j := by
      ext k
      simp [S, and_comm]
    have h := card_sdiff_add_card_inter S P
    rw [h₁, h₂] at h
    simpa [width, S] using h.symm
  simp only [reach, surviving, span, Finset.sup_le_iff, mem_filter, and_imp, count,
    Nat.add_le_add_iff_right]

/-- Number of preceding bits retained by the window algorithm, with the
chapter's conventions for an empty cube or a constant/linear objective. -/
def bits (c : Finset ι →₀ ℤ) (P : Finset ι) : ℕ :=
  min Pᶜ.card (max 2 (reach c P) - 1)

/-- After processing the first k coordinates, a term still to be charged
depends only on the last window of the prefix and on the suffix. -/
theorem window (c : Finset ι →₀ ℤ) (P M : Finset ι) (hM : M ∈ surviving c P)
    (k : ℕ) (j : ↥(Pᶜ : Finset ι)) (hj : j.val ∈ M)
    (later : k ≤ ((Pᶜ.orderIsoOfFin rfl).symm j).val)
    (y z : Fin Pᶜ.card → ZMod 2) (agree : ∀ t : Fin Pᶜ.card, k - bits c P ≤ t.val → y t = z t) :
    ∀ i ∈ M, lift P y i = lift P z i := by
  intro i hi
  have free : i ∈ Pᶜ := mem_compl.mpr (disjoint_left.mp (mem_filter.mp hM).2 hi)
  have hw : width P i j.val ≤ reach c P :=
    (le_sup (f := width P i) hj).trans
      ((le_sup (f := fun a => M.sup (width P a)) hi).trans (le_sup (f := span P) hM))
  rw [width_eq P ⟨i,free⟩ j] at hw
  simp only [lift, dite_eq_left free]
  apply agree
  have hj' := ((Pᶜ.orderIsoOfFin rfl).symm j).isLt
  unfold bits
  omega

/-- The solver breaks ties by the number of surviving terms and then by
the increasing list of pivot positions. -/
def score (c : Finset ι →₀ ℤ) (P : Finset ι) : ℕ ×ₗ ℕ ×ₗ List ι :=
  toLex (reach c P, toLex ((surviving c P).card, P.sort))

/-- Some full-rank section wins the complete lexicographic search. Its
compressed reach and table size are minimal among all full-rank sections. -/
theorem best_section (G : Submodule (ZMod 2) (ι → ZMod 2)) (c : Finset ι →₀ ℤ) :
    ∃ P, FullRank G P ∧ ∀ Q, FullRank G Q →
      score c P ≤ score c Q ∧ reach c P ≤ reach c Q ∧
        2 ^ bits c P ≤ (2 : ℕ) ^ bits c Q := by
  obtain ⟨R,hR⟩ := exists_fullRank G
  obtain ⟨P,hP,best⟩ := exists_min_image (candidates G) (score c)
    ⟨R, (mem_candidates G R).mpr hR⟩
  have hp := (mem_candidates G P).mp hP
  refine ⟨P,hp,fun Q hQ => ?_⟩
  have h := best Q ((mem_candidates G Q).mpr hQ)
  have r : reach c P ≤ reach c Q := by
    rcases Prod.Lex.le_iff.mp h with lt | ⟨eq,_⟩
    · exact le_of_lt lt
    · exact le_of_eq eq
  refine ⟨h, r, Nat.pow_le_pow_right (by decide) ?_⟩
  unfold bits
  rw [card_compl, card_compl, hp.card, hQ.card]
  omega

/-- Solve on a section of minimum reach. Every minimizer of its compressed
polynomial is sent to a global minimizer by zero insertion. -/
theorem optimal_reduction (c : Finset ι →₀ ℤ) :
    ∃ P, FullRank (reflections c) P ∧
      (∀ Q, FullRank (reflections c) Q → score c P ≤ score c Q ∧
        reach c P ≤ reach c Q ∧ 2 ^ bits c P ≤ (2 : ℕ) ^ bits c Q) ∧
      ∀ y, (∀ z, reduced c P y ≤ reduced c P z) ↔
        ∀ x, value c (lift P y) ≤ value c x := by
  obtain ⟨P,hP,best⟩ := best_section (reflections c) c
  refine ⟨P,hP,best,fun y => ⟨?_,?_⟩⟩
  · intro h x
    obtain ⟨z,hz⟩ := (show value c x ∈ Set.range (reduced c P) by
      rw [hP.preserve (c := c) (fun a g => g.property a)]
      exact Set.mem_range_self _)
    rw [← reduced_eq, ← hz]
    exact h z
  · intro h z
    rw [reduced_eq, reduced_eq]
    exact h _

end Minlp.Reflection
