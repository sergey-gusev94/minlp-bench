module

public import Minlp.AllocationProjectionSearch
public import Minlp.AllocationProjectionPaid
public import Mathlib.Analysis.Convex.Strong
public import Mathlib.Analysis.Calculus.Deriv.Basic
public import Minlp.EqualityDefect

@[expose] public section

/-!
# Stronger cuts for the allocation projection

The price gap controls a weighted sum of squared deviations even when
caps bind. This gives a direct proof of the residual correction without
differentiating through breakpoints. Summed reciprocal and capped corrections
share a quadratic form on the free coordinates of the opening vector.
-/

noncomputable section
namespace Minlp.AllocationProjection
open Finset

variable {I J : Type*} [Fintype I] [Fintype J]

section Remainders

/-- Combine the scalar gaps by completing squares. Coordinates with
zero deviation may use a zero upper mass even if their actual mass is
positive, as happens at a zero cap. -/
private theorem residual_bound (a z U q v : I → ℝ)
    (hz : ∀ i, 0 ≤ z i) (hq : ∀ i, 0 < q i)
    (hu : ∀ i, z i ≤ U i ∨ (v i = 0 ∧ 0 ≤ U i))
    (hs : 0 < ∑ i, U i * a i ^ 2 / q i) :
    (∑ i, z i * (a i * v i))^2 / (∑ i, U i * a i ^ 2 / q i) ≤
      ∑ i, z i * (q i * v i ^ 2) := by
  let S := ∑ i, U i * a i ^ 2 / q i
  let R := ∑ i, z i * (a i * v i)
  let t := R/S
  have eq : R^2/S = 2*t*R-t^2*S := by
    have : 0 < S := hs
    unfold t
    field_simp
    ring
  rw [eq]
  unfold R S
  rw [mul_sum,mul_sum,← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  have h := hq i
  rcases hu i with h'|⟨h',h₀⟩
  · field_simp
    linarith only [mul_nonneg (hz i) (sq_nonneg (q i*v i-t*a i)),
      mul_le_mul_of_nonneg_right h' (sq_nonneg (t*a i))]
  · simp only [h',mul_zero,zero_pow (by decide : 2 ≠ 0),zero_sub]
    exact neg_nonpos.mpr (by positivity)

/-- At any finite price the residual contributes a quadratic correction.
The denominator omits all zero caps and allows nonunit balance weights. -/
theorem Quads.cap_remainder (Q : Quads I) {d : ℝ} {y : I → ℝ}
    (hy : Q.feasible d y) (p : ℝ) (U : I → ℝ) (hu : ∀ i, Q.z i ≤ U i)
    (hs : 0 < ∑ i, (if 0 < Q.u i then U i else 0) * Q.a i ^ 2 / Q.q i) :
    Q.dual d p + (d-Q.supply (Q.alloc p))^2 /
      (∑ i, (if 0 < Q.u i then U i else 0) * Q.a i ^ 2 / Q.q i) ≤ Q.value y := by
  let v := fun i => y i - Q.alloc p i
  have he : d-Q.supply (Q.alloc p) = ∑ i, Q.z i * (Q.a i * v i) := by
    rw [← hy.2]
    simp only [supply,v,mul_sub,sum_sub_distrib]
  rw [he,← le_sub_iff_add_le']
  refine (residual_bound Q.a Q.z _ Q.q v Q.hz Q.hq ?_ hs).trans (Q.gap_bound hy p)
  intro i
  split
  · exact Or.inl (hu i)
  · next h =>
    have eq : Q.u i = 0 := le_antisymm (le_of_not_gt h) (Q.hu i)
    have hz : y i = 0 := le_antisymm ((hy.1.2 i).trans eq.le) (hy.1.1 i)
    have ha : Q.alloc p i = 0 :=
      le_antisymm (((Q.alloc_box p).2 i).trans eq.le) ((Q.alloc_box p).1 i)
    exact Or.inr ⟨by simp [v,hz,ha],le_rfl⟩

/-- The same clipping rule shifts the price by the linear coefficient. -/
theorem shifted_conjugate {u q : ℝ} (hu : 0 ≤ u) (hq : 0 < q) (p c : ℝ) :
    conjugate 0 u (fun x => q*x^2+c*x) p =
      (p-c)*response u q (p-c) - q*response u q (p-c)^2 := by
  rw [← conjugate_response hu hq]
  unfold conjugate
  congr 2
  funext x
  ring

/-- A scalar maximizer gives a quadratic gap by strong convexity,
including when the maximizer is an endpoint. -/
theorem strong_gap {l u m p x r : ℝ} {f : ℝ → ℝ}
    (hc : StrongConvexOn (Set.Icc l u) m f) (hx : x ∈ Set.Icc l u) (hr : r ∈ Set.Icc l u)
    (best : ∀ y ∈ Set.Icc l u, p*y-f y ≤ p*r-f r) :
    m/2*(x-r)^2 ≤ (p*r-f r) - (p*x-f x) := by
  let k := m/2*(x-r)^2
  let e := (p*r-f r) - (p*x-f x)
  change k ≤ e
  by_contra! lt
  have hn : 0 ≤ e := sub_nonneg.mpr (best x hx)
  have hk := hn.trans_lt lt
  let a := (k+e)/(2*k)
  have ha : 0 ≤ a := by unfold a; positivity
  have hb : 0 < 1-a := sub_pos.mpr ((div_lt_iff₀ (by positivity : 0 < 2*k)).mpr (by linarith))
  have he : a*k = (k+e)/2 := by unfold a; field_simp
  have comb := hc.2 hx hr hb.le ha (sub_add_cancel _ _)
  have bound := best _ (hc.1 hx hr hb.le ha (sub_add_cancel _ _))
  simp only [smul_eq_mul,Real.norm_eq_abs,sq_abs] at comb bound
  have h : (1-a)*(a*k) ≤ (1-a)*e := by
    unfold k e
    linarith only [comb,bound]
  linarith only [le_of_mul_le_mul_left h hb,he,lt]

/-- The price response of a strongly convex cost is Lipschitz, even at
the prices where the response enters or leaves a bound. -/
theorem response_lipschitz {l u m p q x y : ℝ} {f : ℝ → ℝ}
    (hc : StrongConvexOn (Set.Icc l u) m f) (hx : x ∈ Set.Icc l u) (hy : y ∈ Set.Icc l u)
    (hp : ∀ z ∈ Set.Icc l u, p*z-f z ≤ p*x-f x)
    (hq : ∀ z ∈ Set.Icc l u, q*z-f z ≤ q*y-f y) :
    m * |x-y| ≤ |p-q| := by
  by_cases h : x = y
  · simp [h]
  apply le_of_mul_le_mul_right _ (abs_pos.mpr (sub_ne_zero.mpr h))
  rw [mul_assoc,← sq,sq_abs,← abs_mul]
  linarith only [strong_gap hc hy hx hp,strong_gap hc hx hy hq,le_abs_self ((p-q)*(x-y))]

/-- Differentiation of the conjugate across all changes of active bounds.
The price response bounds the error in the secant estimate. -/
theorem conjugate_deriv {l u m p x : ℝ} {f : ℝ → ℝ} (hm : 0 < m)
    (hc : StrongConvexOn (Set.Icc l u) m f) (hf : ContinuousOn f (Set.Icc l u))
    (hx : x ∈ Set.Icc l u) (hp : ∀ z ∈ Set.Icc l u, p*z-f z ≤ p*x-f x) :
    HasDerivAt (conjugate l u f) x p := by
  rw [hasDerivAt_iff_isLittleO,Asymptotics.isLittleO_iff]
  intro c h
  refine Metric.eventually_nhds_iff.mpr ⟨m*c,mul_pos hm h,fun q hq => ?_⟩
  obtain ⟨y,hy,ey,by'⟩ := conjugate_attained (hx.1.trans hx.2) hf q
  have ex : conjugate l u f p = p*x-f x := by
    obtain ⟨z,hz,ez,bz⟩ := conjugate_attained (hx.1.trans hx.2) hf p
    exact ez.trans ((hp _ hz).antisymm (bz _ hx))
  rw [Real.dist_eq] at hq
  have he := le_of_mul_le_mul_left ((response_lipschitz hc hy hx by' hp).trans hq.le) hm
  simp only [ey,ex,smul_eq_mul,Real.norm_eq_abs]
  rw [abs_of_nonneg (by linarith only [by' x hx] :
    0 ≤ q*y-f y-(p*x-f x)-(q-p)*x)]
  have hmul := mul_le_mul_of_nonneg_right he (abs_nonneg (q-p))
  rw [← abs_mul] at hmul
  linarith only [hp y hy,(le_abs_self _).trans hmul]

theorem quadratic_deriv {u q : ℝ} (hu : 0 ≤ u) (hq : 0 < q) (p : ℝ) :
    HasDerivAt (conjugate 0 u (fun x => q*x^2)) (response u q p) p := by
  apply conjugate_deriv (m := 2*q) (by positivity) _ (by fun_prop)
    ⟨le_min hu (le_max_left _ _),min_le_left _ _⟩
  · intro x hx
    exact sub_nonneg.mp ((mul_nonneg hq.le (sq_nonneg _)).trans (response_gap hq hx))
  · rw [strongConvexOn_iff_convex]
    simp only [Real.norm_eq_abs,sq_abs,mul_div_cancel_left₀ _ (two_ne_zero' ℝ),sub_self]
    exact convexOn_const _ (convex_Icc _ _)

/-- For general strongly convex costs, q is half the modulus of strong
convexity. The interval and balance coefficient can depend on the arc. -/
theorem Block.strong_remainder (P : Block I) (q U : I → ℝ) (hq : ∀ i, 0 < q i)
    (hc : ∀ i, StrongConvexOn (Set.Icc (P.lo i) (P.cap i)) (2*q i) (P.cost i))
    (hu : ∀ i, P.mass i ≤ U i) (hs : 0 < ∑ i, U i * P.weight i ^ 2 / q i) (p : ℝ) :
    ∃ r ∈ Set.Icc P.lo P.cap,
      (∀ i, conjugate (P.lo i) (P.cap i) (P.cost i) (p*P.weight i) =
        p*P.weight i*r i - P.cost i (r i)) ∧
      ∀ y ∈ Set.Icc P.lo P.cap, P.support (P.amount y) p +
        (P.amount y - P.amount r)^2 / (∑ i, U i * P.weight i ^ 2 / q i) ≤ P.total y := by
  choose r hr he hm using fun i => conjugate_attained (P.ordered i) (P.cont i) (p*P.weight i)
  refine ⟨r,⟨fun i => (hr i).1,fun i => (hr i).2⟩,he,fun y hy => ?_⟩
  let v := fun i => y i - r i
  have eq : P.amount y - P.amount r = ∑ i, P.mass i * (P.weight i * v i) := by
    simp only [amount,v,mul_sub,sum_sub_distrib]
  rw [eq,← le_sub_iff_add_le']
  refine (residual_bound P.weight P.mass U q v P.mass_nonneg hq (fun i => Or.inl (hu i)) hs).trans ?_
  rw [total,support,amount,mul_sum,← sum_sub_distrib,← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [he]
  have h := strong_gap (hc i) (x := y i) ⟨hy.1 i,hy.2 i⟩ (hr i) (hm i)
  unfold v
  linarith only [mul_le_mul_of_nonneg_left h (P.mass_nonneg i)]

end Remainders

section Pooling

open Matrix EqualityDefect

/-- The anchor denominator r is fixed. Only the other denominator s
in the exact residual is replaced by an upper bound. -/
theorem reciprocal_residual {r s u : ℝ} (hr : 0 < r) (hs : 0 < s)
    (hu : s ≤ u) (d : ℝ) :
    2*d^2/r - d^2*s/r^2 + d^2/(r^2*u)*(s-r)^2 ≤ d^2/s := by
  have le := div_le_div_of_nonneg_left (sq_nonneg d) (mul_pos (sq_pos_of_pos hr) hs)
    (mul_le_mul_of_nonneg_left hu (sq_nonneg r))
  refine (add_le_add_right (mul_le_mul_of_nonneg_right le (sq_nonneg _)) _).trans_eq ?_
  field_simp
  ring

/-- On a face, x is the displacement of the free coordinates. A contains
only the corresponding columns of the reciprocal rows. -/
theorem pooled_reciprocal (A : J → I → ℝ) (x : I → ℝ) (d r s u : J → ℝ)
    (hr : ∀ j, 0 < r j) (hs : ∀ j, 0 < s j) (hu : ∀ j, s j ≤ u j)
    (hd : ∀ j, s j-r j = A j ⬝ᵥ x) :
    (∑ j, (2*d j^2/r j - d j^2*s j/r j^2)) +
      x ⬝ᵥ gram (fun j => d j^2/(r j^2*u j)) A *ᵥ x ≤ ∑ j, d j^2/s j := by
  rw [gram_value,← sum_add_distrib]
  refine sum_le_sum fun j _ => ?_
  rw [← hd]
  exact reciprocal_residual (hr j) (hs j) (hu j) (d j)

/-- A finite price need not balance at the anchor. Its residual e
contributes a constant and a linear term as well as the pooled square. -/
theorem pooled_caps {E : J → Type*} [∀ j, Fintype (E j)]
    (Q : ∀ j, Quads (E j)) (y U : ∀ j, E j → ℝ) (d p e S : J → ℝ)
    (A : J → I → ℝ) (x : I → ℝ)
    (hy : ∀ j, (Q j).feasible (d j) (y j)) (hu : ∀ j i, (Q j).z i ≤ U j i)
    (hs : ∀ j, 0 < S j)
    (size : ∀ j, S j = ∑ i, (if 0 < (Q j).u i then U j i else 0) *
      (Q j).a i ^ 2 / (Q j).q i)
    (res : ∀ j, d j - (Q j).supply ((Q j).alloc (p j)) = e j - A j ⬝ᵥ x) :
    (∑ j, ((Q j).dual (d j) (p j) + e j^2/S j - 2*e j*(A j ⬝ᵥ x)/S j)) +
      x ⬝ᵥ gram (fun j => 1/S j) A *ᵥ x ≤ ∑ j, (Q j).value (y j) := by
  rw [gram_value,← sum_add_distrib]
  refine sum_le_sum fun j _ => ?_
  have h := (Q j).cap_remainder (hy j) (p j) (U j) (hu j) (by rw [← size]; exact hs j)
  rw [res,← size] at h
  exact le_trans (le_of_eq (by ring)) h

/-- A certified diagonal gives a single affine correction on binary
points. Individual customers may have no positive diagonal. -/
theorem diagonal_correction [DecidableEq I] {G : Matrix I I ℝ} {δ : I → ℝ}
    (h : (G-diagonal δ).PosSemidef) (v z : I → ℝ) (hz : ∀ i, z i = 0 ∨ z i = 1) :
    (∑ i, δ i * ((1-2*v i)*z i+v i^2)) ≤ (z-v) ⬝ᵥ G *ᵥ (z-v) := by
  have hp := h.dotProduct_mulVec_nonneg (z-v)
  rw [star_trivial,sub_mulVec,dotProduct_sub] at hp
  refine le_trans (le_of_eq ?_) (sub_nonneg.mp hp)
  refine sum_congr rfl fun i _ => ?_
  rw [mulVec_diagonal,Pi.sub_apply]
  rcases hz i with e|e <;> rw [e] <;> ring

private theorem integer_secant (n k : ℤ) (x : ℝ) :
    (2*(k:ℝ)+1-2*x)*n + x^2 - k*(k+1:ℝ) ≤ ((n:ℝ)-x)^2 := by
  have h : 0 ≤ (n-k)*(n-k-1) := by
    rcases le_or_gt n k with h|h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  have hr : 0 ≤ ((n:ℝ)-k)*(n-k-1:ℝ) := by exact_mod_cast h
  linarith only [hr]

/-- Each integer direction uses a secant between consecutive integers.
The indices k can be any integers, in particular the anchor floors. -/
theorem integer_correction {G : Matrix I I ℝ} (C : J → I → ℤ) (η : J → ℝ)
    (hη : ∀ j, 0 ≤ η j) (v z : I → ℝ) (hz : ∀ i, z i = 0 ∨ z i = 1)
    (h : (G - gram η (fun j i => (C j i : ℝ))).PosSemidef) (k : J → ℤ) :
    (∑ j, let a := fun i => (C j i : ℝ)
          let ξ := a ⬝ᵥ v
          η j * ((2*(k j:ℝ)+1-2*ξ)*(a ⬝ᵥ z) + ξ^2 - k j*(k j+1:ℝ))) ≤
      (z-v) ⬝ᵥ G *ᵥ (z-v) := by
  have integral (i : I) : ∃ n : ℤ, z i = n := by
    rcases hz i with e|e
    · exact ⟨0,by simpa using e⟩
    · exact ⟨1,by simpa using e⟩
  choose n hn using integral
  have hp := h.dotProduct_mulVec_nonneg (z-v)
  rw [star_trivial,sub_mulVec,dotProduct_sub,gram_value] at hp
  refine le_trans (sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (hη j)) (sub_nonneg.mp hp)
  have eq : (fun i => (C j i : ℝ)) ⬝ᵥ z = ((∑ i, C j i*n i : ℤ) : ℝ) := by
    simp [dotProduct,hn]
  rw [dotProduct_sub,eq]
  exact integer_secant _ _ _

/-- A nonnegative diagonal can charge no coordinate which is nonzero
in a kernel vector. -/
theorem kernel_diagonal [DecidableEq I] {G : Matrix I I ℝ} {δ x : I → ℝ}
    (h : (G-diagonal δ).PosSemidef) (hd : ∀ i, 0 ≤ δ i)
    (hx : x ⬝ᵥ G *ᵥ x = 0) {i : I} (hi : x i ≠ 0) : δ i = 0 := by
  have hp := h.dotProduct_mulVec_nonneg x
  rw [star_trivial,sub_mulVec,dotProduct_sub,hx,zero_sub,neg_nonneg] at hp
  have he : (∑ j, δ j * x j ^ 2) = x ⬝ᵥ diagonal δ *ᵥ x := by
    refine sum_congr rfl fun j _ => ?_
    rw [mulVec_diagonal]; ring
  rw [← he] at hp
  exact (mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg (fun j _ =>
    mul_nonneg (hd j) (sq_nonneg (x j)))).mp
      (hp.antisymm (sum_nonneg fun j _ => mul_nonneg (hd j) (sq_nonneg _))) i
      (mem_univ _))).resolve_right (pow_ne_zero 2 hi)

/-- A rank-one row cannot fund a diagonal entry when the row has
a nonzero coefficient in another column. -/
theorem rank_one_diagonal [DecidableEq I] {a δ : I → ℝ}
    (h : (vecMulVec a a - diagonal δ).PosSemidef) (hd : ∀ i, 0 ≤ δ i)
    {i j : I} (hne : i ≠ j) (hj : a j ≠ 0) : δ i = 0 := by
  let x : I → ℝ := Pi.single i (a j) - Pi.single j (a i)
  have orth : a ⬝ᵥ x = 0 := by
    unfold x
    rw [dotProduct_sub,dotProduct_single,dotProduct_single,mul_comm,sub_self]
  exact kernel_diagonal h hd (x := x) (by simp [vecMulVec_mulVec,orth])
    (by simpa [x,Pi.single_apply,hne] using hj)

end Pooling

section Inverse

open Matrix EqualityDefect

/-- Positive-weight rows spanning the free subspace make its Gram
matrix positive definite. -/
theorem spanning_gram {A : J → I → ℝ} {w : J → ℝ} (hw : 0 ≤ w)
    (span : Submodule.span ℝ (A '' {j | 0 < w j}) = ⊤) : (gram w A).PosDef := by
  apply PosDef.of_dotProduct_mulVec_pos (gram_psd hw A).isHermitian
  intro x hx
  rw [star_trivial,gram_value]
  have someRow : ∃ j, 0 < w j ∧ A j ⬝ᵥ x ≠ 0 := by
    by_contra! all
    have zero (y : I → ℝ) (hy : y ∈ Submodule.span ℝ (A '' {j | 0 < w j})) : y ⬝ᵥ x = 0 := by
      induction hy using Submodule.span_induction with
      | mem y h => obtain ⟨j,hj,rfl⟩ := h; exact all j hj
      | zero => exact zero_dotProduct _
      | add _ _ _ _ hu hv => rw [add_dotProduct,hu,hv,add_zero]
      | smul _ _ _ hv => rw [smul_dotProduct,hv,smul_zero]
    exact hx (dotProduct_self_eq_zero.mp (zero x (by rw [span]; trivial)))
  obtain ⟨j,hj,nz⟩ := someRow
  exact sum_pos' (fun k _ => mul_nonneg (hw k) (sq_nonneg _))
    ⟨j,mem_univ j,mul_pos hj (sq_pos_of_ne_zero nz)⟩

private theorem sum_cross {M : Matrix I I ℝ} {x : I → ℝ} (b : I → I → ℝ)
    (h : ∀ i j, 2*(x i*M i j*x j) ≤ b i j + b j i) :
    x ⬝ᵥ M *ᵥ x ≤ ∑ i, ∑ j, b i j := by
  have hs := sum_le_sum (s := univ) fun j _ => sum_le_sum (s := univ) fun i _ => h i j
  rw [dot_mulVec_eq_sum_sum]
  simp only [← mul_sum,sum_add_distrib] at hs
  rw [sum_comm (f := fun j i => b i j)] at hs
  linarith only [hs]

variable [DecidableEq I]

/-- Either the dimension or a bound on the normalized absolute row
sums controls the quadratic form. Direct pair estimates avoid eigenvalues. -/
private theorem diagonal_upper {M : Matrix I I ℝ} (psd : M.PosSemidef) {r : ℝ}
    (hr : r = Fintype.card I ∨ ∀ i, (∑ j, |M i j|) ≤ r * M i i) (x : I → ℝ) :
    x ⬝ᵥ M *ᵥ x ≤ ∑ i, r * M i i * x i ^ 2 := by
  have sym := psd.isHermitian.isSymm
  rcases hr with rfl|hr
  · refine (sum_cross (M := M) (x := x) (fun i _ => M i i * x i ^ 2) ?_).trans_eq ?_
    · intro i j
      have h := psd.dotProduct_mulVec_nonneg
        (Pi.single i (x i) - Pi.single j (x j) : I → ℝ)
      simp only [star_trivial,mulVec_sub,sub_dotProduct,dotProduct_sub,
        single_dotProduct,mulVec,dotProduct_single,sym.apply i j] at h
      linarith only [h]
    · simp [mul_assoc]
  · refine (sum_cross (M := M) (x := x) (fun i j => |M i j| * x i ^ 2) ?_).trans ?_
    · intro i j
      rw [sym.apply i j]
      have h := mul_le_mul_of_nonneg_left
        (show 2 * (|x i| * |x j|) ≤ x i ^ 2 + x j ^ 2 by
          simpa only [sq_abs] using (show 2 * (|x i| * |x j|) ≤ |x i| ^ 2 + |x j| ^ 2 by
            linarith only [sq_nonneg (|x i|-|x j|)])) (abs_nonneg (M i j))
      have le := le_abs_self (x i*M i j*x j)
      rw [abs_mul,abs_mul] at le
      linarith only [le,h]
    · refine sum_le_sum fun i _ => ?_
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (hr i) (sq_nonneg _)

private theorem inverse_support {G : Matrix I I ℝ} (pd : G.PosDef) (x y : I → ℝ) :
    2*(x ⬝ᵥ y) - y ⬝ᵥ G⁻¹ *ᵥ y ≤ x ⬝ᵥ G *ᵥ x := by
  have h := pd.posSemidef.dotProduct_mulVec_nonneg (x - G⁻¹ *ᵥ y)
  have eq : G *ᵥ G⁻¹ *ᵥ y = y := by
    rw [mulVec_mulVec,mul_nonsing_inv _ (G.isUnit_iff_isUnit_det.mp pd.isUnit),one_mulVec]
  rw [star_trivial,mulVec_sub,eq,sub_dotProduct,dotProduct_sub,dotProduct_sub,
    pd.isHermitian.isSymm.dotProduct_mulVec_comm (x := G⁻¹ *ᵥ y) (y := x),eq,
    dotProduct_comm (G⁻¹ *ᵥ y) y] at h
  linarith only [h]

/-- A correction in just one coordinate uses the full inverse diagonal. -/
theorem one_coordinate {G : Matrix I I ℝ} (pd : G.PosDef) (i : I) (x : I → ℝ) :
    x i ^ 2 / G⁻¹ i i ≤ x ⬝ᵥ G *ᵥ x := by
  refine le_trans (le_of_eq ?_) (inverse_support pd x (Pi.single i (x i/G⁻¹ i i)))
  have h : 0 < G⁻¹ i i := pd.inv.diag_pos
  rw [dotProduct_single,single_dotProduct,mulVec,dotProduct_single]
  field_simp
  ring

/-- The smaller of the dimension and the largest normalized absolute
row sum gives a simultaneously valid diagonal for every coordinate. -/
theorem inverse_diagonal [Nonempty I] {G : Matrix I I ℝ} (pd : G.PosDef) :
    let M := G⁻¹
    let r := min (Fintype.card I : ℝ) (univ.sup' univ_nonempty fun i =>
      (∑ j, |M i j|) / M i i)
    (G - diagonal fun i => 1/(r*M i i)).PosSemidef := by
  intro M r
  have hM : M.PosDef := pd.inv
  have test : r = Fintype.card I ∨ ∀ i, (∑ j, |M i j|) ≤ r*M i i := by
    rcases min_choice (Fintype.card I : ℝ) (univ.sup' univ_nonempty fun i =>
        (∑ j, |M i j|) / M i i) with h|h
    · exact Or.inl h
    · right
      intro i
      rw [← div_le_iff₀ hM.diag_pos]
      unfold r
      rw [h]
      exact le_sup' (fun i => (∑ j, |M i j|) / M i i) (mem_univ i)
  have hr : 0 < r := by
    rcases test with h|h
    · rw [h]; exact_mod_cast Fintype.card_pos
    · obtain ⟨i⟩ := ‹Nonempty I›
      have hi : 0 < M i i := hM.diag_pos
      have le := (single_le_sum (f := fun j => |M i j|) (fun j _ => abs_nonneg _)
        (mem_univ i)).trans (h i)
      exact pos_of_mul_pos_left ((hi.trans_le (le_abs_self _)).trans_le le) hi.le
  apply PosSemidef.of_dotProduct_mulVec_nonneg
    (pd.isHermitian.sub (isHermitian_diagonal_of_self_adjoint _ (IsSelfAdjoint.all _)))
  intro x
  let y := diagonal (fun i => 1/(r*M i i)) *ᵥ x
  have le : y ⬝ᵥ M *ᵥ y ≤ x ⬝ᵥ y := by
    refine (diagonal_upper hM.posSemidef test y).trans_eq (sum_congr rfl fun i _ => ?_)
    have hi : 0 < M i i := hM.diag_pos
    simp only [y,mulVec_diagonal]
    field_simp
  rw [star_trivial,sub_mulVec,dotProduct_sub]
  change 0 ≤ x ⬝ᵥ G *ᵥ x - x ⬝ᵥ y
  have h : 2*(x ⬝ᵥ y) - y ⬝ᵥ M *ᵥ y ≤ x ⬝ᵥ G *ᵥ x := inverse_support pd x y
  linarith only [le,h]

end Inverse

/-- A nonnegative capacity multiplier at a facility lowers every
customer price there by the same amount. The per-unit allocations y
correspond to the physical flows z times y. -/
theorem shared_capacity (z C μ : I → ℝ) (d p : J → ℝ) (y u : J → I → ℝ)
    (f : J → I → ℝ → ℝ) (hz : ∀ i, 0 ≤ z i) (hμ : ∀ i, 0 ≤ μ i)
    (hc : ∀ j i, ContinuousOn (f j i) (Set.Icc 0 (u j i)))
    (box : ∀ j i, y j i ∈ Set.Icc 0 (u j i))
    (balance : ∀ j, ∑ i, z i * y j i = d j)
    (capacity : ∀ i, ∑ j, z i * y j i ≤ C i*z i) :
    (∑ j, p j*d j) - (∑ i, z i*(μ i*C i +
      ∑ j, conjugate 0 (u j i) (f j i) (p j - μ i))) ≤
        ∑ j, ∑ i, z i*f j i (y j i) := by
  have one (i : I) : (∑ j, p j * (z i * y j i)) - z i*(μ i*C i +
      ∑ j, conjugate 0 (u j i) (f j i) (p j - μ i)) ≤ ∑ j, z i*f j i (y j i) := by
    have arc (j : J) :
        p j * (z i*y j i) - z i * conjugate 0 (u j i) (f j i) (p j-μ i) ≤
        μ i*(z i*y j i) + z i*f j i (y j i) := by
      obtain ⟨_,_,he,h⟩ := conjugate_attained ((box j i).1.trans (box j i).2)
        (hc j i) (p j-μ i)
      rw [he]
      linarith only [mul_le_mul_of_nonneg_left (h _ (box j i)) (hz i)]
    have h := sum_le_sum (s := univ) fun j _ => arc j
    rw [sum_sub_distrib,sum_add_distrib,← mul_sum,← mul_sum] at h
    linarith only [h,mul_le_mul_of_nonneg_left (capacity i) (hμ i)]
  simp only [← balance,mul_sum (s := univ) (f := fun i => z i * y _ i)]
  rw [sum_comm,← sum_sub_distrib,sum_comm (f := fun j i => z i*f j i (y j i))]
  exact sum_le_sum fun i _ => one i

section Accepted

/-- A uniform demand reduction pays the off-state allowances on every
retained arc and all possible positive flow on omitted arcs. Scaling
the nonnegative open flows gives an exact balance at no higher cost. -/
theorem eroded_flow (x b u q l : I → ℝ) (v B : J → ℝ) (d r : ℝ)
    (hb : ∀ i, b i = 0 ∨ b i = 1) (hu : ∀ i, 0 ≤ u i) (hq : ∀ i, 0 ≤ q i)
    (hl : ∀ i, 0 ≤ l i) (off : ∀ i, b i = 0 → x i ≤ l i)
    (on : ∀ i, b i = 1 → x i ≤ u i) (omitted : ∀ j, v j ≤ B j)
    (supply : d-r ≤ (∑ i, x i) + ∑ j, v j) :
    let D := max 0 (d-r-(∑ i, l i)-∑ j, B j)
    ∃ y : I → ℝ, (∀ i, y i ∈ Set.Icc 0 (u i*b i)) ∧ (∑ i, y i) = D ∧
      (∑ i, q i*y i^2) ≤ ∑ i, q i*x i^2 := by
  intro D
  let z := fun i => b i * max 0 (x i)
  have bound (i : I) : 0 ≤ z i ∧ z i ≤ u i*b i ∧ x i ≤ z i + l i ∧ z i ≤ |x i| := by
    unfold z
    rcases hb i with h|h
    · simp [h,off i h]
    · rw [h,one_mul,mul_one]
      exact ⟨le_max_left _ _,max_le (hu i) (on i h),
        (le_max_right _ _).trans (le_add_of_nonneg_right (hl i)),
        max_le (abs_nonneg _) (le_abs_self _)⟩
  let S := ∑ i, z i
  have hd : 0 ≤ D := le_max_left _ _
  have le : D ≤ S := by
    have h := sum_le_sum (s := univ) fun i _ => (bound i).2.2.1
    rw [sum_add_distrib] at h
    unfold D S
    exact max_le (sum_nonneg fun i _ => (bound i).1)
      (by linarith only [supply,h,sum_le_sum (s := univ) fun j _ => omitted j])
  let t := D/S
  have ht : 0 ≤ t := div_nonneg hd (hd.trans le)
  have sub (i : I) : t*z i ≤ z i := by
    refine mul_le_of_le_one_left (bound i).1 ?_
    rcases (hd.trans le).eq_or_lt with e|h
    · simp [t,← e]
    · exact (div_le_one h).mpr le
  refine ⟨fun i => t*z i,fun i => ⟨mul_nonneg ht (bound i).1,
    (sub i).trans (bound i).2.1⟩,?_,sum_le_sum fun i _ => ?_⟩
  · rw [← mul_sum]
    change D/S*S = D
    rcases (hd.trans le).eq_or_lt with e|h
    · rw [← e,mul_zero]; exact hd.antisymm (le.trans e.ge)
    · exact div_mul_cancel₀ _ h.ne'
  · rw [← sq_abs (x i)]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (mul_nonneg ht (bound i).1)
      ((sub i).trans (bound i).2.2.2) 2) (hq i)

/-- Replacing the proof labels by the observed selectors costs at most
the sum of the absolute coefficient charges. -/
theorem selector_loss {b z ε : I → ℝ} (near : ∀ i, |z i-b i| ≤ ε i) (β : I → ℝ) :
    (∑ i, β i*z i) - (∑ i, |β i| * ε i) ≤ ∑ i, β i*b i := by
  rw [sub_le_comm,← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_sub]
  refine (le_abs_self _).trans ?_
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (near i) (abs_nonneg _)

/-- Transfer a bound on square costs to a cone carrier without an upper
bound on that carrier. Both labels may have nonzero flow. -/
theorem cone_transfer {b z ε L β : I → ℝ} {x t q g n : J → ℝ} (owner : J → I)
    {κ α θ E r : ℝ} (hk : 0 ≤ κ) (near : ∀ i, |z i-b i| ≤ ε i)
    (box : ∀ i, z i ∈ Set.Icc (L i) κ)
    (hq : ∀ j, 0 ≤ q j) (hn : ∀ j, 0 ≤ n j) (ht : ∀ j, -n j ≤ t j)
    (cone : ∀ j, x j ^ 2 ≤ t j * z (owner j) + g j)
    (low : α + (∑ i, β i*b i) - E ≤ ∑ j, q j*x j^2)
    (epigraph : (∑ j, q j*t j) - r ≤ θ) :
    α + (∑ i, β i*z i) - E - (∑ j, q j*(g j+(κ-L (owner j))*n j)) -
      (∑ i, |β i| * ε i) - κ*r ≤ κ*θ := by
  have h : (∑ j, q j*x j^2) ≤ κ*(∑ j, q j*t j) +
      (∑ j, q j*(g j+(κ-L (owner j))*n j)) := by
    rw [mul_sum,← sum_add_distrib]
    refine sum_le_sum fun j _ => ?_
    rw [mul_left_comm κ,← mul_add]
    apply mul_le_mul_of_nonneg_left _ (hq j)
    linarith only [cone j,Paid.cost_factor (hn j) (ht j) (box (owner j))]
  linarith only [low,h,selector_loss near β,mul_le_mul_of_nonneg_left epigraph hk]

/-- Allow upward rounding of the coefficient of a carrier whose
possible negative part is bounded by n. -/
theorem raised_carrier {t n c δ : I → ℝ} (ht : ∀ i, -n i ≤ t i) (hd : ∀ i, 0 ≤ δ i) :
    (∑ i, c i*t i) - (∑ i, δ i*n i) ≤ ∑ i, (c i+δ i)*t i := by
  rw [← sum_sub_distrib]
  exact sum_le_sum fun i _ => by linarith only [mul_le_mul_of_nonneg_left (ht i) (hd i)]

end Accepted

omit [Fintype I] in
/-- An uncovered completion has infinite price. If even the upper
corner fails to cover, its coarse bound is infinite too. -/
theorem Opening.node_bounds [DecidableEq I] (P : Opening ℝ I J)
    [DecidablePred P.covered] {O R T : Finset I} (hd : Disjoint O R) (ht : T ⊆ R) :
    let v : WithTop ℝ := if P.covered (O ∪ T) then ↑(P.value (O ∪ T)) else ⊤
    (if P.covered (O ∪ R) then ↑(P.coarse O R) else ⊤ : WithTop ℝ) ≤ v ∧
      (P.covered O → ↑(P.marginal O R) ≤ v) := by
  dsimp
  by_cases hc : P.covered (O ∪ T)
  · have hu : P.covered (O ∪ R) :=
      fun j => (hc j).trans_le (P.den_mono (union_subset_union_right ht) j)
    rw [ite_eq_left hc, ite_eq_left hu]
    exact ⟨WithTop.coe_le_coe.mpr (P.coarse_le hd ht hc),
      fun h => WithTop.coe_le_coe.mpr (P.marginal_le hd ht h)⟩
  · simp [hc]

/-- Convert separate bounds on the computed node price and the
computed sum of magnitudes into the stated downward allowance. Here
v is the operation count times the unit roundoff. -/
theorem lowered_bound {v M S x y : ℝ} (hv : 0 ≤ v) (h : v < 1/4) (hm : 0 ≤ M)
    (magnitude : M-S ≤ v/(1-v)*M) (price : x-y ≤ v/(1-v)*M) :
    v/(1-v)*M ≤ 2*v*S ∧ x-8*v*S ≤ y := by
  have hd : 0 < 1-v := by linarith
  have he : M*(1-2*v) ≤ S*(1-v) := by
    rw [div_mul_eq_mul_div,le_div_iff₀ hd] at magnitude
    linarith only [magnitude]
  have f : v/(1-v)*M ≤ 2*v*S := by
    rw [div_mul_eq_mul_div,div_le_iff₀ hd]
    have h' : M ≤ 2*(S*(1-v)) := by
      nlinarith only [he,mul_nonneg hm (show 0 ≤ 1-4*v by linarith)]
    linarith only [mul_le_mul_of_nonneg_left h' hv]
  exact ⟨f,by linarith only [price,f,mul_nonneg (div_nonneg hv hd.le) hm]⟩

/-- The margin can itself be rounded. Even a relative error of one
half in this product leaves enough slack. -/
theorem rounded_lowered_bound {v M S x y z : ℝ} (hv : 0 ≤ v) (h : v < 1/4) (hm : 0 ≤ M)
    (magnitude : M-S ≤ v/(1-v)*M) (price : x-y ≤ v/(1-v)*M)
    (margin : |z-8*v*S| ≤ 4*v*S) : x-z ≤ y := by
  have hg := (lowered_bound hv h hm magnitude price).1
  linarith only [price,hg,(abs_le.mp margin).1,abs_nonneg (z-8*v*S),margin]

namespace NodeRange

def p (e : ℤ) := (2 : ℝ)^e

/-- Only properties of binary rounding on the finite range in use.
The significand can have at most 53 bits. -/
structure Rounding (r : ℝ → ℝ) : Prop where
  mono : Monotone r
  exact_mul : ∀ (m e : ℤ), |m| < 2^53 → -1022 ≤ e → e ≤ 900 →
    r (m*p e) = m*p e
  finite : ∀ x, |r x| ≤ p 900 → ∃ m e : ℤ, |m| < 2^53 ∧ r x = m*p e

def Band (l u : ℤ) (x : ℝ) := p l ≤ x ∧ x ≤ p u

private theorem pos (e : ℤ) : 0 < p e := by unfold p; positivity

private theorem mono {i j : ℤ} (h : i ≤ j) : p i ≤ p j :=
  zpow_le_zpow_right₀ (by norm_num) h

private theorem add (i j : ℤ) : p (i+j) = p i*p j :=
  zpow_add₀ (by norm_num : (2 : ℝ) ≠ 0) _ _

variable {r : ℝ → ℝ} (R : Rounding r) {x y : ℝ} {l h a b : ℤ}

private theorem Band.mul (hx : Band l h x) (hy : Band a b y) : Band (l+a) (h+b) (x*y) := by
  rw [Band,add,add]
  exact ⟨mul_le_mul hx.1 hy.1 (pos _).le ((pos l).le.trans hx.1),
    mul_le_mul hx.2 hy.2 ((pos a).le.trans hy.1) (pos _).le⟩

private theorem Band.div (hx : Band l h x) (hy : Band a b y) : Band (l-b) (h-a) (x/y) := by
  have py := (pos a).trans_le hy.1
  have px := (pos l).trans_le hx.1
  unfold Band p
  rw [zpow_sub₀ (by norm_num : (2 : ℝ) ≠ 0),zpow_sub₀ (by norm_num : (2 : ℝ) ≠ 0)]
  exact ⟨div_le_div₀ px.le hx.1 py hy.2,div_le_div₀ (pos _).le hx.2 (pos a) hy.1⟩

include R

private theorem fixed {i : ℤ} (lo : -1022 ≤ i) (hi : i ≤ 900) : r (p i) = p i := by
  simpa using R.exact_mul 1 i (by norm_num) lo hi

private theorem rounded (hx : Band l h x) (lo : -1022 ≤ l) (hi : h ≤ 900) :
    Band l h (r x) := by
  have hl := hx.1.trans hx.2
  have e : l ≤ h := by
    by_contra! he
    exact (zpow_lt_zpow_right₀ (by norm_num : (1 : ℝ) < 2) he).not_ge hl
  exact ⟨(fixed R lo (e.trans hi)).ge.trans (R.mono hx.1),
    (R.mono hx.2).trans (fixed R (lo.trans e) hi).le⟩

omit R in
/-- Any order of summation is allowed. -/
inductive WeightSum (r : ℝ → ℝ) : ℕ → ℝ → Prop
  | input (x : ℝ) (h : x = 0 ∨ Band (-200) 200 x) : WeightSum r 1 x
  | add {m n x y} (a : WeightSum r m x) (b : WeightSum r n y) : WeightSum r (m+n) (r (x+y))

theorem weight_range {n : ℕ} (s : WeightSum r n x) (hn : n ≤ 2^20) :
    (x = 0 ∨ p (-200) ≤ x) ∧ x ≤ (n:ℝ)*p 200 := by
  induction s with
  | input x h =>
    rcases h with rfl|h
    · exact ⟨Or.inl rfl,by simp [(pos 200).le]⟩
    · exact ⟨Or.inr h.1,by simpa using h.2⟩
  | @add m n x y _ _ ih ij =>
    obtain ⟨hx,ux⟩ := ih (by omega)
    obtain ⟨hy,uy⟩ := ij (by omega)
    have ex : 0 ≤ x := hx.elim (fun e => e.ge) ((pos _).le.trans ·)
    have ey : 0 ≤ y := hy.elim (fun e => e.ge) ((pos _).le.trans ·)
    constructor
    · by_cases h : x+y = 0
      · left
        rw [h]
        simpa using R.exact_mul 0 0 (by norm_num) (by decide) (by decide)
      right
      have le : p (-200) ≤ x+y := by
        rcases hx with hx|hx <;> rcases hy with hy|hy
        · exact (h (by rw [hx,hy,add_zero])).elim
        all_goals linarith
      exact (fixed R (by decide : (-1022:ℤ) ≤ -200) (by decide)).ge.trans (R.mono le)
    · have le : x+y ≤ ((↑(m+n:ℕ) : ℤ) : ℝ)*p 200 := by
        push_cast
        rw [add_mul]
        exact add_le_add ux uy
      have e := R.exact_mul (m+n:ℕ) 200 (by rw [abs_of_nonneg (by positivity)]; omega)
        (by decide) (by decide)
      exact (R.mono le).trans (e.le.trans (by simp))

theorem positive_sum {n : ℕ} (s : WeightSum r n x) (hn : n ≤ 2^20) (hx : 0 < x) :
    Band (-200) 220 x := by
  obtain ⟨lo,hi⟩ := weight_range R s hn
  have h : (n:ℝ) ≤ p 20 := by norm_num [p]; exact_mod_cast hn
  exact ⟨lo.resolve_left hx.ne',hi.trans ((mul_le_mul_of_nonneg_right h
    (pos _).le).trans (add 20 200).ge)⟩

/-- The range check applies to the squared demand D.
The products and the division all stay in the normal range. -/
theorem marginal_ratio {D w s : ℝ} (hd : Band (-200) 200 D)
    (hw : Band (-200) 200 w) (hs : Band (-200) 220 s) :
    Band (-844) 800 (r (r (D*w) / r (s*r (s+w)))) := by
  have hsw : Band (-200) 222 (s+w) := by
    refine ⟨hs.1.trans (le_add_of_nonneg_right ((pos _).le.trans hw.1)),?_⟩
    have he : p 222 = p 221 + p 221 := by
      rw [← mul_two,show (2 : ℝ) = p 1 by simp [p],← add]
      rfl
    rw [he]
    exact add_le_add (hs.2.trans (mono (by decide))) (hw.2.trans (mono (by decide)))
  have hs' : Band (-200) 222 s := ⟨hs.1,hs.2.trans (mono (by decide))⟩
  have a := rounded R (hd.mul hw) (by decide) (by decide)
  have b := rounded R (hs'.mul (rounded R hsw (by decide) (by decide))) (by decide) (by decide)
  exact rounded R (a.div b) (by decide) (by decide)

theorem reciprocal_ratio {D s : ℝ} (hd : Band (-200) 200 D) (hs : Band (-200) 220 s) :
    Band (-420) 400 (r (D/s)) :=
  rounded R (hd.div hs) (by decide) (by decide)

def Grid (x : ℝ) := ∃ k : ℤ, x = k * p (-896)

private theorem stored_grid {a : ℝ} (h : Band (-844) 900 |r a|) : Grid (r a) := by
  obtain ⟨m,e,hm,he⟩ := R.finite a h.2
  have ht : -896 ≤ e := by
    by_contra! hlt
    have h' : |(m:ℝ)| < p 53 := by norm_num [p]; exact_mod_cast hm
    have hab : |r a| < p (-844) := calc
      _ = |(m:ℝ)| * p e := by rw [he,abs_mul,abs_of_pos (pos e)]
      _ < p 53 * p (-897) := mul_lt_mul_of_lt_of_le_of_nonneg_of_pos h'
        (mono (by omega)) (abs_nonneg _) (pos _)
      _ = p (-844) := by rw [← add]; rfl
    exact hab.not_ge h.1
  let d := (e+896).toNat
  have hd : (d:ℤ) + (-896) = e := by unfold d; omega
  refine ⟨m*2^d,?_⟩
  rw [he,Int.cast_mul,Int.cast_pow,Int.cast_ofNat,mul_assoc]
  exact congrArg ((m:ℝ) * ·) (by
    change p e = (2:ℝ)^d * p (-896)
    rw [← zpow_natCast]
    exact (congrArg p hd).symm.trans (add _ _))

omit R in
private theorem small_significand {m : ℤ} (h : |(m:ℝ) * p (-896)| ≤ p (-844)) :
    |m| < 2^53 := by
  rw [abs_mul,abs_of_pos (pos _)] at h
  have ht : |(m:ℝ)| ≤ p 52 :=
    le_of_mul_le_mul_right (h.trans (show p (-844) ≤ p 52 * p (-896) by
      rw [← add]; exact mono (by decide))) (pos _)
  norm_num [p] at ht
  have : |m| ≤ 4503599627370496 := by exact_mod_cast ht
  omega

private theorem bound_abs (hm : |x| ≤ (a:ℝ)*p b) (ha : |a| < 2^53)
    (lo : -1022 ≤ b) (hi : b ≤ 900) : |r x| ≤ (a:ℝ)*p b := by
  obtain ⟨l,u⟩ := abs_le.mp hm
  refine abs_le.mpr ⟨?_,(R.mono u).trans (R.exact_mul a b ha lo hi).le⟩
  have he := R.exact_mul (-a) b (by rwa [abs_neg]) lo hi
  rw [Int.cast_neg,neg_mul] at he
  exact he.ge.trans (R.mono l)

private theorem rounds_grid (hx : Grid x) (hr : |r x| ≤ p 900) : Grid (r x) := by
  rcases le_total |x| (p (-844)) with le|le
  · obtain ⟨k,hk⟩ := hx
    rw [hk] at le ⊢
    exact ⟨k,R.exact_mul k _ (small_significand le) (by decide) (by decide)⟩
  refine stored_grid R ⟨?_,hr⟩
  rw [le_abs] at le ⊢
  rcases le with h|h
  · exact Or.inl ((fixed R (by decide : (-1022:ℤ) ≤ -844) (by decide)).ge.trans (R.mono h))
  · have he := R.exact_mul (-1) (-844) (by norm_num) (by decide) (by decide)
    simp only [Int.cast_neg,Int.cast_one,neg_mul,one_mul] at he
    exact Or.inr (by linarith only [R.mono (show x ≤ -p (-844) by linarith only [h]),he])

omit R in
/-- The additive part of the node bound may sum in any order, negate
a subtree, or truncate it at zero. Every leaf is a stored fee, constant,
reciprocal or individual saving. -/
inductive Total (r : ℝ → ℝ) : ℕ → ℝ → Prop
  | atom (a : ℝ) (h : Band (-844) 800 |r a|) : Total r 1 (r a)
  | zero : Total r 0 0
  | neg {m x} (h : Total r m x) : Total r m (-x)
  | clip {m x} (h : Total r m x) : Total r m (min 0 x)
  | sum {m n x y} (l : Total r m x) (u : Total r n y) : Total r (m+n) (r (x+y))

omit R in
private theorem capacity {n : ℕ} (hn : n ≤ 2^22) : (n:ℝ)*p 800 ≤ p 822 := by
  have h : (n:ℝ) ≤ p 22 := by norm_num [p]; exact_mod_cast hn
  exact (mul_le_mul_of_nonneg_right h (pos _).le).trans (add 22 800).ge

theorem total_grid {n : ℕ} (h : Total r n x) (hn : n ≤ 2^22) :
    Grid x ∧ |x| ≤ (n:ℝ)*p 800 := by
  induction h with
  | atom a h =>
    exact ⟨stored_grid R ⟨h.1,h.2.trans (mono (by decide))⟩,by simpa using h.2⟩
  | zero => exact ⟨⟨0,by simp⟩,by simp⟩
  | @neg m x _ ih =>
    obtain ⟨⟨k,hk⟩,hx⟩ := ih hn
    exact ⟨⟨-k,by rw [Int.cast_neg,neg_mul,hk]⟩,by rwa [abs_neg]⟩
  | @clip m x _ ih =>
    rcases le_total 0 x with hx|hx
    · rw [min_eq_left hx]
      exact ⟨⟨0,by simp⟩,by rw [abs_zero]; exact mul_nonneg (by positivity) (pos _).le⟩
    · rw [min_eq_right hx]
      exact ih hn
  | @sum m n x y _ _ ih ij =>
    obtain ⟨⟨l,hl⟩,hx⟩ := ih (by omega)
    obtain ⟨⟨k,hk⟩,hy⟩ := ij (by omega)
    have le : |x+y| ≤ (((m+n:ℕ):ℤ):ℝ)*p 800 := by
      push_cast
      rw [add_mul]
      exact (abs_add_le _ _).trans (add_le_add hx hy)
    have b : |r (x+y)| ≤ ((m+n:ℕ):ℝ)*p 800 := by
      simpa using bound_abs R le (by rw [abs_of_nonneg (by positivity)]; omega)
        (by decide) (by decide)
    refine ⟨rounds_grid R ⟨l+k,?_⟩ (b.trans ((capacity hn).trans (mono (by decide)))),b⟩
    rw [Int.cast_add,add_mul,hl,hk]

/-- Even exact cancellation followed by a small nonzero residual
cannot put a sum into the subnormal range. -/
theorem nonzero_total {n : ℕ} (h : Total r n x) (hn : n ≤ 2^22) (ne : x ≠ 0) :
    Band (-896) 822 |x| := by
  obtain ⟨⟨k,hk⟩,le⟩ := total_grid R h hn
  have nz : k ≠ 0 := by
    rintro rfl
    simp [hk] at ne
  refine ⟨?_,le.trans (capacity hn)⟩
  rw [hk,abs_mul,abs_of_pos (pos _)]
  exact le_mul_of_one_le_left (pos _).le (by exact_mod_cast Int.one_le_abs nz)

omit R in
/-- Count the constant, all fees, all reciprocal terms, and all
possible opening-customer pairs before any cancellation. -/
theorem term_count {F J : ℕ} (hf : 0 < F) (hj : 0 < J) (cap : F*J ≤ 2^20) :
    (F+1)*(J+1) ≤ 2^22 := by
  nlinarith only [cap,Nat.le_mul_of_pos_right F hj,Nat.le_mul_of_pos_left J hf,Nat.mul_pos hf hj]

end NodeRange


namespace Opening

variable (P : Opening ℚ I J) (O : Finset I) (A : ℚ)

/-- Integer lower and upper denominators at the common scale A. -/
def fixedLo (j : J) : ℤ := ∑ i ∈ O, ⌊A*P.w j i⌋
def fixedHi (j : J) : ℤ := ∑ i ∈ O, ⌈A*P.w j i⌉

omit [Fintype I] [Fintype J] in
theorem fixed_sums (j : J) :
    (P.fixedLo O A j : ℚ) ≤ A*P.den O j ∧ A*P.den O j ≤ (P.fixedHi O A j : ℚ) := by
  rw [den,mul_sum,fixedLo,fixedHi,Int.cast_sum,Int.cast_sum]
  exact ⟨sum_le_sum fun _ _ => Int.floor_le _,sum_le_sum fun _ _ => Int.le_ceil _⟩

omit [Fintype I] [Fintype J] in
theorem fixed_zero (hA : 0 < A) (j : J) : P.fixedHi O A j = 0 ↔ P.den O j = 0 := by
  constructor
  · intro h
    have he := (P.fixed_sums O A j).2
    rw [h,Int.cast_zero] at he
    exact le_antisymm (nonpos_of_mul_nonpos_right he hA)
      (sum_nonneg fun i _ => P.nonneg j i)
  · intro h
    have hw := (sum_eq_zero_iff_of_nonneg (fun i _ => P.nonneg j i)).mp h
    exact sum_eq_zero fun i hi => by simp [hw i hi]

omit [Fintype I] in
/-- Scale each reciprocal by B before rounding its value to an
integer. A positive lower denominator is checked for every customer.
The exact objective constant and fees need no rounding. -/
theorem fixed_price (B : ℚ) (hA : 0 < A) (hB : 0 < B)
    (hlo : ∀ j, 0 < P.fixedLo O A j) :
    let base := P.c + ∑ i ∈ O, P.fee i
    base + ((∑ j, ⌊A*B*(P.demand j)^2 / P.fixedHi O A j⌋ : ℤ) : ℚ)/B ≤ P.value O ∧
      P.value O ≤ base + ((∑ j, ⌈A*B*(P.demand j)^2 / P.fixedLo O A j⌉ : ℤ) : ℚ)/B := by
  have single (j : J) :
      (⌊A*B*(P.demand j)^2 / P.fixedHi O A j⌋ : ℚ)/B ≤ (P.demand j)^2 / P.den O j ∧
      (P.demand j)^2 / P.den O j ≤ (⌈A*B*(P.demand j)^2 / P.fixedLo O A j⌉ : ℚ)/B := by
    obtain ⟨lo,hi⟩ := P.fixed_sums O A j
    have lp : (0 : ℚ) < P.fixedLo O A j := by exact_mod_cast hlo j
    have mp := lp.trans_le lo
    have hp := pos_of_mul_pos_right mp hA.le
    have eq : A*B*(P.demand j)^2 / (A*P.den O j) = (P.demand j)^2 / P.den O j * B := by
      field_simp
    have nn : 0 ≤ A*B*(P.demand j)^2 := by positivity
    rw [div_le_iff₀ hB,le_div_iff₀ hB,← eq]
    exact ⟨(Int.floor_le _).trans (div_le_div_of_nonneg_left nn mp hi),
      (div_le_div_of_nonneg_left nn lp lo).trans (Int.le_ceil _)⟩
  dsimp only [value]
  rw [Int.cast_sum,Int.cast_sum,Finset.sum_div,Finset.sum_div]
  exact ⟨add_le_add_right (sum_le_sum fun j _ => (single j).1) _,
    add_le_add_right (sum_le_sum fun j _ => (single j).2) _⟩

end Opening

end Minlp.AllocationProjection
