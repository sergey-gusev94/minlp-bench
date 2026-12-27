module

public import Minlp.ResourceBandWork

@[expose] public section

/-!
# Recognition, sorting and decoding on the original item labels

The finite type I indexes the input items. The weight and coefficient
functions are input tables. Derived tables of keys and ordered labels
are materialized once before the window computation, with constant-time
indexed access thereafter. Each finite sum counts a loop over the indicated
records. We charge for both successful and rejected tests.
-/

noncomputable section
namespace Minlp.ResourceBand
open Finset PatternEnumeration

structure Input (I : Type*) where
  weight : I → ℕ
  capacity : ℕ
  objective : Row I
  constant : ℚ
  square : ℚ

namespace Input
variable {I : Type*} (X : Input I)

def fee (i : I) := X.objective.linear i - X.square * (X.weight i)^2

/-- Insert a positive weight after comparing it with all existing keys. -/
def distinct : List I → Finset ℕ × ℕ
  | [] => (∅,1)
  | i::is =>
    let r := distinct is
    if X.weight i = 0 then (r.1,r.2+4)
    else (insert (X.weight i) r.1,r.2 + 3*r.1.card + 8)

private theorem distinct_mem (xs : List I) (v : ℕ) :
    v ∈ (X.distinct xs).1 ↔ v ≠ 0 ∧ ∃ i ∈ xs, X.weight i = v := by
  induction xs with
  | nil => simp [distinct]
  | cons i is ih =>
    rw [distinct]
    split
    · next zero =>
      simp only [ih,List.mem_cons]
      constructor
      · rintro ⟨ne,j,hj,eq⟩
        exact ⟨ne,j,.inr hj,eq⟩
      · rintro ⟨ne,j,rfl|hj,eq⟩
        · exact (ne (eq.symm.trans zero)).elim
        · exact ⟨ne,j,hj,eq⟩
    · next pos =>
      simp only [mem_insert,ih,List.mem_cons]
      constructor
      · rintro (rfl|⟨ne,j,hj,eq⟩)
        · exact ⟨pos,i,.inl rfl,rfl⟩
        · exact ⟨ne,j,.inr hj,eq⟩
      · rintro ⟨ne,j,rfl|hj,eq⟩
        · exact .inl eq.symm
        · exact .inr ⟨ne,j,hj,eq⟩

theorem distinct_time (xs : List I) :
    (X.distinct xs).1.card ≤ xs.length ∧
    (X.distinct xs).2 ≤ 3*xs.length^2+8*xs.length+1 := by
  induction xs with
  | nil => simp [distinct]
  | cons i is ih =>
    have h := card_insert_le (X.weight i) (X.distinct is).1
    rw [distinct,List.length_cons]
    split <;> dsimp only <;> constructor <;> nlinarith

variable [Fintype I]

def weights := X.distinct univ.toList

def keys := X.weights.1.toList.mergeSort (fun u v => decide (u ≤ v))

def v (k : ℕ) := X.keys[k]?.getD 0

def group (k : ℕ) := univ.filter (fun i => X.weight i = X.v k)

def cmp (i j : I) := decide (X.fee i ≤ X.fee j)

def order (k : ℕ) := (X.group k).toList.mergeSort X.cmp

def m (k : ℕ) := (X.order k).length

theorem keys_le : X.keys.length ≤ Fintype.card I := by
  simpa [keys,weights] using (X.distinct_time univ.toList).1

private theorem key_get {k : ℕ} (hk : k < X.keys.length) : X.v k = X.keys[k] := by
  simp [v,hk]

private theorem key_mem (v : ℕ) : v ∈ X.keys ↔ v ≠ 0 ∧ ∃ i, X.weight i = v := by
  simp [keys,weights,distinct_mem]

private theorem key_inj {k l : ℕ} (hk : k < X.keys.length) (hl : l < X.keys.length)
    (eq : X.v k = X.v l) : k = l := by
  have nodup : X.keys.Nodup := by simp [keys, Finset.nodup_toList]
  rw [X.key_get hk,X.key_get hl] at eq
  exact nodup.getElem_inj_iff.mp eq

