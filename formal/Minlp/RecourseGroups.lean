module

public import Minlp.ReachableCurvature

@[expose] public section

/-!
# Quadratic representation for proportional projected loadings

See Supplement B, `reachable-recourse-curvature`. A group uses the scalar
score as coordinate. Each term's linear map on the real line supplies the
signed proportionality factor. The constant part of its score is absorbed
in the offset. Distinct breakpoints are collected in a finite set, so
coincident thresholds and either sign of loading are allowed.
-/

noncomputable section
namespace Minlp.ReachableCurvature
open Set

structure Group (ι : Type*) where
  A : ℝ
  B : ℝ
  lt : A < B
  q : ι → Term ℝ

namespace Group

variable {ι : Type*} [Fintype ι] (G : Group ι)

private theorem scalar (q : Term ℝ) (t : ℝ) : q.b t = t * q.b 1 := by
  simpa using q.b.map_smul t (1 : ℝ)

private theorem ne (q : Term ℝ) : q.b 1 ≠ 0 := by
  intro h
  exact q.proper (ContinuousLinearMap.ext fun x => by simp [scalar q x, h])

def threshold (q : Term ℝ) (u : ℝ) := (q.a + q.d * u) / q.b 1

private theorem diff (q : Term ℝ) (t u : ℝ) :
    q.raw t - u = (t - threshold q u) * q.b 1 / q.d := by
  unfold Term.raw threshold
  rw [scalar q t]
  field_simp [ne q, q.pos.ne']
  ring

def breaks : Finset ℝ :=
  insert G.A (insert G.B
    (((Finset.univ.image fun i => threshold (G.q i) (G.q i).lo) ∪
      (Finset.univ.image fun i => threshold (G.q i) (G.q i).hi)).filter
        fun x => x ∈ Icc G.A G.B))

lemma left_mem : G.A ∈ G.breaks := Finset.mem_insert_self _ _
lemma right_mem : G.B ∈ G.breaks := Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)

lemma inside {x : ℝ} (hx : x ∈ G.breaks) : x ∈ Icc G.A G.B := by
  simp only [breaks, Finset.mem_insert, Finset.mem_filter] at hx
  rcases hx with rfl | rfl | h
  · exact ⟨le_rfl, G.lt.le⟩
  · exact ⟨G.lt.le, le_rfl⟩
  · exact h.2

/-- A segment is indexed by its left endpoint. -/
abbrev Segment := ↥(G.breaks.erase G.B)

lemma segment_count : Fintype.card G.Segment + 1 = G.breaks.card ∧
    Fintype.card G.Segment ≤ 2 * Fintype.card ι + 1 := by
  rw [Fintype.card_coe]
  have hc := Finset.card_erase_add_one G.right_mem
  refine ⟨hc, ?_⟩
  have hb : G.breaks.card ≤ 2 * Fintype.card ι + 2 := by
    unfold breaks
    refine le_trans (Finset.card_insert_le _ _) (Nat.add_le_add_right ?_ 1)
    refine le_trans (Finset.card_insert_le _ _) (Nat.add_le_add_right ?_ 1)
    refine le_trans (Finset.card_filter_le _ _) (le_trans (Finset.card_union_le _ _) ?_)
    rw [two_mul]
    exact Nat.add_le_add (Finset.card_image_le.trans_eq (Finset.card_univ))
      (Finset.card_image_le.trans_eq (Finset.card_univ))
  omega

lemma first_mem : G.A ∈ G.breaks.erase G.B :=
  Finset.mem_erase.mpr ⟨G.lt.ne, G.left_mem⟩

lemma start_mem (j : G.Segment) : j.val ∈ G.breaks :=
  (Finset.mem_erase.mp j.property).2

lemma start_lt (j : G.Segment) : j.val < G.B :=
  lt_of_le_of_ne (G.inside (G.start_mem j)).2 (Finset.mem_erase.mp j.property).1

def right (j : G.Segment) : ℝ :=
  (G.breaks.filter fun x => j.val < x).min'
    ⟨G.B, Finset.mem_filter.mpr ⟨G.right_mem, G.start_lt j⟩⟩

