module

public import Minlp.AnchorReciprocal
public import Minlp.DoubleAnchorSweep

@[expose] public section

/-!
# Exact rational cuts from the mixed convex envelopes

Adjacent supporting lines meet at a rational strike. Their upper envelope
is a lower bound with nonnegative rational jumps in slope. Replacing the
calls at these strikes by active source lines is exact at the candidate.
This is a discrete alternative to integrating on each envelope interval.
-/

namespace Minlp.DoubleAnchor.Sweep
open AnchorEnvelope AnchorEnvelope.Reciprocal Finset
noncomputable section

private theorem crossing {q p c d : ℚ} (hqp : q < p) (h₁ : d*q ≤ c) (h₂ : c ≤ d*p) :
    0 ≤ d ∧ ∃ s : ℚ, q ≤ s ∧ s ≤ p ∧ d*s = c := by
  have hd : 0 ≤ d := by
    by_contra! h
    exact (mul_lt_mul_of_neg_left hqp h).not_ge (h₁.trans h₂)
  refine ⟨hd,?_⟩
  rcases hd.eq_or_lt with h|h
  · subst d
    exact ⟨q,le_rfl,hqp.le,by linarith⟩
  · exact ⟨c/d, (le_div_iff₀' h).mpr h₁, (div_le_iff₀' h).mpr h₂,
      mul_div_cancel₀ _ h.ne'⟩

variable {a b : ℚ} {φ : ℝ → ℝ}

/-- Rational tangent at each rational point of the interval. -/
def Tangents (a b : ℚ) (φ : ℝ → ℝ) : Prop :=
  ∀ p : ℚ, (p : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ) →
    ∃ c d : ℚ, φ p = (c : ℝ) + d*(p : ℝ) ∧
      ∀ x ∈ Set.Icc (a : ℝ) (b : ℝ), (c : ℝ) + d*x ≤ φ x

