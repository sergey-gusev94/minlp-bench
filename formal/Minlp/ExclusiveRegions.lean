module

public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import Mathlib.Topology.Sion

@[expose] public section

/-!
# Bounds from exclusive geometric regions

Supplement A, `exclusive-region-points`. The objects, regions and coordinates
can have different index types. A pair sum counts both orientations with
weight one half. This convention avoids choosing a compatible ordering of
objects and regions. All inequalities refer to exact real arithmetic.
-/

namespace Minlp.ExclusiveRegions
open Finset
noncomputable section

variable {K D I : Type*} [Fintype D]

/-- Weighted Manhattan distance. -/
def distance (w x y : D → ℝ) : ℝ := ∑ k, w k * |x k - y k|

/-- Sum over unordered pairs when the array is symmetric with zero diagonal. -/
def pairs (S : Finset K) (d : K → K → ℝ) : ℝ := (∑ a ∈ S, ∑ b ∈ S, d a b) / 2

theorem pairs_eq [LinearOrder K] (S : Finset K) (d : K → K → ℝ)
    (sym : ∀ a b, d a b = d b a) (diag : ∀ a, d a a = 0) :
    pairs S d = ∑ a ∈ S, ∑ b ∈ S with a < b, d a b := by
  let t (a b : K) := if a < b then d a b else 0
  have split (a b : K) : d a b = t a b + t b a := by
    rcases lt_trichotomy a b with h|h|h
    · simp [t, h, h.not_gt]
    · subst b; simp [t, diag]
    · simp [t, h, h.not_gt, sym a b]
  have swap : (∑ a ∈ S, ∑ b ∈ S, t b a) = ∑ a ∈ S, ∑ b ∈ S, t a b := sum_comm
  unfold pairs
  conv_lhs => simp only [split, sum_add_distrib, swap]
  simp only [sum_filter, t]
  ring

theorem pairs_mono (S : Finset K) {d e : K → K → ℝ}
    (h : ∀ a ∈ S, ∀ b ∈ S, d a b ≤ e a b) : pairs S d ≤ pairs S e := by
  exact div_le_div_of_nonneg_right (sum_le_sum fun i hi => sum_le_sum (h i hi)) (by norm_num)

section Dual
variable {w x y s : D → ℝ}

theorem linear_le_distance (hs : ∀ k, |s k| ≤ w k) (x y : D → ℝ) :
    s ⬝ᵥ x - s ⬝ᵥ y ≤ distance w x y := by
  rw [← dotProduct_sub]
  refine sum_le_sum fun k _ => ?_
  refine (le_abs_self _).trans ?_
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right (hs k) (abs_nonneg _)

/-- Pair certificate. Only the two evaluations of the support bounds matter. -/
theorem pair_floor (hs : ∀ k, |s k| ≤ w k) {ha hb : ℝ}
    (hx : (-s) ⬝ᵥ x ≤ ha) (hy : s ⬝ᵥ y ≤ hb) :
    max 0 (-ha - hb) ≤ distance w x y := by
  refine max_le (sum_nonneg fun k _ =>
    mul_nonneg ((abs_nonneg _).trans (hs k)) (abs_nonneg _)) ?_
  rw [neg_dotProduct] at hx
  exact le_trans (by linarith) (linear_le_distance hs x y)

/-- Skew edge labels are the two orientations of one dual-box vector per pair.
Collect all coefficients of a region's single shared point before bounding it. -/
theorem collect (S : Finset K) (s : K → K → D → ℝ)
    (skew : ∀ a ∈ S, ∀ b ∈ S, s b a = -s a b) (x : K → D → ℝ) :
    pairs S (fun a b => s a b ⬝ᵥ x a - s a b ⬝ᵥ x b) =
      ∑ a ∈ S, (∑ b ∈ S, s a b) ⬝ᵥ x a := by
  have swap : (∑ a ∈ S, ∑ b ∈ S, s a b ⬝ᵥ x b) =
      -(∑ a ∈ S, ∑ b ∈ S, s a b ⬝ᵥ x a) := by
    rw [sum_comm, ← sum_neg_distrib]
    refine sum_congr rfl fun a ha => ?_
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun b hb => ?_
    rw [skew a ha b hb, neg_dotProduct]
  simp only [pairs, sum_sub_distrib, sum_dotProduct, swap]
  ring

