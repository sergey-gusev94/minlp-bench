module

public import Minlp.PartitionDP
public import Minlp.FiniteLog
public import Mathlib.Data.Fin.Tuple.Sort

@[expose] public section

/-!
# From location-allocation rows to the median costs

The rows below allow either cost encoding, mixed choices of cost equality
or lower bound, and missing half-rows at box faces. At fixed locations,
allocations and scenario, the minimum over unbounded auxiliaries is attained.
The same half-row argument treats accepted positions outside the box.
-/

noncomputable section
namespace Minlp.LocationAllocation
open Finset

variable {C F D J : Type*}

section Distances

/-- A missing inequality is allowed only at the opposite box face. -/
def HalfRows (l u a y t η : ℝ) : Prop :=
  (y - a ≤ t + η ∨ a = u) ∧ (a - y ≤ t + η ∨ a = l)

/-- Clipping the position before measuring the distance is essential at a face. -/
theorem projected_half_rows {l u a y t η β : ℝ} (ha : a ∈ Set.Icc l u)
    (h : HalfRows l u a y t η) (ht : -β ≤ t) :
    |max l (min u y) - a| ≤ t + max η β := by
  have h₀ : 0 ≤ t + max η β := by linarith [le_max_right η β]
  have he := le_max_left η β
  rw [abs_le]
  constructor
  · have lower : a - (t + max η β) ≤ max l (min u y) := by
      rcases h.2 with h | h
      · exact le_max_of_le_right (le_min (by linarith [ha.2]) (by linarith))
      · exact le_max_of_le_left (by linarith)
    linarith
  · rw [sub_le_iff_le_add]
    refine max_le (by linarith [ha.1]) ?_
    rcases h.1 with h | h
    · exact (min_le_right _ _).trans (by linarith)
    · exact (min_le_left _ _).trans (by linarith)

variable [Fintype D]

/-- Distance allowance for an entire customer-facility pair. -/
theorem projected_distance {L U a y t η β : D → ℝ} {δ e σ : ℝ}
    (ha : ∀ d, a d ∈ Set.Icc (L d) (U d))
    (h : ∀ d, HalfRows (L d) (U d) (a d) (y d) (t d) (η d))
    (ht : ∀ d, -β d ≤ t d) (hd : ∑ d, t d ≤ δ + e)
    (hσ : e + (∑ d, max (η d) (β d)) ≤ σ) :
    distance a (fun d => max (L d) (min (U d) (y d))) - σ ≤ δ := by
  have hh := sum_le_sum (s := univ) fun d _ => projected_half_rows (ha d) (h d) (ht d)
  rw [sum_add_distrib] at hh
  unfold distance
  linarith only [hd, hσ, hh]

private theorem exact_distance {L U a y t : D → ℝ}
    (ha : ∀ d, a d ∈ Set.Icc (L d) (U d)) (hy : ∀ d, y d ∈ Set.Icc (L d) (U d))
    (h : ∀ d, 0 ≤ t d ∧ HalfRows (L d) (U d) (a d) (y d) (t d) 0) :
    distance a y ≤ ∑ d, t d := by
  apply sum_le_sum
  intro d _
  simpa [min_eq_right (hy d).2, max_eq_right (hy d).1] using
    projected_half_rows (β := 0) (ha d) (h d).2 (by simpa using (h d).1)

end Distances

section Costs
variable [Fintype F]

/-- The indicator records whether the cost row is an equality.
All cost auxiliaries have lower bound zero. -/
def CostRow (tight : Bool) (x o v : ℝ) : Prop :=
  0 ≤ o ∧ x ≤ o ∧ (tight = true → x = o) ∧ o ≤ v

/-- The split encoding uses one cost for the sum. Single sourcing uses one
cost per facility, each bounded by the customer's objective variable. -/
def CostRows (binary : Bool) (tight : Option F → Bool) (w v : ℝ) (b δ : F → ℝ) : Prop :=
  if binary then ∃ o : F → ℝ, ∀ k, CostRow (tight (some k)) (w * b k * δ k) (o k) v
  else ∃ o, CostRow (tight none) (w * ∑ k, b k * δ k) o v

