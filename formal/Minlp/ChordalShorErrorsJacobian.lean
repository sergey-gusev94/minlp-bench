module

public import Minlp.ChordalShorErrorsAcceptance

@[expose] public section

/-!
# Computing Jacobian-dependent allowances before a box is known

For the two-term squared norm, keep the unknown squared norm symbolic
through the derivatives, products, sum or maximum, threshold evaluation
and comparison. A similar bound works for a defining row if its other
Jacobian terms are already bounded.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open SafetyActivity (roundoff underflow)
open SafetyAffine

local notation "u₀" => roundoff
local notation "η₀" => underflow
local notation "Fl" => Rounded roundoff underflow

variable {a b c x y z Z q r h L : ℝ} {P : Rates}

private theorem fl_size (e : Fl a x) : |x| ≤ (1+u₀)*|a|+η₀ := by
  have t := abs_sub_le x a 0
  simp only [sub_zero] at t
  unfold Rounded at e
  linarith

private theorem gap : 0 < 1-u₀ := by norm_num [roundoff]

def inflation := (1+u₀)^2/(1-u₀)
def offset := (3+u₀)*η₀/(1-u₀)

theorem inflation_nonneg : 0 ≤ inflation := div_nonneg (sq_nonneg _) gap.le

def Rates.inflated (P : Rates) : Rates :=
  ⟨inflation*P.search,inflation*P.exitAbs,inflation*P.exitRel,inflation*P.verify,
    mul_nonneg inflation_nonneg P.rel_nonneg,mul_nonneg inflation_nonneg P.verify_nonneg⟩

theorem Rates.inflated_threshold (P : Rates) (b s : ℝ) :
    P.inflated.threshold b s = inflation * P.threshold b s := by
  simp only [Rates.threshold,Rates.inflated,mul_max_of_nonneg _ _ inflation_nonneg,
    mul_add,mul_assoc]

/-- The search comparison uses its configured constant. The spatial
comparison rounds a product and an addition, and the verifier rounds a
product after the maximum. Settings are the actual stored constants. -/
inductive Threshold (P : Rates) (b Z : ℝ) : ℝ → Prop
  | search (nonneg : 0 ≤ P.search) : Threshold P b Z P.search
  | spatial {t q : ℝ} (nonneg : 0 ≤ P.exitAbs)
      (mul : Fl (P.exitRel*Z) t) (add : Fl (P.exitAbs+t) q) : Threshold P b Z q
  | verifier {q : ℝ} (mul : Fl (P.verify*max (max 1 |b|) Z) q) : Threshold P b Z q

theorem Threshold.upper (t : Threshold P b Z q) :
    |q| ≤ (1+u₀)^2*P.threshold b |Z| + (2+u₀)*η₀ := by
  have hu := roundoff_nonneg
  have he := underflow_nonneg
  have hw : 1 ≤ 1+u₀ := by linarith
  have hv : 1+u₀ ≤ (1+u₀)^2 := by nlinarith
  have h₀ : 0 ≤ 1+u₀ := by positivity
  have gain (mode) := mul_le_mul_of_nonneg_left (P.limit_le mode b (le_abs_self Z))
    (sq_nonneg (1+u₀))
  cases t with
  | search hs =>
    rw [abs_of_nonneg hs]
    have e := gain .search
    simp only [Rates.limit] at e
    linarith only [e,le_mul_of_one_le_left hs (hw.trans hv),
      mul_nonneg (show 0 ≤ 2+u₀ by positivity) he]
  | spatial hs mul add =>
    have e := mul_le_mul_of_nonneg_left
      (P.limit_le .spatial b (le_refl |Z|)) (sq_nonneg (1+u₀))
    simp only [Rates.limit] at e
    have k := fl_size mul
    rw [abs_mul,abs_of_nonneg P.rel_nonneg] at k
    have f := (abs_add_le _ _).trans (add_le_add (abs_of_nonneg hs).le k)
    linarith only [e,fl_size add,mul_le_mul_of_nonneg_left f h₀,
      mul_le_mul_of_nonneg_right hv hs]
  | verifier mul =>
    have e := gain .verifier
    simp only [Rates.limit] at e
    have n := mul_nonneg P.verify_nonneg
      (show 0 ≤ max (max 1 |b|) Z from le_max_of_le_left (le_max_of_le_left zero_le_one))
    have f := fl_size mul
    rw [abs_of_nonneg n] at f
    linarith only [e,f,mul_le_mul_of_nonneg_right hv n,mul_nonneg hu he,he]

