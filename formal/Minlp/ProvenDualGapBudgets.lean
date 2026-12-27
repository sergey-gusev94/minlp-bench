module

public import Minlp.DualGapAllowances
public import Minlp.FiniteFarkas
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Data.Fin.Tuple.Basic
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Order.Compact
public import Mathlib.Analysis.Normed.Module.FiniteDimension

@[expose] public section

/-!
# Factorization and exact certificates for dual-gap budgets

Reverse symmetric elimination gives the unit lower triangular factor in the
order used by the enumeration. The arithmetic uses only field operations,
including when the input coefficients are rational. The inverse formulas
recover the same value and center for every proposal. In the continuous
affine relaxation, a maximizing multiplier exists even without a bounded box.

The prefix bound is the conditional minimum of the frozen Lagrangian with
assigned box slacks restored. The free-block solve for one row follows from
the same factorization. The enumeration counts include failed candidates.
-/

noncomputable section
namespace Minlp.DualGap

open Matrix Finset Minlp.Pedigree
open scoped Matrix

variable {n r : ℕ}

namespace Elimination

variable {K : Type*} [Field K]

abbrev Mat (K : Type*) (n : ℕ) := Matrix (Fin n) (Fin n) K

/-- Last pivot, scaled last row, then the remaining Schur complement. -/
def pivot (Q : Mat K (n+1)) := Q (Fin.last n) (Fin.last n)

def row (Q : Mat K (n+1)) (i : Fin n) := Q (Fin.last n) i.castSucc / pivot Q

def reduced (Q : Mat K (n+1)) : Mat K n :=
  Matrix.of fun i j => Q i.castSucc j.castSucc - Q i.castSucc (Fin.last n) * row Q j

def extend (M : Mat K n) (v : Fin n → K) : Mat K (n+1) :=
  Matrix.of (Fin.snoc (fun i => Fin.snoc (M i) 0) (Fin.snoc v 1))

/-- The diagonal D and lower triangular matrix M are returned as a pair (M,D). -/
def factor : (n : ℕ) → Mat K n → Mat K n × (Fin n → K)
  | 0, _ => (0, 0)
  | n+1, Q =>
    let F := factor n (reduced Q)
    (extend F.1 (row Q), Fin.snoc F.2 (pivot Q))

private theorem entry (M : Mat K n) (D : Fin n → K) (i j : Fin n) :
    (Mᵀ * diagonal D * M) i j = ∑ k, M k i * D k * M k j := by
  simp [Matrix.mul_apply, diagonal_apply]

private theorem reduced_sym {Q : Mat K (n+1)} (hs : ∀ i j, Q i j = Q j i) (i j : Fin n) :
    reduced Q i j = reduced Q j i := by
  simp only [reduced, Matrix.of_apply, row]
  rw [hs i.castSucc j.castSucc, hs i.castSucc (Fin.last n), hs j.castSucc (Fin.last n)]
  ring

private theorem extend_factor {Q : Mat K (n+1)} (hs : ∀ i j, Q i j = Q j i)
    (hd : pivot Q ≠ 0) {M : Mat K n} {D : Fin n → K}
    (he : reduced Q = Mᵀ * diagonal D * M) :
    Q = (extend M (row Q))ᵀ * diagonal (Fin.snoc D (pivot Q)) * extend M (row Q) := by
  ext i j
  rw [entry, Fin.sum_univ_castSucc]
  rcases Fin.eq_castSucc_or_eq_last i with ⟨i,rfl⟩|rfl <;>
    rcases Fin.eq_castSucc_or_eq_last j with ⟨j,rfl⟩|rfl <;>
    simp [extend, ← entry]
  · have e := congrArg (fun N : Mat K n => N i j) he
    simp only [reduced, Matrix.of_apply, entry] at e
    rw [← entry] at e
    rw [← e, hs i.castSucc (Fin.last n)]
    unfold row
    field_simp
    ring
  · rw [hs i.castSucc (Fin.last n)]
    exact (div_mul_cancel₀ _ hd).symm
  · exact (mul_div_cancel₀ _ hd).symm
  · rfl

variable [LinearOrder K] [IsStrictOrderedRing K]

def Positive (Q : Mat K n) := ∀ x : Fin n → K, x ≠ 0 → 0 < x ⬝ᵥ Q *ᵥ x

private theorem pivot_pos {Q : Mat K (n+1)} (hq : Positive Q) : 0 < pivot Q := by
  have h := hq (Pi.single (Fin.last n) 1) (by simp)
  simpa [pivot, dotProduct, mulVec, Pi.single_apply, ite_mul, mul_ite] using h

