module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Lower bounds throughout a box search

See `report/topics/low-dimension-engine/method.tex`. A split can be committed
once both children have lower bounds. Neither the order of visiting cells
nor the method of proposing new points affects the guarantee. The objective
may be nonsmooth. No claim of eventual gap closure is needed.
-/

noncomputable section
namespace Minlp.LowBox
open Set
open scoped Classical

variable {X : Type*} {B : Set X} {F : X → ℝ} {q g : X → ℝ} {γ : ℝ}

/-- Elimination of a free objective carrier preserves every lower bound,
including a bound known only for the projected objective. -/
theorem carrier_lower (hγ : 0 < γ) (L : ℝ) :
    (∀ x ∈ B, L ≤ q x + γ * g x) ↔
      (∀ x ∈ B, ∀ z, g x ≤ z → L ≤ q x + γ * z) := by
  constructor
  · exact fun h x hx z hz => (h x hx).trans
      (add_le_add_right (mul_le_mul_of_nonneg_left hz hγ.le) _)
  · exact fun h x hx => h x hx _ le_rfl

/-- The original and reduced problems have the same attained optimum. -/
theorem carrier (hγ : 0 < γ) (v : ℝ) :
    IsLeast ((fun x => q x + γ * g x) '' B) v ↔
      IsLeast {w | ∃ x ∈ B, ∃ z, g x ≤ z ∧ q x + γ * z = w} v := by
  constructor
  · rintro ⟨⟨x, hx, rfl⟩, least⟩
    refine ⟨⟨x, hx, g x, le_rfl, rfl⟩, ?_⟩
    rintro _ ⟨y, hy, z, hz, rfl⟩
    exact (least ⟨y, hy, rfl⟩).trans (add_le_add_right (mul_le_mul_of_nonneg_left hz hγ.le) _)
  · rintro ⟨⟨x, hx, z, hz, rfl⟩, least⟩
    refine ⟨⟨x, hx, le_antisymm (add_le_add_right (mul_le_mul_of_nonneg_left hz hγ.le) _)
      (least ⟨x, hx, g x, le_rfl, rfl⟩)⟩, ?_⟩
    rintro _ ⟨y, hy, rfl⟩
    exact least ⟨y, hy, g y, le_rfl, rfl⟩

/-- Each cell carries its own local lower bound. -/
structure Cell (X : Type*) where
  region : Set X
  bound : ℝ

/-- Both closed children inherit a parent's bound. Take `coord x = x i`
to split a box at any representable point in coordinate `i`. -/
def Cell.left (C : Cell X) (coord : X → ℝ) (t a : ℝ) : Cell X :=
  ⟨{x ∈ C.region | coord x ≤ t}, max C.bound a⟩

def Cell.right (C : Cell X) (coord : X → ℝ) (t b : ℝ) : Cell X :=
  ⟨{x ∈ C.region | t ≤ coord x}, max C.bound b⟩

structure State (X : Type*) where
  point : X
  upper : ℝ
  active : Finset (Cell X)

namespace State

/-- Only points strictly improving the incumbent upper bound still need
a live cell. The witness is stored separately from its enclosure endpoint. -/
structure Valid (B : Set X) (F : X → ℝ) (s : State X) : Prop where
  feasible : s.point ∈ B
  witness : F s.point ≤ s.upper
  bounds : ∀ C ∈ s.active, ∀ x ∈ C.region, C.bound ≤ F x
  covers : ∀ x ∈ B, F x < s.upper → ∃ C ∈ s.active, x ∈ C.region

variable {s : State X}

theorem initial {x : X} (hx : x ∈ B) {L U : ℝ} (hu : F x ≤ U)
    (hl : ∀ y ∈ B, L ≤ F y) : Valid B F ⟨x, U, {⟨B, L⟩}⟩ := by
  refine ⟨hx, hu, ?_, fun y hy _ => ⟨⟨B, L⟩, Finset.mem_singleton_self _, hy⟩⟩
  intro C hC
  obtain rfl := Finset.mem_singleton.mp hC
  exact hl

/-- Any new verified witness with a no larger upper endpoint is safe. -/
theorem Valid.improve (h : Valid B F s) {y : X} (hy : y ∈ B) {U : ℝ}
    (hu : F y ≤ U) (better : U ≤ s.upper) :
    Valid B F {s with point := y, upper := U} :=
  ⟨hy, hu, h.bounds, fun x hx he => h.covers x hx (he.trans_le better)⟩

def prune (s : State X) : State X :=
  {s with active := s.active.filter fun C => C.bound < s.upper}

