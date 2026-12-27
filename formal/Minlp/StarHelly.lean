module

public import Mathlib.Analysis.Convex.Radon
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# A common law for a star with prescribed center moments

Supplement B, signed-star-hulls, local approximation theorem.
Deleting three grid weights is injective on a common fiber of the mass,
mean and second moment. The remaining coordinates put the problem in the
right dimension for mathlib's finite Helly theorem.
-/

namespace Minlp.StarHelly

private theorem test_quadratic {J : Type*} [Fintype J] (g w : J → ℝ) (a b : ℝ) :
    ∑ j, w j * ((g j - a) * (g j - b)) =
      (∑ j, w j * (g j)^2) - (∑ j, w j * g j) * (a+b) + (∑ j, w j) * (a*b) := by
  rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- Two of the three exceptional indices disappear when we test against
the quadratic vanishing at their grid values. The last weight is determined. -/
private theorem recover {J : Type*} [Fintype J] (g : J → ℝ) (hg : Function.Injective g)
    (w v : J → ℝ) (mass : ∑ j, w j = ∑ j, v j)
    (mean : ∑ j, w j * g j = ∑ j, v j * g j)
    (second : ∑ j, w j * (g j)^2 = ∑ j, v j * (g j)^2)
    (a b c : J) (hca : c ≠ a) (hcb : c ≠ b)
    (hrest : ∀ j, j ≠ a → j ≠ b → j ≠ c → w j = v j) :
    w c = v c := by
  have hz : ∑ j, (w j - v j) * ((g j - g a) * (g j - g b)) = 0 := by
    conv_lhs => arg 2; ext j; rw [sub_mul]
    rw [Finset.sum_sub_distrib]
    rw [test_quadratic, test_quadratic, mass, mean, second, sub_self]
  rw [Finset.sum_eq_single c] at hz
  · exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right
      (mul_ne_zero (sub_ne_zero.mpr (hg.ne hca)) (sub_ne_zero.mpr (hg.ne hcb))))
  · intro j _ hjc
    by_cases hja : j = a
    · simp [hja]
    by_cases hjb : j = b
    · simp [hjb]
    simp [hrest j hja hjb hjc]
  · simp

/-- On any finite grid of distinct values, three weights are redundant
once the first three moments (including mass) are fixed. -/
theorem common_on_grid {ι J : Type*} [Fintype ι] [Fintype J]
    (g : J → ℝ) (hg : Function.Injective g)
    (a b c : J) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (m s : ℝ) (F : ι → Set (J → ℝ)) (hconv : ∀ i, Convex ℝ (F i))
    (hmom : ∀ i, ∀ w ∈ F i,
      (∑ j, w j) = 1 ∧ (∑ j, w j * g j) = m ∧ (∑ j, w j * (g j)^2) = s)
    (hloc : ∀ I : Finset ι, I.card ≤ Fintype.card J - 2 → ∃ w, ∀ i ∈ I, w ∈ F i) :
    ∃ w, ∀ i, w ∈ F i := by
  classical
  let T : Finset J := Finset.univ \ {a,b,c}
  have hdim : Module.finrank ℝ (T → ℝ) + 1 = Fintype.card J - 2 := by
    have hcard : ({a,b,c} : Finset J).card = 3 := by simp [hab,hac,hbc]
    have hle := Finset.card_le_univ ({a,b,c} : Finset J)
    rw [Module.finrank_pi, Fintype.card_coe, Finset.card_sdiff_of_subset
      (Finset.subset_univ _), Finset.card_univ]
    omega
  let project : (J → ℝ) →ₗ[ℝ] (T → ℝ) :=
    { toFun := fun w j => w j
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hcommon : (⋂ i ∈ (Finset.univ : Finset ι), project '' F i).Nonempty := by
    apply Convex.helly_theorem' (𝕜 := ℝ) (fun i _ => (hconv i).linear_image project)
    intro I _ hI
    rw [hdim] at hI
    obtain ⟨w, hw⟩ := hloc I hI
    exact ⟨project w, Set.mem_biInter fun i hi => ⟨w, hw i hi, rfl⟩⟩
  obtain ⟨y, hy⟩ := hcommon
  rcases isEmpty_or_nonempty ι with hempty | hne
  · exact ⟨0, fun i => isEmptyElim i⟩
  obtain ⟨i₀⟩ := hne
  obtain ⟨w, hw, hwy⟩ := Set.mem_iInter₂.mp hy i₀ (Finset.mem_univ _)
  refine ⟨w, fun i => ?_⟩
  obtain ⟨v, hv, hvy⟩ := Set.mem_iInter₂.mp hy i (Finset.mem_univ _)
  obtain ⟨hwm, hw₁, hw₂⟩ := hmom i₀ w hw
  obtain ⟨hvm, hv₁, hv₂⟩ := hmom i v hv
  have rest : ∀ j, j ≠ a → j ≠ b → j ≠ c → w j = v j := by
    intro j hja hjb hjc
    exact congrFun (hwy.trans hvy.symm) (⟨j, by simp [T, hja, hjb, hjc]⟩ : T)
  have recov := recover g hg w v (hwm.trans hvm.symm) (hw₁.trans hv₁.symm) (hw₂.trans hv₂.symm)
  suffices w = v by rwa [this]
  funext j
  by_cases hja : j = a
  · subst j
    exact recov b c a hab hac (fun l h₁ h₂ h₃ => rest l h₃ h₁ h₂)
  by_cases hjb : j = b
  · subst j
    exact recov a c b hab.symm hbc (fun l h₁ h₂ h₃ => rest l h₁ h₃ h₂)
  by_cases hjc : j = c
  · subst j
    exact recov a b c hac.symm hbc.symm rest
  exact rest j hja hjb hjc

/-- For k+1 uniform grid points, compatibility on every set of at most k−1
leaves implies a common choice of center weights. This includes k=2. -/
theorem common_weights {ι : Type*} [Fintype ι] (k : ℕ) (hk : 2 ≤ k) (m s : ℝ)
    (F : ι → Set (Fin (k+1) → ℝ)) (hconv : ∀ i, Convex ℝ (F i))
    (hmom : ∀ i, ∀ w ∈ F i, (∑ j, w j) = 1 ∧
      (∑ j, w j * ((j.val : ℝ) / k)) = m ∧ (∑ j, w j * ((j.val : ℝ) / k)^2) = s)
    (hloc : ∀ I : Finset ι, I.card ≤ k-1 → ∃ w, ∀ i ∈ I, w ∈ F i) :
    ∃ w, ∀ i, w ∈ F i := by
  refine common_on_grid (fun j : Fin (k+1) => (j.val : ℝ) / k) ?_
    ⟨0, by omega⟩ ⟨1, by omega⟩ ⟨2, by omega⟩ (by simp) (by simp) (by simp)
    m s F hconv hmom ?_
  · have hpos : (k : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
    intro x y h
    exact Fin.ext (Nat.cast_injective (R := ℝ) ((div_left_inj' hpos).mp h))
  · intro I hI
    rw [Fintype.card_fin] at hI
    exact hloc I (by omega)

end Minlp.StarHelly