theorem increasing {k l : ℕ} (kl : k < l) (hl : l < X.keys.length) : X.v k < X.v l := by
  have hk := kl.trans hl
  have ord : X.keys.Pairwise (· ≤ ·) := by
    simpa [keys] using List.pairwise_mergeSort (le := fun a b : ℕ => decide (a ≤ b))
      (by simp; exact fun _ _ _ => le_trans) (by simp; exact fun _ _ => le_total _ _)
      X.weights.1.toList
  refine lt_of_le_of_ne ?_ (fun eq => kl.ne (X.key_inj hk hl eq))
  rw [X.key_get hk,X.key_get hl]
  exact List.pairwise_iff_getElem.mp ord _ _ hk hl kl

private theorem key_info {k : ℕ} (hk : k < X.keys.length) :
    X.v k ≠ 0 ∧ ∃ i, X.weight i = X.v k :=
  (X.key_mem _).mp (X.key_get hk ▸ List.getElem_mem hk)

private theorem group_disjoint :
    ((range X.keys.length : Finset ℕ) : Set ℕ).PairwiseDisjoint X.group := by
  intro k hk l hl ne
  apply disjoint_left.mpr
  intro i hi hj
  exact ne (X.key_inj (mem_range.mp hk) (mem_range.mp hl)
    ((mem_filter.mp hi).2.symm.trans (mem_filter.mp hj).2))

private theorem group_size (k : ℕ) : X.m k = (X.group k).card := by simp [m,order]

theorem total_size : ∑ k ∈ range X.keys.length, X.m k ≤ Fintype.card I := by
  classical
  simp_rw [X.group_size]
  rw [← card_biUnion X.group_disjoint]
  exact card_le_univ _

theorem positive (k : ℕ) (hk : k < X.keys.length) : 0 < X.m k := by
  obtain ⟨_,i,hi⟩ := X.key_info hk
  rw [X.group_size]
  exact card_pos.mpr ⟨i,mem_filter.mpr ⟨mem_univ _,hi⟩⟩

variable [Inhabited I]

def item (k j : ℕ) := (X.order k)[j]?.getD default

def f (k j : ℕ) := X.fee (X.item k (min j (X.m k-1)))

private theorem item_get {k j : ℕ} (hj : j < X.m k) : X.item k j = (X.order k)[j] := by
  rw [item,List.getElem?_eq_getElem (show j < (X.order k).length from hj)]
  rfl

private theorem item_mem {k j : ℕ} (hj : j < X.m k) : X.item k j ∈ X.group k := by
  rw [X.item_get hj]
  have hm := List.getElem_mem (l := X.order k) hj
  simpa only [order,List.mem_mergeSort,Finset.mem_toList] using hm

private theorem item_inj (k : ℕ) : Set.InjOn (X.item k) ↑(range (X.m k)) := by
  intro i hi j hj eq
  have nodup : (X.order k).Nodup := by simp [order, Finset.nodup_toList]
  rw [X.item_get (mem_range.mp hi),X.item_get (mem_range.mp hj)] at eq
  exact nodup.getElem_inj_iff.mp eq

private theorem fee_at {k j : ℕ} (hj : j < X.m k) : X.f k j = X.fee (X.item k j) := by
  rw [f,min_eq_left (by omega)]

theorem sorted (k : ℕ) (hk : k < X.keys.length) : Monotone (X.f k) := by
  have pos := X.positive k hk
  have ord : (X.order k).Pairwise (fun x y => X.fee x ≤ X.fee y) := by
    simpa [order,cmp] using List.pairwise_mergeSort (le := X.cmp)
      (by simp [cmp]; exact fun _ _ _ => le_trans)
      (by simp [cmp]; exact fun _ _ => le_total _ _) (X.group k).toList
  intro i j hij
  have hi : min i (X.m k-1) < X.m k := by omega
  have hj : min j (X.m k-1) < X.m k := by omega
  unfold f
  rcases (min_le_min_right (X.m k-1) hij).eq_or_lt with eq|lt
  · rw [eq]
  · rw [X.item_get hi,X.item_get hj]
    exact List.pairwise_iff_getElem.mp ord _ _ hi hj lt

variable [DecidableEq I]

def Accepted := 0 < X.square ∧ 0 < X.v 0 ∧
  (∀ i j, i ≠ j → X.objective.q i j = 2 * X.square * X.weight i * X.weight j) ∧
  ∀ k < X.keys.length, X.v k = X.v 0 + ∑ i ∈ range k, X.m i * X.v i

def zeros := univ.filter (fun i => X.weight i = 0)

