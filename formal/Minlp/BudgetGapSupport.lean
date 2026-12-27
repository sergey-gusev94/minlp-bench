module

public import Minlp.BudgetGapWitness
public import Minlp.BudgetSearchSupport

@[expose] public section

/-!
# The separating inequality on the joint moment hull

The eight-leaf instance has exactly the domain and objective of a
budget star. Dropping all leaf-leaf cross terms from the relaxed
matrix still leaves a point outside the joint moment hull.
-/

noncomputable section
namespace Minlp.BudgetGap

open Finset BudgetStar BudgetStar.Model Matrix

abbrev Leaves := Option (Fin 7)
abbrev Joint := MomentIndex Leaves → ℝ

def starModel : Model Leaves where
  L := 0
  U := 1
  β := 3
  γ := 1
  w := fun _ => 1
  pos := fun _ => zero_lt_one
  a₀ := 401/128
  a₁ := -7/16
  a₂ := 13/8
  d := fun i => i.elim (-1/2) (fun _ => -1)
  e := fun i => i.elim (-1/2) (fun _ => 0)
  f := fun i => i.elim (-1/8) (fun _ => 0)

def toStar (z : Point) := (z center, fun i : Leaves => z (some i))

theorem star_feasible (z : Point) : toStar z ∈ starModel.domain ↔ feasible z := by
  simp only [Model.domain,Set.mem_ofPred_eq,Model.feasible,Model.budget,Model.weight,
    toStar,starModel,one_mul,Fintype.sum_option,feasible,center,special,leaf]
  constructor
  · rintro ⟨hy,hx,he⟩
    exact ⟨fun i => by cases i with
      | none => exact hy
      | some j => exact hx j, he⟩
  · exact fun h => ⟨h.1 _,fun i => h.1 _,h.2⟩

theorem star_objective (z : Point) :
    starModel.obj (toStar z).1 (toStar z).2 = q z := by
  simp only [Model.obj,Model.leaf,Model.linear,starModel,toStar,Fintype.sum_option,
    Option.elim_none,Option.elim_some,zero_mul,add_zero,neg_one_mul,sum_neg_distrib,
    q,g,penalty,center,special,leaf]
  ring

/-- Extract just first moments, squares and center-leaf products. -/
def joint (X : Moments) : Joint
  | .inl false => X (some center) none
  | .inl true => X (some center) (some center)
  | .inr (.inl i) => X (some (some i)) none
  | .inr (.inr (.inl i)) => X (some (some i)) (some (some i))
  | .inr (.inr (.inr i)) => X (some center) (some (some i))

theorem joint_lift (z : Point) : joint (lift z) = moments (toStar z) := by
  funext i
  rcases i with (_|_)|i|i|i <;> simp [moments,joint,lift,Matrix.vecMulVec_apply,hom,toStar,sq]

def cut (v : Joint) :=
  401/128 - (7/16)*v (.inl false) + (13/8)*v (.inl true) -
    v (.inr (.inl none))/8 - v (.inr (.inr (.inl none)))/2 -
    v (.inr (.inr (.inr none)))/2 - ∑ i : Fin 7, v (.inr (.inr (.inl (some i))))

theorem cut_exact (z : Point) : cut (moments (toStar z)) = q z := by
  simp only [cut,moments,toStar,q,g,penalty,special,leaf]
  ring

/-- On every normalized symmetric array the affine support functional
agrees with the moment of the original objective. -/
theorem cut_value {X : Moments} (hs : X.IsSymm) (hu : X none none = 1) :
    cut (joint X) = value X := by
  have row (a b c : ℝ) (i) :
      (X *ᵥ coeff a b c 0) i = a*X i none + b*X i (some center) + c*X i (some special) := by
    rw [Matrix.mulVec,dotProduct_comm,coeff_eval,zero_mul,add_zero]
  simp only [cut,joint,value,gMoment,firstSquare,secondSquare,coeff_eval,
    zero_mul,add_zero,row,hu,hs.apply (some center) none,hs.apply (some special) none,
    hs.apply (some center) (some special)]
  simp only [special,leaf]
  ring

theorem cut_zero : cut (joint witness) = 0 :=
  (cut_value witness_psd.isHermitian.isSymm (first_moment none)).trans value_zero

theorem cut_lower {v : Joint} (hv : v ∈ starModel.momentHull) : 1/160 ≤ cut v := by
  have hc : Convex ℝ {w | 1/160 ≤ cut w} := by
    intro p hp r hr a b ha hb hab
    change 1/160 ≤ cut (a • p + b • r)
    change 1/160 ≤ cut p at hp
    change 1/160 ≤ cut r at hr
    have he : cut (a • p + b • r) = a * cut p + b * cut r := by
      simp only [cut,Pi.add_apply,Pi.smul_apply,smul_eq_mul,sum_add_distrib,← mul_sum]
      linarith only [hab]
    rw [he]
    linarith only [hab,mul_le_mul_of_nonneg_left hp ha,mul_le_mul_of_nonneg_left hr hb]
  refine convexHull_min ?_ hc hv
  rintro _ ⟨⟨y,x⟩,hx,rfl⟩
  let z : Point := fun i => i.elim y x
  change 1/160 ≤ cut (moments (toStar z))
  rw [cut_exact]
  exact exact_lower ((star_feasible z).mp hx)

theorem joint_support :
    IsLeast (cut '' starModel.momentHull) (1/160) ∧
    cut (joint witness) = 0 ∧ joint witness ∉ starModel.momentHull := by
  obtain ⟨z,hz,_,_,he⟩ := exact_witness
  refine ⟨⟨⟨moments (toStar z),?_,(cut_exact z).trans he⟩,?_⟩,cut_zero,?_⟩
  · exact subset_convexHull ℝ _ ⟨_,(star_feasible z).mpr hz,rfl⟩
  · rintro _ ⟨w,hw,rfl⟩
    exact cut_lower hw
  · intro h
    have le := cut_lower h
    rw [cut_zero] at le
    norm_num at le

end Minlp.BudgetGap
