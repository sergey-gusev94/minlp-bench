module

public import Minlp.ProvenConcaveCardinality
public import Minlp.MergeWork
public import Mathlib.Data.Fintype.Prod

@[expose] public section

/-!
# Updating and charging the concave cardinality sweep

Collect the endpoints of the crossing pairs in each event and sort only
these active lines. Their old and new positions form the same ordered
list of slots. One pass in the new order reconstructs the affected prefix
sums, and adjacent heights identify exactly the interior cuts.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.ConcaveCount.Work

variable {I K α : Type*} [LinearOrder α]

def cmp (v : I → α) (i j : I) := decide (v i ≤ v j)
def order (v : I → α) (A : Finset I) := A.toList.mergeSort (cmp v)

theorem mem_order {v : I → α} {A : Finset I} {i : I} : i ∈ order v A ↔ i ∈ A :=
  List.mem_mergeSort.trans mem_toList

theorem order_length (v : I → α) (A : Finset I) : (order v A).length = A.card := by
  rw [order,(List.mergeSort_perm _ _).length_eq,length_toList]

theorem sorted (v : I → α) (A : Finset I) :
    (order v A).Pairwise (fun i j => v i ≤ v j) := by
  simpa [order, cmp] using List.pairwise_mergeSort (le := cmp v)
    (by simp [cmp]; exact fun i j k => le_trans) (by simp [cmp]; exact fun i j => le_total _ _)
    A.toList

private theorem strict {v : I → α} (inj : Function.Injective v) (A : Finset I) :
    (order v A).Pairwise (fun i j => v i < v j) := by
  have nodup : (order v A).Nodup := (List.mergeSort_perm _ _).symm.nodup A.nodup_toList
  have le := sorted v A
  generalize order v A = xs at *
  induction xs with
  | nil => exact .nil
  | cons i xs ih =>
    obtain ⟨lt,tail⟩ := List.pairwise_cons.mp le
    obtain ⟨notin,nd⟩ := List.nodup_cons.mp nodup
    exact .cons (fun j hj => lt_of_le_of_ne (lt j hj) (inj.ne fun eq => notin (eq.symm ▸ hj)))
      (ih nd tail)

variable [Fintype I]

/-- The position array stores this rank. It is maintained by writing
the old slots in increasing order, without recomputing the filter. -/
def rank (v : I → α) (i : I) := (univ.filter fun j => v j ≤ v i).card

theorem rank_pos (v : I → α) (i : I) : 0 < rank v i :=
  card_pos.mpr ⟨i, by simp⟩

theorem rank_le (v : I → α) (i : I) : rank v i ≤ Fintype.card I := card_le_univ _

theorem rank_lt {v : I → α} {i j : I} (lt : v i < v j) : rank v i < rank v j := by
  apply card_lt_card
  refine ⟨fun k hk => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hk).2.trans lt.le⟩,?_⟩
  intro sub
  exact lt.not_ge (mem_filter.mp (sub (mem_filter.mpr ⟨mem_univ j,le_rfl⟩))).2

theorem rank_inj {v : I → α} (inj : Function.Injective v) : Function.Injective (rank v) := by
  intro i j eq
  apply inj
  exact le_antisymm (le_of_not_gt fun lt => (rank_lt lt).ne eq.symm)
    (le_of_not_gt fun lt => (rank_lt lt).ne eq)

private theorem rank_order {v : I → α} (inj : Function.Injective v) (A : Finset I) :
    ((order v A).map (rank v)).Pairwise (· < ·) := by
  rw [List.pairwise_map]
  exact (strict inj A).imp rank_lt

variable [LinearOrder I]

theorem first_rank {v : I → α} (inj : Function.Injective v) (i : I) :
    first v (rank v i) = univ.filter fun j => v j ≤ v i := by
  symm
  apply (first_iff inj rfl).mpr
  intro x hx y hy
  exact (mem_filter.mp hx).2.trans
    (le_of_not_ge fun le => hy (mem_filter.mpr ⟨mem_univ _,le⟩))