/-- The pointwise support assumptions need neither convexity nor exact maximizers. -/
theorem joint_floor (S : Finset K) (s : K → K → D → ℝ)
    (skew : ∀ a ∈ S, ∀ b ∈ S, s b a = -s a b)
    (dual : ∀ a ∈ S, ∀ b ∈ S, ∀ k, |s a b k| ≤ w k)
    (x : K → D → ℝ) (H : K → (D → ℝ) → ℝ)
    (support : ∀ a ∈ S, ∀ v, v ⬝ᵥ x a ≤ H a v) :
    -(∑ a ∈ S, H a (-(∑ b ∈ S, s a b))) ≤ pairs S (fun a b => distance w (x a) (x b)) := by
  refine le_trans ?_ (pairs_mono S (d := fun a b => s a b ⬝ᵥ x a - s a b ⬝ᵥ x b)
    fun a ha b hb => linear_le_distance (dual a ha b hb) _ _)
  rw [collect S s skew, ← sum_neg_distrib]
  refine sum_le_sum fun a ha => ?_
  have h := support a ha (-(∑ b ∈ S, s a b))
  rwa [neg_dotProduct, neg_le] at h

omit [Fintype D] in
/-- Starting with nonnegative pair certificates also guarantees joint
dominance if each support majorant is subadditive and vanishes at zero.
An arbitrary pointwise majorant need not have this property. -/
theorem joint_dominates (S : Finset K) (s : K → K → D → ℝ)
    (skew : ∀ a ∈ S, ∀ b ∈ S, s b a = -s a b)
    (H : K → (D → ℝ) → ℝ) (zero : ∀ a ∈ S, H a 0 = 0)
    (subadd : ∀ a ∈ S, ∀ u v, H a (u+v) ≤ H a u + H a v)
    (init : ∀ a ∈ S, ∀ b ∈ S, 0 ≤ -H a (-s a b) - H b (s a b)) :
    pairs S (fun a b => max 0 (-H a (-s a b) - H b (s a b))) ≤
      -(∑ a ∈ S, H a (-(∑ b ∈ S, s a b))) := by
  have triangle : (∑ a ∈ S, H a (-(∑ b ∈ S, s a b))) ≤
      ∑ a ∈ S, ∑ b ∈ S, H a (-s a b) := by
    refine sum_le_sum fun a ha => ?_
    rw [← sum_neg_distrib]
    exact le_sum_of_subadditive _ (zero a ha).le (subadd a ha) S (fun b => -s a b)
  have swap : (∑ a ∈ S, ∑ b ∈ S, H b (s a b)) = ∑ a ∈ S, ∑ b ∈ S, H a (-s a b) := by
    rw [sum_comm]
    refine sum_congr rfl fun a ha => sum_congr rfl fun b hb => ?_
    rw [skew a ha b hb]
  refine le_trans (pairs_mono S (e := fun a b => -H a (-s a b) - H b (s a b))
    fun a ha b hb => max_le (init a ha b hb) le_rfl) ?_
  simp only [pairs, sum_sub_distrib, sum_neg_distrib, swap]
  linarith

/-- Euclidean ball support via finite-dimensional Cauchy–Schwarz. -/
theorem ball_support {c : D → ℝ} {r : ℝ} (hx : √(∑ k, (x k - c k)^2) ≤ r) (v : D → ℝ) :
    v ⬝ᵥ x ≤ v ⬝ᵥ c + r * √(∑ k, v k ^ 2) := by
  have h := (Real.sum_mul_le_sqrt_mul_sqrt univ (fun k => x k - c k) v).trans
    (mul_le_mul_of_nonneg_right hx (Real.sqrt_nonneg _))
  change (x - c) ⬝ᵥ v ≤ _ at h
  rw [dotProduct_comm, dotProduct_sub] at h
  linarith

