module

public import Minlp.EnergyCycleSearch

@[expose] public section

/-!
# Work of comparison sorting

Follow the contiguous splits and merge choices in the mathematical definition
of List.mergeSort. A comparator call costs c, and a list operation costs b.
Choosing b = 0 counts only comparisons. This model does not charge for the
proof terms or describe a particular compiled implementation.
-/

namespace Minlp.MergeWork

variable {α : Type*} (le : α → α → Bool)

/-- A merge returns the unconsumed tail at a base case. A comparison
reads two heads and emits one entry. -/
def merge (c b : ℕ) : List α → List α → ℕ
  | [], _ | _, [] => b
  | x::xs, y::ys => c + 3*b +
      if le x y then merge c b xs (y::ys) else merge c b (x::xs) ys

private theorem merge_le (c b : ℕ) (xs ys : List α) :
    merge le c b xs ys ≤ (c+3*b)*(xs.length+ys.length) + b := by
  induction xs, ys using merge.induct with
  | case1 | case2 => simp [merge]
  | case3 x xs y ys hl hr =>
    rw [merge, List.length_cons, List.length_cons]
    rw [List.length_cons] at hl hr
    split <;> linarith

/-- Each nontrivial sort pays for the length and split traversals, two
recursive calls and the merge. A split of n records uses at most 4n+4
list and index operations, including its call overhead. -/
def count (c b : ℕ) : List α → ℕ
  | [] | [_] => b
  | x::y::xs =>
    let r := List.MergeSort.Internal.splitInTwo ⟨x::y::xs, rfl⟩
    have _hl := r.1.2
    have _hr := r.2.2
    (4*(x::y::xs).length+4)*b + count c b r.1 + count c b r.2 +
      merge le c b (r.1.val.mergeSort le) (r.2.val.mergeSort le)
termination_by xs => xs.length

theorem budget (c b : ℕ) (xs : List α) :
    count le c b xs ≤ (c+12*b)*EnergyCycle.mergeBudget xs.length + b*(2*xs.length+1) := by
  induction xs using count.induct with
  | case1 => simp [count,EnergyCycle.mergeBudget]
  | case2 => simp [count,EnergyCycle.mergeBudget]; omega
  | case3 x y xs r _ _ hl hr =>
    have left : r.1.val.length = (xs.length+3)/2 := r.1.2
    have right : r.2.val.length = (xs.length+2)/2 := r.2.2
    have len : (xs.length+3)/2 + (xs.length+2)/2 = xs.length + 2 := by omega
    have hm := merge_le le c b (r.1.val.mergeSort le) (r.2.val.mergeSort le)
    rw [(List.mergeSort_perm _ _).length_eq, (List.mergeSort_perm _ _).length_eq,
      left, right, len] at hm
    rw [left] at hl
    rw [right] at hr
    rw [List.length_cons, List.length_cons, EnergyCycle.mergeBudget, count]
    change (4*(xs.length+2)+4)*b + count le c b r.1 + count le c b r.2 +
      merge le c b (r.1.val.mergeSort le) (r.2.val.mergeSort le) ≤ _
    linarith only [hl,hr,hm,congrArg (b * ·) len, Nat.zero_le (b*xs.length), Nat.zero_le b]

def comparisons (xs : List α) := count le 1 0 xs

def time (xs : List α) (c : ℕ) := count le c 1 xs

theorem comparisons_le (xs : List α) :
    comparisons le xs ≤ xs.length * Nat.clog 2 xs.length := by
  have h := EnergyCycle.mergeBudget_le (Nat.le_pow_clog (by decide : 1 < 2) xs.length)
  exact le_trans (by simpa [comparisons] using budget le 1 0 xs) h

theorem time_le (xs : List α) (c : ℕ) :
    time le xs c ≤ (c+12) * (xs.length * Nat.clog 2 xs.length) + 2 * xs.length + 1 := by
  have h := EnergyCycle.mergeBudget_le (Nat.le_pow_clog (by decide : 1 < 2) xs.length)
  simpa [time, ← add_assoc] using (budget le c 1 xs).trans
    (Nat.add_le_add_right (Nat.mul_le_mul_left _ h) _)

end Minlp.MergeWork
