module

public import Minlp.ProvenBorderedZMatrixLifts
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Rat.Lemmas

@[expose] public section

/-!
# Binary size and schoolbook charges for rational operations

A rational is kept in reduced form. The width is the least exponent H
such that the numerator and denominator have magnitude at most 2^H.
At most H+1 magnitude bits and one sign bit suffice.

We charge a rational operation, comparison or copy at the width of its
largest operand. Cross multiplication and addition fit in 2H+3 signed bits.
The padded schoolbook model charges eight times the square of this register
length per integer operation, including long division with remainder.
Twelve such operations cover cross products, the signed sum or comparison,
sign handling, and division of both parts by their gcd, in addition to the
Euclidean remainder steps counted below. The model counts arithmetic on
the mathematical data, independently of Lean's rational implementation.
-/

namespace Minlp.RationalElimination

open BorderedZ

def width (x : ℚ) : ℕ := Nat.clog 2 (max x.num.natAbs x.den)

theorem parts_le {x : ℚ} {L : ℕ} (h : Small L x) :
    |x.num| ≤ 2^L ∧ (x.den : ℤ) ≤ 2^L := by
  obtain ⟨a,b,nb,ha,hb,eq⟩ := h
  obtain ⟨c,ca,cb⟩ := Rat.exists_eq_mul_div_num_and_eq_mul_div_den a nb
  rw [← eq] at ca cb
  have hc : 1 ≤ |c| := by
    have : c ≠ 0 := fun h => nb (by rw [cb, h, zero_mul])
    have := abs_pos.mpr this
    omega
  rw [ca, abs_mul] at ha
  rw [cb, abs_mul, abs_of_nonneg (Int.natCast_nonneg _)] at hb
  exact ⟨(le_mul_of_one_le_left (abs_nonneg _) hc).trans ha,
    (le_mul_of_one_le_left (Int.natCast_nonneg _) hc).trans hb⟩

theorem width_le {x : ℚ} {L : ℕ} (h : Small L x) : width x ≤ L := by
  obtain ⟨ha,hb⟩ := parts_le h
  apply Nat.clog_le_of_le_pow
  apply max_le
  · rw [← Nat.cast_le (α := ℤ), Int.natCast_natAbs]
    simpa using ha
  · exact_mod_cast hb

theorem small_width (x : ℚ) : Small (width x) x := by
  have h := Nat.le_pow_clog (by decide : 1 < 2) (max x.num.natAbs x.den)
  have hx : x.num.natAbs ≤ 2^width x := (le_max_left _ _).trans h
  have hd : x.den ≤ 2^width x := (le_max_right _ _).trans h
  refine ⟨x.num, x.den, Int.natCast_ne_zero.mpr x.den_nz, ?_, ?_, ?_⟩
  · rw [← Int.natCast_natAbs]
    exact_mod_cast hx
  · rw [abs_of_nonneg (Int.natCast_nonneg _)]
    exact_mod_cast hd
  · simp [Rat.num_div_den]

theorem width_iff {x : ℚ} {L : ℕ} : width x ≤ L ↔ Small L x :=
  ⟨fun h => (small_width x).mono h, width_le⟩

/-- Uniform allowance per rational operation in the padded schoolbook model. -/
def unitCost (H : ℕ) := 1000 * (H+2)^3

theorem unitCost_mono : Monotone unitCost := by
  intro a b h
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.add_le_add_right h _) _)

def charge (x y : ℚ) := unitCost (max (width x) (width y))

theorem charge_le {x y : ℚ} {H : ℕ} (hx : Small H x) (hy : Small H y) :
    charge x y ≤ unitCost H :=
  unitCost_mono (max_le (width_le hx) (width_le hy))

/-- Number of divisions with remainder in Euclid's algorithm. -/
def gcdSteps (a b : ℕ) : ℕ :=
  if h : b = 0 then 0 else 1 + gcdSteps b (a % b)
termination_by b
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero h)

private theorem twice_mod_le {b r : ℕ} (hr : 0 < r) (hlt : r < b) :
    2 * (b % r) ≤ b := by
  have h₁ := Nat.mod_lt b hr
  have h₂ := Nat.mod_add_div b r
  have h₃ := Nat.mul_le_mul_left r (Nat.div_pos hlt.le hr)
  omega

