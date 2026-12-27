module

public import Minlp.BinaryAliasSafety
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Binary aliases with real coefficients and perturbed spin magnitudes

See `report/topics/binary-aliases/method.tex` and `details.tex`. An
endpoint row forces its identities as long as the residual is smaller
than each relevant coefficient. A dominance test may use nominal
coefficients if the strict gap also covers their total error.
-/

noncomputable section
namespace Minlp.BinaryAliases.RealForm

open Finset BooleanDP
open scoped Classical

variable {V : Type*}

def bit (b : Bool) : ℝ := if b then 1 else 0
def sign (b : Bool) : ℝ := if b then 1 else -1

/-- The selector is zero at the lower extreme when `low` is true. -/
def extreme (a : ℝ) (low : Bool) := if low then min 0 a else max 0 a

theorem endpoint_real (S : Finset V) (a : V → ℝ) (s : V) (b : ℝ) (low : Bool)
    (h₀ : b = ∑ i ∈ S, extreme (a i) low)
    (h₁ : b - a s = ∑ i ∈ S, extreme (a i) (!low))
    (x : Bits V) {i : V} (hi : i ∈ S)
    (gap : |a s * bit (x s) + (∑ j ∈ S, a j * bit (x j)) - b| < |a i|) :
    (Rule.mk i (some s) (if a i < 0 then low else !low)).holds x := by
  let p := if x s then !low else low
  let err := fun j => a j * bit (x j) - extreme (a j) p
  have rhs : b - a s * bit (x s) = ∑ j ∈ S, extreme (a j) p := by
    cases e : x s <;> simp [p,e,bit,h₀]
    simpa [h₀] using h₁
  have total : |∑ j ∈ S, err j| < |a i| := by
    unfold err
    rw [sum_sub_distrib, ← rhs]
    convert gap using 2
    ring
  have small : |err i| < |a i| := by
    apply lt_of_le_of_lt _ total
    have nn (j : V) : 0 ≤ err j ↔ extreme (a j) p ≤ a j * bit (x j) := sub_nonneg
    cases hp : p
    · have hn (j : V) : err j ≤ 0 := by
        cases h : x j <;> simp [err, extreme, hp, bit,h]
      rw [abs_of_nonpos (hn i), abs_of_nonpos (sum_nonpos fun j _ => hn j), ← sum_neg_distrib]
      exact single_le_sum (fun j _ => neg_nonneg.mpr (hn j)) hi
    · have hn (j : V) : 0 ≤ err j := by
        rw [nn]
        cases h : x j <;> simp [extreme, hp, bit]
      rw [abs_of_nonneg (hn i), abs_of_nonneg (sum_nonneg fun j _ => hn j)]
      exact single_le_sum (fun j _ => hn j) hi
  by_cases h : a i < 0
  · cases low <;> cases hs : x s <;> cases hx : x i <;>
      simp [Rule.holds, Rule.target, err, extreme, bit, p, hs, hx, h, min_eq_right h.le,
        max_eq_left h.le] at *
  · have he := le_of_not_gt h
    cases low <;> cases hs : x s <;> cases hx : x i <;>
      simp [Rule.holds, Rule.target, err, extreme, bit, p, hs, hx, h, min_eq_left he,
        max_eq_right he] at *

variable [Fintype V]

/-- A pair can be stored in either orientation. -/
structure Quadratic (V : Type*) where
  constant : ℝ
  linear : V → ℝ
  pair : V → V → ℝ
  diagonal : ∀ i, pair i i = 0

namespace Quadratic
variable (m : Quadratic V)

def eval (x : V → ℝ) := m.constant + (∑ i, m.linear i * x i) +
  ∑ i, ∑ j, m.pair i j * x i * x j

def edge (i j : V) := m.pair i j + m.pair j i
def field (i : V) := 2 * m.linear i + ∑ j, m.edge i j
def offset := 4 * m.constant + 2 * (∑ i, m.linear i) + ∑ i, ∑ j, m.pair i j

def energy (s : V → ℝ) (S : Finset V) :=
  (∑ i ∈ S, m.field i * s i) + ∑ i ∈ S, ∑ j ∈ S, m.pair i j * s i * s j

/-- The spin expansion holds off the cube too, before any squares
of variables have been reduced using idempotence. -/
theorem expansion_real (s : V → ℝ) :
    4 * m.eval (fun i => (1 + s i) / 2) = m.offset + m.energy s univ := by
  have lin (i : V) : 4 * (m.linear i * ((1 + s i) / 2)) =
      2 * m.linear i + 2 * m.linear i * s i := by ring
  have pair (i j : V) : 4 * (m.pair i j * ((1 + s i) / 2) * ((1 + s j) / 2)) =
      m.pair i j + m.pair i j * s i + m.pair i j * s j + m.pair i j * s i * s j := by ring
  have rev : (∑ i, ∑ j, m.pair j i * s i) = ∑ i, ∑ j, m.pair i j * s j := sum_comm
  simp only [eval, offset, energy, field, edge, mul_add, mul_sum, lin, pair, add_mul,
    sum_add_distrib, sum_mul, rev]
  ring

