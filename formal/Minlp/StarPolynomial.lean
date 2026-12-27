module

public import Minlp.StarBranchDefs
public import Mathlib.RingTheory.MvPolynomial.Homogeneous
public import Mathlib.Topology.Algebra.MvPolynomial
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Restrictions of a homogeneous polynomial to the four-leaf star

The first chart sets a = 1 and c = 0 and collects powers of e. The second
sets r = 1 and b = 0 and collects powers of a. Homogeneity extends the
constant-coefficient identities to both coordinate subspaces. Continuity
handles points where the normalizing coordinate vanishes.
-/

open Polynomial Set
noncomputable section
namespace Minlp.StarForm

variable {g : MvPolynomial (Fin 6) ℝ} {d : ℕ}

private lemma degree_six (e : Fin 6 →₀ ℕ) :
    (e.sum fun _ n => n) = e 0 + e 1 + e 2 + e 3 + e 4 + e 5 := by
  rw [Finsupp.sum_fintype _ _ (fun _ => rfl)]
  simp [Fin.sum_univ_succ, add_assoc]

private lemma bound (h : g.totalDegree ≤ d) {e : Fin 6 →₀ ℕ} (he : e ∈ g.support) :
    e 0 + e 1 + e 2 + e 3 + e 4 + e 5 ≤ d :=
  (degree_six e).symm.trans_le ((MvPolynomial.le_totalDegree he).trans h)

def slice (g : MvPolynomial (Fin 6) ℝ) (rev : Bool) (t u v : ℝ) : ℝ[X] :=
  ∑ e ∈ g.support, monomial (if rev then e 2 else e 5)
    (g.coeff e * 0^(if rev then e 3 else e 4) * t^(if rev then e 5 else e 1) *
      u^(if rev then e 4 else e 0) * v^(if rev then e 1 else e 3))

