module

public import Minlp.PartitionPatternsLP
public import Minlp.ConditionalService
public import Mathlib.Analysis.Convex.Combination

@[expose] public section

/-!
# Pricing and cover search for shared-service stations

For `report/topics/shared-service-models/method.tex`. A pricing tree accounts for
all the subsets below a threshold. A cover tree accounts for the listed choices
by branching on uncovered items. Both trees may use the final objective as a
cutoff since every earlier incumbent was at least as expensive.
-/

noncomputable section
namespace Minlp.StationPatterns

open Finset
open scoped Classical

variable {I M J : Type*}

section Pricing

variable (j : Station I M) (k : M) (π : I → ℝ) (θ : ℝ) (T : Set (Pattern I M))

def reduced (p : Pattern I M) : ℝ := j.value p - ∑ i ∈ p.1, π i

/-- The two sets at a node are the included and undecided items.
A threshold search lists qualifying leaves. For pricing, an empty output
list and a cutoff at the candidate price certify a lower bound. -/
inductive Listing : Finset I → Finset I → Prop
  | leaf {S} (add : j.allowed (S, some k) → reduced j π (S, some k) < θ →
      (S, some k) ∈ T) : Listing S ∅
  | pole {S R} (full : (j.mode k).K * (j.mode k).α ≤ j.load S) : Listing S R
  | prune {S R A g} (support : ∀ D, 0 ≤ D → D < (j.mode k).K * (j.mode k).α →
      A + g * D ≤ j.F * response ((j.mode k).K * (j.mode k).α) (j.mode k).c j.ℓ D)
      (cut : θ ≤ (j.mode k).b + (∑ i ∈ S, (j.a i - π i)) + A + g * j.load S +
        ∑ i ∈ R, min 0 (j.a i - π i + g * j.d i)) : Listing S R
  | split {S R} (i : I) (skip : Listing S R) (take : Listing (insert i S) R) :
      Listing S (insert i R)

variable {j k π θ T}

theorem Listing.complete {S R : Finset I} (tree : Listing j k π θ T S R)
    {W : Finset I} (hd : Disjoint S W) (sub : W ⊆ R)
    (ok : j.allowed (S ∪ W, some k)) (low : reduced j π (S ∪ W, some k) < θ) :
    (S ∪ W, some k) ∈ T := by
  induction tree generalizing W with
  | leaf add =>
    rw [subset_empty.mp sub, union_empty] at ok low ⊢
    exact add ok low
  | @pole S _ full =>
    have le : j.load S ≤ j.load (S ∪ W) :=
      sum_le_sum_of_subset_of_nonneg subset_union_left
      (fun i _ _ => (j.dpos i).le)
    exact (ok.1.not_ge (full.trans le)).elim
  | prune support cut =>
    exact (low.not_ge (cut.trans (pricing j k π hd sub support ok))).elim
  | @split S R i _ _ skip take =>
    by_cases hi : i ∈ W
    · have eq : insert i S ∪ W.erase i = S ∪ W := by
        rw [insert_union, ← union_insert, insert_erase hi]
      rw [← eq] at ok low ⊢
      apply take _ _ ok low
      · exact disjoint_insert_left.mpr ⟨notMem_erase _ _, hd.mono_right (erase_subset _ _)⟩
      · intro x hx
        exact (mem_insert.mp (sub (mem_of_mem_erase hx))).resolve_left (ne_of_mem_erase hx)
    apply skip hd _ ok low
    intro x hx
    exact (mem_insert.mp (sub hx)).resolve_left fun e => hi (e ▸ hx)

/-- A full search at each mode and a check of the closed pattern suffice.
Empty open modes participate even if their fee is negative. -/
theorem listed [Fintype I]
    (trees : ∀ m, Listing j m π θ T ∅ univ)
    (closed : reduced j π (∅, none) < θ → (∅, none) ∈ T)
    (p : Pattern I M) (ok : j.allowed p) (low : reduced j π p < θ) : p ∈ T := by
  obtain ⟨S, _ | m⟩ := p
  · change S = ∅ at ok
    subst S
    exact closed low
  simpa only [empty_union] using (trees m).complete (W := S) (by simp)
    (subset_univ S) (by simpa only [empty_union] using ok) (by simpa only [empty_union] using low)

theorem priced [Fintype I]
    (trees : ∀ m, Listing j m π θ ∅ ∅ univ)
    (closed : θ ≤ reduced j π (∅, none)) (p : Pattern I M) (ok : j.allowed p) :
    θ ≤ reduced j π p := by
  by_contra! low
  exact listed trees (fun h => (h.not_ge closed).elim) p ok low

