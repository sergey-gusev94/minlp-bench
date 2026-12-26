module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Combinatorics.Enumerative.Stirling
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Fintype.Pi

@[expose] public section

/-!
# Equality patterns of the Potts separator

A pattern records which pairs on a separator have equal labels. Proving the
extension rule directly on this relation avoids choosing an order of classes.
It also identifies the fibers of restriction from a bag to its separator,
which gives the exact number of states and transitions.
-/

noncomputable section
namespace Minlp.Potts
open Finset Function
open scoped Classical

variable {V L : Type*}

def Same (s : Finset V) (x y : V → L) : Prop :=
  ∀ i ∈ s, ∀ j ∈ s, (x i = x j ↔ y i = y j)

theorem Same.symm {s : Finset V} {x y : V → L} (h : Same s x y) : Same s y x :=
  fun i hi j hj => (h i hi j hj).symm

private theorem card_images {A B : Type*} [DecidableEq A] [DecidableEq B]
    (s : Finset V) (f : V → A) (g : V → B)
    (h : ∀ i ∈ s, ∀ j ∈ s, (f i = f j ↔ g i = g j)) :
    (s.image f).card = (s.image g).card := by
  have hx (a) (ha : a ∈ s.image f) := mem_image.mp ha
  apply card_bij (fun a ha => g (hx a ha).choose)
  · exact fun a ha => mem_image_of_mem _ (hx a ha).choose_spec.1
  · intro a ha b hb he
    exact (hx a ha).choose_spec.2.symm.trans
      (((h _ (hx a ha).choose_spec.1 _ (hx b hb).choose_spec.1).mpr he).trans
        (hx b hb).choose_spec.2)
  · intro b hb
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hb
    have hf := mem_image_of_mem f hi
    exact ⟨f i, hf, (h _ (hx _ hf).choose_spec.1 _ hi).mp (hx _ hf).choose_spec.2⟩

variable [DecidableEq L]

theorem Same.count {s : Finset V} {x y : V → L} (h : Same s x y) :
    (s.image x).card = (s.image y).card := card_images s x y h

variable [Fintype L]

