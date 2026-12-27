module

public import Minlp.NeighborhoodTours
public import Mathlib.GroupTheory.Perm.Centralizer
public import Mathlib.Logic.Relation
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# From degree-two edge sets to certified tour bounds

Each selected subgraph has a unique successor permutation once the smaller
neighbor follows the least vertex of each component. Following a directed
edge without backtracking cannot visit its reverse. This separates the two
orientations even for disconnected covers.

Candidate lists depend only on the selected incidences and the remaining
degrees. The running cutoff yields the minimum over a complete traversal.
The geometric formulas below also give the corrections for enlarged regions
and for the displacement of accepted binaries.
-/

noncomputable section
namespace Minlp.NeighborhoodTours

open Finset Equiv

variable {V : Type*}

/-- Neighbor sets of the undirected edges selected by the binary variables. -/
structure Cover (V : Type*) where
  nbr : V → Finset V
  loopless : ∀ i, i ∉ nbr i
  symm : ∀ {i j}, j ∈ nbr i → i ∈ nbr j
  degree : ∀ i, (nbr i).card = 2

namespace Cover
variable (G : Cover V)

private abbrev Arc := {d : V × V // d.2 ∈ G.nbr d.1}

private def rev (d : G.Arc) : G.Arc := ⟨(d.val.2, d.val.1), G.symm d.property⟩

private theorem other (d : G.Arc) : ∃ k ∈ G.nbr d.val.2, k ≠ d.val.1 := by
  classical
  have h : ((G.nbr d.val.2).erase d.val.1).Nonempty :=
    card_pos.mp (by rw [card_erase_of_mem (G.symm d.property), G.degree]; decide)
  obtain ⟨k, hk⟩ := h
  exact ⟨k, (mem_erase.mp hk).2, (mem_erase.mp hk).1⟩

private def advance (d : G.Arc) : G.Arc :=
  ⟨(d.val.2, (G.other d).choose), (G.other d).choose_spec.1⟩

private theorem different (d : G.Arc) : (G.advance d).val.2 ≠ d.val.1 :=
  (G.other d).choose_spec.2

private theorem pair [DecidableEq V] {i j k : V} (hj : j ∈ G.nbr i)
    (hk : k ∈ G.nbr i) (hne : j ≠ k) : G.nbr i = {j,k} :=
  (eq_of_subset_of_card_le (insert_subset_iff.mpr ⟨hj, singleton_subset_iff.mpr hk⟩)
    (by rw [G.degree, card_pair hne])).symm

private theorem reverse_advance (d : G.Arc) :
    G.advance (G.rev (G.advance d)) = G.rev d := by
  classical
  apply Subtype.ext
  refine Prod.ext rfl ?_
  have h : (G.advance (G.rev (G.advance d))).val.2 ∈ G.nbr d.val.2 :=
    (G.advance (G.rev (G.advance d))).property
  rw [G.pair (G.symm d.property) (G.advance d).property (G.different d).symm] at h
  exact (mem_insert.mp h).resolve_right fun e =>
    G.different (G.rev (G.advance d)) (mem_singleton.mp e)

private def step : Perm G.Arc where
  toFun := G.advance
  invFun d := G.rev (G.advance (G.rev d))
  left_inv d := congrArg G.rev (G.reverse_advance d)
  right_inv d := G.reverse_advance (G.rev d)

private theorem no_reverse_pow (n : ℕ) (d : G.Arc) : (G.step ^ n) d ≠ G.rev d := by
  induction n using Nat.twoStepInduction generalizing d with
  | zero =>
    intro e
    have h : d.val.2 = d.val.1 := congrArg (fun a : G.Arc => a.val.2) e
    exact G.loopless d.val.1 (h ▸ d.property)
  | one =>
    rw [pow_one]
    exact fun e => G.different d (congrArg (fun a : G.Arc => a.val.2) e)
  | more n ih _ =>
    rw [pow_succ', pow_succ, Perm.mul_apply, Perm.mul_apply]
    intro e
    exact ih (G.step d) (G.step.injective (e.trans (G.reverse_advance d).symm))

/-- Connectivity in the selected undirected graph. -/
def reaches := Relation.ReflTransGen (fun i j => j ∈ G.nbr i)

private theorem back {i j : V} (h : G.reaches i j) : G.reaches j i := by
  induction h with
  | refl => exact .refl
  | tail _ hij ih => exact .head (G.symm hij) ih

private theorem follow (d : G.Arc) {j : V} (h : G.reaches d.val.1 j) :
    ∃ e : G.Arc, G.step.SameCycle d e ∧ e.val.1 = j := by
  classical
  induction h with
  | refl => exact ⟨d, .rfl, rfl⟩
  | tail _ hj ih =>
    obtain ⟨e, he, rfl⟩ := ih
    have prev : (G.step.symm e).val.1 ∈ G.nbr e.val.1 := (G.advance (G.rev e)).property
    have ne : (G.step.symm e).val.1 ≠ e.val.2 := G.different (G.rev e)
    rw [G.pair prev e.property ne] at hj
    rcases mem_insert.mp hj with eq|eq
    · exact ⟨G.step.symm e, he.symm_apply_right, eq.symm⟩
    · exact ⟨G.step e, he.apply_right, (mem_singleton.mp eq).symm⟩

variable [Fintype V]

private theorem same_source {d e : G.Arc} (h : G.step.SameCycle d e)
    (he : d.val.1 = e.val.1) : d.val.2 = e.val.2 := by
  classical
  have hm : e.val.2 ∈ G.nbr d.val.1 := he.symm ▸ e.property
  have ha : (G.advance (G.rev d)).val.2 ∈ G.nbr d.val.1 := (G.advance (G.rev d)).property
  rw [G.pair d.property ha (G.different (G.rev d)).symm] at hm
  rcases mem_insert.mp hm with h'|h'
  · exact h'.symm
  have eq : e = G.step (G.rev d) := Subtype.ext (Prod.ext he.symm (mem_singleton.mp h'))
  rw [eq, Perm.sameCycle_apply_right] at h
  obtain ⟨n, hn⟩ := h.exists_nat_pow_eq
  exact (G.no_reverse_pow n d hn).elim

variable [LinearOrder V]

private theorem least_reachable (i : V) :
    ∃ r, G.reaches i r ∧ ∀ j, G.reaches i j → r ≤ j := by
  classical
  let S := univ.filter (G.reaches i)
  have hS : S.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, .refl⟩⟩
  exact ⟨S.min' hS, (mem_filter.mp (S.min'_mem hS)).2,
    fun j hj => S.min'_le j (mem_filter.mpr ⟨mem_univ _, hj⟩)⟩

private def root (i : V) := (G.least_reachable i).choose

private theorem root_eq {i j : V} (h : G.reaches i j) : G.root i = G.root j := by
  obtain ⟨hi, li⟩ := (G.least_reachable i).choose_spec
  obtain ⟨hj, lj⟩ := (G.least_reachable j).choose_spec
  exact le_antisymm (li _ (h.trans hj)) (lj _ ((G.back h).trans hi))

omit [Fintype V] [LinearOrder V] in
private theorem has_nbr (i : V) : (G.nbr i).Nonempty := card_pos.mp (by rw [G.degree]; decide)

private def start (i : V) : G.Arc :=
  ⟨(i, (G.nbr i).min' (G.has_nbr i)), min'_mem _ (G.has_nbr i)⟩

/-- The successor and predecessor are the two neighbors. Each component starts
at its least vertex and takes the smaller neighbor as its second vertex. -/
def Canonical (H : Perm V) : Prop :=
  (∀ i, G.nbr i = {H i, H.symm i}) ∧
  ∀ i, (∀ j, G.reaches i j → i ≤ j) → H i < H.symm i

private theorem orientation : ∃ H, G.Canonical H := by
  choose out cycle src using fun i => G.follow (j := i) (G.start (G.root i))
    (G.back (G.least_reachable i).choose_spec.1)
  let f i := (out i).val.2
  let g i := (G.step.symm (out i)).val.1
  have hf (i) : f i ∈ G.nbr i := by
    have h := (out i).property
    rwa [src] at h
  have hg (i) : g i ∈ G.nbr i := by
    have h : g i ∈ G.nbr (out i).val.1 := (G.advance (G.rev (out i))).property
    rwa [src] at h
  have ne (i) : g i ≠ f i := G.different (G.rev (out i))
  have agree (i j : V) (adj : j ∈ G.nbr i) :
      G.step.SameCycle (out i) (out j) := by
    have he := cycle i
    rw [G.root_eq (.single adj)] at he
    exact he.symm.trans (cycle j)
  have next (i) : out (f i) = G.step (out i) := by
    have e : (out (f i)).val.1 = (G.step (out i)).val.1 := src _
    exact Subtype.ext (Prod.ext e (G.same_source (agree i _ (hf i)).symm.apply_right e))
  have gf (i) : g (f i) = i := by
    unfold g
    rw [next, Equiv.symm_apply_apply, src]
  have fg (i) : f (g i) = i := by
    have h := G.same_source (agree i _ (hg i)).symm.symm_apply_right (src (g i))
    exact h.trans (src i)
  let H : Perm V := ⟨f, g, gf, fg⟩
  refine ⟨H, fun i => G.pair (hf i) (hg i) (ne i).symm, ?_⟩
  intro i hmin
  have hr : G.root i = i := le_antisymm ((G.least_reachable i).choose_spec.2 _ .refl)
    (hmin _ (G.least_reachable i).choose_spec.1)
  have ho := cycle i
  rw [hr] at ho
  have he : f i = (G.nbr i).min' (G.has_nbr i) := G.same_source ho.symm (src i)
  exact lt_of_le_of_ne (he.trans_le (min'_le _ _ (hg i))) (ne i).symm

omit [Fintype V] in
private theorem distinct {H : Perm V} (h : G.Canonical H) (i : V) : H i ≠ H.symm i := by
  intro e
  have hd := G.degree i
  simp [h.1 i, e] at hd

/-- Each undirected degree-two edge set has exactly one canonical successor
permutation, including when there is more than one cycle. -/
theorem canonical_unique : ∃! H : Perm V, G.Canonical H := by
  obtain ⟨H, hH⟩ := G.orientation
  refine ⟨H, hH, fun K hK => ?_⟩
  have agree (i : V) : (K i = H i ∧ K.symm i = H.symm i) ∨
      (K i = H.symm i ∧ K.symm i = H i) := by
    have h₁ : K i = H i ∨ K i = H.symm i := by
      rw [← mem_singleton (a := H.symm i), ← mem_insert, ← hH.1, hK.1]
      exact mem_insert_self _ _
    have h₂ : K.symm i = H i ∨ K.symm i = H.symm i := by
      rw [← mem_singleton (a := H.symm i), ← mem_insert, ← hH.1, hK.1]
      exact mem_insert_of_mem (mem_singleton_self _)
    have hn := G.distinct hK i
    grind
  ext i
  obtain ⟨r, hr, hm⟩ := G.least_reachable i
  have hmin (j) (hj : G.reaches r j) : r ≤ j := hm _ (hr.trans hj)
  have start_eq : K r = H r ∧ K.symm r = H.symm r := by
    refine (agree r).resolve_right ?_
    rintro ⟨h₁, h₂⟩
    have h := hK.2 r hmin
    rw [h₁, h₂] at h
    exact (hH.2 r hmin).not_ge h.le
  suffices ∀ j, G.reaches r j → K j = H j ∧ K.symm j = H.symm j from (this i (G.back hr)).1
  intro j hj
  induction hj with
  | refl => exact start_eq
  | @tail k t _ ht ih =>
    refine (agree t).resolve_right ?_
    rintro ⟨hf, hg⟩
    rw [hK.1] at ht
    rcases mem_insert.mp ht with e|e
    · subst t
      have e : K.symm (K k) = H.symm (K k) := by rw [Equiv.symm_apply_apply, ih.1, Equiv.symm_apply_apply]
      exact G.distinct hK _ (hf.trans e.symm)
    · have eq := mem_singleton.mp e
      subst t
      have e : K (K.symm k) = H (K.symm k) := by rw [Equiv.apply_symm_apply, ih.2, Equiv.apply_symm_apply]
      exact G.distinct hK _ (e.trans hg.symm)

end Cover

section Candidates
variable [Fintype V] [LinearOrder V]

/-- The known neighbors must remain in the pair. Any new neighbor needs a free
incident edge, so it cannot be an interior vertex of a path or a closed cycle. -/
def candidates (graph taken : V → Finset V) (i : V) : Finset (V × V) :=
  univ.filter fun jk =>
    jk.1 ≠ jk.2 ∧ jk.1 ∈ graph i ∧ jk.2 ∈ graph i ∧ taken i ⊆ {jk.1,jk.2} ∧
      (jk.1 ∈ taken i ∨ (taken jk.1).card < 2) ∧ (jk.2 ∈ taken i ∨ (taken jk.2).card < 2)

/-- The local test includes the actual neighbors of every completion of an
undirected partial edge set. No connectivity assumption is necessary. -/
theorem Cover.Canonical.completes {G : Cover V} {H : Perm V} (h : G.Canonical H)
    {graph taken : V → Finset V} (symm : ∀ {i j}, j ∈ taken i → i ∈ taken j)
    (sub : ∀ i, taken i ⊆ G.nbr i) (allowed : ∀ i, G.nbr i ⊆ graph i) :
    completes (candidates graph taken) H := by
  intro i
  have free (j) (hj : j ∈ G.nbr i) : j ∈ taken i ∨ (taken j).card < 2 := by
    by_cases ht : (taken j).card < 2
    · exact Or.inr ht
    have he := eq_of_subset_of_card_le (sub j) ((G.degree j).trans_le (le_of_not_gt ht))
    exact Or.inl (symm (i := j) (j := i) (he.symm ▸ G.symm hj))
  have hp : H.symm i ∈ G.nbr i := by rw [h.1]; simp
  have hn : H i ∈ G.nbr i := by rw [h.1]; simp
  refine mem_filter.mpr ⟨mem_univ _, (G.distinct h i).symm, allowed _ hp, allowed _ hn,
    ?_, free _ hp, free _ hn⟩
  simpa [h.1 i, pair_comm] using sub i

/-- Half the local sum is valid for every completion, for arbitrary stored
pair costs. The candidate sets may include incompatible pairs. -/
theorem partial_cover {G : Cover V} {H : Perm V} (h : G.Canonical H)
    {graph taken : V → Finset V} (symm : ∀ {i j}, j ∈ taken i → i ∈ taken j)
    (sub : ∀ i, taken i ⊆ G.nbr i) (allowed : ∀ i, G.nbr i ⊆ graph i)
    (T : V → V × V → ℝ) :
    partialBound (candidates graph taken) T ≤ starTotal H T :=
  partial_le_total (h.completes symm sub allowed) T

end Candidates

/-- A binary traversal of a finite family of covers. A node stores local
candidate lists, and the two subtrees can be searched in either order. -/
inductive Tree (V : Type*) where
  | empty
  | leaf (H : Perm V)
  | node (C : V → Finset (V × V)) (left right : Tree V)

namespace Tree
variable [Fintype V] [DecidableEq V]

def leaves : Tree V → Finset (Perm V)
  | .empty => ∅
  | .leaf H => {H}
  | .node _ l r => l.leaves ∪ r.leaves

def valid : Tree V → Prop
  | .empty | .leaf _ => True
  | .node C l r =>
    (∀ H ∈ l.leaves ∪ r.leaves, completes C H) ∧ l.valid ∧ r.valid

variable (T : V → V × V → ℝ) (L : Perm V → ℝ)

/-- The cutoff is infinite before the first leaf. At a branch the best bound
after the first child becomes the pruning threshold of the second. -/
def run : Tree V → WithTop ℝ → WithTop ℝ
  | .empty, k => k
  | .leaf H, k => min k ↑(L H)
  | .node C l r, k =>
    if k ≤ ↑(partialBound C T) then k else run r (run l k)

theorem run_ge_iff (t : Tree V) (ht : t.valid)
    (floor : ∀ H ∈ t.leaves, starTotal H T ≤ L H) (k x : WithTop ℝ) :
    x ≤ run T L t k ↔ x ≤ k ∧ ∀ H ∈ t.leaves, x ≤ ↑(L H) := by
  induction t generalizing k with
  | empty => simp [run, leaves]
  | leaf H => simp [run, leaves]
  | node C l r il ir =>
    obtain ⟨ok, hl, hr⟩ := ht
    rw [run, leaves] at *
    split
    · rename_i hcut
      refine ⟨fun hx => ⟨hx, fun H hH => hx.trans (hcut.trans ?_)⟩, And.left⟩
      exact WithTop.coe_le_coe.mpr ((partial_le_total (ok _ hH) T).trans (floor _ hH))
    · rw [ir hr (fun H hH => floor H (mem_union_right _ hH)),
        il hl (fun H hH => floor H (mem_union_left _ hH)), forall_mem_union]
      exact and_assoc

/-- A complete traversal with a feasible leaf returns the least leaf bound. -/
theorem run_min (t : Tree V) (ht : t.valid) (hne : t.leaves.Nonempty)
    (floor : ∀ H ∈ t.leaves, starTotal H T ≤ L H) :
    IsLeast ((fun H => (L H : WithTop ℝ)) '' (t.leaves : Set (Perm V))) (run T L t ⊤) := by
  have h := ((run_ge_iff T L t ht floor ⊤ _).mp le_rfl).2
  obtain ⟨H, hH, hm⟩ := exists_min_image _ L hne
  refine ⟨⟨H, hH, le_antisymm ?_ (h _ hH)⟩, ?_⟩
  · exact (run_ge_iff T L t ht floor ⊤ _).mpr
      ⟨le_top, fun K hK => WithTop.coe_le_coe.mpr (hm K hK)⟩
  · rintro _ ⟨K, hK, rfl⟩
    exact h _ hK

end Tree

section Attainment
open Metric
variable {X : Type*} [PseudoMetricSpace X] {K : V → Set X}

theorem edge_attained {A B : Set X} (ca : IsCompact A) (cb : IsCompact B)
    (ha : A.Nonempty) (hb : B.Nonempty) :
    ∃ x ∈ A, ∃ y ∈ B, dist x y = edge A B := by
  have := ha.to_subtype
  obtain ⟨x, hx, hmin⟩ := ca.exists_isMinOn ha (continuous_infDist_pt B).continuousOn
  obtain ⟨y, hy, he⟩ := cb.exists_infDist_eq_dist hb x
  exact ⟨x, hx, y, hy, le_antisymm (he.ge.trans (le_ciInf fun z : A => hmin z.property))
    (edge_le_dist hx hy)⟩

theorem star_attained (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty)
    (i j k : V) :
    ∃ x ∈ K i, ∃ y ∈ K j, ∃ z ∈ K k, dist x y + dist y z = star K j (i,k) := by
  have := (hne j).to_subtype
  obtain ⟨y, hy, hmin⟩ := (hc j).exists_isMinOn (hne j)
    ((continuous_infDist_pt (K i)).add (continuous_infDist_pt (K k))).continuousOn
  obtain ⟨x, hx, ex⟩ := (hc i).exists_infDist_eq_dist (hne i) y
  obtain ⟨z, hz, ez⟩ := (hc k).exists_infDist_eq_dist (hne k) y
  refine ⟨x, hx, y, hy, z, hz, le_antisymm ?_ (star_le_dist hx hy hz)⟩
  rw [dist_comm x y, ← ex, ← ez]
  exact le_ciInf fun b : K j => hmin b.property

theorem location_attained [Fintype V] (H : Perm V)
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty) :
    ∃ p : V → X, (∀ i, p i ∈ K i) ∧
      (∑ i, dist (p i) (p (H i))) = locationValue H K := by
  have : Nonempty ((i : V) → K i) := ⟨fun i => (hne i).to_subtype.some⟩
  have hn : (Set.univ.pi K).Nonempty :=
    ⟨fun i => (hne i).choose, Set.mem_univ_pi.mpr (fun i => (hne i).choose_spec)⟩
  have cont : Continuous (fun p : V → X => ∑ i, dist (p i) (p (H i))) :=
    continuous_finsetSum _ (fun i _ => (continuous_apply i).dist (continuous_apply (H i)))
  obtain ⟨p, hp, hm⟩ := (isCompact_univ_pi hc).exists_isMinOn hn cont.continuousOn
  refine ⟨p, Set.mem_univ_pi.mp hp, le_antisymm ?_ (location_le_cost H (Set.mem_univ_pi.mp hp))⟩
  exact le_ciInf fun q : (i : V) → K i => hm (a := fun i => (q i).val)
    (Set.mem_univ_pi.mpr fun i => (q i).property)

end Attainment

section Leaf
open scoped RealInnerProductSpace
variable {X : Type*} [NormedAddCommGroup X] [InnerProductSpace ℝ X] [Fintype V]

omit [Fintype V] in
/-- Either of two enclosing sets gives an upper support bound. Their minimum
remains an upper bound even when it is not itself a support function. -/
theorem intersection_support {A B : Set X} (ha : IsCompact A) (hb : IsCompact B)
    (hne : (A ∩ B).Nonempty) (v : X) :
    support (A ∩ B) v ≤ min (support A v) (support B v) := by
  have cont : Continuous (fun p : X => ⟪v,p⟫) := continuous_const.inner continuous_id
  refine csSup_le (hne.image _) ?_
  rintro _ ⟨p, hp, rfl⟩
  exact le_min (le_csSup (ha.bddAbove_image cont.continuousOn) ⟨_, hp.1, rfl⟩)
    (le_csSup (hb.bddAbove_image cont.continuousOn) ⟨_, hp.2, rfl⟩)

/-- The maximum used at each leaf dominates the stored star estimate.
Certified lower endpoints for the two dual evaluations suffice. -/
theorem leaf_bound {N K : V → Set X} (hc : ∀ j, IsCompact (K j))
    (hne : ∀ j, (N j).Nonempty) (hsub : ∀ j, N j ⊆ K j)
    {T : V → V × V → ℝ} (cert : ∀ j ik, T j ik ≤ star K j ik)
    (H : Perm V) {l r u : V → X} (hl : ∀ j, ‖l j‖ ≤ 1) (hr : ∀ j, ‖r j‖ ≤ 1)
    (hu : ∀ j, ‖u j‖ ≤ 1) {d₁ d₂ : ℝ}
    (h₁ : d₁ ≤ dual H K (averaged H l r)) (h₂ : d₂ ≤ dual H K u) :
    starTotal H T ≤ max (starTotal H T) (max d₁ d₂) ∧
      max (starTotal H T) (max d₁ d₂) ≤ locationValue H N :=
  ⟨le_max_left _ _, max_le (certified_total_le_location hne hsub H cert)
    (max_le (h₁.trans (dual_le_location H hc hne hsub (averaged_feasible H hl hr)))
      (h₂.trans (dual_le_location H hc hne hsub hu)))⟩

omit [InnerProductSpace ℝ X] in
/-- Moving vertex i by at most Δ i changes each of its two incident costs
by at most that amount. -/
theorem displacement_bound (H : Perm V) {p q : V → X} {Δ : V → ℝ}
    (h : ∀ i, dist (q i) (p i) ≤ Δ i) :
    (∑ i, dist (q i) (q (H i))) ≤ (∑ i, dist (p i) (p (H i))) + 2 * ∑ i, Δ i := by
  calc
    _ ≤ ∑ i, (dist (p i) (p (H i)) + Δ i + Δ (H i)) := by
      refine sum_le_sum fun i _ => ?_
      linarith only [dist_triangle (q i) (p i) (q (H i)),
        dist_triangle (p i) (p (H i)) (q (H i)), h i, h (H i), dist_comm (p (H i)) (q (H i))]
    _ = _ := by rw [sum_add_distrib, sum_add_distrib, Equiv.sum_comp H Δ]; ring

end Leaf

section Ellipsoid
open scoped RealInnerProductSpace
variable {I : Type*} [Fintype I] {a : I → ℝ} {R : ℝ}

def ellipsoid (c : EuclideanSpace ℝ I) (a : I → ℝ) (R : ℝ) :=
  {p : EuclideanSpace ℝ I | ∑ i, a i * (p i - c i)^2 ≤ R}

/-- The stored diagonal row and its completed square describe the same set. -/
theorem complete_square (ha : ∀ i, 0 < a i) (b : I → ℝ) (h : ℝ)
    (p : EuclideanSpace ℝ I) :
    (∑ i, (a i * p i^2 + b i * p i)) ≤ h ↔
      p ∈ ellipsoid (WithLp.toLp 2 (fun i => -b i/(2*a i))) a
        (h + ∑ i, b i^2/(4*a i)) := by
  have e (i) : a i * (p i - -b i/(2*a i))^2 =
      a i * p i^2 + b i * p i + b i^2/(4*a i) := by
    have := ha i
    field_simp
    ring
  change _ ↔ (∑ i, a i * (p i - -b i/(2*a i))^2) ≤ _
  simp only [e, sum_add_distrib, add_le_add_iff_right]

private theorem inner_delta (v p c : EuclideanSpace ℝ I) :
    ⟪v,p⟫ - ⟪v,c⟫ = ∑ i, v i * (p i - c i) := by
  simp [PiLp.inner_apply, mul_sub, sum_sub_distrib, mul_comm]

/-- Exact support of the full outer ellipsoid in every direction, including zero. -/
theorem ellipsoid_support (c v : EuclideanSpace ℝ I) (ha : ∀ i, 0 < a i) (hR : 0 < R) :
    support (ellipsoid c a R) v = ⟪v,c⟫ + Real.sqrt (∑ i, R / a i * v i^2) := by
  let W := ∑ i, v i^2 / a i
  have hW : 0 ≤ W := sum_nonneg fun i _ => div_nonneg (sq_nonneg _) (ha i).le
  have e : (∑ i, R / a i * v i^2) = W * R := by
    unfold W
    rw [sum_mul]
    exact sum_congr rfl fun _ _ => by ring
  rw [e]
  let s := Real.sqrt (W * R)
  have hs : s^2 = W * R := Real.sq_sqrt (mul_nonneg hW hR.le)
  have upper (p : EuclideanSpace ℝ I) (hp : p ∈ ellipsoid c a R) :
      ⟪v,p⟫ ≤ ⟪v,c⟫ + s := by
    rw [add_comm, ← sub_le_iff_le_add, inner_delta]
    apply Real.le_sqrt_of_sq_le
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hp hW)
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul univ
      (fun i _ => div_nonneg (sq_nonneg _) (ha i).le)
      (fun i _ => mul_nonneg (ha i).le (sq_nonneg _)) (fun i _ => ?_)
    apply le_of_eq
    have := ha i
    field_simp
  have attain : ∃ p ∈ ellipsoid c a R, ⟪v,p⟫ = ⟪v,c⟫ + s := by
    by_cases hz : s = 0
    · exact ⟨c, by simpa [ellipsoid] using hR.le, by rw [hz, add_zero]⟩
    let p : EuclideanSpace ℝ I := WithLp.toLp 2 (fun i => c i + (R/s) * (v i/a i))
    have hp (i) : p i - c i = R/s * (v i/a i) := add_sub_cancel_left _ _
    refine ⟨p, ?_, ?_⟩
    · change (∑ i, a i * (p i - c i)^2) ≤ R
      have aux (i) : a i * (p i - c i)^2 = (v i^2 / a i) * (R/s)^2 := by
        have := ha i
        rw [hp]
        field_simp
      simp_rw [aux, ← sum_mul]
      change W * (R/s)^2 ≤ R
      rw [div_pow, ← mul_div_assoc, div_le_iff₀ (sq_pos_of_ne_zero hz), hs]
      exact le_of_eq (by ring)
    · rw [add_comm, ← sub_eq_iff_eq_add, inner_delta]
      have aux (i) : v i * (p i - c i) = (v i^2 / a i) * (R/s) := by rw [hp]; ring
      simp_rw [aux, ← sum_mul]
      change W * (R/s) = s
      rwa [← mul_div_assoc, div_eq_iff hz, ← sq, eq_comm]
  obtain ⟨p, hp, he⟩ := attain
  exact (IsGreatest.csSup_eq (s := (fun x => ⟪v,x⟫) '' ellipsoid c a R)
    ⟨⟨p, hp, he⟩, by rintro _ ⟨z, hz, rfl⟩; exact upper z hz⟩)

/-- Radial contraction from an enlarged ellipsoid. The original semiaxes
are at most r. The resulting point need not be in any smaller box. -/
theorem ellipsoid_dilation {c p : EuclideanSpace ℝ I} (ha : ∀ i, 0 < a i)
    (hR : 0 < R) {η r : ℝ} (he : 0 ≤ η) (hr : 0 ≤ r)
    (axis : ∀ i, Real.sqrt (R/a i) ≤ r) (hp : p ∈ ellipsoid c a (R+η)) :
    ∃ q ∈ ellipsoid c a R, dist q p ≤ r * (Real.sqrt (1+η/R) - 1) := by
  let s := Real.sqrt (1 + η/R)
  have he' : 0 ≤ η/R := div_nonneg he hR.le
  have hs : 1 ≤ s := Real.le_sqrt_of_sq_le (by linarith)
  have pos : 0 < s := zero_lt_one.trans_le hs
  have hs' : R + η = R * s^2 := by
    unfold s
    rw [Real.sq_sqrt (by linarith)]
    field_simp
  let q := c + s⁻¹ • (p - c)
  have hq (i) : q i - c i = s⁻¹ * (p i - c i) := by simp [q]
  have hmem : (∑ i, a i * (q i - c i)^2) ≤ R := by
    have h (i) : a i * (q i - c i)^2 = a i * (p i - c i)^2 / s^2 := by
      rw [hq]
      ring
    simp_rw [h, ← sum_div]
    rw [div_le_iff₀ (sq_pos_of_pos pos), ← hs']
    exact hp
  have bound : ‖q-c‖ ≤ r := by
    rw [← sq_le_sq₀ (norm_nonneg _) hr, EuclideanSpace.real_norm_sq_eq]
    apply le_of_mul_le_mul_left _ hR
    rw [mul_comm R (r^2)]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hmem (sq_nonneg r))
    rw [mul_sum, mul_sum]
    refine sum_le_sum fun i _ => ?_
    have hl := (div_le_iff₀ (ha i)).mp
      ((Real.sq_sqrt (div_nonneg hR.le (ha i).le)).symm.trans_le
        ((sq_le_sq₀ (Real.sqrt_nonneg _) hr).mpr (axis i)))
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right hl (sq_nonneg _)
  have ed : p - q = (s-1) • (q-c) := by
    ext i
    change p i - q i = (s-1) * (q i - c i)
    rw [hq, ← mul_assoc]
    have e : (s-1) * s⁻¹ = 1 - s⁻¹ := by field_simp
    rw [e]
    linarith only [hq i]
  refine ⟨q, hmem, ?_⟩
  rw [dist_comm, dist_eq_norm, ed, norm_smul, Real.norm_eq_abs,
    abs_of_nonneg (sub_nonneg.mpr hs), mul_comm]
  exact mul_le_mul_of_nonneg_right bound (sub_nonneg.mpr hs)

/-- Coordinate clipping never increases a diagonal quadratic centered in the box. -/
theorem clip_quadratic (c p : EuclideanSpace ℝ I) (l u : I → ℝ)
    (box : ∀ i, l i ≤ c i ∧ c i ≤ u i) (ha : ∀ i, 0 < a i) :
    (∑ i, a i * (max (l i) (min (u i) (p i)) - c i)^2) ≤
      ∑ i, a i * (p i - c i)^2 := by
  refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (ha i).le
  rw [sq_le_sq, abs_le]
  obtain ⟨hl, hu⟩ := box i
  have hx := le_abs_self (p i - c i)
  have hy := neg_le_abs (p i - c i)
  have lo : c i - |p i - c i| ≤ max (l i) (min (u i) (p i)) :=
    le_max_of_le_right (le_min (by linarith [abs_nonneg (p i - c i)]) (by linarith))
  have hi : max (l i) (min (u i) (p i)) ≤ c i + |p i - c i| :=
    max_le (by linarith [abs_nonneg (p i - c i)]) (min_le_of_right_le (by linarith))
  constructor <;> linarith only [lo, hi]

end Ellipsoid

section Payment
variable {A : Type*} [Fintype A]

omit [Fintype A] in
/-- Adding edges cannot repair a violated upper row with nonnegative coefficients. -/
theorem prune_nonnegative (a : A → ℤ) (ha : ∀ i, 0 ≤ a i) {S H : Finset A}
    (h : S ⊆ H) {b : ℤ} (bad : b < ∑ i ∈ S, a i) : b < ∑ i ∈ H, a i :=
  bad.trans_le (sum_le_sum_of_subset_of_nonneg h (fun i _ _ => ha i))

/-- Test one side of an integral row under individual binary error allowances.
For an equality the same test applies to the opposite side. -/
theorem integral_row (a z : A → ℤ) (y ε : A → ℝ) (b : ℤ) {τ η act : ℝ}
    (near : ∀ i, |y i - z i| ≤ ε i) (accepted : act ≤ b + τ)
    (eval : |(∑ i, (a i : ℝ) * y i) - act| ≤ η)
    (margin : τ + η + (∑ i, |(a i : ℝ)| * ε i) < 1) :
    ∑ i, a i * z i ≤ b := by
  have change : (∑ i, (a i : ℝ) * z i) - (∑ i, (a i : ℝ) * y i) ≤
      ∑ i, |(a i : ℝ)| * ε i := by
    rw [← sum_sub_distrib]
    refine sum_le_sum fun i _ => ?_
    rw [← mul_sub]
    refine (le_abs_self _).trans ?_
    rw [abs_mul, abs_sub_comm]
    exact mul_le_mul_of_nonneg_left (near i) (abs_nonneg _)
  have h : ((∑ i, a i * z i : ℤ) : ℝ) < ((b+1 : ℤ) : ℝ) := by
    push_cast
    linarith only [accepted, (abs_le.mp eval).2, margin, change]
  exact Int.le_of_lt_add_one (Int.cast_lt.mp h)

/-- Pay binary movement and objective evaluation error after solving on the
enlarged regions. In particular, a near-zero binary may have negative sign. -/
theorem paid_bound (y z ε r G : A → ℝ) {L C Γ result : ℝ}
    (near : ∀ i, |y i - z i| ≤ ε i) (lengths : ∀ i, 0 ≤ r i ∧ r i ≤ G i)
    (geom : L ≤ ∑ i, z i * r i)
    (eval : C + (∑ i, y i * r i) - Γ ≤ result) :
    C + L - (∑ i, ε i * G i) - Γ ≤ result := by
  have change : (∑ i, z i * r i) - (∑ i, y i * r i) ≤ ∑ i, ε i * G i := by
    rw [← sum_sub_distrib]
    refine sum_le_sum fun i _ => ?_
    rw [← sub_mul]
    exact mul_le_mul (by linarith only [(abs_le.mp (near i)).1]) (lengths i).2
      (lengths i).1 ((abs_nonneg _).trans (near i))
  linarith only [change, geom, eval]

/-- Allowance for the static product epigraph row. -/
theorem paid_static_row {t y ε r g G : ℝ} (hε : 0 ≤ ε) (hy : -ε ≤ y)
    (hl : g ≤ r) (hu : r ≤ G) (ht : y*r ≤ t) : g*y - ε*(G-g) ≤ t := by
  linarith only [ht, mul_le_mul_of_nonneg_right hy (sub_nonneg.mpr hl),
    mul_le_mul_of_nonneg_left hu hε]

end Payment

/-- In a complete graph before side constraints, the canonical permutations
already include this many distinct Hamiltonian cycles. -/
theorem hamiltonian_count [Fintype V] [LinearOrder V] (hn : 3 ≤ Fintype.card V)
    (r : V) (hr : ∀ i, r ≤ i) :
    let D := univ.filter fun H : Perm V => H.cycleType = {Fintype.card V}
    let S := D.filter fun H => H r < H.symm r
    S.card = Nat.factorial (Fintype.card V - 1) / 2 ∧
      ∀ H ∈ S, ∃ G : Cover V, G.Canonical H := by
  intro D S
  have card : D.card = Nat.factorial (Fintype.card V - 1) := by
    simpa [D] using Perm.card_of_cycleType_singleton (α := V) (n := Fintype.card V)
      (by omega) le_rfl
  have cycle (H : Perm V) (hH : H ∈ D) :
      H.IsCycle ∧ (∀ i, H i ≠ i) ∧ ∀ i, H i ≠ H.symm i := by
    have he := (mem_filter.mp hH).2
    have hcy : H.IsCycle := Perm.card_cycleType_eq_one.mp (by rw [he, Multiset.card_singleton])
    have hs : H.support = univ := H.support.card_eq_iff_eq_univ.mp (by rw [← Perm.sum_cycleType, he]; simp)
    have ho : 2 < orderOf H := by rw [hcy.orderOf, hs, card_univ]; exact hn
    refine ⟨hcy, fun i => Perm.mem_support.mp (by rw [hs]; exact mem_univ _), fun i e => ?_⟩
    have hp : i ∈ (H^2).support := by
      rw [hcy.support_pow_of_pos_of_lt_orderOf (by decide) ho, hs]
      exact mem_univ _
    exact Perm.mem_support.mp hp (by rw [pow_two, Perm.mul_apply, e, Equiv.apply_symm_apply])
  have split := card_filter_add_card_filter_not (s := D) (fun H => H r < H.symm r)
  have eq : S.card = (D.filter (fun H => ¬ H r < H.symm r)).card := by
    refine card_nbij' (fun H => H⁻¹) (fun H => H⁻¹) ?_ ?_
      (fun _ _ => inv_inv _) (fun _ _ => inv_inv _)
    · intro H hH
      obtain ⟨hd, ht⟩ := mem_filter.mp hH
      exact mem_filter.mpr ⟨by simpa [D] using hd, not_lt_of_ge ht.le⟩
    · intro H hH
      obtain ⟨hd, ht⟩ := mem_filter.mp hH
      exact mem_filter.mpr ⟨by simpa [D] using hd,
        lt_of_le_of_ne (le_of_not_gt ht) ((cycle H hd).2.2 r).symm⟩
  constructor
  · change S.card + _ = _ at split
    omega
  intro H hH
  obtain ⟨hd, ht⟩ := mem_filter.mp hH
  obtain ⟨hcy, hne, hp⟩ := cycle H hd
  let G : Cover V := {
    nbr i := {H i, H.symm i}
    loopless i := by
      simp only [mem_insert, mem_singleton, not_or]
      exact ⟨(hne i).symm, fun e => hne i ((congrArg H e).trans (H.apply_symm_apply i))⟩
    symm := by
      intro i j h
      rcases mem_insert.mp h with e|e
      · subst j
        simp
      · rw [mem_singleton.mp e]
        simp
    degree i := card_pair (hp i) }
  refine ⟨G, fun _ => rfl, fun i hi => ?_⟩
  obtain ⟨n, en⟩ := hcy.exists_pow_eq (hne i) (hne r)
  have reach (m : ℕ) : G.reaches i ((H^m) i) := by
    induction m with
    | zero => exact .refl
    | succ m ih =>
      rw [pow_succ', Perm.mul_apply]
      exact ih.tail (mem_insert_self _ _)
  have e : i = r := le_antisymm (hi _ (en ▸ reach n)) (hr i)
  exact e.symm ▸ ht


section Orientation
variable {X : Type*} [NormedAddCommGroup X] [InnerProductSpace ℝ X] [Fintype V]

/-- An edge indexed by i joins i and H i. A true flag orients it toward i. -/
def orient (flip : V → Bool) (u : V → X) (i : V) : X := if flip i then -u i else u i

/-- Support prices computed from the incoming and outgoing arcs under arbitrary
edge orientations. The sign in the support argument is incoming minus outgoing. -/
def orientedDual (H : Perm V) (K : V → Set X) (flip : V → Bool) (u : V → X) : ℝ :=
  ∑ i,
    let j := H.symm i
    let incoming := (if flip i then u i else 0) + (if flip j then 0 else u j)
    let outgoing := (if flip i then 0 else u i) + (if flip j then u j else 0)
    (-support (K i) (incoming - outgoing))

theorem oriented_eq (H : Perm V) (K : V → Set X) (flip : V → Bool) (u : V → X) :
    orientedDual H K flip u = dual H K (orient flip u) := by
  refine sum_congr rfl fun i _ => ?_
  simp only [orient]
  cases flip i <;> cases flip (H.symm i) <;> simp [sub_eq_add_neg, add_comm]

omit [Fintype V] [InnerProductSpace ℝ X] in
private theorem orient_unit (flip : V → Bool) {u : V → X} (hu : ∀ j, ‖u j‖ ≤ 1)
    (i : V) : ‖orient flip u i‖ ≤ 1 := by
  cases h : flip i <;> simpa [orient, h] using hu i

omit [Fintype V] [InnerProductSpace ℝ X] in
private theorem orient_twice (flip : V → Bool) (u : V → X) :
    orient flip (orient flip u) = u := by
  funext i
  cases h : flip i <;> simp [orient, h]

/-- Reversing arbitrary edges preserves weak duality and attainment over the
outer sets. A maximizer needs no choice of orientation compatible with the cycles. -/
theorem oriented_dual [ProperSpace X] (H : Perm V) (flip : V → Bool) {N K : V → Set X}
    (hc : ∀ j, IsCompact (K j)) (hv : ∀ j, Convex ℝ (K j))
    (hne : ∀ j, (N j).Nonempty) (sub : ∀ j, N j ⊆ K j) :
    (∀ u : V → X, (∀ j, ‖u j‖ ≤ 1) → orientedDual H K flip u ≤ locationValue H N) ∧
    ∃ u : V → X, (∀ j, ‖u j‖ ≤ 1) ∧ orientedDual H K flip u = locationValue H K := by
  constructor
  · intro u hu
    rw [oriented_eq]
    exact dual_le_location H hc hne sub (orient_unit flip hu)
  obtain ⟨u, hu, he⟩ := location_dual_attained H hc (fun i => (hne i).mono (sub i)) hv
  exact ⟨orient flip u, orient_unit flip hu, by rw [oriented_eq, orient_twice, he]⟩

/-- The averaged star directions give admissible multipliers for any orientation. -/
theorem oriented_stars (H : Perm V) (flip : V → Bool) {K : V → Set X}
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty)
    {l r : V → X} (hl : ∀ j, ‖l j‖ ≤ 1) (hr : ∀ j, ‖r j‖ ≤ 1) :
    let u := orient flip (averaged H l r)
    (∀ i, ‖u i‖ ≤ 1) ∧
    starTotal H (fun j ik => -support (K j) (-(l j + r j)) -
      support (K ik.1) (l j) - support (K ik.2) (r j)) ≤ orientedDual H K flip u := by
  refine ⟨orient_unit flip (averaged_feasible H hl hr), ?_⟩
  rw [oriented_eq, orient_twice]
  exact leaf_dual_from_stars H hc hne l r

end Orientation

section Geometric
variable [Fintype V] [LinearOrder V] {G : Cover V} {H : Perm V}

/-- Summing once per undirected edge, with the lower endpoint first, agrees
with summing once per successor. -/
theorem Cover.Canonical.sum_edges (h : G.Canonical H) (w : V → V → ℝ)
    (sym : ∀ i j, w i j = w j i) :
    (∑ i, ∑ j ∈ G.nbr i, if i < j then w i j else 0) = ∑ i, w i (H i) := by
  have hne (i) : H i ≠ i := fun e => G.loopless i (by rw [h.1, e]; simp)
  let f (i j : V) := if i < j then w i j else 0
  have eq (i) : (∑ j ∈ G.nbr i, f i j) = f i (H i) + f i (H.symm i) := by
    rw [h.1, sum_pair (G.distinct h i)]
  change (∑ i, ∑ j ∈ G.nbr i, f i j) = _
  simp_rw [eq, sum_add_distrib]
  rw [← Equiv.sum_comp H (fun i => f i (H.symm i)), ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [Equiv.symm_apply_apply]
  rcases lt_or_gt_of_ne (hne i) with hl|hl
  · simp [f, hl, hl.not_gt, sym (H i) i]
  · simp [f, hl, hl.not_gt]

/-- If traversal stops, the unrestricted pair minima remain valid. On
completion the implicit tree includes even the leaves skipped by pruning. -/
theorem Tree.geometric {X : Type*} [PseudoMetricSpace X] {N K : V → Set X}
    {p : V → X} (hp : ∀ j, p j ∈ N j) (hsub : ∀ j, N j ⊆ K j)
    {T : V → V × V → ℝ} (cert : ∀ j ik, T j ik ≤ star K j ik)
    (h : G.Canonical H) {graph : V → Finset V} (allowed : ∀ i, G.nbr i ⊆ graph i)
    (t : Tree V) (ht : t.valid) (L : Perm V → ℝ)
    (leaf : ∀ J ∈ t.leaves, starTotal J T ≤ L J ∧ L J ≤ locationValue J N)
    (done : Bool) (covered : done = true → H ∈ t.leaves) :
    (if done then t.run T L ⊤ else ↑(partialBound (candidates graph (fun _ => ∅)) T)) ≤
      ↑(∑ i, ∑ j ∈ G.nbr i, if i < j then dist (p i) (p j) else 0) := by
  rw [h.sum_edges (fun i j => dist (p i) (p j)) (fun _ _ => dist_comm _ _)]
  refine le_trans ?_ (WithTop.coe_le_coe.mpr (location_le_cost H hp))
  split
  · rename_i hd
    have hk := ((t.run_ge_iff T L ht (fun J hJ => (leaf J hJ).1) ⊤ _).mp le_rfl).2
    exact (hk H (covered hd)).trans (WithTop.coe_le_coe.mpr (leaf H (covered hd)).2)
  · apply WithTop.coe_le_coe.mpr
    exact (partial_cover h (by simp) (fun _ => empty_subset _) allowed T).trans
      (certified_total_le_location (fun j => ⟨_,hp j⟩) hsub H cert)

end Geometric
end Minlp.NeighborhoodTours
