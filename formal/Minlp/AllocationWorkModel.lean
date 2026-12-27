module

public import Minlp.RationalEliminationCore
public import Minlp.ProvenResourceRankProductHulls

@[expose] public section

/-!
# Counting rational operations on allocation faces

Each arithmetic operation, comparison or copy records its largest operand
width. The bit charge per entry is the schoolbook allowance of
`RationalElimination.unitCost`. The operations below also count reads of
data, tests of flags and constants. Sums start at zero, and all entries
are evaluated even if a test could stop early.
-/

noncomputable section
namespace Minlp.AllocationWork
open RationalElimination BorderedZ Finset

variable {b c d n m H K : ℕ} {I : Type*} {s t : List ℕ}

/-- At most n charged operations, each with operand width at most H. -/
structure Budget (n H : ℕ) (s : List ℕ) : Prop where
  count : s.length ≤ n
  width : ∀ i ∈ s, i ≤ H

namespace Budget

theorem mono (hs : Budget n H s) (nm : n ≤ m) (hk : H ≤ K) : Budget m K s :=
  ⟨hs.count.trans nm,fun i hi => (hs.width i hi).trans hk⟩

theorem append (hs : Budget n H s) (ht : Budget m H t) : Budget (n+m) H (s ++ t) := by
  exact ⟨by rw [List.length_append]; exact Nat.add_le_add hs.count ht.count,
    fun i hi => (List.mem_append.mp hi).elim (hs.width i) (ht.width i)⟩

theorem cons (hs : Budget n H s) {i : ℕ} (hi : i ≤ H) : Budget (n+1) H (i :: s) :=
  ⟨Nat.succ_le_succ hs.count,fun j hj =>
    (List.mem_cons.mp hj).elim (fun e => e.trans_le hi) (hs.width j)⟩

theorem copies [Fintype I] (f : I → List ℕ) (each : ∀ i, Budget n H (f i)) :
    Budget (Fintype.card I * n) H (visits f) := by
  have aux (l : List I) : Budget (l.length * n) H (l.flatMap f) := by
    induction l with
    | nil => exact ⟨by simp,by simp⟩
    | cons i l ih =>
      rw [List.flatMap_cons,List.length_cons,Nat.succ_mul,Nat.add_comm]
      exact (each i).append ih
  simpa only [visits,length_toList,card_univ] using aux univ.toList

