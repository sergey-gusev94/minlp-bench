module

public import Minlp.TransportFloorPath
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# Conditioned transportation on complete assignment grids

The northwest corner rule fills a row and column prefix up to the smaller
of their two masses. This gives an explicit allocation. Summation by parts
first over rows and then over columns proves its optimality for signed
rank-one costs plus row offsets. A zero-slope row absorbs excess capacity.
-/

noncomputable section
namespace Minlp.TransportFloor
open Finset

variable {I J : Type*}

section Sorted
variable [LinearOrder I] [LinearOrder J]

def cut (S : Finset I) (i : I) := S.filter (· ≤ i)
def prior (S : Finset I) (i : I) := S.filter (· < i)

private theorem cut_insert {i k : I} {S : Finset I} (h : k < i) :
    cut (insert i S) k = cut S k := by simp [cut, filter_insert, h.not_ge]

private theorem cut_all {i : I} {S : Finset I} (h : ∀ k ∈ S, k < i) :
    cut (insert i S) i = insert i S := by
  unfold cut
  apply filter_true_of_mem
  intro k hk
  rcases mem_insert.mp hk with rfl | hk
  · exact le_rfl
  · exact (h k hk).le

private theorem telescope (F : Finset I → ℝ) (S : Finset I) :
    ∑ i ∈ S, (F (cut S i) - F (prior S i)) = F S - F ∅ := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert i S h ih =>
    have ni : i ∉ S := fun hi => (h i hi).false
    have hp : prior (insert i S) i = S := by
      simp only [prior, filter_insert, lt_irrefl, ite_false]
      exact filter_true_of_mem h
    rw [sum_insert ni, cut_all h, hp]
    have E : ∀ k ∈ S, prior (insert i S) k = prior S k := by
      intro k hk
      simp [prior, filter_insert, (h k hk).not_gt]
    rw [sum_congr (s₁ := S) (s₂ := S) (g := fun k => F (cut S k) - F (prior S k))
      rfl (by intro k hk; rw [cut_insert (h k hk), E k hk]), ih]
    ring

private theorem sum_cut (F : Finset I → ℝ) (S : Finset I) (k : I) :
    ∑ i ∈ cut S k, (F (cut S i) - F (prior S i)) = F (cut S k) - F ∅ := by
  rw [← telescope F (cut S k)]
  apply sum_congr rfl
  intro i hi
  have hik := (mem_filter.mp hi).2
  have hc : cut (cut S k) i = cut S i := by
    ext x
    simp only [cut, mem_filter]
    exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, h.2.trans hik⟩, h.2⟩⟩
  have hp : prior (cut S k) i = prior S i := by
    ext x
    simp only [cut, prior, mem_filter]
    exact ⟨fun h => ⟨h.1.1, h.2⟩, fun h => ⟨⟨h.1, h.2.le.trans hik⟩, h.2⟩⟩
  rw [hc, hp]

private theorem prefix_price {a z : I → ℝ} {S : Finset I}
    (ord : ∀ i ∈ S, ∀ j ∈ S, i < j → a j ≤ a i)
    (dom : ∀ i ∈ S, 0 ≤ ∑ k ∈ cut S i, z k)
    (p : ℝ) (lo : ∀ i ∈ S, p ≤ a i) :
    p * (∑ i ∈ S, z i) ≤ ∑ i ∈ S, a i * z i := by
  induction S using Finset.induction_on_max generalizing p with
  | empty => simp
  | insert i S h ih =>
    have ni : i ∉ S := fun hi => (h i hi).false
    have sub : S ⊆ insert i S := subset_insert _ _
    have last := dom i (mem_insert_self _ _)
    rw [cut_all h] at last
    have prev := ih (fun k hk j hj => ord k (sub hk) j (sub hj))
      (by intro k hk; simpa only [cut_insert (h k hk)] using dom k (sub hk))
      (a i) (fun k hk => ord k (sub hk) i (mem_insert_self _ _) (h k hk))
    refine (mul_le_mul_of_nonneg_right (lo i (mem_insert_self _ _)) last).trans ?_
    rw [sum_insert ni, sum_insert ni, mul_add]
    exact add_le_add le_rfl prev

