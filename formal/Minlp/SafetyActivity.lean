module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Ring.Pow
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.GCongr
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Drift of a two-word linear activity

See the SCIP activity update count lemma in
`report/chapters/numerical-safety.tex`. A run starts with an empty row,
inserts its finite products, then changes one bound at a time. The same
rounding map is used for all occurrences of a product. We spell out the
local arithmetic hypotheses, including which operations in TwoSum are
exact. The columns, update history and order of recomputation are arbitrary.
The estimates do not assume the result of a solver reliability check.
-/

noncomputable section
namespace Minlp.SafetyActivity
open Finset
open scoped Classical

/-- A local rounding error with an optional absolute term. -/
def Rounded (fl : ℝ → ℝ) (u η z : ℝ) := |fl z - z| ≤ u*|z| + η

/-- The residual computed by the six operations of TwoSum. -/
def residual (fl : ℝ → ℝ) (a b : ℝ) :=
  let s := fl (a+b)
  let t := fl (s-a)
  fl (fl (a-fl (s-t)) + fl (b-t))

/-- Exact operations in the binary64 TwoSum transform. The first two
operations, computing s and t, may round. -/
def ExactParts (fl : ℝ → ℝ) (a b : ℝ) : Prop :=
  let s := fl (a+b)
  let t := fl (s-a)
  fl (s-t) = s-t ∧ fl (a-(s-t)) = a-(s-t) ∧ fl (b-t) = b-t ∧
    fl ((a-(s-t))+(b-t)) = (a-(s-t))+(b-t)

variable {fl : ℝ → ℝ} {u η a b M P : ℝ}

theorem two_sum (ex : ExactParts fl a b) : fl (a+b) + residual fl a b = a+b := by
  obtain ⟨h₁,h₂,h₃,h₄⟩ := ex
  unfold residual
  dsimp only
  rw [h₁,h₂,h₃,h₄]
  ring

/-- The two-word difference starts with zero in the low word. -/
def delta (fl : ℝ → ℝ) (new old : ℝ) :=
  fl (fl (new + -old) + fl (residual fl new (-old) + 0))

/-- No absolute error is needed for addition of two binary64 numbers
under gradual underflow. Subnormal sums of such numbers are exact. -/
structure Difference (fl : ℝ → ℝ) (u new old : ℝ) : Prop where
  parts : ExactParts fl new (-old)
  zero : fl (residual fl new (-old) + 0) = residual fl new (-old)
  convert : Rounded fl u 0 (fl (new + -old) + fl (residual fl new (-old) + 0))

private theorem product_size (hu : 0 ≤ u) (h : Rounded fl u η a) (ha : |a| ≤ M) :
    |fl a| ≤ (1+u)*M + η := by
  have t := (abs_add_le (fl a-a) a).trans (add_le_add h ha)
  rw [sub_add_cancel] at t
  linarith only [t,mul_le_mul_of_nonneg_left ha hu]

/-- The errors of the two products are inside a difference that is
rounded only once. The underflow terms cost at most 2uη at that step. -/
theorem difference_error (hu : 0 ≤ u) (unit : u ≤ 1/2) (he : 0 ≤ η)
    (ha : |a| ≤ M) (hb : |b| ≤ M)
    (pa : Rounded fl u η a) (pb : Rounded fl u η b)
    (hd : Difference fl u (fl a) (fl b)) :
    |delta fl (fl a) (fl b) - (fl a - fl b)| ≤ 2*u*(1+u)*M + η := by
  have h := hd.convert
  unfold Rounded at h
  unfold delta
  rw [hd.zero,two_sum hd.parts,← sub_eq_add_neg] at h ⊢
  have ht := (abs_sub _ _).trans (add_le_add (product_size hu pa ha) (product_size hu pb hb))
  linarith only [h,mul_le_mul_of_nonneg_left ht hu,mul_le_mul_of_nonneg_right unit he]

/-- The first two fields are the maintained words. The last two record
the exact input sum and the total magnitude of high-word errors. -/
structure State where
  high : ℝ
  low : ℝ
  total : ℝ
  loss : ℝ

def initial : State := ⟨0,0,0,0⟩