/-- `w` specifies the spin magnitudes. Unit magnitudes recover the binary cube. -/
def cost (w : V → ℝ) (x : Bits V) := m.eval fun i => (1 + w i * sign (x i)) / 2

theorem unit_cost (x : Bits V) : m.cost (fun _ => 1) x = m.eval (bit ∘ x) := by
  unfold cost
  congr 1
  funext i
  cases h : x i <;> simp [sign,bit,h]

end Quadratic

/-- The entire dependence of an objective on one bit. -/
structure Slice (F : Bits V → ℝ) (i : V) (R : Bits V → ℝ) (H : ℝ) (q : V → ℝ) : Prop where
  independent : ∀ x b, R (Function.update x i b) = R x
  formula : ∀ x, 4 * F x = R x +
    sign (x i) * (H + ∑ k ∈ univ.erase i, q k * sign (x k))

/-- At fixed magnitudes, fields and edges scale by one and two factors. -/
theorem Quadratic.slice (m : Quadratic V) (w : V → ℝ) (i : V) :
    Slice (m.cost w) i (fun x => m.offset +
      m.energy (fun k => w k * sign (x k)) (univ.erase i))
      (m.field i * w i) (fun k => m.edge i k * w i * w k) := by
  constructor
  · intro x b
    have he (k : V) (hk : k ∈ univ.erase i) :
        Function.update x i b k = x k := Function.update_of_ne (mem_erase.mp hk).1 _ _
    unfold Quadratic.energy
    congr 2
    · exact sum_congr rfl fun k hk => by simp only [he k hk]
    · exact sum_congr rfl fun k hk => sum_congr rfl fun j hj => by simp only [he k hk,he j hj]
  · intro x
    let s := fun k => w k * sign (x k)
    let term := fun j k => m.pair j k * s j * s k
    let S := univ.erase i
    have row (j : V) : (∑ k, term j k) = (∑ k ∈ S, term j k) + term j i :=
      (sum_erase_add _ _ (mem_univ i)).symm
    have col : (∑ j, ∑ k, term j k) = (∑ j ∈ S, ∑ k ∈ S, term j k) +
        sign (x i) * (∑ k ∈ S, m.edge i k * w i * w k * sign (x k)) := by
      rw [← sum_erase_add _ _ (mem_univ i)]
      change (∑ j ∈ S, ∑ k, term j k) + (∑ k, term i k) = _
      have z : term i i = 0 := by simp [term,m.diagonal]
      simp only [row, sum_add_distrib, z, add_zero, add_assoc]
      rw [← sum_add_distrib, mul_sum]
      congr 1
      refine sum_congr rfl fun k _ => ?_
      unfold term s Quadratic.edge
      ring
    change 4 * m.eval (fun k => (1 + s k) / 2) = m.offset + m.energy s S + _
    unfold term S at col
    rw [m.expansion_real, Quadratic.energy, Quadratic.energy, col,
      ← sum_erase_add _ (fun j => m.field j * s j) (mem_univ i)]
    unfold S s
    ring

variable {F R : Bits V → ℝ} {i : V} {H : ℝ} {q : V → ℝ}

private theorem Slice.update (h : Slice F i R H q) (x : Bits V) (b : Bool) :
    4 * F (Function.update x i b) =
      R x + sign b * (H + ∑ k ∈ univ.erase i, q k * sign (x k)) := by
  rw [h.formula, h.independent, Function.update_self]
  congr 3
  exact sum_congr rfl fun k hk => by rw [Function.update_of_ne (mem_erase.mp hk).1]

theorem Slice.fixed_spin (h : Slice F i R H q) (x : Bits V) (b : Bool) :
    4 * F ((Rule.mk i none b).lift x) = R x + sign b * H +
      ∑ k ∈ univ.erase i, sign b * q k * sign (x k) := by
  change 4 * F (Function.update x i b) = _
  rw [h.update, mul_add, mul_sum, add_assoc]
  simp only [mul_assoc]

