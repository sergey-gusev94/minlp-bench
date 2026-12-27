module

public import Minlp.AllocationSupport
public import Mathlib.Basic.Real.Basic
public import Mathlib.Analysis.Convex.Extreme
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Vertices of allocation faces

See `report/theory/resource-rank-product-hulls/details.tex`.
Translate the lower bounds to zero and use support reduction without edges.
This yields a vertex decomposition without any full rank assumption on
the equations. Only coordinates that can vary need a status in the list.
-/

noncomputable section
namespace Minlp.AllocationSupport
open Finset
open scoped Classical

variable {V W : Type*} [Fintype V] [AddCommGroup W] [Module ℝ W]
    (A : (V → ℝ) →ₗ[ℝ] W) (b : W) (l u : V → ℝ)

/-- At a vertex the equalities and active bounds alone determine the vector. -/
def pinned (x : V → ℝ) : Prop :=
  ∀ y, A y = b → (∀ i, x i = l i ∨ x i = u i → y i = x i) → y = x

omit [Fintype V] in
theorem pinned_iff {x : V → ℝ} (hx : A x = b) :
    pinned A b l u x ↔
      ∀ d : V → ℝ, A d = 0 → (∀ i, x i = l i ∨ x i = u i → d i = 0) → d = 0 := by
  constructor
  · intro hp d hd hb
    have he := hp (d + x) (by simp [hd, hx]) fun i hi => by simp [hb i hi]
    exact add_right_cancel (he.trans (zero_add x).symm)
  · intro hd y hy hb
    exact sub_eq_zero.mp (hd (y - x) (by simp [hy, hx]) fun i hi => by simp [hb i hi])

private def vertices : Set (V → ℝ) :=
  {x | A x = b ∧ x ∈ Set.Icc l u ∧ pinned A b l u x}

private theorem hull_vertices :
    convexHull ℝ (vertices A b l u) = {x | A x = b ∧ x ∈ Set.Icc l u} := by
  apply Set.Subset.antisymm
  · refine convexHull_min (fun _ hx => ⟨hx.1, hx.2.1⟩) ?_
    rintro x ⟨hx, bx⟩ y ⟨hy, by'⟩ a c ha hc h
    refine ⟨?_, convex_Icc l u bx by' ha hc h⟩
    rw [map_add, map_smul, map_smul, hx, hy, ← add_smul, h, one_smul]
  rintro x ⟨hx, bx⟩
  let E := fun (_ _ : V) => False
  let P (y : V → ℝ) := A y = b - A l ∧ Box (u - l) y ∧
    Admissible A E (free (u - l) y)
  let S := convexHull ℝ (vertices A b l u)
  have h : convexHull ℝ (atoms E (id : V → V) P) ⊆ {z | z.1 + l ∈ S} := by
    apply convexHull_min
    · rintro _ ⟨y, t, ⟨hy, box, adm⟩, _, rfl⟩
      change y + l ∈ S
      have eq : A (y + l) = b := by rw [map_add, hy, sub_add_cancel]
      refine subset_convexHull ℝ _ ⟨eq, ⟨fun i => ?_, fun i => ?_⟩,
        (pinned_iff A b l u eq).mpr ?_⟩
      · exact le_add_of_nonneg_left (box i).1
      · exact le_sub_iff_add_le.mp (box i).2
      · intro d hd hb
        refine adm d hd (fun i hi => mem_free.mpr ⟨?_, ?_⟩) (fun _ _ he => he.elim)
        · exact (box i).1.lt_of_ne fun h₀ => hi (hb i (.inl (by simp [← h₀])))
        · exact (box i).2.lt_of_ne fun he => hi (hb i (.inr (eq_sub_iff_add_eq.mp he)))
    · intro y hy z hz a c ha hc hsum
      change a • y.1 + c • z.1 + l ∈ S
      have he : a • (y.1 + l) + c • (z.1 + l) = a • y.1 + c • z.1 + l := by
        rw [smul_add, smul_add, add_add_add_comm, ← add_smul, hsum, one_smul]
      rw [← he]
      exact convex_convexHull ℝ _ hy hz ha hc hsum
  have box : Box (u - l) (x - l) := fun i =>
    ⟨sub_nonneg.mpr (bx.1 i), sub_le_sub (bx.2 i) le_rfl⟩
  have mem : lift E (x - l) 0 ∈ convexHull ℝ (atoms E (id : V → V) P) := by
    unfold P
    rw [← terminal_hull]
    exact subset_convexHull ℝ _ ⟨x - l, 0, ⟨by rw [map_sub, hx], box⟩, fun _ => sq_nonneg _, rfl⟩
  have res : x - l + l ∈ S := h mem
  rwa [sub_add_cancel] at res