private theorem dominance {a x y : I → ℝ} {S : Finset I}
    (ord : ∀ i ∈ S, ∀ j ∈ S, i < j → a j ≤ a i)
    (dom : ∀ i ∈ S, ∑ k ∈ cut S i, y k ≤ ∑ k ∈ cut S i, x k)
    (eq : ∑ k ∈ S, x k = ∑ k ∈ S, y k) :
    ∑ k ∈ S, a k * y k ≤ ∑ k ∈ S, a k * x k := by
  rcases S.eq_empty_or_nonempty with h | h
  · simp [h]
  obtain ⟨i, _, lo⟩ := exists_min_image S a h
  have aux := prefix_price (z := fun k => x k - y k) ord
    (by intro j hj; rw [sum_sub_distrib]; exact sub_nonneg.mpr (dom j hj)) (a i) lo
  simpa only [mul_sub, sum_sub_distrib, eq, sub_self, mul_zero, sub_nonneg] using aux

/-- The mass shared by two intervals of the common running total. -/
def northwest (S : Finset I) (T : Finset J) (r : I → ℝ) (b : J → ℝ) (i : I) (j : J) : ℝ :=
  let F := fun (A : Finset I) (B : Finset J) => min (∑ k ∈ A, r k) (∑ l ∈ B, b l)
  (F (cut S i) (cut T j) - F (cut S i) (prior T j)) -
    (F (prior S i) (cut T j) - F (prior S i) (prior T j))

variable {S : Finset I} {T : Finset J} {r a : I → ℝ} {b d : J → ℝ}
  {u : I → J → ℝ}

private theorem sums {i : I} (hi : i ∈ S) (f : I → ℝ) :
    ∑ k ∈ cut S i, f k = f i + ∑ k ∈ prior S i, f k := by
  have eq : cut S i = insert i (prior S i) := by
    ext x
    simp only [mem_insert, cut, prior, mem_filter]
    constructor
    · rintro ⟨hx,h⟩
      exact (lt_or_eq_of_le h).elim (fun hl => .inr ⟨hx,hl⟩) .inl
    · rintro (rfl | ⟨hx,h⟩)
      · exact ⟨hi, le_rfl⟩
      · exact ⟨hx,h.le⟩
  rw [eq, sum_insert (by simp [prior])]

omit [LinearOrder I] in
private theorem partial_nonneg {A : Finset I} (hr : ∀ i ∈ S, 0 ≤ r i) (h : A ⊆ S) :
    0 ≤ ∑ k ∈ A, r k := sum_nonneg fun i hi => hr i (h hi)

private theorem min_diff {x y s t : ℝ} (h : x ≤ y) (k : s ≤ t) :
    0 ≤ min y t - min y s - (min x t - min x s) := by
  rcases le_total t x with tx | xt
  · rw [min_eq_right (tx.trans h), min_eq_right (k.trans (tx.trans h)),
      min_eq_right tx, min_eq_right (k.trans tx), sub_self]
  rcases le_total x s with xs | sx
  · rw [min_eq_left xt, min_eq_left xs, sub_self, sub_zero]
    exact sub_nonneg.mpr (min_le_min le_rfl k)
  rw [min_eq_left xt, min_eq_right sx, min_eq_right (sx.trans h)]
  exact sub_nonneg.mpr (sub_le_sub (le_min h xt) le_rfl)

theorem northwest_nonneg (hr : ∀ i ∈ S, 0 ≤ r i) (hb : ∀ j ∈ T, 0 ≤ b j)
    (i : I) (hi : i ∈ S) (j : J) (hj : j ∈ T) : 0 ≤ northwest S T r b i j := by
  apply min_diff
  · rw [sums hi]
    exact le_add_of_nonneg_left (hr i hi)
  · rw [sums hj]
    exact le_add_of_nonneg_left (hb j hj)

private theorem swap (S : Finset I) (T : Finset J) (r : I → ℝ) (b : J → ℝ)
    (i : I) (j : J) : northwest S T r b i j = northwest T S b r j i := by
  simp only [northwest]
  rw [min_comm (∑ k ∈ cut S i, r k), min_comm (∑ k ∈ cut S i, r k),
    min_comm (∑ k ∈ prior S i, r k), min_comm (∑ k ∈ prior S i, r k)]
  ring

