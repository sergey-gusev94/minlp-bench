module

public import Minlp.OnOffHull
public import Minlp.OnOffHullCopies
public import Mathlib.Analysis.Calculus.Deriv.MeanValue

@[expose] public section

/-!
# Allowances for written perspectives and compact rows

The acceptance envelopes in the appendix of `onoff-hull-forms` are premises.
The inequalities below concern the same realization of a point throughout.
Selector rounding uses `rounded_choice`. Only the proposed compact model
needs an exact lift. A bound for the relaxed model uses inclusion alone.
-/

noncomputable section
namespace Minlp.OnOffHull
open Set Finset FiniteLog
open scoped Classical

variable {I K R : Type*} [Fintype I] [Fintype K]

/-- Directional derivative bounds along the entire segment. -/
def Envelope (f : (I → ℝ) × ℝ → ℝ) (p q : (I → ℝ) × ℝ) (A : I → ℝ) (B : ℝ) :=
  ∀ z ∈ segment ℝ p q, DifferentiableAt ℝ f z ∧
    (∀ i, |fderiv ℝ f z (choice i, 0)| ≤ A i) ∧ |fderiv ℝ f z (0, 1)| ≤ B

private theorem expand (d : ((I → ℝ) × ℝ) →L[ℝ] ℝ) (v : I → ℝ) (t : ℝ) :
    d (v, t) = value (fun i => d (choice i, 0)) v + d (0, 1) * t := by
  have he : (v, t) = (∑ i, v i • (choice i, (0 : ℝ))) + t • (0, (1 : ℝ)) := by
    apply Prod.ext
    · funext i
      simp [Prod.fst_sum, Finset.sum_apply, choice]
    · simp [Prod.snd_sum]
  rw [he, map_add, map_sum, map_smul]
  simp only [map_smul, smul_eq_mul, value, mul_comm]

theorem Envelope.variation {f : (I → ℝ) × ℝ → ℝ} {p q : (I → ℝ) × ℝ}
    {A e : I → ℝ} {B η : ℝ} (h : Envelope f p q A B)
    (he : ∀ i, |q.1 i - p.1 i| ≤ e i) (ht : |q.2 - p.2| ≤ η) :
    |f q - f p| ≤ (∑ i, A i * e i) + B * η := by
  obtain ⟨z, hz, hm⟩ := domain_mvt
    (fun z hz => (h z hz).1.hasFDerivAt.hasFDerivWithinAt)
    (convex_segment p q) (left_mem_segment ℝ p q) (right_mem_segment ℝ p q)
  rw [hm, show q - p = (q.1 - p.1, q.2 - p.2) from rfl, expand]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · unfold value
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul, Pi.sub_apply]
    exact mul_le_mul ((h z hz).2.1 i) (he i) (abs_nonneg _)
      ((abs_nonneg _).trans ((h z hz).2.1 i))
  · rw [abs_mul]
    exact mul_le_mul (h z hz).2.2 ht (abs_nonneg _) ((abs_nonneg _).trans (h z hz).2.2)