/-- The effective rates pay for both the rounded right side and the
rounded residual. This avoids bounding the unknown residual in advance. -/
theorem Threshold.passed (t : Threshold P b Z q) (sub : Fl (x-b) r) (pass : r ≤ q) :
    Pass x b (P.inflated.threshold b |Z| + offset) := by
  have e : (x-b)*(1-u₀) ≤ |q|+η₀ := by
    rcases le_total 0 (x-b) with h|h
    · unfold Rounded at sub
      rw [abs_of_nonneg h] at sub
      linarith only [(abs_le.mp sub).1,pass,le_abs_self q]
    exact (mul_nonpos_of_nonpos_of_nonneg h gap.le).trans
      (add_nonneg (abs_nonneg _) underflow_nonneg)
  apply Pass.absolute
  rw [Rates.inflated_threshold,inflation,offset,div_mul_eq_mul_div,← add_div]
  exact (le_div_iff₀ gap).mpr (by linarith only [e,t.upper])

/-- Either rounded addition of two magnitudes or their maximum. -/
def Aggregate (x y Z : ℝ) := Fl (|x|+|y|) Z ∨ Z = max |x| |y|

theorem Aggregate.size (agg : Aggregate x y Z) : |Z| ≤ (1+u₀)*(|x|+|y|)+η₀ := by
  have p := add_nonneg (abs_nonneg x) (abs_nonneg y)
  rcases agg with t|rfl
  · simpa only [abs_of_nonneg p] using fl_size t
  rw [abs_of_nonneg (le_max_of_le_left (abs_nonneg _))]
  refine (max_le (le_add_of_nonneg_right (abs_nonneg _))
    (le_add_of_nonneg_left (abs_nonneg _))).trans ?_
  linarith only [mul_nonneg roundoff_nonneg p,underflow_nonneg]


def derivativeSlope := (1+u₀)*(2*(1+u₀)+η₀)
def derivativeTail := (1+u₀)*η₀+η₀

private theorem norm_product (der : Fl (2*a) c) (prod : Fl (c*a) x) :
    |x| ≤ derivativeSlope*a^2+derivativeTail := by
  have hu := roundoff_nonneg
  have f := fl_size der
  rw [abs_mul,abs_of_nonneg (by norm_num : (0:ℝ) ≤ 2)] at f
  have le : |a| ≤ a^2+1 := by nlinarith only [sq_nonneg (|a|-1/2),sq_abs a]
  have g : |c*a| ≤ (2*(1+u₀)+η₀)*a^2+η₀ := by
    rw [abs_mul]
    have k := mul_le_mul_of_nonneg_right f (abs_nonneg a)
    rw [add_mul,mul_assoc (1+u₀),mul_assoc (2:ℝ),← sq,sq_abs] at k
    linarith only [k,mul_le_mul_of_nonneg_left le underflow_nonneg]
  unfold derivativeSlope derivativeTail
  linarith only [fl_size prod,mul_le_mul_of_nonneg_left g
    (show 0 ≤ 1+u₀ by positivity)]

def normSlope := (1+u₀)*derivativeSlope
def normTail := (1+u₀)*(derivativeTail+derivativeTail)+η₀

theorem normSlope_nonneg : 0 ≤ normSlope := by
  unfold normSlope derivativeSlope
  have hu := roundoff_nonneg
  have he := underflow_nonneg
  positivity

