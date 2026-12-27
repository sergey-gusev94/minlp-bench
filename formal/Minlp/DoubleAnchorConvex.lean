module

public import Mathlib.Analysis.Convex.Function
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Rat.Cast.Lemmas
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# The two mixed convex envelopes

For the square and reciprocal anchors in `report/theory/common-factor-anchor-hulls`,
each envelope replaces one part of the mixed objective by a chord. We prove
convexity algebraically using supporting lines at every point.
-/

namespace Minlp.DoubleAnchor
noncomputable section

def A (a z x : ℝ) : ℝ :=
  if x ≤ z then (2*z+a)*x-z^2-2*a*z else x^2-a*z^2/x

def B (b z x : ℝ) : ℝ :=
  if x ≤ z then -x^2+b*z^2/x else (-2*z-b)*x+z^2+2*b*z

variable {a b z x y : ℝ}

private theorem gap (a z : ℝ) (hx : 0 < x) :
    x^2-a*z^2/x - ((2*z+a)*x-z^2-2*a*z) = (x-z)^2 * (x-a) / x := by
  field_simp
  ring

private theorem gap' (b z : ℝ) (hx : 0 < x) :
    -x^2+b*z^2/x - ((-2*z-b)*x+z^2+2*b*z) = (x-z)^2 * (b-x) / x := by
  field_simp
  ring

theorem A_eq_left (ha : 0 < a) (hz : a ≤ z) : A a z a = a^2-a*z^2/a := by
  rw [A, ite_eq_left hz]
  apply Eq.symm
  rw [← sub_eq_zero, gap a z ha]
  simp

theorem A_eq_mid (ha : 0 < a) (hz : a ≤ z) : A a z z = z^2-a*z^2/z := by
  rw [A, ite_eq_left le_rfl]
  apply Eq.symm
  rw [← sub_eq_zero, gap a z (ha.trans_le hz)]
  simp

theorem B_eq_right (hz : 0 < z) (hb : z ≤ b) : B b z b = -b^2+b*z^2/b := by
  rw [B]
  split
  · rfl
  · apply Eq.symm
    rw [← sub_eq_zero, gap' b z (hz.trans_le hb)]
    simp

theorem B_eq_mid (hz : 0 < z) (_hb : z ≤ b) : B b z z = (-2*z-b)*z+z^2+2*b*z := by
  rw [B, ite_eq_left le_rfl, ← sub_eq_zero, gap' b z hz]
  simp

theorem A_le (ha : 0 < a) (_hab : a < b) (_hz : z ∈ Set.Icc a b)
    (hx : x ∈ Set.Icc a b) : A a z x ≤ x^2-a*z^2/x := by
  rw [A]
  split
  · rw [← sub_nonneg, gap a z (ha.trans_le hx.1)]
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hx.1)) (ha.le.trans hx.1)
  · exact le_rfl

theorem B_le (ha : 0 < a) (_hab : a < b) (_hz : z ∈ Set.Icc a b)
    (hx : x ∈ Set.Icc a b) : B b z x ≤ -x^2+b*z^2/x := by
  rw [B]
  split
  · exact le_rfl
  · rw [← sub_nonneg, gap' b z (ha.trans_le hx.1)]
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hx.2)) (ha.le.trans hx.1)

private theorem under_chord {f : ℝ → ℝ} {l r m c : ℝ}
    (hf : ConvexOn ℝ (Set.Icc a b) f) (hl : l ∈ Set.Icc a b) (hr : r ∈ Set.Icc a b)
    (hx : x ∈ Set.Icc l r) (fl : f l ≤ m*l+c) (fr : f r ≤ m*r+c) : f x ≤ m*x+c := by
  obtain ⟨u, v, hu, hv, huv, h⟩ := Icc_subset_segment hx
  rw [← h]
  refine (hf.2 hl hr hu hv huv).trans ?_
  simp only [smul_eq_mul]
  linarith only [mul_le_mul_of_nonneg_left fl hu, mul_le_mul_of_nonneg_left fr hv,
    congrArg (fun t => t*c) huv]