/-- Optional integer-slice cut. The anchor is fixed while both the selector and
its copy move away from the correctly linked binary point. -/
theorem slice_allowance {F : (I → ℝ) → ℝ} {S : Set (I → ℝ)}
    {α β b y B η : ℝ} {u v x w e A : I → ℝ}
    (h : ConvexOn ℝ S F) (hd : ∀ z ∈ S, DifferentiableAt ℝ F z)
    (hu : u ∈ S) (hw : w ∈ S) (hb : b = 0 ∨ b = 1)
    (hs : 0 ≤ (α + β)*b) (hx : x = ((α + β)*b) • u)
    (he : ∀ i, |v i - x i| ≤ e i) (hy : |y - b| ≤ η)
    (henv : Envelope (fun p => perspective F p.1 (α + β*p.2)) (x,b) (v,y) A B) :
    cut F α β w v y - perspective F v (α + β*y) ≤
      (∑ i, (|fderiv ℝ F w (choice i)| + A i) * e i) +
        (|(α+β)*intercept F w - α*F 0| + B) * η := by
  have hl := (closure h hd hu hs hx).2 (mem_image_of_mem (fun w => cut F α β w x b) hw)
  rw [← (binary (E := F) (α := α) (β := β) hb (v := x) (by
    intro hz; simp [hx, hz])).2] at hl
  let D : ((I → ℝ) × ℝ) →L[ℝ] ℝ := (fderiv ℝ F w).comp (ContinuousLinearMap.fst ℝ _ _)
  have heq (z : I → ℝ) : fderiv ℝ F w z = value (fun i => fderiv ℝ F w (choice i)) z := by
    simpa [D] using expand D z 0
  have ha := (abs_le.mp (value_error (fun i => fderiv ℝ F w (choice i)) he)).2
  rw [← heq v, ← heq x] at ha
  have ht := mul_le_mul_of_nonneg_left hy (abs_nonneg ((α+β)*intercept F w - α*F 0))
  rw [← abs_mul] at ht
  have hm := (abs_le.mp (henv.variation he hy)).1
  simp only [cut, plane] at hl ⊢
  simp only [add_mul, sum_add_distrib] at ht ⊢
  linarith only [hl, ha, hm, (abs_le.mp ht).2]

/-- An inactive copy may contribute even if the corresponding raw selector
is slightly negative. -/
theorem off_link {v y L U η δ : ℝ} (hy : |y| ≤ η)
    (hv : v ∈ Icc (L*y-δ) (U*y+δ)) :
    |v| ≤ max |L| |U| * η + δ := by
  have hm := (abs_nonneg L).trans (le_max_left |L| |U|)
  have hL := mul_le_mul (le_max_left |L| |U|) hy (abs_nonneg _) hm
  have hU := mul_le_mul (le_max_right |L| |U|) hy (abs_nonneg _) hm
  rw [← abs_mul] at hL hU
  exact abs_le.mpr ⟨by linarith only [hv.1, (abs_le.mp hL).1],
    by linarith only [hv.2, (abs_le.mp hU).2]⟩

/-- Per-coordinate error between the aggregate and its active copy. -/
theorem aggregation {j : K} {v ε : K → ℝ} {x δ : ℝ}
    (ha : |x - ∑ k, v k| ≤ δ) (ho : ∀ k, k ≠ j → |v k| ≤ ε k) :
    |x - v j| ≤ δ + ∑ k ∈ univ.erase j, ε k := by
  refine (abs_sub_le x (∑ k, v k) (v j)).trans (add_le_add ha ?_)
  rw [← sum_erase_add _ _ (mem_univ j), add_sub_cancel_right]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun k hk => ho k (mem_erase.mp hk).1)

/-- Projecting into the intersection only costs the larger of the two
interval excursions. The intersection must be nonempty. -/
theorem intersection {l u a b x v e d δ : ℝ} (hd : 0 ≤ δ)
    (hn : max l a ≤ min u b) (he : |x-v| ≤ e) (hv : v ∈ Icc (l-d) (u+d))
    (hx : x ∈ Icc (a-δ) (b+δ)) :
    ∃ z ∈ Icc l u ∩ Icc a b, |x-z| ≤ max (e+d) δ := by
  let z := projIcc _ _ hn x
  have h := z.property
  have h1 := max_le_iff.mp h.1
  have h2 := le_min_iff.mp h.2
  refine ⟨z, ⟨⟨h1.1, h2.1⟩, ⟨h1.2, h2.2⟩⟩, abs_le.mpr ?_⟩
  rw [coe_projIcc]
  have h0 := hd.trans (le_max_right (e+d) δ)
  have hA := le_max_left (e+d) δ
  have hB := le_max_right (e+d) δ
  constructor
  · rw [le_sub_comm]
    exact max_le (max_le (by linarith [hv.1, (abs_le.mp he).1]) (by linarith [hx.1]))
      ((min_le_right _ _).trans (by linarith))
  · rw [sub_le_comm]
    exact (le_min (le_min (by linarith [hv.2, (abs_le.mp he).2]) (by linarith [hx.2]))
      (by linarith)).trans (le_max_right _ _)

