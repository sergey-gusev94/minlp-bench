module

public import Minlp.ProvenCardinalityCore
public import Minlp.MergeWork

@[expose] public section

/-!
# Work of residual cover search and enumeration

Count scalar arithmetic and comparisons, with indexed tables for residuals,
membership flags and scores. Sets and lists describe the indices visited.
There is no charge for proof terms or for encoding rational numbers.
-/

noncomputable section
open scoped Classical
open Finset
namespace Minlp.CardinalityCore.Work

variable {ι : Type*} [DecidableEq ι]

section Enumeration

variable (U C : Finset ι) (c : ℚ) (l p : ι → ℚ) (q : ι → ι → ℚ) (k : ℕ)

/-- Each row computes the shifted linear term and accumulates the residuals
incident with the selected cover vertices. Internal pairs in the branch
constant are visited in both orientations. -/
def rows (A B : Finset ι) : ℕ :=
  ∑ _i ∈ A, (7 + ∑ _j ∈ B, 2)

/-- Use one score table, sort its indices, and accumulate the prefix.
The constant charge includes doubling c, halving the internal sum, adding
the separate sums and comparing against the incumbent. -/
def branchRun (B : Finset ι) : (Finset ι × ℚ) × ℕ :=
  let A := U \ C
  let v := score l p q k B
  let cmp := fun i j => decide (v i ≤ v j)
  let take := (A.toList.mergeSort cmp).take (k - B.card)
  ((B ∪ take.toFinset, base c l p q k B + (take.map v).sum),
    rows B B + rows A B + MergeWork.time cmp A.toList 1 + 3*take.length + 8)

theorem branch_run (B : Finset ι) :
    (branchRun U C c l p q k B).1 =
      (B ∪ fill U C l p q k B, branchValue U C c l p q k B) := by
  let A := U \ C
  let cmp := fun i j => decide (score l p q k B i ≤ score l p q k B j)
  have uniq := (List.mergeSort_perm A.toList cmp).symm.nodup A.nodup_toList
  exact Prod.ext rfl (congrArg (base c l p q k B + ·)
    (List.sum_toFinset (score l p q k B) (uniq.sublist (List.take_sublist (k-B.card) _))).symm)

omit [DecidableEq ι] in
private theorem row_bound {A B : Finset ι} (h : A ⊆ U) (hb : B ⊆ C) :
    rows A B ≤ U.card * (7 + C.card*2) := by
  simp only [rows, sum_const, smul_eq_mul]
  exact Nat.mul_le_mul (card_le_card h) (Nat.add_le_add_left
    (Nat.mul_le_mul_right _ (card_le_card hb)) _)

theorem branch_time {B : Finset ι} (sub : C ⊆ U) (hb : B ⊆ C) :
    (branchRun U C c l p q k B).2 ≤ 4*U.card*C.card +
      13*U.card*Nat.clog 2 U.card + 19*U.card + 9 := by
  let A := U \ C
  let cmp := fun i j => decide (score l p q k B i ≤ score l p q k B j)
  have m : A.card ≤ U.card := card_le_card sdiff_subset
  have size : ((A.toList.mergeSort cmp).take (k - B.card)).length ≤ U.card := by
    rw [List.length_take, (List.mergeSort_perm _ _).length_eq, length_toList]
    exact (min_le_right _ _).trans m
  have sort := MergeWork.time_le cmp A.toList 1
  rw [length_toList] at sort
  have depth := Nat.mul_le_mul m (Nat.clog_mono_right 2 m)
  change rows B B + rows A B + MergeWork.time cmp A.toList 1 +
    3*((A.toList.mergeSort cmp).take (k-B.card)).length + 8 ≤ _
  linarith only [row_bound U C (hb.trans sub) hb, row_bound U C (show A ⊆ U from sdiff_subset) hb,
    sort, size, depth, m]

/-- Visit every bit pattern for the cover, counting its ones and testing
both bounds on the remaining count. Only feasible patterns are scored. -/
def enumerationTime : ℕ :=
  (∑ _B ∈ C.powerset, (2*C.card + 4)) +
    ∑ B ∈ branches U C k, (branchRun U C c l p q k B).2