/-- Any convex lower bound for the mixed objective lies below A. -/
theorem A_maximal (ha : 0 < a) (hz : z ∈ Set.Icc a b)
    {f : ℝ → ℝ} (hf : ConvexOn ℝ (Set.Icc a b) f)
    (hle : ∀ y ∈ Set.Icc a b, f y ≤ y^2-a*z^2/y) :
    ∀ x ∈ Set.Icc a b, f x ≤ A a z x := by
  intro x hx
  rw [A]
  split
  · next h =>
    have hl : a ∈ Set.Icc a b := ⟨le_rfl, hz.1.trans hz.2⟩
    have h₁ := (hle a hl).trans_eq (A_eq_left ha hz.1).symm
    have h₂ := (hle z hz).trans_eq (A_eq_mid ha hz.1).symm
    rw [A, ite_eq_left hz.1] at h₁
    rw [A, ite_eq_left le_rfl] at h₂
    linarith only [under_chord (m := 2*z+a) (c := -z^2-2*a*z) hf hl hz
      (x := x) ⟨hx.1, h⟩ (by linarith) (by linarith)]
  · exact hle x hx

/-- Any convex lower bound for the other mixed objective lies below B. -/
theorem B_maximal (ha : 0 < a) (hz : z ∈ Set.Icc a b)
    {f : ℝ → ℝ} (hf : ConvexOn ℝ (Set.Icc a b) f)
    (hle : ∀ y ∈ Set.Icc a b, f y ≤ -y^2+b*z^2/y) :
    ∀ x ∈ Set.Icc a b, f x ≤ B b z x := by
  intro x hx
  rw [B]
  split
  · exact hle x hx
  · next h =>
    have hr : b ∈ Set.Icc a b := ⟨hz.1.trans hz.2, le_rfl⟩
    have h₁ := hle z hz
    rw [show -z^2+b*z^2/z = B b z z by simp [B], B_eq_mid (ha.trans_le hz.1) hz.2] at h₁
    have h₂ := (hle b hr).trans_eq (B_eq_right (ha.trans_le hz.1) hz.2).symm
    rw [B, ite_eq_right (not_le.mpr ((not_le.mp h).trans_le hx.2))] at h₂
    rw [add_assoc]
    exact under_chord hf hz hr ⟨(not_le.mp h).le, hx.2⟩
      (by rw [← add_assoc]; exact h₁) (by rw [← add_assoc]; exact h₂)

private theorem affine (m c : ℝ) :
    ConvexOn ℝ (Set.Icc a b) (fun y => m*y+c) := by
  refine ⟨convex_Icc a b, ?_⟩
  intro x _ y _ s t _ _ h
  simp only [smul_eq_mul]
  linarith only [congrArg (fun u => u*c) h]

private def Supports (f : ℝ → ℝ) (a b x m c : ℝ) :=
  f x = m*x+c ∧ ∀ y ∈ Set.Icc a b, m*y+c ≤ f y

private theorem convex_of_support {f : ℝ → ℝ}
    (h : ∀ x ∈ Set.Icc a b, ∃ m c : ℝ, Supports f a b x m c) :
    ConvexOn ℝ (Set.Icc a b) f := by
  refine ⟨convex_Icc a b, ?_⟩
  intro x hx y hy s t hs ht hst
  obtain ⟨m, c, eq, le⟩ := h _ (convex_Icc a b hx hy hs ht hst)
  rw [eq]
  exact ((affine m c).2 hx hy hs ht hst).trans
    (add_le_add (mul_le_mul_of_nonneg_left (le x hx) hs) (mul_le_mul_of_nonneg_left (le y hy) ht))

