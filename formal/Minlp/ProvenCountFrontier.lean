module

public import Minlp.CountFrontier
public import Mathlib.Algebra.BigOperators.Pi

@[expose] public section

/-!
# From a Boolean factor model to the elimination tree

Supplement A, “Count-frontier dynamic programming”. For any elimination
order, compute the fill edges, assign each term to its first variable and
pass each message to its first remaining neighbor or to the virtual root.
The invariant partitions the original variables and costs among the live
bags. It proves the hypotheses needed by the signed convolution at every
step. The final section counts the keys and candidates of both recurrences.
-/

noncomputable section
namespace Minlp.CountFrontier
open Finset Minlp.BooleanDP Minlp.BooleanWidth
open scoped Classical

variable {V I : Type*}

/-- Edges between uneliminated vertices after eliminating ranks below t.
Keeping edges incident with earlier vertices does not affect the later
neighbors used in the next step. -/
def filled (edge : V → V → Prop) (rank : V → ℕ) : ℕ → V → V → Prop
  | 0 => edge
  | t+1 => fun i j => filled edge rank t i j ∨
      ∃ v, rank v = t ∧ filled edge rank t v i ∧ filled edge rank t v j

private theorem filled_mono {edge : V → V → Prop} {rank : V → ℕ}
    {s t : ℕ} (h : s ≤ t) {i j : V} (e : filled edge rank s i j) :
    filled edge rank t i j := by
  induction h with
  | refl => exact e
  | step _ ih => exact Or.inl ih

variable [Fintype V]

def separator (edge : V → V → Prop) (rank : V → ℕ) (v : V) : Finset V :=
  univ.filter fun i => rank v < rank i ∧ filled edge rank (rank v) v i

private theorem later {edge : V → V → Prop} {rank : V → ℕ} {u v : V}
    (h : u ∈ separator edge rank v) : rank v < rank u :=
  (mem_filter.mp h).2.1

/-- The fill step at h joins every pair of its later neighbors. This
edge persists until the first of the two leaves. -/
theorem fill_clique (edge : V → V → Prop) (rank : V → ℕ)
    (h : V) (v : V) (hv : v ∈ separator edge rank h)
    (u : V) (hu : u ∈ separator edge rank h) (e : rank v < rank u) :
    u ∈ separator edge rank v := by
  refine mem_filter.mpr ⟨mem_univ _, e, filled_mono (Nat.succ_le_of_lt (later hv)) ?_⟩
  exact Or.inr ⟨h, rfl, (mem_filter.mp hv).2.2, (mem_filter.mp hu).2.2⟩

variable [DecidableEq V]

/-- The empty bag belongs to the virtual root. -/
def bag (sep : V → Finset V) : Option V → Finset V
  | none => ∅
  | some v => insert v (sep v)

def parent (rank : V → ℕ) (sep : V → Finset V) (v : V) : Option V :=
  if h : (sep v).Nonempty then some ((sep v).exists_min_image rank h).choose else none

theorem fill_parent (edge : V → V → Prop) (rank : V → ℕ)
    (inj : Function.Injective rank) (v : V) :
    let sep := separator edge rank
    sep v ⊆ bag sep (parent rank sep v) ∧
      ∀ u, parent rank sep v = some u → u ∈ sep v := by
  dsimp only [parent]
  split
  · rename_i h
    obtain ⟨h₁,h₂⟩ := ((separator edge rank v).exists_min_image rank h).choose_spec
    exact ⟨parent_bag _ rank inj (fill_clique edge rank) h₁ h₂,
      fun _ e => Option.some.inj e ▸ h₁⟩
  · rename_i h
    simp [not_nonempty_iff_eq_empty.mp h]

/-- The owner of each nonconstant term is its first eliminated variable. -/
def owner (m : Model V I) (rank : V → ℕ) (i : I) : Option V :=
  if hi : i ∈ m.terms then some ((m.scope i).exists_min_image rank (m.nonempty i hi)).choose
  else none

def localCost (m : Model V I) (rank : V → ℕ) (c : ℤ) (a : Option V) : Cost V :=
  fun x => (if a = none then c else 0) + ∑ i ∈ m.terms with owner m rank i = a, m.cost i x

