module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Conditioned costs and path search

A binary vector is represented by its support. For a DAG, binary flow
balance describes exactly one path. Conditioning on an arc separates the
shortest path before and after it, also with signed weights. The prefix
bound pays cross terms in full and splits suffix pairs in half.
-/

noncomputable section
namespace Minlp.TransportFloor
open Finset

variable {A V : Type*}

/-- Signed costs. The diagonal vanishes and interactions are symmetric. -/
structure Costs (A : Type*) where
  c : ℝ
  e : A → ℝ
  q : A → A → ℝ
  symm : ∀ i j, q i j = q j i
  diag : ∀ i, q i i = 0

namespace Costs
variable (F : Costs A)

def cross (S : Finset A) (i : A) := ∑ j ∈ S, F.q i j

def value (S : Finset A) : ℝ :=
  F.c + (∑ i ∈ S, F.e i) + (∑ i ∈ S, F.cross S i) / 2

/-- Each unordered pair occurs precisely once. -/
theorem unordered [LinearOrder A] (S : Finset A) :
    F.value S = F.c + (∑ i ∈ S, F.e i) +
      ∑ i ∈ S, ∑ j ∈ S with i < j, F.q i j := by
  let U (i j : A) := if i < j then F.q i j else 0
  have h (i j : A) : F.q i j = U i j + U j i := by
    rcases lt_trichotomy i j with hij | rfl | hji
    · simp [U,hij,hij.not_gt]
    · simp [U,F.diag]
    · simp [U,hji,hji.not_gt,F.symm j i]
  have d : ∑ i ∈ S, F.cross S i =
      (∑ i ∈ S, ∑ j ∈ S, U i j) + ∑ j ∈ S, ∑ i ∈ S, U i j := by
    unfold cross
    rw [← sum_add_distrib]
    exact sum_congr rfl fun i _ => by
      rw [← sum_add_distrib]
      exact sum_congr rfl fun j _ => h i j
  rw [sum_comm (f := fun j i => U i j)] at d
  unfold value
  rw [d, add_self_div_two]
  simp only [U, sum_filter]

theorem integer_value [LinearOrder A] (c : ℤ) (e : A → ℤ) (q : A → A → ℤ)
    (hc : F.c = c) (he : ∀ i, F.e i = e i) (hq : ∀ i j, F.q i j = q i j) (S : Finset A) :
    ∃ z : ℤ, F.value S = z := by
  refine ⟨c + (∑ i ∈ S, e i) + ∑ i ∈ S, ∑ j ∈ S with i < j, q i j, ?_⟩
  simp only [F.unordered S, hc, he, hq, Int.cast_add, Int.cast_sum]

/-- Gilmore–Lawler bound for any selected feasible support. -/
theorem conditioned (S : Finset A) (T : A → ℝ) (ht : ∀ i ∈ S, T i ≤ F.cross S i) :
    F.c + ∑ i ∈ S, (F.e i + T i / 2) ≤ F.value S := by
  unfold value
  simp only [sum_add_distrib, div_eq_mul_inv, ← sum_mul, ← add_assoc]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (sum_le_sum ht) (by norm_num))

/-- Any relaxation containing the feasible supports suffices. Integer
objective values permit the final ceiling. -/
theorem master (X Q : Finset A → Prop) (T : A → ℝ) (L : ℝ)
    (contain : ∀ S, X S → Q S)
    (ht : ∀ S, X S → ∀ i ∈ S, T i ≤ F.cross S i)
    (relax : ∀ S, Q S → L ≤ F.c + ∑ i ∈ S, (F.e i + T i / 2))
    (S : Finset A) (hs : X S) (z : ℤ) (hz : F.value S = z) :
    ⌈L⌉ ≤ z :=
  Int.ceil_le.mpr ((relax S (contain S hs)).trans ((F.conditioned S T (ht S hs)).trans_eq hz))

