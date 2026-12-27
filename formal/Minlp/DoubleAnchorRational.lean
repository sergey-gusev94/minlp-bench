module

public import Minlp.DoubleAnchor
public import Minlp.DoubleAnchorSweep
public import Minlp.AnchorMass

@[expose] public section

/-! # Rational joint membership and the total number of mixed tests -/

namespace Minlp.DoubleAnchor
open AnchorEnvelope Finset
noncomputable section

namespace Sweep

variable (S : Finset ℚ) (p : ℚ → ℚ) (a b m v t : ℚ)

/-- The two individual intervals and the finite mixed scan, all over ℚ. -/
def checks : Prop :=
  (square S p ≤ v ∧ v ≤ ((b-m)*a^2 + (m-a)*b^2)/(b-a)) ∧
  (recip S p ≤ t ∧ t ≤ (a+b-m)/(a*b)) ∧ scan S p a b v t

/-- Count both quadratic tests in every cell, including repeated endpoints. -/
def probeCount : ℕ :=
  ∑ x ∈ insert a S, ((probes x (nextAtom S b x) (first S p a v t x)).card +
    (probes x (nextAtom S b x) (second S p b v t x)).card)

theorem probeCount_le {n : ℕ} (hs : S.card ≤ n+1) : probeCount S p a b v t ≤ 6*(n+2) := by
  have hc := card_insert_le a S
  unfold probeCount
  calc
    _ ≤ ∑ _ ∈ insert a S, 6 := sum_le_sum fun _ _ => Nat.add_le_add
      (probes_card _ _ _) (probes_card _ _ _)
    _ ≤ _ := by rw [sum_const,smul_eq_mul]; omega

theorem checks_iff {μ : Law} (ha : 0 < a) (hab : a < b)
    (hint : ∀ x ∈ S, x ∈ Set.Icc a b)
    (he : ∀ f : ℝ → ℝ, μ.expect f = ∑ x ∈ S, (p x : ℝ)*f x) :
    checks S p a b m v t ↔
      (μ.expect (fun x => x^2) ≤ v ∧ (v : ℝ) ≤ secantValue a b m (fun x => x^2)) ∧
      (μ.expect (fun x => 1/x) ≤ t ∧ (t : ℝ) ≤ secantValue a b m (fun x => 1/x)) ∧
      Tests a b v t μ := by
  have hs : μ.expect (fun x => x^2) = (square S p : ℝ) := by
    rw [he,square]
    push_cast
    rfl
  have hr : μ.expect (fun x => 1/x) = (recip S p : ℝ) := by
    rw [he,recip]
    push_cast
    exact sum_congr rfl fun _ _ => by ring
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hab' : (a : ℝ) < b := by exact_mod_cast hab
  rw [checks,scan_iff S p a b v t ha hab.le hint he,hs,hr,(reciprocal ha' hab').2,secantValue]
  norm_cast

end Sweep

/-- The same rational data, supported on at most `n+1` points, work
simultaneously for every rational square and reciprocal pair. -/
theorem rational_membership {n : ℕ} {a b m : ℚ} {q w : Fin n → ℚ}
    (ha : 0 < a) (hab : a < b)
    (h : Bounds a b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) :
    ∃ (S : Finset ℚ) (p : ℚ → ℚ), S.card ≤ n+1 ∧ (∀ x ∈ S, x ∈ Set.Icc a b) ∧
      ∀ v t : ℚ, Sweep.probeCount S p a b v t ≤ 6*(n+2) ∧
        (((m : ℝ),(v : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈
          convexHull ℝ (graph n a b) ↔ Sweep.checks S p a b m v t) := by
  obtain ⟨μ,hs,hμ,he⟩ := small_law h
  obtain ⟨S,hS,hint,p,hp⟩ := he.rational_mass hμ
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hab' : (a : ℝ) < b := by exact_mod_cast hab
  refine ⟨S,p,hS.trans hs,hint,fun v t =>
    ⟨Sweep.probeCount_le _ _ _ _ _ _ (hS.trans hs),?_⟩⟩
  rw [hull_iff ha' hab' hμ he,Sweep.checks_iff S p a b m v t ha hab hint hp]

end
end Minlp.DoubleAnchor
