module

public import Minlp.TwoHubWorkOracle

@[expose] public section

/-!
# Recovering a branch from an exact primal and a basic LP dual

The external LP algorithm receives a coefficient bound, a cap and answers
to its adaptive queries. Its specification concerns arbitrary implicit
rows indexed by rank arrays. It provides primal and dual feasibility with
matching objectives. We derive that the cap has zero multiplier, normalize
the implicit rows, recover an optimal prefix, and construct the sparse
rational box witnesses required by the independent checker.
-/

noncomputable section
namespace Minlp.TwoHub.Work

open Finset GreedySubmod RationalElimination BorderedZ AllocationWork
open scoped Classical

variable {I : Type*} [Fintype I] {b k : ℕ}

namespace Epigraph

structure Output (I : Type*) [Fintype I] where
  primal : Trial I
  orders : Finset (OrderIndex I)
  weight : orders → ℚ
  lower : I → ℚ
  upper : I → ℚ
  cap : ℚ

variable (P : Epigraph I) (z : Output I)

/-- Stationarity in the height and in each cube coordinate,
with equality of the two objectives. -/
structure Solved : Prop where
  primal : P.Feasible z.primal
  basic : z.orders.card ≤ Fintype.card I + 1
  nonneg : ∀ σ, 0 ≤ z.weight σ
  atLow : ∀ i, 0 ≤ z.lower i
  atHigh : ∀ i, 0 ≤ z.upper i
  atCap : 0 ≤ z.cap
  mass : ∑ σ, z.weight σ = 1 + z.cap
  station : ∀ i, (∑ σ : z.orders, z.weight σ * P.slopes σ.val i) = z.lower i - z.upper i
  equal : z.primal.y = P.base * (∑ σ, z.weight σ) - P.top*z.cap - ∑ i, z.upper i

variable {P z}

theorem cap_zero (h : P.Ready b) (s : P.Solved z) : z.cap = 0 := by
  have sumPos := sum_nonneg (s := univ) fun i _ => s.atHigh i
  have eq := s.equal
  rw [s.mass] at eq
  have gap : 0 < P.top - z.primal.y := by
    have prod := mul_nonneg (sub_nonneg.mpr h.bottom.le) s.atCap
    linarith [h.bottom]
  have avg := sum_le_sum (s := univ) fun σ : z.orders => fun _ =>
    mul_le_mul_of_nonneg_left (s.primal.2.2 σ.val) (s.nonneg σ)
  simp only [rhs,mul_add,mul_sum,← mul_assoc,sum_add_distrib,← sum_mul,s.mass] at avg
  rw [sum_comm (f := fun σ : z.orders => fun i =>
      z.weight σ * P.slopes σ.val i * z.primal.x i)] at avg
  simp only [← sum_mul,s.station] at avg
  have floor : -(∑ i, z.upper i) ≤ ∑ i, (z.lower i - z.upper i) * z.primal.x i := by
    rw [← sum_neg_distrib]
    apply sum_le_sum
    intro i _
    have a := mul_nonneg (s.atLow i) (s.primal.1 i).1
    have c := mul_le_mul_of_nonneg_left (s.primal.1 i).2 (s.atHigh i)
    linarith
  by_contra hn
  have prod := mul_pos gap (lt_of_le_of_ne s.atCap (Ne.symm hn))
  linarith

theorem normalized (h : P.Ready b) (s : P.Solved z) :
    (∑ σ, z.weight σ) = 1 ∧
    z.primal.y ≤ P.base + ∑ i, min 0 (∑ σ : z.orders, z.weight σ * P.slopes σ.val i) := by
  have zero := cap_zero h s
  have unit : ∑ σ, z.weight σ = 1 := by rw [s.mass,zero,add_zero]
  refine ⟨unit,?_⟩
  rw [s.equal,unit,zero,mul_one,mul_zero,sub_zero,sub_eq_add_neg,← sum_neg_distrib]
  apply add_le_add_right
  exact sum_le_sum fun i _ => by
    rw [s.station]
    exact le_min (neg_nonpos.mpr (s.atHigh i)) (by linarith [s.atLow i])