end Pricing

section Cover

variable [Fintype I] [Fintype J]
variable (a : J → Station I M) (c₀ : ℝ) (π : I → ℝ) (μ : J → ℝ) (U : ℝ)

/-- A completed cover search. Only the used stations in the partial
assignment are fixed. At a leaf, each unused station must have an empty
pattern, and independent comparisons select its cheapest one. -/
inductive Search : (J → Set (Pattern I M)) → Finset J → Choice I M J → Prop
  | prune {T B p}
      (cut : U ≤ bound c₀ π μ + ∑ j ∈ B, (reduced (a j) π (p j) - μ j)) :
      Search T B p
  | remove {T B p i j}
      (forced : ∀ q ∈ T j, i ∈ q.1)
      (next : Search (fun k => {q ∈ T k | k = j ∨ i ∉ q.1}) B p) :
      Search T B p
  | split {T B p} (i : I) (new : ∀ j ∈ B, i ∉ (p j).1)
      (next : ∀ k ∉ B, ∀ q ∈ T k, i ∈ q.1 →
        (∀ j ∈ B, Disjoint q.1 (p j).1) →
        Search T (insert k B) (Function.update p k q)) :
      Search T B p
  | missing {T B p} (all : ∀ i, ∃ j ∈ B, i ∈ (p j).1) (k : J) (unused : k ∉ B)
      (none : ∀ q ∈ T k, q.1 ≠ ∅) : Search T B p
  | finish {T B p} (all : ∀ i, ∃ j ∈ B, i ∈ (p j).1) (q : Choice I M J)
      (same : ∀ j ∈ B, q j = p j)
      (empty : ∀ j ∉ B, q j ∈ T j ∧ (q j).1 = ∅ ∧
        ∀ r ∈ T j, r.1 = ∅ → (a j).value (q j) ≤ (a j).value r)
      (cut : U ≤ total a c₀ q) : Search T B p

variable {a c₀ π μ U}

omit [Fintype I] [Fintype J] in
private theorem unused_empty {B : Finset J} {p x : Choice I M J}
    (cover : Covers (fun j => (x j).1)) (same : ∀ j ∈ B, x j = p j)
    (all : ∀ i, ∃ j ∈ B, i ∈ (p j).1) {k : J} (out : k ∉ B) : (x k).1 = ∅ := by
  apply eq_empty_of_forall_notMem
  intro i hi
  obtain ⟨j,hj,h⟩ := all i
  rw [← same j hj] at h
  exact out ((cover i).unique h hi ▸ hj)

/-- No listed completion improves on the final incumbent. -/
theorem Search.lower {T : J → Set (Pattern I M)} {B : Finset J} {p : Choice I M J}
    (tree : Search a c₀ π μ U T B p)
    (prices : ∀ j q, (a j).allowed q → μ j ≤ reduced (a j) π q)
    (x : Choice I M J) (hx : admissible a x) (listed : ∀ j, x j ∈ T j)
    (same : ∀ j ∈ B, x j = p j) : U ≤ total a c₀ x := by
  induction tree with
  | @prune T B p cut =>
    refine cut.trans (le_trans ?_ (partial_bound hx.1 c₀ π μ (fun j => (a j).value (x j))
      (fun j => sub_nonneg.mpr (prices j _ (hx.2 j))) B))
    refine add_le_add le_rfl (sum_le_sum fun j hj => ?_)
    simp only [excess, reduced, same j hj, le_refl]
  | remove needed _ ih =>
    apply ih _ same
    intro k
    exact ⟨listed k, or_iff_not_imp_left.mpr (forced hx.1 listed needed)⟩
  | @split T B p i new _ ih =>
    obtain ⟨k,hk,hin,disj⟩ := compatible hx.1 (T := B) (i := i)
      (fun j hj => by rw [same j hj]; exact new j hj)
    apply ih k hk (x k) (listed k) hin (fun j hj => by rw [← same j hj]; exact disj j hj)
      listed
    intro j hj
    rcases mem_insert.mp hj with rfl | old
    · simp
    rw [Function.update_of_ne (show j ≠ k from fun e => hk (e ▸ old))]
    exact same j old
  | missing all k unused none =>
    exact (none _ (listed k) (unused_empty hx.1 same all unused)).elim
  | @finish T B p all q fixed empty cut =>
    refine cut.trans (add_le_add le_rfl (sum_le_sum fun j _ => ?_))
    by_cases hj : j ∈ B
    · rw [fixed j hj, same j hj]
    exact (empty j hj).2.2 _ (listed j) (unused_empty hx.1 same all hj)

