module

public import Minlp.ScalingCutResidual

@[expose] public section

/-!
# Finding an augmenting path by backward scans

Start with the empty path at the sink. In each scan, process both directions
of every arc in a fixed order. A vertex gets a path only on its first visit,
by linking to a previously visited vertex. Each stored path can therefore be
represented by one arc index and a pointer to its suffix. After as many
scans as vertices, the unreached set is closed under residual moves.

The extra list in a run records the largest unsigned integer in each
elementary step for the arithmetic cost proof. These lists can be discarded
when evaluating the solver.
-/

namespace Minlp.ScalingCut
open Finset Minlp.Provenance

structure Run (X : Type*) where
  val : X
  log : List ℕ

variable {E V : Type*} [DecidableEq E] [DecidableEq V]

/-- Traverse the links back to the sink, then push in reverse order. -/
def augment (f : E → ℕ) : List (Move E) → Run (E → ℕ)
  | [] => ⟨f,[0]⟩
  | a::p =>
    let r := augment f p
    let g := push r.val a
    ⟨g, max (r.val a.1) (g a.1) :: r.log⟩

omit [DecidableEq V] in
theorem augment_steps (f : E → ℕ) (p : List (Move E)) :
    (augment f p).log.length = p.length+1 := by
  induction p with
  | nil => rfl
  | cons a p ih => simp [augment, ih]

abbrev Paths (E V : Type*) := V → Option (List (Move E))

def inspect (N : Network E V) (c f : E → ℕ) (a : Move E) (P : Paths E V) : Paths E V :=
  if enabled c f a ∧ P (start N a) = none then
    match P (finish N a) with
    | none => P
    | some p => Function.update P (start N a) (some (a::p))
  else P

def sweep (N : Network E V) (c f : E → ℕ) :
    List (Move E) → Run (Paths E V) → Run (Paths E V)
  | [], r => r
  | a::as, r => sweep N c f as ⟨ScalingCut.inspect N c f a r.val, max (c a.1) (f a.1) :: r.log⟩

def moves (order : List E) := order.flatMap fun e => [(e,true), (e,false)]

variable [Fintype V]

def scans (N : Network E V) (c f : E → ℕ) (t : V) (order : List E) :
    ℕ → Run (Paths E V)
  | 0 => ⟨fun i => if i = t then some [] else none, List.replicate (Fintype.card V+1) 0⟩
  | k+1 =>
    let r := scans N c f t order k
    sweep N c f (moves order) ⟨r.val, 0 :: r.log⟩

def search (N : Network E V) (c f : E → ℕ) (t : V) (order : List E) :=
  scans N c f t order (Fintype.card V)

def reached (P : Paths E V) : Finset V := univ.filter fun i => (P i).isSome

omit [DecidableEq E] [DecidableEq V] in
theorem mem_reached {P : Paths E V} {u : V} : u ∈ reached P ↔ P u ≠ none := by
  cases e : P u <;> simp [reached,e]

variable {N : Network E V} {c f : E → ℕ} {t : V} {P : Paths E V}

omit [DecidableEq E] in
private theorem add_link {v : V} {p : List (Move E)} :
    reached (Function.update P v (some p)) = insert v (reached P) := by
  ext u
  by_cases eq : u = v <;> simp [mem_reached, eq]

omit [DecidableEq E] in
private theorem inspected (N : Network E V) (c f : E → ℕ) (a : Move E) (P : Paths E V) :
    reached P ⊆ reached (inspect N c f a P) ∧
    (enabled c f a → finish N a ∈ reached P → start N a ∈ reached (inspect N c f a P)) := by
  unfold inspect
  split
  · cases he : P (finish N a) with
    | none => simp [mem_reached, he]
    | some p => rw [add_link]; exact ⟨subset_insert .., fun _ _ => mem_insert_self ..⟩
  · rename_i h
    exact ⟨Subset.rfl, fun ha _ => mem_reached.mpr fun e => h ⟨ha,e⟩⟩

omit [DecidableEq E] in
private theorem swept (N : Network E V) (c f : E → ℕ) (as : List (Move E)) (r : Run (Paths E V)) :
    reached r.val ⊆ reached (sweep N c f as r).val ∧
    ∀ a ∈ as, enabled c f a → finish N a ∈ reached r.val →
        start N a ∈ reached (sweep N c f as r).val := by
  induction as generalizing r with
  | nil => exact ⟨Subset.rfl, by simp⟩
  | cons a as ih =>
    obtain ⟨sub,step⟩ := inspected N c f a r.val
    obtain ⟨more,rest⟩ := ih ⟨ScalingCut.inspect N c f a r.val, max (c a.1) (f a.1) :: r.log⟩
    refine ⟨sub.trans more, fun b hb ok seen => ?_⟩
    rcases List.mem_cons.mp hb with rfl|h
    · exact more (step ok seen)
    exact rest b h ok (sub seen)

