module

public import Minlp.Pedigree
public import Mathlib.Data.Nat.Prime.Basic

@[expose] public section

/-!
# Lattice construction for pedigrees of arbitrary depth

Parent edges decrease a natural-number rank. The inverse recurrence therefore
stabilizes after the depth of the pedigree. This gives nonnegative dyadic
entries and a least denominator for each selectable column. The certificate
check uses only the individual and the parents at either endpoint.
-/

noncomputable section
namespace Minlp.Pedigree.Deep
open Matrix Finset
open scoped Matrix

variable {κ ι : Type*} [Fintype κ] [DecidableEq κ]

/-- The first n generations of ancestors, including the individual itself. -/
def table (P : Matrix κ κ ℝ) : ℕ → Matrix κ κ ℝ
  | 0 => 1
  | n+1 => 1 + P * table P n

variable (P : Matrix κ κ ℝ)

private theorem commutes (n : ℕ) : table P n * P = P * table P n := by
  induction n with
  | zero => simp [table]
  | succ n ih => simp [table, Matrix.add_mul, Matrix.mul_add, Matrix.mul_assoc, ih]

private theorem stable (rank : κ → ℕ)
    (lower : ∀ i j, P i j ≠ 0 → rank j < rank i) (n : ℕ) (i : κ) (hi : rank i ≤ n)
    (j : κ) : table P (n+1) i j = table P n i j := by
  induction n generalizing i with
  | zero =>
    have empty (k : κ) : P i k = 0 := by
      by_contra h
      have := lower i k h
      omega
    simp [table, empty]
  | succ n ih =>
    rw [table, Matrix.add_apply, Matrix.mul_apply]
    conv_rhs => rw [table, Matrix.add_apply, Matrix.mul_apply]
    refine congrArg (_ + ·) (sum_congr rfl fun k _ => ?_)
    by_cases hk : P i k = 0
    · simp [hk]
    · rw [ih k (by have := lower i k hk; omega)]

theorem inverse (rank : κ → ℕ)
    (lower : ∀ i j, P i j ≠ 0 → rank j < rank i) (n : ℕ) (depth : ∀ i, rank i ≤ n) :
    table P n * (1 - P) = 1 ∧ (1 - P) * table P n = 1 := by
  have eq : 1 + P * table P n = table P n := by
    ext i j
    exact stable P rank lower n i (depth i) j
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul, commutes]
  exact ⟨sub_eq_iff_eq_add.mpr eq.symm, sub_eq_iff_eq_add.mpr eq.symm⟩

theorem dyadic (half : ∀ i j, P i j = 0 ∨ P i j = 1/2) (n : ℕ) (i j : κ) :
    0 ≤ table P n i j ∧ ∃ m : ℤ, (2:ℝ)^n * table P n i j = m := by
  induction n generalizing i with
  | zero =>
    refine ⟨?_, if i = j then 1 else 0, ?_⟩ <;> simp [table, Matrix.one_apply]
    split <;> norm_num
  | succ n ih =>
    rw [table, Matrix.add_apply, Matrix.mul_apply]
    refine ⟨add_nonneg (by simp [Matrix.one_apply]; split <;> norm_num) (sum_nonneg fun k _ =>
      mul_nonneg (by rcases half i k with h|h <;> norm_num [h]) (ih k).1), ?_⟩
    choose m hm using fun k => (ih k).2
    refine ⟨(if i = j then (2:ℤ)^(n+1) else 0) +
      ∑ k, if P i k = 0 then 0 else m k, ?_⟩
    rw [mul_add, Finset.mul_sum, Int.cast_add, Int.cast_sum]
    congr 1
    · simp [Matrix.one_apply]
    · refine sum_congr rfl fun k _ => ?_
      rcases half i k with h|h
      · simp [h]
      · simp [h, ← hm, pow_succ]
        ring

/-- Embed the selectable coordinates into the full pedigree. -/
def selection (f : ι → κ) : Matrix κ ι ℝ := Matrix.of fun i j => if i = f j then 1 else 0

