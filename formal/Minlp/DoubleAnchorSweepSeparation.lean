module

public import Minlp.DoubleAnchorSweepCut
public import Minlp.DoubleAnchor
public import Minlp.DoubleAnchorAffine
public import Minlp.AnchorMass

@[expose] public section

/-! # Strict rational separation for the square and reciprocal hull -/

namespace Minlp.DoubleAnchor
open AnchorEnvelope Sweep
noncomputable section

variable {n : ℕ} {a b m v t : ℚ} {q w : Fin n → ℚ}

private theorem passes_lower {z : DoubleAnchor.Point n} {μ : Law} (hab : a ≤ b)
    (h : ¬ Separated (convexHull ℝ (DoubleAnchor.graph n a b)) z)
    (hm : μ.Fits a b z.1 z.2.2.2.1 z.2.2.2.2)
    (he : μ.Envelope z.1 z.2.2.2.1 z.2.2.2.2)
    {S : Finset ℚ} {p : ℚ → ℚ} (hs : ∀ x ∈ S, x ∈ Set.Icc a b)
    (hr : ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ S, (p x : ℝ)*f x)
    {φ : ℝ → ℝ} (hφ : Tangents a b φ) (c d : ℚ)
    (hle : ∀ x ∈ Set.Icc (a : ℝ) (b : ℝ), φ x ≤ (c : ℝ)*x^2 + (d : ℝ)*(1/x)) :
    μ.expect φ ≤ (c : ℝ)*z.2.1 + (d : ℝ)*z.2.2.1 := by
  obtain ⟨f,hf,eq,hf'⟩ := tangent_lower (z := (z.1,z.2.1,z.2.2.2)) hab hm he hs hr hφ
  rw [← eq]
  apply passes h (.square hf)
    (.add (.scale c (.square .anchor)) (.scale d (.reciprocal .anchor)))
  rintro ⟨m',v',t',q',w'⟩ hy
  obtain ⟨ν,hν,rfl,rfl⟩ := hull_law hy
  exact (hf' (m',ν.expect (fun x => x^2),q',w') ν hν).trans
    (expect_le (f := fun x => x^2) (g := fun x => 1/x) hν.1 hle)

/-- Exact rational affine separation. The coefficients are expressions
in the original coordinates, and validity holds on the entire real hull. -/
theorem rational_separation (ha : 0 < a) (hab : a < b) :
    ((m : ℝ),(v : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∉
        convexHull ℝ (DoubleAnchor.graph n a b) ↔
      Separated (convexHull ℝ (DoubleAnchor.graph n a b))
        ((m : ℝ),(v : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) := by
  refine ⟨fun hout => ?_,?_⟩
  · by_contra h
    have ha' : (0 : ℝ) < a := Rat.cast_pos.mpr ha
    have hab' : (a : ℝ) < b := Rat.cast_lt.mpr hab
    obtain ⟨hb,hv,ht⟩ := passes_linear ha hab h
    obtain ⟨μ,_,hm,he⟩ := small_law hb
    obtain ⟨S,_,hs,p,hr⟩ := he.rational_mass (a := a) (b := b) (m := m) (q := q) (w := w) hm
    apply hout
    apply (hull_iff ha' hab' hm he).mpr
    refine ⟨⟨?_,hv⟩,⟨?_,ht⟩,?_⟩
    · simpa using passes_lower hab.le h hm he hs hr (square_tangents a b) 1 0
        (by intro x _; simp)
    · simpa using passes_lower hab.le h hm he hs hr (reciprocal_tangents ha b) 0 1
        (by intro x _; simp)
    · apply (scan_iff S p a b v t ha hab.le hs hr).mp
      by_contra hfail
      obtain ⟨z,hz,hz'⟩ := rejected S p a b v t ha hab.le hs hr hfail
      rcases hz' with h₁ | h₂
      · have hA : Tangents a b (A a z) := fun _ hp => A_rat_support ha hz hp
        apply h₁.not_ge
        have H := passes_lower hab.le h hm he hs hr hA 1 (-(a*z^2)) (by
          intro x hx
          exact (A_le ha' hab' hz hx).trans_eq (by push_cast; ring))
        simpa [sub_eq_add_neg] using H
      · have hB : Tangents a b (B b z) := fun _ hp => B_rat_support ha hz hp
        apply h₂.not_ge
        have H := passes_lower hab.le h hm he hs hr hB (-1) (b*z^2) (by
          intro x hx
          exact (B_le ha' hab' hz hx).trans_eq (by push_cast; ring))
        simpa using H
  · rintro ⟨f,_,hf,hpos⟩ hy
    exact hpos.not_ge (hf _ hy)

end
end Minlp.DoubleAnchor
