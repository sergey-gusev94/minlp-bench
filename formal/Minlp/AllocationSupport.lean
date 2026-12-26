module

public import Mathlib.Combinatorics.Hall.Basic
public import Mathlib.Analysis.Convex.Hull
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Sparse support for allocation products

Supplement B, resource-rank-product-hulls. A move supported on an independent
set preserves all observed products in expectation. Split at the first bound
in each direction and debit the increase in squares to the hypograph slack.
The proof works over ordered fields, in particular for real and rational data.
-/

namespace Minlp.AllocationSupport

variable {K V W L : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
  [AddCommGroup W] [Module K W] [Fintype V]

/-- Coordinates strictly between their two bounds. -/
def free (U x : V → K) : Finset V :=
  Finset.univ.filter (fun i => 0 < x i ∧ x i < U i)

omit [IsStrictOrderedRing K] in
@[simp] theorem mem_free {i : V} {U x : V → K} :
    i ∈ free U x ↔ 0 < x i ∧ x i < U i := by simp [free]

/-- Every nonzero kernel direction supported in S moves both
ends of some observed edge. Equivalently, the columns of every independent subset
of S are linearly independent. -/
def Admissible (A : (V → K) →ₗ[K] W) (E : V → V → Prop) (S : Finset V) : Prop :=
  ∀ d : V → K, A d = 0 → (∀ i, d i ≠ 0 → i ∈ S) →
    (∀ i j, E i j → d i * d j = 0) → d = 0

def Box (U x : V → K) : Prop := ∀ i, 0 ≤ x i ∧ x i ≤ U i

private theorem first_bound {U x d : V → K} (hx : Box U x) (hd : d ≠ 0)
    (hfree : ∀ i, d i ≠ 0 → i ∈ free U x) :
    ∃ a : K, 0 < a ∧ Box U (x + a • d) ∧
      (free U (x + a • d)).card < (free U x).card := by
  let step (i : V) := if 0 < d i then (U i - x i) / d i else x i / (- d i)
  let moved := Finset.univ.filter fun i => d i ≠ 0
  have hne : moved.Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hd
    exact ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩⟩
  obtain ⟨i, hi, hmin⟩ := moved.exists_min_image step hne
  have hdi := (Finset.mem_filter.mp hi).2
  have hi' := hfree i hdi
  obtain ⟨hl, hu⟩ := mem_free.mp hi'
  have pos : 0 < step i := by
    dsimp [step]
    split
    · exact div_pos (sub_pos.mpr hu) (by assumption)
    · exact div_pos hl (by grind)
  refine ⟨step i, pos, ?_, ?_⟩
  · intro j
    obtain ⟨h₀, hU⟩ := hx j
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    by_cases hdj : d j = 0
    · simpa [hdj] using hx j
    have hj := hmin j (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hdj⟩)
    by_cases hp : 0 < d j
    · rw [show step j = _ from ite_eq_left hp] at hj
      exact ⟨add_nonneg h₀ (mul_nonneg pos.le hp.le), by linarith [(le_div_iff₀ hp).mp hj]⟩
    · rw [show step j = _ from ite_eq_right hp] at hj
      have hn : 0 < -d j := by grind
      constructor
      · linarith [(le_div_iff₀ hn).mp hj]
      · linarith [mul_nonpos_of_nonneg_of_nonpos pos.le (le_of_not_gt hp)]
  · apply Finset.card_lt_card
    refine ⟨?_, fun h => ?_⟩
    · intro j hj
      by_cases hzero : d j = 0
      · simpa [hzero] using hj
      exact hfree j hzero
    · obtain ⟨hs, ht⟩ := mem_free.mp (h hi')
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at hs ht
      by_cases hp : 0 < d i
      · rw [show step i = _ from ite_eq_left hp, div_mul_cancel₀ _ hdi] at ht
        linarith
      · have he : step i * (-d i) = x i := by
          rw [show step i = _ from ite_eq_right hp, div_mul_cancel₀ _ (neg_ne_zero.mpr hdi)]
        linarith

/-- Coordinates for the mean, the specified edge products and the
optional square hypographs. The index map ℓ selects the hypographs. -/
abbrev Moments (K L : Type*) (E : V → V → Prop) :=
  (V → K) × ({p : V × V // E p.1 p.2} → K) × (L → K)

def lift (E : V → V → Prop) (x : V → K) (t : L → K) : Moments K L E :=
  (x, fun p => x p.val.1 * x p.val.2, t)

def atoms (E : V → V → Prop) (ℓ : L → V) (P : (V → K) → Prop) : Set (Moments K L E) :=
  {z | ∃ x t, P x ∧ (∀ j, t j ≤ x (ℓ j)^2) ∧ lift E x t = z}

private theorem product_identity {a c : K} (ha : 0 < a) (hc : 0 < c) (x y d e : K) :
    c / (a+c) * ((x+a*d)*(y+a*e)) + a / (a+c) * ((x+c*(-d))*(y+c*(-e))) =
      x*y + a*c*d*e := by
  have hne := (add_pos ha hc).ne'
  field_simp
  ring

omit [Fintype V] in
private theorem split_lift {E : V → V → Prop} (ℓ : L → V) {x d : V → K} {t : L → K}
    (hedge : ∀ i j, E i j → d i * d j = 0) {a c : K} (ha : 0 < a) (hc : 0 < c)
    (ht : ∀ j, t j ≤ x (ℓ j)^2) :
    ∃ y z : L → K, (∀ j, y j ≤ (x + a • d) (ℓ j)^2) ∧
      (∀ j, z j ≤ (x + c • (-d)) (ℓ j)^2) ∧
      (c/(a+c)) • lift E (x + a • d) y + (a/(a+c)) • lift E (x + c • (-d)) z = lift E x t := by
  let δ (j : L) := (x (ℓ j)^2 - t j) + a*c*d (ℓ j)^2
  have hδ (j : L) : 0 ≤ δ j :=
    add_nonneg (sub_nonneg.mpr (ht j)) (mul_nonneg (mul_pos ha hc).le (sq_nonneg _))
  have hsum : c/(a+c) + a/(a+c) = 1 := by
    rw [← add_div, add_comm c a, div_self (add_pos ha hc).ne']
  refine ⟨fun j => (x+a • d) (ℓ j)^2 - δ j, fun j => (x+c • (-d)) (ℓ j)^2 - δ j,
    fun j => sub_le_self _ (hδ j), fun j => sub_le_self _ (hδ j), ?_⟩
  apply Prod.ext
  · funext i
    change c/(a+c)*(x i + a*d i) + a/(a+c)*(x i + c*(-d i)) = x i
    simpa using product_identity ha hc (x i) 1 (d i) 0
  apply Prod.ext
  · funext p
    let i := p.val.1
    let j := p.val.2
    change c/(a+c)*((x i+a*d i)*(x j+a*d j)) +
      a/(a+c)*((x i+c*(-d i))*(x j+c*(-d j))) = x i * x j
    rw [product_identity ha hc, mul_assoc (a*c), hedge i j p.property, mul_zero, add_zero]
  · funext j
    let i := ℓ j
    change c/(a+c)*((x i+a*d i)^2 - δ j) + a/(a+c)*((x i+c*(-d i))^2 - δ j) = t j
    rw [mul_sub, mul_sub, sub_add_sub_comm, ← add_mul, hsum, one_mul,
      pow_two, pow_two, product_identity ha hc]
    dsimp [i, δ]
    ring

variable (A : (V → K) →ₗ[K] W) (b : W) (E : V → V → Prop) (ℓ : L → V) (U : V → K)

/-- No hull points are lost by insisting that every atom have an
admissible set of strictly free coordinates. Upper and lower bounds
that are active in a split remain active in both branches. -/
theorem terminal_hull :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ Box U x)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ Box U x ∧ Admissible A E (free U x))) := by
  apply Set.Subset.antisymm
  · apply convexHull_min _ (convex_convexHull K _)
    rintro _ ⟨x, t, ⟨hA, hx⟩, ht, rfl⟩
    generalize hcard : (free U x).card = n
    induction n using Nat.strong_induction_on generalizing x t with
    | h n ih =>
      by_cases h : Admissible A E (free U x)
      · exact subset_convexHull K _ ⟨x, t, ⟨hA, hx, h⟩, ht, rfl⟩
      unfold Admissible at h
      push Not at h
      obtain ⟨d, hdA, hfree, hedge, hd⟩ := h
      obtain ⟨a, ha, hxa, hca⟩ := first_bound hx hd hfree
      obtain ⟨c, hc, hxc, hcc⟩ := first_bound hx (neg_ne_zero.mpr hd)
        (fun i hi => hfree i (by simpa using hi))
      obtain ⟨y,z,hy,hz,heq⟩ := split_lift ℓ hedge ha hc ht
      rw [← heq]
      exact convex_convexHull K _
        (ih _ (hca.trans_eq hcard) _ _ (by simp [hdA, hA]) hxa hy rfl)
        (ih _ (hcc.trans_eq hcard) _ _ (by simp [hdA, hA]) hxc hz rfl)
        (div_pos hc (add_pos ha hc)).le (div_pos ha (add_pos ha hc)).le
        (by rw [← add_div, add_comm c a, div_self (add_pos ha hc).ne'])
  · apply convexHull_mono
    rintro _ ⟨x, t, ⟨hA, hx, _⟩, ht, rfl⟩
    exact ⟨x, t, ⟨hA, hx⟩, ht, rfl⟩

section Rank

variable {A E}
open Module

/-- Restrict A to the columns in S. -/
noncomputable def columns (A : (V → K) →ₗ[K] W) (S : Finset V) : (S → K) →ₗ[K] W :=
  A.comp (Function.ExtendByZero.linearMap K K (fun i : S => (i : V)))

omit [LinearOrder K] [IsStrictOrderedRing K] [Fintype V] in
private theorem outside {S : Finset V} {i : V} (hi : i ∉ S) (v : S → K) :
    Function.extend (fun j : S => (j : V)) v 0 i = 0 := by
  rw [Function.extend_apply' _ _ _ (by simpa using hi)]
  rfl

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- A terminal independent set cannot be larger than the actual rank
on the free set, even when some of the restricted rows are redundant. -/
theorem independent_card {S I : Finset V} (had : Admissible A E S)
    (hIS : I ⊆ S) (hind : ∀ i ∈ I, ∀ j ∈ I, ¬ E i j) :
    I.card ≤ finrank K (LinearMap.range (columns A S)) := by
  have inj : Function.Injective (columns A I) := by
    apply (LinearMap.ker_eq_bot).mp
    rw [eq_bot_iff]
    intro v hv
    let d := Function.extend (fun i : I => (i : V)) v 0
    have mem (i : V) (hi : d i ≠ 0) : i ∈ I := by
      by_contra habs
      exact hi (outside habs v)
    have hd : d = 0 := by
      apply had d hv (fun i hi => hIS (mem i hi))
      intro i j hij
      by_cases hi : d i = 0
      · simp [hi]
      by_cases hj : d j = 0
      · simp [hj]
      exact (hind i (mem i hi) j (mem j hj) hij).elim
    apply (Submodule.mem_bot K).mpr
    funext i
    exact (Subtype.val_injective.extend_apply v 0 i).symm.trans (congrFun hd i)
  have sub : LinearMap.range (columns A I) ≤ LinearMap.range (columns A S) := by
    rintro _ ⟨v, rfl⟩
    let d := Function.extend (fun i : I => (i : V)) v 0
    refine ⟨fun j => d j, ?_⟩
    change A (Function.extend (fun i : S => (i : V)) (fun j => d j) 0) = A d
    congr 1
    funext i
    by_cases hi : i ∈ S
    · exact Subtype.val_injective.extend_apply (fun j : S => d j) 0 ⟨i,hi⟩
    rw [outside hi]
    exact (outside (fun h => hi (hIS h)) v).symm
  have bound := Submodule.finrank_mono sub
  rwa [LinearMap.finrank_range_of_inj inj, finrank_pi, Fintype.card_coe] at bound

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem rank_le (A : (V → K) →ₗ[K] W) (S : Finset V) :
    finrank K (LinearMap.range (columns A S)) ≤ finrank K (LinearMap.range A) :=
  Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Bipartite terminal sets have size at most twice their restricted rank.
The kernel dimension controls all displacements on their equality slice. -/
theorem bipartite_bounds {S : Finset V} (had : Admissible A E S)
    (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j) :
    S.card ≤ 2 * finrank K (LinearMap.range (columns A S)) ∧
    finrank K (LinearMap.ker (columns A S)) ≤ finrank K (LinearMap.range A) := by
  have card : S.card ≤ 2 * finrank K (LinearMap.range (columns A S)) := by
    have left := independent_card (I := S.filter (fun i => color i = true)) had
      (Finset.filter_subset _ _) (by
        intro i hi j hj e
        exact hc i j e (((Finset.mem_filter.mp hi).2).trans ((Finset.mem_filter.mp hj).2).symm))
    have right := independent_card (I := S.filter (fun i => ¬ color i = true)) had
      (Finset.filter_subset _ _) (by
        intro i hi j hj e
        have h1 := (Finset.mem_filter.mp hi).2
        have h2 := (Finset.mem_filter.mp hj).2
        exact hc i j e (by grind))
    have := S.card_filter_add_card_filter_not (fun i => color i = true)
    omega
  have hdim := (columns A S).finrank_range_add_finrank_ker
  rw [finrank_pi, Fintype.card_coe] at hdim
  have := rank_le A S
  exact ⟨card, by omega⟩

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- In the triangle-free rank-two case the neighbors of a vertex form
an independent set. Its other nonneighbors form a clique, since an
independent triple would violate the rank bound. -/
private theorem degrees {S : Finset V} [DecidableEq V] [DecidableRel E]
    (had : Admissible A E S)
    (hloop : ∀ i, ¬ E i i) (hsym : ∀ i j, E i j → E j i)
    (htri : ∀ i j k, E i j → E j k → ¬ E k i)
    (hr : finrank K (LinearMap.range A) ≤ 2) (i : V) (hi : i ∈ S) :
    ((S.erase i).filter (E i)).card ≤ finrank K (LinearMap.range (columns A S)) ∧
    ((S.erase i).filter (fun j => ¬ E i j)).card ≤ finrank K (LinearMap.range (columns A S)) := by
  constructor
  · apply independent_card had ((Finset.filter_subset _ _).trans (Finset.erase_subset _ _))
    intro j hj k hk hjk
    exact htri i j k (Finset.mem_filter.mp hj).2 hjk (hsym _ _ (Finset.mem_filter.mp hk).2)
  let M := (S.erase i).filter (fun j => ¬ E i j)
  have spec (j : V) (hj : j ∈ M) : i ≠ j ∧ j ∈ S ∧ ¬ E i j := by
    obtain ⟨h, h'⟩ := Finset.mem_filter.mp hj
    exact ⟨(Finset.mem_erase.mp h).1.symm, (Finset.mem_erase.mp h).2, h'⟩
  rcases M.eq_empty_or_nonempty with hempty | ⟨j, hj⟩
  · change M.card ≤ _
    simp [hempty]
  obtain ⟨hij, hjs, hij'⟩ := spec j hj
  have hpair := independent_card (I := {i,j}) had (by simp [Finset.insert_subset_iff, hi, hjs])
    (by intro p hp q hq; simp only [Finset.mem_insert, Finset.mem_singleton] at hp hq; grind)
  rw [show ({i,j} : Finset V).card = 2 by simp [hij]] at hpair
  refine le_trans ?_ hpair
  have clique (a b : V) (ha : a ∈ M) (hb : b ∈ M) (hab : a ≠ b) : E a b := by
    by_contra hfalse
    obtain ⟨hia, has, hia'⟩ := spec a ha
    obtain ⟨hib, hbs, hib'⟩ := spec b hb
    have htriple := independent_card (I := {i,a,b}) had (by simp [Finset.insert_subset_iff, hi, has, hbs])
      (by intro p hp q hq; simp only [Finset.mem_insert, Finset.mem_singleton] at hp hq; grind)
    have hle := htriple.trans ((rank_le A S).trans hr)
    simp [hia, hib, hab] at hle
  by_contra! h
  obtain ⟨a,ha,b,hb,c,hc,hab,hac,hbc⟩ := Finset.two_lt_card.mp h
  exact htri a b c (clique a b ha hb hab) (clique b c hb hc hbc) (clique c a hc ha hac.symm)

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Triangle-free terminal supports at rank at most two have size at
most five. The slice has dimension at most three, and at most two for
smaller supports. Every vertex on a support of size five has degree two. -/
theorem triangle_free_bounds {S : Finset V} [DecidableEq V] [DecidableRel E]
    (had : Admissible A E S)
    (hloop : ∀ i, ¬ E i i) (hsym : ∀ i j, E i j → E j i)
    (htri : ∀ i j k, E i j → E j k → ¬ E k i)
    (hr : finrank K (LinearMap.range A) ≤ 2) :
    S.card ≤ 5 ∧ finrank K (LinearMap.ker (columns A S)) ≤ 3 ∧
    (S.card ≤ 4 → finrank K (LinearMap.ker (columns A S)) ≤ 2) ∧
    (S.card = 5 → ∀ i ∈ S, ((S.erase i).filter (E i)).card = 2) := by
  have hdim := (columns A S).finrank_range_add_finrank_ker
  rw [finrank_pi, Fintype.card_coe] at hdim
  have hsize := (rank_le A S).trans hr
  have local_bound (i : V) (hi : i ∈ S) :
      S.card ≤ 2 * finrank K (LinearMap.range (columns A S)) + 1 ∧
      (S.card = 5 → ((S.erase i).filter (E i)).card = 2) := by
    obtain ⟨left, right⟩ := degrees had hloop hsym htri hr i hi
    have hsum := (S.erase i).card_filter_add_card_filter_not (E i)
    rw [Finset.card_erase_of_mem hi] at hsum
    omega
  have hcard : S.card ≤ 2 * finrank K (LinearMap.range (columns A S)) + 1 := by
    rcases S.eq_empty_or_nonempty with h | ⟨i, hi⟩
    · simp [h]
    exact (local_bound i hi).1
  exact ⟨by omega, by omega, by omega, fun h i hi => (local_bound i hi).2 h⟩

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- A terminal bipartite support is covered by at most r edges and
singletons. Inject each side into the same r slots. Two vertices in
one slot must be endpoints of an observed edge.

Fix the right injection. Hall's condition for the left side follows
because a set X of left vertices and all right vertices missing X
form one independent set. -/
theorem edge_singleton_cover {S : Finset V} (had : Admissible A E S)
    (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j) :
    let P := S.filter (fun i => color i = true)
    let Q := S.filter (fun i => color i = false)
    let r := finrank K (LinearMap.range A)
    ∃ (p : P ↪ Fin r) (q : Q ↪ Fin r), ∀ i j, p i = q j → E i j ∨ E j i := by
  classical
  intro P Q r
  have hp (i : P) : i.val ∈ S ∧ color i.val = true := Finset.mem_filter.mp i.property
  have hq (j : Q) : j.val ∈ S ∧ color j.val = false := Finset.mem_filter.mp j.property
  have hr := rank_le A S
  have hQ : Q.card ≤ r := by
    apply le_trans _ hr
    apply independent_card had (Finset.filter_subset _ _)
    intro i hi j hj e
    exact hc i j e (((Finset.mem_filter.mp hi).2).trans ((Finset.mem_filter.mp hj).2).symm)
  obtain ⟨q⟩ : Nonempty (Q ↪ Fin r) := Function.Embedding.nonempty_of_card_le (by simpa using hQ)
  let fit (i : P) (a : Fin r) := ∀ j : Q, a = q j → E i j ∨ E j i
  suffices ∀ X : Finset P, X.card ≤ (Finset.univ.filter fun a => ∃ i ∈ X, fit i a).card by
    obtain ⟨p, inj, hfit⟩ := (Fintype.all_card_le_filter_rel_iff_exists_injective fit).mp this
    exact ⟨⟨p,inj⟩, q, hfit⟩
  intro X
  rcases X.eq_empty_or_nonempty with he | ⟨i₀, h₀⟩
  · simp [he]
  let Y := Finset.univ.filter (fun j : Q => ∀ i ∈ X, ¬ (E i j ∨ E j i))
  have miss (i : P) (hi : i ∈ X) (j : Q) (hj : j ∈ Y) : ¬ (E i j ∨ E j i) :=
    (Finset.mem_filter.mp hj).2 i hi
  have hXY : X.card + Y.card ≤ r := by
    have dis : Disjoint (X.image Subtype.val) (Y.image Subtype.val) := by
      apply Finset.disjoint_left.mpr
      intro v hv hw
      obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hv
      obtain ⟨j,_,he⟩ := Finset.mem_image.mp hw
      have := (hp i).2
      have := (hq j).2
      grind
    rw [← Finset.card_image_of_injective X Subtype.val_injective,
      ← Finset.card_image_of_injective Y Subtype.val_injective, ← Finset.card_union_of_disjoint dis]
    apply le_trans _ hr
    apply independent_card had
    · intro v hv
      rcases Finset.mem_union.mp hv with h | h
      · obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp h
        exact (hp i).1
      obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp h
      exact (hq j).1
    · intro u hu v hv e
      simp only [Finset.mem_union, Finset.mem_image] at hu hv
      rcases hu with ⟨i,hi,rfl⟩ | ⟨j,hj,rfl⟩ <;> rcases hv with ⟨l,hl,rfl⟩ | ⟨m,hm,rfl⟩
      · exact hc _ _ e ((hp i).2.trans (hp l).2.symm)
      · exact miss i hi m hm (.inl e)
      · exact miss l hl j hj (.inr e)
      · exact hc _ _ e ((hq j).2.trans (hq m).2.symm)
  let good (a : Fin r) := ∃ i ∈ X, fit i a
  have bad : (Finset.univ.filter fun a => ¬ good a) ⊆ Y.image q := by
    intro a ha
    have hn := (Finset.mem_filter.mp ha).2
    have hnf : ¬ fit i₀ a := fun h => hn ⟨i₀,h₀,h⟩
    unfold fit at hnf
    push Not at hnf
    obtain ⟨j,rfl,_⟩ := hnf
    refine Finset.mem_image.mpr ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩,rfl⟩
    intro i hi e
    apply hn
    refine ⟨i,hi,fun j' h => ?_⟩
    rwa [← q.injective h]
  have hb := (Finset.card_le_card bad).trans Finset.card_image_le
  have hsum := Finset.univ.card_filter_add_card_filter_not good
  rw [Finset.card_univ, Fintype.card_fin] at hsum
  change X.card ≤ (Finset.univ.filter good).card
  omega

end Rank

open Module

def support (x : V → K) : Finset V := Finset.univ.filter (fun i => 0 < x i)

/-- With at most k upper-active coordinates, the entire hull is generated by
allocations with at most k + 2r positive entries. No conservation row is needed
when the box already bounds all variables. -/
theorem capped_sparse_hull (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (k : ℕ) (hcap : ∀ x, A x = b → Box U x →
      (Finset.univ.filter fun i => x i = U i).card ≤ k) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ Box U x)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ Box U x ∧
      (support x).card ≤ k + 2 * finrank K (LinearMap.range A))) := by
  apply Set.Subset.antisymm
  · rw [terminal_hull]
    apply convexHull_mono
    rintro _ ⟨x,t,⟨hA,hx,had⟩,ht,rfl⟩
    refine ⟨x,t,⟨hA,hx,?_⟩,ht,rfl⟩
    have hfree := (bipartite_bounds had color hc).1
    have hr := rank_le A (free U x)
    have hu := hcap x hA hx
    classical
    let active := Finset.univ.filter fun i => x i = U i
    have sub : support x ⊆ active ∪ free U x := by
      intro i hi
      rcases (hx i).2.eq_or_lt with h | h
      · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)
      exact Finset.mem_union_right _ (mem_free.mpr ⟨(Finset.mem_filter.mp hi).2, h⟩)
    exact (Finset.card_le_card sub).trans ((Finset.card_union_le _ _).trans
      (Nat.add_le_add hu (hfree.trans (Nat.mul_le_mul_left 2 hr))))
  · apply convexHull_mono
    rintro _ ⟨x,t,⟨hA,hx,_⟩,ht,rfl⟩
    exact ⟨x,t,⟨hA,hx⟩,ht,rfl⟩

/-- Under conservation a cap of two is redundant and never binds.
Consequently the support itself can be restricted to any condition
satisfied by every admissible set. -/
theorem uncapped_reduction (hmass : ∀ x, A x = b → (∑ i, x i) = 1)
    (P : Finset V → Prop) (hP : ∀ S, Admissible A E S → P S) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ (∀ i, 0 ≤ x i) ∧ P (support x))) := by
  let B : V → K := fun _ => 2
  have small (x : V → K) (h : A x = b) (hx : ∀ i, 0 ≤ x i) (i : V) : x i < B i := by
    have hi := Finset.single_le_sum (f := x) (fun j _ => hx j) (Finset.mem_univ i)
    rw [hmass x h] at hi
    exact hi.trans_lt one_lt_two
  apply Set.Subset.antisymm
  · trans convexHull K (atoms E ℓ (fun x => A x = b ∧ Box B x))
    · apply convexHull_mono
      rintro _ ⟨x,t,⟨hA,hx⟩,ht,rfl⟩
      exact ⟨x,t,⟨hA,fun i => ⟨hx i,(small x hA hx i).le⟩⟩,ht,rfl⟩
    rw [terminal_hull]
    apply convexHull_mono
    rintro _ ⟨x,t,⟨hA,hx,had⟩,ht,rfl⟩
    have hnonneg (i : V) := (hx i).1
    have hfree : free B x = support x := by
      ext i
      simp [support, small x hA hnonneg i]
    rw [hfree] at had
    exact ⟨x,t,⟨hA,hnonneg,hP _ had⟩,ht,rfl⟩
  · apply convexHull_mono
    rintro _ ⟨x,t,⟨hA,hx,_⟩,ht,rfl⟩
    exact ⟨x,t,⟨hA,hx⟩,ht,rfl⟩