/-- No coordinate bound is required for the two Jacobian terms. -/
theorem norm_jacobian {d : ℝ} (da : Fl (2*a) c) (db : Fl (2*b) d)
    (pa : Fl (c*a) x) (pb : Fl (d*b) y) (agg : Aggregate x y Z) :
    |Z| ≤ normTail+normSlope*(a^2+b^2) := by
  have e := add_le_add (norm_product da pa) (norm_product db pb)
  have hu := roundoff_nonneg
  unfold normTail normSlope
  linarith only [agg.size,mul_le_mul_of_nonneg_left e (show 0 ≤ 1+u₀ by positivity)]

/-- Thus the outward solve is finite for the displayed defaults. -/
theorem norm_gap : normRelative+defaults.inflated.slope normSlope < 1 := by
  unfold Rates.slope Rates.inflated
  simp only [← mul_max_of_nonneg _ _ inflation_nonneg]
  have he : η₀ ≤ 1 := by
    rw [underflow,one_div]
    exact inv_le_one_of_one_le₀ (one_le_pow₀ (by norm_num))
  norm_num [normRelative,defaults,normSlope,derivativeSlope,inflation,roundoff,max_def]
  linarith only [he]

/-- For this evaluation order, the bound follows directly from the
per-operation hypotheses and the one accepted comparison. -/
theorem native_norm {d s t : ℝ} (sa : Squared a s) (sb : Squared b t)
    (add : Fl (s+t) z) (da : Fl (2*a) c) (db : Fl (2*b) d)
    (pa : Fl (c*a) x) (pb : Fl (d*b) y) (agg : Aggregate x y Z)
    (threshold : Threshold P h Z q) (sub : Fl (z-h) r) (check : r ≤ q)
    (small : normRelative+P.inflated.slope normSlope < 1) :
    Bus (a^2+b^2) 0 ((h+P.inflated.threshold h normTail+offset+normAbsolute)/
      (1-(normRelative+P.inflated.slope normSlope))) :=
  Bus.dependent sa sb add normSlope_nonneg (norm_jacobian da db pa pb agg)
    (threshold.passed sub check) small

def definingSlope (c : ℝ) := (1+u₀)^2*|c|
def definingTail (L : ℝ) := (1+u₀)*(η₀+L)+η₀

theorem defining_gap (hc : c ≠ 0) :
    linearRate c+defaults.inflated.slope (definingSlope c) < |c| := by
  unfold linearRate Rates.slope Rates.inflated definingSlope
  simp only [← mul_max_of_nonneg _ _ inflation_nonneg,← mul_assoc,← add_mul]
  apply mul_lt_of_lt_one_left (abs_pos.mpr hc)
  norm_num [defaults,inflation,roundoff,max_def]

theorem defining_jacobian (product : Fl (c*x) y) (rest : |z| ≤ L)
    (agg : Aggregate y z Z) : |Z| ≤ definingTail L+definingSlope c*|x| := by
  have hu := roundoff_nonneg
  have f := fl_size product
  rw [abs_mul] at f
  unfold definingTail definingSlope
  linarith only [agg.size,mul_le_mul_of_nonneg_left (add_le_add f rest)
    (show 0 ≤ 1+u₀ by positivity)]

/-- A defining equality uses the same Jacobian magnitude test for both
orientations. Its other terms and their Jacobian aggregate are bounded
independently of the unknown coordinate. -/
theorem native_definition {A E t v w g k m n : ℝ}
    (mul : Fl (c*x) y) (other : Binary a z A E) (add : Fl (y+z) t)
    (product : Fl (c*x) w) (rest : |v| ≤ L) (agg : Aggregate w v Z)
    (lo : Threshold P (-b) Z g) (hi : Threshold P b Z k)
    (difLo : Fl (-t - -b) m) (difHi : Fl (t-b) n) (left : m ≤ g) (right : n ≤ k)
    (small : linearRate c+P.inflated.slope (definingSlope c) < |c|) :
    Axis x {j | |j| ≤ (|b|+A+(P.inflated.threshold b (definingTail L)+offset)+
      linearError A E)/(|c|-(linearRate c+P.inflated.slope (definingSlope c)))} :=
  Axis.dependent mul other add (mul_nonneg (sq_nonneg _) (abs_nonneg _))
    (defining_jacobian product rest agg) (lo.passed difLo left) (hi.passed difHi right) small