/-- The two sets of pricing trees and the cover tree together certify an
attained optimum. Station prices can be any certified lower bounds. -/
theorem search_certificate (a : J → Station I M) (c₀ U : ℝ) (π : I → ℝ) (μ : J → ℝ)
    (T : J → Set (Pattern I M)) (q : Choice I M J)
    (priceTrees : ∀ j k, Listing (a j) k π (μ j) ∅ ∅ univ)
    (priceClosed : ∀ j, μ j ≤ reduced (a j) π (∅, none))
    (listTrees : ∀ j k, Listing (a j) k π (μ j + (U - bound c₀ π μ)) (T j) ∅ univ)
    (listClosed : ∀ j, reduced (a j) π (∅, none) < μ j + (U - bound c₀ π μ) →
      (∅, none) ∈ T j)
    (hq : admissible a q) (hu : total a c₀ q ≤ U)
    (cover : Search a c₀ π μ (total a c₀ q) T ∅ (fun _ => (∅, none))) :
    (∃ t s, feasible a q t s ∧ objective a c₀ q s = total a c₀ q) ∧
    ∀ p t s, feasible a p t s → total a c₀ q ≤ objective a c₀ p s := by
  have prices := fun j => priced (priceTrees j) (priceClosed j)
  refine certificate a c₀ U π μ T q prices ?_ hq hu ?_
  · intro j p ok low
    exact listed (listTrees j) (listClosed j) p ok (sub_lt_iff_lt_add'.mp low)
  intro p ok mem
  exact cover.lower prices p ok mem (by simp)

end Cover

section Master

open PartitionPatterns
variable {C : Type*} (items : C → Finset I) (owner : C → J) (cost : C → ℝ)

/-- Each column belongs to one station, including an empty pattern. -/
def column (c : C) : Finset (I ⊕ J) :=
  insert (.inr (owner c)) ((items c).image Sum.inl)

private theorem sum_column (w : I ⊕ J → ℝ) (c : C) :
    (∑ i ∈ column items owner c, w i) = w (.inr (owner c)) + ∑ i ∈ items c, w (.inl i) := by
  rw [column, sum_insert (by simp), sum_image (fun _ _ _ _ e => Sum.inl.inj e)]

variable [Fintype C] [Fintype I] [Fintype J]

omit [Fintype I] [Fintype J] in
theorem master_rows (p : C → ℝ) :
    Fractional (column items owner) p ↔ (∀ c, 0 ≤ p c) ∧
      (∀ i, (∑ c with i ∈ items c, p c) = 1) ∧
      ∀ j, (∑ c with owner c = j, p c) = 1 := by
  simp [Fractional, Sum.forall, column, eq_comm]

/-- A feasible pattern master has a minimum. Its value equals the largest
Lagrangian bound with the true station minima at the chosen item prices. -/
theorem station_master (c₀ : ℝ) (feas : ∃ p, Fractional (column items owner) p) :
    ∃ p, Fractional (column items owner) p ∧
      (∀ q, Fractional (column items owner) q →
        (∑ c, p c * cost c) ≤ ∑ c, q c * cost c) ∧
      IsGreatest {v | ∃ π : I → ℝ, ∃ μ : J → ℝ, v = bound c₀ π μ ∧
        ∀ j, IsLeast {r | ∃ c, owner c = j ∧ r = cost c - ∑ i ∈ items c, π i} (μ j)}
        (c₀ + ∑ c, p c * cost c) := by
  let s := column items owner
  have ne (c : C) : (s c).Nonempty := insert_nonempty _ _
  obtain ⟨m, hm⟩ := shares_exist s cost feas
  obtain ⟨p,hp,opt,maximal⟩ := master s cost ne feas hm
  have weak (π : I → ℝ) (μ : J → ℝ)
      (dual : ∀ c, μ (owner c) ≤ cost c - ∑ i ∈ items c, π i) :
      bound c₀ π μ ≤ c₀ + ∑ c, p c * cost c := by
    have h := fractional_bound (sets := s) (Sum.elim π μ) cost p hp.1 hp.2 (by
      intro c
      rw [sum_column]
      exact le_sub_iff_add_le.mp (dual c))
    rw [Fintype.sum_sum_type] at h
    rw [bound,add_assoc]
    exact add_le_add le_rfl h
  refine ⟨p,hp,opt,?_,?_⟩
  · obtain ⟨x,eq⟩ := maximal.1
    let w := fun i => x i + m x i
    let π := fun i => w (.inl i)
    have best (j : J) : ∃ c, owner c = j ∧
        ∀ b, owner b = j → cost c - (∑ i ∈ items c, π i) ≤ cost b - ∑ i ∈ items b, π i := by
      have nonempty : (univ.filter (fun c => owner c = j)).Nonempty := by
        by_contra h
        have bad := ((master_rows items owner p).mp hp).2.2 j
        simp [not_nonempty_iff_eq_empty.mp h] at bad
      obtain ⟨c,hc,h⟩ := exists_min_image _ (fun c => cost c - ∑ i ∈ items c, π i) nonempty
      exact ⟨c,(mem_filter.mp hc).2,fun b hb => h b (mem_filter.mpr ⟨mem_univ _,hb⟩)⟩
    choose c hc least using best
    let μ := fun j => cost (c j) - ∑ i ∈ items (c j), π i
    refine ⟨π,μ,le_antisymm ?_ (weak π μ (fun b => least _ b rfl)),fun j =>
      ⟨⟨c j,hc j,rfl⟩,?_⟩⟩
    · change (∑ i, w i) = _ at eq
      rw [← eq,Fintype.sum_sum_type,bound,add_assoc]
      refine add_le_add le_rfl (add_le_add le_rfl (sum_le_sum fun j _ => ?_))
      have h : (∑ i ∈ s (c j), w i) ≤ cost (c j) :=
        corrected_column (ne _) x (m x) _ fun i hi => (hm x i).2 ⟨c j,hi,rfl⟩
      rw [sum_column, hc] at h
      exact le_sub_iff_add_le.mpr h
    rintro _ ⟨b,hb,rfl⟩
    exact least j b hb
  rintro _ ⟨π,μ,rfl,prices⟩
  exact weak π μ (fun c => (prices _).2 ⟨c,rfl,rfl⟩)

/-- The item marginals of a fractional master obey the assignment
equalities. Each station average belongs to its own hull, and the same
weights preserve its load inequality. -/
theorem master_projection {E : Type*} [AddCommGroup E] [Module ℝ E]
    {p : C → ℝ} (hp : Fractional (column items owner) p)
    (X : J → Set E) (z : C → E) (hz : ∀ c, z c ∈ X (owner c))
    (d : I → J → ℝ) (supply : C → ℝ)
    (load : ∀ c, (∑ i ∈ items c, d i (owner c)) ≤ supply c) :
    let x := fun i j => ∑ c with owner c = j, if i ∈ items c then p c else 0
    (∀ i, ∑ j, x i j = 1) ∧ ∀ j,
      (∑ c with owner c = j, p c • z c) ∈ convexHull ℝ (X j) ∧
      (∑ i, d i j * x i j) ≤ ∑ c with owner c = j, p c * supply c := by
  obtain ⟨nn,rows,stations⟩ := (master_rows items owner p).mp hp
  intro x
  constructor
  · intro i
    unfold x
    rw [sum_fiberwise univ owner (fun c => if i ∈ items c then p c else 0),← sum_filter,rows]
  intro j
  constructor
  · refine (convex_convexHull ℝ (X j)).sum_mem (w := p) (z := z) (fun c _ => nn c) (stations j) (fun c hc => ?_)
    exact subset_convexHull ℝ _ ((mem_filter.mp hc).2 ▸ hz c)
  unfold x
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun c hc => ?_
  have le := mul_le_mul_of_nonneg_left (load c) (nn c)
  rw [(mem_filter.mp hc).2] at le
  simp only [mul_ite,mul_zero,← sum_filter,← sum_mul]
  simpa [mul_comm] using le

end Master


namespace Paid

variable {A K α c D R s T ρ E ℓ δ : ℝ}

/-- The bilinear residual contributes at most K E / c to the load allowance. -/
theorem projected_load (hK : 0 < K) (hc : 0 < c) (hE : 0 ≤ E)
    (load : D ≤ K * T + ρ) (row : (max s 0 + c) * T - α * max s 0 ≤ E) :
    D ≤ K * α * max s 0 / (c + max s 0) + (ρ + K * E / c) := by
  have pos : 0 < c + max s 0 := add_pos_of_pos_of_nonneg hc (le_max_right _ _)
  have h : T ≤ (α * max s 0 + E) / (c + max s 0) :=
    (le_div_iff₀ pos).mpr (by linarith only [row])
  have e := mul_le_mul_of_nonneg_left h hK.le
  rw [← mul_div_assoc,mul_add,← mul_assoc,add_div] at e
  have le := div_le_div_of_nonneg_left (mul_nonneg hK.le hE) hc
    (le_add_of_nonneg_right (le_max_right s (0 : ℝ)))
  linarith only [load,e,le]

/-- A direct utilization allowance avoids multiplying the row error
by a service ceiling. -/
theorem direct_load (hK : 0 < K) (load : D ≤ K * T + ρ)
    (row : T ≤ α * max s 0 / (c + max s 0) + E) :
    D ≤ K * α * max s 0 / (c + max s 0) + (ρ + K * E) := by
  have h := mul_le_mul_of_nonneg_left row hK.le
  rw [mul_add,← mul_div_assoc,← mul_assoc] at h
  linarith only [load,h]

/-- Direct allowance for the fully conditional row with general positive
parameters. Negative accepted service is clipped only in the load law. -/
theorem conditional {y t η : ℝ} (ha : 0 < α) (hc : 0 < c) (hE : 0 ≤ E)
    (hd : 0 ≤ δ) (hs : -δ ≤ s) (hy : |y - 1| ≤ η)
    (pos : 0 < c * (1 - η) - δ) (row : s * t + c * t * y - α * s * y ≤ E) :
    max t 0 ≤ α * max s 0 / (c + max s 0) + (α * η + E / (c * (1 - η) - δ)) := by
  have ne := (abs_nonneg _).trans hy
  have lo : 1 - η ≤ y := by linarith only [(abs_le.mp hy).1]
  have cy := mul_le_mul_of_nonneg_left lo hc.le
  have yp : 0 < y := pos_of_mul_pos_right (by linarith only [cy,pos,hd] : 0 < c * y) hc.le
  have le : c * (1 - η) - δ ≤ s + c * y := by linarith only [hs,cy]
  have denom := pos.trans_le le
  have bound : t ≤ (α * s * y + E) / (s + c * y) :=
    (le_div_iff₀ denom).mpr (by linarith only [row])
  rw [add_div] at bound
  have err := div_le_div_of_nonneg_left hE pos le
  have nn : 0 ≤ α * η := mul_nonneg ha.le ne
  refine max_le (bound.trans ?_) (by positivity)
  rw [← add_assoc]
  refine add_le_add ?_ err
  rcases le_total s 0 with neg | hs0
  · rw [max_eq_right neg,mul_zero,zero_div,zero_add]
    exact (div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonneg_of_nonpos ha.le neg) yp.le)
      denom.le).trans nn
  rw [max_eq_left hs0]
  have hi : y - 1 ≤ η := (abs_le.mp hy).2
  have cross := mul_le_mul_of_nonneg_left hi (sq_nonneg s)
  have big : s^2 ≤ (c + s) * (s + c * y) := by
    rw [sq]
    exact mul_le_mul (le_add_of_nonneg_left hc.le) (le_add_of_nonneg_right
      (mul_pos hc yp).le) hs0 (add_nonneg hc.le hs0)
  have den := add_pos_of_pos_of_nonneg hc hs0
  field_simp
  linarith only [cross,mul_le_mul_of_nonneg_left big ne]

