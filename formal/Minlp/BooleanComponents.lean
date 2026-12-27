module

public import Minlp.BooleanWidth
public import Mathlib.Data.List.Chain
public import Mathlib.Data.List.Nodup
public import Mathlib.Data.Nat.Find

@[expose] public section

/-!
# Placing a level along paths and cycles

The two-sided degree test in `report/topics/boolean-exact/method.tex`.
A component is recorded by a simple walk listing its vertices once.
Only the edge between the endpoints can be missing from the traversal.
The width estimate applies to every direction of traversal, every cycle
start, and every tie order among components of the same surplus.
-/

noncomputable section
namespace Minlp.BooleanWidth

open Finset
open scoped Classical

variable {V : Type*} [DecidableEq V]

/-- A transition from the old level to the fresh level. We read the
adjacency relation in the direction from old to fresh. -/
structure Slot (V : Type*) where
  edge : V → V → Prop
  old : Finset V
  fresh : Finset V
  separate : Disjoint old fresh
  outDegree : ∀ x ∈ old, (fresh.bipartiteAbove edge x).card ≤ 2
  inDegree : ∀ y ∈ fresh, (old.bipartiteBelow edge y).card ≤ 2

namespace Slot
variable (S : Slot V)

/-- The undirected slot graph, ignoring all other interactions. -/
def Adj (x y : V) : Prop :=
  (x ∈ S.old ∧ y ∈ S.fresh ∧ S.edge x y) ∨ (y ∈ S.old ∧ x ∈ S.fresh ∧ S.edge y x)

omit [DecidableEq V] in
theorem reverse_edge {x y : V} (h : S.Adj x y) : S.Adj y x := h.symm

omit [DecidableEq V] in
theorem irreflexive (x : V) : ¬S.Adj x x := by
  rintro (⟨a,b,_⟩ | ⟨a,b,_⟩) <;> exact disjoint_left.mp S.separate a b

private theorem pair_only {A : Finset V} (h : A.card ≤ 2) {x y z : V}
    (hx : x ∈ A) (hy : y ∈ A) (ne : x ≠ y) (hz : z ∈ A) : z = x ∨ z = y := by
  have sub : ({x,y} : Finset V) ⊆ A := insert_subset hx (singleton_subset_iff.mpr hy)
  have eq := eq_of_subset_of_card_le sub (by rw [card_pair ne]; exact h)
  rw [← eq] at hz
  simpa using hz

/-- A walk visiting two distinct neighbors exhausts the degree budget. -/
theorem saturated {x y z w : V} (hx : S.Adj y x) (hz : S.Adj y z) (ne : x ≠ z)
    (hw : S.Adj y w) : w = x ∨ w = z := by
  by_cases h : y ∈ S.old
  · have side (a : V) (e : S.Adj y a) : a ∈ S.fresh.bipartiteAbove S.edge y := by
      rcases e with ⟨_,a₁,a₂⟩ | ⟨_,b,_⟩
      · exact (mem_bipartiteAbove _).mpr ⟨a₁,a₂⟩
      exact (disjoint_left.mp S.separate h b).elim
    exact pair_only (S.outDegree _ h) (side x hx) (side z hz) ne (side w hw)
  · have side (a : V) (e : S.Adj y a) :
        y ∈ S.fresh ∧ a ∈ S.old.bipartiteBelow S.edge y := by
      rcases e with ⟨b,_⟩ | ⟨a₁,b,a₂⟩
      · exact (h b).elim
      exact ⟨b,(mem_bipartiteBelow _).mpr ⟨a₁,a₂⟩⟩
    exact pair_only (S.inDegree _ (side x hx).1) (side x hx).2 (side z hz).2 ne (side w hw).2

/-- The walk contains every neighbor of each of its vertices. -/
def Closed (l : List V) : Prop := ∀ x ∈ l, ∀ y, S.Adj x y → y ∈ l

structure Component (l : List V) : Prop where
  nonempty : l ≠ []
  simple : l.Nodup
  chain : l.IsChain S.Adj
  closed : S.Closed l

/-- Prefer an old endpoint of a path. A cycle has no vertex of degree one. -/
def OldFirst (l : List V) : Prop :=
  ∀ h : l ≠ [], l.getLast h ∈ S.old →
    (∀ x y, S.Adj (l.getLast h) x → S.Adj (l.getLast h) y → x = y) → l.head h ∈ S.old