variable [Fintype E]

/-- A suffix changes only arcs whose endpoints have already been
visited. This gives the capacity test for the next link on the original
residual graph, even when an arc can be used in either direction. -/
structure PathSpec (N : Network E V) (c f : E → ℕ) (t v : V) (R : Finset V)
    (p : List (Move E)) : Prop where
  box : ∀ i, (augment f p).val i ≤ c i
  change : ∀ S, net N (augment f p).val S = net N f S + (mark S v - mark S t)
  untouched : ∀ i, N.src i ∉ R ∨ N.dst i ∉ R → (augment f p).val i = f i
  short : p.length < R.card
  closure : ∀ S, Closed N c f S → v ∈ S → t ∈ S
  sizes : ∀ B : ℕ, (∀ i, c i < 2^B) → ∀ x ∈ (augment f p).log, x < 2^B

omit [Fintype V] in
private theorem PathSpec.mono {v : V} {R T : Finset V} {p : List (Move E)}
    (h : PathSpec N c f t v R p) (incl : R ⊆ T) : PathSpec N c f t v T p where
  box := h.box
  change := h.change
  untouched i hi := h.untouched i (hi.imp (mt (@incl _)) (mt (@incl _)))
  short := h.short.trans_le (card_le_card incl)
  closure := h.closure
  sizes := h.sizes

omit [Fintype V] in
private theorem PathSpec.extend {R : Finset V} {p : List (Move E)} {a : Move E}
    (h : PathSpec N c f t (finish N a) R p)
    (ha : enabled c f a) (new : start N a ∉ R) (old : finish N a ∈ R) :
    PathSpec N c f t (start N a) (insert (start N a) R) (a::p) := by
  have unchanged : (augment f p).val a.1 = f a.1 := by
    apply h.untouched
    unfold start at new
    split at new
    · exact .inl new
    exact .inr new
  have live : enabled c (augment f p).val a := by
    simpa only [enabled, unchanged] using ha
  have cap := push_box h.box live
  refine ⟨cap, ?_, ?_, ?_, ?_, ?_⟩
  · intro S
    simp only [augment, push_net N live, h.change]
    omega
  · intro i hi
    have ne : i ≠ a.1 := by
      rintro rfl
      have a₁ : start N a ∈ insert (start N a) R := mem_insert_self ..
      have a₂ : finish N a ∈ insert (start N a) R := mem_insert_of_mem old
      cases a with
      | mk e d =>
        cases d <;> simp only [start,finish,Bool.false_eq_true,↓reduceIte] at a₁ a₂ hi <;>
          tauto
    have same := h.untouched i (hi.imp (fun h m => h (mem_insert_of_mem m))
      (fun h m => h (mem_insert_of_mem m)))
    simpa only [augment, push, Function.update_of_ne ne] using same
  · rw [List.length_cons, card_insert_of_notMem new]
    exact Nat.succ_lt_succ h.short
  · exact fun S closed hs => h.closure S closed (closed a ha hs)
  · intro B width x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · exact max_lt ((h.box _).trans_lt (width _)) ((cap _).trans_lt (width _))
    exact h.sizes B width _ hx

private structure Good (N : Network E V) (c f : E → ℕ) (t : V) (P : Paths E V) : Prop where
  sink : P t = some []
  path : ∀ v p, P v = some p → PathSpec N c f t v (reached P) p

private theorem Good.inspect (h : Good N c f t P) (a : Move E) :
    Good N c f t (inspect N c f a P) := by
  unfold ScalingCut.inspect
  split
  · rename_i hv
    cases hu : P (finish N a) with
    | none => exact h
    | some q =>
      dsimp only
      have new := (mem_reached (P := P)).not.mpr (not_not.mpr hv.2)
      have old : finish N a ∈ reached P := mem_reached.mpr (by simp [hu])
      have ne : t ≠ start N a := fun e => by
        have hn := hv.2
        rw [← e,h.sink] at hn
        contradiction
      refine ⟨by rw [Function.update_of_ne ne,h.sink], ?_⟩
      intro v p hp
      rw [add_link]
      by_cases eq : v = start N a
      · subst v
        rw [Function.update_self, Option.some.injEq] at hp
        rw [← hp]
        exact (h.path _ _ hu).extend hv.1 new old
      rw [Function.update_of_ne eq] at hp
      exact (h.path _ _ hp).mono (subset_insert ..)
  exact h