def load (D R : ℝ) := max (D - R) 0

def service (A c ℓ δ D R : ℝ) :=
  if 0 < load D R then response A c (ℓ - δ) (load D R) else ℓ - δ

def minorant (A c ℓ δ R D : ℝ) := response A c ℓ (load D R) - δ

/-- At positive reduced load the service itself is positive. The zero
band admits a negative floor. Both give a bound for the priced minorant. -/
theorem service_bound (ha : 0 < A) (hc : 0 < c) (hl : 0 ≤ ℓ) (hd : 0 ≤ δ) (floor : ℓ - δ ≤ s)
    (row : D ≤ A * max s 0 / (c + max s 0) + R) :
    load D R < A ∧ minorant A c ℓ δ R D ≤ service A c ℓ δ D R ∧ service A c ℓ δ D R ≤ s := by
  have den := add_pos_of_pos_of_nonneg hc (le_max_right s 0)
  have le : load D R ≤ A * max s 0 / (c + max s 0) :=
    max_le (sub_le_iff_le_add.mpr row) (by positivity)
  have pole : load D R < A := le.trans_lt ((div_lt_iff₀ den).mpr (by
    linarith only [mul_pos ha hc]))
  refine ⟨pole,?_⟩
  unfold service minorant
  split
  next positive =>
    have prod := (le_div_iff₀ den).mp le
    have pos : 0 < max s 0 := pos_of_mul_pos_right
      ((mul_pos positive den).trans_le prod) ha.le
    have hs : 0 < s := lt_of_not_ge fun neg => pos.ne (max_eq_right neg).symm
    rw [max_eq_left hs.le] at prod
    have cap : c * load D R / (A - load D R) ≤ s :=
      (div_le_iff₀ (sub_pos.mpr pole)).mpr (by linarith only [prod])
    unfold response
    rw [← max_sub_sub_right]
    exact ⟨max_le_max le_rfl (sub_le_self _ hd),max_le floor cap⟩
  next zero =>
    have e := le_antisymm (not_lt.mp zero) (le_max_right (D-R) 0)
    refine ⟨?_,floor⟩
    simp [response,e,hl]

