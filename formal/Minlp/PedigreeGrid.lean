module

public import Minlp.Pedigree
public import Mathlib.Algebra.Order.Round

@[expose] public section

/-!
# Objective-grid certificates for pedigree selection

See `report/topics/pedigree-grid/method.tex`. The index type contains just
the selectable coordinates. Coordinates fixed to zero contribute nothing
to either the objective or its difference between two exact selections.
-/

noncomputable section
namespace Minlp.Pedigree.ObjectiveGrid
open Matrix Finset

variable {ι : Type*}

def nearest (q : ℕ) (m : ι → ℝ) (i : ι) : ℤ := round (q * m i)

def coeff (k : ι → ℤ) (i : ι) : ℝ := k i

def residual (q : ℕ) (m : ι → ℝ) (k : ι → ℤ) : ι → ℝ :=
  m - (1 / q : ℝ) • coeff k

variable [Fintype ι]

def delta (q : ℕ) (m : ι → ℝ) (k : ι → ℤ) : ℝ :=
  ∑ i, |residual q m k i|

def value (c : ℝ) (m x : ι → ℝ) : ℝ := c + m ⬝ᵥ x

/-- Rounding each scaled cost independently minimizes the total allowance
among all integer choices on the same grid. -/
theorem nearest_min {q : ℕ} (hq : 0 < q) (m : ι → ℝ) (k : ι → ℤ) :
    delta q m (nearest q m) ≤ delta q m k := by
  have h : 0 < (q : ℝ) := by exact_mod_cast hq
  apply sum_le_sum
  intro i _
  have scale (a : ι → ℤ) : (q : ℝ) * |residual q m a i| = |↑q * m i - (a i : ℝ)| := by
    rw [← abs_of_pos h, ← abs_mul]
    simp only [residual, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, coeff, abs_of_pos h]
    congr 1
    field_simp
  rw [← mul_le_mul_iff_right₀ h, scale, scale]
  exact round_le _ _

variable {x r m : ι → ℝ} {q : ℕ} {k : ι → ℤ} {L c : ℝ}

/-- Each coordinate contributes at most one residual to a difference,
even when both objectives have nonzero rounding errors. -/
theorem difference (hr : Binary r) (hx : Binary x) (c : ℝ) (m : ι → ℝ)
    (q : ℕ) (k : ι → ℤ) :
    |value c m x - value c m r -
      1 / (q : ℝ) * (coeff k ⬝ᵥ x - coeff k ⬝ᵥ r)| ≤ delta q m k := by
  have eq : value c m x - value c m r -
      1 / (q : ℝ) * (coeff k ⬝ᵥ x - coeff k ⬝ᵥ r) =
      residual q m k ⬝ᵥ (x - r) := by
    rw [value, value, residual, sub_dotProduct, smul_dotProduct, smul_eq_mul,
      dotProduct_sub, dotProduct_sub]
    ring
  rw [eq]
  unfold dotProduct
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i _
  rw [abs_mul, Pi.sub_apply]
  rcases hx i with hi | hi <;> rcases hr i with hj | hj <;> simp [hi, hj]

/-- For a given witness, the possible loss and gain in rounding error
split the usual sum of absolute residuals. -/
def downside (e r : ι → ℝ) := e ⬝ᵥ r - ∑ i, min 0 (e i)
def upside (e r : ι → ℝ) := (∑ i, max 0 (e i)) - e ⬝ᵥ r