def side (A : Finset V) (l : List V) : List V := l.filter fun x => decide (x ∈ A)

def surplus (l : List V) : ℤ :=
  ((side S.fresh l).length : ℤ) - (side S.old l).length

/-- The placement rule retains the fresh vertices in traversal order. -/
def place (parts : List (List V)) : List V := side S.fresh parts.flatten

structure Ordered (parts : List (List V)) : Prop where
  components : ∀ l ∈ parts, S.Component l
  unique : parts.flatten.Nodup
  cover : parts.flatten.toFinset = S.old ∪ S.fresh
  sorted : parts.Pairwise fun l r => S.surplus l ≤ S.surplus r

/-- A witness that the current prefix has finished with an old vertex.
Old vertices outside the prefix, even isolated ones, are not counted. -/
def released (l : List V) : Finset V :=
  S.old.filter fun x => x ∈ l ∧ ∀ y, S.Adj x y → y ∈ l

private lemma mem_released {x : V} {l : List V} :
    x ∈ S.released l ↔ x ∈ S.old ∧ x ∈ l ∧ ∀ y, S.Adj x y → y ∈ l :=
  mem_filter

private theorem mono {a b : List V} (sub : a ⊆ b) : S.released a ⊆ S.released b := by
  intro x hx
  obtain ⟨m,t,h⟩ := (S.mem_released).mp hx
  exact (S.mem_released).mpr ⟨m,sub t,fun y hy => sub (h y hy)⟩

/-- Between each successive pair of fresh vertices in a simple walk is
a distinct old vertex whose only neighbors are this pair. -/
theorem walk_prefix (l : List V) (nd : l.Nodup) (walk : l.IsChain S.Adj) :
    (side S.fresh l).length ≤ (S.released l).card + 1 := by
  induction l using List.twoStepInduction with
  | nil => simp [side]
  | singleton x =>
    exact (List.length_filter_le _ _).trans (Nat.succ_le_succ (Nat.zero_le _))
  | cons_cons x y l ih tail =>
    obtain ⟨nx,nd'⟩ := List.nodup_cons.mp nd
    obtain ⟨xy,walk'⟩ := List.isChain_cons_cons.mp walk
    by_cases hx : x ∈ S.fresh
    · have hy : y ∈ S.old := by
        rcases xy with ⟨a,_⟩ | ⟨a,_⟩
        · exact (disjoint_left.mp S.separate a hx).elim
        exact a
      have ny : y ∉ S.fresh := disjoint_left.mp S.separate hy
      have size : (side S.fresh (x :: y :: l)).length = (side S.fresh l).length + 1 := by
        simp [side, hx, ny]
      rw [size]
      cases l with
      | nil => simp [side]
      | cons z zs =>
        obtain ⟨yn,nd''⟩ := List.nodup_cons.mp nd'
        obtain ⟨yz,walk''⟩ := List.isChain_cons_cons.mp walk'
        have ne : x ≠ z := fun h => nx (by simp [h])
        have free : y ∈ S.released (x :: y :: z :: zs) := by
          refine (S.mem_released).mpr ⟨hy,by simp,fun w hw => ?_⟩
          rcases S.saturated (S.reverse_edge xy) yz ne hw with rfl|rfl <;> simp
        have absent : y ∉ S.released (z :: zs) := fun h => yn ((S.mem_released).mp h).2.1
        have sub : insert y (S.released (z :: zs)) ⊆ S.released (x :: y :: z :: zs) :=
          insert_subset free (S.mono fun _ hm => List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hm))
        have count := card_le_card sub
        rw [card_insert_of_notMem absent] at count
        exact Nat.succ_le_succ ((ih nd'' walk'').trans count)
    · have sub : y :: l ⊆ x :: y :: l := fun _ hm => List.mem_cons_of_mem _ hm
      have size : side S.fresh (x :: y :: l) = side S.fresh (y :: l) := by simp [side,hx]
      rw [size]
      exact (tail _ nd' walk').trans (Nat.succ_le_succ (card_le_card (S.mono sub)))

/-! ## Charging completed components -/

private theorem side_card {l : List V} {A : Finset V} (nd : l.Nodup) :
    (side A l).toFinset.card = (side A l).length :=
  List.toFinset_card_of_nodup (nd.filter _)