/-- In a bipartite graph any number of observed products can be retained
in the hull using allocations with at most 2r positive coordinates. -/
theorem sparse_hull (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ (∀ i, 0 ≤ x i) ∧
      (support x).card ≤ 2 * finrank K (LinearMap.range A))) :=
  uncapped_reduction A b E ℓ hmass (fun S => S.card ≤ 2 * finrank K (LinearMap.range A))
    (fun S h => (bipartite_bounds h color hc).1.trans (Nat.mul_le_mul_left 2 (rank_le A S)))

/-- For triangle-free graphs in rank at most two, supports of size at most
five with kernel dimension at most three generate the entire hull. -/
theorem triangle_free_hull (hloop : ∀ i, ¬ E i i) (hsym : ∀ i j, E i j → E j i)
    (htri : ∀ i j k, E i j → E j k → ¬ E k i) (hr : finrank K (LinearMap.range A) ≤ 2)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1) :
    convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i)) =
    convexHull K (atoms E ℓ (fun x => A x = b ∧ (∀ i, 0 ≤ x i) ∧ (support x).card ≤ 5 ∧
      finrank K (LinearMap.ker (columns A (support x))) ≤ 3)) := by
  classical
  apply uncapped_reduction A b E ℓ hmass
    (fun S => S.card ≤ 5 ∧ finrank K (LinearMap.ker (columns A S)) ≤ 3)
  intro S h
  obtain ⟨hsize, hdim, _⟩ := triangle_free_bounds h hloop hsym htri hr
  exact ⟨hsize, hdim⟩

