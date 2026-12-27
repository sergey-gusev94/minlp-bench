module

public import Mathlib.Data.Finset.Sort
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Finset.Prod
public import Mathlib.Order.Prod.Lex.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Concave rank-one objectives on a cardinality interval

See `report/topics/concave-cardinality/method.tex`. A set is the support of
a binary vector. The lexicographic keys use an index to break exact ties.
The same arguments apply to real data and to exact rational sweeps.
-/

noncomputable section
namespace Minlp.ConcaveCount
open Finset

variable {I K : Type*} [LinearOrder I] [Fintype I]
  [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Fixed primary and secondary keys, followed by the index. -/
def key (p q : I → K) (i : I) : K ×ₗ K ×ₗ I := toLex (p i, toLex (q i, i))

omit [Fintype I] [Field K] [IsStrictOrderedRing K] in
theorem key_le {p q : I → K} {i j : I} :
    key p q i ≤ key p q j ↔
      p i ≤ p j ∧ (p i = p j → q i ≤ q j ∧ (q i = q j → i ≤ j)) := by
  simp only [key, Prod.Lex.toLex_le_toLex']

omit [LinearOrder I] [LinearOrder K] [Fintype I] [Field K] [IsStrictOrderedRing K] in
theorem key_injective (p q : I → K) : Function.Injective (key p q) := by
  intro i j eq
  exact congrArg (fun (x : K ×ₗ K ×ₗ I) => (ofLex (ofLex x).2).2) eq

section Order

variable {α : Type*} [LinearOrder α]

/-- The first k indices of a single sorted list, as a set. -/
def first (v : I → α) (k : ℕ) : Finset I :=
  ((univ.toList.mergeSort fun i j => decide (v i ≤ v j)).take k).toFinset

theorem first_card (v : I → α) {k : ℕ} (hk : k ≤ Fintype.card I) : (first v k).card = k := by
  let L := univ.toList.mergeSort fun i j => decide (v i ≤ v j)
  have hn : L.Nodup := (List.mergeSort_perm _ _).symm.nodup univ.nodup_toList
  unfold first
  rw [List.toFinset_card_of_nodup (hn.sublist (List.take_sublist ..))]
  simpa [L] using hk

theorem first_le (v : I → α) {i j : I} {k : ℕ}
    (hi : i ∈ first v k) (hj : j ∉ first v k) : v i ≤ v j := by
  let L := univ.toList.mergeSort fun i j => decide (v i ≤ v j)
  have hjL : j ∈ L := List.mem_mergeSort.mpr (mem_toList.mpr (mem_univ _))
  have order : L.Pairwise (fun i j => v i ≤ v j) := by
    simpa using List.pairwise_mergeSort (le := fun i j => decide (v i ≤ v j))
      (by simp; exact fun i j k => le_trans)
      (by simp; exact fun i j => le_total _ _) univ.toList
  rw [← List.take_append_drop k L, List.pairwise_append] at order
  rw [← List.take_append_drop k L, List.mem_append] at hjL
  exact order.2.2 i (List.mem_toFinset.mp hi) j
    (hjL.resolve_left fun h => hj (List.mem_toFinset.mpr h))

theorem first_iff {v : I → α} (hv : Function.Injective v) {S : Finset I} {k : ℕ}
    (hs : S.card = k) :
    S = first v k ↔ ∀ i ∈ S, ∀ j ∉ S, v i ≤ v j := by
  refine ⟨by rintro rfl; exact fun _ hi _ hj => first_le v hi hj, fun h => ?_⟩
  have hk : k ≤ Fintype.card I := hs ▸ card_le_univ S
  have hc := hs.trans (first_card v hk).symm
  apply eq_of_subset_of_card_le _ hc.ge
  intro i hi
  by_contra hni
  have hn : ¬first v k ⊆ S := fun sub =>
    hni ((eq_of_subset_of_card_le sub hc.le).symm ▸ hi)
  obtain ⟨j,hj,hj'⟩ := not_subset.mp hn
  exact hni ((hv ((h i hi j hj').antisymm (first_le v hj hni))).symm ▸ hj)

end Order

section Linear

omit [Fintype I] in
private theorem compare_sum {S T : Finset I} {p : I → K}
    (hc : S.card = T.card)
    (h : ∀ i ∈ S \ T, ∀ j ∈ T \ S, p i ≤ p j) :
    (∑ i ∈ S, p i) ≤ ∑ i ∈ T, p i ∧
      ((∑ i ∈ S, p i) = ∑ i ∈ T, p i → ∀ i ∈ S \ T, ∀ j ∈ T \ S, p i = p j) := by
  by_cases ne : (T \ S).Nonempty
  · obtain ⟨j,hj,hmin⟩ := exists_min_image _ p ne
    have left := sum_le_sum (s := S \ T) (fun i hi => h i hi j hj)
    have right := sum_le_sum hmin
    have mid : (∑ _i ∈ S \ T, p j) = ∑ _i ∈ T \ S, p j := by
      rw [sum_const, sum_const, card_sdiff_comm hc]
    rw [← sum_sdiff (inter_subset_left (s₁ := S) (s₂ := T)),
      ← sum_sdiff (inter_subset_right (s₁ := S) (s₂ := T)),
      sdiff_inter_self_left, sdiff_inter_self_right]
    refine ⟨add_le_add_left (left.trans (mid.le.trans right)) _, fun he i hi l hl => ?_⟩
    have eq := add_right_cancel he
    have el := left.antisymm ((mid.le.trans right).trans_eq eq.symm)
    have er := right.antisymm (eq.symm.trans_le (left.trans_eq mid))
    exact ((sum_eq_sum_iff_of_le (fun a ha => h a ha j hj)).mp el i hi).trans
      ((sum_eq_sum_iff_of_le hmin).mp er l hl)
  · have eq : T = S := eq_of_subset_of_card_le
      (sdiff_eq_empty_iff_subset.mp (not_nonempty_iff_eq_empty.mp ne)) hc.le
    simp [eq]

/-- At a primary optimum all exchanged items have the same primary
score. The tie rule therefore minimizes the secondary sum as well. -/
theorem linear (p q : I → K) (S : Finset I) :
    let P := first (key p q) S.card
    (∑ i ∈ P, p i) ≤ ∑ i ∈ S, p i ∧
      ((∑ i ∈ P, p i) = ∑ i ∈ S, p i → (∑ i ∈ P, q i) ≤ ∑ i ∈ S, q i) := by
  intro P
  have hc : P.card = S.card := first_card _ (card_le_univ _)
  have ord (i) (hi : i ∈ P \ S) (j) (hj : j ∈ S \ P) :=
    key_le.mp (first_le (key p q) (mem_sdiff.mp hi).1 (mem_sdiff.mp hj).2)
  have h := compare_sum (p := p) hc (fun i hi j hj => (ord i hi j hj).1)
  exact ⟨h.1, fun eq => (compare_sum (p := q) hc fun i hi j hj =>
    ((ord i hi j hj).2 (h.2 eq i hi j hj)).1).1⟩

end Linear

structure Model (I K : Type*) [Zero K] [LT K] where
  c : K
  A : K
  a : I → K
  t : I → K
  pos : 0 < A

namespace Model
variable (M : Model I K)

def weight (S : Finset I) := ∑ i ∈ S, M.t i

def obj (S : Finset I) := M.c + ∑ i ∈ S, M.a i - M.A * M.weight S ^ 2

def score (u : K) (i : I) := M.a i - u * M.t i

def chord (l h : K) (S : Finset I) :=
  M.c + M.A*l*h + ∑ i ∈ S, M.score (M.A*(l+h)) i

def affine (u : K) (S : Finset I) :=
  M.c + u^2/(4*M.A) + ∑ i ∈ S, M.score u i

omit [Fintype I] [LinearOrder I] in
theorem recognition (S : Finset I) (H : I → I → K)
    (test : ∀ i j, H i j = -(2*M.A) * M.t i * M.t j) :
    M.c + ∑ i ∈ S, M.a i + (∑ i ∈ S, ∑ j ∈ S, H i j) / 2 = M.obj S := by
  simp only [test, ← mul_sum, ← sum_mul, obj, weight]
  ring

omit [Fintype I] [LinearOrder I] in
theorem pivot (H : I → I → K) {p : I} (hp : H p p < 0)
    (test : ∀ i j, H i j * H p p = H p i * H p j) (i j : I) :
    H i j = -(2 * (1 / (-2 * H p p))) * H p i * H p j := by
  have hn := hp.ne
  field_simp
  linarith [test i j]

/-- Exact weight extrema for a fixed count, including zero and the full set. -/
theorem extrema (S : Finset I) :
    M.weight (first (key M.t M.a) S.card) ≤ M.weight S ∧
    M.weight S ≤ M.weight (first (key (-M.t) M.a) S.card) := by
  refine ⟨(linear M.t M.a S).1, ?_⟩
  simpa [weight] using (linear (-M.t) M.a S).1

omit [IsStrictOrderedRing K] [Fintype I] [LinearOrder I] in
theorem chord_gap (l h : K) (S : Finset I) :
    M.obj S - M.chord l h S = M.A * (M.weight S - l) * (h - M.weight S) := by
  simp only [chord, obj, weight, score, sum_sub_distrib, ← mul_sum]
  ring

omit [Fintype I] [LinearOrder I] in
theorem chord_certificate {l h : K} {S T : Finset I}
    (atEnd : M.weight S = l ∨ M.weight S = h)
    (bounds : l ≤ M.weight T ∧ M.weight T ≤ h)
    (le : M.chord l h S ≤ M.chord l h T) : M.obj S ≤ M.obj T := by
  have tight := M.chord_gap l h S
  rcases atEnd with e|e <;> rw [e] at tight <;> simp only [sub_self, mul_zero, zero_mul] at tight
    <;> linarith only [tight, le, M.chord_gap l h T,
      mul_nonneg (mul_nonneg M.pos.le (sub_nonneg.mpr bounds.1)) (sub_nonneg.mpr bounds.2)]

/-- If a linear minimizer attains either endpoint, one of the two tie
orders on the chord coefficients finds such a minimizer. -/
theorem endpoints {l h : K} (S : Finset I)
    (atEnd : M.weight S = l ∨ M.weight S = h)
    (bounds : ∀ T : Finset I, T.card = S.card → l ≤ M.weight T ∧ M.weight T ≤ h)
    (minimum : ∀ T : Finset I, T.card = S.card → M.chord l h S ≤ M.chord l h T) :
    ∃ q ∈ ({M.t, -M.t} : Set (I → K)),
      let P := first (key (M.score (M.A*(l+h))) q) S.card
      M.chord l h P = M.chord l h S ∧ (M.weight P = l ∨ M.weight P = h) := by
  let p := M.score (M.A*(l+h))
  have hp (q : I → K) :
      let P := first (key p q) S.card
      M.chord l h P = M.chord l h S ∧ (∑ i ∈ P, q i) ≤ ∑ i ∈ S, q i := by
    intro P
    have le := minimum P (first_card _ (card_le_univ S))
    have eq := ((linear p q S).1).antisymm (le_of_add_le_add_left le)
    exact ⟨congrArg (M.c + M.A*l*h + ·) eq, (linear p q S).2 eq⟩
  rcases atEnd with e|e
  · exact ⟨M.t, by simp, (hp M.t).1, .inl (((hp M.t).2.trans_eq e).antisymm
      (bounds _ (first_card _ (card_le_univ S))).1)⟩
  · have le : M.weight S ≤ M.weight (first (key p (-M.t)) S.card) := by
      simpa [weight] using (hp (-M.t)).2
    exact ⟨-M.t, by simp, (hp (-M.t)).1, .inr
      ((bounds _ (first_card _ (card_le_univ S))).2.antisymm (e.symm.trans_le le))⟩

omit [Fintype I] [LinearOrder I] in
theorem square (u : K) (S : Finset I) :
    M.affine u S - M.obj S = (u - 2*M.A*M.weight S)^2 / (4*M.A) := by
  simp only [affine, obj, score, weight, sum_sub_distrib, ← mul_sum]
  have hn := M.pos.ne'
  field_simp
  ring

omit [Fintype I] [LinearOrder I] in
theorem envelope (S : Finset I) : IsLeast (Set.range (fun u => M.affine u S)) (M.obj S) := by
  refine ⟨⟨2*M.A*M.weight S, sub_eq_zero.mp ?_⟩, ?_⟩
  · rw [square]; simp
  · rintro _ ⟨u,rfl⟩
    rw [← sub_nonneg, square]
    exact div_nonneg (sq_nonneg _) (mul_nonneg (by norm_num) M.pos.le)

/-- At the touching parameter either tie order gives an objective
no greater than the starting support. -/
theorem prefix_coverage (S : Finset I) (q : I → K) :
    let u := 2*M.A*M.weight S
    M.obj (first (key (M.score u) q) S.card) ≤ M.obj S := by
  intro u
  let P := first (key (M.score u) q) S.card
  have eq : M.affine u S = M.obj S := by
    apply sub_eq_zero.mp
    rw [square]; simp [u]
  exact ((M.envelope P).2 ⟨u,rfl⟩).trans ((add_le_add_right
    (linear (M.score u) q S).1 _).trans_eq eq)

end Model
end Minlp.ConcaveCount
