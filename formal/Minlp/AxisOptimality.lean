module

public import Minlp.AxisStationary
public import Minlp.FiniteFarkas
public import Mathlib.Topology.Order.Compact

@[expose] public section

/-!
# Attainment of the axis dual for rectangle layouts

For the axis bound in `report/topics/rectangle-layouts/method.tex`, minimize on
the compact feasible polytope and lift each distance to its epigraph.
Every direction respecting the active rows remains feasible for a short
positive step. The first-order inequality gives finite multipliers even
when some bounds coincide or the active rows are dependent.
-/

noncomputable section
open Finset Set Filter
open scoped Topology

namespace Minlp.RectangleLayout.Axis

variable {V E R : Type*} (A : Axis ℝ V E R)

private theorem compact_feasible : IsCompact {p | A.feasible p} := by
  have h : {p | A.feasible p} =
      Icc A.lo A.hi ∩ ⋂ r, {p : V → ℝ | A.gap r ≤ p (A.head r) - p (A.tail r)} := by
    ext p
    simp only [mem_ofPred_eq, feasible, Set.mem_Icc, mem_inter_iff, mem_iInter, Pi.le_def,
      forall_and]
  rw [h]
  exact isCompact_Icc.inter_right (isClosed_iInter fun _ =>
    isClosed_le continuous_const ((continuous_apply _).sub (continuous_apply _)))

private abbrev Dir (V E : Type*) := (V → ℝ) × (E → ℝ)
private abbrev Row (V E R : Type*) := V ⊕ V ⊕ E ⊕ E ⊕ R

private def coord (i : V) : Dir V E →ₗ[ℝ] ℝ :=
  (LinearMap.proj i).comp (LinearMap.fst ℝ (V → ℝ) (E → ℝ))

private def height (e : E) : Dir V E →ₗ[ℝ] ℝ :=
  (LinearMap.proj e).comp (LinearMap.snd ℝ (V → ℝ) (E → ℝ))

/-- Lower bounds, upper bounds, two epigraph rows per distance and precedence rows. -/
private def row : Row V E R → Dir V E →ₗ[ℝ] ℝ :=
  Sum.elim coord <| Sum.elim (fun i => -coord i) <|
  Sum.elim (fun e => height e - (coord (A.src e) - coord (A.dst e))) <|
  Sum.elim (fun e => height e + (coord (A.src e) - coord (A.dst e)))
    (fun r => coord (A.head r) - coord (A.tail r))

private def slack (p : V → ℝ) : Row V E R → ℝ :=
  Sum.elim (fun i => p i - A.lo i) <| Sum.elim (fun i => A.hi i - p i) <|
  Sum.elim (fun e => |p (A.src e) - p (A.dst e)| - (p (A.src e) - p (A.dst e))) <|
  Sum.elim (fun e => |p (A.src e) - p (A.dst e)| + (p (A.src e) - p (A.dst e)))
    (fun r => p (A.head r) - p (A.tail r) - A.gap r)

private theorem slack_nonneg {p : V → ℝ} (hp : A.feasible p) :
    ∀ i, 0 ≤ A.slack p i := by
  rintro (i|i|e|e|r)
  · exact sub_nonneg.mpr (hp.1 i).1
  · exact sub_nonneg.mpr (hp.1 i).2
  · exact sub_nonneg.mpr (le_abs_self _)
  · exact neg_le_iff_add_nonneg.mp (neg_le_abs _)
  · exact sub_nonneg.mpr (hp.2 r)

variable [Fintype V] [Fintype E]

private def variation (p : V → ℝ) : Dir V E →ₗ[ℝ] ℝ :=
  (∑ i, (2 * A.quad i * p i + A.linear i) • coord i) +
  (∑ e, A.weight e • height e)

private theorem variation_apply (p : V → ℝ) (d : Dir V E) :
    A.variation p d =
      (∑ i, (2 * A.quad i * p i + A.linear i) * d.1 i) + ∑ e, A.weight e * d.2 e := by
  simp only [variation, LinearMap.add_apply, LinearMap.sum_apply, LinearMap.smul_apply,
    smul_eq_mul]
  rfl

private def second (d : Dir V E) : ℝ := ∑ i, A.quad i * (d.1 i)^2

/-- The perturbed epigraph bounds the value at the perturbed coordinates.
Along this line the epigraph cost is exactly quadratic. -/
private theorem step_bound (p : V → ℝ) (d : Dir V E) (t : ℝ)
    (h : ∀ i, 0 ≤ A.slack p i + t * A.row i d) :
    A.value (fun i => p i + t * d.1 i) ≤
      A.value p + t * (A.variation p d + t * A.second d) := by
  have he (e : E) :
      |p (A.src e) + t * d.1 (A.src e) - (p (A.dst e) + t * d.1 (A.dst e))| ≤
        |p (A.src e) - p (A.dst e)| + t * d.2 e := by
    have h₁ : 0 ≤ |p (A.src e) - p (A.dst e)| - (p (A.src e) - p (A.dst e)) +
        t * (d.2 e - (d.1 (A.src e) - d.1 (A.dst e))) := h (.inr (.inr (.inl e)))
    have h₂ : 0 ≤ |p (A.src e) - p (A.dst e)| + (p (A.src e) - p (A.dst e)) +
        t * (d.2 e + (d.1 (A.src e) - d.1 (A.dst e))) := h (.inr (.inr (.inr (.inl e))))
    exact abs_le.mpr ⟨by linarith only [h₂], by linarith only [h₁]⟩
  unfold value
  refine (add_le_add_right (sum_le_sum fun e _ =>
    mul_le_mul_of_nonneg_left (he e) (A.nonneg e)) _).trans (le_of_eq ?_)
  rw [variation_apply]
  have hq (i : V) :
      A.quad i * (p i + t * d.1 i)^2 + A.linear i * (p i + t * d.1 i) =
        (A.quad i * p i ^ 2 + A.linear i * p i) +
        t * ((2 * A.quad i * p i + A.linear i) * d.1 i) +
        t * (t * (A.quad i * d.1 i ^ 2)) := by ring
  have hw (e : E) : A.weight e * (|p (A.src e) - p (A.dst e)| + t * d.2 e) =
      A.weight e * |p (A.src e) - p (A.dst e)| + t * (A.weight e * d.2 e) := by ring
  simp only [hq, hw, second, sum_add_distrib, ← mul_sum]
  ring

