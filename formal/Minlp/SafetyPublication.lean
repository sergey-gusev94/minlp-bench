module

public import Minlp.CubicMomentHull

@[expose] public section

/-!
# Storing cuts, retaining incumbents and closing a solve

The derived-row and reduction rules of the numerical safety section in
Supplement A. A coefficient error on a half-line has a finite lower bound
exactly in the direction prescribed there. The resulting correction is
sharp given just the coordinate intervals. An exact-feasibility certificate
used at termination has a different scope from a bound used in search.
-/

noncomputable section

namespace Minlp.SafetyPublication

/-- An endpoint attaining the minimum contribution of the coefficient change. -/
def Endpoint (S : Set ℝ) (d z : ℝ) : Prop :=
  z ∈ S ∧ ∀ x ∈ S, CubicMoment.Oriented d z x

theorem finite_interval {l u : ℝ} (h : l ≤ u) (d : ℝ) :
    ∃ z, Endpoint (Set.Icc l u) d z ∧ d * z = min (d * l) (d * u) := by
  rcases le_total 0 d with hp | hn
  · exact ⟨l, ⟨⟨le_rfl, h⟩, fun _ hx => .inl ⟨hp, hx.1⟩⟩,
      (min_eq_left (mul_le_mul_of_nonneg_left h hp)).symm⟩
  · exact ⟨u, ⟨⟨h, le_rfl⟩, fun _ hx => .inr ⟨hn, hx.2⟩⟩,
      (min_eq_right (mul_le_mul_of_nonpos_left h hn)).symm⟩

theorem lower_only (l d : ℝ) :
    (∃ c, ∀ x ∈ Set.Ici l, c ≤ d*x) ↔ 0 ≤ d := by
  constructor
  · rintro ⟨c, hc⟩
    by_contra! hn
    have h : c ≤ d * (c / d + 1) :=
      (hc _ (le_max_left l (c/d+1))).trans
        (mul_le_mul_of_nonpos_left (le_max_right _ _) hn.le)
    rw [mul_add, mul_div_cancel₀ _ hn.ne, mul_one] at h
    exact (not_le.mpr (add_lt_of_neg_right _ hn)) h
  · exact fun h => ⟨d*l, fun _ hx => mul_le_mul_of_nonneg_left hx h⟩

theorem upper_only (u d : ℝ) :
    (∃ c, ∀ x ∈ Set.Iic u, c ≤ d*x) ↔ d ≤ 0 := by
  constructor
  · rintro ⟨c, hc⟩
    by_contra! hp
    have h : c ≤ d * (c / d - 1) :=
      (hc _ (min_le_left u (c/d-1))).trans
        (mul_le_mul_of_nonneg_left (min_le_right _ _) hp.le)
    rw [mul_sub, mul_div_cancel₀ _ hp.ne', mul_one] at h
    exact (not_le.mpr (sub_lt_self _ hp)) h
  · exact fun h => ⟨d*u, fun _ hx => mul_le_mul_of_nonpos_left hx h⟩

theorem free_column (d : ℝ) : (∃ c, ∀ x : ℝ, c ≤ d*x) ↔ d = 0 := by
  constructor
  · rintro ⟨c, h⟩
    exact le_antisymm ((upper_only 0 d).mp ⟨c, fun x _ => h x⟩)
      ((lower_only 0 d).mp ⟨c, fun x _ => h x⟩)
  · rintro rfl
    exact ⟨0, fun x => by simp⟩

theorem lower_endpoint {l d : ℝ} (h : 0 ≤ d) : Endpoint (Set.Ici l) d l :=
  ⟨le_rfl, fun _ hx => .inl ⟨h, hx⟩⟩

theorem upper_endpoint {u d : ℝ} (h : d ≤ 0) : Endpoint (Set.Iic u) d u :=
  ⟨le_rfl, fun _ hx => .inr ⟨h, hx⟩⟩

theorem free_endpoint : Endpoint Set.univ 0 0 := by
  refine ⟨Set.mem_univ _, fun x _ => ?_⟩
  rcases le_total 0 x with h | h
  · exact .inl ⟨le_rfl, h⟩
  · exact .inr ⟨le_rfl, h⟩

variable {ι : Type*} [Fintype ι] {S : ι → Set ℝ} {a A z : ι → ℝ}

/-- No larger correction works uniformly for changes to the left side. -/
theorem sharp_shift (ends : ∀ i, Endpoint (S i) (A i - a i) (z i)) (c : ℝ) :
    (∀ x : ι → ℝ, (∀ i, x i ∈ S i) → c ≤ ∑ i, (A i - a i) * x i) ↔
      c ≤ ∑ i, (A i - a i) * z i := by
  exact ⟨fun h => h z (fun i => (ends i).1), fun h x hx =>
    h.trans (Finset.sum_le_sum fun i _ => ((ends i).2 (x i) (hx i)).mono)⟩

theorem export_cut (ends : ∀ i, Endpoint (S i) (A i - a i) (z i))
    {b B : ℝ} (side : B ≤ b + ∑ i, (A i - a i) * z i)
    (x : ι → ℝ) (hx : ∀ i, x i ∈ S i) (row : b ≤ ∑ i, a i * x i) :
    B ≤ ∑ i, A i * x i := by
  refine side.trans (CubicMoment.stored_row row (fun i => (ends i).2 _ (hx i)) ?_)
  intro i
  rcases le_total 0 (A i) with h | h
  · exact .inl ⟨h, le_rfl⟩
  · exact .inr ⟨h, le_rfl⟩

/-- A reduction preserves attainable objective ceilings, even if a retained
alternative is a stored incumbent outside the remaining search domain. -/
theorem reduction {X : Type*} (accepted kept saved : Set X) (f : X → ℝ)
    (cover : ∀ x ∈ accepted, x ∉ kept →
      ∃ y ∈ accepted ∩ (kept ∪ saved), f y ≤ f x) (t : ℝ) :
    (∃ x ∈ accepted, f x ≤ t) ↔ (∃ x ∈ accepted ∩ (kept ∪ saved), f x ≤ t) := by
  constructor
  · rintro ⟨x, hx, hxt⟩
    by_cases h : x ∈ kept
    · exact ⟨x, ⟨hx, .inl h⟩, hxt⟩
    obtain ⟨y, hy, hxy⟩ := cover x hx h
    exact ⟨y, hy, hxy.trans hxt⟩
  · exact fun ⟨x, hx, hxt⟩ => ⟨x, hx.1, hxt⟩

/-- Objective comparison at termination. The conclusion compares the
stored price to exact points and to previously admitted prices. It gives
no lower bound on unseen points accepted only within feasibility tolerances. -/
theorem close_solve {X : Type*} (feasible : Set X) (f : X → ℝ) (prices : Set ℝ)
    {m v ε : ℝ} (bound : ∀ x ∈ feasible, m ≤ f x)
    (small : v - m ≤ ε) (stored : v ∈ prices)
    (guard : ∀ p ∈ prices, m - ε ≤ p) :
    |v - m| ≤ ε ∧ (∀ x ∈ feasible, v ≤ f x + ε) ∧ (∀ p ∈ prices, v ≤ p + 2*ε) := by
  refine ⟨abs_le.mpr ⟨?_, small⟩, ?_, ?_⟩
  · linarith [guard v stored]
  · intro x hx
    linarith [bound x hx]
  · intro p hp
    linarith [guard p hp]

end Minlp.SafetyPublication
