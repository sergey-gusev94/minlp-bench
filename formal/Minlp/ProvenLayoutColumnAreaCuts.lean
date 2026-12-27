module

public import Minlp.ColumnArea

@[expose] public section

/-!
# Local column area bounds from a node's separation choices

A rounded encoding chooses directed edge inequalities. Shrinking preserves
their directions. A node can therefore use any separation implied by those
inequalities, including a separation inferred through other rectangles.
-/

namespace Minlp.ColumnArea

noncomputable section

variable {ι : Type*}

/-- The two relations specify which directed inequalities the encoding selects.
They may overlap if more than one separation is enforced. -/
structure Orders (ι : Type*) where
  horizontal : ι → ι → Prop
  vertical : ι → ι → Prop
  cover : ∀ i j, j ≠ i → horizontal i j ∨ horizontal j i ∨ vertical i j ∨ vertical j i

def Follows (R : ι → ι → Prop) (x : ι → Side) (r : ℝ) : Prop :=
  ∀ i j, R i j → (x i).hi ≤ (x j).lo + r

theorem Follows.shrink {R : ι → ι → Prop} {x : ι → Side} {r : ℝ}
    (h : Follows R x r) (c : ℝ) :
    Follows R (fun j => (x j).shrink (pad c r)) 0 := by
  intro i j hij
  simp only [Side.shrink, add_zero]
  linarith [h i j hij, show r/2 ≤ pad c r from le_max_right _ _]

/-- A node certifies two sets of separations uniformly over its admissible
choices. The implication uses the exact directed inequalities and containment.
The original point need only satisfy the selected inequalities up to residuals. -/
theorem node_strips {W H cx cy rx ry : ℝ} {x y : ι → Side} {a e U V : ι → ℝ}
    (i : ι) (S T : Finset ι) {domain : Set (Orders ι)} {d : Orders ι} (hd : d ∈ domain)
    (forces : ∀ o ∈ domain, ∀ u v : ι → Side,
      (∀ j, (u j).inside W) → (∀ j, (v j).inside H) →
      Follows o.horizontal u 0 → Follows o.vertical v 0 →
      (∀ j ∈ S, (u i).apart (u j)) ∧ (∀ j ∈ T, (v i).apart (v j)))
    (hx : Follows d.horizontal x rx) (hy : Follows d.vertical y ry)
    (hc : 0 ≤ cx) (hc' : 0 ≤ cy)
    (fx : ∀ j, (x j).Fits W cx rx (U j)) (fy : ∀ j, (y j).Fits H cy ry (V j))
    (ha : ∀ j, 0 ≤ a j) (he : ∀ j, 0 ≤ e j)
    (area : ∀ j, a j - e j ≤ (x j).len * (y j).len) :
    let δ := loss W H cx cy rx ry a e U V
    H * (x i).len + ∑ j ∈ S, a j ≤ W * H + (2 * pad cx rx * H + ∑ j ∈ S, δ j) ∧
    W * (y i).len + ∑ j ∈ T, a j ≤ W * H + (2 * pad cy ry * W + ∑ j ∈ T, δ j) := by
  classical
  let χ := fun j k => if d.horizontal j k ∨ d.horizontal k j then (0 : ℝ) else 1
  have cand : Candidate W H cx cy rx ry x y a e U V χ := by
    refine ⟨hc, hc', fx, fy, ha, he, area, ?_⟩
    intro j k hkj
    by_cases h : d.horizontal j k ∨ d.horizontal k j
    · exact .inl ⟨ite_eq_left h, h.imp (hx j k) (hx k j)⟩
    · refine .inr ⟨ite_eq_right h, ?_⟩
      rcases d.cover j k hkj with a | b | c | e
      · exact (h (.inl a)).elim
      · exact (h (.inr b)).elim
      · exact .inl (hy j k c)
      · exact .inr (hy k j e)
  have p := cand.shrunk
  obtain ⟨hs, ht⟩ := forces d hd _ _ p.x_in p.y_in (hx.shrink cx) (hy.shrink cy)
  refine ⟨p.restored_strip i S hs, ?_⟩
  simpa only [mul_comm H W] using p.swap.restored_strip i T ht

end

end Minlp.ColumnArea