def push (fl : ℝ → ℝ) (s : State) (z : ℝ) : State :=
  ⟨fl (s.high+z),fl (residual fl s.high z + s.low),s.total+z,
   s.loss + |fl (s.high+z) - (s.high+z)|⟩

structure Step (fl : ℝ → ℝ) (u η : ℝ) (s : State) (z : ℝ) : Prop where
  high : Rounded fl u 0 (s.high+z)
  parts : ExactParts fl s.high z
  low : Rounded fl u η (residual fl s.high z + s.low)

/-- A skipped update with a zero difference agrees with adding zero. -/
theorem skip_zero (s : State) (h : fl s.high = s.high) (l : fl s.low = s.low)
    (z : fl 0 = 0) : push fl s 0 = s := by
  simp [push,residual,h,l,z]

def time (u : ℝ) (q : ℕ) := (q:ℝ)*u
def highBound (u P : ℝ) (q : ℕ) := time u q * P / (1-time u q)
def lowBound (u η P : ℝ) (q : ℕ) :=
  (time u q)^2 * P / (1-time u q)^2 + (q:ℝ)*η / (1-time u q)

/-- An accumulation in which each exact prefix of the rounded inputs
has magnitude at most P. This prefix premise is proved below for runs. -/
inductive Accum (fl : ℝ → ℝ) (u η P : ℝ) : ℕ → State → Prop where
  | zero : Accum fl u η P 0 initial
  | add {j s z} (prev : Accum fl u η P j s) (op : Step fl u η s z)
      (size : |s.total + z| ≤ P) : Accum fl u η P (j+1) (push fl s z)

variable {j q : ℕ} {s : State}

private theorem per_step (hu : 0 ≤ u) (he : 0 ≤ η) (hp : 0 ≤ P)
    (small : time u q < 1) :
    0 ≤ highBound u P q ∧ 0 ≤ lowBound u η P q ∧
    (q:ℝ)*(u*(P+highBound u P q)) = highBound u P q ∧
    (q:ℝ)*(u*(highBound u P q+lowBound u η P q)+η) = lowBound u η P q := by
  have hd := sub_pos.mpr small
  have ht : 0 ≤ time u q := by unfold time; positivity
  refine ⟨by unfold highBound; positivity,by unfold lowBound; positivity,?_,?_⟩
  · unfold highBound
    field_simp
    unfold time
    ring
  · unfold lowBound highBound
    field_simp
    unfold time
    ring