private theorem tight_cost (binary : Bool) (tight : Option F → Bool) {w : ℝ}
    {b δ : F → ℝ} (hw : 0 ≤ w) (hb : ∀ k, 0 ≤ b k) (hd : ∀ k, 0 ≤ δ k) :
    CostRows binary tight w (∑ k, w * b k * δ k) b δ := by
  have hn (k) := mul_nonneg (mul_nonneg hw (hb k)) (hd k)
  unfold CostRows
  split
  · exact ⟨fun k => w * b k * δ k, fun k => ⟨hn k, le_rfl, fun _ => rfl,
      single_le_sum (fun i _ => hn i) (mem_univ k)⟩⟩
  · rw [mul_sum]
    simp_rw [← mul_assoc]
    exact ⟨_, sum_nonneg (fun k _ => hn k), le_rfl, fun _ => rfl, le_rfl⟩

variable [Fintype C] [Fintype D] [DecidableEq F]

/-- Uncapped auxiliary rows at a fixed scenario. The sets W contain the
allowed effective weights, including the customer cost factors. -/
def Auxiliary (binary : Bool) (tight : C → Option F → Bool) (W : C → Set ℝ)
    (a : C → D → ℝ) (L U : D → ℝ) (y : F → D → ℝ) (b : C → F → ℝ) (v : C → ℝ) : Prop :=
  ∃ (u : C → ℝ) (t : C → F → D → ℝ) (δ : C → F → ℝ),
    (∀ c, u c ∈ W c ∧ 0 ≤ v c ∧ CostRows binary (tight c) (u c) (v c) (b c) (δ c)) ∧
    ∀ c k, δ c k = ∑ d, t c k d ∧ 0 ≤ δ c k ∧
      ∀ d, 0 ≤ t c k d ∧ HalfRows (L d) (U d) (a c d) (y k d) (t c k d) 0

/-- Eliminate all distance, weight and cost auxiliaries. The lower bound
applies to any point satisfying additional upper bounds. The attaining
completion uses only the uncapped rows. -/
theorem lower_model (binary : Bool) (tight : C → Option F → Bool)
    {W : C → Set ℝ} {w : C → ℝ} (hw : ∀ c, 0 ≤ w c) (hW : ∀ c, IsLeast (W c) (w c))
    {a : C → D → ℝ} {L U : D → ℝ} (ha : ∀ c d, a c d ∈ Set.Icc (L d) (U d))
    {y : F → D → ℝ} (hy : ∀ k d, y k d ∈ Set.Icc (L d) (U d))
    {b : C → F → ℝ} (hb : ∀ c k, 0 ≤ b c k) (hbin : binary = true → ∃ f, b = assign f) :
    IsLeast {r | ∃ v, Auxiliary binary tight W a L U y b v ∧ ∑ c, v c = r}
      (splitCost a w b y) := by
  constructor
  · refine ⟨fun c => ∑ k, w c * b c k * distance (a c) (y k), ?_, rfl⟩
    refine ⟨w, fun c k d => |y k d - a c d|, fun c k => distance (a c) (y k), ?_, ?_⟩
    · exact fun c => ⟨(hW c).1, sum_nonneg fun k _ =>
        mul_nonneg (mul_nonneg (hw c) (hb c k)) (distance_nonneg _ _),
        tight_cost binary _ (hw c) (hb c) (fun k => distance_nonneg _ _)⟩
    · refine fun c k => ⟨rfl, distance_nonneg _ _, fun d => ⟨abs_nonneg _, Or.inl ?_, Or.inl ?_⟩⟩
      · rw [add_zero]
        exact le_abs_self _
      · rw [add_zero]
        exact (le_abs_self _).trans_eq (abs_sub_comm _ _)
  · rintro _ ⟨v, ⟨u, t, δ, hv, hd⟩, rfl⟩
    refine sum_le_sum fun c _ => ?_
    have hu := (hW c).2 (hv c).1
    have hdist (k) : distance (a c) (y k) ≤ δ c k := by
      rw [(hd c k).1]
      exact exact_distance (ha c) (hy k) (hd c k).2.2
    refine (sum_le_sum (s := univ) fun k _ =>
      mul_le_mul (mul_le_mul_of_nonneg_right hu (hb c k)) (hdist k)
        (distance_nonneg _ _) (mul_nonneg ((hw c).trans hu) (hb c k))).trans ?_
    have hcost := (hv c).2.2
    unfold CostRows at hcost
    split at hcost
    · next h =>
      obtain ⟨f, rfl⟩ := hbin h
      obtain ⟨o, ho⟩ := hcost
      simpa [assign, mul_ite, ite_mul] using
        ((ho (f c)).2.1.trans (ho (f c)).2.2.2)
    · obtain ⟨o, ho⟩ := hcost
      simpa only [mul_sum, mul_assoc] using ho.2.1.trans ho.2.2.2

