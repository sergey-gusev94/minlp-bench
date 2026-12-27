module

public import Minlp.TwoHubWorkTests

@[expose] public section

/-!
# Querying the branch function and scanning prefixes

BoxRoutine is the external exact convex QP algorithm. Its contract is
for arbitrary rational symmetric positive semidefinite objectives on a
box, including singular forms. Assembly of each box, extraction of each
branch value, ordering, prefix generation and comparisons are charged
separately. The ledger counts solver calls as well as bit work.
-/

noncomputable section
namespace Minlp.TwoHub.Work

open Sum Finset GreedySubmod RationalElimination BorderedZ AllocationWork
open scoped Classical

variable {I J : Type*} {n m b k : ℕ}

/-- A fixed polynomial majorant for one external algorithm. -/
structure Polynomial where
  factor : ℕ
  degree : ℕ

def Polynomial.bound (P : Polynomial) (size : ℕ) := (P.factor + 1) * (size + 1)^P.degree

inductive Item
  | bits | boxes | separations | denseLPs | oracleLPs

abbrev Ledger := Item → ℕ

def chargeBits (n : ℕ) : Ledger
  | .bits => n
  | _ => 0

def count (i : Item) : Ledger := fun j => if j = i then 1 else 0

def repeatBill (n : ℕ) (x : Ledger) : Ledger := fun i => n * x i

theorem charge_mono (h : n ≤ m) : chargeBits n ≤ chargeBits m := by
  intro i
  cases i <;> first | exact h | exact le_rfl

theorem array_bill [Fintype I] {f : I → Ledger} {x : Ledger}
    (d : Fintype.card I ≤ n) (h : ∀ i, f i ≤ x) : ∑ i, f i ≤ repeatBill n x := by
  intro j
  simp only [Finset.sum_apply,repeatBill]
  simpa using (sum_le_card_nsmul univ (fun i => f i j) (x j) fun i _ => h i j).trans
    (show univ.card (α := I) • x j ≤ n * x j by
      simpa using Nat.mul_le_mul_right (x j) d)

theorem list_bill {l : List I} {f : I → Ledger} {x : Ledger}
    (d : l.length ≤ n) (h : ∀ i ∈ l, f i ≤ x) : (l.map f).sum ≤ repeatBill n x := by
  suffices (l.map f).sum ≤ repeatBill l.length x from this.trans fun _ => Nat.mul_le_mul_right _ d
  clear d
  induction l with
  | nil => intro i; simp [repeatBill]
  | cons a l ih =>
    rw [List.map_cons,List.sum_cons]
    refine (add_le_add (h a (by simp)) (ih fun i hi => h i (by simp [hi]))).trans ?_
    intro j
    simp [repeatBill,Nat.succ_mul,add_comm]

/-- Dimensions, plus a padded numerator and denominator for each entry. -/
def arraySize (n b : ℕ) := (n+1)*(2*b+4)

def boxInput (n b : ℕ) := n+1 + arraySize (n*n + 2*n) b

structure Answer (α : Type*) where
  value : α
  bits : ℕ

/-- Exact rational box QP as cited in the chapter. Only bit work and
output size of this single generic subroutine are hypotheses. -/
structure BoxRoutine (J : Type*) [Fintype J] where
  tariff : Polynomial
  run : (J → J → ℚ) → (J → ℚ) → (J → ℚ) → Answer (J → ℚ)
  spec : ∀ {Q v u b}, (∀ i j, Small b (Q i j)) → (∀ i, Small b (v i)) →
    (∀ i, Small b (u i)) → (∀ i j, Q i j = Q j i) → BoxRational.PSD Q → 0 ≤ u →
    let z := run Q v u
    let cap := tariff.bound (boxInput (Fintype.card J) b)
    z.bits ≤ cap ∧ (∀ i, Small cap (z.value i)) ∧ z.value ∈ Set.Icc 0 u ∧
    IsMinOn (BoxRational.cost Q v) (Set.Icc 0 (fun i => (u i : ℝ))) (fun i => (z.value i : ℝ))

section Box

variable [Fintype I] (A : BoxRoutine (Bool ⊕ I)) (D : Data I) (δ : Bool × Bool)
    (a : I → Bool)

