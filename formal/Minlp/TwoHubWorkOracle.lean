module

public import Minlp.TwoHubWorkQueries

@[expose] public section

/-!
# Strong separation for the capped epigraph

The implicit family has a common intercept and arbitrary slopes indexed by
rank arrays. An answer either proves membership or identifies a violated
row and supplies its coefficients. For a two-hub branch the implicit rows
are greedy differences. The program uses only the prices in the order
computed from the query point.
-/

noncomputable section
namespace Minlp.TwoHub.Work

open Finset GreedySubmod RationalElimination BorderedZ AllocationWork
open scoped Classical

variable {I : Type*} {b k : ℕ}

structure Trial (I : Type*) where
  x : I → ℚ
  y : ℚ

def Trial.Short (t : Trial I) (k : ℕ) := (∀ i, Small k (t.x i)) ∧ Small k t.y

def Cube (x : I → ℚ) := ∀ i, x i ∈ Set.Icc (0 : ℚ) 1

theorem cube_cast {x : I → ℚ} (h : Cube x) (i) : (x i : ℝ) ∈ Set.Icc (0 : ℝ) 1 := by
  exact ⟨Rat.cast_nonneg.mpr (h i).1,by exact_mod_cast (h i).2⟩

variable [Fintype I]

structure Epigraph (I : Type*) [Fintype I] where
  top : ℚ
  base : ℚ
  slopes : OrderIndex I → I → ℚ

namespace Epigraph

variable (P : Epigraph I)

def rhs (σ : OrderIndex I) (x : I → ℚ) := P.base + ∑ i, P.slopes σ i * x i

def Feasible (t : Trial I) := Cube t.x ∧ t.y ≤ P.top ∧ ∀ σ, P.rhs σ t.x ≤ t.y

/-- Each row has small coefficients and is supporting. The top contains
the entire cube. At x=0 all implicit rows attain the same value. -/
structure Ready (H : ℕ) : Prop where
  topSize : Small H P.top
  baseSize : Small H P.base
  rowSize : ∀ σ i, Small H (P.slopes σ i)
  topFace : ∀ x : I → ℝ, (∀ i, x i ∈ Set.Icc (0 : ℝ) 1) → ∀ σ,
    (P.base : ℝ) + ∑ i, (P.slopes σ i : ℝ) * x i < P.top
  bottom : P.base < P.top

inductive Reply (I : Type*) [Fintype I]
  | member
  | low (i : I)
  | high (i : I)
  | top
  | cut (r : OrderIndex I) (base : ℚ) (slope : I → ℚ)

def Correct (t : Trial I) : Reply I → Prop
  | .member => P.Feasible t
  | .low i => t.x i < 0
  | .high i => 1 < t.x i
  | .top => P.top < t.y
  | .cut σ a w => a = P.base ∧ w = P.slopes σ ∧ t.y < P.rhs σ t.x

end Epigraph

section Program

variable (A : BoxRoutine (Bool ⊕ I)) (D : Data I) (δ : Bool × Bool)

/-- A mathematical description of all rows. Only the separation oracle
and the cap are supplied to the LP algorithm. -/
def model : Epigraph I where
  top := (ceiling D).result
  base := prices A D δ (Fintype.equivFin I) 0
  slopes σ i := (gain A D δ σ i).result

def facetHeight (P : Polynomial) (m b : ℕ) :=
  (b+1)*ceilingOps m + (priceHeight P m b+1)*3

variable {D}

theorem base_cast (h : D.InputSize b) (psd : BoxRational.PSD D.Q) (σ : OrderIndex I) :
    (prices A D δ σ 0 : ℝ) = D.branch δ ∅ := by
  simpa only [Fin.val_zero,first_zero] using (prefix_spec A δ σ h psd 0).1.symm

theorem row_cast (h : D.InputSize b) (psd : BoxRational.PSD D.Q) (σ : OrderIndex I) (x : I → ℚ) :
    ((model A D δ).rhs σ x : ℝ) = plane (D.branch δ) σ (fun i => (x i : ℝ)) := by
  simp only [model,Epigraph.rhs,Rat.cast_add,Rat.cast_sum,Rat.cast_mul,base_cast A δ h psd,
    gain_result A δ _ h psd,plane]