theorem enumeration_time (size : 2 ≤ U.card) (sub : C ⊆ U) :
    enumerationTime U C c l p q k ≤
      2^C.card * (50*(U.card*C.card + U.card*Nat.clog 2 U.card)) := by
  have log : 0 < Nat.clog 2 U.card := by
    by_contra! h
    have pow := Nat.le_pow_clog (by decide : 1 < 2) U.card
    rw [Nat.eq_zero_of_le_zero h,pow_zero] at pow
    omega
  have h := sum_le_card_nsmul (branches U C k) (fun B => (branchRun U C c l p q k B).2)
    _ (fun B hB => branch_time U C c l p q k sub (mem_powerset.mp (mem_filter.mp hB).1))
  rw [smul_eq_mul] at h
  unfold enumerationTime
  rw [sum_const, smul_eq_mul, card_powerset]
  apply (Nat.add_le_add_left (h.trans (Nat.mul_le_mul_right _ (branch_count U C k))) _).trans
  rw [← Nat.mul_add]
  apply Nat.mul_le_mul_left
  linarith only [Nat.le_mul_of_pos_right U.card log, card_le_card sub, size,
    Nat.zero_le (U.card*C.card)]

end Enumeration

section Matching

variable (q : ι → ι → ℚ) (p : ι → ℚ)

def free (C : Finset ι) (e : ι × ι) : Prop :=
  e.1 ∉ C ∧ e.2 ∉ C ∧ residual q p e.1 e.2 ≠ 0

/-- Scan the ordered pairs once. Test the two flags and the table entry.
A hit also sets two flags, records the edge and increments the size. -/
def greedy : List (ι × ι) → Finset ι → Finset (ι × ι) × ℕ
  | [], _ => (∅, 0)
  | e :: es, C =>
    if free q p C e then
      let t := greedy es (insert e.1 (insert e.2 C))
      (insert e t.1, t.2 + 9)
    else
      let t := greedy es C
      (t.1, t.2 + 5)

private def ends (e : ι × ι) := ({e.1,e.2} : Finset ι)

private structure GreedySpec (es : List (ι × ι)) (C : Finset ι)
    (r : Finset (ι × ι) × ℕ) : Prop where
  edges : ∀ f ∈ r.1, f ∈ es ∧ free q p C f
  disj : Set.PairwiseDisjoint (↑r.1 : Set (ι × ι)) ends
  maximal : ∀ f ∈ es, free q p C f → ∃ e ∈ r.1, ¬ Disjoint (ends e) (ends f)
  time : r.2 ≤ 9*es.length

private theorem greedy_spec (es : List (ι × ι)) (C : Finset ι) :
    GreedySpec q p es C (greedy q p es C) := by
  induction es generalizing C with
  | nil =>
    refine ⟨by simp [greedy], ?_, by simp, by simp [greedy]⟩
    intro a ha
    simp [greedy] at ha
  | cons e es ih =>
    rw [greedy]
    split
    next hit =>
      let D := insert e.1 (insert e.2 C)
      let M := (greedy q p es D).1
      have tail := ih D
      have away (f) (hf : f ∈ M) : Disjoint (ends e) (ends f) := by
        obtain ⟨_,h₁,h₂,_⟩ := tail.edges f hf
        simp only [D,mem_insert,not_or] at h₁ h₂
        simp [ends, h₁.1, h₁.2.1, h₂.1, h₂.2.1]
      refine ⟨?_,?_,?_,?_⟩
      · intro f hf
        rcases mem_insert.mp hf with rfl | h
        · exact ⟨List.mem_cons_self,hit⟩
        obtain ⟨mem,h₁,h₂,val⟩ := tail.edges f h
        simp only [D,mem_insert,not_or] at h₁ h₂
        exact ⟨List.mem_cons_of_mem _ mem,h₁.2.2,h₂.2.2,val⟩
      · intro a ha b hb ne
        rcases mem_insert.mp ha with rfl | ha <;> rcases mem_insert.mp hb with rfl | hb
        · exact (ne rfl).elim
        · exact away b hb
        · exact (away a ha).symm
        · exact tail.disj ha hb ne
      · intro f hf h
        by_cases d : Disjoint (ends e) (ends f)
        · have first : f ≠ e := by
            rintro rfl
            exact disjoint_left.mp d (mem_insert_self ..) (mem_insert_self ..)
          have next : free q p D f := by
            have h₁ := disjoint_right.mp d (show f.1 ∈ ends f from mem_insert_self ..)
            have h₂ := disjoint_right.mp d (show f.2 ∈ ends f by simp [ends])
            simp only [ends,mem_insert,mem_singleton,not_or] at h₁ h₂
            simp [free, D, h₁.1,h₁.2,h₂.1,h₂.2,h.1,h.2.1,h.2.2]
          obtain ⟨a,ha,bad⟩ := tail.maximal f ((List.mem_cons.mp hf).resolve_left first) next
          exact ⟨a,mem_insert_of_mem ha,bad⟩
        · exact ⟨e,mem_insert_self ..,d⟩
      · change (greedy q p es D).2 + 9 ≤ _
        rw [List.length_cons,Nat.mul_succ]
        exact Nat.add_le_add_right tail.time _
    next miss =>
      have tail := ih C
      refine ⟨?_,tail.disj,?_,?_⟩
      · intro f hf
        exact ⟨List.mem_cons_of_mem _ (tail.edges f hf).1,(tail.edges f hf).2⟩
      · intro f hf h
        rcases List.mem_cons.mp hf with rfl | hf
        · exact (miss h).elim
        exact tail.maximal f hf h
      · change (greedy q p es C).2 + 5 ≤ _
        rw [List.length_cons,Nat.mul_succ]
        exact Nat.add_le_add tail.time (by decide)

