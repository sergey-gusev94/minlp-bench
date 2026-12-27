module

public import Minlp.BudgetBitWorkPolygon

@[expose] public section

/-!
# Counting the discrete choices and selecting endpoint prefixes

The proof order is defined by sorting. A direct implementation counts
the strictly earlier leaves of each equal-weight pool, using just the
stored sign bits and the leaf indices. The number of nodes needed to
generate all tuples is bounded by their number times one plus the depth.
-/

noncomputable section
open Finset

namespace Minlp.BudgetStar.Model.BitWork

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {M : Model ι}
local notation "N" => Fintype.card ι

def earlier (u : ↥M.regions) (j : ι) (v : ↥M.groups) (i : ι) :=
  (M.pool j v).filter fun k => M.comesFirst u i k = false

/-- The rank computation makes no call to the real representative
used to prove that the stored comparisons are consistent. -/
def prefixByRank (u : ↥M.regions) (j : ι) (v : ↥M.groups) (n : ℕ) :=
  (M.pool j v).filter fun i => (earlier u j v i).card < n

theorem rank_eq (u : ↥M.regions) (j : ι) (v : ↥M.groups) (n : ℕ) :
    prefixByRank u j v n = M.firstLeaves u j v n := by
  let P := M.pool j v
  let L := P.toList.mergeSort (fun i k => decide (M.key u i ≤ M.key u k))
  let T := (L.take n).toFinset
  have cmp {i k : ι} (hi : i ∈ P) (hk : k ∈ P) :
      M.comesFirst u i k = decide (M.key u i ≤ M.key u k) := by
    obtain ⟨a,e⟩ := mem_filter.mp hi
    obtain ⟨b,f⟩ := mem_filter.mp hk
    exact M.comesFirst_eq u (mem_erase.mp a).2 (mem_erase.mp b).2 (e.trans f.symm)
  have same : P.toList.mergeSort (M.comesFirst u) = L := by
    have eq := List.map_mergeSort (l := P.toList) (r := M.comesFirst u)
      (s := fun i k => decide (M.key u i ≤ M.key u k)) (f := id)
      (fun _ hi _ hk => cmp (mem_toList.mp hi) (mem_toList.mp hk))
    simpa using eq
  have mem (i : ι) : i ∈ L ↔ i ∈ P := List.mem_mergeSort.trans mem_toList
  have sub : T ⊆ P := fun i hi => (mem i).mp (List.mem_of_mem_take (List.mem_toFinset.mp hi))
  have card : T.card = min n P.card := by
    have hn : L.Nodup := (List.mergeSort_perm _ _).symm.nodup P.nodup_toList
    unfold T
    rw [List.toFinset_card_of_nodup (hn.sublist (List.take_sublist ..))]
    simp [L]
  have ord {i k : ι} (hi : i ∈ T) (hk : k ∈ P) (out : k ∉ T) :
      M.key u i ≤ M.key u k := by
    have hs : L.Pairwise (fun i k => M.key u i ≤ M.key u k) := by
      simpa using List.pairwise_mergeSort (le := fun i k => decide (M.key u i ≤ M.key u k))
        (by simp; exact fun i k l => le_trans)
        (by simp; exact fun i k => le_total _ _) P.toList
    rw [← List.take_append_drop n L,List.pairwise_append] at hs
    have hm := (mem k).mpr hk
    rw [← List.take_append_drop n L,List.mem_append] at hm
    exact hs.2.2 i (List.mem_toFinset.mp hi) k
      (hm.resolve_left fun h => out (List.mem_toFinset.mpr h))
  rw [firstLeaves,same]
  ext i
  change i ∈ prefixByRank u j v n ↔ i ∈ T
  rw [prefixByRank,mem_filter]
  constructor
  · rintro ⟨hi,hlt⟩
    by_contra out
    have hsmall : T.card < P.card := card_lt_card ⟨sub,fun h => out (h hi)⟩
    have le : T ⊆ earlier u j v i := by
      intro k hk
      refine mem_filter.mpr ⟨sub hk,?_⟩
      rw [cmp hi (sub hk),decide_eq_false_iff_not]
      intro h
      have he := le_antisymm h (ord hk hi out)
      have e := congrArg (fun z => (ofLex z).2) he
      have eq : i = k := (Fintype.equivFin ι).injective e
      exact out (eq ▸ hk)
    have := card_le_card le
    omega
  · intro hi
    have le : earlier u j v i ⊂ T := by
      refine ⟨?_,fun h => ?_⟩
      · intro k hk
        obtain ⟨hp,hf⟩ := mem_filter.mp hk
        by_contra out
        rw [cmp (sub hi) hp,decide_eq_true (ord hi hp out)] at hf
        contradiction
      · have hf := (mem_filter.mp (h hi)).2
        rw [cmp (sub hi) (sub hi),decide_eq_true le_rfl] at hf
        contradiction
    exact ⟨sub hi,(card_lt_card le).trans_le (card.le.trans (min_le_left _ _))⟩

