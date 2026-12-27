module

public import Minlp.ConcaveCount

@[expose] public section

/-!
# The simultaneous crossing sweep

An event is a *value* of the parameter. Its connected components can
contain more than two lines, and distinct heights may change at the
same event. Only cuts strictly inside these blocks are evaluated.
-/

noncomputable section
open Finset
namespace Minlp.ConcaveCount.Model

variable {I K : Type*} [LinearOrder I] [Fintype I]
  [Field K] [LinearOrder K] [IsStrictOrderedRing K] (M : Model I K)

def initial := key M.t M.a

def leftKey (u : K) := key (M.score u) M.t

def rightKey (u : K) := key (M.score u) (-M.t)

def cross (p : I × I) := (M.a p.1 - M.a p.2) / (M.t p.1 - M.t p.2)

def pairs : Finset (I × I) :=
  ((univ ×ˢ univ).filter fun p : I × I => p.1 < p.2).filter fun p => M.t p.1 ≠ M.t p.2

def events : Finset K := M.pairs.image M.cross

/-- The event graph connects only pairs of different slopes. -/
def Edge (u : K) (i j : I) := M.score u i = M.score u j ∧ M.t i ≠ M.t j

section Pair
omit [Fintype I]

omit [LinearOrder I] in
theorem crosses {u : K} {i j : I} (h : M.t i ≠ M.t j) :
    M.cross (i,j) = u ↔ M.score u i = M.score u j := by
  change (M.a i - M.a j) / (M.t i - M.t j) = u ↔ _
  rw [div_eq_iff (sub_ne_zero.mpr h)]
  unfold score
  constructor <;> intro e <;> linarith

theorem left_cmp {i j : I} (h : M.t i < M.t j) (u : K) :
    M.leftKey u i ≤ M.leftKey u j ↔ u ≤ M.cross (i,j) := by
  change _ ↔ u ≤ (M.a i - M.a j) / (M.t i - M.t j)
  rw [le_div_iff_of_neg (sub_neg.mpr h)]
  simp only [leftKey, key_le, score, h.le, h.ne]
  constructor <;> intro e <;> simp_all <;> linarith

theorem right_cmp {i j : I} (h : M.t i < M.t j) (u : K) :
    M.rightKey u i ≤ M.rightKey u j ↔ u < M.cross (i,j) := by
  change _ ↔ u < (M.a i - M.a j) / (M.t i - M.t j)
  rw [lt_div_iff_of_neg (sub_neg.mpr h)]
  simp only [rightKey, key_le, Pi.neg_apply, neg_le_neg_iff, not_le.mpr h]
  unfold score
  constructor
  · rintro ⟨hle, hne⟩
    have ne : M.a i - u*M.t i ≠ M.a j - u*M.t j := fun e => (hne e).1
    linarith [lt_of_le_of_ne hle ne]
  · intro lt
    exact ⟨by linarith, fun e => by exfalso; linarith⟩

omit [LinearOrder I] [IsStrictOrderedRing K] in
/-- It suffices to check equal slopes and one orientation of every
crossing pair, since the index makes both orders strict on distinct items. -/
private theorem agree {α : Type*} [LinearOrder α] {v w : I → α}
    (hv : Function.Injective v) (hw : Function.Injective w)
    (eq : ∀ i j, M.t i = M.t j → (v i ≤ v j ↔ w i ≤ w j))
    (lt : ∀ i j, M.t i < M.t j → (v i ≤ v j ↔ w i ≤ w j)) (i j : I) :
    v i ≤ v j ↔ w i ≤ w j := by
  rcases lt_trichotomy (M.t i) (M.t j) with h|h|h
  · exact lt i j h
  · exact eq i j h
  have ne : i ≠ j := fun e => h.ne (congrArg M.t e.symm)
  rw [← not_lt, ← not_lt (a := w j), lt_iff_le_and_ne, lt_iff_le_and_ne,
    and_iff_left (hv.ne ne.symm), and_iff_left (hw.ne ne.symm), lt j i h]