theorem model_ready (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) :
    (model A D δ).Ready (facetHeight A.tariff (Fintype.card I) b) := by
  refine ⟨(ceiling_size h).small.mono (Nat.le_add_right _ _),
    (prefix_spec A δ _ h psd 0).2.mono ?_,
    fun σ i => (gain_size A δ σ h psd i).small.mono (Nat.le_add_left _ _),?_,?_⟩
  · unfold facetHeight
    omega
  · intro x hx σ
    simp only [model,ceiling_result,Rat.cast_add,Rat.cast_one,base_cast A δ h psd,
      gain_result A δ _ h psd]
    exact D.top_face δ sub hx σ
  apply Rat.cast_lt (K := ℝ) |>.mp
  simp only [model,ceiling_result,Rat.cast_add,Rat.cast_one,base_cast A δ h psd]
  exact (D.greedy_face δ).1

variable (D) (t : Trial I)

def boxFlag (i : I) :=
  both (le (read 0) (read (t.x i))) (le (read (t.x i)) (read 1))

def bad (i : I) : ℚ := if (boxFlag t i).result then 0 else 1

def findBad := scan (bad t)

omit [Fintype I] in
theorem bad_result (i) : bad t i = 0 ↔ t.x i ∈ Set.Icc (0 : ℚ) 1 := by
  simp [bad,boxFlag,Set.mem_Icc]

def topOK := le (read t.y) (read (ceiling D).result)

def rowOK (a : ℚ) (w : I → ℚ) :=
  le (add (read a) (total fun i => mul (read (w i)) (read (t.x i)))) (read t.y)

/-- The row arithmetic is evaluated even if an explicit bound fails. -/
def respond (σ : OrderIndex I) (a : ℚ) (w : I → ℚ) : Epigraph.Reply I :=
  match (findBad t).result with
  | some i => if (lt (read (t.x i)) (read 0)).result then .low i else .high i
  | none => if (topOK D t).result then
      if (rowOK t a w).result then .member else .cut σ a w
    else .top

def oracle : Epigraph.Reply I :=
  let σ := order t.x
  respond D t σ (prices A D δ σ 0) (fun i => (gain A D δ σ i).result)

variable {D}

theorem oracle_correct (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) :
    (model A D δ).Correct t (oracle A D δ t) := by
  let σ := order t.x
  have base : prices A D δ σ 0 = (model A D δ).base :=
    Rat.cast_injective ((base_cast A δ h psd σ).trans (base_cast A δ h psd _).symm)
  have row : (rowOK t (model A D δ).base ((model A D δ).slopes σ)).result = true ↔
      (model A D δ).rhs σ t.x ≤ t.y := by simp [rowOK,Epigraph.rhs]
  have top : (topOK D t).result = true ↔ t.y ≤ (model A D δ).top := by simp [topOK,model]
  change (model A D δ).Correct t
    (respond D t σ (prices A D δ σ 0) ((model A D δ).slopes σ))
  rw [base,respond]
  cases ef : (findBad t).result with
  | some i =>
    have fail : t.x i ∉ Set.Icc (0 : ℚ) 1 :=
      fun e => scan_some (f := bad t) ef ((bad_result t i).mpr e)
    simp only [lt_result,read_val]
    split
    · exact (by assumption : t.x i < 0)
    next hn => exact (show 1 < t.x i from lt_of_not_ge fun le => fail ⟨le_of_not_gt hn,le⟩)
  | none =>
    have cube : Cube t.x := fun i => (bad_result t i).mp (scan_none (f := bad t) ef i)
    simp only [top,row]
    split
    · next ht =>
      split
      · next hr =>
        refine ⟨cube,ht,fun τ => ?_⟩
        have good := Rat.cast_le (K := ℝ) |>.mpr hr
        rw [row_cast A δ h psd] at good
        apply Rat.cast_le (K := ℝ) |>.mp
        rw [row_cast A δ h psd]
        exact (separate _ σ (D.branch_submodular δ sub)
          (order_sorted t.x) (cube_cast cube) _).mpr good τ
      next hr => exact ⟨rfl,rfl,lt_of_not_ge hr⟩
    next ht => exact (show (model A D δ).top < t.y from lt_of_not_ge ht)

end Program

section Work

variable (A : BoxRoutine (Bool ⊕ I)) (D : Data I) (δ : Bool × Bool) (t : Trial I)

/-- The explicit tests include both endpoints at every coordinate,
a scan to locate the first violation and comparison with the cap. -/
def boundTrace :=
  let signs := visits fun i => (lt (read (t.x i)) (read 0)).trace
  (visits fun i => (boxFlag t i).trace) ++ (findBad t).trace ++ signs ++ (topOK D t).trace