def bestZeros := X.zeros.filter (fun i => X.fee i < 0)

def model (h : X.Accepted) : Model :=
  ⟨X.keys.length, X.m, X.v 0, X.v, X.f, X.capacity, X.square,
    X.constant + ∑ i ∈ X.bestZeros, X.fee i,
    h.2.1, h.1, h.2.2.2, X.sorted⟩

def levels (z : Model.Selection) (k : ℕ) := (z k).image (X.item k)

def decode (z : Model.Selection) (u : Finset I) :=
  (range X.keys.length).biUnion (X.levels z) ∪ u

def encode (s : Finset I) : Model.Selection :=
  fun k => (range (X.m k)).filter (fun j => X.item k j ∈ s)

def Valid (z : Model.Selection) := ∀ k < X.keys.length, z k ⊆ range (X.m k)

theorem encode_valid (s : Finset I) : X.Valid (X.encode s) := fun _ _ => filter_subset _ _

private theorem level_subset {z : Model.Selection} (hz : X.Valid z)
    {k : ℕ} (hk : k < X.keys.length) : X.levels z k ⊆ X.group k := by
  intro i hi
  obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
  exact X.item_mem (mem_range.mp (hz k hk hj))

theorem decode_encode (s : Finset I) : X.decode (X.encode s) (s ∩ X.zeros) = s := by
  ext i
  constructor
  · intro hi
    rcases mem_union.mp hi with h|h
    · obtain ⟨k,_,h⟩ := mem_biUnion.mp h
      obtain ⟨j,hj,rfl⟩ := mem_image.mp h
      exact (mem_filter.mp hj).2
    · exact (mem_inter.mp h).1
  · intro hi
    by_cases zero : X.weight i = 0
    · exact mem_union_right _ (mem_inter.mpr ⟨hi,mem_filter.mpr ⟨mem_univ _,zero⟩⟩)
    have key := (X.key_mem _).mpr ⟨zero,i,rfl⟩
    obtain ⟨k,hk,eq⟩ := List.mem_iff_getElem.mp key
    have same : X.weight i = X.v k := (X.key_get hk |>.trans eq).symm
    have mem : i ∈ X.order k := by simp [order,group,same]
    obtain ⟨j,hj,eq⟩ := List.mem_iff_getElem.mp mem
    have id : X.item k j = i := (X.item_get hj).trans eq
    exact mem_union_left _ (mem_biUnion.mpr ⟨k,mem_range.mpr hk,mem_image.mpr
      ⟨j,mem_filter.mpr ⟨mem_range.mpr hj,id.symm ▸ hi⟩,id⟩⟩)

private theorem sum_decode {R : Type*} [AddCommMonoid R] (p : I → R)
    {z : Model.Selection} {u : Finset I} (hz : X.Valid z) (hu : u ⊆ X.zeros) :
    ∑ i ∈ X.decode z u, p i =
      (∑ k ∈ range X.keys.length, ∑ j ∈ z k, p (X.item k j)) + ∑ i ∈ u, p i := by
  have pair : (↑(range X.keys.length) : Set ℕ).PairwiseDisjoint (X.levels z) := by
    intro k hk l hl ne
    exact (X.group_disjoint hk hl ne).mono (X.level_subset hz (mem_range.mp hk))
      (X.level_subset hz (mem_range.mp hl))
  have separate : Disjoint ((range X.keys.length).biUnion (X.levels z)) u := by
    apply disjoint_left.mpr
    intro i hi hj
    obtain ⟨k,hk,hi⟩ := mem_biUnion.mp hi
    have same := (mem_filter.mp (X.level_subset hz (mem_range.mp hk) hi)).2
    exact (X.key_info (mem_range.mp hk)).1 (same.symm.trans (mem_filter.mp (hu hj)).2)
  rw [decode,sum_union separate,sum_biUnion pair]
  congr 1
  exact sum_congr rfl fun k hk => sum_image ((X.item_inj k).mono (hz k (mem_range.mp hk)))