omit [IsStrictOrderedRing K] in
/-- All lines at an event height are contiguous on either side. -/
theorem contiguous (u : K) (q : I → K) {i j k : I}
    (hij : key (M.score u) q i ≤ key (M.score u) q j)
    (hjk : key (M.score u) q j ≤ key (M.score u) q k)
    (e : M.score u i = M.score u k) : M.score u j = M.score u i :=
  ((key_le.mp hjk).1.trans_eq e.symm).antisymm (key_le.mp hij).1

omit [IsStrictOrderedRing K] [LinearOrder I] in
theorem component {u : K} {i j : I} (edge : M.Edge u i j) (k : I) :
    Relation.ReflTransGen (M.Edge u) i k ↔ M.score u i = M.score u k := by
  constructor
  · intro h
    induction h with
    | refl => rfl
    | tail _ e ih => exact ih.trans e.1
  intro eq
  by_cases h : M.t i = M.t k
  · exact (Relation.ReflTransGen.single edge).tail
      ⟨edge.1.symm.trans eq, fun h' => edge.2 (h.trans h'.symm)⟩
  exact Relation.ReflTransGen.single ⟨eq,h⟩

/-- At a shared height the two orders are opposite weight orders,
both breaking ties by index. -/
theorem block_order {u : K} {i j : I} (eq : M.score u i = M.score u j) :
    (M.leftKey u i ≤ M.leftKey u j ↔ M.t i < M.t j ∨ M.t i = M.t j ∧ i ≤ j) ∧
    (M.rightKey u i ≤ M.rightKey u j ↔ M.t j < M.t i ∨ M.t i = M.t j ∧ i ≤ j) := by
  simp [leftKey, rightKey, key, Prod.Lex.toLex_le_toLex, eq]

theorem unchanged {u : K} {i j : I} (hn : ¬M.Edge u i j) :
    M.leftKey u i ≤ M.leftKey u j ↔ M.rightKey u i ≤ M.rightKey u j := by
  by_cases eq : M.score u i = M.score u j
  · have h : M.t i = M.t j := by_contra fun h => hn ⟨eq,h⟩
    simp [leftKey, rightKey, key_le, h]
  simp [leftKey, rightKey, key_le, eq]

end Pair

theorem cross_mem {i j : I} (h : M.t i ≠ M.t j) : M.cross (i,j) ∈ M.events := by
  have ne : i ≠ j := fun e => h (congrArg M.t e)
  rcases ne.lt_or_gt with e|e
  · exact mem_image.mpr ⟨(i,j),by simp [pairs, h, e],rfl⟩
  refine mem_image.mpr ⟨(j,i),by simp [pairs, e, h.symm],?_⟩
  exact (M.crosses h.symm).mpr ((M.crosses h).mp rfl).symm

/-- Before the first event, or on the whole line if there is no event. -/
theorem start {x : K} (hx : ∀ u ∈ M.events, x ≤ u) (i j : I) :
    M.initial i ≤ M.initial j ↔ M.leftKey x i ≤ M.leftKey x j := by
  refine M.agree (v := M.initial) (w := M.leftKey x)
    (key_injective _ _) (key_injective _ _) ?_ ?_ i j
  · intro a b h
    simp [initial, leftKey, key_le, score, h]
  · intro a b h
    rw [M.left_cmp h]
    simp [initial, key_le, h.le, h.ne, hx _ (M.cross_mem h.ne)]