theorem simplex {I : Type*} (K : Finset I) (opt : I → Finset A)
    (nonempty : ∀ i, (opt i).Nonempty)
    (x : I → A) (hx : ∀ i ∈ K, x i ∈ opt i) (g : A → ℝ) :
    ∑ i ∈ K, (opt i).inf' (nonempty i) g ≤ ∑ i ∈ K, g (x i) := by
  exact sum_le_sum fun i hi => inf'_le g (hx i hi)

variable [DecidableEq A]

theorem split (P S : Finset A) (h : Disjoint P S) :
    F.value (P ∪ S) = F.value P +
      (∑ i ∈ S, (F.e i + F.cross P i)) + (∑ i ∈ S, F.cross S i) / 2 := by
  have swap : ∑ i ∈ P, F.cross S i = ∑ j ∈ S, F.cross P j := by
    unfold cross
    rw [sum_comm]
    exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => F.symm i j
  have ext (i : A) : F.cross (P ∪ S) i = F.cross P i + F.cross S i := sum_union h
  unfold value
  simp only [sum_union h, ext, sum_add_distrib, swap]
  ring

end Costs

/-- A topological ranking is the acyclicity certificate. Parallel arcs
and isolated vertices are allowed. -/
structure DAG (A V : Type*) where
  src : A → V
  dst : A → V
  rank : V → ℕ
  forward : ∀ i, rank (src i) < rank (dst i)

namespace DAG
variable (G : DAG A V) [DecidableEq A]

inductive Path : V → V → Finset A → Prop where
  | nil (v) : Path v v ∅
  | step {i t S} (rest : Path (G.dst i) t S) : Path (G.src i) t (insert i S)

variable {G} {s t a : V} {S P : Finset A}

theorem Path.le (h : G.Path s t S) : G.rank s ≤ G.rank t := by
  induction h with
  | nil => exact le_rfl
  | @step i _ _ _ ih => exact (G.forward i).le.trans ih

theorem Path.between (h : G.Path s t S) {i} (hi : i ∈ S) :
    G.rank s ≤ G.rank (G.src i) ∧ G.rank (G.dst i) ≤ G.rank t := by
  induction h with
  | nil => simp at hi
  | @step j _ _ h ih =>
    rcases mem_insert.mp hi with rfl | hi
    · exact ⟨le_rfl,h.le⟩
    · exact ⟨(G.forward j).le.trans (ih hi).1,(ih hi).2⟩

theorem Path.fresh {i} (h : G.Path (G.dst i) t S) : i ∉ S :=
  fun hi => (G.forward i).not_ge (h.between hi).1

theorem Path.disjoint (p : G.Path s a P) (w : G.Path a t S) : Disjoint P S :=
  disjoint_left.mpr fun i hi hj => (G.forward i).not_ge ((p.between hi).2.trans (w.between hj).1)

theorem Path.append (p : G.Path s a P) (w : G.Path a t S) : G.Path s t (P ∪ S) := by
  induction p with
  | nil => simpa using w
  | step _ ih =>
    rw [insert_union]
    exact .step (ih w)

theorem Path.split (w : G.Path s t S) {i : A} (hi : i ∈ S) :
    ∃ P Q, G.Path s (G.src i) P ∧ G.Path (G.dst i) t Q ∧ S = P ∪ insert i Q := by
  induction w with
  | nil => simp at hi
  | @step j _ _ w ih =>
    rcases mem_insert.mp hi with rfl | h
    · exact ⟨∅, _, .nil _, w, by simp⟩
    · obtain ⟨P,Q,hp,hq,he⟩ := ih h
      exact ⟨insert j P, Q, .step hp, hq, by rw [insert_union,he]⟩

section Incidence
variable [DecidableEq V]

def balance (u v x : V) : ℤ := (if u = x then 1 else 0) - (if v = x then 1 else 0)

def Flow (G : DAG A V) (s t : V) (S : Finset A) : Prop :=
  ∀ x, ∑ i ∈ S, balance (G.src i) (G.dst i) x = balance s t x

