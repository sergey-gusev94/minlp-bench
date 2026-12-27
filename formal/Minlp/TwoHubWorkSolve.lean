module

public import Minlp.TwoHubWorkBranch

@[expose] public section

/-!
# Polynomial work of the two-hub reduction

The three external interfaces are for a dense feasibility LP, exact convex
box QP and strong LP optimization with an oracle. There is no assumption
on the total cost of a two-hub instance. We bound the actual query path,
the work outside those algorithms, the encoding of the returned answer,
and independent verification, allowing the structural tests to fail.
-/

noncomputable section
namespace Minlp.TwoHub.Work

open Finset RationalElimination BorderedZ AllocationWork
open scoped Classical

variable {I J : Type*} [Fintype I] [Fintype J] {b k : ℕ}

def denseInput (n m b : ℕ) := n+m+1 + arraySize (n*(m+2)) b

/-- Dense rational LP feasibility. For an infeasible system the routine
can return zero. A separate computation checks the candidate. -/
structure DenseRoutine (J I : Type*) [Fintype J] [Fintype I] where
  tariff : Polynomial
  run : MarginLP J I → Answer (J → ℚ)
  spec : ∀ {p b}, DenseSize p b →
    let a := run p
    let k := tariff.bound (denseInput (Fintype.card J) (Fintype.card I) b)
    a.bits ≤ k ∧ (∀ j, Small k (a.value j)) ∧ ((∃ w, p.Dual w) → p.Dual a.value)

section Recognition

variable [DecidableEq I] (F : DenseRoutine (Side I) I) (D : Data I)

def reach := F.run (assemble D).result

def recognize :=
  both (structural D.Q D.u)
    (both (psdRun D.Q univ.toList) (structuralTest D (reach F D).value))

def recognizeBill :=
  count .denseLPs + chargeBits (bitWork (assemble D).trace) + chargeBits (reach F D).bits +
    chargeBits (bitWork (recognize F D).trace)

def reachBound (P : Polynomial) (m b : ℕ) :=
  P.bound (denseInput (sideCount m) m (reachHeight b))

def recognizeBudget (P : Polynomial) (m b : ℕ) :=
  let n := 2 + m
  let k := reachBound P m b
  count .denseLPs + chargeBits (assembleWork m b) + chargeBits k +
    chargeBits (unitCost 0 + (cost b (structuralOps m) + (unitCost 0 +
      ((headerWork n + pivotWork n b) + testWork m (b+k)))))

variable {D}

theorem reach_spec (h : D.InputSize b) :
    let k := reachBound F.tariff (Fintype.card I) b
    (reach F D).bits ≤ k ∧ (∀ j, Small k ((reach F D).value j)) ∧
    ((∃ w, D.ReachDual w) → D.ReachDual (reach F D).value) := by
  have s := F.spec (assemble_size h).1
  rw [side_count] at s
  simpa only [reach,reachBound,Data.ReachDual,assemble_result] using s

theorem recognize_result :
    (recognize F D).result = true ↔ BoxRational.PSD D.Q ∧ D.Test (reach F D).value := by
  have good := (structural_result D.Q D.u D.b D.c).mpr ⟨D,rfl,rfl,rfl,rfl⟩
  simp only [recognize,both_result,good,true_and,test_result,psd_decision D.symm]

theorem recognition (h : D.InputSize b) :
    ((recognize F D).result = true ↔ BoxRational.PSD D.Q ∧ D.problem.Submodular) ∧
    recognizeBill F D ≤ recognizeBudget F.tariff (Fintype.card I) b := by
  obtain ⟨time,width,feasible⟩ := reach_spec F h
  constructor
  · rw [recognize_result,D.test_iff]
    refine and_congr_right fun _ => ⟨fun pass => ⟨_,pass⟩,?_⟩
    rintro ⟨w,ok | ok | ok | ok⟩
    · exact Or.inl ok
    · exact Or.inr (Or.inl ok)
    · exact Or.inr (Or.inr (Or.inl ok))
    exact Or.inr (Or.inr (Or.inr (feasible ⟨w,ok⟩)))
  have pivots := psd_work h.matrix D.symm univ.toList
  rw [Fintype.card_sum,Fintype.card_bool] at pivots
  have test := test_work (larger h (Nat.le_add_right b _))
    (fun j => (width j).mono (Nat.le_add_left _ b))
  refine add_le_add (add_le_add (add_le_add le_rfl (charge_mono (assemble_size h).2))
    (charge_mono time)) (charge_mono ?_)
  have consbit (x : List ℕ) : bitWork (0 :: x) = unitCost 0 + bitWork x := rfl
  simp only [recognize,both,consbit,bitWork_append]
  exact Nat.add_le_add_left (Nat.add_le_add (checked_work (structural_size h.matrix h.width))
    (Nat.add_le_add_left (Nat.add_le_add pivots test) _)) _

end Recognition

section Encoding

/-- One unary length, one sign and two padded magnitudes. -/
def wire (q : ℚ) := 3 * (width q + 2)

