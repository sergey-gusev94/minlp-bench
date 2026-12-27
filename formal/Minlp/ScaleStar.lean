module

public import Minlp.ScaleProblem
public import Minlp.ScaleInputs
public import Minlp.FanLaurentStar
public import Minlp.SignedGraphProjection
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# A rescaling obstruction for the four-leaf star

Split the center into complementary coordinates and rescale all six
coordinates independently. The resulting polynomial on the five-variable
box uses only the observed edge products. Its square coefficients are
positive, so its affine row remains valid with upward square slacks.
-/

noncomputable section
namespace Minlp.Scale
open SignedGraph SimpleGraph Set

namespace FourLeaf

private abbrev G := starGraph (0 : Fin 5)
private abbrev P := (univ : Set (Fin 5)) ∪ ∅
private abbrev Obs := Observations G P
private abbrev C := Fin 6 → ℝ

private def A : Fin 6 → Fin 6 → ℝ :=
  ![![7,-5,-1,-9,6,4], ![0,1,1,3,-3,-1], ![0,0,1,0,0,0],
    ![0,0,0,3,0,0], ![0,0,0,0,3,0], ![0,0,0,0,0,1]]

private lemma form_eq (x : C) : form A x = StarForm.star x := by
  simp [form,A,StarForm.star,Fin.sum_univ_succ]
  ring

private lemma forbidden : Scale.Forbidden A := by
  intro I _ J _ c e he
  apply StarForm.not_rational_sos (d := 1) (by decide) c e
  intro y hy
  simpa only [pow_one,form_eq,Mono,Fan.rationalSum] using he y hy

private def edge (i : Fin 4) : {e : Fin 5 × Fin 5 // G.Adj e.1 e.2} :=
  ⟨(0,i.succ),starGraph_adj.mpr ⟨(Fin.succ_ne_zero i).symm,Or.inl rfl⟩⟩

private def sqIndex (i : Fin 5) : P := ⟨i,Or.inl (mem_univ _)⟩

private def diag (c : C) : Fin 5 → ℝ :=
  ![7*c 0^2 + 5*c 0*c 1 + c 1^2, c 2^2, 3*c 3^2, 3*c 4^2, c 5^2]

private def means (c : C) : Fin 5 → ℝ :=
  ![-14*c 0^2 - 5*c 0*c 1, -c 0*c 2, -9*c 0*c 3, 6*c 0*c 4, 4*c 0*c 5]

private def products (c : C) : Fin 4 → ℝ :=
  ![(c 0+c 1)*c 2, (9*c 0+3*c 1)*c 3, (-6*c 0-3*c 1)*c 4, (-4*c 0-c 1)*c 5]

private def linear (c : C) : Obs →ₗ[ℝ] ℝ where
  toFun z := (∑ i, diag c i * z.2.2 (sqIndex i)) + (∑ i, means c i * z.1 i) +
    ∑ i, products c i * z.2.1 (edge i)
  map_add' x y := by simp [mul_add,Finset.sum_add_distrib]; ring
  map_smul' t z := by simp [mul_add,Finset.mul_sum,mul_left_comm _ t]

private def row (c : C) : Obs →ᵃ[ℝ] ℝ :=
  (linear c).toAffineMap + AffineMap.const ℝ Obs (7*c 0^2)

private def extend (y : Fin 5 → ℝ) : C := Matrix.vecCons (1-y 0) y

private lemma row_atom (c : C) (y : Fin 5 → ℝ) :
    row c (observe G P (atom y)) = form A (fun i => c i * extend y i) := by
  rw [form_eq]
  simp [row,linear,diag,means,products,sqIndex,edge,atom,observe,Fin.sum_univ_succ,
    StarForm.star,extend]
  ring

private lemma row_valid (c : C) (hc : ∀ i, 0 < c i) :
    ∀ z ∈ hull G univ ∅, 0 ≤ row c z := by
  rintro _ ⟨z,⟨u,hu,m,e,s,_⟩,rfl⟩
  have h : 0 ≤ row c (observe G P u) := by
    refine convexHull_min ?_ ((convex_Ici (0:ℝ)).affine_preimage
      ((row c).comp (observe G P).toAffineMap)) hu
    rintro _ ⟨y,hy,rfl⟩
    change 0 ≤ row c (observe G P (atom y))
    rw [row_atom,form_eq]
    apply StarForm.copositive
    intro i
    apply mul_nonneg (hc i).le
    cases i using Fin.cases with
    | zero => exact sub_nonneg.mpr (hy 0).2
    | succ j => exact (hy j).1
  apply h.trans
  have hd (i : Fin 5) : 0 ≤ diag c i := by
    have h₀ := hc 0
    have h₁ := hc 1
    fin_cases i <;> simp [diag] <;> positivity
  have hprod (i : Fin 4) : u.2.1 0 i.succ = z.2.1 0 i.succ := e _ _ (edge i).property
  simp [row,linear,observe,edge,sqIndex,hprod,m]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (s i (mem_univ _)) (hd i)

end FourLeaf
open FourLeaf

/-- The two hub arguments are 1−t and t, so the five observed coordinates
realize the six scales without an independent sixth box variable. -/
theorem star_obstruction : ∃ A : Fin 6 → Fin 6 → ℝ, Scale.Forbidden A ∧
    Nonempty (Obstruction A (0 : Fin 6) (hull (starGraph (0 : Fin 5)) univ ∅)) := by
  obtain ⟨x,hx,h0,bounds⟩ := split_scales (0 : Fin 6) 1 (by decide)
  let y (n : ℕ) (i : Fin 5) := x i.succ n
  refine ⟨A,forbidden,⟨x,hx,fun n => observe G P (atom (y n)),?_,?_⟩⟩
  · intro n
    have hy : y n ∈ box (Fin 5) :=
      fun i => ⟨(bounds i.succ n).1.le,(bounds i.succ n).2⟩
    exact ⟨atom (y n),⟨atom (y n),subset_convexHull ℝ _ (mem_image_of_mem _ hy),
      fun _ => rfl,fun _ _ _ => rfl,fun _ _ => le_rfl,by simp⟩,rfl⟩
  · intro c hc
    refine ⟨row c,row_valid c hc,fun n => ?_⟩
    have h (i : Fin 6) : FourLeaf.extend (y n) i = x i n := by
      cases i using Fin.cases with
      | zero => exact (congrFun h0 n).symm
      | succ j => rfl
    simp only [row_atom,h]

end Minlp.Scale
