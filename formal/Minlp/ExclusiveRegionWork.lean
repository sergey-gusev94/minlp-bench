module

public import Minlp.ProvenExclusiveRegionPoints
public import Minlp.MergeWork
public import Minlp.CardinalityCore

@[expose] public section

/-!
# Evaluation work for exclusive regions

Count real scalar operations, including square roots, for the ball and
joint certificates. Count integer arithmetic and comparisons for the
subset keys. Each indexed table entry is formed once and can then be read
by index. A scalar root is an external operation, counted separately.
-/

noncomputable section
namespace Minlp.ExclusiveRegions
open Finset

variable {K D : Type*} [Fintype D]

section Pair

/-- Left side of the scalar equation, as a function of the clipping price. -/
def clippedSquares (w v : D → ℝ) (t : ℝ) := ∑ k, (min |v k| (t*w k))^2

theorem price_monotone {w : D → ℝ} (hw : ∀ k, 0 < w k) (v : D → ℝ) :
    MonotoneOn (clippedSquares w v) (Set.Ici 0) := by
  intro t ht u _ htu
  exact sum_le_sum fun k _ => pow_le_pow_left₀
    (le_min (abs_nonneg _) (mul_nonneg ht (hw k).le))
    (min_le_min_left _ (mul_le_mul_of_nonneg_right htu (hw k).le)) 2

/-- Below saturation at least one coordinate still increases. -/
private theorem price_strict {w v : D → ℝ} (hw : ∀ k, 0 < w k) {t u : ℝ}
    (ht : 0 ≤ t) (hu : t < u) (below : clippedSquares w v t < (euclid v)^2) :
    clippedSquares w v t < clippedSquares w v u := by
  have gap : ∃ k, t*w k < |v k| := by
    by_contra! h
    simp only [clippedSquares, min_eq_left (h _), sq_abs, euclid,
      Real.sq_sqrt (show 0 ≤ ∑ k, v k ^ 2 by positivity)] at below
    exact lt_irrefl _ below
  obtain ⟨k, hk⟩ := gap
  refine sum_lt_sum (fun i _ => pow_le_pow_left₀
    (le_min (abs_nonneg _) (mul_nonneg ht (hw i).le))
    (min_le_min_left _ (mul_le_mul_of_nonneg_right hu.le (hw i).le)) 2) ⟨k, mem_univ _, ?_⟩
  rw [min_eq_right hk.le]
  exact pow_lt_pow_left₀ (lt_min hk (mul_lt_mul_of_pos_right hu (hw k)))
    (mul_nonneg ht (hw k).le) (by decide)

/-- Outside the intersection case the root is unique on the nonnegative
half-line, so any exact scalar solver returns the price in the ball proof. -/
theorem unique_price {w v : D → ℝ} (hw : ∀ k, 0 < w k) {R t u : ℝ}
    (hr : 0 ≤ R) (far : R < euclid v)
    (ht : 0 ≤ t) (he : clippedSquares w v t = R^2)
    (hu : 0 ≤ u) (hf : clippedSquares w v u = R^2) : t = u := by
  have lt := pow_lt_pow_left₀ far hr (by decide : (2 : ℕ) ≠ 0)
  rcases lt_trichotomy t u with h|h|h
  · exact ((ne_of_lt (price_strict hw ht h (he.trans_lt lt))) (he.trans hf.symm)).elim
  · exact h
  · exact ((ne_of_lt (price_strict hw hu h (hf.trans_lt lt))) (hf.trans he.symm)).elim

/-- The first scan forms the difference and its squared length. The second
clips each coordinate and accumulates two inner products and a squared
length. The last two entries count local scalar work and scalar roots. -/
def pairRun (root : (ℝ → ℝ) → ℝ → ℝ) (w c d : D → ℝ) (r s : ℝ) : ℝ × ℕ × ℕ :=
  let R := r+s
  let v := c-d
  let scan := (∑ _k : D, (3 : ℕ)) + 3
  if euclid v ≤ R then (0, scan, 0)
  else
    let t := if R = 0 then 0 else root (clippedSquares w v) (R^2)
    let a := fun k => clipped (w k) (v k) t
    (a ⬝ᵥ c - a ⬝ᵥ d - R*euclid a, scan + (∑ _k : D, 13) + 6, if R = 0 then 0 else 1)

