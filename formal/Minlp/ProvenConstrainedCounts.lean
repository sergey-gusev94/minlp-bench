module

public import Minlp.OrderedCounts
public import Mathlib.Data.Finsupp.Multiset
public import Mathlib.Data.Sym.Card
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Algebra.Order.Archimedean.Real.Basic

@[expose] public section

/-!
# Enumeration and state counts for constrained ordered assignments

Weak compositions give the complete finite search space. For interval quotas
a retained count vector is determined by its used total and all open starts.
Counting these keys bounds the number of attempted transitions, including
attempts discarded for violating a quota.
-/

noncomputable section
namespace Minlp.OrderedCounts
open Finset
open scoped Classical

variable {G N : ℕ}

/-- Monge comparisons between arbitrary positions follow from the adjacent rows. -/
theorem monge_pair {c : ℕ → Fin G → ℝ} (hc : Monge N c)
    {i j : ℕ} (ij : i < j) (hj : j < N) {g h : Fin G} (gh : g < h) :
    c i g + c j h ≤ c i h + c j g := by
  induction j with
  | zero => omega
  | succ j ih =>
    have adj := hc j hj g h gh
    rcases (Nat.le_of_lt_succ ij).eq_or_lt with rfl | lt
    · exact adj
    · linarith [ih lt (by omega)]

/-- Each multiset of N group labels yields one count vector. -/
def vectors (G N : ℕ) : Finset (Fin G → ℕ) :=
  (univ : Finset (Sym (Fin G) N)).image fun s => (Sym.equivNatSumOfFintype (Fin G) N s).val

theorem mem_vectors {k : Fin G → ℕ} : k ∈ vectors G N ↔ ∑ g, k g = N := by
  let e := Sym.equivNatSumOfFintype (Fin G) N
  constructor
  · intro h
    obtain ⟨s,_,rfl⟩ := mem_image.mp h
    exact (e s).property
  · intro h
    exact mem_image.mpr ⟨e.symm ⟨k,h⟩, mem_univ _, congrArg Subtype.val (e.apply_symm_apply _)⟩

theorem vectors_card (hG : 0 < G) (N : ℕ) :
    (vectors G N).card = (N + G - 1).choose (G - 1) := by
  have inj : Function.Injective (fun s => (Sym.equivNatSumOfFintype (Fin G) N s).val) :=
    Subtype.val_injective.comp (Sym.equivNatSumOfFintype (Fin G) N).injective
  rw [vectors, card_image_of_injective _ inj, card_univ, Sym.card_sym_eq_choose,
    Fintype.card_fin, Nat.add_comm G N]
  exact Nat.choose_symm_of_eq_add (by omega)

/-- Filtering all vectors by any count predicate gives an attained minimum
for both the count problem and the original assignment problem. -/
theorem block_minimum {c h : ℕ → Fin G → ℝ} (hc : Monge N c) (hh : Profiles N h)
    (ok : (Fin G → ℕ) → Prop) (C : ℝ)
    (ne : ∃ k, (∑ g, k g) = N ∧ ok k) :
    ∃ k : Fin G → ℕ, ∃ hk : ∑ g, k g = N,
      ok (counts (label (blocks hk))) ∧
      C + assignmentCost c h (label (blocks hk)) = C + countCost c h k ∧
      (∀ l ∈ vectors G N, ok l → C + countCost c h k ≤ C + countCost c h l) ∧
      ∀ x : Fin N → Fin G, ok (counts x) → C + countCost c h k ≤ C + assignmentCost c h x := by
  obtain ⟨m,hm,om⟩ := ne
  obtain ⟨k,hk,least⟩ := exists_min_image ((vectors G N).filter ok) (countCost c h)
    ⟨m,mem_filter.mpr ⟨mem_vectors.mpr hm,om⟩⟩
  obtain ⟨hmem,hok⟩ := mem_filter.mp hk
  refine ⟨k,mem_vectors.mp hmem,by rwa [counts_label],by rw [attain],?_,?_⟩
  · exact fun l hl ol => add_le_add le_rfl (least l (mem_filter.mpr ⟨hl,ol⟩))
  · intro x ox
    have htotal := mem_vectors.mpr (placement_total (positions x))
    exact add_le_add le_rfl ((least _ (mem_filter.mpr ⟨htotal,ox⟩)).trans (assignment_bound hc hh x))