def box := A.run D.Q D.b (D.limit δ a)

def boxTrace :=
  visits fun i : Bool ⊕ I =>
    (visits fun j => (read (D.Q i j)).trace) ++ (read (D.b i)).trace ++ (cap D δ a i).trace

def boxBill := chargeBits (bitWork (boxTrace D δ a)) +
  (chargeBits (box A D δ a).bits + count .boxes)

def pointHeight (P : Polynomial) (m b : ℕ) := P.bound (boxInput (2+m) b)

def boxBudget (P : Polynomial) (m b : ℕ) :=
  let n := 2 + m
  chargeBits (n*(n*cost b 1 + cost b 1 + cost b 2)) +
    (chargeBits (pointHeight P m b) + count .boxes)

def price := score D δ a (box A D δ a).value

def priceBill := boxBill A D δ a + chargeBits (bitWork (price A D δ a).trace)

def priceHeight (P : Polynomial) (m b : ℕ) := (b+pointHeight P m b+1) * scoreOps m

def priceBudget (P : Polynomial) (m b : ℕ) :=
  boxBudget P m b + chargeBits (cost (b+pointHeight P m b) (scoreOps m))

variable {D}

theorem box_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q) :
    let p := box A D δ a
    BoxRational.Certificate D.Q D.b (D.limit δ a) p.value ∧
    (∀ i, Small (pointHeight A.tariff (Fintype.card I) b) (p.value i)) ∧
    boxBill A D δ a ≤ boxBudget A.tariff (Fintype.card I) b := by
  have small (i) : Small b (D.limit δ a i) := by
    rcases i with (_ | _) | i <;> simp only [Data.limit] <;> split
    all_goals first | exact h.width _ | exact Small.zero _
  have spec := A.spec h.matrix h.linear small D.symm psd (D.limit_nonneg δ a)
  simp only [Fintype.card_sum,Fintype.card_bool] at spec
  refine ⟨(BoxRational.certificate_iff _ _ _ D.symm psd _).mpr spec.2.2,spec.2.1,
    add_le_add (charge_mono ?_) (add_le_add (charge_mono spec.1) le_rfl)⟩
  apply visits_work (dim I)
  intro i
  rw [bitWork_append,bitWork_append]
  exact Nat.add_le_add (Nat.add_le_add
    (visits_work (dim I) fun j => sized_work (Sized.input (h.matrix i j)))
    (sized_work (Sized.input (h.linear i)))) (sized_work (cap_size δ a h i))

theorem price_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q) :
    D.branch δ {i | a i} = ((price A D δ a).result : ℝ) ∧
    Small (priceHeight A.tariff (Fintype.card I) b) (price A D δ a).result ∧
    priceBill A D δ a ≤ priceBudget A.tariff (Fintype.card I) b := by
  obtain ⟨valid,small,bill⟩ := box_spec A δ a h psd
  have val := score_size δ a (larger h (Nat.le_add_right b _))
    (fun i => (small i).mono (Nat.le_add_left _ b))
  refine ⟨?_,val.small,add_le_add bill (charge_mono (sized_work val))⟩
  rw [price,score_result]
  exact D.certified δ psd valid

end Box

section Sorting

variable [Fintype I] (ρ : I → ℚ)

def before (i j : I) :=
  ρ j < ρ i ∨ ρ i = ρ j ∧ Fintype.equivFin I i < Fintype.equivFin I j

def predSet (j : I) := univ.filter fun i => before ρ i j

theorem pred_mem (i j : I) : i ∈ predSet ρ j ↔ before ρ i j := by simp [predSet]

theorem pred_irrefl (i : I) : i ∉ predSet ρ i := by simp [pred_mem,before]

theorem pred_lt (i j : I) (h : before ρ i j) : (predSet ρ i).card < (predSet ρ j).card := by
  apply card_lt_card
  refine ⟨fun k hk => ?_,fun sub => pred_irrefl ρ i (sub ((pred_mem ρ i j).mpr h))⟩
  rw [pred_mem] at hk ⊢
  rcases hk with hki | ⟨eki,hki⟩ <;> rcases h with hij | ⟨eij,hij⟩
  · exact Or.inl (hij.trans hki)
  · exact Or.inl (eij ▸ hki)
  · exact Or.inl (eki.symm ▸ hij)
  exact Or.inr ⟨eki.trans eij,hki.trans hij⟩