private theorem width (hr : ∀ i ∈ S, 0 ≤ r i)
    (eq : ∑ i ∈ S, r i = ∑ j ∈ T, b j) (i : I) (hi : i ∈ S) :
    ∑ j ∈ T, northwest S T r b i j = r i := by
  let F (A : Finset I) (B : Finset J) := min (∑ k ∈ A, r k) (∑ l ∈ B, b l)
  have f (A : Finset I) (ha : A ⊆ S) : F A T - F A ∅ = ∑ k ∈ A, r k := by
    have h : ∑ k ∈ A, r k ≤ ∑ j ∈ T, b j := by
      rw [← eq]
      exact sum_le_sum_of_subset_of_nonneg ha fun k hk _ => hr k hk
    unfold F
    rw [sum_empty, min_eq_right (partial_nonneg hr ha), min_eq_left h, sub_zero]
  simp only [northwest, sum_sub_distrib]
  have h := telescope (F (cut S i)) T
  have k := telescope (F (prior S i)) T
  rw [f (cut S i) (filter_subset _ _)] at h
  rw [f (prior S i) (filter_subset _ _)] at k
  simp only [F, sum_sub_distrib] at h k
  rw [h,k,sums hi, add_sub_cancel_right]

/-- Northwest corner rule in cumulative form. Every initial rectangle
is saturated to the maximum mass that its margins permit. -/
theorem saturated (hr : ∀ i ∈ S, 0 ≤ r i) (hb : ∀ j ∈ T, 0 ≤ b j)
    (k : I) (l : J) :
    ∑ i ∈ cut S k, ∑ j ∈ cut T l, northwest S T r b i j =
      min (∑ i ∈ cut S k, r i) (∑ j ∈ cut T l, b j) := by
  let F (A : Finset I) (B : Finset J) := min (∑ i ∈ A, r i) (∑ j ∈ B, b j)
  have f (A : Finset I) (ha : A ⊆ S) :
      ∑ j ∈ cut T l, (F A (cut T j) - F A (prior T j)) = F A (cut T l) := by
    rw [sum_cut]
    have zero : F A ∅ = 0 := by
      unfold F
      rw [sum_empty, min_eq_right (partial_nonneg hr ha)]
    rw [zero, sub_zero]
  have zero : F ∅ (cut T l) = 0 := by
    unfold F
    rw [sum_empty, min_eq_left (partial_nonneg hb (A := cut T l) (filter_subset _ _))]
  calc
    _ = ∑ i ∈ cut S k, (F (cut S i) (cut T l) - F (prior S i) (cut T l)) := by
      apply sum_congr rfl
      intro i _
      rw [← f _ (show cut S i ⊆ S from filter_subset _ _),
          ← f _ (show prior S i ⊆ S from filter_subset _ _), ← sum_sub_distrib]
      rfl
    _ = _ := by
      rw [sum_cut (fun A => F A (cut T l)), zero, sub_zero]

end Sorted

/-- Supply constraints are exact. The capacity constraints become equalities
once the dummy row is included. -/
structure Balanced (S : Finset I) (T : Finset J) (r : I → ℝ) (b : J → ℝ)
    (u : I → J → ℝ) : Prop where
  pos : ∀ i ∈ S, ∀ j ∈ T, 0 ≤ u i j
  row : ∀ i ∈ S, ∑ j ∈ T, u i j = r i
  col : ∀ j ∈ T, ∑ i ∈ S, u i j = b j

variable {S : Finset I} {T : Finset J} {r a : I → ℝ} {b d : J → ℝ}
  {u : I → J → ℝ}

theorem Balanced.rect (hu : Balanced S T r b u) {A : Finset I} {B : Finset J}
    (ha : A ⊆ S) (hb : B ⊆ T) :
    ∑ i ∈ A, ∑ j ∈ B, u i j ≤ min (∑ i ∈ A, r i) (∑ j ∈ B, b j) := by
  apply le_min
  · apply sum_le_sum
    intro i hi
    rw [← hu.row _ (ha hi)]
    exact sum_le_sum_of_subset_of_nonneg hb fun j hj _ => hu.pos i (ha hi) j hj
  · rw [sum_comm]
    apply sum_le_sum
    intro j hj
    rw [← hu.col _ (hb hj)]
    exact sum_le_sum_of_subset_of_nonneg ha fun i hi _ => hu.pos i hi j (hb hj)

