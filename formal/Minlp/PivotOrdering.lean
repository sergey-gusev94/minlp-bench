module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Nat.Choose.Sum
public import Mathlib.Data.List.Perm.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Prefix-additive objectives on total orders

The criterion and subset recursion of `report/theory/pivot-local-ordering/method.tex`.
An order of a finite set is a list containing each member exactly once.
-/

namespace Minlp.PivotOrdering

open Finset

variable {ι : Type*} [DecidableEq ι]

def OrderOf (V : Finset ι) (L : List ι) : Prop :=
  L.Nodup ∧ L.toFinset = V

private theorem OrderOf.permute {V : Finset ι} {P Q : List ι}
    (h : OrderOf V P) (hp : P.Perm Q) : OrderOf V Q :=
  ⟨hp.nodup h.1, (List.toFinset_eq_of_perm _ _ hp).symm.trans h.2⟩

/-- Accumulate one arc per entry, starting after a predecessor set `S`. -/
noncomputable def path (w : Finset ι → ι → ℝ) (S : Finset ι) : List ι → ℝ
  | [] => 0
  | x :: xs => w S x + path w (insert x S) xs

theorem path_append (w : Finset ι → ι → ℝ) (S : Finset ι) (P Q : List ι) :
    path w S (P ++ Q) = path w S P + path w (S ∪ P.toFinset) Q := by
  induction P generalizing S with
  | nil => simp [path]
  | cons a P ih => simp [path, ih, insert_union, union_insert, add_assoc]

def PrefixAdditive (V : Finset ι) (f : List ι → ℝ) : Prop :=
  ∃ c : ℝ, ∃ w : Finset ι → ι → ℝ, ∀ L, OrderOf V L → f L = c + path w ∅ L

/-- The two adjacent swaps occur on opposite sides of any cut between
their positions. Either part of the middle segment may be empty. -/
def MixedZero (V : Finset ι) (f : List ι → ℝ) : Prop :=
  ∀ (A : List ι) a b B (C : List ι) c d D,
    OrderOf V ((A ++ a :: b :: B) ++ (C ++ c :: d :: D)) →
    f ((A ++ a :: b :: B) ++ (C ++ c :: d :: D)) -
    f ((A ++ b :: a :: B) ++ (C ++ c :: d :: D)) -
    f ((A ++ a :: b :: B) ++ (C ++ d :: c :: D)) +
    f ((A ++ b :: a :: B) ++ (C ++ d :: c :: D)) = 0

omit [DecidableEq ι] in
/-- Adjacent swaps generate every permutation, with validity transported
along the intermediate lists. -/
private theorem invariant (g : List ι → ℝ) (ok : List ι → Prop)
    (stable : ∀ {P Q : List ι}, P.Perm Q → ok P → ok Q)
    (swap : ∀ (A : List ι) a b B, ok (A ++ a :: b :: B) →
      g (A ++ a :: b :: B) = g (A ++ b :: a :: B))
    {P Q : List ι} (perm : P.Perm Q) (h : ok P) : g P = g Q := by
  suffices ∀ A : List ι, ok (A ++ P) → g (A ++ P) = g (A ++ Q) from this [] h
  clear h
  induction perm with
  | nil => intro A _; rfl
  | cons a _ ih =>
    intro A h
    simpa using ih (A ++ [a]) (by simpa)
  | swap a b B => exact fun A => swap A b a B
  | trans h₁ _ ih₁ ih₂ =>
    intro A h
    exact (ih₁ A h).trans (ih₂ A (stable (h₁.append_left A) h))