def branchBits (M : Data.Mixture I) :=
  let m := Fintype.card I
  m+2 + M.orders.card * (m*(m+1)) + (∑ σ, wire (M.weight σ)) +
    ∑ q, ∑ i, wire (M.point q i)

/-- The pivot list uses fixed-width indices. The solution also carries
n activation bits and the objective. -/
def answerBits (C : Data.Certificate I) (v : ℚ) :=
  let n := 2 + Fintype.card I
  (n+1)*(1 + C.psd.order.length) + n + wire v +
    (∑ i, wire (C.point i)) + (∑ j, wire (C.dual j)) + ∑ δ, branchBits (C.branch δ)

def branchSpace (m b : ℕ) :=
  let w := 3*(b+2)
  m+2 + (m+1)*(m*(m+1)) + (m+1)*w + queryCount m*((2+m)*w)

def answerSpace (m b : ℕ) :=
  let n := 2+m
  let w := 3*(b+2)
  (n+1)*(1+n) + n + w + n*w + sideCount m*w + 4*branchSpace m b

theorem wire_le {q : ℚ} (h : Small b q) : wire q ≤ 3*(b+2) :=
  Nat.mul_le_mul_left _ (Nat.add_le_add_right (width_le h) _)

theorem sum_bound {v : I → ℕ} (d : Fintype.card I ≤ k) (h : ∀ i, v i ≤ b) :
    ∑ i, v i ≤ k*b := by
  simpa using (sum_le_card_nsmul univ v b fun i _ => h i).trans
    (show univ.card (α := I) • b ≤ k*b by simpa using Nat.mul_le_mul_right b d)

theorem branch_space {M : Data.Mixture I} (h : MixtureSize M b) (hf : few M) :
    branchBits M ≤ branchSpace (Fintype.card I) b :=
  Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add_left (Nat.mul_le_mul_right _ hf) _)
    (sum_bound (order_count hf) fun σ => wire_le (h.weights σ)))
    (sum_bound (query_count hf) fun q => sum_bound (dim I) fun i => wire_le (h.points q i))

theorem answer_space [DecidableEq I] {D : Data I} {C : Data.Certificate I} {v : ℚ}
    (h : CertSize C b) (ok : C.Valid D) (hv : Small b v) :
    answerBits C v ≤ answerSpace (Fintype.card I) b := by
  have len := ok.1.1
  rw [Fintype.card_sum,Fintype.card_bool] at len
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add (Nat.add_le_add_right
      (Nat.mul_le_mul_left _ (Nat.add_le_add_left len _)) _) (wire_le hv))
    (sum_bound (dim I) fun i => wire_le (h.point i)))
    (sum_bound (side_count I).le fun j => wire_le (h.dual j)))
    (sum_bound (by simp) fun δ => branch_space (h.mixture δ) (ok.2.2.2 δ).1.1)

end Encoding

section Combine

variable [DecidableEq I] (A : BoxRoutine (Bool ⊕ I)) (B : Epigraph.Routine I)
    (F : DenseRoutine (Side I) I) (D : Data I)

def best (b : ℕ) := winner
  (fun δ => (solveBranch A B D δ b).candidate.value D δ) (false,false)

def collect (b : ℕ) : Data.Certificate I :=
  let δ := (best A B D b).result
  let c := (solveBranch A B D δ b).candidate
  ⟨⟨univ.toList⟩,(reach F D).value,fun t => (solveBranch A B D t b).witness,δ,c.active,c.point⟩

def outputHeight (P R S : Polynomial) (m b : ℕ) :=
  m + b + priceHeight P m b + (pointHeight P m b + lpHeight P R m b) + reachBound S m b

def combinationBill (b : ℕ) :=
  (∑ δ, solveBranchBill A B D δ b) + chargeBits (bitWork (best A B D b).trace)

def combinationBudget (P R : Polynomial) (m b : ℕ) :=
  repeatBill 4 (solveBranchBudget P R m b) + chargeBits (4 * cost (priceHeight P m b) 3)

variable {D}

theorem combine_spec (h : D.InputSize b) (pass : (recognize F D).result = true) :
    let C := collect A B F D b
    let H := outputHeight A.tariff B.tariff F.tariff (Fintype.card I) b
    C.Valid D ∧ CertSize C H ∧ Small H (C.value D) ∧
    combinationBill A B D b ≤ combinationBudget A.tariff B.tariff (Fintype.card I) b := by
  obtain ⟨psd,test⟩ := (recognize_result F).mp pass
  have sub := D.test_iff.mpr ⟨_,test⟩
  have good (t) := (branch_spec A B t h psd sub).1
  let vals := fun t => (solveBranch A B D t b).candidate.value D t
  let c := (best A B D b).result
  have win (t) : vals c ≤ vals t := winner_le vals (false,false) t
  have four : Fintype.card (Bool × Bool) = 4 := by simp
  have select := winner_work vals (false,false) fun t => (good t).value
  rw [four] at select
  have piv : BoxRational.PSDWitness.Valid D.Q ⟨univ.toList⟩ :=
    (psd_result _ _).mp ((psd_decision D.symm).mpr psd)
  refine ⟨⟨piv,test,(good c).box,fun t =>
    ⟨(good t).valid,(win t).trans (good t).tight⟩⟩,⟨?_,?_,?_⟩,?_,?_⟩
  · exact fun i => ((good c).point i).mono (by unfold outputHeight; omega)
  · exact fun j => ((reach_spec F h).2.1 j).mono (Nat.le_add_left _ _)
  · exact fun t => mixture_larger (good t).small (by unfold outputHeight; omega)
  · exact (good c).value.mono (by unfold outputHeight; omega)
  exact add_le_add (array_bill four.le fun t => (branch_spec A B t h psd sub).2)
    (charge_mono select)