theorem weight_decode (h : X.Accepted) {z : Model.Selection} {u : Finset I}
    (hz : X.Valid z) (hu : u ⊆ X.zeros) :
    ∑ i ∈ X.decode z u, X.weight i = (X.model h).resource z := by
  rw [X.sum_decode X.weight hz hu, sum_eq_zero (s := u)
    (fun i hi => (mem_filter.mp (hu hi)).2), add_zero]
  refine sum_congr rfl fun k hk => ?_
  have same : ∀ j ∈ z k, X.weight (X.item k j) = X.v k := by
    intro j hj
    exact (mem_filter.mp (X.item_mem (mem_range.mp (hz k (mem_range.mp hk) hj)))).2
  rw [sum_congr rfl same, sum_const, smul_eq_mul]
  rfl

theorem value_decode (h : X.Accepted) {z : Model.Selection} {u : Finset I}
    (hz : X.Valid z) (hu : u ⊆ X.zeros) :
    X.constant + X.objective.value (X.decode z u) + (∑ i ∈ X.bestZeros, X.fee i) =
      (X.model h).objective z + ∑ i ∈ u, X.fee i := by
  have repr := (square_iff X.objective (fun i => X.weight i) X.fee X.square).mpr
    ⟨fun _ => rfl, h.2.2.1⟩
  have same : (∑ k ∈ range X.keys.length, ∑ j ∈ z k, X.fee (X.item k j)) =
      ∑ k ∈ range X.keys.length, ∑ j ∈ z k, X.f k j := by
    exact sum_congr rfl fun k hk => sum_congr rfl fun j hj =>
      (X.fee_at (mem_range.mp (hz k (mem_range.mp hk) hj))).symm
  rw [repr,X.sum_decode X.fee hz hu,same,← Nat.cast_sum,X.weight_decode h hz hu,
    Model.objective]
  simp only [model]
  ring

theorem optimum (h : X.Accepted) {q : ℕ} (got : (X.model h).solve.1 = some q) :
    let s := X.decode ((X.model h).canonical q) X.bestZeros
    (∑ i ∈ s, X.weight i) ≤ X.capacity ∧
    ∀ t, (∑ i ∈ t, X.weight i) ≤ X.capacity →
      X.constant + X.objective.value s ≤ X.constant + X.objective.value t := by
  have sol := (X.model h).solve_spec X.positive
  rw [got] at sol
  obtain ⟨feas,sub,_,least⟩ := (X.model h).optimal_with_zeros X.fee X.zeros
    (fun _ _ => True) sol trivial
  dsimp only
  rw [bestZeros,X.weight_decode h feas.1 sub]
  refine ⟨feas.2, fun t ht => ?_⟩
  have hz := X.encode_valid t
  have hu : t ∩ X.zeros ⊆ X.zeros := inter_subset_right
  rw [← X.decode_encode t,X.weight_decode h hz hu] at ht
  have cmp := least _ _ ⟨hz,ht⟩ hu trivial
  rw [← X.value_decode h feas.1 sub,← X.value_decode h hz hu,X.decode_encode] at cmp
  exact le_of_add_le_add_right cmp

/-- A loop with no early exit. Each test supplies its own charge. -/
def checkAll {α : Type*} (test : α → Bool × ℕ) : List α → Bool × ℕ
  | [] => (true,1)
  | i::is =>
    let a := test i
    let b := checkAll test is
    (a.1 && b.1, a.2 + b.2 + 4)

private theorem checkAll_iff {α : Type*} (test : α → Bool × ℕ) (xs : List α) :
    (checkAll test xs).1 ↔ ∀ i ∈ xs, (test i).1 := by
  induction xs with
  | nil => simp [checkAll]
  | cons i is ih => simp [checkAll,ih]

private theorem checkAll_time {α : Type*} (test : α → Bool × ℕ) (xs : List α)
    {b : ℕ} (h : ∀ i ∈ xs, (test i).2 ≤ b) :
    (checkAll test xs).2 ≤ (b+4)*xs.length+1 := by
  induction xs with
  | nil => simp [checkAll]
  | cons i is ih =>
    have := ih (fun j hj => h _ (List.mem_cons_of_mem _ hj))
    have := h i List.mem_cons_self
    rw [checkAll,List.length_cons,Nat.mul_succ]
    dsimp only
    omega

/-- The pair test includes zero weights. The density test evaluates
the prefix in the definition directly. All pairs and prefixes together
take quadratic time. -/
def pairs (i j : I) : Bool × ℕ :=
  (decide (i ≠ j → X.objective.q i j = 2 * X.square * X.weight i * X.weight j),12)

