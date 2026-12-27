module

public import Minlp.RecourseArrangement
public import Minlp.RecourseGroupsRational
public import Minlp.BorderedZ

@[expose] public section

/-!
# Reachable recourse cells and their uncentered cone formulation

The incremental sign tests can use an optimal common margin at every
insertion. The quadratic on each cell is written in the chart coordinates
themselves, so a zero weight needs no division and only strictly positive
square coefficients need cone variables. The estimates below count cones
and bound individual rational quantities separately from the time required
to solve the linear programs.
-/

open Set Module
open scoped Classical
noncomputable section
namespace Minlp.Arrangement

variable {I E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]

/-- An insertion tests precisely the two strict extensions of a retained
prefix. The new margin problem checks all signs, including those of the
prefix. Infeasibility and an optimal margin of zero both reject the extension. -/
theorem retained_insert (a : I → Dual ℝ E) (b : I → ℝ) {Y : Set E} (hc : IsCompact Y)
    {s : Finset I} {i : I} (p : ↥(insert i s) → Ordering) :
    p ∈ retained a b Y (insert i s) ↔
    (fun j : s => p ⟨j.val, Finset.mem_insert_of_mem j.property⟩) ∈ retained a b Y s ∧
    p ⟨i, Finset.mem_insert_self ..⟩ ≠ .eq ∧
    ∃ t > (0:ℝ), IsGreatest {u ∈ Icc (0:ℝ) 1 |
      ∃ x ∈ Y, ∀ j : ↥(insert i s), margin (p j) (a j x + b j) u} t := by
  rw [← margin_max_iff hc (fun j : ↥(insert i s) => fun x => a j x + b j)
    (fun j => (a j).continuous_of_finiteDimensional.add continuous_const) p]
  constructor
  · rintro ⟨x,hx,h⟩
    exact ⟨⟨x,hx,fun j => h ⟨j.val,Finset.mem_insert_of_mem j.property⟩⟩,
      (h ⟨i, Finset.mem_insert_self ..⟩).2, x,hx,fun j => (h j).1⟩
  rintro ⟨⟨_,_,hp⟩,hne,x,hx,he⟩
  refine ⟨x,hx,fun j => ⟨he j, ?_⟩⟩
  obtain ⟨j,hj⟩ := j
  by_cases h : j ∈ s
  · exact (hp ⟨j,h⟩).2
  have eq := (Finset.mem_insert.mp hj).resolve_right h
  subst j
  exact hne

/-- A polynomial upper bound on the binomial count at fixed rank. -/
theorem rank_power (m r : ℕ) :
    (∑ j ∈ Finset.range (r+1), m.choose j) ≤ (m+1)^r := by
  induction m generalizing r with
  | zero => simp [Finset.sum_range_succ']
  | succ m ih =>
    cases r with
    | zero => simp
    | succ r =>
      have step : (∑ j ∈ Finset.range (r+1+1), (m+1).choose j) =
          (∑ j ∈ Finset.range (r+1+1), m.choose j) +
          (∑ j ∈ Finset.range (r+1), m.choose j) := by
        rw [Finset.sum_range_succ', Finset.sum_range_succ' (fun j => m.choose j)]
        simp only [Nat.choose_succ_succ,Nat.choose_zero_right,Finset.sum_add_distrib]
        simp only [Nat.succ_eq_add_one]
        omega
      rw [step]
      refine (Nat.add_le_add (ih (r+1)) (ih r)).trans ?_
      rw [pow_succ, pow_succ]
      exact (show (m+1)^r*(m+1)+(m+1)^r = (m+1)^r*(m+1+1) by ring).le.trans
        (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (Nat.le_succ _) _))

