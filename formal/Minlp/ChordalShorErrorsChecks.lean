module

public import Minlp.ChordalShorErrors
public import Minlp.NumericalSafety
public import Minlp.SafetyHandlers

@[expose] public section

/-!
# From native comparisons to row and box allowances

The side check is separate from the activity evaluation. A relative check
pays the rounding of subtraction and division before using the relative
allowance. For the three Discopt checks, a common upper bound on the sum
and maximum of the native Jacobian terms yields a single conservative
threshold. A rounded threshold itself can have an evaluation trace.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open Finset SafetyAffine
open SafetyActivity (roundoff underflow)

variable {a b x y r A B D E F τ σ : ℝ}

/-- The discrepancy in the relative comparison includes both roundings. -/
def effective (f : ℝ) := f + (2*roundoff+underflow) +
  roundoff*(2+(2*roundoff+underflow))+underflow

def rel (τ b : ℝ) := τ*max 1 |b| / (1-τ)

/-- An upper side. A lower side uses the negated activity and side. The
allowance here covers only comparison, before charging the activity. -/
inductive Pass (x b : ℝ) : ℝ → Prop
  | absolute {τ : ℝ} (check : x-b ≤ τ) : Pass x b τ
  | computed {τ z q B D E F : ℝ}
      (res : Binary (x-b) z B E) (limit : Binary τ q D F) (check : z ≤ q) :
      Pass x b (τ+E+F)
  | relative {f τ : ℝ} {fl : ℝ → ℝ}
      (lo : 0 ≤ τ) (hi : τ < 1) (budget : effective f ≤ τ)
      (sub : Rounded roundoff underflow (x-b) (fl (x-b)))
      (div : let u := fl (x-b) / max (max 1 |b|) |x|
             Rounded roundoff underflow u (fl u))
      (check : fl (fl (x-b) / max (max 1 |b|) |x|) ≤ f) : Pass x b (rel τ b)
  | widen {σ τ : ℝ} (prev : Pass x b σ) (h : σ ≤ τ) : Pass x b τ

theorem Pass.residual (h : Pass x b τ) : x-b ≤ τ := by
  induction h with
  | absolute h => exact h
  | computed res limit h =>
    have e := (binary_enclosure res).error
    have f := (binary_enclosure limit).error
    linarith only [h,(abs_le.mp e).1,(abs_le.mp f).2]
  | @relative f τ fl lo hi budget sub div check =>
    have cmp := SafetyHandlers.compared_of_rounding (a := x) (b := b) (τ := τ)
      (f := f) (fl := fl) roundoff_nonneg underflow_nonneg budget sub div check
    have p : 0 < max (max 1 |b|) |x| := by positivity
    have e := NumericalSafety.relative_allowance (by simp : |x-x| ≤ (0:ℝ)) lo hi
      ((div_le_iff₀ p).mpr cmp.effective)
    unfold rel
    linarith
  | widen _ h i => exact i.trans h

theorem Pass.upper (h : Pass x b τ) (activity : Binary a x A E) : a-b ≤ τ+E := by
  have e := NumericalSafety.absolute_allowance (binary_enclosure activity).error h.residual
  linarith

theorem Pass.equality (h : Pass x b τ) (g : Pass (-x) (-b) σ)
    (activity : Binary a x A E) : |a-b| ≤ max τ σ + E := by
  have l := g.upper activity.neg
  have u := h.upper activity
  exact abs_le.mpr ⟨by linarith only [l,le_max_right τ σ],
    u.trans (add_le_add_left (le_max_left _ _) _)⟩

/-- Rates can be replaced by the settings of the active checks. -/
structure Rates where
  search : ℝ
  exitAbs : ℝ
  exitRel : ℝ
  verify : ℝ
  rel_nonneg : 0 ≤ exitRel
  verify_nonneg : 0 ≤ verify

def defaults : Rates := ⟨0.0001,0.000001,0.000000001,0.000001,by norm_num,by norm_num⟩

inductive Mode | search | spatial | verifier

def Rates.limit (P : Rates) (check : Mode) (b S : ℝ) : ℝ :=
  match check with
  | .search => P.search
  | .spatial => P.exitAbs+P.exitRel*S
  | .verifier => P.verify*max (max 1 |b|) S

def Rates.threshold (P : Rates) (b S : ℝ) :=
  max P.search (max (P.exitAbs+P.exitRel*S) (P.verify*max (max 1 |b|) S))

variable {P : Rates} {mode : Mode} {S Z : ℝ}

theorem Rates.limit_le (P : Rates) (mode : Mode) (b : ℝ) (hz : Z ≤ S) :
    P.limit mode b Z ≤ P.threshold b S := by
  cases mode with
  | search => exact le_max_left _ _
  | spatial =>
    exact le_max_of_le_right (le_max_of_le_left
      (add_le_add_right (mul_le_mul_of_nonneg_left hz P.rel_nonneg) _))
  | verifier =>
    exact le_max_of_le_right (le_max_of_le_right
      (mul_le_mul_of_nonneg_left (max_le_max le_rfl hz) P.verify_nonneg))