/-- Obtain the sparse recurrence, the Gram identity on the selectable
submatrix, and a common lattice from the parent matrix alone and the
diagonal certificate. -/
theorem factor_lattice (rank : κ → ℕ) (n : ℕ) (depth : ∀ i, rank i ≤ n)
    (lower : ∀ i j, P i j ≠ 0 → rank j < rank i)
    (half : ∀ i j, P i j = 0 ∨ P i j = 1/2)
    (A : Matrix κ κ ℝ) (D : κ → ℝ) (cert : (1-P) * A * (1-P)ᵀ = diagonal D)
    (f : ι → κ) :
    let F := selection f
    let B := (table P n)ᵀ * F
    (1-P)ᵀ * B = F ∧ Fᵀ * A * F = Bᵀ * diagonal D * B ∧
      ∀ k i, 0 ≤ B k i ∧ ∃ m : ℤ, (2:ℝ)^n * B k i = m := by
  intro F B
  obtain ⟨recurrence, gram⟩ := inverse_certificate (1-P) (table P n) A F D
    (inverse P rank lower n depth).1 cert
  refine ⟨recurrence, gram, fun k i => ?_⟩
  simpa [B, F, selection, Matrix.mul_apply] using dyadic P half n (f i) k

/-- The least positive denominator divides every other one. In particular
the least denominator of a column is a power of two bounded by the depth. -/
theorem least_scale (t : ι → ℝ) (n : ℕ)
    (clear : ∀ i, ∃ m : ℤ, (2:ℝ)^n * t i = m) :
    ∃ k ≤ n, (∀ i, ∃ m : ℤ, (2:ℝ)^k * t i = m) ∧
      ∀ d : ℕ, (∀ i, ∃ m : ℤ, (d:ℝ) * t i = m) → 2^k ∣ d := by
  classical
  let good (d : ℕ) := 0 < d ∧ ∀ i, ∃ m : ℤ, (d:ℝ) * t i = m
  have h₂ : good (2^n) := ⟨by positivity, by simpa using clear⟩
  have existsGood : ∃ d, good d := ⟨_, h₂⟩
  let d := Nat.find existsGood
  have hd : good d := Nat.find_spec existsGood
  have dvd (q : ℕ) (hq : ∀ i, ∃ m : ℤ, (q:ℝ) * t i = m) : d ∣ q := by
    rw [Nat.dvd_iff_mod_eq_zero]
    by_contra hn
    refine (Nat.find_min existsGood (Nat.mod_lt q hd.1)) ⟨Nat.pos_of_ne_zero hn, ?_⟩
    intro i
    obtain ⟨x, hx⟩ := hq i
    obtain ⟨y, hy⟩ := hd.2 i
    refine ⟨x - (q/d:ℕ) * y, ?_⟩
    have eq : (q % d : ℕ) + (d:ℝ) * (q/d:ℕ) = (q:ℝ) := by
      exact_mod_cast Nat.mod_add_div q d
    rw [Int.cast_sub, Int.cast_mul, Int.cast_natCast, ← hx, ← hy]
    linarith only [congrArg (· * t i) eq]
  obtain ⟨k, hk, he⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp (dvd _ h₂.2)
  exact ⟨k, hk, by simpa [he] using hd.2, by simpa [he] using dvd⟩

/-- A row of I minus the parent matrix uses at most three entries. -/
def family (i : κ) := insert i (univ.filter fun j => P i j ≠ 0)