omit [Fintype V] in
private theorem root_cost (m : Model V I) (rank : V → ℕ) (c : ℤ) :
    localCost m rank c none = fun _ => c := by
  funext x
  have e : (m.terms.filter fun i => owner m rank i = none) = ∅ := by
    ext i
    by_cases hi : i ∈ m.terms <;> simp [owner, hi]
  simp [localCost, e]

theorem local_depends (m : Model V I) (rank : V → ℕ)
    (inj : Function.Injective rank) (c : ℤ) (v : V) :
    Depends (insert v (separator m.edge rank v)) (localCost m rank c (some v)) := by
  intro x y h
  unfold localCost
  congr 1
  refine sum_congr rfl fun i hi => ?_
  obtain ⟨ht,he⟩ := mem_filter.mp hi
  rw [owner, dite_eq_left ht] at he
  obtain ⟨hv,first⟩ := ((m.scope i).exists_min_image rank (m.nonempty i ht)).choose_spec
  rw [Option.some.inj he] at hv first
  apply m.depends i ht x y
  intro u hu
  rcases (first u hu).eq_or_lt with e|e
  · exact h u (mem_insert.mpr (.inl (inj e.symm)))
  exact h u (mem_insert_of_mem (mem_filter.mpr ⟨mem_univ _, e, filled_mono (Nat.zero_le _)
    (m.covered i ht v hv u hu (fun eq => e.ne (congrArg rank eq)))⟩))

private theorem sum_cost (m : Model V I) (rank : V → ℕ) (c : ℤ) :
    ∑ a, localCost m rank c a = fun x => c + m.objective x := by
  funext x
  simp only [sum_apply, localCost, sum_add_distrib, sum_ite_eq', mem_univ, ↓reduceIte,
    sum_fiberwise, Model.objective]

variable (w : V → ℤ)

/-- Start each bucket with its local cost and weight. The virtual root
has only the objective constant, at total zero. -/
def initial (m : Model V I) (rank : V → ℕ) (c : ℤ) : Option V → Profile V
  | none => fun _ t z => t = 0 ∧ c ≤ z
  | some v => fun a t z => t = contribution w v a ∧ localCost m rank c (some v) a ≤ z

/-- Send the minimized profile to the parent in elimination order.
A parent with several children accumulates their convolutions in order. -/
def eliminate (rank : V → ℕ) (sep : V → Finset V) :
    List V → (Option V → Profile V) → Option V → Profile V
  | [], ts => ts
  | v :: vs, ts =>
      let a := parent rank sep v
      eliminate rank sep vs (Function.update ts a (convolve (ts a) (forget v (ts (some v)))))

section
omit [Fintype V]

private def live (vs : List V) : Finset (Option V) := insert none (vs.toFinset.image some)

private theorem mem_live {u : V} {vs : List V} : some u ∈ live vs ↔ u ∈ vs := by
  simp [live]

private theorem live_cons (v : V) (vs : List V) :
    live (v::vs) = insert (some v) (live vs) := by
  ext a
  cases a <;> simp [live]

private theorem merge_parts (s : Finset (Option V)) {a : Option V} (ha : a ∈ s)
    (part : Option V → Finset V) (t : Finset V) :
    s.biUnion (Function.update part a (part a ∪ t)) = t ∪ s.biUnion part := by
  have eq : (s.erase a).biUnion (Function.update part a (part a ∪ t)) =
      (s.erase a).biUnion part := by
    exact biUnion_congr rfl fun i hi => Function.update_of_ne (mem_erase.mp hi).1 _ _
  rw [← insert_erase ha, biUnion_insert, biUnion_insert, Function.update_self, eq,
    union_assoc, union_left_comm]

private theorem merge_costs (s : Finset (Option V)) {a : Option V} (ha : a ∈ s)
    (pay : Option V → Cost V) (g : Cost V) :
    ∑ i ∈ s, Function.update pay a (pay a + g) i = g + ∑ i ∈ s, pay i := by
  have e := sum_update_of_mem ha pay (pay a)
  rw [Function.update_eq_self] at e
  rw [sum_update_of_mem ha, e, add_assoc, add_left_comm]

