module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.LinearAlgebra.Projection
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Topology.Instances.Real.Lemmas

@[expose] public section

/-!
# Active row multipliers

The rows are linear forms on a direction space. A scalar extension argument
handles one row at a time. When no direction makes the new inequality strict,
we project to its kernel and use the existing rows to correct the sign of its
multiplier. This includes degenerate faces.
-/

noncomputable section
open Finset
namespace Minlp

variable {X I : Type*} [AddCommGroup X] [Module ℝ X]

private theorem strict_row (s : Finset I) (a : I → X →ₗ[ℝ] ℝ) (g f : X →ₗ[ℝ] ℝ)
    (h : ∀ x, (∀ i ∈ s, 0 ≤ a i x) → 0 ≤ g x → 0 ≤ f x)
    (pos : ∃ x, (∀ i ∈ s, 0 ≤ a i x) ∧ 0 < g x) :
    ∃ c : ℝ, 0 ≤ c ∧ ∀ x, (∀ i ∈ s, 0 ≤ a i x) → c * g x ≤ f x := by
  let S := {r : ℝ | ∃ x, (∀ i ∈ s, 0 ≤ a i x) ∧ 0 < g x ∧ r = f x / g x}
  obtain ⟨y, hy, gy⟩ := pos
  have ne : S.Nonempty := ⟨_, y, hy, gy, rfl⟩
  have lb : 0 ∈ lowerBounds S := by
    rintro _ ⟨z, hz, gz, rfl⟩
    exact div_nonneg (h z hz gz.le) gz.le
  refine ⟨sInf S, le_csInf ne lb, fun x hx => ?_⟩
  rcases lt_trichotomy (g x) 0 with gx | gx | gx
  · apply (div_le_iff_of_neg gx).mp
    apply le_csInf ne
    rintro _ ⟨z, hz, gz, rfl⟩
    have comb := h (g z • x + (-g x) • z) (by
      intro i hi
      rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
      exact add_nonneg (mul_nonneg gz.le (hx i hi)) (mul_nonneg (neg_nonneg.mpr gx.le) (hz i hi)))
      (by simp only [map_add, map_smul, smul_eq_mul]; linarith)
    rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul] at comb
    rw [le_div_iff₀ gz, div_mul_eq_mul_div, div_le_iff_of_neg gx]
    linarith
  · simpa only [gx, mul_zero] using h x hx gx.ge
  · exact (le_div_iff₀ gx).mp (csInf_le ⟨0, lb⟩ ⟨x, hx, gx, rfl⟩)

private theorem row_extension (s : Finset I) (a : I → X →ₗ[ℝ] ℝ) (g f : X →ₗ[ℝ] ℝ)
    (h : ∀ x, (∀ i ∈ s, 0 ≤ a i x) → 0 ≤ g x → 0 ≤ f x)
    (ih : ∀ (r : I → X →ₗ[ℝ] ℝ) (l : X →ₗ[ℝ] ℝ),
      (∀ x, (∀ i ∈ s, 0 ≤ r i x) → 0 ≤ l x) →
      ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧ ∀ x, l x = ∑ i ∈ s, m i * r i x) :
    ∃ (c : ℝ) (m : I → ℝ), 0 ≤ c ∧ (∀ i, 0 ≤ m i) ∧
      ∀ x, f x = c * g x + ∑ i ∈ s, m i * a i x := by
  by_cases pos : ∃ x, (∀ i ∈ s, 0 ≤ a i x) ∧ 0 < g x
  · obtain ⟨c, hc, he⟩ := strict_row s a g f h pos
    obtain ⟨m, hm, eq⟩ := ih a (f - c • g) fun x hx => sub_nonneg.mpr (he x hx)
    exact ⟨c, m, hc, hm, fun x => by rw [← eq x]; simp⟩
  by_cases hg : ∀ x, g x = 0
  · obtain ⟨m, hm, eq⟩ := ih a f fun x hx => h x hx (hg x).ge
    exact ⟨0, m, le_rfl, hm, fun x => by simpa using eq x⟩
  obtain ⟨u, hu⟩ := not_forall.mp hg
  let v := (g u)⁻¹ • u
  have gv : g v = 1 := by simp [v, hu]
  let P : X →ₗ[ℝ] X := LinearMap.id - g.smulRight v
  have proj (x : X) : P x = x - g x • v := rfl
  obtain ⟨m, hm, eq⟩ := ih (fun i => (a i).comp P) (f.comp P) fun x hx =>
    h (P x) hx (by simp [proj, gv])
  let d := f v - ∑ i ∈ s, m i * a i v
  have repr (x : X) : f x = d * g x + ∑ i ∈ s, m i * a i x := by
    have e := eq x
    simp only [LinearMap.comp_apply, proj, map_sub, map_smul, smul_eq_mul, mul_sub,
      sum_sub_distrib] at e
    have eqsum : (∑ i ∈ s, m i * a i v) * g x = ∑ i ∈ s, m i * (g x * a i v) := by
      rw [sum_mul]
      exact sum_congr rfl fun i _ => by ring
    unfold d
    rw [sub_mul, eqsum]
    linarith
  obtain ⟨w, hw, neg⟩ := ih a (-g) fun x hx =>
    neg_nonneg.mpr (le_of_not_gt fun hgt => pos ⟨x, hx, hgt⟩)
  refine ⟨d + |d|, fun i => m i + |d| * w i, by linarith [neg_le_abs d],
    fun i => add_nonneg (hm i) (mul_nonneg (abs_nonneg _) (hw i)), fun x => ?_⟩
  simp only [add_mul, mul_assoc, sum_add_distrib, ← mul_sum, ← neg x, LinearMap.neg_apply]
  linarith [repr x]