/-- Either computed Jacobian aggregate can be used for Z. A subsequent
distance cap can only remove points that passed these comparisons. -/
theorem discopt_pass {d q : ℝ} (hz : Z ≤ S) (res : Binary (x-b) d B E)
    (limit : Binary (P.limit mode b Z) q D F) (check : d ≤ q) :
    Pass x b (P.threshold b S + E + F) :=
  (Pass.computed res limit check).widen
    (add_le_add_left (add_le_add_left (P.limit_le mode b hz) _) _)

/-- The default union has exactly the three terms in the chapter. -/
theorem default_threshold (b S : ℝ) :
    defaults.threshold b S =
      max 0.0001 (max (0.000001+0.000000001*S) (0.000001*max (max 1 |b|) S)) := rfl

variable {n k : ℕ} {J native X M δ : Fin n → ℝ} {p : Fin n → ℝ}

/-- The product bound includes error in the Jacobian itself. -/
def jacobianCap (M δ X : Fin n → ℝ) := ∑ i, (M i+δ i)*X i

theorem jacobian_le (trace : ∀ i, Binary (J i) (native i) (M i) (δ i))
    (box : ∀ i, |p i| ≤ X i) :
    (∑ i, |native i*p i|) ≤ jacobianCap M δ X ∧
    NumericalSafety.largestTerm univ native p ≤ jacobianCap M δ X := by
  have each (i : Fin n) : |native i*p i| ≤ (M i+δ i)*X i := by
    rw [abs_mul]
    have h := binary_enclosure (trace i)
    exact mul_le_mul h.native (box i) (abs_nonneg _) ((abs_nonneg _).trans h.native)
  have total : ∑ i, |native i*p i| ≤ jacobianCap M δ X :=
    sum_le_sum fun i _ => each i
  refine ⟨total,le_trans ?_ total⟩
  unfold NumericalSafety.largestTerm
  split
  · apply sup'_le
    exact fun i hi => single_le_sum (fun j _ => abs_nonneg (native j*p j)) hi
  exact sum_nonneg fun _ _ => abs_nonneg _

def productCap (n : ℕ) (M : ℝ) := M + roundoff*M + n*underflow

def aggregateCap (n : ℕ) (M : ℝ) :=
  let B := productCap n M
  B + (n*roundoff/(1-n*roundoff))*B + 2*n*underflow

/-- Pay multiplication, underflow and the actual addition tree of the
Jacobian sum. The same S bounds every individual rounded magnitude. -/
theorem computed_jacobian {r : Fin n → ℝ}
    (trace : ∀ i, Binary (J i) (native i) (M i) (δ i))
    (box : ∀ i, |p i| ≤ X i)
    (mul : ∀ i, Rounded roundoff underflow |native i*p i| (r i))
    (add : SumEval roundoff underflow k (∑ i, r i) (∑ i, |r i|) y)
    (count : k ≤ n) (small : n*roundoff < 1/2) :
    let S := aggregateCap n (jacobianCap M δ X)
    |y| ≤ S ∧ ∀ i, |r i| ≤ S := by
  let L := jacobianCap M δ X
  let B := productCap n L
  have hu := roundoff_nonneg
  have he := underflow_nonneg
  have cap : ∑ i, |native i*p i| ≤ L := (jacobian_le trace box).1
  have terms (i) : |r i| ≤ |native i*p i| + roundoff*|native i*p i| + underflow := by
    have e := mul i
    unfold Rounded at e
    have t := abs_sub_le (r i) |native i*p i| 0
    simp only [sub_zero,abs_abs] at t e
    linarith
  have paid : (∑ i, |r i|) ≤ B := by
    have e := sum_le_sum (s := univ) (fun i _ => terms i)
    simp only [sum_add_distrib,← mul_sum,sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] at e
    unfold B productCap
    linarith only [e,cap,mul_le_mul_of_nonneg_left cap hu]
  have err := add.error hu he paid count small
  have b₀ : 0 ≤ B := (sum_nonneg fun _ _ => abs_nonneg _).trans paid
  have d : 0 < 1-n*roundoff := by linarith
  have p₀ : 0 ≤ n*roundoff/(1-n*roundoff)*B := by positivity
  have q₀ : 0 ≤ 2*n*underflow := by positivity
  have p₁ := (abs_sum_le_sum_abs r univ).trans paid
  have p₂ := abs_sub_le y (∑ i, r i) 0
  simp only [sub_zero] at p₂
  change |y| ≤ B + (n*roundoff/(1-n*roundoff))*B + 2*n*underflow ∧
    ∀ i, |r i| ≤ B + (n*roundoff/(1-n*roundoff))*B + 2*n*underflow
  refine ⟨by linarith only [p₁,p₂,err],fun i => ?_⟩
  have e := (single_le_sum (f := fun j => |r j|) (fun _ _ => abs_nonneg _) (mem_univ i)).trans paid
  linarith only [e,p₀,q₀]

