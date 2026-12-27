module

public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Polynomial
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Algebra.Polynomial.Roots
public import Mathlib.Order.Interval.Set.Infinite
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Linear independence of radicals on a positive branch

For the algebraic observation in `signed-star-hulls/details.tex`, work
directly on positive real inputs. Differentiate a polynomial relation,
clear the common denominator, and eliminate a term. Distinct logarithmic
derivatives keep every other coefficient nonzero. This argument makes
no divisions at a point where a coefficient might vanish.
-/

namespace Minlp.StarIndependence
open Finset Polynomial Filter
open scoped Topology

variable {I : Type*} {d : ℕ}

/-- The polynomial identity for a radical and its derivative holds even
at zeros of either factor. -/
private theorem radical_deriv (hd : 0 < d) (U : ℝ[X]) (f : ℝ → ℝ)
    (h : ∀ x, 0 < x → f x ^ d = U.eval x) {x : ℝ} (hx : 0 < x)
    (hf : DifferentiableAt ℝ f x) :
    U.derivative.eval x * f x = d * U.eval x * deriv f x := by
  have e : (fun y => f y ^ d) =ᶠ[𝓝 x] (fun y => U.eval y) :=
    (eventually_gt_nhds hx).mono fun y hy => h y hy
  have eq := ((U.hasDerivAt x).congr_of_eventuallyEq e).unique (hf.hasDerivAt.fun_pow d)
  rw [eq,← h x hx]
  calc
    _ = d * (f x ^ (d-1) * f x) * deriv f x := by ring
    _ = _ := by rw [← pow_succ,Nat.sub_add_cancel hd]

private theorem zero_deriv_sum (s : Finset I) (f : I → ℝ → ℝ)
    (rel : ∀ x, 0 < x → ∑ i ∈ s, f i x = 0) {x : ℝ} (hx : 0 < x)
    (hf : ∀ i, DifferentiableAt ℝ (f i) x) :
    ∑ i ∈ s, deriv (f i) x = 0 := by
  have e : (fun y => ∑ i ∈ s, f i y) =ᶠ[𝓝 x] (fun _ => (0 : ℝ)) :=
    (eventually_gt_nhds hx).mono fun y hy => rel y hy
  exact (HasDerivAt.fun_sum fun i _ => (hf i).hasDerivAt).unique
    ((hasDerivAt_const x (0 : ℝ)).congr_of_eventuallyEq e)

