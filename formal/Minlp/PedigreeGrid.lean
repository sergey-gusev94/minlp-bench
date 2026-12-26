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

/-- Proposition `pedigree-grid:certificate`. A lower grid index would put
the competing point strictly below the valid lower bound. The theorem
works for any choice of integer coefficients, including either tie rule. -/
theorem certificate (hr : Binary r) (hx : Binary x) (hq : 0 < q)
    (bound : L ≤ value c m x)
    (gap : value c m r - L + delta q m k < 1 / (q : ℝ)) :
    coeff k ⬝ᵥ r ≤ coeff k ⬝ᵥ x ∧ value c m r - delta q m k ≤ value c m x := by
  have hstep : 0 < 1 / (q : ℝ) := by positivity
  obtain ⟨lo,hi⟩ := abs_le.mp (difference hr hx c m q k)
  have order : coeff k ⬝ᵥ r ≤ coeff k ⬝ᵥ x := by
    obtain ⟨a,ha⟩ := integral_load (coeff k) hr (fun i => ⟨k i, rfl⟩)
    obtain ⟨b,hb⟩ := integral_load (coeff k) hx (fun i => ⟨k i, rfl⟩)
    rw [ha,hb] at hi ⊢
    by_contra! h
    have hba : b < a := by exact_mod_cast h
    have sep : (b : ℝ) + 1 ≤ a := by exact_mod_cast (show b+1 ≤ a by omega)
    linarith only [hi, bound, gap, mul_le_mul_of_nonneg_left sep hstep.le]
  exact ⟨order, by linarith only [lo, mul_nonneg hstep.le (sub_nonneg.mpr order)]⟩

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