theorem gcdSteps_le (a b H : ℕ) (hb : b ≤ 2^H) :
    gcdSteps a b ≤ 2*H + 2 := by
  induction H generalizing a b with
  | zero =>
    rw [pow_zero] at hb
    interval_cases b
    · rw [gcdSteps, dite_eq_left rfl]
      omega
    · rw [gcdSteps, dite_eq_right one_ne_zero, Nat.mod_one, gcdSteps, dite_eq_left rfl]
      omega
  | succ H ih =>
    by_cases h : b = 0
    · rw [gcdSteps, dite_eq_left h]
      omega
    rw [gcdSteps, dite_eq_right h]
    by_cases hr : a % b = 0
    · rw [hr, gcdSteps, dite_eq_left rfl]
      omega
    rw [gcdSteps, dite_eq_right hr]
    rw [pow_succ] at hb
    have half := twice_mod_le (Nat.pos_of_ne_zero hr) (Nat.mod_lt a (Nat.pos_of_ne_zero h))
    have bound := ih (a % b) (b % (a % b)) (by omega)
    omega

/-- A sum or difference of two cross products fits the padded registers.
With a zero product this also covers a single product. -/
theorem raw_bound {a b c d : ℤ} {H : ℕ}
    (ha : |a| ≤ 2^H) (hb : |b| ≤ 2^H) (hc : |c| ≤ 2^H) (hd : |d| ≤ 2^H) :
    |a*b + c*d| ≤ 2^(2*H+1) := by
  rw [pow_succ, mul_two, two_mul, pow_add]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul]
  exact add_le_add (mul_le_mul ha hb (abs_nonneg _) (by positivity))
    (mul_le_mul hc hd (abs_nonneg _) (by positivity))

/-- The cubic allowance covers normalization by Euclid and the fixed
arithmetic at the padded register length. -/
theorem schoolbook_bound (H a b : ℕ) (hb : b ≤ 2^(2*H+1)) :
    (12 + gcdSteps a b) * (8 * (2*H+3)^2) ≤ unitCost H := by
  have h := gcdSteps_le a b _ hb
  refine le_trans (Nat.mul_le_mul_right _ (Nat.add_le_add_left h 12)) ?_
  unfold unitCost
  nlinarith [Nat.zero_le (H^3)]

/-- A comparison, sign change or copy needs only the fixed allowance. -/
theorem fixed_schoolbook_le (H : ℕ) :
    12 * (8 * (2*H+3)^2) ≤ unitCost H := by
  have h := schoolbook_bound H 0 0 (Nat.zero_le _)
  rw [gcdSteps, dite_eq_left rfl, Nat.add_zero] at h
  exact h

/-- Every operand in Euclid's computation fits in the same registers.
The last two indices are the returned gcd and the number of remainders. -/
inductive EuclideanRun (B : ℕ) : ℕ → ℕ → ℕ → ℕ → Prop where
  | done {a : ℕ} (ha : a ≤ B) : EuclideanRun B a 0 a 0
  | step {a b g k : ℕ} (ha : a ≤ B) (h : b ≠ 0) (rest : EuclideanRun B b (a % b) g k) :
      EuclideanRun B a b g (1+k)

theorem euclid {B a b : ℕ} (ha : a ≤ B) (hb : b ≤ B) :
    EuclideanRun B a b (Nat.gcd a b) (gcdSteps a b) := by
  by_cases h : b = 0
  · subst b
    rw [Nat.gcd_zero_right, gcdSteps, dite_eq_left rfl]
    exact .done ha
  · rw [Nat.gcd_comm a b, Nat.gcd_rec, Nat.gcd_comm (a%b) b, gcdSteps, dite_eq_right h]
    exact .step ha h (euclid hb ((Nat.mod_lt a (Nat.pos_of_ne_zero h)).le.trans hb))
termination_by b
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero h)

inductive Arithmetic where
  | add | sub | mul | div

namespace Arithmetic

def eval (op : Arithmetic) (x y : ℚ) : ℚ :=
  match op with
  | .add => x + y
  | .sub => x - y
  | .mul => x * y
  | .div => x / y

/-- Unreduced integer pair computed before normalization. -/
def parts (op : Arithmetic) (x y : ℚ) : ℤ × ℤ :=
  match op with
  | .add => (x.num * y.den + y.num * x.den, (x.den : ℤ) * y.den)
  | .sub => (x.num * y.den - y.num * x.den, (x.den : ℤ) * y.den)
  | .mul => (x.num * y.num, (x.den : ℤ) * y.den)
  | .div => (x.num * y.den, (x.den : ℤ) * y.num)

