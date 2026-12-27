module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Algebra.Order.Field.Rat
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Successive shortest augmentations with unit capacities

For the shortest path proposition in `report/topics/assignment-flow/method.tex`.
The index of an arc distinguishes parallel slots of equal cost. Reversing an arc
changes its residual cost and the sign of its potential difference. Flows use
the divergence identity tested against arbitrary vertex weights.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.ShortestAugment

structure Network (V E : Type*) where
  src : E → V
  dst : E → V
  cost : E → ℚ
  s : V
  t : V

namespace Network

variable {V E : Type*} (N : Network V E)

def feasible (n : ℕ) (f : Finset E) : Prop :=
  ∀ p : V → ℚ, ∑ e ∈ f, (p (N.src e) - p (N.dst e)) = n * (p N.s - p N.t)

def value (f : Finset E) : ℚ := ∑ e ∈ f, N.cost e

def Optimal (n : ℕ) (f : Finset E) : Prop :=
  N.feasible n f ∧ ∀ g, N.feasible n g → N.value f ≤ N.value g

def reduced (f : Finset E) (π : V → ℚ) (e : E) : ℚ :=
  if e ∈ f then -(N.cost e + π (N.src e) - π (N.dst e))
  else N.cost e + π (N.src e) - π (N.dst e)

def Valid (f : Finset E) (π : V → ℚ) : Prop := ∀ e, 0 ≤ N.reduced f π e

def tail (f : Finset E) (e : E) := if e ∈ f then N.dst e else N.src e
def head (f : Finset E) (e : E) := if e ∈ f then N.src e else N.dst e
def price (f : Finset E) (e : E) := if e ∈ f then -N.cost e else N.cost e

/-- A residual trail can repeat vertices but uses each arc at most once. -/
inductive Trail (N : Network V E) (f : Finset E) (x : V) : V → Finset E → Prop
  | nil : N.Trail f x x ∅
  | snoc {e : E} {P : Finset E} : N.Trail f x (N.tail f e) P → e ∉ P →
    N.Trail f x (N.head f e) (insert e P)

def Shortest (f P : Finset E) : Prop :=
  N.Trail f N.s N.t P ∧
    ∀ Q, N.Trail f N.s N.t Q → ∑ e ∈ P, N.price f e ≤ ∑ e ∈ Q, N.price f e

def push (f P : Finset E) : Finset E := (f \ P) ∪ (P \ f)

/-- One augmentation per iteration. The search can break ties arbitrarily. -/
inductive Run (N : Network V E) : ℕ → Finset E → Prop
  | start : N.Run 0 ∅
  | step {n : ℕ} {f P : Finset E} : N.Run n f → N.Shortest f P → N.Run (n+1) (push f P)

variable {N} {f P : Finset E} {n : ℕ} {π : V → ℚ} {x y : V}

