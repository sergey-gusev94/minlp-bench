module

public import Minlp.AnchorEnvelope
public import Minlp.RationalFeasibility

@[expose] public section

/-!
# Rational locations of the common-factor call envelope

At an atom with positive mass the call function has a strict kink. In a
rational polyhedron a corner has rational coordinates. We prove the latter
fact here for the finite epigraph of call lines by reflecting a nearby
rational point in the proposed corner.
-/

noncomputable section
namespace Minlp.AnchorEnvelope

open Finset

/-- Preserve nonnegativity of the original slacks and their reflections.
For each slack s, choose a rational upper bound in [s,2s]. -/
private theorem reflected_retraction {I : Type*} [Finite I] (s : I → ℝ)
    (hs : ∀ i, 0 ≤ s i) :
    ∃ L : ℝ →ₗ[ℚ] ℚ, L 1 = 1 ∧ ∀ i, 0 ≤ (L (s i) : ℝ) ∧ (L (s i) : ℝ) ≤ 2*s i := by
  have close (i : I) : ∃ u : ℚ, s i ≤ (u : ℝ) ∧ (u : ℝ) ≤ 2*s i := by
    rcases (hs i).eq_or_lt with h|h
    · exact ⟨0,by simp [← h]⟩
    obtain ⟨u,hu,h'⟩ := exists_rat_btwn (show s i < 2*s i by linarith)
    exact ⟨u,hu.le,h'.le⟩
  choose u hu hu' using close
  obtain ⟨L,one,ok⟩ := positive_retraction
    (Sum.elim s (fun i => (u i : ℝ) - s i) : I ⊕ I → ℝ)
    (by rintro (i|i); exact hs i; exact sub_nonneg.mpr (hu i))
  refine ⟨L,one,fun i => ⟨Rat.cast_nonneg.mpr (ok (.inl i)),?_⟩⟩
  have h : 0 ≤ L ((u i : ℝ) - s i) := ok (.inr i)
  rw [map_sub,retract_rat L one,sub_nonneg] at h
  exact (Rat.cast_le.mpr h).trans (hu' i)

variable {μ : Law} {a b : ℝ} {n : ℕ} {m : ℚ} {q w : Fin n → ℚ}

/-- A positive mass makes the midpoint inequality strict unless both strikes
coincide with the atom. -/
private theorem kink (h : μ.Valid a b) (i : Fin μ.size) (hi : 0 < μ.p i)
    (y : ℝ) (hy : μ.x i ≠ y) :
    2 * μ.call (μ.x i) < μ.call y + μ.call (2*μ.x i-y) := by
  unfold Law.call
  rw [mul_sum,← sum_add_distrib]
  refine sum_lt_sum (fun j _ => ?_) ⟨i,mem_univ _,?_⟩
  · rw [mul_left_comm,← mul_add]
    refine mul_le_mul_of_nonneg_left ?_ (h j).1
    rcases max_choice (μ.x j-μ.x i) 0 with e|e
    · rw [e]
      linarith only [le_max_left (μ.x j-y) 0,le_max_left (μ.x j-(2*μ.x i-y)) 0]
    rw [e, mul_zero]
    exact add_nonneg (le_max_right _ _) (le_max_right _ _)
  · rw [mul_left_comm,← mul_add]
    refine mul_lt_mul_of_pos_left ?_ hi
    rw [sub_self,max_self,mul_zero]
    rcases hy.lt_or_gt with e|e
    · exact add_pos_of_nonneg_of_pos (le_max_right _ _)
        ((show 0 < μ.x i - (2*μ.x i-y) by linarith).trans_le (le_max_left _ _))
    exact add_pos_of_pos_of_nonneg ((sub_pos.mpr e).trans_le (le_max_left _ _)) (le_max_right _ _)

/-- A finite rational family of affine lines has only rational kinks. -/
private theorem rational_kink {I : Type*} [Finite I] (u v : I → ℚ)
    (he : ∀ x c, μ.call x ≤ c ↔ ∀ j, (u j : ℝ) - (v j : ℝ)*x ≤ c)
    (h : μ.Valid a b) (i : Fin μ.size) (hi : 0 < μ.p i) :
    ∃ x : ℚ, μ.x i = (x : ℝ) := by
  let x := μ.x i
  let c := μ.call x
  let s j := c - ((u j : ℝ) - (v j : ℝ)*x)
  obtain ⟨L,one,ok⟩ := reflected_retraction s
    (fun j => sub_nonneg.mpr ((he x c).mp le_rfl j))
  refine ⟨L x,?_⟩
  by_contra hne
  have line (j) : (L (s j) : ℝ) = (L c : ℝ) - ((u j : ℝ) - (v j : ℝ)*(L x : ℝ)) := by
    simp only [s,map_sub,retract_rat L one,retract_mul,Rat.cast_sub,Rat.cast_mul]
  have left : μ.call (L x) ≤ (L c : ℝ) := by
    apply (he _ _).mpr
    intro j
    exact sub_nonneg.mp ((line j) ▸ (ok j).1)
  have right : μ.call (2*x-(L x : ℝ)) ≤ 2*c - (L c : ℝ) := by
    apply (he _ _).mpr
    intro j
    have hj := (ok j).2
    rw [line] at hj
    unfold s at hj
    linarith only [hj]
  exact (kink h i hi _ hne).not_ge ((add_le_add left right).trans_eq (by change _ = 2*c; ring))

/-- Rational leaf moments force every positive-mass atom to have a rational
location. The endpoints need not be rational for this conclusion. -/
theorem Law.Envelope.rational_atom
    (he : μ.Envelope (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (hf : μ.Fits a b (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (i : Fin μ.size) (hi : 0 < μ.p i) : ∃ x : ℚ, μ.x i = (x : ℝ) := by
  let lines (s : ℚ) (f : Fin n → ℚ) : Option (Fin n) ⊕ Option (Fin n) → ℚ :=
    Sum.elim (fun j => j.elim 0 f) (fun j => s - j.elim 0 f)
  refine rational_kink (lines m w) (lines 1 q) (fun x c => ?_) hf.1 i hi
  rw [he]
  simp only [Sum.forall,Option.forall,lines,Sum.elim_inl,Sum.elim_inr,Option.elim_none,
    Option.elim_some,Rat.cast_zero,Rat.cast_one,Rat.cast_sub,zero_mul,sub_zero,one_mul]
  grind

end Minlp.AnchorEnvelope
