module

public import Minlp.SpinReduction

@[expose] public section

/-!
# Binary aliases and repeated elimination

See `report/topics/binary-aliases/method.tex`. Costs and rows use integer
coefficients after clearing a common positive denominator. Assignments keep
their original index type. A substituted objective ignores the eliminated
coordinate, so an arbitrary value there represents the same reduced point.
-/

noncomputable section
namespace Minlp.BinaryAliases
open Finset BooleanDP
open scoped Classical

variable {V : Type*}

/-- With no parent the bit is fixed to `flip`. With a parent the bit is
copied or complemented. -/
structure Rule (V : Type*) where
  index : V
  parent : Option V
  flip : Bool

def Rule.target (r : Rule V) (x : Bits V) : Bool :=
  match r.parent with
  | none => r.flip
  | some j => if r.flip then !(x j) else x j

def Rule.holds (r : Rule V) (x : Bits V) : Prop := x r.index = r.target x

def Rule.lift (r : Rule V) (x : Bits V) : Bits V :=
  Function.update x r.index (r.target x)

theorem Rule.lift_eq {r : Rule V} {x : Bits V} (h : r.holds x) : r.lift x = x := by
  simp [lift, ← (show x r.index = r.target x from h)]

/-! ## Endpoint probing, with a strict residual allowance -/

namespace Row

/-- `low` denotes the lower extreme when the selector is zero. -/
def extreme (c : ℤ) (low : Bool) : ℤ := if low then min 0 c else max 0 c

def probed (s i : V) (c : ℤ) (low : Bool) : Rule V :=
  ⟨i, some s, if c < 0 then low else !low⟩

def error (c : ℤ) (b low : Bool) : ℤ :=
  if low then c * b.toInt - extreme c low else extreme c low - c * b.toInt

private theorem error_nonneg (c : ℤ) (b low : Bool) : 0 ≤ error c b low := by
  cases b <;> cases low <;> simp [error, extreme]

private theorem gap (c : ℤ) (v b low : Bool)
    (bad : b ≠ if (if c < 0 then low else !low) then !v else v) :
    |c| ≤ error c b (if v then !low else low) := by
  by_cases h : c < 0
  · cases v <;> cases b <;> cases low <;> simp [error, extreme, h, abs_of_neg h] at *
  · cases v <;> cases b <;> cases low <;>
      simp [error, extreme, h, abs_of_nonneg (le_of_not_gt h)] at *

variable (S : Finset V) (a : V → ℤ) (s : V) (b : ℤ) (low : Bool)

/-- The selector is outside the set of other terms `S`. -/
def endpoints : Prop :=
  b = ∑ i ∈ S, extreme (a i) low ∧
    b - a s = ∑ i ∈ S, extreme (a i) (!low)

def residual (x : Bits V) : ℤ :=
  a s * (x s).toInt + (∑ i ∈ S, a i * (x i).toInt) - b

/-- Violating a single inferred relation costs at least the magnitude
of that coefficient, even if other relations are violated too. -/
theorem endpoint_gap (test : endpoints S a s b low) (x : Bits V) {i : V} (hi : i ∈ S)
    (bad : ¬ (probed s i (a i) low).holds x) :
    |a i| ≤ |residual S a s b x| := by
  let pick := if x s then !low else low
  have rhs : b - a s * (x s).toInt = ∑ j ∈ S, extreme (a j) pick := by
    cases e : x s <;> simp [pick, e, test.1]
    simpa [test.1] using test.2
  refine (gap (a i) (x s) (x i) low bad).trans ?_
  have bound := single_le_sum (s := S) (f := fun j => error (a j) (x j) pick)
    (fun j _ => error_nonneg _ _ _) hi
  apply bound.trans
  unfold residual
  cases p : pick <;> simp only [p] at rhs <;>
    simp [error, sum_sub_distrib, abs_eq_max_neg] <;> omega