def matching (U C : Finset ι) := greedy q p (U ×ˢ U).toList C

/-- An empty matching certifies a cover. Otherwise any of its pairs can
be used for branching and its size bounds the number of new vertices. -/
theorem matching_spec (U C : Finset ι) :
    let r := matching q p U C
    (∀ e ∈ r.1, Uncovered U C q p e) ∧
      (¬r.1.Nonempty → Covers U C q p) ∧
      (∀ D, Covers U D q p → r.1.card ≤ (D \ C).card) ∧
      r.2 ≤ 9*U.card^2 := by
  have ok := greedy_spec q p (U ×ˢ U).toList C
  have edges : ∀ e ∈ (matching q p U C).1, Uncovered U C q p e := by
    intro e he
    obtain ⟨mem,ha,hb,v⟩ := ok.edges e he
    have hu := mem_product.mp (mem_toList.mp mem)
    exact ⟨mem_sdiff.mpr ⟨hu.1,ha⟩,mem_sdiff.mpr ⟨hu.2,hb⟩,v⟩
  refine ⟨edges,?_,fun _ h => matching_bound _ edges ok.disj h,?_⟩
  · intro empty
    by_contra no
    obtain ⟨e,ha,hb,v⟩ := uncovered_pair no
    obtain ⟨a,mem,_⟩ := ok.maximal e (mem_toList.mpr (mem_product.mpr
      ⟨sdiff_subset ha,sdiff_subset hb⟩)) ⟨(mem_sdiff.mp ha).2,(mem_sdiff.mp hb).2,v⟩
    exact empty ⟨a,mem⟩
  · simpa [matching, sq] using ok.time

end Matching

section Search

variable (U : Finset ι) (q : ι → ι → ℚ) (p : ι → ℚ)

def first {M : Finset (ι × ι)} (h : M.Nonempty) : ι × ι :=
  M.toList.head (by simpa using h.ne_empty)

omit [DecidableEq ι] in
private theorem first_mem {M : Finset (ι × ι)} (h : M.Nonempty) : first h ∈ M :=
  mem_toList.mp (List.head_mem _)

/-- Rebuild the matching on unmarked vertices at every node. Charge both
subtrees even when the left branch succeeds. The node charge includes two
passes to initialize and copy the membership flags and eight operations
for the budget and branch tests, selecting a pair and setting new flags. -/
def descend : ℕ → Finset ι → Option (Finset ι) × ℕ
  | 0, C =>
    let r := matching q p U C
    (if r.1.Nonempty then none else some C, r.2 + 2*U.card + 8)
  | b+1, C =>
    let r := matching q p U C
    let w := r.2 + 2*U.card + 8
    if h : r.1.Nonempty then
      if b+1 < r.1.card then (none,w) else
        let e := first h
        let left := descend b (insert e.1 C)
        let right := descend b (insert e.2 C)
        (left.1.or right.1, w + left.2 + right.2)
    else (some C,w)