theorem pair_run (root : (ℝ → ℝ) → ℝ → ℝ)
    (solve : ∀ F z, MonotoneOn F (Set.Ici 0) → (∃ t ≥ 0, F t = z) →
      0 ≤ root F z ∧ F (root F z) = z)
    {w c d : D → ℝ} {r s : ℝ} (hw : ∀ k, 0 < w k) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    IsLeast (ballValues w c d r s) (pairRun root w c d r s).1 := by
  unfold pairRun
  dsimp only
  split
  · next h => exact intersecting_balls (fun k => (hw k).le) hr hs h
  · next h =>
    have far := lt_of_not_ge h
    obtain ⟨t, ht, hz, he, _, best⟩ := separated_balls hw hr hs far.le
    change clippedSquares w (c-d) t = (r+s)^2 at he
    have eq : (if r+s = 0 then 0 else root (clippedSquares w (c-d)) ((r+s)^2)) = t := by
      split
      · next e => exact (hz.mpr e).symm
      · obtain ⟨hu, hf⟩ := solve _ _ (price_monotone hw (c-d)) ⟨t,ht,he⟩
        exact unique_price hw (add_nonneg hr hs) far hu hf ht he
    rw [eq]
    exact best

theorem pair_work (root : (ℝ → ℝ) → ℝ → ℝ) (w c d : D → ℝ) (r s : ℝ) :
    (pairRun root w c d r s).2.1 ≤ 16 * Fintype.card D + 9 ∧
    (pairRun root w c d r s).2.2 ≤ 1 := by
  simp only [pairRun, sum_const, card_univ, smul_eq_mul]
  split_ifs <;> dsimp <;> omega

/-- One job per unordered pair, allowing both zero-call cases. -/
theorem all_pairs_work [LinearOrder K] (U : Finset K) (root : (ℝ → ℝ) → ℝ → ℝ)
    (w : D → ℝ) (c : K → D → ℝ) (r : K → ℝ) :
    let E := (U ×ˢ U).filter fun e => e.1 < e.2
    let work := fun e : K × K => (pairRun root w (c e.1) (c e.2) (r e.1) (r e.2)).2
    E.card = U.card.choose 2 ∧
      (∑ e ∈ E, (work e).1) ≤ U.card.choose 2 * (16 * Fintype.card D + 9) ∧
      (∑ e ∈ E, (work e).2) ≤ U.card.choose 2 := by
  intro E work
  have cnt : E.card = U.card.choose 2 := card_product_filter_lt (s := U)
  refine ⟨cnt, ?_, ?_⟩
  · rw [← cnt, ← smul_eq_mul, ← sum_const]
    exact sum_le_sum fun e _ => (pair_work root w (c e.1) (c e.2) (r e.1) (r e.2)).1
  · refine (sum_le_sum (g := fun _ => (1:ℕ)) fun e _ =>
      (pair_work root w (c e.1) (c e.2) (r e.1) (r e.2)).2).trans ?_
    simp [cnt]

end Pair

section Joint

/-- Accumulate all incident vectors for a region, then use one coordinate
pass for subtraction, dot product, squared length and the two box endpoints.
Each region adds a square root, radius product and three scalar sums. -/
def jointRun (S : Finset K) (s : K → K → D → ℝ) (c : K → D → ℝ) (r : K → ℝ)
    (l u μ : K → D → ℝ) : ℝ × ℕ :=
  let g := fun a => ∑ b ∈ S, s a b
  let v := fun a => g a - μ a
  (∑ a ∈ S, (v a ⬝ᵥ c a - r a * euclid (v a) +
      ∑ k, min (μ a k * l a k) (μ a k * u a k)),
    ∑ _a ∈ S, ((∑ _b ∈ S, ∑ _k : D, 1) + (∑ _k : D, 9) + 5))

theorem joint_run (S : Finset K) (s : K → K → D → ℝ) {w : D → ℝ}
    (skew : ∀ a ∈ S, ∀ b ∈ S, s b a = -s a b)
    (dual : ∀ a ∈ S, ∀ b ∈ S, ∀ k, |s a b k| ≤ w k)
    (c : K → D → ℝ) (r : K → ℝ) (l u μ x : K → D → ℝ)
    (balls : ∀ a ∈ S, euclid (x a - c a) ≤ r a)
    (boxes : ∀ a ∈ S, ∀ k, l a k ≤ x a k ∧ x a k ≤ u a k) :
    (jointRun S s c r l u μ).1 ≤ pairs S (fun a b => distance w (x a) (x b)) := by
  refine le_trans ?_ (pairs_mono S (d := fun a b => s a b ⬝ᵥ x a - s a b ⬝ᵥ x b)
    fun a ha b hb => linear_le_distance (dual a ha b hb) _ _)
  rw [collect S s skew]
  exact sum_le_sum fun a ha => ball_box_floor (c := c a) _ (μ a) (balls a ha) (boxes a ha)