private theorem reduced_positive {Q : Mat K (n+1)} (hq : Positive Q) :
    Positive (reduced Q) := by
  intro x hx
  let t := -(row Q ⬝ᵥ x)
  let y : Fin (n+1) → K := Fin.snoc x t
  have hy : y ≠ 0 := by
    intro h
    exact hx (funext fun i => by simpa [y] using congrFun h i.castSucc)
  have last : (Q *ᵥ y) (Fin.last n) = 0 := by
    change (∑ j, Q (Fin.last n) j * y j) = 0
    rw [Fin.sum_univ_castSucc]
    simp only [y, Fin.snoc_castSucc, Fin.snoc_last, t, dotProduct, mul_neg, ← sub_eq_add_neg]
    change _ - pivot Q * _ = 0
    rw [mul_sum]
    simp_rw [← mul_assoc, row, mul_div_cancel₀ _ (pivot_pos hq).ne', sub_self]
  have first (i : Fin n) : (Q *ᵥ y) i.castSucc = (reduced Q *ᵥ x) i := by
    change (∑ j, Q i.castSucc j * y j) = _
    rw [Fin.sum_univ_castSucc]
    simp only [y, Fin.snoc_castSucc, Fin.snoc_last, t, mulVec, dotProduct, reduced,
      Matrix.of_apply, sub_mul, sum_sub_distrib, mul_neg, mul_sum, mul_assoc, ← sub_eq_add_neg]
  have h := hq y hy
  change 0 < ∑ i, y i * (Q *ᵥ y) i at h
  rw [Fin.sum_univ_castSucc, last, mul_zero, add_zero] at h
  simpa only [first, y, Fin.snoc_castSucc, dotProduct] using h

/-- Reverse elimination succeeds with positive pivots on every symmetric
positive definite matrix, in particular over the rationals and the reals. -/
theorem factor_spec (Q : Mat K n) (hs : ∀ i j, Q i j = Q j i) (hq : Positive Q) :
    let F := factor n Q
    Q = F.1ᵀ * diagonal F.2 * F.1 ∧ F.1.IsLowerTriangular ∧
      (∀ i, F.1 i i = 1) ∧ ∀ i, 0 < F.2 i := by
  induction n with
  | zero =>
    exact ⟨Subsingleton.elim _ _, fun {i} => Fin.elim0 i, fun i => Fin.elim0 i, fun i => Fin.elim0 i⟩
  | succ n ih =>
    obtain ⟨he, hl, hu, hp⟩ := ih (reduced Q) (reduced_sym hs) (reduced_positive hq)
    have hd := pivot_pos hq
    simp only [factor]
    refine ⟨extend_factor hs hd.ne' he, ?_, ?_, ?_⟩
    · intro i j hij
      change i < j at hij
      rcases Fin.eq_castSucc_or_eq_last i with ⟨i,rfl⟩|rfl
      · rcases Fin.eq_castSucc_or_eq_last j with ⟨j,rfl⟩|rfl
        · simpa [extend] using (hl (i := i) (j := j) hij)
        · simp [extend]
      · exact (hij.not_ge j.le_last).elim
    · intro i
      rcases Fin.eq_castSucc_or_eq_last i with ⟨i,rfl⟩|rfl <;> simp [extend, hu]
    · intro i
      rcases Fin.eq_castSucc_or_eq_last i with ⟨i,rfl⟩|rfl <;> simp [hp, hd]

/-- When each scaled row is stored, eliminating index i needs one division
per earlier coordinate and one multiplication and subtraction per pair. -/
abbrev Operations (n : ℕ) := Σ i : Fin n, Fin i.val ⊕ (Fin i.val × Fin i.val × Bool)

theorem operation_count (n : ℕ) :
    Fintype.card (Operations n) = ∑ i : Fin n, (i.val + i.val * i.val * 2) ∧
    Fintype.card (Operations n) ≤ 3 * n^3 := by
  have e : Fintype.card (Operations n) = ∑ i : Fin n, (i.val + i.val * i.val * 2) := by
    simp [Operations, Fintype.card_sigma, mul_assoc]
  refine ⟨e, ?_⟩
  rw [e]
  calc
    _ ≤ ∑ _ : Fin n, 3 * n^2 := by
        apply sum_le_sum
        intro i _
        nlinarith [i.isLt, Nat.mul_self_le_mul_self i.isLt.le]
    _ = _ := by simp; ring

end Elimination

private theorem Budget.pd (B : Budget n r) : B.Q.PosDef := by
  apply PosDef.of_dotProduct_mulVec_pos
  · simpa [IsHermitian] using B.symmetric
  · intro x hx
    simpa [quad] using B.pos_def hx

namespace Proposal

variable {B : Budget n r} (P : Proposal B)

private theorem gradient (t : Vec n) :
    B.residual t = (2 : ℝ) • (B.Q *ᵥ (t - P.center)) := by
  have e : B.residual P.t = (2 : ℝ) • (B.Q *ᵥ (P.t - P.center)) := by
    rw [← P.solve, B.factor, ← mulVec_mulVec, ← mulVec_mulVec, ← mulVec_smul]
    congr 1
    ext i
    simp only [Pi.smul_apply, smul_eq_mul, mulVec_diagonal, mulVec_sub, Pi.sub_apply,
      P.transformed]
    have hi := B.pivot i
    field_simp
    ring
  ext i
  simp only [Budget.residual, mulVec_sub, Pi.sub_apply, Pi.smul_apply, smul_eq_mul,
    Pi.add_apply] at e ⊢
  have ei := congrFun e i
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.add_apply] at ei
  linarith only [ei]