/-- Upper support can be tested on sparse atoms only. -/
theorem sparse_upper_bound (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1)
    (f : Moments K L E →ₗ[K] K) (β : K) :
    (∀ z ∈ convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i)), f z ≤ β) ↔
    ∀ x t, A x = b → (∀ i, 0 ≤ x i) →
      (support x).card ≤ 2 * finrank K (LinearMap.range A) →
      (∀ j, t j ≤ x (ℓ j)^2) → f (lift E x t) ≤ β := by
  rw [sparse_hull A b E ℓ color hc hmass]
  constructor
  · intro hall x t hA hx hs ht
    exact hall _ (subset_convexHull K _ ⟨x,t,⟨hA,hx,hs⟩,ht,rfl⟩)
  intro h
  apply convexHull_min _ (convex_halfSpace_le f.isLinear β)
  rintro _ ⟨x,t,⟨hA,hx,hs⟩,ht,rfl⟩
  exact h x t hA hx hs ht

/-- In particular, any attained maximum has an attaining sparse atom.
More generally every hull value is weakly improved by one such atom. -/
theorem sparse_dominates (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1)
    (f : Moments K L E →ₗ[K] K) (z : Moments K L E)
    (hz : z ∈ convexHull K (atoms E ℓ (fun x => A x = b ∧ ∀ i, 0 ≤ x i))) :
    ∃ x t, A x = b ∧ (∀ i, 0 ≤ x i) ∧
      (support x).card ≤ 2 * finrank K (LinearMap.range A) ∧
      (∀ j, t j ≤ x (ℓ j)^2) ∧ f z ≤ f (lift E x t) := by
  rw [sparse_hull A b E ℓ color hc hmass] at hz
  by_contra! hall
  have impossible : f z < f z := by
    refine convexHull_min ?_ (convex_halfSpace_lt f.isLinear (f z)) hz
    rintro _ ⟨x,t,⟨hA,hx,hs⟩,ht,rfl⟩
    exact hall x t hA hx hs ht
  exact (lt_irrefl _ impossible)

end Minlp.AllocationSupport
