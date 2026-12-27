module

public import Minlp.TwoHubWorkSolve
public import Minlp.BudgetBitWorkBound

@[expose] public section

/-!
# Uniform polynomial growth for two hubs

For fixed tariffs the same constants work in every dimension, including
an empty tail. The exponent depends only on the three external routines.
-/

namespace Minlp.TwoHub.Work

open RationalElimination BorderedZ
open BudgetStar.Model.BitWork (Poly)

variable {f g : ℕ → ℕ → ℕ} (P R S : Polynomial)

private theorem cost_poly (hf : Poly f) (hg : Poly g) :
    Poly (fun m b => cost (f m b) (g m b)) :=
  hg.mul ((Poly.const 1000).mul (Poly.pow 3 (((hf.add (Poly.const 1)).mul hg).add (Poly.const 2))))

local macro "charges" : tactic =>
  `(tactic| with_reducible
    repeat' first
      | assumption
      | exact Poly.n
      | exact Poly.b
      | apply Poly.const
      | apply Poly.add
      | apply Poly.mul
      | apply Poly.pow
      | apply cost_poly)

private theorem point_poly : Poly (fun m b => pointHeight P m b) := by
  dsimp only [pointHeight,Polynomial.bound,boxInput,arraySize]
  charges

private theorem price_poly : Poly (fun m b => priceHeight P m b) := by
  have hp := point_poly P
  dsimp only [priceHeight,scoreOps,rowOps,sumOps]
  charges

private theorem facet_poly : Poly (fun m b => facetHeight P m b) := by
  have hp := price_poly P
  dsimp only [facetHeight,ceilingOps,sumOps]
  charges

private theorem lp_poly : Poly (fun m b => lpHeight P R m b) := by
  have hp := facet_poly P
  dsimp only [lpHeight,Polynomial.bound,Epigraph.input,arraySize]
  charges

private theorem reach_poly : Poly (fun m b => reachBound S m b) := by
  dsimp only [reachBound,Polynomial.bound,denseInput,arraySize,sideCount,reachHeight]
  charges

theorem output_poly : Poly (fun m b => outputHeight P R S m b) := by
  have hp := point_poly P
  have he := price_poly P
  have hl := lp_poly P R
  have hr := reach_poly S
  dsimp only [outputHeight]
  charges

private theorem pivots_poly (hf : Poly f) :
    Poly (fun m b => pivotWork (2+m) (f m b)) := by
  dsimp only [pivotWork,pivotStepWork,residualBits,solveBits,detBits,allOps,unitCost]
  charges

private theorem test_poly (hf : Poly f) :
    Poly (fun m b => testWork m (f m b)) := by
  dsimp only [testWork,assembleWork,sideCount,easyOps,dualOps,reachHeight,allOps,sumOps]
  charges

private theorem start_poly : Poly (fun m b => cost b (structuralOps m)) := by
  dsimp only [structuralOps,allOps]
  charges

private theorem recognize_poly : Poly (fun m b => recognizeBudget S m b .bits) := by
  have hr := reach_poly S
  have hs := start_poly
  have hp := pivots_poly Poly.b
  have ht := test_poly (Poly.b.add hr)
  have ha : Poly (fun m b => assembleWork m b) := by
    dsimp only [assembleWork,sideCount]
    charges
  have hh : Poly (fun m _ => headerWork (2+m)) := by
    dsimp only [headerWork,unitCost]
    charges
  let tick := Poly.const (unitCost 0)
  exact (((Poly.const (count .denseLPs .bits)).add ha).add hr).add
    (tick.add (hs.add (tick.add ((hh.add hp).add ht))))

private theorem branch_check_poly (hf : Poly f) :
    Poly (fun m b => branchWork m (f m b)) := by
  dsimp only [branchWork,headerWork,unitCost,queryCount,prepareWork,flagWork,
    inspectOps,lowerOps,permOps,optimalOps,scoreOps,rowOps,sumOps,allOps]
  charges

theorem check_poly (hf : Poly f) : Poly (fun m b => checkWork m (f m b)) := by
  have hp := pivots_poly hf
  have ht := test_poly hf
  have hc := branch_check_poly hf
  dsimp only [checkWork,headerWork,unitCost,optimalOps,rowOps,sumOps,allOps]
  charges

private theorem price_bill_poly : Poly (fun m b => priceBudget P m b .bits) := by
  have hp := point_poly P
  dsimp only [priceBudget,boxBudget,Pi.add_apply,chargeBits,scoreOps,rowOps,sumOps]
  charges

private theorem oracle_poly (hf : Poly f) :
    Poly (fun m b => oracleBudget P m b (f m b) .bits) := by
  have he := price_poly P
  have hh := facet_poly P
  have hw := price_bill_poly P
  dsimp only [oracleBudget,boundWork,sortWork,unitCost,prefixBudget,flagWork,planeWork,
    rowTestOps,sumOps,Pi.add_apply,chargeBits,repeatBill]
  charges

private theorem lp_bill_poly : Poly (fun m b => lpBudget P R m b .bits) := by
  have hk := lp_poly P R
  have ho := oracle_poly P hk
  dsimp only [lpBudget,ceilingOps,sumOps,Pi.add_apply,chargeBits,repeatBill]
  charges

private theorem recovery_poly (hf : Poly f) :
    Poly (fun m b => recoveryBudget P m b (f m b) .bits) := by
  have he := price_poly P
  have hw := price_bill_poly P
  dsimp only [recoveryBudget,sortWork,unitCost,prefixBudget,flagWork,Pi.add_apply,
    chargeBits,repeatBill]
  charges

private theorem combination_poly : Poly (fun m b => combinationBudget P R m b .bits) := by
  have hp := point_poly P
  have he := price_poly P
  have hl := lp_bill_poly P R
  have hr := recovery_poly P (lp_poly P R)
  dsimp only [combinationBudget,solveBranchBudget,mixtureBudget,boxBudget,prepareWork,
    flagWork,unitCost,queryCount,Pi.add_apply,chargeBits,repeatBill]
  charges

theorem space_poly (hf : Poly f) : Poly (fun m b => answerSpace m (f m b)) := by
  dsimp only [answerSpace,branchSpace,sideCount,queryCount]
  charges

theorem budget_poly : Poly (fun m b => budget P R S m b .bits) := by
  have ho := output_poly P R S
  have h₁ := recognize_poly S
  have h₂ := combination_poly P R
  have h₃ := check_poly ho
  have h₄ := space_poly ho
  dsimp only [budget,scoreOps,rowOps,sumOps,Pi.add_apply,chargeBits]
  charges

section Lengths

open Finset
variable {I : Type*} [Fintype I]

/-- The dense data are encoded with a dimension header and the same
signed fraction format used by answerBits. -/
def inputBits (D : Data I) :=
  2 + Fintype.card I + ∑ i,
    (wire (D.b i) + wire (D.u i) + wire (D.c i) + ∑ j, wire (D.Q i j))

private theorem entry (a : I → ℕ) (i : I) : a i ≤ ∑ j, a j :=
  single_le_sum (fun _ _ => Nat.zero_le _) (mem_univ i)

private theorem small_wire {q : ℚ} {b : ℕ} (h : wire q ≤ b) : Small b q :=
  (small_width q).mono (by unfold wire at h; omega)

theorem input_size (D : Data I) :
    Fintype.card I ≤ inputBits D ∧ D.InputSize (inputBits D) := by
  let e := fun i => wire (D.b i) + wire (D.u i) + wire (D.c i) + ∑ j, wire (D.Q i j)
  have row (i) : e i ≤ inputBits D := (entry e i).trans (Nat.le_add_left _ _)
  refine ⟨(Nat.le_add_left _ _).trans (Nat.le_add_right _ _),⟨?_,?_,?_,?_⟩⟩
  · intro i j
    exact small_wire ((entry (fun k => wire (D.Q i k)) j).trans
      ((Nat.le_add_left _ _).trans (row i)))
  · intro i
    apply small_wire
    exact le_trans (by unfold e; omega) (row i)
  · intro i
    apply small_wire
    exact le_trans (by unfold e; omega) (row i)
  intro i
  apply small_wire
  exact le_trans (by unfold e; omega) (row i)

theorem answer_size (C : Data.Certificate I) (v : ℚ) : CertSize C (answerBits C v) := by
  have tail : (∑ δ, branchBits (C.branch δ)) ≤ answerBits C v := Nat.le_add_left _ _
  refine ⟨fun i => small_wire ((entry (fun i => wire (C.point i)) i).trans ?_),
    fun j => small_wire ((entry (fun j => wire (C.dual j)) j).trans ?_),?_⟩
  · unfold answerBits
    dsimp only
    omega
  · unfold answerBits
    dsimp only
    omega
  intro δ
  let M := C.branch δ
  have e : branchBits M ≤ answerBits C v := (entry (fun t => branchBits (C.branch t)) δ).trans tail
  refine ⟨fun q i => small_wire ?_,fun σ => small_wire ?_⟩
  · exact (entry (fun i => wire (M.point q i)) i).trans
      ((entry (fun q => ∑ i, wire (M.point q i)) q).trans ((Nat.le_add_left _ _).trans e))
  exact (entry (fun σ => wire (M.weight σ)) σ).trans
    ((Nat.le_add_left _ _).trans ((Nat.le_add_right _ _).trans e))

theorem cert_larger {C : Data.Certificate I} {k b : ℕ} (h : CertSize C k) (le : k ≤ b) :
    CertSize C b :=
  ⟨fun i => (h.point i).mono le,fun j => (h.dual j).mono le,
    fun δ => mixture_larger (h.mixture δ) le⟩

end Lengths

universe u

/-- Polynomial time for arbitrary typed certificates, independent of
all optimization algorithms. This also covers rejection. -/
theorem polynomial_verification :
    ∃ c k : ℕ, ∀ {I : Type u} [Fintype I] [DecidableEq I] (D : Data I) (C : Data.Certificate I),
    let N := inputBits D + answerBits C (C.value D)
    (verify D C).result = C.verify D ∧ bitWork (verify D C).trace ≤ c*(2*N+1)^k := by
  obtain ⟨c,k,bound⟩ := check_poly Poly.b
  refine ⟨c,k,?_⟩
  intro I _ _ D C
  let N := inputBits D + answerBits C (C.value D)
  have hi : inputBits D ≤ N := Nat.le_add_right _ _
  have hd := (input_size D).1.trans hi
  have hc : CertSize C N := cert_larger (answer_size C (C.value D)) (Nat.le_add_left _ _)
  exact ⟨verify_result D C,(verify_work hd (larger (input_size D).2 hi) hc).trans
    ((bound _ _).trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)))⟩

/-- Uniform in the dimension and the choice of algorithms obeying
the three fixed polynomial tariffs. -/
theorem polynomial_time :
    ∃ c k : ℕ, ∀ {I : Type u} [Fintype I] [DecidableEq I]
      (A : BoxRoutine (Bool ⊕ I)) (B : Epigraph.Routine I) (F : DenseRoutine (Side I) I),
      A.tariff = P → B.tariff = R → F.tariff = S → ∀ D : Data I,
      let N := inputBits D
      Correct D (outputHeight P R S (Fintype.card I) N) (run A B F D N) ∧
      bill A B F D N .bits ≤ c*(2*N+1)^k := by
  obtain ⟨c,k,bound⟩ := budget_poly P R S
  refine ⟨c,k,?_⟩
  intro I _ _ A B F hp hr hs D
  obtain ⟨hd,size⟩ := input_size D
  obtain ⟨valid,work⟩ := polynomial_reduction A B F size
  rw [hp,hr,hs] at valid work
  exact ⟨valid,(work .bits).trans
    ((bound _ _).trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) _)))⟩

end Minlp.TwoHub.Work
