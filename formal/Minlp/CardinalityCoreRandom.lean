module

public import Mathlib.Data.Sym.Sym2
public import Mathlib.Probability.Independence.Basic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# The four-point obstruction for random pair costs

The dense random model has one independent real draw per unordered pair.
No common law or density is needed. It suffices that singletons have
probability zero under each marginal law.
-/

noncomputable section
open scoped Classical
open Finset MeasureTheory ProbabilityTheory
namespace Minlp.CardinalityCore.Random

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- A non-atomic random variable misses an independent target almost surely.
Each vertical section of the diagonal is a singleton. -/
private theorem miss {Y Z : Ω → ℝ} (my : Measurable Y) (mz : Measurable Z)
    (ind : IndepFun Y Z μ) (atom : ∀ x, μ.map Z {x} = 0) :
    ∀ᵐ ω ∂μ, Y ω ≠ Z ω := by
  have ne : MeasurableSet {z : ℝ × ℝ | z.1 ≠ z.2} :=
    (measurableSet_eq_fun measurable_fst measurable_snd).compl
  apply (ae_map_iff (my.prodMk mz).aemeasurable ne).mp
  rw [ind.map_prod_eq_prod_map_map my.aemeasurable mz.aemeasurable,
    Measure.ae_prod_iff_ae_ae ne]
  refine Filter.Eventually.of_forall fun y => ae_iff.mpr ?_
  simpa [eq_comm] using atom y

private theorem no_tie {E : Type*} {X : E → Ω → ℝ} (m : ∀ i, Measurable (X i))
    (ind : iIndepFun X μ) (atom : ∀ i x, μ.map (X i) {x} = 0)
    (a b c d : E) (ab : a ≠ b) (ac : a ≠ c) (ad : a ≠ d) :
    ∀ᵐ ω ∂μ, X a ω + X b ω ≠ X c ω + X d ω := by
  let S : Finset E := {b,c,d}
  let T : Finset E := {a}
  have disj : Disjoint S T := by simp [S,T,ab,ac,ad]
  let B : S := ⟨b,by simp [S]⟩
  let C : S := ⟨c,by simp [S]⟩
  let D : S := ⟨d,by simp [S]⟩
  let A : T := ⟨a,by simp [T]⟩
  have left : Measurable (fun f : S → ℝ => f C + f D - f B) :=
    ((measurable_pi_apply C).add (measurable_pi_apply D)).sub (measurable_pi_apply B)
  have right : Measurable (fun f : T → ℝ => f A) := measurable_pi_apply A
  have independent : IndepFun (fun ω => X c ω + X d ω - X b ω) (X a) μ :=
    (ind.indepFun_finset S T disj m).comp left right
  filter_upwards [miss (((m c).add (m d)).sub (m b)) (m a) independent (atom a)] with ω ne
  exact fun h => ne (sub_eq_iff_eq_add.mpr h.symm)

/-- An unordered pair of distinct indices carries one real coefficient. -/
abbrev Edge (ι : Type*) := {e : Sym2 ι // ¬e.IsDiag}

def edge {ι : Type*} {i j : ι} (h : i ≠ j) : Edge ι :=
  ⟨s(i,j), fun d => h (Sym2.mk_isDiag_iff.mp d)⟩

variable {ι : Type*} [Fintype ι] {X : Edge ι → Ω → ℝ}

/-- Almost surely, no four distinct vertices satisfy even the first
pairing identity. The same event works for all subsets and potentials. -/
theorem no_four (m : ∀ i, Measurable (X i)) (ind : iIndepFun X μ)
    (atom : ∀ i x, μ.map (X i) {x} = 0) :
    ∀ᵐ ω ∂μ, ∀ (i j r s : ι) (ij : i ≠ j) (ir : i ≠ r) (_ : i ≠ s)
      (_ : j ≠ r) (js : j ≠ s) (rs : r ≠ s),
      X (edge ij) ω + X (edge rs) ω ≠ X (edge ir) ω + X (edge js) ω := by
  simp only [ae_all_iff]
  intro i j r s ij ir is jr js rs
  apply no_tie m ind atom
  · simp [edge,ir,is]
  · simp [edge,jr,ir]
  · simp [edge,ij,is]

variable [DecidableEq ι]

/-- Under independent continuous costs every real residual cover contains
at least n-3 vertices, even if the potentials depend on all the draws. -/
theorem cover_size (m : ∀ i, Measurable (X i)) (ind : iIndepFun X μ)
    (atom : ∀ i x, μ.map (X i) {x} = 0) :
    ∀ᵐ ω ∂μ, ∀ (U C : Finset ι) (p : ι → ℝ),
      (∀ i ∈ U \ C, ∀ j ∈ U \ C, ∀ h : i ≠ j, 2*X (edge h) ω = p i + p j) →
      U.card - 3 ≤ C.card := by
  filter_upwards [no_four m ind atom] with ω no
  intro U C p cov
  by_contra bad
  have bound := le_card_sdiff C U
  obtain ⟨i,hi,j,hj,r,hr,s,hs,ij,ir,is,jr,js,rs⟩ :=
    three_lt_card.mp (show 3 < (U \ C).card by omega)
  apply no i j r s ij ir is jr js rs
  linarith only [cov i hi j hj ij, cov r hr s hs rs, cov i hi r hr ir, cov j hj s hs js]

end Minlp.CardinalityCore.Random