/-- Zero box multipliers give the ball support certificate. -/
theorem joint_balls (S : Finset K) (s : K → K → D → ℝ) (c : K → D → ℝ) (r : K → ℝ)
    (l u : K → D → ℝ) :
    (jointRun S s c r l u 0).1 =
      -(∑ a ∈ S, ((-(∑ b ∈ S, s a b)) ⬝ᵥ c a + r a * euclid (-(∑ b ∈ S, s a b)))) := by
  rw [← sum_neg_distrib]
  apply sum_congr rfl
  intro a _
  simp [euclid, neg_dotProduct, sub_eq_add_neg, add_comm]

theorem joint_work [Nonempty D] (S : Finset K) (s : K → K → D → ℝ) (c : K → D → ℝ)
    (r : K → ℝ) (l u μ : K → D → ℝ) :
    (jointRun S s c r l u μ).2 ≤ 15 * S.card^2 * Fintype.card D := by
  simp only [jointRun, sum_const, card_univ, smul_eq_mul, mul_one]
  by_cases he : S.card = 0
  · simp [he]
  have pos := Fintype.card_pos (α := D)
  have le := Nat.le_mul_of_pos_left (Fintype.card D) (Nat.pos_of_ne_zero he)
  rw [show 15 * S.card^2 * Fintype.card D = S.card * (15 * (S.card * Fintype.card D)) by ring]
  apply Nat.mul_le_mul_left
  omega

end Joint

section Keys

variable [DecidableEq K]

/-- Read the indexed scores once. Merge sort compares two stored scores.
Accumulate the requested prefix, charging also for taking it and reading it. -/
def orderedSum (S : Finset K) (m : ℕ) (v : K → ℤ) : ℤ × ℕ :=
  let cmp := fun i j => decide (v i ≤ v j)
  let xs := (S.toList.mergeSort cmp).take m
  ((xs.map v).sum, S.card + MergeWork.time cmp S.toList 1 + 3*xs.length + 1)

omit [DecidableEq K] in
private theorem ordered_work (S : Finset K) (m : ℕ) (v : K → ℤ) {r : ℕ} (h : S.card ≤ r) :
    (orderedSum S m v).2 ≤ 13*r*Nat.clog 2 r + 6*r + 2 := by
  let cmp := fun i j => decide (v i ≤ v j)
  have size : ((S.toList.mergeSort cmp).take m).length ≤ r := by
    rw [List.length_take, (List.mergeSort_perm _ _).length_eq, length_toList]
    exact (min_le_right _ _).trans h
  have limit := MergeWork.time_le cmp S.toList 1
  rw [length_toList] at limit
  change S.card + MergeWork.time cmp S.toList 1 +
    3*((S.toList.mergeSort cmp).take m).length + 1 ≤ _
  linarith only [size, limit, h, Nat.mul_le_mul h (Nat.clog_mono_right 2 h)]

/-- A prefix in integer score order realizes the real minimum, including
ties and repeated costs. A common nonnegative scale may be factored out. -/
theorem ordered_smallest (S : Finset K) {m : ℕ} (hm : m ≤ S.card)
    (v : K → ℤ) (f : K → ℝ) {u : ℝ} (hu : 0 ≤ u)
    (hf : ∀ i ∈ S, f i = u * (v i : ℝ)) :
    smallest S m f = u * ((orderedSum S m v).1 : ℝ) := by
  let cmp := fun i j => decide (v i ≤ v j)
  have uniq := (List.mergeSort_perm S.toList cmp).symm.nodup S.nodup_toList
  have he : (orderedSum S m v).1 = ∑ i ∈ CardinalityCore.cheapest S v m, v i :=
    (List.sum_toFinset v (uniq.sublist (List.take_sublist m _))).symm
  obtain ⟨sub, count, best⟩ := CardinalityCore.cheapest_spec S v m hm
  have scale (A : Finset K) (hA : A ⊆ S) :
      ∑ i ∈ A, f i = u * ((∑ i ∈ A, v i : ℤ) : ℝ) := by
    rw [Int.cast_sum, mul_sum]
    exact sum_congr rfl fun i hi => hf i (hA hi)
  rw [he]
  refine le_antisymm ((smallest_le sub count f).trans_eq (scale _ sub)) ?_
  rw [smallest, dite_eq_left hm]
  refine le_inf' _ _ fun W hw => ?_
  obtain ⟨hs, hc⟩ := mem_powersetCard.mp hw
  rw [scale W hs]
  exact mul_le_mul_of_nonneg_left (Int.cast_le.mpr (best W hs hc)) hu

