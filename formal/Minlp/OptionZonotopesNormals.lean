module

public import Mathlib.LinearAlgebra.Dual.Lemmas
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Finite support directions for option polytopes

A separating functional with prescribed maximizing vertices can be rotated until
its ties span a hyperplane in the direction space. This argument works even when
some selectors are zero. It avoids a limit argument at the boundary of the simplex.
-/

open Set Submodule Module

namespace Minlp.OptionZonotopes

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- Tied vertex displacements for the normal `n`. -/
def ties (A : Set E) (n : E →ₗ[ℝ] ℝ) := {v ∈ A | n v = 0}

/-- Half-spaces in the normal space, with a strict violation in direction `z`. -/
def separates (A : Set E) (z : E) (n : E →ₗ[ℝ] ℝ) : Prop :=
  (∀ v ∈ A, n v ≤ 0) ∧ 0 < n z

private theorem escape {W : Submodule ℝ E} {d : E} (hd : d ∉ W) :
    ∃ g : E →ₗ[ℝ] ℝ, 0 < g d ∧ W ≤ g.ker := by
  obtain ⟨g,hg,h⟩ := exists_dual_map_eq_bot_of_notMem hd inferInstance
  have hh : W ≤ g.ker := by
    intro x hx
    have hm : g x ∈ W.map g := ⟨x,hx,rfl⟩
    rwa [h,mem_bot,← LinearMap.mem_ker] at hm
  rcases hg.lt_or_gt with hlt|hgt
  · refine ⟨-g,by simpa using neg_pos.mpr hlt,?_⟩
    intro x hx
    simp [LinearMap.mem_ker.mp (hh hx)]
  · exact ⟨g,hgt,hh⟩