/-- A right-hand order stays valid up to the next event, even if
several blocks move simultaneously at that next event. -/
theorem adjacent {x y : K} (lt : x < y)
    (gap : ∀ u ∈ M.events, x < u → y ≤ u) (i j : I) :
    M.rightKey x i ≤ M.rightKey x j ↔ M.leftKey y i ≤ M.leftKey y j := by
  refine M.agree (v := M.rightKey x) (w := M.leftKey y)
    (key_injective _ _) (key_injective _ _) ?_ ?_ i j
  · intro a b h
    simp [rightKey, leftKey, key_le, score, h]
  · intro a b h
    rw [M.right_cmp h, M.left_cmp h]
    exact ⟨gap _ (M.cross_mem h.ne), lt.trans_le⟩

/-- A cut splits a nontrivial component if and only if it splits an edge. -/
def Inside (u : K) (S : Finset I) := ∃ i ∈ S, ∃ j ∉ S, M.Edge u i j

omit [IsStrictOrderedRing K] [Fintype I] [LinearOrder I] in
theorem inside_iff {u : K} {S : Finset I} :
    M.Inside u S ↔ ∃ i ∈ S, ∃ j ∉ S, Relation.ReflTransGen (M.Edge u) i j := by
  constructor
  · rintro ⟨i,hi,j,hj,e⟩
    exact ⟨i,hi,j,hj,.single e⟩
  rintro ⟨i,hi,j,hj,path⟩
  induction path with
  | refl => exact absurd hi hj
  | @tail j k _ e ih =>
    by_cases h : j ∈ S
    · exact ⟨j,h,k,hj,e⟩
    exact ih h

/-- The initial prefix and exactly those right-hand prefixes whose
cuts lie strictly inside some updated block. -/
def Visited (k : ℕ) (S : Finset I) :=
  S = first M.initial k ∨ ∃ u ∈ M.events, S = first (M.rightKey u) k ∧ M.Inside u S

theorem stable {u : K} {k : ℕ} (hk : k ≤ Fintype.card I)
    (h : ¬ M.Inside u (first (M.rightKey u) k)) :
    first (M.rightKey u) k = first (M.leftKey u) k := by
  apply (first_iff (v := M.leftKey u) (key_injective _ _) (first_card _ hk)).mpr
  intro i hi j hj
  exact (M.unchanged (u := u) (i := i) (j := j) (fun e => h ⟨i,hi,j,hj,e⟩)).mpr
    (first_le _ hi hj)

private def past (x : K) := M.events.filter (· < x)