private def node (n : ℕ) := 9*n^2 + 2*n + 8

private structure SearchSpec (C : Finset ι) (b : ℕ) (r : Option (Finset ι) × ℕ) : Prop where
  valid : ∀ D, r.1 = some D → C ⊆ D ∧ D ⊆ U ∧ D.card ≤ C.card + b ∧ Covers U D q p
  complete : ∀ D, C ⊆ D → D.card ≤ C.card + b → Covers U D q p → r.1 ≠ none
  time : r.2 + node U.card ≤ 2^(b+1)*node U.card

private theorem leaf {C : Finset ι} {b : ℕ} (sub : C ⊆ U)
    (stop : ¬(matching q p U C).1.Nonempty ∨ b < (matching q p U C).1.card) :
    SearchSpec U q p C b (if (matching q p U C).1.Nonempty then none else some C,
      (matching q p U C).2 + 2*U.card + 8) := by
  obtain ⟨_,done,lower,cost⟩ := matching_spec q p U C
  refine ⟨?_,?_,?_⟩
  · intro D hd
    by_cases h : (matching q p U C).1.Nonempty
    · simp [h] at hd
    simp [h] at hd
    subst D
    exact ⟨Subset.rfl,sub,Nat.le_add_right ..,done h⟩
  · intro D inD limit cover
    have lb := lower D cover
    rw [card_sdiff_of_subset inD] at lb
    have empty := stop.resolve_right (by omega)
    simp [empty]
  · have h : 2 ≤ (2 : ℕ)^(b+1) :=
      Nat.pow_le_pow_right (n := 2) (i := 1) (by decide) (by omega)
    apply le_trans _ (Nat.mul_le_mul_right _ h)
    change (matching q p U C).2 + 2*U.card + 8 + node U.card ≤ _
    unfold node
    omega

private theorem descend_spec {C : Finset ι} (sub : C ⊆ U) (b : ℕ) :
    SearchSpec U q p C b (descend U q p b C) := by
  induction b generalizing C with
  | zero =>
    rw [descend]
    exact leaf U q p sub (or_iff_not_imp_right.mpr fun h m => h (card_pos.mpr m))
  | succ b ih =>
    rw [descend]
    dsimp only
    split
    next hit =>
      split
      next cut =>
        simpa only [ite_eq_left hit] using leaf U q p sub (.inr cut)
      next _ =>
        let e := first hit
        have edge : Uncovered U C q p e := (matching_spec q p U C).1 e (first_mem hit)
        let L := descend U q p b (insert e.1 C)
        let R := descend U q p b (insert e.2 C)
        have left := ih (insert_subset (sdiff_subset edge.1) sub)
        have right := ih (insert_subset (sdiff_subset edge.2.1) sub)
        have lsize := card_insert_of_notMem (mem_sdiff.mp edge.1).2
        have rsize := card_insert_of_notMem (mem_sdiff.mp edge.2.1).2
        refine ⟨?_,?_,?_⟩
        · intro D hD
          change L.1.or R.1 = some D at hD
          cases h : L.1 with
          | none =>
            rw [h] at hD
            obtain ⟨i,u,d,cover⟩ := right.valid D hD
            exact ⟨(subset_insert ..).trans i,u,by omega,cover⟩
          | some X =>
            rw [h] at hD
            obtain rfl : X = D := Option.some.inj hD
            obtain ⟨i,u,d,cover⟩ := left.valid X h
            exact ⟨(subset_insert ..).trans i,u,by omega,cover⟩
        · intro D i d cover
          change L.1.or R.1 ≠ none
          cases h : L.1 with
          | some X => simp
          | none =>
            rcases cover_endpoint edge cover with hl | hr
            · exact (left.complete D (insert_subset hl i) (by omega) cover h).elim
            exact right.complete D (insert_subset hr i) (by omega) cover
        · change (matching q p U C).2 + 2*U.card + 8 + L.2 + R.2 + node U.card ≤ _
          have hw : (matching q p U C).2 + 2*U.card + 8 ≤ node U.card :=
            Nat.add_le_add_right (Nat.add_le_add_right (matching_spec q p U C).2.2.2 _) _
          rw [pow_succ, Nat.mul_two, Nat.add_mul]
          have hl : L.2 + node U.card ≤ _ := left.time
          have hr : R.2 + node U.card ≤ _ := right.time
          omega
    next miss =>
      simpa only [ite_eq_right miss] using leaf U q p (b := b+1) sub (.inl miss)