theorem Slice.aliased_spin (h : Slice F i R H q) (x : Bits V) (b : Bool) (j : V) (ne : j ≠ i) :
    let t := if b then (-1:ℝ) else 1
    4 * F ((Rule.mk i (some j) b).lift x) = R x + t * q j + t * H * sign (x j) +
      ∑ k ∈ (univ.erase i).erase j, t * q k * sign (x j) * sign (x k) := by
  intro t
  change 4 * F (Function.update x i (if b then !(x j) else x j)) = _
  rw [h.update, ← sum_erase_add _ _ (mem_erase.mpr ⟨ne,mem_univ _⟩)]
  have edge (k : V) : t * q k * sign (x j) * sign (x k) =
      t * sign (x j) * (q k * sign (x k)) := by ring
  simp only [edge, ← mul_sum]
  cases b <;> cases x j <;> simp [sign,t] <;> ring

def flipAt (i : V) (x : Bits V) := Function.update x i (!(x i))

/-- Error in twice the change of objective under a flip, in the units of
the spin field. An exact expansion has zero error. -/
def ErrorBound (F : Bits V → ℝ) (i : V) (H : ℝ) (q : V → ℝ) (e : ℝ) : Prop :=
  ∀ x, |2 * (F x - F (flipAt i x)) -
    sign (x i) * (H + ∑ k ∈ univ.erase i, q k * sign (x k))| ≤ e

private theorem Slice.difference (h : Slice F i R H q) (x : Bits V) :
    2 * (F x - F (flipAt i x)) = sign (x i) * (H + ∑ k ∈ univ.erase i, q k * sign (x k)) := by
  have hflip := h.update x (!(x i))
  rw [show sign (!(x i)) = -sign (x i) by cases x i <;> simp [sign]] at hflip
  unfold flipAt
  linarith only [h.formula x,hflip]

theorem Slice.exact_test (h : Slice F i R H q) : ErrorBound F i H q 0 := by
  intro x
  rw [h.difference, sub_self, abs_zero]

private theorem abs_sign (b : Bool) : |sign b| = 1 := by cases b <;> simp [sign]

/-- Carrying the sum of the absolute weights also covers a nominal
coefficient that has cancelled to zero. -/
theorem Slice.weighted_test (h : Slice F i R H q) {H₀ w δ : ℝ} {q₀ W : V → ℝ}
    (hh : |H-H₀| ≤ δ*w) (he : ∀ k ∈ univ.erase i, |q k-q₀ k| ≤ δ*W k) :
    ErrorBound F i H₀ q₀ (δ * (w + ∑ k ∈ univ.erase i, W k)) := by
  intro x
  rw [h.difference, ← mul_sub, abs_mul, abs_sign, one_mul, add_sub_add_comm, ← sum_sub_distrib,
    mul_add, mul_sum]
  refine (abs_add_le _ _).trans (add_le_add hh ((abs_sum_le_sum_abs _ _).trans ?_))
  refine sum_le_sum fun k hk => ?_
  rw [← sub_mul, abs_mul, abs_sign, mul_one]
  exact he k hk

omit [Fintype V] in
theorem magnitude_error {x y ε : ℝ} (hx : |x-1| ≤ 2*ε) (hy : |y-1| ≤ 2*ε) :
    |x-1| ≤ (1+2*ε)^2-1 ∧ |x*y-1| ≤ (1+2*ε)^2-1 := by
  have hn := (abs_nonneg _).trans hx
  have hb : |y| ≤ 1 + 2*ε := by
    have := abs_sub_abs_le_abs_sub y 1
    rw [abs_one] at this
    linarith
  refine ⟨hx.trans (by nlinarith [sq_nonneg ε]), ?_⟩
  rw [show x*y-1 = (x-1)*y + (y-1) by ring]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul]
  exact (add_le_add (mul_le_mul hx hb (abs_nonneg _) hn) hy).trans_eq (by ring)

theorem merge_error {x y a b u v δ : ℝ} (hx : |x-a| ≤ δ*u) (hy : |y-b| ≤ δ*v) (t : Bool) :
    |(x + sign t * y) - (a + sign t * b)| ≤ δ*(u+v) := by
  rw [add_sub_add_comm, ← mul_sub, mul_add]
  refine (abs_add_le _ _).trans (add_le_add hx ?_)
  rwa [abs_mul, abs_sign, one_mul]

/-- Both tests allow a bound on coefficient errors and a requested
strict improvement in objective units. -/
inductive Test (F : Bits V → ℝ) (margin : ℝ) : Rule V → Prop
  | field (i : V) (H e : ℝ) (q : V → ℝ) (err : ErrorBound F i H q e)
      (gap : 2*margin + e + (∑ k ∈ univ.erase i, |q k|) < |H|) :
      Test F margin ⟨i,none,decide (H < 0)⟩
  | bond (i j : V) (ne : j ≠ i) (H e : ℝ) (q : V → ℝ) (err : ErrorBound F i H q e)
      (gap : 2*margin + e + |H| + (∑ k ∈ (univ.erase i).erase j, |q k|) < |q j|) :
      Test F margin ⟨i,some j,decide (0 < q j)⟩

