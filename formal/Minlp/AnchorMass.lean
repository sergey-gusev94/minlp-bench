module

public import Minlp.AnchorRationalLaw

@[expose] public section

/-!
# Rational masses in the common-factor envelope

A finite law can list the same location more than once. The envelope fixes
the total mass there. We recover that mass by taking a second difference
of calls at rational strikes closer than any other support point.
-/

namespace Minlp.AnchorEnvelope
open Finset

variable {μ : Law} {a b m : ℚ} {n : ℕ} {q w : Fin n → ℚ}

theorem Law.Envelope.rational_call
    (he : μ.Envelope (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (s : ℚ) : ∃ c : ℚ, μ.call s = (c : ℝ) := by
  let line (j : Option (Fin n)) :=
    j.elim (max 0 (m - s)) (fun i => max (w i - q i * s) (m - w i - (1 - q i) * s))
  have eq (c : ℝ) : μ.call s ≤ c ↔ ∀ j, (line j : ℝ) ≤ c := by
    rw [he]
    simp [line, Option.forall, and_assoc]
  obtain ⟨i, _, hi⟩ := exists_max_image univ line univ_nonempty
  exact ⟨line i, le_antisymm ((eq _).mpr fun j => Rat.cast_le.mpr (hi j (mem_univ j)))
    ((eq _).mp le_rfl i)⟩

private theorem spacing (S : Finset ℚ) (x : ℚ) :
    ∃ d : ℚ, 0 < d ∧ ∀ y ∈ S, y ≠ x → d ≤ |y - x| := by
  induction S using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert z S _ ih =>
    obtain ⟨d, hd, h⟩ := ih
    by_cases hz : z = x
    · subst z
      exact ⟨d, hd, fun y hy hyx => h y ((mem_insert.mp hy).resolve_left hyx) hyx⟩
    refine ⟨min d |z - x|, lt_min hd (abs_pos.mpr (sub_ne_zero.mpr hz)), fun y hy hyx => ?_⟩
    rcases mem_insert.mp hy with rfl|hy
    · exact min_le_right _ _
    exact (min_le_left _ _).trans (h y hy hyx)

private theorem recover_mass {S : Finset ℚ} {p : ℚ → ℝ}
    (rep : ∀ f : ℝ → ℝ, μ.expect f = ∑ y ∈ S, p y * f (y : ℝ))
    (he : μ.Envelope (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (x : ℚ) (hx : x ∈ S) : ∃ u : ℚ, p x = (u : ℝ) := by
  obtain ⟨d, hd, hsep⟩ := spacing S x
  have pos : (0 : ℝ) < d := Rat.cast_pos.mpr hd
  obtain ⟨l, hl⟩ := he.rational_call (x - d)
  obtain ⟨c, hc⟩ := he.rational_call x
  obtain ⟨r, hr⟩ := he.rational_call (x + d)
  have call (s : ℝ) : μ.call s = ∑ y ∈ S, p y * max ((y : ℝ) - s) 0 :=
    rep (fun t => max (t - s) 0)
  refine ⟨(l + r - 2*c) / d, ?_⟩
  push_cast
  rw [eq_div_iff pos.ne', ← hl, ← hr, ← hc, call, call, call, Rat.cast_sub, Rat.cast_add,
    mul_sum, ← sum_add_distrib, ← sum_sub_distrib, sum_eq_single_of_mem x hx]
  · rw [sub_self, max_self, max_eq_left (by linarith : 0 ≤ (x : ℝ) - (x - d)),
      max_eq_right (by linarith : (x : ℝ) - (x + d) ≤ 0)]
    ring
  intro y hy ne
  have gap : (d : ℝ) ≤ |(y : ℝ) - x| := by exact_mod_cast hsep y hy ne
  rcases le_total (y : ℝ) x with h|h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)] at gap
    rw [max_eq_right (by linarith : (y : ℝ) - (x - d) ≤ 0),
      max_eq_right (by linarith : (y : ℝ) - (x + d) ≤ 0),
      max_eq_right (sub_nonpos.mpr h)]
    ring
  rw [abs_of_nonneg (sub_nonneg.mpr h)] at gap
  rw [max_eq_left (by linarith : 0 ≤ (y : ℝ) - (x - d)),
    max_eq_left (by linarith : 0 ≤ (y : ℝ) - (x + d)), max_eq_left (sub_nonneg.mpr h)]
  ring

/-- Coalescing duplicate atoms gives a rational representation for every
expectation, with no increase in support size. -/
theorem Law.Envelope.rational_mass
    (he : μ.Envelope (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (hf : μ.Fits (a : ℝ) (b : ℝ) (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) :
    ∃ S : Finset ℚ, S.card ≤ μ.size ∧ (∀ x ∈ S, x ∈ Set.Icc a b) ∧
      ∃ p : ℚ → ℚ, ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ S, (p x : ℝ) * f (x : ℝ) := by
  classical
  choose! X hX using he.rational_atom hf
  let T := univ.filter (fun i => 0 < μ.p i)
  let S := T.image X
  let p (x : ℚ) := ∑ i, if X i = x then μ.p i else 0
  have rep (f : ℝ → ℝ) : μ.expect f = ∑ x ∈ S, p x * f (x : ℝ) := by
    simp only [Law.expect, p, sum_mul]
    rw [sum_comm (s := S)]
    refine sum_congr rfl fun i _ => ?_
    rcases (hf.1 i).1.eq_or_lt with e|h
    · simp [← e]
    have hi : X i ∈ S := mem_image_of_mem X (mem_filter.mpr ⟨mem_univ _, h⟩)
    simp [ite_mul, hi, hX i h]
  choose! v hv using recover_mass rep he
  refine ⟨S, card_image_le.trans (by simpa using T.card_le_univ), ?_, v, fun f => ?_⟩
  · intro x hx
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
    have h := (hf.1 i).2
    rw [hX i (mem_filter.mp hi).2] at h
    exact ⟨Rat.cast_le.mp h.1, Rat.cast_le.mp h.2⟩
  rw [rep]
  exact sum_congr rfl fun x hx => by rw [hv x hx]

end Minlp.AnchorEnvelope
