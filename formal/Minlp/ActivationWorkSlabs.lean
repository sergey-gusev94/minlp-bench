module

public import Minlp.ActivationWorkBisection

@[expose] public section

/-!
# Sampling planar masks using only order comparisons

Index each open gap by its preceding event or the left tail. At the
next level a nonvertical line indexes the gap immediately above it.
The rational points witnessing these gaps need never be computed.
Comparisons of slopes and positions determine their exact signatures,
including for parallel and coincident lines.
-/

namespace Minlp.ActivationWork.Slabs

open Finset ActivationCovers ActivationCovers.Regions
open Regions.Line

abbrev Cell := Option Location × Option Line

def tags {X : Type*} [DecidableEq X] (S : Finset X) :=
  insert none (S.image some)

def cells (S : Finset Line) : Finset Cell := tags (xList S) ×ˢ tags (graphs S)

def past (x : Option Location) (z : Location) : Bool := x.elim false (ordered z)

/-- Is line i no higher than line j in the indicated slab? -/
def lower (x : Option Location) (i j : Line) : Bool :=
  if i.m = j.m then ordered (ordinate 0 i) (ordinate 0 j)
  else if i.m < j.m then past x (meet i j) else !(past x (meet i j))

/-- Exact line comparison at a symbolic cell. -/
def active (c : Cell) (i : Line) : Bool :=
  if i.b = 0 then
    if i.a = 0 then ordered (single i.t) (single (rat 0))
    else if 0 < i.a then past c.1 i.vertical else !(past c.1 i.vertical)
  else
    let below := c.2.elim false (lower c.1 i)
    if 0 < i.b then below else !below

theorem count (S : Finset Line) :
    (cells S).card ≤ (S.card+S.card*S.card+1)*(S.card+1) := by
  have g : (graphs S).card ≤ S.card := card_filter_le _ _
  have e : (xList S).card ≤ S.card+S.card*S.card := by
    refine (card_union_le _ _).trans (Nat.add_le_add
      (card_image_le.trans (card_filter_le _ _)) (card_image_le.trans
        ((card_filter_le _ _).trans ?_)))
    rw [card_product]
    exact Nat.mul_le_mul g g
  have size {X : Type} [DecidableEq X] (V : Finset X) : (tags V).card ≤ V.card+1 :=
    (card_insert_le _ _).trans (Nat.add_le_add_right card_image_le _)
  rw [cells,card_product]
  exact Nat.mul_le_mul ((size _).trans (Nat.add_le_add_right e 1))
    ((size _).trans (Nat.add_le_add_right g 1))

noncomputable section

def anchor {X : Type*} (E : Finset ℝ) (f : X → ℝ) : Option X → ℚ
  | none => (below E).choose
  | some z => (after E (f z)).choose

theorem anchor_image {X : Type*} [DecidableEq X] (S : Finset X)
    {E : Finset ℝ} (f : X → ℝ) (he : S.image f = E) :
    (tags S).image (anchor E f) = gaps E := by
  subst E
  unfold gaps
  simp [tags,image_insert,image_image,Function.comp_def,anchor]

theorem precedes {X : Type*} {E : Finset ℝ} (f : X → ℝ) (x : Option X)
    {r : ℝ} (hr : r ∈ E) :
    r < (anchor E f x : ℝ) ↔ x.elim False (fun z => r ≤ f z) := by
  cases x with
  | none => exact iff_of_false (not_lt_of_ge ((below E).choose_spec r hr).le) id
  | some z =>
    have h := (after E (f z)).choose_spec
    exact ⟨fun a => le_of_not_gt fun b => a.not_ge (h.2 r hr b).le,fun a => a.trans_lt h.1⟩

theorem past_iff {E : Finset ℝ} (x : Option Location) {z : Location}
    (hz : position z ∈ E) : past x z ↔ position z < (anchor E position x : ℝ) := by
  rw [precedes _ _ hz]
  cases x <;> simp [past,ordered_iff]

