module

public import Minlp.FanBranchDefs
public import Mathlib.RingTheory.MvPolynomial.Homogeneous
public import Mathlib.Algebra.Polynomial.Roots
public import Mathlib.Algebra.CharZero.Infinite
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# The two dehomogenized restrictions in the fan obstruction

With a first or last coordinate fixed at one, collect terms by the power of
the opposite coordinate. The remaining two-variable coefficients have bounded
total degree. The restrictions agree on the pure middle monomial, and their
endpoint-plane coefficients appear in opposite orders.
-/

open Polynomial
noncomputable section
namespace Minlp.Fan

variable {g : MvPolynomial (Fin 5) ℝ} {d : ℕ}

private lemma degree_five (e : Fin 5 →₀ ℕ) :
    (e.sum fun _ n => n) = e 0 + e 1 + e 2 + e 3 + e 4 := by
  rw [Finsupp.sum_fintype _ _ (fun _ => rfl)]
  simp [Fin.sum_univ_succ, add_assoc]

private lemma bound (h : g.totalDegree ≤ d) {e : Fin 5 →₀ ℕ} (he : e ∈ g.support) :
    e 0 + e 1 + e 2 + e 3 + e 4 ≤ d :=
  (degree_five e).symm.trans_le ((MvPolynomial.le_totalDegree he).trans h)

def slice (g : MvPolynomial (Fin 5) ℝ) (rev : Bool) (t u : ℝ) : ℝ[X] :=
  ∑ e ∈ g.support, monomial (if rev then e 0 else e 4)
    (g.coeff e * 0^(if rev then e 1 else e 3) * t^(e 2) * u^(if rev then e 3 else e 1))

