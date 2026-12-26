module

public import Mathlib.Analysis.Calculus.Deriv.Inv
public import Mathlib.LinearAlgebra.Matrix.Adjugate
public import Mathlib.Algebra.Polynomial.BigOperators
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Polynomial
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Algebra.Polynomial.Roots
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Int.Interval
public import Mathlib.Data.Finset.Max
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Scalar search with linking rows

Supplement B, `common-factor-linking-oracle`. Each feasible optimal basis
on an open interval gives a quotient of two polynomials. The scalar search
takes that interval description as input. For an integer scalar, testing
the two integers bracketing each stationary point suffices, along with the
first and last allowed integers. The bound does not grow with the length
of the interval. Singular endpoints are handled separately.
-/

noncomputable section

namespace Minlp.LinkingOracle

open Polynomial Set

/-- Intersect product bounds with leaf bounds before solving the conditional
linear program. The sign of the shared factor need not be known in advance. -/
theorem leaf_bounds {x y l u p q : ℝ} (hp : p ≤ q) :
    (y ∈ Icc l u ∧ x*y ∈ Icc p q) ↔
      if x = 0 then y ∈ Icc l u ∧ (0 : ℝ) ∈ Icc p q else
        y ∈ Icc (max l (min (p/x) (q/x))) (min u (max (p/x) (q/x))) := by
  rcases lt_trichotomy x 0 with h|h|h
  · have ho := div_le_div_of_nonpos_of_le h.le hp
    rw [ite_eq_right h.ne, min_eq_right ho, max_eq_left ho]
    simp only [mem_Icc, max_le_iff, le_min_iff, div_le_iff_of_neg h, le_div_iff_of_neg h,
      mul_comm x y]
    tauto
  · simp [h]
  · have ho := div_le_div_of_nonneg_right hp h.le
    rw [ite_eq_right h.ne', min_eq_left ho, max_eq_right ho]
    simp only [mem_Icc, max_le_iff, le_min_iff, div_le_iff₀ h, le_div_iff₀ h, mul_comm x y]
    tauto

/-- At a fixed factor, zero reduced costs are free ties. This also covers
any tie broken by a perturbation that preserves nonzero signs. -/
theorem fixed_optimal {J I : Type*} [Fintype J] [Fintype I]
    (M : I → J → ℝ) (dual : I → ℝ) (c l u z y : J → ℝ)
    (rows : ∀ i, ∑ j, M i j*y j = ∑ j, M i j*z j)
    (box : ∀ j, y j ∈ Icc (l j) (u j))
    (lo : ∀ j, 0 < c j - ∑ i, dual i * M i j → z j = l j)
    (hi : ∀ j, c j - ∑ i, dual i * M i j < 0 → z j = u j) :
    ∑ j, c j*z j ≤ ∑ j, c j*y j := by
  have pay (x : J → ℝ) :
      (∑ j, (∑ i, dual i * M i j)*x j) = ∑ i, dual i * ∑ j, M i j*x j := by
    simp only [Finset.sum_mul, Finset.mul_sum, mul_assoc]
    rw [Finset.sum_comm]
  have le : ∀ j, 0 ≤ (c j - ∑ i, dual i*M i j)*(y j-z j) := by
    intro j
    rcases lt_trichotomy (c j - ∑ i, dual i*M i j) 0 with h|h|h
    · rw [hi j h]
      exact mul_nonneg_of_nonpos_of_nonpos h.le (sub_nonpos.mpr (box j).2)
    · rw [h,zero_mul]
    · rw [lo j h]
      exact mul_nonneg h.le (sub_nonneg.mpr (box j).1)
  have hh := Finset.sum_nonneg (s := Finset.univ) (fun j _ => le j)
  simp only [mul_sub, sub_mul, Finset.sum_sub_distrib, pay, rows] at hh
  linarith

/-- Root events for a family of sign tests. Identically zero polynomials
contribute no roots and impose the same weak sign at every point. -/
def events (T : Finset ℝ[X]) := T.biUnion fun p => p.roots.toFinset

theorem event_count {T : Finset ℝ[X]} {d : ℕ} (deg : ∀ p ∈ T, p.natDegree ≤ d) :
    (events T).card ≤ T.card * d :=
  Finset.card_biUnion_le_card_mul _ _ _ fun p hp =>
    p.roots.toFinset_card_le.trans ((card_roots' p).trans (deg p hp))

theorem event_sign {T : Finset ℝ[X]} {l u x y : ℝ}
    (free : ∀ z ∈ Ioo l u, z ∉ events T) (hx : x ∈ Ioo l u) (hy : y ∈ Ioo l u)
    {p : ℝ[X]} (hp : p ∈ T) :
    (0 ≤ p.eval x ↔ 0 ≤ p.eval y) ∧ (p.eval x ≤ 0 ↔ p.eval y ≤ 0) := by
  by_cases hz : p = 0
  · simp [hz]
  have no : ∀ a ∈ Ioo l u, ∀ b ∈ Ioo l u, p.eval a ≤ 0 → 0 ≤ p.eval b → False := by
    intro a ha b hb h1 h2
    have hc : ContinuousOn (fun t => p.eval t) (Ioo l u) :=
      fun t _ => (p.hasDerivAt t).continuousAt.continuousWithinAt
    obtain ⟨z,hz',he⟩ := isPreconnected_Ioo.intermediate_value ha hb hc
      (show 0 ∈ Icc (p.eval a) (p.eval b) from ⟨h1,h2⟩)
    exact free z hz' (Finset.mem_biUnion.mpr
      ⟨p,hp,Multiset.mem_toFinset.mpr ((mem_roots hz).mpr he)⟩)
  exact ⟨⟨fun h => (lt_of_not_ge (fun hn => no y hy x hx hn h)).le,
          fun h => (lt_of_not_ge (fun hn => no x hx y hy hn h)).le⟩,
        ⟨fun h => (lt_of_not_ge (fun hn => no x hx y hy h hn)).le,
          fun h => (lt_of_not_ge (fun hn => no y hy x hx h hn)).le⟩⟩

/- Partition data after the nonbasic bounds have been selected. Matrix
entries and costs are affine. The selected nonbasic value at x is rⱼ(x)/x,
where rⱼ is also affine. I indexes basic columns and J nonbasic columns. -/
structure Basis (I J : Type*) where
  M : Matrix I I ℝ[X]
  N : Matrix I J ℝ[X]
  h : I → ℝ[X]
  r : J → ℝ[X]
  c : I → ℝ[X]
  d : J → ℝ[X]
  e : ℝ[X]
  affM : ∀ i j, (M i j).natDegree ≤ 1
  affN : ∀ i j, (N i j).natDegree ≤ 1
  affh : ∀ i, (h i).natDegree ≤ 1
  affr : ∀ j, (r j).natDegree ≤ 1
  affc : ∀ i, (c i).natDegree ≤ 1
  affd : ∀ j, (d j).natDegree ≤ 1
  affe : e.natDegree ≤ 1

namespace Basis
variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J] (b : Basis I J)

def rhs (i : I) := X*b.h i - ∑ j, b.N i j * b.r j

def basic := b.M.cramer b.rhs

def nonbasic (j : J) := b.M.det * b.r j

def denominator := X*b.M.det

def numerator :=
  b.e*b.denominator + ∑ i, b.c i*b.basic i + ∑ j, b.d j*b.nonbasic j

/-- In the polynomial ring the constructed numerators satisfy all linking
equations multiplied by the common denominator, even at its roots. -/
theorem linking (i : I) :
    (∑ j, b.M i j * b.basic j) + ∑ j, b.N i j * b.nonbasic j = b.denominator*b.h i := by
  have hm := congrFun (Matrix.mulVec_cramer b.M b.rhs) i
  change (∑ j, b.M i j * b.basic j) = b.M.det * b.rhs i at hm
  rw [hm]
  unfold rhs nonbasic denominator
  have he : ∑ j, b.N i j * (b.M.det * b.r j) = b.M.det * ∑ j, b.N i j * b.r j := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [he]
  ring

/-- Columnwise degrees allow one quadratic column in a Cramer numerator. -/
private theorem det_bound (A : Matrix I I ℝ[X]) (bound : I → ℕ)
    (h : ∀ i j, (A i j).natDegree ≤ bound j) : A.det.natDegree ≤ ∑ j, bound j := by
  rw [Matrix.det_apply]
  refine natDegree_sum_le_of_forall_le _ _ fun σ _ => ?_
  apply (natDegree_smul_le _ _).trans
  apply (natDegree_prod_le _ _).trans
  exact Finset.sum_le_sum fun j _ => h (σ j) j

omit [Fintype J] in
theorem det_degree : b.M.det.natDegree ≤ Fintype.card I := by
  simpa using det_bound b.M (fun _ => 1) b.affM

theorem basic_degree (j : I) : (b.basic j).natDegree ≤ Fintype.card I + 1 := by
  have h : ∀ i, (b.rhs i).natDegree ≤ 2 := by
    intro i
    unfold rhs
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · exact natDegree_mul_le.trans (Nat.add_le_add (le_of_eq natDegree_X) (b.affh i))
    · exact natDegree_sum_le_of_forall_le _ _ fun t _ =>
        natDegree_mul_le.trans (Nat.add_le_add (b.affN i t) (b.affr t))
  unfold basic
  rw [Matrix.cramer_apply]
  apply (det_bound _ (fun t => 1 + if t = j then 1 else 0) ?_).trans
  · simp [Finset.sum_add_distrib]
  · intro i t
    by_cases he : t = j
    · subst t
      simpa using h i
    · rw [Matrix.updateCol_ne he, ite_eq_right he]
      exact b.affM i t

omit [Fintype J] in
theorem denominator_degree : b.denominator.natDegree ≤ Fintype.card I + 1 := by
  unfold denominator
  apply natDegree_mul_le.trans
  rw [natDegree_X,add_comm]
  exact Nat.add_le_add_right b.det_degree _

theorem numerator_degree : b.numerator.natDegree ≤ Fintype.card I + 2 := by
  have hm {c v : ℝ[X]} (hc : c.natDegree ≤ 1) (hv : v.natDegree ≤ Fintype.card I + 1) :
      (c*v).natDegree ≤ Fintype.card I + 2 := by
    apply natDegree_mul_le.trans
    omega
  unfold numerator
  refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
  · refine (natDegree_add_le _ _).trans (max_le (hm b.affe b.denominator_degree) ?_)
    exact natDegree_sum_le_of_forall_le _ _ fun i _ => hm (b.affc i) (b.basic_degree i)
  · exact natDegree_sum_le_of_forall_le _ _ fun j _ => hm (b.affd j)
      (natDegree_mul_le.trans (Nat.add_le_add b.det_degree (b.affr j)))

end Basis

/-- The denominator must stay nonzero only on the open basis interval. -/
structure Piece where
  l : ℝ
  u : ℝ
  P : ℝ[X]
  Q : ℝ[X]
  regular : ∀ x ∈ Ioo l u, Q.eval x ≠ 0

namespace Piece
variable (b : Piece)

def value (x : ℝ) := b.P.eval x / b.Q.eval x

def stationary := derivative b.P * b.Q - b.P * derivative b.Q

theorem derivative_at {x : ℝ} (hx : x ∈ Ioo b.l b.u) :
    HasDerivAt b.value (b.stationary.eval x / b.Q.eval x^2) x := by
  unfold value stationary
  rw [eval_sub, eval_mul, eval_mul]
  exact (b.P.hasDerivAt x).fun_div (b.Q.hasDerivAt x) (b.regular x hx)

theorem degree_bound {k : ℕ}
    (hp : b.P.natDegree ≤ k+2) (hq : b.Q.natDegree ≤ k+1) :
    b.stationary.natDegree ≤ 2*k+2 := by
  unfold stationary
  apply (natDegree_sub_le _ _).trans
  apply max_le
  · apply natDegree_mul_le.trans
    have := natDegree_derivative_le b.P
    omega
  · apply natDegree_mul_le.trans
    have := natDegree_derivative_le b.Q
    omega

private theorem continuous {s t : ℝ} (hl : b.l < s) (hu : t < b.u) :
    ContinuousOn b.value (Icc s t) := by
  intro x hx
  exact (b.derivative_at ⟨hl.trans_le hx.1, hx.2.trans_lt hu⟩).continuousAt.continuousWithinAt

private theorem constant (h : b.stationary = 0) {x y : ℝ}
    (hx : x ∈ Ioo b.l b.u) (hy : y ∈ Ioo b.l b.u) : b.value x = b.value y := by
  have same : ∀ s t : ℝ, b.l < s → t < b.u → s < t → b.value s = b.value t := by
    intro s t hl hu hst
    obtain ⟨_,_,he⟩ := exists_hasDerivAt_eq_slope b.value (fun _ => 0) hst
      (b.continuous hl hu) fun z hz => by
        simpa [h] using b.derivative_at (x := z) ⟨hl.trans hz.1, hz.2.trans hu⟩
    exact (sub_eq_zero.mp ((div_eq_zero_iff.mp he.symm).resolve_right (sub_ne_zero.mpr hst.ne'))).symm
  rcases lt_trichotomy x y with hxy|hxy|hxy
  · exact same x y hx.1 hy.2 hxy
  · rw [hxy]
  · exact (same y x hy.1 hx.2 hxy).symm

def rootsInside : Finset ℝ := b.stationary.roots.toFinset.filter (· ∈ Ioo b.l b.u)

theorem roots_bound : b.rootsInside.card ≤ b.stationary.natDegree :=
  (Finset.card_filter_le _ _).trans
    (b.stationary.roots.toFinset_card_le.trans (card_roots' b.stationary))

private theorem mem_rootsInside {x : ℝ} (hx : x ∈ Ioo b.l b.u)
    (hn : b.stationary ≠ 0) (hm : IsLocalMin b.value x) : x ∈ b.rootsInside := by
  have h := hm.hasDerivAt_eq_zero (b.derivative_at hx)
  exact Finset.mem_filter.mpr ⟨Multiset.mem_toFinset.mpr ((mem_roots hn).mpr
    ((div_eq_zero_iff.mp h).resolve_right (pow_ne_zero 2 (b.regular _ hx)))),hx⟩

def realCandidates : Finset ℝ :=
  if b.stationary = 0 then
    ({(b.l+b.u)/2} : Finset ℝ).filter (· ∈ Ioo b.l b.u)
  else b.rootsInside

theorem real_inside {x : ℝ} (h : x ∈ b.realCandidates) : x ∈ Ioo b.l b.u := by
  unfold realCandidates at h
  split at h <;> exact (Finset.mem_filter.mp h).2

theorem real_bound {k : ℕ} (hp : b.P.natDegree ≤ k+2) (hq : b.Q.natDegree ≤ k+1) :
    b.realCandidates.card ≤ 2*k+2 := by
  unfold realCandidates
  split
  · apply (Finset.card_filter_le _ _).trans
    rw [Finset.card_singleton]
    omega
  · exact b.roots_bound.trans (b.degree_bound hp hq)

/-- Any attained minimum in the open interval occurs at a tested value.
An unattained endpoint limit is deliberately not treated as a feasible point. -/
theorem real_minimum {x : ℝ} (hx : x ∈ Ioo b.l b.u) (hm : IsMinOn b.value (Ioo b.l b.u) x) :
    ∃ t ∈ b.realCandidates, b.value t = b.value x := by
  unfold realCandidates
  split
  next hz =>
    have he : (b.l+b.u)/2 ∈ Ioo b.l b.u :=
      ⟨by linarith only [hx.1,hx.2], by linarith only [hx.1,hx.2]⟩
    exact ⟨_,Finset.mem_filter.mpr ⟨Finset.mem_singleton_self _,he⟩,b.constant hz he hx⟩
  next hn =>
    exact ⟨x, b.mem_rootsInside hx hn (hm.isLocalMin (isOpen_Ioo.mem_nhds hx)), rfl⟩

/-- If the middle integer is no worse than either neighbor, an open
unit neighborhood contains a local minimum of the continuous function. -/
private theorem nearby {x : ℝ} (hl : b.l < x-1) (hu : x+1 < b.u)
    (left : b.value x ≤ b.value (x-1)) (right : b.value x ≤ b.value (x+1)) :
    ∃ t ∈ Ioo (x-1) (x+1), IsLocalMin b.value t := by
  have hlx : x-1 < x := by linarith
  have hxu : x < x+1 := by linarith
  have hx : x ∈ Icc (x-1) (x+1) := ⟨hlx.le,hxu.le⟩
  obtain ⟨t,ht,hm⟩ := isCompact_Icc.exists_isMinOn ⟨x,hx⟩ (b.continuous hl hu)
  rcases lt_or_ge (b.value t) (b.value x) with h|h
  · have hlo : x-1 < t := lt_of_le_of_ne ht.1 (fun eq => h.not_ge (eq ▸ left))
    have hhi : t < x+1 := lt_of_le_of_ne ht.2 (fun eq => h.not_ge (eq.symm ▸ right))
    exact ⟨_, ⟨hlo,hhi⟩, hm.isLocalMin (Icc_mem_nhds hlo hhi)⟩
  · have hm' : IsMinOn b.value (Icc (x-1) (x+1)) x :=
      fun _ he => h.trans (hm he)
    exact ⟨_, ⟨hlx,hxu⟩, hm'.isLocalMin (Icc_mem_nhds hlx hxu)⟩

def intCandidates : Finset ℤ :=
  (insert (⌊b.l⌋+1) (insert (⌈b.u⌉-1)
    ((b.rootsInside.image Int.floor) ∪ (b.rootsInside.image Int.ceil)))).filter
       (fun n => (n : ℝ) ∈ Ioo b.l b.u)

theorem int_inside {n : ℤ} (h : n ∈ b.intCandidates) : (n : ℝ) ∈ Ioo b.l b.u :=
  (Finset.mem_filter.mp h).2

theorem int_bound {k : ℕ} (hp : b.P.natDegree ≤ k+2) (hq : b.Q.natDegree ≤ k+1) :
    b.intCandidates.card ≤ 4*k+6 := by
  unfold intCandidates
  apply (Finset.card_filter_le _ _).trans
  have h := b.roots_bound.trans (b.degree_bound hp hq)
  have hc : (b.rootsInside.image Int.ceil).card ≤ 2*k+2 := Finset.card_image_le.trans h
  have hf : (b.rootsInside.image Int.floor).card ≤ 2*k+2 := Finset.card_image_le.trans h
  apply (Finset.card_insert_le _ _).trans
  apply Nat.add_le_add_right _ 1
  apply (Finset.card_insert_le _ _).trans
  apply Nat.add_le_add_right _ 1
  apply (Finset.card_union_le _ _).trans
  omega

private theorem int_mem {n : ℤ} (h : (n : ℝ) ∈ Ioo b.l b.u) :
    n ∈ b.intCandidates ↔
      n = ⌊b.l⌋+1 ∨ n = ⌈b.u⌉-1 ∨
      (∃ t ∈ b.rootsInside, ⌊t⌋ = n) ∨ ∃ t ∈ b.rootsInside, ⌈t⌉ = n := by
  simp only [intCandidates, Finset.mem_filter, h, and_true, Finset.mem_insert,
    Finset.mem_union, Finset.mem_image]

/-- Integral roots are included. Away from them the candidates are exactly
the first and last possible integers, plus roundings of stationary points. -/
theorem int_minimum {n : ℤ} (hn : (n : ℝ) ∈ Ioo b.l b.u)
    (hm : ∀ z : ℤ, (z : ℝ) ∈ Ioo b.l b.u → b.value n ≤ b.value z) :
    ∃ z ∈ b.intCandidates, b.value z = b.value n := by
  have h₁ := Int.floor_lt.mpr hn.1
  have h₂ := Int.lt_ceil.mpr hn.2
  by_cases hz : b.stationary = 0
  · have hfst : ((⌊b.l⌋+1 : ℤ) : ℝ) ∈ Ioo b.l b.u :=
      ⟨Int.floor_lt.mp (by omega),Int.lt_ceil.mp (by omega)⟩
    exact ⟨_,(b.int_mem hfst).mpr (Or.inl rfl),b.constant hz hfst hn⟩
  refine ⟨n, (b.int_mem hn).mpr ?_, rfl⟩
  by_cases hl : n = ⌊b.l⌋+1
  · exact Or.inl hl
  by_cases hu : n = ⌈b.u⌉-1
  · exact Or.inr (Or.inl hu)
  have lo : ((n-1 : ℤ) : ℝ) ∈ Ioo b.l b.u :=
    ⟨Int.floor_lt.mp (by omega),Int.lt_ceil.mp (by omega)⟩
  have hi : ((n+1 : ℤ) : ℝ) ∈ Ioo b.l b.u :=
    ⟨Int.floor_lt.mp (by omega),Int.lt_ceil.mp (by omega)⟩
  have hlo : b.l < (n : ℝ)-1 := by simpa using lo.1
  have hhi : (n : ℝ)+1 < b.u := by simpa using hi.2
  obtain ⟨t,ht,hmin⟩ := b.nearby hlo hhi (by simpa using hm _ lo) (by simpa using hm _ hi)
  have hroot := b.mem_rootsInside ⟨hlo.trans ht.1,ht.2.trans hhi⟩ hz hmin
  right; right
  rcases le_total (n : ℝ) t with h|h
  · exact Or.inl ⟨t,hroot,Int.floor_eq_iff.mpr ⟨h,ht.2⟩⟩
  · exact Or.inr ⟨t,hroot,Int.ceil_eq_iff.mpr ⟨ht.1,h⟩⟩

/-- A trial records the factor and the objective attained by this basis. -/
def trials (integer : Bool) : Finset (ℝ × ℝ) :=
  if integer then b.intCandidates.image (fun n : ℤ => ((n : ℝ), b.value n))
  else b.realCandidates.image (fun x => (x,b.value x))

def admissible (integer : Bool) (x : ℝ) : Prop :=
  x ∈ Ioo b.l b.u ∧ (integer = true → ∃ n : ℤ, (n : ℝ) = x)

theorem trials_valid (integer : Bool) {t : ℝ × ℝ} (h : t ∈ b.trials integer) :
    b.admissible integer t.1 ∧ b.value t.1 = t.2 := by
  unfold trials at h
  split at h
  · obtain ⟨n,hn,rfl⟩ := Finset.mem_image.mp h
    exact ⟨⟨b.int_inside hn, fun _ => ⟨n,rfl⟩⟩,rfl⟩
  next ne =>
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp h
    exact ⟨⟨b.real_inside hx,fun f => (ne f).elim⟩,rfl⟩

theorem trials_cover (integer : Bool) {x : ℝ}
    (ha : b.admissible integer x) (hm : ∀ y, b.admissible integer y → b.value x ≤ b.value y) :
    ∃ t ∈ b.trials integer, t.2 = b.value x := by
  unfold trials
  split
  next he =>
    obtain ⟨n,rfl⟩ := ha.2 he
    obtain ⟨z,hz,h⟩ := b.int_minimum ha.1 (fun m h => hm m ⟨h,fun _ => ⟨m,rfl⟩⟩)
    exact ⟨_,Finset.mem_image_of_mem _ hz,h⟩
  next ne =>
    obtain ⟨t,ht,h⟩ := b.real_minimum ha.1 (fun _ h => hm _ ⟨h,fun f => (ne f).elim⟩)
    exact ⟨_,Finset.mem_image_of_mem _ ht,h⟩

theorem trials_bound {k : ℕ} (hp : b.P.natDegree ≤ k+2) (hq : b.Q.natDegree ≤ k+1)
    (integer : Bool) : (b.trials integer).card ≤ 4*k+6 := by
  unfold trials
  split
  · exact Finset.card_image_le.trans (b.int_bound hp hq)
  · exact Finset.card_image_le.trans ((b.real_bound hp hq).trans (by omega))

end Piece

namespace Basis

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J] (b : Basis I J)

def coordinates (x : ℝ) (i : I) := (b.basic i).eval x / b.denominator.eval x

/-- When the determinant and scalar are nonzero, division recovers the
selected nonbasic values rⱼ(x)/x and a solution of every linking row. -/
theorem evaluated_linking (x : ℝ) (hx : b.denominator.eval x ≠ 0) (i : I) :
    (∑ j, (b.M i j).eval x * b.coordinates x j) +
        ∑ j, (b.N i j).eval x * ((b.r j).eval x / x) = (b.h i).eval x := by
  have eq := congrArg (Polynomial.eval x) (b.linking i)
  simp only [eval_add, eval_finsetSum, eval_mul, nonbasic] at eq
  have den : b.denominator.eval x = x*b.M.det.eval x := by simp [denominator]
  have hne : x ≠ 0 := left_ne_zero_of_mul (den ▸ hx : x*b.M.det.eval x ≠ 0)
  apply mul_right_cancel₀ hx
  rw [add_mul, Finset.sum_mul, Finset.sum_mul, mul_comm ((b.h i).eval x), ← eq]
  congr 1
  · exact Finset.sum_congr rfl fun j _ => by
      rw [coordinates, mul_assoc, div_mul_cancel₀ _ hx]
  · exact Finset.sum_congr rfl fun j _ => by
      rw [den, mul_assoc, ← mul_assoc (_ / x), div_mul_cancel₀ _ hne, mul_comm _ (b.M.det.eval x)]

/-- Numerator for testing a basic coordinate against r(x)/x. -/
def residual (i : I) (r : ℝ[X]) := b.basic i - b.M.det*r

theorem residual_degree (i : I) {r : ℝ[X]} (ha : r.natDegree ≤ 1) :
    (b.residual i r).natDegree ≤ Fintype.card I + 1 :=
  (natDegree_sub_le _ _).trans (max_le (b.basic_degree i)
    (natDegree_mul_le.trans (Nat.add_le_add b.det_degree ha)))

private theorem residual_eq (i : I) (r : ℝ[X]) {x : ℝ} (hx : b.denominator.eval x ≠ 0) :
    b.coordinates x i - r.eval x/x = (b.residual i r).eval x / b.denominator.eval x := by
  have den : b.denominator.eval x = x*b.M.det.eval x := by simp [denominator]
  have hne : x ≠ 0 := left_ne_zero_of_mul (den ▸ hx : x*b.M.det.eval x ≠ 0)
  rw [eq_div_iff hx, sub_mul, coordinates, div_mul_cancel₀ _ hx, den,
    ← mul_assoc, div_mul_cancel₀ _ hne, residual, eval_sub, eval_mul, mul_comm (r.eval x)]

/-- A single sample decides both bound comparisons on the whole cell. -/
theorem same_bounds (i : I) (r : ℝ[X]) {l u x y : ℝ} {T : Finset ℝ[X]}
    (free : ∀ z ∈ Ioo l u, z ∉ events T) (reg : ∀ z ∈ Ioo l u, b.denominator.eval z ≠ 0)
    (hd : b.denominator ∈ T) (hr : b.residual i r ∈ T)
    (hx : x ∈ Ioo l u) (hy : y ∈ Ioo l u) :
    (r.eval x/x ≤ b.coordinates x i ↔ r.eval y/y ≤ b.coordinates y i) ∧
    (b.coordinates x i ≤ r.eval x/x ↔ b.coordinates y i ≤ r.eval y/y) := by
  obtain ⟨d₁,d₂⟩ := event_sign free hx hy hd
  obtain ⟨r₁,r₂⟩ := event_sign free hx hy hr
  have lo (a b : ℝ) : a ≤ b ↔ 0 ≤ b - a := sub_nonneg.symm
  have hi (a b : ℝ) : b ≤ a ↔ b - a ≤ 0 := sub_nonpos.symm
  rw [lo (r.eval x/x) _, lo (r.eval y/y) _, hi (r.eval x/x) _, hi (r.eval y/y) _]
  simp only [b.residual_eq i r (reg x hx), b.residual_eq i r (reg y hy),
    div_nonneg_iff, div_nonpos_iff, d₁, d₂, r₁, r₂, and_self]

def piece (l u : ℝ) (h : ∀ x ∈ Ioo l u, b.denominator.eval x ≠ 0) : Piece :=
  ⟨l,u,b.numerator,b.denominator,h⟩

theorem evaluated_cost {l u : ℝ} (h : ∀ x ∈ Ioo l u, b.denominator.eval x ≠ 0)
    {x : ℝ} (hx : x ∈ Ioo l u) :
    (b.piece l u h).value x =
      (b.e.eval x + ∑ i, (b.c i).eval x * b.coordinates x i)
      + ∑ j, (b.d j).eval x * ((b.r j).eval x / x) := by
  have hn := h x hx
  have den : b.denominator.eval x = x*b.M.det.eval x := by simp [denominator]
  have hne : x ≠ 0 := left_ne_zero_of_mul (den ▸ hn : x*b.M.det.eval x ≠ 0)
  change b.numerator.eval x / b.denominator.eval x = _
  rw [div_eq_iff hn, add_mul, add_mul, Finset.sum_mul, Finset.sum_mul]
  simp only [numerator, eval_add, eval_mul, eval_finsetSum, nonbasic]
  congr 1
  · congr 1
    exact Finset.sum_congr rfl fun i _ => by
      rw [coordinates, mul_assoc, div_mul_cancel₀ _ hn]
  · exact Finset.sum_congr rfl fun j _ => by
      rw [den, mul_assoc ((b.d j).eval x) (_ / x), ← mul_assoc (_ / x),
          div_mul_cancel₀ _ hne, mul_comm _ (b.M.det.eval x)]

/-- Each regular basis piece contributes at most 4k + 6 tests for either
domain, with k the number of linking rows. -/
theorem piece_bound {l u : ℝ} (h : ∀ x ∈ Ioo l u, b.denominator.eval x ≠ 0)
    (integer : Bool) : ((b.piece l u h).trials integer).card ≤ 4 * Fintype.card I + 6 :=
  (b.piece l u h).trials_bound b.numerator_degree b.denominator_degree integer

end Basis

/-- Endpoint solves include any isolated feasible scalar. -/
def tests (B : Finset Piece) (E : Finset (ℝ × ℝ)) (integer : Bool) : Finset (ℝ × ℝ) :=
  E ∪ B.biUnion (fun b => b.trials integer)

theorem tests_card {k : ℕ} {B : Finset Piece} (E : Finset (ℝ × ℝ)) (integer : Bool)
    (degree : ∀ b ∈ B, b.P.natDegree ≤ k+2 ∧ b.Q.natDegree ≤ k+1) :
    (tests B E integer).card ≤ E.card + B.card * (4*k+6) :=
  (Finset.card_union_le _ _).trans <| Nat.add_le_add_left
    (Finset.card_biUnion_le_card_mul _ _ _ fun b hb =>
      b.trials_bound (degree b hb).1 (degree b hb).2 integer) _

/-- Interface to the parametric LP stage. The set S consists of attainable
(factor, value) pairs. The basis pieces and endpoints must supply feasible
pairs and dominate every feasible cost at its own scalar. -/
structure Cover (B : Finset Piece) (E : Finset (ℝ × ℝ)) (integer : Bool)
    (S : Set (ℝ × ℝ)) : Prop where
  endpoints : (E : Set (ℝ × ℝ)) ⊆ S
  feasible : ∀ b ∈ B, ∀ x, b.admissible integer x → (x,b.value x) ∈ S
  covers : ∀ t ∈ S, (∃ v ≤ t.2, (t.1,v) ∈ E) ∨
    ∃ b ∈ B, b.admissible integer t.1 ∧ b.value t.1 ≤ t.2

variable {B : Finset Piece} {E : Finset (ℝ × ℝ)} {integer : Bool} {S : Set (ℝ × ℝ)}

theorem Cover.valid (h : Cover B E integer S) :
    (tests B E integer : Set (ℝ × ℝ)) ⊆ S := by
  rintro ⟨x,v⟩ ht
  rcases Finset.mem_union.mp ht with he|hb
  · exact h.endpoints he
  obtain ⟨b,hb,hw⟩ := Finset.mem_biUnion.mp hb
  obtain ⟨hx,eq⟩ := b.trials_valid integer hw
  change b.value x = v at eq
  exact eq ▸ h.feasible b hb x hx

/-- Combining all admissible endpoints and each cell's bounded list suffices
for an exact global decision. Compactness supplies existence of a minimizer
before searching the open cells, in either scalar domain. -/
theorem Cover.search (h : Cover B E integer S) (hc : IsCompact S) :
    (S = ∅ ∧ tests B E integer = ∅) ∨
      ∃ w ∈ tests B E integer, w ∈ S ∧ IsMinOn Prod.snd S w := by
  rcases S.eq_empty_or_nonempty with hs|hs
  · left
    refine ⟨hs,Finset.eq_empty_iff_forall_notMem.mpr ?_⟩
    intro t ht
    have hm : t ∈ S := h.valid ht
    rw [hs] at hm
    exact hm
  right
  obtain ⟨t,ht,hm⟩ := hc.exists_isMinOn hs continuous_snd.continuousOn
  rcases h.covers t ht with ⟨v,hv,he⟩|⟨b,hb,ha,hv⟩
  · exact ⟨(t.1,v),Finset.mem_union_left _ he,h.endpoints he,fun _ hx => hv.trans (hm hx)⟩
  have least : ∀ x, b.admissible integer x → b.value t.1 ≤ b.value x :=
    fun x hx => hv.trans (hm (h.feasible b hb x hx))
  obtain ⟨w,hw,heq⟩ := b.trials_cover integer ha least
  have hw' : w ∈ tests B E integer :=
    Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨b,hb,hw⟩)
  exact ⟨w,hw',h.valid hw',fun _ hx => heq.le.trans (hv.trans (hm hx))⟩

end Minlp.LinkingOracle