theorem rank_exists {v : I → α} (inj : Function.Injective v) {k : ℕ}
    (pos : 0 < k) (le : k ≤ Fintype.card I) : ∃ i, rank v i = k := by
  have len := first_card v le
  obtain ⟨i,hi,top⟩ := exists_max_image (first v k) v (card_pos.mp
    (by rw [len]; exact pos))
  have eq : (univ.filter fun j => v j ≤ v i) = first v k := by
    ext j
    rw [mem_filter,and_iff_right (mem_univ _)]
    refine ⟨fun h => ?_,top j⟩
    by_contra hn
    exact hn ((inj (h.antisymm (first_le v hi hn))).symm ▸ hi)
  exact ⟨i,(congrArg Finset.card eq).trans len⟩

/-- The full position map is obtained just by numbering the sorted list. -/
theorem initial_slots {v : I → α} (inj : Function.Injective v) :
    (order v univ).map (rank v) = List.range' 1 (Fintype.card I) := by
  apply (rank_order inj _).eq_of_mem_iff (List.pairwise_lt_range' 1)
  intro k
  rw [List.mem_map, List.mem_range'_1]
  constructor
  · rintro ⟨i,_,rfl⟩
    exact ⟨rank_pos v i,by have := rank_le v i; omega⟩
  · rintro ⟨pos,le⟩
    obtain ⟨i,eq⟩ := rank_exists inj pos (by omega)
    exact ⟨i, mem_order.mpr (mem_univ _),eq⟩

variable [Field K] [LinearOrder K] [IsStrictOrderedRing K] (M : Model I K)

theorem inactive {u : K} {i : I} (h : i ∉ M.active u) :
    rank (M.leftKey u) i = rank (M.rightKey u) i := by
  apply congrArg Finset.card
  ext j
  simp only [mem_filter]
  exact and_congr_right fun _ => M.unchanged fun e =>
    h (M.active_of_edge (j := j) ⟨e.1.symm,e.2.symm⟩)

/-- No search for new slots is needed. Sort the active lines in both
orders and assign each line in the second list the corresponding position
from the first list. The inactive lines retain their positions. -/
theorem same_slots (u : K) :
    (order (M.leftKey u) (M.active u)).map (rank (M.leftKey u)) =
      (order (M.rightKey u) (M.active u)).map (rank (M.rightKey u)) := by
  have left : Function.Injective (M.leftKey u) := key_injective _ _
  have right : Function.Injective (M.rightKey u) := key_injective _ _
  apply (rank_order left _).eq_of_mem_iff (rank_order right _)
  intro k
  simp only [List.mem_map,mem_order]
  constructor
  · rintro ⟨i,hi,rfl⟩
    obtain ⟨j,hj⟩ := rank_exists right (rank_pos (M.leftKey u) i) (rank_le _ _)
    refine ⟨j,?_,hj⟩
    by_contra hn
    exact hn ((rank_inj left ((inactive M hn).trans hj)).symm ▸ hi)
  · rintro ⟨i,hi,rfl⟩
    obtain ⟨j,hj⟩ := rank_exists left (rank_pos (M.rightKey u) i) (rank_le _ _)
    refine ⟨j,?_,hj⟩
    by_contra hn
    exact hn ((rank_inj right ((inactive M hn).symm.trans hj)).symm ▸ hi)

omit [Fintype I] [LinearOrder I] in
def sums (S : Finset I) : K × K := (∑ i ∈ S, M.a i, M.weight S)

abbrev Table (K : Type*) := ℕ → K × K

def values (v : I → α) (k : ℕ) := sums M (first v k)

/-- The two additions at a position use the updated preceding prefix. -/
def addAt (v : I → α) (t : Table K) (i : I) : Table K :=
  let k := rank v i
  Function.update t k (t (k-1) + (M.a i, M.t i))

omit [IsStrictOrderedRing K] in
theorem predecessor {v : I → α} (inj : Function.Injective v) (i : I) :
    values M v (rank v i) = values M v (rank v i-1) + (M.a i,M.t i) := by
  let A := first v (rank v i)
  have hi : i ∈ A := by simp [A,first_rank inj]
  have erase : A.erase i = first v (rank v i-1) := by
    have count : (A.erase i).card = rank v i-1 := by
      rw [card_erase_of_mem hi, first_card _ (rank_le _ _)]
    apply (first_iff inj count).mpr
    intro x hx y hy
    obtain ⟨_,hx⟩ := mem_erase.mp hx
    by_cases eq : y = i
    · subst y
      unfold A at hx
      rw [first_rank inj] at hx
      exact (mem_filter.mp hx).2
    exact first_le v hx fun mem => hy (mem_erase.mpr ⟨eq,mem⟩)
  unfold values
  rw [← erase]
  exact Prod.ext (sum_erase_add _ M.a hi).symm (sum_erase_add _ M.t hi).symm

omit [IsStrictOrderedRing K] in
private theorem update {v : I → α} (inj : Function.Injective v) (xs : List I)
    (ordered : xs.Pairwise fun i j => v i < v j) (t : Table K)
    (ok : ∀ k ≤ Fintype.card I, (∀ i ∈ xs, rank v i ≠ k) → t k = values M v k) :
    ∀ k ≤ Fintype.card I, xs.foldl (addAt M v) t k = values M v k := by
  induction xs generalizing t with
  | nil => exact fun k hk => ok k hk (by simp)
  | cons i xs ih =>
    obtain ⟨less,tail⟩ := List.pairwise_cons.mp ordered
    apply ih tail
    intro k hk outside
    by_cases eq : k = rank v i
    · subst k
      simp only [addAt,Function.update_self]
      rw [predecessor M inj i, ok _ (Nat.sub_le _ 1 |>.trans (rank_le _ _))]
      intro j hj
      have positive := rank_pos v i
      rcases List.mem_cons.mp hj with rfl | h
      · omega
      have := rank_lt (less j h)
      omega
    rw [addAt, Function.update_of_ne eq]
    exact ok k hk fun j hj => (List.mem_cons.mp hj).elim
      (fun e => e.symm ▸ (Ne.symm eq)) (outside j)

omit [IsStrictOrderedRing K] in
/-- A single scan computes both prefix sums at every position of a
newly sorted order. -/
theorem initial_table {v : I → α} (inj : Function.Injective v) (k : ℕ)
    (hk : k ≤ Fintype.card I) :
    (order v univ).foldl (addAt M v) 0 k = values M v k := by
  apply update M inj _ (strict inj _) _ _ k hk
  intro j le outside
  by_cases pos : 0 < j
  · obtain ⟨i,hi⟩ := rank_exists inj pos le
    exact (outside i (mem_order.mpr (mem_univ _)) hi).elim
  have eq : j = 0 := by omega
  simp [eq,values,sums,first,Model.weight]
  rfl

theorem active_boundary {u : K} {k : ℕ} (le : k ≤ Fintype.card I)
    (inside : M.Inside u (first (M.rightKey u) k)) :
    ∃ i ∈ M.active u, rank (M.rightKey u) i = k ∧
      ∃ j ∈ M.active u, M.rightKey u i < M.rightKey u j ∧ M.score u i = M.score u j := by
  obtain ⟨a,ha,b,hb,edge⟩ := inside
  have inj : Function.Injective (M.rightKey u) := key_injective _ _
  have pos := card_pos.mpr (show (first (M.rightKey u) k).Nonempty from ⟨a,ha⟩)
  rw [first_card _ le] at pos
  obtain ⟨i,rfl⟩ := rank_exists inj pos le
  rw [first_rank inj] at ha hb
  have ai := (mem_filter.mp ha).2
  have ib : M.rightKey u i < M.rightKey u b :=
    lt_of_not_ge fun h => hb (mem_filter.mpr ⟨mem_univ _,h⟩)
  have eq := M.contiguous u (-M.t) ai ib.le edge.1
  have active : i ∈ M.active u := by
    by_cases h : M.t i = M.t a
    · exact M.active_of_edge (j := b) ⟨eq.trans edge.1,fun e => edge.2 (h.symm.trans e)⟩
    exact M.active_of_edge (j := a) ⟨eq,h⟩
  exact ⟨i,active,rfl,b,M.active_of_edge (j := a) ⟨edge.1.symm,edge.2.symm⟩,ib,eq.trans edge.1⟩

/-- Only active positions need writes, even at simultaneous crossings. -/
theorem refresh (u : K) (k : ℕ) (le : k ≤ Fintype.card I) :
    (order (M.rightKey u) (M.active u)).foldl (addAt M (M.rightKey u))
      (values M (M.leftKey u)) k = values M (M.rightKey u) k := by
  have inj : Function.Injective (M.rightKey u) := key_injective _ _
  apply update M inj _ (strict inj _) _ _ k le
  intro j hj outside
  have stable : ¬ M.Inside u (first (M.rightKey u) j) := by
    intro changed
    obtain ⟨i,hi,eq,_⟩ := active_boundary M hj changed
    exact outside i (mem_order.mpr hi) eq
  rw [values,values,M.stable hj stable]

omit [Fintype I] [LinearOrder I] in
def interiors (u : K) : List I → List I
  | [] | [_] => []
  | i :: j :: is =>
    if M.score u i = M.score u j then i :: interiors u (j :: is)
    else interiors u (j :: is)

omit [Fintype I] [IsStrictOrderedRing K] in
private theorem interior_spec (u : K) (xs : List I)
    (ord : xs.Pairwise fun i j => M.rightKey u i < M.rightKey u j) (i : I) :
    i ∈ interiors M u xs ↔ i ∈ xs ∧
      ∃ j ∈ xs, M.rightKey u i < M.rightKey u j ∧ M.score u i = M.score u j := by
  induction xs with
  | nil => simp [interiors]
  | cons a xs ih =>
    cases xs with
    | nil => simp [interiors]; grind
    | cons b xs =>
      obtain ⟨first,tail⟩ := List.pairwise_cons.mp ord
      have spec : i ∈ interiors M u (a :: b :: xs) ↔
          (i = a ∧ M.score u a = M.score u b) ∨ i ∈ interiors M u (b :: xs) := by
        rw [interiors]
        split <;> rename_i h <;> simp [h]
      rw [spec,ih tail]
      constructor
      · rintro (⟨rfl,eq⟩ | ⟨hi,j,hj,lt,eq⟩)
        · exact ⟨List.mem_cons_self, b, by simp, first _ List.mem_cons_self,eq⟩
        exact ⟨List.mem_cons_of_mem _ hi, j, List.mem_cons_of_mem _ hj,lt,eq⟩
      · rintro ⟨hi,j,hj,lt,eq⟩
        rcases List.mem_cons.mp hi with rfl | hi
        · refine .inl ⟨rfl,?_⟩
          rcases List.mem_cons.mp hj with rfl | hj
          · exact (lt_irrefl _ lt).elim
          rcases List.mem_cons.mp hj with rfl | hj
          · exact eq
          exact (M.contiguous u (-M.t) (first b List.mem_cons_self).le
            ((List.pairwise_cons.mp tail).1 _ hj).le eq).symm
        refine .inr ⟨hi,j,?_,lt,eq⟩
        exact (List.mem_cons.mp hj).resolve_left fun e => lt.not_ge (e.symm ▸ (first i hi).le)

private theorem incident {u : K} {i : I} (hi : i ∈ M.active u) : ∃ j, M.Edge u i j := by
  have edge (e : I × I) (h : e ∈ M.atEvent u) : M.Edge u e.1 e.2 := by
    obtain ⟨hp,hc⟩ := mem_filter.mp h
    have ne := (mem_filter.mp hp).2
    exact ⟨(M.crosses ne).mp hc,ne⟩
  rcases mem_union.mp hi with h | h
  · obtain ⟨e,he,rfl⟩ := mem_image.mp h
    exact ⟨e.2,edge e he⟩
  obtain ⟨e,he,rfl⟩ := mem_image.mp h
  exact ⟨e.1,(edge e he).1.symm,(edge e he).2.symm⟩

/-- The test compares adjacent active heights once each. It obtains
the entire set of interior cuts, including ties among identical lines. -/
theorem scanned_cuts (u : K) :
    (interiors M u (order (M.rightKey u) (M.active u))).toFinset.image (rank (M.rightKey u)) =
      M.cuts u := by
  have inj : Function.Injective (M.rightKey u) := key_injective _ _
  ext k
  simp only [mem_image,List.mem_toFinset,interior_spec M u _ (strict inj _),mem_order]
  constructor
  · rintro ⟨i,⟨hi,j,_,lt,eq⟩,rfl⟩
    obtain ⟨b,edge⟩ := incident M hi
    refine mem_filter.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le (rank_le _ _)),?_⟩
    rw [first_rank inj, M.inside_iff]
    exact ⟨i,by simp,j,fun h => lt.not_ge (mem_filter.mp h).2,(M.component edge j).mpr eq⟩
  intro hk
  obtain ⟨bound,inside⟩ := mem_filter.mp hk
  obtain ⟨i,hi,eq,h⟩ := active_boundary M (Nat.le_of_lt_succ (mem_range.mp bound)) inside
  exact ⟨i,⟨hi,h⟩,eq⟩

omit [LinearOrder I] [Fintype I] [IsStrictOrderedRing K] in
/-- Each sweep value uses just the stored pair of sums. -/
theorem evaluate (S : Finset I) :
    M.obj S = M.c + (sums M S).1 - M.A * (sums M S).2^2 := rfl

omit [LinearOrder I] [Fintype I] [IsStrictOrderedRing K] in
theorem evaluate_chord (S : Finset I) (l h : K) :
    M.chord l h S = M.c + M.A*l*h + ((sums M S).1 - M.A*(l+h)*(sums M S).2) := by
  simp only [sums,Model.chord,Model.score,Model.weight,sum_sub_distrib,← mul_sum]

def pairKey (e : I × I) : K ×ₗ I ×ₗ I := toLex (M.cross e,toLex e)

omit [Fintype I] [LinearOrder I] [IsStrictOrderedRing K] in
private theorem pair_inj : Function.Injective (pairKey M) :=
  fun _ _ h => congrArg (fun p : K ×ₗ I ×ₗ I => ofLex (ofLex p).2) h

omit [IsStrictOrderedRing K] in
/-- A single sort of the pair records produces the batches in increasing
event order. Adjacent equal parameters can therefore be grouped in one pass. -/
theorem batches :
    order (pairKey M) M.pairs =
      (order id M.events).flatMap (fun u => order (pairKey M) (M.atEvent u)) := by
  let v := pairKey M
  let L := (order id M.events).flatMap (fun u => order v (M.atEvent u))
  have ordered : L.Pairwise fun x y => v x < v y := by
    rw [List.pairwise_flatMap]
    refine ⟨fun _ _ => strict (pair_inj M) _,?_⟩
    apply (strict Function.injective_id M.events).imp
    intro u t lt x hx y hy
    have ex := (mem_filter.mp (mem_order.mp hx)).2
    have ey := (mem_filter.mp (mem_order.mp hy)).2
    exact Prod.Lex.toLex_lt_toLex.mpr (.inl (ex.trans_lt (lt.trans_eq ey.symm)))
  have same (e : I × I) : e ∈ order v M.pairs ↔ e ∈ L := by
    simp only [L,List.mem_flatMap,mem_order,Model.atEvent,mem_filter]
    exact ⟨fun h => ⟨M.cross e,mem_image_of_mem _ h,h,rfl⟩, fun ⟨_,_,h,_⟩ => h⟩
  apply List.map_injective_iff.mpr (pair_inj M)
  apply List.Pairwise.eq_of_mem_iff (r := (· < ·))
  · rw [List.pairwise_map]
    exact strict (pair_inj M) _
  · rw [List.pairwise_map]
    exact ordered
  exact fun _ => by simp only [List.mem_map]; exact exists_congr fun e => and_congr_left fun _ => same e

section Time

/-- Lexicographic keys have at most three fields. Each of the first
two fields can require two comparisons, and the final field one. -/
def sortTime (v : I → α) (A : Finset I) := MergeWork.time (cmp v) A.toList 5

omit [LinearOrder I] [Fintype I] in
theorem sort_time (v : I → α) (A : Finset I) {d : ℕ} (depth : Nat.clog 2 A.card ≤ d) :
    sortTime v A ≤ 17*(A.card*d) + 2*A.card + 1 := by
  have h := MergeWork.time_le (cmp v) A.toList 5
  rw [length_toList] at h
  exact h.trans (Nat.add_le_add_right
    (Nat.add_le_add_right (Nat.mul_le_mul_left 17 (Nat.mul_le_mul_left _ depth)) _) _)

/-- Two count comparisons on every candidate. On an allowed count, read
the sums, evaluate the objective or chord, compare and save the best record. -/
def tests (l h : ℕ) (counts : Finset ℕ) :=
  ∑ k ∈ counts, if l ≤ k ∧ k ≤ h then 14 else 2

theorem tests_le (l h : ℕ) (A : Finset ℕ) : tests l h A ≤ 14*A.card := by
  have aux (k : ℕ) (_ : k ∈ A) : (if l ≤ k ∧ k ≤ h then 14 else 2 : ℕ) ≤ 14 := by
    split <;> decide
  simpa [tests,Nat.mul_comm] using sum_le_sum aux

/-- Build keys, sort, write positions, initialize both sums and test
the prefixes including the empty prefix. Sixteen scalar steps per line
allow the score calculation, array accesses and the two additions. -/
def passTime (v : I → α) (l h : ℕ) :=
  sortTime v univ + (∑ _i : I, 16) + tests l h (range (Fintype.card I+1))

omit [LinearOrder I] in
theorem pass_time (v : I → α) (l h : ℕ) :
    let n := Fintype.card I
    passTime v l h ≤ 17 * (n * Nat.clog 2 n) + 32*n + 15 := by
  have sort := sort_time v univ le_rfl
  have test := tests_le l h (range (Fintype.card I+1))
  simp only [passTime,sum_const,smul_eq_mul,card_univ,card_range] at *
  omega

/-- Two orders find the endpoints. The other two resolve ties in the
chord coefficients both ways. The common slope and intercept are shared. -/
def chordTime (l h : ℕ) (lo hi : K) :=
  let u := M.A*(lo+hi)
  passTime M.initial l h + passTime (key (-M.t) M.a) l h +
    passTime (M.leftKey u) l h + passTime (M.rightKey u) l h + 8

omit [IsStrictOrderedRing K] in
theorem chord_time (l h : ℕ) (lo hi : K) :
    let n := Fintype.card I
    chordTime M l h lo hi ≤ 68*(n * Nat.clog 2 n) + 128*n + 68 := by
  let u := M.A*(lo+hi)
  unfold chordTime
  linarith only [pass_time M.initial l h, pass_time (key (-M.t) M.a) l h,
    pass_time (M.leftKey u) l h, pass_time (M.rightKey u) l h]

/-- Test each ordered index pair for a crossing once, computing two
differences and a quotient only for the stored orientation. -/
def pairTime :=
  ∑ e : I × I, if e.1 < e.2 ∧ M.t e.1 ≠ M.t e.2 then 8 else 2

omit [IsStrictOrderedRing K] in
private theorem pair_time : pairTime M ≤ 8*(Fintype.card I)^2 := by
  have aux (e : I × I) (_ : e ∈ univ) :
      (if e.1 < e.2 ∧ M.t e.1 ≠ M.t e.2 then 8 else 2 : ℕ) ≤ 8 := by split <;> decide
  simpa [pairTime,Fintype.card_prod,sq,Nat.mul_comm] using sum_le_sum aux

/-- At each pair, compare the parameter and mark the two endpoints
in an indexed array, saving each distinct active line once. At each line,
clear its mark, store its keys, update its position and both sums and
check the adjacent height. Keep only the event and count of a best prefix. -/
def eventScan (l h : ℕ) (u : K) :=
  (∑ _e ∈ M.atEvent u, 9) + (∑ _i ∈ M.active u, 18) + tests l h (M.cuts u) + 2

def eventSorts (u : K) :=
  sortTime (M.leftKey u) (M.active u) + sortTime (M.rightKey u) (M.active u)

theorem linear_updates (l h : ℕ) :
    ∑ u ∈ M.events, eventScan M l h u ≤ 61 * M.pairs.card := by
  have count : ∑ u ∈ M.events, (M.atEvent u).card = M.pairs.card :=
    (card_eq_sum_card_fiberwise fun _ h => mem_image_of_mem M.cross h).symm
  have test := sum_le_sum (s := M.events) fun u _ => tests_le l h (M.cuts u)
  rw [← mul_sum] at test
  simp only [eventScan,sum_const,smul_eq_mul,sum_add_distrib,← sum_mul,count]
  have c := M.cut_pair_bound
  have a := M.active_bound
  have e := M.event_bound.1
  omega

omit [IsStrictOrderedRing K] in
theorem sorting_updates :
    ∑ u ∈ M.events, eventSorts M u ≤
      68*(M.pairs.card * Nat.clog 2 (Fintype.card I)) + 10*M.pairs.card := by
  let d := Nat.clog 2 (Fintype.card I)
  have each (u : K) (_ : u ∈ M.events) :
      eventSorts M u ≤ 34*((M.active u).card*d) + 4*(M.active u).card + 2 := by
    have depth : Nat.clog 2 (M.active u).card ≤ d := Nat.clog_mono_right 2 (card_le_univ _)
    unfold eventSorts
    linarith only [sort_time (M.leftKey u) _ depth,sort_time (M.rightKey u) _ depth]
  apply (sum_le_sum each).trans
  simp only [sum_add_distrib,← mul_sum,← sum_mul,sum_const,smul_eq_mul]
  have le := Nat.mul_le_mul_right d M.active_bound
  unfold d at *
  linarith only [le,M.active_bound,M.event_bound.1]

omit [IsStrictOrderedRing K] in
private theorem pair_count : M.pairs.card ≤ (Fintype.card I)^2 := by
  rw [sq,← Fintype.card_prod]
  exact card_le_univ _

omit [IsStrictOrderedRing K] in
private theorem pair_sort :
    sortTime (pairKey M) M.pairs ≤
      34*(M.pairs.card * Nat.clog 2 (Fintype.card I)) + 2*M.pairs.card + 1 := by
  let d := Nat.clog 2 (Fintype.card I)
  have depth : Nat.clog 2 M.pairs.card ≤ d+d := by
    apply Nat.clog_le_of_le_pow
    rw [pow_add]
    have size : Fintype.card I ≤ 2^d := Nat.le_pow_clog (by decide) _
    exact (pair_count M).trans (by rw [sq]; exact Nat.mul_le_mul size size)
  unfold d at depth
  linarith only [sort_time (pairKey M) _ depth]

/-- One full initial order, the event batches, their local updates and
one last sort to recover the best prefix from its event and count. -/
def sweepTime (l h : ℕ) (winner : Option K) :=
  let final := winner.elim M.initial M.rightKey
  passTime M.initial l h + pairTime M + sortTime (pairKey M) M.pairs +
    (∑ u ∈ M.events, eventSorts M u) + (∑ u ∈ M.events, eventScan M l h u) +
    passTime final l h

theorem sweep_time (l h : ℕ) (winner : Option K) :
    let n := Fintype.card I
    sweepTime M l h winner ≤ 160 * (n^2 * (Nat.clog 2 n + 1) + 1) := by
  let n := Fintype.card I
  have le : n ≤ n^2 := Nat.le_self_pow (by decide) _
  have mul {a b : ℕ} (h : a ≤ b) := Nat.mul_le_mul_right (Nat.clog 2 n) h
  unfold n at *
  unfold sweepTime
  linarith only [pass_time M.initial l h,pass_time (winner.elim M.initial M.rightKey) l h,
    pair_time M,pair_sort M,sorting_updates M,linear_updates M l h,
    pair_count M,le,mul le,mul (pair_count M), Nat.zero_le ((Fintype.card I)^2 *
      Nat.clog 2 (Fintype.card I)), Nat.zero_le ((Fintype.card I)^2)]

end Time

/-- A best event and count suffice for reconstruction in the charged
final pass. The empty event field denotes the initial order. -/
theorem recovery {l h : ℕ} (hl : l ≤ h) (hh : h ≤ Fintype.card I) :
    ∃ (winner : Option K) (k : ℕ),
      let v := winner.elim M.initial M.rightKey
      let S := first v k
      (winner = none ∨ ∃ u ∈ M.events, winner = some u ∧ k ∈ M.cuts u) ∧
        Model.Feasible l h S ∧ (∀ T, Model.Feasible l h T → M.obj S ≤ M.obj T) ∧
        sweepTime M l h winner ≤ 160 * ((Fintype.card I)^2 * (Nat.clog 2 (Fintype.card I)+1)+1) := by
  obtain ⟨S,feasible,visited,best⟩ := M.optimal hl hh
  rcases visited with init | ⟨u,event,eq,cut⟩
  · refine ⟨none,S.card,.inl rfl,?_,?_,sweep_time M _ _ _⟩
    · change Model.Feasible _ _ (first M.initial _)
      rwa [← init]
    change ∀ T, _ → M.obj (first M.initial _) ≤ M.obj T
    rwa [← init]
  have member : S.card ∈ M.cuts u :=
    mem_filter.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le (card_le_univ _)), by rw [← eq]; exact cut⟩
  refine ⟨some u,S.card,.inr ⟨u,event,rfl,member⟩,?_,?_,sweep_time M _ _ _⟩
  · change Model.Feasible _ _ (first (M.rightKey u) _)
    rwa [← eq]
  change ∀ T, _ → M.obj (first (M.rightKey u) _) ≤ M.obj T
  rwa [← eq]