/-- Cost of the slope part, independent of all row offsets. -/
def rankCost (S : Finset I) (T : Finset J) (a : I → ℝ) (d : J → ℝ)
    (u : I → J → ℝ) : ℝ :=
  ∑ i ∈ S, ∑ j ∈ T, (a i * d j) * u i j

section Optimal
variable [LinearOrder I] [LinearOrder J]

theorem northwest_balanced (hr : ∀ i ∈ S, 0 ≤ r i) (hb : ∀ j ∈ T, 0 ≤ b j)
    (eq : ∑ i ∈ S, r i = ∑ j ∈ T, b j) :
    Balanced S T r b (northwest S T r b) := by
  refine ⟨northwest_nonneg hr hb, width hr eq, ?_⟩
  intro j hj
  simp_rw [swap S T r b]
  exact width hb eq.symm j hj

theorem northwest_optimal (hr : ∀ i ∈ S, 0 ≤ r i) (hb : ∀ j ∈ T, 0 ≤ b j)
    (eq : ∑ i ∈ S, r i = ∑ j ∈ T, b j)
    (rows : ∀ i ∈ S, ∀ k ∈ S, i < k → a k ≤ a i)
    (cols : ∀ j ∈ T, ∀ l ∈ T, j < l → d j ≤ d l)
    (hu : Balanced S T r b u) :
    rankCost S T a d (northwest S T r b) ≤ rankCost S T a d u := by
  let w := northwest S T r b
  have hw : Balanced S T r b w := northwest_balanced hr hb eq
  let v (z : I → J → ℝ) (j : J) := ∑ i ∈ S, a i * z i j
  have total (z : I → J → ℝ) (hz : Balanced S T r b z) :
      ∑ j ∈ T, v z j = ∑ i ∈ S, a i * r i := by
    unfold v
    rw [sum_comm]
    apply sum_congr rfl
    intro i hi
    rw [← mul_sum, hz.row _ hi]
  have dom (l : J) (_ : l ∈ T) :
      ∑ j ∈ cut T l, v u j ≤ ∑ j ∈ cut T l, v w j := by
    unfold v
    rw [sum_comm, sum_comm (s := cut T l) (t := S)]
    simp_rw [← mul_sum]
    apply dominance rows
    · intro i _
      unfold w
      rw [saturated hr hb]
      exact hu.rect (filter_subset _ _) (filter_subset _ _)
    · rw [sum_comm, sum_comm (s := S)]
      exact sum_congr rfl fun j hj =>
        (hw.col _ (mem_filter.mp hj).1).trans (hu.col _ (mem_filter.mp hj).1).symm
  have h := dominance (a := fun j => -d j)
    (fun j hj l hl jl => neg_le_neg (cols j hj l hl jl)) dom
    ((total w hw).trans (total u hu).symm)
  have rewrite (z : I → J → ℝ) :
      ∑ j ∈ T, -d j * v z j = -rankCost S T a d z := by
    unfold v rankCost
    simp_rw [neg_mul, sum_neg_distrib, mul_sum]
    rw [sum_comm]
    simp only [mul_left_comm, mul_assoc]
  rw [rewrite, rewrite, neg_le_neg_iff] at h
  exact h
end Optimal

structure Feasible (S : Finset I) (T : Finset J) (r : I → ℝ) (b : J → ℝ)
    (u : I → J → ℝ) : Prop where
  pos : ∀ i ∈ S, ∀ j ∈ T, 0 ≤ u i j
  row : ∀ i ∈ S, ∑ j ∈ T, u i j = r i
  cap : ∀ j ∈ T, ∑ i ∈ S, u i j ≤ b j

def cost (S : Finset I) (T : Finset J) (r : I → ℝ) (q u : I → J → ℝ) : ℝ :=
  ∑ i ∈ S, ∑ j ∈ T, (q i j / r i) * u i j

/-- A negative residual capacity or insufficient total space
rules out the selected option. -/
theorem Feasible.necessary (hu : Feasible S T r b u) :
    (∀ j ∈ T, 0 ≤ b j) ∧ ∑ i ∈ S, r i ≤ ∑ j ∈ T, b j := by
  constructor
  · exact fun j hj => (sum_nonneg fun i hi => hu.pos i hi j hj).trans (hu.cap j hj)
  · have h := sum_le_sum hu.cap
    rw [sum_comm] at h
    exact (sum_congr rfl hu.row).symm.le.trans h