theorem Path.flow (w : G.Path s t S) : G.Flow s t S := by
  induction w with
  | nil => intro x; simp [balance]
  | @step i _ _ rest ih =>
    intro x
    rw [sum_insert rest.fresh, ih]
    unfold balance
    ring

omit [DecidableEq A] in
private theorem circulation {G : DAG A V} (h : G.Flow t t S) : S = ∅ := by
  by_contra hn
  obtain ⟨i,hi,hm⟩ := exists_max_image S (fun j => G.rank (G.dst j)) (nonempty_iff_ne_empty.mpr hn)
  have hnout (j : A) (hj : j ∈ S) : G.src j ≠ G.dst i := by
    intro e
    have f := G.forward j
    rw [e] at f
    exact f.not_ge (hm j hj)
  have neg : ∑ j ∈ S, balance (G.src j) (G.dst j) (G.dst i) < 0 := by
    apply sum_neg'
    · intro j hj
      simp only [balance, ite_eq_right (hnout j hj)]
      split <;> norm_num
    · exact ⟨i,hi,by simp [balance,hnout i hi]⟩
  rw [h] at neg
  simp [balance] at neg

theorem Flow.path (h : G.Flow s t S) : G.Path s t S := by
  induction S using Finset.strongInductionOn generalizing s with
  | _ S ih =>
    by_cases st : s = t
    · subst s
      rw [circulation h]
      exact .nil _
    have out : ∃ i ∈ S, G.src i = s := by
      by_contra! bad
      have nonpos : ∑ i ∈ S, balance (G.src i) (G.dst i) s ≤ 0 := by
        apply sum_nonpos
        intro i hi
        simp only [balance, ite_eq_right (bad i hi)]
        split <;> norm_num
      rw [h] at nonpos
      simp [balance, Ne.symm st] at nonpos
    obtain ⟨i,hi,eq⟩ := out
    have rest : G.Flow (G.dst i) t (S.erase i) := by
      intro x
      have e := sum_erase_add S (fun j => balance (G.src j) (G.dst j) x) hi
      rw [h,eq] at e
      unfold balance at e ⊢
      linarith
    rw [← eq, ← insert_erase hi]
    exact .step (ih _ (erase_ssubset hi) rest)

end Incidence

variable [Fintype A]

/-- A distance is read only on reachable pairs. No fictitious large value
enters a path cost. -/
def distance (G : DAG A V) (w : A → ℝ) (a t : V) : ℝ := by
  classical
  let paths := (univ : Finset (Finset A)).filter (G.Path a t)
  exact if h : paths.Nonempty then paths.inf' h (fun S => ∑ i ∈ S, w i) else 0

theorem shortest (w : A → ℝ) (p : G.Path s t P) :
    (∃ S, G.Path s t S ∧ G.distance w s t = ∑ i ∈ S, w i) ∧
    G.distance w s t ≤ ∑ i ∈ P, w i := by
  classical
  unfold distance
  let paths := (univ : Finset (Finset A)).filter (G.Path s t)
  have mem : P ∈ paths := mem_filter.mpr ⟨mem_univ _,p⟩
  have ne : paths.Nonempty := ⟨P,mem⟩
  rw [dite_eq_left ne]
  obtain ⟨S,hS,e⟩ := exists_mem_eq_inf' ne (fun S => ∑ i ∈ S, w i)
  exact ⟨⟨S,(mem_filter.mp hS).2,e⟩, inf'_le _ mem⟩