def rank (i : I) : Fin (Fintype.card I) :=
  ⟨(predSet ρ i).card,by
    rw [← card_univ]
    exact card_lt_card ⟨subset_univ _,fun h => pred_irrefl ρ i (h (mem_univ i))⟩⟩

theorem ranks_injective : Function.Injective (rank ρ) := by
  intro i j e
  have a : ¬ before ρ i j := fun h => (show rank ρ i < rank ρ j from pred_lt ρ i j h).ne e
  have c : ¬ before ρ j i := fun h => (show rank ρ j < rank ρ i from pred_lt ρ j i h).ne e.symm
  have eq : ρ i = ρ j :=
    le_antisymm (le_of_not_gt fun h => a (Or.inl h)) (le_of_not_gt fun h => c (Or.inl h))
  apply (Fintype.equivFin I).injective
  exact le_antisymm (le_of_not_gt fun h => c (Or.inr ⟨eq.symm,h⟩))
    (le_of_not_gt fun h => a (Or.inr ⟨eq,h⟩))

def order : OrderIndex I := Equiv.ofBijective (rank ρ)
  ((Fintype.bijective_iff_injective_and_card _).mpr ⟨ranks_injective ρ,by simp⟩)

theorem order_sorted : Sorted (order ρ) (fun i => (ρ i : ℝ)) := by
  intro i j hij
  exact Rat.cast_le.mpr (le_of_not_gt fun h => not_lt_of_ge hij (pred_lt ρ j i (Or.inl h)))

/-- Compare values, breaking ties by position in the input array. -/
def precedes (i j : I) :=
  either (lt (read (ρ j)) (read (ρ i)))
    (both (eq (read (ρ i)) (read (ρ j)))
      (lt (read (Fintype.equivFin I i).val) (read (Fintype.equivFin I j).val)))

theorem precedes_result (i j) : (precedes ρ i j).result = true ↔ before ρ i j := by
  simp only [precedes,either_result,both_result,lt_result,eq_result,read_val,Nat.cast_lt,
    before]
  rfl

/-- Each pair inspection also charges an update of a rank counter. -/
def sortTrace :=
  visits fun ij : I × I => (precedes ρ ij.1 ij.2).trace ++ [Fintype.card I]

def sortWork (m b : ℕ) := (m*m) * (cost (b+m) 11 + unitCost m)

variable {ρ}

theorem sort_work (h : ∀ i, Small b (ρ i)) :
    bitWork (sortTrace ρ) ≤ sortWork (Fintype.card I) b := by
  have v (i) := Sized.input ((h i).mono (Nat.le_add_right b (Fintype.card I)))
  have idx (i) := Sized.input (nat_small ((Fintype.equivFin I i).isLt.le.trans (Nat.le_add_left _ b)))
  apply visits_work (by rw [Fintype.card_prod])
  intro ij
  rw [bitWork_append]
  apply Nat.add_le_add
  · exact checked_work (either_size (compare _ (v ij.2) (v ij.1))
      ((compare _ (v ij.1) (v ij.2)).conj (compare _ (idx ij.1) (idx ij.2))))
  simp [bitWork]

end Sorting

section Minimum

variable (v : I → ℚ) (start : I)

/-- Keep one index of least value, also allowing the fallback. -/
def winnerList : List I → Run I
  | [] => ⟨start,[]⟩
  | i :: l =>
    let tail := winnerList l
    let test := lt (read (v i)) (read (v tail.result))
    ⟨if test.result then i else tail.result, test.trace ++ tail.trace⟩

theorem winnerList_le (l : List I) (i : I) (hi : i ∈ l) :
    v (winnerList v start l).result ≤ v i := by
  induction l with
  | nil => simp at hi
  | cons j l ih =>
    rw [winnerList]
    simp only [lt_result,read_val]
    rcases List.mem_cons.mp hi with rfl | h
    · split
      · exact le_rfl
      exact le_of_not_gt (by assumption)
    specialize ih h
    split
    · exact (le_of_lt (by assumption)).trans ih
    exact ih