private theorem changes (f P : Finset E) (w : E → ℚ) :
    (∑ e ∈ push f P, w e) =
      (∑ e ∈ f, w e) + ∑ e ∈ P, if e ∈ f then -w e else w e := by
  have disj : Disjoint (f \ P) (P \ f) := by
    rw [disjoint_left]
    intro e h h'
    exact (mem_sdiff.mp h).2 (mem_sdiff.mp h').1
  rw [push, sum_union disj, ← sum_inter_add_sum_sdiff f P w,
    ← sum_inter_add_sum_sdiff P f (fun e => if e ∈ f then -w e else w e)]
  rw [sum_congr rfl (fun e he => ite_eq_left (mem_inter.mp he).2),
    sum_congr rfl (fun e he => ite_eq_right (mem_sdiff.mp he).2)]
  rw [sum_neg_distrib, inter_comm P f]
  ring

private theorem compare (f g : Finset E) (w : E → ℚ)
    (h : ∀ e, 0 ≤ if e ∈ f then -w e else w e) :
    (∑ e ∈ f, w e) ≤ ∑ e ∈ g, w e := by
  have hfg : push f (push f g) = g := by
    ext e
    simp [push]
    tauto
  have c := changes f (push f g) w
  rw [hfg] at c
  exact le_trans (le_add_of_nonneg_right (sum_nonneg fun e _ => h e)) c.ge

private theorem reduced_sum (hf : N.feasible n f) (p : V → ℚ) :
    (∑ e ∈ f, (N.cost e + p (N.src e) - p (N.dst e))) =
      N.value f + n * (p N.s - p N.t) := by
  simp only [add_sub_assoc, sum_add_distrib, hf p, value]

/-- Nonnegative residual costs are a global certificate at the current value. -/
theorem optimal (hf : N.feasible n f) (hp : N.Valid f π) : N.Optimal n f := by
  refine ⟨hf, fun g hg => ?_⟩
  have le := compare f g (fun e => N.cost e + π (N.src e) - π (N.dst e)) hp
  rw [reduced_sum hf, reduced_sum hg] at le
  exact le_of_add_le_add_right le

theorem Trail.telescope (h : N.Trail f x y P) (p : V → ℚ) :
    (∑ e ∈ P, (p (N.tail f e) - p (N.head f e))) = p x - p y := by
  induction h with
  | nil => simp
  | snoc _ fresh ih => rw [sum_insert fresh, ih]; ring

theorem augment (hf : N.feasible n f) (h : N.Trail f N.s N.t P) :
    N.feasible (n+1) (push f P) := by
  intro p
  have id (e) : (if e ∈ f then -(p (N.src e) - p (N.dst e)) else p (N.src e) - p (N.dst e)) =
      p (N.tail f e) - p (N.head f e) := by
    by_cases he : e ∈ f <;> simp [tail,head,he]
  rw [changes, hf p, sum_congr rfl (fun e _ => id e), h.telescope]
  push_cast
  ring

theorem Trail.reduced_sum (h : N.Trail f x y P) (p : V → ℚ) :
    (∑ e ∈ P, N.reduced f p e) = (∑ e ∈ P, N.price f e) + (p x - p y) := by
  have id (e) : N.reduced f p e = N.price f e + (p (N.tail f e) - p (N.head f e)) := by
    by_cases he : e ∈ f <;> simp [reduced, tail, head, price, he] <;> ring
  rw [sum_congr rfl (fun e _ => id e), sum_add_distrib, h.telescope]

/-- Any arc on the trail has a prefix ending at its head. -/
private theorem Trail.prefix (h : N.Trail f x y P) {e : E} (he : e ∈ P) :
    ∃ Q ⊆ P, N.Trail f x (N.head f e) Q := by
  induction h with
  | nil => simp at he
  | @snoc j Q t fresh ih =>
    rcases mem_insert.mp he with rfl | h'
    · exact ⟨_, Subset.rfl, Trail.snoc t fresh⟩
    obtain ⟨R, r, hr⟩ := ih h'
    exact ⟨R, Subset.trans r (subset_insert ..), hr⟩

def Reach (N : Network V E) (f : Finset E) (y : V) : Prop :=
  ∃ P, N.Trail f N.s y P

theorem Reach.forward {e : E} (h : N.Reach f (N.tail f e)) : N.Reach f (N.head f e) := by
  obtain ⟨P, hP⟩ := h
  by_cases he : e ∈ P
  · obtain ⟨Q, _, hQ⟩ := hP.prefix he
    exact ⟨Q, hQ⟩
  exact ⟨_, hP.snoc he⟩

/-- If the sink were inaccessible, the indicator of the reachable set
would rule out every larger flow by the cut inequality. -/
theorem reach_of_larger {g : Finset E} {m : ℕ} (hf : N.feasible n f)
    (hg : N.feasible m g) (lt : n < m) : N.Reach f N.t := by
  by_contra nt
  let p : V → ℚ := fun v => if N.Reach f v then 1 else 0
  have hi (e) : p (N.tail f e) ≤ p (N.head f e) := by
    by_cases h : N.Reach f (N.tail f e)
    · simp [p, h, h.forward]
    · simp [p, h]
      split <;> norm_num
  have hc := compare f g (fun e => p (N.dst e) - p (N.src e)) (by
    intro e
    by_cases he : e ∈ f <;> simpa [head, tail, he] using hi e)
  have bal (F : Finset E) (k : ℕ) (hF : N.feasible k F) :
      (∑ e ∈ F, (p (N.dst e) - p (N.src e))) = -(k : ℚ) := by
    have hs : N.Reach f N.s := ⟨∅, .nil⟩
    have bal' := hF p
    rw [show p N.s = 1 by simp [p, hs], show p N.t = 0 by simp [p, nt]] at bal'
    rw [sum_sub_distrib] at bal' ⊢
    linarith
  rw [bal f n hf, bal g m hg] at hc
  exact lt.not_ge (by exact_mod_cast neg_le_neg_iff.mp hc)

variable [Fintype E]

/-- A shortest reduced-cost trail exists, with either sign of the input costs. -/
private theorem leastTrail (x : V) (hx : N.Reach f x) (p : V → ℚ) :
    ∃ P, N.Trail f N.s x P ∧
      ∀ Q, N.Trail f N.s x Q → ∑ e ∈ P, N.reduced f p e ≤ ∑ e ∈ Q, N.reduced f p e := by
  let A := univ.filter (N.Trail f N.s x)
  have mem (P : Finset E) : P ∈ A ↔ N.Trail f N.s x P := by simp [A]
  obtain ⟨Q, hQ⟩ := hx
  obtain ⟨P, hP, best⟩ := A.exists_min_image (fun S => ∑ e ∈ S, N.reduced f p e)
    ⟨Q, (mem Q).mpr hQ⟩
  exact ⟨P, (mem P).mp hP, fun R hR => best _ ((mem R).mpr hR)⟩

theorem shortest_exists (ht : N.Reach f N.t) : ∃ P, N.Shortest f P := by
  obtain ⟨P, path, best⟩ := leastTrail _ ht (fun _ => 0)
  refine ⟨P, path, fun Q hQ => ?_⟩
  simpa only [path.reduced_sum, hQ.reduced_sum, sub_self, add_zero] using best Q hQ

/-- Reachable distances are exact minima. A total label function can use
arbitrary placeholders elsewhere until the update fills them in. -/
def Distances (N : Network V E) (f : Finset E) (π d : V → ℚ) : Prop :=
  ∀ x, N.Reach f x → (∃ P, N.Trail f N.s x P ∧ d x = ∑ e ∈ P, N.reduced f π e) ∧
    ∀ Q, N.Trail f N.s x Q → d x ≤ ∑ e ∈ Q, N.reduced f π e

theorem distances (N : Network V E) (f : Finset E) (p : V → ℚ) :
    ∃ d, N.Distances f p d := by
  have labels (x : V) : ∃ a : ℚ, N.Reach f x →
      (∃ P, N.Trail f N.s x P ∧ a = ∑ e ∈ P, N.reduced f p e) ∧
      ∀ Q, N.Trail f N.s x Q → a ≤ ∑ e ∈ Q, N.reduced f p e := by
    by_cases hx : N.Reach f x
    · obtain ⟨P,hP,hmin⟩ := leastTrail x hx p
      exact ⟨_, fun _ => ⟨⟨P, hP, rfl⟩, hmin⟩⟩
    exact ⟨0, fun h => (hx h).elim⟩
  choose d hd using labels
  exact ⟨d, hd⟩

variable {d : V → ℚ}

omit [Fintype E] in
theorem Distances.source (labels : N.Distances f π d) (hp : N.Valid f π) :
    d N.s = 0 := by
  obtain ⟨⟨P,_,eq⟩,bound⟩ := labels N.s ⟨∅, .nil⟩
  exact le_antisymm (by simpa using bound ∅ .nil)
    (eq.symm ▸ sum_nonneg fun e _ => hp e)

omit [Fintype E] in
theorem Distances.arc (labels : N.Distances f π d) (hp : N.Valid f π) (e : E)
    (hx : N.Reach f (N.tail f e)) :
    d (N.head f e) ≤ d (N.tail f e) + N.reduced f π e := by
  obtain ⟨P, path, eq⟩ := (labels _ hx).1
  have bound := (labels _ hx.forward).2
  rw [eq]
  by_cases he : e ∈ P
  · obtain ⟨Q, sub, trail⟩ := path.prefix he
    exact (bound Q trail).trans ((sum_le_sum_of_subset_of_nonneg sub
      (fun j _ _ => hp j)).trans (le_add_of_nonneg_right (hp _)))
  simpa only [sum_insert he, add_comm] using bound _ (path.snoc he)

variable [Fintype V]

def increment (N : Network V E) (f : Finset E) (d : V → ℚ) (x : V) :=
  if N.Reach f x then d x
  else (univ.filter (N.Reach f)).sup' ⟨N.s, by simp [show N.Reach f N.s from ⟨∅, .nil⟩]⟩ d

omit [Fintype E] in
private theorem reach_max (N : Network V E) (f : Finset E) (d : V → ℚ) (x y : V)
    (hx : ¬N.Reach f x) (hy : N.Reach f y) : N.increment f d y ≤ N.increment f d x := by
  simp only [increment, ite_eq_left hy, ite_eq_right hx]
  exact le_sup' d (by simp [hy])

omit [Fintype E] [Fintype V] in
private theorem adjusted (N : Network V E) (f : Finset E) (π u : V → ℚ) (e : E) :
    N.reduced f (π + u) e = N.reduced f π e + u (N.tail f e) - u (N.head f e) := by
  by_cases he : e ∈ f <;> simp [reduced, head, tail, he] <;> ring

omit [Fintype E] in
/-- Dijkstra update. Outside the reachable set, use the largest finite
distance. No residual arc enters the unreachable set from outside it. -/
theorem update (hp : N.Valid f π) (labels : N.Distances f π d) :
    N.Valid f (π + N.increment f d) := by
  intro e
  rw [adjusted]
  by_cases ht : N.Reach f (N.tail f e)
  · simp only [increment, ite_eq_left ht, ite_eq_left ht.forward]
    linarith only [labels.arc hp e ht]
  by_cases hh : N.Reach f (N.head f e)
  · exact sub_nonneg.mpr ((N.reach_max f d _ _ ht hh).trans (le_add_of_nonneg_left (hp _)))
  simp only [increment, ite_eq_right ht, ite_eq_right hh, add_sub_cancel_right]
  exact hp e

omit [Fintype E] in
private theorem tight (hp : N.Valid f π) (labels : N.Distances f π d)
    (hs : N.Shortest f P) :
    ∀ e ∈ P, N.reduced f (π + N.increment f d) e = 0 := by
  have source : N.Reach f N.s := ⟨∅, .nil⟩
  have sink : N.Reach f N.t := ⟨_, hs.1⟩
  obtain ⟨⟨Q, path, eq⟩, bound⟩ := labels _ sink
  have val : d N.t = (∑ e ∈ P, N.reduced f π e) := by
    apply le_antisymm (bound _ hs.1)
    rw [eq, hs.1.reduced_sum, path.reduced_sum]
    exact add_le_add_left (hs.2 Q path) _
  apply (sum_eq_zero_iff_of_nonneg (fun e _ => update hp labels e)).mp
  rw [hs.1.reduced_sum] at val ⊢
  simp only [Pi.add_apply, increment, ite_eq_left source, ite_eq_left sink, labels.source hp]
  linarith only [val]

omit [Fintype E] [Fintype V] in
private theorem flip_valid (hp : N.Valid f π) (zero : ∀ e ∈ P, N.reduced f π e = 0) :
    N.Valid (push f P) π := by
  intro e
  by_cases h : e ∈ P
  · have heq : N.reduced (push f P) π e = -N.reduced f π e := by
      by_cases he : e ∈ f <;> simp [reduced, push, he, h]
    simp [heq, zero e h]
  simpa [reduced, push, h] using hp e

omit [Fintype E] in
/-- Each path arc now has reduced cost zero, so reversing it preserves
the sign of every residual cost. -/
theorem dijkstra (hp : N.Valid f π) (labels : N.Distances f π d)
    (hs : N.Shortest f P) :
    N.Valid (push f P) (π + N.increment f d) :=
  flip_valid (update hp labels) (tight hp labels hs)

/-- The successive shortest augmenting path proposition, including a
certificate at *every* step, for all shortest-path tie choices. -/
theorem ssp (start : N.Valid ∅ π) (run : N.Run n f) :
    N.Optimal n f ∧ ∃ p, N.Valid f p := by
  induction run with
  | start => exact ⟨optimal (n := 0) (by intro p; simp) start, _, start⟩
  | @step k g Q _ shortest ih =>
    obtain ⟨opt, p, hp⟩ := ih
    obtain ⟨δ, labels⟩ := N.distances g p
    have valid := dijkstra hp labels shortest
    exact ⟨optimal (augment opt.1 shortest.1) valid, _, valid⟩

/-- No partial run can get stuck below a feasible target, regardless
of the shortest paths selected so far. -/
theorem Run.next {m : ℕ} {g : Finset E} (start : N.Valid ∅ π)
    (run : N.Run n f) (lt : n < m) (target : N.feasible m g) :
    ∃ Q, N.Shortest f Q ∧ N.Run (n+1) (push f Q) := by
  obtain ⟨Q,hQ⟩ := shortest_exists (reach_of_larger (ssp start run).1.1 target lt)
  exact ⟨Q,hQ,run.step hQ⟩

theorem extend {m : ℕ} {g : Finset E} (start : N.Valid ∅ π)
    (run : N.Run n f) (le : n ≤ m) (target : N.feasible m g) :
    ∃ h, N.Run m h := by
  suffices ∀ k, n + k ≤ m → ∃ h, N.Run (n+k) h by
    simpa only [Nat.add_sub_of_le le] using this (m-n) (Nat.add_sub_of_le le).le
  intro k
  induction k with
  | zero => exact fun _ => ⟨f,run⟩
  | succ k ih =>
    intro h
    obtain ⟨u, hu⟩ := ih (by omega)
    obtain ⟨Q, _, nextRun⟩ := hu.next start (by omega) target
    exact ⟨_, nextRun⟩

theorem finish (start : N.Valid ∅ π) (w : N.feasible n f) :
    ∃ g, N.Run n g :=
  extend start .start (Nat.zero_le _) w

/-- All optima of one fixed value share the same reduced-cost
certificate. Only zero-reduced-cost arcs can change at a tie. -/
theorem optimum_potentials (start : N.Valid ∅ π) (opt : N.Optimal n f) :
    ∃ p, N.Valid f p := by
  obtain ⟨g, run⟩ := finish start opt.1
  obtain ⟨op, p, hp⟩ := ssp start run
  have eq := le_antisymm (opt.2 g op.1) (op.2 f opt.1)
  have sym : push g (push g f) = f := by
    ext e
    simp [push]
    tauto
  have diff := changes g (push g f) (fun e => N.cost e + p (N.src e) - p (N.dst e))
  rw [sym, reduced_sum opt.1, reduced_sum op.1, eq] at diff
  have total : ∑ e ∈ push g f, N.reduced g p e = 0 := by
    exact (add_left_cancel (diff.symm.trans (add_zero _).symm))
  have v := flip_valid hp ((sum_eq_zero_iff_of_nonneg (fun e _ => hp e)).mp total)
  exact ⟨p, by rwa [sym] at v⟩

omit [Fintype E] [Fintype V] in
theorem Trail.shorter {Q : Finset E} (h : N.Trail f x y P)
    (hp : N.Valid f π) (sub : Q ⊆ P) (q : N.Trail f x y Q) :
    (∑ e ∈ Q, N.price f e) ≤ ∑ e ∈ P, N.price f e := by
  have le := sum_le_sum_of_subset_of_nonneg sub (fun e _ _ => hp e)
  rw [q.reduced_sum, h.reduced_sum] at le
  exact le_of_add_le_add_right le

omit [Fintype E] [Fintype V] in
theorem Trail.simplify (h : N.Trail f x y P) :
    ∃ Q ⊆ P, N.Trail f x y Q ∧ (insert x (Q.image (N.head f))).card = Q.card + 1 := by
  induction h with
  | nil => exact ⟨∅, Subset.rfl, .nil, by simp⟩
  | @snoc e P t fresh ih =>
    obtain ⟨Q, sub, trail, sz⟩ := ih
    have simple : ∀ R ⊆ Q, (insert x (R.image (N.head f))).card = R.card + 1 := by
      intro R r
      have ne : x ∉ Q.image (N.head f) := by
        intro mem
        rw [insert_eq_of_mem mem] at sz
        have le := card_image_le (s := Q) (f := N.head f)
        omega
      have inj := card_image_iff.mp (by rw [card_insert_of_notMem ne] at sz; exact Nat.succ.inj sz)
      rw [card_insert_of_notMem (fun mem => ne (image_mono _ r mem)),
        card_image_iff.mpr (inj.mono r)]
    by_cases hx : N.head f e = x
    · exact ⟨∅, empty_subset _, hx.symm ▸ Trail.nil, by simp⟩
    by_cases rep : N.head f e ∈ Q.image (N.head f)
    · obtain ⟨j,hj,eq⟩ := mem_image.mp rep
      obtain ⟨R, r, hR⟩ := trail.prefix hj
      exact ⟨R, Subset.trans r (Subset.trans sub (subset_insert ..)), eq ▸ hR, simple R r⟩
    have mem : N.head f e ∉ insert x (Q.image (N.head f)) := by simp [hx, rep]
    have new : e ∉ Q := fun h' => fresh (sub h')
    exact ⟨insert e Q, insert_subset_insert _ sub, trail.snoc new, by
      rw [image_insert, insert_comm x, card_insert_of_notMem mem, card_insert_of_notMem new, sz]⟩

