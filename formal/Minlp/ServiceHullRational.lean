module

public import Minlp.ServiceHull
public import Minlp.ConditionalServiceBounds

@[expose] public section

/-!
# Rational capacity modes

Supplement A, `shared-service-perspective` and `shared-service-conditional`.
The independent rows exclude loads at and beyond a pole. A service cap
also tightens the active load bound before a fractional weight is applied.
-/

namespace Minlp.ServiceHull
noncomputable section
open Finset StationPatterns ConditionalService

variable {α c r M : ℝ}

def support (α c k : ℝ) : Line := (slope α c k, -penalty c k)

/-- At and beyond a pole the cuts are unbounded, even when restricted to
k at least one. -/
theorem pole (ha : 0 < α) (hc : 0 < c) (he : α ≤ r) (z : ℝ) :
    ∃ k : ℝ, 1 ≤ k ∧ z < (support α c k).1 * r + (support α c k).2 := by
  let k := max 1 (z / c + 1)
  have h : z / c < k := lt_of_lt_of_le (by linarith) (le_max_right 1 (z/c+1))
  have h1 : 1 ≤ k := le_max_left _ _
  refine ⟨k,h1,?_⟩
  calc
    z < k * c := (div_lt_iff₀ hc).mp h
    _ ≤ (support α c k).1 * α + (support α c k).2 := by
      have heq : c / α * k^2 * α = c * k^2 := by field_simp
      simp only [support, slope, penalty, heq]
      nlinarith
    _ ≤ _ := add_le_add_left (mul_le_mul_of_nonneg_left he (by
        simp only [support, slope]; positivity)) _