/-- First telescope the suffix swaps, then the prefix swaps. -/
theorem suffix_difference {V : Finset ι} {f : List ι → ℝ} (mixed : MixedZero V f)
    {P P' Q Q' : List ι} (hp : P.Perm P') (hq : Q.Perm Q') (ho : OrderOf V (P ++ Q)) :
    f (P ++ Q) - f (P ++ Q') = f (P' ++ Q) - f (P' ++ Q') := by
  refine invariant (fun X => f (X ++ Q) - f (X ++ Q')) (fun X => OrderOf V (X ++ Q))
    (fun e h => h.permute (e.append_right Q)) ?_ hp ho
  intro A a b B h
  have diff := invariant
    (fun Y => f ((A ++ a :: b :: B) ++ Y) - f ((A ++ b :: a :: B) ++ Y))
    (fun Y => OrderOf V ((A ++ a :: b :: B) ++ Y))
    (fun e h => h.permute (e.append_left _))
    (fun C c d D h' => by linarith only [mixed A a b B C c d D h']) hq h
  linarith only [diff]

/-- Choose a fixed reference list for each set. Its internal order is irrelevant. -/
noncomputable def arc (V : Finset ι) (f : List ι → ℝ) (S : Finset ι) (x : ι) : ℝ :=
  f (S.toList ++ x :: (V \ insert x S).toList) - f (S.toList ++ (V \ S).toList)

private theorem suffix_perm {P Q : List ι} {V : Finset ι} (h : OrderOf V (P ++ Q)) :
    Q.Perm (V \ P.toFinset).toList := by
  obtain ⟨_, hn, hd⟩ := List.nodup_append.mp h.1
  apply List.perm_of_nodup_nodup_toFinset_eq hn (nodup_toList _)
  rw [toList_toFinset, ← h.2, List.toFinset_append]
  ext i
  simp only [mem_sdiff, mem_union, List.mem_toFinset]
  exact ⟨fun hi => ⟨.inr hi, fun hp => hd i hp i hi rfl⟩,
    fun hi => hi.1.resolve_left hi.2⟩

private theorem telescope {V : Finset ι} {f : List ι → ℝ} (mixed : MixedZero V f)
    (P Q : List ι) (ho : OrderOf V (P ++ Q)) :
    f (P ++ Q) = f (P ++ (V \ P.toFinset).toList) + path (arc V f) P.toFinset Q := by
  induction Q generalizing P with
  | nil =>
    simp only [List.append_nil] at ho
    simp [ho.2, path]
  | cons x Q ih =>
    have later : OrderOf V ((P ++ [x]) ++ Q) := by simpa using ho
    have step := ih (P ++ [x]) later
    have tail := suffix_perm later
    simp only [List.toFinset_append, List.toFinset_cons, List.toFinset_nil, union_insert,
      union_empty, List.append_assoc, List.cons_append, List.nil_append] at step tail
    have full := suffix_perm ho
    have rev := (tail.cons x).symm.trans full
    have delta := suffix_difference mixed (List.toFinset_toList (List.nodup_append.mp ho.1).1).symm
      rev (ho.permute ((tail.cons x).append_left P))
    rw [path]
    unfold arc at *
    linarith only [step, delta]

/-- A mixed-difference test for all functions on the orders of a finite set. -/
theorem prefix_iff (V : Finset ι) (f : List ι → ℝ) :
    PrefixAdditive V f ↔ MixedZero V f := by
  constructor
  · rintro ⟨c₀, w, rep⟩ A a b B C c d D ho
    have hp := (List.Perm.swap b a B).append_left A
    have hq := (List.Perm.swap d c D).append_left C
    rw [rep _ ho, rep _ (ho.permute (hp.append_right _)),
      rep _ (ho.permute (hq.append_left _)), rep _ (ho.permute (hp.append hq))]
    simp only [path_append, List.toFinset_eq_of_perm _ _ hp]
    ring
  · intro hm
    refine ⟨f V.toList, arc V f, fun L h => ?_⟩
    simpa using telescope hm [] L h

section SubsetRecursion

variable (w : Finset ι → ι → ℝ)

/-- The minimum over incoming arcs of the subset lattice, indexed by the last entry. -/
noncomputable def value (T : Finset ι) : ℝ :=
  if h : T.Nonempty then
    let costs := T.attach.image (fun x => value (T.erase x.val) + w (T.erase x.val) x.val)
    costs.min' (h.attach.image _)
  else 0
termination_by T.card
decreasing_by exact card_lt_card (erase_ssubset x.property)

theorem last_arc {T : Finset ι} (h : T.Nonempty) :
    (∃ x ∈ T, value w T = value w (T.erase x) + w (T.erase x) x) ∧
    ∀ x ∈ T, value w T ≤ value w (T.erase x) + w (T.erase x) x := by
  let f (x : ↥T) := value w (T.erase x.val) + w (T.erase x.val) x.val
  let costs := T.attach.image f
  have m : costs.Nonempty := h.attach.image f
  rw [value, dite_eq_left h]
  constructor
  · obtain ⟨x, _, hx⟩ := mem_image.mp (min'_mem costs m)
    exact ⟨x, x.property, hx.symm⟩
  · intro x hx
    exact min'_le costs (f ⟨x, hx⟩) (mem_image.mpr ⟨⟨x, hx⟩, mem_attach T _, rfl⟩)

private theorem empty_value : value w ∅ = 0 := by rw [value]; simp

private theorem append_cost (P : List ι) (x : ι) :
    path w ∅ (P ++ [x]) = path w ∅ P + w P.toFinset x := by simp [path_append, path]

theorem value_le {P : List ι} (h : P.Nodup) : value w P.toFinset ≤ path w ∅ P := by
  induction P using List.reverseRec with
  | nil => simp [empty_value, path]
  | append_singleton P x ih =>
    obtain ⟨hp, _, no⟩ := List.nodup_append.mp h
    have hx : x ∉ P.toFinset := fun hm => no x (List.mem_toFinset.mp hm) x (by simp) rfl
    have last := (last_arc w (show (insert x P.toFinset : Finset ι).Nonempty from
      ⟨x, mem_insert_self ..⟩)).2 x (mem_insert_self ..)
    rw [erase_insert hx] at last
    simp only [append_cost, List.toFinset_append, List.toFinset_cons, List.toFinset_nil,
      union_insert, union_empty]
    exact last.trans (add_le_add_left (ih hp) _)

/-- Backtracking chooses any last entry attaining the recurrence. -/
inductive Trace : Finset ι → List ι → Prop
  | empty : Trace ∅ []
  | step {T : Finset ι} {x : ι} {P : List ι} (hx : x ∈ T)
      (best : value w T = value w (T.erase x) + w (T.erase x) x)
      (prev : Trace (T.erase x) P) : Trace T (P ++ [x])

theorem exists_trace (T : Finset ι) : ∃ P, Trace w T P := by
  induction T using Finset.strongInductionOn with
  | _ T ih =>
    rcases T.eq_empty_or_nonempty with rfl | h
    · exact ⟨_, .empty⟩
    obtain ⟨x, hx, best⟩ := (last_arc w h).1
    obtain ⟨P, hp⟩ := ih _ (erase_ssubset hx)
    exact ⟨_, .step hx best hp⟩

theorem trace_correct {T : Finset ι} {P : List ι} (h : Trace w T P) :
    OrderOf T P ∧ path w ∅ P = value w T := by
  induction h with
  | empty => simp [OrderOf, path, empty_value]
  | @step T x P hx best _ ih =>
    obtain ⟨⟨hp, hs⟩, hv⟩ := ih
    have ne : x ∉ P := by rw [← List.mem_toFinset, hs]; simp
    constructor
    · simp [OrderOf, List.nodup_append, hp, hs, insert_erase hx]
      exact fun i hi eq => ne (eq ▸ hi)
    · rw [append_cost, hv, hs, ← best]

theorem optimal_order {V : Finset ι} {f : List ι → ℝ} {c : ℝ}
    (rep : ∀ L, OrderOf V L → f L = c + path w ∅ L)
    {P : List ι} (h : Trace w V P) :
    OrderOf V P ∧ f P = c + value w V ∧ ∀ L, OrderOf V L → f P ≤ f L := by
  obtain ⟨hp, hv⟩ := trace_correct w h
  refine ⟨hp, by rw [rep P hp, hv], ?_⟩
  intro L hl
  rw [rep P hp, hv, rep L hl, ← hl.2]
  exact add_le_add_right (value_le w hl.1) _

end SubsetRecursion

section Pivots

/-- The value of the directed comparison `i precedes j` on a full order. -/
noncomputable def bit (i j : ι) : List ι → ℝ
  | [] => 0
  | x :: xs => if i = x then 1 else if j = x then 0 else bit i j xs

private theorem bit_left {P : List ι} {x y : ι} (hx : x ∉ P) (Q : List ι) :
    bit x y (P ++ x :: Q) = if y ∈ P.toFinset then 0 else 1 := by
  induction P with
  | nil => simp [bit]
  | cons a P ih =>
    obtain ⟨h, hn⟩ := not_or.mp (mt List.mem_cons.mpr hx)
    by_cases e : y = a <;> simp [bit, h, e, ih hn]

private theorem bit_right {P : List ι} {x y : ι} (hx : x ∉ P) (ne : y ≠ x) (Q : List ι) :
    bit y x (P ++ x :: Q) = if y ∈ P.toFinset then 1 else 0 := by
  induction P with
  | nil => simp [bit, ne]
  | cons a P ih =>
    obtain ⟨h, hn⟩ := not_or.mp (mt List.mem_cons.mpr hx)
    by_cases e : y = a <;> simp [bit, h, e, ih hn]

/-- Evaluate a comparison at the arc adding its pivot `x` after the set `S`. -/
noncomputable def localBit (S : Finset ι) (x : ι) (p : ι × ι) : ℝ :=
  if p.1 = x then (if p.2 ∈ S then 0 else 1) else (if p.1 ∈ S then 1 else 0)

theorem bit_at_pivot {P : List ι} {x : ι} (hx : x ∉ P) (Q : List ι)
    {p : ι × ι} (incident : p.1 = x ∨ p.2 = x) :
    bit p.1 p.2 (P ++ x :: Q) = localBit P.toFinset x p := by
  by_cases hi : p.1 = x
  · simp only [localBit, hi, ↓reduceIte, bit_left hx]
  · simp only [localBit, ite_eq_right hi, incident.resolve_left hi, bit_right hx hi]

private theorem single_arc (g : Finset ι → ℝ) (x : ι) {P Q : List ι} (hp : x ∉ P) (hq : x ∉ Q) :
    path (fun S y => if x = y then g S else 0) ∅ (P ++ x :: Q) = g P.toFinset := by
  have zero (L : List ι) (hn : x ∉ L) (S : Finset ι) :
      path (fun T y => if x = y then g T else 0) S L = 0 := by
    induction L generalizing S with
    | nil => rfl
    | cons a L ih =>
      obtain ⟨h, h'⟩ := not_or.mp (mt List.mem_cons.mpr hn)
      simp [path, h, ih h']
  rw [path_append, zero P hp, path, zero Q hq]
  simp

private theorem path_sum {τ : Type*} (terms : Finset τ) (w : τ → Finset ι → ι → ℝ)
    (L : List ι) (S : Finset ι) :
    path (fun T y => ∑ t ∈ terms, w t T y) S L = ∑ t ∈ terms, path (w t) S L := by
  induction L generalizing S with
  | nil => simp [path]
  | cons _ _ ih => simp [path, ih, sum_add_distrib]

/-- Term `t` uses a set of pairs `pairs t` and is charged when its pivot is added.
The term index set may include repetitions of the same monomial. -/
theorem pivot_cost {τ : Type*} (terms : Finset τ) (coeff : τ → ℝ)
    (pairs : τ → Finset (ι × ι)) (pivot : τ → ι) {V : Finset ι}
    (inside : ∀ t ∈ terms, pivot t ∈ V)
    (star : ∀ t ∈ terms, ∀ p ∈ pairs t, p.1 = pivot t ∨ p.2 = pivot t)
    {L : List ι} (h : OrderOf V L) :
    (∑ t ∈ terms, coeff t * ∏ p ∈ pairs t, bit p.1 p.2 L) =
    path (fun S x => ∑ t ∈ terms, if pivot t = x then
      coeff t * ∏ p ∈ pairs t, localBit S (pivot t) p else 0) ∅ L := by
  rw [path_sum terms (fun t S x => if pivot t = x then
      coeff t * ∏ p ∈ pairs t, localBit S (pivot t) p else 0)]
  refine sum_congr rfl fun t ht => ?_
  have mem : pivot t ∈ L := List.mem_toFinset.mp (h.2.symm ▸ inside t ht)
  obtain ⟨P, Q, rfl⟩ := List.append_of_mem mem
  obtain ⟨_, hn, hd⟩ := List.nodup_append.mp h.1
  have hp : pivot t ∉ P := fun hm => hd _ hm _ (by simp) rfl
  rw [single_arc (fun S => coeff t * ∏ p ∈ pairs t, localBit S (pivot t) p)
    (pivot t) hp (List.nodup_cons.mp hn).1]
  exact congrArg (coeff t * ·) (prod_congr rfl fun p hpt => bit_at_pivot hp Q (star t ht p hpt))

/-- The termwise pivot construction gives both the minimum value and a minimizing order. -/
theorem optimize_pivots {τ : Type*} (terms : Finset τ) (c : ℝ) (coeff : τ → ℝ)
    (pairs : τ → Finset (ι × ι)) (pivot : τ → ι) {V : Finset ι}
    (inside : ∀ t ∈ terms, pivot t ∈ V)
    (star : ∀ t ∈ terms, ∀ p ∈ pairs t, p.1 = pivot t ∨ p.2 = pivot t) :
    let f := fun L => c + ∑ t ∈ terms, coeff t * ∏ p ∈ pairs t, bit p.1 p.2 L
    let w := fun S x => ∑ t ∈ terms, if pivot t = x then
      coeff t * ∏ p ∈ pairs t, localBit S (pivot t) p else 0
    ∃ P, Trace w V P ∧ OrderOf V P ∧ f P = c + value w V ∧ ∀ L, OrderOf V L → f P ≤ f L := by
  intro f w
  obtain ⟨P, h⟩ := exists_trace w V
  exact ⟨P, h, optimal_order w (f := f) (c := c)
    (fun _ hl => congrArg (c + ·) (pivot_cost terms coeff pairs pivot inside star hl)) h⟩

end Pivots

section Quadratic

/-- Each unordered comparison appears in at most one orientation. -/
def Oriented (V : Finset ι) (E : Finset (ι × ι)) : Prop :=
  ∀ p ∈ E, p.1 ∈ V ∧ p.2 ∈ V ∧ p.1 ≠ p.2 ∧ p.swap ∉ E

def Apart (p r : ι × ι) : Prop := p.1 ≠ r.1 ∧ p.1 ≠ r.2 ∧ p.2 ≠ r.1 ∧ p.2 ≠ r.2

private def Flips (p : ι × ι) (a b : ι) : Prop := p = (a, b) ∨ p = (b, a)

noncomputable def bits (L : List ι) (p : ι × ι) := bit p.1 p.2 L

private theorem stable_bit {p : ι × ι} {a b : ι} (h : ¬ Flips p a b) (P Q : List ι) :
    bits (P ++ a :: b :: Q) p = bits (P ++ b :: a :: Q) p := by
  induction P with
  | nil =>
    obtain ⟨i, j⟩ := p
    simp only [Flips, Prod.mk.injEq] at h
    simp only [bits, List.nil_append, bit]
    split_ifs <;> grind
  | cons x xs ih =>
    unfold bits at *
    simp only [List.cons_append, bit, ih]

private theorem distinct {V : Finset ι} {A B C D : List ι} {a b c d : ι}
    (h : OrderOf V ((A ++ a :: b :: B) ++ (C ++ c :: d :: D))) : Apart (a, b) (c, d) := by
  obtain ⟨_, _, hd⟩ := List.nodup_append.mp h.1
  exact ⟨hd a (by simp) c (by simp), hd a (by simp) d (by simp),
    hd b (by simp) c (by simp), hd b (by simp) d (by simp)⟩

omit [DecidableEq ι] in
private theorem apart_of_flips {p r : ι × ι} {a b c d : ι} (h : Apart (a, b) (c, d))
    (hp : Flips p a b) (hr : Flips r c d) : Apart p r := by
  rcases hp with rfl | rfl <;> rcases hr with rfl | rfl <;>
    simp only [Apart] at * <;> tauto

private theorem flip_difference {V : Finset ι} {E : Finset (ι × ι)} (orient : Oriented V E)
    {p : ι × ι} (hp : p ∈ E) (P Q : List ι) (hx : p.1 ∉ P) (hy : p.2 ∉ P) {r : ι × ι} (hr : r ∈ E) :
    bits (P ++ p.1 :: p.2 :: Q) r - bits (P ++ p.2 :: p.1 :: Q) r =
      if r = p then 1 else 0 := by
  obtain ⟨_, _, hne, rev⟩ := orient p hp
  by_cases h : r = p
  · subst r
    simp only [bits, bit_left hx, bit_right hy hne]
    simp [hx, hy]
  have no : ¬ Flips r p.1 p.2 := fun flip =>
    flip.elim h fun e => rev (show (p.2, p.1) ∈ E from e ▸ hr)
  rw [stable_bit no, sub_self, ite_eq_right h]

/-- The coefficient on a product of distinct comparison bits after collecting
terms is `q p r + q r p`. Either orientation of a product may be used. -/
noncomputable def quadratic (E : Finset (ι × ι)) (c : ℝ)
    (l : ι × ι → ℝ) (q : ι × ι → ι × ι → ℝ) (x : ι × ι → ℝ) :=
  c + ∑ p ∈ E, l p * x p + ∑ p ∈ E, ∑ r ∈ E, q p r * x p * x r

omit [DecidableEq ι] in
private theorem quadratic_diff (E : Finset (ι × ι)) (c : ℝ)
    (l : ι × ι → ℝ) (q : ι × ι → ι × ι → ℝ) (x y z t : ι × ι → ℝ)
    (par : ∀ p ∈ E, t p = y p + z p - x p) :
    quadratic E c l q x - quadratic E c l q y - quadratic E c l q z + quadratic E c l q t =
    ∑ p ∈ E, ∑ r ∈ E, (q p r + q r p) * (x p - y p) * (x r - z r) := by
  have lin : (∑ p ∈ E, l p * x p) - (∑ p ∈ E, l p * y p) - (∑ p ∈ E, l p * z p)
      + (∑ p ∈ E, l p * t p) = 0 := by
    rw [← sum_sub_distrib, ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_eq_zero
    intro p hp
    rw [par p hp]
    ring
  have bil : (∑ p ∈ E, ∑ r ∈ E, q p r * x p * x r) -
      (∑ p ∈ E, ∑ r ∈ E, q p r * y p * y r) - (∑ p ∈ E, ∑ r ∈ E, q p r * z p * z r) +
      (∑ p ∈ E, ∑ r ∈ E, q p r * t p * t r) =
      (∑ p ∈ E, ∑ r ∈ E, (q p r + q r p) * (x p - y p) * (x r - z r)) := by
    simp only [add_mul, sum_add_distrib]
    rw [sum_comm (s := E) (t := E) (f := fun p r => q r p * (x p - y p) * (x r - z r))]
    simp only [← sum_sub_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun p hp => sum_congr rfl fun r hr => ?_
    rw [par p hp, par r hr]
    ring
  unfold quadratic
  linarith only [lin, bil]

private theorem swap_diff (E : Finset (ι × ι)) (c₀ : ℝ)
    (l : ι × ι → ℝ) (q : ι × ι → ι × ι → ℝ)
    {V : Finset ι} {A B C D : List ι} {a b c d : ι}
    (h : OrderOf V ((A ++ a :: b :: B) ++ (C ++ c :: d :: D))) :
    let X := bits ((A ++ a :: b :: B) ++ (C ++ c :: d :: D))
    let Y := bits ((A ++ b :: a :: B) ++ (C ++ c :: d :: D))
    let Z := bits ((A ++ a :: b :: B) ++ (C ++ d :: c :: D))
    let T := bits ((A ++ b :: a :: B) ++ (C ++ d :: c :: D))
    quadratic E c₀ l q X - quadratic E c₀ l q Y - quadratic E c₀ l q Z + quadratic E c₀ l q T =
    ∑ p ∈ E, ∑ r ∈ E, (q p r + q r p) * (X p - Y p) * (X r - Z r) := by
  apply quadratic_diff
  intro p _
  by_cases left : Flips p a b
  · have right : ¬ Flips p c d :=
      fun e => (apart_of_flips (distinct h) left e).1 rfl
    have same (P : List ι) : bits (P ++ (C ++ c :: d :: D)) p =
        bits (P ++ (C ++ d :: c :: D)) p := by
      simpa only [List.append_assoc] using stable_bit right (P ++ C) D
    rw [same, same]
    ring
  · have same (Q : List ι) : bits ((A ++ a :: b :: B) ++ Q) p =
        bits ((A ++ b :: a :: B) ++ Q) p := by
      simpa only [List.append_assoc, List.cons_append] using stable_bit left A (B ++ Q)
    rw [same, same]
    ring

private theorem extend {V : Finset ι} {L : List ι} (hn : L.Nodup) (hs : L.toFinset ⊆ V) :
    OrderOf V (L ++ (V \ L.toFinset).toList) := by
  constructor
  · refine List.nodup_append.mpr ⟨hn, nodup_toList _, ?_⟩
    intro i hi j hj eq
    exact (mem_sdiff.mp (mem_toList.mp hj)).2 (List.mem_toFinset.mpr (eq ▸ hi))
  · rw [List.toFinset_append, toList_toFinset, union_sdiff_of_subset hs]

/-- Disjoint comparison products are exactly the quadratic obstruction.
Placing the two pairs first isolates their collected coefficient. -/
theorem quadratic_iff {V : Finset ι} {E : Finset (ι × ι)} (orient : Oriented V E)
    (c₀ : ℝ) (l : ι × ι → ℝ) (q : ι × ι → ι × ι → ℝ) :
    PrefixAdditive V (fun L => quadratic E c₀ l q (bits L)) ↔
    ∀ p ∈ E, ∀ r ∈ E, Apart p r → q p r + q r p = 0 := by
  rw [prefix_iff]
  constructor
  · intro test p hp r hr sep
    obtain ⟨h₁, h₂, hp', _⟩ := orient p hp
    obtain ⟨h₃, h₄, hr', _⟩ := orient r hr
    obtain ⟨ac, ad, bc, bd⟩ := sep
    let P := [p.1, p.2, r.1, r.2]
    let D := (V \ P.toFinset).toList
    have hn : P.Nodup := by simp [P, hp', hr', ac, ad, bc, bd]
    have hs : P.toFinset ⊆ V := by
      intro i hi
      simp only [List.mem_toFinset, P, List.mem_cons, List.not_mem_nil, or_false] at hi
      rcases hi with rfl | rfl | rfl | rfl <;> assumption
    have h : OrderOf V (([] ++ p.1 :: p.2 :: []) ++ ([] ++ r.1 :: r.2 :: D)) :=
      extend hn hs
    have zero := test [] p.1 p.2 [] [] r.1 r.2 D h
    rw [swap_diff E c₀ l q h] at zero
    simp only [List.nil_append, List.cons_append] at zero
    have dx (u : ι × ι) (hu : u ∈ E) :
        bits (p.1 :: p.2 :: r.1 :: r.2 :: D) u - bits (p.2 :: p.1 :: r.1 :: r.2 :: D) u =
          if u = p then 1 else 0 :=
      flip_difference orient hp [] _ (by simp) (by simp) hu
    have dy (u : ι × ι) (hu : u ∈ E) :
        bits (p.1 :: p.2 :: r.1 :: r.2 :: D) u - bits (p.1 :: p.2 :: r.2 :: r.1 :: D) u =
          if u = r then 1 else 0 :=
      flip_difference orient hr [p.1, p.2] D (by simp [ac.symm, bc.symm])
        (by simp [ad.symm, bd.symm]) hu
    rw [sum_eq_single_of_mem p hp (fun u hu ne => sum_eq_zero fun v _ => by
      rw [dx u hu, ite_eq_right ne, mul_zero, zero_mul]),
      sum_eq_single_of_mem r hr (fun u hu ne => by rw [dy u hu, ite_eq_right ne, mul_zero]),
      dx p hp, dy r hr] at zero
    simpa using zero
  · intro no A a b B C c d D h
    rw [swap_diff E c₀ l q h]
    refine sum_eq_zero fun p hp => sum_eq_zero fun r hr => ?_
    by_cases left : Flips p a b
    · by_cases right : Flips r c d
      · rw [no p hp r hr (apart_of_flips (distinct h) left right), zero_mul, zero_mul]
      · have eq : bits ((A ++ a :: b :: B) ++ (C ++ c :: d :: D)) r =
            bits ((A ++ a :: b :: B) ++ (C ++ d :: c :: D)) r := by
          simpa only [List.append_assoc] using stable_bit right ((A ++ a :: b :: B) ++ C) D
        rw [eq, sub_self, mul_zero]
    · have eq : bits ((A ++ a :: b :: B) ++ (C ++ c :: d :: D)) p =
          bits ((A ++ b :: a :: B) ++ (C ++ c :: d :: D)) p := by
        simpa only [List.append_assoc, List.cons_append] using
          stable_bit left A (B ++ (C ++ c :: d :: D))
      rw [eq, sub_self, mul_zero, zero_mul]

end Quadratic

section Tables

/-- The linear and within-half terms of an arc at a fixed pivot. Use a
symmetric matrix of pair coefficients with zero diagonal for distinct pairs. -/
noncomputable def withinHalf (l : ι → ℝ) (a : ι → ι → ℝ) (S : Finset ι) : ℝ :=
  ∑ i ∈ S, l i + (∑ i ∈ S, ∑ j ∈ S, a i j) / 2

/-- The cross term for one fixed second half `B`. -/
noncomputable def cross (a : ι → ι → ℝ) (A B : Finset ι) : ℝ :=
  ∑ i ∈ A, ∑ j ∈ B, a i j

theorem split_arc (l : ι → ℝ) (a : ι → ι → ℝ) (sym : ∀ i j, a i j = a j i)
    {A B : Finset ι} (h : Disjoint A B) :
    withinHalf l a (A ∪ B) = withinHalf l a A + withinHalf l a B + cross a A B := by
  have eq : (∑ i ∈ B, ∑ j ∈ A, a i j) = ∑ i ∈ A, ∑ j ∈ B, a i j := by
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => sym j i
  simp only [withinHalf, cross, sum_union h, sum_add_distrib, eq]
  ring

/-- The cross table requires a single addition per nonempty first-half subset
once the sums over `B` have been tabulated. -/
theorem cross_step (a : ι → ι → ℝ) (A B : Finset ι) {x : ι} (hx : x ∉ A) :
    cross a (insert x A) B = (∑ j ∈ B, a x j) + cross a A B :=
  sum_insert hx

omit [DecidableEq ι] in
/-- Count all incoming arcs over the subset states. -/
theorem arc_count (V : Finset ι) :
    ∑ T ∈ V.powerset, T.card = V.card * 2 ^ (V.card - 1) := by
  rw [← Nat.sum_range_mul_choose]
  simpa [nsmul_eq_mul, mul_comm] using sum_powerset_apply_card (x := V) id

/-- Any binary mask indexing visits the tail of each arc before its head. -/
theorem mask_increases (rank : ι → ℕ) (S : Finset ι) {x : ι} (hx : x ∉ S) :
    (∑ i ∈ S, (2 : ℕ) ^ rank i) < ∑ i ∈ insert x S, (2 : ℕ) ^ rank i := by
  rw [sum_insert hx]
  exact Nat.lt_add_of_pos_left (Nat.pow_pos (by decide))

/-- Direct evaluation of `withinHalf` at each subset counts a nested sum,
a linear sum, a division and an addition. Sums start from zero. -/
def halfWork (L : Finset ι) : ℕ :=
  ∑ A ∈ L.powerset, (A.card ^ 2 + 2 * A.card + 2)

/-- For each pivot, build both tables. At block `B`, sum each of the `L.card`
rows over `B`, then allow one cross addition and five operations per subset
of `L` for the arc cost, adding the current value and comparing with the best.
This budget also charges slots where the pivot is already present. -/
def tableWork (n : ℕ) (L H : Finset ι) : ℕ :=
  n * (halfWork L + halfWork H +
    ∑ B ∈ H.powerset, (L.card * B.card + 6 * L.powerset.card))

/-- Both within-half tables, one cross table and its current row sums. -/
def tableSpace (n : ℕ) (L H : Finset ι) : ℕ :=
  n * (L.powerset.card + H.powerset.card + L.powerset.card + L.card)

private theorem square_bound (k : ℕ) : (k + 1) ^ 2 ≤ 3 * 2 ^ k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [pow_succ 2 k]
    by_cases small : k < 2
    · have h : k = 0 ∨ k = 1 := by omega
      rcases h with rfl | rfl <;> decide
    nlinarith only [ih, Nat.le_of_not_gt small]

omit [DecidableEq ι] in
private theorem half_bound (L : Finset ι) (n : ℕ) (h : L.card ≤ n) :
    halfWork L ≤ 2 ^ L.card * (n + 2) ^ 2 := by
  rw [← card_powerset, ← smul_eq_mul, ← sum_const]
  exact sum_le_sum fun A hA => by nlinarith [(card_le_card (mem_powerset.mp hA)).trans h]

omit [DecidableEq ι] in
/-- Explicit unit-cost bounds for balanced halves of an `n`-element index set.
The space count excludes the input and the main subset records. -/
theorem table_bounds (n : ℕ) (L H : Finset ι) (size : L.card + H.card = n)
    (lo : L.card ≤ H.card) (hi : H.card ≤ L.card + 1) :
    tableWork n L H ≤ 87 * n * 2 ^ n ∧ tableSpace n L H ≤ 4 * n * 2 ^ H.card := by
  have pow : (2 : ℕ) ^ L.card ≤ 2 ^ H.card := Nat.pow_le_pow_right (by decide) lo
  have span : (n + 2) ^ 2 ≤ 27 * 2 ^ L.card := by
    have h : n + 2 ≤ 3 * (L.card + 1) := by omega
    nlinarith only [Nat.pow_le_pow_left h 2, square_bound L.card]
  have hl := (half_bound L n (by omega)).trans (Nat.mul_le_mul pow span)
  have hh := (half_bound H n (by omega)).trans (Nat.mul_le_mul_left _ span)
  have block : (∑ B ∈ H.powerset, (L.card * B.card + 6 * L.powerset.card)) ≤
      2 ^ H.card * (27 * 2 ^ L.card + 6 * 2 ^ L.card) := by
    conv_rhs => rw [← card_powerset, ← smul_eq_mul, ← sum_const]
    refine sum_le_sum fun B hB => ?_
    rw [card_powerset]
    apply Nat.add_le_add_right
    have sub := card_le_card (mem_powerset.mp hB)
    rw [sq] at span
    exact (Nat.mul_le_mul (by omega) (by omega)).trans span
  constructor
  · rw [show (2 : ℕ) ^ n = 2 ^ L.card * 2 ^ H.card by rw [← pow_add, size], tableWork]
    exact (Nat.mul_le_mul_left n (Nat.add_le_add (Nat.add_le_add hl hh) block)).trans
      (by apply le_of_eq; ring)
  · simp only [tableSpace, card_powerset]
    rw [mul_comm 4 n, mul_assoc]
    apply Nat.mul_le_mul_left
    have := Nat.lt_two_pow_self (n := L.card)
    omega

end Tables

end Minlp.PivotOrdering