/-- A one-hot assignment of all remaining items gives a feasible fractional
plan, with exactly its conditional interaction cost. -/
theorem completion [DecidableEq J] (q : I → J → ℝ)
    (hr : ∀ i ∈ S, 0 < r i) {x : I → J} (hx : ∀ i ∈ S, x i ∈ T)
    (cap : ∀ j ∈ T, ∑ i ∈ S with x i = j, r i ≤ b j) :
    let w := fun i j => if x i = j then r i else 0
    Feasible S T r b w ∧ cost S T r q w = ∑ i ∈ S, q i (x i) := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_⟩
  · intro i hi j _
    split
    · exact (hr i hi).le
    · exact le_rfl
  · intro i hi
    simp [hx i hi]
  · intro j hj
    simpa only [sum_filter] using cap j hj
  · unfold cost
    apply sum_congr rfl
    intro i hi
    simp [mul_ite, hx i hi, (hr i hi).ne']

theorem residual [DecidableEq I] [DecidableEq J] {i : I} (hi : i ∈ S)
    (x : I → J) (cap : ∀ j ∈ T, ∑ k ∈ S with x k = j, r k ≤ b j) :
    ∀ j ∈ T, ∑ k ∈ S.erase i with x k = j, r k ≤ b j - if x i = j then r i else 0 := by
  intro j hj
  rw [le_sub_iff_add_le, sum_filter, sum_erase_add _ _ hi, ← sum_filter]
  exact cap j hj

theorem offsets {q : I → J → ℝ} {α : I → ℝ} (hr : ∀ i ∈ S, 0 < r i)
    (factor : ∀ i ∈ S, ∀ j ∈ T, q i j = α i + r i * a i * d j)
    (hu : Feasible S T r b u) :
    cost S T r q u = (∑ i ∈ S, α i) + rankCost S T a d u := by
  unfold cost rankCost
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  have h : α i = ∑ j ∈ T, (α i / r i) * u i j := by
    rw [← mul_sum, hu.row _ hi, div_mul_cancel₀ _ (hr _ hi).ne']
  rw [h, ← sum_add_distrib]
  apply sum_congr rfl
  intro j hj
  rw [factor i hi j hj]
  have hn := (hr i hi).ne'
  field_simp

theorem dual_prices (C : I → J → ℝ) (p : I → ℝ) (h : J → ℝ)
    (dual : ∀ i ∈ S, ∀ j ∈ T, p i + h j ≤ C i j)
    (hu : Balanced S T (fun _ => 1) (fun _ => 1) u) :
    (∑ i ∈ S, p i) + ∑ j ∈ T, h j ≤ ∑ i ∈ S, ∑ j ∈ T, C i j * u i j := by
  have rows : ∑ i ∈ S, ∑ j ∈ T, p i * u i j = ∑ i ∈ S, p i := by
    apply sum_congr rfl
    intro i hi
    rw [← mul_sum, hu.row _ hi, mul_one]
  have cols : ∑ i ∈ S, ∑ j ∈ T, h j * u i j = ∑ j ∈ T, h j := by
    rw [sum_comm]
    apply sum_congr rfl
    intro j hj
    rw [← mul_sum, hu.col _ hj, mul_one]
  rw [← rows, ← cols, ← sum_add_distrib]
  apply sum_le_sum
  intro i hi
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro j hj
  rw [← add_mul]
  exact mul_le_mul_of_nonneg_right (dual i hi j hj) (hu.pos i hi j hj)

section Dummy
variable [LinearOrder I] [LinearOrder J] {z : I}

omit [LinearOrder J] in
private theorem discard (hz : z ∉ S) (hw : Balanced (insert z S) T r b u) :
    Feasible S T r b u := by
  refine ⟨fun i hi => hw.pos _ (mem_insert_of_mem hi),
    fun i hi => hw.row _ (mem_insert_of_mem hi), ?_⟩
  intro j hj
  have h := hw.col j hj
  rw [sum_insert hz] at h
  exact (le_add_of_nonneg_left (hw.pos _ (mem_insert_self _ _) _ hj)).trans_eq h

omit [LinearOrder J] in
private theorem slack (hz : z ∉ S) (mass : r z = (∑ j ∈ T, b j) - ∑ i ∈ S, r i)
    (hu : Feasible S T r b u) :
    Balanced (insert z S) T r b (fun i j => if i = z then b j - ∑ k ∈ S, u k j else u i j) := by
  constructor
  · intro i hi j hj
    rcases mem_insert.mp hi with rfl | h
    · simpa using sub_nonneg.mpr (hu.cap j hj)
    · have hn : i ≠ z := by rintro rfl; contradiction
      simpa [hn] using hu.pos i h j hj
  · intro i hi
    rcases mem_insert.mp hi with rfl | h
    · simp only [↓reduceIte, sum_sub_distrib, mass]
      rw [sum_comm, sum_congr rfl hu.row]
    · have hn : i ≠ z := by rintro rfl; contradiction
      simpa [hn] using hu.row i h
  · intro j _
    rw [sum_insert hz, ite_eq_left rfl]
    have h : ∀ i ∈ S, i ≠ z := by rintro i hi rfl; contradiction
    rw [sum_congr (s₁ := S) (s₂ := S)
      (f := fun i => if i = z then b j - ∑ k ∈ S, u k j else u i j) (g := fun i => u i j) rfl
      (by intro i hi; rw [ite_eq_right (h i hi)]), sub_add_cancel]

omit [LinearOrder J] in
private theorem zero_price (hz : z ∉ S) (az : a z = 0) {v : I → J → ℝ}
    (same : ∀ i ∈ S, ∀ j ∈ T, v i j = u i j) :
    rankCost (insert z S) T a d v = rankCost S T a d u := by
  unfold rankCost
  rw [sum_insert hz, az]
  simp only [zero_mul, sum_const_zero, zero_add]
  exact sum_congr rfl fun i hi => sum_congr rfl fun j hj => by rw [same i hi j hj]

/-- The index z is placed in slope order among the real rows, even for
negative slopes. The two mass conditions suffice for feasibility. -/
theorem greedy {q : I → J → ℝ} {α : I → ℝ}
    (hz : z ∉ S) (mass : r z = (∑ j ∈ T, b j) - ∑ i ∈ S, r i)
    (az : a z = 0) (hr : ∀ i ∈ S, 0 < r i) (hb : ∀ j ∈ T, 0 ≤ b j)
    (room : ∑ i ∈ S, r i ≤ ∑ j ∈ T, b j)
    (rows : ∀ i ∈ insert z S, ∀ k ∈ insert z S, i < k → a k ≤ a i)
    (cols : ∀ j ∈ T, ∀ l ∈ T, j < l → d j ≤ d l)
    (factor : ∀ i ∈ S, ∀ j ∈ T, q i j = α i + r i * a i * d j) :
    let w := northwest (insert z S) T r b
    Feasible S T r b w ∧ ∀ v, Feasible S T r b v → cost S T r q w ≤ cost S T r q v := by
  have pos : ∀ i ∈ insert z S, 0 ≤ r i := by
    intro i hi
    rcases mem_insert.mp hi with rfl | h
    · exact (sub_nonneg.mpr room).trans_eq mass.symm
    · exact (hr _ h).le
  have eq : ∑ i ∈ insert z S, r i = ∑ j ∈ T, b j := by rw [sum_insert hz, mass, sub_add_cancel]
  have feasible := discard hz (northwest_balanced pos hb eq)
  refine ⟨feasible, ?_⟩
  intro v hv
  rw [offsets hr factor feasible, offsets hr factor hv]
  apply add_le_add le_rfl
  have cmp := northwest_optimal pos hb eq rows cols (slack hz mass hv)
  rw [zero_price hz az (u := northwest (insert z S) T r b) (fun _ _ _ _ => rfl),
    zero_price hz az (u := v) (by
      intro i hi j _
      rw [ite_eq_right (show i ≠ z by rintro rfl; contradiction)])] at cmp
  exact cmp
end Dummy

/-- A residual component either has a certified transportation optimum
(for instance from `greedy`) or a unit assignment dual. The bin supplies
are checked on the chosen assignment, using `residual` in its own component. -/
def Certificate [DecidableEq J] (S : Finset I) (T : Finset J) (x : I → J)
    (q : I → J → ℝ) (L : ℝ) : Prop :=
  (∃ (r : I → ℝ) (b : J → ℝ), (∀ i ∈ S, 0 < r i) ∧ (∀ j ∈ T, ∑ i ∈ S with x i = j, r i ≤ b j) ∧
    ∀ u, Feasible S T r b u → L ≤ cost S T r q u) ∨
  ((∀ j ∈ T, ∑ i ∈ S with x i = j, (1 : ℝ) = 1) ∧
    ∃ (p : I → ℝ) (h : J → ℝ), (∀ i ∈ S, ∀ j ∈ T, p i + h j ≤ q i j) ∧ L = (∑ i ∈ S, p i) + ∑ j ∈ T, h j)

theorem Certificate.lower [DecidableEq J] {x : I → J} {q : I → J → ℝ} {L : ℝ}
    (cert : Certificate S T x q L) (hx : ∀ i ∈ S, x i ∈ T) :
    L ≤ ∑ i ∈ S, q i (x i) := by
  rcases cert with ⟨r,b,pos,cap,lower⟩ | ⟨unit,p,h,dual,rfl⟩
  · obtain ⟨feas,eq⟩ := completion q pos hx cap
    exact (lower _ feas).trans_eq eq
  · let y := fun i j => if x i = j then (1 : ℝ) else 0
    have match_unit : Balanced S T (fun _ => 1) (fun _ => 1) y := by
      refine ⟨?_,?_,?_⟩
      · intro i _ j _
        unfold y
        split <;> norm_num
      · intro i hi
        simp [y,hx _ hi]
      · intro j hj
        simpa only [y,sum_filter] using unit _ hj
    refine (dual_prices q p h dual match_unit).trans_eq ?_
    apply sum_congr rfl
    intro i hi
    simp [y,mul_ite,hx _ hi]

/-- Sum the residual component prices, then charge half of the resulting
conditional cost to each selected option. Components may mix unit and
capacitated grids. Empty residual sets are permitted. -/
theorem grid_bound {A D : Type*} [DecidableEq A] [DecidableEq I] [DecidableEq D]
    [DecidableEq J] (F : Costs A) (K : Finset I) (groups : Finset D) (group : I → D)
    (bins : A → D → Finset J) (cell : I → J → A) (x : I → J)
    (price : A → D → ℝ) (selected : I → A)
    (pick : ∀ i, selected i = cell i (x i)) (injective : Set.InjOn selected K)
    (cover : ∀ i ∈ K, group i ∈ groups)
    (allowed : ∀ i ∈ K, ∀ j ∈ K.erase i, x j ∈ bins (selected i) (group j))
    (cert : ∀ i ∈ K, ∀ g ∈ groups,
      Certificate ((K.erase i).filter fun j => group j = g) (bins (selected i) g)
        x (fun j l => F.q (selected i) (cell j l)) (price (selected i) g)) :
    F.c + ∑ i ∈ K, (F.e (selected i) + (∑ g ∈ groups, price (selected i) g) / 2) ≤
      F.value (K.image selected) := by
  let T := fun v => ∑ g ∈ groups, price v g
  have lower (v : A) (hv : v ∈ K.image selected) : T v ≤ F.cross (K.image selected) v := by
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hv
    unfold Costs.cross
    rw [sum_image injective, ← sum_erase_add K _ hi, F.diag, add_zero]
    have part (g : D) (hg : g ∈ groups) : price (selected i) g ≤
        ∑ j ∈ K.erase i with group j = g, F.q (selected i) (selected j) := by
      refine ((cert i hi g hg).lower ?_).trans_eq ?_
      · intro j hj
        obtain ⟨hj,e⟩ := mem_filter.mp hj
        rw [← e]
        exact allowed i hi j hj
      · exact sum_congr rfl fun j _ => by rw [← pick]
    have bound := sum_le_sum part
    rw [sum_fiberwise_of_maps_to (fun j hj => cover j (mem_erase.mp hj).2)] at bound
    exact bound
  have h := F.conditioned (K.image selected) T lower
  rw [sum_image injective] at h
  exact h

end Minlp.TransportFloor