end

private theorem assemble (edge : V → V → Prop) (rank : V → ℕ) (inj : Function.Injective rank)
    (vs : List V) (sorted : vs.Pairwise (fun i j => rank i < rank j))
    (up : ∀ i ∈ live vs, ∀ u ∈ bag (separator edge rank) i, some u ∈ live vs)
    (part : Option V → Finset V) (pay : Option V → Cost V) (ts : Option V → Profile V)
    (own : ∀ v, some v ∈ live vs → v ∈ part (some v))
    (dis : ∀ i ∈ live vs, ∀ j ∈ live vs, i ≠ j → Disjoint (part i) (part j))
    (ok : ∀ i ∈ live vs, Tree w (part i) (bag (separator edge rank) i) (pay i) (ts i)) :
    Tree w ((live vs).biUnion part) ∅ (∑ i ∈ live vs, pay i)
      (eliminate rank (separator edge rank) vs ts none) := by
  induction vs generalizing part pay ts with
  | nil =>
    simpa [live, eliminate, bag] using ok none (by simp [live])
  | cons v vs ih =>
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp sorted
    let sep := separator edge rank
    let a := parent rank sep v
    have fresh : some v ∉ live vs :=
      fun h => (lt_irrefl _ (first v (mem_live.mp h)))
    have here : some v ∈ live (v::vs) := mem_live.mpr List.mem_cons_self
    have sub : live vs ⊆ live (v::vs) := by rw [live_cons]; exact subset_insert ..
    have remain (u : V) (h : some u ∈ live (v::vs)) (lt : rank v < rank u) :
        some u ∈ live vs := by
      rw [live_cons, mem_insert] at h
      exact h.resolve_left (fun he => lt.ne (congrArg rank (Option.some.inj he).symm))
    have next (i : Option V) (hi : i ∈ live vs) (u : V) (hu : u ∈ bag sep i) :
        some u ∈ live vs := by
      apply remain u (up i (sub hi) u hu)
      cases i with
      | none => exact (notMem_empty u hu).elim
      | some i =>
        have lt := first i (mem_live.mp hi)
        rcases mem_insert.mp hu with rfl | h
        · exact lt
        exact lt.trans (later h)
    obtain ⟨contained,neighbor⟩ := fill_parent edge rank inj v
    have ha : a ∈ live vs := by
      cases he : a with
      | none => simp [live]
      | some u =>
        have h := neighbor u he
        exact remain u (up _ here u (mem_insert_of_mem h)) (later h)
    have apart (i) (hi : i ∈ live vs) : Disjoint (part i) (part (some v)) :=
      dis i (sub hi) _ here (fun e => fresh (e ▸ hi))
    have free : Disjoint (bag sep a) (part (some v)) := by
      refine disjoint_left.mpr fun u hu => ?_
      have h := next a ha u hu
      exact disjoint_left.mp (apart _ h) (own _ (sub h))
    have hv : v ∉ sep v := fun h => (lt_irrefl _ (later h))
    have msg := Tree.eliminate (ok _ here) (own v here) hv
    have attached := Tree.attach (ok _ (sub ha)) msg (apart a ha) free contained
    let parts := Function.update part a (part a ∪ part (some v))
    let costs := Function.update pay a (pay a + pay (some v))
    let tabs := Function.update ts a (convolve (ts a) (forget v (ts (some v))))
    have result : Tree w ((live vs).biUnion parts) ∅ (∑ i ∈ live vs, costs i)
        (eliminate rank sep vs tabs none) := by
      apply ih tail next
      · intro u hu
        by_cases h : some u = a
        · simp only [parts, h, Function.update_self]
          exact mem_union_left _ (h ▸ own _ (sub hu))
        simpa [parts, h] using own _ (sub hu)
      · intro i hi j hj ne
        have h := dis i (sub hi) j (sub hj) ne
        by_cases ei : i = a
        · subst i
          have ej := ne.symm
          simpa [parts, ej] using disjoint_union_left.mpr ⟨h, (apart j hj).symm⟩
        by_cases ej : j = a
        · subst j
          simpa [parts, ei] using disjoint_union_right.mpr ⟨h, apart i hi⟩
        simpa [parts, ei, ej] using h
      · intro i hi
        by_cases h : i = a
        · subst i
          simp only [parts, costs, tabs, Function.update_self]
          exact attached
        simpa [parts, costs, tabs, h] using ok _ (sub hi)
    unfold parts costs at result
    rw [merge_parts _ ha, merge_costs _ ha] at result
    rw [live_cons, biUnion_insert, sum_insert fresh]
    exact result

