module

public import Minlp.EnergyCycle
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Finset.Union
public import Mathlib.Data.List.Sort
public import Mathlib.Data.Nat.Log

@[expose] public section

/-!
# Implicit optimization over the four-cycle cover

One energy order and one table of prefix minima suffice per ordered
row pair. Two distinct candidates in each prefix suffice because a query
excludes only its own column. Ties in both energy and cost may be arbitrary.
-/

noncomputable section
namespace Minlp.EnergyCycle
open Finset
open scoped Classical

namespace Prefix
variable {V : Type*} (f : V → ℝ)

/-- Return a singleton minimizing the score, or nothing on empty input. -/
def best (s : Finset V) :=
  if h : s.Nonempty then {(s.exists_min_image f h).choose} else (∅ : Finset V)

theorem best_le (s : Finset V) : (best f s).card ≤ 1 := by
  unfold best
  split <;> simp

theorem best_sub (s : Finset V) : best f s ⊆ s := by
  unfold best
  split
  · rename_i h
    exact singleton_subset_iff.mpr (s.exists_min_image f h).choose_spec.1
  · exact empty_subset _

theorem best_min {s : Finset V} {x : V} (hx : x ∈ s) :
    ∃ y ∈ best f s, f y ≤ f x := by
  have ne : s.Nonempty := ⟨x,hx⟩
  rw [best, dite_eq_left ne]
  exact ⟨_,mem_singleton_self _,(s.exists_min_image f ne).choose_spec.2 _ hx⟩

def two (s : Finset V) := best f s ∪ best f (s \ best f s)

/-- A table entry preserves a minimum under every one-column exclusion. -/
structure Entry (s t : Finset V) : Prop where
  sub : t ⊆ s
  size : t.card ≤ 2
  keeps : ∀ k, ∀ l ∈ s, k ≠ l → ∃ j ∈ t, k ≠ j ∧ f j ≤ f l