theorem winnerList_work (h : ∀ i, Small b (v i)) (l : List I) :
    bitWork (winnerList v start l).trace ≤ l.length * cost b 3 := by
  induction l with
  | nil => simp [winnerList,bitWork]
  | cons i l ih =>
    simp only [winnerList,bitWork_append,List.length_cons,Nat.succ_mul]
    rw [add_comm (l.length*_)]
    exact Nat.add_le_add (checked_work (compare _ (Sized.input (h i))
      (Sized.input (h (winnerList v start l).result)))) ih

variable [Fintype I]

def winner := winnerList v start univ.toList

theorem winner_le (i : I) : v (winner v start).result ≤ v i :=
  winnerList_le _ _ _ _ (by simp)

theorem winner_work (h : ∀ i, Small b (v i)) :
    bitWork (winner v start).trace ≤ Fintype.card I * cost b 3 := by
  simpa only [winner,length_toList,card_univ] using winnerList_work v start h univ.toList

end Minimum

section Prefixes

variable [Fintype I] (A : BoxRoutine (Bool ⊕ I)) (D : Data I) (δ : Bool × Bool)
    (σ : OrderIndex I)

abbrev Layer (I : Type*) [Fintype I] := Fin (Fintype.card I + 1)

def prices (k : Layer I) := (price A D δ (flags σ k).result).result

/-- Keep the m+1 prices in a table shared by all entries in a row. -/
def prefixBill :=
  ∑ k : Layer I, (chargeBits (bitWork (flags σ k).trace) + priceBill A D δ (flags σ k).result)

def prefixBudget (P : Polynomial) (m b : ℕ) :=
  repeatBill (m+1) (chargeBits (flagWork m) + priceBudget P m b)

def gain (i : I) :=
  sub (read (prices A D δ σ (σ i).succ)) (read (prices A D δ σ (σ i).castSucc))

def planeTrace := visits fun i => (gain A D δ σ i).trace

def planeWork (P : Polynomial) (m b : ℕ) := m * cost (priceHeight P m b) 3

variable {D}

theorem prefix_spec (h : D.InputSize b) (psd : BoxRational.PSD D.Q) (k : Layer I) :
    D.branch δ (first σ k.val) = (prices A D δ σ k : ℝ) ∧
    Small (priceHeight A.tariff (Fintype.card I) b) (prices A D δ σ k) := by
  obtain ⟨e,size,_⟩ := price_spec A δ (flags σ k).result h psd
  rw [flags_result] at e
  exact ⟨e,size⟩

theorem prefix_work (h : D.InputSize b) (psd : BoxRational.PSD D.Q) :
    prefixBill A D δ σ ≤ prefixBudget A.tariff (Fintype.card I) b :=
  array_bill (by simp) fun k =>
    add_le_add (charge_mono (flags_work σ k)) (price_spec A δ (flags σ k).result h psd).2.2

theorem gain_result (h : D.InputSize b) (psd : BoxRational.PSD D.Q) (i) :
    ((gain A D δ σ i).result : ℝ) = greedy (D.branch δ) σ i := by
  rw [gain,sub_val,read_val,read_val,Rat.cast_sub,← (prefix_spec A δ σ h psd _).1,
    ← (prefix_spec A δ σ h psd _).1,greedy_first]
  rfl

theorem gain_size (h : D.InputSize b) (psd : BoxRational.PSD D.Q) (i) :
    Sized (priceHeight A.tariff (Fintype.card I) b) 3 (gain A D δ σ i) :=
  (Sized.input (prefix_spec A δ σ h psd _).2).minus (Sized.input (prefix_spec A δ σ h psd _).2)

theorem plane_work (h : D.InputSize b) (psd : BoxRational.PSD D.Q) :
    bitWork (planeTrace A D δ σ) ≤ planeWork A.tariff (Fintype.card I) b :=
  bitWork_visits_le fun i => sized_work (gain_size A δ σ h psd i)

theorem sorted_rank (ρ : I → ℚ) (j : I) : ((order ρ) j).val =
    (univ.filter fun i => (precedes ρ i j).result = true).card := by
  simp only [precedes_result]
  rfl

end Prefixes

end Minlp.TwoHub.Work
