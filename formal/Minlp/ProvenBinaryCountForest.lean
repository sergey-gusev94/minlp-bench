module

public import Minlp.CountForest
public import Minlp.MergeWork

@[expose] public section

/-!
# One sort per class in the count forest

Store the prefix sums of a class in increasing order of its linear
costs. Every table entry uses a single lookup in this list of sums.
-/

noncomputable section
namespace Minlp.CountForest
open Finset CardinalityCore

namespace Groups

variable {V G K : Type*} [LinearOrder K] (a : Groups G V K)

def earlier (g : G) (i j : V) := decide (a.linear g i ≤ a.linear g j)

def ordered (g : G) := (a.members g).toList.mergeSort (a.earlier g)

def comparisons (g : G) := MergeWork.comparisons (a.earlier g) (a.members g).toList

theorem sort_comparisons [Fintype G] :
    ∑ g, a.comparisons g ≤ ∑ g, a.size g * Nat.clog 2 (a.size g) := by
  refine sum_le_sum fun g _ => ?_
  simpa only [length_toList, size, comparisons] using
    MergeWork.comparisons_le (a.earlier g) (a.members g).toList

variable [Field K]

def prefixSums (g : G) := ((a.ordered g).map (a.linear g)).scanl (· + ·) (0:K)

theorem prefix_count (g : G) : (a.prefixSums g).length = a.size g + 1 := by
  simp [prefixSums, ordered, size]

omit [LinearOrder K] in
private theorem folded (xs : List K) (z : K) : xs.foldl (· + ·) z = z + xs.sum := by
  induction xs generalizing z with
  | nil => simp
  | cons x xs ih => simp only [List.foldl_cons, List.sum_cons, ih, add_assoc]

/-- For every valid count the stored prefix sum gives the same table
entry as the cheapest-subset formula, including ties. -/
theorem table_lookup [DecidableEq V] [IsStrictOrderedRing K] (g : G) (k : ℕ)
    (hk : k ≤ a.size g) :
    a.table g k =
      (a.prefixSums g)[k]'(by rw [a.prefix_count]; omega) +
      a.inside g * ↑(k * (k - 1)) / 2 := by
  have uniq : (a.ordered g).Nodup :=
    (List.mergeSort_perm _ _).symm.nodup (a.members g).nodup_toList
  simp only [table, prefixSums, List.getElem_scanl, folded, zero_add, ← List.map_take]
  exact congrArg (· + a.inside g * ↑(k * (k - 1)) / 2)
    (List.sum_toFinset (a.linear g) (uniq.sublist (List.take_sublist k _)))

end Groups

end Minlp.CountForest