theorem sparse_check (A : Matrix κ κ ℝ)
    (parents : ∀ i, (univ.filter fun j => P i j ≠ 0).card ≤ 2) :
    let N := 1-P
    (∀ i j, (N * A * Nᵀ) i j =
      ∑ p ∈ family P i ×ˢ family P j, N i p.1 * A p.1 p.2 * N j p.2) ∧
    (∑ i, ∑ j, (family P i ×ˢ family P j).card) ≤ 9 * Fintype.card κ ^ 2 := by
  intro N
  have zero (i j) (h : j ∉ family P i) : N i j = 0 := by
    simp only [family, mem_insert, mem_filter, mem_univ, true_and, not_or, not_not] at h
    simp [N, Ne.symm h.1, h.2]
  have size (i) : (family P i).card ≤ 3 := by
    exact (card_insert_le ..).trans (Nat.succ_le_succ (parents i))
  constructor
  · intro i j
    rw [Matrix.mul_apply, sum_product, sum_comm]
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Finset.sum_mul]
    refine (sum_subset (subset_univ (family P j)) (fun k _ hk => ?_)).symm.trans ?_
    · simp [zero j k hk]
    · exact sum_congr rfl (fun k _ => (sum_subset (subset_univ (family P i))
        (fun l _ hl => by simp [zero i l hl])).symm)
  · refine (sum_le_sum (fun i _ => sum_le_sum (fun j _ =>
        show (family P i ×ˢ family P j).card ≤ 9 by
          rw [card_product]
          exact Nat.mul_le_mul (size i) (size j)))).trans ?_
    simp [sq]
    exact le_of_eq (by ring)

/-- The two neighboring chords are the only ones tight at an integer
aggregate when its weight is positive. -/
theorem contact {D d y : ℝ} (hD : 0 < D) (hd : 0 < d) {m : ℤ}
    (hm : d*y = m) (j : ℤ) :
    D*y^2 = weightedChord D d j y ↔ j = m-1 ∨ j = m := by
  rw [← sub_eq_zero, weighted_gap hd, hm, div_eq_zero_iff]
  simp only [mul_eq_zero, hD.ne', false_or, pow_ne_zero 2 hd.ne', or_false, sub_eq_zero]
  rw [← Int.cast_sub, ← Int.cast_one (R := ℝ), Int.cast_inj, Int.cast_inj]
  omega

/-- Separation remains valid outside the nominal interval when an
accepted aggregate can move slightly beyond either endpoint. -/
theorem clipped {D d : ℝ} (hD : 0 ≤ D) (y : ℝ) {U : ℤ} (hu : 1 ≤ U) :
    let j := max 0 (min (U-1) ⌊d*y⌋)
    j ∈ Ico 0 U ∧ ∀ l ∈ Ico 0 U, weightedChord D d l y ≤ weightedChord D d j y := by
  intro j
  refine ⟨mem_Ico.mpr (by unfold j; omega), fun l hl => ?_⟩
  obtain ⟨hl₀, hl₁⟩ := mem_Ico.mp hl
  apply mul_le_mul_of_nonneg_left _ (div_nonneg hD (sq_nonneg _))
  rw [← sub_nonpos, show chord l (d*y) - chord j (d*y) =
    ((l:ℝ) - j)*(2*(d*y)-l-j-1) by unfold chord; ring]
  rcases lt_trichotomy l j with h|h|h
  · have hj : (j:ℝ) ≤ d*y := (Int.cast_le.mpr
        (show j ≤ ⌊d*y⌋ by unfold j at *; omega)).trans (Int.floor_le _)
    have ls : (l:ℝ)+1 ≤ j := by exact_mod_cast (show l+1 ≤ j by omega)
    exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
  · simp [h]
  · have hj : d*y < (j:ℝ)+1 := (Int.lt_floor_add_one _).trans_le
      (add_le_add_left (Int.cast_le.mpr (show ⌊d*y⌋ ≤ j by unfold j at *; omega)) _)
    have ls : (j:ℝ)+1 ≤ l := by exact_mod_cast (show j+1 ≤ l by omega)
    exact mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)

variable [Fintype ι]