section Storage

/-- Sequential merge sort retains its two halves and a merge buffer.
At a split allow eight record slots per item for these lists, the merge
stack and temporary copies, and four more for the call. Recursive calls
reuse the same workspace. -/
def sortSpace : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | n+2 => 8*(n+2) + 4 + max (sortSpace ((n+3)/2)) (sortSpace ((n+2)/2))
termination_by n => n
decreasing_by all_goals omega

theorem sort_space (n : ℕ) : sortSpace n ≤ 32*n := by
  induction n using sortSpace.induct with
  | case1 | case2 => simp [sortSpace]
  | case3 n hl hr =>
    rw [sortSpace]
    omega

/-- Positions, keys, mark bits and running sums share the same per-line
arrays across all events and the four chord orders. Even retaining every
local batch uses only a linear number of slots in the crossing-pair count. -/
def storage :=
  let n := Fintype.card I
  16*(n+1) + sortSpace n + 3*M.pairs.card + sortSpace M.pairs.card +
    ∑ u ∈ M.events, (6*(M.active u).card + 2*sortSpace (M.active u).card)

omit [IsStrictOrderedRing K] in
theorem sweep_space : storage M ≤ 224*(Fintype.card I)^2 + 16 := by
  have events : (∑ u ∈ M.events, (6*(M.active u).card + 2*sortSpace (M.active u).card))
      ≤ 70*(2*M.pairs.card) := by
    apply le_trans _ (Nat.mul_le_mul_left _ M.active_bound)
    rw [mul_sum]
    apply sum_le_sum
    intro u _
    linarith only [sort_space (M.active u).card]
  have le : Fintype.card I ≤ (Fintype.card I)^2 := Nat.le_self_pow (by decide) _
  unfold storage
  linarith only [sort_space (Fintype.card I),sort_space M.pairs.card,events,pair_count M,le,
    Nat.zero_le ((Fintype.card I)^2)]

end Storage
end Minlp.ConcaveCount.Work
