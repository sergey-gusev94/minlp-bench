module

public import Minlp.ActivationChartsBox
public import Minlp.ActivationChartsSystem

@[expose] public section

/-!
# Complete private active-set tables

See `report/theory/indicator-activation-covers/details.tex`. At any hub
point and any mask there is a nonsingular description of an optimum.
Its solution and validity tests are rational affine functions of the hubs,
and its cost is a rational quadratic. Building the table needs neither
strict convexity nor positive interval widths.
-/

noncomputable section

namespace Minlp.ActivationCharts

open Finset ActivationCovers ActivationCovers.Components
open ActivationFaces (RationalChart)

variable {I : Type*} [Fintype I] [DecidableEq I]

namespace Block
variable (P : Block I)

def lower (A : Finset I) (i : I) : ℝ := if i ∈ A then P.lo i else 0
def upper (A : Finset I) (i : I) : ℝ := if i ∈ A then P.hi i else 0

theorem bounds_mask (A : Finset I) : P.lower A ≤ P.upper A := by
  intro i
  simp only [lower, upper]
  split
  · exact Rat.cast_le.mpr (P.bounds i)
  · exact le_rfl

def objective (h : Plane) (A : Finset I) (x : I → ℝ) : ℝ :=
  cost P.Q (fun i => P.p i h) x + ((∑ i ∈ A, P.c i : ℚ) : ℝ)

def value (h : Plane) (A : Finset I) : ℝ :=
  sInf (P.objective h A '' Set.Icc (P.lower A) (P.upper A))

def test (s : P.Description) (h : Plane) (i : I) (k : Bool) : ℝ :=
  (s.val i).test (P.lo i) (P.hi i) (P.candidate s h i)
    (P.grad h (P.candidate s h) i) k

def Pass (s : P.Description) (h : Plane) : Prop := ∀ i k, 0 ≤ P.test s h i k

theorem sound (s : P.Description) (h : Plane) (hs : P.Pass s h) :
    P.candidate s h ∈ Set.Icc (P.lower (mask s.val)) (P.upper (mask s.val)) ∧
    P.objective h (mask s.val) (P.candidate s h) = P.value h (mask s.val) := by
  let x := P.candidate s h
  let A := mask s.val
  have hb (i) : P.lower A i ≤ x i ∧ x i ≤ P.upper A i ∧
      (x i < P.upper A i → 0 ≤ P.grad h x i) ∧
      (P.lower A i < x i → P.grad h x i ≤ 0) := by
    simpa only [x, A, lower, upper, mask, mem_filter, mem_univ, true_and] using
      Status.sound (P.bounds i) ((P.equations s h x).mp rfl i) (hs i)
  have hx : x ∈ Set.Icc (P.lower A) (P.upper A) := ⟨fun i => (hb i).1, fun i => (hb i).2.1⟩
  have hm := signs_min P.Q (fun i => P.p i h) (P.lower A) (P.upper A) P.symm P.psd x hx
    (fun i => (hb i).2.2.1) (fun i => (hb i).2.2.2)
  refine ⟨hx, ?_⟩
  symm
  apply IsLeast.csInf_eq
  refine ⟨⟨x,hx,rfl⟩,?_⟩
  rintro _ ⟨y, hy, rfl⟩
  exact add_le_add_left (hm y hy) _

/-- Regularity is obtained at the requested real point. The same status
then describes an affine candidate over the entire parameter plane. -/
theorem complete (h : Plane) (A : Finset I) :
    ∃ s : P.Description, P.Pass s h ∧ mask s.val = A := by
  obtain ⟨x,hx,hl,hu,hker⟩ := exists_regular P.Q (fun i => P.p i h)
    (P.lower A) (P.upper A) P.symm P.psd (P.bounds_mask A)
  choose s hon hfree heq ht using fun i =>
    Status.complete (i ∈ A) (P.lo i) (P.hi i) (x i) (P.grad h x i)
      (hx.1 i) (hx.2 i) (hl i) (hu i)
  have hreg : IsUnit (P.matrix s).det := by
    apply P.regular
    intro v hf hg
    apply hker v
    · intro i hi
      apply hf i
      intro hi'
      obtain ⟨a,b⟩ := (hfree i).mp hi'
      exact hi.elim a.ne' b.ne
    · exact fun i a b => hg i ((hfree i).mpr ⟨a,b⟩)
  let d : P.Description := ⟨s,hreg⟩
  have hc : P.candidate d h = x := (P.equations d h x).mpr heq
  refine ⟨d, ?_, ?_⟩
  · intro i k
    rw [test, hc]
    exact ht i k
  · ext i
    simp only [mask, mem_filter, mem_univ, true_and]
    exact hon i

theorem aff_test (s : P.Description) (i : I) (k : Bool) : Aff (fun h => P.test s h i k) :=
  (s.val i).affine_test _ _ (P.aff_candidate s i) (P.aff_grad s i) k

theorem quad_cost (s : P.Description) : Quad (fun h =>
    P.objective h (mask s.val) (P.candidate s h)) := by
  apply Quad.add_const
  apply Quad.sum
  intro i
  apply (P.aff_candidate s i).mul
  apply (P.aff_response s i).sub
  simpa using (P.affine i).scale 2