/-- The active bounds determine a feasible point exactly when it is extreme.
Equivalently, by `pinned_iff`, the columns on its strictly free coordinates
are independent. -/
theorem face_extreme_iff (x : V → ℝ) :
    x ∈ Set.extremePoints ℝ {y | A y = b ∧ y ∈ Set.Icc l u} ↔
      A x = b ∧ x ∈ Set.Icc l u ∧ pinned A b l u x := by
  constructor
  · rw [← hull_vertices]
    exact fun hx => extremePoints_convexHull_subset (A := vertices A b l u) hx
  rintro ⟨hx, bx, hp⟩
  refine mem_extremePoints_iff_left.mpr ⟨⟨hx, bx⟩, ?_⟩
  rintro y ⟨hy, by'⟩ z ⟨_, bz⟩ ⟨a, c, ha, hc, hsum, he⟩
  refine hp y hy fun i hi => ?_
  have eq : a * y i + c * z i = x i := congrFun he i
  have mix : a * (y i - x i) + c * (z i - x i) = 0 := by
    rw [mul_sub, mul_sub, sub_add_sub_comm, ← add_mul, hsum, one_mul, eq, sub_self]
  rcases hi with hl|hu
  · have ly := hl.le.trans (by'.1 i)
    have lz := hl.le.trans (bz.1 i)
    exact le_antisymm (by
      by_contra! hgt
      exact (add_pos_of_pos_of_nonneg (mul_pos ha (sub_pos.mpr hgt))
        (mul_nonneg hc.le (sub_nonneg.mpr lz))).ne' mix) ly
  · have uy := (by'.2 i).trans hu.ge
    have uz := (bz.2 i).trans hu.ge
    exact le_antisymm uy (by
      by_contra! hlt
      exact (add_neg_of_neg_of_nonpos (mul_neg_of_pos_of_neg ha (sub_neg.mpr hlt))
        (mul_nonpos_of_nonneg_of_nonpos hc.le (sub_nonpos.mpr uz))).ne mix)

/-- Each varying coordinate is at its lower bound, at its upper bound, or
unresolved. A coordinate fixed at both bounds uses the lower status. -/
def vertexStatus (F : Finset V) (x : V → ℝ) (i : F) : Option Bool :=
  if x i = l i then some false else if x i = u i then some true else none

omit [Fintype V] in
private theorem status_inj (F : Finset V) (fix : ∀ i, i ∉ F → l i = u i) :
    Set.InjOn (vertexStatus l u F) (vertices A b l u) := by
  intro x hx y hy eq
  symm
  apply hx.2.2 y hy.1
  intro i hi
  by_cases h : i ∈ F
  · have e := congrFun eq ⟨i, h⟩
    simp only [vertexStatus] at e
    split_ifs at e <;> grind
  have exact_bound (z : V → ℝ) (hz : z ∈ Set.Icc l u) : z i = l i :=
    le_antisymm ((hz.2 i).trans_eq (fix i h).symm) (hz.1 i)
  rw [exact_bound y hy.2.1, exact_bound x hx.2.1]

/-- The list of extreme points is finite even when the box has fixed
coordinates or the affine equations are redundant. -/
theorem vertex_list (F : Finset V) (fix : ∀ i, i ∉ F → l i = u i) :
    ∃ R : Finset (V → ℝ), R.card ≤ 3 ^ F.card ∧
      (R : Set (V → ℝ)) = Set.extremePoints ℝ {x | A x = b ∧ x ∈ Set.Icc l u} ∧
      convexHull ℝ (R : Set (V → ℝ)) = {x | A x = b ∧ x ∈ Set.Icc l u} := by
  have inj := status_inj A b l u F fix
  have hfin : (vertices A b l u).Finite :=
    Set.Finite.of_injOn (Set.mapsTo_univ _ _) inj Set.finite_univ
  refine ⟨hfin.toFinset, ?_, ?_, ?_⟩
  · rw [← card_image_of_injOn (f := vertexStatus l u F) (by rwa [Set.Finite.coe_toFinset])]
    simpa [Fintype.card_fun] using
      card_le_univ (hfin.toFinset.image (vertexStatus l u F))
  · rw [Set.Finite.coe_toFinset]
    exact Set.ext fun x => (face_extreme_iff A b l u x).symm
  · rw [Set.Finite.coe_toFinset, hull_vertices]

/-- The ordinary convex hull of at most three choices per varying coordinate
recovers the entire face, including the case of an empty face. -/
theorem face_vertices (F : Finset V) (fix : ∀ i, i ∉ F → l i = u i) :
    ∃ R : Finset (V → ℝ), R.card ≤ 3 ^ F.card ∧
      convexHull ℝ (R : Set (V → ℝ)) = {x | A x = b ∧ x ∈ Set.Icc l u} := by
  obtain ⟨R, hc, _, he⟩ := vertex_list A b l u F fix
  exact ⟨R, hc, he⟩

end Minlp.AllocationSupport
