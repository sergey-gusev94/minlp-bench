module

public import Minlp.ActivationWorkRoots

@[expose] public section

/-!
# Retrieving a regular description without enumerating the table

A fixed-mask convex QP gives the response Qy, the same at every optimum.
Keep this response as a linear equality and fix coordinates with nonzero
gradient at the required ends of the box. One basic feasible solution of
these rational linear rows suffices. Its active bounds and the equality
matrix have zero joint kernel, so the free principal matrix is regular.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationCharts
open ActivationCovers (Plane)
open Matrix

variable {I : Type*} [Fintype I] (P : Block I)

def response (y : I → ℝ) (i : I) := ∑ j, (P.Q i j : ℝ)*y j

theorem null_response (v : I → ℝ) (hz : ∑ i, v i * response P v i = 0) :
    response P v = 0 := by
  let A := Matrix.of fun i j => (P.Q i j : ℝ)
  have psd : A.PosSemidef := by
    apply PosSemidef.of_dotProduct_mulVec_nonneg
    · ext i j; simp [A,P.symm j i]
    · exact P.psd
  apply (psd.dotProduct_mulVec_zero_iff (x := v)).mp
  simpa [A,response,dotProduct,mulVec] using hz

variable [DecidableEq I] (h : Plane) (A : Finset I)

def Optimal (y : I → ℝ) :=
  y ∈ Set.Icc (P.lower A) (P.upper A) ∧ P.objective h A y = P.value h A