theorem bits (hs : Budget n H s) : bitWork s ≤ n * unitCost H := by
  suffices bitWork s ≤ s.length * unitCost H from
    this.trans (Nat.mul_le_mul_right _ hs.count)
  have aux (l : List ℕ) (h : ∀ i ∈ l, i ≤ H) : bitWork l ≤ l.length * unitCost H := by
    induction l with
    | nil => simp [bitWork]
    | cons i l ih =>
      simp only [bitWork,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
      rw [Nat.add_comm (l.length * _)]
      exact Nat.add_le_add (unitCost_mono (h i (by simp)))
        (ih fun j hj => h j (List.mem_cons_of_mem _ hj))
  exact aux _ hs.width

end Budget

/-- A local expression with n nodes and input width b. Repeated
subexpressions can be recomputed and are charged at each use. -/
structure Sized (b n : ℕ) (z : Run ℚ) : Prop where
  small : Small ((b+1)*n) z.result
  paid : Budget n ((b+1)*n) z.trace

def read (x : ℚ) : Run ℚ := ⟨x,[width x]⟩

def binary {α : Type*} (op : ℚ → ℚ → α) (x y : Run ℚ) : Run α :=
  ⟨op x.result y.result, max (width x.result) (width y.result) :: (x.trace ++ y.trace)⟩

def add := binary (· + ·)
def sub := binary (· - ·)
def mul := binary (· * ·)
def div := binary (· / ·)
def eq := binary (fun x y => decide (x = y))
def le := binary (fun x y => decide (x ≤ y))

def both (x y : Run Bool) : Run Bool :=
  ⟨x.result && y.result,0 :: (x.trace ++ y.trace)⟩

def guard (p : Prop) [Decidable p] (x : Run Bool) : Run Bool :=
  if p then x else ⟨true,[0]⟩

def every [Fintype I] (f : I → Run Bool) : Run Bool :=
  ⟨decide (∀ i, (f i).result = true),visits fun i => 0 :: (f i).trace⟩

def sumList (f : I → Run ℚ) : List I → Run ℚ
  | [] => read 0
  | i :: l => add (f i) (sumList f l)

def total [Fintype I] (f : I → Run ℚ) := sumList f univ.toList

@[simp] theorem total_result [Fintype I] (f : I → Run ℚ) :
    (total f).result = ∑ i, (f i).result := by
  have aux (l : List I) : (sumList f l).result = (l.map fun i => (f i).result).sum := by
    induction l with
    | nil => rfl
    | cons i l ih => simp [sumList,add,binary,ih]
  simp only [total,aux,sum_map_toList]

@[simp] theorem every_result [Fintype I] (f : I → Run Bool) :
    (every f).result = true ↔ ∀ i, (f i).result = true := decide_eq_true_iff

@[simp] theorem guard_result (p : Prop) [Decidable p] (x : Run Bool) :
    (guard p x).result = true ↔ (p → x.result = true) := by
  by_cases hp : p <;> simp [guard,hp]

@[simp] theorem both_result (x y : Run Bool) :
    (both x y).result = true ↔ x.result = true ∧ y.result = true := by simp [both]

@[simp] theorem eq_result (x y : Run ℚ) :
    (eq x y).result = true ↔ x.result = y.result := decide_eq_true_iff

@[simp] theorem le_result (x y : Run ℚ) :
    (le x y).result = true ↔ x.result ≤ y.result := decide_eq_true_iff

namespace Sized

variable {x y : Run ℚ}

theorem mono (h : Sized b n x) (le : n ≤ m) : Sized b m x :=
  ⟨h.small.mono (Nat.mul_le_mul_left _ le),h.paid.mono le (Nat.mul_le_mul_left _ le)⟩

theorem input {x : ℚ} (h : Small b x) : Sized b 1 (read x) := by
  exact ⟨h.mono (by omega),⟨le_rfl,by simpa [read] using (width_le h).trans (Nat.le_succ b)⟩⟩

theorem pair {α : Type*} (op : ℚ → ℚ → α) (hx : Sized b n x) (hy : Sized b m y) :
    Budget (n+m+1) ((b+1)*(n+m+1)) (binary op x y).trace := by
  have a := Nat.mul_le_mul_left (b+1) (show n ≤ n+m+1 by omega)
  have c := Nat.mul_le_mul_left (b+1) (show m ≤ n+m+1 by omega)
  exact ((hx.paid.mono le_rfl a).append (hy.paid.mono le_rfl c)).cons
    (max_le ((width_le hx.small).trans a) ((width_le hy.small).trans c))

theorem plus (hx : Sized b n x) (hy : Sized b m y) : Sized b (n+m+1) (add x y) :=
  ⟨(hx.small.add hy.small).mono (by rw [Nat.mul_add,Nat.mul_add,Nat.mul_one]; omega),
    pair _ hx hy⟩

theorem minus (hx : Sized b n x) (hy : Sized b m y) : Sized b (n+m+1) (sub x y) :=
  ⟨(hx.small.sub hy.small).mono (by rw [Nat.mul_add,Nat.mul_add,Nat.mul_one]; omega),
    pair _ hx hy⟩

theorem times (hx : Sized b n x) (hy : Sized b m y) : Sized b (n+m+1) (mul x y) :=
  ⟨(hx.small.mul hy.small).mono (by rw [Nat.mul_add,Nat.mul_add,Nat.mul_one]; omega),
    pair _ hx hy⟩

theorem divide (hx : Sized b n x) (hy : Sized b m y) : Sized b (n+m+1) (div x y) :=
  ⟨(hx.small.div hy.small).mono (by rw [Nat.mul_add,Nat.mul_add,Nat.mul_one]; omega),
    pair _ hx hy⟩

theorem sum [Fintype I] {f : I → Run ℚ} (hd : Fintype.card I ≤ d)
    (h : ∀ i, Sized b n (f i)) : Sized b (d*(n+1)+1) (total f) := by
  have aux (l : List I) : Sized b (l.length * (n+1)+1) (sumList f l) := by
    induction l with
    | nil => simpa [sumList] using input (Small.zero b)
    | cons i l ih =>
      refine ((h i).plus ih).mono ?_
      rw [List.length_cons,Nat.succ_mul]
      omega
  exact (aux univ.toList).mono (by
    rw [length_toList,card_univ]
    exact Nat.add_le_add_right (Nat.mul_le_mul_right _ hd) _)

end Sized

def Checked (b n : ℕ) (z : Run Bool) := Budget n ((b+1)*n) z.trace

namespace Checked

variable {x y : Run Bool}

theorem mono (h : Checked b n x) (le : n ≤ m) : Checked b m x :=
  Budget.mono h le (Nat.mul_le_mul_left _ le)

theorem conj (hx : Checked b n x) (hy : Checked b m y) : Checked b (n+m+1) (both x y) :=
  ((Budget.mono hx le_rfl (Nat.mul_le_mul_left _ (show n ≤ n+m+1 by omega))).append
    (Budget.mono hy le_rfl (Nat.mul_le_mul_left _ (show m ≤ n+m+1 by omega)))).cons
      (Nat.zero_le _)

theorem gated (p : Prop) [Decidable p] (hx : Checked b n x) :
    Checked b (n+1) (guard p x) := by
  unfold guard
  split
  · exact hx.mono (Nat.le_succ _)
  · exact ⟨by simp,by simp⟩

theorem all [Fintype I] {f : I → Run Bool} (hd : Fintype.card I ≤ d)
    (h : ∀ i, Checked b n (f i)) : Checked b ((d+1)*(n+1)) (every f) := by
  have hn : n ≤ (d+1)*(n+1) :=
    (Nat.le_succ _).trans (Nat.le_mul_of_pos_left _ (Nat.succ_pos _))
  exact Budget.mono (Budget.copies (fun i => 0 :: (f i).trace)
    (fun i => Budget.cons (h i) (Nat.zero_le _)))
    (Nat.mul_le_mul_right _ (hd.trans (Nat.le_succ _))) (Nat.mul_le_mul_left _ hn)

end Checked

@[simp] theorem read_val (x : ℚ) : (read x).result = x := rfl
@[simp] theorem add_val (x y : Run ℚ) : (add x y).result = x.result + y.result := rfl
@[simp] theorem sub_val (x y : Run ℚ) : (sub x y).result = x.result - y.result := rfl
@[simp] theorem mul_val (x y : Run ℚ) : (mul x y).result = x.result * y.result := rfl
@[simp] theorem div_val (x y : Run ℚ) : (div x y).result = x.result / y.result := rfl

end Minlp.AllocationWork