/-- Each level branches over the digits zero through the class size.
Count the root, internal nodes and terminal tuples. -/
def visits : List ℕ → ℕ
  | [] => 1
  | k :: l => 1 + (k+1)*visits l

theorem visits_le (l : List ℕ) : visits l ≤ (l.length+1)*(l.map (·+1)).prod := by
  induction l with
  | nil => simp [visits]
  | cons k l ih =>
    rw [visits,List.length_cons,List.map_cons,List.prod_cons,Nat.succ_mul (l.length+1)]
    have h : 0 < (l.map (·+1)).prod := List.prod_pos fun i hi => by
      obtain ⟨j,_,rfl⟩ := List.mem_map.mp hi
      omega
    rw [Nat.add_comm 1,Nat.mul_left_comm (l.length+1)]
    exact Nat.add_le_add (Nat.mul_le_mul_left _ ih) (Nat.mul_pos (Nat.succ_pos _) h)

def choiceVisits (M : Model ι) :=
  if M.nonpos.Nonempty then M.nonpos.card * visits (M.groups.toList.map M.classSize) else 1

theorem choices_le (M : Model ι) : choiceVisits M ≤ (M.groups.card+1)*M.choices.card := by
  rw [choiceVisits,M.choices_card]
  split
  · have h := visits_le (M.groups.toList.map M.classSize)
    rw [List.length_map,length_toList,List.map_map,prod_map_toList] at h
    rw [Nat.mul_left_comm]
    exact Nat.mul_le_mul_left _ h
  · simp

theorem all_choices_le (M : Model ι) :
    M.regions.card * choiceVisits M ≤ (M.groups.card+1)*M.jobs.card := by
  rw [jobs,card_product,card_univ,Fintype.card_coe,Nat.mul_left_comm (M.groups.card+1)]
  exact Nat.mul_le_mul_left _ (choices_le M)

/-- Build signs and compare every pair of weights once. These tables
determine all classes and the list of cuts without further rational
operations. Charge all input reads separately as well. -/
def classify {b : ℕ} (d : M.InputBound b) :=
  (4*N+7)*fee (b+1) + (∑ i, compare (Calc.read (d.d i)) Calc.zero) +
    (∑ i, ∑ j, compare (Calc.read (d.w i)) (Calc.read (d.w j)))

def classifyLimit (n b : ℕ) :=
  (4*n+7)*fee (b+1) + n*slot (b+1+1+1) + n*(n*slot (b+1+(b+1)+1))

omit [DecidableEq ι] in
theorem classify_le {b : ℕ} (d : M.InputBound b) : classify d ≤ classifyLimit N b :=
  Nat.add_le_add (Nat.add_le_add le_rfl
    (scan_le card_univ.le fun i _ => compare_le (Calc.read (d.d i)) Calc.zero))
    (scan_le card_univ.le fun i _ => scan_le card_univ.le fun j _ =>
      compare_le (Calc.read (d.w i)) (Calc.read (d.w j)))

omit [DecidableEq ι] in
theorem nonpos_le (M : Model ι) : M.nonpos.card ≤ N := card_le_univ _

omit [DecidableEq ι] in
theorem groups_le (M : Model ι) : M.groups.card ≤ N :=
  card_image_le.trans (nonpos_le M)

/-- For each of p possible leaves examine the p possible predecessors.
Allow a scan of all m signs, two index comparisons, and a counter update.
Compare the final rank with the target count and record one flag. -/
def rankSteps (p m : ℕ) := p*(p*(m+3)+2)

def selectionSteps (M : Model ι) : M.Choice → ℕ
  | none => 0
  | some (j,_) => ∑ v : ↥M.groups, (N + rankSteps (M.pool j v).card (lineCount M))

def selectionLimit (n m : ℕ) := n*(n+rankSteps n m)

theorem selection_le (c : M.Choice) {m : ℕ} (hl : lineCount M ≤ m) :
    selectionSteps M c ≤ selectionLimit N m := by
  rcases c with _|⟨j,k⟩
  · exact Nat.zero_le _
  have hg : (univ : Finset ↥M.groups).card ≤ N := by simpa using groups_le M
  refine scan_le hg fun v _ => Nat.add_le_add_left ?_ _
  have hp := card_le_univ (M.pool j v)
  exact Nat.mul_le_mul hp (Nat.add_le_add_right
    (Nat.mul_le_mul hp (Nat.add_le_add_right hl _)) _)

end Minlp.BudgetStar.Model.BitWork