theorem residual_range (e : ι → ℝ) (hr : Binary r) :
    0 ≤ downside e r ∧ 0 ≤ upside e r ∧
    downside e r + upside e r = ∑ i, |e i| := by
  unfold downside upside dotProduct
  refine ⟨sub_nonneg.mpr (sum_le_sum ?_), sub_nonneg.mpr (sum_le_sum ?_), ?_⟩
  · intro i _
    rcases hr i with h|h <;> simp [h]
  · intro i _
    rcases hr i with h|h <;> simp [h]
  rw [sub_add_sub_cancel', ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rcases le_total 0 (e i) with h|h
  · rw [max_eq_right h, min_eq_left h, abs_of_nonneg h, sub_zero]
  · rw [max_eq_left h, min_eq_right h, abs_of_nonpos h, zero_sub]

/-- The directional endpoints are attained on the full binary cube.
Additional constraints can exclude either endpoint. -/
theorem residual_endpoints (e r : ι → ℝ) :
    (∃ x, Binary x ∧ e ⬝ᵥ x - e ⬝ᵥ r = -downside e r) ∧
    (∃ x, Binary x ∧ e ⬝ᵥ x - e ⬝ᵥ r = upside e r) := by
  refine ⟨⟨fun i => if e i < 0 then 1 else 0, fun i => ?_, ?_⟩,
    ⟨fun i => if 0 < e i then 1 else 0, fun i => ?_, ?_⟩⟩
  · by_cases h : e i < 0 <;> simp [h]
  · rw [downside, neg_sub, dotProduct]
    congr 1
    refine sum_congr rfl fun i _ => ?_
    split
    · next h => rw [mul_one, min_eq_right h.le]
    · next h => rw [mul_zero, min_eq_left (le_of_not_gt h)]
  · by_cases h : 0 < e i <;> simp [h]
  · rw [upside, dotProduct]
    congr 1
    refine sum_congr rfl fun i _ => ?_
    split
    · next h => rw [mul_one, max_eq_right h.le]
    · next h => rw [mul_zero, max_eq_left (le_of_not_gt h)]

/-- The upper error rules out smaller indices. Only the lower error
is needed to certify the witness against any remaining selection. -/
theorem directional (hr : Binary r) (hx : Binary x) (hq : 0 < q)
    (bound : L ≤ value c m x)
    (gap : value c m r - L + upside (residual q m k) r < 1 / (q : ℝ)) :
    coeff k ⬝ᵥ r ≤ coeff k ⬝ᵥ x ∧
      value c m r - downside (residual q m k) r ≤ value c m x := by
  have hstep : 0 < 1 / (q : ℝ) := by positivity
  have eq : value c m x - value c m r -
      1 / (q : ℝ) * (coeff k ⬝ᵥ x - coeff k ⬝ᵥ r) =
      residual q m k ⬝ᵥ x - residual q m k ⬝ᵥ r := by
    simp only [value, residual, sub_dotProduct, smul_dotProduct, smul_eq_mul]
    ring
  obtain ⟨lo,hi,_⟩ := residual_range (residual q m k) hx
  unfold downside at lo ⊢
  unfold upside at hi gap
  have order : coeff k ⬝ᵥ r ≤ coeff k ⬝ᵥ x := by
    obtain ⟨a,ha⟩ := integral_load (coeff k) hr (fun i => ⟨k i, rfl⟩)
    obtain ⟨b,hb⟩ := integral_load (coeff k) hx (fun i => ⟨k i, rfl⟩)
    rw [ha,hb] at eq ⊢
    by_contra! h
    have hba : b < a := by exact_mod_cast h
    have sep : (b : ℝ) + 1 ≤ a := by exact_mod_cast (show b+1 ≤ a by omega)
    linarith only [eq, hi, bound, gap, mul_le_mul_of_nonneg_left sep hstep.le]
  exact ⟨order, by linarith only [eq, lo, mul_nonneg hstep.le (sub_nonneg.mpr order)]⟩

/-- Proposition `pedigree-grid:certificate`. A lower grid index would put
the competing point strictly below the valid lower bound. The theorem
works for any choice of integer coefficients, including either tie rule. -/
theorem certificate (hr : Binary r) (hx : Binary x) (hq : 0 < q)
    (bound : L ≤ value c m x)
    (gap : value c m r - L + delta q m k < 1 / (q : ℝ)) :
    coeff k ⬝ᵥ r ≤ coeff k ⬝ᵥ x ∧ value c m r - delta q m k ≤ value c m x := by
  obtain ⟨lo,hi,split⟩ := residual_range (residual q m k) hr
  change _ = delta q m k at split
  have res := directional (k := k) hr hx hq bound (by linarith only [lo,split,gap])
  exact ⟨res.1, by linarith only [res.2,hi,split]⟩

/-- With the stricter one-percent test, the backend lower bound can come
from a different completed round than the checked point. Its incumbent
value and rounding error belong to that round. The search premise covers
surviving and cutoff-pruned extensions as in `Pedigree.final_check`. -/
theorem from_backend (P : (ι → ℝ) → Prop) (hr : Binary r) (hp : P r)
    {D z E g incumbent : ℝ} (he : |incumbent-z| ≤ E)
    (search : ∀ x, Binary x → P x → D ≤ value c m x ∨
      ∃ C : ℝ, incumbent ≤ C ∧ C-g ≤ value c m x)
    (hq : 0 < q)
    (margin : value c m r - min D (z-E-g) + delta q m (nearest q m) ≤
      1 / (100 * (q : ℝ))) :
    min D (z-E-g) ≤ value c m r ∧
    ∀ x, Binary x → P x → value c m r - delta q m (nearest q m) ≤ value c m x := by
  have h : 0 < (q : ℝ) := by exact_mod_cast hq
  have step : 1 / (100 * (q : ℝ)) < 1 / (q : ℝ) := by
    apply one_div_lt_one_div_of_lt h
    linarith
  refine ⟨final_check he (search r hr hp), ?_⟩
  intro x hx px
  exact (certificate hr hx hq (final_check he (search x hx px)) (margin.trans_lt step)).2

end Minlp.Pedigree.ObjectiveGrid
