module

public import Minlp.LeafSegment
public import Mathlib.Algebra.Order.Interval.Set.Instances
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Center reflection of a star quadratic

Substituting `1 - t` for the center preserves the two square tests
and exchanges the two center literals in the mixed tests. This transfers
the upper extension to negative values of the center as well.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set

variable {p : Data m}

def reflect (p : Data m) : Data m :=
  (c p + b p + a p, -b p - 2 * a p, a p, l p + k p, -k p, d p)

theorem val_reflect (p : Data m) (t : ℝ) (y : X m) :
    val (reflect p) t y = val p (1 - t) y := by
  simp only [val, reflect, c, b, a, l, k, d, Pi.add_apply, Pi.neg_apply]
  congr 1
  · ring
  · apply Finset.sum_congr rfl
    intro i _
    ring

private theorem Dom.pullback {f : ℝ → X m → ℝ} (h : Dom (reflect p) f) :
    Dom p (fun t y => f (1 - t) y) := by
  obtain ⟨ε, he, hf⟩ := h
  refine ⟨ε, he, fun t ht y hy => ?_⟩
  simpa only [val_reflect, sub_sub_cancel] using
    hf (1 - t) (Icc.mem_iff_one_sub_mem.mp ht) y hy

theorem Tight.reflect_center (h : Tight p) : Tight (reflect p) where
  valid t ht y hy := by
    rw [val_reflect]
    exact h.valid _ (Icc.mem_iff_one_sub_mem.mp ht) _ hy
  center hd := h.center (by simpa only [sub_sub_cancel, mul_comm] using hd.pullback)
  leaf i hd := h.leaf i hd.pullback
  cross i s r hd := h.cross i (!s) r (by cases s <;> simpa [lit] using hd.pullback)

/-- The leaves stay in their box while the center ranges over the whole line. -/
theorem Tight.allReal (h : Tight p) : AllReal p := by
  intro t y hy
  rcases lt_or_ge t 0 with ht | ht
  · simpa only [val_reflect, sub_sub_cancel] using
      h.reflect_center.upper (1 - t) (lt_sub_iff_add_lt.mpr (add_lt_of_neg_right 1 ht)) y hy
  rcases le_or_gt t 1 with ht' | ht'
  · exact h.valid t ⟨ht, ht'⟩ y hy
  · exact h.upper t ht' y hy

end Minlp.Leaf
