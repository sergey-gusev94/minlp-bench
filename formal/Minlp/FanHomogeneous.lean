module

public import Mathlib.RingTheory.MvPolynomial.Homogeneous
public import Mathlib.Basic.Real.Basic
public import Mathlib.Order.Interval.Set.Infinite

@[expose] public section

/-!
# Homogeneous summands of a real polynomial sum of squares

In the fan obstruction of `resource-rank-product-hulls`, the lowest and
highest degrees occurring among the summands must both be half the degree
of the target. At either extreme, the corresponding part of the target
is a sum of squares of the extreme homogeneous components.
-/

open MvPolynomial Finset
namespace Minlp.Fan

variable {σ ι : Type*}

private theorem square_component (p : MvPolynomial σ ℝ) (k : ℕ)
    (hk : ∀ x ∈ p.support, ∀ y ∈ p.support, x.degree + y.degree = 2*k →
      x.degree = k ∧ y.degree = k) :
    homogeneousComponent (2*k) (p^2) = (homogeneousComponent k p)^2 := by
  classical
  ext1 m
  rw [coeff_homogeneousComponent, sq, sq]
  split
  next hm =>
    rw [coeff_mul, coeff_mul]
    refine sum_congr rfl fun ⟨x,y⟩ hxy => ?_
    rw [coeff_homogeneousComponent, coeff_homogeneousComponent]
    by_cases hx : p.coeff x = 0
    · simp [hx]
    by_cases hy : p.coeff y = 0
    · simp [hy]
    have hd : x.degree + y.degree = 2*k := by
      rw [← map_add, show x + y = m from mem_antidiagonal.mp hxy, hm]
    obtain ⟨ha,hb⟩ := hk x (mem_support_iff.mpr hx) y (mem_support_iff.mpr hy) hd
    simp [ha,hb]
  next hm =>
    have hp := homogeneousComponent_isHomogeneous k p
    exact ((hp.mul hp).coeff_eq_zero (by rwa [← two_mul])).symm

/-- If a finite sum of squares is homogeneous of degree `2*d`, then every
summand is the square of a homogeneous polynomial of degree `d`. -/
theorem homogeneous_of_sos [Fintype ι] (f : ι → MvPolynomial σ ℝ) (d : ℕ)
    (h : (∑ i, f i ^ 2).IsHomogeneous (2*d)) : ∀ i, (f i).IsHomogeneous d := by
  classical
  let S := univ.biUnion fun i => (f i).support.image Finsupp.degree
  have mem (i : ι) (m) (hm : m ∈ (f i).support) : m.degree ∈ S :=
    mem_biUnion.mpr ⟨i,mem_univ _,mem_image_of_mem _ hm⟩
  have extreme (k : ℕ) (hk : k ∈ S)
      (he : (∀ j ∈ S, k ≤ j) ∨ (∀ j ∈ S, j ≤ k)) : k = d := by
    by_contra hne
    have zero : ∑ i, (homogeneousComponent k (f i))^2 = 0 := by
      have eq : homogeneousComponent (2*k) (∑ i, f i ^ 2) = 0 := by
        rw [homogeneousComponent_of_mem h, ite_eq_right (by omega)]
      rw [map_sum] at eq
      refine Eq.trans (sum_congr rfl fun i _ => (square_component (f i) k ?_).symm) eq
      intro x hx y hy hxy
      rcases he with hmin | hmax
      · have := hmin _ (mem i x hx)
        have := hmin _ (mem i y hy)
        omega
      · have := hmax _ (mem i x hx)
        have := hmax _ (mem i y hy)
        omega
    obtain ⟨i,_,hi⟩ := mem_biUnion.mp hk
    obtain ⟨m,hm,hdeg⟩ := mem_image.mp hi
    have hz : homogeneousComponent k (f i) = 0 := by
      apply (homogeneousComponent_isHomogeneous k (f i)).funext (isHomogeneous_zero σ ℝ k)
      intro x
      have hx := congrArg (eval x) zero
      rw [map_sum, map_zero] at hx
      simp only [map_pow] at hx
      rw [map_zero, ← sq_eq_zero_iff]
      exact (sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg _)).mp hx i (mem_univ _)
    exact (mem_support_iff.mp hm) (by
      simpa [coeff_homogeneousComponent, hdeg] using congrArg (fun p : MvPolynomial σ ℝ => p.coeff m) hz)
  intro i m hm
  rw [Pi.one_def, ← Finsupp.degree_eq_weight_one]
  have hs := mem i m (mem_support_iff.mpr hm)
  have hn : S.Nonempty := ⟨_,hs⟩
  have hl := extreme _ (S.min'_mem hn) (Or.inl fun j hj => S.min'_le j hj)
  have hu := extreme _ (S.max'_mem hn) (Or.inr fun j hj => S.le_max' j hj)
  exact le_antisymm ((S.le_max' _ hs).trans_eq hu) (hl.symm.trans_le (S.min'_le _ hs))

end Minlp.Fan
