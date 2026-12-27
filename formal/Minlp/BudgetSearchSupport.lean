module

public import Minlp.BudgetSearch
public import Mathlib.Algebra.BigOperators.Pi

@[expose] public section

/-!
# Support of the joint moment hull and the subset-sum specialization

A linear functional of the first moments, squares and center-leaf products
induces a star objective on the same domain. Arbitrary leaf weights can encode
a subset-sum target even with a constant budget and no center terms.
-/

noncomputable section
open Finset Minlp.PolygonMin

namespace Minlp.BudgetStar.Model

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (M : Model ι)

abbrev MomentIndex (ι : Type*) := Bool ⊕ ι ⊕ ι ⊕ ι

def moments (z : ℝ × (ι → ℝ)) : MomentIndex ι → ℝ
  | .inl false => z.1
  | .inl true => z.1^2
  | .inr (.inl i) => z.2 i
  | .inr (.inr (.inl i)) => (z.2 i)^2
  | .inr (.inr (.inr i)) => z.1 * z.2 i

def momentHull := convexHull ℝ (moments '' M.domain)

variable (φ : (MomentIndex ι → ℝ) →ₗ[ℝ] ℝ)

def coefficient (t : MomentIndex ι) := φ (Pi.single t 1)

def direction : Model ι := { M with
  a₀ := 0
  a₁ := coefficient φ (.inl false)
  a₂ := coefficient φ (.inl true)
  d := fun i => coefficient φ (.inr (.inr (.inl i)))
  e := fun i => coefficient φ (.inr (.inr (.inr i)))
  f := fun i => coefficient φ (.inr (.inl i)) }

theorem direction_obj (z : ℝ × (ι → ℝ)) :
    (M.direction φ).obj z.1 z.2 = φ (moments z) := by
  have he (x : MomentIndex ι → ℝ) : φ x = ∑ t, coefficient φ t * x t := by
    conv_lhs => rw [pi_eq_sum_univ' x,map_sum]
    exact sum_congr rfl fun i _ => by rw [map_smul,smul_eq_mul,mul_comm]; rfl
  rw [he]
  simp only [direction,obj,leaf,linear,Fintype.sum_sum_type,Fintype.sum_bool,moments,
    add_mul,mul_assoc,sum_add_distrib]
  ring

/-- Optimizing in a new direction cannot introduce a new weight type. -/
theorem direction_groups : (M.direction φ).groups ⊆ univ.image M.w :=
  image_mono M.w (filter_subset _ _)

/-- An attaining proposal for the original domain supports the entire joint
moment hull in the prescribed direction. -/
theorem hull_support (h : M.domain.Nonempty) :
    ∃ z ∈ (M.direction φ).trials, moments z ∈ M.momentHull ∧
      ∀ v ∈ M.momentHull, φ (moments z) ≤ φ v := by
  obtain ⟨z,hz,ho⟩ := (M.direction φ).trials_complete h
  refine ⟨z,hz,subset_convexHull ℝ _ ⟨z,ho.1,rfl⟩,?_⟩
  have sub : M.momentHull ⊆ {v | φ (moments z) ≤ φ v} := by
    apply convexHull_min _ (convex_halfSpace_ge φ.isLinear _)
    rintro _ ⟨x,hx,rfl⟩
    change φ (moments z) ≤ φ (moments x)
    rw [← M.direction_obj,← M.direction_obj]
    exact ho.2 _ _ hx
  exact fun _ hv => sub hv

omit [Fintype ι] in
theorem direction_rational (d : M.RationalData) (hr : ∀ t, RatReal (coefficient φ t)) :
    (M.direction φ).RationalData :=
  ⟨d.L,d.U,d.β,d.γ,RatReal.zero,hr _,hr _,d.w,fun _ => hr _,fun _ => hr _,fun _ => hr _⟩

/-- Use the domain with the same positive weights and a fixed target budget. -/
def penalty (b : ℝ) : Model ι := { M with
  L := 0, U := 1, β := b, γ := 0
  a₀ := 0, a₁ := 0, a₂ := 0
  d := fun _ => -1, e := fun _ => 0, f := fun _ => 1 }

omit [DecidableEq ι] in
theorem penalty_obj (b y : ℝ) (x : ι → ℝ) :
    (M.penalty b).obj y x = ∑ i, x i * (1 - x i) := by
  simp only [penalty,obj,leaf,linear,zero_mul,zero_add]
  exact sum_congr rfl fun _ _ => by ring

omit [DecidableEq ι] in
private theorem penalty_nonneg {b y : ℝ} {x : ι → ℝ} (h : (M.penalty b).feasible y x) :
    0 ≤ (M.penalty b).obj y x := by
  rw [penalty_obj]
  exact sum_nonneg fun i _ => mul_nonneg (h.2.1 i).1 (sub_nonneg.mpr (h.2.1 i).2)

theorem subset_sum_iff (b : ℝ) :
    (∃ S : Finset ι, ∑ i ∈ S, M.w i = b) ↔
    ∃ y x, (M.penalty b).optimal y x ∧ (M.penalty b).obj y x = 0 := by
  constructor
  · rintro ⟨S,hs⟩
    let x (i : ι) : ℝ := if i ∈ S then 1 else 0
    have hf : (M.penalty b).feasible 0 x := by
      refine ⟨⟨le_rfl,zero_le_one⟩,fun i => ?_,?_⟩
      · unfold x
        split <;> simp
      · simpa [penalty,weight,budget,x,← sum_filter] using hs
    have ho : (M.penalty b).obj 0 x = 0 := by
      rw [penalty_obj]
      apply sum_eq_zero
      intro i _
      unfold x
      split <;> simp
    exact ⟨0,x,⟨hf,fun _ _ hh => ho.le.trans (M.penalty_nonneg hh)⟩,ho⟩
  · rintro ⟨y,x,ho,eq⟩
    rw [penalty_obj] at eq
    have hz (i : ι) : x i * (1 - x i) = 0 :=
      (sum_eq_zero_iff_of_nonneg (fun k _ =>
        mul_nonneg (ho.1.2.1 k).1 (sub_nonneg.mpr (ho.1.2.1 k).2))).mp eq i (mem_univ i)
    refine ⟨univ.filter (fun i => x i = 1),?_⟩
    have h : M.weight x = b := by simpa [penalty,budget,weight] using ho.1.2.2
    rw [← h,weight,sum_filter]
    apply sum_congr rfl
    intro i _
    rcases mul_eq_zero.mp (hz i) with e|e
    · simp [e]
    · simp [(sub_eq_zero.mp e).symm]

end Minlp.BudgetStar.Model