/-- A request has one continuation per possible answer. Its charge
covers the LP's own work up to this request. -/
inductive Plan (I : Type*) [Fintype I]
  | finish (bits : ℕ) (out : Output I)
  | request (bits : ℕ) (point : Trial I) (next : Reply I → Plan I)

structure Record (I : Type*) [Fintype I] where
  out : Output I
  localBits : ℕ
  queries : List (Trial I)

def Plan.follow (answer : Trial I → Reply I) : Plan I → Record I
  | .finish bits out => ⟨out,bits,[]⟩
  | .request bits t next =>
    let later := Plan.follow answer (next (answer t))
    ⟨later.out,bits+later.localBits,t :: later.queries⟩

/-- A dense row has a constant and m+1 coefficients. A row label
uses m ranks. No enumeration of the row family is charged or required. -/
def input (m H : ℕ) := m+2 + arraySize (m+2) H + m*(m+1)

structure Bounded (r : Record I) (k : ℕ) : Prop where
  work : r.localBits ≤ k
  calls : r.queries.length ≤ k
  points : ∀ t ∈ r.queries, t.Short k
  primal : r.out.primal.Short k
  dual : ∀ σ, Small k (r.out.weight σ)

/-- Strong optimization and oracle duality from the chapter. The
polynomial is for the LP's private work, query count and widths only.
The plan cannot access the epigraph except through its cap and replies. -/
structure Routine (I : Type*) [Fintype I] where
  tariff : Polynomial
  run : ℕ → ℚ → Plan I
  spec : ∀ {P : Epigraph I} {H : ℕ}, P.Ready H → ∀ f : Trial I → Reply I,
    (∀ t, P.Correct t (f t)) →
    let r := (run H P.top).follow f
    P.Solved r.out ∧ Bounded r (tariff.bound (input (Fintype.card I) H))

end Epigraph

section BranchLP

variable (A : BoxRoutine (Bool ⊕ I)) (B : Epigraph.Routine I) (D : Data I) (δ : Bool × Bool)

def solveLP (b : ℕ) :=
  (B.run (facetHeight A.tariff (Fintype.card I) b) (ceiling D).result).follow (oracle A D δ)

def lpBill (b : ℕ) :=
  let r := solveLP A B D δ b
  count .oracleLPs + chargeBits (bitWork (ceiling D).trace) + chargeBits r.localBits +
    (r.queries.map (oracleBill A D δ)).sum

def lpHeight (P R : Polynomial) (m b : ℕ) := R.bound (Epigraph.input m (facetHeight P m b))

def lpBudget (P R : Polynomial) (m b : ℕ) :=
  let k := lpHeight P R m b
  count .oracleLPs + chargeBits (cost b (ceilingOps m)) + chargeBits k +
    repeatBill k (oracleBudget P m b k)

variable {D}

theorem lp_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) :
    let r := solveLP A B D δ b
    (model A D δ).Solved r.out ∧
      Epigraph.Bounded r (lpHeight A.tariff B.tariff (Fintype.card I) b) ∧
      lpBill A B D δ b ≤ lpBudget A.tariff B.tariff (Fintype.card I) b := by
  obtain ⟨solved,costs⟩ := B.spec (model_ready A δ h psd sub)
    (oracle A D δ) (fun t => oracle_correct A δ t h psd sub)
  exact ⟨solved,costs,add_le_add (add_le_add
    (add_le_add le_rfl (charge_mono (sized_work (ceiling_size h)))) (charge_mono costs.work))
    (list_bill costs.calls fun t ht => oracle_work A δ (costs.points t ht) h psd sub)⟩

end BranchLP

section Recovery

structure Candidate (I : Type*) where
  active : I → Bool
  point : (Bool ⊕ I) → ℚ

def Candidate.value (D : Data I) (δ : Bool × Bool) (c : Candidate I) :=
  D.total δ c.active c.point

variable (A : BoxRoutine (Bool ⊕ I)) (D : Data I) (δ : Bool × Bool) (z : Epigraph.Output I)

def leastRank :=
  let σ := order z.primal.x
  winner (prices A D δ σ) 0

def recoverPoint : Candidate I :=
  let σ := order z.primal.x
  let a := (flags σ (leastRank A D δ z).result).result
  ⟨a,(box A D δ a).value⟩

