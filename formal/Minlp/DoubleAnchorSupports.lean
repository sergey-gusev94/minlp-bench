module

public import Minlp.DoubleAnchorBase
public import Minlp.CompactHull
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Topology.Order.Compact

@[expose] public section

/-! # Completeness of the mixed support directions -/

namespace Minlp.DoubleAnchor
open Set

variable {n : ℕ} {a b m v t : ℝ} {q w : Fin n → ℝ}

/-- Each mixed direction has a feasible witness. At the extreme directions
its reciprocal coordinate also attains the corresponding separate bound. -/
def Witnesses (a b c v t : ℝ) (P : ℝ → ℝ → Prop) : Prop :=
  ∀ z ∈ Icc a b, ∃ u s, P u s ∧ u - c*z^2*s ≤ v - c*z^2*t ∧
    (z = a → s ≤ t) ∧ (z = b → t ≤ s)

private theorem normalized {P : ℝ → ℝ → Prop} {c : ℝ} (hab : a < b)
    (h : Witnesses a b c v t P) (r : ℝ) :
    ∃ u s, P u s ∧ u - r*s ≤ v - r*t := by
  rcases le_or_gt r (c*a^2) with hl|hl
  · obtain ⟨u,s,hp,hs,ht,_⟩ := h a (left_mem_Icc.mpr hab.le)
    exact ⟨u,s,hp,by linarith only [hs, mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr (ht rfl))]⟩
  rcases le_or_gt (c*b^2) r with hu|hu
  · obtain ⟨u,s,hp,hs,_,ht⟩ := h b (right_mem_Icc.mpr hab.le)
    exact ⟨u,s,hp,by linarith only [hs, mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr (ht rfl))]⟩
  obtain ⟨z,hz,he⟩ := intermediate_value_Icc (f := fun z => c*z^2) hab.le
    (by fun_prop) (show r ∈ Icc (c*a^2) (c*b^2) from ⟨hl.le,hu.le⟩)
  obtain ⟨u,s,hp,hs,_⟩ := h z hz
  exact ⟨u,s,hp,by rw [← he]; exact hs⟩

private theorem positive {P : ℝ → ℝ → Prop} {c α : ℝ} (hab : a < b)
    (h : Witnesses a b c v t P) (hα : 0 < α) (β : ℝ) :
    ∃ u s, P u s ∧ α*u + β*s ≤ α*v + β*t := by
  obtain ⟨u,s,hp,hs⟩ := normalized hab h (-β/α)
  have he : α*(-β/α) = -β := mul_div_cancel₀ _ hα.ne'
  refine ⟨u,s,hp,?_⟩
  have hle := mul_le_mul_of_nonneg_left hs hα.le
  rw [mul_sub, mul_sub, ← mul_assoc α (-β/α), ← mul_assoc α (-β/α), he] at hle
  linarith only [hle]

private theorem directions {P : ℝ → ℝ → Prop} (hab : a < b)
    (hA : Witnesses a b a v t P)
    (hB : Witnesses a b b (-v) (-t) (fun u s => P (-u) (-s))) (α β : ℝ) :
    ∃ u s, P u s ∧ α*u + β*s ≤ α*v + β*t := by
  rcases lt_trichotomy 0 α with h|h|h
  · exact positive hab hA h β
  · subst α
    simp only [zero_mul, zero_add]
    rcases le_total 0 β with hβ|hβ
    · obtain ⟨u,s,hp,_,ht,_⟩ := hA a (left_mem_Icc.mpr hab.le)
      exact ⟨u,s,hp,mul_le_mul_of_nonneg_left (ht rfl) hβ⟩
    · obtain ⟨u,s,hp,_,_,ht⟩ := hA b (right_mem_Icc.mpr hab.le)
      exact ⟨u,s,hp,mul_le_mul_of_nonpos_left (ht rfl) hβ⟩
  · obtain ⟨u,s,hp,hs⟩ := positive hab hB (neg_pos.mpr h) (-β)
    exact ⟨-u,-s,hp,by linarith only [hs]⟩

theorem compact_hull (ha : 0 < a) :
    IsCompact (convexHull ℝ (graph n a b)) := by
  let g : ℝ × (Fin n → ℝ) → Point n :=
    fun x => (x.1,x.1^2,1/x.1,x.2,fun j => x.1*x.2 j)
  let Y := {y : Fin n → ℝ | ∀ j, y j ∈ Icc 0 1}
  have hY : IsCompact Y := isCompact_pi_infinite fun _ => isCompact_Icc
  have hg : ContinuousOn g (Icc a b ×ˢ Y) := by
    have hn : ∀ x ∈ Icc a b ×ˢ Y, x.1 ≠ 0 := fun x hx => (ha.trans_le hx.1.1).ne'
    unfold g
    fun_prop (disch := exact hn _ ‹_›)
  have he : graph n a b = g '' (Icc a b ×ˢ Y) := by
    ext ⟨x,u,s,y,r⟩
    constructor
    · rintro ⟨hx,hu,hs,hy⟩
      exact ⟨(x,y),⟨hx,fun j => (hy j).1⟩,Prod.ext rfl (Prod.ext hu.symm
        (Prod.ext hs.symm (Prod.ext rfl (funext fun j => (hy j).2.symm))))⟩
    · rintro ⟨⟨x,y⟩,⟨hx,hy⟩,hxy⟩
      rw [← hxy]
      exact ⟨hx,rfl,rfl,fun j => ⟨hy j,rfl⟩⟩
  rw [he]
  exact Minlp.isCompact_convexHull ((isCompact_Icc.prod hY).image_of_continuousOn hg)

/-- Test the full hull using only directions in the two free coordinates.
The other coordinates are held fixed in every witness. -/
theorem mem_of_witnesses (ha : 0 < a) (hab : a < b)
    (hA : Witnesses a b a v t
      (fun u s => (m,u,s,q,w) ∈ convexHull ℝ (graph n a b)))
    (hB : Witnesses a b b (-v) (-t)
      (fun u s => (m,-u,-s,q,w) ∈ convexHull ℝ (graph n a b))) :
    (m,v,t,q,w) ∈ convexHull ℝ (graph n a b) := by
  by_contra hn
  obtain ⟨f,L,hf,hsep⟩ := geometric_hahn_banach_point_closed (convex_convexHull _ _)
    (compact_hull ha).isClosed hn
  let e : Point n := (0,1,0,0,0)
  let d : Point n := (0,0,1,0,0)
  have he (x y : ℝ) : f (m,x,y,q,w) = f (m,0,0,q,w) + f e*x + f d*y := by
    have hu : (m,x,y,q,w) = (m,0,0,q,w) + x • e + y • d := by ext <;> simp [e,d]
    rw [hu,map_add,map_add,map_smul,map_smul]
    simp only [smul_eq_mul, mul_comm x, mul_comm y]
  obtain ⟨u,s,hp,hs⟩ := directions hab hA hB (f e) (f d)
  have hlt := hf.trans (hsep _ hp)
  rw [he v t,he u s] at hlt
  linarith only [hs,hlt]

end Minlp.DoubleAnchor