private theorem Good.sweep {r : Run (Paths E V)} (h : Good N c f t r.val)
    (as : List (Move E)) : Good N c f t (sweep N c f as r).val := by
  induction as generalizing r with
  | nil => exact h
  | cons a as ih =>
    exact ih (r := ⟨ScalingCut.inspect N c f a r.val, max (c a.1) (f a.1) :: r.log⟩) (h.inspect a)

private theorem scans_good (N : Network E V) (box : ∀ e, f e ≤ c e) (t : V)
    (order : List E) (k : ℕ) : Good N c f t (scans N c f t order k).val := by
  induction k with
  | zero =>
    refine ⟨by simp [scans], ?_⟩
    intro v p hp
    simp [scans] at hp
    obtain ⟨rfl,rfl⟩ := hp
    exact ⟨box, fun S => by simp [augment], fun _ _ => rfl,
      card_pos.mpr ⟨_,mem_reached.mpr (by simp [scans] : (scans N c f v order 0).val v ≠ none)⟩,
      fun _ _ => id, fun _ _ _ hx => by simp [augment] at hx; subst_vars; positivity⟩
  | succ k ih =>
    let r := scans N c f t order k
    exact Good.sweep (r := ⟨r.val,0::r.log⟩) ih _

/-- A path to the sink cannot start in a closed set that excludes it. -/
private theorem Good.disjoint (h : Good N c f t P) {S : Finset V}
    (closed : Closed N c f S) (ht : t ∉ S) : S ⊆ (reached P)ᶜ := by
  intro v hv
  apply mem_compl.mpr
  intro hr
  cases e : P v with
  | none => exact (mem_reached.mp hr) e
  | some p => exact ht ((h.path v p e).closure S closed hv)

private theorem stabilized (N : Network E V) (box : ∀ e, f e ≤ c e) (t : V)
    {order : List E} (cover : ∀ e, e ∈ order) (k : ℕ) :
    let R := reached (scans N c f t order k).val
    Closed N c f Rᶜ ∨ k+1 ≤ R.card := by
  induction k with
  | zero =>
    right
    exact card_pos.mpr ⟨t, mem_reached.mpr (by simp [scans])⟩
  | succ k ih =>
    let r := scans N c f t order k
    let R := reached r.val
    let T := reached (scans N c f t order (k+1)).val
    obtain ⟨sub,step⟩ := swept N c f (moves order) ⟨r.val,0::r.log⟩
    change R ⊆ T at sub
    by_cases eq : R = T
    · left
      change Closed N c f Tᶜ
      intro a ha hv
      apply mem_compl.mpr
      intro hw
      rw [← eq] at hw
      have hin : a ∈ moves order := by
        rcases a with ⟨e,d⟩
        cases d <;> exact List.mem_flatMap.mpr ⟨e, cover e, by simp⟩
      exact (mem_compl.mp hv) (step a hin ha hw)
    rcases ih with closed | size
    · have ht : t ∉ Rᶜ := notMem_compl.mpr (mem_reached.mpr (by simp [r,
        (scans_good N box t order k).sink]))
      have back : Rᶜ ⊆ Tᶜ := (scans_good N box t order (k+1)).disjoint closed ht
      exact (eq (Subset.antisymm sub (compl_le_compl_iff_le.mp back))).elim
    right
    exact Nat.succ_le_of_lt (size.trans_lt (card_lt_card ⟨sub,fun b => eq (Subset.antisymm sub b)⟩))

theorem search_spec (N : Network E V) (box : ∀ e, f e ≤ c e) (t : V)
    {order : List E} (cover : ∀ e, e ∈ order) :
    let P := (search N c f t order).val
    let U := (reached P)ᶜ
    t ∉ U ∧ Closed N c f U ∧ (∀ S, Closed N c f S → t ∉ S → S ⊆ U) ∧
      ∀ v p, P v = some p → PathSpec N c f t v (reached P) p := by
  have h := scans_good N box t order (Fintype.card V)
  refine ⟨notMem_compl.mpr (mem_reached.mpr (by simp [search,h.sink])), ?_,
    fun _ => h.disjoint, h.path⟩
  exact (stabilized N box t cover (Fintype.card V)).resolve_right
    (fun size => (Nat.not_succ_le_self _) (size.trans (card_le_univ _)))

end Minlp.ScalingCut
