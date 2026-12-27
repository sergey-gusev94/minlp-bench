module

public import Minlp.AllocationLiftBase
public import Minlp.AllocationLiftGraph

@[expose] public section

/-!
# Uncapped semidefinite lifts for allocation product hulls

Each result gives a family of simplex blocks together with an exact
projection (`ExactLift.exact_hull`), a count, a bound on matrix order,
and a common coordinate support for each block (`ExactLift.sparse`).
The counts use `choices n k`, the number of subsets of size at most
`k` in an `n`-element set. For positive `n`, `choices_le_pow` bounds it
by `(k+1)*n^k`. The capped theorem is `capped_lift`.
-/

namespace Minlp.AllocationSupport
open Finset Module

variable {V W L : Type*} [Fintype V] [DecidableEq V] [AddCommGroup W] [Module ℝ W]
  (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (E : V → V → Prop) (ℓ : L → V)
  (hmass : ∀ x, A x = b → (∑ i, x i) = 1)

/-- Finite exactness for arbitrary nonnegative caps, with no external
bound on the number of active coordinates. -/
theorem arbitrary_caps_lift (U : V → ℝ) (hU : ∀ i, 0 ≤ U i)
    (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hr : finrank ℝ (LinearMap.range A) ≤ 3) :
    ∃ C : Finset (Finset (V → ℝ)),
      (∀ s ∈ C, s.card ≤ finrank ℝ (LinearMap.range A) + 1) ∧
      convexHull ℝ (atoms E ℓ (fun x => A x = b ∧ Box U x)) = momentSDP C E ℓ := by
  obtain ⟨c⟩ := capped_lift A b E ℓ U color hc hr (Fintype.card V) hU
    (fun x _ _ => (active U x).card_le_univ)
  exact ⟨c.simplices,c.size,c.exact_hull⟩

include hmass

/-- Bipartite rank at most three. The degree of the block count in the
number of vertices plus edges is the actual rank. -/
theorem bipartite_lift (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hr : finrank ℝ (LinearMap.range A) ≤ 3) :
    let d := finrank ℝ (LinearMap.range A)
    Nonempty (ExactLift A b (fun _ => 2) (fun x => A x = b ∧ ∀ i, 0 ≤ x i) E ℓ d
      (choices (Fintype.card V + (edges E).card) d * choices (3^(2*d)) (d+1)) (2*d)) :=
  uncapped_lift_of_list A b E ℓ hmass (slices A E) _ _ _ hr (card_slices A E)
    (fun _ => slice_bounds color hc) (fun _ => (mem_slices color hc).mpr)

/-- Forests of rank at most two require quadratically many blocks of
order at most three. The count includes isolated vertices. -/
theorem forest_lift [Nonempty V] {G : SimpleGraph V} (hg : G.IsAcyclic)
    (hr : finrank ℝ (LinearMap.range A) ≤ 2) :
    Nonempty (ExactLift A b (fun _ => 2) (fun x => A x = b ∧ ∀ i, 0 ≤ x i) G.Adj ℓ 2
      (3 * (2 * Fintype.card V)^2 * choices (3^4) 3) 4) := by
  obtain ⟨color,hc,hg'⟩ := forest_bounds hg
  have hn : 0 < Fintype.card V := Fintype.card_pos
  refine uncapped_lift_of_list A b G.Adj ℓ hmass (slices A G.Adj) 2 4 _ (by decide)
    ?_ ?_ (fun _ => (mem_slices color hc).mpr)
  · refine (card_slices A G.Adj).trans ((choices_le_pow (by omega) _).trans ?_)
    exact Nat.mul_le_mul (Nat.succ_le_succ hr)
      ((Nat.pow_le_pow_right (by omega) hr).trans (Nat.pow_le_pow_left (by omega) 2))
  · intro S hs
    obtain ⟨hsize,hdim⟩ := slice_bounds color hc hs
    exact ⟨hsize.trans (Nat.mul_le_mul_left 2 hr),hdim.trans hr⟩

variable (hloop : ∀ i, ¬ E i i) (hsym : ∀ i j, E i j → E j i)
  (htri : ∀ i j k, E i j → E j k → ¬ E k i)
  (hr : finrank ℝ (LinearMap.range A) ≤ 2)
include hloop hsym htri hr

/-- Triangle-free rank at most two permits blocks of order four.
The at most five coordinates per block give degree five in the vertex count. -/
theorem triangle_free_lift :
    Nonempty (ExactLift A b (fun _ => 2) (fun x => A x = b ∧ ∀ i, 0 ≤ x i) E ℓ 3
      (choices (Fintype.card V) 5 * choices (3^5) 4) 5) := by
  classical
  refine uncapped_lift_of_list A b E ℓ hmass (triSlices A E 5) 3 5 _ le_rfl
    (card_triSlices A E 5) ?_ ?_
  · intro S hs
    obtain ⟨hsize,had⟩ := mem_triSlices.mp hs
    exact ⟨hsize,(triangle_free_bounds had hloop hsym htri hr).2.1⟩
  · intro S had
    exact mem_triSlices.mpr ⟨(triangle_free_bounds had hloop hsym htri hr).1,had⟩

/-- Excluding induced five-cycles reduces the order to three and the
degree in the vertex count to four. -/
theorem no_five_cycle_lift (h5 : ∀ a b c d e, ¬ InducedFiveCycle E a b c d e) :
    Nonempty (ExactLift A b (fun _ => 2) (fun x => A x = b ∧ ∀ i, 0 ≤ x i) E ℓ 2
      (choices (Fintype.card V) 4 * choices (3^4) 3) 4) := by
  classical
  refine uncapped_lift_of_list A b E ℓ hmass (triSlices A E 4) 2 4 _ (by decide)
    (card_triSlices A E 4) ?_ ?_
  · intro S hs
    obtain ⟨hsize,had⟩ := mem_triSlices.mp hs
    exact ⟨hsize,(triangle_free_bounds had hloop hsym htri hr).2.2.1 hsize⟩
  · intro S had
    refine mem_triSlices.mpr ⟨?_,had⟩
    have hc := (triangle_free_bounds had hloop hsym htri hr).1
    by_contra! hn
    obtain ⟨a,b,c,d,e,_,h⟩ := five_cycle had hloop hsym htri hr (by omega)
    exact h5 a b c d e h

end Minlp.AllocationSupport