/-- Midpoint optimality and semidefiniteness make the response invariant
even when there are infinitely many optimal points. -/
theorem same_response {x y : I → ℝ} (hx : Optimal P h A x) (hy : Optimal P h A y) :
    response P x = response P y := by
  let z := fun i => (x i+y i)/2
  have hz : z ∈ Set.Icc (P.lower A) (P.upper A) := by
    constructor
    · intro i; unfold z; linarith [hx.1.1 i,hy.1.1 i]
    · intro i; unfold z; linarith [hx.1.2 i,hy.1.2 i]
  have mid (i) : response P z i = (response P x i + response P y i)/2 := by
    simp [response,z,mul_div_assoc',mul_add]
    rw [← sum_div,sum_add_distrib]
  have sub (i) : response P (x-y) i = response P x i - response P y i := by
    simp [response,mul_sub,sum_sub_distrib]
  have expand : ∑ i, (x-y) i * response P (x-y) i =
      2*P.objective h A x + 2*P.objective h A y - 4*P.objective h A z := by
    let f (u : I → ℝ) (i : I) := u i * (response P u i - 2*P.p i h)
    have eq (u) : P.objective h A u = ∑ i, f u i + ((∑ i ∈ A, P.c i : ℚ) : ℝ) := rfl
    rw [eq,eq,eq]
    have he : ∑ i, (x-y) i * response P (x-y) i =
        2*(∑ i, f x i) + 2*(∑ i, f y i) - 4*(∑ i, f z i) := by
      rw [mul_sum,mul_sum,mul_sum,← sum_add_distrib,← sum_sub_distrib]
      refine sum_congr rfl fun i _ => ?_
      simp only [f,mid,sub,Pi.sub_apply,z]
      ring
    rw [he]
    ring
  have pos : 0 ≤ ∑ i, (x-y) i * response P (x-y) i := P.psd _
  have minimum := (P.attained h A).2 (show P.objective h A z ∈
    P.objective h A '' Set.Icc (P.lower A) (P.upper A) from ⟨z,hz,rfl⟩)
  have hz' := null_response P (x-y) (by linarith only [hx.2,hy.2,minimum,pos,expand])
  funext i
  exact sub_eq_zero.mp ((sub i).symm.trans (congrFun hz' i))

/-- A basic feasible solution of the box intersected with Qx = q, with
a positive gradient forcing a lower bound and a negative one an upper
bound. The last field is the full-column-rank test for the active rows. -/
structure Basic (q x : I → ℝ) : Prop where
  box : x ∈ Set.Icc (P.lower A) (P.upper A)
  rows : response P x = q
  lower : ∀ i, x i < P.upper A i → 0 ≤ q i - P.p i h
  upper : ∀ i, P.lower A i < x i → q i - P.p i h ≤ 0
  vertex : ∀ v, (∀ i, x i = P.lower A i ∨ x i = P.upper A i → v i = 0) →
    response P v = 0 → v = 0

theorem basic_of_pass {s : P.Description} (ok : P.Pass s h) :
    let x := P.candidate s h
    Basic P h (Block.mask s.val) (response P x) x := by
  intro x
  let M := Block.mask s.val
  have signs (i) : P.lower M i ≤ x i ∧ x i ≤ P.upper M i ∧
      (x i < P.upper M i → 0 ≤ P.grad h x i) ∧
      (P.lower M i < x i → P.grad h x i ≤ 0) := by
    simpa only [M,Block.lower,Block.upper,Block.mask,mem_filter,mem_univ,true_and] using
      Status.sound (P.bounds i) ((P.equations s h x).mp rfl i) (ok i)
  refine ⟨(P.sound _ _ ok).1,rfl,fun i => (signs i).2.2.1,fun i => (signs i).2.2.2,?_⟩
  intro v fixed null
  let C := (Rat.castHom ℝ).mapMatrix (m := I)
  have reg : IsUnit (C (P.matrix s.val)) :=
    ((isUnit_iff_isUnit_det _).mpr s.property).map C
  apply (mulVec_injective_iff_isUnit.mpr reg)
  rw [mulVec_zero]
  funext i
  by_cases hi : s.val i = .free
  · simpa [C, mulVec, dotProduct,Block.matrix,hi,response] using congrFun null i
  have he := (P.equations s h x).mp rfl i
  have fix : v i = 0 := by
    apply fixed i
    cases e : s.val i <;>
      simp [e,Status.equation,Status.fixed,Block.mask,Block.lower,Block.upper] at he hi ⊢ <;>
      simp [he]
  have cast (j : I) : ((if i = j then 1 else 0 : ℚ) : ℝ) = if i = j then 1 else 0 := by
    split <;> simp
  simp [C,mulVec,dotProduct,Block.matrix,hi,cast,ite_mul,fix]

/-- Any basic solution gives a valid description by inspecting the two
bounds per coordinate. No search over status vectors is required. -/
theorem pass_of_basic {q x : I → ℝ} (b : Basic P h A q x) :
    ∃ s : P.Description, P.Pass s h ∧ Block.mask s.val = A ∧ P.candidate s h = x := by
  obtain ⟨box,rfl,lo,hi,vertex⟩ := b
  choose s on free eq test using fun i =>
    Status.complete (i ∈ A) (P.lo i) (P.hi i) (x i) (P.grad h x i)
      (box.1 i) (box.2 i) (lo i) (hi i)
  have reg : IsUnit (P.matrix s).det := by
    apply P.regular
    intro v fixed ker
    apply vertex v
    · intro i a
      apply fixed i
      intro e
      obtain ⟨l,u⟩ := (free i).mp e
      exact a.elim l.ne' u.ne
    · apply null_response
      exact sum_eq_zero fun i _ => by
        by_cases e : s i = .free
        · exact mul_eq_zero_of_right _ (ker i e)
        · exact mul_eq_zero_of_left (fixed i e) _
  let t : P.Description := ⟨s,reg⟩
  have hx := (P.equations t h x).mpr eq
  refine ⟨t,?_,?_,hx⟩
  · intro i j
    rw [Block.test,hx]
    exact test i j
  · ext i
    simpa only [Block.mask,mem_filter,mem_univ,true_and] using on i

/-- The LP is feasible and has a basic solution for the response returned
by *any* exact optimizer of the original fixed-mask QP. -/
theorem basic_exists {y : I → ℝ} (opt : Optimal P h A y) :
    ∃ x, Basic P h A (response P y) x := by
  obtain ⟨s,hs,rfl⟩ := P.complete h A
  have he := same_response P h _ opt (show Optimal P h (Block.mask s.val)
    (P.candidate s h) from P.sound _ _ hs)
  rw [he]
  exact ⟨_,basic_of_pass P h hs⟩

end Minlp.ActivationWork