/-- Splitting the coefficient between a ball and a box allows arbitrary signed multipliers. -/
theorem ball_box_floor {c l u : D → ℝ} {r : ℝ} (g μ : D → ℝ)
    (hx : √(∑ k, (x k - c k)^2) ≤ r) (hbox : ∀ k, l k ≤ x k ∧ x k ≤ u k) :
    (g-μ) ⬝ᵥ c - r * √(∑ k, (g k - μ k)^2) +
      (∑ k, min (μ k * l k) (μ k * u k)) ≤ g ⬝ᵥ x := by
  have box : (∑ k, min (μ k * l k) (μ k * u k)) ≤ μ ⬝ᵥ x := by
    refine sum_le_sum fun k _ => ?_
    rcases le_total 0 (μ k) with hk | hk
    · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_left (hbox k).1 hk)
    · exact (min_le_right _ _).trans (mul_le_mul_of_nonpos_left (hbox k).2 hk)
  have ball := ball_support hx (-(g-μ))
  simp only [neg_dotProduct, Pi.neg_apply, Pi.sub_apply, neg_sq, sub_dotProduct] at ball
  rw [sub_dotProduct]
  linarith
end Dual

section Exact

/-- The optimal orientation of a coordinate returns zero at ties, so it is
skew even when two regions use the same point. -/
private def signWeight (w x y : ℝ) := if x < y then -w else if y < x then w else 0

private theorem signWeight_spec (w x y : ℝ) (h : 0 ≤ w) :
    signWeight w y x = -signWeight w x y ∧ |signWeight w x y| ≤ w ∧
    signWeight w x y * (x - y) = w * |x - y| := by
  rcases lt_trichotomy x y with hxy|hxy|hxy
  · simp [signWeight, hxy, hxy.not_gt, abs_of_nonneg h, abs_of_neg (sub_neg.mpr hxy)]
    ring
  · subst y; simp [signWeight, h]
  · simp [signWeight, hxy, hxy.not_gt, abs_of_nonneg h, abs_of_pos (sub_pos.mpr hxy)]

private def dualSet (w : D → ℝ) : Set (K → K → D → ℝ) :=
  Set.Icc (fun _ _ => -w) (fun _ _ => w) ∩
    ⋂ (a : K) (b : K), {s : K → K → D → ℝ | s b a = -s a b}

omit [Fintype D] in
private theorem mem_dualSet {w : D → ℝ} {s : K → K → D → ℝ} :
    s ∈ dualSet w ↔ (∀ a b k, |s a b k| ≤ w k) ∧ (∀ a b, s b a = -s a b) := by
  simp only [dualSet, Set.mem_inter_iff, Set.mem_Icc, Set.mem_iInter, Set.mem_ofPred_eq]
  exact ⟨fun h => ⟨fun a b k => abs_le.mpr ⟨h.1.1 a b k, h.1.2 a b k⟩, h.2⟩,
    fun h => ⟨⟨fun a b k => (abs_le.mp (h.1 a b k)).1,
      fun a b k => (abs_le.mp (h.1 a b k)).2⟩, h.2⟩⟩

omit [Fintype D] in
private theorem dual_compact (w : D → ℝ) : IsCompact (dualSet (K := K) w) := by
  unfold dualSet
  apply isCompact_Icc.inter_right
  exact isClosed_iInter fun a => isClosed_iInter fun b => isClosed_eq (by fun_prop) (by fun_prop)

omit [Fintype D] in
private theorem dual_convex (w : D → ℝ) : Convex ℝ (dualSet (K := K) w) := by
  intro s hs t ht u v hu hv huv
  obtain ⟨bs,ss⟩ := mem_dualSet.mp hs
  obtain ⟨bt,st⟩ := mem_dualSet.mp ht
  refine mem_dualSet.mpr ⟨fun a b k => ?_, fun a b => ?_⟩
  · exact abs_le.mpr (convex_Icc (-w k) (w k) (abs_le.mp (bs a b k))
      (abs_le.mp (bt a b k)) hu hv huv)
  · simp only [Pi.add_apply, Pi.smul_apply, ss a b, st a b, smul_neg, neg_add]

variable [Fintype K]

private def payoff (x : K → D → ℝ) (s : K → K → D → ℝ) : ℝ :=
  ∑ a, (∑ b, s a b) ⬝ᵥ x a