/-- The tree built from the filled graph and the actual factor scopes
accounts for every variable and every term exactly once. -/
theorem elimination (m : Model V I) (rank : V → ℕ) (inj : Function.Injective rank)
    (order : List V) (sorted : order.Pairwise (fun i j => rank i < rank j))
    (all : order.toFinset = univ) (c : ℤ) :
    Tree w univ ∅ (fun x => c + m.objective x)
      (eliminate rank (separator m.edge rank) order (initial w m rank c) none) := by
  let part : Option V → Finset V := fun a => match a with
    | none => ∅
    | some v => {v}
  have mem (a : Option V) (v : V) : v ∈ part a ↔ some v = a := by
    cases a <;> simp [part]
  have every : live order = univ := by
    ext a
    cases a <;> simp [live, all]
  have cover : (live order).biUnion part = univ := by
    ext v
    simp [mem_biUnion, mem, every]
  have ok : ∀ i ∈ live order, Tree w (part i) (bag (separator m.edge rank) i)
      (localCost m rank c i) (initial w m rank c i) := by
    rintro (_ | v) _
    · rw [root_cost]
      exact Tree.root c
    · exact Tree.atom _ _ _ (local_depends m rank inj c v)
  have h := assemble w m.edge rank inj order sorted
    (fun _ _ _ _ => by simp [every]) part (localCost m rank c) (initial w m rank c)
    (fun _ _ => (mem _ _).mpr rfl)
    (fun i _ j _ ne => disjoint_left.mpr fun v hi hj =>
      ne (((mem i v).mp hi).symm.trans ((mem j v).mp hj))) ok
  rw [cover, every, sum_cost] at h
  exact h

/-! ## Traceback -/

omit [Fintype V] [DecidableEq V] in
/-- Any split attaining the output minimum gives two actual minima,
even if several different totals or witnesses tie. -/
theorem minimizing_split {p q : Profile V} {a : Bits V} {t z r b : ℤ}
    (best : IsLeast {d | convolve p q a t d} z)
    (hp : p a r b) (hq : q a (t-r) (z-b)) :
    IsLeast {d | p a r d} b ∧ IsLeast {d | q a (t-r) d} (z-b) := by
  refine ⟨⟨hp, fun d hd => ?_⟩, ⟨hq, fun d hd => ?_⟩⟩
  · have h : z ≤ d + (z-b) :=
      best.2 ⟨r,d,hd,by rwa [add_sub_cancel_left]⟩
    omega
  · have h : z ≤ b + d :=
      best.2 ⟨r,b,hp,by rwa [add_sub_cancel_left]⟩
    omega

omit [Fintype V] in
theorem minimizing_bit {v : V} {p : Profile V} {a : Bits V} {t z : ℤ} {b : Bool}
    (best : IsLeast {d | forget v p a t d} z) (h : p (Function.update a v b) t z) :
    IsLeast {d | p (Function.update a v b) t d} z :=
  ⟨h, fun _ hd => best.2 ⟨b, hd⟩⟩