/-- Above the join, the tangent to the nonlinear piece minorizes the mixed
objective even at points below the join. There it also lies below the chord. -/
private theorem A_support (ha : 0 < a) (hz : z ∈ Set.Icc a b) (hx : x ∈ Set.Icc a b) :
    if x ≤ z then Supports (A a z) a b x (2*z+a) (-z^2-2*a*z)
    else Supports (A a z) a b x (2*x+a*z^2/x^2) (x^2-a*z^2/x-(2*x+a*z^2/x^2)*x) := by
  split <;> rename_i h
  · refine ⟨by rw [A, ite_eq_left h]; ring, ?_⟩
    apply A_maximal ha hz (affine _ _)
    intro y hy
    have hy' := ha.trans_le hy.1
    have hn := div_nonneg (mul_nonneg (sq_nonneg (y-z)) (sub_nonneg.mpr hy.1)) hy'.le
    linarith only [hn, gap a z hy']
  · let m := 2*x+a*z^2/x^2
    refine ⟨by rw [A, ite_eq_right h]; ring, ?_⟩
    apply A_maximal ha hz (affine _ _)
    intro y hy
    have hx' := ha.trans_le hx.1
    have hy' := ha.trans_le hy.1
    have hs : z^2 ≤ x^2 :=
      pow_le_pow_left₀ (ha.le.trans hz.1) (not_le.mp h).le 2
    have hp : a*z^2 ≤ y*x^2 := mul_le_mul hy.1 hs (sq_nonneg z) hy'.le
    rw [← sub_nonneg, show y^2-a*z^2/y - (m*y + (x^2-a*z^2/x-m*x)) =
        (y-x)^2 * (y*x^2-a*z^2) / (y*x^2) by dsimp [m]; field_simp; ring]
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hp))
      (mul_nonneg hy'.le (sq_nonneg _))

private theorem B_support (ha : 0 < a) (hz : z ∈ Set.Icc a b) (hx : x ∈ Set.Icc a b) :
    if x ≤ z then Supports (B b z) a b x (-2*x-b*z^2/x^2) (-x^2+b*z^2/x-(-2*x-b*z^2/x^2)*x)
    else Supports (B b z) a b x (-2*z-b) (z^2+2*b*z) := by
  split <;> rename_i h
  · let m := -2*x-b*z^2/x^2
    refine ⟨by rw [B, ite_eq_left h]; ring, ?_⟩
    apply B_maximal ha hz (affine _ _)
    intro y hy
    have hx' := ha.trans_le hx.1
    have hy' := ha.trans_le hy.1
    have hs : x^2 ≤ z^2 := pow_le_pow_left₀ hx'.le h 2
    have hp : y*x^2 ≤ b*z^2 := mul_le_mul hy.2 hs (sq_nonneg x) (hy'.le.trans hy.2)
    rw [← sub_nonneg, show -y^2+b*z^2/y - (m*y + (-x^2+b*z^2/x-m*x)) =
        (y-x)^2 * (b*z^2-y*x^2) / (y*x^2) by dsimp [m]; field_simp; ring]
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hp))
      (mul_nonneg hy'.le (sq_nonneg _))
  · refine ⟨by rw [B, ite_eq_right h]; ring, ?_⟩
    apply B_maximal ha hz (affine _ _)
    intro y hy
    have hy' := ha.trans_le hy.1
    have hn := div_nonneg (mul_nonneg (sq_nonneg (y-z)) (sub_nonneg.mpr hy.2)) hy'.le
    linarith only [hn, gap' b z hy']
theorem A_convex (ha : 0 < a) (_hab : a < b) (hz : z ∈ Set.Icc a b) :
    ConvexOn ℝ (Set.Icc a b) (A a z) := by
  apply convex_of_support
  intro x hx
  have h := A_support ha hz hx
  split at h <;> exact ⟨_, _, h⟩

theorem B_convex (ha : 0 < a) (_hab : a < b) (hz : z ∈ Set.Icc a b) :
    ConvexOn ℝ (Set.Icc a b) (B b z) := by
  apply convex_of_support
  intro x hx
  have h := B_support ha hz hx
  split at h <;> exact ⟨_, _, h⟩

private theorem rat_support {f : ℝ → ℝ} (m c : ℚ) (h : Supports f a b x m c) :
    ∃ c d : ℚ, f x = (c : ℝ) + d*x ∧ ∀ y ∈ Set.Icc a b, (c : ℝ) + d*y ≤ f y := by
  refine ⟨c, m, h.1.trans (add_comm _ _), fun y hy => ?_⟩
  exact (add_comm _ _).trans_le (h.2 y hy)

theorem A_rat_support {a b z p : ℚ} (ha : 0 < a) (hz : (z : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ))
    (hp : (p : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ)) :
    ∃ c d : ℚ, A a z p = (c : ℝ) + d*(p : ℝ) ∧
      ∀ x ∈ Set.Icc (a : ℝ) (b : ℝ), (c : ℝ) + d*x ≤ A a z x := by
  have h := A_support (by exact_mod_cast ha) hz hp
  split at h
  · apply rat_support (2*z+a) (-z^2-2*a*z)
    push_cast
    exact h
  · apply rat_support (2*p+a*z^2/p^2) (p^2-a*z^2/p-(2*p+a*z^2/p^2)*p)
    push_cast
    exact h

theorem B_rat_support {a b z p : ℚ} (ha : 0 < a) (hz : (z : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ))
    (hp : (p : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ)) :
    ∃ c d : ℚ, B b z p = (c : ℝ) + d*(p : ℝ) ∧
      ∀ x ∈ Set.Icc (a : ℝ) (b : ℝ), (c : ℝ) + d*x ≤ B b z x := by
  have h := B_support (by exact_mod_cast ha) hz hp
  split at h
  · apply rat_support (-2*p-b*z^2/p^2) (-p^2+b*z^2/p-(-2*p-b*z^2/p^2)*p)
    push_cast
    exact h
  · apply rat_support (-2*z-b) (z^2+2*b*z)
    push_cast
    exact h

end
end Minlp.DoubleAnchor