variable {r : Rule V} {rs : List (Rule V)} {x : Bits V} {margin : ℝ}

omit [Fintype V] in
private theorem rest (S : Finset V) (q : V → ℝ) (x : Bits V) (i : V) :
    -(∑ k ∈ S, |q k|) ≤ sign (x i) * ∑ k ∈ S, q k * sign (x k) := by
  rw [mul_sum, ← sum_neg_distrib]
  refine sum_le_sum fun k _ => ?_
  simpa only [abs_mul, abs_sign, one_mul, mul_one] using
    neg_abs_le (sign (x i) * (q k * sign (x k)))

theorem Test.improves (t : Test F margin r) (bad : ¬r.holds x) :
    F (flipAt r.index x) + margin < F x := by
  cases t with
  | field i H e q err gap =>
    have eq : sign (x i) * H = |H| := by
      by_cases h : H < 0
      · cases v : x i <;> simp [Rule.holds, Rule.target, sign, v, h, abs_of_neg h] at *
      · cases v : x i <;> simp [Rule.holds, Rule.target, sign, v, h, abs_of_nonneg (le_of_not_gt h)] at *
    have low := (abs_le.mp (err x)).1
    rw [mul_add, eq] at low
    change F (flipAt i x) + margin < F x
    linarith only [low, gap, rest (univ.erase i) q x i]
  | bond i j ne H e q err gap =>
    have eq : sign (x i) * (q j * sign (x j)) = |q j| := by
      by_cases h : 0 < q j
      · cases v : x i <;> cases w : x j <;>
          simp [Rule.holds, Rule.target, sign, v, w, h, abs_of_pos h] at *
      · cases v : x i <;> cases w : x j <;>
          simp [Rule.holds, Rule.target, sign, v, w, h, abs_of_nonpos (le_of_not_gt h)] at *
    have low := (abs_le.mp (err x)).1
    have hh : -|H| ≤ sign (x i)*H := by
      simpa only [abs_mul,abs_sign,one_mul] using neg_abs_le (sign (x i)*H)
    rw [← sum_erase_add _ _ (mem_erase.mpr ⟨ne,mem_univ _⟩), mul_add, mul_add, eq] at low
    change F (flipAt i x) + margin < F x
    linarith only [low, gap, rest ((univ.erase i).erase j) q x i,hh]

def Best (F : Bits V → ℝ) (x : Bits V) := ∀ y, F x ≤ F y

theorem Test.forced_real (t : Test F margin r) (h : 0 ≤ margin) (opt : Best F x) :
    r.holds x := by
  by_contra bad
  exact (t.improves bad).not_ge ((opt _).trans (le_add_of_nonneg_right h))

/-- Each test uses the objective with all earlier replacements made. -/
inductive Derivation (margin : ℝ) : (Bits V → ℝ) → List (Rule V) → Prop
  | nil (F : Bits V → ℝ) : Derivation margin F []
  | cons {F : Bits V → ℝ} {r : Rule V} {rs : List (Rule V)}
      (t : Test F margin r) (next : Derivation margin (F ∘ r.lift) rs) :
      Derivation margin F (r :: rs)

def reduced (F : Bits V → ℝ) (rs : List (Rule V)) :=
  rs.foldl (fun G r => G ∘ r.lift) F

omit [Fintype V] in
theorem agreement (F : Bits V → ℝ) (h : keeps rs x) : reduced F rs x = F x := by
  induction rs generalizing F with
  | nil => rfl
  | cons r rs ih =>
    change reduced (F ∘ r.lift) rs x = _
    rw [ih _ (fun a ha => h a (List.mem_cons_of_mem _ ha)), Function.comp_apply,
      Rule.lift_eq (h r List.mem_cons_self)]

/-- Any point that breaks a relation, including a late one, loses
more than the margin to every minimizer. -/
theorem Derivation.loss_real (c : Derivation margin F rs) (nonneg : 0 ≤ margin)
    {z : Bits V} (opt : Best F z) (bad : ¬ keeps rs x) : F z + margin < F x := by
  induction c with
  | nil => simp [keeps] at bad
  | @cons F r rs t _ ih =>
    by_cases hh : r.holds x
    · have h' : ¬ keeps rs x := fun hk => bad (by simpa [keeps,hh] using hk)
      have hz := Rule.lift_eq (t.forced_real nonneg opt)
      have opt' : Best (F ∘ r.lift) z := by
        intro y
        rw [Function.comp_apply,hz]
        exact opt _
      simpa only [Function.comp_apply,hz,Rule.lift_eq hh] using ih opt' h'
    · exact (add_le_add_left (opt _) _).trans_lt (t.improves hh)