/-- Convexity across the zero band follows from monotonicity of the exact
service curve and convexity of the clipped load. -/
theorem minorant_convex (ha : 0 < A) (hc : 0 < c) (ℓ δ R : ℝ) :
    ConvexOn ℝ (Set.Iio (A + R)) (minorant A c ℓ δ R) := by
  have domain {x : ℝ} (h : x ∈ Set.Iio (A + R)) : load x R ∈ Set.Iio A :=
    max_lt (sub_lt_iff_lt_add.mpr h) ha
  have curve := convex_service (ℓ := ℓ) ha hc (show (0 : ℝ) < 1 from zero_lt_one)
  have mono := monotone_service (ℓ := ℓ) ha hc (show (0 : ℝ) < 1 from zero_lt_one)
  refine ⟨convex_Iio _,?_⟩
  intro x hx y hy u v hu hv sum
  have le : load (u • x + v • y) R ≤ u • load x R + v • load y R := by
    simp only [load,smul_eq_mul]
    apply max_le _ (by positivity)
    have left := mul_le_mul_of_nonneg_left (le_max_left (x-R) 0) hu
    have right := mul_le_mul_of_nonneg_left (le_max_left (y-R) 0) hv
    linarith only [left,right,congrArg (· * R) sum]
  have h := mono (domain (convex_Iio _ hx hy hu hv sum))
    (curve.1 (domain hx) (domain hy) hu hv sum) le
  have bound := h.trans (curve.2 (domain hx) (domain hy) hu hv sum)
  simp only [minorant,one_mul,smul_eq_mul] at bound ⊢
  linarith only [bound,congrArg (· * δ) sum]