end Costs

section Ordering

/-- Permute whole facility blocks to impose a chain on any one coordinate.
Capacity and the objective are unchanged, also for repeated sites. -/
theorem order_facilities [Fintype C] [Fintype D] {K : ℕ}
    (a : C → D → ℝ) (w : C → ℝ) (b : C → Fin K → ℝ) (y : Fin K → D → ℝ)
    (d : D) (q : C → ℝ) (Q : ℝ) :
    ∃ π : Equiv.Perm (Fin K), Antitone (fun k => y (π k) d) ∧
      (Simplex (fun c => b c ∘ π) ↔ Simplex b) ∧
      (Capacity q Q (fun c => b c ∘ π) ↔ Capacity q Q b) ∧
      splitCost a w (fun c => b c ∘ π) (y ∘ π) = splitCost a w b y ∧
      ∀ f, b = assign f → (fun c => b c ∘ π) = assign (π.symm ∘ f) := by
  let π := Tuple.sort (fun k => -y k d)
  refine ⟨π, fun i j hij => ?_, ?_, ?_, ?_, ?_⟩
  · exact neg_le_neg_iff.mp (Tuple.monotone_sort (fun k => -y k d) hij)
  · unfold Simplex
    simp only [Function.comp_apply, Equiv.sum_comp]
    exact and_congr (forall_congr' fun c =>
      (π.surjective.forall (p := fun k => 0 ≤ b c k)).symm) Iff.rfl
  · exact (π.surjective.forall (p := fun k => ∑ c, q c * b c k ≤ Q)).symm
  · exact sum_congr rfl fun c _ => Equiv.sum_comp π (fun k => w c * b c k * distance (a c) (y k))
  · rintro f rfl
    funext c k
    simp [assign, Equiv.symm_apply_eq]

end Ordering

section Rounding
open Minlp.FiniteLog