theorem bellman (w : A → ℝ) (p : G.Path s t P) (st : s ≠ t) :
    (∃ i, G.src i = s ∧ (∃ Q, G.Path (G.dst i) t Q) ∧
      G.distance w s t = w i + G.distance w (G.dst i) t) ∧
    ∀ i, G.src i = s → ∀ Q, G.Path (G.dst i) t Q →
      G.distance w s t ≤ w i + G.distance w (G.dst i) t := by
  have step (i : A) (h : G.src i = s) (Q : Finset A) (q : G.Path (G.dst i) t Q) :
      G.distance w s t ≤ w i + G.distance w (G.dst i) t := by
    obtain ⟨R,r,hr⟩ := (shortest w q).1
    have b := (shortest w (Path.step r)).2
    rw [sum_insert r.fresh, h, ← hr] at b
    exact b
  refine ⟨?_,step⟩
  obtain ⟨S,z,hz⟩ := (shortest w p).1
  cases z with
  | nil => contradiction
  | @step i _ Q q =>
    rw [sum_insert q.fresh] at hz
    exact ⟨i,rfl,⟨Q,q⟩,le_antisymm (step i rfl Q q)
      (by rw [hz]; exact add_le_add le_rfl (shortest w q).2)⟩

def conditional (G : DAG A V) (F : Costs A) (a t : V) (i : A) : ℝ :=
  G.distance (F.q i) a (G.src i) + G.distance (F.q i) (G.dst i) t

omit [Fintype A] in
private theorem through (F : Costs A) {i : A} (p : G.Path s (G.src i) P)
    (q : G.Path (G.dst i) t S) :
    F.cross (P ∪ insert i S) i = (∑ j ∈ P, F.q i j) + ∑ j ∈ S, F.q i j := by
  unfold Costs.cross
  rw [sum_union (p.disjoint (.step q)), sum_insert q.fresh, F.diag, zero_add]

/-- The two shortest subpaths can be joined independently. -/
theorem conditional_exact (F : Costs A) (p : G.Path s t S) {i : A} (hi : i ∈ S) :
    (∃ Q, G.Path s t Q ∧ i ∈ Q ∧ F.cross Q i = G.conditional F s t i) ∧
    G.conditional F s t i ≤ F.cross S i := by
  obtain ⟨R,U,r,u,rfl⟩ := p.split hi
  obtain ⟨⟨P',p',distP⟩,hr⟩ := shortest (F.q i) r
  obtain ⟨⟨Q',q',distQ⟩,hu⟩ := shortest (F.q i) u
  unfold conditional
  refine ⟨⟨_,p'.append (.step q'),by simp, ?_⟩, ?_⟩
  · rw [through F p' q', distP, distQ]
  · rw [through F r u]
    exact add_le_add hr hu

def price (G : DAG A V) (F : Costs A) (P : Finset A) (a t : V) (i : A) : ℝ :=
  F.e i + F.cross P i + G.conditional F a t i / 2

def bound (G : DAG A V) (F : Costs A) (P : Finset A) (a t : V) : ℝ :=
  F.value P + G.distance (G.price F P a t) a t

theorem prefix_bound (F : Costs A) (p : G.Path s a P) (w : G.Path a t S) :
    G.bound F P a t ≤ F.value (P ∪ S) := by
  rw [F.split P S (p.disjoint w)]
  refine (add_le_add le_rfl (shortest (G.price F P a t) w).2).trans ?_
  unfold price
  simp only [sum_add_distrib, div_eq_mul_inv, ← sum_mul, ← add_assoc]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_right
    (sum_le_sum fun _ hi => (conditional_exact F w hi).2) (by norm_num))

theorem root_bound (F : Costs A) (w : G.Path s t S) :
    G.bound F ∅ s t ≤ F.value S := by
  simpa using prefix_bound F (.nil _) w

/-- A completed prefix tree. A cutoff may use any previous incumbent
whose value was no smaller than the final incumbent U. -/
inductive Closed (G : DAG A V) (F : Costs A) (t : V) (U : ℤ) : V → Finset A → Prop where
  | unreachable {a : V} {P : Finset A} (none : ∀ S, ¬G.Path a t S) : Closed G F t U a P
  | leaf {P : Finset A} (paid : U ≤ F.value P) : Closed G F t U t P
  | prune {a : V} {P : Finset A} (cutoff : U ≤ ⌈G.bound F P a t⌉) : Closed G F t U a P
  | branch {a : V} {P : Finset A} (live : a ≠ t)
      (child : ∀ i, G.src i = a → Closed G F t U (G.dst i) (insert i P)) : Closed G F t U a P