/-- For any second proposal t, even zero, the inverse formulas give the
same center and value as the triangular solves at the first proposal. -/
theorem inverse_form (t : Vec n) :
    P.center = t - (1/2 : ℝ) • (B.Q⁻¹ *ᵥ B.residual t) ∧
    P.value = B.lag t - (B.residual t ⬝ᵥ B.Q⁻¹ *ᵥ B.residual t) / 4 := by
  have e : B.Q⁻¹ *ᵥ B.residual t = (2 : ℝ) • (t - P.center) := by
    rw [P.gradient, mulVec_smul, mulVec_mulVec,
      nonsing_inv_mul _ (B.Q.isUnit_iff_isUnit_det.mp B.pd.isUnit), one_mulVec]
  rw [e]
  constructor
  · ext i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  · rw [Budget.lag, P.identity, P.gradient, smul_dotProduct, dotProduct_smul,
      smul_eq_mul, smul_eq_mul, dotProduct_comm (B.Q *ᵥ _), quad]
    ring

end Proposal

namespace Budget

open Filter
open scoped Topology

variable (B : Budget n r)

private def derivative (x : Vec n) : Vec n →ₗ[ℝ] ℝ where
  toFun v := ((2 : ℝ) • (B.Q *ᵥ x) + B.b) ⬝ᵥ v
  map_add' _ _ := dotProduct_add _ _ _
  map_smul' _ _ := dotProduct_smul _ _ _

private theorem along (x v : Vec n) (t : ℝ) :
    B.obj (x + t • v) = B.obj x + t * (B.derivative x v + t * quad B.Q v) := by
  change _ = B.obj x + t * ((((2 : ℝ) • (B.Q *ᵥ x) + B.b) ⬝ᵥ v) + _)
  unfold obj
  rw [B.expand_energy, dotProduct_add, dotProduct_smul, add_dotProduct, smul_dotProduct,
    dotProduct_comm (B.Q *ᵥ x), smul_eq_mul, smul_eq_mul]
  ring