/-- The simplex and integrality margins yield the assignment assumed in
the binary error estimate. Unit coefficients need no scaling. -/
theorem rounded_allocations [Fintype F] [DecidableEq F] {b : C → F → ℝ}
    {k : C → F → ℤ} {η : C → ℝ} {ε : ℝ} (hn : ∀ c i, 0 ≤ k c i)
    (hb : ∀ c i, |b c i - (k c i : ℝ)| ≤ ε)
    (hs : ∀ c, |(∑ i, b c i) - 1| ≤ η c)
    (ht : ∀ c, η c + Fintype.card F * ε < 1) :
    ∃ f : C → F, ∀ c i, |b c i - assign f c i| ≤ ε := by
  have unique (c) : ∃ j, (fun i => (k c i : ℝ)) = choice j := by
    have hm : η c < 1 * (1 - ∑ _ : F, ε) := by
      rw [sum_const, card_univ, nsmul_eq_mul]
      linarith [ht c]
    have he := abs_le.mp (hs c)
    exact integer_choice (hn c)
      ((packing_margin (ρ' := η c) zero_lt_one (hb c) (by linarith) hm).2 (by linarith) hm)
  choose f hf using unique
  refine ⟨f, fun c i => ?_⟩
  have h := hb c i
  rw [show (k c i : ℝ) = choice (f c) i from congrFun (hf c) i] at h
  by_cases hi : f c = i <;> simpa [assign, choice, hi] using h

/-- Covering rows need only the lower side. -/
theorem rounded_cover (R : Finset J) {x : J → ℝ} {k : J → ℤ} {η ε : ℝ}
    (hx : ∀ j ∈ R, |x j - (k j : ℝ)| ≤ ε)
    (h : 1 - η ≤ ∑ j ∈ R, x j) (ht : η + R.card * ε < 1) :
    1 ≤ ∑ j ∈ R, k j := by
  have hu := sum_le_sum (s := R) fun j hj => sub_le_iff_le_add'.mp (abs_le.mp (hx j hj)).2
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, ← Int.cast_sum] at hu
  have hpos : (0 : ℝ) < (↑(∑ j ∈ R, k j) : ℝ) := by linarith
  have hi : (0 : ℤ) < ∑ j ∈ R, k j := by exact_mod_cast hpos
  omega

theorem rounded_implication {x y η ε : ℝ} {j k : ℤ} (hx : |x - (j : ℝ)| ≤ ε)
    (hy : |y - (k : ℝ)| ≤ ε) (h : x ≤ y + η) (ht : η + 2 * ε < 1) : j ≤ k := by
  have hr : (j : ℝ) < k + 1 := by linarith [(abs_le.mp hx).1, (abs_le.mp hy).2]
  have hi : j < k + 1 := by exact_mod_cast hr
  omega

variable {R : Type*} [Fintype R] [Nonempty R] [Fintype J]

/-- Effective weights are maxima of affine lower bounds. A sum weight has
one affine row. In the max form each nonconstant row uses just one selector.
The customer factor may be incorporated into every row. -/
def weight (κ : R → ℝ) (A : R → J → ℝ) (z : J → ℝ) : ℝ :=
  univ.sup' univ_nonempty fun r => κ r + value (A r) z

theorem weight_le {κ : R → ℝ} {A : R → J → ℝ} {z : J → ℝ} {t : ℝ} :
    weight κ A z ≤ t ↔ ∀ r, κ r + value (A r) z ≤ t := by
  simp [weight, sup'_le_iff]

theorem weight_mono (κ : R → ℝ) {A : R → J → ℝ} (ha : ∀ r j, 0 ≤ A r j) :
    Monotone (weight κ A) := by
  intro x y hxy
  refine weight_le.mpr fun r => le_trans ?_ (weight_le.mp (le_refl (weight κ A y)) r)
  exact add_le_add_right (sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hxy j) (ha r j)) _

/-- Allowances may depend on the row and the selector. -/
theorem weight_allowance {κ η : R → ℝ} {A : R → J → ℝ} {x z ε : J → ℝ} {u e : ℝ}
    (hx : ∀ j, |x j - z j| ≤ ε j) (h : ∀ r, κ r + value (A r) x ≤ u + η r)
    (he : ∀ r, η r + ∑ j, |A r j| * ε j ≤ e) : weight κ A z - e ≤ u := by
  rw [sub_le_iff_le_add, weight_le]
  intro r
  linarith only [h r, he r, (abs_le.mp (value_error (A r) hx)).1]

end Rounding

/-- The complete single-source reduction including auxiliary completion
and an optional ordering of the facilities. The scenario family can be
arbitrary and finite. The weight rows enter through their attained minima. -/
theorem single_source_rows [Fintype C] [Nonempty C] [Fintype D]
    {Z : Type*} [Preorder Z] {K : ℕ} (tight : C → Option (Fin K) → Bool)
    {a : C → D → ℝ} {L U : D → ℝ} (ha : ∀ c d, a c d ∈ Set.Icc (L d) (U d))
    (q : C → ℝ) (Q : ℝ) (chain : Bool) (d : D) (scenarios : Finset Z)
    {W : Z → C → Set ℝ} {w : Z → C → ℝ}
    (hw : ∀ z c, 0 ≤ w z c) (hW : ∀ z c, IsLeast (W z c) (w z c)) (hmono : Monotone w)
    (r : ℝ) :
    (∃ z ∈ scenarios, ∃ (f : C → Fin K) (y : Fin K → D → ℝ) (v : C → ℝ),
      Capacity q Q (assign f) ∧ (∀ k j, y k j ∈ Set.Icc (L j) (U j)) ∧
      (chain = true → Antitone (fun k => y k d)) ∧
      Auxiliary true tight (W z) a L U y (assign f) v ∧ ∑ c, v c ≤ r) ↔
    (∃ p, Minimal (· ∈ scenarios) p ∧ ∃ f : C → Fin K,
      Capacity q Q (assign f) ∧ partitionCost a (w p) f ≤ r) := by
  rw [← single_source a ha q Q scenarios w hw hmono]
  constructor
  · rintro ⟨z, hz, f, y, v, hq, hy, _, haux, hr⟩
    have hm := lower_model true tight (hw z) (hW z) ha hy (assign_simplex f).1
      (fun _ => ⟨f, rfl⟩)
    exact ⟨z, hz, f, y, hq, hy, (hm.2 ⟨v, haux, rfl⟩).trans hr⟩
  · rintro ⟨z, hz, f, y, hq, hy, hr⟩
    obtain ⟨π, hord, _, hc, he, hf⟩ := order_facilities a (w z) (assign f) y d q Q
    rw [hf f rfl] at hc he
    have hy' (k j) : (y ∘ π) k j ∈ Set.Icc (L j) (U j) := hy (π k) j
    obtain ⟨v, haux, hv⟩ := (lower_model true tight (hw z) (hW z) ha hy'
      (assign_simplex (π.symm ∘ f)).1 (fun _ => ⟨_, rfl⟩)).1
    exact ⟨z, hz, _, _, v, hc.mpr hq, hy', fun _ => hord, haux, hv.trans_le (he.trans_le hr)⟩

namespace Scenario

variable [Fintype J] [DecidableEq J]

/-- A scenario pattern is a set of selected bits. -/
def Closed (imp : J → J → Prop) (s : Finset J) : Prop :=
  ∀ i ∈ s, ∀ j, imp i j → j ∈ s

def Hits (rows : Finset (Finset J)) (s : Finset J) : Prop :=
  ∀ R ∈ rows, ∃ i ∈ R, i ∈ s

/-- The least superset respecting all implications. -/
def closure (imp : J → J → Prop) (s : Finset J) : Finset J := by
  classical
  exact univ.filter fun j => ∀ t, s ⊆ t → Closed imp t → j ∈ t

variable {imp : J → J → Prop} {rows : Finset (Finset J)} {pick : Finset J → Finset J}

private theorem closure_spec (imp : J → J → Prop) (s : Finset J) :
    Closed imp (closure imp s) ∧ s ⊆ closure imp s ∧
    ∀ t, s ⊆ t → Closed imp t → closure imp s ⊆ t := by
  classical
  unfold closure
  refine ⟨?_, ?_, ?_⟩
  · intro i hi j hij
    exact mem_filter.mpr ⟨mem_univ _, fun t hst ht =>
      ht i ((mem_filter.mp hi).2 t hst ht) j hij⟩
  · exact fun i hi => mem_filter.mpr ⟨mem_univ _, fun _ hst _ => hst hi⟩
  · exact fun t hst ht _ hi => (mem_filter.mp hi).2 t hst ht

/-- A branch chooses a bit in one uncovered row and then closes under
all implications. The rule choosing that row can depend on the pattern. -/
inductive Leaf (imp : J → J → Prop) (rows : Finset (Finset J)) (pick : Finset J → Finset J) :
    Finset J → Finset J → Prop where
  | done {s} (hits : Hits rows s) : Leaf imp rows pick s s
  | step {s t i} (missing : ¬ Hits rows s) (chosen : i ∈ pick s)
      (child : Leaf imp rows pick (closure imp (insert i s)) t) : Leaf imp rows pick s t

private theorem Leaf.valid {s t : Finset J} (h : Leaf imp rows pick s t)
    (hs : Closed imp s) : Closed imp t ∧ Hits rows t := by
  induction h with
  | done hits => exact ⟨hs, hits⟩
  | step _ _ _ ih => exact ih (closure_spec _ _).1

private theorem below
    (hpick : ∀ s, ¬ Hits rows s → pick s ∈ rows ∧ Disjoint (pick s) s)
    {p : Finset J} (h : Closed imp p ∧ Hits rows p) (s : Finset J) (hs : s ⊆ p) :
    ∃ t, Leaf imp rows pick s t ∧ t ⊆ p := by
  by_cases done : Hits rows s
  · exact ⟨s, Leaf.done done, hs⟩
  obtain ⟨hr, dis⟩ := hpick s done
  obtain ⟨i, hi, hip⟩ := h.2 (pick s) hr
  obtain ⟨_, lift, least⟩ := closure_spec imp (insert i s)
  have hsub := least p (insert_subset hip hs) h.1
  have hlt : s.card < (closure imp (insert i s)).card :=
    lt_of_lt_of_le (card_lt_card (ssubset_insert (disjoint_left.mp dis hi))) (card_le_card lift)
  obtain ⟨t, ht, htp⟩ := below hpick h _ hsub
  exact ⟨t, Leaf.step done hi ht, htp⟩
termination_by p.card - s.card
decreasing_by
  have := card_le_card hsub
  omega

/-- Removing strict supersets from the leaves keeps exactly the minimal
feasible patterns. No upward closure of feasibility is needed. -/
theorem minimal_leaf_iff
    (hpick : ∀ s, ¬ Hits rows s → pick s ∈ rows ∧ Disjoint (pick s) s) (p : Finset J) :
    Minimal (Leaf imp rows pick ∅) p ↔ Minimal (fun t => Closed imp t ∧ Hits rows t) p := by
  have valid {t} (h : Leaf imp rows pick ∅ t) := h.valid (by simp [Closed])
  constructor
  · intro h
    refine ⟨valid h.1, ?_⟩
    intro t ht htp
    obtain ⟨s, hs, hst⟩ := below hpick ht ∅ (empty_subset _)
    exact (h.2 hs (hst.trans htp)).trans hst
  · intro h
    obtain ⟨s, hs, hsp⟩ := below hpick h.1 ∅ (empty_subset _)
    have he := Subset.antisymm hsp (h.2 (valid hs) hsp)
    exact ⟨he ▸ hs, fun _ ht htp => h.2 (valid ht) htp⟩

end Scenario

section Summation

open Minlp.PartitionDP

/-- Round the sums in any binary tree whose leaves are the indicated terms.
At a branch, retaining a smaller nonnegative value also permits a minimum
over alternatives at that state. -/
inductive Accumulated (u : ℝ) (v : J → ℝ) : Finset J → ℝ → Prop where
  | empty : Accumulated u v ∅ 0
  | single (i : J) : Accumulated u v {i} (v i)
  | merge [DecidableEq J] {s t : Finset J} {x y z : ℝ}
      (hs : s.Nonempty) (ht : t.Nonempty) (hd : Disjoint s t)
      (left : Accumulated u v s x) (right : Accumulated u v t y)
      (hz : 0 ≤ z) (hr : (1 - u) * z ≤ x + y) : Accumulated u v (s ∪ t) z

/-- Depth depends on the number of terms in the sum, regardless of the
number of alternatives tested at a minimum. -/
theorem Accumulated.evaluation {u z : ℝ} {r : ℕ} {v x : J → ℝ} {s : Finset J}
    (h : Accumulated u v s z) (hev : ∀ j ∈ s, Evaluation u r (x j) (v j)) :
    Evaluation u (r + s.card) (∑ j ∈ s, x j) z := by
  induction h with
  | empty =>
    have h0 := Evaluation.product (u := u) (a := 0) (b := 0) (c := 0) (d := 0)
      ⟨le_rfl, le_rfl⟩ ⟨le_rfl, le_rfl⟩
    rw [zero_mul] at h0
    rw [sum_empty]
    exact h0.extend (Nat.zero_le _)
  | single i =>
    rw [sum_singleton]
    exact (hev i (mem_singleton_self _)).extend (Nat.le_add_right _ _)
  | @merge _ s t _ _ _ hs ht hd _ _ hz hr ihl ihr =>
    rw [sum_union hd, card_union_of_disjoint hd]
    have ls := card_pos.mpr hs
    have lt := card_pos.mpr ht
    let k := r + s.card + t.card - 1
    have hl := ihl fun i hi => hev i (mem_union_left _ hi)
    have hr' := ihr fun i hi => hev i (mem_union_right _ hi)
    have sum := (hl.extend (r := k) (by unfold k; omega)).add
      (hr'.extend (by unfold k; omega))
    exact (sum.round hz hr).extend (by unfold k; omega)

variable [Fintype C] [Nonempty C] [Fintype D] [Fintype F] [DecidableEq F]

/-- For a fixed assignment, use its exact minimizing grid sites as the
comparison path through the coordinate minima. There is at most one
product rounding, followed by sums over customers, axes and facilities. -/
theorem partition_depth (a : C → D → ℝ) {w : C → ℝ} (hw : ∀ c, 0 ≤ w c)
    (f : C → F) {u score : ℝ} {best : F → D → ℝ} {total : F → ℝ}
    (hcoord : ∀ k d j, ∃ (v : C → ℝ) (z : ℝ),
      (∀ c, Evaluation u 1 (w c * assign f c k * |a j d - a c d|) (v c)) ∧
      Accumulated u v univ z ∧ 0 ≤ best k d ∧ best k d ≤ z)
    (hblock : ∀ k, Accumulated u (best k) univ (total k))
    (hscore : Accumulated u total univ score) :
    Evaluation u (1 + Fintype.card C + Fintype.card D + Fintype.card F)
      (partitionCost a w f) score := by
  obtain ⟨y, hg, he⟩ := reduced_attained a hw (assign_simplex f).1
  have hk (k) : Evaluation u (1 + Fintype.card C + Fintype.card D)
      (∑ c, w c * assign f c k * distance (a c) (y k)) (total k) := by
    simp_rw [distance, mul_sum]
    rw [sum_comm]
    have hd (d) : Evaluation u (1 + Fintype.card C)
        (∑ c, w c * assign f c k * |y k d - a c d|) (best k d) := by
      obtain ⟨j, hj⟩ := hg k d
      obtain ⟨v, z, hv, hz, hpos, hbest⟩ := hcoord k d j
      simp_rw [hj]
      simpa only [card_univ] using (hz.evaluation fun c _ => hv c).select hpos hbest
    simpa only [card_univ] using (hblock k).evaluation fun d _ => hd d
  rw [partitionCost, he, splitCost, sum_comm]
  simpa only [card_univ] using hscore.evaluation fun k _ => hk k

end Summation

/-- The dense computation uses one term for each axis, subset, candidate
customer and customer in the full mask. Count mask entries and the two
passes over anchored candidates separately. -/
theorem dense_work_count [LinearOrder C] (U : Finset C) (h : U.Nonempty)
    (m K : ℕ) (hK : 2 ≤ K) :
    (∑ _ ∈ U.powerset, ∑ _ ∈ range m, ∑ _ ∈ U, ∑ _ ∈ U, 1) +
      (∑ _ ∈ U.powerset, ∑ _ ∈ U, 1) + 2 * PartitionDP.work U K =
    m * U.card ^ 2 * 2 ^ U.card + U.card * 2 ^ U.card +
      2 * ((K - 2) * ((3 ^ U.card - 1) / 2) + 2 ^ (U.card - 1)) := by
  rw [PartitionDP.work_count h K hK]
  simp only [sum_const, card_powerset, card_range, smul_eq_mul]
  ring

namespace TwoFacilities

/-- Fill in increasing order of the unit price difference, with arbitrary
tie breaking. A price at the final unit certifies the order. -/
private theorem fill (q c : C → ℝ) (hq : ∀ i, 0 ≤ q i) (s : Finset C)
    (a T : ℝ) (ha : ∀ i ∈ s, a ≤ c i) (ht : 0 ≤ T) (hs : T ≤ ∑ i ∈ s, q i) :
    ∃ (r : ℝ) (x : C → ℝ), a ≤ r ∧ (∑ i ∈ s, x i) = T ∧
      ∀ i ∈ s, x i ∈ Set.Icc (0 : ℝ) (q i) ∧
        (c i < r → x i = q i) ∧ (r < c i → x i = 0) := by
  classical
  induction s using Finset.strongInductionOn generalizing a T with
  | _ s ih =>
    by_cases h : s.Nonempty
    · obtain ⟨j, hj, best⟩ := s.exists_min_image c h
      rcases le_or_gt T (q j) with stop | more
      · refine ⟨c j, fun i => if j = i then T else 0, ha j hj, by simp [hj], ?_⟩
        intro i hi
        by_cases he : j = i
        · subst i
          simp [ht, stop]
        · simp [he, hq, (best i hi).not_gt]
      · have hlo : T - q j ≤ ∑ i ∈ s.erase j, q i := by
          rw [← sum_erase_add s q hj] at hs
          linarith
        obtain ⟨r, y, hr, hy, hsol⟩ := ih (s.erase j) (erase_ssubset hj)
          (c j) (T - q j) (fun i hi => best i (mem_erase.mp hi).2) (sub_nonneg.mpr more.le) hlo
        refine ⟨r, Function.update y j (q j), (ha j hj).trans hr, ?_, ?_⟩
        · rw [← sum_erase_add _ _ hj, sum_update_of_notMem (notMem_erase _ _),
            Function.update_self, hy, sub_add_cancel]
        · intro i hi
          by_cases he : i = j
          · subst i
            simp [hq, hr.not_gt]
          · rw [Function.update_of_ne he]
            exact hsol i (mem_erase.mpr ⟨he, hi⟩)
    · rw [not_nonempty_iff_eq_empty.mp h, sum_empty] at hs
      exact ⟨a, 0, le_rfl, by simp [hs.antisymm ht], fun _ hi => (h ⟨_, hi⟩).elim⟩

variable [Fintype C]

/-- Send x to the first facility and the remainder to the second. -/
def Feasible (q : C → ℝ) (Q : ℝ) (x : C → ℝ) : Prop :=
  (∀ i, x i ∈ Set.Icc (0 : ℝ) (q i)) ∧ (∑ i, x i) ≤ Q ∧ (∑ i, (q i - x i)) ≤ Q

/-- A dummy customer of zero price difference represents unused capacity.
The ordered allocation then minimizes transportation cost for two sites,
even when some price differences vanish. -/
theorem optimal (q a b : C → ℝ) (Q : ℝ) (hq : ∀ i, 0 ≤ q i) (hQ : (∑ i, q i) ≤ 2 * Q) :
    ∃ x, Feasible q Q x ∧
      (∀ i j, a i - b i < a j - b j → 0 < x j → x i = q i) ∧
      ∀ y, Feasible q Q y →
        (∑ i, (a i * x i + b i * (q i - x i))) ≤ ∑ i, (a i * y i + b i * (q i - y i)) := by
  let c : Option C → ℝ := fun i => i.elim 0 (fun j => a j - b j)
  let d : Option C → ℝ := fun i => i.elim (2 * Q - ∑ j, q j) q
  have hd : ∀ i, 0 ≤ d i
    | none => sub_nonneg.mpr hQ
    | some i => hq i
  have hpos : 0 ≤ Q := by linarith [sum_nonneg (s := univ) fun i _ => hq i]
  have ht : Q ≤ ∑ i, d i := by
    simp only [Fintype.sum_option, d, Option.elim_none, Option.elim_some, sub_add_cancel]
    linarith
  obtain ⟨i, _, hi⟩ := univ.exists_min_image c univ_nonempty
  obtain ⟨r, z, _, hz, hr⟩ := fill d c hd univ (c i) Q hi hpos ht
  let x := fun j => z (some j)
  have hs : z none + ∑ j, x j = Q := by rw [← hz, Fintype.sum_option]
  have h₀ : z none ∈ Set.Icc (0 : ℝ) (2 * Q - ∑ j, q j) := (hr none (mem_univ _)).1
  refine ⟨x, ⟨fun j => (hr (some j) (mem_univ _)).1, by linarith [h₀.1],
    by rw [sum_sub_distrib]; linarith [h₀.2]⟩, ?_, ?_⟩
  · intro j k hjk hk
    have hkr : a k - b k ≤ r :=
      le_of_not_gt fun h => hk.ne' ((hr (some k) (mem_univ _)).2.2 h)
    exact (hr (some j) (mem_univ _)).2.1 (hjk.trans_le hkr)
  · rintro y ⟨hy, hy₁, hy₂⟩
    let w : Option C → ℝ := fun j => j.elim (Q - ∑ k, y k) y
    have hw : ∀ j, w j ∈ Set.Icc (0 : ℝ) (d j)
      | some j => hy j
      | none => by
        rw [sum_sub_distrib] at hy₂
        exact ⟨sub_nonneg.mpr hy₁, by change Q - _ ≤ 2 * Q - _; linarith⟩
    have cmp (j : Option C) : (c j - r) * z j ≤ (c j - r) * w j := by
      rcases lt_trichotomy (c j) r with h | h | h
      · rw [(hr j (mem_univ _)).2.1 h]
        exact mul_le_mul_of_nonpos_left (hw j).2 (sub_nonpos.mpr h.le)
      · simp [h]
      · rw [(hr j (mem_univ _)).2.2 h]
        exact mul_le_mul_of_nonneg_left (hw j).1 (sub_nonneg.mpr h.le)
    have hcost := sum_le_sum (s := univ) fun j _ => cmp j
    simp only [sub_mul, sum_sub_distrib, ← mul_sum, hz] at hcost
    have hsum : ∑ j, w j = Q := by simp [Fintype.sum_option, w]
    rw [hsum, sub_le_sub_iff_right, Fintype.sum_option, Fintype.sum_option] at hcost
    simp only [c, w, Option.elim_none, Option.elim_some, zero_mul, zero_add,
      sub_mul, sum_sub_distrib] at hcost
    simp only [x, mul_sub, sum_add_distrib, sum_sub_distrib]
    linarith only [hcost]

end TwoFacilities

end Minlp.LocationAllocation