theorem Derivation.all_rules (c : Derivation margin F rs) (nonneg : 0 ≤ margin)
    (opt : Best F x) : keeps rs x := by
  by_contra bad
  exact (c.loss_real nonneg opt bad).not_ge (le_add_of_nonneg_right nonneg)

/-- A partial list of restrictions preserves all minima of the original
objective. An alternative objective must agree on the restricted set. -/
theorem Derivation.preserve (c : Derivation margin F rs) (nonneg : 0 ≤ margin)
    {ss : List (Rule V)} (sub : ss ⊆ rs) {G : Bits V → ℝ}
    (same : ∀ y, keeps ss y → G y = F y) :
    (keeps ss x ∧ ∀ y, keeps ss y → G x ≤ G y) ↔ Best F x := by
  have kept (z : Bits V) (opt : Best F z) : keeps ss z :=
    fun r hr => c.all_rules nonneg opt r (sub hr)
  constructor
  · rintro ⟨hx,hm⟩ y
    obtain ⟨z,_,hz⟩ := univ.exists_min_image F univ_nonempty
    have best : Best F z := fun u => hz u (mem_univ _)
    have h := hm z (kept z best)
    rw [same x hx,same z (kept z best)] at h
    exact h.trans (best y)
  · intro opt
    refine ⟨kept x opt,fun y hy => ?_⟩
    rw [same x (kept x opt),same y hy]
    exact opt y

theorem Derivation.quotient_real (c : Derivation margin F rs) (nonneg : 0 ≤ margin) :
    (keeps rs x ∧ ∀ y, keeps rs y → reduced F rs x ≤ reduced F rs y) ↔ Best F x :=
  c.preserve nonneg (fun _ h => h) (fun _ h => agreement F h)

/-- Let `G` evaluate each sign vector at the magnitudes of an accepted
point. Its best sign vector obeys the chain even when the sign vector
of the accepted point does not. -/
theorem Derivation.transfer_at_magnitudes {G : Bits V → ℝ} (c : Derivation 0 G rs)
    {D E T B EQ native : ℝ} (hd : 0 ≤ D)
    (lower : ∀ z, keeps rs z → B - EQ ≤ reduced F rs z)
    (global : ∀ z, F z ≤ G z + D) (refined : ∀ z, keeps rs z → F z ≤ G z + T)
    (evaluation : G x ≤ native + 2 * E) :
    B - EQ - min (2 * (D + E)) (T + 2 * E) ≤ native := by
  obtain ⟨z,_,hz⟩ := univ.exists_min_image G univ_nonempty
  have best : Best G z := fun u => hz u (mem_univ _)
  have hk := c.all_rules le_rfl best
  have hb := (lower z hk).trans_eq (agreement F hk)
  rw [sub_le_iff_le_add, ← min_add_add_left, le_min_iff]
  constructor
  · linarith only [hb,global z,best x,evaluation,hd]
  · linarith only [hb,refined z hk,best x,evaluation]

/-- A lattice step larger than the residual allowance forces equality. -/
theorem lattice_exact {d step tolerance : ℝ} (step_gt : tolerance < step)
    (hd : |d| ≤ tolerance) (lattice : ∃ n : ℤ, d = step * n) : d = 0 := by
  obtain ⟨n,rfl⟩ := lattice
  by_cases h : n = 0
  · simp [h]
  have pos := (abs_nonneg _).trans_lt (hd.trans_lt step_gt)
  have le : (1 : ℝ) ≤ |(n:ℝ)| := by exact_mod_cast (show (1:ℤ) ≤ |n| from abs_pos.mpr h)
  rw [abs_mul, abs_of_pos pos] at hd
  exact (step_gt.not_ge ((le_mul_of_one_le_right pos.le le).trans hd)).elim

section Movement

variable {y : V → ℝ} {ε : ℝ}

omit [Fintype V] in
private theorem bit_le (b : Bool) : |bit b| ≤ 1 := by cases b <;> simp [bit]