lemma right_spec (j : G.Segment) : G.right j ∈ G.breaks ∧ j.val < G.right j :=
  Finset.mem_filter.mp (Finset.min'_mem _ _)

lemma next_le (j : G.Segment) {t : ℝ} (ht : t ∈ G.breaks) (h : j.val < t) :
    G.right j ≤ t := Finset.min'_le _ _ (Finset.mem_filter.mpr ⟨ht, h⟩)

private theorem right_injective : Function.Injective G.right := by
  intro j k h
  apply Subtype.ext
  rcases lt_trichotomy j.val k.val with l | l | l
  · have r := G.next_le j (G.start_mem k) l
    rw [h] at r
    exact ((G.right_spec k).2.not_ge r).elim
  · exact l
  · have r := G.next_le k (G.start_mem j) l
    rw [← h] at r
    exact ((G.right_spec j).2.not_ge r).elim

private theorem ends :
    Finset.univ.image G.right = G.breaks.erase G.A := by
  apply Finset.eq_of_subset_of_card_le
  · intro x hx
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hx
    have h := (G.inside (G.start_mem j)).1.trans_lt (G.right_spec j).2
    exact Finset.mem_erase.mpr ⟨h.ne', (G.right_spec j).1⟩
  · rw [Finset.card_image_of_injective _ G.right_injective, Finset.card_univ]
    have := Finset.card_erase_add_one G.left_mem
    have := G.segment_count.1
    omega

theorem telescoping (f : ℝ → ℝ) :
    ∑ j : G.Segment, (f (G.right j) - f j.val) = f G.B - f G.A := by
  have h := Finset.sum_erase_add G.breaks f G.left_mem
  rw [← G.ends, Finset.sum_image G.right_injective.injOn] at h
  have h' := Finset.sum_erase_add G.breaks f G.right_mem
  rw [Finset.sum_subtype _ (fun x => Iff.rfl) f] at h'
  rw [Finset.sum_sub_distrib]
  linarith

def mid (j : G.Segment) := (j.val + G.right j) / 2

lemma mid_mem (j : G.Segment) : G.mid j ∈ Ioo j.val (G.right j) := by
  have := (G.right_spec j).2
  unfold mid
  constructor <;> linarith

private theorem boundary (i : ι) {u : ℝ} (hu : u = (G.q i).lo ∨ u = (G.q i).hi)
    (j : G.Segment) :
    threshold (G.q i) u ≤ j.val ∨ G.right j ≤ threshold (G.q i) u := by
  rcases le_or_gt (threshold (G.q i) u) j.val with h|h
  · exact Or.inl h
  right
  rcases le_or_gt G.B (threshold (G.q i) u) with hB|hB
  · exact (G.inside (G.right_spec j).1).2.trans hB
  apply G.next_le j _ h
  apply Finset.mem_insert_of_mem
  apply Finset.mem_insert_of_mem
  refine Finset.mem_filter.mpr ⟨Finset.mem_union.mpr ?_,
    ((G.inside (G.start_mem j)).1.trans h.le), hB.le⟩
  rcases hu with rfl | rfl
  · exact Or.inl (Finset.mem_image_of_mem _ (Finset.mem_univ i))
  · exact Or.inr (Finset.mem_image_of_mem _ (Finset.mem_univ i))

private theorem same_side (i : ι) {u : ℝ} (hu : u = (G.q i).lo ∨ u = (G.q i).hi)
    (j : G.Segment) {t : ℝ} (ht : t ∈ Icc j.val (G.right j)) :
    (G.q i).raw (G.mid j) < u ∧ (G.q i).raw t ≤ u ∨
    u < (G.q i).raw (G.mid j) ∧ u ≤ (G.q i).raw t := by
  have h := G.mid_mem j
  have sep := G.boundary i hu j
  have nz : (G.q i).raw (G.mid j) - u ≠ 0 := by
    rw [diff]
    exact div_ne_zero (mul_ne_zero (sub_ne_zero.mpr (by rcases sep with s|s <;> linarith [h.1,h.2]))
      (ne _)) (G.q i).pos.ne'
  have nn : 0 ≤ ((G.q i).raw (G.mid j) - u) * ((G.q i).raw t - u) := by
    rw [diff, diff, div_mul_div_comm, mul_mul_mul_comm]
    refine div_nonneg (mul_nonneg ?_ (mul_self_nonneg _)) (mul_self_nonneg _)
    rcases sep with s|s
    · exact mul_nonneg (sub_nonneg.mpr (s.trans h.1.le)) (sub_nonneg.mpr (s.trans ht.1))
    · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr (h.2.le.trans s))
        (sub_nonpos.mpr (ht.2.trans s))
  rcases lt_or_gt_of_ne nz with l|l
  · left
    exact ⟨sub_neg.mp l, le_of_not_gt fun ht' =>
      (mul_neg_of_neg_of_pos l (sub_pos.mpr ht')).not_ge nn⟩
  · right
    exact ⟨sub_pos.mp l, le_of_not_gt fun ht' =>
      (mul_neg_of_pos_of_neg l (sub_neg.mpr ht')).not_ge nn⟩

def mode (j : G.Segment) (i : ι) : Mode :=
  if (G.q i).raw (G.mid j) < (G.q i).lo then .low
  else if (G.q i).hi < (G.q i).raw (G.mid j) then .high else .free

lemma modes (j : G.Segment) {t : ℝ} (ht : t ∈ Icc j.val (G.right j)) (i : ι) :
    (G.q i).strict (G.mid j) (G.mode j i) ∧ (G.q i).weak t (G.mode j i) := by
  have lo := G.same_side i (Or.inl rfl) j ht
  have hi := G.same_side i (Or.inr rfl) j ht
  unfold mode
  split
  · simp only [Term.strict,Term.weak]; grind
  split <;> simp only [Term.strict,Term.weak] <;> grind

/-- Sum of squared loading factors divided by private curvatures for
precisely the terms that are free at the midpoint. -/
def active (j : G.Segment) := ∑ i, (G.q i).loss (G.mode j i) 1

lemma away (j : G.Segment) {t : ℝ} (ht : t ∈ Ioo j.val (G.right j))
    (i : ι) {u : ℝ} (hu : u = (G.q i).lo ∨ u = (G.q i).hi) : (G.q i).raw t ≠ u := by
  apply sub_ne_zero.mp
  rw [diff]
  refine div_ne_zero (mul_ne_zero (sub_ne_zero.mpr ?_) (ne _)) (G.q i).pos.ne'
  rcases G.boundary i hu j with h|h
  · exact (h.trans_lt ht.1).ne'
  · exact (ht.2.trans_le h).ne

/-- The midpoint identifies the strict mode throughout the open segment. -/
theorem open_segment (j : G.Segment) {t : ℝ} (ht : t ∈ Ioo j.val (G.right j))
    (i : ι) : (G.q i).strict t (G.mode j i) := by
  have hl := G.away j ht i (Or.inl rfl)
  have hu := G.away j ht i (Or.inr rfl)
  have hm := (G.modes j (Ioo_subset_Icc_self ht) i).2
  generalize G.mode j i = m at hm ⊢
  cases m <;> simp only [Term.weak, Term.strict] at hm ⊢ <;> grind

/-- A sweep only changes terms whose thresholds occur at this breakpoint.
All coincident events enter one update. -/
theorem update (j k : G.Segment) (h : G.right j = k.val) :
    G.active k = G.active j + ∑ i with
      (G.q i).raw k.val = (G.q i).lo ∨ (G.q i).raw k.val = (G.q i).hi,
      ((G.q i).loss (G.mode k i) 1 - (G.q i).loss (G.mode j i) 1) := by
  rw [← sub_eq_iff_eq_add', active, active, ← Finset.sum_sub_distrib]
  symm
  apply Finset.sum_subset (Finset.filter_subset _ _)
  intro i hi he
  have hne := fun (hp : (G.q i).raw k.val = (G.q i).lo ∨ (G.q i).raw k.val = (G.q i).hi) =>
    he (Finset.mem_filter.mpr ⟨hi,hp⟩)
  have hl := (G.modes j (t := k.val) (by rw [← h]; exact ⟨(G.right_spec j).2.le,le_rfl⟩) i).2
  have hr := (G.modes k (t := k.val) ⟨le_rfl,(G.right_spec k).2.le⟩ i).2
  suffices G.mode k i = G.mode j i by rw [this,sub_self]
  have := (G.q i).bounds
  generalize G.mode j i = m at hl ⊢
  generalize G.mode k i = n at hr ⊢
  cases m <;> cases n <;> simp only [Term.weak] at hl hr <;> grind

def gamma := Finset.univ.sup' (show (Finset.univ : Finset G.Segment).Nonempty from
  ⟨⟨G.A, G.first_mem⟩, Finset.mem_univ _⟩) G.active

theorem sufficient (j : G.Segment) : G.active j ≤ G.gamma :=
  Finset.le_sup' G.active (Finset.mem_univ j)

def profile (γ t : ℝ) := γ * t^2 / 2 + ∑ i, (G.q i).value t
def slope (γ t : ℝ) := γ * t - ∑ i, (G.q i).opt t * (G.q i).b 1

lemma increment (γ : ℝ) (j : G.Segment) {s t : ℝ}
    (hs : s ∈ Icc j.val (G.right j)) (ht : t ∈ Icc j.val (G.right j)) :
    G.profile γ t = G.profile γ s + G.slope γ s * (t-s) +
      (γ - G.active j) * (t-s)^2 / 2 := by
  have he : s + (t-s) • (1:ℝ) = t := by simp
  have h (i : ι) := (G.q i).increment s 1 (t-s) (G.mode j i) (G.modes j hs i).2
    (by rw [he]; exact (G.modes j ht i).2)
  simp only [he] at h
  unfold profile slope active
  rw [Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => h i),
    Finset.sum_sub_distrib,Finset.sum_sub_distrib, ← Finset.mul_sum,
    ← Finset.sum_div, ← Finset.mul_sum]
  ring

lemma slope_increment (γ : ℝ) (j : G.Segment) {s t : ℝ}
    (hs : s ∈ Icc j.val (G.right j)) (ht : t ∈ Icc j.val (G.right j)) :
    G.slope γ t = G.slope γ s + (γ - G.active j) * (t-s) := by
  rcases eq_or_ne t s with rfl|ne
  · simp
  apply mul_right_cancel₀ (sub_ne_zero.mpr ne)
  linarith only [G.increment γ j hs ht, G.increment γ j ht hs]

/-- The allocation that fills segments from left to right. -/
def fill (t : ℝ) (j : G.Segment) := min (G.right j) t - min j.val t

def Allowed (t : ℝ) (x : G.Segment → ℝ) : Prop :=
  (∀ j, x j ∈ Icc 0 (G.right j - j.val)) ∧ ∑ j, x j = t - G.A

def cost (γ : ℝ) (j : G.Segment) (x : ℝ) :=
  G.slope γ j.val * x + (γ - G.active j) * x^2 / 2

lemma filled (t : ℝ) (j : G.Segment) :
    j.val + G.fill t j = min (G.right j) (max j.val t) := by
  unfold fill
  rcases le_total t j.val with h|h
  · have hj := (G.right_spec j).2.le
    rw [min_eq_right (h.trans hj), min_eq_right h, max_eq_left h, min_eq_right hj]
    ring
  rw [min_eq_left h, max_eq_right h]
  ring

lemma endpoints (j : G.Segment) :
    j.val ∈ Icc G.A G.B ∧ G.right j ∈ Icc G.A G.B :=
  ⟨G.inside (G.start_mem j), G.inside (G.right_spec j).1⟩

lemma fill_mem (t : ℝ) (j : G.Segment) :
    j.val + G.fill t j ∈ Icc j.val (G.right j) := by
  rw [G.filled]
  exact ⟨le_min (G.right_spec j).2.le (le_max_left _ _), min_le_left _ _⟩

lemma allowed {t : ℝ} (ht : t ∈ Icc G.A G.B) : G.Allowed t (G.fill t) := by
  constructor
  · intro j
    have h := G.fill_mem t j
    constructor <;> linarith [h.1, h.2]
  simpa only [fill, min_eq_right ht.2, min_eq_left ht.1] using
    G.telescoping (fun x => min x t)

private lemma step (γ t : ℝ) (j : G.Segment) :
    G.profile γ (min (G.right j) t) - G.profile γ (min j.val t) = G.cost γ j (G.fill t j) ∧
    G.slope γ (min (G.right j) t) - G.slope γ (min j.val t) =
      (γ - G.active j) * G.fill t j := by
  unfold cost fill
  have hj := (G.right_spec j).2.le
  rcases le_total t j.val with h|h
  · simp [min_eq_right (h.trans hj), min_eq_right h]
  rw [min_eq_left h]
  have hl : j.val ∈ Icc j.val (G.right j) := ⟨le_rfl,hj⟩
  have hr : min (G.right j) t ∈ Icc j.val (G.right j) := ⟨le_min hj h, min_le_left _ _⟩
  rw [G.increment γ j hl hr, G.slope_increment γ j hl hr]
  constructor <;> ring

theorem ordered_cost (γ : ℝ) {t : ℝ} (ht : t ∈ Icc G.A G.B) :
    G.profile γ G.A + ∑ j, G.cost γ j (G.fill t j) = G.profile γ t := by
  have h := G.telescoping (fun x => G.profile γ (min x t))
  rw [min_eq_right ht.2, min_eq_left ht.1, Finset.sum_congr rfl
    (fun j _ => (G.step γ t j).1)] at h
  linarith

lemma slope_sum (γ : ℝ) {t : ℝ} (ht : t ∈ Icc G.A G.B) :
    ∑ j, (γ - G.active j) * G.fill t j = G.slope γ t - G.slope γ G.A := by
  have h := G.telescoping (fun x => G.slope γ (min x t))
  rw [min_eq_right ht.2, min_eq_left ht.1, Finset.sum_congr rfl
    (fun j _ => (G.step γ t j).2)] at h
  exact h

theorem slope_mono {γ : ℝ} (hγ : G.gamma ≤ γ) :
    MonotoneOn (G.slope γ) (Icc G.A G.B) := by
  intro s hs t ht h
  rw [← sub_le_sub_iff_right (G.slope γ G.A)]
  rw [← G.slope_sum γ hs, ← G.slope_sum γ ht]
  apply Finset.sum_le_sum
  intro j _
  apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr ((G.sufficient j).trans hγ))
  rw [← add_le_add_iff_left j.val]
  rw [G.filled, G.filled]
  exact min_le_min le_rfl (max_le_max le_rfl h)

/-- At a fixed score, its slope supports every bounded allocation cost. -/
lemma segment_support {γ s : ℝ} (hγ : G.gamma ≤ γ) (hs : s ∈ Icc G.A G.B)
    (j : G.Segment) {x : ℝ} (hx : x ∈ Icc 0 (G.right j - j.val)) :
    G.cost γ j (G.fill s j) + G.slope γ s * (x - G.fill s j) ≤ G.cost γ j x := by
  have hj := (G.right_spec j).2.le
  have hn : 0 ≤ (G.slope γ (j.val + G.fill s j) - G.slope γ s) * (x - G.fill s j) := by
    rw [G.filled]
    rcases le_total s j.val with hl|hl
    · rw [max_eq_left hl, min_eq_right hj]
      apply mul_nonneg (sub_nonneg.mpr (G.slope_mono hγ hs (G.endpoints j).1 hl))
      simpa only [fill, min_eq_right hl, min_eq_right (hl.trans hj), sub_self, sub_zero]
        using hx.1
    rw [max_eq_right hl]
    rcases le_total s (G.right j) with hr|hr
    · simp [min_eq_right hr]
    rw [min_eq_left hr]
    apply mul_nonneg_of_nonpos_of_nonpos
      (sub_nonpos.mpr (G.slope_mono hγ (G.endpoints j).2 hs hr))
    exact sub_nonpos.mpr (by simpa only [fill, min_eq_left hl, min_eq_left hr] using hx.2)
  rw [G.slope_increment γ j ⟨le_rfl,hj⟩ (G.fill_mem s j)] at hn
  unfold cost
  linarith only [hn, mul_nonneg (sub_nonneg.mpr ((G.sufficient j).trans hγ))
    (sq_nonneg (x - G.fill s j))]

theorem support {γ s t : ℝ} (hγ : G.gamma ≤ γ) (hs : s ∈ Icc G.A G.B)
    {x : G.Segment → ℝ} (hx : G.Allowed t x) :
    G.profile γ s + G.slope γ s * (t-s) ≤ G.profile γ G.A + ∑ j, G.cost γ j (x j) := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => G.segment_support hγ hs j (hx.1 j))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib, hx.2,
    (G.allowed hs).2] at h
  linarith only [h, G.ordered_cost γ hs]