theorem eval_eq (op : Arithmetic) (x y : ℚ) :
    op.eval x y = Rat.divInt (op.parts x y).1 (op.parts x y).2 := by
  cases op with
  | add => simpa only [eval, parts, Rat.mkRat_eq_divInt, Int.natCast_mul] using Rat.add_def' x y
  | sub => simpa only [eval, parts, Rat.mkRat_eq_divInt, Int.natCast_mul] using Rat.sub_def' x y
  | mul => simpa only [eval, parts, Rat.mkRat_eq_divInt, Int.natCast_mul] using Rat.mul_def' x y
  | div => exact Rat.div_def' x y

/-- Moving the sign to the numerator and dividing both parts by the
computed gcd gives the canonical fraction. The first branch implements
the convention for division by zero. Elimination uses nonzero pivots. -/
theorem reduced (op : Arithmetic) (x y : ℚ) :
    let p := op.parts x y
    let g := Nat.gcd p.1.natAbs p.2.natAbs
    ((op.eval x y).num, (op.eval x y).den) =
      if p.2 = 0 then (0,1) else (p.2.sign * p.1 / g, p.2.natAbs / g) := by
  dsimp only
  rw [eval_eq]
  generalize op.parts x y = p
  obtain ⟨a,b⟩ := p
  by_cases hb : b = 0
  · simp [hb]
  · simp [hb, Rat.num_divInt, Rat.den_divInt, Int.gcd, Nat.gcd_comm b.natAbs a.natAbs]

theorem parts_bound (op : Arithmetic) (x y : ℚ) :
    let H := max (width x) (width y)
    let p := op.parts x y
    p.1.natAbs ≤ 2^(2*H+1) ∧ p.2.natAbs ≤ 2^(2*H+1) := by
  let H := max (width x) (width y)
  obtain ⟨hx,dx⟩ := parts_le ((small_width x).mono (le_max_left _ (width y)))
  obtain ⟨hy,dy⟩ := parts_le ((small_width y).mono (le_max_right (width x) _))
  have xd : |(x.den : ℤ)| ≤ 2^H := by rw [abs_of_nonneg (Int.natCast_nonneg _)]; exact dx
  have yd : |(y.den : ℤ)| ≤ 2^H := by rw [abs_of_nonneg (Int.natCast_nonneg _)]; exact dy
  have product {a b : ℤ} (ha : |a| ≤ 2^H) (hb : |b| ≤ 2^H) :
      |a*b| ≤ 2^(2*H+1) := by
    have h : |(0 : ℤ)| ≤ 2^H := by simp
    simpa using raw_bound ha hb h h
  have raw : |(op.parts x y).1| ≤ 2^(2*H+1) ∧ |(op.parts x y).2| ≤ 2^(2*H+1) := by
    cases op with
    | add => exact ⟨raw_bound hx yd hy xd, product xd yd⟩
    | sub =>
      refine ⟨?_, product xd yd⟩
      have hn : |-y.num| ≤ 2^H := by rw [abs_neg]; exact hy
      simpa only [parts, neg_mul, sub_eq_add_neg] using raw_bound hx yd hn xd
    | mul => exact ⟨product hx hy, product xd yd⟩
    | div => exact ⟨product hx yd, product xd hy⟩
  rw [← Int.natCast_natAbs, ← Int.natCast_natAbs] at raw
  dsimp only
  exact_mod_cast raw

/-- Fixed integer work and the remainder operations for this fraction. -/
def schoolbook (op : Arithmetic) (x y : ℚ) :=
  let p := op.parts x y
  let H := max (width x) (width y)
  (12 + gcdSteps p.1.natAbs p.2.natAbs) * (8 * (2*H+3)^2)

theorem normalization (op : Arithmetic) (x y : ℚ) :
    let p := op.parts x y
    let H := max (width x) (width y)
    EuclideanRun (2^(2*H+1)) p.1.natAbs p.2.natAbs
      (Nat.gcd p.1.natAbs p.2.natAbs) (gcdSteps p.1.natAbs p.2.natAbs) :=
  euclid (op.parts_bound x y).1 (op.parts_bound x y).2

theorem schoolbook_le_charge (op : Arithmetic) (x y : ℚ) :
    op.schoolbook x y ≤ charge x y :=
  schoolbook_bound _ _ _ (op.parts_bound x y).2

end Arithmetic

end Minlp.RationalElimination