/-- Move up to the first new tie. Old ties and the strict violation persist. -/
private theorem tilt {A : Set E} (hA : A.Finite) {z : E} {n g : E →ₗ[ℝ] ℝ}
    (hn : separates A z n) (hz : g z = 0) (hg : span ℝ (ties A n) ≤ g.ker)
    (hd : ∃ d ∈ A, 0 < g d) :
    ∃ m, separates A z m ∧ ties A n ⊂ ties A m := by
  let S := {v ∈ A | 0 < g v}
  let ratio (v : E) := -n v / g v
  have hS : S.Finite := hA.sep _
  obtain ⟨d,hd₀,hgd⟩ := hd
  obtain ⟨a,⟨ha,ha'⟩,hmin⟩ := hS.exists_minimalFor ratio S ⟨d,hd₀,hgd⟩
  have hzero : ∀ v ∈ ties A n, g v = 0 :=
    fun _ h => LinearMap.mem_ker.mp (hg (subset_span h))
  have hr : 0 ≤ ratio a := div_nonneg (neg_nonneg.mpr (hn.1 a ha)) ha'.le
  let m := n + ratio a • g
  have hm (v : E) : m v = n v + ratio a * g v := rfl
  refine ⟨m,⟨?_,by rw [hm,hz,mul_zero,add_zero]; exact hn.2⟩,?_,?_⟩
  · intro v hv
    rw [hm]
    by_cases hv' : 0 < g v
    · have hle : ratio a ≤ ratio v := le_of_not_gt fun h =>
        h.not_ge (hmin (show v ∈ S from ⟨hv,hv'⟩) h.le)
      have hmul := (le_div_iff₀ hv').mp hle
      exact le_trans (add_le_add_right hmul _) (add_neg_cancel _).le
    · exact add_nonpos (hn.1 v hv) (mul_nonpos_of_nonneg_of_nonpos hr (not_lt.mp hv'))
  · intro v hv
    exact ⟨hv.1,by rw [hm,hv.2,hzero v hv]; simp⟩
  · intro sub
    have ha0 : m a = 0 := by
      rw [hm,show ratio a = -n a / g a from rfl,div_mul_cancel₀ _ ha'.ne',add_neg_cancel]
    exact ha'.ne' (hzero a (sub ⟨ha,ha0⟩))

theorem maximal_ties {A : Set E} (hA : A.Finite) {z : E} (hz : z ∈ span ℝ A)
    (h : ∃ f, separates A z f) :
    ∃ n, separates A z n ∧ span ℝ (ties A n) ⊔ ℝ ∙ z = span ℝ A := by
  let F := {S | ∃ n, separates A z n ∧ ties A n = S}
  have hF : F.Finite := hA.finite_subsets.subset (by
    rintro _ ⟨n,_,rfl⟩ v hv
    exact hv.1)
  obtain ⟨f,hf⟩ := h
  obtain ⟨_,⟨n,hn,rfl⟩,hmax⟩ := hF.exists_maximalFor id F ⟨_,f,hf,rfl⟩
  refine ⟨n,hn,le_antisymm (sup_le (span_mono fun _ hv => hv.1)
    ((span_singleton_le_iff_mem _ _).mpr hz)) (span_le.mpr ?_)⟩
  intro d hd
  by_contra hdm
  obtain ⟨g,hg,hg'⟩ := escape hdm
  obtain ⟨m,hm,hsub⟩ := tilt hA hn
    (LinearMap.mem_ker.mp (hg' (mem_sup_right (mem_span_singleton_self z))))
    (le_sup_left.trans hg') ⟨d,hd,hg⟩
  exact hsub.2 (hmax (show ties A m ∈ F from ⟨m,hm,rfl⟩) hsub.1)

/-- The input direction list may merge parallel and antiparallel vectors. -/
def covers (D : Finset E) (A : Set E) : Prop :=
  ∀ v ∈ A, v ≠ 0 → ∃ d ∈ D, ∃ c : ℝ, c ≠ 0 ∧ c • d = v

private theorem extract {D : Finset E} {A : Set E} (hD : covers D A) :
    ∃ B : Finset E, B ⊆ D ∧ span ℝ (B : Set E) = span ℝ A ∧
      B.card = finrank ℝ (span ℝ A) := by
  let S := {d ∈ (D : Set E) | d ∈ span ℝ A}
  have hS : span ℝ S = span ℝ A := by
    refine le_antisymm (span_le.mpr fun _ h => h.2) (span_le.mpr ?_)
    intro v hv
    by_cases h : v = 0
    · exact h ▸ zero_mem _
    obtain ⟨d,hd,c,hc,rfl⟩ := hD v hv h
    exact smul_mem _ c (subset_span ⟨hd,((span ℝ A).smul_mem_iff hc).mp (subset_span hv)⟩)
  obtain ⟨B,hB,hspan,hlin⟩ := exists_linearIndependent ℝ S
  have hfin : B.Finite := D.finite_toSet.subset fun _ h => (hB h).1
  refine ⟨hfin.toFinset, fun d hd => (hB (hfin.mem_toFinset.mp hd)).1,?_,?_⟩
  · rw [hfin.coe_toFinset,hspan,hS]
  · rw [← hS,← hspan,finrank_span_set_eq_ncard (show LinearIndepOn ℝ id B from hlin),
      ← ncard_coe_finset,hfin.coe_toFinset]

/-- In the dual space, either perpendicular in a plane or either cross-product
orientation in three dimensions can be used. Only its restriction to L matters. -/
def normalRule (L : Submodule ℝ E) (u : Finset E → (E →ₗ[ℝ] ℝ)) : Prop :=
  ∀ B : Finset E, span ℝ (B : Set E) < L → B.card + 1 = finrank ℝ L →
    B.card = finrank ℝ (span ℝ (B : Set E)) → span ℝ (B : Set E) ≤ (u B).ker ∧ ¬ L ≤ (u B).ker

theorem exists_normalRule (L : Submodule ℝ E) : ∃ u, normalRule L u := by
  classical
  have h (B : Finset E) : ∃ n : E →ₗ[ℝ] ℝ, span ℝ (B : Set E) < L →
      span ℝ (B : Set E) ≤ n.ker ∧ ¬ L ≤ n.ker := by
    by_cases hlt : span ℝ (B : Set E) < L
    · obtain ⟨d,hd,hnd⟩ := IsConcreteLE.exists_of_lt hlt
      obtain ⟨g,hg,hg'⟩ := escape hnd
      exact ⟨g,fun _ => ⟨hg',fun he => hg.ne' (LinearMap.mem_ker.mp (he hd))⟩⟩
    · exact ⟨0,fun h' => (hlt h').elim⟩
  choose u hu using h
  exact ⟨u,fun B hB _ _ => hu B hB⟩

/-- Subsets of size r−1 of the direction list, omitting dependent subsets. -/
noncomputable def frames (L : Submodule ℝ E) (D : Finset E) : Finset (Finset E) := by
  classical
  exact (D.powersetCard (finrank ℝ L - 1)).filter
    (fun B => span ℝ (B : Set E) ≤ L ∧ finrank ℝ (span ℝ (B : Set E)) + 1 = finrank ℝ L)

/-- The finite list uses both orientations of each normal. -/
def candidates (L : Submodule ℝ E) (D : Finset E)
    (u : Finset E → (E →ₗ[ℝ] ℝ)) : Set (E →ₗ[ℝ] ℝ) :=
  u '' (frames L D : Set (Finset E)) ∪ (fun B => -u B) '' (frames L D : Set (Finset E))

theorem candidates_finite (L : Submodule ℝ E) (D : Finset E)
    (u : Finset E → (E →ₗ[ℝ] ℝ)) : (candidates L D u).Finite :=
  ((frames L D).finite_toSet.image _).union ((frames L D).finite_toSet.image _)

theorem candidate_count (L : Submodule ℝ E) (D : Finset E)
    (u : Finset E → (E →ₗ[ℝ] ℝ)) :
    (candidates L D u).ncard ≤ 2 * D.card.choose (finrank ℝ L - 1) := by
  classical
  have h : (frames L D : Set (Finset E)).ncard ≤ D.card.choose (finrank ℝ L - 1) := by
    rw [ncard_coe_finset,← Finset.card_powersetCard]
    exact Finset.card_filter_le _ _
  rw [two_mul]
  exact (ncard_union_le _ _).trans (Nat.add_le_add ((ncard_image_le (frames L D).finite_toSet).trans h)
    ((ncard_image_le (frames L D).finite_toSet).trans h))

private theorem transfer {A : Set E} {z : E} {n g : E →ₗ[ℝ] ℝ}
    (hn : separates A z n) (hspan : span ℝ (ties A n) ⊔ ℝ ∙ z = span ℝ A)
    (hg : span ℝ (ties A n) ≤ g.ker) (hgz : 0 < g z) :
    separates A z g ∧ ties A n ⊆ ties A g := by
  refine ⟨⟨?_,hgz⟩,fun _ hv => ⟨hv.1,LinearMap.mem_ker.mp (hg (subset_span hv))⟩⟩
  intro v hv
  have h : v ∈ span ℝ (ties A n) ⊔ ℝ ∙ z := hspan.symm ▸ subset_span hv
  obtain ⟨w,hw,cz,hcz,rfl⟩ := mem_sup.mp h
  obtain ⟨c,rfl⟩ := mem_span_singleton.mp hcz
  have hnw : span ℝ (ties A n) ≤ n.ker := span_le.mpr fun _ h => LinearMap.mem_ker.mpr h.2
  have hd := hn.1 _ hv
  rw [map_add,map_smul,smul_eq_mul,LinearMap.mem_ker.mp (hnw hw),zero_add] at hd
  rw [map_add,map_smul,smul_eq_mul,LinearMap.mem_ker.mp (hg hw),zero_add]
  exact mul_nonpos_of_nonpos_of_nonneg (nonpos_of_mul_nonpos_left hd hn.2) hgz.le

variable [FiniteDimensional ℝ E]

set_option maxHeartbeats 450000 in
/-- The finite list contains a separating normal with a codimension-one
space of tied displacements. The list does not depend on the test point. -/
theorem finite_separator {A : Set E} (hA : A.Finite) {z : E} (hz : z ∈ span ℝ A)
    {D : Finset E} (hD : covers D A) {u : Finset E → (E →ₗ[ℝ] ℝ)}
    (hu : normalRule (span ℝ A) u) (h : ∃ f, separates A z f) :
    ∃ g ∈ candidates (span ℝ A) D u, separates A z g ∧
      finrank ℝ (span ℝ (ties A g)) + 1 = finrank ℝ (span ℝ A) := by
  obtain ⟨n,hn,hspan⟩ := maximal_ties hA hz h
  let W := span ℝ (ties A n)
  have hW : W ≤ span ℝ A := span_mono fun _ h => h.1
  have hnW : W ≤ n.ker := span_le.mpr fun _ h => LinearMap.mem_ker.mpr h.2
  have hzW : z ∉ W := fun h => hn.2.ne' (LinearMap.mem_ker.mp (hnW h))
  have hr : finrank ℝ W + 1 = finrank ℝ (span ℝ A) :=
    (finrank_sup_span_singleton hzW).symm.trans (by rw [hspan])
  obtain ⟨B,hBD,hB,hcard⟩ := extract (D := D) (A := ties A n) fun v hv => hD v hv.1
  have hmem : B ∈ frames (span ℝ A) D := by
    classical
    apply Finset.mem_filter.mpr
    rw [hB]
    exact ⟨Finset.mem_powersetCard.mpr ⟨hBD,by rw [hcard,← hr]; rfl⟩,hW,hr⟩
  have hlt : span ℝ (B : Set E) < span ℝ A := by
    rw [hB]
    exact lt_of_le_not_ge hW (fun h => hzW (h hz))
  obtain ⟨hk,hne⟩ := hu B hlt (by rw [hcard]; exact hr) (by rw [hB,hcard])
  rw [hB] at hk
  have hnon : u B z ≠ 0 := by
    intro hzero
    apply hne
    rw [← hspan]
    exact sup_le hk ((span_singleton_le_iff_mem _ _).mpr (LinearMap.mem_ker.mpr hzero))
  have hdir : ∃ g ∈ candidates (span ℝ A) D u, W ≤ g.ker ∧ 0 < g z := by
    rcases hnon.lt_or_gt with hneg|hpos
    · refine ⟨-u B,Or.inr ⟨B,hmem,rfl⟩,?_,neg_pos.mpr hneg⟩
      intro x hx
      simp [LinearMap.mem_ker.mp (hk hx)]
    · exact ⟨u B,Or.inl ⟨B,hmem,rfl⟩,hk,hpos⟩
  obtain ⟨g,hg,hgW,hgz⟩ := hdir
  obtain ⟨hg',hsub⟩ := transfer hn hspan hgW hgz
  have hker : span ℝ (ties A g) ≤ g.ker := span_le.mpr fun _ h => LinearMap.mem_ker.mpr h.2
  have hnot : z ∉ span ℝ (ties A g) := fun h => hgz.ne' (LinearMap.mem_ker.mp (hker h))
  refine ⟨g,hg,hg',le_antisymm ?_ ((hr.ge).trans (Nat.add_le_add_right (Submodule.finrank_mono (span_mono hsub)) 1))⟩
  rw [← finrank_sup_span_singleton hnot]
  exact Submodule.finrank_mono (sup_le (span_mono fun _ hv => hv.1) ((span_singleton_le_iff_mem _ _).mpr hz))

end Minlp.OptionZonotopes
