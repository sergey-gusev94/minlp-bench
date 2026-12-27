module

public import Minlp.ScaleProblem
public import Minlp.ScaleInputs
public import Minlp.FanLaurent
public import Minlp.SignedGraphProjection

@[expose] public section

/-!
# Fan obstruction for the compact and upward-slack paths

The third argument of the fan is fixed at one before scaling. All other
arguments run over the unit box in path order. The resulting affine row
uses only the four means, four squares and three adjacent products.
Its square coefficients are nonnegative, so it remains valid when the
squares can move upward.
-/

noncomputable section
namespace Minlp.Scale
open SimpleGraph Set
open AllocationPath (Four BoxPoint boxHull boxAtom)
open SignedGraph (Observations observe hull atom)

/-- Upper triangular coefficient array, with the full cross coefficient
assigned to the earlier index. -/
def fanMatrix : Fin 5 → Fin 5 → ℝ :=
  ![![1,-2,2,0,0], ![0,1,-2,2,0], ![0,0,1,-2,2], ![0,0,0,1,-2], ![0,0,0,0,1]]

theorem form_fanMatrix (x : Fin 5 → ℝ) : form fanMatrix x = Fan.fan x := by
  simp [form,fanMatrix,Fin.sum_univ_succ,Fan.fan,PathCuts.fan]
  ring

theorem forbidden_fan : Forbidden fanMatrix := by
  intro I _ J _ c e h
  apply Fan.not_rational_sos (Nat.zero_lt_one) c e
  intro y hy
  simpa only [pow_one, form_fanMatrix, Mono, Fan.rationalSum] using h y hy

namespace FanPath

/-- Raw evaluation of the fan row in box coordinates. -/
def eval (c : Fin 5 → ℝ) (z : BoxPoint) : ℝ :=
  c 2 ^ 2 + c 0 ^ 2 * z.2.1 0 + c 1 ^ 2 * z.2.1 1 +
    c 3 ^ 2 * z.2.1 2 + c 4 ^ 2 * z.2.1 3 +
    2 * c 2 * (c 0 * z.1 0 - c 1 * z.1 1 - c 3 * z.1 2 + c 4 * z.1 3) -
    2 * c 0 * c 1 * z.2.2 0 + 2 * c 1 * c 3 * z.2.2 1 - 2 * c 3 * c 4 * z.2.2 2

