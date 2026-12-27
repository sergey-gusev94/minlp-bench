module

public import Mathlib.LinearAlgebra.Matrix.Permanent
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

@[expose] public section

/-!
# Sparse matching bounds

The two cumulative rows in `report/topics/matching-certificate/method.tex`
are indexed by matrix order and the upper bound on the number of ones.
Their proved range is `K ≤ n + 5`.
-/

namespace Minlp.Matching

def D (n K : ℕ) : ℤ :=
  if K < n then 0 else if K ≤ n + 2 then 1 else if K ≤ n + 4 then 2 else 3

def P (n K : ℕ) : ℤ :=
  if K < n then 0 else if K ≤ n + 1 then 1 else if K ≤ n + 3 then 2 else 4

end Minlp.Matching
