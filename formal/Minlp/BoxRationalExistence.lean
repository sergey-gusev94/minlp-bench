module

public import Minlp.BoxRational
public import Minlp.RationalFeasibility

@[expose] public section

/-!
# Rational minimizers on activation boxes

See `report/theory/two-hub-indicator-submodularity/details.tex`. At a real
minimum, fix the active bounds and keep the linear sign conditions of the
gradient. The resulting rational polyhedron may have empty interior. A
rational linear retraction preserving these finitely many signs transfers
the certificate without dividing by any pivot of the Hessian.
-/

open Finset Filter Set
open scoped Topology

namespace Minlp.BoxRational

variable {I : Type*} [Fintype I] (Q : I → I → ℚ) (b u : I → ℚ)

private theorem derivative (symm : ∀ i j, Q i j = Q j i)
    (x d : I → ℝ) (hx : x ∈ Icc 0 (fun i => (u i : ℝ)))
    (opt : ∀ y ∈ Icc 0 (fun i => (u i : ℝ)), cost Q b x ≤ cost Q b y)
    (lo : ∀ i, x i = 0 → 0 ≤ d i) (hi : ∀ i, x i = u i → d i ≤ 0) :
    0 ≤ ∑ i, d i * grad Q b x i := by
  have box : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ i, x i + t * d i ∈ Icc 0 (u i : ℝ) := by
    apply eventually_all.mpr
    intro i
    have hl := small_step (x i) (d i) (hx.1 i) (lo i)
    have hr := small_step ((u i : ℝ) - x i) (-d i) (sub_nonneg.mpr (hx.2 i))
      (fun he => neg_nonneg.mpr (hi i (sub_eq_zero.mp he).symm))
    filter_upwards [hl, hr] with t l r
    exact ⟨l, by linarith⟩
  let A := ∑ i, d i * grad Q b x i
  let B := ∑ i, d i * ∑ j, (Q i j : ℝ) * d j
  have lim : Tendsto (fun t : ℝ => 2*A + t*B) (𝓝[>] 0) (𝓝 (2*A)) := by
    have hc : Continuous (fun t : ℝ => 2*A + t*B) := by fun_prop
    simpa using (hc.continuousWithinAt (x := 0) (s := Ioi 0)).tendsto
  suffices 0 ≤ 2 * A from nonneg_of_mul_nonneg_right this zero_lt_two
  apply ge_of_tendsto lim
  filter_upwards [self_mem_nhdsWithin, box] with t ht hb
  have h := opt (x + t • d) ⟨fun i => (hb i).1, fun i => (hb i).2⟩
  rw [expand Q b symm] at h
  have lin : (∑ i, (t • d) i * grad Q b x i) = t*A := by
    simp only [A, mul_sum, Pi.smul_apply, smul_eq_mul, mul_assoc]
  have quad : (∑ i, (t • d) i * ∑ j, (Q i j : ℝ) * (t • d) j) = t^2 * B := by
    simp only [B, mul_sum, Pi.smul_apply, smul_eq_mul]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    ring
  rw [lin,quad] at h
  exact nonneg_of_mul_nonneg_right (by linarith) ht