omit [DecidableEq K] in
/-- Twice the selected pair sum in integer units. -/
def twicePairs (T : Finset K) (δ : K → K → ℤ) := ∑ a ∈ T, ∑ b ∈ T, δ a b

/-- Cache the selected pair sum at every node. A child only adds the
distances from the new region to the old selected set. -/
theorem update_pairs (T : Finset K) (δ : K → K → ℤ)
    (sym : ∀ a b, δ a b = δ b a) (diag : ∀ a, δ a a = 0) {a : K} (ha : a ∉ T) :
    twicePairs (insert a T) δ = twicePairs T δ + 2 * ∑ b ∈ T, δ a b := by
  have he : ∑ b ∈ T, δ b a = ∑ b ∈ T, δ a b :=
    sum_congr rfl fun b _ => sym b a
  simp only [twicePairs, sum_insert ha, diag, sum_add_distrib, he]
  ring

/-- Each eligible region gets one doubled score. Build this table before
the outer sort so its comparisons do not repeat the row calculations. -/
def keyRun (T R : Finset K) (m : ℕ) (δ : K → K → ℤ) (base : ℤ) : ℤ × ℕ :=
  let inner := fun a => orderedSum (R.erase a) (m-1) (δ a)
  let scores := fun a => 2 * (∑ b ∈ T, δ a b) + (inner a).1
  let outer := orderedSum R m scores
  (base + outer.1, (∑ a ∈ R, (T.card + (inner a).2 + 4)) + outer.2 + 1)

/-- Pair entries on a grid of step u yield keys on the grid of step u/2. -/
theorem integer_key (T R : Finset K) {m : ℕ} (hm : m ≤ R.card)
    (δ : K → K → ℤ) {u : ℝ} (hu : 0 ≤ u) :
    key T R m (fun a b => u * (δ a b : ℝ)) =
      u/2 * ((keyRun T R m δ (twicePairs T δ)).1 : ℝ) := by
  let v := fun a => 2 * (∑ b ∈ T, δ a b) + (orderedSum (R.erase a) (m-1) (δ a)).1
  have hrow (a : K) (ha : a ∈ R) :
      (∑ b ∈ T, u * (δ a b : ℝ)) +
        smallest (R.erase a) (m-1) (fun b => u * (δ a b : ℝ)) / 2 =
          u/2 * (v a : ℝ) := by
    have he : m-1 ≤ (R.erase a).card := by rw [card_erase_of_mem ha]; omega
    rw [ordered_smallest _ he (δ a) _ hu (fun _ _ => rfl), ← mul_sum]
    simp only [v, Int.cast_add, Int.cast_mul, Int.cast_ofNat, Int.cast_sum]
    ring
  rw [key, ordered_smallest R hm v _ (div_nonneg hu (by norm_num)) hrow]
  change pairs T (fun a b => u * (δ a b : ℝ)) + u/2 * ((orderedSum R m v).1 : ℝ) =
    u/2 * ((twicePairs T δ + (orderedSum R m v).1 : ℤ) : ℝ)
  simp only [pairs, twicePairs, Int.cast_add, Int.cast_sum, ← mul_sum]
  ring

private theorem key_work (T R : Finset K) (m : ℕ) (δ : K → K → ℤ) (base : ℤ)
    {r t : ℕ} (ht : T.card ≤ t+1) (hr : R.card ≤ r) :
    let C := 13*r*Nat.clog 2 r + 6*r + 2
    (keyRun T R m δ base).2 ≤ r * (t+1 + C + 4) + C + 1 := by
  intro C
  have he (a : K) : (orderedSum (R.erase a) (m-1) (δ a)).2 ≤ C :=
    ordered_work _ _ _ ((card_le_card (erase_subset a R)).trans hr)
  refine Nat.add_le_add_right (Nat.add_le_add ?_ (ordered_work _ _ _ hr)) 1
  refine le_trans ?_ (Nat.mul_le_mul_right _ hr)
  rw [← smul_eq_mul, ← sum_const]
  exact sum_le_sum fun a _ => Nat.add_le_add_right (Nat.add_le_add ht (he a)) _

/-- Downward rounding on a common grid. -/
def gridFloor (u x : ℝ) := u * (⌊x/u⌋ : ℝ)

theorem grid_le {u : ℝ} (hu : 0 < u) (x : ℝ) : gridFloor u x ≤ x := by
  rw [gridFloor, mul_comm]
  exact (le_div_iff₀ hu).mp (Int.floor_le _)