/-- A clearing denominator gives an integral upper endpoint and maps
every binary selection into the enclosed lattice. -/
theorem lattice (t : ι → ℝ) (ht : ∀ i, 0 ≤ t i) {d : ℝ} (hd : 0 < d)
    (clear : ∀ i, ∃ m : ℤ, d * t i = m) :
    ∃ U : ℤ, d * (∑ i, t i) = U ∧
      ∀ r, Binary r → ∃ m ∈ Icc (0:ℤ) U, d * (t ⬝ᵥ r) = m := by
  choose z hz using clear
  have eq : d * (∑ i, t i) = (∑ i, z i : ℤ) := by
    simp only [mul_sum, hz, Int.cast_sum]
  refine ⟨_, eq, fun r hr => ?_⟩
  have integ := integral_load (fun i => d * t i) hr (fun i => ⟨z i, hz i⟩)
  have bound := box_bounds (fun i => d * t i) hr
  obtain ⟨m, hm⟩ := integ
  have pos (i) := mul_nonneg hd.le (ht i)
  simp only [min_eq_left (pos _), max_eq_right (pos _), sum_const_zero,
    ← Finset.mul_sum, eq, hm, Set.mem_Icc] at bound
  refine ⟨m, mem_Icc.mpr (by exact_mod_cast bound), ?_⟩
  rw [← smul_eq_mul, ← smul_dotProduct]
  exact hm

/-- Use one common budget for any subset of the cells. Unit columns are
represented by the chord through zero, then folded into the affine sum.
The maximum with zero makes the slope bound valid also for empty columns. -/
theorem paid_extension (S : Matrix ι ι ℝ) (B F : Matrix κ ι ℝ) (N : Matrix κ κ ℝ)
    (D d : κ → ℝ) (U : κ → ℤ) (J : κ → Finset ℤ) (units : Finset κ)
    (recurrence : Nᵀ * B = F) (hB : ∀ k i, 0 ≤ B k i)
    (clear : ∀ k i, ∃ m : ℤ, d k * B k i = m) (hd : ∀ k, 0 < d k)
    (hD : ∀ k, 0 ≤ D k) (cells : ∀ k, J k ⊆ Ico 0 (U k))
    (unit : ∀ k ∈ units, d k = 1 ∧ 0 ∈ J k)
    {x r e : ι → ℝ} (hr : Binary r) (he : ∀ i, |x i - r i| ≤ e i)
    {θ Γ : ℝ} (accepted : quad S r ≤ θ + Γ) :
    let y := B *ᵥ x
    let w := fun k => charge (D k) (d k) (y k) (J k)
    let η := B *ᵥ e
    let H := fun k => ∑ i, B k i
    let M := fun k => max 0 (D k * (2 * U k - 1) / d k)
    Nᵀ *ᵥ y = F *ᵥ x ∧
    (∀ k, y k ∈ Set.Icc (-η k) (H k + η k) ∧
      w k ∈ Set.Icc 0 (D k * (H k)^2 + M k * η k) ∧
      ∀ j ∈ J k, weightedChord (D k) (d k) j (y k) ≤ w k) ∧
    (∑ k, if k ∈ units then D k * y k else w k) ≤
      θ + Γ + allowance (Bᵀ * diagonal D * B - S) + ∑ k, M k * η k := by
  intro y w η H M
  have slopes (k) (j) (hj : j ∈ J k) :
      D k / d k ^ 2 * (2*j+1) * d k ∈ Set.Icc (0:ℝ) (M k) := by
    obtain ⟨lo, hi⟩ := mem_Ico.mp (cells k hj)
    have h := slope_bound (hD k) (hd k) lo hi
    exact ⟨h.1, h.2.trans (le_max_right ..)⟩
  obtain ⟨recEq, box, budget⟩ := extension S B F N D d M J recurrence hB clear hd hD
    (fun _ => le_max_left ..) slopes hr he accepted
  refine ⟨recEq, box, le_trans (sum_le_sum fun k _ => ?_) budget⟩
  split
  · rename_i hk
    obtain ⟨d1, zero⟩ := unit k hk
    have h := (box k).2.2 0 zero
    rw [d1] at h
    exact fold_unit h
  · exact le_rfl

