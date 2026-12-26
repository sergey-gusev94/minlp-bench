module

public import Mathlib.Analysis.Convex.Function
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Data.EReal.Basic
public import Mathlib.LinearAlgebra.Basis.VectorSpace
public import Mathlib.Topology.Order.MonotoneConvergence

@[expose] public section

/-!
# Exact one-sided relaxation of cyclic graph equalities

Supplement B, "Exact one-sided relaxation of cyclic convex graph equalities".
The retained variables range over an arbitrary type `X`, so they can include discrete
choices. The fiber at `x` has right side `C (lo x)`. The two row maps represent the
matrices of the chapter. Neither a lattice structure on the cone interval nor a
contraction assumption is needed.
-/

noncomputable section
open Filter Function
open scoped Topology

namespace Minlp.CyclicEpigraph

/-- A graph block, its interval, the remaining restrictions and the full objective. -/
structure Model (X M I J : Type*) where
  C : (M → ℝ) →ₗ[ℝ] (I → ℝ)
  A : (M → ℝ) →ₗ[ℝ] (J → ℝ)
  lo : X → M → ℝ
  hi : X → M → ℝ
  F : X → (M → ℝ) → M → ℝ
  rows : X → (M → ℝ) → Prop
  cost : X → (M → ℝ) → ℝ

variable {X M I J : Type*} (P : Model X M I J)

namespace Model

def cone (r : M → ℝ) : Prop := P.C r = 0 ∧ 0 ≤ P.A r

def below (w z : M → ℝ) : Prop := P.C w = P.C z ∧ P.A w ≤ P.A z

theorem below_iff (w z : M → ℝ) : P.below w z ↔ P.cone (z - w) := by
  simp only [below, cone, map_sub, sub_eq_zero, sub_nonneg, eq_comm (a := P.C z)]

def interval (x : X) : Set (M → ℝ) := {w | P.below (P.lo x) w ∧ P.below w (P.hi x)}

def retained (x : X) (z : M → ℝ) : Prop := z ∈ P.interval x ∧ P.rows x z

def graph (x : X) (z : M → ℝ) : Prop := P.retained x z ∧ P.F x z = z

def epi (x : X) (z : M → ℝ) : Prop := P.retained x z ∧ P.A (P.F x z) ≤ P.A z

/-- The hypotheses are local to the interval. In particular `F` need not map
the whole interval into itself. The objective comparison is required only
when starting at a point satisfying the remaining rows. -/
structure Valid : Prop where
  pointed : ∀ r, P.cone r → P.cone (-r) → r = 0
  fiber : ∀ x z, z ∈ P.interval x → P.C (P.F x z) = P.C z
  continuous : ∀ x, ContinuousOn (P.F x) (P.interval x)
  mono : ∀ x w z, w ∈ P.interval x → z ∈ P.interval x →
    P.below w z → P.A (P.F x w) ≤ P.A (P.F x z)
  lower : ∀ x, P.lo x ∈ P.interval x → P.A (P.lo x) ≤ P.A (P.F x (P.lo x))
  downward : ∀ x w z, w ∈ P.interval x → P.retained x z → P.below w z →
    P.rows x w ∧ P.cost x w ≤ P.cost x z

variable {P} {x : X} {w z : M → ℝ}

theorem graph_epi (hz : P.graph x z) : P.epi x z :=
  ⟨hz.1, le_of_eq (congrArg P.A hz.2)⟩

theorem Valid.epi_iff (h : P.Valid) :
    P.epi x z ↔ P.retained x z ∧ P.cone (z - P.F x z) := by
  rw [← P.below_iff]
  exact ⟨fun hz => ⟨hz.1, h.fiber x z hz.1.1, hz.2⟩, fun hz => ⟨hz.1, hz.2.2⟩⟩

private theorem lo_mem (hz : z ∈ P.interval x) : P.lo x ∈ P.interval x :=
  ⟨⟨rfl, le_rfl⟩, hz.1.1.trans hz.2.1, hz.1.2.trans hz.2.2⟩

