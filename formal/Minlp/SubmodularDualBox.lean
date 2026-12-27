module

public import Minlp.CompactHull
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Topology.Sion

@[expose] public section

/-!
# Sparse certificates for a finite family of linear bounds on a cube

Sion's theorem produces a single convex combination valid on the whole cube.
Carathéodory's theorem bounds the number of rows required.
-/

namespace Minlp.GreedySubmod
open Finset
open scoped Classical

variable {I J : Type*} [Fintype I] [Fintype J]

theorem sparse_box (w : J → I → ℝ) (d : ℝ)
    (h : ∀ x : I → ℝ, x ∈ Set.Icc 0 1 → ∃ j, d ≤ ∑ i, w j i * x i) :
    ∃ m : J → ℝ, (∀ j, 0 ≤ m j) ∧ (∑ j, m j = 1) ∧
      (univ.filter fun j => m j ≠ 0).card ≤ Fintype.card I + 1 ∧
      ∀ x : I → ℝ, x ∈ Set.Icc 0 1 → d ≤ ∑ i, (∑ j, m j * w j i) * x i := by
  let C : Set (I → ℝ) := Set.Icc 0 1
  let H := convexHull ℝ (Set.range w)
  let pay (x y : I → ℝ) := y ⬝ᵥ x
  have cC : Convex ℝ C := convex_Icc _ _
  have cH : Convex ℝ H := convex_convexHull _ _
  have mem (j : J) : w j ∈ H := subset_convexHull ℝ _ (Set.mem_range_self j)
  have hz : (0 : I → ℝ) ∈ C := ⟨le_rfl, fun _ => zero_le_one⟩
  obtain ⟨j₀, _⟩ := h 0 hz
  have hs : ∃ x ∈ C, ∃ y ∈ H, IsSaddlePointOn C H pay x y := by
    refine Sion.exists_isSaddlePointOn ⟨0, hz⟩ cC isCompact_Icc ?_ ?_ cH
      ⟨w j₀, mem j₀⟩ (Minlp.isCompact_convexHull (Set.finite_range w).isCompact) ?_ ?_
    · intro y _
      apply ContinuousOn.lowerSemicontinuousOn
      unfold pay dotProduct
      fun_prop
    · intro y _
      refine ConvexOn.quasiconvexOn ⟨cC, ?_⟩
      intro _ _ _ _ _ _ _ _ _
      simp only [pay, dotProduct_add, dotProduct_smul, le_refl]
    · intro x _
      apply ContinuousOn.upperSemicontinuousOn
      unfold pay dotProduct
      fun_prop
    · intro x _
      refine ConcaveOn.quasiconcaveOn ⟨cH, ?_⟩
      intro _ _ _ _ _ _ _ _ _
      simp only [pay, add_dotProduct, smul_dotProduct, le_refl]
  obtain ⟨x, hx, y, hy, opt⟩ := hs
  obtain ⟨j, hj⟩ := h x hx
  obtain ⟨K, inst, z, r, rz, hi, hr, hsum, hval⟩ :=
    eq_pos_convex_span_of_mem_convexHull hy
  have size := hi.card_le_finrank_succ.trans (Nat.succ_le_succ (Submodule.finrank_le _))
  rw [Module.finrank_pi] at size
  choose a ha using (fun k : K => rz (Set.mem_range_self k))
  let m (l : J) := ∑ k, if a k = l then r k else 0
  have lift (f : J → ℝ) : (∑ l, m l * f l) = ∑ k, r k * f (a k) := by
    simp only [m, sum_mul]
    rw [sum_comm]
    simp [ite_mul]
  refine ⟨m, fun l => sum_nonneg fun k _ => ite_nonneg (hr k).le le_rfl,
    ?_, ?_, ?_⟩
  · simpa using (lift (fun _ => 1)).trans (by simpa using hsum)
  · have sub : (univ.filter fun l => m l ≠ 0) ⊆ univ.image a := by
      intro l hl
      by_contra no
      have ne : ∀ k, a k ≠ l := fun k hk => no (mem_image.mpr ⟨k, mem_univ _, hk⟩)
      exact (mem_filter.mp hl).2 (by simp [m, ne])
    exact (card_le_card sub).trans (card_image_le.trans (by simpa using size))
  · intro u hu
    have avg (i : I) : (∑ l, m l * w l i) = y i := by
      rw [lift (fun l => w l i)]
      simpa only [ha, sum_apply, Pi.smul_apply, smul_eq_mul] using congrFun hval i
    simp only [avg]
    exact hj.trans (opt u hu (w j) (mem j))

end Minlp.GreedySubmod