def oracleBill :=
  let σ := order t.x
  let a := prices A D δ σ 0
  let w := fun i => (gain A D δ σ i).result
  count .separations + chargeBits (bitWork (boundTrace D t)) +
    chargeBits (bitWork (sortTrace t.x)) + prefixBill A D δ σ +
    chargeBits (bitWork (planeTrace A D δ σ)) + chargeBits (bitWork (rowOK t a w).trace)

def boundWork (m H k : ℕ) :=
  m * cost k 7 + m * unitCost 0 + m * cost k 3 + cost (H+k) 3

def rowTestOps (m : ℕ) := 1 + sumOps m 3 + 1 + 1 + 1

def oracleBudget (P : Polynomial) (m b k : ℕ) :=
  let H := facetHeight P m b
  count .separations + chargeBits (boundWork m H k) +
    chargeBits (sortWork m k) + prefixBudget P m b +
    chargeBits (planeWork P m b) + chargeBits (cost (H+k) (rowTestOps m))

theorem find_work : bitWork (findBad t).trace ≤ Fintype.card I * unitCost 0 := by
  have small (i) : Small 0 (bad t i) := by
    unfold bad
    split
    · exact Small.zero _
    exact Small.one _
  have aux (l : List I) : bitWork (scanList (bad t) l).trace ≤ l.length * unitCost 0 := by
    induction l with
    | nil => simp [scanList,bitWork]
    | cons i l ih =>
      rw [List.length_cons,Nat.succ_mul,Nat.add_comm]
      exact Nat.add_le_add (unitCost_mono (width_le (small i))) ih
  simpa only [findBad,scan,length_toList,card_univ] using aux univ.toList

variable {D t}

theorem bound_work (ht : t.Short k) (h : D.InputSize b) :
    bitWork (boundTrace D t) ≤
      boundWork (Fintype.card I) (facetHeight A.tariff (Fintype.card I) b) k := by
  have cap : Small (facetHeight A.tariff (Fintype.card I) b) (ceiling D).result :=
    (ceiling_size h).small.mono (Nat.le_add_right _ _)
  have z := Sized.input (Small.zero k)
  have u := Sized.input (Small.one k)
  have x (i) := Sized.input (ht.1 i)
  simp only [boundTrace,bitWork_append]
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (bitWork_visits_le fun i => checked_work ?_) (find_work t))
    (bitWork_visits_le fun i => checked_work ?_)) (checked_work ?_)
  · exact (compare _ z (x i)).conj (compare _ (x i) u)
  · exact compare _ (x i) z
  exact compare _ (Sized.input (ht.2.mono (Nat.le_add_left _ _)))
    (Sized.input (cap.mono (Nat.le_add_right _ _)))

theorem oracle_work (ht : t.Short k) (h : D.InputSize b) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) :
    oracleBill A D δ t ≤ oracleBudget A.tariff (Fintype.card I) b k := by
  let σ := order t.x
  let H := facetHeight A.tariff (Fintype.card I) b
  have ready := model_ready A δ h psd sub
  have base : Small H (prices A D δ σ 0) := by
    have eq : prices A D δ σ 0 = (model A D δ).base :=
      Rat.cast_injective ((base_cast A δ h psd σ).trans (base_cast A δ h psd _).symm)
    exact eq.symm ▸ ready.baseSize
  have a := Sized.input (base.mono (Nat.le_add_right _ k))
  have s (i) := Sized.input ((ready.rowSize σ i).mono (Nat.le_add_right _ k))
  have x (i) := Sized.input ((ht.1 i).mono (Nat.le_add_left _ H))
  have y := Sized.input (ht.2.mono (Nat.le_add_left _ H))
  refine add_le_add (add_le_add (add_le_add (add_le_add
    (add_le_add le_rfl (charge_mono (bound_work A ht h)))
    (charge_mono (sort_work ht.1))) (prefix_work A δ _ h psd))
    (charge_mono (plane_work A δ _ h psd))) (charge_mono (checked_work ?_))
  have dot := Sized.sum le_rfl fun i => (s i).times (x i)
  have test := compare (fun x y => decide (x ≤ y)) (a.plus dot) y
  exact test

theorem oracle_boxes (t : Trial I) : oracleBill A D δ t .boxes = Fintype.card I + 1 := by
  simp [oracleBill,prefixBill,priceBill,boxBill,chargeBits,count,Layer]

end Work

end Minlp.TwoHub.Work