def abscissa (S : Finset Line) := anchor (events (S.image test)) position

def ordinateAt (S : Finset Line) (x : Option Location) :=
  anchor (heights (S.image test) (abscissa S x))
    (fun j : Line => Regions.height (abscissa S x) j.test)

def witness (S : Finset Line) (c : Cell) :=
  (abscissa S c.1, ordinateAt S c.1 c.2)

theorem horizontal (S : Finset Line) :
    (tags (xList S)).image (abscissa S) = gaps (events (S.image test)) :=
  anchor_image _ _ (xList_spec S)

theorem vertical_image (S : Finset Line) (x : Option Location) :
    (tags (graphs S)).image (ordinateAt S x) =
      gaps (heights (S.image test) (abscissa S x)) := by
  apply anchor_image
  rw [heights,graphs_test,image_image]
  rfl

/-- The symbolic cells and the slab sampler give exactly the same set
of witnesses. Duplicate positions and heights are harmless. -/
theorem image (S : Finset Line) :
    (cells S).image (witness S) = samples (S.image test) := by
  ext p
  constructor
  · intro h
    obtain ⟨⟨x,y⟩,hxy,rfl⟩ := mem_image.mp h
    obtain ⟨hx,hy⟩ := mem_product.mp hxy
    have q := mem_image_of_mem (abscissa S) hx
    have r := mem_image_of_mem (ordinateAt S x) hy
    rw [horizontal] at q
    rw [vertical_image] at r
    exact mem_biUnion.mpr ⟨_,q,mem_image_of_mem _ r⟩
  · intro h
    obtain ⟨q,hq,hr⟩ := mem_biUnion.mp h
    rw [← horizontal] at hq
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hq
    obtain ⟨r,hm,rfl⟩ := mem_image.mp hr
    rw [← vertical_image] at hm
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hm
    exact mem_image.mpr ⟨(x,y),mem_product.mpr ⟨hx,hy⟩,rfl⟩

variable {S : Finset Line} {i j : Line} {x : Option Location}