theorem descend_correct (b : ℕ) :
    let r := descend U q p b ∅
    (∀ D, r.1 = some D → D ⊆ U ∧ D.card ≤ b ∧ Covers U D q p) ∧
      (r.1 ≠ none ↔ ∃ D ⊆ U, D.card ≤ b ∧ Covers U D q p) := by
  have ok := descend_spec U q p (empty_subset U) b
  have valid : ∀ D, (descend U q p b ∅).1 = some D → D ⊆ U ∧ D.card ≤ b ∧ Covers U D q p := by
    simpa using ok.valid
  refine ⟨valid,?_,?_⟩
  · intro h
    cases hr : (descend U q p b ∅).1 with
    | none => exact (h hr).elim
    | some D => exact ⟨D,valid D hr⟩
  · rintro ⟨D,_,d,cover⟩
    exact ok.complete D (empty_subset _) (by simpa using d) cover

/-- Retain the first success in increasing budget order. The charge
includes all trials through the given budget. Trials below the matching
bound stop at their root and can also be omitted. -/
def through : ℕ → Option (Finset ι) × ℕ
  | 0 => descend U q p 0 ∅
  | b+1 =>
    let r := through b
    let t := descend U q p (b+1) ∅
    (r.1.or t.1, r.2 + t.2 + 2)

theorem through_correct (b : ℕ) :
    let r := through U q p b
    (∀ D, r.1 = some D → D ⊆ U ∧ D.card ≤ b ∧ Covers U D q p ∧
      ∀ E, Covers U E q p → D.card ≤ E.card) ∧
      (r.1 = none → ∀ E, Covers U E q p → b < E.card) := by
  have missed {j} (h : (descend U q p j ∅).1 = none) (E : Finset ι) (e : Covers U E q p) :
      j < E.card := by
    by_contra! small
    exact (descend_spec U q p (empty_subset U) j).complete E (empty_subset _) (by simpa) e h
  induction b with
  | zero =>
    rw [through]
    refine ⟨?_,fun h => missed h⟩
    intro D h
    obtain ⟨sub,d,cov⟩ := (descend_correct U q p 0).1 D h
    exact ⟨sub,d,cov,fun _ _ => d.trans (Nat.zero_le _)⟩
  | succ b ih =>
    rw [through]
    dsimp only
    cases h : (through U q p b).1 with
    | some D =>
      obtain ⟨sub,d,cov,minimal⟩ := ih.1 D h
      refine ⟨?_,by simp⟩
      intro E he
      obtain rfl : D = E := Option.some.inj he
      exact ⟨sub,by omega,cov,minimal⟩
    | none =>
      refine ⟨?_, fun h => missed h⟩
      intro D hd
      obtain ⟨sub,d,cov⟩ := (descend_correct U q p (b+1)).1 D hd
      exact ⟨sub,d,cov,fun E he => d.trans (ih.2 h E he)⟩

private theorem through_bound (b : ℕ) :
    (through U q p b).2 ≤ 2^(b+2)*node U.card := by
  induction b with
  | zero =>
    rw [through]
    have h := (descend_spec U q p (empty_subset U) 0).time
    norm_num at h ⊢
    omega
  | succ b ih =>
    have h := (descend_spec U q p (empty_subset U) (b+1)).time
    change (descend U q p (b+1) ∅).2 + node U.card ≤ 2^(b+2)*node U.card at h
    have extra : 2 ≤ node U.card := by unfold node; omega
    rw [through, pow_succ, Nat.mul_two, Nat.add_mul]
    change (through U q p b).2 + (descend U q p (b+1) ∅).2 + 2 ≤ _
    omega