private theorem no_relation (hd : 0 < d) (P : I → ℝ[X]) (hP : ∀ i, P i ≠ 0)
    (g : I → ℝ → ℝ) (hg : ∀ i x, 0 < x → DifferentiableAt ℝ (g i) x)
    (hp : ∀ i x, 0 < x → g i x ^ d = (P i).eval x)
    (sep : ∀ i j, i ≠ j → ∀ p q : ℝ[X], p ≠ 0 → q ≠ 0 →
      derivative (p^d * P i) * (q^d * P j) ≠ (p^d * P i) * derivative (q^d * P j))
    (s : Finset I) (p : I → ℝ[X]) (hn : ∀ i ∈ s, p i ≠ 0)
    (rel : ∀ x, 0 < x → ∑ i ∈ s, (p i).eval x * g i x = 0) : s = ∅ := by
  classical
  induction s using Finset.induction_on generalizing p with
  | empty => rfl
  | @insert i s hi ih =>
    let T := insert i s
    let f (j : I) (x : ℝ) := (p j).eval x * g j x
    let U (j : I) := p j ^ d * P j
    have nz (j) (hj : j ∈ T) : U j ≠ 0 :=
      mul_ne_zero (pow_ne_zero _ (hn j hj)) (hP j)
    have pw (j x) (hx : 0 < x) : f j x ^ d = (U j).eval x := by
      simp only [f,U,mul_pow,hp j x hx,eval_mul,eval_pow]
    let M (j : I) := ∏ k ∈ T.erase j, U k
    let q (j : I) :=
      M j * ((U j).derivative * U i - U j * (U i).derivative) * p j
    have nonzero (j) (hj : j ∈ s) : q j ≠ 0 := by
      have hj' : j ∈ T := mem_insert_of_mem hj
      have hji : j ≠ i := by rintro rfl; exact hi hj
      have nM : M j ≠ 0 := prod_ne_zero_iff.mpr fun k hk => nz k (mem_of_mem_erase hk)
      exact mul_ne_zero (mul_ne_zero nM (sub_ne_zero.mpr
        (sep j i hji (p j) (p i) (hn j hj') (hn i (mem_insert_self _ _))))) (hn j hj')
    have shorter (x : ℝ) (hx : 0 < x) : ∑ j ∈ s, (q j).eval x * g j x = 0 := by
      have diff (j) : DifferentiableAt ℝ (f j) x :=
        ((p j).hasDerivAt x).differentiableAt.mul (hg j x hx)
      have drel := zero_deriv_sum T f rel hx diff
      let D := ∏ j ∈ T, U j
      have term (j) (hj : j ∈ T) :
          (q j).eval x * g j x = D.eval x *
            (d * (U i).eval x * deriv (f j) x - (U i).derivative.eval x * f j x) := by
        have all : D = U j * M j := (mul_prod_erase T U hj).symm
        rw [all]
        change (M j * ((U j).derivative * U i - U j * (U i).derivative) * p j).eval x *
          g j x = _
        simp only [eval_mul,eval_sub]
        rw [mul_assoc _ ((p j).eval x) (g j x)]
        change _ * f j x = _
        linear_combination (M j).eval x * (U i).eval x *
          (radical_deriv hd (U j) (f j) (pw j) hx (diff j))
      have qi : q i = 0 := by simp [q,mul_comm]
      have all : ∑ j ∈ T, (q j).eval x * g j x = 0 := by
        rw [sum_congr rfl term,← mul_sum,sum_sub_distrib,← mul_sum,← mul_sum,drel]
        have z : ∑ j ∈ T, f j x = 0 := rel x hx
        rw [z,mul_zero,mul_zero,sub_zero,mul_zero]
      simpa only [T,sum_insert hi,qi,eval_zero,zero_mul,zero_add] using all
    have empty := ih q nonzero shorter
    exfalso
    apply nz i (mem_insert_self _ _)
    apply eq_zero_of_infinite_isRoot
    apply (Set.Ioi_infinite (0 : ℝ)).mono
    intro x hx
    have z : f i x = 0 := by simpa [empty,f] using rel x hx
    change (U i).eval x = 0
    rw [← pw i x hx,z,zero_pow hd.ne']

/-- A family of differentiable radicals is linearly independent over the
polynomial ring if no two polynomial multiples have the same logarithmic
derivative after taking dth powers. -/
theorem independent [Fintype I] (hd : 0 < d) (P : I → ℝ[X]) (hP : ∀ i, P i ≠ 0)
    (g : I → ℝ → ℝ) (hg : ∀ i x, 0 < x → DifferentiableAt ℝ (g i) x)
    (pow : ∀ i x, 0 < x → g i x ^ d = (P i).eval x)
    (sep : ∀ i j, i ≠ j → ∀ p q : ℝ[X], p ≠ 0 → q ≠ 0 →
      derivative (p^d * P i) * (q^d * P j) ≠ (p^d * P i) * derivative (q^d * P j))
    (p : I → ℝ[X]) (rel : ∀ x, 0 < x → ∑ i, (p i).eval x * g i x = 0) :
    ∀ i, p i = 0 := by
  classical
  let s := univ.filter (fun i => p i ≠ 0)
  have h : s = ∅ := by
    apply no_relation hd P hP g hg pow sep s p (fun i hi => (mem_filter.mp hi).2)
    intro x hx
    refine Eq.trans (sum_subset (filter_subset _ _) ?_) (rel x hx)
    intro i hi he
    have z : p i = 0 := by_contra fun h => he (mem_filter.mpr ⟨hi,h⟩)
    simp [z]
  intro i
  by_contra hi
  have hs : i ∈ s := mem_filter.mpr ⟨mem_univ _,hi⟩
  simp [h] at hs

end Minlp.StarIndependence