/-- The minimum is attained at the ordered fill. -/
theorem representation {γ t : ℝ} (hγ : G.gamma ≤ γ) (ht : t ∈ Icc G.A G.B) :
    IsLeast {z | ∃ x, G.Allowed t x ∧ z = G.profile γ G.A + ∑ j, G.cost γ j (x j)}
      (G.profile γ t) := by
  refine ⟨⟨G.fill t,G.allowed ht,(G.ordered_cost γ ht).symm⟩, ?_⟩
  rintro _ ⟨x,hx,rfl⟩
  simpa using G.support hγ ht hx

/-- The largest free curvature loss is the least convexifying coefficient. -/
theorem convex_iff {γ : ℝ} : ConvexOn ℝ (Icc G.A G.B) (G.profile γ) ↔ G.gamma ≤ γ := by
  constructor
  · intro hc
    apply Finset.sup'_le
    intro j _
    have h := hc.2 (G.endpoints j).1 (G.endpoints j).2
      (show (0:ℝ) ≤ 1/2 by norm_num) (show (0:ℝ) ≤ 1/2 by norm_num) (by norm_num)
    simp only [smul_eq_mul] at h
    rw [show 1/2 * j.val + 1/2 * G.right j = G.mid j by unfold mid; ring] at h
    have hl : j.val ∈ Icc j.val (G.right j) := ⟨le_rfl,(G.right_spec j).2.le⟩
    have hr : G.right j ∈ Icc j.val (G.right j) := ⟨(G.right_spec j).2.le,le_rfl⟩
    rw [G.increment γ j hl (Ioo_subset_Icc_self (G.mid_mem j)), G.increment γ j hl hr] at h
    unfold mid at h
    apply sub_nonneg.mp
    apply nonneg_of_mul_nonneg_left _ (sq_pos_of_pos (sub_pos.mpr (G.right_spec j).2))
    linarith only [h]
  intro hγ
  refine ⟨convex_Icc _ _, ?_⟩
  intro s hs t ht a b ha hb hab
  have hm := convex_Icc G.A G.B hs ht ha hb hab
  have h1 := G.support hγ hm (G.allowed hs)
  have h2 := G.support hγ hm (G.allowed ht)
  rw [G.ordered_cost γ hs] at h1
  rw [G.ordered_cost γ ht] at h2
  have h := add_le_add (mul_le_mul_of_nonneg_left h1 ha) (mul_le_mul_of_nonneg_left h2 hb)
  simp only [smul_eq_mul] at h ⊢
  rw [show b = 1 - a by linarith only [hab]] at h ⊢
  linarith only [h]