variable [Fintype J]

/-- An assignment row with less than one unit of total uncertainty
certifies a unique owner after rounding. -/
theorem rounded_assignment (x z η : J → ℝ) (τ : ℝ)
    (binary : ∀ j, z j = 0 ∨ z j = 1) (moves : ∀ j, |x j - z j| ≤ η j)
    (row : |(∑ j, x j) - 1| ≤ τ) (margin : τ + ∑ j, η j < 1) :
    ∃! j, z j = 1 := by
  have d : |(∑ j, x j) - ∑ j, z j| ≤ ∑ j, η j := by
    rw [← sum_sub_distrib]
    exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => moves j)
  have hi : ∑ j, z j < 2 := by linarith only [(abs_le.mp d).1,(abs_le.mp row).2,margin]
  rcases ConditionalService.one_or_none binary hi with hz | ⟨j,hz⟩
  · have lo : 0 < ∑ j, z j := by linarith only [(abs_le.mp d).2,(abs_le.mp row).1,margin]
    simp [hz] at lo
  refine ⟨j,by simp [hz],fun k hk => ?_⟩
  by_contra ne
  simp [hz,ne] at hk

/-- Bound the positive service contribution from the evaluated objective.
Here W is the coefficient of each absolute service term in the error bound,
and C includes the remaining errors. -/
theorem cutoff_box (F W s d : J → ℝ) (c₀ B C U η : ℝ)
    (hf : ∀ j, 0 < F j) (hw : ∀ j, 0 ≤ W j) (hs : ∀ j, -d j ≤ s j)
    (hd : ∀ j, 0 ≤ d j) (coeff : ∀ j, W j ≤ η * F j) (den : η < 1)
    (below : c₀ + (∑ j, F j * s j) + B - (C + ∑ j, W j * |s j|) ≤ U) :
    (∑ j, F j * max (s j) 0) ≤
      (U - c₀ + (∑ j, F j * d j) - B + (C + ∑ j, W j * d j)) / (1 - η) := by
  have service (j) : F j * max (s j) 0 ≤ F j * s j + F j * d j := by
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left
      (max_le (le_add_of_nonneg_right (hd j)) (by linarith only [hs j])) (hf j).le
  have err (j) : W j * |s j| ≤ η * (F j * max (s j) 0) + W j * d j := by
    have ab : |s j| ≤ max (s j) 0 + d j := by
      rw [abs_le]
      constructor <;> linarith only [hs j,hd j,le_max_left (s j) 0,le_max_right (s j) 0]
    refine (mul_le_mul_of_nonneg_left ab (hw j)).trans ?_
    rw [mul_add,← mul_assoc]
    exact add_le_add (mul_le_mul_of_nonneg_right (coeff j) (le_max_right _ _)) le_rfl
  have left := sum_le_sum (s := univ) (fun j _ => service j)
  have right := sum_le_sum (s := univ) (fun j _ => err j)
  rw [sum_add_distrib] at left
  rw [sum_add_distrib,← mul_sum] at right
  exact (le_div_iff₀ (sub_pos.mpr den)).mpr (by linarith only [below,left,right])

