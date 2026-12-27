module

public import Minlp.AllocationSupport
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Nat.Choose.Bounds

@[expose] public section

/-!
# Enumeration of terminal allocation faces

A matching cover gives an explicit finite list of candidate free sets
for the bipartite allocation hull. Each edge is counted once, regardless
of the orientation of the input relation.
-/

noncomputable section
open Finset Module
open scoped Classical

namespace Minlp.AllocationSupport

variable {V K W : Type*} [Fintype V] [Field K] [AddCommGroup W] [Module K W]

/-- All subsets up to the given cardinality, by layers. -/
def small {X : Type*} (D : Finset X) (k : ℕ) : Finset (Finset X) :=
  (range (min k D.card + 1)).biUnion fun j => D.powersetCard j

def choices (n k : ℕ) := ∑ j ∈ range (min k n + 1), n.choose j

theorem choices_le_pow {n : ℕ} (hn : 0 < n) (k : ℕ) :
    choices n k ≤ (k+1) * n^k := by
  have bound (j : ℕ) (hj : j ∈ range (min k n + 1)) : n.choose j ≤ n^k :=
    (Nat.choose_le_pow n j).trans (Nat.pow_le_pow_right hn
      ((Nat.le_of_lt_succ (mem_range.mp hj)).trans (min_le_left _ _)))
  refine (sum_le_card_nsmul _ _ _ bound).trans ?_
  rw [card_range,smul_eq_mul]
  exact Nat.mul_le_mul_right _ (Nat.succ_le_succ (min_le_left _ _))

theorem mem_small {X : Type*} {D C : Finset X} {k : ℕ} :
    C ∈ small D k ↔ C ⊆ D ∧ C.card ≤ k := by
  constructor
  · intro h
    obtain ⟨j,hj,hC⟩ := mem_biUnion.mp h
    obtain ⟨sub,rfl⟩ := mem_powersetCard.mp hC
    exact ⟨sub,(le_min_iff.mp (Nat.le_of_lt_succ (mem_range.mp hj))).1⟩
  rintro ⟨sub,le⟩
  exact mem_biUnion.mpr ⟨C.card, mem_range.mpr (Nat.lt_succ_of_le
    (le_min le (card_le_card sub))),mem_powersetCard.mpr ⟨sub,rfl⟩⟩

theorem card_small {X : Type*} (D : Finset X) (k : ℕ) : (small D k).card = choices D.card k := by
  unfold small choices
  rw [card_biUnion]
  · exact sum_congr rfl fun j _ => card_powersetCard j D
  intro i _ j _ ne
  apply disjoint_left.mpr
  intro C hi hj
  exact ne ((mem_powersetCard.mp hi).2.symm.trans (mem_powersetCard.mp hj).2)

def edges (E : V → V → Prop) : Finset (Finset V) :=
  (univ.filter (fun p : V × V => p.1 ≠ p.2 ∧ E p.1 p.2)).image fun p => {p.1,p.2}

def objects (E : V → V → Prop) : Finset (Finset V) :=
  (univ.image fun i => {i}) ∪ edges E

theorem card_objects (E : V → V → Prop) :
    (objects E).card = Fintype.card V + (edges E).card := by
  rw [objects,card_union_of_disjoint]
  · rw [card_image_of_injective _ (by intro i j h; simpa using h), card_univ]
  apply disjoint_left.mpr
  intro D hi he
  obtain ⟨i,_,rfl⟩ := mem_image.mp hi
  obtain ⟨⟨j,k⟩,hj,eq⟩ := mem_image.mp he
  have ne : j ≠ k := (mem_filter.mp hj).2.1
  have h := congrArg Finset.card eq
  simp [ne] at h

private def fiber {r : ℕ} (P : Finset V) (p : P ↪ Fin r) (a : Fin r) :=
  (univ.filter fun i : P => p i = a).image Subtype.val

omit [Fintype V] in
private theorem fiber_cases {r : ℕ} (P : Finset V) (p : P ↪ Fin r) (a : Fin r) :
    fiber P p a = ∅ ∨ ∃ i : P, p i = a ∧ fiber P p a = {i.val} := by
  by_cases h : ∃ i, p i = a
  · obtain ⟨i,rfl⟩ := h
    exact .inr ⟨i,rfl,by
      ext v
      simp only [fiber,mem_image,mem_singleton,mem_filter,mem_univ,true_and,p.injective.eq_iff]
      simp [eq_comm]⟩
  exact .inl (by ext v; simp [fiber]; grind)