theorem endpoint (test : endpoints S a s b low) {x : Bits V}
    (row : residual S a s b x = 0) {i : V} (hi : i ∈ S) (nz : a i ≠ 0) :
    (probed s i (a i) low).holds x := by
  by_contra bad
  exact (abs_pos.mpr nz).not_ge (by simpa [row] using endpoint_gap S a s b low test x hi bad)

/-- The fast screen is necessary. -/
theorem half_weight (test : endpoints S a s b low) :
    2 * |a s| = |a s| + ∑ i ∈ S, |a i| := by
  have h : (∑ i ∈ S, extreme (a i) false) - (∑ i ∈ S, extreme (a i) true) =
      ∑ i ∈ S, |a i| := by
    rw [← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by simp [extreme, abs_eq_max_neg]; omega
  have nn : 0 ≤ ∑ i ∈ S, |a i| := sum_nonneg fun _ _ => abs_nonneg _
  rcases test with ⟨hl, hu⟩
  rw [abs_eq_max_neg]
  cases low <;> simp only [Bool.not_false, Bool.not_true] at hu <;> omega

/-- Two distinct selectors cannot both pass the screen when a third
term has nonzero magnitude. -/
theorem unique_selector {i j k : V} (hi : i ∈ S) (hj : j ∈ S) (hk : k ∈ S)
    (ki : k ≠ i) (kj : k ≠ j) (nz : a k ≠ 0)
    (screen_i : 2 * |a i| = ∑ v ∈ S, |a v|) (screen_j : 2 * |a j| = ∑ v ∈ S, |a v|) :
    i = j := by
  by_contra ij
  have h := mem_erase.mpr ⟨Ne.symm ij, hj⟩
  have left := single_le_sum (f := fun v => |a v|) (fun _ _ => abs_nonneg _)
    (mem_erase.mpr ⟨kj, mem_erase.mpr ⟨ki, hk⟩⟩)
  have eq := sum_erase_add (S.erase i) (fun v => |a v|) h
  have total := sum_erase_add S (fun v => |a v|) hi
  have := abs_pos.mpr nz
  omega

end Row

/-! ## Exact substitution with binary square reduction -/

abbrev Qubo (V : Type*) := SpinReduction.Model V

structure Affine (V : Type*) where
  c : ℤ
  a : V → ℤ

variable [Fintype V]

def Affine.eval (f : Affine V) (x : Bits V) : ℤ :=
  f.c + ∑ i, f.a i * (x i).toInt

def Affine.prod (f g : Affine V) : Qubo V where
  c := f.c * g.c
  a i := f.c * g.a i + g.c * f.a i + f.a i * g.a i
  q i j := if i = j then 0 else f.a i * g.a j
  diagonal i := by simp

private theorem Affine.prod_eval (f g : Affine V) (x : Bits V) :
    (f.prod g).objective x = f.eval x * g.eval x := by
  have pair (i j : V) :
      (if i = j then 0 else f.a i * g.a j) * (x i).toInt * (x j).toInt =
        f.a i * (x i).toInt * (g.a j * (x j).toInt) -
          (if i = j then f.a i * g.a i * (x i).toInt else 0) := by
    by_cases h : i = j
    · subst j
      cases x i <;> simp
    · simp only [h, ite_false]
      ring
  simp only [SpinReduction.Model.objective, prod, eval, pair, sum_sub_distrib,
    sum_ite_eq, mem_univ, ite_true, ← mul_sum, ← sum_mul]
  simp only [add_mul, sum_add_distrib, mul_assoc, ← mul_sum]
  ring

def combine {I : Type*} [Fintype I] (m : Qubo V) (w : I → ℤ) (g : I → Qubo V) :
    Qubo V where
  c := m.c + ∑ k, w k * (g k).c
  a i := m.a i + ∑ k, w k * (g k).a i
  q i j := m.q i j + ∑ k, w k * (g k).q i j
  diagonal i := by simp [SpinReduction.Model.diagonal]

private theorem combine_eval {I : Type*} [Fintype I] (m : Qubo V) (w : I → ℤ)
    (g : I → Qubo V) (x : Bits V) :
    (combine m w g).objective x = m.objective x + ∑ k, w k * (g k).objective x := by
  simp only [SpinReduction.Model.objective, combine, add_mul, mul_add, sum_add_distrib,
    mul_sum, sum_mul, mul_assoc]
  have lin : (∑ i, ∑ k, w k * ((g k).a i * (x i).toInt)) =
      ∑ k, ∑ i, w k * ((g k).a i * (x i).toInt) := sum_comm
  have quad : (∑ i, ∑ j, ∑ k, w k * ((g k).q i j * ((x i).toInt * (x j).toInt))) =
      ∑ k, ∑ i, ∑ j, w k * ((g k).q i j * ((x i).toInt * (x j).toInt)) := by
    rw [sum_comm (s := univ) (t := univ) (f := fun k i => ∑ j,
      w k * ((g k).q i j * ((x i).toInt * (x j).toInt)))]
    exact sum_congr rfl fun _ _ => sum_comm
  rw [lin, quad]
  ring

def literal (r : Rule V) (i : V) : Affine V :=
  if i = r.index then
    ⟨r.flip.toInt, fun j => if r.parent = some j then 1 - 2 * r.flip.toInt else 0⟩
  else ⟨0, fun j => if i = j then 1 else 0⟩

private theorem literal_eval (r : Rule V) (x : Bits V) (i : V) :
    (literal r i).eval x = (r.lift x i).toInt := by
  by_cases h : i = r.index
  · subst i
    simp only [literal, ite_true, Affine.eval, Rule.lift, Function.update_self, Rule.target]
    cases r.parent with
    | none => simp
    | some j => cases r.flip <;> cases e : x j <;> simp [ite_mul, e]
  · simp [literal, h, Affine.eval, Rule.lift, ite_mul]

def constModel (c : ℤ) : Qubo V := ⟨c, fun _ => 0, fun _ _ => 0, fun _ => rfl⟩

/-- Simultaneous collection of the updated constant, linear and pair
coefficients. Diagonal products are added to the linear term. -/
def substitute (m : Qubo V) (r : Rule V) : Qubo V :=
  let y := literal r
  let one : Affine V := ⟨1, fun _ => 0⟩
  combine (combine (constModel m.c) m.a fun i => (y i).prod one)
    (fun _ => 1) fun i => combine (constModel 0) (m.q i) fun j => (y i).prod (y j)

theorem substitution (m : Qubo V) (r : Rule V) (x : Bits V) :
    (substitute m r).objective x = m.objective (r.lift x) := by
  simp only [substitute, combine_eval, Affine.prod_eval, literal_eval]
  simp [constModel, Affine.eval, SpinReduction.Model.objective, mul_assoc]

/-! ## Spin coefficient updates -/

theorem isolate_lift (m : Qubo V) (r : Rule V) (x : Bits V) :
    4 * (substitute m r).objective x =
      m.constant + m.energy (univ.erase r.index) x +
        spin (r.target x) * m.localField r.index x := by
  have same (k : V) (hk : k ∈ univ.erase r.index) : r.lift x k = x k :=
    Function.update_of_ne (mem_erase.mp hk).1 _ _
  have e : m.energy (univ.erase r.index) (r.lift x) = m.energy (univ.erase r.index) x := by
    unfold SpinReduction.Model.energy
    congr 1
    · exact sum_congr rfl fun k hk => by rw [same k hk]
    · exact sum_congr rfl fun k hk => sum_congr rfl fun l hl => by rw [same k hk, same l hl]
  have f : m.localField r.index (r.lift x) = m.localField r.index x := by
    unfold SpinReduction.Model.localField
    congr 1
    exact sum_congr rfl fun k hk => by rw [same k hk]
  rw [substitution, m.expansion, m.isolate (r.lift x) r.index, e, f, ← add_assoc]
  simp [Rule.lift]

/-- A fixed spin adds its field to the constant with the chosen sign.
Each incident edge moves to the corresponding neighbour's field. -/
theorem fix_update (m : Qubo V) (i : V) (b : Bool) (x : Bits V) :
    4 * (substitute m ⟨i, none, b⟩).objective x =
      m.constant + m.energy (univ.erase i) x + spin b * m.field i +
        ∑ k ∈ univ.erase i, spin b * m.coupling i k * spin (x k) := by
  rw [isolate_lift]
  simp only [Rule.target, SpinReduction.Model.localField, mul_add, mul_sum, mul_assoc, add_assoc]

def polarity (flip : Bool) : ℤ := if flip then -1 else 1

/-- An alias moves the field to the parent and its incident edges to
the parent's edges. The edge joining the two becomes a constant. -/
theorem bond_update (m : Qubo V) (i j : V) (ne : j ≠ i) (b : Bool) (x : Bits V) :
    4 * (substitute m ⟨i, some j, b⟩).objective x =
      m.constant + m.energy (univ.erase i) x + polarity b * m.coupling i j +
        polarity b * m.field i * spin (x j) +
        ∑ k ∈ (univ.erase i).erase j,
          polarity b * m.coupling i k * spin (x j) * spin (x k) := by
  have hj : j ∈ univ.erase i := mem_erase.mpr ⟨ne, mem_univ _⟩
  rw [isolate_lift]
  change _ + spin (if b then !(x j) else x j) * m.localField i x = _
  rw [SpinReduction.Model.localField, ← sum_erase_add _ _ hj]
  have edge (k : V) :
      polarity b * m.coupling i k * spin (x j) * spin (x k) =
        polarity b * spin (x j) * (m.coupling i k * spin (x k)) := by ring
  simp only [edge, ← mul_sum]
  cases b <;> cases x j <;> simp [spin, polarity] <;> ring

/-! ## Chains of strict tests -/

/-- The test is always on the current, substituted model. -/
inductive Strict (m : Qubo V) : Rule V → Prop
  | field (i : V) (strong : (∑ k ∈ univ.erase i, |m.coupling i k|) < |m.field i|) :
      Strict m ⟨i, none, decide (m.field i < 0)⟩
  | bond (i j : V) (ne : j ≠ i)
      (strong : |m.field i| + (∑ k ∈ (univ.erase i).erase j, |m.coupling i k|) <
        |m.coupling i j|) :
      Strict m ⟨i, some j, decide (0 < m.coupling i j)⟩

def Best (m : Qubo V) (x : Bits V) : Prop := ∀ y, m.objective x ≤ m.objective y

variable {m : Qubo V} {x : Bits V}

theorem Strict.forced {r : Rule V} (t : Strict m r) (opt : Best m x) : r.holds x := by
  cases t with
  | field i strong =>
    have e := m.fix_field opt i strong
    rcases lt_trichotomy (m.field i) 0 with h | h | h
    · rw [Int.sign_eq_neg_one_of_neg h] at e
      cases v : x i <;> simp [Rule.holds, Rule.target, h, spin, v] at *
    · rw [h, Int.sign_zero] at e
      cases v : x i <;> simp [spin, v] at e
    · rw [Int.sign_eq_one_of_pos h] at e
      cases v : x i <;> simp [Rule.holds, Rule.target, not_lt.mpr h.le, spin, v] at *
  | bond i j ne strong =>
    have e := m.fix_edge opt i j ne strong
    rcases lt_trichotomy (m.coupling i j) 0 with h | h | h
    · rw [Int.sign_eq_neg_one_of_neg h] at e
      cases u : x i <;> cases v : x j <;>
        simp [Rule.holds, Rule.target, not_lt.mpr h.le, spin, u, v] at *
    · rw [h, Int.sign_zero, neg_zero, zero_mul] at e
      cases u : x i <;> simp [spin, u] at e
    · rw [Int.sign_eq_one_of_pos h] at e
      cases u : x i <;> cases v : x j <;>
        simp [Rule.holds, Rule.target, h, spin, u, v] at *

inductive Chain : Qubo V → List (Rule V) → Prop
  | nil (m : Qubo V) : Chain m []
  | cons {m : Qubo V} {r : Rule V} {rs : List (Rule V)}
      (test : Strict m r) (next : Chain (substitute m r) rs) : Chain m (r :: rs)

def keeps (rs : List (Rule V)) (x : Bits V) : Prop := ∀ r ∈ rs, r.holds x

def quotient (m : Qubo V) (rs : List (Rule V)) : Qubo V := rs.foldl substitute m

variable {rs : List (Rule V)}

/-- Any derivation, including endpoint substitutions, agrees on points
that satisfy every relation used in constructing the quotient. -/
theorem quotient_eq (m : Qubo V) (h : keeps rs x) :
    (quotient m rs).objective x = m.objective x := by
  induction rs generalizing m with
  | nil => rfl
  | cons r rs ih =>
    change (quotient (substitute m r) rs).objective x = _
    rw [ih _ (fun a ha => h a (List.mem_cons_of_mem _ ha)), substitution,
      Rule.lift_eq (h r List.mem_cons_self)]

/-- All minimizers survive every step, in any order that passes the
strict tests. Lifting a rival assignment supplies a rival before the step. -/
theorem chain (c : Chain m rs) (opt : Best m x) :
    keeps rs x ∧ Best (quotient m rs) x := by
  induction c with
  | nil m => exact ⟨by simp [keeps], opt⟩
  | @cons m r rs test _ ih =>
    have h := test.forced opt
    have reduced : Best (substitute m r) x := by
      intro y
      rw [substitution, substitution, Rule.lift_eq h]
      exact opt _
    obtain ⟨satisfies, best⟩ := ih reduced
    refine ⟨fun a ha => ?_, best⟩
    rcases List.mem_cons.mp ha with rfl | ha
    · exact h
    · exact satisfies a ha

/-- Endpoint relations preserve the entire feasible set, even in the
presence of additional constraints. -/
theorem endpoint_quotient (m : Qubo V) {P : Bits V → Prop} (forced : ∀ y, P y → keeps rs y) :
    (∀ y, (P y ∧ keeps rs y) ↔ P y) ∧
    (∀ y, P y → (quotient m rs).objective y = m.objective y) :=
  ⟨fun y => ⟨And.left, fun hy => ⟨hy, forced y hy⟩⟩, fun y hy => quotient_eq _ (forced y hy)⟩

def BestOn (m : Qubo V) (rs : List (Rule V)) (x : Bits V) : Prop :=
  keeps rs x ∧ ∀ y, keeps rs y → m.objective x ≤ m.objective y

/-- A proof may use an intermediate relation that the solver never imposes.
The objective here is still the original one. -/
theorem impose_subset (c : Chain m rs) {ss : List (Rule V)} (sub : ss ⊆ rs) :
    BestOn m ss x ↔ Best m x := by
  have kept (y : Bits V) (h : Best m y) : keeps ss y :=
    fun r hr => (chain c h).1 r (sub hr)
  constructor
  · rintro ⟨_, lower⟩ y
    obtain ⟨z, _, least⟩ := attain ∅ m.objective x
    have best : Best m z := fun u => least u (by simp [Agree])
    exact (lower z (kept z best)).trans (best y)
  · exact fun best => ⟨kept x best, fun y _ => best y⟩

/-- Changing the objective requires the full set of substituted relations.
Both the optimizer set and the value at every optimizer are preserved. -/
theorem strict_quotient (c : Chain m rs) :
    BestOn (quotient m rs) rs x ↔ Best m x ∧ (quotient m rs).objective x = m.objective x := by
  constructor
  · rintro ⟨hx, lower⟩
    refine ⟨(impose_subset c (ss := rs) (fun _ h => h)).mp ⟨hx, fun y hy => ?_⟩,
      quotient_eq m hx⟩
    rw [← quotient_eq m hx, ← quotient_eq m hy]
    exact lower y hy
  · rintro ⟨best, _⟩
    obtain ⟨kept, reduced⟩ := chain c best
    exact ⟨kept, fun y _ => reduced y⟩

end Minlp.BinaryAliases