/-- A sublevel certificate suffices for publication after clipping the lower
bound at U. The binary cost allowance and the accumulation allowance enter
once each. This also allows a closed station to cover a nonempty set. -/
theorem publish [Fintype I] (c₀ U native ω₀ : ℝ) (π : I → ℝ) (μ : J → ℝ)
    (sets : J → Finset I) (fee raw F ω v s : J → ℝ)
    (positive : ∀ j, 0 < F j)
    (cover : native < U → Covers sets)
    (rounding : native < U → ∀ j, fee j - ω j ≤ raw j)
    (floor : native < U → ∀ j, v j ≤ s j)
    (eval : native < U → c₀ - ω₀ + (∑ j, (raw j + F j * s j)) ≤ native)
    (prices : native < U → ∀ j, μ j ≤ fee j + F j * v j - ω j - ∑ i ∈ sets j, π i) :
    min (bound (c₀ - ω₀) π μ) U ≤ native := by
  rcases lt_or_ge native U with h | h
  · refine (min_le_left _ _).trans (le_trans ?_ (eval h))
    have sep (j) : μ j + (∑ i ∈ sets j, π i) ≤ raw j + F j * s j := by
      linarith only [prices h j, rounding h j,
        mul_le_mul_of_nonneg_left (floor h j) (positive j).le]
    have tot := sum_le_sum (s := univ) (fun j _ => sep j)
    rw [sum_add_distrib,(cover h).sum_eq] at tot
    rw [bound,add_assoc,add_comm (∑ i, π i)]
    exact add_le_add le_rfl tot
  exact (min_le_right _ _).trans h

end Paid

section Cone

variable {α c s t y M₀ : ℝ}

/-- Squared Euclidean norm inequality with its right-hand sign condition. -/
theorem cone (ha : 0 < α) (hc : 0 < c) (hs : 0 ≤ s) (hy : 0 ≤ y) (link : t ≤ M₀ * y) :
    let a := α * y - t
    let b := s + c * y
    let d := c * α
    capacity .perspective α c s t y ↔
      (2 * d * y)^2 + (d * a - b)^2 ≤ (d * a + b)^2 ∧ 0 ≤ d * a + b := by
  intro a b d
  have hd : 0 < d := mul_pos hc ha
  have hb : 0 ≤ b := add_nonneg hs (mul_nonneg hc.le hy)
  rw [ConditionalService.rotated_cone ha hc hs hy link]
  change d * y^2 ≤ a * b ∧ 0 ≤ a ∧ 0 ≤ b ↔ _
  constructor
  · rintro ⟨h,sign,_⟩
    exact ⟨by linarith only [mul_le_mul_of_nonneg_left h hd.le],by positivity⟩
  rintro ⟨sq,sign⟩
  have h : d * y^2 ≤ a * b :=
    le_of_mul_le_mul_left (by linarith only [sq] : d * (d * y^2) ≤ d * (a * b)) hd
  refine ⟨h,?_,hb⟩
  rcases hb.eq_or_lt with zero | pos
  · rw [← zero,add_zero] at sign
    exact nonneg_of_mul_nonneg_right sign hd
  exact nonneg_of_mul_nonneg_left ((mul_nonneg hd.le (sq_nonneg y)).trans h) pos