theorem lower_iff (hx : x ∈ tags (xList S)) (hi : i ∈ graphs S) (hj : j ∈ graphs S) :
    lower x i j ↔ Regions.height (abscissa S x) i.test ≤ Regions.height (abscissa S x) j.test := by
  by_cases same : i.m = j.m
  · simp [lower,same,ordered_iff,ordinate_test,Regions.height,slope_test]
  have hm : position (meet i j) ∈ events (S.image test) := by
    rw [← xList_spec]
    exact mem_image_of_mem _ (mem_union_right _ (mem_image.mpr ⟨(i,j),
      mem_filter.mpr ⟨mem_product.mpr ⟨hi,hj⟩,same⟩,rfl⟩))
  have pastx : past x (meet i j) ↔ crossing i.test j.test < (abscissa S x : ℝ) := by
    rw [← meet_test]
    exact past_iff x hm
  have avoid : (abscissa S x : ℝ) ≠ crossing i.test j.test := by
    have h := mem_image_of_mem (abscissa S) hx
    rw [horizontal] at h
    rw [← meet_test]
    exact fun e => gaps_avoid h (e.symm ▸ hm)
  have cmp : Regions.height (abscissa S x) i.test ≤ Regions.height (abscissa S x) j.test ↔
      (slope i.test-slope j.test)*(abscissa S x : ℝ) ≤ offset j.test-offset i.test := by
    unfold Regions.height
    constructor <;> intro h <;> linarith
  rw [cmp,lower,ite_eq_right same]
  rcases lt_or_gt_of_ne same with lt|gt
  · have hn : slope i.test-slope j.test < 0 := by
      rw [slope_test,slope_test]; exact sub_neg.mpr (Rat.cast_lt.mpr lt)
    rw [ite_eq_left lt,pastx,← div_le_iff_of_neg' hn]
    exact ⟨le_of_lt,fun h => lt_of_le_of_ne h avoid.symm⟩
  · have hp : 0 < slope i.test - slope j.test := by
      rw [slope_test,slope_test]; exact sub_pos.mpr (Rat.cast_lt.mpr gt)
    rw [ite_eq_right gt.not_gt, Bool.not_eq_true',← Bool.not_eq_true, pastx,not_lt,
      ← le_div_iff₀' hp]
    rfl

private theorem flag {a : ℚ} {t : Bool} {v q : ℝ}
    (nz : a ≠ 0) (avoid : q ≠ v / (a : ℝ)) (h : t ↔ v / (a : ℝ) < q) :
    (if 0 < a then t else !t) ↔ v ≤ (a : ℝ) * q := by
  rcases nz.lt_or_gt with hn|hp
  · rw [ite_eq_right hn.not_gt,Bool.not_eq_true',← Bool.not_eq_true,h,not_lt,
      ← le_div_iff_of_neg' (Rat.cast_lt_zero.mpr hn)]
  · rw [ite_eq_left hp,h,← div_le_iff₀' (Rat.cast_pos.mpr hp)]
    exact ⟨le_of_lt,fun e => lt_of_le_of_ne e avoid.symm⟩

theorem active_spec {c : Cell} (hc : c ∈ cells S) (hi : i ∈ S) :
    active c i ↔ i.test.2 ≤ score i.test.1 (point (witness S c)) := by
  obtain ⟨x,y⟩ := c
  obtain ⟨hx,hy⟩ := mem_product.mp hc
  have form : score i.test.1 (point (witness S (x,y))) =
      (i.a : ℝ) * (abscissa S x) + i.b * (ordinateAt S x y) := by
    simp [score,test,point,witness,Fin.sum_univ_two]
  rw [form,active]
  by_cases hb : i.b = 0
  · rw [ite_eq_left hb,hb,Rat.cast_zero,zero_mul,add_zero]
    by_cases ha : i.a = 0
    · simp [ha,ordered_iff,test]
    have hv : position i.vertical ∈ events (S.image test) := by
      rw [← xList_spec]
      exact mem_image_of_mem _ (mem_union_left _ (mem_image_of_mem _
        (mem_filter.mpr ⟨hi,hb,ha⟩)))
    have gap := mem_image_of_mem (abscissa S) hx
    rw [horizontal] at gap
    have he : position i.vertical = i.test.2 / (i.a : ℝ) := i.vertical_test
    rw [ite_eq_right ha]
    apply flag ha
    · rw [← he]
      exact fun e => gaps_avoid gap (e.symm ▸ hv)
    · rw [← he]
      exact past_iff x hv
  rw [ite_eq_right hb]
  have hg : i ∈ graphs S := mem_filter.mpr ⟨hi,hb⟩
  have hm : Regions.height (abscissa S x) i.test ∈ heights (S.image test) (abscissa S x) := by
    rw [heights,graphs_test]
    exact mem_image_of_mem _ (mem_image_of_mem _ hg)
  have hygap := mem_image_of_mem (ordinateAt S x) hy
  rw [vertical_image] at hygap
  have he : Regions.height (abscissa S x) i.test =
      (i.test.2 - (i.a : ℝ) * abscissa S x) / (i.b : ℝ) := by
    simp [Regions.height,slope,offset,test,div_eq_mul_inv]
    ring
  rw [← sub_le_iff_le_add']
  apply flag hb
  · rw [← he]
    exact fun e => gaps_avoid hygap (e.symm ▸ hm)
  · rw [← he]
    unfold ordinateAt
    rw [precedes _ _ hm]
    cases y with
    | none => simp
    | some j =>
      have hj : j ∈ graphs S := by simpa [tags] using hy
      exact lower_iff hx hg hj

end
end Minlp.ActivationWork.Slabs
