module

public import Minlp.HubCertificateBranch
public import Minlp.HubCertificateTest
public import Minlp.BoxRationalPSD

@[expose] public section

/-!
# Global optimality certificates for rational two-hub indicator quadratics

See `report/theory/two-hub-indicator-submodularity/method.tex`. The checker
uses the rational input and the certificate alone. It checks the matrix,
the structural disjunction, four sparse mixtures of greedy orders and a
rational solution. Soundness compares the solution to every feasible
**real** point. Completeness applies to singular matrices and empty tails.
-/

namespace Minlp.TwoHub.Data

variable {ι : Type*} [Fintype ι] (D : Data ι)

/-- Objective values for the original joint problem. -/
def values : Set ℝ :=
  {v | ∃ (δ : Bool × Bool) (a : ι → Bool) (y : (Bool ⊕ ι) → ℝ),
    y ∈ Set.Icc 0 (fun i => (D.limit δ a i : ℝ)) ∧
    v = (D.charge δ a : ℝ) + BoxRational.cost D.Q D.b y}

structure Certificate (ι : Type*) [Fintype ι] where
  psd : BoxRational.PSDWitness (Bool ⊕ ι)
  dual : ((Bool ⊕ ι) × Bool) → ℚ
  branch : (Bool × Bool) → Mixture ι
  hubs : Bool × Bool
  active : ι → Bool
  point : (Bool ⊕ ι) → ℚ

namespace Certificate
variable (C : Certificate ι)

/-- The checker recomputes the exact value from the point. -/
def value : ℚ := D.total C.hubs C.active C.point

variable [DecidableEq ι]

def Valid : Prop :=
  BoxRational.PSDWitness.Valid D.Q C.psd ∧ D.Test C.dual ∧
  BoxRational.Certificate D.Q D.b (D.limit C.hubs C.active) C.point ∧
  ∀ δ, (C.branch δ).Valid D δ ∧ C.value D ≤ (C.branch δ).lowerBound D δ

instance : Decidable (C.Valid D) := by unfold Valid; infer_instance

def verify : Bool := decide (C.Valid D)

/-- Successful checks imply global optimality over all real-valued
competitors, including those with a different activation pattern. -/
theorem sound (h : C.verify D = true) :
    (fun i => (C.point i : ℝ)) ∈ Set.Icc 0 (fun i => (D.limit C.hubs C.active i : ℝ)) ∧
    IsLeast D.values (C.value D : ℝ) := by
  have v : C.Valid D := of_decide_eq_true h
  have psd := (BoxRational.PSDWitness.iff D.Q D.symm).mpr ⟨_,v.1⟩
  have sub := D.test_iff.mpr ⟨_,v.2.1⟩
  have fe := v.2.2.1.feasible_cast
  refine ⟨fe, ⟨C.hubs,C.active,_,fe,?_⟩, ?_⟩
  · rw [value,total,Rat.cast_add,BoxRational.cost_cast]
  rintro _ ⟨δ,a,y,hy,rfl⟩
  obtain ⟨ok,le⟩ := v.2.2.2 δ
  exact (Rat.cast_le.mpr le).trans (((C.branch δ).lower D δ psd sub ok _).trans
    (D.branch_le δ a y hy))

theorem query_count (h : C.verify D = true) (δ : Bool × Bool) :
    Fintype.card (Query (C.branch δ).orders) ≤ Fintype.card ι * (Fintype.card ι + 1) + 1 :=
  (C.branch δ).query_count D δ (((show C.Valid D from of_decide_eq_true h).2.2.2 δ).1)

/-- The exact value matches the lower bound of the selected branch. -/
theorem tight (h : C.verify D = true) :
    C.value D = (C.branch C.hubs).lowerBound D C.hubs := by
  have v : C.Valid D := of_decide_eq_true h
  have psd := (BoxRational.PSDWitness.iff D.Q D.symm).mpr ⟨_,v.1⟩
  have sub := D.test_iff.mpr ⟨_,v.2.1⟩
  obtain ⟨ok,le⟩ := v.2.2.2 C.hubs
  exact le_antisymm le (Rat.cast_le.mp (((C.branch C.hubs).lower D C.hubs psd sub ok _).trans_eq
    (D.certified C.hubs psd v.2.2.1)))

end Certificate

variable [DecidableEq ι]

/-- A rational optimizer and independently checkable certificate exist
whenever the continuous marginal passes the exact structural test. -/
theorem solve (psd : BoxRational.PSD D.Q) (sub : D.problem.Submodular) :
    ∃ C : Certificate ι, C.verify D = true ∧
      (fun i => (C.point i : ℝ)) ∈ Set.Icc 0 (fun i => (D.limit C.hubs C.active i : ℝ)) ∧
      IsLeast D.values (C.value D : ℝ) := by
  classical
  obtain ⟨w,hw⟩ := (BoxRational.PSDWitness.iff D.Q D.symm).mp psd
  obtain ⟨d,hd⟩ := D.test_iff.mp sub
  choose M valid least using fun δ => Mixture.complete D δ psd sub
  obtain ⟨δ,_,best⟩ := Finset.univ.exists_min_image (fun t => (M t).lowerBound D t)
    Finset.univ_nonempty
  obtain ⟨A,eq⟩ := (least δ).1
  let a : ι → Bool := fun i => decide (i ∈ A)
  obtain ⟨x,hx⟩ := BoxRational.exists_certificate D.Q D.b _ D.symm (D.limit_nonneg δ a)
  let C : Certificate ι := ⟨w,d,M,δ,a,x⟩
  have tight : C.value D = (M δ).lowerBound D δ := by
    have e := D.certified δ psd hx
    rw [show {i | a i} = A by ext; simp [a]] at e
    exact Rat.cast_injective (e.symm.trans eq)
  have ok : C.Valid D := ⟨hw,hd,hx,fun t =>
    ⟨valid t,tight.le.trans (best t (Finset.mem_univ _))⟩⟩
  have check : C.verify D = true := decide_eq_true ok
  exact ⟨C,check,C.sound D check⟩

end Minlp.TwoHub.Data