theorem two_spec (s : Finset V) : Entry f s (two f s) where
  sub := union_subset (best_sub f s) ((best_sub f _).trans sdiff_subset)
  size := (card_union_le _ _).trans (Nat.add_le_add (best_le _ _) (best_le _ _))
  keeps := by
    intro k l hl diff
    obtain ⟨j,hj,le⟩ := best_min f hl
    by_cases eq : k = j
    · have outside : l ∈ s \ best f s := mem_sdiff.mpr
        ⟨hl,fun h => diff (eq.trans (card_le_one.mp (best_le f s) j hj l h))⟩
      obtain ⟨i,hi,le'⟩ := best_min f outside
      exact ⟨i,mem_union_right _ hi,fun eq' =>
        (mem_sdiff.mp (best_sub f _ hi)).2 ((eq.symm.trans eq') ▸ hj),le'⟩
    · exact ⟨j,mem_union_left _ hj,eq,le⟩

variable {f} {s t : Finset V}

theorem Entry.step (h : Entry f s t) (x : V) :
    Entry f (insert x s) (two f (insert x t)) := by
  have z := two_spec f (insert x t)
  refine ⟨z.sub.trans (insert_subset_insert x h.sub), z.size, ?_⟩
  intro k l hl diff
  rcases mem_insert.mp hl with rfl|hl
  · exact z.keeps k _ (mem_insert_self _ _) diff
  obtain ⟨j,hj,hkj,le⟩ := h.keeps k l hl diff
  obtain ⟨i,hi,hki,le'⟩ := z.keeps k j (mem_insert_of_mem hj) hkj
  exact ⟨i,hi,hki,le'.trans le⟩

def update (f : V → ℝ) (t : Finset V) (x : V) := two f (insert x t)

theorem Entry.fold (h : Entry f s t) (xs : List V) :
    Entry f (s ∪ xs.toFinset) (xs.foldl (update f) t) := by
  induction xs generalizing s t with
  | nil => simpa using h
  | cons x xs ih =>
    simpa [update] using ih (h.step x)

def table (f : V → ℝ) (xs : List V) := xs.scanl (update f) ∅

theorem lookup {xs : List V} {i : ℕ} (hi : i < (table f xs).length) :
    Entry f (xs.take i).toFinset (table f xs)[i] := by
  have init : Entry f ∅ ∅ := ⟨Subset.rfl,by simp,by simp⟩
  simp only [table, List.getElem_scanl]
  simpa using init.fold (xs.take i)

def sorted (W : V → ℝ) (s : Finset V) :=
  s.toList.mergeSort (fun x y => decide (W x ≤ W y))

theorem ordered (W : V → ℝ) (s : Finset V) :
    (sorted W s).Pairwise (fun x y => W x ≤ W y) := by
  unfold sorted
  apply List.Pairwise.imp (fun {x y} h => of_decide_eq_true h)
  apply List.pairwise_mergeSort
  · exact fun a b c ab bc => decide_eq_true
      (le_trans (of_decide_eq_true ab) (of_decide_eq_true bc))
  · intro a b
    simp [le_total (W a) (W b)]

theorem sorted_mem {x : V} {W : V → ℝ} : x ∈ sorted W s ↔ x ∈ s :=
  (List.mergeSort_perm s.toList _).mem_iff.trans mem_toList

theorem table_length (f W : V → ℝ) (s : Finset V) :
    (table f (sorted W s)).length = s.card + 1 := by
  rw [table,List.length_scanl,sorted,(List.mergeSort_perm _ _).length_eq,length_toList]

theorem eligible_prefix {W : V → ℝ} {xs : List V}
    (h : xs.Pairwise (fun x y => W x ≤ W y)) (A : ℝ) :
    xs.filter (fun x => decide (W x ≤ A)) <+: xs := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have ⟨h₁,h₂⟩ := List.pairwise_cons.mp h
    rw [List.filter_cons]
    split
    · obtain ⟨t, ht⟩ := ih h₂
      exact ⟨t, by rw [List.cons_append, ht]⟩
    next hgt =>
      rw [List.filter_eq_nil_iff.mpr (fun y hy hle =>
        hgt (decide_eq_true ((h₁ y hy).trans (of_decide_eq_true hle))))]
      simp

/-- Binary search in the inclusive range of possible prefix lengths.
Each recursion level needs at most one budget comparison. -/
def bisect (P : ℕ → Prop) : ℕ → ℕ → ℕ → ℕ
  | 0, a, _ => a
  | t+1, a, b =>
    if a = b then a
    else if P ((a+b)/2) then bisect P t ((a+b)/2+1) b
    else bisect P t a ((a+b)/2)

theorem bisect_eq {P : ℕ → Prop} {a b n t : ℕ} (h : ∀ i < b, P i ↔ i < n)
    (lo : a ≤ n) (hi : n ≤ b) (size : b - a < 2 ^ t) : bisect P t a b = n := by
  induction t generalizing a b with
  | zero =>
    rw [bisect]
    rw [pow_zero] at size
    omega
  | succ t ih =>
    rw [pow_succ] at size
    rw [bisect]
    split
    · omega
    have hm : (a+b)/2 < b := by omega
    rw [h _ hm]
    split
    · exact ih h (by omega) hi (by omega)
    · exact ih (fun i hi => h i (hi.trans hm)) lo (by omega) (by omega)

/-- For a row pair with `d` common columns use at most ⌈log₂(d+1)⌉ probes. -/
def index (W : V → ℝ) (xs : List V) (A : ℝ) :=
  bisect (fun i => if hi : i < xs.length then W xs[i] ≤ A else False)
    (Nat.clog 2 (xs.length+1)) 0 xs.length

theorem index_eq {W : V → ℝ} {xs : List V}
    (h : xs.Pairwise (fun x y => W x ≤ W y)) (nd : xs.Nodup) (A : ℝ) :
    index W xs A = (xs.filter fun x => decide (W x ≤ A)).length := by
  have hp := eligible_prefix h A
  apply bisect_eq _ (Nat.zero_le _) hp.length_le
  · rw [Nat.sub_zero]
    exact Nat.le_pow_clog (by decide : 1 < 2) (xs.length+1)
  · intro i hi
    rw [dite_eq_left hi]
    constructor
    · intro ok
      obtain ⟨j,hj,eq⟩ := List.mem_iff_getElem.mp
        (show xs[i] ∈ xs.filter (fun x => decide (W x ≤ A)) from
          List.mem_filter.mpr ⟨List.getElem_mem hi,decide_eq_true ok⟩)
      rw [← nd.getElem_inj_iff.mp ((hp.getElem hj).symm.trans eq)]
      exact hj
    · intro old
      exact of_decide_eq_true (List.mem_filter.mp
        (show xs[i] ∈ xs.filter (fun x => decide (W x ≤ A)) by
          rw [← hp.getElem old]; exact List.getElem_mem old)).2

/-- The eligible columns are the prefix ending at the binary search index. -/
theorem cutoff (W : V → ℝ) (s : Finset V) (A : ℝ) :
    let n := index W (sorted W s) A
    n ≤ s.card ∧ ((sorted W s).take n).toFinset = s.filter (fun j => W j ≤ A) := by
  have hp := eligible_prefix (ordered W s) A
  have nd : (sorted W s).Nodup := (List.mergeSort_perm _ _).symm.nodup s.nodup_toList
  dsimp only
  rw [index_eq (ordered W s) nd]
  constructor
  · simpa only [sorted,(List.mergeSort_perm _ _).length_eq,length_toList] using hp.length_le
  · rw [← List.prefix_iff_eq_take.mp hp]
    ext j
    simp [sorted_mem]

def query (f W : V → ℝ) (s : Finset V) (A : ℝ) (k : V) : Finset V :=
  let n := index W (sorted W s) A
  let i : n < (table f (sorted W s)).length :=
    (table_length f W s).symm ▸ Nat.lt_succ_of_le (cutoff W s A).1
  best f ((table f (sorted W s))[n]'i |>.erase k)

def options (W : V → ℝ) (s : Finset V) (A : ℝ) (k : V) :=
  (s.filter fun j => W j ≤ A).erase k

theorem query_spec (f W : V → ℝ) (s : Finset V) (A : ℝ) (k : V) :
    (query f W s A k).card ≤ 1 ∧ query f W s A k ⊆ options W s A k ∧
      ∀ l ∈ options W s A k, ∃ j ∈ query f W s A k, f j ≤ f l := by
  have i : index W (sorted W s) A < (table f (sorted W s)).length := by
    rw [table_length]
    exact Nat.lt_succ_of_le (cutoff W s A).1
  have h := lookup i
  rw [(cutoff W s A).2] at h
  refine ⟨best_le _ _,(best_sub _ _).trans (erase_subset_erase _ h.sub),?_⟩
  intro l hl
  obtain ⟨hne,he⟩ := mem_erase.mp hl
  obtain ⟨p,hp,diff,le⟩ := h.keeps k l he hne.symm
  obtain ⟨j,hj,le'⟩ := best_min f (mem_erase.mpr ⟨diff.symm,hp⟩)
  exact ⟨j,hj,le'.trans le⟩

end Prefix

variable {U V : Type*} {E : Finset (U × V)} {w : U × V → ℝ} {B : ℝ}
variable {u v : U} {k l : V}

def common (E : Finset (U × V)) (u v : U) :=
  (E.image Prod.snd).filter fun k => (u,k) ∈ E ∧ (v,k) ∈ E

theorem common_iff : k ∈ common E u v ↔ (u,k) ∈ E ∧ (v,k) ∈ E := by
  rw [common,mem_filter]
  exact ⟨And.right, fun h => ⟨mem_image_of_mem Prod.snd h.1,h⟩⟩

theorem eligible_iff : Eligible E w B u v k l ↔ u ≠ v ∧ k ∈ common E u v ∧
    l ∈ Prefix.options (charge w u v) (common E u v) (B - charge w u v k) k := by
  simp only [Eligible,Prefix.options,mem_erase,mem_filter,common_iff,le_sub_iff_add_le']
  constructor
  · rintro ⟨hu,hk,sub,fit⟩
    exact ⟨hu,⟨sub (by simp),sub (by simp)⟩,hk.symm,⟨sub (by simp),sub (by simp)⟩,fit⟩
  · rintro ⟨hu,⟨uk,vk⟩,hk,⟨ul,vl⟩,fit⟩
    refine ⟨hu,hk.symm,?_,fit⟩
    rintro ⟨i,j⟩ h
    simp only [mem_product,mem_insert,mem_singleton] at h
    rcases h with ⟨rfl|rfl,rfl|rfl⟩ <;> assumption

def objective (E : Finset (U × V)) (F : U × V → ℤ → ℝ) (c : U × V → ℤ) :=
  ∑ e ∈ E, F e (c e)

/-- The positive corner is on row `u`. Swapping the rows gives the other orientation. -/
def gain (F : U × V → ℤ → ℝ) (c : U × V → ℤ) (u v : U) (k : V) :=
  F (u,k) (c (u,k)+1) - F (u,k) (c (u,k)) +
    (F (v,k) (c (v,k)-1) - F (v,k) (c (v,k)))

variable (F : U × V → ℤ → ℝ) (c : U × V → ℤ)

theorem change (ok : Eligible E w B u v k l) :
    objective E F (c + move u v k l) =
    objective E F c + (gain F c u v k + gain F c v u l) := by
  obtain ⟨hu,hk,sub,_⟩ := ok
  rw [← sub_eq_iff_eq_add']
  unfold objective
  rw [← sum_sub_distrib,
    ← sum_subset sub (fun e _ he => by rw [Pi.add_apply,outside_move he]; simp),
    sum_rectangle _ hu hk]
  simp [gain,move,signPair,hu.symm,hk.symm,sub_eq_add_neg]
  ring

/-- Enumerate the center and all moves selected by a rule for the second column. -/
def candidates (E : Finset (U × V)) (cols : U → U → V → Finset V) : Finset (U × V → ℤ) :=
  insert 0 ((E.image Prod.fst).biUnion fun u =>
    ((E.image Prod.fst).erase u).biUnion fun v =>
      (common E u v).biUnion fun k => (cols u v k).image (move u v k))

theorem mem_candidates {cols : U → U → V → Finset V} {h : U × V → ℤ} :
    h ∈ candidates E cols ↔ h = 0 ∨ ∃ u v k l,
      (u ≠ v ∧ k ∈ common E u v ∧ l ∈ cols u v k) ∧ h = move u v k l := by
  rw [candidates,mem_insert]
  refine or_congr_right ⟨?_,?_⟩
  · simp only [mem_biUnion,mem_image,mem_erase]
    rintro ⟨u,_,v,⟨hv,_⟩,k,hk,l,hl,eq⟩
    exact ⟨u,v,k,l,⟨hv.symm,hk,hl⟩,eq.symm⟩
  · rintro ⟨u,v,k,l,⟨hu,hk,hl⟩,rfl⟩
    obtain ⟨uk,vk⟩ := common_iff.mp hk
    exact mem_biUnion.mpr ⟨u,mem_image_of_mem Prod.fst uk,
      mem_biUnion.mpr ⟨v,mem_erase.mpr ⟨hu.symm,mem_image_of_mem Prod.fst vk⟩,
        mem_biUnion.mpr ⟨k,hk,mem_image_of_mem _ hl⟩⟩⟩

/-- Use the full set of displacements when filtering by the original model. -/
def full (E : Finset (U × V)) (w : U × V → ℝ) (B : ℝ) :=
  candidates E fun u v k =>
    Prefix.options (charge w u v) (common E u v) (B - charge w u v k) k

theorem full_iff (low : Below E w B) {h : U × V → ℤ} :
    h ∈ full E w B ↔ Balanced E h ∧ energy E w h ≤ B := by
  simp only [full,mem_candidates,fourcycle low,eligible_iff]

/-- On the original diagonal row, match each point with its displacement.
Off-graph coordinates carry the same fixed values as the center. -/
theorem point_iff {a : U × V → ℝ} {d : ℝ} {p : U → ℝ} {q : V → ℝ} {x : U × V → ℤ}
    (grad : ∀ e ∈ E, 2*w e*c e + a e = p e.1 + q e.2)
    (low : Below E w (-resource E w a d c)) :
    x-c ∈ full E w (-resource E w a d c) ↔
      (∀ e, e ∉ E → x e = c e) ∧
      (∀ i, ∑ e ∈ E with e.1 = i, x e = ∑ e ∈ E with e.1 = i, c e) ∧
      (∀ j, ∑ e ∈ E with e.2 = j, x e = ∑ e ∈ E with e.2 = j, c e) ∧
      resource E w a d x ≤ 0 := by
  have bal : Balanced E (x-c) ↔
      (∀ e, e ∉ E → x e = c e) ∧
      (∀ i, ∑ e ∈ E with e.1 = i, x e = ∑ e ∈ E with e.1 = i, c e) ∧
      (∀ j, ∑ e ∈ E with e.2 = j, x e = ∑ e ∈ E with e.2 = j, c e) := by
    constructor
    · rintro ⟨h0,h1,h2⟩
      simpa only [Pi.sub_apply,sum_sub_distrib,sub_eq_zero] using And.intro h0 (And.intro h1 h2)
    · rintro ⟨h0,h1,h2⟩
      constructor <;> simp only [Pi.sub_apply,sum_sub_distrib,sub_eq_zero] <;> assumption
  rw [full_iff low]
  calc
    _ ↔ Balanced E (x-c) ∧ resource E w a d x ≤ 0 := by
      refine and_congr_right fun bh => ?_
      have eq := cancellation (d := d) bh grad
      rw [add_sub_cancel] at eq
      rw [eq]
      constructor <;> intro <;> linarith
    _ ↔ _ := by simp only [bal,and_assoc]

/-- The center and at most one move per ordered row pair and first column. -/
def scan (E : Finset (U × V)) (w : U × V → ℝ) (B : ℝ) :=
  candidates E fun u v k =>
    Prefix.query (gain F c v u) (charge w u v) (common E u v) (B - charge w u v k) k

theorem sound (low : Below E w B) {h : U × V → ℤ} (hh : h ∈ scan F c E w B) :
    Balanced E h ∧ energy E w h ≤ B := by
  apply (fourcycle low).mpr
  rcases mem_candidates.mp hh with h0|⟨u,v,k,l,⟨hu,hk,hl⟩,eq⟩
  · exact .inl h0
  exact .inr ⟨u,v,k,l,eligible_iff.mpr
    ⟨hu,hk,(Prefix.query_spec _ _ _ _ _).2.1 hl⟩,eq⟩

theorem represents (low : Below E w B) {h : U × V → ℤ}
    (hh : Balanced E h ∧ energy E w h ≤ B) :
    ∃ p ∈ scan F c E w B, objective E F (c+p) ≤ objective E F (c+h) := by
  rcases (fourcycle low).mp hh with rfl|⟨u,v,k,l,ok,rfl⟩
  · exact ⟨0,mem_insert_self _ _,le_rfl⟩
  obtain ⟨hu,hk,hl⟩ := eligible_iff.mp ok
  have spec := Prefix.query_spec (gain F c v u) (charge w u v) (common E u v)
    (B - charge w u v k) k
  obtain ⟨j,hj,le⟩ := spec.2.2 l hl
  have ok' : Eligible E w B u v k j := eligible_iff.mpr ⟨hu,hk,spec.2.1 hj⟩
  refine ⟨move u v k j,mem_candidates.mpr (.inr ⟨u,v,k,j,⟨hu,hk,hj⟩,rfl⟩),?_⟩
  rw [change F c ok',change F c ok]
  exact add_le_add_right (add_le_add_right le _) _

/-- Minimizing over the reduced scan attains the minimum on the entire cover. -/
theorem optimal (low : Below E w B) :
    ∃ p ∈ scan F c E w B, (Balanced E p ∧ energy E w p ≤ B) ∧
      ∀ h, Balanced E h → energy E w h ≤ B → objective E F (c+p) ≤ objective E F (c+h) := by
  obtain ⟨p,hp,least⟩ := (scan F c E w B).exists_min_image (fun p => objective E F (c+p))
    (insert_nonempty _ _)
  refine ⟨p,hp,sound F c low hp,?_⟩
  intro h bh fit
  obtain ⟨q,hq,le⟩ := represents F c low ⟨bh,fit⟩
  exact (least q hq).trans le

theorem count (E : Finset (U × V)) (w : U × V → ℝ) (B : ℝ) :
    (scan F c E w B).card ≤ (E.image Prod.fst).card ^ 2 * (E.image Prod.snd).card + 1 := by
  rw [scan,candidates,pow_two,mul_assoc]
  refine (card_insert_le _ _).trans (Nat.add_le_add_right
    (card_biUnion_le_card_mul _ _ _ ?_) _)
  intro u _
  refine (card_biUnion_le_card_mul _ _ (E.image Prod.snd).card ?_).trans
    (Nat.mul_le_mul_right _ card_erase_le)
  intro v _
  refine (card_biUnion_le_card_mul _ _ 1 ?_).trans ?_
  · intro k _
    exact card_image_le.trans (Prefix.query_spec _ _ _ _ _).1
  · rw [Nat.mul_one]
    exact card_filter_le _ _

/-- Charge each merge by the combined length of its two lists. These are
the two subproblem sizes of `List.mergeSort`, including odd lengths. -/
def mergeBudget : ℕ → ℕ
  | 0 | 1 => 0
  | n+2 => mergeBudget ((n+3)/2) + mergeBudget ((n+2)/2) + (n+2)
termination_by n => n
decreasing_by all_goals omega

theorem mergeBudget_le {n t : ℕ} (size : n ≤ 2^t) : mergeBudget n ≤ n * t := by
  induction t generalizing n with
  | zero =>
    rw [pow_zero] at size
    have : n = 0 ∨ n = 1 := by omega
    rcases this with rfl|rfl <;> simp [mergeBudget]
  | succ t ih =>
    rw [pow_succ] at size
    match n with
    | 0 | 1 => simp [mergeBudget]
    | n+2 =>
      rw [mergeBudget,Nat.mul_succ]
      have h := Nat.add_le_add (ih (n := (n+3)/2) (by omega)) (ih (n := (n+2)/2) (by omega))
      rw [← Nat.add_mul, show (n+3)/2 + (n+2)/2 = n+2 by omega] at h
      exact Nat.add_le_add_right h _

/-- Per ordered row pair, charge the sort, one constant-size table update
per column, and one binary search and constant-size selection per column. -/
def pairBudget (n : ℕ) := mergeBudget n + n + n * (Nat.clog 2 (n+1) + 1)

theorem pairBudget_le {n d : ℕ} (h : n ≤ d) :
    pairBudget n ≤ 2 * d * (Nat.clog 2 (d+1) + 1) := by
  have l := Nat.clog_mono_right 2 (Nat.add_le_add_right h 1)
  have p : n ≤ 2 ^ Nat.clog 2 (d+1) :=
    h.trans ((Nat.le_succ d).trans (Nat.le_pow_clog (by decide) (d+1)))
  calc
    pairBudget n ≤ d * Nat.clog 2 (d+1) + d + d * (Nat.clog 2 (d+1) + 1) :=
      Nat.add_le_add (Nat.add_le_add ((mergeBudget_le p).trans (Nat.mul_le_mul_right _ h)) h)
        (Nat.mul_le_mul h (Nat.add_le_add_right l 1))
    _ = _ := by ring

/-- Total budget in comparisons, prefix updates and column selections.
Table entries and queries have constant size by `Prefix.lookup` and `Prefix.query_spec`. -/
theorem work (E : Finset (U × V)) :
    let R := E.image Prod.fst
    let d := (E.image Prod.snd).card
    ∑ u ∈ R, ∑ v ∈ R.erase u, pairBudget (common E u v).card ≤
      R.card ^ 2 * (2 * d * (Nat.clog 2 (d+1) + 1)) := by
  intro R d
  rw [pow_two,mul_assoc,← Nat.nsmul_eq_mul]
  refine sum_le_card_nsmul _ _ _ fun u _ => ?_
  apply le_trans _ (Nat.mul_le_mul_right _ (card_erase_le (s := R) (a := u)))
  rw [← Nat.nsmul_eq_mul]
  exact sum_le_card_nsmul _ _ _ fun v _ => pairBudget_le (card_filter_le _ _)

end Minlp.EnergyCycle