def density (k : ℕ) : Bool × ℕ :=
  (decide (X.v k = X.v 0 + ∑ i ∈ range k, X.m i * X.v i),6*k+8)

def gate : Bool × ℕ :=
  let a := checkAll (fun i => checkAll (X.pairs i) univ.toList) univ.toList
  let b := checkAll X.density (List.range X.keys.length)
  (decide (0 < X.square) && decide (0 < X.v 0) && a.1 && b.1,a.2+b.2+8)

omit [Inhabited I] in
theorem gate_iff : X.gate.1 ↔ X.Accepted := by
  simp [gate,checkAll_iff,pairs,density,Accepted,and_assoc,imp_iff_not_or]

omit [Inhabited I] in
theorem gate_time : X.gate.2 ≤ 22 * (Fintype.card I)^2 + 17 * Fintype.card I + 10 := by
  let n := Fintype.card I
  have tests : ∀ i, (checkAll (X.pairs i) univ.toList).2 ≤ 16*n+1 := by
    intro i
    simpa [n] using checkAll_time (X.pairs i) univ.toList (b := 12) (fun _ _ => le_rfl)
  have rows := checkAll_time (fun i => checkAll (X.pairs i) univ.toList)
    univ.toList (fun i _ => tests i)
  have prefixes := checkAll_time X.density (List.range X.keys.length) (b := 6*n+8)
    (fun k hk => by
      have h := (List.mem_range.mp hk).le.trans X.keys_le
      change 6*k+8 ≤ 6*Fintype.card I+8
      omega)
  simp only [List.length_range, length_toList,card_univ] at rows prefixes
  have pf := prefixes.trans (Nat.add_le_add_right (Nat.mul_le_mul_left _ X.keys_le) _)
  unfold gate
  dsimp only [n] at *
  nlinarith only [rows,pf]

def sortFees (k : ℕ) := MergeWork.time X.cmp (X.group k).toList 3

omit [Inhabited I] [DecidableEq I] in
theorem fee_sort_time :
    ∑ k ∈ range X.keys.length, X.sortFees k ≤
      15*(Fintype.card I * Nat.clog 2 (Fintype.card I)) + 3*Fintype.card I := by
  let n := Fintype.card I
  have single (k : ℕ) : X.sortFees k ≤ 15 * (X.m k * Nat.clog 2 n) + 2*X.m k + 1 := by
    have h := MergeWork.time_le X.cmp (X.group k).toList 3
    rw [length_toList,← X.group_size] at h
    have small : X.m k ≤ n := (X.group_size k).trans_le (card_le_univ _)
    exact h.trans (Nat.add_le_add_right (Nat.add_le_add_right
      (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.clog_mono_right _ small))) _) _)
  apply le_trans (sum_le_sum (fun k _ => single k))
  rw [sum_add_distrib,sum_add_distrib,← mul_sum,← sum_mul,← mul_sum,sum_const,card_range,
    smul_eq_mul,mul_one]
  have := Nat.mul_le_mul_right (Nat.clog 2 n) X.total_size
  have := X.keys_le
  have := X.total_size
  dsimp only [n] at *
  omega

/-- Store a fee and mark the desired zero-weight items in one input
traversal. Sort the keys, then filter the original labels once per key,
sort each group by fee and store its ordered array and size. -/
def prepare :=
  X.weights.2 + MergeWork.time (fun u v => decide (u ≤ v)) X.weights.1.toList 1 +
    24*Fintype.card I + 8 +
    ∑ k ∈ range X.keys.length, (6*Fintype.card I + 4*X.m k + 8 + X.sortFees k)

omit [Inhabited I] [DecidableEq I] in
theorem prepare_time : X.prepare ≤ 37 * (Fintype.card I)^2 + 49 * Fintype.card I + 10 := by
  let n := Fintype.card I
  have input : X.weights.2 ≤ 3*n^2 + 8*n+1 := by
    simpa [weights,n] using (X.distinct_time univ.toList).2
  have count : X.weights.1.toList.length ≤ n := by
    simpa [keys,n] using X.keys_le
  have sort := MergeWork.time_le (fun u v => decide (u ≤ v)) X.weights.1.toList 1
  have logBound : Nat.clog 2 n ≤ n := Nat.clog_le_of_le_pow Nat.lt_two_pow_self.le
  have keysBound := Nat.mul_le_mul count ((Nat.clog_mono_right 2 count).trans logBound)
  have feesBound := Nat.mul_le_mul_left n logBound
  have fees := X.fee_sort_time
  have sizes := X.total_size
  have groups := X.keys_le
  have loops := Nat.mul_le_mul_right (6*n) groups
  unfold prepare
  simp only [sum_add_distrib,sum_const,card_range,smul_eq_mul,← mul_sum]
  dsimp only [n] at *
  nlinarith only [input,count,sort,keysBound,feesBound,fees,sizes,groups,loops]