omit [Fintype V] in
/-- Combine the two recovered assignments by retaining exactly the
child's processed bits. The separator values agree through the parent bag. -/
theorem join_trace {s child parentBag sep : Finset V} {f g : Cost V} {p q : Profile V}
    (left : Tree w s parentBag f p) (right : Tree w child sep g q)
    (dis : Disjoint s child) (free : Disjoint parentBag child) (sub : sep ⊆ parentBag)
    {a x y : Bits V} (hx : Agree parentBag x a) (hy : Agree sep y a) :
    let u := Model.join child y x
    Agree parentBag u a ∧ total w (s ∪ child) u = total w s x + total w child y ∧
      f u + g u = f x + g y := by
  let u := Model.join child y x
  have old : Agree (s ∪ parentBag) u x := by
    intro i hi
    have hn : i ∉ child := disjoint_left.mp (disjoint_union_left.mpr ⟨dis,free⟩) hi
    simp [u, Model.join, hn]
  have new : Agree (child ∪ sep) u y := by
    intro i hi
    rcases mem_union.mp hi with h | h
    · simp [u, Model.join, h]
    exact (old i (mem_union_right _ (sub h))).trans ((hx i (sub h)).trans (hy i h).symm)
  refine ⟨fun i hi => (old i (mem_union_right _ hi)).trans (hx i hi), ?_,
    congrArg₂ (· + ·) ((tree_recurrence w left).1 u x old) ((tree_recurrence w right).1 u y new)⟩
  rw [total, sum_union dis, total, total]
  refine congrArg₂ (· + ·) (sum_congr rfl fun i hi => ?_) (sum_congr rfl fun i hi => ?_)
  · change contribution w i u = contribution w i x
    simp only [contribution, old i (mem_union_left _ hi)]
  · change contribution w i u = contribution w i y
    simp only [contribution, new i (mem_union_left _ hi)]

/-! ## Table and candidate counts -/

def weightSum : ℕ := (∑ i, |w i|).toNat

def totals (s : Finset V) : Finset ℤ := Icc (lower w s) (upper w s)

omit [DecidableEq V] in
private theorem totals_size (s : Finset V) :
    (totals w s).card ≤ weightSum w + 1 := by
  rw [totals, range_size]
  exact Nat.add_le_add_right (Int.toNat_le_toNat
    (sum_le_sum_of_subset_of_nonneg (subset_univ s) fun _ _ _ => abs_nonneg _)) _

/-- Dense keys include unreachable totals, which can only reduce
the number of updates when skipped. -/
def keys (s boundary : Finset V) :=
  (univ : Finset (Key boundary)) ×ˢ totals w s

theorem table_cells (s boundary : Finset V) {ω : ℕ} (width : boundary.card ≤ ω) :
    (keys w s boundary).card ≤ 2^ω * (weightSum w + 1) := by
  rw [keys, card_product, card_univ, key_count]
  exact Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) width) (totals_size w s)

/-- One update per previous key and new bit. The processed set at
each insertion may be any prefix of the chosen order. -/
theorem natural_work (edge : V → V → Prop) (before : V → Finset V) {ω : ℕ}
    (width : ∀ v, (frontier edge (before v)).card ≤ ω) :
    ∑ v, ((keys w (before v) (frontier edge (before v))) ×ˢ (univ : Finset Bool)).card ≤
      Fintype.card V * (2^(ω+1) * (weightSum w + 1)) := by
  refine le_trans (sum_le_card_nsmul _ _ (2^(ω+1) * (weightSum w + 1)) ?_) ?_
  · intro v _
    rw [card_product, card_univ, Fintype.card_bool, pow_succ, mul_right_comm]
    exact Nat.mul_le_mul_right 2 (table_cells w _ _ (width v))
  · simp

/-- There is one convolution per vertex, including vertices that
send their message to the virtual root. Count all ordered pairs of
signed totals, for any choice of processed sets in the two inputs. -/
theorem tree_work (rank : V → ℕ) (sep prev child : V → Finset V) {ω : ℕ}
    (width : ∀ v, (sep v).card ≤ ω) :
    ∑ v, ((keys w (prev v) (bag sep (parent rank sep v))) ×ˢ totals w (child v)).card ≤
      Fintype.card V * (2^(ω+1) * (weightSum w + 1)^2) := by
  refine le_trans (sum_le_card_nsmul _ _ (2^(ω+1) * (weightSum w + 1)^2) ?_) ?_
  · intro v _
    have hw : (bag sep (parent rank sep v)).card ≤ ω+1 := by
      cases parent rank sep v with
      | none => simp [bag]
      | some u =>
        exact (card_insert_le u (sep u)).trans (Nat.add_le_add_right (width u) _)
    rw [card_product, sq, ← mul_assoc]
    exact Nat.mul_le_mul (table_cells w _ _ hw) (totals_size w _)
  · simp

end Minlp.CountFrontier