private theorem piecewise (hab : a ≤ b) (hφ : Tangents a b φ)
    (S : Finset ℚ) (hs : ∀ x ∈ S, x ∈ Set.Icc a b) :
    ∃ k ≤ S.card, ∃ g, Hinges k g ∧ (∀ x ∈ Set.Icc (a : ℝ) (b : ℝ), g x ≤ φ x) ∧
      ∀ x ∈ S, g x = φ x := by
  unfold Tangents at hφ
  choose! c d ht hl using hφ
  let f (p : ℚ) (x : ℝ) := (c p : ℝ)+(d p : ℝ)*x
  suffices h : ∃ k ≤ S.card, ∃ g, Hinges k g ∧
      (∀ x ∈ Set.Icc (a : ℝ) (b : ℝ), g x ≤ φ x) ∧ (∀ x ∈ S, g x = φ x) ∧
      (∀ p ∈ S, (∀ r ∈ S, r ≤ p) → ∀ x : ℝ, (p : ℝ) ≤ x → g x = f p x) by
    obtain ⟨k,hk,g,hg,hle,he,_⟩ := h
    exact ⟨k,hk,g,hg,hle,he⟩
  induction S using Finset.induction_on_max with
  | empty =>
    exact ⟨0,by simp,f a,.affine (c a) (d a),hl a ⟨le_rfl, Rat.cast_le.mpr hab⟩,
      by simp,by simp⟩
  | insert p S hlt ih =>
    have cast (r) (hr : r ∈ insert p S) : (r : ℝ) ∈ Set.Icc (a : ℝ) (b : ℝ) :=
      ⟨Rat.cast_le.mpr (hs r hr).1,Rat.cast_le.mpr (hs r hr).2⟩
    have hp := cast p (mem_insert_self _ _)
    have last (g : ℝ → ℝ) (hg : ∀ x : ℝ, (p : ℝ) ≤ x → g x = f p x)
        (q) (hq : q ∈ insert p S) (hu : ∀ r ∈ insert p S, r ≤ q) :
        ∀ x : ℝ, (q : ℝ) ≤ x → g x = f q x := by
      have : q = p := le_antisymm ((mem_insert.mp hq).elim le_of_eq fun h => (hlt _ h).le)
        (hu _ (mem_insert_self _ _))
      rwa [this]
    rcases S.eq_empty_or_nonempty with rfl | hn
    · refine ⟨0,Nat.zero_le _,f p,.affine (c p) (d p),hl p hp,?_,last _ (fun _ _ => rfl)⟩
      simpa using (ht p hp).symm
    obtain ⟨k,hk,g,hg,hgφ,he,hright⟩ := ih fun r hr => hs r (mem_insert_of_mem hr)
    let q := S.max' hn
    have hqS : q ∈ S := max'_mem _ hn
    have hq := cast q (mem_insert_of_mem hqS)
    have lo : (d p - d q)*q ≤ c q - c p := by
      have h := hl p hp q hq
      rw [ht q hq] at h
      exact_mod_cast (show ((d p : ℝ)-d q)*q ≤ (c q : ℝ)-c p by linarith only [h])
    have hi : c q - c p ≤ (d p - d q)*p := by
      have h := hl q hq p hp
      rw [ht p hp] at h
      exact_mod_cast (show (c q : ℝ)-c p ≤ ((d p : ℝ)-d q)*p by linarith only [h])
    obtain ⟨hd,s,hqs,hsp,heq⟩ := crossing (hlt q hqS) lo hi
    let G (x : ℝ) := g x + (↑(d p - d q) : ℝ)*max (x-(s : ℝ)) 0
    have h₁ (x : ℝ) (hx : x ≤ s) : G x = g x := by
      simp [G,max_eq_right (sub_nonpos.mpr hx)]
    have h₂ (x : ℝ) (hx : (s : ℝ) ≤ x) : G x = f p x := by
      unfold G
      rw [max_eq_left (sub_nonneg.mpr hx),
        hright q hqS (fun _ hr => le_max' _ _ hr) x ((Rat.cast_le.mpr hqs).trans hx)]
      have heq' : ((d p : ℝ)-d q)*s = (c q : ℝ)-c p := by exact_mod_cast heq
      unfold f
      rw [Rat.cast_sub]
      linarith only [heq']
    have h₃ (x : ℝ) (hx : (p : ℝ) ≤ x) := h₂ x ((Rat.cast_le.mpr hsp).trans hx)
    refine ⟨k+1,?_,G,.step hg _ _ hd,?_,?_,last G h₃⟩
    · rw [card_insert_of_notMem (fun h => (hlt p h).false)]
      exact Nat.succ_le_succ hk
    · intro x hx
      rcases le_total x (s : ℝ) with hxs | hxs
      · rw [h₁ _ hxs]
        exact hgφ x hx
      · rw [h₂ _ hxs]
        exact hl p hp x hx
    · intro r hr
      rcases mem_insert.mp hr with rfl | hr
      · exact (h₃ _ le_rfl).trans (ht _ hp).symm
      · rw [h₁ _ (Rat.cast_le.mpr ((le_max' _ _ hr).trans hqs))]
        exact he r hr

theorem square_tangents (a b : ℚ) : Tangents a b (fun x => x^2) := by
  intro p _
  refine ⟨-p^2,2*p,?_,fun x _ => ?_⟩
  · push_cast
    ring
  · push_cast
    linarith only [sq_nonneg (x - p)]

theorem reciprocal_tangents (ha : 0 < a) (b : ℚ) : Tangents a b (fun x => 1/x) := by
  intro p hp
  have hp' := (Rat.cast_pos.mpr ha).trans_le hp.1
  refine ⟨2/p,-1/p^2,?_,fun x hx => ?_⟩
  · push_cast
    field_simp
    ring
  · have hx' := (Rat.cast_pos.mpr ha).trans_le hx.1
    push_cast
    field_simp
    nlinarith only [sq_nonneg (x - p)]

/-- The affine expression is exact at the candidate, and is a lower bound
for any other compatible law. No rationality assumption on that law is needed. -/
theorem tangent_lower {n : ℕ} {z : AnchorEnvelope.Point n} {μ : Law}
    (hab : a ≤ b) (hm : μ.Fits a b z.1 z.2.2.1 z.2.2.2)
    (he : μ.Envelope z.1 z.2.2.1 z.2.2.2)
    {S : Finset ℚ} {p : ℚ → ℚ} (hs : ∀ x ∈ S, x ∈ Set.Icc a b)
    (hr : ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ S, (p x : ℝ)*f x)
    (hφ : Tangents a b φ) :
    ∃ f, Reciprocal.AffineQ (n := n) f ∧ f z = μ.expect φ ∧
      ∀ (y : AnchorEnvelope.Point n) (ν : Law), ν.Fits a b y.1 y.2.2.1 y.2.2.2 →
        f y ≤ ν.expect φ := by
  obtain ⟨_,_,g,hg,hl,ht⟩ := piecewise hab hφ S hs
  obtain ⟨f,hf,hfz,hfy⟩ := (supports he a b).hinges hm hg
  refine ⟨f,hf,hfz.trans ?_,fun y ν hν => (hfy y ν hν trivial).trans ?_⟩
  · rw [hr,hr]
    exact sum_congr rfl fun x hx => by rw [ht x hx]
  · exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
      (hl _ (hν.1 i).2) (hν.1 i).1

end
end Minlp.DoubleAnchor.Sweep
