module

public import Minlp.RecourseConeReduction
public import Mathlib.Topology.Maps.Proper.Basic
public import Mathlib.Analysis.Calculus.FDeriv.CompCLM
public import Mathlib.Analysis.Calculus.FDeriv.Add
public import Mathlib.Analysis.Calculus.FDeriv.Linear

@[expose] public section

/-!
# Marginal derivatives and closed perspectives

Optimality of the clipped recourse at two nearby points bounds the error of
the linear approximation even at a threshold. For the perspective, compactness
of a closed cell allows projection of its shared-coordinate witness.
-/

open Set Filter Topology
noncomputable section
namespace Minlp.ReachableCurvature

variable {ι κ n : Type*}

namespace Source

variable [Fintype n] (S : Source ι n)

/-- The contribution of one clipped variable has the same derivative from
both sides of each threshold. -/
theorem cost_derivative (x : n → ℝ) (i : ι) :
    HasFDerivAt (fun y => S.cost y i (S.opt y i)) ((-S.opt x i) • S.b i) x := by
  rw [hasFDerivAt_iff_isLittleO]
  apply Asymptotics.IsLittleO.trans_isBigO _ ((S.b i).isBigO_sub (𝓝 x) x)
  rw [Asymptotics.isLittleO_iff]
  intro c hc
  have h : Continuous (fun y => |S.opt y i - S.opt x i|) := by
    unfold opt
    fun_prop
  filter_upwards [h.continuousAt.eventually (gt_mem_nhds
    (show |S.opt x i - S.opt x i| < c by simpa))] with y hy
  have hl := (S.optimal x i _ (S.opt_mem y i)).1
  have hu := (S.optimal y i _ (S.opt_mem x i)).1
  have he := mul_le_mul_of_nonneg_right hy.le (abs_nonneg (S.b i y - S.b i x))
  rw [← abs_mul] at he
  have hd := (le_abs_self _).trans he
  simp only [Real.norm_eq_abs, smul_apply, smul_eq_mul, map_sub]
  unfold cost at hl hu ⊢
  rw [abs_of_nonpos (by linarith only [hu])]
  linarith only [hd, hl]

variable [Fintype ι]

def gradient (x : n → ℝ) : (n → ℝ) →L[ℝ] ℝ :=
  (2 : ℝ)⁻¹ • (S.R x + S.R.flip x) + S.c +
    ∑ i, (-S.opt x i) • S.b i

theorem marginal_derivative (x : n → ℝ) : HasFDerivAt S.marginal (S.gradient x) x := by
  have h : HasFDerivAt S.base ((2 : ℝ)⁻¹ • (S.R x + S.R.flip x) + S.c) x := by
    have hd := (((HasFDerivAt.clm_apply S.R.hasFDerivAt (hasFDerivAt_id x)).const_smul
      (2 : ℝ)⁻¹).add S.c.hasFDerivAt).add_const S.k
    unfold base
    simpa only [id, div_eq_inv_mul, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
      ContinuousLinearMap.comp_id] using hd
  exact h.add (HasFDerivAt.fun_sum fun i _ => S.cost_derivative x i)

theorem continuous_gradient : Continuous S.gradient := by
  unfold gradient opt
  fun_prop

end Source

namespace Model.Piece

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [FiniteDimensional ℝ E] [Fintype ι] {M : Model ι E} {m : ι → Mode}
  {A : Rows κ E} (P : M.Piece A.domain m)

/-- The perspective epigraph before adding its zero-weight limit points. -/
def positivePerspective (M : Model ι E) (A : Rows κ E) (m : ι → Mode) : Set (ℝ × E × ℝ) :=
  {t | 0 < t.1 ∧ ∃ x ∈ A.domain, x ∈ M.cell m ∧ t.2.1 = t.1 • x ∧ t.1 * M.marginal x ≤ t.2.2}

private lemma lift_closed (hb : Bornology.IsBounded A.domain) :
    IsClosed {t : ℝ × E × ℝ | P.lift t.1 t.2.1 t.2.2} := by
  have hc : IsClosed A.domain := by
    unfold Rows.domain
    rw [ofPred_forall]
    exact isClosed_iInter fun i => isClosed_le
      (A.lhs i).continuous_of_finiteDimensional continuous_const
  have hK := (Metric.isCompact_iff_isClosed_bounded.mpr ⟨hc,hb⟩).inter_right (M.cell_closed m)
  let K := A.domain ∩ M.cell m
  let _ : CompactSpace K := isCompact_iff_compactSpace.mp hK
  let W : Set ((ℝ × E × ℝ) × K) :=
    {q | 0 ≤ q.1.1 ∧ q.1.2.1 = q.1.1 • q.2.val ∧ q.1.1 * M.marginal q.2.val ≤ q.1.2.2}
  have hw : IsClosed W := by
    have hM : Continuous M.marginal := by
      unfold marginal base Term.value Term.cost Term.opt Term.raw
      fun_prop
    simp only [W, ofPred_and]
    refine IsClosed.inter (isClosed_le ?_ ?_)
      (IsClosed.inter (isClosed_eq ?_ ?_) (isClosed_le ?_ ?_))
    all_goals fun_prop
  have e : {t : ℝ × E × ℝ | P.lift t.1 t.2.1 t.2.2} = Prod.fst '' W := by
    ext t
    constructor
    · intro ht
      obtain ⟨x,hx,hm,hz,hh⟩ := P.lower hb ht
      exact ⟨(t,⟨x,hx,hm⟩),⟨ht.1,hz,hh⟩,rfl⟩
    · rintro ⟨⟨t,x⟩,⟨hw,hz,hh⟩,rfl⟩
      change P.lift t.1 t.2.1 t.2.2
      change t.2.1 = t.1 • x.val at hz
      rw [hz]
      exact P.upper hw x.property.1 x.property.2 hh
  rw [e]
  exact isClosedMap_fst_of_compactSpace W hw

/-- The rotated-cone description of a single cell projects onto the closure
of its positive-weight perspective, including every nonnegative slack at zero. -/
theorem closed_perspective (hb : Bornology.IsBounded A.domain) :
    closure (positivePerspective M A m) = {t : ℝ × E × ℝ | P.lift t.1 t.2.1 t.2.2} := by
  apply Set.Subset.antisymm
  · apply closure_minimal _ (P.lift_closed hb)
    rintro ⟨w,z,θ⟩ ⟨hw,x,hx,hm,hz,hh⟩
    change z = w • x at hz
    subst z
    exact P.upper hw.le hx hm hh
  · rintro ⟨w,z,θ⟩ h
    obtain ⟨x,hx,hm,hz,hh⟩ := P.lower hb h
    change z = w • x at hz
    change w * M.marginal x ≤ θ at hh
    have hw : 0 ≤ w := h.1
    subst z
    let path (s : ℝ) := (w+s, (w+s) • x, θ + s * M.marginal x)
    have ht : Tendsto path (𝓝[>] 0) (𝓝 (w,w • x,θ)) := by
      have hc : Continuous path := by unfold path; fun_prop
      simpa [path] using (hc.continuousWithinAt (s := Ioi 0) (x := 0)).tendsto
    apply mem_closure_of_tendsto ht
    filter_upwards [self_mem_nhdsWithin] with s hs
    exact ⟨add_pos_of_nonneg_of_pos hw hs,x,hx,hm,rfl,by
      change (w+s) * M.marginal x ≤ θ + s * M.marginal x
      rw [add_mul]
      exact add_le_add_left hh _⟩

end Model.Piece
end Minlp.ReachableCurvature