end Group

variable {ι κ E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Group membership, signed proportionality factors, and score bounds.
The chart's offsets are already in each term's linear coefficient. -/
structure Grouping (M : Model ι E) (κ : Type*) where
  tag : ι → κ
  score : κ → E →L[ℝ] ℝ
  factor : ι → ℝ
  nonzero : ∀ i, factor i ≠ 0
  loading : ∀ i y, (M.q i).b y = factor i * score (tag i) y
  A : κ → ℝ
  B : κ → ℝ
  lt : ∀ g, A g < B g

namespace Grouping

variable {M : Model ι E} (P : Grouping M κ)

abbrev Fiber (g : κ) := {i : ι // P.tag i = g}

def group (g : κ) : Group (P.Fiber g) where
  A := P.A g
  B := P.B g
  lt := P.lt g
  q i := {
    b := P.factor i.val • ContinuousLinearMap.id ℝ ℝ
    a := (M.q i.val).a
    d := (M.q i.val).d
    lo := (M.q i.val).lo
    hi := (M.q i.val).hi
    pos := (M.q i.val).pos
    bounds := (M.q i.val).bounds
    proper := by
      intro h
      have he := DFunLike.congr_fun h (1 : ℝ)
      exact P.nonzero i.val (by simpa using he) }

lemma term_value (g : κ) (i : P.Fiber g) (y : E) :
    ((P.group g).q i).value (P.score g y) = (M.q i.val).value y := by
  simp only [Term.value,Term.cost,Term.opt,Term.raw,group,smul_apply,
    ContinuousLinearMap.id_apply, smul_eq_mul, P.loading i.val, i.property]

def InRange (y : E) := ∀ g, P.score g y ∈ Icc (P.A g) (P.B g)

variable [Fintype ι] [Fintype κ] [DecidableEq κ]

def residual (y : E) :=
  M.base y - ∑ g, (P.group g).gamma * (P.score g y)^2 / 2

def hessian (v : E) :=
  M.R v v - ∑ g, (P.group g).gamma * (P.score g v)^2

theorem decomposition (y : E) :
    M.marginal y = P.residual y + ∑ g, (P.group g).profile (P.group g).gamma (P.score g y) := by
  unfold Model.marginal residual Group.profile
  rw [Finset.sum_add_distrib, ← add_assoc, sub_add_cancel,
    ← Fintype.sum_fiberwise P.tag (fun i => (M.q i).value y)]
  simp_rw [P.term_value]

abbrev Allocation := ∀ g, (P.group g).Segment → ℝ

def feasible (y : E) (x : P.Allocation) := ∀ g, (P.group g).Allowed (P.score g y) (x g)

def ordered (y : E) : P.Allocation := fun g => (P.group g).fill (P.score g y)

def lifted (z : E × P.Allocation) :=
  P.residual z.1 + ∑ g, ((P.group g).profile (P.group g).gamma (P.A g) +
    ∑ j, (P.group g).cost (P.group g).gamma j (z.2 g j))

omit [Fintype κ] in
theorem feasible_ordered {y : E} (hy : P.InRange y) : P.feasible y (P.ordered y) :=
  fun g => (P.group g).allowed (hy g)

theorem attained {y : E} (hy : P.InRange y) : P.lifted (y,P.ordered y) = M.marginal y := by
  rw [P.decomposition]
  exact congrArg (P.residual y + ·) (Finset.sum_congr rfl
    fun g _ => (P.group g).ordered_cost _ (hy g))

theorem lower {y : E} (hy : P.InRange y) {x : P.Allocation} (hx : P.feasible y x) :
    M.marginal y ≤ P.lifted (y,x) := by
  rw [P.decomposition]
  exact add_le_add le_rfl (Finset.sum_le_sum fun g _ =>
    ((P.group g).representation le_rfl (hy g)).2 ⟨x g, hx g, rfl⟩)

/-- Epigraph equivalence is pointwise in the shared variables, so any additional
shared restrictions, including integrality, are preserved. -/
theorem projection {y : E} (hy : P.InRange y) (θ : ℝ) :
    (∃ u, (∀ i, u i ∈ Icc (M.q i).lo (M.q i).hi) ∧ M.objective y u ≤ θ) ↔
    ∃ x, P.feasible y x ∧ P.lifted (y,x) ≤ θ := by
  have h := M.recover y
  constructor
  · rintro ⟨u,hu,hθ⟩
    exact ⟨P.ordered y, P.feasible_ordered hy, (P.attained hy).trans_le
      (((h.2.2 u hu).1).trans hθ)⟩
  rintro ⟨x,hx,hθ⟩
  exact ⟨_, h.1, h.2.1.trans_le ((P.lower hy hx).trans hθ)⟩

/-- The added variables have linear bounds and one allocation equation per
group. Counting each segment once gives a linear bound in the input size. -/
theorem variable_count :
    Fintype.card (Σ g, (P.group g).Segment) ≤ 2 * Fintype.card ι + Fintype.card κ := by
  rw [Fintype.card_sigma]
  apply le_trans (Finset.sum_le_sum (fun g _ => (P.group g).segment_count.2))
  have h := Fintype.sum_fiberwise P.tag (fun _ => (1:ℕ))
  simp only [Finset.sum_const, Finset.card_univ, smul_eq_mul, mul_one] at h
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, h]
  simp

omit [Fintype ι] in
private lemma base_gap (x y : E) {a b : ℝ} (hab : a + b = 1) :
    a * M.base x + b * M.base y - M.base (a • x + b • y) =
      a * b * M.R (x - y) (x - y) / 2 := by
  rw [show b = 1 - a by linarith]
  simp only [Model.base, map_add, map_sub, map_smul, add_apply, sub_apply, smul_apply,
    smul_eq_mul]
  ring

lemma residual_gap (x y : E) {a b : ℝ} (hab : a + b = 1) :
    a * P.residual x + b * P.residual y - P.residual (a • x + b • y) =
      a * b * P.hessian (x - y) / 2 := by
  have h (g : κ) :
      a * ((P.group g).gamma * (P.score g x)^2 / 2) +
      b * ((P.group g).gamma * (P.score g y)^2 / 2) -
      (P.group g).gamma * (P.score g (a • x + b • y))^2 / 2 =
      a * b * ((P.group g).gamma * (P.score g (x - y))^2) / 2 := by
    rw [show b = 1 - a by linarith]
    simp only [map_add, map_sub, map_smul, smul_eq_mul]
    ring
  have hn := Finset.sum_congr (s₁ := Finset.univ) rfl fun g _ => h g
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum, ← Finset.sum_div _
      (fun g => a * b * ((P.group g).gamma * (P.score g (x - y))^2)),
    ← Finset.mul_sum] at hn
  unfold residual hessian
  linarith only [hn, base_gap (M := M) x y hab]