/-- The two compact box rows remain valid with the corresponding selector
charges, even when individual choices have different boxes. -/
theorem box_margin {j : K} {y l u : K → ℝ} {x z η q : ℝ}
    (hy : ∀ k, |y k - choice j k| ≤ η) (hz : z ∈ Icc (l j) (u j)) (hx : |x-z| ≤ q) :
    x ∈ Icc (value l y - (q + ∑ k, |l k| * η)) (value u y + (q + ∑ k, |u k| * η)) := by
  have hl := value_error (η := fun _ => η) l hy
  have hu := value_error (η := fun _ => η) u hy
  rw [choice_value] at hl hu
  exact ⟨by linarith only [hz.1, (abs_le.mp hx).1, (abs_le.mp hl).2],
    by linarith only [hz.2, (abs_le.mp hx).2, (abs_le.mp hu).1]⟩

omit [Fintype K] in
/-- For rounded selectors, transfer the active source row along its actual
segment, or use the bound on the projected point in the inactive case.
The inactive original rows need no off-state feasibility premise. -/
theorem Block.shadow (P : Block I K R) (r : R) (j : K) (hb : P.bounds)
    {A C v e x z q : I → ℝ} {t B η δ : ℝ}
    (hz : P.box j z) (hq : ∀ i, |x i - z i| ≤ q i)
    (he : ∀ i, |x i - v i| ≤ e i) (ht : |1-t| ≤ η)
    (hr : j = P.owner r → P.row r v t ≤ δ)
    (ha : j = P.owner r → Envelope (fun p => P.row r p.1 p.2) (v,t) (x,1) A B)
    (hi : j ≠ P.owner r → Envelope (fun p => P.row r p.1 1) (z,1) (x,1) C 0) :
    P.row r x 1 ≤ P.M r j +
      if j = P.owner r then δ + (∑ i, A i * e i) + B * η else ∑ i, C i * q i := by
  split
  next hj =>
    have hm := (abs_le.mp ((ha hj).variation he ht)).2
    rw [hj, P.diag]
    linarith only [hm, hr hj]
  next hj =>
    have hm := (abs_le.mp ((hi hj).variation (η := 0) hq (by simp))).2
    linarith only [hm, hb r j hj z hz]

/-- Restoring raw selectors incurs the absolute coefficient error once.
The allowance based on the rounded active index can be replaced by any
uniform upper bound on those allowances. -/
theorem selector_error {M y : K → ℝ} {j : K} {f ε η : ℝ}
    (hy : ∀ k, |y k - choice j k| ≤ η) (hf : f ≤ M j + ε) :
    f - value M y ≤ ε + (∑ k, |M k| * η) := by
  have hm := value_error (η := fun _ => η) M hy
  rw [choice_value] at hm
  linarith only [hf, (abs_le.mp hm).1]

/-- Per-alternative allowances need a further charge compared with using
the exact rounded selector in the shadow model. -/
theorem weighted_allowance {M G y : K → ℝ} {j : K} {f η : ℝ}
    (hy : ∀ k, |y k - choice j k| ≤ η) (hg : ∀ k, 0 ≤ G k)
    (hf : f - value M y ≤ G j) :
    f ≤ value (fun k => M k + G k) y + η * ∑ k, G k := by
  have hm := value_error (η := fun _ => η) G hy
  rw [choice_value] at hm
  simp only [abs_of_nonneg (hg _), ← sum_mul] at hm
  have h : value (fun k => M k + G k) y = value M y + value G y := by
    simp only [value, add_mul, sum_add_distrib]
  rw [h]
  linarith only [hf, (abs_le.mp hm).1]

end Minlp.OnOffHull
