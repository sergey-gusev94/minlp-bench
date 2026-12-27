module

public import Minlp.DoubleAnchorSpread
public import Minlp.DoubleAnchorSupports

@[expose] public section

/-!
# Exact hull of the square, reciprocal and a star of products

The two-anchor theorem of `report/theory/common-factor-anchor-hulls`.
The atomwise spreads leave each leaf fraction unchanged. They realize
every mixed support, including the limiting directions at both endpoints.
The reciprocal interval and these mixed supports already suffice.
-/

namespace Minlp.DoubleAnchor
open AnchorEnvelope

variable {n : ℕ} {a b m v t : ℝ} {q w : Fin n → ℝ} {μ : Law}

/-- Sufficiency uses only the reciprocal interval and mixed tests.
Each witness uses a spread of the same law that fits the leaf data. -/
theorem sufficient (ha : 0 < a) (hab : a < b) (hμ : μ.Fits a b m q w)
    (ht : μ.expect (fun x => 1/x) ≤ t ∧ t ≤ secantValue a b m (fun x => 1/x))
    (h : Tests a b v t μ) : (m,v,t,q,w) ∈ convexHull ℝ (graph n a b) := by
  apply mem_of_witnesses ha hab
  · intro z hz
    refine ⟨_,_,spread_mem hμ (Set.left_mem_Icc.mpr hab.le) hz,?_,?_,?_⟩
    · rw [← attain_A ha hμ.1 hz]
      exact (h z hz).1
    · rintro rfl
      rw [spread_self]
      exact ht.1
    · rintro rfl
      rw [spread_expect hab hμ]
      exact ht.2
  · intro z hz
    refine ⟨-μ.expect (spread z b (fun x => x^2)),-μ.expect (spread z b (fun x => 1/x)),
      ?_,?_,?_,?_⟩
    · simp only [neg_neg]
      exact spread_mem hμ hz (Set.right_mem_Icc.mpr hab.le)
    · rw [mul_neg,mul_neg,sub_neg_eq_add,sub_neg_eq_add,← attain_B ha hμ.1 hz]
      exact (h z hz).2
    · rintro rfl
      rw [spread_expect hab hμ,neg_le_neg_iff]
      exact ht.2
    · rintro rfl
      rw [spread_self,neg_le_neg_iff]
      exact ht.1

/-- Exact membership with a fixed law realizing the call envelope. -/
theorem hull_iff (ha : 0 < a) (hab : a < b)
    (hμ : μ.Fits a b m q w) (he : μ.Envelope m q w) :
    (m,v,t,q,w) ∈ convexHull ℝ (graph n a b) ↔
      (μ.expect (fun x => x^2) ≤ v ∧ v ≤ secantValue a b m (fun x => x^2)) ∧
      (μ.expect (fun x => 1/x) ≤ t ∧ t ≤ secantValue a b m (fun x => 1/x)) ∧ Tests a b v t μ :=
  ⟨necessary ha hab hμ he,fun h => sufficient ha hab hμ h.2.1 h.2.2⟩

/-- The McCormick bounds ensure that the universal test is nonvacuous.
A law on at most `n+1` atoms suffices for all candidate pairs at once. -/
theorem joint_hull (ha : 0 < a) (hab : a < b) :
    (m,v,t,q,w) ∈ convexHull ℝ (graph n a b) ↔
      Bounds a b m q w ∧
      ∀ μ : Law, μ.size ≤ n+1 → μ.Fits a b m q w → μ.Envelope m q w →
        (μ.expect (fun x => x^2) ≤ v ∧ v ≤ secantValue a b m (fun x => x^2)) ∧
        (μ.expect (fun x => 1/x) ≤ t ∧ t ≤ secantValue a b m (fun x => 1/x)) ∧ Tests a b v t μ := by
  constructor
  · intro h
    obtain ⟨ρ,hρ,_⟩ := hull_law h
    exact ⟨hρ.bounds,fun _ _ hμ he => necessary ha hab hμ he h⟩
  · rintro ⟨hb,h⟩
    obtain ⟨ρ,hs,hρ,he⟩ := small_law hb
    exact (hull_iff ha hab hρ he).mpr (h ρ hs hρ he)

end Minlp.DoubleAnchor
