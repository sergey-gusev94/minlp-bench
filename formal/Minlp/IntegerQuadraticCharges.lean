module

public import Minlp.ProvenIntegerQuadratic

@[expose] public section

/-!
# From the quadratic expression to the native error bound

A source tree defines the exact value, both positive majorants and the
operation count. The run rules follow actual rounded operations, including
rearrangement of sums and products, two copies in the symmetric read-out
and compensated addition. They derive the charge trace used by native_error.
-/

noncomputable section
namespace Minlp.IntegerQuadratic.Charges

open Evaluation

variable {ι : Type*}


abbrev Divisor := {d : ℝ // d ≠ 0}

/-- Signed sums use negation. The literal zero also represents an empty
sum, and contributes one to the larger majorant. A repeated subtree
is counted at each use. -/
inductive Expr (ι : Type*) where
  | var (i : ι)
  | lit (c : ℝ)
  | neg (p : Expr ι)
  | add (p q : Expr ι)
  | mul (p q : Expr ι)
  | recip (d : Divisor)
  | quot (p : Expr ι) (d : Divisor)
  | first (p : Expr ι)
  | square (p : Expr ι)

namespace Expr

def fold (x : ι → ℝ) (f : ℝ → ℝ) (signed : Bool) : Expr ι → ℝ
  | .var i => x i
  | .lit c => f c
  | .neg p => if signed then -fold x f signed p else fold x f signed p
  | .add p q => fold x f signed p + fold x f signed q
  | .mul p q => fold x f signed p * fold x f signed q
  | .recip d => f ((d.val)⁻¹)
  | .quot p d => fold x f signed p * f ((d.val)⁻¹)
  | .first p => fold x f signed p
  | .square p => fold x f signed p * fold x f signed p

def value (p : Expr ι) (x : ι → ℝ) := p.fold x id true

def A (p : Expr ι) (M : ι → ℝ) := p.fold M (|·|) false

def R (p : Expr ι) (M : ι → ℝ) := p.fold (fun i => max 1 (M i)) (fun c => max 1 |c|) false

theorem R_one (p : Expr ι) (M : ι → ℝ) : 1 ≤ p.R M := by
  induction p with
  | var | lit | recip => exact le_max_left _ _
  | neg _ h | first _ h => exact h
  | add _ _ h g => exact h.trans (le_add_of_nonneg_right (zero_le_one.trans g))
  | mul _ _ h g => exact one_le_mul_of_one_le_of_one_le h g
  | quot _ _ h => exact one_le_mul_of_one_le_of_one_le h (le_max_left _ _)
  | square _ h => exact one_le_mul_of_one_le_of_one_le h h

/-- Source operation count. A power reserves four operations in addition
to its one or two occurrences of the base. -/
def ops : Expr ι → ℕ
  | .var _ | .lit _ => 0
  | .neg p => p.ops + 1
  | .add p q | .mul p q => p.ops + q.ops + 1
  | .recip _ => 1
  | .quot p _ => p.ops + 2
  | .first p => p.ops + 4
  | .square p => 2*p.ops + 4

/-- A sum takes the larger path count. A product has to carry both. -/
def charges : Expr ι → ℕ
  | .var _ | .lit _ => 0
  | .neg p => p.charges
  | .add p q => max p.charges q.charges + 1
  | .mul p q => p.charges + q.charges + 1
  | .recip _ => 1
  | .quot p _ => p.charges + 2
  | .first p => p.charges + 8
  | .square p => 2*p.charges + 8

theorem charge_bound (p : Expr ι) : p.charges ≤ 2*p.ops := by
  induction p <;> simp only [charges,ops] <;> omega

/-- Distributing a product one level does not increase the largest
per-term charge count when both copies are evaluated in the same way. -/
theorem distribute_charges (p q r : Expr ι) :
    ((p.mul q).add (p.mul r)).charges = (p.mul (q.add r)).charges := by
  simp only [charges]
  omega

/-- Algebraic rewrites before or during evaluation. Factoring a common
variable out of a sum permits the coefficients to be combined first.
The scalar additions and products are still evaluated with rounding. -/
inductive Rewrite : Expr ι → Expr ι → Prop
  | refl (p : Expr ι) : Rewrite p p
  | symm {p q} : Rewrite p q → Rewrite q p
  | trans {p q r} : Rewrite p q → Rewrite q r → Rewrite p r
  | neg {p q} : Rewrite p q → Rewrite (.neg p) (.neg q)
  | add {p q r s} : Rewrite p q → Rewrite r s → Rewrite (.add p r) (.add q s)
  | mul {p q r s} : Rewrite p q → Rewrite r s → Rewrite (.mul p r) (.mul q s)
  | permAdd (p q) : Rewrite (.add p q) (.add q p)
  | permMul (p q) : Rewrite (.mul p q) (.mul q p)
  | groupAdd (p q r) : Rewrite (.add (.add p q) r) (.add p (.add q r))
  | groupMul (p q r) : Rewrite (.mul (.mul p q) r) (.mul p (.mul q r))
  | distribute (p q r) : Rewrite (.mul p (.add q r)) (.add (.mul p q) (.mul p r))
  | unit (p) : Rewrite (.mul (.lit 1) p) p
  | negate (p) : Rewrite (.neg (.neg p)) p
  | negAdd (p q) : Rewrite (.neg (.add p q)) (.add (.neg p) (.neg q))
  | negMul (p q) : Rewrite (.neg (.mul p q)) (.mul (.neg p) q)
  | reciprocal (p d) : Rewrite (.quot p d) (.mul p (.recip d))
  | first (p) : Rewrite (.first p) p
  | square (p) : Rewrite (.square p) (.mul p p)

variable {p q : Expr ι}

private theorem Rewrite.fold_eq (h : Rewrite p q) (x : ι → ℝ)
    (f : ℝ → ℝ) (one : f 1 = 1) (b : Bool) : p.fold x f b = q.fold x f b := by
  induction h with
  | refl => rfl
  | symm _ h => exact h.symm
  | trans _ _ h g => exact h.trans g
  | neg _ h => simp only [fold,h]
  | add _ _ h g | mul _ _ h g => simp only [fold,h,g]
  | permAdd => exact add_comm _ _
  | permMul => exact mul_comm _ _
  | groupAdd => exact add_assoc _ _ _
  | groupMul => exact mul_assoc _ _ _
  | distribute => exact mul_add _ _ _
  | unit => simp [fold,one]
  | negate | negAdd | negMul => cases b <;> simp [fold,add_comm,neg_mul]
  | reciprocal | first | square => rfl

/-- The two bounds are computed on the source, before cancellation.
Every allowed rewrite keeps both bounds and the exact value. -/
theorem Rewrite.preserve (h : Rewrite p q) (x M : ι → ℝ) :
    p.value x = q.value x ∧ p.A M = q.A M ∧ p.R M = q.R M :=
  ⟨h.fold_eq x id rfl true,h.fold_eq M (|·|) abs_one false,
    h.fold_eq _ (fun c => max 1 |c|) (by simp) false⟩

end Expr


/-- Local model for one ordinary rounding or a library power. -/
def Rounded (rel abs x y : ℝ) :=
  ∃ δ ζ : ℝ, |δ| ≤ rel ∧ |ζ| ≤ abs ∧ y = x*(1+δ) + ζ

/-- A summand holds a source occurrence, its derived count and its
computed value. It carries no chosen majorants. -/
structure Job (ι : Type*) where
  expr : Expr ι
  k : ℕ
  y : ℝ

namespace Job

def part (x M : ι → ℝ) (j : Job ι) : Part :=
  ⟨j.expr.value x, j.y, j.expr.A M, j.expr.R M, zero_le_one.trans (j.expr.R_one M)⟩

def peak : List (Job ι) → ℕ
  | [] => 0
  | j::js => max j.k (peak js)

def sum (a : Job ι) : List (Job ι) → Expr ι
  | [] => a.expr
  | b :: bs => b.expr.add (sum a bs)

theorem le_peak {j : Job ι} {js : List (Job ι)} (h : j ∈ js) : j.k ≤ peak js := by
  induction js with
  | nil => simp at h
  | cons a l ih =>
    rw [peak]
    rcases List.mem_cons.mp h with rfl|h'
    · exact le_max_left _ _
    · exact (ih h').trans (le_max_right _ _)

theorem sums (x M : ι → ℝ) (a : Job ι) (js : List (Job ι)) :
    let ps := (a::js).map (part x M)
    total ps Part.x = (a.sum js).value x ∧
    total ps Part.A = (a.sum js).A M ∧ total ps Part.R = (a.sum js).R M := by
  induction js with
  | nil => simp [total, part, sum]
  | cons b bs ih =>
    dsimp only at ih ⊢
    simp only [total, List.map_cons, List.sum_cons, part, sum, Expr.value, Expr.A,
      Expr.R, Expr.fold] at ih ⊢
    exact ⟨by rw [← ih.1, add_left_comm], by rw [← ih.2.1, add_left_comm],
      by rw [← ih.2.2, add_left_comm]⟩

end Job

/-- A run can rearrange the expression at any stage. Ordinary arithmetic
counts one charge, a power counts eight, and a compensated reduction
counts two per merge. The read-out can double a diagonal exactly, or
interleave separate copies of all cross terms before a single halving. -/
inductive Run (x M : ι → ℝ) (u η : ℝ) : Expr ι → ℕ → ℝ → Prop
  | var (i) : Run x M u η (.var i) 0 (x i)
  | lit (a) : Run x M u η (.lit a) 0 a
  | neg {p k y} (h : Run x M u η p k y) : Run x M u η (.neg p) k (-y)
  | add {p q k l y z δ} (h : Run x M u η p k y) (g : Run x M u η q l z)
      (hd : |δ| ≤ u) : Run x M u η (.add p q) (max k l + 1) ((y+z)*(1+δ))
  | mul {p q k l y z w} (h : Run x M u η p k y) (g : Run x M u η q l z)
      (op : Rounded u η (y*z) w) : Run x M u η (.mul p q) (k+l+1) w
  | recip (d : Divisor) {w} (op : Rounded u η (d.val)⁻¹ w) : Run x M u η (.recip d) 1 w
  | quot {p k y w} (h : Run x M u η p k y) (d : Divisor) (op : Rounded u η (y/d.val) w) :
      Run x M u η (.quot p d) (k+2) w
  | first {p k y w} (h : Run x M u η p k y) (op : Rounded (8*u) (4*η) y w) :
      Run x M u η (.first p) (k+8) w
  | square {p k y w} (h : Run x M u η p k y) (op : Rounded (8*u) (4*η) (y*y) w) :
      Run x M u η (.square p) (2*k+8) w
  | rewrite {p q k y} (step : p.Rewrite q) (h : Run x M u η q k y) :
      Run x M u η p k y
  | twice {p k y} (h : Run x M u η p k y) : Run x M u η (.add p p) k (2*y)
  | exactHalf {p k y} (h : Run x M u η (.add p p) k y) : Run x M u η p k (y/2)
  | half {p k y ζ} (h : Run x M u η (.add p p) k y) (error : |ζ| ≤ η) :
      Run x M u η p (k+1) (y/2 + ζ)
  | compensated {a : Job ι} {js : List (Job ι)} {n s c δ}
      (inputs : ∀ j ∈ a::js, Run x M u η j.expr j.k j.y)
      (sum : Compensated u n ((a::js).map (Job.part x M)) s c)
      (pos : 0 < n) (hd : |δ| ≤ u) :
      Run x M u η (a.sum js) (Job.peak (a::js) + 2*n) ((s+c)*(1+δ))

section Trace
variable {x M : ι → ℝ} {u η a b y A R : ℝ} {k l : ℕ}

/-- Exact padding at a sum gives both subtrees the maximum count. -/
private theorem pad (ev : Evaluation u η k a y A R) (hu : 0 ≤ u) (he : 0 ≤ η)
    (hR : 1 ≤ R) (h : k ≤ l) : Evaluation u η l a y A R := by
  rcases h.eq_or_lt with rfl|h
  · exact ev
  have hn := zero_le_one.trans hR
  have e := ev.charge (l-k) (by omega) (δ := 0) (ζ := 0)
    (by rw [abs_zero]; positivity) (by rw [abs_zero]; positivity)
  simpa [Nat.add_sub_of_le h.le] using e

private theorem rounded (ev : Evaluation u η k a y A R) (he : 0 ≤ η)
    (hR : 1 ≤ R) (op : Rounded u η y b) : Evaluation u η (k+1) a b A R := by
  obtain ⟨δ,ζ,hd,hz,rfl⟩ := op
  exact .charge 1 (by decide) ev (by simpa using hd)
    (hz.trans ((show η ≤ 4*η by linarith).trans (le_mul_of_one_le_right (by positivity) hR)))

private theorem power (ev : Evaluation u η k a y A R) (he : 0 ≤ η)
    (hR : 1 ≤ R) (op : Rounded (8*u) (4*η) y b) : Evaluation u η (k+8) a b A R := by
  obtain ⟨δ,ζ,hd,hz,rfl⟩ := op
  exact .charge 8 (by decide) ev (by simpa using hd)
    (hz.trans (le_mul_of_one_le_right (by positivity) hR))

private theorem halved (ev : Evaluation u η k (a+a) y (A+A) (R+R)) :
    Evaluation u η k a (y/2) A R := by
  have h : Evaluation u η 0 (1/2) (1/2) (1/2) (1/2) := .input (by norm_num) le_rfl
  simpa only [Nat.add_zero, ← div_eq_mul_one_div, add_self_div_two] using ev.mul h

end Trace


namespace Run

variable {x M : ι → ℝ} {u η y : ℝ} {k : ℕ} {p : Expr ι}

private theorem smaller {l : ℕ} (hu : 0 ≤ u) (hk : (k:ℝ)*u < 1/2) (h : l ≤ k) :
    (l:ℝ)*u < 1/2 :=
  lt_of_le_of_lt (mul_le_mul_of_nonneg_right (by exact_mod_cast h) hu) hk

/-- Construct the majorized evaluation from the arithmetic of a run.
No hypothesis about the intermediate error or a distribution of absolute
charges over expanded terms is needed. -/
theorem trace (r : Run x M u η p k y) (box : ∀ i, |x i| ≤ M i)
    (hu : 0 ≤ u) (unit : u ≤ 1/64) (he : 0 ≤ η) (hk : (k:ℝ)*u < 1/2) :
    Evaluation u η k (p.value x) y (p.A M) (p.R M) := by
  induction r with
  | var i => exact .input (box i) (le_max_right _ _)
  | lit a => exact .input le_rfl (le_max_right _ _)
  | neg _ ih => exact .neg (ih hk)
  | @add p q k l y z δ _ _ hd ih ig =>
    have hp := pad (ih (smaller hu hk (by omega))) hu he (p.R_one M) (le_max_left k l)
    have hq := pad (ig (smaller hu hk (by omega))) hu he (q.R_one M) (le_max_right k l)
    exact rounded (hp.add hq) he ((p.add q).R_one M)
      ⟨δ,0,hd,by simpa using he,by ring⟩
  | @mul p q k l y z w _ _ op ih ig =>
    exact rounded ((ih (smaller hu hk (by omega))).mul (ig (smaller hu hk (by omega))))
      he ((p.mul q).R_one M) op
  | recip d op =>
    exact rounded (.input le_rfl (le_max_right _ _)) he (le_max_left _ _) op
  | @quot p k y w _ d op ih =>
    have hi : Evaluation u η 0 (d.val)⁻¹ (d.val)⁻¹ |(d.val)⁻¹| (max 1 |(d.val)⁻¹|) :=
      .input le_rfl (le_max_right _ _)
    rw [div_eq_mul_inv] at op
    have h := rounded ((ih (smaller hu hk (by omega))).mul hi) he ((p.quot d).R_one M) op
    exact pad h hu he ((p.quot d).R_one M) (by omega)
  | @first p k y w _ op ih => exact power (ih (smaller hu hk (by omega))) he (p.R_one M) op
  | @square p k y w _ op ih =>
    have h := ih (smaller hu hk (by omega))
    rw [two_mul]
    exact power (h.mul h) he ((p.square).R_one M) op
  | rewrite step _ ih =>
    obtain ⟨hv,ha,hr⟩ := step.preserve x M
    rw [hv,ha,hr]
    exact ih hk
  | twice _ ih =>
    have h := ih hk
    rw [two_mul]
    exact .add h h
  | @exactHalf p k y _ ih =>
    have prev : Evaluation u η k (p.value x + p.value x) y
        (p.A M + p.A M) (p.R M + p.R M) := ih hk
    exact halved prev
  | @half p k y ζ _ error ih =>
    have prev : Evaluation u η k (p.value x + p.value x) y
        (p.A M + p.A M) (p.R M + p.R M) := ih (smaller hu hk (by omega))
    exact rounded (halved prev) he (p.R_one M) ⟨0,ζ,by simpa using hu,error,by ring⟩
  | @compensated a js n s c δ _ sum pos hd ih =>
    have small : (n:ℝ)*u ≤ 1/4 := by
      have hn := smaller (l := 2*n) hu hk (by omega)
      push_cast at hn
      linarith only [hn]
    have each (v : Part) (hv : v ∈ (a::js).map (Job.part x M)) :
        Evaluation u η (Job.peak (a::js)) v.x v.y v.A v.R := by
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hv
      have hl := Job.le_peak hj
      exact pad (ih j hj (smaller hu hk (by omega))) hu he (j.expr.R_one M) hl
    have h := compensated_sum sum each hu unit he pos small hd
    obtain ⟨hv,ha,hr⟩ := Job.sums x M a js
    rw [hv,ha,hr] at h
    exact h

/-- The source majorants suffice for every transformed run whose
computed charge count fits twice the source operation count. -/
theorem native_bound (r : Run x M u η p k y) (box : ∀ i, |x i| ≤ M i)
    (unit : u ≤ 1/64) (he : 0 ≤ η) (tiny : 4*η ≤ u) (count : k ≤ 2*p.ops)
    (budget : ((2*p.ops : ℕ) : ℝ)*u < 1/2) :
    let K : ℝ := ↑(2*p.ops)
    |y - p.value x| ≤ K/(1-K*u) * (u*p.A M + 256*η*p.R M) := by
  have hu : 0 ≤ u := by linarith only [he,tiny]
  have h := r.trace box hu unit he (smaller hu budget count)
  exact (pad h hu he (p.R_one M) count).native_error he tiny budget

/-- The range guard can be checked on the source expression for this
node, because the run does not supply its own majorants. -/
theorem range (r : Run x M u η p k y) (box : ∀ i, |x i| ≤ M i)
    (unit : u ≤ 1/64) (he : 0 ≤ η) (tiny : 256*η ≤ u) (hk : (k:ℝ)*u < 1/2)
    (guard : p.R M ≤ 2^500) {c : ℝ} (scale : |c| ≤ 2) :
    |c*y| < 2^503 :=
  (r.trace box (by linarith only [he,tiny]) unit he hk).overflow_margin he tiny hk guard scale

end Run


/-- Mathematical arithmetic for direct evaluation. At unused arguments
the functions can always be extended by exact operations. -/
structure Arithmetic (u η : ℝ) where
  basic : ℝ → ℝ
  plus : ℝ → ℝ
  pow : ℝ → ℝ
  basic_ok : ∀ x, Rounded u η x (basic x)
  plus_ok : ∀ x, ∃ δ, |δ| ≤ u ∧ plus x = x*(1+δ)
  pow_ok : ∀ x, Rounded (8*u) (4*η) x (pow x)

namespace Arithmetic

variable {u η : ℝ} (F : Arithmetic u η)

/-- A direct evaluation with either implementation of each quotient. -/
def eval (F : Arithmetic u η) (x : ι → ℝ) (viaRecip : Expr ι → Divisor → Bool) : Expr ι → ℝ
  | .var i => x i
  | .lit a => a
  | .neg p => -F.eval x viaRecip p
  | .add p q => F.plus (F.eval x viaRecip p + F.eval x viaRecip q)
  | .mul p q => F.basic (F.eval x viaRecip p * F.eval x viaRecip q)
  | .recip d => F.basic (d.val)⁻¹
  | .quot p d =>
    if viaRecip p d then F.basic (F.eval x viaRecip p * F.basic (d.val)⁻¹)
    else F.basic (F.eval x viaRecip p / d.val)
  | .first p => F.pow (F.eval x viaRecip p)
  | .square p => F.pow ((F.eval x viaRecip p)^2)

theorem eval_run (x M : ι → ℝ) (viaRecip : Expr ι → Divisor → Bool) (p : Expr ι) :
    Run x M u η p p.charges (F.eval x viaRecip p) := by
  induction p with
  | var i => exact .var _
  | lit a => exact .lit _
  | neg p ih => exact .neg ih
  | add p q ih ig =>
    obtain ⟨δ,hd,e⟩ := F.plus_ok (F.eval x viaRecip p + F.eval x viaRecip q)
    rw [eval,e]
    exact .add ih ig hd
  | mul p q ih ig => exact .mul ih ig (F.basic_ok _)
  | recip d => exact .recip d (F.basic_ok _)
  | quot p d ih =>
    rw [eval]
    split
    · exact .rewrite (.reciprocal p d) (.mul ih (.recip d (F.basic_ok _)) (F.basic_ok _))
    · exact .quot ih d (F.basic_ok _)
  | first p ih => exact .first ih (F.pow_ok _)
  | square p ih =>
    rw [eval,pow_two]
    exact .square ih (F.pow_ok _)

/-- On the source tree both the majorants and the full charge budget
follow from the syntax alone. -/
theorem source_bound {x M : ι → ℝ} (box : ∀ i, |x i| ≤ M i)
    (viaRecip : Expr ι → Divisor → Bool) (p : Expr ι)
    (unit : u ≤ 1/64) (he : 0 ≤ η) (tiny : 4*η ≤ u)
    (budget : ((2*p.ops : ℕ) : ℝ)*u < 1/2) :
    let K : ℝ := ↑(2*p.ops)
    |F.eval x viaRecip p - p.value x| ≤ K/(1-K*u) * (u*p.A M + 256*η*p.R M) := by
  exact (F.eval_run x M viaRecip p).native_bound box unit he tiny p.charge_bound budget

/-- Changes in order and grouping are also covered automatically if
they do not increase the operation count. More general transformations
can pass the sharper per-term test in Run.native_bound instead. -/
theorem regrouped_bound {x M : ι → ℝ} (box : ∀ i, |x i| ≤ M i)
    (viaRecip : Expr ι → Divisor → Bool) {p q : Expr ι}
    (rewrite : p.Rewrite q) (size : q.ops ≤ p.ops)
    (unit : u ≤ 1/64) (he : 0 ≤ η) (tiny : 4*η ≤ u)
    (budget : ((2*p.ops : ℕ) : ℝ)*u < 1/2) :
    let K : ℝ := ↑(2*p.ops)
    |F.eval x viaRecip q - p.value x| ≤ K/(1-K*u) * (u*p.A M + 256*η*p.R M) := by
  exact ((F.eval_run x M viaRecip q).rewrite rewrite).native_bound box unit he tiny
    (q.charge_bound.trans (Nat.mul_le_mul_left _ size)) budget

end Arithmetic


namespace Job

/-- A compensated sum of n+1 jobs uses twice the n additions in the
source, in addition to the largest charge count of an input. -/
theorem compensated_count (a : Job ι) (js : List (Job ι))
    (cost : ∀ j ∈ a::js, j.k ≤ 2*j.expr.ops) :
    peak (a::js) + 2*js.length ≤ 2*(a.sum js).ops := by
  induction js with
  | nil => simpa [peak,sum] using cost a (by simp)
  | cons b bs ih =>
    have hb := cost b (by simp)
    have hi := ih (fun j hj => cost j (by simp at hj ⊢; tauto))
    simp only [sum, Expr.ops, peak, List.length_cons] at hi ⊢
    omega

end Job

namespace Arithmetic
variable {u η : ℝ} (F : Arithmetic u η)

def job (x : ι → ℝ) (viaRecip : Expr ι → Divisor → Bool) (p : Expr ι) : Job ι :=
  ⟨p,p.charges,F.eval x viaRecip p⟩

/-- A compensated reduction of directly evaluated summands, with all
counts and both majorants computed from their source trees. -/
theorem compensated_bound {x M : ι → ℝ} (box : ∀ i, |x i| ≤ M i)
    (viaRecip : Expr ι → Divisor → Bool) (p : Expr ι) (ps : List (Expr ι))
    {n : ℕ} {s c δ : ℝ} (pos : 0 < n) (hd : |δ| ≤ u)
    (sum : Compensated u n (((p::ps).map (F.job x viaRecip)).map (Job.part x M)) s c)
    (unit : u ≤ 1/64) (he : 0 ≤ η) (tiny : 4*η ≤ u) :
    let t := (F.job x viaRecip p).sum (ps.map (F.job x viaRecip))
    let K : ℝ := ↑(2*t.ops)
    K*u < 1/2 →
      |(s+c)*(1+δ) - t.value x| ≤ K/(1-K*u) * (u*t.A M + 256*η*t.R M) := by
  let a := F.job x viaRecip p
  let js := ps.map (F.job x viaRecip)
  have valid (j : Job ι) (hj : j ∈ a::js) :
      Run x M u η j.expr j.k j.y ∧ j.k ≤ 2*j.expr.ops := by
    change j ∈ (p::ps).map (F.job x viaRecip) at hj
    obtain ⟨q,_,rfl⟩ := List.mem_map.mp hj
    exact ⟨F.eval_run x M viaRecip q,q.charge_bound⟩
  have r := Run.compensated (a := a) (js := js) (fun j h => (valid j h).1) sum pos hd
  have hn : n = js.length := by
    have h := sum.count
    simp only [List.length_map, List.length_cons] at h
    simp only [js, List.length_map]
    omega
  have count := Job.compensated_count a js (fun j h => (valid j h).2)
  rw [← hn] at count
  exact r.native_bound box unit he tiny count

end Arithmetic

namespace Expr

/-- The two orientations of a single matrix term. -/
def term (a : ℝ) (i j : ι) : Expr ι := ((lit a).mul (var i)).mul (var j)

theorem swap (a : ℝ) (i j : ι) : (term a i j).Rewrite (term a j i) :=
  (Rewrite.groupMul _ _ _).trans
    ((Rewrite.mul (.refl _) (.permMul _ _)).trans (.symm (.groupMul _ _ _)))

end Expr

/-- Two independently rounded cross terms in opposite orders, one
rounded addition and a possibly subnormal halving use four charges,
exactly twice the two multiplications of the original term. -/
theorem symmetric_pair {x M : ι → ℝ} {u η : ℝ} (F : Arithmetic u η)
    (viaRecip : Expr ι → Divisor → Bool) (a : ℝ) (i j : ι)
    {ζ : ℝ} (hz : |ζ| ≤ η) :
    let t := Expr.term a i j
    let w := F.eval x viaRecip t + F.eval x viaRecip (Expr.term a j i)
    Run x M u η t (2*t.ops) (F.plus w / 2 + ζ) := by
  intro t w
  obtain ⟨δ,hd,e⟩ := F.plus_ok w
  have hp := F.eval_run x M viaRecip t
  have hq := (F.eval_run x M viaRecip (Expr.term a j i)).rewrite (Expr.swap a i j)
  rw [e]
  exact .half (.add hp hq hd) hz


namespace Expr

/-- Lists keep repeated occurrences separate. Signs are immaterial for
the two sums of absolute term magnitudes. -/
abbrev ProductTerm (ι : Type*) := List (ι ⊕ ℝ)

def cross (a b : List (ProductTerm ι)) := a.flatMap fun t => b.map fun s => t ++ s

def expanded : Expr ι → List (ProductTerm ι)
  | .var i => [[.inl i]]
  | .lit c => [[.inr c]]
  | .neg p | .first p => p.expanded
  | .add p q => p.expanded ++ q.expanded
  | .mul p q => cross p.expanded q.expanded
  | .recip d => [[.inr ((d.val)⁻¹)]]
  | .quot p d => cross p.expanded [[.inr ((d.val)⁻¹)]]
  | .square p => cross p.expanded p.expanded

def weight (x : ι → ℝ) (f : ℝ → ℝ) (t : ProductTerm ι) :=
  (t.map (Sum.elim x f)).prod

private theorem weight_append (x : ι → ℝ) (f : ℝ → ℝ) (s t : ProductTerm ι) :
    weight x f (s++t) = weight x f s * weight x f t := by simp [weight]

private theorem cross_sum (x : ι → ℝ) (f : ℝ → ℝ) (a b : List (ProductTerm ι)) :
    ((cross a b).map (weight x f)).sum =
    (a.map (weight x f)).sum * (b.map (weight x f)).sum := by
  induction a with
  | nil => simp [cross]
  | cons t a ih =>
    change ((b.map (fun s => t++s) ++ cross a b).map (weight x f)).sum = _
    simp only [List.map_append, List.sum_append, ih, List.map_cons, List.sum_cons,
      List.map_map, Function.comp_def, weight_append, List.sum_map_mul_left, add_mul]

private theorem expanded_sum (x : ι → ℝ) (f : ℝ → ℝ) (p : Expr ι) :
    (p.expanded.map (weight x f)).sum = p.fold x f false := by
  induction p with
  | var | lit | recip => simp [expanded,fold,weight]
  | neg _ ih | first _ ih => exact ih
  | add _ _ ih ig => simp only [expanded,List.map_append,List.sum_append,ih,ig,fold]
  | mul _ _ ih ig => simp only [expanded,cross_sum,ih,ig,fold]
  | quot _ _ ih =>
    rw [expanded,cross_sum,ih]
    simp [weight,fold]
  | square _ ih => simp only [expanded,cross_sum,ih,fold]

/-- The two source evaluations are precisely the sums before collecting
like terms. Each reciprocal is an independent factor, raised to at least
one together with the other factors in the second evaluation. -/
theorem majorant_sums (p : Expr ι) (M : ι → ℝ) :
    p.A M = (p.expanded.map (weight M (|·|))).sum ∧
    p.R M = (p.expanded.map (weight (fun i => max 1 (M i))
      (fun a => max 1 |a|))).sum :=
  ⟨(expanded_sum _ _ _).symm,(expanded_sum _ _ _).symm⟩

/-- Every individual expanded term is bounded over the box. Its larger
weight is positive even when one or more of its factors vanish. -/
theorem weight_bounds {x M : ι → ℝ} (box : ∀ i, |x i| ≤ M i) (t : ProductTerm ι) :
    let a := weight M (|·|) t
    let r := weight (fun i => max 1 (M i)) (fun c => max 1 |c|) t
    |weight x id t| ≤ a ∧ a ≤ r ∧ 1 ≤ r := by
  induction t with
  | nil => simp [weight]
  | cons z t ih =>
    have atom : |Sum.elim x id z| ≤ Sum.elim M (|·|) z := by
      cases z with
      | inl i => exact box i
      | inr c => exact le_rfl
    have high : Sum.elim M (|·|) z ≤
        Sum.elim (fun i => max 1 (M i)) (fun c => max 1 |c|) z := by
      cases z <;> exact le_max_right _ _
    have pos : 1 ≤ Sum.elim (fun i => max 1 (M i)) (fun c => max 1 |c|) z := by
      cases z <;> exact le_max_left _ _
    obtain ⟨h,h',h''⟩ := ih
    simp only [weight,List.map_cons,List.prod_cons,abs_mul]
    exact ⟨mul_le_mul atom h (abs_nonneg _) ((abs_nonneg _).trans atom),
      mul_le_mul high h' ((abs_nonneg _).trans h) (zero_le_one.trans pos),
      one_le_mul_of_one_le_of_one_le pos h''⟩

end Expr

end Minlp.IntegerQuadratic.Charges