private theorem side_cover {l : List V} {A : Finset V} (sub : A ⊆ l.toFinset) :
    (side A l).toFinset = A := by
  ext x
  simp only [side, List.mem_toFinset, List.mem_filter, decide_eq_true_eq]
  exact ⟨And.right,fun h => ⟨List.mem_toFinset.mp (sub h),h⟩⟩

theorem surplus_append (l r : List V) :
    S.surplus (l ++ r) = S.surplus l + S.surplus r := by
  simp only [surplus, side, List.filter_append, List.length_append, Nat.cast_add]
  omega

def delta (l : List V) : ℤ :=
  ((side S.fresh l).length : ℤ) - (S.released l).card

private theorem completed {l r : List V} (nd : (l ++ r).Nodup) (done : S.Closed l) :
    S.delta (l ++ r) ≤ S.surplus l + S.delta r := by
  obtain ⟨nd₀,_,disj⟩ := List.nodup_append.mp nd
  have apart : Disjoint (side S.old l).toFinset (S.released r) := by
    refine disjoint_left.mpr fun x hx hy => ?_
    exact disj x (List.mem_filter.mp (List.mem_toFinset.mp hx)).1 x ((S.mem_released).mp hy).2.1 rfl
  have sub : (side S.old l).toFinset ∪ S.released r ⊆ S.released (l ++ r) := by
    refine union_subset ?_ (S.mono fun _ h => List.mem_append_right _ h)
    intro x hx
    obtain ⟨mem,old⟩ := List.mem_filter.mp (List.mem_toFinset.mp hx)
    exact (S.mem_released).mpr ⟨of_decide_eq_true old,List.mem_append_left _ mem,
      fun y h => List.mem_append_left _ (done x mem y h)⟩
  have rel := card_le_card sub
  rw [card_union_of_disjoint apart, side_card nd₀] at rel
  have fresh : (side S.fresh (l ++ r)).length =
      (side S.fresh l).length + (side S.fresh r).length := by simp [side]
  unfold delta surplus
  omega

private lemma positive_tail (parts : List (List V)) (pos : ∀ l ∈ parts, 0 < S.surplus l) :
    0 ≤ S.surplus parts.flatten ∧ (parts ≠ [] → 0 < S.surplus parts.flatten) := by
  induction parts with
  | nil => simp [surplus,side]
  | cons l ls ih =>
    have h := pos l (by simp)
    have t := (ih (fun r hr => pos r (List.mem_cons_of_mem _ hr))).1
    rw [List.flatten_cons, surplus_append]
    omega

/-- A partial component costs at most one extra vertex. Once a completed
component has positive surplus, so does every remaining component. This
lets the final fresh-level size pay for the transient increase. -/
theorem ordered_prefix (parts : List (List V))
    (components : ∀ l ∈ parts, S.Component l)
    (nd : parts.flatten.Nodup)
    (sorted : parts.Pairwise fun l r => S.surplus l ≤ S.surplus r)
    (u v : List V) (he : parts.flatten = u ++ v) :
    S.delta u ≤ max 1 (S.surplus parts.flatten) := by
  induction parts generalizing u v with
  | nil =>
    obtain ⟨rfl,rfl⟩ := List.append_eq_nil_iff.mp he.symm
    exact le_trans (by simp [delta,side]) (le_max_left ..)
  | cons l ls ih =>
    have piece := components l (by simp)
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp sorted
    rw [List.flatten_cons] at nd he ⊢
    rw [surplus_append]
    rcases List.append_eq_append_iff.mp he with ⟨w,rfl,rem⟩ | ⟨w,cut,_⟩
    · have nd' := (List.nodup_append.mp nd).2.1
      have rest := ih (fun r hr => components r (List.mem_cons_of_mem _ hr)) nd' tail w v rem
      have headBound := S.completed ((List.nodup_append.mp (show (l ++ w ++ v).Nodup by
        rw [List.append_assoc, ← rem]; exact nd)).1) piece.closed
      by_cases pos : 0 < S.surplus l
      · by_cases last : ls = []
        · subst ls
          obtain ⟨rfl,rfl⟩ := List.append_eq_nil_iff.mp rem.symm
          have zero : S.delta [] = 0 := by simp [delta,side,released]
          have empty : S.surplus [] = 0 := by simp [surplus,side]
          rw [List.flatten_nil]
          omega
        have h := (S.positive_tail ls (fun r hr => pos.trans_le (first r hr))).2 last
        omega
      omega
    · have path := piece.chain
      have simple := piece.simple
      rw [cut] at path simple
      have step := S.walk_prefix u (List.nodup_append.mp simple).1 path.left_of_append
      unfold delta
      omega