/-- The final box is solved again so that the prefix scan needs
only the table of values. -/
def recoveryBill :=
  let σ := order z.primal.x
  let k := leastRank A D δ z
  chargeBits (bitWork (sortTrace z.primal.x)) + prefixBill A D δ σ +
    chargeBits (bitWork k.trace) + chargeBits (bitWork (flags σ k.result).trace) +
    priceBill A D δ (flags σ k.result).result

def recoveryBudget (P : Polynomial) (m b k : ℕ) :=
  chargeBits (sortWork m k) + prefixBudget P m b +
    chargeBits ((m+1)*cost (priceHeight P m b) 3) + chargeBits (flagWork m) + priceBudget P m b

variable {D z}

theorem recovery_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (s : (model A D δ).Solved z) (short : z.primal.Short k) :
    let c := recoverPoint A D δ z
    BoxRational.Certificate D.Q D.b (D.limit δ c.active) c.point ∧
    (∀ i, Small (pointHeight A.tariff (Fintype.card I) b) (c.point i)) ∧
    Small (priceHeight A.tariff (Fintype.card I) b) (c.value D δ) ∧
    c.value D δ ≤ z.primal.y ∧
    recoveryBill A D δ z ≤ recoveryBudget A.tariff (Fintype.card I) b k := by
  let σ := order z.primal.x
  let r := leastRank A D δ z
  let a := (flags σ r.result).result
  have val : (recoverPoint A D δ z).value D δ = prices A D δ σ r.result := by
    simp only [prices,price,score_result]
    rfl
  have cmp := winner_work (prices A D δ σ) 0 fun i => (prefix_spec A δ σ h psd i).2
  rw [Fintype.card_fin] at cmp
  obtain ⟨cert,size,_⟩ := box_spec A δ a h psd
  refine ⟨cert,size,val.symm ▸ (prefix_spec A δ σ h psd _).2,?_,?_⟩
  · obtain ⟨j,hj,low⟩ := recover (D.branch δ) σ (fun i => (z.primal.x i : ℝ))
      (order_sorted _) (cube_cast s.primal.1)
    let i : Layer I := ⟨j,Nat.lt_succ_of_le hj⟩
    rw [val]
    refine (winner_le (prices A D δ σ) 0 i).trans ?_
    have feasible := Rat.cast_le (K := ℝ) |>.mpr (s.primal.2.2 σ)
    rw [row_cast A δ h psd] at feasible
    apply Rat.cast_le (K := ℝ) |>.mp
    rw [← (prefix_spec A δ σ h psd i).1]
    exact low.trans feasible
  exact add_le_add (add_le_add (add_le_add
    (add_le_add (charge_mono (sort_work short.1)) (prefix_work A δ σ h psd)) (charge_mono cmp))
    (charge_mono (flags_work σ r.result))) (price_spec A δ a h psd).2.2

end Recovery

section Mixture

variable (A : BoxRoutine (Bool ⊕ I)) (D : Data I) (δ : Bool × Bool) (z : Epigraph.Output I)

def mixture : Data.Mixture I :=
  ⟨z.orders,z.weight,fun q => (box A D δ (prepare q).result).value⟩

def mixtureBill := ∑ q : Data.Query z.orders,
  (chargeBits (bitWork (prepare q).trace) + boxBill A D δ (prepare q).result)

def mixtureBudget (P : Polynomial) (m b : ℕ) :=
  repeatBill (queryCount m) (chargeBits (prepareWork m) + boxBudget P m b)

variable {D z}

theorem same_rows (h : D.InputSize b) (psd : BoxRational.PSD D.Q) (M : Data.Mixture I)
    (valid : M.Valid D δ) :
    M.evaluate D δ none = (model A D δ).base ∧
    ∀ σ i, M.difference D δ σ i = (model A D δ).slopes σ.val i := by
  have val (q : Data.Query M.orders) : (M.evaluate D δ q : ℝ) = D.branch δ {i | Data.pattern q i} :=
    (D.certified δ psd (valid.2.2.2 q)).symm
  constructor
  · apply Rat.cast_injective (α := ℝ)
    rw [val]
    simp [model,base_cast A δ h psd,Data.pattern]
  intro σ i
  apply Rat.cast_injective (α := ℝ)
  rw [Data.Mixture.difference,Rat.cast_sub,val,val,Data.prior_set]
  simp only [model,gain_result A δ _ h psd,greedy_first]
  simp [Data.pattern,first]