/-- The cleared tangent residual is a square. At the apex the off link
gives the bound without division. -/
theorem perspective_tangent (ha : 0 < α) (hc : 0 < c) (hs : 0 ≤ s) (hy : 0 ≤ y)
    (link : t ≤ M₀ * y) (h : capacity .perspective α c s t y)
    (s₀ y₀ : ℝ) (den : 0 < s₀ + c * y₀) :
    t ≤ α * c * y₀^2 / (s₀ + c * y₀)^2 * s + α * s₀^2 / (s₀ + c * y₀)^2 * y := by
  rcases hy.eq_or_lt with zero | pos
  · rw [← zero,mul_zero] at link
    exact link.trans (by positivity)
  have d := add_pos_of_nonneg_of_pos hs (mul_pos hc pos)
  have cap : t * (s + c * y) ≤ α * s * y := by
    unfold capacity at h
    linarith only [h]
  have square := mul_nonneg hc.le (sq_nonneg (s * y₀ - y * s₀))
  apply le_of_mul_le_mul_right _ d
  refine cap.trans ?_
  field_simp
  linarith only [square]

end Cone

section Rational

/-- Values admitting an exact rational representation. -/
def rational (x : ℝ) := ∃ r : ℚ, x = r

private theorem rational.sum (S : Finset I) {f : I → ℝ} (h : ∀ i, rational (f i)) :
    rational (∑ i ∈ S, f i) := by
  choose r hr using h
  exact ⟨∑ i ∈ S, r i,by simp only [hr,Rat.cast_sum]⟩

structure Station.RationalData (j : Station I M) : Prop where
  demand : ∀ i, rational (j.d i)
  cost : ∀ i, rational (j.a i)
  mode : ∀ k, rational (j.mode k).K ∧ rational (j.mode k).α ∧
    rational (j.mode k).c ∧ rational (j.mode k).b
  lower : rational j.ℓ
  rate : rational j.F

/-- Rational data give exact rational completions, whether or not the
feasibility test imposes finite ceilings. -/
theorem Station.rational_values {j : Station I M} (h : j.RationalData) (p : Pattern I M) :
    rational (j.bestT p) ∧ rational (j.bestS p) ∧ rational (j.value p) := by
  obtain ⟨a,ha⟩ := rational.sum p.1 h.cost
  obtain ⟨l,hl⟩ := h.lower
  obtain ⟨F,hF⟩ := h.rate
  obtain ⟨S,_ | k⟩ := p
  · exact ⟨⟨0,by simp [Station.bestT]⟩,h.lower,
      ⟨a + F * l,by simpa [Station.value,Station.cost,Station.bestS,hl,hF] using ha⟩⟩
  obtain ⟨⟨K,hK⟩,⟨α,hα⟩,⟨c,hc⟩,⟨b,hb⟩⟩ := h.mode k
  obtain ⟨D,hD⟩ := rational.sum S h.demand
  let r := max l (c * D / (K * α - D))
  have e : j.bestS (S,some k) = r := by
    simp [Station.bestS,response,Station.load,r,hD,hc,hK,hα,hl]
  refine ⟨⟨D / K,by simp [Station.bestT,Station.load,hD,hK]⟩,⟨r,e⟩,⟨a + b + F*r,?_⟩⟩
  change (∑ i ∈ S, j.a i) = _ at ha
  simp [Station.value,Station.cost,e,ha,hb,hF]

theorem rational_completion [Fintype J] {a : J → Station I M} {c₀ : ℝ}
    (h : ∀ j, (a j).RationalData) (hc : rational c₀) {p : Choice I M J}
    (ok : admissible a p) :
    ∃ t s, feasible a p t s ∧ objective a c₀ p s = total a c₀ p ∧
      rational (total a c₀ p) ∧ ∀ j, rational (t j) ∧ rational (s j) := by
  have rat (j) := Station.rational_values (h j) (p j)
  obtain ⟨c,e⟩ := hc
  obtain ⟨v,ev⟩ := rational.sum univ fun j => (rat j).2.2
  exact ⟨_,_,⟨ok.1,fun j => (a j).attained (ok.2 j)⟩,rfl,⟨c+v,by rw [total,e,ev,Rat.cast_add]⟩,
    fun j => ⟨(rat j).1,(rat j).2.1⟩⟩

end Rational

end Minlp.StationPatterns