theorem search_time (size : 2 ≤ U.card) (b : ℕ) :
    (through U q p b).2 ≤ 52*2^b*U.card^2 := by
  have n : U.card ≤ U.card^2 := by rw [sq]; exact Nat.le_mul_of_pos_left _ (by omega)
  have n2 : 4 ≤ U.card^2 := Nat.pow_le_pow_left size 2
  have h : node U.card ≤ 13*U.card^2 := by unfold node; omega
  apply (through_bound U q p b).trans
  apply (Nat.mul_le_mul_left _ h).trans
  rw [pow_add]
  exact le_of_eq (by ring)

end Search

section Build

/-- The zero proposal needs one initialization per entry. For a triple,
compute the anchor once and then test each index before evaluating the
off-anchor formula. Fill a dense table of residuals in either case. -/
def potential (q : ι → ι → ℚ) : Option (ι × ι × ι) → (ι → ℚ)
  | none => 0
  | some (a,b,d) => anchor q a b d

def build (U : Finset ι) (q : ι → ι → ℚ) (t : Option (ι × ι × ι)) :
    List ((ι × ι) × ℚ) × ℕ :=
  let pairs := U ×ˢ U
  let p := potential q t
  let cost := match t with
    | none => ∑ _i ∈ U, 1
    | some (a,_,_) => 2 + ∑ i ∈ U, if i = a then 1 else 3
  (pairs.toList.map fun e => (e,residual q p e.1 e.2),
    cost + ∑ e ∈ pairs, if e.1 = e.2 then 1 else 4)

theorem build_table (U : Finset ι) (q : ι → ι → ℚ) (t : Option (ι × ι × ι))
    (i j : ι) (v : ℚ) :
    ((i,j),v) ∈ (build U q t).1 ↔ i ∈ U ∧ j ∈ U ∧ v = residual q (potential q t) i j := by
  simp [build,eq_comm, and_assoc]

theorem build_time (U : Finset ι) (size : 2 ≤ U.card) (q : ι → ι → ℚ)
    (t : Option (ι × ι × ι)) :
    (build U q t).2 ≤ 6*U.card^2 := by
  have pairs : (∑ e ∈ U ×ˢ U, if e.1 = e.2 then 1 else 4) ≤ U.card^2*4 := by
    have h := sum_le_card_nsmul (U ×ˢ U) (fun e => if e.1 = e.2 then 1 else 4) 4
      (by intros; split <;> decide)
    simpa [sq,smul_eq_mul] using h
  have n : 2*U.card ≤ U.card^2 := by rw [sq]; exact Nat.mul_le_mul_right _ size
  rcases t with _ | ⟨a,b,d⟩
  · simp only [build,sum_const,smul_eq_mul,mul_one]
    omega
  · have shift := sum_le_card_nsmul U (fun i => if i = a then 1 else 3) 3
      (by intros; split <;> decide)
    rw [smul_eq_mul] at shift
    simp only [build]
    omega

def proposalTime (U : Finset ι) (q : ι → ι → ℚ) (b : ℕ) (t : Option (ι × ι × ι)) :=
  (build U q t).2 + (through U q (potential q t) b).2

theorem proposal_time (U : Finset ι) (size : 2 ≤ U.card) (q : ι → ι → ℚ)
    (b : ℕ) (t : Option (ι × ι × ι)) :
    proposalTime U q b t ≤ 58*2^b*U.card^2 := by
  have h : U.card^2 ≤ 2^b*U.card^2 := Nat.le_mul_of_pos_left _ (by positivity)
  unfold proposalTime
  linarith only [build_time U size q t, search_time U q (potential q t) size b, h]

end Build