variable {F : Costs A} {U : ℤ}

theorem Closed.lower (done : G.Closed F t U a P) (p : G.Path s a P) (w : G.Path a t S)
    (z : ℤ) (hz : F.value (P ∪ S) = z) : U ≤ z := by
  induction done generalizing S with
  | unreachable none => exact absurd w (none _)
  | leaf paid =>
    have empty : S = ∅ := by
      by_contra hn
      obtain ⟨i,hi⟩ := nonempty_iff_ne_empty.mpr hn
      have b := w.between hi
      exact (G.forward i).not_ge (b.2.trans b.1)
    rw [empty,union_empty] at hz
    exact Int.cast_le.mp (paid.trans_eq hz)
  | prune cutoff =>
    exact cutoff.trans (Int.ceil_le.mpr ((prefix_bound F p w).trans_eq hz))
  | @branch a P live _ ih =>
    cases w with
    | nil => contradiction
    | @step i _ R rest =>
      have h := p.append (Path.step (Path.nil (G := G) (G.dst i)))
      rw [union_insert,union_empty] at h
      apply ih i rfl h rest
      rw [insert_union, ← union_insert]
      exact hz

/-- Exhaustive search always has a finite certificate for any valid
lower bound. Branch depth is bounded by the remaining topological rank. -/
theorem enumerate {a : V} {P : Finset A} (lower : ∀ R, G.Path s t R → U ≤ F.value R)
    (p : G.Path s a P) : G.Closed F t U a P := by
  by_cases reached : a = t
  · subst a
    exact .leaf (lower P p)
  by_cases live : ∃ S, G.Path a t S
  · obtain ⟨S,w⟩ := live
    have progress : G.rank a < G.rank t := by
      cases w with
      | nil => contradiction
      | @step i _ _ h => exact (G.forward i).trans_le h.le
    apply Closed.branch reached
    intro i hi
    have tail : G.Path a (G.dst i) {i} := hi ▸ Path.step (Path.nil _)
    have ext := p.append tail
    rw [show ({i} : Finset A) = insert i ∅ from rfl, union_insert, union_empty] at ext
    exact enumerate lower ext
  · exact .unreachable (fun S w => live ⟨S,w⟩)
termination_by G.rank t - G.rank a
decreasing_by
  have h := G.forward i
  rw [hi] at h
  omega

theorem optimal (done : G.Closed F t U s ∅) (winner : G.Path s t P)
    (value : F.value P = U) (integral : ∀ Q, G.Path s t Q → ∃ z : ℤ, F.value Q = z) :
    G.Path s t P ∧ ∀ Q, G.Path s t Q → F.value P ≤ F.value Q := by
  refine ⟨winner,?_⟩
  intro Q hQ
  obtain ⟨z,hz⟩ := integral Q hQ
  rw [value,hz]
  exact Int.cast_le.mpr (done.lower (.nil _) hQ z (by simpa using hz))

section Arithmetic

/-- Integer data make the prefix lower bound a half-integer. -/
theorem doubled_integer [LinearOrder A] (G : DAG A V) (F : Costs A)
    (c : ℤ) (e : A → ℤ) (q : A → A → ℤ)
    (hc : F.c = c) (he : ∀ i, F.e i = e i) (hq : ∀ i j, F.q i j = q i j)
    (P : Finset A) (w : G.Path a t S) : ∃ n : ℤ, 2 * G.bound F P a t = n := by
  obtain ⟨k,hk⟩ := F.integer_value c e q hc he hq P
  obtain ⟨R,r,eq⟩ := (shortest (G.price F P a t) w).1
  have h (i : A) (hi : i ∈ R) : ∃ z : ℤ, 2 * G.price F P a t i = z := by
    obtain ⟨Q,_,_,eqQ⟩ := (conditional_exact F r hi).1
    refine ⟨2 * (e i + ∑ j ∈ P, q i j) + ∑ j ∈ Q, q i j, ?_⟩
    rw [price, ← eqQ]
    simp only [Costs.cross, he, hq, Int.cast_add, Int.cast_mul, Int.cast_ofNat, Int.cast_sum]
    ring
  choose! z hz using h
  refine ⟨2*k + ∑ i ∈ R, z i, ?_⟩
  rw [bound, eq, hk, mul_add, mul_sum, sum_congr rfl hz]
  simp

