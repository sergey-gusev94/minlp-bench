module

public import Minlp.LeafDefs

@[expose] public section

/-!
# Minimal separating quadratics

A minimal separator cannot dominate a positive multiple of a nonzero
valid inequality that the candidate already satisfies.
-/

namespace Minlp.Leaf

variable {m : ℕ}

structure Minimal (z p : Data m) : Prop where
  valid : Valid p
  neg : pair p z < 0
  test : ∀ q : Data m, Valid q → 0 ≤ pair q z → q ≠ 0 → ¬ Dom p (val q)

end Minlp.Leaf