/-- Output the selected labels, using the normalized weights as place
values and writing the selected prefixes in the original coordinates. -/
def output (h : X.Accepted) (q : ℕ) : Finset I × ℕ :=
  let c := (X.model h).countAt q
  (X.decode (fun k => range (c k)) X.bestZeros,
    5*Fintype.card I + 3 + ∑ k ∈ range X.keys.length, (16 + 6*c k))

theorem output_eq (h : X.Accepted) (q : ℕ) :
    (X.output h q).1 = X.decode ((X.model h).canonical q) X.bestZeros := by
  unfold output decode
  dsimp only
  congr 1
  apply biUnion_congr rfl
  intro k hk
  simp only [levels,Model.canonical,(X.model h).countAt_eq q k (mem_range.mp hk)]

/-- The score includes the absorbed zero-weight fees. For every retained
index it agrees with the original objective on the decoded point. -/
theorem score_correct (h : X.Accepted) {q : ℕ} (hq : q ≤ (X.model h).Q) :
    X.constant + X.objective.value (X.output h q).1 = ((X.model h).score q).1 := by
  obtain ⟨feas,val⟩ := (X.model h).lift hq
  have eq := X.value_decode h feas.1 (show X.bestZeros ⊆ X.zeros from filter_subset _ _)
  rw [val] at eq
  rw [X.output_eq,Model.score_eq]
  exact add_right_cancel eq

theorem output_time (h : X.Accepted) (q : ℕ) :
    (X.output h q).2 ≤ 27 * Fintype.card I + 3 := by
  have score := (X.model h).score_time q
  have := X.total_size
  have := X.keys_le
  simp only [output,Model.score,Model.size,model] at *
  omega

/-- Run the recognition tests and solve the accepted model. The final
external row check is separate. -/
def run : Option (Finset I) × ℕ :=
  let w := X.prepare + X.gate.2 + 4
  if h : X.gate.1 then
    let ok := X.gate_iff.mp h
    let a := (X.model ok).solve
    match a.1 with
    | none => (none,w+a.2+2)
    | some q =>
      let t := X.output ok q
      (some t.1,w+a.2+t.2+4)
  else (none,w)

theorem run_optimal {s : Finset I} (got : X.run.1 = some s) :
    (∑ i ∈ s, X.weight i) ≤ X.capacity ∧
    ∀ t, (∑ i ∈ t, X.weight i) ≤ X.capacity →
      X.constant + X.objective.value s ≤ X.constant + X.objective.value t := by
  unfold run at got
  dsimp only at got
  split at got
  · next h =>
    split at got
    · contradiction
    · next q sol =>
      have eq := Option.some.inj got
      rw [← eq,X.output_eq]
      exact X.optimum (X.gate_iff.mp h) sol
  · contradiction

theorem run_time :
    X.run.2 ≤ 59 * (Fintype.card I)^2 + 284 * Fintype.card I + 180 := by
  have prep := X.prepare_time
  have test := X.gate_time
  unfold run
  dsimp only
  split
  · next h =>
    have solve := (X.model (X.gate_iff.mp h)).solve_time
    have size : (X.model (X.gate_iff.mp h)).size ≤ Fintype.card I := X.total_size
    have len : (X.model (X.gate_iff.mp h)).n ≤ Fintype.card I := X.keys_le
    split
    · dsimp only; omega
    · next q _ =>
      have := X.output_time (X.gate_iff.mp h) q
      dsimp only
      omega
  · dsimp only; omega