omit [Fintype V] [Fintype E] in
private theorem step_feasible (p : V → ℝ) (d : Dir V E) (t : ℝ)
    (h : ∀ i, 0 ≤ A.slack p i + t * A.row i d) :
    A.feasible (fun i => p i + t * d.1 i) := by
  constructor
  · intro i
    have hlo : 0 ≤ p i - A.lo i + t * d.1 i := h (.inl i)
    have hhi : 0 ≤ A.hi i - p i + t * -d.1 i := h (.inr (.inl i))
    exact ⟨by linarith only [hlo], by linarith only [hhi]⟩
  · intro r
    have hr : 0 ≤ p (A.head r) - p (A.tail r) - A.gap r +
        t * (d.1 (A.head r) - d.1 (A.tail r)) := h (.inr (.inr (.inr (.inr r))))
    linarith only [hr]

variable [Fintype R]

private theorem first_order {p : V → ℝ} (hp : A.feasible p)
    (hmin : ∀ q, A.feasible q → A.value p ≤ A.value q)
    (d : Dir V E) (hd : ∀ i, A.slack p i = 0 → 0 ≤ A.row i d) :
    0 ≤ A.variation p d := by
  have hs : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ i, 0 ≤ A.slack p i + t * A.row i d :=
    eventually_all.mpr fun i => small_step _ _ (A.slack_nonneg hp i) (hd i)
  have hc : Continuous (fun t : ℝ => A.variation p d + t * A.second d) := by fun_prop
  have ht : Tendsto (fun t : ℝ => A.variation p d + t * A.second d)
      (𝓝[>] 0) (𝓝 (A.variation p d)) := by
    simpa using (hc.continuousWithinAt (x := 0) (s := Ioi 0)).tendsto
  apply ge_of_tendsto ht
  filter_upwards [self_mem_nhdsWithin, hs] with t ht' h
  have hval := (hmin _ (A.step_feasible p d t h)).trans (A.step_bound p d t h)
  exact nonneg_of_mul_nonneg_right (by linarith only [hval]) ht'

/-- Every minimizing axis point has a certificate in the original clipped dual. -/
theorem multipliers {p : V → ℝ} (hp : A.feasible p)
    (hmin : ∀ q, A.feasible q → A.value p ≤ A.value q) :
    ∃ τ μ, A.admissible τ μ ∧ A.dual τ μ = A.value p := by
  obtain ⟨m, hm, hc, hs⟩ :=
    finite_farkas A.row (A.slack p) (A.variation p) (A.first_order hp hmin)
  refine A.of_kkt hp (fun i => m (.inl i)) (fun i => m (.inr (.inl i)))
    (fun e => m (.inr (.inr (.inl e)))) (fun e => m (.inr (.inr (.inr (.inl e)))))
    (fun r => m (.inr (.inr (.inr (.inr r)))))
    (fun _ => hm _) (fun _ => hm _) (fun _ => hm _) (fun _ => hm _) (fun _ => hm _)
    (fun _ => hc _) (fun _ => hc _) (fun _ => hc _) (fun _ => hc _) (fun _ => hc _) ?_
  intro x y
  have h := hs (x, y)
  rw [variation_apply] at h
  simp only [Fintype.sum_sum_type] at h
  exact h

/-- On a nonempty axis polytope, both optima are attained and agree. -/
theorem strong_duality (hne : ∃ p, A.feasible p) :
    ∃ p τ μ, A.feasible p ∧ A.admissible τ μ ∧ A.dual τ μ = A.value p ∧
      (∀ q, A.feasible q → A.value p ≤ A.value q) ∧
      ∀ σ ν, A.admissible σ ν → A.dual σ ν ≤ A.dual τ μ := by
  have hcont : Continuous A.value := by unfold value; fun_prop
  obtain ⟨p, hp, hmin⟩ := A.compact_feasible.exists_isMinOn hne hcont.continuousOn
  have hq : ∀ q, A.feasible q → A.value p ≤ A.value q := fun _ h => hmin h
  obtain ⟨τ, μ, ha, heq⟩ := A.multipliers hp hq
  exact ⟨p, τ, μ, hp, ha, heq, hq, fun _ _ h => (A.dual_le hp h).trans_eq heq.symm⟩

end Minlp.RectangleLayout.Axis