private theorem attainment {w : D → ℝ} (hw : ∀ k, 0 ≤ w k) (x : K → D → ℝ) :
    ∃ s ∈ dualSet (K := K) w, payoff x s =
      pairs univ (fun a b => distance w (x a) (x b)) := by
  let s := fun a b k => signWeight (w k) (x a k) (x b k)
  have skew : ∀ a b, s b a = -s a b :=
    fun a b => funext fun k => (signWeight_spec _ _ _ (hw k)).1
  refine ⟨s, mem_dualSet.mpr ⟨fun a b k =>
    (signWeight_spec _ _ _ (hw k)).2.1, skew⟩, ?_⟩
  rw [payoff, ← collect univ s (fun a _ b _ => skew a b)]
  congr 1
  funext a b
  rw [← dotProduct_sub]
  exact sum_congr rfl fun k _ => (signWeight_spec _ _ _ (hw k)).2.2

private theorem saddle {w : D → ℝ} (hw : ∀ k, 0 ≤ w k)
    (C : K → Set (D → ℝ)) (ne : ∀ a, (C a).Nonempty)
    (conv : ∀ a, Convex ℝ (C a)) (comp : ∀ a, IsCompact (C a)) :
    ∃ x ∈ Set.univ.pi C, ∃ s ∈ dualSet w,
      IsSaddlePointOn (Set.univ.pi C) (dualSet w) payoff x s := by
  have cX : Convex ℝ (Set.univ.pi C) := convex_pi fun i _ => conv i
  have cY : Convex ℝ (dualSet (K := K) w) := dual_convex w
  have neY : (dualSet (K := K) w).Nonempty := ⟨0, mem_dualSet.mpr (by simp [hw])⟩
  refine Sion.exists_isSaddlePointOn (Set.univ_pi_nonempty_iff.mpr ne) cX (isCompact_univ_pi comp)
    ?_ ?_ cY neY (dual_compact w) ?_ ?_
  · intro s _
    apply ContinuousOn.lowerSemicontinuousOn
    unfold payoff dotProduct
    fun_prop
  · intro s _
    refine ConvexOn.quasiconvexOn ⟨cX, ?_⟩
    intro x _ y _ u v _ _ _
    simp only [payoff, Pi.add_apply, Pi.smul_apply, dotProduct_add, dotProduct_smul,
      sum_add_distrib, ← Finset.smul_sum, le_refl]
  · intro x _
    apply ContinuousOn.upperSemicontinuousOn
    unfold payoff dotProduct
    simp only [sum_apply]
    fun_prop
  · intro x _
    refine ConcaveOn.quasiconcaveOn ⟨cY, ?_⟩
    intro s _ t _ u v _ _ _
    simp only [payoff, Pi.add_apply, Pi.smul_apply, sum_add_distrib, ← Finset.smul_sum,
      add_dotProduct, smul_dotProduct, le_refl]

/-- Equality of primal and dual values for a fixed finite collection of
nonempty compact convex regions with exact supports. The joint inequality
holds at all feasible positions, so equality here certifies both optima. -/
theorem exact_joint {w : D → ℝ} (hw : ∀ k, 0 ≤ w k)
    (C : K → Set (D → ℝ)) (ne : ∀ a, (C a).Nonempty)
    (conv : ∀ a, Convex ℝ (C a)) (comp : ∀ a, IsCompact (C a))
    (H : K → (D → ℝ) → ℝ)
    (support : ∀ a v, IsGreatest ((fun z => v ⬝ᵥ z) '' C a) (H a v)) :
    ∃ x : K → D → ℝ, (∀ a, x a ∈ C a) ∧
      ∃ s : K → K → D → ℝ, (∀ a b k, |s a b k| ≤ w k) ∧ (∀ a b, s b a = -s a b) ∧
        -(∑ a, H a (-(∑ b, s a b))) = pairs univ (fun a b => distance w (x a) (x b)) := by
  obtain ⟨x, hx, s, hs, opt⟩ := saddle hw C ne conv comp
  obtain ⟨bounds, skew⟩ := mem_dualSet.mp hs
  refine ⟨x, fun i => hx i trivial, s, bounds, skew, le_antisymm ?_ ?_⟩
  · exact joint_floor univ s (fun a _ b _ => skew a b) (fun a _ b _ => bounds a b) x H
      (fun a _ v => (support a v).2 ⟨x a, hx a trivial, rfl⟩)
  · obtain ⟨t, ht, paid⟩ := attainment hw x
    choose y hy he using fun a => (support a (-(∑ b, s a b))).1
    rw [← paid]
    refine (opt y (fun a _ => hy a) t ht).trans_eq ?_
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun a _ => ?_
    simp only [← he a, neg_dotProduct, neg_neg]

