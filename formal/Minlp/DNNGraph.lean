module

public import Mathlib.LinearAlgebra.Matrix.Defs
public import Mathlib.Data.Fintype.Card
public import Mathlib.Basic.Real.Basic

@[expose] public section

/-!
# Positive support in orders at most four

For the small moment matrices of `resource-rank-product-hulls`, either a
positive column has clique support or the off-diagonal support admits
two colors. Zero rows and diagonal entries are allowed.
-/

namespace Minlp.DNN
open Finset
open scoped Classical

variable {I : Type*} [Fintype I] {A : Matrix I I ℝ}

private theorem outside (hc : Fintype.card I ≤ 4) {T : Finset I} (ht : T.card = 3)
    {x y : I} (hx : x ∉ T) (hy : y ∉ T) : x = y := by
  by_contra h
  have h₅ := (card_le_univ (insert x (insert y T))).trans hc
  rw [card_insert_of_notMem (by simp [hx, h]), card_insert_of_notMem hy, ht] at h₅
  exact (by decide : ¬ 3 + 1 + 1 ≤ 4) h₅

/-- The only possible fourth vertex is simplicial when active.
Otherwise every vertex of the triangle is simplicial. -/
private theorem triangle (hs : ∀ i j, A i j = A j i)
    (hd : ∀ i j, 0 < A i j → 0 < A i i) (hc : Fintype.card I ≤ 4)
    {i j k : I} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k)
    (hji : 0 < A j i) (hki : 0 < A k i) (hjk' : 0 < A j k) :
    ∃ v, 0 < A v v ∧ ∀ a b, 0 < A a v → 0 < A b v → 0 < A a b := by
  let T : Finset I := {i,j,k}
  have ht : T.card = 3 := by simp [T, hij, hik, hjk]
  have hij' : 0 < A i j := (hs j i) ▸ hji
  have hik' : 0 < A i k := (hs k i) ▸ hki
  have hkj : 0 < A k j := (hs j k) ▸ hjk'
  have hii := hd _ _ hij'
  have hjj := hd _ _ hji
  have hkk := hd _ _ hki
  have clique (a b : I) (ha : a ∈ T) (hb : b ∈ T) : 0 < A a b := by
    simp only [T, mem_insert, mem_singleton] at ha hb
    rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;> assumption
  by_cases fourth : ∃ v ∉ T, 0 < A v v
  · obtain ⟨v, hv, h⟩ := fourth
    refine ⟨v, h, fun a b ha hb => ?_⟩
    by_cases ma : a ∈ T
    · by_cases mb : b ∈ T
      · exact clique a b ma mb
      · rwa [outside hc ht mb hv]
    · rw [outside hc ht ma hv, hs v b]
      exact hb
  · exact ⟨i, hii, fun a b ha hb => clique a b
      (by_contra fun h => fourth ⟨a, h, hd a i ha⟩)
      (by_contra fun h => fourth ⟨b, h, hd b i hb⟩)⟩

/-- In the absence of a simplicial active vertex, choose two nonadjacent
neighbors of an active vertex. All its neighbors form one independent set.
At most one vertex besides the chosen vertex is left for the other color. -/
theorem graph_dichotomy (hs : ∀ i j, A i j = A j i)
    (hd : ∀ i j, 0 < A i j → 0 < A i i) (hc : Fintype.card I ≤ 4) :
    (∃ i, 0 < A i i ∧ ∀ j k, 0 < A j i → 0 < A k i → 0 < A j k) ∨
    (∃ c : I → Bool, ∀ i j, i ≠ j → 0 < A i j → c i ≠ c j) := by
  apply or_iff_not_imp_left.mpr
  intro h
  by_cases active : ∃ i, 0 < A i i
  swap
  · exact ⟨fun _ => false, fun i j _ hij => (active ⟨i, hd i j hij⟩).elim⟩
  obtain ⟨i, hi⟩ := active
  have miss : ¬ ∀ j k, 0 < A j i → 0 < A k i → 0 < A j k := fun he => h ⟨i,hi,he⟩
  obtain ⟨j,hj⟩ := not_forall.mp miss
  obtain ⟨k,hk⟩ := not_forall.mp hj
  obtain ⟨hji,hki,hjk⟩ := (not_imp.mp hk).imp_right not_imp.mp
  have hij : i ≠ j := by rintro rfl; exact hjk ((hs k i) ▸ hki)
  have hik : i ≠ k := by rintro rfl; exact hjk hji
  have hne : j ≠ k := by rintro rfl; exact hjk (hd j i hji)
  let C (x : I) := x ≠ i ∧ 0 < A x i
  let T : Finset I := {i,j,k}
  have ht : T.card = 3 := by simp [T, hij, hik, hne]
  have off {x y : I} (hxy : x ≠ y) (he : 0 < A x y) (hx : ¬ C x) (hy : ¬ C y) : x ∉ T := by
    simp only [T, mem_insert, mem_singleton]
    rintro (rfl | rfl | rfl)
    · exact hy ⟨hxy.symm, (hs x y) ▸ he⟩
    · exact hx ⟨hij.symm, hji⟩
    · exact hx ⟨hik.symm, hki⟩
  refine ⟨fun x => if C x then true else false, fun x y hxy he heq => ?_⟩
  by_cases hx : C x <;> by_cases hy : C y <;> simp [hx, hy] at heq
  · exact h (triangle hs hd hc hx.1.symm hy.1.symm hxy hx.2 hy.2 he)
  · exact hxy (outside hc ht (off hxy he hx hy) (off hxy.symm ((hs x y) ▸ he) hy hx))

end Minlp.DNN