/-- Old vertices that still have a fresh neighbor to be placed. -/
def needed (p : List V) := S.old.filter fun x => ∃ y ∈ S.fresh, S.edge x y ∧ y ∉ p

theorem placement {parts : List (List V)} (h : S.Ordered parts) :
    (S.place parts).Nodup ∧ (S.place parts).toFinset = S.fresh := by
  refine ⟨h.unique.filter _,side_cover ?_⟩
  rw [h.cover]
  exact subset_union_right

/-- The local estimate for every prefix of the actual fresh-vertex order. -/
theorem transition {parts : List (List V)} (h : S.Ordered parts)
    (p q : List V) (split : S.place parts = p ++ q) :
    (S.needed p).card + p.length ≤ max (S.old.card + 1) S.fresh.card := by
  obtain ⟨u,v,joined,pu,_⟩ := List.filter_eq_append_iff.mp split
  change side S.fresh u = p at pu
  subst p
  have sub : S.needed (side S.fresh u) ⊆ S.old \ S.released u := by
    intro x hx
    obtain ⟨ox,y,fy,e,miss⟩ := mem_filter.mp hx
    refine mem_sdiff.mpr ⟨ox,fun free => miss (List.mem_filter.mpr ⟨?_,decide_eq_true fy⟩)⟩
    exact ((S.mem_released).mp free).2.2 y (Or.inl ⟨ox,fy,e⟩)
  have releasedOld : S.released u ⊆ S.old := filter_subset _ _
  have live := (card_le_card sub).trans_eq (card_sdiff_of_subset releasedOld)
  have old := card_le_card releasedOld
  have bound := S.ordered_prefix parts h.components h.unique h.sorted u v joined
  have size (A : Finset V) (ha : A ⊆ S.old ∪ S.fresh) :
      (side A parts.flatten).length = A.card := by
    rw [← side_card h.unique, side_cover (by rw [h.cover]; exact ha)]
  unfold delta surplus at bound
  rw [size S.fresh subset_union_right, size S.old subset_union_left] at bound
  omega

/-! ## Existence of the component decomposition -/

omit [DecidableEq V] in
private theorem reversed {l : List V} (chain : l.IsChain S.Adj) :
    l.reverse.IsChain S.Adj :=
  List.isChain_reverse.mpr (chain.imp fun _ _ h => S.reverse_edge h)

private theorem interior {a x b y : V} {u v : List V}
    (nd : (u ++ a :: x :: b :: v).Nodup)
    (walk : (u ++ a :: x :: b :: v).IsChain S.Adj) (e : S.Adj x y) :
    y = a ∨ y = b := by
  have path := walk.right_of_append
  have ax := (List.isChain_cons_cons.mp path).1
  have xb := (List.isChain_cons_cons.mp (List.isChain_cons_cons.mp path).2).1
  have ne : a ≠ b := fun h =>
    (List.nodup_cons.mp (List.nodup_append.mp nd).2.1).1 (by simp [h])
  exact S.saturated (S.reverse_edge ax) xb ne e

private lemma chord_start {a b : V} {u l v : List V}
    (nd : (u ++ a :: (l ++ b :: v)).Nodup)
    (walk : (u ++ a :: (l ++ b :: v)).IsChain S.Adj)
    (e : S.Adj a b) (gap : l ≠ []) : u = [] := by
  rcases List.eq_nil_or_concat' u with h | ⟨u,x,rfl⟩
  · exact h
  cases l with
  | nil => contradiction
  | cons z l =>
    simp only [List.append_assoc,List.cons_append,List.nil_append] at nd walk
    obtain ⟨nx,tail⟩ := List.nodup_cons.mp (List.nodup_append.mp nd).2.1
    have nz := (List.nodup_cons.mp (List.nodup_cons.mp tail).2).1
    rcases S.interior nd walk e with h|h
    · exact (nx (by simp [← h])).elim
    · exact (nz (by simp [← h])).elim