end Combine

section Solve

variable [DecidableEq I] (A : BoxRoutine (Bool ⊕ I)) (B : Epigraph.Routine I)
    (F : DenseRoutine (Side I) I) (D : Data I)

/-- A failure means the sufficient class test fails. It says nothing
about the difficulty of the individual indicator problem. -/
def run (b : ℕ) : Option (Data.Certificate I × ℚ) :=
  if (recognize F D).result then
    let C := collect A B F D b
    some (C,(score D C.hubs C.active C.point).result)
  else none

/-- The bill includes output and a fresh independent verification. -/
def bill (b : ℕ) :=
  recognizeBill F D + if (recognize F D).result then
    let C := collect A B F D b
    let r := score D C.hubs C.active C.point
    combinationBill A B D b + chargeBits (bitWork r.trace) +
      chargeBits (answerBits C r.result) + chargeBits (bitWork (verify D C).trace)
  else 0

/-- An explicit polynomial in the number of tail coordinates and
the input width, for fixed external tariffs. -/
def budget (P R S : Polynomial) (m b : ℕ) :=
  let H := outputHeight P R S m b
  recognizeBudget S m b + (combinationBudget P R m b + chargeBits (cost H (scoreOps m)) +
    chargeBits (answerSpace m H) + chargeBits (checkWork m H))

def Correct (H : ℕ) : Option (Data.Certificate I × ℚ) → Prop
  | none => ¬ (BoxRational.PSD D.Q ∧ D.problem.Submodular)
  | some (C,v) =>
    v = C.value D ∧ (verify D C).result = true ∧ C.verify D = true ∧
    (fun i => (C.point i : ℝ)) ∈ Set.Icc 0 (fun i => (D.limit C.hubs C.active i : ℝ)) ∧
    IsLeast D.values (v : ℝ) ∧ CertSize C H ∧ Small H v ∧
    answerBits C v ≤ answerSpace (Fintype.card I) H ∧
    bitWork (verify D C).trace ≤ checkWork (Fintype.card I) H

variable {D}

/-- Polynomial reduction to the three cited optimization procedures.
The input may have a singular Hessian or no tail coordinates. -/
theorem polynomial_reduction (h : D.InputSize b) :
    let m := Fintype.card I
    let H := outputHeight A.tariff B.tariff F.tariff m b
    Correct D H (run A B F D b) ∧
    bill A B F D b ≤ budget A.tariff B.tariff F.tariff m b := by
  obtain ⟨decides,testWork⟩ := recognition F h
  by_cases pass : (recognize F D).result = true
  · obtain ⟨valid,small,short,combined⟩ := combine_spec A B F h pass
    let C := collect A B F D b
    let H := outputHeight A.tariff B.tariff F.tariff (Fintype.card I) b
    have size : D.InputSize H := larger h (by unfold H outputHeight; omega)
    have check := verify_work (show Fintype.card I ≤ H by unfold H outputHeight; omega) size small
    have yes : C.verify D = true := decide_eq_true valid
    have sound := C.sound D yes
    have space := answer_space small valid short
    have scoreWork := sized_work (score_size C.hubs C.active size small.point)
    simp only [run,bill,pass,↓reduceIte,Correct,score_result]
    exact ⟨⟨rfl,(verify_result D C).trans yes,yes,sound.1,sound.2,small,short,space,check⟩,
      add_le_add testWork (add_le_add (add_le_add (add_le_add combined (charge_mono scoreWork))
        (charge_mono space)) (charge_mono check))⟩
  simp only [run,bill,pass,Correct]
  exact ⟨fun yes => pass (decides.mpr yes),add_le_add testWork fun _ => Nat.zero_le _⟩

/-- Besides one feasibility LP and four oracle LPs, the bound pays for
the individual separation calls, a final prefix scan, a fresh solution
of the selected box and every box in the sparse certificate. -/
theorem call_counts (P R S : Polynomial) (m b : ℕ) :
    let k := lpHeight P R m b
    let upper := budget P R S m b
    upper .denseLPs = 1 ∧ upper .oracleLPs = 4 ∧ upper .separations = 4*k ∧
      upper .boxes = 4*(k*(m+1) + ((m+1)+1) + queryCount m) := by
  simp [budget,recognizeBudget,combinationBudget,solveBranchBudget,lpBudget,
    oracleBudget,prefixBudget,recoveryBudget,priceBudget,boxBudget,mixtureBudget,
    chargeBits,count,repeatBill]

end Solve

end Minlp.TwoHub.Work