/-- The two mathematical causes of refusal before the final row test. -/
theorem refusal :
    X.run.1 = none ↔ ¬X.Accepted ∨
      ∃ h : X.Accepted, (X.model h).candidates.1 + 2 < (X.model h).candidates.2 := by
  unfold run
  dsimp only
  split
  · next h =>
    have ok := X.gate_iff.mp h
    have sol := (X.model ok).solve_spec X.positive
    split
    · next eq =>
      rw [eq] at sol
      exact iff_of_true rfl (.inr ⟨ok,sol⟩)
    · next q eq =>
      have short : (X.model ok).candidates.2 ≤ (X.model ok).candidates.1 + 2 := by
        unfold Model.solve at eq
        dsimp only at eq
        rw [(X.model ok).narrow_eq X.positive] at eq
        split at eq
        · assumption
        · contradiction
      refine iff_of_false (by simp) ?_
      rintro (bad|⟨_,wide⟩)
      · exact bad ok
      · exact short.not_gt wide
  · next h => exact iff_of_true rfl (.inl (mt X.gate_iff.mpr h))

/-- A row evaluator returns its Boolean answer and its own work. The
objective is evaluated from the original linear and unordered pair
coefficients, with one loop over the chosen items and one over their
unordered pairs. -/
def verify (rows : List (Finset I → Bool × ℕ)) (s : Finset I) : Option ℚ × ℕ :=
  let a := checkAll (fun r => r s) rows
  let v := X.constant + X.objective.value s
  (if a.1 then some v else none, a.2 + 6*s.card + 6*(s.powersetCard 2).card + 8)

omit [Inhabited I] [Fintype I] [DecidableEq I] in
theorem verify_time (rows : List (Finset I → Bool × ℕ)) (s : Finset I) :
    (X.verify rows s).2 = (rows.map (fun r => (r s).2)).sum +
      4*rows.length + 6*s.card + 6*(s.powersetCard 2).card + 9 := by
  have charge : (checkAll (fun r => r s) rows).2 =
      (rows.map (fun r => (r s).2)).sum + 4*rows.length + 1 := by
    induction rows with
    | nil => simp [checkAll]
    | cons r rows ih =>
      simp only [checkAll,List.map_cons,List.sum_cons,List.length_cons]
      omega
  simp only [verify,charge]
  omega

theorem verified_optimal {rows : List (Finset I → Bool × ℕ)} {s : Finset I} {v : ℚ}
    (got : X.run.1 = some s) (pass : (X.verify rows s).1 = some v) :
    (∑ i ∈ s, X.weight i) ≤ X.capacity ∧ (∀ r ∈ rows, (r s).1) ∧
    X.constant + X.objective.value s = v ∧
    ∀ t, (∑ i ∈ t, X.weight i) ≤ X.capacity → (∀ r ∈ rows, (r t).1) →
      v ≤ X.constant + X.objective.value t := by
  obtain ⟨feas,least⟩ := X.run_optimal got
  simp only [verify] at pass
  split at pass
  · next all =>
    have eq := Option.some.inj pass
    exact ⟨feas,(checkAll_iff _ _).mp all,eq,fun t ht _ => eq ▸ least t ht⟩
  · contradiction

omit [Inhabited I] [Fintype I] [DecidableEq I] in
/-- Rounding the upper side after positive exact scaling preserves every
binary choice, whether or not the integral weights are coprime. -/
theorem floor_capacity (u : I → ℚ) (scale B : ℚ) (hp : 0 < scale) (hb : 0 ≤ B)
    (hw : ∀ i, (X.weight i : ℚ) = scale * u i) (s : Finset I) :
    (∑ i ∈ s, X.weight i) ≤ ⌊scale * B⌋₊ ↔ ∑ i ∈ s, u i ≤ B := by
  rw [Nat.le_floor_iff (mul_nonneg hp.le hb), Nat.cast_sum]
  simp_rw [hw]
  rw [← mul_sum,mul_le_mul_iff_right₀ hp]

end Input

section Inference

variable {I : Type*} [Fintype I] [DecidableEq I] (w : I → ℕ) (g : Row I)

/-- A single positive pair fixes the curvature. With fewer than two
positive weights there is no such restriction, so try one. The full
coefficient check still applies in both cases. -/
def propose : ℚ × ℕ :=
  let xs := (univ.filter (fun i => 0 < w i)).toList
  match xs with
  | i::j::_ => (g.q i j / (2 * (w i : ℚ) * w j),6*Fintype.card I + 12)
  | _ => (1,6*Fintype.card I + 4)