def row (c : Fin 5 → ℝ) : BoxPoint →ᵃ[ℝ] ℝ :=
  let L : BoxPoint →ₗ[ℝ] ℝ :=
    { toFun := fun z => eval c z - eval c 0
      map_add' := by intros; simp [eval]; ring
      map_smul' := by intros; simp [eval]; ring }
  AffineMap.mk' (eval c) L 0 (by intro z; simp [L])

theorem row_atom (c : Fin 5 → ℝ) (x : Four) :
    row c (boxAtom x) =
      PathCuts.fan (c 0 * x 0) (c 1 * x 1) (c 2) (c 3 * x 2) (c 4 * x 3) := by
  change eval c (boxAtom x) = _
  simp [eval,boxAtom,PathCuts.fan]
  ring

theorem valid (c : Fin 5 → ℝ) (hc : ∀ i, 0 < c i) :
    ∀ z ∈ boxHull, 0 ≤ row c z := by
  change boxHull ⊆ (row c) ⁻¹' Ici 0
  refine convexHull_min ?_ ((convex_Ici (0 : ℝ)).affine_preimage _)
  rintro _ ⟨x,hx,rfl⟩
  change 0 ≤ row c (boxAtom x)
  rw [row_atom]
  exact PathCuts.copositive (mul_nonneg (hc 0).le (hx 0).1)
    (mul_nonneg (hc 1).le (hx 1).1) (hc 2).le
    (mul_nonneg (hc 3).le (hx 2).1) (mul_nonneg (hc 4).le (hx 3).1)

private def pathObs := observe (pathGraph 4) (univ ∪ ∅)

/-- Keep one orientation of each edge. -/
def forget : Observations (pathGraph 4) (univ ∪ ∅) →ₗ[ℝ] BoxPoint where
  toFun p := (p.1, fun i => p.2.2 ⟨i, Or.inl (mem_univ _)⟩,
    fun j => p.2.1 ⟨(j.castSucc, j.succ), pathGraph_adj.mpr (Or.inl rfl)⟩)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

private theorem moment_image (z : SignedGraph.Point (Fin 4))
    (hz : z ∈ SignedGraph.moments (Fin 4)) : forget (pathObs z) ∈ boxHull := by
  let L := forget.comp pathObs
  have him : L '' SignedGraph.moments (Fin 4) = boxHull := by
    rw [SignedGraph.moments,LinearMap.image_convexHull,Set.image_image]
    rfl
  exact him ▸ (show L z ∈ L '' SignedGraph.moments (Fin 4) from ⟨z,hz,rfl⟩)

theorem signed_valid (c : Fin 5 → ℝ) (hc : ∀ i, 0 < c i) :
    ∀ y ∈ hull (pathGraph 4) univ ∅, 0 ≤ row c (forget y) := by
  rintro _ ⟨z,⟨u,hu,hm,he,hs,_⟩,rfl⟩
  refine (valid c hc _ (moment_image u hu)).trans ?_
  change eval c (forget (pathObs u)) ≤ eval c (forget (pathObs z))
  have edges (i : Fin 3) := he i.castSucc i.succ (pathGraph_adj.mpr (Or.inl rfl))
  simp only [eval,forget,pathObs,observe,LinearMap.coe_mk,AddHom.coe_mk,hm,edges]
  gcongr <;> exact hs _ (mem_univ _)

private def arg (x : Fin 5 → Seq) (n : ℕ) : Four :=
  ![x 0 n, x 1 n, x 3 n, x 4 n]

private theorem arg_mem {x : Fin 5 → Seq} (hx : ∀ i n, x i n ∈ Ioc (0:ℝ) 1)
    (n : ℕ) : arg x n ∈ AllocationPath.box := by
  have h (i : Fin 5) : x i n ∈ Icc (0:ℝ) 1 := ⟨(hx i n).1.le, (hx i n).2⟩
  intro i
  fin_cases i
  · exact h 0
  · exact h 1
  · exact h 3
  · exact h 4

private theorem sample {x : Fin 5 → Seq} (hb : x 2 = 1) (c : Fin 5 → ℝ) (n : ℕ) :
    row c (boxAtom (arg x n)) = form fanMatrix (fun i => c i * x i n) := by
  rw [row_atom, form_fanMatrix]
  simp [Fan.fan,arg,hb]

/-- The compact box moments and the upward-slack path share the same
sequence of atoms and the same rescaled rows. -/
theorem obstructions :
    Nonempty (Obstruction fanMatrix 2 boxHull) ∧
      Nonempty (Obstruction fanMatrix 2 (hull (pathGraph 4) univ ∅)) := by
  obtain ⟨x,sc,hb,hx⟩ := one_scales (2 : Fin 5)
  constructor
  · exact ⟨⟨x,sc,fun n => boxAtom (arg x n),fun n =>
      subset_convexHull ℝ _ ⟨arg x n,arg_mem hx n,rfl⟩,
      fun c hc => ⟨row c,valid c hc,sample hb c⟩⟩⟩
  · refine ⟨⟨x,sc,fun n => pathObs (atom (arg x n)),?_,fun c hc =>
      ⟨(row c).comp forget.toAffineMap,signed_valid c hc,sample hb c⟩⟩⟩
    intro n
    refine ⟨_,⟨atom (arg x n),?_,fun _ => rfl,fun _ _ _ => rfl,fun _ _ => le_rfl,
      fun _ _ => le_rfl⟩,rfl⟩
    exact subset_convexHull ℝ _ ⟨arg x n,arg_mem hx n,rfl⟩

end FanPath
end Minlp.Scale