/-- The sharp range needed for pruning a weighted count row. The set S
can be all groups, or just those remaining after a prefix is fixed. -/
theorem weight_extrema (β : Fin G → ℝ) (S : Finset (Fin G)) (hs : S.Nonempty) (N : ℕ) :
    let values := {v : ℝ | ∃ k : Fin G → ℕ, ∑ g ∈ S, k g = N ∧
      ∑ g ∈ S, (k g : ℝ) * β g = v}
    IsLeast values (N * S.inf' hs β) ∧ IsGreatest values (N * S.sup' hs β) := by
  have at_group (g : Fin G) (hg : g ∈ S) :
      ∃ k : Fin G → ℕ, ∑ i ∈ S, k i = N ∧ ∑ i ∈ S, (k i : ℝ) * β i = N * β g := by
    refine ⟨fun i => if i = g then N else 0, ?_, ?_⟩ <;> simp [hg, ite_mul]
  obtain ⟨a,ha,ea⟩ := exists_mem_eq_inf' hs β
  obtain ⟨b,hb,eb⟩ := exists_mem_eq_sup' hs β
  refine ⟨⟨by rw [ea]; exact at_group a ha, ?_⟩, ⟨by rw [eb]; exact at_group b hb, ?_⟩⟩
  · rintro _ ⟨k,rfl,rfl⟩
    rw [Nat.cast_sum, sum_mul]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (inf'_le β hi) (Nat.cast_nonneg _)
  · rintro _ ⟨k,rfl,rfl⟩
    rw [Nat.cast_sum, sum_mul]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (le_sup' β hi) (Nat.cast_nonneg _)

namespace Frontier

variable {Q : Set (Quota G)}

/-- At the last boundary all feasible vectors of total N have the same
key. For arbitrary real block costs the retained vector minimizes the sum. -/
theorem frontier_minimum (D : Fin G → ℕ → ℕ → ℝ)
    (ne : ∃ x : Fin G → ℕ, (∑ g, x g) = N ∧ ∀ q ∈ Q, Respects x q) :
    ∃ k ∈ table Q N D G, (∑ g, k g) = N ∧ (∀ q ∈ Q, Respects k q) ∧
      ∀ x : Fin G → ℕ, (∑ g, x g) = N → (∀ q ∈ Q, Respects x q) →
        cost D G k ≤ cost D G x := by
  obtain ⟨x,hx,ok⟩ := ne
  obtain ⟨k,hk,tk,_⟩ := (prefix_frontier D Q N (cost D G x)).mp ⟨x,hx,ok,le_rfl⟩
  refine ⟨k,hk,tk,fun q hq => (table_valid hk).2 q hq q.last.isLt,?_⟩
  intro y hy oy
  obtain ⟨l,hl,tl,le⟩ := (prefix_frontier D Q N (cost D G y)).mp ⟨y,hy,oy,le_rfl⟩
  have eq : key Q G k = key Q G l := by
    refine Prod.ext (by simp [key,tk,tl]) ?_
    funext a
    obtain ⟨q,_,_,bad⟩ := a.property.2.2
    exact (q.last.isLt.not_ge bad).elim
  rwa [table_unique hk hl eq]

theorem before_mono (k : Fin G → ℕ) : Monotone (before k) := by
  intro a b hab
  exact sum_le_sum_of_subset (range_mono hab)

/-- Distinct quota starts count only once, regardless of how many quotas
with that start are still open. -/
def width (Q : Set (Quota G)) (j : ℕ) := Fintype.card {a // Open Q j a}

theorem table_card (D : Fin G → ℕ → ℕ → ℝ) (Q : Set (Quota G)) (N j : ℕ) :
    (table Q N D j).card ≤ (N + 1) ^ (width Q j + 1) := by
  let A := {a // Open Q j a}
  let code (x : ↥(table Q N D j)) : Fin (N+1) × (A → Fin (N+1)) :=
    (⟨before x.val j, Nat.lt_succ_of_le (table_valid x.property).1⟩,
      fun a => ⟨before x.val a.val.val, Nat.lt_succ_of_le
        ((before_mono x.val a.property.2.1.le).trans (table_valid x.property).1)⟩)
  have inj : Function.Injective code := by
    intro x y he
    apply Subtype.ext
    apply table_unique x.property y.property
    refine Prod.ext (congrArg (fun p => p.1.val) he) ?_
    funext a
    exact congrArg (fun p => (p.2 a).val) he
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_coe, Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, mul_comm] at h
  rw [pow_succ]
  exact h

/-- The product lists every pair of a retained prefix and a proposed count
before any feasibility check. -/
theorem transition_count (D : Fin G → ℕ → ℕ → ℝ) (N : ℕ) {ω : ℕ}
    (hw : ∀ j < G, width Q j ≤ ω) :
    ∑ j ∈ range G, ((table Q N D j) ×ˢ range (N+1)).card ≤ G * (N+1)^(ω+2) := by
  conv_rhs => rw [← card_range G, ← smul_eq_mul, ← sum_const]
  refine sum_le_sum fun j hj => ?_
  rw [card_product, card_range, pow_succ _ (ω+1)]
  exact Nat.mul_le_mul_right _ ((table_card D Q N j).trans
    (Nat.pow_le_pow_right (by omega) (Nat.succ_le_succ (hw j (mem_range.mp hj)))))

/-- Single-group bounds never require an extra remembered start. -/
theorem singleton_width (hs : ∀ q ∈ Q, q.first = q.last) (j : ℕ) : width Q j = 0 := by
  apply Fintype.card_eq_zero_iff.mpr
  refine ⟨?_⟩
  rintro ⟨a,_,ha,q,hq,rfl,hj⟩
  rw [hs q hq] at ha
  omega

/-- Clip an interval to integer counts in [0,N]. A negative upper bound
produces an empty interval, including when zero would pass the lower bound. -/
def clip (q : Quota G) (N : ℕ) (l u : ℝ) : Quota G :=
  { q with lower := if ⌊u⌋ < 0 then N+1 else ⌈l⌉.toNat, upper := min N ⌊u⌋.toNat }

private theorem clip_iff (q : Quota G) {k : Fin G → ℕ} (hk : ∑ g, k g = N) (l u : ℝ) :
    Respects k (clip q N l u) ↔
      ((before k (q.last.val+1) - before k q.first.val : ℕ) : ℝ) ∈ Set.Icc l u := by
  let t := before k (q.last.val+1) - before k q.first.val
  have ht : t ≤ N := (Nat.sub_le _ _).trans ((before_mono k q.last.isLt).trans_eq
    ((before_all k).trans hk))
  have lo : l ≤ (t : ℝ) ↔ ⌈l⌉ ≤ (t : ℤ) := by
    simpa using (Int.ceil_le (a := l) (z := (t : ℤ))).symm
  have hi : (t : ℝ) ≤ u ↔ (t : ℤ) ≤ ⌊u⌋ := by
    simpa using (Int.le_floor (a := u) (z := (t : ℤ))).symm
  change t ∈ Set.Icc (clip q N l u).lower (clip q N l u).upper ↔ (t : ℝ) ∈ Set.Icc l u
  simp only [Set.mem_Icc, lo, hi, clip]
  split <;> omega

/-- The two levels can occur in either order. The sides supplied here
already exclude the item potentials and the constant part of the row. -/
def normalize (q : Quota G) (N : ℕ) (base δ l u : ℝ) : Quota G :=
  if 0 < δ then clip q N ((l-N*base)/δ) ((u-N*base)/δ)
  else clip q N ((u-N*base)/δ) ((l-N*base)/δ)

theorem normalize_iff (q : Quota G) {k : Fin G → ℕ} (hk : ∑ g, k g = N)
    (base δ l u : ℝ) (hne : δ ≠ 0) :
    Respects k (normalize q N base δ l u) ↔
      ∑ g, (k g : ℝ) * (base + if q.first ≤ g ∧ g ≤ q.last then δ else 0) ∈ Set.Icc l u := by
  rw [two_level_row q hk, normalize]
  split
  · rename_i h
    rw [clip_iff q hk, Set.mem_Icc, Set.mem_Icc, div_le_iff₀ h, le_div_iff₀ h]
    constructor <;> intro h' <;> constructor <;> linarith [h'.1, h'.2]
  · rename_i h
    have neg := lt_of_le_of_ne (not_lt.mp h) hne
    rw [clip_iff q hk, Set.mem_Icc, Set.mem_Icc, div_le_iff_of_neg neg, le_div_iff_of_neg neg]
    constructor <;> intro h' <;> constructor <;> linarith [h'.1, h'.2]

end Frontier
end Minlp.OrderedCounts