/-- Every nonempty closed set admits a minimizer. The sublevel through
one feasible point fits in a compact box in transformed coordinates. -/
theorem attained {S : Set (Vec n)} (hS : IsClosed S) (hne : S.Nonempty) :
    ∃ x ∈ S, IsMinOn B.obj S x := by
  obtain ⟨y,hy⟩ := hne
  let c := (-1/2 : ℝ) • (B.Q⁻¹ *ᵥ B.b)
  have stationary : (2 : ℝ) • (B.Q *ᵥ c) + B.b = 0 := by
    unfold c
    rw [mulVec_smul, mulVec_mulVec, mul_nonsing_inv _ (B.Q.isUnit_iff_isUnit_det.mp
      B.pd.isUnit), one_mulVec, smul_smul]
    norm_num
  have energy (x : Vec n) : B.obj x = B.obj c + quad B.Q (x - c) := by
    have h := B.along c (x-c) 1
    have e : B.derivative c (x-c) = 0 := by
      change ((2 : ℝ) • (B.Q *ᵥ c) + B.b) ⬝ᵥ (x-c) = 0
      rw [stationary, zero_dotProduct]
    simpa [e] using h
  let R : Vec n := fun i => Real.sqrt ((B.obj y - B.obj c) / B.D i)
  let fromBox (v : Vec n) := B.M⁻¹ *ᵥ v + c
  let C := fromBox '' Set.Icc (-R) R
  have hc : IsCompact C := isCompact_Icc.image (show Continuous fromBox by
    unfold fromBox mulVec dotProduct
    fun_prop)
  have cover (x : Vec n) (h : B.obj x ≤ B.obj y) : x ∈ C := by
    refine ⟨B.M *ᵥ (x-c), ?_, ?_⟩
    · have bnd (i : Fin n) : |(B.M *ᵥ (x-c)) i| ≤ R i := by
        apply Real.abs_le_sqrt
        apply (le_div_iff₀ (B.pivot i)).mpr
        rw [mul_comm]
        refine le_trans ?_ (show quad B.Q (x-c) ≤ B.obj y - B.obj c by
          linarith only [h,energy x])
        rw [B.squares]
        exact single_le_sum (fun j _ => mul_nonneg (B.pivot j).le (sq_nonneg _)) (mem_univ i)
      exact ⟨fun i => (abs_le.mp (bnd i)).1, fun i => (abs_le.mp (bnd i)).2⟩
    · unfold fromBox
      rw [mulVec_mulVec, nonsing_inv_mul _ (by rw [B.det_one]; exact isUnit_one),
        one_mulVec, sub_add_cancel]
  have hcont : Continuous B.obj := by unfold obj quad mulVec dotProduct; fun_prop
  have hy' : y ∈ C ∩ S := ⟨cover y le_rfl,hy⟩
  obtain ⟨x,hx,hmin⟩ := (hc.inter_right hS).exists_isMinOn ⟨y,hy'⟩ hcont.continuousOn
  refine ⟨x,hx.2,?_⟩
  intro z hz
  rcases le_total (B.obj z) (B.obj y) with h|h
  · exact hmin ⟨cover z h,hz⟩
  · exact (hmin hy').trans h

/-- A nonempty affine relaxation, with any box bounds included as rows,
has nonnegative multipliers attaining the exact continuous minimum. No
constraint qualification or independence of the active rows is required. -/
theorem affine_duality {ι : Type*} [Fintype ι] (a : ι → Vec n →ₗ[ℝ] ℝ) (d : ι → ℝ)
    (hne : ∃ x, ∀ i, d i ≤ a i x) :
    ∃ (x : Vec n) (w : ι → ℝ), (∀ i, d i ≤ a i x) ∧ (∀ i, 0 ≤ w i) ∧ (∀ i, w i * (a i x - d i) = 0) ∧
      (∀ z, (∀ i, d i ≤ a i z) → B.obj x ≤ B.obj z) ∧
      ∀ z, B.obj z - ∑ i, w i * (a i z - d i) = B.obj x + quad B.Q (z - x) := by
  have hc : IsClosed {x | ∀ i, d i ≤ a i x} := by
    rw [Set.ofPred_forall]
    exact isClosed_iInter fun i => isClosed_le continuous_const
      (a i).continuous_of_finiteDimensional
  obtain ⟨x,hx,hmin⟩ := B.attained hc hne
  change ∀ i, d i ≤ a i x at hx
  let s (i : ι) := a i x - d i
  have first (v : Vec n) (hv : ∀ i, s i = 0 → 0 ≤ a i v) :
      0 ≤ B.derivative x v := by
    have hs : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ i, 0 ≤ s i + t * a i v :=
      eventually_all.mpr fun i => small_step _ _ (sub_nonneg.mpr (hx i)) (hv i)
    have h : Continuous (fun t : ℝ => B.derivative x v + t * quad B.Q v) := by fun_prop
    have ht : Tendsto (fun t : ℝ => B.derivative x v + t * quad B.Q v)
        (𝓝[>] 0) (𝓝 (B.derivative x v)) := by
      simpa using (h.continuousWithinAt (x := 0) (s := Set.Ioi 0)).tendsto
    apply ge_of_tendsto ht
    filter_upwards [self_mem_nhdsWithin,hs] with t ht' hs'
    have hf (i : ι) : d i ≤ a i (x + t • v) := by
      rw [map_add, map_smul, smul_eq_mul]
      unfold s at hs'
      linarith only [hs' i]
    have hm : B.obj x ≤ B.obj (x + t • v) := hmin hf
    rw [B.along] at hm
    exact nonneg_of_mul_nonneg_right (by linarith only [hm]) ht'
  obtain ⟨w, hw, hc', hg⟩ := finite_farkas a s (B.derivative x) first
  refine ⟨x,w,hx,hw,hc',fun _ h => hmin h,?_⟩
  intro z
  have e := B.along x (z-x) 1
  rw [one_smul, add_sub_cancel, hg] at e
  have hs : (∑ i, w i * a i (z-x)) = ∑ i, w i * (a i z - d i) := by
    apply sum_congr rfl
    intro i _
    rw [map_sub]
    have h := hc' i
    unfold s at h
    linarith only [h]
  rw [hs] at e
  linarith only [e]

end Budget


variable {B : Budget n r}

namespace Proposal

variable (P : Proposal B)

open scoped Classical in
/-- Count the candidate children at level l in the recursion of enumerate,
including children rejected by their own prefix tests. -/
def candidates (P : Proposal B) (T Δ : ℝ) (l : Fin n) (k : ℕ) (p : Tuple n) : ℕ :=
  if h : k < n then
    let i : Fin n := ⟨k,h⟩
    let box := Icc (B.l i) (B.u i)
    if i = l then box.card else
    ∑ z ∈ box.filter (fun z => ¬P.skipped T Δ i p z),
      P.candidates T Δ l (k+1) (Function.update p i z)
  else 0
termination_by n-k

private theorem level_bound (P : Proposal B) (T Δ : ℝ) (l : Fin n) (k : ℕ) (p : Tuple n) (hk : k ≤ l.val) :
    P.candidates T Δ l k p ≤ ∏ j ∈ univ.filter (fun j : Fin n => k ≤ j.val ∧ j ≤ l),
      (B.u j + 1 - B.l j).toNat := by
  classical
  have hn := hk.trans_lt l.isLt
  let i : Fin n := ⟨k,hn⟩
  let F (k : ℕ) := univ.filter (fun j : Fin n => k ≤ j.val ∧ j ≤ l)
  let W (j : Fin n) := (B.u j + 1 - B.l j).toNat
  rw [candidates, dite_eq_left hn]
  dsimp only
  by_cases hi : i = l
  · have e : F k = {l} := by
      ext j
      have h := congrArg Fin.val hi
      change k = l.val at h
      simp only [F, mem_filter, mem_univ, true_and, mem_singleton, Fin.ext_iff]
      omega
    change _ ≤ ∏ j ∈ F k, W j
    rw [ite_eq_left hi, e, prod_singleton]
    simpa [i, W, Int.card_Icc] using (show W i ≤ W l from le_of_eq (congrArg W hi))
  · have hh : k+1 ≤ l.val := Nat.lt_of_le_of_ne hk (fun e => hi (Fin.ext e))
    have e : F k = insert i (F (k+1)) := by
      ext j
      simp [F, Fin.ext_iff, i]
      omega
    let S := (Icc (B.l i) (B.u i)).filter (fun z => ¬ P.skipped T Δ i p z)
    have hc : S.card ≤ W i := (card_le_card (filter_subset _ _)).trans_eq (Int.card_Icc _ _)
    change _ ≤ ∏ j ∈ F k, W j
    rw [ite_eq_right hi, e, prod_insert (by simp [F,i])]
    calc
      _ ≤ ∑ _ ∈ S, ∏ j ∈ F (k+1), W j := by
        apply sum_le_sum
        intro z _
        exact P.level_bound T Δ l (k+1) (Function.update p i z) hh
      _ ≤ _ := by rw [sum_const, smul_eq_mul]; exact Nat.mul_le_mul_right _ hc
termination_by n-k

/-- A bound for every round, counting candidate prefixes with multiplicity. -/
theorem enumeration_count (T Δ : ℝ) :
    (∑ l : Fin n, P.candidates T Δ l 0 0) ≤
      ∑ l : Fin n, ∏ j ∈ univ.filter (fun j => j ≤ l), (B.u j + 1 - B.l j).toNat := by
  apply sum_le_sum
  intro l _
  simpa using P.level_bound T Δ l 0 0 (Nat.zero_le _)

end Proposal

namespace Trace

variable {P : Proposal B} {rows : Tuple n → Prop} {T Δ : ℝ} {L : Finset (Tuple n)}

/-- Previously pruned children and leaves remain excluded when the cutoff
is reduced without changing the allowances. -/
theorem shrink {k : ℕ} {p : Tuple n} {T' : ℝ} (tr : Trace P rows T Δ L k p)
    (h : T' ≤ T) : Trace P rows T' Δ L k p := by
  induction tr with
  | leaf p ht =>
    apply Trace.leaf
    rcases ht with ht|ht|⟨W,lb,hw,hb,hcut⟩
    · exact Or.inl ht
    · exact Or.inr (Or.inl ht)
    · exact Or.inr (Or.inr ⟨W,lb,h.trans hw,hb,hcut⟩)
  | step i p _ ih =>
    apply Trace.step
    intro z hl hu hs
    apply ih z hl hu
    exact fun ⟨a,W,d,hw,hd,hcut,hz⟩ => hs ⟨a,W,d,h.trans hw,hd,hcut,hz⟩

/-- Bounds that accept the whole integrality neighborhood keep every
accepted point at or below the incumbent, including the incumbent itself. -/
theorem fixed_bounds {U z : ℝ} {x p : Tuple n} {y τ : Vec n} (tr : Trace P rows T Δ L 0 0)
    (hU : U ≤ T) (only : ∀ q ∈ L, B.obj (realTuple q) ≤ U + Δ → q = x)
    (hp : eligible B rows p) (ho : B.obj (realTuple p) ≤ z + Δ) (hz : z ≤ U)
    (hr : ∀ i, |y i - realTuple p i| ≤ τ i) (accept : Fin n → ℝ → Prop)
    (wide : ∀ i w, |w - realTuple x i| ≤ τ i → accept i w) :
    ∀ i, accept i (y i) := by
  rw [tr.fixing hU only hp ho hz] at hr
  exact fun i => wide i _ (hr i)

end Trace


namespace Budget

variable (B : Budget n r)

/-- Equality of leading transformed entries forces equality of leading
coordinates, because the first differing entry has coefficient one. -/
private theorem leading {k : ℕ} {x y : Vec n}
    (h : ∀ i ∈ assigned n k, (B.M *ᵥ x) i = (B.M *ᵥ y) i) :
    ∀ i ∈ assigned n k, x i = y i := by
  intro i hi
  by_contra hne
  let S := (assigned n k).filter (fun j => x j ≠ y j)
  obtain ⟨j,hj,hm⟩ := exists_min_image S id ⟨i,mem_filter.mpr ⟨hi,hne⟩⟩
  obtain ⟨hj,hxy⟩ := mem_filter.mp hj
  have hz : (B.M *ᵥ (x-y)) j = 0 := by
    rw [mulVec_sub, Pi.sub_apply, h j hj, sub_self]
  change (∑ l, B.M j l * (x-y) l) = 0 at hz
  rw [sum_eq_single_of_mem j (mem_univ j), B.unit, one_mul, Pi.sub_apply] at hz
  · exact hxy (sub_eq_zero.mp hz)
  · intro l _ hlj
    rcases lt_or_gt_of_ne hlj with hl|hl
    · have he : x l = y l := by
        by_contra hf
        have hl' : l ∈ assigned n k :=
          mem_filter.mpr ⟨mem_univ _, lt_trans hl (mem_filter.mp hj).2⟩
        exact hl.not_ge (hm l (mem_filter.mpr ⟨hl',hf⟩))
      simp [he]
    · have : B.M j l = 0 := B.lower hl
      rw [this, zero_mul]

abbrev Free (K : Finset (Fin n)) := {i : Fin n // i ∉ K}

def variance (K : Finset (Fin n)) (j : Fin r) : ℝ :=
  let a : Free K → ℝ := fun i => B.A j i
  let G : Matrix (Free K) (Free K) ℝ := B.Q.submatrix Subtype.val Subtype.val
  a ⬝ᵥ G⁻¹ *ᵥ a

/-- A nonconstant row has strictly positive free-block variance. Extending
its free-block solve by zero gives the vector used in the one-row test. -/
theorem free_solve (K : Finset (Fin n)) (j : Fin r)
    (ha : ∃ i ∉ K, B.A j i ≠ 0) :
    0 < B.variance K j ∧ ∃ u : Vec n, (∀ i ∈ K, u i = 0) ∧
      (∀ i ∉ K, (B.Q *ᵥ u) i = B.A j i) ∧ quad B.Q u = B.variance K j := by
  let a : Free K → ℝ := fun i => B.A j i
  let G : Matrix (Free K) (Free K) ℝ := B.Q.submatrix Subtype.val Subtype.val
  let v := G⁻¹ *ᵥ a
  let u : Vec n := fun i => if h : i ∉ K then v ⟨i,h⟩ else 0
  have hG : G.PosDef := B.pd.submatrix Subtype.val_injective
  have hf : G *ᵥ v = a := by
    rw [show v = G⁻¹ *ᵥ a from rfl, mulVec_mulVec,
      mul_nonsing_inv _ (G.isUnit_iff_isUnit_det.mp hG.isUnit), one_mulVec]
  have hs (f : Vec n) : f ⬝ᵥ u = (fun i : Free K => f i) ⬝ᵥ v := by
    unfold dotProduct
    rw [← Fintype.sum_subtype_add_sum_subtype (fun i => i ∉ K)]
    rw [sum_eq_zero (s := (univ : Finset {i : Fin n // ¬ i ∉ K})) (f := fun i => f i * u i)
      (fun i _ => by unfold u; rw [dite_eq_right i.property, mul_zero]), add_zero]
    apply sum_congr rfl
    intro i _
    unfold u
    rw [dite_eq_left i.property]
  have solve (i : Fin n) (hi : i ∉ K) : (B.Q *ᵥ u) i = B.A j i :=
    (hs (B.Q i)).trans (congrFun hf ⟨i,hi⟩)
  have hu : u ≠ 0 := by
    obtain ⟨i,hi,hne⟩ := ha
    intro h
    have e := solve i hi
    rw [h, mulVec_zero, Pi.zero_apply] at e
    exact hne e.symm
  have he : quad B.Q u = B.variance K j := by
    rw [quad, dotProduct_comm, hs]
    exact congrArg (fun w => w ⬝ᵥ v) (funext fun i : Free K => solve i i.property)
  exact ⟨he ▸ B.pos_def hu,u,fun i h => by simp [u,h],solve,he⟩

end Budget

namespace Proposal

variable (P : Proposal B)

/-- Solving for zero trailing transformed entries gives the exact minimum
of the frozen Lagrangian with the assigned bound costs restored. The
excess of every other completion is its squared distance in Q. -/
theorem prefix_minimum (k : ℕ) (p : Tuple n) :
    ∃ x : Vec n, (∀ i ∈ assigned n k, x i = realTuple p i) ∧
      (∀ i ∉ assigned n k, (B.Q *ᵥ (x - P.center)) i = 0) ∧
      P.spent k p = quad B.Q (x - P.center) +
        (∑ i ∈ assigned n k, B.boundCost i (x i)) ∧
      ∀ y : Vec n, (∀ i ∈ assigned n k, y i = x i) →
        B.lag y + (∑ i ∈ assigned n k, B.boundCost i (y i)) =
          P.value + P.spent k p + quad B.Q (y-x) := by
  let v := B.M *ᵥ (realTuple p - P.center)
  have hm : IsUnit B.M := by rw [isUnit_iff_isUnit_det, B.det_one]; exact isUnit_one
  obtain ⟨d,hd⟩ := (mulVec_surjective_iff_isUnit.mpr hm)
    (fun i => if i ∈ assigned n k then v i else 0)
  let x := d + P.center
  have hx : x - P.center = d := add_sub_cancel_right _ _
  have fixed (i : Fin n) (hi : i ∈ assigned n k) : x i = realTuple p i := by
    have h := B.leading (x := x - P.center) (y := realTuple p - P.center) (k := k)
      (fun j hj => by simp [hx, hd, hj, v]) i hi
    simp only [Pi.sub_apply] at h
    exact sub_left_inj.mp h
  have station (i : Fin n) (hi : i ∉ assigned n k) :
      (B.Q *ᵥ (x - P.center)) i = 0 := by
    rw [B.factor, ← mulVec_mulVec, ← mulVec_mulVec, hx, hd]
    rw [mulVec, dotProduct]
    apply sum_eq_zero
    intro j _
    by_cases hj : j ∈ assigned n k
    · have e : B.M j i = 0 := by
        apply B.lower
        change j < i
        simp [assigned] at hi hj
        omega
      rw [transpose_apply, e, zero_mul]
    · simp [mulVec_diagonal,hj]
  have spent' : P.spent k p = quad B.Q (x - P.center) +
        (∑ i ∈ assigned n k, B.boundCost i (x i)) := by
    have hq : quad B.Q (x - P.center) = ∑ i ∈ assigned n k, B.D i * (v i)^2 := by
      rw [B.squares,hx,hd]
      exact (sum_subset (subset_univ _) (fun i _ hi => by simp [hi])).symm.trans
        (sum_congr rfl fun i hi => by simp [hi])
    rw [hq, ← sum_add_distrib]
    exact sum_congr rfl fun i hi => by rw [fixed i hi]; rfl
  refine ⟨x,fixed,station,spent',?_⟩
  intro y hy
  have hz : (y-x) ⬝ᵥ B.Q *ᵥ (x - P.center) = 0 := by
    apply sum_eq_zero
    intro i _
    by_cases hi : i ∈ assigned n k
    · simp [hy i hi]
    · rw [station i hi,mul_zero]
  have he := B.expand_energy (x-P.center) (y-x) 1
  rw [one_smul,hz,show x-P.center+(y-x) = y-P.center by abel] at he
  have hb : (∑ i ∈ assigned n k, B.boundCost i (y i)) =
      ∑ i ∈ assigned n k, B.boundCost i (x i) :=
    sum_congr rfl fun i hi => congrArg _ (hy i hi)
  rw [Budget.lag,P.identity,hb,spent']
  linarith only [he]

/-- The one-row bound for a prefix requires no supplied linear solves. -/
theorem prefix_row (k : ℕ) (p : Tuple n) (j : Fin r)
    (ha : ∃ i ∉ assigned n k, B.A j i ≠ 0) :
    ∃ x : Vec n, (∀ i ∈ assigned n k, x i = realTuple p i) ∧
      (∀ i ∉ assigned n k, (B.Q *ᵥ (x - P.center)) i = 0) ∧
      ∀ y : Vec n, (∀ i ∈ assigned n k, y i = x i) → B.inBox y → B.side y →
        P.value + P.spent k p +
          rowFloor ((B.A *ᵥ x) j - B.d j) (B.variance (assigned n k) j) (B.ω j) ≤ B.obj y := by
  obtain ⟨x,hx,hs,he,_⟩ := P.prefix_minimum k p
  obtain ⟨hv,u,_,hu,hq⟩ := B.free_solve (assigned n k) j ha
  refine ⟨x,hx,hs,?_⟩
  intro y hy hb hr
  rw [he, ← hq, ← add_assoc]
  exact P.row_test _ _ x u y hy hs hu (hq.symm ▸ hv) hb hr

end Proposal


/-- Combine the carrier enclosure and both displacement bounds at a point
whose reported objective z is at most the cutoff. -/
theorem Budget.carrier_allowance (B : Budget n r) {x y X τ : Vec n} {T z m A β κ : ℝ}
    (hb : 0 ≤ β) (h1 : β < 1) (hm : ∀ w, m ≤ B.obj w)
    (hg : B.obj y ≤ z + κ + (A + β * |z|)) (hz : z ≤ T)
    (h : ∀ i, |y i - x i| ≤ τ i) (hX : ∀ i, |x i| ≤ X i) :
    let Z := max |T| (max 0 (κ+A-m) / (1-β))
    let E := A + β * Z
    let F := T + κ + E
    B.obj x ≤ z + (κ + E + min (shift B.Q B.b X τ)
      (2 * Real.sqrt ((F-m) * energyError B.Q τ) + energyError B.Q τ)) := by
  intro Z E F
  obtain ⟨hZ,hF⟩ := carrier_range hb h1 (hm y) hg hz
  have he : B.obj y ≤ z + κ + E :=
    hg.trans (add_le_add_right (add_le_add_right (mul_le_mul_of_nonneg_left hZ hb) _) _)
  have hs : ∀ i j, B.Q i j = B.Q j i := fun i j => congrArg (fun M => M j i) B.symmetric
  have hd : |B.obj x - B.obj y| ≤ shift B.Q B.b X τ := displacement _ _ _ hs h hX
  have hq := B.objective_shift (x := x) (τ := τ) hm hF (fun i => by rw [abs_sub_comm]; exact h i)
  have hmin := (abs_le.mp (le_min hd hq)).2
  change B.obj x - B.obj y ≤ min _ (2 * Real.sqrt ((F-m) * energyError B.Q τ) +
    energyError B.Q τ) at hmin
  linarith only [he,hmin]

/-- Restoring binary diagonals leaves the exact binary objective unchanged.
The live and restored polynomials differ by at most the stated charge on
the integrality neighborhood. -/
theorem binary_restoration (S : Finset (Fin n)) (d x y τ : Vec n)
    (bin : ∀ i ∈ S, x i = 0 ∨ x i = 1) (hr : ∀ i ∈ S, |y i - x i| ≤ τ i) :
    (∑ i ∈ S, d i * ((x i)^2 - x i)) = 0 ∧
    |∑ i ∈ S, d i * ((y i)^2 - y i)| ≤ ∑ i ∈ S, |d i| * τ i * (1 + τ i) := by
  constructor
  · apply sum_eq_zero
    intro i hi
    rcases bin i hi with h|h <;> simp [h]
  · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
    intro i hi
    rw [abs_mul, mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
    have h := hr i hi
    have ht := (abs_nonneg _).trans h
    rw [show y i ^2 - y i = y i * (y i - 1) by ring, abs_mul]
    rcases bin i hi with hx|hx
    · rw [hx,sub_zero] at h
      exact mul_le_mul h ((abs_sub _ _).trans (by rw [abs_one,add_comm]; exact add_le_add_right h _))
        (abs_nonneg _) ht
    · rw [hx] at h
      rw [mul_comm]
      have hi' := (abs_sub_abs_le_abs_sub (y i) 1).trans h
      rw [abs_one] at hi'
      exact mul_le_mul h (by linarith only [hi']) (abs_nonneg _) ht


/-- Even one exact enumeration may have exponentially many surviving
tuples. On the binary cube with identity curvature, a budget of n suffices
for every assignment. This concerns enumeration with no work limit. -/
theorem exponential_round (n : ℕ) :
    ∃ (B : Budget n 0) (P : Proposal B), ∀ T Δ : ℝ, (n : ℝ) ≤ T + Δ →
      2^n ≤ (enumerate P (fun _ => True) T Δ 0 0).card := by
  let B : Budget n 0 :=
    { Q := 1, b := 0, c := 0, M := 1, D := fun _ => 1
      l := fun _ => 0, u := fun _ => 1
      A := 0, d := 0, ω := 0, lo := 0, hi := 0
      factor := by simp
      lower := by
        intro i j h
        change i < j at h
        simp [h.ne]
      unit := by simp
      pivot := fun _ => one_pos
      rows := fun _ => le_rfl
      left := fun _ => le_rfl
      right := fun _ => le_rfl }
  obtain ⟨P,_⟩ := proposal_exists B 0
  refine ⟨B,P,?_⟩
  intro T Δ h
  let x (v : Fin n → Bool) : Tuple n := fun i => if v i then 1 else 0
  have inj : Function.Injective x := by
    intro v w h
    ext i
    have hi := congrFun h i
    cases hv : v i <;> cases hw : w i <;> simp_all only [x, Bool.false_eq_true,
      ite_false, ite_true, zero_ne_one, one_ne_zero]
  have sub : univ.image x ⊆ enumerate P (fun _ => True) T Δ 0 0 := by
    intro p hp
    obtain ⟨v,_,rfl⟩ := mem_image.mp hp
    apply (enumerate_iff _).mpr
    refine ⟨⟨?_,fun i => Fin.elim0 i,trivial⟩, le_trans ?_ h⟩
    · intro i
      cases hv : v i <;> simp [B,realTuple,x,hv]
    · simp only [Budget.obj, B, quad, one_mulVec, zero_dotProduct, add_zero]
      calc
        _ ≤ ∑ _ : Fin n, (1 : ℝ) := by
          apply sum_le_sum
          intro i _
          cases hv : v i <;> simp [x,realTuple,hv]
        _ = _ := by simp
  simpa [card_image_of_injective _ inj] using card_le_card sub

end Minlp.DualGap