/-- At a leaf the off-diagonal recognition rule follows from the
certificate. The normalized diagonal rule needs the biological model. -/
theorem leaf (A T : Matrix κ κ ℝ) (D : κ → ℝ) (inv : T * (1-P) = 1)
    (cert : (1-P) * A * (1-P)ᵀ = diagonal D)
    (i p q : κ) (last : ∀ k, P k i = 0)
    (row : ∀ k, P i k = (if k = p then 1/2 else 0) + (if k = q then 1/2 else 0))
    (j : κ) (hj : j ≠ i) : 2 * A i j = A p j + A q j := by
  have col : T j i = 0 := by
    rw [Matrix.mul_sub, Matrix.mul_one] at inv
    simpa [Matrix.mul_apply, last, hj] using congrArg (fun M => M j i) inv
  have eq : (1-P) * A = diagonal D * Tᵀ := by
    rw [← cert, Matrix.mul_assoc, ← transpose_mul, inv, transpose_one, Matrix.mul_one]
  have entry := congrArg (fun M => M i j) eq
  simp only [Matrix.sub_mul, Matrix.one_mul, Matrix.sub_apply, Matrix.diagonal_mul,
    transpose_apply, col, mul_zero] at entry
  simp [Matrix.mul_apply, row, add_mul, Finset.sum_add_distrib, ite_mul] at entry
  linarith

omit [DecidableEq κ] in
/-- Restore the fixed coordinates to zero. The linear part of the error
only needs the selectable columns of the symmetric matrix. -/
theorem restored_row (A : Matrix κ κ ℝ) (sym : ∀ i j, A i j = A j i)
    (S : Finset κ) {x r e : κ → ℝ} (hr : Binary r) (fixed : ∀ i ∉ S, r i = 0)
    (hx : ∀ i, |x i - r i| ≤ e i) {θ δ : ℝ} (accepted : quad A x ≤ θ + δ) :
    quad A r ≤ θ + (δ + 2 * (∑ i, e i * ∑ j ∈ S, |A i j|) +
      ∑ i, ∑ j, |A i j| * e i * e j) := by
  have linear : (∑ i, ∑ j, |A i j| * e i * |r j|) ≤ ∑ i, e i * ∑ j ∈ S, |A i j| := by
    apply sum_le_sum
    intro i _
    rw [← sum_subset (subset_univ S) (fun j _ hj => by simp [fixed j hj]), Finset.mul_sum]
    refine sum_le_sum fun j _ => ?_
    rw [mul_comm (e i)]
    exact mul_le_of_le_one_right (mul_nonneg (abs_nonneg _) ((abs_nonneg _).trans (hx i)))
      (by rcases hr j with h|h <;> simp [h])
  linarith only [linear, accepted, quadratic_error A sym hx]

/-- The AND variable need not be integral. Twice the coordinate radius
is available for drift in each checked row, including evaluation error. -/
theorem and_allowance {x y r t v e : ℝ} (hr : r = 0 ∨ r = 1) (ht : t = 0 ∨ t = 1)
    (hx : |x-r| ≤ e) (hy : |y-t| ≤ e) (low : -2*e ≤ v)
    (first : v ≤ x+2*e) (second : v ≤ y+2*e) (sum : x+y-1-2*e ≤ v) :
    |v-r*t| ≤ 4*e := by
  rw [abs_le] at hx hy ⊢
  rcases hr with rfl | rfl <;> rcases ht with rfl | rfl <;> constructor <;> linarith

/-- The two Glover bounds use different rows depending on the rounded
binary operand. Only the case r = 1 pays for movement of the linear form. -/
theorem glover (a y t e : ι → ℝ) {x r w U ρ τ₀ τb τl τu : ℝ}
    (hu : 0 ≤ U) (hr : r = 0 ∨ r = 1) (hx : |x-r| ≤ ρ) (hy : ∀ i, |y i-t i| ≤ e i)
    (h₀ : w-U*x ≤ τ₀) (hb : -τb ≤ w)
    (hl : -τl ≤ a ⬝ᵥ y - w) (ht : a ⬝ᵥ y - w + U*x ≤ U+τu) :
    |w - r * (a ⬝ᵥ t)| ≤ if r = 0 then max (U*ρ + τ₀) τb else
      max τl (U*ρ + τu) + ∑ i, |a i| * e i := by
  rcases hr with rfl|rfl
  · simp only [zero_mul, sub_zero, ite_true] at hx ⊢
    exact abs_le.mpr ⟨(neg_le_neg (le_max_right _ _)).trans hb,
      le_max_of_le_left (by linarith only [h₀, mul_le_mul_of_nonneg_left (abs_le.mp hx).2 hu])⟩
  · simp only [one_ne_zero, ite_false, one_mul]
    refine (abs_sub_le w (a ⬝ᵥ y) (a ⬝ᵥ t)).trans (add_le_add ?_ ?_)
    · have hm := mul_le_mul_of_nonneg_left (abs_le.mp hx).1 hu
      rw [abs_le]
      exact ⟨(neg_le_neg (le_max_right _ _)).trans (by linarith only [hm, ht]),
        le_max_of_le_left (by linarith only [hl])⟩
    · rw [← dotProduct_sub]
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hy i) (abs_nonneg _)