omit [DecidableEq L] in
theorem fresh {t : Finset L} (h : t.card < Fintype.card L) : ∃ a, a ∉ t := by
  obtain ⟨a, _, ha⟩ := exists_mem_notMem_of_card_lt_card (show t.card < #univ by simpa)
  exact ⟨a, ha⟩

/-- One representative per old class, and one representative of all unused
labels when a new class is possible. -/
def extensions (t : Finset L) : Finset L :=
  if h : t.card < Fintype.card L then insert (fresh h).choose t else t

theorem used_extension {t : Finset L} : t ⊆ extensions t := by
  unfold extensions
  split
  · exact subset_insert _ _
  · exact Subset.rfl

theorem extension_count (t : Finset L) :
    (extensions t).card = t.card + if t.card < Fintype.card L then 1 else 0 := by
  unfold extensions
  split
  · next h => rw [card_insert_of_notMem (fresh h).choose_spec]
  · next _ => simp

theorem extensions_nonempty [Nonempty L] (t : Finset L) : (extensions t).Nonempty := by
  rw [← card_pos, extension_count]
  have := Fintype.card_pos (α := L)
  split <;> omega

/-- Transport a choice made at one representative to another representative
of the same separator. An unused label may be replaced by any unused label. -/
theorem match_label {s : Finset V} {x y : V → L} (h : Same s x y) (a : L) :
    ∃ b ∈ extensions (s.image y), ∀ i ∈ s, (a = x i ↔ b = y i) := by
  by_cases ha : a ∈ s.image x
  · obtain ⟨j, hj, rfl⟩ := mem_image.mp ha
    exact ⟨y j, used_extension (mem_image_of_mem y hj), h j hj⟩
  · have lt : (s.image y).card < Fintype.card L := by
      rw [← h.count]
      exact lt_of_lt_of_le (by rw [card_insert_of_notMem ha]; exact Nat.lt_succ_self _)
        (card_le_univ (insert a (s.image x)))
    refine ⟨(fresh lt).choose, by simp [extensions, lt], fun i hi => ?_⟩
    exact iff_of_false (fun e => ha (e.symm ▸ mem_image_of_mem x hi))
      fun e => (fresh lt).choose_spec (e.symm ▸ mem_image_of_mem y hi)

variable [DecidableEq V]

omit [DecidableEq L] [Fintype L] in
theorem Same.extend {s : Finset V} {x y : V → L} {a b : L} (h : Same s x y)
    (he : ∀ i ∈ s, (a = x i ↔ b = y i)) (v : V) :
    Same (insert v s) (update x v a) (update y v b) := by
  intro i hi j hj
  by_cases ei : i = v <;> by_cases ej : j = v
  · simp [ei, ej]
  · simpa [ei, ej] using he j ((mem_insert.mp hj).resolve_left ej)
  · simpa [ei, ej, eq_comm] using he i ((mem_insert.mp hi).resolve_left ei)
  · simpa [ei, ej] using h i ((mem_insert.mp hi).resolve_left ei)
      j ((mem_insert.mp hj).resolve_left ej)

section Counts

abbrev Pattern (V : Type*) := V → V → Prop

def key (s : Finset V) (x : V → L) : Pattern V :=
  fun i j => i ∈ s ∧ j ∈ s ∧ x i = x j

omit [DecidableEq V] [DecidableEq L] [Fintype L] in
theorem key_eq {s : Finset V} {x y : V → L} : key s x = key s y ↔ Same s x y := by
  constructor
  · intro h i hi j hj
    simpa [key, hi, hj] using iff_of_eq (congrFun (congrFun h i) j)
  · intro h
    funext i j
    exact propext ⟨fun ⟨hi, hj, he⟩ => ⟨hi, hj, (h i hi j hj).mp he⟩,
      fun ⟨hi, hj, he⟩ => ⟨hi, hj, (h i hi j hj).mpr he⟩⟩

def classes (s : Finset V) (p : Pattern V) : ℕ := (s.image p).card

omit [DecidableEq V] [Fintype L] in
theorem classes_key (s : Finset V) (x : V → L) : classes s (key s x) = (s.image x).card := by
  apply card_images
  intro i hi j hj
  constructor
  · intro h
    simpa [key, hi, hj] using (congrFun h j).mpr (show key s x j j from ⟨hj,hj,rfl⟩)
  · intro h
    funext u
    simp [key, hi, hj, h]

private def restrictKey (s : Finset V) (p : Pattern V) : Pattern V :=
  fun i j => i ∈ s ∧ j ∈ s ∧ p i j

omit [DecidableEq L] [Fintype L] in
private theorem restrict_key (s : Finset V) (v : V) (x : V → L) :
    restrictKey s (key (insert v s) x) = key s x := by
  funext i j
  by_cases hi : i ∈ s <;> by_cases hj : j ∈ s <;> simp [key, restrictKey, hi, hj]

omit [DecidableEq L] [Fintype L] in
private theorem forget {s : Finset V} {v : V} (hv : v ∉ s) (x : V → L) (a : L) :
    key s (update x v a) = key s x := by
  apply key_eq.mpr
  intro i hi j hj
  simp [show i ≠ v from fun e => hv (e ▸ hi), show j ≠ v from fun e => hv (e ▸ hj)]

private theorem extension_inj {s : Finset V} {v : V} (hv : v ∉ s) {x : V → L}
    {a b : L} (ha : a ∈ extensions (s.image x)) (hb : b ∈ extensions (s.image x))
    (he : key (insert v s) (update x v a) = key (insert v s) (update x v b)) : a = b := by
  have agree (i) (hi : i ∈ s) : a = x i ↔ b = x i := by
    have hne : i ≠ v := fun e => hv (e ▸ hi)
    simpa [hne] using key_eq.mp he v (mem_insert_self _ _) i (mem_insert_of_mem hi)
  by_cases ha' : a ∈ s.image x
  · obtain ⟨i, hi, rfl⟩ := mem_image.mp ha'
    exact ((agree i hi).mp rfl).symm
  by_cases hb' : b ∈ s.image x
  · obtain ⟨i, hi, rfl⟩ := mem_image.mp hb'
    exact (agree i hi).mpr rfl
  unfold extensions at ha hb
  split at ha
  · rename_i h
    rw [dite_eq_left h] at hb
    exact ((mem_insert.mp ha).resolve_right ha').trans ((mem_insert.mp hb).resolve_right hb').symm
  · exact (ha' ha).elim

variable [Fintype V]

def states (L : Type*) [Fintype L] (s : Finset V) : Finset (Pattern V) :=
  (univ : Finset (V → L)).image (key s)

private theorem extension_sum {s : Finset V} {v : V} (hv : v ∉ s) (x : V → L)
    (g : ℕ → ℕ) :
    (∑ p ∈ states L (insert v s) with restrictKey s p = key s x, g (classes (insert v s) p)) =
      (s.image x).card * g (s.image x).card +
        if (s.image x).card < Fintype.card L then g ((s.image x).card + 1) else 0 := by
  let t := s.image x
  let f := fun a => g (insert a t).card
  have sum : (∑ a ∈ extensions t, f a) = t.card * g t.card +
      if t.card < Fintype.card L then g (t.card + 1) else 0 := by
    have base : (∑ a ∈ t, f a) = t.card * g t.card := by
      rw [sum_congr rfl (g := fun _ => g t.card)
        (fun a ha => by simp [f, insert_eq_of_mem ha]), sum_const]
      simp
    unfold extensions
    split
    · next h =>
      rw [sum_insert (fresh h).choose_spec, base, add_comm]
      simp [f, card_insert_of_notMem (fresh h).choose_spec]
    · next _ => simp [base]
  rw [← sum]
  symm
  apply sum_bij (fun a _ => key (insert v s) (update x v a))
  · intro a _
    exact mem_filter.mpr ⟨mem_image_of_mem _ (mem_univ _),
      (restrict_key s v _).trans (forget hv _ _)⟩
  · exact fun _ ha _ hb he => extension_inj hv ha hb he
  · intro p hp
    obtain ⟨hp, hr⟩ := mem_filter.mp hp
    obtain ⟨y, _, rfl⟩ := mem_image.mp hp
    rw [restrict_key] at hr
    have h := key_eq.mp hr
    obtain ⟨a, ha, he⟩ := match_label h (y v)
    refine ⟨a, ha, ?_⟩
    simpa using (key_eq.mpr (h.extend he v)).symm
  · intro a _
    rw [classes_key, image_insert, update_self]
    have he : s.image (update x v a) = t :=
      image_congr fun i hi => update_of_ne (show i ≠ v from fun e => hv (e ▸ hi)) _ _
    rw [he]

omit [DecidableEq L] in
private theorem class_bound (s : Finset V) {p} (hp : p ∈ states L s) :
    classes s p ≤ min (Fintype.card L) s.card := by
  classical
  obtain ⟨x, _, rfl⟩ := mem_image.mp hp
  rw [classes_key]
  exact le_min (card_le_univ _) card_image_le

omit [DecidableEq L] in
theorem bag_sum (L : Type*) [Fintype L] {s : Finset V} {v : V} (hv : v ∉ s)
    (g : ℕ → ℕ) :
    (∑ p ∈ states L (insert v s), g (classes (insert v s) p)) =
      ∑ p ∈ states L s, (classes s p * g (classes s p) +
        if classes s p < Fintype.card L then g (classes s p + 1) else 0) := by
  have res : Set.MapsTo (restrictKey s) (states L (insert v s)) (states L s) := by
    intro p hp
    obtain ⟨x, _, rfl⟩ := mem_image.mp hp
    rw [restrict_key]
    exact mem_image_of_mem _ (mem_univ _)
  rw [← sum_fiberwise_of_maps_to res]
  apply sum_congr rfl
  intro p hp
  obtain ⟨x, _, rfl⟩ := mem_image.mp hp
  rw [classes_key]
  exact extension_sum hv x g

/-- The number of transitions is exactly the number of bag patterns. -/
theorem transitions (L : Type*) [Fintype L] {s : Finset V} {v : V} (hv : v ∉ s) :
    (∑ p ∈ states L s, (classes s p + if classes s p < Fintype.card L then 1 else 0)) =
      (states L (insert v s)).card := by
  simpa using (bag_sum L hv (fun _ => 1)).symm

theorem by_classes (L : Type*) [Fintype L] [Nonempty L] (s : Finset V)
    (k : ℕ) (hk : k ≤ Fintype.card L) :
    #{p ∈ states L s | classes s p = k} = Nat.stirlingSecond s.card k := by
  induction s using Finset.induction_on generalizing k with
  | empty =>
    have he : states L (∅ : Finset V) = {fun _ _ => False} := by
      unfold states
      ext p
      have em (a : V → L) : key (∅ : Finset V) a = fun _ _ => False := by
        funext i j
        simp [key]
      simp [em, eq_comm]
    rw [he]
    cases k <;> simp [classes]
  | @insert v s hv ih =>
    rw [card_insert_of_notMem hv, card_filter, bag_sum L hv (fun i => if i = k then 1 else 0)]
    cases k with
    | zero =>
      apply sum_eq_zero
      intro p _
      by_cases he : classes s p = 0 <;> simp [he]
    | succ k =>
      rw [Nat.stirlingSecond_succ_succ, ← ih _ hk, ← ih k (by omega), card_filter,
        card_filter, mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro p _
      by_cases he : classes s p = k
      · simp [he, show k < Fintype.card L by omega]
      by_cases he' : classes s p = k + 1
      · simp [he']
      simp [he, he']

/-- Restricted Bell number for at most `q` classes. -/
def beta (q n : ℕ) := ∑ k ∈ range (min q n + 1), Nat.stirlingSecond n k

theorem beta_mono {q : ℕ} (hq : 0 < q) : Monotone (beta q) := by
  apply monotone_nat_of_le_succ
  intro n
  cases n with
  | zero =>
    simp [beta, min_eq_right (show 1 ≤ q from hq), sum_range_succ, Nat.stirlingSecond_self]
  | succ n =>
    unfold beta
    have sub : range (min q (n + 1) + 1) ⊆ range (min q (n + 1 + 1) + 1) :=
      range_mono (by omega)
    refine le_trans ?_ (sum_le_sum_of_subset sub)
    apply sum_le_sum
    intro k _
    cases k with
    | zero => simp
    | succ k =>
      rw [Nat.stirlingSecond_succ_succ (n + 1) k, Nat.succ_mul]
      omega

/-- Separator table sizes for the quotient and labelled variants. -/
theorem state_count (L : Type*) [Fintype L] [Nonempty L] (s : Finset V) :
    (states L s).card = beta (Fintype.card L) s.card := by
  unfold beta
  have res : Set.MapsTo (classes s) (states L s) (range (min (Fintype.card L) s.card + 1)) :=
    fun _ hp => mem_range.mpr (Nat.lt_succ_of_le (class_bound s hp))
  rw [card_eq_sum_card_fiberwise res]
  apply sum_congr rfl
  intro k hk
  exact by_classes L s k ((Nat.le_of_lt_succ (mem_range.mp hk)).trans (min_le_left _ _))

omit [Fintype V] in
theorem labelled_count (L : Type*) [Fintype L] (s : Finset V) :
    Fintype.card (↥s → L) = Fintype.card L ^ s.card := by
  rw [Fintype.card_fun, Fintype.card_coe]

end Counts
end Minlp.Potts
