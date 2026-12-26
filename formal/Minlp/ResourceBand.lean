module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Rat.Floor
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Dense resource bands

The positive weights are grouped, with `m i` items of weight `v i` and
fees `f i 0, ..., f i (m i - 1)` in increasing order. Indices start at zero.
Every sum is finite. The sequences beyond the last group are immaterial.

See `report/topics/resource-band/method.tex` and its appendix. The main
ingredients are the mixed-radix expansion, a carry test independent of
the size of the capacity, and a minimizer window for a sequence whose
increments differ from an affine function by a bounded amount.
-/

namespace Minlp.ResourceBand

open Finset

section Radix

variable (m : ℕ → ℕ)

/-- Weight in units of the smallest positive weight. -/
def place (k : ℕ) := ∏ i ∈ range k, (m i + 1)

theorem place_pos (k : ℕ) : 0 < place m k := by
  induction k with
  | zero => simp [place]
  | succ k ih =>
    rw [place, prod_range_succ]
    exact Nat.mul_pos ih (Nat.succ_pos _)

theorem place_succ (k : ℕ) : place m (k+1) = place m k * (m k + 1) :=
  prod_range_succ _ _

theorem place_dvd {i j : ℕ} (h : i ≤ j) : place m i ∣ place m j :=
  Finset.prod_dvd_prod_of_subset _ _ _ (range_mono h)

theorem place_mono : Monotone (place m) :=
  fun _ _ h => Nat.le_of_dvd (place_pos _ _) (place_dvd _ h)

/-- The density test implies the mixed-radix place values. -/
theorem dense_weights {n v₀ : ℕ} {v : ℕ → ℕ}
    (hd : ∀ k < n, v k = v₀ + ∑ i ∈ range k, m i * v i) :
    ∀ k < n, v k = v₀ * place m k := by
  intro k
  induction k with
  | zero => intro h; simpa [place] using hd 0 h
  | succ k ih =>
    intro h
    have h₀ : k < n := by omega
    rw [hd _ h, sum_range_succ, ← add_assoc, ← hd k h₀, ih h₀, place_succ]
    ring

def digit (q k : ℕ) := q / place m k % (m k + 1)

def value (n : ℕ) (c : ℕ → ℕ) := ∑ i ∈ range n, c i * place m i

theorem digit_bound (q i : ℕ) : digit m q i ≤ m i :=
  Nat.le_of_lt_succ (Nat.mod_lt _ (Nat.succ_pos _))

theorem total (n : ℕ) : value m n m + 1 = place m n := by
  induction n with
  | zero => simp [value, place]
  | succ n ih =>
    unfold value at *
    rw [sum_range_succ, place_succ, mul_add, mul_one, mul_comm (m n)]
    omega

theorem value_lt {n : ℕ} {c : ℕ → ℕ} (hc : ∀ i < n, c i ≤ m i) :
    value m n c < place m n := by
  rw [← total]
  exact Nat.lt_succ_of_le (sum_le_sum fun i hi =>
    Nat.mul_le_mul_right _ (hc _ (mem_range.mp hi)))

private theorem decode (n q : ℕ) :
    value m n (digit m q) + place m n * (q / place m n) = q := by
  induction n with
  | zero => simp [value, place]
  | succ n ih =>
    have step := congrArg (fun x => place m n * x)
      (Nat.mod_add_div (q / place m n) (m n + 1))
    unfold value digit at *
    rw [sum_range_succ, place_succ, ← Nat.div_div_eq_div_mul]
    rw [mul_add, ← mul_assoc] at step
    rw [add_assoc, mul_comm (_ % _), step, ih]

theorem value_digit (n q : ℕ) (hq : q < place m n) :
    value m n (digit m q) = q := by
  simpa [Nat.div_eq_of_lt hq] using decode m n q