/-- Every edge between nonconsecutive vertices connects the two
endpoints. Thus the component is a path, a cycle or a singleton. -/
theorem no_chord {a b : V} {u l v : List V}
    (piece : S.Component (u ++ a :: (l ++ b :: v))) (e : S.Adj a b) :
    l = [] ∨ u = [] ∧ v = [] := by
  by_cases h : l = []
  · exact Or.inl h
  refine Or.inr ⟨S.chord_start piece.simple piece.chain e h,?_⟩
  have nd := (List.reverse_perm _).nodup_iff.mpr piece.simple
  have path := S.reversed piece.chain
  simp only [List.reverse_append,List.reverse_cons,List.append_assoc,List.cons_append,
    List.nil_append] at nd path
  have t := S.chord_start nd path (S.reverse_edge e) (by simpa using h)
  simpa using t

/-- Reverse a path with an old ending vertex if it started at a fresh
vertex. The same operation on a cycle is permitted but unnecessary. -/
private theorem orient {l : List V} (h : S.Component l) :
    ∃ r, S.Component r ∧ S.OldFirst r ∧ r.toFinset = l.toFinset := by
  by_cases old : l.getLast h.nonempty ∈ S.old
  · have part : S.Component l.reverse :=
      ⟨by simpa using h.nonempty,(List.reverse_perm _).nodup_iff.mpr h.simple,
        S.reversed h.chain,by simpa [Closed] using h.closed⟩
    refine ⟨l.reverse,part,fun _ _ _ => ?_,by simp⟩
    simpa using old
  · exact ⟨l,h,fun _ o => (old o).elim,rfl⟩

private def Invariant (U : Finset V) : Prop := ∀ x ∈ U, ∀ y, S.Adj x y → y ∈ U

/-- Take a longest simple walk among the remaining vertices. Each
interior vertex has already used both neighbors, and any unused neighbor
of an endpoint would allow the walk to be extended. -/
private theorem extract {U : Finset V} (ne : U.Nonempty) (inv : S.Invariant U) :
    ∃ l, S.Component l ∧ S.OldFirst l ∧ l.toFinset ⊆ U := by
  let P (n : ℕ) := ∃ l : List V, l ≠ [] ∧ l.Nodup ∧ l.IsChain S.Adj ∧
    l.toFinset ⊆ U ∧ l.length = n
  obtain ⟨x,hx⟩ := ne
  have one : P 1 := ⟨[x],by simp,by simp,.singleton _,by simpa using hx,rfl⟩
  obtain ⟨l,nonempty,nd,path,sub,len⟩ :=
    Nat.findGreatest_spec (P := P) (card_pos.mpr ⟨x,hx⟩ : 1 ≤ U.card) one
  have maximum (r : List V) (hr : r ≠ []) (simple : r.Nodup)
      (walk : r.IsChain S.Adj) (subset : r.toFinset ⊆ U) : r.length ≤ l.length := by
    rw [len]
    exact Nat.le_findGreatest ((List.toFinset_card_of_nodup simple).symm.trans_le
      (card_le_card subset)) ⟨r,hr,simple,walk,subset,rfl⟩
  have closed : S.Closed l := by
    intro a ha y e
    by_contra outside
    have yu := inv a (sub (List.mem_toFinset.mpr ha)) y e
    have noExtension (w : List V) (same : (a :: w).Perm l) (chain : (a :: w).IsChain S.Adj) :
        False := by
      have fresh : y ∉ a :: w := fun h => outside (same.mem_iff.mp h)
      have contains : (y :: a :: w).toFinset ⊆ U := by
        rw [List.toFinset_cons]
        apply insert_subset yu
        exact fun _ h => sub (List.mem_toFinset.mpr (same.mem_iff.mp (List.mem_toFinset.mp h)))
      have longer := maximum (y :: a :: w) (by simp)
        (List.nodup_cons.mpr ⟨fresh,same.nodup_iff.mpr nd⟩)
        (List.isChain_cons_cons.mpr ⟨S.reverse_edge e,chain⟩) contains
      rw [List.length_cons,same.length_eq] at longer
      omega
    obtain ⟨u,v,rfl⟩ := List.append_of_mem ha
    rcases List.eq_nil_or_concat' u with rfl | ⟨u,b,rfl⟩
    · exact noExtension v (.refl _) path
    cases v with
    | nil =>
      apply noExtension (u ++ [b]).reverse
      · simpa using (List.reverse_perm ((u ++ [b]) ++ [a]))
      · simpa using S.reversed path
    | cons c v =>
      simp only [List.append_assoc,List.cons_append,List.nil_append] at nd path outside
      rcases S.interior nd path e with rfl|rfl <;> simp at outside
  obtain ⟨r,comp,head,same⟩ := S.orient ⟨nonempty,nd,path,closed⟩
  exact ⟨r,comp,head,same.symm ▸ sub⟩