section General
open Finset
variable {n : ℕ} {J j M D p X v : Fin n → ℝ}

private theorem magnitude (prod : Fl a x) : Fl |a| |x| := by
  have left := abs_sub_le x a 0
  have right := abs_sub_le a x 0
  simp only [sub_zero] at left right
  rw [abs_sub_comm a x] at right
  unfold Rounded at *
  rw [abs_abs]
  exact abs_le.mpr ⟨by linarith,by linarith⟩

/-- Scalar accumulation, maximum over rounded magnitudes, or no
Jacobian contribution. A maximum is covered by any selected term. -/
inductive Selected (v : Fin n → ℝ) : ℝ → Prop
  | sum {Z : ℝ} (sum : Accumulate (fun i => |v i|) univ Z) : Selected v Z
  | term (i : Fin n) : Selected v |v i|
  | zero : Selected v 0

theorem Selected.bound (trace : ∀ i, Binary (J i) (j i) (M i) (D i))
    (box : ∀ i, |p i| ≤ X i) (prod : ∀ i, Fl (j i*p i) (v i))
    (selected : Selected v Z) (small : n*u₀ < 1/2) :
    |Z| ≤ aggregateCap n (jacobianCap M D X) := by
  have h {k : ℕ} {y : ℝ} := computed_jacobian (k := k) (y := y) trace box (fun i => magnitude (prod i))
  have id : SumEval u₀ η₀ 0 (∑ i, |v i|) (∑ i, abs |v i|) (∑ i, |v i|) := by
    simpa only [abs_abs,abs_of_nonneg (sum_nonneg (s := univ)
      (fun i _ => abs_nonneg (v i)))] using
        (SumEval.input (u := u₀) (η := η₀) (∑ i, |v i|))
  cases selected with
  | sum s => exact (h s.count (by simp) small).1
  | term i => exact (h id (Nat.zero_le n) small).2 i
  | zero => exact (by rw [abs_zero]; exact (abs_nonneg _).trans (h id (Nat.zero_le n) small).1)

theorem Rates.threshold_mono (P : Rates) (b : ℝ) {s t : ℝ} (h : s ≤ t) :
    P.threshold b s ≤ P.threshold b t :=
  max_le_max le_rfl (max_le_max (add_le_add le_rfl (mul_le_mul_of_nonneg_left h P.rel_nonneg))
    (mul_le_mul_of_nonneg_left (max_le_max le_rfl h) P.verify_nonneg))

/-- Once coordinate bounds are known, the same local premises pay a
whole retained row. The lower comparison is needed only on equalities. -/
theorem native_row {A E : ℝ} {eq : Prop}
    (activity : Binary a x A E) (trace : ∀ i, Binary (J i) (j i) (M i) (D i))
    (box : ∀ i, |p i| ≤ X i) (prod : ∀ i, Fl (j i*p i) (v i))
    (selected : Selected v Z) (small : n*u₀ < 1/2)
    (upper : Threshold P b Z q) (sub : Fl (x-b) r) (check : r ≤ q)
    (lower : eq → ∃ t d, Threshold P (-b) Z t ∧ Fl (-x - -b) d ∧ d ≤ t) :
    Row eq (a-b) (P.inflated.threshold b (aggregateCap n (jacobianCap M D X))+offset+E) := by
  have cap := selected.bound trace box prod small
  have bound := add_le_add_left (add_le_add_left (P.inflated.threshold_mono b cap) offset) E
  refine ⟨a,x,b,A,E,P.inflated.threshold (-b) |Z|+offset,_,rfl,activity,
    upper.passed sub check,?_,bound,?_⟩
  · intro h
    obtain ⟨_,_,t,d,e⟩ := lower h
    exact t.passed d e
  intro _
  simpa [Rates.threshold] using bound

end General

end Minlp.ChordalShor.Error