private theorem Accum.invariant (h : Accum fl u η P j s)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hp : 0 ≤ P) (small : time u q < 1) (count : j ≤ q) :
    |s.high-s.total| ≤ s.loss ∧
    s.loss ≤ (j:ℝ)*(u*(P+highBound u P q)) ∧
    |s.high+s.low-s.total| ≤ (j:ℝ)*(u*(highBound u P q+lowBound u η P q)+η) := by
  obtain ⟨hh,hl,eh,el⟩ := per_step hu he hp small
  induction h with
  | zero => simp [initial]
  | @add j s z prev op size ih =>
    have hj : (j:ℝ) ≤ q := by exact_mod_cast Nat.le_of_succ_le count
    obtain ⟨diff,loss,low⟩ := ih (Nat.le_of_succ_le count)
    have hs := loss.trans ((mul_le_mul_of_nonneg_right hj (by positivity)).trans_eq eh)
    have ls := low.trans ((mul_le_mul_of_nonneg_right hj (by positivity)).trans_eq el)
    have hi : |s.high+z| ≤ P + highBound u P q := by
      have h := (abs_add_le _ _).trans (add_le_add size (diff.trans hs))
      rwa [show s.total+z+(s.high-s.total) = s.high+z by ring] at h
    have err : |fl (s.high+z) - (s.high+z)| ≤ u*(P+highBound u P q) := by
      simpa only [add_zero] using op.high.trans (add_le_add (mul_le_mul_of_nonneg_left hi hu) le_rfl)
    have diff' : |fl (s.high+z) - (s.total+z)| ≤ s.loss + |fl (s.high+z) - (s.high+z)| := by
      have h := (abs_add_le _ _).trans (add_le_add diff (le_refl |fl (s.high+z)-(s.high+z)|))
      rwa [show s.high-s.total+(fl (s.high+z)-(s.high+z)) =
        fl (s.high+z)-(s.total+z) by ring] at h
    have loss' := add_le_add loss err
    have cap : s.loss + |fl (s.high+z) - (s.high+z)| ≤ highBound u P q := loss'.trans (by
      rw [← add_one_mul]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast count) (by positivity) |>.trans_eq eh)
    have exactSum := two_sum op.parts
    have lo : |residual fl s.high z + s.low| ≤ highBound u P q + lowBound u η P q := by
      have t := (abs_sub _ _).trans (add_le_add ls (diff'.trans cap))
      rw [show s.high+s.low-s.total-(fl (s.high+z)-(s.total+z)) =
        residual fl s.high z+s.low by linarith only [exactSum],add_comm (lowBound u η P q)] at t
      exact t
    have err' := op.low.trans (add_le_add (mul_le_mul_of_nonneg_left lo hu) le_rfl)
    have t := (abs_add_le _ _).trans (add_le_add low err')
    rw [show s.high+s.low-s.total+(fl (residual fl s.high z+s.low)-
        (residual fl s.high z+s.low)) =
      fl (s.high+z)+fl (residual fl s.high z+s.low)-(s.total+z) by linarith only [exactSum]] at t
    simp only [push,Nat.cast_succ,add_mul,one_mul]
    exact ⟨diff',loss',t⟩

/-- The high-word loss and the error after compensation obey their
respective first-order and second-order bounds. -/
theorem Accum.errors (h : Accum fl u η P q s)
    (hu : 0 ≤ u) (he : 0 ≤ η) (hp : 0 ≤ P) (small : time u q < 1) :
    |s.high-s.total| ≤ s.loss ∧ s.loss ≤ highBound u P q ∧
    |s.high+s.low-s.total| ≤ lowBound u η P q := by
  obtain ⟨_,_,eh,el⟩ := per_step hu he hp small
  simpa only [eh,el] using h.invariant hu he hp small le_rfl

/-! ## Recomputing and updating the finite part -/

variable {I : Type*} [Fintype I] {c m x : I → ℝ} {S : Finset I} {k n : ℕ}

/-- c is the fixed vector of coefficients, m contains per-column
bounds valid throughout the history and x records the current bounds. -/
def Product (fl : ℝ → ℝ) (u η c m x : ℝ) :=
  |c*x| ≤ m ∧ Rounded fl u η (c*x)

def exactRow (c x : I → ℝ) (S : Finset I) := ∑ i ∈ S, c i * x i
def roundedRow (fl : ℝ → ℝ) (c x : I → ℝ) (S : Finset I) :=
  ∑ i ∈ S, fl (c i * x i)

/-- Insert columns in any order, without repetition. A bound change
uses the previous bound of that column and replaces it in the state. -/
inductive Run (fl : ℝ → ℝ) (u η : ℝ) (c m : I → ℝ) :
    Finset I → ℕ → (I → ℝ) → State → Prop where
  | empty (x : I → ℝ) : Run fl u η c m ∅ 0 x initial
  | insert {S x s i} (prev : Run fl u η c m S 0 x s) (fresh : i ∉ S)
      (prod : Product fl u η (c i) (m i) (x i))
      (op : Step fl u η s (fl (c i * x i))) :
      Run fl u η c m (insert i S) 0 x (push fl s (fl (c i * x i)))
  | change {S k x s i y} (prev : Run fl u η c m S k x s) (mem : i ∈ S)
      (prod : Product fl u η (c i) (m i) y)
      (sub : Difference fl u (fl (c i*y)) (fl (c i*x i)))
      (op : Step fl u η s (delta fl (fl (c i*y)) (fl (c i*x i)))) :
      Run fl u η c m S (k+1) (Function.update x i y)
        (push fl s (delta fl (fl (c i*y)) (fl (c i*x i))))

omit [Fintype I] in
private theorem replaced {i : I} (hi : i ∈ S) (y : ℝ) :
    roundedRow fl c (Function.update x i y) S =
    roundedRow fl c x S + (fl (c i*y) - fl (c i*x i)) := by
  unfold roundedRow
  rw [← add_sum_erase S _ hi,← add_sum_erase S (fun j => fl (c j*x j)) hi]
  have same : ∑ j ∈ S.erase i, fl (c j * Function.update x i y j) =
      ∑ j ∈ S.erase i, fl (c j*x j) := by
    refine sum_congr rfl fun j hj => ?_
    rw [Function.update_of_ne (mem_erase.mp hj).1]
  rw [Function.update_self,same]
  ring

/-- Cancellation leaves one rounded product per active column and one
rounding error per update. No product errors from past boxes recur. -/
theorem Run.telescope (h : Run fl u η c m S k x s)
    (hm : ∀ i, 0 ≤ m i) (hu : 0 ≤ u) (unit : u ≤ 1/2) (he : 0 ≤ η) :
    (∀ i ∈ S, Product fl u η (c i) (m i) (x i)) ∧
    |s.total - roundedRow fl c x S| ≤ (k:ℝ)*(2*u*(1+u)*(∑ i, m i)+η) := by
  induction h with
  | empty => simp [roundedRow,initial]
  | @insert S x s i _ fresh prod _ ih =>
    constructor
    · intro j hj
      rcases mem_insert.mp hj with rfl|hj
      · exact prod
      · exact ih.1 _ hj
    · simpa only [push,roundedRow,sum_insert fresh,add_comm (fl (c i*x i)),
        add_sub_add_right_eq_sub] using ih.2
  | @change S k x s i y _ hi prod sub _ ih =>
    have single : m i ≤ ∑ j, m j := single_le_sum (fun j _ => hm j) (mem_univ i)
    have old := ih.1 i hi
    have err := difference_error hu unit he (prod.1.trans single) (old.1.trans single)
      prod.2 old.2 sub
    constructor
    · intro j hj
      by_cases hji : j = i
      · subst j
        rw [Function.update_self]
        exact prod
      · rw [Function.update_of_ne hji]
        exact ih.1 _ hj
    · simp only [push,replaced hi,Nat.cast_succ,add_mul,one_mul]
      rw [add_sub_add_comm]
      exact (abs_add_le _ _).trans (add_le_add ih.2 err)

def inputBound (u η M : ℝ) (n k : ℕ) :=
  u*M + 2*(k:ℝ)*u*(1+u)*M + ((n+k : ℕ):ℝ)*η

/-- Every partial recomputation and update has the same input estimate,
with its own column and update counts. -/
theorem Run.inputs (h : Run fl u η c m S k x s)
    (hm : ∀ i, 0 ≤ m i) (hu : 0 ≤ u) (unit : u ≤ 1/2) (he : 0 ≤ η) :
    |s.total - exactRow c x S| ≤ inputBound u η (∑ i, m i) S.card k ∧
    |s.total| ≤ (∑ i, m i) + inputBound u η (∑ i, m i) S.card k := by
  obtain ⟨valid,ht⟩ := h.telescope hm hu unit he
  have total : ∑ i ∈ S, |c i * x i| ≤ ∑ i, m i :=
    (sum_le_sum fun i hi => (valid i hi).1).trans
      (sum_le_sum_of_subset_of_nonneg (subset_univ S) (fun i _ _ => hm i))
  have row : |exactRow c x S| ≤ ∑ i, m i := (abs_sum_le_sum_abs _ _).trans total
  have eprod : |roundedRow fl c x S - exactRow c x S| ≤
      u*(∑ i, m i) + S.card*η := by
    unfold roundedRow exactRow
    rw [← sum_sub_distrib]
    refine ((abs_sum_le_sum_abs _ _).trans (sum_le_sum (fun i hi => (valid i hi).2))).trans ?_
    rw [sum_add_distrib,← mul_sum,sum_const,nsmul_eq_mul]
    exact add_le_add (mul_le_mul_of_nonneg_left total hu) le_rfl
  have e := (abs_add_le _ _).trans (add_le_add ht eprod)
  rw [sub_add_sub_cancel] at e
  have bound : |s.total - exactRow c x S| ≤ inputBound u η (∑ i, m i) S.card k :=
    e.trans_eq (by unfold inputBound; push_cast; ring)
  refine ⟨bound,?_⟩
  simpa only [add_sub_cancel] using (abs_add_le _ _).trans (add_le_add row bound)

private theorem input_mono {n' k' : ℕ}
    (hu : 0 ≤ u) (he : 0 ≤ η) (hm : 0 ≤ M) (hn : n ≤ n') (hk : k ≤ k') :
    inputBound u η M n k ≤ inputBound u η M n' k' := by
  unfold inputBound
  gcongr

/-- The prefix premise of the summation estimate follows from the
per-column bounds on all boxes, including the earlier ones. -/
theorem Run.prefixes (h : Run fl u η c m S k x s)
    (hm : ∀ i, 0 ≤ m i) (hu : 0 ≤ u) (unit : u ≤ 1/2) (he : 0 ≤ η)
    (cap : (∑ i, m i) + inputBound u η (∑ i, m i) S.card k ≤ P) :
    Accum fl u η P (S.card+k) s := by
  have nonneg : 0 ≤ ∑ i, m i := sum_nonneg (fun i _ => hm i)
  induction h with
  | empty => simpa using (Accum.zero (fl := fl) (u := u) (η := η) (P := P))
  | @insert S x s i prev fresh prod op ih =>
    have full := Run.insert prev fresh prod op
    have size := (full.inputs hm hu unit he).2.trans cap
    rw [card_insert_of_notMem fresh] at cap ⊢
    have prevCap := (add_le_add le_rfl (input_mono hu he nonneg
      (Nat.le_succ S.card) (le_refl 0))).trans cap
    exact .add (ih prevCap) op size
  | @change S k x s i y prev hi prod sub op ih =>
    have full := Run.change prev hi prod sub op
    have size := (full.inputs hm hu unit he).2.trans cap
    have prevCap := (add_le_add le_rfl (input_mono hu he nonneg
      (le_refl S.card) (Nat.le_succ k))).trans cap
    exact .add (ih prevCap) op size

/-! ## Conversion to one word and the relative allowance -/

def drift (u η M : ℝ) (n k : ℕ) :=
  let B := inputBound u η M n k
  let P := M+B
  let L := lowBound u η P (n+k)
  B+L+u*(P+L)+η

/-- Isolate the leading relative term. All remaining terms contain a
factor η or at least two factors of u, after expanding B and L. -/
theorem drift_expansion :
    drift u η M n k =
      let B := inputBound u η M n k
      let L := lowBound u η (M+B) (n+k)
      (2*(k:ℝ)+2)*u*M + 2*(k:ℝ)*u^2*M + (((n+k : ℕ):ℝ)+1)*η + u*B + (1+u)*L := by
  unfold drift
  dsimp only
  unfold inputBound
  ring

theorem drift_nonneg (hm : 0 ≤ M) (hu : 0 ≤ u) (he : 0 ≤ η) (small : time u (n+k) < 1) :
    0 ≤ drift u η M n k := by
  have hp : 0 ≤ M+inputBound u η M n k := by unfold inputBound; positivity
  have hl := (per_step hu he hp small).2.1
  unfold drift
  have hb : 0 ≤ inputBound u η M n k := by unfold inputBound; positivity
  dsimp only
  positivity

/-- The drift is bounded in both directions, including conversion to
binary64. For a complete recomputation S is the full set of columns. -/
theorem Run.drift_bound (h : Run fl u η c m S k x s)
    (hm : ∀ i, 0 ≤ m i) (hu : 0 ≤ u) (unit : u ≤ 1/2) (he : 0 ≤ η)
    (small : time u (S.card+k) < 1) (convert : Rounded fl u η (s.high+s.low)) :
    |fl (s.high+s.low) - exactRow c x S| ≤ drift u η (∑ i, m i) S.card k := by
  let P := (∑ i, m i) + inputBound u η (∑ i, m i) S.card k
  obtain ⟨e,sz⟩ := h.inputs hm hu unit he
  have trace : Accum fl u η P (S.card+k) s := h.prefixes hm hu unit he le_rfl
  have low := (trace.errors hu he ((abs_nonneg _).trans sz) small).2.2
  have cap := (abs_add_le _ _).trans (add_le_add sz low)
  rw [add_sub_cancel] at cap
  have final := convert.trans (add_le_add (mul_le_mul_of_nonneg_left cap hu) le_rfl)
  have comb := (abs_add_le _ _).trans (add_le_add low e)
  rw [sub_add_sub_cancel] at comb
  have bound := (abs_add_le _ _).trans (add_le_add final comb)
  rw [sub_add_sub_cancel] at bound
  exact bound.trans_eq (by unfold drift; dsimp only [P]; ring)

def relative (τ b M : ℝ) := τ*max 1 (max |b| M) / (1-τ)

theorem Run.relative_bound (h : Run fl u η c m S k x s)
    (hm : ∀ i, 0 ≤ m i) (hu : 0 ≤ u) (unit : u ≤ 1/2) (he : 0 ≤ η)
    (small : time u (S.card+k) < 1) (convert : Rounded fl u η (s.high+s.low))
    {τ b : ℝ} (test : drift u η (∑ i, m i) S.card k ≤ relative τ b (∑ i, m i)) :
    |fl (s.high+s.low) - exactRow c x S| ≤ relative τ b (∑ i, m i) :=
  (h.drift_bound hm hu unit he small convert).trans test

/-! ## Uniform counts for the two tolerances in the chapter -/

private theorem time_mono {q' : ℕ} (hu : 0 ≤ u) (hq : q ≤ q') : time u q ≤ time u q' :=
  mul_le_mul_of_nonneg_right (by exact_mod_cast hq) hu

private theorem low_mono {q' : ℕ} {P' η' : ℝ}
    (hu : 0 ≤ u) (he : 0 ≤ η) (hp : 0 ≤ P)
    (hq : q ≤ q') (he' : η ≤ η') (hp' : P ≤ P') (small : time u q' < 1) :
    lowBound u η P q ≤ lowBound u η' P' q' := by
  have ht : 0 ≤ time u q := by unfold time; positivity
  have ht' := time_mono hu hq
  have d : 0 < 1-time u q' := sub_pos.mpr small
  have d' : 0 < 1-time u q := sub_pos.mpr (ht'.trans_lt small)
  have hen := he.trans he'
  have hpn := hp.trans hp'
  unfold lowBound
  gcongr

theorem drift_mono {n' k' : ℕ} {M' η' : ℝ}
    (hu : 0 ≤ u) (he : 0 ≤ η) (hm : 0 ≤ M)
    (hn : n ≤ n') (hk : k ≤ k') (he' : η ≤ η') (hm' : M ≤ M')
    (small : time u (n'+k') < 1) :
    drift u η M n k ≤ drift u η' M' n' k' := by
  have hmn := hm.trans hm'
  have hen := he.trans he'
  have hb : inputBound u η M n k ≤ inputBound u η' M' n' k' := by
    unfold inputBound
    gcongr
  have hp := add_le_add hm' hb
  have pn : 0 ≤ M + inputBound u η M n k := by unfold inputBound; positivity
  have hl := low_mono hu he pn (Nat.add_le_add hn hk) he' hp small
  exact add_le_add (add_le_add (add_le_add hb hl)
    (mul_le_mul_of_nonneg_left (add_le_add hp hl) hu)) he'

/-- Simultaneous scaling of the product magnitudes and absolute error. -/
theorem drift_scale (r : ℝ) :
    drift u (η*r) r n k = drift u η 1 n k * r := by
  unfold drift
  dsimp only
  unfold lowBound inputBound
  ring

/-- The scale in the relative allowance dominates both M and one.
Consequently a numerical check at unit scale suffices for every row. -/
theorem unit_scale {n' k' : ℕ} {τ b η' : ℝ} (hu : 0 ≤ u) (he : 0 ≤ η) (hm : 0 ≤ M)
    (hn : n ≤ n') (hk : k ≤ k') (he' : η ≤ η') (small : time u (n'+k') < 1)
    (test : drift u η' 1 n' k' ≤ τ/(1-τ)) :
    time u (n+k) < 1 ∧ drift u η M n k ≤ relative τ b M := by
  let r := max 1 (max |b| M)
  have hr : 1 ≤ r := le_max_left _ _
  have hmr : M ≤ r := (le_max_right _ _).trans (le_max_right _ _)
  have her : η ≤ η'*r := he'.trans (le_mul_of_one_le_right (he.trans he') hr)
  refine ⟨(time_mono hu (Nat.add_le_add hn hk)).trans_lt small,?_⟩
  refine (drift_mono hu he hm hn hk her hmr small).trans ?_
  rw [drift_scale]
  exact (mul_le_mul_of_nonneg_right test (zero_le_one.trans hr)).trans_eq (div_mul_eq_mul_div _ _ _)

def roundoff : ℝ := 1 / 2^53
def underflow : ℝ := 1 / 2^1074

private theorem tiny : underflow ≤ 1 / 2^100 := by
  unfold underflow
  exact one_div_le_one_div_of_le (by positivity)
    (pow_le_pow_right₀ (by norm_num) (by decide))

private theorem count_iff {v : ℝ} {r : ℕ} (lo : (r:ℝ) ≤ v) (hi : v < ((r+1 : ℕ):ℝ)) :
    (k:ℝ) ≤ v ↔ k ≤ r := by
  constructor
  · intro h
    have hk : k < r+1 := by exact_mod_cast h.trans_lt hi
    exact Nat.le_of_lt_succ hk
  · intro h
    exact (show (k:ℝ) ≤ r by exact_mod_cast h).trans lo

/-- Exact integer cutoffs for the two displayed tolerance choices. -/
theorem count_limits (k : ℕ) :
    ((k:ℝ) ≤ (1/10^6)/(2*roundoff)-2 ↔ k ≤ 4503599625) ∧
    ((k:ℝ) ≤ (1/10^9)/(2*roundoff)-2 ↔ k ≤ 4503597) := by
  constructor <;> apply count_iff <;> norm_num [roundoff]

/-- For n ≤ 4096, a count below the written floor suffices at both
tolerances. The proof uses an upper bound of 2⁻¹⁰⁰ for 2⁻¹⁰⁷⁴. -/
theorem default_counts {τ b : ℝ} (hm : 0 ≤ M) (hn : n ≤ 4096)
    (tol : τ = 1/10^6 ∨ τ = 1/10^9) (hk : (k:ℝ) ≤ τ/(2*roundoff)-2) :
    time roundoff (n+k) < 1 ∧ drift roundoff underflow M n k ≤ relative τ b M := by
  have hu : 0 ≤ roundoff := by unfold roundoff; positivity
  have he : 0 ≤ underflow := by unfold underflow; positivity
  rcases tol with rfl|rfl
  · refine unit_scale hu he hm hn ((count_limits k).1.mp hk) tiny ?_ ?_
    · norm_num [time,roundoff]
    · norm_num [drift,inputBound,lowBound,time,roundoff]
  · refine unit_scale hu he hm hn ((count_limits k).2.mp hk) tiny ?_ ?_
    · norm_num [time,roundoff]
    · norm_num [drift,inputBound,lowBound,time,roundoff]

/-- The full bound for a recomputed row followed by k bound changes
at either stated tolerance. No drift estimate is an input. -/
theorem Run.default_bound {τ b : ℝ}
    (h : Run fl roundoff underflow c m univ k x s) (hm : ∀ i, 0 ≤ m i)
    (hn : Fintype.card I ≤ 4096) (tol : τ = 1/10^6 ∨ τ = 1/10^9)
    (hk : (k:ℝ) ≤ τ/(2*roundoff)-2)
    (convert : Rounded fl roundoff underflow (s.high+s.low)) :
    |fl (s.high+s.low) - ∑ i, c i*x i| ≤ τ*max 1 (max |b| (∑ i, m i)) / (1-τ) := by
  have nonneg : 0 ≤ ∑ i, m i := sum_nonneg (fun i _ => hm i)
  obtain ⟨small,test⟩ := default_counts (b := b) nonneg hn tol hk
  exact h.relative_bound hm (by norm_num [roundoff]) (by norm_num [roundoff])
    (by unfold underflow; positivity) small convert test

end Minlp.SafetyActivity