def rational (ha : 0 < α) (hc : 0 < c) (hM : 0 ≤ M) : Mode where
  lo := 0
  hi := M
  domain := {r | 0 ≤ r ∧ r ≤ M ∧ r < α}
  cost := fun r => c*r/(α-r)
  lines := Set.range (support α c)
  active := ⟨0, le_rfl,hM,ha⟩
  bounded := fun _ h => ⟨h.1,h.2.1⟩
  available := ⟨_, 1, rfl⟩
  exact := by
    intro r hr z
    constructor
    · intro hall
      have hp : r < α := by
        by_contra! he
        obtain ⟨k,_,hk⟩ := pole ha hc he z
        exact hk.not_ge (hall _ ⟨k,rfl⟩)
      obtain ⟨k,hk⟩ := (tight ha hc hr.1 hp).2.1
      rw [← hk]
      exact ⟨⟨hr.1,hr.2,hp⟩, hall _ ⟨k,rfl⟩⟩
    · rintro ⟨hr',hz⟩ _ ⟨k,rfl⟩
      exact le_trans ((tight ha hc hr.1 hr'.2.2).2.2 ⟨k,rfl⟩) hz

def limit (U : Option ℝ) (α c M : ℝ) :=
  U.elim M (fun u => min M (α*u/(c+u)))

variable {U : Option ℝ}

theorem limit_nonneg (hu : Under U 0) (ha : 0 < α) (hc : 0 < c) (hM : 0 ≤ M) :
    0 ≤ limit U α c M := by
  cases U with
  | none => exact hM
  | some u =>
    have h : 0 ≤ u := hu u rfl
    exact le_min hM (div_nonneg (mul_nonneg ha.le h) (by positivity))

theorem limit_iff (hu : Under U 0) (hc : 0 < c) (hr : r < α) :
    r ≤ limit U α c M ↔ r ≤ M ∧ Under U (c*r/(α-r)) := by
  cases U with
  | none => simp [limit, Under]
  | some u =>
    have h : 0 ≤ u := hu u rfl
    change r ≤ min M (α*u/(c+u)) ↔ _
    rw [le_min_iff]
    simp only [Under, Option.mem_def, Option.some.injEq, forall_eq']
    apply and_congr_right
    intro _
    rw [le_div_iff₀ (by positivity : 0 < c+u), div_le_iff₀ (sub_pos.mpr hr)]
    constructor <;> intro <;> linarith

variable {J : Type*} [Fintype J]
variable {A C B t y : J → ℝ} {s : ℝ}

/-- The original integer block, with any of the four row forms at each mode. -/
def capacities (U : Option ℝ) (form : J → Form) (A C B : J → ℝ) : Set (Point J) :=
  {x | Under U x.1 ∧ 0 ≤ x.1 ∧ ∑ j, x.2.2 j ≤ 1 ∧
    ∀ j, (x.2.2 j = 0 ∨ x.2.2 j = 1) ∧ 0 ≤ x.2.1 j ∧ x.2.1 j ≤ B j * x.2.2 j ∧
      capacity (form j) (A j) (C j) x.1 (x.2.1 j) (x.2.2 j)}

def CapLinks (U : Option ℝ) (A C B t y : J → ℝ) : Prop :=
  ∀ j, 0 ≤ y j ∧ 0 ≤ t j ∧ t j ≤ limit U (A j) (C j) (B j) * y j

def SumBound (A C : J → ℝ) (s : ℝ) (t y : J → ℝ) : Prop :=
  (∀ j, 0 < y j → t j / y j < A j) ∧
   ∑ j, y j * (C j * (t j / y j) / (A j - t j / y j)) ≤ s

variable (hu : Under U 0) (ha : ∀ j, 0 < A j) (hc : ∀ j, 0 < C j) (hb : ∀ j, 0 ≤ B j)

def modes (hu : Under U 0) (ha : ∀ j, 0 < A j) (hc : ∀ j, 0 < C j) (hb : ∀ j, 0 ≤ B j)
    (j : J) := rational (ha j) (hc j) (limit_nonneg hu (ha j) (hc j) (hb j))

include hu ha hc hb

omit [Fintype J] in
private theorem capped (j : J) (r : ℝ) (hr : r ∈ (modes hu ha hc hb j).domain) :
    Under U ((modes hu ha hc hb j).cost r) :=
  ((limit_iff hu (hc j) hr.2.2).mp hr.2.1).2

private theorem cap_block [DecidableEq J] (form : J → Form) :
    capacities U form A C B = block 0 U (modes hu ha hc hb) := by
  ext ⟨s,t,y⟩
  simp only [capacities, block, Set.mem_ofPred_eq, ConditionalService.block_iff form ha hc]
  apply and_congr_right
  intro hs
  apply or_congr_right
  constructor
  · rintro ⟨j,r,⟨hr,hm,hp⟩,hg,ht,hy⟩
    have hcap := (limit_iff hu (hc j) hp).mpr ⟨hm, fun u h => hg.trans (hs u h)⟩
    exact ⟨j,r,⟨hr,hcap,hp⟩,hg,ht,hy⟩
  · rintro ⟨j,r,⟨hr,hm,hp⟩,hg,ht,hy⟩
    exact ⟨j,r,⟨hr, ((limit_iff hu (hc j) hp).mp hm).1,hp⟩,hg,ht,hy⟩

omit [Fintype J] in
private theorem cap_links :
    Links (modes hu ha hc hb) t y ↔ CapLinks U A C B t y := by
  simp [Links, CapLinks, modes, rational]

private theorem sum_iff (hl : CapLinks U A C B t y) :
    Perspective 0 (modes hu ha hc hb) s t y ↔ SumBound A C s t y := by
  constructor
  · intro h
    exact ⟨fun j hj => (h.1 j hj).2.2, by simpa only [zero_mul, zero_add, modes, rational] using h.2⟩
  · intro h
    exact ⟨fun j hj => ⟨div_nonneg (hl j).2.1 hj.le, (div_le_iff₀ hj).mpr (hl j).2.2,
      h.1 j hj⟩, by simpa only [zero_mul, zero_add, modes, rational] using h.2⟩

theorem capacity_hull (form : J → Form) :
    (s,t,y) ∈ convexHull ℝ (capacities U form A C B) ↔
    Under U s ∧ CapLinks U A C B t y ∧ ∑ j, y j ≤ 1 ∧ SumBound A C s t y := by
  classical
  rw [cap_block hu ha hc hb form, hull hu (capped hu ha hc hb), cap_links hu ha hc hb]
  exact and_congr_right fun _ => and_congr_right fun hl =>
    and_congr_right fun _ => sum_iff hu ha hc hb hl

theorem capacity_closed (form : J → Form) :
    IsClosed (convexHull ℝ (capacities U form A C B)) := by
  classical
  rw [cap_block hu ha hc hb form]
  exact closed hu (capped hu ha hc hb)

/-- Independently chosen real parameters describe the entire nonlinear
bound on the links, including when a normalized load is outside its domain. -/
theorem independent_cuts (hl : CapLinks U A C B t y) :
    SumBound A C s t y ↔ ∀ k : J → ℝ,
      ∑ j, (slope (A j) (C j) (k j) * t j - penalty (C j) (k j) * y j) ≤ s := by
  rw [← sum_iff hu ha hc hb hl, ← family_iff ((cap_links hu ha hc hb).mpr hl)]
  constructor
  · intro h k
    have hp := h (fun j => support (A j) (C j) (k j)) (fun j => ⟨k j,rfl⟩)
    simpa only [zero_mul, zero_add, support, neg_mul, sub_eq_add_neg] using hp
  · intro h q hq
    change ∀ j, ∃ k, support (A j) (C j) k = q j at hq
    choose k hk using hq
    have eq : q = fun j => support (A j) (C j) (k j) := (funext hk).symm
    rw [eq]
    simpa only [zero_mul, zero_add, support, neg_mul, sub_eq_add_neg] using h k

/-- It suffices to take the genuine tangents. Replacing k by the
larger of one and its absolute value increases the load coefficient
and decreases the selector penalty. -/
theorem tangent_family (hl : CapLinks U A C B t y) :
    SumBound A C s t y ↔ ∀ k : J → ℝ, (∀ j, 1 ≤ k j) →
      ∑ j, (slope (A j) (C j) (k j) * t j - penalty (C j) (k j) * y j) ≤ s := by
  rw [independent_cuts hu ha hc hb hl]
  refine ⟨fun h k _ => h k, fun h k => ?_⟩
  let d := fun j => max 1 |k j|
  refine le_trans (sum_le_sum ?_) (h d fun j => le_max_left _ _)
  intro j _
  have hd : 1 ≤ d j := le_max_left _ _
  have hk : |k j| ≤ d j := le_max_right _ _
  have hsq : (k j)^2 ≤ (d j)^2 := by
    simpa using pow_le_pow_left₀ (abs_nonneg _) hk 2
  have hpen : (d j - 1)^2 ≤ (k j - 1)^2 := by
    rcases le_total |k j| 1 with he | he
    · simp only [d, max_eq_left he, sub_self, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
        zero_pow]
      exact sq_nonneg _
    · simp only [d, max_eq_right he]
      nlinarith only [sq_abs (k j), le_abs_self (k j)]
  exact sub_le_sub
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hsq
      (div_nonneg (hc j).le (ha j).le)) (hl j).2.1)
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hpen (hc j).le) (hl j).1)