/-- Induct back through the distinct events. If the last event before x
did not split this prefix, that prefix was already present. -/
theorem visited (x : K) {k : ℕ} (hk : k ≤ Fintype.card I) :
    M.Visited k (first (M.leftKey x) k) := by
  induction x using (measure (fun x => (M.past x).card)).wf.induction with
  | h x ih =>
    by_cases ne : (M.past x).Nonempty
    · let u := (M.past x).max' ne
      have mem : u ∈ M.past x := max'_mem _ ne
      obtain ⟨hu,lt⟩ := mem_filter.mp mem
      have gap : ∀ v ∈ M.events, u < v → x ≤ v := by
        intro v hv uv
        exact le_of_not_gt fun vx => uv.not_ge (le_max' (M.past x) v (mem_filter.mpr ⟨hv,vx⟩))
      have eq : first (M.leftKey x) k = first (M.rightKey u) k :=
        (first_iff (v := M.rightKey u) (key_injective _ _) (first_card _ hk)).mpr
          fun i hi j hj => (M.adjacent lt gap i j).mpr (first_le _ hi hj)
      rw [eq]
      by_cases h : M.Inside u (first (M.rightKey u) k)
      · exact .inr ⟨u,hu,rfl,h⟩
      rw [M.stable hk h]
      apply ih u
      change (M.past u).card < (M.past x).card
      apply card_lt_card
      refine ⟨fun v hv => ?_,fun sub => (lt_irrefl u) (mem_filter.mp (sub mem)).2⟩
      obtain ⟨hv,vu⟩ := mem_filter.mp hv
      exact mem_filter.mpr ⟨hv,vu.trans lt⟩
    · have none : ∀ u ∈ M.events, x ≤ u :=
        fun u hu => le_of_not_gt fun ux => ne ⟨u,mem_filter.mpr ⟨hu,ux⟩⟩
      exact .inl ((first_iff (v := M.initial) (key_injective _ _) (first_card _ hk)).mpr
        fun i hi j hj => (M.start none i j).mpr (first_le _ hi hj))

/-- Each support is matched or improved at exactly its own cardinality. -/
theorem sweep (S : Finset I) :
    ∃ P : Finset I, M.Visited S.card P ∧ P.card = S.card ∧ M.obj P ≤ M.obj S :=
  ⟨_, M.visited (2*M.A*M.weight S) (card_le_univ S), first_card _ (card_le_univ S),
    M.prefix_coverage S M.t⟩

def Feasible (l h : ℕ) (S : Finset I) := l ≤ S.card ∧ S.card ≤ h

/-- A chord certificate requires only prefix comparisons, including
the comparisons establishing the validity of both weight bounds. -/
theorem chord_scan {l h : ℕ} {lo hi : K} (S : Finset I)
    (bounds : ∀ k, l ≤ k → k ≤ h →
      lo ≤ M.weight (first M.initial k) ∧ M.weight (first (key (-M.t) M.a) k) ≤ hi)
    (best : ∀ k, l ≤ k → k ≤ h →
      M.chord lo hi S ≤ M.chord lo hi (first (M.leftKey (M.A*(lo+hi))) k))
    (endpoint : M.weight S = lo ∨ M.weight S = hi) :
    ∀ T, Feasible l h T → M.obj S ≤ M.obj T := by
  intro T ht
  obtain ⟨low, high⟩ := bounds T.card ht.1 ht.2
  obtain ⟨minT,maxT⟩ := M.extrema T
  apply M.chord_certificate endpoint ⟨low.trans minT, maxT.trans high⟩
  exact (best T.card ht.1 ht.2).trans
    (add_le_add_right (linear (M.score (M.A*(lo+hi))) M.t T).1 _)

/-- Comparing a candidate with the evaluated supports suffices for
comparison with every feasible support. -/
theorem best_iff {l h : ℕ} (P : Finset I) :
    (∀ S, Feasible l h S → M.Visited S.card S → M.obj P ≤ M.obj S) ↔
    (∀ S, Feasible l h S → M.obj P ≤ M.obj S) := by
  refine ⟨fun best S hs => ?_, fun best S hs _ => best S hs⟩
  obtain ⟨T,v,eq,le⟩ := M.sweep S
  exact (best T (by simpa [Feasible, eq] using hs) (eq.symm ▸ v)).trans le

/-- A complete sweep over any valid count interval finds a global optimum. -/
theorem optimal {l h : ℕ} (hl : l ≤ h) (hh : h ≤ Fintype.card I) :
    ∃ P : Finset I, Feasible l h P ∧ M.Visited P.card P ∧
      ∀ S, Feasible l h S → M.obj P ≤ M.obj S := by
  let all := (univ : Finset I).powerset.filter fun S => l ≤ S.card ∧ S.card ≤ h
  have mem (S : Finset I) : S ∈ all ↔ Feasible l h S := by simp [all, Feasible]
  have ne : all.Nonempty := by
    refine ⟨first M.initial l,(mem _).mpr ?_⟩
    simp [Feasible, first_card _ (hl.trans hh), hl]
  obtain ⟨S,hs,best⟩ := exists_min_image all M.obj ne
  obtain ⟨P,v,eq,le⟩ := M.sweep S
  exact ⟨P,by simpa [Feasible, eq] using (mem S).mp hs, eq.symm ▸ v,
    fun T ht => le.trans (best T ((mem T).mpr ht))⟩

section Counting

omit [IsStrictOrderedRing K] in
theorem event_bound : M.events.card ≤ M.pairs.card ∧
    M.pairs.card ≤ (Fintype.card I).choose 2 := by
  refine ⟨card_image_le, (card_filter_le _ _).trans_eq ?_⟩
  rw [card_product_filter_lt, card_univ]

def atEvent (u : K) := M.pairs.filter fun p => M.cross p = u

/-- Count a line at most once at each event even if it meets several others. -/
def active (u : K) := (M.atEvent u).image Prod.fst ∪ (M.atEvent u).image Prod.snd

theorem active_of_edge {u : K} {i j : I} (e : M.Edge u i j) : i ∈ M.active u := by
  have ne : i ≠ j := fun h => e.2 (congrArg M.t h)
  rcases ne.lt_or_gt with h|h
  · exact mem_union_left _ (mem_image.mpr ⟨(i,j),mem_filter.mpr
      ⟨by simp [pairs,h,e.2],(M.crosses e.2).mpr e.1⟩,rfl⟩)
  exact mem_union_right _ (mem_image.mpr ⟨(j,i),mem_filter.mpr
    ⟨by simp [pairs,h,e.2.symm],(M.crosses e.2.symm).mpr e.1.symm⟩,rfl⟩)

omit [IsStrictOrderedRing K] in
theorem active_bound : ∑ u ∈ M.events, (M.active u).card ≤ 2 * M.pairs.card := by
  have eq : M.pairs.card = ∑ u ∈ M.events, (M.atEvent u).card :=
    card_eq_sum_card_fiberwise fun _ h => mem_image_of_mem M.cross h
  rw [eq, mul_sum]
  apply sum_le_sum
  intro u _
  rw [two_mul]
  exact (card_union_le _ _).trans (Nat.add_le_add card_image_le card_image_le)

open scoped Classical in
def cuts (u : K) := (range (Fintype.card I + 1)).filter fun k =>
  M.Inside u (first (M.rightKey u) k)

/-- Charge a cut to its last line, which belongs to a moving block.
The position of that line determines the cut uniquely. -/
theorem cuts_le_active (u : K) : (M.cuts u).card ≤ (M.active u).card := by
  classical
  let rank (i : I) := (univ.filter fun j => M.rightKey u j ≤ M.rightKey u i).card
  suffices M.cuts u ⊆ (M.active u).image rank from (card_le_card this).trans card_image_le
  intro k hk
  let S := first (M.rightKey u) k
  obtain ⟨hr,i,hi,j,hj,e⟩ := mem_filter.mp hk
  obtain ⟨m,hm,top⟩ := exists_max_image S (M.rightKey u) ⟨i,hi⟩
  have eq := M.contiguous u (-M.t) (top i hi) (first_le _ hm hj) e.1
  have move : m ∈ M.active u := by
    by_cases h : M.t m = M.t i
    · exact M.active_of_edge (j := j) ⟨eq.trans e.1, fun he => e.2 (h.symm.trans he)⟩
    exact M.active_of_edge (j := i) ⟨eq,h⟩
  refine mem_image.mpr ⟨m,move,?_⟩
  have cut : (univ.filter fun j => M.rightKey u j ≤ M.rightKey u m) = S := by
    ext a
    rw [mem_filter, and_iff_right (mem_univ a)]
    refine ⟨fun le => ?_, top a⟩
    by_contra hn
    have inj : Function.Injective (M.rightKey u) := key_injective _ _
    exact hn ((inj (le.antisymm (first_le _ hm hn))).symm ▸ hm)
  exact (congrArg Finset.card cut).trans (first_card _ (Nat.le_of_lt_succ (mem_range.mp hr)))

/-- At most two reevaluations per crossing pair in aggregate, before
restricting to the admissible count interval. -/
theorem cut_bound : ∑ u ∈ M.events, (M.cuts u).card ≤ 2 * M.pairs.card :=
  (sum_le_sum (fun u _ => M.cuts_le_active u)).trans M.active_bound

end Counting
end Minlp.ConcaveCount.Model
