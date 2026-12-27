module

public import Minlp.LeafBasic
public import Minlp.LeafGridDefs
public import Mathlib.Tactic.NormNum

@[expose] public section

/-!
# Elementary products at a minimal separator

The diagonal upper bounds test the two kinds of square slack. Each
center–leaf pair also gives four nonnegative products of box literals.
All these tests are strictly positive at the midpoint of the box.
-/

noncomputable section
namespace Minlp.Leaf

variable {m : ℕ}
open Set Finset

variable {z p : Data m}

/-- A test supported on the center and one leaf. -/
private def probe (i : Fin m) (C B A L K D : ℝ) : Data m :=
  (C, B, A, Pi.single i L, Pi.single i K, Pi.single i D)

private theorem pair_probe (i : Fin m) (C B A L K D : ℝ) (w : Data m) :
    pair (probe i C B A L K D) w =
    C * c w + B * b w + A * a w + (L * l w i + K * k w i + D * d w i) := by
  unfold pair
  rw [sum_eq_single i]
  · simp [probe, c, b, a, l, k, d]
  · intro j _ h
    simp [probe, l, k, d, Pi.single_eq_of_ne h]
  · simp

private theorem exclude (h : Minimal z p) (f : ℝ → X m → ℝ)
    (hf : ∀ t ∈ Icc (0 : ℝ) 1, ∀ y ∈ box, 0 ≤ f t y)
    (mid : f (1/2) (fun _ => 1/2) ≠ 0) (i : Fin m) (C B A L K D : ℝ)
    (ev : ∀ t y, C + B*t + A*t^2 + (L*y i + K*t*y i + D*y i^2) = f t y)
    (hz : 0 ≤ C*c z + B*b z + A*a z + (L*l z i + K*k z i + D*d z i)) :
    ¬ Dom p f := by
  let q := probe i C B A L K D
  have eq : val q = f := by
    funext t y
    rw [← val_atom, pair_probe]
    simpa only [atom, c, b, a, l, k, d, mul_one, mul_assoc] using ev t y
  have hn : q ≠ 0 := by
    intro hzq
    apply mid
    rw [← eq, hzq]
    simp [val, c, b, a, l, k, d]
  have hq : Valid q := by unfold Valid; rwa [eq]
  rw [← eq]
  exact h.test q hq (by rwa [pair_probe]) hn

private theorem lit_nonneg (r : Bool) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) :
    0 ≤ lit r t := by
  cases r
  · exact sub_nonneg.mpr ht.2
  · exact ht.1

/-- The diagonal caps and four mixed rows rule out domination of any
elementary product by a minimal separator. -/
theorem Minimal.tight (h : Minimal z p) (rows : Rows z) : Tight p := by
  refine ⟨h.valid, ?_, ?_, ?_⟩
  · let q : Data m := (0, 1, -1, 0, 0, 0)
    have eq : val q = fun t _ => t*(1-t) := by
      funext t y
      simp [q,val,c,b,a,l,k,d]
      ring
    rw [← eq]
    apply h.test
    · unfold Valid
      rw [eq]
      exact fun _ ht _ _ => mul_nonneg ht.1 (sub_nonneg.mpr ht.2)
    · simpa [q,pair,c,b,a,l,k,d,sub_eq_add_neg] using sub_nonneg.mpr rows.center
    · simp [q]
  · intro i
    refine exclude h _ (fun _ _ _ hy => mul_nonneg (hy.1 i) (sub_nonneg.mpr (hy.2 i)))
      (by norm_num) i 0 0 0 1 0 (-1) (by intros; ring) ?_
    simpa [sub_eq_add_neg] using sub_nonneg.mpr (rows.leaf i)
  · intro i s r
    have hf : ∀ t ∈ Icc (0 : ℝ) 1, ∀ y ∈ box, 0 ≤ lit s t * lit r (y i) :=
      fun _ ht _ hy => mul_nonneg (lit_nonneg s ht) (lit_nonneg r ⟨hy.1 i, hy.2 i⟩)
    have mid : lit s (1/2) * lit r (1/2) ≠ 0 := by cases s <;> cases r <;> norm_num [lit]
    cases s <;> cases r
    · refine exclude h _ hf mid i 1 (-1) 0 (-1) 1 0 (by intros; simp [lit]; ring) ?_
      simpa [rows.one, sub_eq_add_neg, add_assoc] using rows.high i
    · refine exclude h _ hf mid i 0 0 0 1 (-1) 0 (by intros; simp [lit]; ring) ?_
      simpa [sub_eq_add_neg] using sub_nonneg.mpr (rows.upper₂ i)
    · refine exclude h _ hf mid i 0 1 0 0 (-1) 0 (by intros; simp [lit]; ring) ?_
      simpa [sub_eq_add_neg] using sub_nonneg.mpr (rows.upper₁ i)
    · refine exclude h _ hf mid i 0 0 0 0 1 0 (by intros; simp [lit]) ?_
      simpa using rows.low i

end Minlp.Leaf