theorem slice_eval (g : MvPolynomial (Fin 6) ℝ) (t u v z : ℝ) :
    (slice g false t u v).eval z = MvPolynomial.eval ![u,t,1,v,0,z] g := by
  rw [slice, eval_finsetSum, MvPolynomial.eval_eq']
  apply Finset.sum_congr rfl
  intro e _
  simp [eval_monomial, Fin.prod_univ_succ]
  ring

theorem slice_eval_rev (g : MvPolynomial (Fin 6) ℝ) (t u v z : ℝ) :
    (slice g true t u v).eval z = MvPolynomial.eval ![1,v,z,0,u,t] g := by
  rw [slice, eval_finsetSum, MvPolynomial.eval_eq']
  apply Finset.sum_congr rfl
  intro e _
  simp [eval_monomial, Fin.prod_univ_succ]
  ring

private lemma trideg_term {m n p : ℕ} (h : m+n+p ≤ d) (c : ℝ) :
    Trideg d (fun t u v => c * t^m * u^n * v^p) := by
  refine ⟨fun i j k => if m=i ∧ n=j ∧ p=k then c else 0, fun t u v => ?_⟩
  have hm : m ∈ Finset.range (d+1) := Finset.mem_range.mpr (by omega)
  have hn : n ∈ Finset.range (d+1-m) := Finset.mem_range.mpr (by omega)
  have hp : p ∈ Finset.range (d+1-m-n) := Finset.mem_range.mpr (by omega)
  rw [Finset.sum_eq_single_of_mem m hm]
  · rw [Finset.sum_eq_single_of_mem n hn]
    · simp [ite_mul, hp]
    intro j _ hj
    simp [Ne.symm hj]
  intro i _ hi
  simp [Ne.symm hi]

private lemma trideg_sum {α : Type*} (s : Finset α) (f : α → ℝ → ℝ → ℝ → ℝ)
    (h : ∀ a ∈ s, Trideg d (f a)) : Trideg d (fun t u v => ∑ a ∈ s, f a t u v) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ _ _ => 0, by simp⟩
  | @insert a s ha ih =>
    obtain ⟨p,hp⟩ := h a (Finset.mem_insert_self _ _)
    obtain ⟨q,hq⟩ := ih fun i hi => h i (Finset.mem_insert_of_mem hi)
    refine ⟨fun i j k => p i j k + q i j k, fun t u v => ?_⟩
    simp only [Finset.sum_insert ha, hp, hq, add_mul, Finset.sum_add_distrib]

theorem slice_trideg (h : g.totalDegree ≤ d) (rev : Bool) (k : ℕ) :
    Trideg (d-k) (fun t u v => (slice g rev t u v).coeff k) := by
  simp only [slice, finsetSum_coeff, coeff_monomial]
  apply trideg_sum
  intro e he
  by_cases hk : (if rev then e 2 else e 5) = k
  · simp only [ite_eq_left hk]
    have := bound h he
    apply trideg_term
    cases rev <;> simp only [Bool.false_eq_true, ↓reduceIte] at hk ⊢ <;> omega
  simp only [ite_eq_right hk]
  exact ⟨fun _ _ _ => 0, by simp⟩

/-- On the plane of the first and last leaf, the top coefficient is the
value on the last axis. -/
theorem slice_top (h : g.IsHomogeneous d) :
    (slice g false 0 0 0).coeff d = MvPolynomial.eval ![0,0,0,0,0,1] g := by
  rw [slice, finsetSum_coeff, MvPolynomial.eval_eq']
  apply Finset.sum_congr rfl
  intro e he
  have hd : d = e 0 + e 1 + e 2 + e 3 + e 4 + e 5 :=
    (h.degree_eq_sum_deg_support he).trans (degree_six e)
  by_cases h5 : e 5 = d
  · have he0 : e 0 = 0 := by omega
    have he1 : e 1 = 0 := by omega
    have he2 : e 2 = 0 := by omega
    have he3 : e 3 = 0 := by omega
    have he4 : e 4 = 0 := by omega
    simp [Fin.prod_univ_succ, h5, he0, he1, he2, he3, he4]
  simp [coeff_monomial, Fin.prod_univ_succ, h5, ← pow_add, ← add_assoc]
  right; omega

private lemma scaled (h : g.IsHomogeneous d) (a : ℝ) (x : Fin 6 → ℝ) :
    MvPolynomial.eval (a • x) g = a^d * MvPolynomial.eval x g := by
  rw [MvPolynomial.eval_eq', MvPolynomial.eval_eq', Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e he
  have hd : d = ∑ i, e i := (h.degree_eq_sum_deg_support he).trans
    (Finsupp.sum_fintype e (fun _ n => n) fun _ => rfl)
  simp only [Pi.smul_apply, smul_eq_mul, mul_pow, Finset.prod_mul_distrib,
    Finset.prod_pow_eq_pow_sum, hd]
  ring

private lemma extend_zero {f p : ℝ → ℝ} (hf : Continuous f) (hp : Continuous p)
    (h : ∀ x ≠ 0, f x = p x) (x : ℝ) : f x = p x :=
  closure_minimal (s := ({0} : Set ℝ)ᶜ) (fun x hx => h x hx)
    (isClosed_eq hf hp) (dense_compl_singleton (0:ℝ) x)

theorem lift_first (h : g.IsHomogeneous d) {α β : ℝ}
    (he : ∀ t u v : ℝ, (slice g false t u v).coeff 0 =
      α * (1 + (t^d-u^d)/2) + β * (v^d + (t^d - 3*u^d)/2))
    (r s a b : ℝ) : MvPolynomial.eval ![r,s,a,b,0,0] g =
      α * (a^d + (s^d-r^d)/2) + β * (b^d + (s^d-3*r^d)/2) := by
  refine extend_zero (f := fun x => MvPolynomial.eval ![r,s,x,b,0,0] g)
    (p := fun x => α * (x^d + (s^d-r^d)/2) + β * (b^d + (s^d-3*r^d)/2))
    (g.continuous_eval.comp ?_) (by fun_prop) ?_ a
  · apply continuous_pi
    intro i
    fin_cases i <;> simp <;> fun_prop
  intro x hx
  have hvec : ![r,s,x,b,0,0] = x • ![r/x,s/x,1,b/x,0,0] := by
    ext i
    fin_cases i <;> simp <;> field_simp
  rw [hvec, scaled h, ← slice_eval, ← coeff_zero_eq_eval_zero, he, div_pow, div_pow, div_pow]
  field_simp

theorem lift_second (h : g.IsHomogeneous d) {γ θ : ℝ}
    (he : ∀ t u v : ℝ, (slice g true t u v).coeff 0 =
      γ * (u^d + (2-v^d)/2) + θ * (t^d + (4-v^d)/2))
    (r s c e : ℝ) : MvPolynomial.eval ![r,s,0,0,c,e] g =
      γ * (c^d + (2*r^d-s^d)/2) + θ * (e^d + (4*r^d-s^d)/2) := by
  refine extend_zero (f := fun x => MvPolynomial.eval ![x,s,0,0,c,e] g)
    (p := fun x => γ * (c^d + (2*x^d-s^d)/2) + θ * (e^d + (4*x^d-s^d)/2))
    (g.continuous_eval.comp ?_) (by fun_prop) ?_ r
  · apply continuous_pi
    intro i
    fin_cases i <;> simp <;> fun_prop
  intro x hx
  have hvec : ![x,s,0,0,c,e] = x • ![1,s/x,0,0,c/x,e/x] := by
    ext i
    fin_cases i <;> simp <;> field_simp
  rw [hvec, scaled h, ← slice_eval_rev, ← coeff_zero_eq_eval_zero, he, div_pow, div_pow, div_pow]
  field_simp

end Minlp.StarForm