omit [Fintype V] in
/-- Repeated factors are counted separately in the degree. -/
theorem product_movement (hε : 0 ≤ ε) (hy : ∀ i, |y i - bit (x i)| ≤ ε) (L : List V) :
    |(L.map y).prod - (L.map (bit ∘ x)).prod| ≤
      L.length * ε * (1 + ε) ^ (L.length-1) := by
  have pos : 1 ≤ 1 + ε := le_add_of_nonneg_right hε
  have prod (T : List V) : |(T.map y).prod| ≤ (1 + ε) ^ T.length := by
    induction T with
    | nil => simp
    | cons i T ih =>
      have h : |y i| ≤ 1 + ε := by
        linarith only [hy i,abs_sub_abs_le_abs_sub (y i) (bit (x i)),bit_le (x i)]
      rw [List.map_cons,List.prod_cons,abs_mul,List.length_cons,pow_succ']
      exact mul_le_mul h ih (abs_nonneg _) (zero_le_one.trans pos)
  induction L with
  | nil => simp
  | cons i L ih =>
    rw [List.map_cons,List.map_cons,List.prod_cons,List.prod_cons,Function.comp_apply,
      List.length_cons,Nat.add_sub_cancel,Nat.cast_add,Nat.cast_one]
    let a := (L.map y).prod
    let b := (L.map (bit ∘ x)).prod
    have eq : y i * a - bit (x i) * b =
        (y i - bit (x i)) * a + bit (x i) * (a - b) := by ring
    rw [eq]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul,abs_mul]
    have mono := pow_le_pow_right₀ pos (Nat.sub_le L.length 1)
    have h := ih.trans (mul_le_mul_of_nonneg_left mono (mul_nonneg (Nat.cast_nonneg _) hε))
    exact (add_le_add (mul_le_mul (hy i) (prod L) (abs_nonneg _) hε)
      (mul_le_mul (bit_le (x i)) h (abs_nonneg _) zero_le_one)).trans_eq (by ring)

omit [Fintype V] in
theorem degree_bound (hε : 0 ≤ ε) (small : ε ≤ 1 / 99999) (hy : ∀ i, |y i - bit (x i)| ≤ ε)
    (L : List V) (deg : L.length ≤ 64) :
    |(L.map y).prod - (L.map (bit ∘ x)).prod| ≤ 1.0007 * ε * L.length := by
  have pow : (1 + ε) ^ (L.length-1) ≤ 1.0007 := by
    calc
      _ ≤ (1 + ε) ^ 63 := pow_le_pow_right₀ (le_add_of_nonneg_right hε) (by omega)
      _ ≤ (1 + 1 / 99999 : ℝ) ^ 63 :=
        pow_le_pow_left₀ (by positivity) (add_le_add_right small _) _
      _ ≤ _ := by norm_num
  exact (product_movement hε hy L).trans ((mul_le_mul_of_nonneg_left pow
    (mul_nonneg (Nat.cast_nonneg _) hε)).trans_eq (by ring))

private theorem binary_product (x : Bits V) (L : List V) :
    (L.map (bit ∘ x)).prod = if ∀ i ∈ L, x i = true then 1 else 0 := by
  induction L with
  | nil => simp
  | cons i L ih => cases h : x i <;> simp [h,ih,bit]