/-- A Jacobian threshold may itself grow with a scalar quantity d that
the row is supposed to bound. Separate the constant part and the slope
before solving the inequality. -/
theorem Rates.affine_threshold (P : Rates) {d c : ℝ}
    (hd : 0 ≤ d) (hc : 0 ≤ c) (hz : Z ≤ S+c*d) (b : ℝ) :
    P.threshold b Z ≤ P.threshold b S + max P.exitRel P.verify*c*d := by
  let K := max P.exitRel P.verify
  have le : P.exitRel ≤ K := le_max_left _ _
  have lv : P.verify ≤ K := le_max_right _ _
  have nn := mul_nonneg hc hd
  have e := mul_le_mul_of_nonneg_right le nn
  have f := mul_le_mul_of_nonneg_right lv nn
  have p₁ : P.search ≤ P.threshold b S := le_max_left _ _
  have p₂ : P.exitAbs+P.exitRel*S ≤ P.threshold b S :=
    le_max_of_le_right (le_max_left _ _)
  have p₃ : P.verify*max (max 1 |b|) S ≤ P.threshold b S :=
    le_max_of_le_right (le_max_right _ _)
  change _ ≤ P.threshold b S + K*c*d
  refine max_le ?_ (max_le ?_ ?_)
  · exact p₁.trans (le_add_of_nonneg_right
      (mul_nonneg (mul_nonneg (P.rel_nonneg.trans le) hc) hd))
  · linarith only [p₂,e,mul_le_mul_of_nonneg_left hz P.rel_nonneg]
  have cmp : max (max 1 |b|) Z ≤ max (max 1 |b|) S + c*d :=
    max_le ((le_max_left _ _).trans (le_add_of_nonneg_right nn))
      (hz.trans (add_le_add_left (le_max_right _ _) _))
  linarith only [p₃,f,mul_le_mul_of_nonneg_left cmp P.verify_nonneg]

/-- Use the outer of the exact and the binary endpoint on each side.
The narrower absolute box is included. -/
def boundWidth (b : ℝ) := 0.000001+0.0001*|b|

def expanded (l h nativeLo nativeHi : ℝ) :=
  Set.Icc (min (l-boundWidth l) nativeLo) (max (h+boundWidth h) nativeHi)

theorem expanded_box {l h L H : ℝ}
    (mode : x ∈ Set.Icc (l-0.000001) (h+0.000001) ∨
      x ∈ Set.Icc (l-boundWidth l) (h+boundWidth h) ∨ x ∈ Set.Icc L H) :
    x ∈ expanded l h L H := by
  have lo (b : ℝ) : 0.000001 ≤ boundWidth b :=
    le_add_of_nonneg_right (mul_nonneg (by norm_num) (abs_nonneg _))
  rcases mode with ⟨hl,hh⟩|⟨hl,hh⟩|⟨hl,hh⟩
  · exact ⟨(min_le_left _ _).trans ((sub_le_sub_left (lo l) _).trans hl),
      hh.trans ((add_le_add_right (lo h) _).trans (le_max_left _ _))⟩
  · exact ⟨(min_le_left _ _).trans hl,hh.trans (le_max_left _ _)⟩
  exact ⟨(min_le_right _ _).trans hl,hh.trans (le_max_right _ _)⟩

/-- A singleton with two accepted sides supplies a box for the original
coordinate, after paying its own evaluation error. -/
theorem singleton_box {l h : ℝ} (value : Binary a x A E)
    (lo : Pass (-x) (-l) σ) (hi : Pass x h τ) :
    a ∈ Set.Icc (l-(σ+E)) (h+(τ+E)) :=
  ⟨by linarith only [lo.upper value.neg],by linarith only [hi.upper value]⟩

/-- A zero-initialized sum reads every index once in any order. -/
inductive Accumulate (v : Fin n → ℝ) : Finset (Fin n) → ℝ → Prop
  | start : Accumulate v ∅ 0
  | next {s : Finset (Fin n)} {x y : ℝ} {i : Fin n}
      (run : Accumulate v s x) (fresh : i ∉ s)
      (step : Rounded roundoff underflow (x+v i) y) : Accumulate v (insert i s) y

theorem Accumulate.count {s : Finset (Fin n)} (h : Accumulate p s y) :
    SumEval roundoff underflow s.card (∑ i ∈ s, p i) (∑ i ∈ s, |p i|) y := by
  induction h with
  | start => simpa using (SumEval.input (u := roundoff) (η := underflow) 0)
  | @next s x y i _ fresh step ih =>
    rw [card_insert_of_notMem fresh,sum_insert fresh,sum_insert fresh,
      add_comm (p i),add_comm |p i|]
    exact (ih.add (SumEval.input _)).round step

theorem reordered_sum (trace : ∀ i, Binary (J i) (native i) (M i) (δ i))
    (h : Accumulate native univ y) (small : n*roundoff < 1/2) :
    Binary (∑ i, J i) y (∑ i, M i) (sumError roundoff underflow n (∑ i, M i) (∑ i, δ i)) :=
  .flat trace h.count (by simp) small

end Minlp.ChordalShor.Error