theorem slice_eval (g : MvPolynomial (Fin 5) ℝ) (t u z : ℝ) :
    (slice g false t u).eval z = MvPolynomial.eval ![1,u,t,0,z] g := by
  rw [slice, eval_finsetSum, MvPolynomial.eval_eq']
  apply Finset.sum_congr rfl
  intro e _
  simp [eval_monomial, Fin.prod_univ_succ]
  ring

theorem slice_eval_rev (g : MvPolynomial (Fin 5) ℝ) (t u z : ℝ) :
    (slice g true t u).eval z = MvPolynomial.eval ![z,0,t,u,1] g := by
  rw [slice, eval_finsetSum, MvPolynomial.eval_eq']
  apply Finset.sum_congr rfl
  intro e _
  simp [eval_monomial, Fin.prod_univ_succ]
  ring

private lemma bideg_term {m n : ℕ} (h : m+n ≤ d) (c : ℝ) :
    Bideg d (fun t u => c * t^m * u^n) := by
  refine ⟨fun i j => if m=i then (if n=j then c else 0) else 0, fun t u => ?_⟩
  have hm : m ∈ Finset.range (d+1) := Finset.mem_range.mpr (by omega)
  have hn : n ∈ Finset.range (d+1-m) := Finset.mem_range.mpr (by omega)
  rw [Finset.sum_eq_single_of_mem m hm]
  · simp [ite_mul, hn]
  intro i _ hi
  simp [Ne.symm hi]

private lemma bideg_sum {α : Type*} (s : Finset α) (f : α → ℝ → ℝ → ℝ)
    (h : ∀ a ∈ s, Bideg d (f a)) : Bideg d (fun t u => ∑ a ∈ s, f a t u) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ _ => 0, by simp⟩
  | @insert a s ha ih =>
    obtain ⟨p,hp⟩ := h a (Finset.mem_insert_self _ _)
    obtain ⟨q,hq⟩ := ih fun i hi => h i (Finset.mem_insert_of_mem hi)
    refine ⟨fun i j => p i j + q i j, fun t u => ?_⟩
    simp only [Finset.sum_insert ha, hp, hq, add_mul, Finset.sum_add_distrib]

theorem slice_bideg (h : g.totalDegree ≤ d) (rev : Bool) (k : ℕ) :
    Bideg (d-k) (fun t u => (slice g rev t u).coeff k) := by
  simp only [slice, finsetSum_coeff, coeff_monomial]
  apply bideg_sum
  intro e he
  by_cases hk : (if rev then e 0 else e 4) = k
  · simp only [ite_eq_left hk]
    have := bound h he
    apply bideg_term
    cases rev <;> simp only [Bool.false_eq_true, ↓reduceIte] at hk ⊢ <;> omega
  simp only [ite_eq_right hk]
  exact ⟨fun _ _ => 0, by simp⟩

theorem slice_natDegree (h : g.totalDegree ≤ d) (rev : Bool) (t u : ℝ) :
    (slice g rev t u).natDegree ≤ d := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro k hk
  rw [slice, finsetSum_coeff]
  refine Finset.sum_eq_zero fun e he => ?_
  have := bound h he
  exact coeff_monomial.trans (ite_eq_right (by split <;> omega))


/-- On the endpoint plane an exponent k of the last variable leaves
exactly d-k for the first variable. -/
theorem slice_reverse (h : g.IsHomogeneous d) {k : ℕ} (hk : k ≤ d) :
    (slice g false 0 0).coeff k = (slice g true 0 0).coeff (d-k) := by
  simp only [slice, finsetSum_coeff, coeff_monomial, Bool.false_eq_true, ↓reduceIte]
  apply Finset.sum_congr rfl
  intro e he
  have hd : d = e 0 + e 1 + e 2 + e 3 + e 4 :=
    (h.degree_eq_sum_deg_support he).trans (degree_five e)
  by_cases h1 : e 1 = 0
  · by_cases h2 : e 2 = 0
    · by_cases h3 : e 3 = 0
      · have ha : e 4 = k ↔ e 0 = d-k := by omega
        simp [h1, h2, h3, ha]
      simp [zero_pow h3]
    simp [zero_pow h2]
  simp [zero_pow h1]

private def middle (g : MvPolynomial (Fin 5) ℝ) (rev : Bool) : ℝ[X] :=
  ∑ e ∈ g.support, monomial (e 2)
    (if (if rev then e 0 else e 4) = 0 then g.coeff e * 0^(e 1) * 0^(e 3) else 0)

private lemma middle_eval (rev : Bool) (t : ℝ) :
    (middle g rev).eval t = (slice g rev t 0).coeff 0 := by
  rw [middle, eval_finsetSum, slice, finsetSum_coeff]
  apply Finset.sum_congr rfl
  intro e _
  rw [eval_monomial, coeff_monomial]
  cases rev <;> simp [mul_comm, mul_left_comm]

private lemma middle_eq (h : g.totalDegree ≤ d) :
    (middle g false).coeff d = (middle g true).coeff d := by
  simp only [middle, finsetSum_coeff, coeff_monomial, Bool.false_eq_true, ↓reduceIte]
  apply Finset.sum_congr rfl
  intro e he
  by_cases h2 : e 2 = d
  · have hd := bound h he
    have h0 : e 0 = 0 := by omega
    have h4 : e 4 = 0 := by omega
    simp [h0,h4]
  simp [h2]

private lemma middle_coeff (hd : 0 < d) (rev : Bool) {a : ℝ}
    (hf : ∀ t : ℝ, (slice g rev t 0).coeff 0 = a * (1 + t^d)) :
    (middle g rev).coeff d = a := by
  have he : middle g rev = C a * (1 + X^d) := by
    apply Polynomial.funext
    intro t
    simp [middle_eval, hf]
  rw [he, coeff_C_mul, coeff_add, coeff_one, coeff_X_pow]
  simp [hd.ne']

/-- The leading middle coefficient is common to the restrictions. -/
theorem slice_shared (h : g.totalDegree ≤ d) {a b : ℝ}
    (h₁ : ∀ t : ℝ, (slice g false t 0).coeff 0 = a * (1 + t^d))
    (h₂ : ∀ t : ℝ, (slice g true t 0).coeff 0 = b * (1 + t^d))
    (hd : 0 < d) : a = b :=
  (middle_coeff hd false h₁).symm.trans ((middle_eq h).trans (middle_coeff hd true h₂))

end Minlp.Fan