omit [Fintype A] [DecidableEq A] in
theorem prune_test {B : ℝ} {n : ℤ} (hn : 2*B = n) :
    U ≤ ⌈B⌉ ↔ 2*U - 1 ≤ n := by
  have a : U ≤ ⌈B⌉ ↔ U - 1 < ⌈B⌉ := by omega
  have b : 2*U - 1 ≤ n ↔ 2*(U - 1) < n := by omega
  rw [a, b, Int.lt_ceil, ← Int.cast_lt (R := ℝ), ← hn]
  push_cast
  constructor <;> intro h <;> linarith

omit [DecidableEq A] in
private theorem subset_bound {f : A → ℝ} (S : Finset A) :
    |∑ i ∈ S, f i| ≤ ∑ i, |f i| :=
  (abs_sum_le_sum_abs _ _).trans
    (sum_le_sum_of_subset_of_nonneg (subset_univ S) fun _ _ _ => abs_nonneg _)

omit [DecidableEq A] in
private theorem row_bound (F : Costs A) (S : Finset A) (W : A → Finset A) :
    |∑ i ∈ S, F.cross (W i) i| ≤ ∑ i, ∑ j, |F.q i j| := by
  apply (abs_sum_le_sum_abs _ _).trans
  refine (sum_le_sum (fun i _ => subset_bound (f := F.q i) (W i))).trans ?_
  exact sum_le_sum_of_subset_of_nonneg (subset_univ S) fun _ _ _ => sum_nonneg fun _ _ => abs_nonneg _

/-- The three partial sums may stop independently. The symmetric mass
Q counts both orders of each pair, so 4 Q is eight times the absolute
mass of the unordered coefficients. -/
theorem partial_bound (G : DAG A V) (F : Costs A) (P U R S : Finset A) (a t : V)
    (live : ∀ i ∈ S, ∃ W, G.Path a t W ∧ i ∈ W) :
    |2 * F.value P + 2 * (∑ i ∈ U, F.e i) + 2 * (∑ i ∈ R, F.cross P i) +
      ∑ i ∈ S, G.conditional F a t i| ≤
      2 * |F.c| + 4 * (∑ i, |F.e i|) + 4 * ∑ i, ∑ j, |F.q i j| := by
  have h (i : A) (hi : i ∈ S) : ∃ W, G.conditional F a t i = F.cross W i := by
    obtain ⟨V,v,hv⟩ := live i hi
    obtain ⟨W,_,_,eq⟩ := (conditional_exact F v hv).1
    exact ⟨W,eq.symm⟩
  choose! W hw using h
  rw [sum_congr rfl hw]
  unfold Costs.value
  have a₁ := abs_le.mp (subset_bound (f := F.e) P)
  have a₂ := abs_le.mp (subset_bound (f := F.e) U)
  have b₁ := abs_le.mp (row_bound F P (fun _ => P))
  have b₂ := abs_le.mp (row_bound F R (fun _ => P))
  have b₃ := abs_le.mp (row_bound F S W)
  rw [abs_le]
  constructor <;> linarith only [a₁.1,a₁.2,a₂.1,a₂.2,b₁.1,b₁.2,b₂.1,b₂.2,b₃.1,b₃.2,
    le_abs_self F.c, neg_le_abs F.c]

end Arithmetic

end DAG
end Minlp.TransportFloor