private theorem single_mem (E : V → V → Prop) (i : V) : {i} ∈ objects E :=
  mem_union_left _ (mem_image.mpr ⟨i,mem_univ _,rfl⟩)

private theorem pair_mem {E : V → V → Prop} {i j : V} (ne : i ≠ j) (h : E i j ∨ E j i) :
    ({i,j} : Finset V) ∈ objects E := by
  apply mem_union_right
  rcases h with h | h
  · exact mem_image.mpr ⟨(i,j),by simp [ne,h],rfl⟩
  exact mem_image.mpr ⟨(j,i),by simp [ne.symm,h],by simp [pair_comm]⟩

variable {A : (V → K) →ₗ[K] W} {E : V → V → Prop} {S T F : Finset V} {k : ℕ}

/-- Turn the two injections of the matching cover into one collection
of at most rank(A) singletons and observed edges. Empty slots disappear. -/
theorem collection (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (had : Admissible A E S) :
    ∃ C ∈ small (objects E) (finrank K (LinearMap.range A)), C.biUnion id = S := by
  let P := S.filter (fun i => color i = true)
  let Q := S.filter (fun i => color i = false)
  let r := finrank K (LinearMap.range A)
  obtain ⟨p,q,paired⟩ := edge_singleton_cover had color hc
  let slot := fun a : Fin r => fiber P p a ∪ fiber Q q a
  let C := (univ.image slot).erase ∅
  refine ⟨C,mem_small.mpr ⟨?_,?_⟩,?_⟩
  · intro D hD
    obtain ⟨nonempty,mem⟩ := mem_erase.mp hD
    obtain ⟨a,_,rfl⟩ := mem_image.mp mem
    unfold slot at nonempty ⊢
    rcases fiber_cases P p a with h | ⟨i,hi,h⟩ <;>
      rcases fiber_cases Q q a with g | ⟨j,hj,g⟩ <;>
      simp only [h,g,empty_union,union_empty,singleton_union] at nonempty ⊢
    · contradiction
    · exact single_mem _ _
    · exact single_mem _ _
    have ne : i.val ≠ j.val := by
      have left := (mem_filter.mp i.property).2
      have right := (mem_filter.mp j.property).2
      grind
    exact pair_mem ne (paired i j (hi.trans hj.symm))
  · exact (card_le_card (erase_subset _ _)).trans
      (card_image_le.trans (by rw [card_univ, Fintype.card_fin]))
  ext v
  constructor
  · intro h
    obtain ⟨D,hD,hv⟩ := mem_biUnion.mp h
    obtain ⟨a,_,rfl⟩ := mem_image.mp (mem_erase.mp hD).2
    rcases mem_union.mp hv with h | h
    · obtain ⟨i,_,rfl⟩ := mem_image.mp h
      exact (mem_filter.mp i.property).1
    obtain ⟨i,_,rfl⟩ := mem_image.mp h
    exact (mem_filter.mp i.property).1
  intro hv
  have present (a : Fin r) (h : v ∈ slot a) : v ∈ C.biUnion id :=
    mem_biUnion.mpr ⟨slot a,mem_erase.mpr ⟨nonempty_iff_ne_empty.mp ⟨v,h⟩,
      mem_image.mpr ⟨a,mem_univ _,rfl⟩⟩,h⟩
  cases eq : color v with
  | true =>
    let i : P := ⟨v,mem_filter.mpr ⟨hv,eq⟩⟩
    exact present (p i) (mem_union_left _ (mem_image.mpr ⟨i,by simp,rfl⟩))
  | false =>
    let j : Q := ⟨v,mem_filter.mpr ⟨hv,eq⟩⟩
    exact present (q j) (mem_union_right _ (mem_image.mpr ⟨j,by simp,rfl⟩))

/-- Before filtering a union, there are at most 2^(2r) independent
subset tests, including subsets that turn out to contain edges. -/
theorem subset_tests {r : ℕ} {C : Finset (Finset V)} (mem : C ∈ small (objects E) r) :
    (C.biUnion id).powerset.card ≤ 2^(2*r) := by
  obtain ⟨sub,sz⟩ := mem_small.mp mem
  have bound (B) (hB : B ∈ C) : (id B).card ≤ 2 := by
    rcases mem_union.mp (sub hB) with h | h
    · obtain ⟨i,_,rfl⟩ := mem_image.mp h
      simp
    obtain ⟨⟨i,j⟩,hij,rfl⟩ := mem_image.mp h
    have ne : i ≠ j := (mem_filter.mp hij).2.1
    simp [ne]
  rw [card_powerset, Nat.mul_comm 2 r]
  exact Nat.pow_le_pow_right (by decide)
    ((card_biUnion_le_card_mul _ _ _ bound).trans (Nat.mul_le_mul_right _ sz))

/-- The kernel condition can be tested by finitely many column ranks. -/
theorem admissible_iff :
    Admissible A E S ↔ ∀ I ∈ S.powerset, (∀ i ∈ I, ∀ j ∈ I, ¬ E i j) →
      finrank K (LinearMap.range (columns A I)) = I.card := by
  constructor
  · intro had I mem independent
    have restricted : Admissible A E I :=
      fun d hd supp edge => had d hd (fun i hi => mem_powerset.mp mem (supp i hi)) edge
    have le := independent_card restricted (I := I) Subset.rfl independent
    have dim := (columns A I).finrank_range_add_finrank_ker
    rw [finrank_pi,Fintype.card_coe] at dim
    omega
  intro test d kernel supp edge
  let I := univ.filter fun i => d i ≠ 0
  have isupp (i) : i ∈ I ↔ d i ≠ 0 := by simp [I]
  have independent (i) (hi : i ∈ I) (j) (hj : j ∈ I) (e : E i j) : False :=
    mul_ne_zero ((isupp i).mp hi) ((isupp j).mp hj) (edge i j e)
  have sub : I ⊆ S := fun i hi => supp i ((isupp i).mp hi)
  have dim := (columns A I).finrank_range_add_finrank_ker
  rw [finrank_pi,Fintype.card_coe,test I (mem_powerset.mpr sub) independent] at dim
  have inj : Function.Injective (columns A I) := LinearMap.ker_eq_bot.mp
    (Submodule.finrank_eq_zero.mp (by omega))
  let v : I → K := fun i => d i
  have ext : Function.extend (fun i : I => i.val) v 0 = d := by
    funext i
    by_cases hi : i ∈ I
    · exact Subtype.val_injective.extend_apply v 0 ⟨i,hi⟩
    rw [Function.extend_apply' _ _ _ (by simpa using hi)]
    exact (not_ne_iff.mp (mt (isupp i).mpr hi)).symm
  have zero : v = 0 := inj (by
    rw [map_zero]
    change A (Function.extend (fun i : I => i.val) v 0) = 0
    rw [ext,kernel])
  funext i
  by_contra ne
  exact ne (congrFun zero ⟨i,(isupp i).mpr ne⟩)

/-- Deduplicate the unions and retain the admissible free sets. -/
def slices (A : (V → K) →ₗ[K] W) (E : V → V → Prop) : Finset (Finset V) :=
  ((small (objects E) (finrank K (LinearMap.range A))).image
    (fun C => C.biUnion id)).filter (Admissible A E)

/-- The first component records upper-active coordinates, the second free
ones. Coordinates outside their union are fixed at zero. -/
def faces (A : (V → K) →ₗ[K] W) (E : V → V → Prop) (k : ℕ) :
    Finset (Finset V × Finset V) :=
  ((small univ k) ×ˢ (slices A E)).filter fun p => Disjoint p.1 p.2

theorem mem_slices (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j) :
    S ∈ slices A E ↔ Admissible A E S := by
  rw [slices,mem_filter]
  exact ⟨And.right,fun h => ⟨mem_image.mpr (collection color hc h),h⟩⟩

theorem mem_faces (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j) :
    (T,F) ∈ faces A E k ↔ T.card ≤ k ∧ Admissible A E F ∧ Disjoint T F := by
  simp [faces,mem_small,mem_slices color hc,and_assoc]

theorem card_slices (A : (V → K) →ₗ[K] W) (E : V → V → Prop) :
    (slices A E).card ≤
      choices (Fintype.card V + (edges E).card) (finrank K (LinearMap.range A)) := by
  exact (card_filter_le ..).trans (card_image_le.trans_eq (by rw [card_small,card_objects]))

theorem card_faces (A : (V → K) →ₗ[K] W) (E : V → V → Prop) (k : ℕ) :
    (faces A E k).card ≤ choices (Fintype.card V) k *
      choices (Fintype.card V + (edges E).card) (finrank K (LinearMap.range A)) := by
  apply (card_filter_le ..).trans
  rw [card_product,card_small,card_univ]
  exact Nat.mul_le_mul_left _ (card_slices A E)

def active [LinearOrder K] (U x : V → K) : Finset V := univ.filter fun i => x i = U i

theorem slice_bounds (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (mem : F ∈ slices A E) :
    F.card ≤ 2 * finrank K (LinearMap.range A) ∧
    finrank K (LinearMap.ker (columns A F)) ≤ finrank K (LinearMap.range A) := by
  obtain ⟨size,dim⟩ := bipartite_bounds ((mem_slices color hc).mp mem) color hc
  exact ⟨size.trans (Nat.mul_le_mul_left 2 (Submodule.finrank_mono
    (LinearMap.range_comp_le_range _ _))),dim⟩

theorem face_bounds (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (mem : (T,F) ∈ faces A E k) :
    F.card ≤ 2 * finrank K (LinearMap.range A) ∧
    finrank K (LinearMap.ker (columns A F)) ≤ finrank K (LinearMap.range A) :=
  slice_bounds color hc (mem_slices color hc |>.mpr ((mem_faces color hc).mp mem).2.1)

/-- Triangle-free rank-two instances use layers up to size five, or
up to four if there is no induced five-cycle. -/
def triSlices (A : (V → K) →ₗ[K] W) (E : V → V → Prop) (k : ℕ) :=
  (small univ k).filter (Admissible A E)

theorem mem_triSlices :
    S ∈ triSlices A E k ↔ S.card ≤ k ∧ Admissible A E S := by
  simp [triSlices,mem_small]

theorem card_triSlices (A : (V → K) →ₗ[K] W) (E : V → V → Prop) (k : ℕ) :
    (triSlices A E k).card ≤ choices (Fintype.card V) k :=
  (card_filter_le ..).trans_eq (by rw [card_small,card_univ])

variable [DecidableEq V]

def faceLower {R : Type*} [Zero R] (u : V → R) (T : Finset V) (i : V) :=
  if i ∈ T then u i else 0

def faceUpper {R : Type*} [Zero R] (u : V → R) (T F : Finset V) (i : V) :=
  if i ∈ T ∨ i ∈ F then u i else 0

omit [Fintype V] in
theorem face_fixed {R : Type*} [Zero R] (u : V → R) (T F : Finset V) (i : V) (hi : i ∉ F) :
    faceLower u T i = faceUpper u T F i := by
  simp [faceLower,faceUpper,hi]

variable [LinearOrder K] {U x : V → K}

omit [Fintype V] in
theorem face_box (hx : x ∈ Set.Icc (faceLower U T) (faceUpper U T F))
    (hU : ∀ i, 0 ≤ U i) : Box U x := by
  intro i
  refine ⟨le_trans ?_ (hx.1 i), le_trans (hx.2 i) ?_⟩
  · unfold faceLower; split <;> first | exact le_rfl | exact hU i
  unfold faceUpper; split <;> first | exact le_rfl | exact hU i

theorem mem_closed_face (hx : Box U x) :
    x ∈ Set.Icc (faceLower U (active U x)) (faceUpper U (active U x) (free U x)) := by
  constructor
  · intro i
    by_cases h : x i = U i
    · simp [faceLower,active,h]
    simpa [faceLower,active,h] using (hx i).1
  intro i
  rcases (hx i).2.eq_or_lt with hu | hu
  · simp [faceUpper,active,hu]
  rcases (hx i).1.eq_or_lt with hl | hl
  · have zero : 0 ≠ U i := hl.symm ▸ hu.ne
    simp [faceUpper,active,zero,← hl]
  simpa [faceUpper,mem_free.mpr ⟨hl,hu⟩] using hu.le

end Minlp.AllocationSupport