private theorem partition (U : Finset V) (inv : S.Invariant U) :
    ∃ parts : List (List V), (∀ l ∈ parts, S.Component l ∧ S.OldFirst l) ∧
      parts.flatten.Nodup ∧ parts.flatten.toFinset = U := by
  induction U using Finset.strongInductionOn with
  | _ U ih =>
    rcases U.eq_empty_or_nonempty with rfl | ne
    · exact ⟨[],by simp⟩
    obtain ⟨l,comp,head,sub⟩ := S.extract ne inv
    have small : U \ l.toFinset ⊂ U :=
      sdiff_ssubset sub ⟨l.head comp.nonempty,List.mem_toFinset.mpr (List.head_mem _)⟩
    have rem : S.Invariant (U \ l.toFinset) := by
      intro x hx y e
      obtain ⟨mem,notin⟩ := mem_sdiff.mp hx
      exact mem_sdiff.mpr ⟨inv x mem y e,fun hy =>
        notin (List.mem_toFinset.mpr (comp.closed y (List.mem_toFinset.mp hy) x (S.reverse_edge e)))⟩
    obtain ⟨tail,good,nd,equal⟩ := ih _ small rem
    refine ⟨l :: tail, ?_, ?_, ?_⟩
    · intro r hr
      rcases List.mem_cons.mp hr with rfl|h
      · exact ⟨comp,head⟩
      exact good r h
    · rw [List.flatten_cons]
      refine List.nodup_append.mpr ⟨comp.simple,nd,fun a ha b hb hab => ?_⟩
      have hb' := List.mem_toFinset.mpr hb
      rw [equal] at hb'
      exact (mem_sdiff.mp hb').2 (List.mem_toFinset.mpr (hab ▸ ha))
    · rw [List.flatten_cons,List.toFinset_append,equal,union_sdiff_of_subset sub]

/-- The chapter uses a stored index to break ties and starts a path
at an old endpoint whenever one exists. -/
structure ByRank (rank : Finset V → ℕ) (parts : List (List V)) : Prop extends S.Ordered parts where
  start : ∀ l ∈ parts, S.OldFirst l
  ties : parts.Pairwise fun l r => S.surplus l = S.surplus r → rank l.toFinset ≤ rank r.toFinset

/-- A decomposition with the prescribed ordering exists for every
finite slot graph of maximum degree two on both sides. -/
theorem decompose (rank : Finset V → ℕ) : ∃ parts, S.ByRank rank parts := by
  have inv : S.Invariant (S.old ∪ S.fresh) := by
    rintro x _ y (⟨_,f,_⟩|⟨o,_⟩)
    · exact mem_union_right _ f
    · exact mem_union_left _ o
  obtain ⟨ls,components,nd,cover⟩ := S.partition _ inv
  let before := fun l r => decide (S.surplus l < S.surplus r ∨
    S.surplus l = S.surplus r ∧ rank l.toFinset ≤ rank r.toFinset)
  have trans : ∀ a b c, before a b → before b c → before a c := by
    simp only [before, decide_eq_true_eq]
    intros
    omega
  have total : ∀ a b, before a b || before b a := by
    simp only [before, Bool.or_eq_true, decide_eq_true_eq]
    intros
    omega
  have sorted := List.pairwise_mergeSort trans total ls
  simp only [before, decide_eq_true_eq] at sorted
  have perm := List.mergeSort_perm ls before
  refine ⟨ls.mergeSort before, ⟨⟨fun l h => (components _ (perm.mem_iff.mp h)).1,
    perm.flatten.nodup_iff.mpr nd, ?_, ?_⟩,
    fun l h => (components _ (perm.mem_iff.mp h)).2, ?_⟩⟩
  · rw [← cover]
    ext x
    exact List.mem_toFinset.trans (perm.flatten.mem_iff.trans List.mem_toFinset.symm)
  · exact sorted.imp fun h => by omega
  · exact sorted.imp fun h e => by omega

end Slot

/-! ## The actual frontier in the whole level order -/

variable [Fintype V] (edge : V → V → Prop) (level : V → ℕ)

/-- Both degree checks used by the solver on consecutive levels. -/
structure TwoSided : Prop where
  forward : ∀ i x, x ∈ layer level i →
    ((layer level (i+1)).bipartiteAbove edge x).card ≤ 2
  backward : ∀ i y, y ∈ layer level (i+1) →
    ((layer level i).bipartiteBelow edge y).card ≤ 2

omit [DecidableEq V] in
def betweenLevels (test : TwoSided edge level) (i : ℕ) : Slot V where
  edge := edge
  old := layer level i
  fresh := layer level (i+1)
  separate := by
    exact disjoint_left.mpr fun _ ox fy => by
      have h := (mem_filter.mp ox).2
      have g := (mem_filter.mp fy).2
      omega
  outDegree := test.forward i
  inDegree := test.backward i

/-- Start with the supplied order of the first level. For each next level
read the fresh vertices off the sorted component walks. -/
def componentOrder (first : List V) (parts : ℕ → List (List V)) : ℕ → List V
  | 0 => first
  | i+1 => Slot.side (layer level (i+1)) (parts i).flatten

/-- Every sorted traversal meets the stated bound. It need not start a
path at an old endpoint, and ties can be broken in any way. -/
theorem component_width (test : TwoSided edge level) (k : ℕ)
    (size : ∀ i, (layer level i).card ≤ k)
    (adj : ∀ x y, edge x y → level y ≤ level x + 1)
    (first : List V) (nd : first.Nodup) (base : first.toFinset = layer level 0)
    (parts : ℕ → List (List V))
    (good : ∀ i, (betweenLevels edge level test i).Ordered (parts i)) :
    LevelOrder level (componentOrder level first parts) ∧
    WidthAtMost edge level (componentOrder level first parts) (k+1) := by
  constructor
  · intro i
    cases i with
    | zero => exact ⟨nd,base⟩
    | succ i => exact (betweenLevels edge level test i).placement (good i)
  intro i p q split
  cases i with
  | zero =>
    change first = p ++ q at split
    have bound : p.toFinset ⊆ layer level 0 := by
      rw [← base,split,List.toFinset_append]
      exact subset_union_left
    simp only [Nat.not_lt_zero,filter_false,empty_union]
    exact (card_le_card (filter_subset _ _)).trans
      (Nat.le_succ_of_le ((card_le_card bound).trans (size 0)))
  | succ i =>
    let S := betweenLevels edge level test i
    have localBound := S.transition (good i) p q split
    have sub : frontier edge ((univ.filter fun x => level x < i+1) ∪ p.toFinset) ⊆
        S.needed p ∪ p.toFinset := by
      intro x hx
      obtain ⟨placed,y,outside,e⟩ := mem_filter.mp hx
      rcases mem_union.mp placed with earlier|hp
      · have before := (mem_filter.mp earlier).2
        have after : i+1 ≤ level y := Nat.le_of_not_gt fun h =>
          outside (mem_union_left _ (mem_filter.mpr ⟨mem_univ _,h⟩))
        have e₁ := adj x y e
        have old : level x = i := by omega
        have fresh : level y = i+1 := by omega
        exact mem_union_left _ (mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,old⟩,
          y,mem_filter.mpr ⟨mem_univ _,fresh⟩,e,
          fun hy => outside (mem_union_right _ (List.mem_toFinset.mpr hy))⟩)
      exact mem_union_right _ hp
    exact (card_le_card sub).trans ((card_union_le ..).trans
      ((Nat.add_le_add_left p.toFinset_card_le _).trans (localBound.trans
        (max_le (Nat.succ_le_succ (size i)) (Nat.le_succ_of_le (size (i+1)))))))

/-- There is a traversal satisfying the chapter's endpoint and tie rules
for any first-level permutation and any stored component ranks. -/
theorem component_orders (test : TwoSided edge level) (k : ℕ)
    (size : ∀ i, (layer level i).card ≤ k)
    (adj : ∀ x y, edge x y → level y ≤ level x + 1)
    (first : List V) (nd : first.Nodup) (base : first.toFinset = layer level 0)
    (rank : ℕ → Finset V → ℕ) :
    ∃ parts : ℕ → List (List V),
      (∀ i, (betweenLevels edge level test i).ByRank (rank i) (parts i)) ∧
      LevelOrder level (componentOrder level first parts) ∧
      WidthAtMost edge level (componentOrder level first parts) (k+1) := by
  choose parts ranked using fun i => (betweenLevels edge level test i).decompose (rank i)
  exact ⟨parts,ranked,component_width edge level test k size adj first nd base parts
    (fun i => (ranked i).toOrdered)⟩

end Minlp.BooleanWidth