private theorem row_multipliers (s : Finset I) (a : I → X →ₗ[ℝ] ℝ) (f : X →ₗ[ℝ] ℝ)
    (h : ∀ x, (∀ i ∈ s, 0 ≤ a i x) → 0 ≤ f x) :
    ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧ ∀ x, f x = ∑ i ∈ s, m i * a i x := by
  classical
  induction s using Finset.induction_on generalizing a f with
  | empty =>
    refine ⟨fun _ => 0, fun _ => le_rfl, fun x => ?_⟩
    rw [sum_empty]
    exact le_antisymm (by simpa using h (-x) (by simp)) (h x (by simp))
  | @insert j s hj ih =>
    obtain ⟨c, m, hc, hm, rep⟩ := row_extension s a (a j) f (by
      intro x hx hxx
      exact h x (by simpa using And.intro hxx hx)) ih
    refine ⟨fun i => if i = j then c else m i, fun i => by by_cases hi : i = j <;> simp [hi, hc, hm], fun x => ?_⟩
    simp only [sum_insert hj, ↓reduceIte, rep x]
    congr 1
    refine sum_congr rfl fun i hi => ?_
    simp [show i ≠ j from fun h => hj (h ▸ hi)]

/-- If a form is nonnegative on all directions satisfying the active rows,
it is a nonnegative combination of those rows. Here b records row slack. -/
theorem finite_farkas [Fintype I] (a : I → X →ₗ[ℝ] ℝ) (b : I → ℝ) (f : X →ₗ[ℝ] ℝ)
    (h : ∀ x, (∀ i, b i = 0 → 0 ≤ a i x) → 0 ≤ f x) :
    ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧ (∀ i, m i * b i = 0) ∧
      ∀ x, f x = ∑ i, m i * a i x := by
  classical
  obtain ⟨m, hm, eq⟩ := row_multipliers (univ.filter (fun i => b i = 0)) a f
    (fun x hx => h x fun i hi => hx i (by simp [hi]))
  refine ⟨fun i => if b i = 0 then m i else 0, fun i => by by_cases hi : b i = 0 <;> simp [hi, hm],
    fun i => by by_cases hi : b i = 0 <;> simp [hi], fun x => ?_⟩
  rw [eq, sum_filter]
  simp [ite_mul]

open Filter Set
open scoped Topology

/-- Active row feasibility is exactly what is needed to keep a nonnegative
slack feasible along all sufficiently small positive steps. -/
theorem small_step (b a : ℝ) (hb : 0 ≤ b) (ha : b = 0 → 0 ≤ a) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 ≤ b + t * a := by
  rcases hb.eq_or_lt with h|h
  · filter_upwards [self_mem_nhdsWithin] with t ht
    exact add_nonneg hb (mul_nonneg (le_of_lt ht) (ha h.symm))
  have hc : Continuous (fun t : ℝ => b + t * a) := by fun_prop
  have ht : Tendsto (fun t : ℝ => b + t * a) (𝓝[>] 0) (𝓝 b) := by
    simpa using (hc.continuousWithinAt (x := 0) (s := Ioi 0)).tendsto
  exact (ht.eventually (eventually_gt_nhds h)).mono fun _ h' => h'.le

end Minlp
