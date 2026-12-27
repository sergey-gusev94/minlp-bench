module

public import Minlp.FanBranchDefs
public import Mathlib.Algebra.Polynomial.Div
public import Mathlib.Algebra.Polynomial.BigOperators
public import Mathlib.Algebra.Ring.GeomSum
public import Mathlib.Topology.Algebra.Polynomial
public import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Vanishing on the positive branch of a diagonal form

In the fan obstruction in `resource-rank-product-hulls/details.tex`,
dehomogenization gives u^d = 1 + t^d. At t = 0 the difference u - 1 has
order d. Hence the nonzero terms t^i pᵢ(u) with i < d have distinct orders
modulo d. This proves independence on the positive branch without invoking
irreducibility over the complex numbers.
-/

noncomputable section
namespace Minlp.Fan

open Polynomial Finset Filter Set Topology

private theorem parameter {d : ℕ} (hd : 0 < d) :
    ∃ u w : ℝ → ℝ, ContinuousAt u 0 ∧ u 0 = 1 ∧ ContinuousAt w 0 ∧ w 0 ≠ 0 ∧
      ∀ t, 0 < t → 0 < u t ∧ u t ^ d = 1 + t ^ d ∧ u t - 1 = t ^ d * w t := by
  let u := fun t : ℝ => (1 + t ^ d) ^ (d : ℝ)⁻¹
  let g := fun t : ℝ => ∑ i ∈ Finset.range d, u t ^ i
  have cu : ContinuousAt u 0 := by
    apply ContinuousAt.rpow_const (by fun_prop)
    exact Or.inr (by positivity)
  have hu : u 0 = 1 := by simp [u, zero_pow hd.ne']
  have cg : ContinuousAt g 0 := by unfold g; fun_prop
  have h0 : g 0 ≠ 0 := by simp [g, hu, hd.ne']
  refine ⟨u, fun t => (g t)⁻¹, cu, hu, cg.inv₀ h0, inv_ne_zero h0, ?_⟩
  intro t ht
  have eq : u t ^ d = 1 + t ^ d := Real.rpow_inv_natCast_pow (by positivity) hd.ne'
  have hg : (u t - 1) * g t = t ^ d := by
    unfold g
    rw [mul_geom_sum, eq, add_sub_cancel_left]
  have hn := right_ne_zero_of_mul (show (u t - 1) * g t ≠ 0 by rw [hg]; exact pow_ne_zero d ht.ne')
  exact ⟨Real.rpow_pos_of_pos (by positivity) _, eq, (eq_mul_inv_iff_mul_eq₀ hn).mpr hg⟩

private theorem zero_limit {f : ℝ → ℝ} (hc : ContinuousAt f 0)
    (hv : ∀ t, 0 < t → f t = 0) : f 0 = 0 := by
  apply tendsto_nhds_unique (hc.continuousWithinAt (s := Ioi 0)).tendsto
  apply tendsto_const_nhds.congr'
  filter_upwards [self_mem_nhdsWithin] with t ht
  exact (hv t ht).symm

/-- No degree restriction on the coefficient polynomials is needed. -/
private theorem independent {d m : ℕ} (hd : 0 < d) (hm : m ≤ d) (p : ℕ → ℝ[X])
    (hz : ∀ t u : ℝ, 0 < t → 0 < u → u ^ d = 1 + t ^ d →
      ∑ i ∈ Finset.range m, t ^ i * (p i).eval u = 0) :
    ∀ i ∈ Finset.range m, p i = 0 := by
  classical
  intro j hj
  by_contra hne
  obtain ⟨u,w,cu,hu,cw,hw,huw⟩ := parameter hd
  let S := (Finset.range m).filter fun i => p i ≠ 0
  let r := fun i => (p i).rootMultiplicity 1
  let q := fun i => p i /ₘ (X - C 1) ^ r i
  let ord := fun i => i + d * r i
  obtain ⟨k,hk,low⟩ := S.exists_min_image ord ⟨j, mem_filter.mpr ⟨hj,hne⟩⟩
  have rem (i : ℕ) (hi : i ∈ S) : ord i % d = i := by
    rw [show ord i = i + d * r i from rfl, Nat.add_mul_mod_self_left]
    exact Nat.mod_eq_of_lt ((Finset.mem_range.mp (mem_filter.mp hi).1).trans_le hm)
  have strict (i : ℕ) (hi : i ∈ S) (hne : i ≠ k) : ord k < ord i := by
    refine lt_of_le_of_ne (low i hi) fun e => hne ?_
    rw [← rem i hi, ← rem k hk, e]
  let f := fun t : ℝ =>
    ∑ i ∈ S, t ^ (ord i - ord k) * w t ^ r i * (q i).eval (u t)
  have hc : ContinuousAt f 0 := by unfold f; fun_prop
  have hv (t : ℝ) (ht : 0 < t) : f t = 0 := by
    obtain ⟨hpos,heq,huw'⟩ := huw t ht
    have hs : ∑ i ∈ S, t ^ i * (p i).eval (u t) = 0 := by
      rw [← hz t (u t) ht hpos heq]
      unfold S
      rw [sum_filter]
      refine sum_congr rfl fun i _ => ?_
      by_cases hi : p i = 0 <;> simp [hi]
    apply mul_left_cancel₀ (pow_ne_zero (ord k) ht.ne')
    rw [mul_zero, ← hs]
    unfold f
    rw [mul_sum]
    refine sum_congr rfl fun i hi => ?_
    have he : (p i).eval (u t) = (u t - 1) ^ r i * (q i).eval (u t) := by
      have e : (X - C 1) ^ r i * q i = p i := pow_mul_divByMonic_rootMultiplicity_eq _ _
      simpa only [eval_mul, eval_pow, eval_sub, eval_X, eval_C] using
        (congrArg (Polynomial.eval (u t)) e).symm
    rw [he, huw', mul_pow, ← pow_mul, ← mul_assoc, ← mul_assoc,
      ← pow_add, Nat.add_sub_of_le (low i hi)]
    unfold ord
    rw [pow_add]
    ring
  have hf := zero_limit hc hv
  have nq : (q k).eval 1 ≠ 0 :=
    eval_divByMonic_pow_rootMultiplicity_ne_zero _ (mem_filter.mp hk).2
  unfold f at hf
  rw [sum_eq_single_of_mem k hk, Nat.sub_self, pow_zero, one_mul, hu] at hf
  · exact mul_ne_zero (pow_ne_zero _ hw) nq hf
  · intro i hi hne
    rw [zero_pow (Nat.sub_pos_of_lt (strict i hi hne)).ne', zero_mul, zero_mul]

/-- Group terms by powers of t. At degree d the coefficient is constant. -/
private theorem expand {d : ℕ} {f : ℝ → ℝ → ℝ} (hf : Bideg d f) :
    ∃ (p : ℕ → ℝ[X]) (c : ℝ), p d = C c ∧
      ∀ t u, f t u = ∑ i ∈ Finset.range (d+1), t ^ i * (p i).eval u := by
  obtain ⟨a,ha⟩ := hf
  let p := fun i => ∑ j ∈ Finset.range (d+1-i), C (a i j) * X ^ j
  refine ⟨p,a d 0, ?_, ?_⟩
  · simp [p]
  intro t u
  rw [ha]
  unfold p
  simp only [eval_finsetSum, eval_mul, eval_pow, eval_C, eval_X, mul_sum]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

theorem branch_low {d k : ℕ} (hk : k < d) {f : ℝ → ℝ → ℝ} (hf : Bideg k f)
    (hz : ∀ t u : ℝ, 0 < t → 0 < u → u ^ d = 1 + t ^ d → f t u = 0) :
    ∀ t u, f t u = 0 := by
  obtain ⟨p,_,_,e⟩ := expand hf
  have zero := independent (Nat.zero_le k |>.trans_lt hk) (Nat.succ_le_of_lt hk) p
    (fun t u ht hu h => (e t u).symm.trans (hz t u ht hu h))
  intro t u
  rw [e]
  exact sum_eq_zero fun i hi => by rw [zero i hi, eval_zero, mul_zero]

/-- Removing the pure t^d term using the branch equation leaves strictly
fewer than d powers of t. Independence forces the remainder to vanish. -/
theorem branch {d : ℕ} (hd : 0 < d) {f : ℝ → ℝ → ℝ} (hf : Bideg d f)
    (hz : ∀ t u : ℝ, 0 < t → 0 < u → u ^ d = 1 + t ^ d → f t u = 0) :
    ∃ c : ℝ, ∀ t u, f t u = c * (1 - u ^ d + t ^ d) := by
  obtain ⟨p,c,hc,e⟩ := expand hf
  let q := fun i => p i + if i = 0 then C c * (X ^ d - 1) else 0
  have rem (t u : ℝ) :
      (∑ i ∈ Finset.range d, t ^ i * (q i).eval u) = f t u - c * (1 - u ^ d + t ^ d) := by
    rw [e, sum_range_succ, hc, eval_C]
    unfold q
    simp only [eval_add, mul_add, sum_add_distrib]
    have eq : (∑ i ∈ Finset.range d,
        t ^ i * (if i = 0 then C c * (X ^ d - 1) else 0).eval u) = c * (u ^ d - 1) := by
      rw [sum_eq_single_of_mem 0 (Finset.mem_range.mpr hd)]
      · simp
      · intro i _ hi
        simp [hi]
    rw [eq]
    ring
  have zero := independent hd le_rfl q (by
    intro t u ht hu h
    rw [rem, hz t u ht hu h, h]
    ring)
  refine ⟨c, fun t u => sub_eq_zero.mp ?_⟩
  rw [← rem]
  exact sum_eq_zero fun i hi => by rw [zero i hi, eval_zero, mul_zero]

end Minlp.Fan
