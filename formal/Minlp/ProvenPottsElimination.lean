module

public import Minlp.PottsModel

@[expose] public section

/-!
# Potts elimination for an objective carrier

Orient the polynomial in the carrier row before applying the gauge test.
The row can be one-sided. The witness attains its objective-facing endpoint
independently of any bounds on the carrier variable.
-/

noncomputable section
namespace Minlp.Potts.Model

variable {V L : Type*} [Fintype V] [Fintype L] (m : Model V L)

/-- Polynomial for minimizing `c t` when the endpoint of `P(b) + a t` is `s`. -/
def carrierObjective (a c s : ℝ) : Model V L where
  c := c * a * (s - m.c)
  linear := fun i j => -(c * a) * m.linear i j
  diagonal := fun i j k => -(c * a) * m.diagonal i j k
  edges := m.edges
  pair := fun e j k => -(c * a) * m.pair e j k

theorem carrier_polynomial (a c s : ℝ) (b : V → L → ℝ) :
    (m.carrierObjective a c s).polynomial b = c * a * (s - m.polynomial b) := by
  simp only [polynomial, carrierObjective, mul_assoc, ← Finset.mul_sum, ← mul_add]
  ring

/-- Attainment needs only a minimizer of the transformed objective. The
row need not be bounded at the opposite end. -/
theorem carrier_minimum {X : Type*} (P : X → ℝ) (ok : X → Prop)
    {a c s : ℝ} (ha : a ^ 2 = 1) (hc : c ^ 2 = 1)
    {row : Set ℝ} (hs : s ∈ row)
    (side : ∀ r ∈ row, (0 < c*a → s ≤ r) ∧ (c*a < 0 → r ≤ s))
    {b : X} {val : ℝ} (hv : c * a * (s - P b) = val)
    (hmin : ∀ b', ok b' → val ≤ c * a * (s - P b')) :
    c * (c * val) = val ∧ P b + a * (c * val) = s ∧ P b + a * (c * val) ∈ row ∧
      ∀ b' t, ok b' → P b' + a * t ∈ row → val ≤ c * t := by
  have endpoint : P b + a * (c * val) = s := by
    rw [← hv, ← mul_assoc a c, mul_comm a c, ← mul_assoc, ← sq, mul_pow, hc, ha]
    ring
  refine ⟨by rw [← mul_assoc, ← sq, hc, one_mul], endpoint, endpoint.symm ▸ hs, ?_⟩
  intro b' t hb' hr
  exact (hmin b' hb').trans (carrier_floor a c _ s t ha hc (side _ hr)).1

variable [DecidableEq V] [DecidableEq L] [Nonempty L]

/-- After the sign change, the same elimination and traceback give a lower
bound for every one-hot point in the row and an attaining pair for the row.
The carrier value must still pass any separate variable bounds. -/
theorem solve_carrier (a c s : ℝ) (ha : a ^ 2 = 1) (hc : c ^ 2 = 1)
    (row : Set ℝ) (hs : s ∈ row)
    (side : ∀ r ∈ row, (0 < c*a → s ≤ r) ∧ (c*a < 0 → r ≤ s))
    (z o : L) {q : Bool} (h : (m.carrierObjective a c s).Permitted z o q)
    (ht : ∀ e ∈ m.edges, Recognized z o ((m.carrierObjective a c s).pair e))
    (vs : List V) (order : ∀ i, i ∈ vs) (seed : V → L) :
    let F := (m.carrierObjective a c s).factors z o h
    let b := encode (traceback vs F seed)
    let val := score (eliminate vs F) seed
    OneHot b ∧ c * (c * val) = val ∧ m.polynomial b + a * (c * val) = s ∧
      m.polynomial b + a * (c * val) ∈ row ∧
      ∀ b' t, OneHot b' → m.polynomial b' + a * t ∈ row → val ≤ c * t := by
  intro F b val
  obtain ⟨hb, heq, hmin⟩ := (m.carrierObjective a c s).solve z o h ht vs order seed
  have hv : c * a * (s - m.polynomial b) = val :=
    (m.carrier_polynomial a c s b).symm.trans heq
  refine ⟨hb, carrier_minimum m.polynomial OneHot ha hc hs side hv ?_⟩
  exact fun b' hb' => (hmin b' hb').trans_eq (m.carrier_polynomial a c s b')

end Minlp.Potts.Model