/-- Discarding at equality is safe even for a non-strict optimum. -/
theorem Valid.prune (h : Valid B F s) : Valid B F s.prune := by
  refine ⟨h.feasible, h.witness, fun C hC => h.bounds C (Finset.mem_filter.mp hC).1, ?_⟩
  intro x hx he
  obtain ⟨C, hC, hxC⟩ := h.covers x hx he
  exact ⟨C, Finset.mem_filter.mpr ⟨hC, (h.bounds C hC x hxC).trans_lt he⟩, hxC⟩

def split (s : State X) (C : Cell X) (coord : X → ℝ) (t a b : ℝ) : State X :=
  {s with active := insert (C.left coord t a) (insert (C.right coord t b) (s.active.erase C))}

/-- An interruption before one of these two checks leaves the old state
valid. After both checks, replacing the parent preserves the invariant. -/
theorem Valid.split (h : Valid B F s) {C : Cell X} (hC : C ∈ s.active)
    {coord : X → ℝ} {t a b : ℝ}
    (ha : ∀ x ∈ C.region, coord x ≤ t → a ≤ F x)
    (hb : ∀ x ∈ C.region, t ≤ coord x → b ≤ F x) :
    Valid B F (s.split C coord t a b) := by
  refine ⟨h.feasible, h.witness, ?_, ?_⟩
  · intro D hD
    simp only [State.split, Finset.mem_insert, Finset.mem_erase] at hD
    rcases hD with rfl | rfl | ⟨_, hD⟩
    · exact fun x hx => max_le (h.bounds C hC x hx.1) (ha x hx.1 hx.2)
    · exact fun x hx => max_le (h.bounds C hC x hx.1) (hb x hx.1 hx.2)
    · exact h.bounds D hD
  · intro x hx he
    obtain ⟨D, hD, hxD⟩ := h.covers x hx he
    simp only [State.split, Finset.mem_insert, Finset.mem_erase]
    by_cases eq : D = C
    · subst D
      rcases le_total (coord x) t with hl | hr
      · exact ⟨C.left coord t a, .inl rfl, hxD, hl⟩
      · exact ⟨C.right coord t b, .inr (.inl rfl), hxD, hr⟩
    · exact ⟨D, .inr (.inr ⟨eq, hD⟩), hxD⟩

/-- The minimum always exists, even with no live cells. -/
def lower (s : State X) : ℝ :=
  (insert s.upper (s.active.image Cell.bound)).min' (Finset.insert_nonempty _ _)

theorem Valid.lower_le (h : Valid B F s) (x : X) (hx : x ∈ B) : s.lower ≤ F x := by
  rcases le_or_gt s.upper (F x) with he | he
  · exact (Finset.min'_le _ _ (Finset.mem_insert_self _ _)).trans he
  obtain ⟨C, hC, hxC⟩ := h.covers x hx he
  exact (Finset.min'_le _ _ (Finset.mem_insert_of_mem (Finset.mem_image_of_mem Cell.bound hC))).trans
    (h.bounds C hC x hxC)

/-- The complete-cover proposition at any committed stage, including a
stop at a work limit or at the resolution of the split coordinates. -/
theorem Valid.cover (h : Valid B F s) :
    s.lower ≤ sInf (F '' B) ∧ sInf (F '' B) ≤ s.upper := by
  have low : s.lower ∈ lowerBounds (F '' B) := by
    rintro _ ⟨x, hx, rfl⟩
    exact h.lower_le x hx
  have pt := mem_image_of_mem F h.feasible
  exact ⟨le_csInf ⟨_, pt⟩ (fun _ hy => low hy), (csInf_le ⟨_, low⟩ pt).trans h.witness⟩

/-- A verified gap certifies the actual objective at a feasible point. -/
theorem Valid.stop (h : Valid B F s) {ε : ℝ} (gap : s.upper - s.lower ≤ ε) :
    s.point ∈ B ∧ ∀ x ∈ B, F s.point ≤ F x + ε := by
  refine ⟨h.feasible, fun x hx => ?_⟩
  linarith only [h.witness, h.lower_le x hx, gap]

/-- For a carrier model the final test must use the value *after* rounding
the carrier up. It can therefore also accept a different stored witness. -/
theorem Valid.stop_carrier (h : Valid B (fun x => q x + γ * g x) s)
    (hγ : 0 < γ) {y : X} (hy : y ∈ B) {z ε : ℝ} (hz : g y ≤ z)
    (gap : q y + γ * z - s.lower ≤ ε) :
    (y ∈ B ∧ g y ≤ z) ∧
      ∀ x ∈ B, ∀ w, g x ≤ w → q y + γ * z ≤ q x + γ * w + ε := by
  refine ⟨⟨hy, hz⟩, fun x hx w hw => ?_⟩
  have low := (carrier_lower (B := B) (q := q) (g := g) hγ _).mp h.lower_le x hx w hw
  linarith only [low, gap]

end State
end Minlp.LowBox