/-- The two margin tests per retained prefix give a polynomial number of
linear programs when the rank of the normals is fixed. -/
theorem insertion_bound [Fintype I] (a : I → Dual ℝ E) (b : I → ℝ) (Y : Set E)
    (stages : Fin (Fintype.card I) → Finset I) :
    (∑ k, 2 * (retained a b Y (stages k)).ncard) ≤
      Fintype.card I * (2 * (Fintype.card I + 1) ^
        (finrank ℝ (Submodule.span ℝ (Set.range a)))) :=
  (two_sign_tests a b Y stages).trans
    (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (rank_power _ _)))

end Minlp.Arrangement

namespace Minlp.ReachableCurvature.Model

variable {ι κ E : Type*} [Fintype ι] [NormedAddCommGroup E] [NormedSpace ℝ E]
  {M : Model ι E} {A : Rows κ E} {m : ι → Mode}

namespace Piece

variable (P : M.Piece A.domain m)

/-- Drop all zero coefficients of the diagonalized form. -/
abbrev Index := {i : Fin (finrank ℝ E) // 0 < P.coef i}

theorem factors (x : E) :
    M.hessian m x = ∑ i : P.Index, P.coef i * (P.axis i x)^2 := by
  rw [P.factor, ← Fintype.sum_subtype_add_sum_subtype (fun i => 0 < P.coef i)]
  have hz (i : {i // ¬ 0 < P.coef i}) : P.coef i = 0 :=
    le_antisymm (le_of_not_gt i.property) (P.nonneg i)
  simp only [hz, zero_mul, Finset.sum_const_zero, add_zero]

/-- Linear coefficient of the cell polynomial in the original chart. -/
def linear : E →ₗ[ℝ] ℝ where
  toFun z := M.slope P.center z -
    ∑ i : P.Index, P.coef i * P.axis i P.center * P.axis i z
  map_add' x y := by
    simp only [slope,map_add,add_apply,mul_add,Finset.sum_add_distrib]
    ring
  map_smul' t x := by
    simp only [M.slope_smul,map_smul,smul_eq_mul,RingHom.id_apply,mul_sub,Finset.mul_sum]
    congr 1
    exact Finset.sum_congr rfl fun _ _ => by ring

def constant := M.marginal P.center - M.slope P.center P.center +
  (∑ i : P.Index, P.coef i * (P.axis i P.center)^2) / 2

theorem polynomial {x : E} (hx : x ∈ M.cell m) :
    M.marginal x = (∑ i : P.Index, P.coef i * (P.axis i x)^2) / 2 +
      P.linear x + P.constant := by
  have e : P.center + (1:ℝ) • (x - P.center) = x := by module
  have h := M.increment (x - P.center) 1 P.inCell (by rw [e]; exact hx)
  rw [e,P.factors] at h
  have hs : M.slope P.center (x - P.center) =
      M.slope P.center x - M.slope P.center P.center := by
    simp only [slope, map_sub, sub_apply, mul_sub, Finset.sum_sub_distrib]
    ring
  have he : (∑ i : P.Index, P.coef i * (P.axis i (x-P.center))^2) =
      (∑ i : P.Index, P.coef i * (P.axis i x)^2) -
      2*(∑ i : P.Index, P.coef i * P.axis i P.center * P.axis i x) +
      (∑ i : P.Index, P.coef i * (P.axis i P.center)^2) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by rw [map_sub]; ring
  rw [h, hs, he]
  simp only [linear,LinearMap.coe_mk,AddHom.coe_mk,constant]
  ring

theorem rational_polynomial {n : Type*} [Fintype n] {N : Model ι (n → ℝ)}
    {B : Rows κ (n → ℝ)} (Q : N.Piece B.domain m) (hQ : Q.Rational) :
    (∀ x, (∀ j, x j ∈ rats) → Q.linear x ∈ rats) ∧ Q.constant ∈ rats ∧
      ∀ i : Q.Index, 0 < Q.coef i ∧ Q.coef i ∈ rats ∧
        ∀ x, (∀ j, x j ∈ rats) → Q.axis i x ∈ rats := by
  refine ⟨fun x hx => rats.sub_mem (hQ.slope x hx) ?_,
    rats.add_mem (rats.sub_mem hQ.value (hQ.slope _ hQ.center)) (rats.div_mem ?_ (by simp)),
    fun i => ⟨i.property,hQ.coef i,hQ.axis i⟩⟩
  · exact sum_mem fun i _ => rats.mul_mem
      (rats.mul_mem (hQ.coef i) (hQ.axis i _ hQ.center)) (hQ.axis i x hx)
  · exact sum_mem fun i _ => rats.mul_mem (hQ.coef i) (rats.pow_mem (hQ.axis i _ hQ.center) 2)

/-- The cone rows in the appendix have unshifted axes and one variable for
each positive factor. -/
def uncentered (w : ℝ) (z : E) (θ : ℝ) : Prop :=
  0 ≤ w ∧ (∀ i, A.lhs i z ≤ w * A.rhs i) ∧
  (∀ i, scaled (M.q i) w z (m i)) ∧
  ∃ u : P.Index → ℝ, (∀ i, 0 ≤ u i) ∧ (∀ i : P.Index, (P.axis i z)^2 ≤ 2*w*u i) ∧
    P.linear z + P.constant*w + ∑ i : P.Index, P.coef i * u i ≤ θ

private theorem height {x : E} (hx : x ∈ M.cell m) {w θ : ℝ} (hw : 0 ≤ w) :
    (∃ u : P.Index → ℝ, (∀ i, 0 ≤ u i) ∧ (∀ i : P.Index, (P.axis i (w • x))^2 ≤ 2*w*u i) ∧
      P.linear (w • x) + P.constant*w + ∑ i : P.Index, P.coef i * u i ≤ θ) ↔ w*M.marginal x ≤ θ := by
  let a (i : P.Index) := w * (P.axis i x)^2 / 2
  have he : w*M.marginal x =
      P.linear (w • x) + P.constant*w + ∑ i : P.Index, P.coef i * a i := by
    have h : (∑ i : P.Index, P.coef i * a i) =
        w * (∑ i : P.Index, P.coef i * (P.axis i x)^2) / 2 := by
      rw [Finset.mul_sum,Finset.sum_div]
      exact Finset.sum_congr rfl fun _ _ => by unfold a; ring
    rw [h,P.polynomial hx,map_smul,smul_eq_mul]
    ring
  rw [he]
  constructor
  · rintro ⟨u,hu,hc,hθ⟩
    refine le_trans (add_le_add le_rfl (Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left ?_ (P.nonneg i))) hθ
    rcases hw.eq_or_lt with rfl | hw
    · simpa [a] using hu i
    have h := hc i
    rw [map_smul,smul_eq_mul] at h
    apply le_of_mul_le_mul_left _ hw
    unfold a
    linarith only [h]
  intro h
  refine ⟨a,fun i => by unfold a; positivity, fun i => ?_, h⟩
  rw [map_smul,smul_eq_mul]
  exact le_of_eq (by unfold a; ring)

theorem uncentered_iff (hb : Bornology.IsBounded A.domain) (w : ℝ) (z : E) (θ : ℝ) :
    P.uncentered w z θ ↔ P.lift w z θ := by
  constructor
  · rintro ⟨hw,hr,hs,hh⟩
    obtain ⟨x,hx,hm,hz⟩ : ∃ x ∈ A.domain, x ∈ M.cell m ∧ z = w • x := by
      rcases hw.eq_or_lt with rfl | hw
      · exact ⟨P.center,P.inDomain,P.inCell,by
          rw [zero_smul]
          exact A.noRay hb P.inDomain (by simpa using hr)⟩
      have he : z = w • (w⁻¹ • z) := (smul_inv_smul₀ hw.ne' z).symm
      refine ⟨w⁻¹ • z,fun i => ?_,fun i => (scaled_smul _ hw _ _).mp ?_,he⟩
      · apply le_of_mul_le_mul_left _ hw
        rw [← smul_eq_mul,← map_smul,← he]
        exact hr i
      rw [← he]
      exact hs i
    subst z
    exact P.upper hw hx hm ((P.height hm hw).mp hh)
  intro h
  obtain ⟨x,_,hm,rfl,hh⟩ := P.lower hb h
  exact ⟨h.1,h.2.1,h.2.2.1,(P.height hm h.1).mpr hh⟩

theorem uncentered_closed [FiniteDimensional ℝ E] (hb : Bornology.IsBounded A.domain) :
    closure (positivePerspective M A m) = {t : ℝ × E × ℝ | P.uncentered t.1 t.2.1 t.2.2} := by
  rw [P.closed_perspective hb]
  ext t
  exact (P.uncentered_iff hb _ _ _).symm

end Piece

/-- At most d cone rows per cell, including when the affine hull is a point. -/
theorem cone_count [FiniteDimensional ℝ E] (P : ∀ m : M.Patterns A.domain, M.Piece A.domain m.val) :
    Fintype.card (Σ m, (P m).Index) ≤ (finrank ℝ E) *
      ∑ j ∈ Finset.range (finrank ℝ
        (Submodule.span ℝ (Set.range fun i => (M.q i).b.toLinearMap)) + 1),
        (2 * Fintype.card ι).choose j := by
  have hp (m : M.Patterns A.domain) : Fintype.card (P m).Index ≤ finrank ℝ E :=
    (Fintype.card_subtype_le _).trans_eq (Fintype.card_fin _)
  have hc := M.reachable_count A.domain
  rw [← Set.fintypeCard_eq_ncard] at hc
  rw [Fintype.card_sigma]
  refine (Finset.sum_le_sum (fun m _ => hp m)).trans ?_
  rw [Finset.sum_const,Finset.card_univ,smul_eq_mul,mul_comm]
  exact Nat.mul_le_mul_left _ hc

/-- Projection directly in terms of the unshifted cone rows. The only
index used for a rotated cone is a strictly positive factor of a reachable
cell. -/
theorem uncentered_projection [FiniteDimensional ℝ E] [BaireSpace E]
    (hb : Bornology.IsBounded A.domain) (hi : (interior A.domain).Nonempty)
    (hp : M.passes A.domain) (P : ∀ m : M.Patterns A.domain, M.Piece A.domain m.val)
    (y : E) (θ : ℝ) :
    (∃ (w : M.Patterns A.domain → ℝ) (z : M.Patterns A.domain → E)
        (h : M.Patterns A.domain → ℝ),
      (∀ i, (P i).uncentered (w i) (z i) (h i)) ∧ (∑ i, w i) = 1 ∧
      (∑ i, z i) = y ∧ (∑ i, h i) ≤ θ) ↔ y ∈ A.domain ∧ M.marginal y ≤ θ := by
  simp only [Piece.uncentered_iff _ hb]
  exact M.projection A hb hi hp P y θ

/-- A strict sign vector retained after the last insertion belongs to
exactly one reachable cell. A lower threshold with negative sign and an
upper threshold with positive sign cannot occur for a single term. -/
theorem retained_cells (N : Model ι E) {Y : Set E} (hc : Convex ℝ Y)
    (hi : (interior Y).Nonempty) (p : ι × Bool → Ordering) :
    (fun j => p j.val) ∈ Arrangement.retained (fun j : ι × Bool => (N.q j.1).b.toLinearMap)
      (fun j => (N.q j.1).offset j.2) Y Finset.univ ↔
    ∃! m : ι → Mode, N.reachable Y m ∧ ∀ i j, p (i,j) = (m i).signs j := by
  constructor
  · rintro ⟨x,hx,hp⟩
    have sign (i j) : compare ((N.q i).b x + (N.q i).offset j) 0 = p (i,j) ∧
        p (i,j) ≠ .eq := hp ⟨(i,j),Finset.mem_univ _⟩
    have strict (i) : ∃ m, (N.q i).strict x m := by
      have ne (j : Bool) : (N.q i).raw x ≠ (if j then (N.q i).hi else (N.q i).lo) := by
        intro e
        have hv := (div_eq_iff (N.q i).pos.ne').mp e
        have hz : (N.q i).b x + (N.q i).offset j = 0 := by unfold Term.offset; linarith
        exact (sign i j).2 ((sign i j).1.symm.trans (compare_eq_iff_eq.mpr hz))
      rcases lt_or_gt_of_ne (ne false) with low | low
      · exact ⟨.low,low⟩
      rcases lt_or_gt_of_ne (ne true) with high | high
      · exact ⟨.free,low,high⟩
      exact ⟨.high,high⟩
    choose m hm using strict
    have e (i j) : p (i,j) = (m i).signs j := (sign i j).1.symm.trans
      (((N.q i).strict_iff_signs _ _).mp (hm i) j)
    refine ⟨m,⟨?_,e⟩,?_⟩
    · apply (N.reachable_margin_iff hc hi m).mpr
      refine ⟨x,hx,?_⟩
      rw [← Arrangement.margin_iff (fun ij : ι × Bool => (N.q ij.1).b x +
        (N.q ij.1).offset ij.2) (fun ij => (m ij.1).signs ij.2)]
      exact fun ⟨i,j⟩ => (sign i j).1.trans (e i j)
    rintro n ⟨_,hn⟩
    funext i
    have e₁ := (hn i true).symm.trans (e i true)
    have e₂ := (hn i false).symm.trans (e i false)
    cases h₁ : n i <;> cases h₂ : m i <;>
      simp [h₁,h₂,Mode.signs] at e₁ e₂ ⊢
  rintro ⟨m,⟨⟨x,hx,hs⟩,he⟩,_⟩
  refine ⟨x,interior_subset hx,?_⟩
  rintro ⟨⟨i,j⟩,_⟩
  change compare ((N.q i).b x + (N.q i).offset j) 0 = p (i,j) ∧ p (i,j) ≠ .eq
  rw [he]
  refine ⟨((N.q i).strict_iff_signs _ _).mp (hs i) j,?_⟩
  cases m i <;> cases j <;> decide

end Minlp.ReachableCurvature.Model

namespace Minlp.ReachableCurvature

namespace Source

/-- Arbitrary restrictions on the shared coordinates may include integrality.
The optimal pairs are exactly the marginal minimizers with clipped recourse. -/
theorem optimal_pairs {ι n : Type*} [Fintype n] [Fintype ι] (S : Source ι n)
    (W : Set (n → ℝ)) (x : n → ℝ) (v : ι → ℝ) :
    (x ∈ W ∧ (∀ i, v i ∈ Icc (S.lo i) (S.hi i)) ∧
      ∀ w ∈ W, ∀ u : ι → ℝ, (∀ i, u i ∈ Icc (S.lo i) (S.hi i)) →
        S.objective x v ≤ S.objective w u) ↔
    x ∈ W ∧ IsMinOn S.marginal W x ∧ v = S.opt x := by
  constructor
  · rintro ⟨hx,hv,hmin⟩
    obtain ⟨hl,he⟩ := (S.recover x).2.2 v hv
    refine ⟨hx,fun w hw => hl.trans (hmin w hw _ (S.opt_mem w)),
      he (le_antisymm (hmin x hx _ (S.opt_mem x)) hl)⟩
  rintro ⟨hx,hmin,rfl⟩
  exact ⟨hx,S.opt_mem x,fun w hw u hu => (hmin hw).trans ((S.recover w).2.2 u hu).1⟩

end Source

open Matrix

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- Determinant size after clearing denominators. -/
private theorem det_size (B : ℕ) (A : Matrix n n ℤ) (hA : ∀ i j, |A i j| ≤ 2^B) :
    |A.det| ≤ (2:ℤ)^((Fintype.card n + B)*Fintype.card n) := by
  let d := Fintype.card n
  have hf : (d.factorial : ℤ) ≤ (2:ℤ)^(d*d) := by
    have bound := d.factorial_le_pow.trans (Nat.pow_le_pow_left d.lt_two_pow_self.le d)
    rw [← pow_mul] at bound
    exact_mod_cast bound
  rw [add_mul,pow_add]
  exact (BorderedZ.minor_bound A B hA).trans (mul_le_mul_of_nonneg_right hf (by positivity))

/-- A nonsingular subsystem of a chart or a margin linear program supplies
a bounded common denominator for every coordinate of its basic solution. -/
theorem basic_size (B : ℕ) (A : Matrix n n ℤ) (b : n → ℤ) (x : n → ℚ)
    (hA : ∀ i j, |A i j| ≤ 2^B) (hb : ∀ i, |b i| ≤ 2^B) (hn : A.det ≠ 0)
    (hx : (A.map fun v => (v : ℚ)) *ᵥ x = fun i => (b i : ℚ)) :
    let L := (Fintype.card n + B)*Fintype.card n
    ∃ d : ℤ, d ≠ 0 ∧ |d| ≤ 2^L ∧
      ∀ i, ∃ a : ℤ, |a| ≤ 2^L ∧ x i = (a:ℚ)/d := by
  intro L
  let M := A.map fun v => (v : ℚ)
  have hc : M.cramer (fun i => (b i : ℚ)) = M.det • x := by
    rw [cramer_eq_adjugate_mulVec, ← hx, mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec]
  refine ⟨A.det,hn,det_size B A hA,fun i => ⟨(A.updateCol i b).det,det_size B _ ?_,?_⟩⟩
  · intro j k
    rw [updateCol_apply]
    split
    · exact hb j
    · exact hA j k
  · rw [eq_div_iff (Int.cast_ne_zero.mpr hn),Int.cast_det,Int.cast_det,map_updateCol]
    have eq := congrFun hc i
    rw [cramer_apply,Pi.smul_apply,smul_eq_mul,mul_comm] at eq
    exact eq.symm

/-- After clearing the Hessian denominators, one Schur complement entry
is the ratio of two minors. The exponent of the larger minor depends on
the pivot block order plus one. -/
theorem schur_size (B : ℕ) (F : Matrix n n ℤ)
    [Invertible (F.map fun v => (v : ℚ))] (b : Matrix n Unit ℤ)
    (c : Matrix Unit n ℤ) (d : Matrix Unit Unit ℤ)
    (h : ∀ i j, |fromBlocks F b c d i j| ≤ 2^B) :
    let r := Fintype.card n
    ∃ a v : ℤ, v ≠ 0 ∧ |v| ≤ 2^((r+B)*r) ∧ |a| ≤ 2^((r+1+B)*(r+1)) ∧
      ((d.map fun t => (t : ℚ)) - (c.map fun t => (t : ℚ)) *
        ⅟(F.map fun t => (t : ℚ)) * (b.map fun t => (t : ℚ))) () () = (a:ℚ)/v := by
  intro r
  refine ⟨(fromBlocks F b c d).det,F.det,?_,det_size B F ?_,?_,?_⟩
  · have hn := (isUnit_det_of_invertible (F.map fun v => (v : ℚ))).ne_zero
    rw [← Int.cast_det] at hn
    exact Int.cast_ne_zero.mp hn
  · exact fun i j => h (.inl i) (.inl j)
  · simpa [r,Fintype.card_sum] using det_size B _ h
  rw [Int.cast_det,Int.cast_det,fromBlocks_map]
  exact BorderedZ.pivot_ratio _ _ _ _

end Minlp.ReachableCurvature