/-- When a square representation exists, the proposal always finds
one, including objectives with no cross terms. -/
theorem proposal_iff :
    (0 < (propose w g).1 ∧ ∀ i j, i ≠ j →
      g.q i j = 2 * (propose w g).1 * w i * w j) ↔
    ∃ a : ℚ, 0 < a ∧ ∃ p : I → ℚ, ∀ s,
      g.value s = (∑ i ∈ s, p i) + a * (∑ i ∈ s, (w i : ℚ)) ^ 2 := by
  constructor
  · rintro ⟨pos,pairs⟩
    refine ⟨_,pos,fun i => g.linear i - (propose w g).1 * (w i : ℚ)^2,?_⟩
    exact (square_iff g _ _ _).mpr ⟨fun _ => rfl,pairs⟩
  · rintro ⟨a,ha,p,hp⟩
    have pairs := ((square_iff g _ p a).mp hp).2
    let xs := (univ.filter (fun i => 0 < w i)).toList
    have mem (i) : i ∈ xs ↔ 0 < w i := by simp [xs]
    have nd : xs.Nodup := nodup_toList _
    have small (len : xs.length ≤ 1) : ∀ i j, i ≠ j → g.q i j = 2*(1:ℚ)*w i*w j := by
      intro i j ne
      rw [pairs i j ne]
      by_cases hi : w i = 0
      · simp [hi]
      by_cases hj : w j = 0
      · simp [hj]
      have hi' := (mem i).mpr (Nat.pos_of_ne_zero hi)
      have hj' := (mem j).mpr (Nat.pos_of_ne_zero hj)
      obtain ⟨k,hk,ei⟩ := List.mem_iff_getElem.mp hi'
      obtain ⟨l,hl,ej⟩ := List.mem_iff_getElem.mp hj'
      have eq : k = l := by omega
      subst l
      exact (ne (ei.symm.trans ej)).elim
    unfold propose
    dsimp only
    split
    · next i j is h =>
      change xs = i::j::is at h
      have hi := (mem i).mp (by simp [h])
      have hj := (mem j).mp (by simp [h])
      rw [h] at nd
      have ne : i ≠ j := fun e => (List.nodup_cons.mp nd).1 (by simp [e])
      have eq : g.q i j / (2 * (w i : ℚ) * w j) = a := by
        rw [div_eq_iff (by positivity),pairs _ _ ne]
        ring
      dsimp only
      rw [eq]
      exact ⟨ha,pairs⟩
    · next h =>
      refine ⟨one_pos,small ?_⟩
      cases eq : xs with
      | nil => simp
      | cons i is =>
        cases is with
        | nil => simp
        | cons j js => exact (h i j js eq).elim

variable (C : ℕ) (D : ℚ)

/-- No curvature parameter is needed at entry. -/
def inferred : Input I := ⟨w,C,g,D,(propose w g).1⟩

theorem recognition_iff :
    (inferred w g C D).gate.1 ↔
      let X := inferred w g C D
      (∃ a : ℚ, 0 < a ∧ ∃ p : I → ℚ, ∀ s,
        g.value s = (∑ i ∈ s, p i) + a * (∑ i ∈ s, (w i : ℚ)) ^ 2) ∧
      0 < X.v 0 ∧ ∀ k < X.keys.length, X.v k = X.v 0 + ∑ i ∈ range k, X.m i * X.v i := by
  rw [Input.gate_iff,← proposal_iff w g]
  unfold Input.Accepted inferred
  dsimp only
  tauto

variable [Inhabited I]

/-- Infer the curvature, check the full objective and density, then
attempt the two-pass solve. -/
def search : Option (Finset I) × ℕ :=
  let r := (inferred w g C D).run
  (r.1, (propose w g).2 + r.2)

theorem search_time :
    (search w g C D).2 ≤ 59 * (Fintype.card I)^2 + 290 * Fintype.card I + 192 := by
  have := (inferred w g C D).run_time
  have cost : (propose w g).2 ≤ 6*Fintype.card I + 12 := by
    unfold propose
    dsimp only
    split <;> dsimp only <;> omega
  simp only [search]
  omega

theorem search_optimal {s : Finset I} (got : (search w g C D).1 = some s) :
    (∑ i ∈ s, w i) ≤ C ∧ ∀ t, (∑ i ∈ t, w i) ≤ C →
      D + g.value s ≤ D + g.value t :=
  (inferred w g C D).run_optimal got

end Inference
end Minlp.ResourceBand