/-- Any two count vectors with the same resource agree in every group. -/
theorem unique_digits {n : ℕ} {c d : ℕ → ℕ}
    (hc : ∀ i < n, c i ≤ m i) (hd : ∀ i < n, d i ≤ m i)
    (eq : value m n c = value m n d) : ∀ i < n, c i = d i := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hc' : ∀ i < n, c i ≤ m i := fun i hi => hc i (by omega)
    have hd' : ∀ i < n, d i ≤ m i := fun i hi => hd i (by omega)
    have e : value m n c + c n * place m n = value m n d + d n * place m n := by
      simpa only [value, sum_range_succ] using eq
    have el := congrArg (fun x => x % place m n) e
    simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (value_lt m hc'),
      Nat.mod_eq_of_lt (value_lt m hd')] at el
    intro i hi
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h | rfl
    · exact ih hc' hd' el i h
    · exact Nat.eq_of_mul_eq_mul_right (place_pos m i) (by omega)

theorem digit_value {n : ℕ} {c : ℕ → ℕ} (hc : ∀ i < n, c i ≤ m i) :
    ∀ i < n, digit m (value m n c) i = c i :=
  unique_digits m (fun i _ => digit_bound m _ i) hc (value_digit m n _ (value_lt m hc))

end Radix

section Carry

variable {m : ℕ → ℕ} {q k n : ℕ}

/-- The carry stops at group k. -/
def Carry (m : ℕ → ℕ) (q k : ℕ) :=
  place m k ∣ q+1 ∧ ¬ place m (k+1) ∣ q+1

theorem exists_carry (hq : q+1 < place m n) : ∃ k < n, Carry m q k := by
  suffices aux : ∀ j, ¬ place m j ∣ q+1 → ∃ k < j, Carry m q k from
    aux n fun h => (Nat.not_le_of_lt hq) (Nat.le_of_dvd (by omega) h)
  intro j
  induction j with
  | zero => simp [place]
  | succ j ih =>
    intro h
    by_cases h' : place m j ∣ q+1
    · exact ⟨j, Nat.lt_succ_self _, h', h⟩
    · obtain ⟨k, hk, hc⟩ := ih h'
      exact ⟨k, by omega, hc⟩

private theorem digit_spec (m : ℕ → ℕ) (q k : ℕ) :
    digit m q k + (m k+1) * (q / place m (k+1)) = q / place m k := by
  rw [place_succ, ← Nat.div_div_eq_div_mul]
  exact Nat.mod_add_div _ _

theorem Carry.lower (h : Carry m q k) {i : ℕ} (hi : i < k) :
    digit m q i = m i ∧ digit m (q+1) i = 0 := by
  have h₀ := Nat.succ_div_of_dvd ((place_dvd m hi.le).trans h.1)
  have h₁ := Nat.succ_div_of_dvd ((place_dvd m (show i+1 ≤ k from hi)).trans h.1)
  have a := digit_spec m q i
  have b := digit_spec m (q+1) i
  rw [h₀, h₁, mul_add, mul_one] at b
  have := digit_bound m q i
  omega

theorem Carry.step (h : Carry m q k) : digit m (q+1) k = digit m q k + 1 := by
  have a := digit_spec m q k
  have b := digit_spec m (q+1) k
  rw [Nat.succ_div_of_dvd h.1, Nat.succ_div_of_not_dvd h.2] at b
  omega

theorem Carry.higher (h : Carry m q k) {i : ℕ} (hi : k < i) :
    digit m (q+1) i = digit m q i := by
  have nd : ¬ place m i ∣ q+1 := fun h' => h.2 ((place_dvd m hi).trans h')
  unfold digit
  rw [Nat.succ_div_of_not_dvd nd]

/-- On the edge reaching digit c, the quotient has residue c. -/
theorem carry_iff {c : ℕ} (hc : 0 < c) :
    (Carry m q k ∧ digit m (q+1) k = c) ↔
      ∃ t, q+1 = place m k * t ∧ t % (m k+1) = c := by
  constructor
  · rintro ⟨h,h'⟩
    exact ⟨(q+1)/place m k, (Nat.mul_div_cancel' h.1).symm, h'⟩
  · rintro ⟨t, ht, he⟩
    have eq : digit m (q+1) k = c := by
      rw [digit, ht, Nat.mul_div_cancel_left _ (place_pos m k), he]
    refine ⟨⟨⟨_,ht⟩, fun h => ?_⟩, eq⟩
    rw [place_succ, ht] at h
    have := Nat.mod_eq_zero_of_dvd ((Nat.mul_dvd_mul_iff_left (place_pos m k)).mp h)
    omega

/-- Test only the greatest member of the residue class below the upper bound.
This is the integer division version of the appendix's ceil/floor test. -/
def occurs (m : ℕ → ℕ) (L H k c : ℕ) : Prop :=
  let top := H / place m k
  c ≤ top ∧ L / place m k < c + (m k+1) * ((top - c) / (m k+1))

theorem occurs_iff {L H c : ℕ} (hc : 0 < c) (hc' : c ≤ m k) :
    occurs m L H k c ↔ ∃ q, L ≤ q ∧ q < H ∧ Carry m q k ∧ digit m (q+1) k = c := by
  have pp := place_pos m k
  have rp : 0 < m k + 1 := Nat.succ_pos _
  simp only [occurs, carry_iff hc]
  constructor
  · rintro ⟨ht, hl⟩
    let j := (H / place m k - c) / (m k+1)
    let t := c + (m k+1) * j
    have lo : L < place m k * t := by
      rw [mul_comm, ← Nat.div_lt_iff_lt_mul pp]
      exact hl
    have hi : place m k * t ≤ H := by
      rw [mul_comm, ← Nat.le_div_iff_mul_le pp]
      have bound := Nat.mul_div_le (H / place m k - c) (m k + 1)
      dsimp [t,j]
      omega
    refine ⟨place m k * t - 1, by omega, by omega, t, by omega, ?_⟩
    exact (Nat.add_mul_mod_self_left c (m k+1) j).trans (Nat.mod_eq_of_lt (by omega))
  · rintro ⟨q, hL, hH, t, ht, he⟩
    have lo : L / place m k < t := by
      rw [Nat.div_lt_iff_lt_mul pp, mul_comm, ← ht]; omega
    have hi : t ≤ H / place m k := by
      rw [Nat.le_div_iff_mul_le pp, mul_comm, ← ht]; omega
    have eq := Nat.mod_add_div t (m k+1)
    rw [he] at eq
    have bound : t / (m k + 1) ≤ (H / place m k - c) / (m k + 1) := by
      rw [Nat.le_div_iff_mul_le rp, mul_comm]; omega
    have := Nat.mul_le_mul_left (m k+1) bound
    omega

/-- Equivalence with the appendix's ceil/floor criterion. Here
`L / P + 1` is the first quotient t with `L < P*t`. -/
theorem occurs_ceil_floor {L H c : ℕ} (hc : c ≤ m k) :
    occurs m L H k c ↔
      ⌈((L / place m k + 1 : ℕ) - (c : ℚ)) / (m k + 1 : ℕ)⌉ ≤
      ⌊((H / place m k : ℕ) - (c : ℚ)) / (m k + 1 : ℕ)⌋ := by
  let R := m k+1
  let u := L / place m k + 1
  let v := H / place m k
  have rpos : (0 : ℚ) < R := by exact_mod_cast Nat.succ_pos (m k)
  change (c ≤ v ∧ u ≤ c + R * ((v-c)/R)) ↔ ⌈((u:ℚ)-c)/R⌉ ≤ ⌊((v:ℚ)-c)/R⌋
  by_cases h : c ≤ v
  · rw [and_iff_right h, ← Nat.cast_sub h, Rat.floor_natCast_div_natCast,
        Int.ofNat_ediv_ofNat, Int.ceil_le, Int.cast_natCast, div_le_iff₀ rpos,
        sub_le_iff_le_add, add_comm (_ * _) (c : ℚ), mul_comm _ (R : ℚ)]
    norm_cast
  · have neg : ⌊((v:ℚ)-c)/R⌋ < 0 := by
      rw [Int.floor_lt_zero]
      exact div_neg_of_neg_of_pos (sub_neg.mpr (by exact_mod_cast lt_of_not_ge h)) rpos
    have nn : 0 ≤ ⌈((u:ℚ)-c)/R⌉ := by
      rw [Int.le_ceil_iff, lt_div_iff₀ rpos, Int.cast_zero]
      have cr : (c : ℚ) < R := by exact_mod_cast (show c < R from Nat.lt_succ_of_le hc)
      linarith [Nat.cast_nonneg (α := ℚ) u]
    omega

end Carry

section Fees

variable (m : ℕ → ℕ) (f : ℕ → ℕ → ℚ) (n : ℕ)

/-- Last feasible index when the capacity is C. -/
def limit (n v₀ C : ℕ) := min (C / v₀) (place m n - 1)

theorem limit_lt (v₀ C : ℕ) : limit m n v₀ C < place m n := by
  have := place_pos m n
  unfold limit
  omega

theorem occurs_full {v₀ C k c : ℕ} (hv : 0 < v₀) (hk : k < n)
    (hc : 0 < c) (hc' : c ≤ m k) :
    occurs m 0 (limit m n v₀ C) k c ↔ c * (v₀ * place m k) ≤ C := by
  have pp := place_pos m k
  have bound : c * place m k < place m n := by
    apply lt_of_lt_of_le _ (place_mono m hk)
    rw [place_succ, mul_comm (place m k)]
    exact Nat.mul_lt_mul_of_pos_right (by omega) pp
  have prod : c * (v₀ * place m k) = c * place m k * v₀ := by ring
  rw [prod, ← Nat.le_div_iff_mul_le hv]
  simp only [occurs, limit, Nat.zero_div, Nat.le_div_iff_mul_le pp]
  omega

def fees (q : ℕ) : ℚ := ∑ i ∈ range n, ∑ j ∈ range (digit m q i), f i j

/-- Fee change at a carry reaching the positive digit c. -/
def change (k c : ℕ) : ℚ := f k (c-1) - ∑ i ∈ range k, ∑ j ∈ range (m i), f i j

theorem fees_step {q k : ℕ} (hk : k < n) (h : Carry m q k) :
    fees m f n (q+1) - fees m f n q = change m f k (digit m (q+1) k) := by
  let diff := fun i =>
    (∑ j ∈ range (digit m (q+1) i), f i j) - ∑ j ∈ range (digit m q i), f i j
  have low : ∑ i ∈ range k, diff i = -(∑ i ∈ range k, ∑ j ∈ range (m i), f i j) := by
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro i hi
    obtain ⟨h₀,h₁⟩ := h.lower (mem_range.mp hi)
    simp [diff, h₀, h₁]
  have mid : diff k = f k (digit m (q+1) k - 1) := by
    simp [diff, h.step, sum_range_succ]
  have high : ∑ i ∈ Ico (k+1) n, diff i = 0 := by
    apply sum_eq_zero
    intro i hi
    simp [diff, h.higher (show k < i from (mem_Ico.mp hi).1)]
  unfold fees change
  rw [← sum_sub_distrib, ← sum_range_add_sum_Ico diff (show k+1 ≤ n from hk),
    high, sum_range_succ, mid, low]
  ring

/-- A sorted prefix is cheapest at its cardinality even with signed fees. -/
theorem prefix_le {p : ℕ → ℚ} (hp : Monotone p) (s : Finset ℕ) :
    ∑ i ∈ range s.card, p i ≤ ∑ i ∈ s, p i := by
  have c := card_sdiff_comm (card_range s.card : (range s.card).card = s.card)
  rw [← sum_inter_add_sum_sdiff (range s.card) s p, ← sum_inter_add_sum_sdiff s (range s.card) p,
      inter_comm]
  apply add_le_add_right
  calc
    _ ≤ ∑ _i ∈ range s.card \ s, p s.card :=
      sum_le_sum fun i hi => hp (mem_range.mp (mem_sdiff.mp hi).1).le
    _ = ∑ _i ∈ s \ range s.card, p s.card := by rw [sum_const, sum_const, c]
    _ ≤ _ := sum_le_sum fun i hi => hp (Nat.le_of_not_lt (mt mem_range.mpr (mem_sdiff.mp hi).2))

end Fees

section Window

def clip (L H : ℕ) (x : ℤ) := min H (max L x.toNat)

def leftEnd (L H : ℕ) (T O upper : ℚ) := clip L H (-⌊(O + upper)/T⌋)

def rightEnd (L H : ℕ) (T O lower : ℚ) := clip L H (⌊(-O - lower)/T⌋ + 1)

def MinAt (F : ℕ → ℚ) (L H q : ℕ) :=
  L ≤ q ∧ q ≤ H ∧ ∀ t, L ≤ t → t ≤ H → F q ≤ F t

/-- The interval [l,h] has exactly the same minimizers as [L,H].
Even the two ends of a flat edge outside the optimum are retained. -/
structure Window (F : ℕ → ℚ) (L H l h : ℕ) : Prop where
  bounds : L ≤ l ∧ l ≤ h ∧ h ≤ H
  minima : ∀ q, MinAt F L H q ↔ MinAt F l h q
  flat : ∀ q, L ≤ q → q < H → F (q+1) = F q → l ≤ q ∧ q+1 ≤ h

variable {F : ℕ → ℚ} {L H l h : ℕ}

theorem Window.trans {i j : ℕ} (first : Window F L H l h) (second : Window F l h i j) :
    Window F L H i j where
  bounds := by
    have := first.bounds
    have := second.bounds
    omega
  minima q := (first.minima q).trans (second.minima q)
  flat q hL hH eq := by
    obtain ⟨lo,hi⟩ := first.flat q hL hH eq
    exact second.flat q lo hi eq

private theorem window_of_steps (hb : L ≤ l ∧ l ≤ h ∧ h ≤ H)
    (left : ∀ q, L ≤ q → q < l → F (q+1) < F q)
    (right : ∀ q, h ≤ q → q < H → F q < F (q+1)) : Window F L H l h := by
  have keep : ∀ q, MinAt F L H q → l ≤ q ∧ q ≤ h := by
    rintro q ⟨lo,hi,best⟩
    constructor
    · by_contra! lt
      exact (left q lo lt).not_ge (best (q+1) (by omega) (by omega))
    · by_contra! lt
      have e := right (q-1) (by omega) (by omega)
      rw [Nat.sub_add_cancel (by omega)] at e
      exact e.not_ge (best (q-1) (by omega) (by omega))
  refine ⟨hb, ?_, ?_⟩
  · intro q
    constructor
    · intro opt
      obtain ⟨lo, hi⟩ := keep q opt
      exact ⟨lo, hi, fun t a b => opt.2.2 t (by omega) (by omega)⟩
    · rintro ⟨lo, hi, best⟩
      obtain ⟨z,hz,minz⟩ := (Icc L H).exists_min_image F
        ⟨l, mem_Icc.mpr (by omega)⟩
      obtain ⟨a,b⟩ := mem_Icc.mp hz
      obtain ⟨u,v⟩ := keep z ⟨a,b,fun t u v => minz t (mem_Icc.mpr ⟨u,v⟩)⟩
      exact ⟨by omega, by omega, fun t a b => (best z u v).trans (minz t (mem_Icc.mpr ⟨a,b⟩))⟩
  · intro q lo hi eq
    have not_left : ¬ q < l := fun lt => (left q lo lt).ne eq
    have not_right : ¬ h ≤ q := fun le => (right q le hi).ne eq.symm
    omega

/-- The floor bound is available before evaluating the objective. -/
theorem width_bound (L H : ℕ) {T : ℚ} (hT : 0 < T) (O lower upper : ℚ)
    (ord : lower ≤ upper) :
    (rightEnd L H T O lower : ℤ) - leftEnd L H T O upper ≤ ⌊(upper-lower)/T⌋ + 1 := by
  have h := Int.le_floor_add ((O+upper)/T) ((-O-lower)/T)
  rw [show (O+upper)/T + (-O-lower)/T = (upper-lower)/T by ring] at h
  have hn : (0 : ℤ) ≤ ⌊(upper-lower)/T⌋ :=
    Int.floor_nonneg.mpr (div_nonneg (sub_nonneg.mpr ord) hT.le)
  unfold leftEnd rightEnd clip
  omega

theorem at_most_three (L H : ℕ) {T : ℚ} (hT : 0 < T) (O lower upper : ℚ)
    (ord : lower ≤ upper) (small : upper-lower < 2*T) :
    rightEnd L H T O lower + 1 ≤ leftEnd L H T O upper + 3 := by
  have := width_bound L H hT O lower upper ord
  have lt : ⌊(upper-lower)/T⌋ < (2 : ℤ) := by
    rw [Int.floor_lt, div_lt_iff₀ hT]
    simpa using small
  omega

/-- Any valid bounds on the fee changes suffice. No convexity or
monotonicity of the sequence of fees is assumed. -/
theorem window (hLH : L ≤ H) {T O lower upper : ℚ} (hT : 0 < T) (ord : lower ≤ upper)
    (edges : ∀ q, L ≤ q → q < H →
      T*q + O + lower ≤ F (q+1) - F q ∧ F (q+1) - F q ≤ T*q + O + upper) :
    Window F L H (leftEnd L H T O upper) (rightEnd L H T O lower) := by
  have hb : L ≤ leftEnd L H T O upper ∧
      leftEnd L H T O upper ≤ rightEnd L H T O lower ∧ rightEnd L H T O lower ≤ H := by
    have h := Int.le_floor_add_floor ((O+upper)/T) ((-O-lower)/T)
    rw [show (O+upper)/T + (-O-lower)/T = (upper-lower)/T by ring] at h
    have hn : (0 : ℤ) ≤ ⌊(upper-lower)/T⌋ :=
      Int.floor_nonneg.mpr (div_nonneg (sub_nonneg.mpr ord) hT.le)
    unfold leftEnd rightEnd clip
    omega
  apply window_of_steps hb
  · intro q hL hq
    have bound := (edges q hL (by omega)).2
    unfold leftEnd clip at hq
    have lt : ⌊(O+upper)/T⌋ < -(q : ℤ) := by omega
    rw [Int.floor_lt, div_lt_iff₀ hT, Int.cast_neg, Int.cast_natCast] at lt
    linarith
  · intro q hq hH
    have bound := (edges q (by omega) hH).1
    unfold rightEnd clip at hq
    have lt : ⌊(-O-lower)/T⌋ < (q : ℤ) := by omega
    rw [Int.floor_lt, div_lt_iff₀ hT, Int.cast_natCast] at lt
    linarith

end Window

/-- Grouped binary model after removing independent zero-weight items.
The fee function can be extended constantly beyond each group. -/
structure Model where
  n : ℕ
  m : ℕ → ℕ
  v₀ : ℕ
  v : ℕ → ℕ
  f : ℕ → ℕ → ℚ
  C : ℕ
  A : ℚ
  D : ℚ
  base_pos : 0 < v₀
  square_pos : 0 < A
  dense : ∀ k < n, v k = v₀ + ∑ i ∈ range k, m i * v i
  sorted : ∀ i < n, Monotone (f i)

namespace Model

/-- The indices chosen in each group encode its binary decisions. -/
abbrev Selection := ℕ → Finset ℕ

variable (M : Model)

def resource (z : Selection) := ∑ i ∈ range M.n, (z i).card * M.v i

def Feasible (z : Selection) :=
  (∀ i < M.n, z i ⊆ range (M.m i)) ∧ M.resource z ≤ M.C

def objective (z : Selection) : ℚ :=
  M.D + (∑ i ∈ range M.n, ∑ j ∈ z i, M.f i j) + M.A * M.resource z ^ 2

def index (z : Selection) := value M.m M.n (fun i => (z i).card)

def canonical (q : ℕ) : Selection := fun i => range (digit M.m q i)

def Q := limit M.m M.n M.v₀ M.C

/-- Quadratic coefficient in normalized resource units. -/
def coeff := M.A * M.v₀ ^ 2

def F (q : ℕ) : ℚ := M.D + fees M.m M.f M.n q + M.coeff * q ^ 2

theorem resource_eq (z : Selection) : M.resource z = M.index z * M.v₀ := by
  unfold resource index value
  rw [sum_mul]
  apply sum_congr rfl
  intro i hi
  rw [dense_weights M.m M.dense _ (mem_range.mp hi)]
  ring

theorem index_canonical {q : ℕ} (hq : q ≤ M.Q) : M.index (M.canonical q) = q := by
  simp only [index, canonical, card_range]
  exact value_digit M.m M.n q (lt_of_le_of_lt hq (limit_lt M.m M.n M.v₀ M.C))

/-- Every index in [0,Q] is feasible and the canonical assignment realizes F. -/
theorem lift {q : ℕ} (hq : q ≤ M.Q) :
    M.Feasible (M.canonical q) ∧ M.objective (M.canonical q) = M.F q := by
  constructor
  · refine ⟨fun i _ => range_mono (digit_bound M.m q i), ?_⟩
    rw [resource_eq, index_canonical M hq, ← Nat.le_div_iff_mul_le M.base_pos]
    exact hq.trans (min_le_left _ _)
  · rw [objective, resource_eq, index_canonical M hq]
    simp only [canonical, F, fees, coeff, Nat.cast_mul]
    ring

/-- Conversely every feasible assignment maps to an index of no greater cost. -/
theorem reduce {z : Selection} (hz : M.Feasible z) :
    M.index z ≤ M.Q ∧ M.F (M.index z) ≤ M.objective z := by
  have bound : ∀ i < M.n, (z i).card ≤ M.m i := by
    intro i hi
    simpa using card_le_card (hz.1 i hi)
  constructor
  · have h := hz.2
    rw [resource_eq, ← Nat.le_div_iff_mul_le M.base_pos] at h
    exact le_min h (Nat.le_sub_one_of_lt (value_lt M.m bound))
  · have le : fees M.m M.f M.n (M.index z) ≤ ∑ i ∈ range M.n, ∑ j ∈ z i, M.f i j := by
      apply sum_le_sum
      intro i hi
      rw [index, digit_value M.m bound i (mem_range.mp hi)]
      exact prefix_le (M.sorted i (mem_range.mp hi)) _
    rw [objective, resource_eq, Nat.cast_mul, F, coeff]
    linarith

local instance (m : ℕ → ℕ) (L H k c : ℕ) : Decidable (occurs m L H k c) := by
  unfold occurs
  dsimp only
  infer_instance

/-- One test per item, irrespective of capacity. -/
def changes (L H : ℕ) : Finset ℚ :=
  (range M.n).biUnion fun k =>
    ((Icc 1 (M.m k)).filter (occurs M.m L H k)).image (change M.m M.f k)

theorem changes_eq {L H : ℕ} (hH : H ≤ M.Q) :
    M.changes L H = (Ico L H).image (fun q => fees M.m M.f M.n (q+1) - fees M.m M.f M.n q) := by
  have lim := hH.trans_lt (limit_lt M.m M.n M.v₀ M.C)
  ext d
  simp only [changes, mem_biUnion, mem_range, mem_image, mem_filter, mem_Icc, mem_Ico]
  constructor
  · rintro ⟨k,hk,c,⟨⟨hc,hc'⟩,occ⟩,rfl⟩
    obtain ⟨q,hL,hq,r,he⟩ := (occurs_iff hc hc').mp occ
    exact ⟨q, ⟨hL,hq⟩, by rw [fees_step M.m M.f M.n hk r, he]⟩
  · rintro ⟨q,⟨hL,hq⟩,rfl⟩
    obtain ⟨k,hk,r⟩ := exists_carry (q := q) (show q+1 < place M.m M.n by omega)
    have pos : 0 < digit M.m (q+1) k := by rw [r.step]; omega
    have bd := digit_bound M.m (q+1) k
    exact ⟨k,hk,_,⟨⟨pos,bd⟩,(occurs_iff pos bd).mpr ⟨q,hL,hq,r,rfl⟩⟩,
      (fees_step M.m M.f M.n hk r).symm⟩

/-- One pass. With no increments the single feasible index is left alone. -/
def shrink (L H : ℕ) : ℕ × ℕ :=
  let s := M.changes L H
  if h : s.Nonempty then
    (leftEnd L H (2*M.coeff) M.coeff (s.max' h),
     rightEnd L H (2*M.coeff) M.coeff (s.min' h))
  else (L,H)

theorem shrink_window {L H : ℕ} (lh : L ≤ H) (hH : H ≤ M.Q) :
    Window M.F L H (M.shrink L H).1 (M.shrink L H).2 := by
  have pos : 0 < 2*M.coeff :=
    mul_pos (by decide) (mul_pos M.square_pos (pow_pos (Nat.cast_pos.mpr M.base_pos) _))
  have inc : ∀ q, L ≤ q → q < H →
      fees M.m M.f M.n (q+1) - fees M.m M.f M.n q ∈ M.changes L H := by
    intro q lo hi
    rw [changes_eq M hH]
    exact mem_image_of_mem _ (mem_Ico.mpr ⟨lo,hi⟩)
  unfold shrink
  dsimp only
  split
  · next ne =>
      apply window lh pos (min'_le_max' _ ne)
      intro q lo hi
      have he := inc q lo hi
      have a := min'_le _ _ he
      have b := le_max' _ _ he
      simp only [F, Nat.cast_add, Nat.cast_one]
      constructor <;> linarith
  · exact ⟨⟨le_rfl, lh, le_rfl⟩, fun _ => Iff.rfl, fun _ lo hi _ => ⟨lo,hi⟩⟩

/-- Recompute the fee extrema once if the first interval has more than three indices. -/
def candidates : ℕ × ℕ :=
  let first := M.shrink 0 M.Q
  if first.2 ≤ first.1 + 2 then first else M.shrink first.1 first.2

theorem candidates_window : Window M.F 0 M.Q M.candidates.1 M.candidates.2 := by
  have first := M.shrink_window (Nat.zero_le M.Q) le_rfl
  unfold candidates
  dsimp only
  split
  · exact first
  · exact first.trans (M.shrink_window first.bounds.2.1 first.bounds.2.2)

theorem exists_candidate : ∃ q, MinAt M.F M.candidates.1 M.candidates.2 q := by
  have h := M.candidates_window.bounds.2.1
  obtain ⟨q,mem,best⟩ := (Icc M.candidates.1 M.candidates.2).exists_min_image M.F
    ⟨_, mem_Icc.mpr ⟨le_rfl,h⟩⟩
  exact ⟨q, (mem_Icc.mp mem).1, (mem_Icc.mp mem).2, fun t a b => best t (mem_Icc.mpr ⟨a,b⟩)⟩

/-- The best retained candidate is optimal for the full resource problem.
An implementation may refuse long windows, but the conclusion holds for
any window size. -/
theorem optimal {q : ℕ} (hq : MinAt M.F M.candidates.1 M.candidates.2 q) :
    M.Feasible (M.canonical q) ∧
    ∀ z, M.Feasible z → M.objective (M.canonical q) ≤ M.objective z := by
  have global := (M.candidates_window.minima q).mpr hq
  obtain ⟨feas, cost⟩ := M.lift global.2.1
  refine ⟨feas, fun z hz => ?_⟩
  obtain ⟨bound, le⟩ := M.reduce hz
  rw [cost]
  exact (global.2.2 _ (Nat.zero_le _) bound).trans le

/-- An arbitrary further restriction is safe if the candidate survives it. -/
theorem optimal_with_rows {q : ℕ} {rows : Selection → Prop}
    (hq : MinAt M.F M.candidates.1 M.candidates.2 q) (passes : rows (M.canonical q)) :
    M.Feasible (M.canonical q) ∧ rows (M.canonical q) ∧
    ∀ z, M.Feasible z → rows z → M.objective (M.canonical q) ≤ M.objective z :=
  ⟨(M.optimal hq).1, passes, fun z hz _ => (M.optimal hq).2 z hz⟩

end Model
end Minlp.ResourceBand