theorem residual_convex (h : ∀ v, 0 ≤ P.hessian v) :
    ConvexOn ℝ univ P.residual := by
  refine ⟨convex_univ, ?_⟩
  intro x _ y _ a b ha hb hab
  apply sub_nonneg.mp
  rw [smul_eq_mul, smul_eq_mul, P.residual_gap x y hab]
  exact div_nonneg (mul_nonneg (mul_nonneg ha hb) (h _)) (by norm_num)

private theorem cost_convex {α : Type*} [Fintype α] (G : Group α) (j : G.Segment) :
    ConvexOn ℝ univ (G.cost G.gamma j) := by
  refine ⟨convex_univ, ?_⟩
  intro x _ y _ a b ha hb hab
  have hp := mul_nonneg (mul_nonneg ha hb) (mul_nonneg (sub_nonneg.mpr (G.sufficient j))
    (sq_nonneg (x-y)))
  simp only [smul_eq_mul,Group.cost]
  rw [show b = 1 - a by linarith only [hab]] at hp ⊢
  linarith only [hp]

/-- The sufficient Hessian test makes the entire extended objective convex,
even before imposing the allocation equations. -/
theorem lifted_convex (h : ∀ v, 0 ≤ P.hessian v) :
    ConvexOn ℝ univ P.lifted := by
  refine ⟨convex_univ, ?_⟩
  intro x _ y _ a b ha hb hab
  simp only [lifted, Prod.fst_add, Prod.smul_fst, Prod.snd_add, Prod.smul_snd, Pi.add_apply,
    Pi.smul_apply, smul_eq_mul, mul_add, Finset.mul_sum, add_add_add_comm
      (a * P.residual x.1) _ (b * P.residual y.1)]
  apply add_le_add ((P.residual_convex h).2 (mem_univ x.1) (mem_univ y.1) ha hb hab)
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro g _
  rw [add_add_add_comm, ← add_mul, hab, one_mul, ← Finset.sum_add_distrib]
  exact add_le_add le_rfl (Finset.sum_le_sum fun j _ =>
    (cost_convex (P.group g) j).2 (mem_univ (x.2 g j)) (mem_univ (y.2 g j)) ha hb hab)