theorem mixture_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) (s : (model A D δ).Solved z)
    (short : ∀ σ, Small k (z.weight σ)) :
    let M := mixture A D δ z
    M.Valid D δ ∧ z.primal.y ≤ M.lowerBound D δ ∧
    MixtureSize M (pointHeight A.tariff (Fintype.card I) b+k) ∧
    mixtureBill A D δ z ≤ mixtureBudget A.tariff (Fintype.card I) b := by
  let M := mixture A D δ z
  obtain ⟨mass,low⟩ := Epigraph.normalized (model_ready A δ h psd sub) s
  have qp (q : Data.Query M.orders) := box_spec A δ (prepare q).result h psd
  have valid : M.Valid D δ := by
    refine ⟨s.basic,s.nonneg,mass,fun q => ?_⟩
    rw [← prepare_result q]
    exact (qp q).1
  obtain ⟨base,row⟩ := same_rows A δ h psd M valid
  refine ⟨valid,?_,⟨fun q i => ((qp q).2.1 i).mono (Nat.le_add_right _ _),
    fun σ => (short σ).mono (Nat.le_add_left _ _)⟩,?_⟩
  · change z.primal.y ≤ M.lowerBound D δ
    simp only [Data.Mixture.lowerBound,base,row]
    exact low
  exact array_bill (query_count (M := M) valid.1) fun q =>
    add_le_add (charge_mono (prepare_work q)) (qp q).2.2

theorem mixture_larger {M : Data.Mixture I} (h : MixtureSize M b) (le : b ≤ k) :
    MixtureSize M k := ⟨fun q i => (h.points q i).mono le,fun σ => (h.weights σ).mono le⟩

end Mixture

section Branch

variable (A : BoxRoutine (Bool ⊕ I)) (B : Epigraph.Routine I) (D : Data I) (δ : Bool × Bool)

structure Branch (I : Type*) [Fintype I] where
  candidate : Candidate I
  witness : Data.Mixture I

def solveBranch (b : ℕ) : Branch I :=
  let z := (solveLP A B D δ b).out
  ⟨recoverPoint A D δ z,mixture A D δ z⟩

def solveBranchBill (b : ℕ) :=
  let z := (solveLP A B D δ b).out
  lpBill A B D δ b + recoveryBill A D δ z + mixtureBill A D δ z

def solveBranchBudget (P R : Polynomial) (m b : ℕ) :=
  lpBudget P R m b + recoveryBudget P m b (lpHeight P R m b) + mixtureBudget P m b

structure GoodBranch (P R : Polynomial) (b : ℕ) (r : Branch I) : Prop where
  box : BoxRational.Certificate D.Q D.b (D.limit δ r.candidate.active) r.candidate.point
  point : ∀ i, Small (pointHeight P (Fintype.card I) b) (r.candidate.point i)
  value : Small (priceHeight P (Fintype.card I) b) (r.candidate.value D δ)
  valid : r.witness.Valid D δ
  tight : r.candidate.value D δ ≤ r.witness.lowerBound D δ
  small : MixtureSize r.witness (pointHeight P (Fintype.card I) b+lpHeight P R (Fintype.card I) b)

variable {D}

theorem branch_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) :
    GoodBranch D δ A.tariff B.tariff b (solveBranch A B D δ b) ∧
      solveBranchBill A B D δ b ≤ solveBranchBudget A.tariff B.tariff (Fintype.card I) b := by
  obtain ⟨s,costs,work⟩ := lp_spec A B δ h psd sub
  obtain ⟨box,size,val,low,w⟩ := recovery_spec A δ h psd s costs.primal
  obtain ⟨valid,high,small,wm⟩ := mixture_spec A δ h psd sub s costs.dual
  exact ⟨⟨box,size,val,valid,low.trans high,small⟩,add_le_add (add_le_add work w) wm⟩

end Branch

end Minlp.TwoHub.Work