private theorem Valid.map_below (h : P.Valid) (hw : w ∈ P.interval x)
    (hz : z ∈ P.interval x) (hwz : P.below w z) : P.below (P.F x w) (P.F x z) :=
  ⟨(h.fiber x w hw).trans (hwz.1.trans (h.fiber x z hz).symm), h.mono x w z hw hz hwz⟩

private theorem Valid.step (h : P.Valid) (hz : z ∈ P.interval x)
    (hz' : P.A (P.F x z) ≤ P.A z) (hw : w ∈ P.interval x) (hwz : P.below w z) :
    P.F x w ∈ P.interval x ∧ P.below (P.F x w) z := by
  have low : P.below (P.lo x) (P.F x w) :=
    ⟨hw.1.1.trans (h.fiber x w hw).symm,
      (h.lower x (lo_mem hw)).trans (h.mono x _ _ (lo_mem hw) hw hw.1)⟩
  have high : P.below (P.F x w) z :=
    ⟨(h.fiber x w hw).trans hwz.1, (h.mono x w z hw hz hwz).trans hz'⟩
  exact ⟨⟨low, high.1.trans hz.2.1, high.2.trans hz.2.2⟩, high⟩

/-- Iteration begins at the lower endpoint, independently of the feasible upper bound. -/
def iter (P : Model X M I J) (x : X) (n : ℕ) := (P.F x)^[n] (P.lo x)

theorem iter_step (P : Model X M I J) (x : X) (n : ℕ) :
    P.iter x (n + 1) = P.F x (P.iter x n) := Function.iterate_succ_apply' _ _ _

private theorem Valid.iter_bounds (h : P.Valid) (hz : z ∈ P.interval x)
    (hz' : P.A (P.F x z) ≤ P.A z) (n : ℕ) :
    P.iter x n ∈ P.interval x ∧ P.below (P.iter x n) z := by
  induction n with
  | zero => exact ⟨lo_mem hz, hz.1⟩
  | succ n ih => rw [iter_step]; exact h.step hz hz' ih.1 ih.2

private theorem Valid.iter_mono (h : P.Valid) (hz : P.epi x z) :
    Monotone (fun n => P.A (P.iter x n)) := by
  have dom := fun n => (h.iter_bounds hz.1.1 hz.2 n).1
  apply monotone_nat_of_le_succ
  have inc (n : ℕ) : P.below (P.iter x n) (P.iter x (n+1)) := by
    induction n with
    | zero => exact (dom 1).1
    | succ n ih =>
      have cmp := h.map_below (dom n) (dom (n + 1)) ih
      rwa [← iter_step, ← iter_step] at cmp
  exact fun n => (inc n).2

private theorem Valid.injective (h : P.Valid) : Injective (P.C.prod P.A) := by
  intro a b hab
  have hc : P.C a = P.C b := congrArg Prod.fst hab
  have ha : P.A a = P.A b := congrArg Prod.snd hab
  apply sub_eq_zero.mp
  apply h.pointed
  · simp [cone, map_sub, hc, ha]
  · simp [cone, map_sub, hc, ha]

/-- The repaired carrier is defined using only `x`. Its specification is for
those `x` for which a feasible epigraph point exists. -/
def repair (P : Model X M I J) (x : X) : M → ℝ :=
  (P.C.prod P.A).leftInverse (P.C (P.lo x), ⨆ n, P.A (P.iter x n))

variable [Fintype I] [Fintype J] [Fintype M]

omit [Fintype M] in
theorem Valid.converges (h : P.Valid) (hz : P.epi x z) :
    Tendsto (P.iter x) atTop (𝓝 (P.repair x)) := by
  have bd := h.iter_bounds hz.1.1 hz.2
  have bounded : BddAbove (Set.range fun n => P.A (P.iter x n)) := by
    refine ⟨P.A z, ?_⟩
    rintro _ ⟨n, rfl⟩
    exact (bd n).2.2
  have tA := tendsto_atTop_ciSup (h.iter_mono hz) bounded
  have tC : Tendsto (fun n => P.C (P.iter x n)) atTop (𝓝 (P.C (P.lo x))) :=
    tendsto_const_nhds.congr' (Eventually.of_forall fun n => (bd n).1.1.1)
  let L := P.C.prod P.A
  have hL := L.leftInverse.continuous_of_finiteDimensional
  have lim := (hL.tendsto _).comp (tC.prodMk_nhds tA)
  exact lim.congr' (Eventually.of_forall fun n =>
    LinearMap.leftInverse_apply_of_inj (LinearMap.ker_eq_bot.mpr h.injective) (P.iter x n))

/-- The limit is below every prefixed point within the carrier interval, even
when that point does not satisfy the side restrictions. -/
theorem Valid.least (h : P.Valid) (hz : P.epi x z) (hw : w ∈ P.interval x)
    (hw' : P.A (P.F x w) ≤ P.A w) : P.below (P.repair x) w := by
  have lim := h.converges hz
  have bd := h.iter_bounds hw hw'
  have tC := (P.C.continuous_of_finiteDimensional.tendsto _).comp lim
  have tA := (P.A.continuous_of_finiteDimensional.tendsto _).comp lim
  exact ⟨tendsto_nhds_unique tC (tendsto_const_nhds.congr'
    (Eventually.of_forall fun n => (bd n).2.1.symm)), le_of_tendsto' tA fun n => (bd n).2.2⟩

/-- Every feasible epigraph point admits the same least fixed point for its
retained variables. Its objective can only improve. -/
theorem Valid.exact (h : P.Valid) (hz : P.epi x z) :
    P.graph x (P.repair x) ∧ P.below (P.repair x) z ∧ P.cost x (P.repair x) ≤ P.cost x z := by
  have lim := h.converges hz
  have bd := h.iter_bounds hz.1.1 hz.2
  have high := h.least hz hz.1.1 hz.2
  have tA := (P.A.continuous_of_finiteDimensional.tendsto _).comp lim
  have mem : P.repair x ∈ P.interval x :=
    ⟨⟨hz.1.1.1.1.trans high.1.symm, ge_of_tendsto' tA fun n => (bd n).1.1.2⟩,
      high.1.trans hz.1.1.2.1, high.2.trans hz.1.1.2.2⟩
  have fixed : P.F x (P.repair x) = P.repair x := by
    have within : Tendsto (P.iter x) atTop (𝓝[P.interval x] (P.repair x)) :=
      tendsto_nhdsWithin_iff.mpr ⟨lim, Eventually.of_forall fun n => (bd n).1⟩
    apply tendsto_nhds_unique ((h.continuous x _ mem).tendsto.comp within)
    simpa only [Function.comp_def, iter_step] using lim.comp (tendsto_add_atTop_nat 1)
  have side := h.downward x _ _ mem hz.1 high
  exact ⟨⟨⟨mem, side.1⟩, fixed⟩, high, side.2⟩

theorem Valid.projection (h : P.Valid) (x : X) :
    (∃ z, P.graph x z) ↔ ∃ z, P.epi x z :=
  ⟨fun ⟨z, hz⟩ => ⟨z, graph_epi hz⟩, fun ⟨_, hz⟩ => ⟨_, (h.exact hz).1⟩⟩

/-- Using the extended reals also covers empty and unbounded feasible sets. -/
def value (P : Model X M I J) (feas : X → (M → ℝ) → Prop) : EReal :=
  ⨅ x, ⨅ z, ⨅ (_ : feas x z), (P.cost x z : EReal)

theorem Valid.infimum_eq (h : P.Valid) : P.value P.graph = P.value P.epi := by
  unfold value
  apply le_antisymm
  · refine le_iInf fun x => le_iInf fun z => le_iInf fun hz => ?_
    have fix := h.exact hz
    exact iInf_le_of_le x (iInf_le_of_le (P.repair x)
      (iInf_le_of_le fix.1 (EReal.coe_le_coe_iff.mpr fix.2.2)))
  · refine le_iInf fun x => le_iInf fun z => le_iInf fun hz => ?_
    exact iInf_le_of_le x (iInf_le_of_le z (iInf_le _ (graph_epi hz)))

theorem Valid.recover_optimizer (h : P.Valid) (hz : P.epi x z)
    (opt : ∀ y w, P.epi y w → P.cost x z ≤ P.cost y w) :
    P.graph x (P.repair x) ∧ P.cost x (P.repair x) = P.cost x z ∧
      ∀ y w, P.graph y w → P.cost x (P.repair x) ≤ P.cost y w := by
  obtain ⟨fixed, _, improves⟩ := h.exact hz
  exact ⟨fixed, le_antisymm improves (opt _ _ (graph_epi fixed)),
    fun y w hw => improves.trans (opt y w (graph_epi hw))⟩

section Growth

/-- The cost growth can be certified by a linear functional on cone directions. -/
def Growth (P : Model X M I J) (γ : ℝ) : Prop :=
  ∀ (x : X) (w z : M → ℝ), w ∈ P.interval x → z ∈ P.interval x → P.below w z →
    γ * ‖z - w‖ ≤ P.cost x z - P.cost x w

variable {γ : ℝ}

omit [Fintype I] [Fintype J] in
theorem growth_of_linear (c : (M → ℝ) →ₗ[ℝ] ℝ)
    (gain : ∀ x w z, w ∈ P.interval x → z ∈ P.interval x → P.below w z →
      c (z - w) ≤ P.cost x z - P.cost x w)
    (dominates : ∀ r, P.cone r → γ * ‖r‖ ≤ c r) : P.Growth γ :=
  fun x w z hw hz hwz => (dominates _ ((P.below_iff w z).mp hwz)).trans (gain x w z hw hz hwz)

/-- A signed coordinate certificate. The linear identity is the transpose
multiplier equation evaluated on an arbitrary direction. -/
theorem dominates_of_multipliers (c : (M → ℝ) →ₗ[ℝ] ℝ) (pos : 0 < γ)
    (certificate : ∀ i : M, ∀ σ : ℝ, σ = -1 ∨ σ = 1 →
      ∃ (l : J → ℝ) (u : I → ℝ), (∀ j, 0 ≤ l j) ∧ ∀ r,
        c r + σ * γ * r i = (∑ j, l j * P.A r j) + ∑ j, u j * P.C r j)
    (r : M → ℝ) (hr : P.cone r) : γ * ‖r‖ ≤ c r := by
  cases isEmpty_or_nonempty M with
  | inl empty =>
    have : r = 0 := funext fun i => isEmptyElim i
    simp [this]
  | inr ne =>
    have sign (i : M) (σ : ℝ) (hs : σ = -1 ∨ σ = 1) : 0 ≤ c r + σ * γ * r i := by
      obtain ⟨l, u, hl, eq⟩ := certificate i σ hs
      rw [eq, hr.1]
      simpa using Finset.sum_nonneg (s := Finset.univ) fun j _ => mul_nonneg (hl j) (hr.2 j)
    rw [mul_comm, ← le_div_iff₀ pos, pi_norm_le_iff_of_nonempty]
    intro i
    rw [Real.norm_eq_abs, abs_le, neg_le, le_div_iff₀ pos, le_div_iff₀ pos]
    constructor
    · rw [neg_mul, neg_le_iff_add_nonneg, mul_comm]
      simpa only [one_mul] using sign i 1 (.inr rfl)
    · rw [← sub_nonneg, mul_comm]
      simpa only [neg_mul, one_mul, sub_eq_add_neg] using sign i (-1) (.inl rfl)

omit [Fintype I] [Fintype J] [Fintype M] in
theorem Valid.epi_step (h : P.Valid) (hz : P.epi x z) :
    P.epi x (P.F x z) ∧ P.below (P.F x z) z := by
  obtain ⟨mem, le⟩ := h.step hz.1.1 hz.2 hz.1.1 (show P.below z z from ⟨rfl, le_rfl⟩)
  exact ⟨⟨⟨mem, (h.downward _ _ _ mem hz.1 le).1⟩, h.mono _ _ _ mem hz.1.1 le⟩, le⟩

/-- Both the residual of the original equations and the distance to the
least fixed point are controlled by any certified lower bound. -/
theorem Valid.gap (h : P.Valid) (hz : P.epi x z) (pos : 0 < γ) (growth : P.Growth γ)
    (L : ℝ) (lower : ∀ y w, P.epi y w → L ≤ P.cost y w) :
    ‖z - P.F x z‖ ≤ (P.cost x z - L) / γ ∧
    ‖z - P.repair x‖ ≤ (P.cost x z - L) / γ := by
  have bound (w) (hw : P.epi x w) (hwz : P.below w z) :
      ‖z - w‖ ≤ (P.cost x z - L) / γ := by
    rw [le_div_iff₀ pos, mul_comm]
    exact (growth x w z hw.1.1 hz.1.1 hwz).trans (sub_le_sub_left (lower x w hw) _)
  have step := h.epi_step hz
  have fix := h.exact hz
  exact ⟨bound _ step.1 step.2, bound _ (graph_epi fix.1) fix.2.1⟩

theorem Valid.optimizer_fixed (h : P.Valid) (hz : P.epi x z)
    (pos : 0 < γ) (growth : P.Growth γ)
    (opt : ∀ y w, P.epi y w → P.cost x z ≤ P.cost y w) : P.graph x z := by
  have bound : ‖z - P.F x z‖ ≤ 0 := by simpa using (h.gap hz pos growth _ opt).1
  exact ⟨hz.1, (sub_eq_zero.mp (norm_le_zero_iff.mp bound)).symm⟩

omit [Fintype I] [Fintype J] in
/-- On an ordinary box, the weight of the individual coordinate suffices. -/
theorem Valid.box_gap {B : Model X M I M} (h : B.Valid) (hz : B.epi x z)
    (box : ∀ r, B.A r = r) (c : M → ℝ) (hc : ∀ i, 0 < c i)
    (gain : ∀ v, v ∈ B.interval x → B.below v z →
      ∑ i, c i * (z i - v i) ≤ B.cost x z - B.cost x v)
    (L : ℝ) (lower : ∀ y w, B.epi y w → L ≤ B.cost y w) (i : M) :
    |z i - B.F x z i| ≤ (B.cost x z - L) / c i := by
  obtain ⟨hv, hvz⟩ := h.epi_step hz
  have below : B.F x z ≤ z := by simpa only [box] using hvz.2
  rw [abs_of_nonneg (sub_nonneg.mpr (below i)), le_div_iff₀ (hc i), mul_comm]
  refine le_trans ?_ ((gain _ hv.1.1 hvz).trans (sub_le_sub_left (lower _ _ hv) _))
  exact Finset.single_le_sum
    (f := fun j => c j * (z j - B.F x z j))
    (fun j _ => mul_nonneg (hc j).le (sub_nonneg.mpr (below j))) (Finset.mem_univ i)

end Growth

omit [Fintype I] [Fintype J] [Fintype M] in
/-- Fix all integral decisions. Joint convexity is needed only for the
scalar rows of the transformed map, not for the individual carriers. -/
theorem convex_epi [AddCommGroup X] [Module ℝ X]
    (base : Convex ℝ {v : X × (M → ℝ) | P.retained v.1 v.2})
    (row : ∀ j, ConvexOn ℝ {v : X × (M → ℝ) | P.retained v.1 v.2}
      (fun v => P.A (P.F v.1 v.2) j)) :
    Convex ℝ {v : X × (M → ℝ) | P.epi v.1 v.2} := by
  intro v hv w hw a b ha hb hab
  refine ⟨base hv.1 hw.1 ha hb hab, fun j => ?_⟩
  refine ((row j).2 hv.1 hw.1 ha hb hab).trans ?_
  change a * P.A (P.F v.1 v.2) j + b * P.A (P.F w.1 w.2) j ≤ P.A (a • v.2 + b • w.2) j
  rw [map_add, map_smul, map_smul, Pi.add_apply, Pi.smul_apply, Pi.smul_apply]
  exact add_le_add (mul_le_mul_of_nonneg_left (hv.2 j) ha) (mul_le_mul_of_nonneg_left (hw.2 j) hb)

end Model
end Minlp.CyclicEpigraph