/-- Removing repeated factors incurs an error on a perturbed point even
though it preserves every binary value. -/
theorem repeated_factor (hε : 0 ≤ ε) (small : ε ≤ 1 / 99999)
    (hy : ∀ i, |y i - bit (x i)| ≤ ε) (L : List V) (deg : L.length ≤ 64) :
    |(L.map y).prod - (L.dedup.map y).prod| ≤ 4 * ε * L.length := by
  have len := L.dedup_sublist.length_le
  have h := degree_bound hε small hy L deg
  have h' := degree_bound hε small hy L.dedup (len.trans deg)
  rw [binary_product] at h h'
  simp only [List.mem_dedup] at h'
  rw [abs_sub_comm] at h'
  refine (abs_sub_le _ _ _).trans ((add_le_add h h').trans ?_)
  have le : (L.dedup.length : ℝ) ≤ L.length := by exact_mod_cast len
  linarith only [mul_le_mul_of_nonneg_left le hε, mul_nonneg hε (Nat.cast_nonneg (α := ℝ) L.length)]

/-! ## Row margins on the expanded products -/

variable {K : Type*} [Fintype K] (c : K → ℝ) (factors : K → List V)

def rowValue (z : V → ℝ) := ∑ k, c k * ((factors k).map z).prod

def rowScale := ∑ k, max 1 ((factors k).length : ℝ) * |c k|

omit [Fintype V] in
/-- A constant is the product of an empty list. Do not remove repeated
factors or cancel coefficients before computing the scale. -/
theorem row_movement (hε : 0 ≤ ε) (small : ε ≤ 1/99999)
    (hy : ∀ i, |y i - bit (x i)| ≤ ε) (deg : ∀ k, (factors k).length ≤ 64) :
    |rowValue c factors y - rowValue c factors (bit ∘ x)| ≤ 2*ε*rowScale c factors := by
  rw [rowValue, rowValue, ← sum_sub_distrib, rowScale, mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun k _ => ?_)
  rw [← mul_sub, abs_mul]
  have h : 1.0007*ε*((factors k).length : ℝ) ≤ 2*ε*max 1 ((factors k).length : ℝ) :=
    mul_le_mul (by linarith only [hε]) (le_max_right _ _) (by positivity) (by positivity)
  rw [← mul_assoc (2*ε), mul_comm _ |c k|]
  exact mul_le_mul_of_nonneg_left ((degree_bound hε small hy _ (deg k)).trans h) (abs_nonneg _)

/-- Boolean collection groups products by their sets of variables. This
includes the empty set, which carries the constant. A common divisor of
the collected coefficients is a divisor of every binary row value. -/
theorem collected_lattice (x : Bits V) {step : ℝ}
    (divides : ∀ S : Finset V, ∃ n : ℤ, (∑ k with (factors k).toFinset = S, c k) = step*n) :
    ∃ n : ℤ, rowValue c factors (bit ∘ x) = step*n := by
  choose n hn using divides
  let hit := fun S : Finset V => ∀ i ∈ S, x i = true
  refine ⟨∑ S : Finset V, if hit S then n S else 0, ?_⟩
  rw [rowValue, ← sum_fiberwise univ (fun k => (factors k).toFinset), Int.cast_sum, mul_sum]
  refine sum_congr rfl fun S _ => ?_
  calc
    _ = ∑ k with (factors k).toFinset = S, c k * (if hit S then 1 else 0) := by
      refine sum_congr rfl fun k hk => ?_
      have h : hit S ↔ ∀ i ∈ factors k, x i = true := by
        rw [← (mem_filter.mp hk).2]
        simp [hit]
      simp only [binary_product, h]
    _ = _ := by rw [← sum_mul, hn]; by_cases h : hit S <;> simp [h]

def violation (equality : Bool) (s : ℝ) := if equality then |s| else max s 0

private theorem violation_move (equality : Bool) (r z : ℝ) :
    violation equality r ≤ violation equality z + |z-r| := by
  cases equality <;> simp only [violation, Bool.false_eq_true, ite_false, ite_true]
  · exact max_le (by linarith only [le_max_left z 0, neg_le_abs (z-r)])
      (add_nonneg (le_max_right _ _) (abs_nonneg _))
  · rw [abs_sub_comm]
    linarith only [abs_sub_abs_le_abs_sub r z]

omit [Fintype V] in
/-- The error in evaluating the row and the excess in its comparison
threshold must fit in the unused half of the doubled margin. -/
theorem rounded_row (equality : Bool) (hε : 0 ≤ ε) (small : ε ≤ 1/99999)
    (hy : ∀ i, |y i - bit (x i)| ≤ ε) (deg : ∀ k, (factors k).length ≤ 64)
    {v T ec eg step : ℝ} (accepted : v ≤ T + ec)
    (evaluation : violation equality (rowValue c factors y) ≤ v + eg)
    (paid : ec + eg ≤ T + 2*ε*rowScale c factors)
    (gap : 2*(T + 2*ε*rowScale c factors) < step)
    (lattice : ∃ n : ℤ, rowValue c factors (bit ∘ x) = step*n) :
    violation equality (rowValue c factors (bit ∘ x)) = 0 := by
  let r := rowValue c factors (bit ∘ x)
  have bound : violation equality r ≤ 2*(T + 2*ε*rowScale c factors) := by
    refine (violation_move equality r (rowValue c factors y)).trans ?_
    exact (add_le_add evaluation (row_movement c factors hε small hy deg)).trans
      (by linarith only [paid,accepted])
  cases equality <;> simp only [violation, Bool.false_eq_true, ite_false, ite_true] at bound ⊢
  · by_cases pos : 0 < r
    · rw [max_eq_left pos.le] at bound
      have eq := lattice_exact gap ((abs_of_pos pos).le.trans bound) lattice
      exact (pos.ne' eq).elim
    · exact max_eq_right (le_of_not_gt pos)
  · exact abs_eq_zero.mpr (lattice_exact gap bound lattice)

end Movement

namespace Quadratic

variable (m : Quadratic V)

def derivative (r : V → ℝ) (i : V) := m.linear i + ∑ j, m.edge i j * r j

theorem expansion_at (r t : V → ℝ) :
    m.eval (r+t) - m.eval r = (∑ i, t i * m.derivative r i) +
      ∑ i, ∑ j, m.pair i j * t i * t j := by
  have rev : (∑ i, ∑ j, m.pair j i * t i * r j) =
      ∑ i, ∑ j, m.pair i j * t j * r i := sum_comm
  have term (i j : V) :
      m.pair i j * (r i + t i) * (r j + t j) =
      m.pair i j * r i * r j + m.pair i j * t i * r j +
        m.pair i j * t j * r i + m.pair i j * t i * t j := by ring
  have grad (i j : V) : t i * (m.edge i j * r j) =
      m.pair i j * t i * r j + m.pair j i * t i * r j := by unfold edge; ring
  simp only [eval,derivative,Pi.add_apply,term]
  simp only [mul_add,mul_sum,grad,sum_add_distrib,rev,
    show ∀ i, t i * m.linear i = m.linear i * t i from fun i => mul_comm _ _]
  ring

/-- The refined payment for the multilinear part uses derivatives at
a retained bit vector and absolute pair coefficients. -/
theorem refined_movement {r t s : V → ℝ} {ε : ℝ} (hε : 0 ≤ ε) (ht : ∀ i, |t i| ≤ ε)
    (hs : ∀ i, |m.derivative r i| ≤ s i) :
    |m.eval (r+t) - m.eval r| ≤ ε * (∑ i, s i) + ε^2 * ∑ i, ∑ j, |m.pair i j| := by
  rw [m.expansion_at, mul_sum, mul_sum]
  refine (abs_add_le _ _).trans (add_le_add ((abs_sum_le_sum_abs _ _).trans ?_)
    ((abs_sum_le_sum_abs _ _).trans ?_))
  · refine sum_le_sum fun i _ => ?_
    rw [abs_mul]
    exact mul_le_mul (ht i) (hs i) (abs_nonneg _) hε
  · refine sum_le_sum fun i _ => ?_
    rw [mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
    rw [abs_mul,abs_mul,mul_assoc,mul_comm (ε^2),sq]
    exact mul_le_mul_of_nonneg_left (mul_le_mul (ht i) (ht j) (abs_nonneg _) hε) (abs_nonneg _)

end Quadratic
/-- Only the unique largest incident magnitude can pass a bond test. -/
theorem largest_bond (H : ℝ) (q : V → ℝ) {i j k : V}
    (gap : |H| + ∑ v ∈ (univ.erase i).erase j, |q v| < |q j|)
    (ki : k ≠ i) (kj : k ≠ j) : |q k| < |q j| := by
  have hk : k ∈ (univ.erase i).erase j :=
    mem_erase.mpr ⟨kj,mem_erase.mpr ⟨ki,mem_univ _⟩⟩
  exact (single_le_sum (f := fun v => |q v|) (fun _ _ => abs_nonneg _) hk).trans_lt
    ((le_add_of_nonneg_left (abs_nonneg H)).trans_lt gap)

namespace Sparse

/-- Store one oriented pair per coupling. A fixing deletes the incident
edges. An alias redirects them to the parent and discards loops. -/
def redirect (E : Finset (V × V)) (r : Rule V) :=
  let f := fun v => if v = r.index then r.parent.getD r.index else v
  (E.image (Prod.map f f)).filter fun e => e.1 ≠ e.2 ∧ e.1 ≠ r.index ∧ e.2 ≠ r.index

def degree (E : Finset (V × V)) (v : V) :=
  (E.filter fun e => e.1 = v).card + (E.filter fun e => e.2 = v).card

/-- Count a full scan before each reduction, one visit to the eliminated
list for the merge, and one final scan. -/
def visits : Finset (V × V) → List (Rule V) → ℕ
  | E, [] => Fintype.card V + ∑ v, degree E v
  | E, r :: rs => Fintype.card V + (∑ v, degree E v) + degree E r.index +
      visits (redirect E r) rs

theorem full_scan (E : Finset (V × V)) : (∑ v, degree E v) = 2 * E.card := by
  simp only [degree,sum_add_distrib]
  rw [two_mul]
  exact congrArg₂ (· + ·)
    (card_eq_sum_card_fiberwise (f := Prod.fst) (s := E) (fun _ _ => mem_univ _)).symm
    (card_eq_sum_card_fiberwise (f := Prod.snd) (s := E) (fun _ _ => mem_univ _)).symm

private theorem visit_count (E : Finset (V × V)) (rs : List (Rule V)) :
    visits E rs ≤ (rs.length + 1) * (Fintype.card V + 4 * E.card) := by
  induction rs generalizing E with
  | nil =>
    rw [visits,full_scan]
    simp
    omega
  | cons r rs ih =>
    have card : (redirect E r).card ≤ E.card := (card_filter_le ..).trans card_image_le
    have deg := single_le_sum (f := degree E) (fun _ _ => Nat.zero_le _) (mem_univ r.index)
    rw [full_scan] at deg
    rw [visits,full_scan,List.length_cons,Nat.succ_mul (rs.length+1)]
    have bound := (ih (redirect E r)).trans (Nat.mul_le_mul_left (rs.length+1)
      (Nat.add_le_add_left (Nat.mul_le_mul_left 4 card) (Fintype.card V)))
    omega

theorem chain_visits {m : Qubo V} (c : Chain m rs) (E : Finset (V × V)) :
    visits E rs ≤ (Fintype.card V+1) * (Fintype.card V + 4 * E.card) :=
  (visit_count E rs).trans (Nat.mul_le_mul_right _ (Nat.add_le_add_right c.length_le 1))

end Sparse
end Minlp.BinaryAliases.RealForm
