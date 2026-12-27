module

public import Minlp.DoubleAnchorLaw

@[expose] public section

/-! # Attaining the mixed bounds by spreading each atom separately -/

namespace Minlp.DoubleAnchor
open AnchorEnvelope
noncomputable section

variable {n : ℕ} {a b m z x l r : ℝ} {q w : Fin n → ℝ} {μ : Law}

/-- Conditional expectation after replacing an atom strictly between
the endpoints by masses on the two endpoints with the same mean. -/
def spread (l r : ℝ) (f : ℝ → ℝ) (x : ℝ) : ℝ :=
  if l < x ∧ x < r then secantValue l r x f else f x

theorem spread_self (a : ℝ) (f : ℝ → ℝ) : spread a a f = f := by
  funext x
  exact ite_eq_right fun h => (lt_irrefl a) (h.1.trans h.2)

theorem spread_expect (hab : a < b) (h : μ.Fits a b m q w) (f : ℝ → ℝ) :
    μ.expect (spread a b f) = secantValue a b m f := by
  have hd := sub_pos.mpr hab
  have he (i : Fin μ.size) : spread a b f (μ.x i) = secantValue a b (μ.x i) f := by
    obtain ⟨_,hl,hu⟩ := h.1 i
    rcases hl.eq_or_lt with hl|hl
    · rw [← hl,spread,ite_eq_right (fun h => (lt_irrefl a) h.1),secantValue]
      field_simp
      ring
    rcases hu.eq_or_lt with hu|hu
    · rw [hu,spread,ite_eq_right (fun h => (lt_irrefl b) h.2),secantValue]
      field_simp
      ring
    exact ite_eq_left ⟨hl,hu⟩
  have eq (i : Fin μ.size) : μ.p i * spread a b f (μ.x i) =
      (μ.p i * (b*f a - a*f b) + μ.p i*μ.x i * (f b - f a))/(b-a) := by
    rw [he,secantValue]
    ring
  unfold Law.expect
  simp_rw [eq,div_eq_mul_inv]
  rw [← Finset.sum_mul,Finset.sum_add_distrib,← Finset.sum_mul,← Finset.sum_mul]
  change (μ.total * _ + μ.mean * _)*_ = _
  rw [h.2.1,h.2.2.1,secantValue]
  ring

private theorem atom (hx : x ∈ Set.Icc a b) {y : Fin n → ℝ} (hy : ∀ j, y j ∈ Set.Icc 0 1) :
    (x,x^2,1/x,y,fun j => x*y j) ∈ convexHull ℝ (graph n a b) :=
  subset_convexHull ℝ _ ⟨hx,rfl,rfl,fun j => ⟨hy j,rfl⟩⟩

/-- The same conditional spread realizes both anchor moments and preserves
the products with every leaf. -/
theorem spread_mem (h : μ.Fits a b m q w) (hl : l ∈ Set.Icc a b) (hr : r ∈ Set.Icc a b) :
    (m,μ.expect (spread l r (fun x => x^2)),μ.expect (spread l r (fun x => 1/x)),q,w) ∈
      convexHull ℝ (graph n a b) := by
  apply lift h
  intro x hx y hy
  unfold spread
  split
  · rename_i hs
    have hd := sub_pos.mpr (hs.1.trans hs.2)
    let u := (r-x)/(r-l)
    let v := (x-l)/(r-l)
    have hu : 0 ≤ u := div_nonneg (sub_nonneg.mpr hs.2.le) hd.le
    have hv : 0 ≤ v := div_nonneg (sub_nonneg.mpr hs.1.le) hd.le
    have hsum : u + v = 1 := by dsimp [u,v]; field_simp; ring
    have hm : u*l + v*r = x := by dsimp [u,v]; field_simp; ring
    have hf (f : ℝ → ℝ) : u*f l + v*f r = secantValue l r x f := by
      unfold u v secantValue
      ring
    have hc := (convex_convexHull ℝ _) (atom hl hy) (atom hr hy) hu hv hsum
    refine Eq.subst (motive := fun p => p ∈ convexHull ℝ (graph n a b)) ?_ hc
    refine Prod.ext hm (Prod.ext (hf (fun x => x^2)) (Prod.ext (hf (fun x => 1/x))
      (Prod.ext (funext fun j => ?_) (funext fun j => ?_))))
    · change u*y j + v*y j = y j
      rw [← add_mul,hsum,one_mul]
    · change u*(l*y j) + v*(r*y j) = x*y j
      rw [← mul_assoc,← mul_assoc,← add_mul,hm]
  · exact atom hx hy

private theorem spread_A (ha : 0 < a) (hz : a ≤ z) (hx : a ≤ x) :
    A a z x = spread a z (fun u => u^2) x - a*z^2*spread a z (fun u => 1/u) x := by
  unfold spread
  split
  · rename_i hs
    have hp := ha.trans_le hz
    have hd := sub_pos.mpr (hs.1.trans hs.2)
    rw [A,ite_eq_left hs.2.le,secantValue,secantValue]
    field_simp
    ring
  · rename_i hn
    have he : A a z x = x^2-a*z^2/x := by
      rcases hx.eq_or_lt with h|h
      · subst x; exact A_eq_left ha hz
      rcases (not_lt.mp (fun h' => hn ⟨h,h'⟩)).eq_or_lt with hz'|hz'
      · subst x; exact A_eq_mid ha hz
      exact ite_eq_right (not_le.mpr hz')
    rw [he]
    ring

private theorem spread_B (hz : 0 < z) (hb : z ≤ b) (hx : x ≤ b) :
    B b z x = -spread z b (fun u => u^2) x + b*z^2*spread z b (fun u => 1/u) x := by
  unfold spread
  split
  · rename_i hs
    have hp := hz.trans_le hb
    have hd := sub_pos.mpr (hs.1.trans hs.2)
    rw [B,ite_eq_right (not_le.mpr hs.1),secantValue,secantValue]
    field_simp
    ring
  · rename_i hn
    have he : B b z x = -x^2+b*z^2/x := by
      rcases hx.eq_or_lt with h|h
      · subst x; exact B_eq_right hz hb
      exact ite_eq_left (not_lt.mp (fun h' => hn ⟨h',h⟩))
    rw [he]
    ring

theorem attain_A (ha : 0 < a) (h : μ.Valid a b) (hz : z ∈ Set.Icc a b) :
    μ.expect (A a z) =
      μ.expect (spread a z (fun x => x^2)) - a*z^2*μ.expect (spread a z (fun x => 1/x)) := by
  unfold Law.expect
  rw [Finset.mul_sum,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [spread_A ha hz.1 (h i).2.1]
  ring

theorem attain_B (ha : 0 < a) (h : μ.Valid a b) (hz : z ∈ Set.Icc a b) :
    μ.expect (B b z) =
      -μ.expect (spread z b (fun x => x^2)) + b*z^2*μ.expect (spread z b (fun x => 1/x)) := by
  unfold Law.expect
  rw [Finset.mul_sum,← Finset.sum_neg_distrib,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [spread_B (ha.trans_le hz.1) hz.2 (h i).2.2]
  ring

end
end Minlp.DoubleAnchor