/-- The key grid is fine enough to leave the rounded pair sum unchanged.
Rounding the maximum with an optional certificate therefore still gives
a record above the pair sum and below every common upper bound. -/
theorem rounded_record (T : Finset K) (δ : K → K → ℝ) {u : ℝ} (hu : 0 < u)
    {L z : ℝ} (pair : pairs T δ ≤ z) (joint : L ≤ z) :
    let d := fun a b => gridFloor u (δ a b)
    let record := gridFloor (u/2) (max (pairs T d) L)
    pairs T d ≤ record ∧ record ≤ z := by
  intro d record
  have half : 0 < u/2 := by positivity
  have lattice := integer_key T (∅ : Finset K) (Nat.zero_le _) (fun a b => ⌊δ a b/u⌋) hu.le
  rw [key_leaf] at lattice
  have exactGrid : ∃ k : ℤ, pairs T d = (u/2) * k := ⟨_, lattice⟩
  obtain ⟨k, hk⟩ := exactGrid
  constructor
  · have below : k ≤ ⌊max (pairs T d) L / (u/2)⌋ :=
      Int.le_floor.mpr ((le_div_iff₀ half).mpr (by rw [mul_comm, ← hk]; exact le_max_left _ _))
    exact hk.le.trans (mul_le_mul_of_nonneg_left (Int.cast_le.mpr below) half.le)
  · have h : pairs T d ≤ pairs T δ :=
      pairs_mono T fun a _ b _ => grid_le hu (δ a b)
    exact (grid_le half _).trans (max_le (h.trans pair) joint)

end Keys

section Children

variable [LinearOrder K]

/-- Insert one region and retain only its eligible successors. Charge for
the filter, the selected-sum update, and the child's integer key. -/
def childRun (T R : Finset K) (a : K) (m : ℕ) (δ : K → K → ℤ) (base : ℤ) : ℤ × ℕ :=
  let next := base + 2 * ∑ b ∈ T, δ a b
  let result := keyRun (insert a T) (R.filter (a < ·)) m δ next
  (result.1, R.card + T.card + 4 + result.2)

theorem child_key {T R : Finset K} (dis : Disjoint T R) {a : K} (ha : a ∈ R)
    {m : ℕ} (hm : m ≤ (R.filter (a < ·)).card)
    (δ : K → K → ℤ) (sym : ∀ i j, δ i j = δ j i) (diag : ∀ i, δ i i = 0)
    {u : ℝ} (hu : 0 ≤ u) :
    key (insert a T) (R.filter (a < ·)) m (fun i j => u * (δ i j : ℝ)) =
      u/2 * ((childRun T R a m δ (twicePairs T δ)).1 : ℝ) := by
  rw [integer_key _ _ hm δ hu, update_pairs T δ sym diag (disjoint_right.mp dis ha)]
  rfl

/-- The parent has at least two selected or eligible regions in total.
This includes the last step with just one eligible region. -/
theorem child_work (T R : Finset K) {a : K} (ha : a ∈ R) (m : ℕ)
    (δ : K → K → ℤ) (base : ℤ) (size : 2 ≤ T.card + R.card) :
    (childRun T R a m δ base).2 ≤
      54 * R.card * (T.card + R.card * Nat.clog 2 R.card) := by
  have one := card_pos.mpr ⟨a,ha⟩
  have basele : R.card ≤ T.card + R.card * Nat.clog 2 R.card := by
    by_cases hz : Nat.clog 2 R.card = 0
    · have h := Nat.le_pow_clog (by decide : 1 < 2) R.card
      rw [hz, pow_zero] at h
      omega
    · exact le_add_left (Nat.le_mul_of_pos_right _ (Nat.pos_of_ne_zero hz))
  refine (Nat.add_le_add_left (key_work _ _ m δ _ (card_insert_le a T)
    (card_filter_le R (a < ·))) (R.card + T.card + 4)).trans ?_
  have hsq := Nat.mul_le_mul_left R.card basele
  have hr := Nat.le_mul_of_pos_left R.card one
  have ht := Nat.le_mul_of_pos_left T.card one
  have hlog := Nat.le_mul_of_pos_left (R.card * Nat.clog 2 R.card) one
  linarith only [hsq, hr, ht, hlog, one, Nat.zero_le (R.card * T.card),
    Nat.zero_le (R.card * (R.card * Nat.clog 2 R.card))]

end Children
end Minlp.ExclusiveRegions
