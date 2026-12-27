module

public import Minlp.ExclusiveRegions

@[expose] public section

/-!
# The occupied-set search at interruption

An expansion replaces a node by all its eligible children. While only
some children have been installed the in-progress node still belongs to
the retained frontier. The partition proof works in any processing order.
-/

noncomputable section
namespace Minlp.ExclusiveRegions
open Finset

variable {K : Type*} [LinearOrder K]

structure RegionNode (K : Type*) where
  selected : Finset K
  eligible : Finset K
  need : ℕ
  deriving DecidableEq

namespace RegionNode

structure Valid (U : Finset K) (n : ℕ) (p : RegionNode K) : Prop where
  sel : p.selected ⊆ U
  rem : p.eligible ⊆ U
  sep : Disjoint p.selected p.eligible
  size : p.selected.card + p.need = n
  enough : p.need ≤ p.eligible.card

def Contains (p : RegionNode K) (W : Finset K) :=
  ∃ V ∈ p.eligible.powersetCard p.need, W = p.selected ∪ V

def child (p : RegionNode K) (a : K) : RegionNode K :=
  ⟨insert a p.selected, p.eligible.filter (a < ·), p.need-1⟩

def children (p : RegionNode K) : Finset (RegionNode K) :=
  (p.eligible.filter fun a => p.need-1 ≤ (p.eligible.filter (a < ·)).card).image p.child

variable {U : Finset K} {n : ℕ} {p q : RegionNode K} {W : Finset K}

theorem child_valid (h : p.Valid U n) (more : 0 < p.need) (hq : q ∈ p.children) :
    q.Valid U n := by
  obtain ⟨a, ha, rfl⟩ := mem_image.mp hq
  obtain ⟨ha, left⟩ := mem_filter.mp ha
  have ne := disjoint_right.mp h.sep ha
  refine ⟨insert_subset (h.rem ha) h.sel, (filter_subset _ _).trans h.rem, ?_, ?_, left⟩
  · refine disjoint_left.mpr fun b hb hb' => ?_
    obtain ⟨hr, lt⟩ := mem_filter.mp hb'
    rcases mem_insert.mp hb with rfl|hs
    · exact lt_irrefl _ lt
    · exact disjoint_left.mp h.sep hs hr
  · change (insert a p.selected).card + (p.need-1) = n
    rw [card_insert_of_notMem ne]
    have := h.size
    omega

theorem leaf_iff (h : p.need = 0) : p.Contains W ↔ W = p.selected := by
  simp [Contains, h]

/-- At a nonleaf every completion is retained by a child. -/
theorem descend (more : 0 < p.need) (hw : p.Contains W) :
    ∃ q ∈ p.children, q.Contains W := by
  obtain ⟨V, hv, rfl⟩ := hw
  obtain ⟨sub, count⟩ := mem_powersetCard.mp hv
  obtain ⟨a, ha, X, hx, eq⟩ := child_covers p.selected (m := p.need-1) sub (by omega)
  have size := (mem_powersetCard.mp hx).2.symm.le.trans (card_le_card (mem_powersetCard.mp hx).1)
  exact ⟨_, mem_image.mpr ⟨a, mem_filter.mpr ⟨ha, size⟩, rfl⟩, X, hx, eq⟩

/-- Every completion below a child was a completion of the parent. -/
theorem ascend (more : 0 < p.need) (hq : q ∈ p.children) (hw : q.Contains W) :
    p.Contains W := by
  obtain ⟨a, ha, rfl⟩ := mem_image.mp hq
  obtain ⟨V, hv, rfl⟩ := hw
  obtain ⟨sub, count⟩ := mem_powersetCard.mp hv
  have ne : a ∉ V := fun h => (lt_irrefl a) (mem_filter.mp (sub h)).2
  refine ⟨insert a V, mem_powersetCard.mpr ⟨insert_subset (mem_filter.mp ha).1
    (sub.trans (filter_subset _ _)), ?_⟩, ?_⟩
  · rw [card_insert_of_notMem ne]
    change V.card = p.need-1 at count
    omega
  · simp only [child, insert_union, union_insert]