private theorem necessary (symm : ∀ i j, Q i j = Q j i)
    (x : I → ℝ) (hx : x ∈ Icc 0 (fun i => (u i : ℝ)))
    (hm : IsMinOn (cost Q b) (Icc 0 (fun i => (u i : ℝ))) x) :
    (∀ i, x i < u i → 0 ≤ grad Q b x i) ∧ (∀ i, 0 < x i → grad Q b x i ≤ 0) := by
  classical
  have test (d : I → ℝ) := derivative Q b u symm x d hx (isMinOn_iff.mp hm)
  refine ⟨fun i hi => ?_, fun i hi => ?_⟩
  · have h := test (Pi.single i 1)
      (by intro j _; simp [Pi.single_apply]; split <;> simp)
      (by
        intro j hj
        by_cases e : j = i
        · exact (hi.ne (e ▸ hj)).elim
        · simp [e])
    simpa [Pi.single_apply, ite_mul] using h
  · have h := test (Pi.single i (-1))
      (by
        intro j hj
        by_cases e : j = i
        · exact (hi.ne' (e ▸ hj)).elim
        · simp [e])
      (by intro j _; simp [Pi.single_apply]; split <;> simp)
    simpa [Pi.single_apply, ite_mul] using h

/-- For any rational point the sign check is equivalent to feasibility and
optimality over the real box, including on faces of zero width. -/
theorem certificate_iff (symm : ∀ i j, Q i j = Q j i) (psd : PSD Q) (y : I → ℚ) :
    Certificate Q b u y ↔ y ∈ Icc 0 u ∧
      IsMinOn (cost Q b) (Icc 0 (fun i => (u i : ℝ))) (fun i => (y i : ℝ)) := by
  constructor
  · intro c
    refine ⟨c.feasible, isMinOn_iff.mpr fun _ h => ?_⟩
    rw [cost_cast]
    exact c.sound symm psd h
  · rintro ⟨hy,hm⟩
    have hf : (fun i => (y i : ℝ)) ∈ Icc 0 (fun i => (u i : ℝ)) :=
      ⟨fun i => Rat.cast_nonneg.mpr (hy.1 i), fun i => Rat.cast_le.mpr (hy.2 i)⟩
    obtain ⟨lo,hi⟩ := necessary Q b u symm _ hf hm
    refine ⟨hy,fun i h => ?_,fun i h => ?_⟩
    · simpa only [grad_cast, Rat.cast_nonneg] using lo i (Rat.cast_lt.mpr h)
    · simpa only [grad_cast, Rat.cast_nonpos] using hi i (Rat.cast_pos.mpr h)

/-- A rational certificate exists even when the minimizing face is degenerate.
A linear retraction preserves the bound slacks and the sign of each gradient
component. Tight bounds remain tight, so the sign implications still hold. -/
theorem exists_certificate (symm : ∀ i j, Q i j = Q j i) (hu : 0 ≤ u) :
    ∃ y : I → ℚ, Certificate Q b u y := by
  let U : I → ℝ := fun i => u i
  have u0 : (0 : I → ℝ) ≤ U := fun i => Rat.cast_nonneg.mpr (hu i)
  have hc : Continuous (cost Q b) := by unfold cost; fun_prop
  obtain ⟨x,hx,hm⟩ := (isCompact_Icc (a := (0 : I → ℝ)) (b := U)).exists_isMinOn
    (nonempty_Icc.mpr u0) hc.continuousOn
  obtain ⟨lo,hi⟩ := necessary Q b u symm x hx hm
  let z : I ⊕ I ⊕ I → ℝ :=
    Sum.elim x (Sum.elim (fun i => (u i : ℝ) - x i) (fun i => |grad Q b x i|))
  have hz : ∀ j, 0 ≤ z j := by
    rintro (i|i|i)
    · exact hx.1 i
    · exact sub_nonneg.mpr (hx.2 i)
    · exact abs_nonneg _
  obtain ⟨L,one,hpos⟩ := positive_retraction z hz
  let y := fun i => L (x i)
  have dg (i) : L (grad Q b x i) = slope Q b y i := by
    simp only [grad, slope, map_sub, map_sum, retract_mul, retract_rat L one, y]
  have hg (i) : 0 ≤ L |grad Q b x i| := hpos (.inr (.inr i))
  refine ⟨y,⟨fun i => hpos (.inl i), fun i => ?_⟩,fun i hy => ?_,fun i hy => ?_⟩
  · have t : 0 ≤ L ((u i : ℝ) - x i) := hpos (.inr (.inl i))
    rw [map_sub, retract_rat L one] at t
    exact sub_nonneg.mp t
  · have lt : x i < (u i : ℝ) := lt_of_le_of_ne (hx.2 i) fun he =>
      hy.ne ((congrArg L he).trans (retract_rat L one _))
    simpa only [abs_of_nonneg (lo i lt), dg] using hg i
  · have lt : 0 < x i := lt_of_le_of_ne (hx.1 i) fun he =>
      hy.ne' ((congrArg L he.symm).trans (map_zero _))
    simpa only [abs_of_nonpos (hi i lt), map_neg, dg, neg_nonneg] using hg i

/-- The rational certificate attains the minimum over the entire real box. -/
theorem rational_minimum (symm : ∀ i j, Q i j = Q j i) (psd : PSD Q) (hu : 0 ≤ u) :
    ∃ y : I → ℚ, Certificate Q b u y ∧
      IsLeast (cost Q b '' Icc 0 (fun i => (u i : ℝ))) (value Q b y : ℝ) := by
  obtain ⟨y,h⟩ := exists_certificate Q b u symm hu
  refine ⟨y,h,⟨_,h.feasible_cast,cost_cast Q b y⟩,?_⟩
  rintro _ ⟨x,hx,rfl⟩
  exact h.sound symm psd hx

end Minlp.BoxRational