omit hu hb in
/-- Choosing the normalized load at every positive selector simultaneously
attains the summed perspective. With zero selector the choice gives k = 1. -/
theorem touching (hl : CapLinks U A C B t y) (hp : ∀ j, 0 < y j → t j/y j < A j) :
    let k := fun j => A j / (A j - t j/y j)
    (∀ j, 1 ≤ k j) ∧
    ∑ j, (slope (A j) (C j) (k j) * t j - penalty (C j) (k j) * y j) =
      ∑ j, y j * (C j * (t j / y j) / (A j - t j / y j)) := by
  have hlt (j : J) : t j/y j < A j := by
    rcases (hl j).1.eq_or_lt with he | he
    · simpa [← he] using ha j
    · exact hp j he
  refine ⟨fun j => (tight (ha j) (hc j)
    (div_nonneg (hl j).2.1 (hl j).1) (hlt j)).1, sum_congr rfl ?_⟩
  intro j _
  rcases (hl j).1.eq_or_lt with he | he
  · have ht : t j = 0 := (hl j).2.1.antisymm' (by simpa [← he] using (hl j).2.2)
    simp [ht, ← he]
  · let k := A j / (A j - t j/y j)
    have hz : C j * (t j/y j) / (A j - t j/y j) =
        slope (A j) (C j) k * (t j/y j) + -penalty (C j) k := by
      rw [← sub_eq_zero, residual (ha j) (hlt j)]
      dsimp [k]
      rw [div_mul_cancel₀ _ (sub_pos.mpr (hlt j)).ne']
      simp
    rw [hz, mul_add, mul_left_comm (y j), mul_div_cancel₀ _ he.ne', mul_neg, mul_comm (y j)]
    rfl

omit hu ha hc hb in
private theorem cone_iff {a d x w σ m : ℝ} (ha : 0 < a) (hd : 0 < d)
    (hx : 0 ≤ x) (hw : 0 ≤ w) (hl : x ≤ m*w) :
    (d*a*w^2 ≤ (a*w-x)*(σ+d*w) ∧ 0 ≤ a*w-x ∧ 0 ≤ σ+d*w) ↔
      (0 < w → x/w < a) ∧ w * (d*(x/w)/(a-x/w)) ≤ σ := by
  rcases hw.eq_or_lt with he | hp
  · subst w
    have h0 : x = 0 := hx.antisymm' (by simpa using hl)
    simp [h0]
  · have aux (hs : 0 ≤ σ) :
        (d*a*w^2 ≤ (a*w-x)*(σ+d*w) ∧ 0 ≤ a*w-x ∧ 0 ≤ σ+d*w) ↔
        (0 < w → x/w < a) ∧ w * (d*(x/w)/(a-x/w)) ≤ σ := by
      rw [← rotated_cone ha hd hs hp.le hl, ConditionalService.perspective_iff ha hd hs hp]
      simp only [hp, true_implies, div_lt_iff₀ hp]
    constructor
    · intro h
      have hle := h.1.trans (mul_le_mul_of_nonneg_right (sub_le_self _ hx) h.2.2)
      have hs : 0 ≤ σ := by
        apply nonneg_of_mul_nonneg_right _ (mul_pos ha hp)
        linarith only [hle]
      exact (aux hs).mp h
    · intro h
      have hs : 0 ≤ σ := le_trans (mul_nonneg hp.le
        (div_nonneg (mul_nonneg hd.le (div_nonneg hx hp.le))
          (sub_nonneg.mpr (h.1 hp).le))) h.2
      exact (aux hs).mpr h

omit hu hb in
/-- Eliminating every conic epigraph column recovers the summed service
bound. Their nonnegativity follows from the cones and the links. -/
theorem cone_lift (hl : CapLinks U A C B t y) :
    SumBound A C s t y ↔ ∃ σ : J → ℝ, (∑ j, σ j) ≤ s ∧ ∀ j,
      C j*A j*y j^2 ≤ (A j*y j-t j)*(σ j+C j*y j) ∧
      0 ≤ A j*y j-t j ∧ 0 ≤ σ j+C j*y j := by
  have hcj (j : J) (z : ℝ) := cone_iff (σ := z) (ha j) (hc j)
    (hl j).2.1 (hl j).1 (hl j).2.2
  constructor
  · rintro ⟨hp,hs⟩
    exact ⟨_, hs, fun j => (hcj j _).mpr ⟨hp j,le_rfl⟩⟩
  · rintro ⟨σ,hs,hσ⟩
    exact ⟨fun j => ((hcj j _).mp (hσ j)).1,
      (sum_le_sum fun j _ => ((hcj j _).mp (hσ j)).2).trans hs⟩

end
end Minlp.ServiceHull