omit [Fintype κ] in
theorem feasible_convex : Convex ℝ {z : E × P.Allocation | P.feasible z.1 z.2} := by
  intro x hx y hy a b ha hb hab g
  have hu := hx g
  have hv := hy g
  constructor
  · exact fun j => convex_Icc _ _ (hu.1 j) (hv.1 j) ha hb hab
  simp only [Prod.fst_add, Prod.smul_fst, Prod.snd_add, Prod.smul_snd, Pi.add_apply,
    Pi.smul_apply, smul_eq_mul, Finset.sum_add_distrib, ← Finset.mul_sum, hu.2, hv.2,
    map_add, map_smul]
  rw [show b = 1 - a by linarith only [hab]]
  ring

theorem marginal_convex {Y : Set E} (hY : Convex ℝ Y) (hr : ∀ y ∈ Y, P.InRange y)
    (h : ∀ v, 0 ≤ P.hessian v) : ConvexOn ℝ Y M.marginal := by
  refine ⟨hY, ?_⟩
  intro x hx y hy a b ha hb hab
  have hf := P.feasible_convex (x := (x, P.ordered x)) (y := (y, P.ordered y))
    (P.feasible_ordered (hr x hx)) (P.feasible_ordered (hr y hy)) ha hb hab
  apply le_trans (P.lower (hr _ (hY hx hy ha hb hab)) hf)
  rw [← P.attained (hr x hx), ← P.attained (hr y hy)]
  exact (P.lifted_convex h).2 (mem_univ (x,P.ordered x)) (mem_univ (y,P.ordered y)) ha hb hab

end Grouping
end Minlp.ReachableCurvature