/-- The inserted region is the least new member, including at ties in
pair costs. Two children cannot both own the same completion. -/
theorem child_unique (h : p.Valid U n) {z : RegionNode K} (hq : q ∈ p.children)
    (hz : z ∈ p.children) (hw : q.Contains W) (hw' : z.Contains W) : q = z := by
  have least {a : K} (ha : a ∈ p.eligible) (hh : (p.child a).Contains W) :
      a ∈ W \ p.selected ∧ ∀ b ∈ W \ p.selected, a ≤ b := by
    obtain ⟨V, hv, eq⟩ := hh
    have ne := disjoint_right.mp h.sep ha
    rw [eq]
    refine ⟨mem_sdiff.mpr ⟨mem_union_left _ (mem_insert_self ..), ne⟩, ?_⟩
    intro b hb
    obtain ⟨mem, notsel⟩ := mem_sdiff.mp hb
    rcases mem_union.mp mem with hs | hit
    · exact le_of_eq ((mem_insert.mp hs).resolve_right notsel).symm
    · exact le_of_lt (mem_filter.mp ((mem_powersetCard.mp hv).1 hit)).2
  obtain ⟨a, ha, rfl⟩ := mem_image.mp hq
  obtain ⟨b, hb, rfl⟩ := mem_image.mp hz
  obtain ⟨ma, la⟩ := least (mem_filter.mp ha).1 hw
  obtain ⟨mb, lb⟩ := least (mem_filter.mp hb).1 hw'
  exact congrArg p.child (le_antisymm (la b mb) (lb a ma))

end RegionNode

/-- The active set includes any entry in progress until all of its
children are installed. The counter counts evaluations, including
potential repetitions, independently of the set of evaluated leaves. -/
inductive Visits (U : Finset K) (n : ℕ) :
    Finset (Finset K) → Finset (RegionNode K) → ℕ → Prop
  | root : Visits U n ∅ {⟨∅, U, n⟩} 0
  | expand {done rest count p} (prev : Visits U n done (insert p rest) count)
      (removed : p ∉ rest) (more : 0 < p.need) :
      Visits U n done (rest ∪ p.children) count
  | leaf {done rest count p} (prev : Visits U n done (insert p rest) count)
      (removed : p ∉ rest) (full : p.need = 0) :
      Visits U n (insert p.selected done) rest (count+1)

structure SearchPartition (U : Finset K) (n : ℕ)
    (done : Finset (Finset K)) (active : Finset (RegionNode K)) (count : ℕ) : Prop where
  used : done ⊆ U.powersetCard n
  visits : done.card = count
  valid : ∀ p ∈ active, p.Valid U n
  cover : ∀ W ∈ U.powersetCard n, W ∈ done ∨ ∃ p ∈ active, p.Contains W
  fresh : ∀ W ∈ done, ∀ p ∈ active, ¬p.Contains W
  unique : ∀ W, ∀ p ∈ active, ∀ q ∈ active, p.Contains W → q.Contains W → p = q

variable {U : Finset K} {n count : ℕ} {done : Finset (Finset K)}
    {active : Finset (RegionNode K)}

/-- Completed expansions partition the unevaluated subsets. Each leaf
evaluation removes a new subset from this partition. -/
theorem search_partition (hn : n ≤ U.card) (run : Visits U n done active count) :
    SearchPartition U n done active count := by
  induction run with
  | root =>
    refine ⟨empty_subset _, rfl, ?_, ?_, by simp, ?_⟩
    · intro p hp
      obtain rfl := mem_singleton.mp hp
      exact ⟨empty_subset _, Subset.rfl, by simp, by simp, hn⟩
    · intro W hw
      exact .inr ⟨_, mem_singleton_self _, W, hw, (empty_union W).symm⟩
    · intro W p hp q hq _ _
      exact (mem_singleton.mp hp).trans (mem_singleton.mp hq).symm
  | @expand done rest count p _ removed more ih =>
    have own := mem_insert_self p rest
    have valid := ih.valid p own
    have apart {q z : RegionNode K} {W : Finset K}
        (hq : q ∈ rest) (hz : z ∈ p.children) (hw : q.Contains W) (hw' : z.Contains W) : False :=
      removed ((ih.unique W q (mem_insert_of_mem hq) p own hw
        (RegionNode.ascend more hz hw')) ▸ hq)
    refine ⟨ih.used, ih.visits, ?_, ?_, ?_, ?_⟩
    · intro q hq
      exact (mem_union.mp hq).elim (fun h => ih.valid q (mem_insert_of_mem h))
        (RegionNode.child_valid valid more)
    · intro W hw
      rcases ih.cover W hw with hd | ⟨q, hq, hit⟩
      · exact .inl hd
      right
      rcases mem_insert.mp hq with rfl | h
      · obtain ⟨z, hz, hz'⟩ := RegionNode.descend more hit
        exact ⟨z, mem_union_right _ hz, hz'⟩
      · exact ⟨q, mem_union_left _ h, hit⟩
    · intro W hw q hq hit
      rcases mem_union.mp hq with old | child
      · exact ih.fresh W hw q (mem_insert_of_mem old) hit
      · exact ih.fresh W hw p own (RegionNode.ascend more child hit)
    · intro W q hq z hz h h'
      rcases mem_union.mp hq with old | child <;> rcases mem_union.mp hz with left | right
      · exact ih.unique W q (mem_insert_of_mem old) z (mem_insert_of_mem left) h h'
      · exact (apart old right h h').elim
      · exact (apart left child h' h).elim
      · exact RegionNode.child_unique valid child right h h'
  | @leaf done rest count p _ removed full ih =>
    have own := mem_insert_self p rest
    have valid := ih.valid p own
    have self : p.Contains p.selected := (RegionNode.leaf_iff full).mpr rfl
    have new : p.selected ∉ done := fun h => ih.fresh _ h p own self
    refine ⟨insert_subset (mem_powersetCard.mpr ⟨valid.sel, ?_⟩) ih.used,
      by rw [card_insert_of_notMem new, ih.visits], fun q hq => ih.valid q (mem_insert_of_mem hq),
      ?_, ?_, fun W q hq z hz => ih.unique W q (mem_insert_of_mem hq) z (mem_insert_of_mem hz)⟩
    · simpa [full] using valid.size
    · intro W hw
      rcases ih.cover W hw with hd | ⟨q, hq, hit⟩
      · exact .inl (mem_insert_of_mem hd)
      rcases mem_insert.mp hq with rfl | old
      · exact .inl (mem_insert.mpr (.inl ((RegionNode.leaf_iff full).mp hit)))
      · exact .inr ⟨q, old, hit⟩
    · intro W hw q hq hit
      rcases mem_insert.mp hw with rfl | old
      · exact removed ((ih.unique _ q (mem_insert_of_mem hq) p own hit self) ▸ hq)
      · exact ih.fresh _ old q (mem_insert_of_mem hq) hit

/-- An exhausted frontier has evaluated every n-subset exactly once. -/
theorem leaf_count (hn : n ≤ U.card) (run : Visits U n done active count) :
    count ≤ U.card.choose n ∧ (active = ∅ → count = U.card.choose n) := by
  have part := search_partition hn run
  rw [← part.visits, ← card_powersetCard]
  refine ⟨card_le_card part.used, fun e => congrArg card (Subset.antisymm part.used ?_)⟩
  intro W hw
  simpa [e] using part.cover W hw

/-- With no early stop, the partition admits a complete traversal. An
expansion replaces a positive power by at most |U| smaller powers. -/
private def remaining (U : Finset K) (active : Finset (RegionNode K)) :=
  ∑ p ∈ active, (U.card+1)^p.need

private theorem remove_decreases {p : RegionNode K} (hp : p ∈ active) :
    remaining U (active.erase p) < remaining U active := by
  unfold remaining
  conv_rhs => rw [← sum_erase_add _ _ hp]
  exact Nat.lt_add_of_pos_right (by positivity)

private theorem expand_decreases {p : RegionNode K} (hp : p ∈ active)
    (valid : p.Valid U n) (more : 0 < p.need) :
    remaining U (active.erase p ∪ p.children) < remaining U active := by
  have few : p.children.card ≤ U.card :=
    card_image_le.trans ((card_filter_le _ _).trans (card_le_card valid.rem))
  have light : remaining U p.children < (U.card+1)^p.need := by
    unfold remaining
    rw [sum_congr rfl (g := fun _ => (U.card+1)^(p.need-1)) (fun q hq => by
      obtain ⟨a, _, rfl⟩ := mem_image.mp hq
      rfl), sum_const, smul_eq_mul]
    have eq : (U.card+1)^p.need = (U.card+1)*(U.card+1)^(p.need-1) := by
      rw [← pow_succ', Nat.sub_add_cancel more]
    rw [eq]
    exact Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_of_le few) (by positivity)
  have le : remaining U (active.erase p ∪ p.children) ≤
      remaining U (active.erase p) + remaining U p.children := by
    unfold remaining
    rw [← sum_union_inter]
    exact Nat.le_add_right _ _
  apply le.trans_lt
  unfold remaining at *
  conv_rhs => rw [← sum_erase_add _ _ hp]
  exact Nat.add_lt_add_left light _

theorem exhaustive (hn : n ≤ U.card) {done : Finset (Finset K)}
    {active : Finset (RegionNode K)} {count : ℕ} (run : Visits U n done active count) :
    ∃ evaluated, Visits U n evaluated ∅ (U.card.choose n) := by
  rcases active.eq_empty_or_nonempty with h | ⟨p,hp⟩
  · rw [← (leaf_count hn run).2 h, ← h]
    exact ⟨done, run⟩
  have prev : Visits U n done (insert p (active.erase p)) count := by rwa [insert_erase hp]
  rcases Nat.eq_zero_or_pos p.need with full | more
  · exact exhaustive hn (Visits.leaf prev (notMem_erase _ _) full)
  · exact exhaustive hn (Visits.expand prev (notMem_erase _ _) more)
termination_by remaining U active
decreasing_by
  · exact remove_decreases hp
  · exact expand_decreases hp ((search_partition hn run).valid p hp) more

/-- Real records omit the empty minimum (infinity). Extra keys from a
partial expansion may overlap the parent retained in the active set. -/
def records (done : Finset (Finset K)) (active : Finset (RegionNode K))
    (δ : K → K → ℝ) (L : Finset K → ℝ) : Finset ℝ :=
  done.image L ∪ active.image fun p => key p.selected p.eligible p.need δ

/-- At every interruption the minimum retained record is a lower bound.
It is exact at exhaustion or when a completed record beats all open keys.
No coverage assumption on the interrupted state is needed. -/
theorem interrupted (hn : n ≤ U.card) (run : Visits U n done active count)
    (extra : Finset (RegionNode K)) (δ : K → K → ℝ)
    (sym : ∀ i j, δ i j = δ j i) (diag : ∀ i, δ i i = 0) (L : Finset K → ℝ)
    (improves : ∀ W ∈ U.powersetCard n, pairs W δ ≤ L W) :
    let pool := active ∪ extra
    let vals := records done pool δ L
    let optimum := (U.powersetCard n).inf' (powersetCard_nonempty.mpr hn) L
    ∃ h : vals.Nonempty, vals.min' h ≤ optimum ∧
      ((pool = ∅ ∨ ∃ W ∈ done, ∀ p ∈ pool, L W ≤ key p.selected p.eligible p.need δ) →
        vals.min' h = optimum) := by
  intro pool vals optimum
  have part := search_partition hn run
  have target := powersetCard_nonempty.mpr hn
  have hasLeaf (W : Finset K) (hw : W ∈ done) : L W ∈ vals :=
    mem_union_left _ (mem_image_of_mem _ hw)
  have hasNode (p : RegionNode K) (hp : p ∈ active) :
      key p.selected p.eligible p.need δ ∈ vals :=
    mem_union_right _ (mem_image_of_mem _ (mem_union_left extra hp))
  have nonempty : vals.Nonempty := by
    obtain ⟨W, hw⟩ := target
    rcases part.cover W hw with hit | ⟨p, hp, _⟩
    · exact ⟨L W, hasLeaf W hit⟩
    · exact ⟨_, hasNode p hp⟩
  obtain ⟨low, exactAt⟩ := frontier_bound (U.powersetCard n) done active RegionNode.selected
    RegionNode.eligible RegionNode.need part.cover (fun p hp => (part.valid p hp).sep)
    δ sym diag L improves (vals.min' nonempty)
    (fun W hw => min'_le _ _ (hasLeaf W hw)) (fun p hp => min'_le _ _ (hasNode p hp)) target
  refine ⟨nonempty, low, fun stop => exactAt ?_⟩
  rcases mem_union.mp (min'_mem vals nonempty) with leaf | openKey
  · obtain ⟨W, hw, eq⟩ := mem_image.mp leaf
    exact ⟨W, part.used hw, eq.symm⟩
  · obtain ⟨p, hp, eq⟩ := mem_image.mp openKey
    rcases stop with h | ⟨W, hw, bound⟩
    · exact (notMem_empty p (h ▸ hp)).elim
    · exact ⟨W, part.used hw, le_antisymm (min'_le _ _ (hasLeaf W hw))
        ((bound p hp).trans_eq eq)⟩

end Minlp.ExclusiveRegions