/-- At a rational query, the same description supplies a rational optimizer
and exact rational value, even if the optimizer is not unique. -/
theorem rational_optimum (t : Fin 2 → ℚ) (A : Finset I) :
    let h : Plane := fun k => t k
    ∃ (s : P.Description) (y : I → ℚ) (q : ℚ),
      mask s.val = A ∧ P.Pass s h ∧ P.candidate s h = (fun i => (y i : ℝ)) ∧
      (fun i => (y i : ℝ)) ∈ Set.Icc (P.lower A) (P.upper A) ∧
      P.objective h A (fun i => (y i : ℝ)) = q ∧ P.value h A = q := by
  intro h
  obtain ⟨s,hs,rfl⟩ := P.complete h A
  obtain ⟨hy,hq⟩ := P.sound s h hs
  have point (i : I) : ∃ y : ℚ, P.candidate s h i = (y : ℝ) := by
    obtain ⟨a,b,c,he⟩ := P.aff_candidate s i
    exact ⟨a*t 0 + b*t 1 + c, by simpa only [h, Rat.cast_add, Rat.cast_mul] using he h⟩
  choose y ey using point
  have e := funext ey
  obtain ⟨a,b,c,d,f,k,hv⟩ := P.quad_cost s
  let q := a*t 0 + b*t 1 + c*t 0^2 + d*(t 0*t 1) + f*t 1^2 + k
  have eq : P.objective h (mask s.val) (P.candidate s h) = q := by
    simpa only [q, h, Rat.cast_add, Rat.cast_mul, Rat.cast_pow] using hv h
  exact ⟨s,y,q,rfl,hs,e,e ▸ hy,by rw [← e, eq],hq.symm.trans eq⟩

/-- All descriptions fit in the padded index set. A smaller component
repeats existing descriptions, and unused tests are identically zero. -/
theorem chart_table {m : ℕ} (hm : Fintype.card I ≤ m) :
    ∃ (table : Fin (4^m) → Chart 5 (2*m)) (ind : Fin (4^m) → Finset I),
      (∀ j, RationalChart (table j)) ∧
      (∀ j k i, 2 ≤ i.val → ((table j).test k).slope i = 0) ∧
      (∀ h j, Valid (table j) (lift h) → (table j).cost.eval (lift h) = P.value h (ind j)) ∧
      (∀ h A, ∃ j, Valid (table j) (lift h) ∧ ind j = A) := by
  classical
  have hc : Fintype.card P.Description ≤ Fintype.card (Fin (4^m)) := by
    refine (Fintype.card_subtype_le _).trans ?_
    rw [Fintype.card_fun, status_count, Fintype.card_fin]
    exact Nat.pow_le_pow_right (by decide) hm
  have ht : Fintype.card (Bool × I) ≤ Fintype.card (Fin (2*m)) := by
    rw [Fintype.card_prod, Fintype.card_bool, Fintype.card_fin]
    exact Nat.mul_le_mul_left 2 hm
  obtain ⟨E⟩ := Function.Embedding.nonempty_of_card_le hc
  obtain ⟨T⟩ := Function.Embedding.nonempty_of_card_le ht
  obtain ⟨s₀, _⟩ := P.complete 0 ∅
  let : Nonempty P.Description := ⟨s₀⟩
  let S := Function.invFun E
  have hs : Function.Surjective S := Function.invFun_surjective E.injective
  let testFn (s : P.Description) (k : Fin (2*m)) (h : Plane) : ℝ :=
    if hT : k ∈ Set.range T then
      P.test s h (Classical.choose hT).2 (Classical.choose hT).1 else 0
  have aff (s k) : Aff (testFn s k) := by
    by_cases hT : k ∈ Set.range T
    · simp only [testFn, dite_eq_left hT]
      exact P.aff_test _ _ _
    · simp only [testFn, dite_eq_right hT]
      exact Aff.zero
  choose r hr lin er using fun s k => (aff s k).row
  choose c hc' ec using fun s => (P.quad_cost s).row
  let tab (j) : Chart 5 (2*m) := ⟨c (S j), r (S j)⟩
  have valid (j h) : Valid (tab j) (lift h) ↔ P.Pass (S j) h := by
    change (∀ k, 0 ≤ (r (S j) k).eval (lift h)) ↔ _
    simp only [er, testFn]
    constructor
    · intro hv i k
      have he : T (k,i) ∈ Set.range T := ⟨_,rfl⟩
      have ht' := hv (T (k,i))
      rw [dite_eq_left he, T.injective (Classical.choose_spec he)] at ht'
      exact ht'
    · intro hv k
      split
      · exact hv _ _
      · exact le_rfl
  refine ⟨tab, fun j => mask (S j).val, fun j => ⟨hc' _, hr _⟩, fun j => lin _, ?_, ?_⟩
  · intro h j hj
    exact (ec (S j) h).trans (P.sound _ _ ((valid j h).mp hj)).2
  · intro h A
    obtain ⟨s, hv, he⟩ := P.complete h A
    obtain ⟨j,rfl⟩ := hs s
    exact ⟨j, (valid _ _).mpr hv, he⟩

end Block
end Minlp.ActivationCharts