omit [DecidableEq κ] in
/-- Each unit of flow to an endpoint pays for one unit of product demand.
The residual is valid for every feasible flow, even without maximality. -/
theorem endpoint_allocation (p q : ι → κ) (d : ι → ℝ) (c x : κ → ℝ)
    (flow : ι → κ → ℝ) (box : ∀ i, x i ∈ Set.Icc (0:ℝ) 1)
    (nonneg : ∀ j i, 0 ≤ flow j i)
    (edge : ∀ j i, flow j i ≠ 0 → i = p j ∨ i = q j)
    (cap : ∀ i, ∑ j, flow j i ≤ c i) (demand : ∀ j, ∑ i, flow j i ≤ d j) :
    ∑ j, d j * (x (p j) * x (q j)) ≤
      (∑ i, c i * x i) + ∑ j, (d j - ∑ i, flow j i) := by
  have bound (j) : d j * (x (p j) * x (q j)) ≤
      (∑ i, flow j i * x i) + (d j - ∑ i, flow j i) := by
    have first := mul_le_of_le_one_right (box (p j)).1 (box (q j)).2
    have second := mul_le_of_le_one_left (box (q j)).1 (box (p j)).2
    have paid : (∑ i, flow j i) * (x (p j) * x (q j)) ≤ ∑ i, flow j i * x i := by
      rw [sum_mul]
      apply sum_le_sum
      intro i _
      by_cases h : flow j i = 0
      · simp [h]
      · exact mul_le_mul_of_nonneg_left
          (by rcases edge j i h with rfl|rfl; exact first; exact second) (nonneg j i)
    have residual := mul_le_of_le_one_right (sub_nonneg.mpr (demand j))
      (first.trans (box (p j)).2)
    linarith only [paid, residual]
  refine (sum_le_sum fun j _ => bound j).trans ?_
  rw [sum_add_distrib, sum_comm]
  refine add_le_add (sum_le_sum (fun i _ => ?_)) le_rfl
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (cap i) (box i).1

/-- Missing cuts are guaranteed when the factored quadratic itself
exceeds the paid budget. Violating the stored row alone is insufficient. -/
theorem missing_chord (B : Matrix κ ι ℝ) (D d : κ → ℝ) (U : κ → ℤ)
    (J : κ → Finset ℤ) (hD : ∀ k, 0 ≤ D k) (hd : ∀ k, 0 < d k)
    (hB : ∀ k i, 0 ≤ B k i) (clear : ∀ k i, ∃ m : ℤ, d k * B k i = m)
    (size : ∀ k, d k * (∑ i, B k i) = U k)
    {r : ι → ℝ} (hr : Binary r) {w : κ → ℝ} (hw : ∀ k, 0 ≤ w k)
    (rows : ∀ k, ∀ j ∈ J k, weightedChord (D k) (d k) j ((B *ᵥ r) k) ≤ w k)
    {b : ℝ} (budget : ∑ k, w k ≤ b) (excess : b < quad (Bᵀ * diagonal D * B) r) :
    ∃ k, ∃ j ∈ Ico 0 (U k), j ∉ J k ∧ w k < weightedChord (D k) (d k) j ((B *ᵥ r) k) := by
  by_contra! none
  rw [gram] at excess
  refine excess.not_ge ((sum_le_sum (fun k _ => ?_)).trans budget)
  obtain ⟨u, hu, hb⟩ := lattice (B k) (hB k) (hd k) (clear k)
  obtain ⟨m, hm, eq⟩ := hb r hr
  have he : u = U k := Int.cast_inj.mp (hu.symm.trans (size k))
  subst u
  change d k * (B *ᵥ r) k = m at eq
  rw [← charge_exact (hD k) (hd k) eq (mem_Icc.mp hm).1 (mem_Icc.mp hm).2]
  apply Finset.max'_le
  intro v hv
  rcases mem_insert.mp hv with rfl | hv
  · exact hw k
  obtain ⟨j, hj, rfl⟩ := mem_image.mp hv
  by_cases hc : j ∈ J k
  · exact rows k j hc
  · exact none k j hj hc