/-- A trail of minimum price can be chosen with distinct visited
vertices. Its number of arcs is bounded by the number of vertices minus one. -/
theorem shortest_simple (hp : N.Valid f π) (ht : N.Reach f N.t) :
    ∃ Q, N.Shortest f Q ∧ (insert N.s (Q.image (N.head f))).card = Q.card + 1 ∧
      Q.card ≤ Fintype.card V - 1 := by
  obtain ⟨P,t,h⟩ := shortest_exists ht
  obtain ⟨Q,sub,q,sz⟩ := t.simplify
  have count := card_le_univ (insert N.s (Q.image (N.head f)))
  exact ⟨Q, ⟨q, fun A ha => (t.shorter hp sub q).trans (h A ha)⟩,sz,by omega⟩

omit [Fintype E] [Fintype V] in
theorem Trail.append_bound {e : E} (t : N.Trail f x (N.tail f e) P)
    (hp : N.Valid f π) :
    ∃ Q, N.Trail f x (N.head f e) Q ∧
      ∑ j ∈ Q, N.price f j ≤ (∑ j ∈ P, N.price f j) + N.price f e := by
  by_cases he : e ∈ P
  · obtain ⟨Q, sub, hQ⟩ := t.prefix he
    refine ⟨Q, hQ, ?_⟩
    have le := sum_le_sum_of_subset_of_nonneg sub (fun j _ _ => hp j)
    rw [hQ.reduced_sum, t.reduced_sum] at le
    have pos : 0 ≤ N.price f e + π (N.tail f e) - π (N.head f e) := by
      have h := hp e
      by_cases h' : e ∈ f <;> simp [price, reduced, tail, head, h'] at h ⊢ <;> linarith
    linarith only [le, pos]
  exact ⟨_,t.snoc he, by rw [sum_insert he, add_comm]⟩

end Network
end Minlp.ShortestAugment