end Exact

section Assignment
variable [Fintype I] [DecidableEq K]

/-- A common point in every object's relaxed choice hull. The same row of
assignment weights can be copied once per object without exceeding capacity.
Equal positions give zero pair cost, even if each single-object hull is exact. -/
theorem relaxed_zero (C : K → Set (D → ℝ)) (S : Finset K)
    (hS : S.Nonempty) (hcard : S.card = Fintype.card I)
    (hC : ∀ a ∈ S, (C a).Nonempty) (w : D → ℝ) :
    ∃ x : D → ℝ, ∃ y : K → ℝ,
      (x,y) ∈ convexHull ℝ {p : (D → ℝ) × (K → ℝ) |
        ∃ a ∈ S, p.1 ∈ C a ∧ p.2 = Pi.single a 1} ∧
      (∀ a, y a = if a ∈ S then (S.card : ℝ)⁻¹ else 0) ∧
      (∑ a ∈ S, y a) = 1 ∧ (∀ a, 0 ≤ y a ∧ (∑ _i : I, y a) ≤ 1) ∧
      pairs (univ : Finset I) (fun _ _ => distance w x x) = 0 := by
  classical
  choose! p hp using hC
  let z (a : K) : (D → ℝ) × (K → ℝ) := (p a, Pi.single a 1)
  let m := S.centerMass (fun _ => (1 : ℝ)) z
  have pos : (0 : ℝ) < S.card := by exact_mod_cast card_pos.mpr hS
  have y (a : K) : m.2 a = if a ∈ S then (S.card : ℝ)⁻¹ else 0 := by
    simp [m, centerMass, z, Prod.snd_sum, sum_apply, Pi.single_apply]
  refine ⟨m.1, m.2, ?_, y, ?_, ?_, ?_⟩
  · exact S.centerMass_mem_convexHull (w := fun _ => (1 : ℝ)) (z := z)
      (by intro i _; exact zero_le_one) (by simpa using pos) fun a ha => ⟨a, ha, hp a ha, rfl⟩
  · rw [sum_congr (g := fun _ => (S.card : ℝ)⁻¹) rfl
      (fun a ha => (y a).trans (by simp [ha]))]
    simp [pos.ne']
  · intro a
    by_cases ha : a ∈ S
    · simp [y, ha, ← hcard, pos.ne']
    · simp [y, ha]
  · simp [pairs, distance]

/-- Reindexing by an injective assignment preserves the entire distance sum.
The arbitrary extension away from the image never enters the objective. -/
theorem reindex (a : I → K) (ha : Function.Injective a) (x : I → D → ℝ) (w : D → ℝ) :
    let y := Function.extend a x 0
    pairs (univ.image a) (fun i j => distance w (y i) (y j)) =
      pairs univ (fun i j => distance w (x i) (x j)) := by
  simp only [pairs, sum_image ha.injOn, ha.extend_apply]

/-- Minimize over occupied sets. Each leaf estimate is valid for every
position in that set and at least its sum of pair estimates. This requires
no interchangeability of objects in the original model. -/
theorem occupied_floor (U : Finset K) (C : K → Set (D → ℝ)) (a : I → K)
    (ha : Function.Injective a) (hu : ∀ i, a i ∈ U) (x : I → D → ℝ)
    (hx : ∀ i, x i ∈ C (a i)) (w : D → ℝ)
    (L : Finset K → ℝ) (δ : K → K → ℝ)
    (valid : ∀ S ∈ U.powersetCard (Fintype.card I), ∀ y : K → D → ℝ,
      (∀ k ∈ S, y k ∈ C k) → L S ≤ pairs S (fun i j => distance w (y i) (y j)))
    (improves : ∀ S ∈ U.powersetCard (Fintype.card I), pairs S δ ≤ L S) :
    ∃ h : (U.powersetCard (Fintype.card I)).Nonempty,
      (U.powersetCard (Fintype.card I)).inf' h (fun S => pairs S δ) ≤
        (U.powersetCard (Fintype.card I)).inf' h L ∧
      (U.powersetCard (Fintype.card I)).inf' h L ≤
        pairs univ (fun i j => distance w (x i) (x j)) := by
  have mem : univ.image a ∈ U.powersetCard (Fintype.card I) := by
    refine mem_powersetCard.mpr ⟨?_, by rw [card_image_of_injective _ ha, card_univ]⟩
    exact image_subset_iff.mpr fun i _ => hu i
  refine ⟨⟨_, mem⟩, le_inf' _ _ fun S hS => (inf'_le _ hS).trans (improves S hS),
    (inf'_le _ mem).trans ?_⟩
  rw [← reindex a ha x w]
  apply valid _ mem
  intro k hk
  obtain ⟨i, _, rfl⟩ := mem_image.mp hk
  rw [ha.extend_apply]
  exact hx i

/-- Lift the reindexed distance bound to the objective with one epigraph
carrier per unordered pair and coordinate. -/
theorem epigraph [LinearOrder I] {w : D → ℝ} (hw : ∀ k, 0 ≤ w k)
    (x : I → D → ℝ) (t : I → I → D → ℝ) (b : ℝ)
    (ht : ∀ i j, i < j → ∀ k, x i k - x j k ≤ t i j k ∧ x j k - x i k ≤ t i j k) :
    b + pairs univ (fun i j => distance w (x i) (x j)) ≤
      b + ∑ i, ∑ j with i < j, ∑ k, w k * t i j k := by
  rw [pairs_eq _ _ (fun i j => by simp only [distance, abs_sub_comm (x i _) (x j _)])
    (fun i => by simp [distance])]
  refine add_le_add (le_refl b) (sum_le_sum fun i _ => sum_le_sum fun j hj => ?_)
  exact sum_le_sum fun k _ => mul_le_mul_of_nonneg_left
    (abs_sub_le_iff.mpr (ht i j (mem_filter.mp hj).2 k)) (hw k)

end Assignment

section Search

/-- Minimum over sums of exactly m eligible entries, including ties.
The default for an impossible selection is never needed by a completion. -/
def smallest (S : Finset K) (m : ℕ) (f : K → ℝ) : ℝ :=
  if h : m ≤ S.card then
    (S.powersetCard m).inf' (powersetCard_nonempty.mpr h) (fun W => ∑ i ∈ W, f i)
  else 0

theorem smallest_le {S W : Finset K} {m : ℕ} (hw : W ⊆ S) (hc : W.card = m) (f : K → ℝ) :
    smallest S m f ≤ ∑ i ∈ W, f i := by
  have mem : W ∈ S.powersetCard m := mem_powersetCard.mpr ⟨hw, hc⟩
  rw [smallest, dite_eq_left (hc ▸ card_le_card hw)]
  exact inf'_le _ mem

variable [DecidableEq K]

/-- The selected-to-new pairs occur once, and pairs within W count twice
before division by two. -/
theorem pairs_union {T W : Finset K} (dis : Disjoint T W) {δ : K → K → ℝ}
    (sym : ∀ a b, δ a b = δ b a) :
    pairs (T ∪ W) δ = pairs T δ + (∑ a ∈ W, ∑ b ∈ T, δ a b) + pairs W δ := by
  have cross : (∑ a ∈ T, ∑ b ∈ W, δ a b) = ∑ a ∈ W, ∑ b ∈ T, δ a b := by
    rw [sum_comm]
    exact sum_congr rfl fun b _ => sum_congr rfl fun a _ => sym a b
  simp only [pairs, sum_union dis, sum_add_distrib, cross]
  ring

/-- Node key for m more regions, including a half-share for future partners. -/
def key (T R : Finset K) (m : ℕ) (δ : K → K → ℝ) : ℝ :=
  pairs T δ + smallest R m (fun a =>
    (∑ b ∈ T, δ a b) + smallest (R.erase a) (m-1) (δ a) / 2)

theorem completion {T R W : Finset K} {m : ℕ} (dis : Disjoint T R)
    (hw : W ⊆ R) (hc : W.card = m)
    {δ : K → K → ℝ} (sym : ∀ a b, δ a b = δ b a) (diag : ∀ a, δ a a = 0) :
    key T R m δ ≤ pairs (T ∪ W) δ := by
  rw [key, pairs_union (dis.mono_right hw) sym, add_assoc]
  refine add_le_add le_rfl ((smallest_le hw hc _).trans ?_)
  rw [sum_add_distrib]
  refine add_le_add le_rfl ?_
  simp only [pairs, div_eq_mul_inv, ← sum_mul]
  refine mul_le_mul_of_nonneg_right (sum_le_sum fun a ha => ?_) (by norm_num)
  have h := smallest_le (erase_subset_erase a hw) ((card_erase_of_mem ha).trans
    (congrArg (· - 1) hc)) (δ a)
  simpa only [sum_erase_eq_sub ha, diag, sub_zero] using h

theorem key_leaf (T R : Finset K) (δ : K → K → ℝ) : key T R 0 δ = pairs T δ := by
  simp [key, smallest]

end Search

/-- Branch on the least member of each completion. No completion is lost when
we discard candidates that have too few larger eligible successors. -/
theorem child_covers [LinearOrder K] (T : Finset K) {R W : Finset K} {m : ℕ}
    (hw : W ⊆ R) (hc : W.card = m+1) :
    ∃ a ∈ R, ∃ V ∈ (R.filter (a < ·)).powersetCard m,
      T ∪ W = insert a T ∪ V := by
  have hn : W.Nonempty := card_pos.mp (by omega)
  let a := W.min' hn
  have ha : a ∈ W := min'_mem W hn
  refine ⟨a, hw ha, W.erase a, mem_powersetCard.mpr ⟨?_, ?_⟩, ?_⟩
  · intro b hb
    obtain ⟨hne, hb'⟩ := mem_erase.mp hb
    exact mem_filter.mpr ⟨hw hb', lt_of_le_of_ne (min'_le _ _ hb') (Ne.symm hne)⟩
  · rw [card_erase_of_mem ha, hc, Nat.add_sub_cancel]
  · rw [insert_union, ← union_insert, insert_erase ha]

/-- At interruption the cover must include every partially expanded node.
The candidate bound β is any common lower bound on the evaluated leaf
records and all retained keys. When it is itself a leaf value, as in the
stopping test, that leaf attains the minimum. -/
theorem frontier_bound {A : Type*} [DecidableEq K] (S : Finset (Finset K))
    (done : Finset (Finset K)) (active : Finset A) (T R : A → Finset K) (m : A → ℕ)
    (cover : ∀ W ∈ S, W ∈ done ∨
      ∃ a ∈ active, ∃ V ∈ (R a).powersetCard (m a), W = T a ∪ V)
    (dis : ∀ a ∈ active, Disjoint (T a) (R a))
    (δ : K → K → ℝ) (sym : ∀ a b, δ a b = δ b a) (diag : ∀ a, δ a a = 0)
    (L : Finset K → ℝ) (improves : ∀ W ∈ S, pairs W δ ≤ L W)
    (β : ℝ) (le_done : ∀ W ∈ done, β ≤ L W)
    (le_active : ∀ a ∈ active, β ≤ key (T a) (R a) (m a) δ) (hs : S.Nonempty) :
    β ≤ S.inf' hs L ∧ ((∃ W ∈ S, β = L W) → β = S.inf' hs L) := by
  have lower : β ≤ S.inf' hs L := by
    apply le_inf'
    intro W hw
    rcases cover W hw with hd | ⟨a, ha, V, hv, hW⟩
    · exact le_done W hd
    refine le_trans ((le_active a ha).trans ?_) (improves W hw)
    rw [hW]
    exact completion (dis a ha) (mem_powersetCard.mp hv).1 (mem_powersetCard.mp hv).2 sym diag
  refine ⟨lower, ?_⟩
  rintro ⟨W, hw, eq⟩
  exact le_antisymm lower ((inf'_le L hw).trans_eq eq.symm)

end
end Minlp.ExclusiveRegions