/-- Transport a backend search bound through the rounded copy and the
stored objective. A cutoff-pruned point may use any pruning incumbent
whose objective is at least the backend's final reported objective. -/
theorem publication (S : Matrix ι ι ℝ) (B F : Matrix κ ι ℝ) (N : Matrix κ κ ℝ)
    (D d : κ → ℝ) (U : κ → ℤ) (J : κ → Finset ℤ) (units : Finset κ)
    (recurrence : Nᵀ * B = F) (hB : ∀ k i, 0 ≤ B k i)
    (clear : ∀ k i, ∃ m : ℤ, d k * B k i = m) (hd : ∀ k, 0 < d k)
    (hD : ∀ k, 0 ≤ D k) (cells : ∀ k, J k ⊆ Ico 0 (U k))
    (unit : ∀ k ∈ units, d k = 1 ∧ 0 ∈ J k)
    (p n : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hn : ∀ i, 0 ≤ n i)
    (copied : (ι → ℝ) → Prop) {θ Γ dual incumbent z E g c₀ : ℝ}
    (readback : |incumbent-z| ≤ E)
    (backend : ∀ (u : ι → ℝ) (y w : κ → ℝ), Binary u → copied u →
      Nᵀ *ᵥ y = F *ᵥ u →
      (∀ k, y k ∈ Set.Icc 0 (∑ i, B k i) ∧
        w k ∈ Set.Icc 0 (D k*(∑ i, B k i)^2) ∧
        ∀ j ∈ J k, weightedChord (D k) (d k) j (y k) ≤ w k) →
      (∑ k, if k ∈ units then D k * y k else w k) ≤
        θ + Γ + allowance (Bᵀ * diagonal D * B - S) →
      dual ≤ c₀ + (p-n) ⬝ᵥ u ∨ ∃ C : ℝ, incumbent ≤ C ∧ C-g ≤ c₀ + (p-n) ⬝ᵥ u)
    {x r : ι → ℝ} (hr : Binary r) (hc : copied r) (accepted : quad S r ≤ θ+Γ)
    {τ β γ value : ℝ} (ht : τ ∈ Set.Ico (0:ℝ) 1) (hb : 0 ≤ β)
    (hx : ∀ i, |x i-r i| ≤ τ) (low : ∀ i, -β ≤ x i)
    (eval : c₀ + (p-n) ⬝ᵥ x - γ ≤ value) :
    let L := min dual (z-E-g)
    let pos := ∑ i, p i
    let neg := ∑ i, n i
    L - τ * min pos (max 0 (L-c₀+neg)) - τ*neg - β*pos - γ ≤ value := by
  intro L pos neg
  obtain ⟨eq, bounds, budget⟩ := paid_extension S B F N D d U J units recurrence hB clear hd hD
    cells unit (x := r) (e := 0) hr (by simp) accepted
  have search := backend r _ _ hr hc eq (by simpa using bounds) (by simpa using budget)
  have lower : L-c₀ ≤ (p-n) ⬝ᵥ r := sub_le_iff_le_add'.mpr (final_check readback search)
  have paid := transport p n (0 : Unit → ℝ) hp hn hr ht hb hx low (y := 0)
    (by simpa using hb) lower (c := c₀) (ε := γ) (z := value) (by simpa using eval)
  simpa [pos, neg] using paid

end Minlp.Pedigree.Deep