/-- The successful minimum-cover search and the counted score scan give a
global optimum. The charge covers all assignments, including failed counts. -/
theorem solve {U C : Finset ι} (size : 2 ≤ U.card) (c : ℚ) (l p : ι → ℚ)
    (q : ι → ι → ℚ) (sym : ∀ i j, q i j = q j i) {k b : ℕ} (hk : k ≤ U.card)
    (hit : (through U q p b).1 = some C) :
    (∀ D, Covers U D q p → C.card ≤ D.card) ∧
      (branches U C k).card ≤ 2^b ∧
      enumerationTime U C c l p q k ≤
        2^C.card * (50*(U.card*C.card + U.card*Nat.clog 2 U.card)) ∧
      ∃ B ∈ branches U C k,
        let r := (branchRun U C c l p q k B).1
        r.1 ⊆ U ∧ r.1.card = k ∧ 2*cost c l q r.1 = r.2 ∧
          ∀ X ⊆ U, X.card = k → cost c l q r.1 ≤ cost c l q X := by
  obtain ⟨sub,d,cov,minimal⟩ := (through_correct U q p b).1 C hit
  obtain ⟨B,hb,best⟩ := exists_best C hk (branchValue U C c l p q k)
  refine ⟨minimal,(branch_count U C k).trans (Nat.pow_le_pow_right (by decide) d),
    enumeration_time U C c l p q k size sub,B,hb,?_⟩
  rw [branch_run]
  exact core_enumeration c l p q sym sub cov hb best

section Family

variable {α : Type*} [LinearOrder α]

/-- Keep different triples even when they lead to the same potential. -/
def family (S : Finset α) := insert none ((triples S).image some)

theorem family_time (U S : Finset α) (q : α → α → ℚ) (b : ℕ)
    (size : 2 ≤ U.card) (sample : S.card ≤ 13) :
    (family S).card ≤ 287 ∧
      ∑ t ∈ family S, proposalTime U q b t ≤ 287*(58*2^b*U.card^2) := by
  have count : (family S).card ≤ 287 := by
    have h := (triple_count S).trans (Nat.choose_le_choose 3 sample)
    exact (card_insert_le ..).trans ((Nat.succ_le_succ (card_image_le.trans h)).trans
      (by decide))
  have h := sum_le_card_nsmul (family S) (proposalTime U q b) _
    (fun t _ => proposal_time U size q b t)
  rw [smul_eq_mul] at h
  exact ⟨count,h.trans (Nat.mul_le_mul_right _ count)⟩

/-- The greedy matching test, pruning and increasing-budget order preserve
completeness of the finite proposal family. -/
theorem family_iff {U S : Finset α} {b : ℕ} (pos : 1 ≤ b) (size : 2 ≤ U.card)
    (sub : S ⊆ U) (sample : S.card = min U.card (b+3)) (q : α → α → ℚ)
    (sym : ∀ i j, q i j = q j i) :
    (∃ p, ∃ C ⊆ U, C.card ≤ b ∧ Covers U C q p) ↔
      ∃ t ∈ family S, ∃ C, (through U q (potential q t) b).1 = some C := by
  rw [search_iff pos size sub sample q sym]
  constructor
  · rintro ⟨p,hp,D,hd⟩
    have witness : ∃ t ∈ family S, potential q t = p := by
      rcases mem_insert.mp hp with rfl | mem
      · exact ⟨none,mem_insert_self ..,rfl⟩
      obtain ⟨t,ht,rfl⟩ := mem_image.mp mem
      exact ⟨some t,mem_insert_of_mem (mem_image_of_mem some ht),rfl⟩
    obtain ⟨t,ht,rfl⟩ := witness
    obtain ⟨_,d,cov⟩ := (cover_search U q (potential q t) b).2.1 D hd
    refine ⟨t,ht,?_⟩
    cases h : (through U q (potential q t) b).1 with
    | none => exact ((through_correct U q (potential q t) b).2 h D cov).not_ge d |>.elim
    | some C => exact ⟨C,rfl⟩
  · rintro ⟨t,ht,C,hit⟩
    have hp : potential q t ∈ proposals S q := by
      rcases mem_insert.mp ht with rfl | mem
      · exact mem_insert_self ..
      obtain ⟨a,ha,rfl⟩ := mem_image.mp mem
      exact mem_insert_of_mem (mem_image_of_mem _ ha)
    obtain ⟨_,d,cov,_⟩ := (through_correct U q (potential q t) b).1 C hit
    obtain ⟨D,hd,_⟩ := (cover_search U q (potential q t) b).2.2 C d cov
    exact ⟨potential q t,hp,D,hd⟩

end Family

end Minlp.CardinalityCore.Work
