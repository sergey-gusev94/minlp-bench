module

public import Minlp.SafetyAffine
public import Minlp.ProvenAllocationProjection

@[expose] public section

/-!
# Propagating arithmetic errors in affine and cone rows

The local model allows relative error 8 times epsilon and additive
error 4 times zeta. Scaling a rounded subexpression by a later factor
multiplies its absolute error allowance by the magnitude of that factor.
This covers a stored square under the corresponding local error bound.
The operation count and the bounds on operands are for the evaluated
expression, independent of a solver's expression reader.
-/

noncomputable section
namespace Minlp.AllocationProjection.RowError

open Finset SafetyAffine

variable {u η η' ε ζ a b c M N x y z A W : ℝ} {k n : ℕ}

/-- Scaling all leaves of an evaluated sum preserves its relative
allowance and scales every local absolute allowance. -/
theorem scale (s : SumEval u η k a M x) (c : ℝ) :
    SumEval u (|c| *η) k (c*a) (|c| *M) (c*x) := by
  induction s with
  | input a => simpa [abs_mul] using SumEval.input (u := u) (η := |c| *η) (c*a)
  | round prev op ih =>
    apply ih.round
    rw [Rounded,← mul_sub,abs_mul,abs_mul]
    rw [Rounded] at op
    linarith only [mul_le_mul_of_nonneg_left op (abs_nonneg c)]
  | add p q a b =>
    simp only [mul_add]
    exact a.add b

theorem widen (s : SumEval u η k a M x) (h : η ≤ η') :
    SumEval u η' k a M x := by
  induction s with
  | input => exact .input _
  | round prev op ih => exact ih.round (op.trans (add_le_add_right h _))
  | add p q a b => exact a.add b

/-- The count n may include unused work. For a charge of n operations
and amplification at most 2A the chapter's coefficient is 16n. -/
theorem allowance (s : SumEval (8*ε) (4*ζ*W) k a M x)
    (he : 0 ≤ ε) (hz : 0 ≤ ζ) (hw : 0 ≤ W) (ha : W ≤ 2*A) (count : k ≤ n)
    (small : 16*n*ε < 1) (size : M ≤ N) (hn : 0 ≤ N) :
    |x-a| ≤ 16*n*ε*N + 16*n*ζ*A := by
  have low : 0 ≤ (n:ℝ)*(8*ε) := by positivity
  have half : (n:ℝ)*(8*ε) < 1/2 := by linarith only [small]
  have ratio : n*(8*ε)/(1-n*(8*ε)) ≤ 16*n*ε := by
    rw [div_le_iff₀ (by linarith only [half] : 0 < 1-(n:ℝ)*(8*ε))]
    nlinarith only [mul_le_mul_of_nonneg_left half.le low]
  have e := s.error (by positivity) (by positivity) size count half
  exact e.trans (add_le_add (mul_le_mul_of_nonneg_right ratio hn) (by
    linarith only [mul_le_mul_of_nonneg_left ha (show 0 ≤ n*ζ by positivity)]))

abbrev Local (ε ζ : ℝ) := Rounded (8*ε) (4*ζ)

/-- Four units in the last place suffice even when spacing is bounded
using the larger of the exact and the returned magnitudes. The absolute
floor also permits a flushed subnormal. -/
theorem four_ulp {δ : ℝ} (he : 0 ≤ ε) (hz : 0 ≤ ζ) (small : 8*ε ≤ 1)
    (spacing : δ ≤ max (ε*max |x| |y|) ζ) (err : |y-x| ≤ 4*δ) :
    Local ε ζ x y := by
  unfold Local Rounded
  rcases le_max_iff.mp spacing with rel|abs
  · have sum : max |x| |y| ≤ |x|+|y-x| := by
      refine max_le (le_add_of_nonneg_right (abs_nonneg _)) ?_
      simpa only [add_sub_cancel] using abs_add_le x (y-x)
    linarith only [err,rel,hz,mul_le_mul_of_nonneg_left sum he,
      mul_le_mul_of_nonneg_right small (abs_nonneg (y-x))]
  · linarith only [err,abs,show 0 ≤ ε*|x| by positivity]

/-- Any of the three factors may be the last one applied. -/
def Product (ε ζ a b c x : ℝ) :=
  ∃ p, (Local ε ζ (a*b) p ∧ Local ε ζ (p*c) x) ∨
       (Local ε ζ (a*c) p ∧ Local ε ζ (p*b) x) ∨
       (Local ε ζ (b*c) p ∧ Local ε ζ (p*a) x)

private theorem two_steps (hz : 0 ≤ ζ) (one : 1 ≤ W) (last : |c| ≤ W)
    (r : Local ε ζ (a*b) y) (t : Local ε ζ (y*c) x) :
    SumEval (8*ε) (4*ζ*W) 2 (a*b*c) |a*b*c| x := by
  have s := scale ((SumEval.input _).round r) c
  have big : |c| *(4*ζ) ≤ 4*ζ*W := by rw [mul_comm]; gcongr
  have p := widen s big
  rw [mul_comm (a*b),abs_mul]
  apply p.round
  rw [mul_comm c y]
  exact t.trans (add_le_add_right (le_mul_of_one_le_right (by positivity) one) _)

theorem Product.evaluation (p : Product ε ζ a b c x) (hz : 0 ≤ ζ) (one : 1 ≤ W)
    (ha : |a| ≤ W) (hb : |b| ≤ W) (hc : |c| ≤ W) :
    SumEval (8*ε) (4*ζ*W) 2 (a*b*c) |a*b*c| x := by
  obtain ⟨t,(⟨r,s⟩|⟨r,s⟩|⟨r,s⟩)⟩ := p
  · exact two_steps hz one hc r s
  · rw [mul_right_comm a b c]
    exact two_steps hz one hb r s
  · rw [mul_assoc a b c,mul_comm a]
    exact two_steps hz one ha r s

private theorem difference (s : SumEval u η k a M x) (t : SumEval u η n b N y)
    (last : Rounded u η (x-y) z) :
    SumEval u η (k+n+1) (a-b) (M+N) z := by
  have neg := scale t (-1)
  simp only [abs_neg,abs_one,one_mul,neg_one_mul] at neg
  rw [sub_eq_add_neg] at last ⊢
  exact (s.add neg).round last

private theorem local_wide (hz : 0 ≤ ζ) (one : 1 ≤ W) (op : Local ε ζ x y) :
    Rounded (8*ε) (4*ζ*W) x y :=
  op.trans (add_le_add_right (le_mul_of_one_le_right (by positivity) one) _)

/-- The exact expression is a difference of two three-factor products.
A coefficient or a carrier may be applied after the first rounding. -/
theorem difference_error {d e f p q v : ℝ}
    (he : 0 ≤ ε) (hz : 0 ≤ ζ) (one : 1 ≤ W) (amp : W ≤ 2*A)
    (count : 5 ≤ n) (small : 16*n*ε < 1)
    (ha : |a| ≤ W) (hb : |b| ≤ W) (hc : |c| ≤ W)
    (hd : |d| ≤ W) (he' : |e| ≤ W) (hf : |f| ≤ W)
    (left : Product ε ζ a b c p) (right : Product ε ζ d e f q) (sub : Local ε ζ (p-q) v) :
    |v-(a*b*c-d*e*f)| ≤ 16*n*ε*(|a*b*c|+|d*e*f|) + 16*n*ζ*A := by
  have op := difference (left.evaluation hz one ha hb hc) (right.evaluation hz one hd he' hf)
    (local_wide hz one sub)
  exact allowance op he hz (zero_le_one.trans one) amp count small le_rfl (by positivity)

section Cone

variable {h l t p q v j k' X : ℝ}

/-- Underflow in a product involving the unbounded carrier may be
magnified by its absolute value. The remaining factors are bounded.
The selector bound leaves a quarter of the absolute allowance
for a scaled test using the Jacobian products 2hxx and lty. -/
theorem cone_errors
    (he : 0 ≤ ε) (hz : 0 ≤ ζ) (one : 1 ≤ A) (xx : 1 ≤ X)
    (hh : 0 ≤ h) (hl : 0 ≤ l) (ch : h ≤ A) (cl : l ≤ A)
    (hx : |x| ≤ X) (hy : |y| ≤ 3/2) (count : 5 ≤ n) (small : 16*n*ε < 1)
    (left : Product ε ζ h x x p) (right : Product ε ζ l t y q)
    (sub : Local ε ζ (p-q) v)
    (jac : Product ε ζ (2*h) x x j) (jac' : Product ε ζ l t y k') :
    let γ := 16*n*ε
    let E := 16*n*ζ*A*X^2
    |v-(h*x^2-l*t*y)| ≤ γ*(h*x^2+|l*t*y|) + 3/4*E*(1+|t|) ∧
    |j-2*(h*x^2)| ≤ γ*(2*(h*x^2))+E*(1+|t|) ∧
    |k'-l*t*y| ≤ γ*|l*t*y| + E*(1+|t|) := by
  intro γ E
  let B := A*X^2*(1+|t|)
  let W := 2*B
  have a := zero_le_one.trans one
  have ex := zero_le_one.trans xx
  have x2 : X ≤ X^2 := by nlinarith only [xx]
  have cap : A*X^2 ≤ B := le_mul_of_one_le_right (by positivity)
    (le_add_of_nonneg_right (abs_nonneg _))
  have lb : A ≤ B := (le_mul_of_one_le_right a (xx.trans x2)).trans cap
  have tx : X ≤ B := x2.trans ((le_mul_of_one_le_left (by positivity) one).trans cap)
  have tt : |t| ≤ B := (le_add_of_nonneg_left zero_le_one).trans
    (le_mul_of_one_le_left (by positivity) (one_le_mul_of_one_le_of_one_le one (xx.trans x2)))
  have oneW : 2 ≤ W := by unfold W; linarith only [lb,one]
  have w : 1 ≤ W := by linarith
  have bw : B ≤ W := by unfold W at *; linarith only [oneW]
  have l' := (abs_of_nonneg hl).trans_le (cl.trans (lb.trans bw))
  have x' := hx.trans (tx.trans bw)
  have y' := hy.trans (show 3/2 ≤ W by linarith only [oneW])
  have t' := tt.trans bw
  have jh : |2*h| ≤ W := by rw [abs_of_nonneg (by positivity)]; unfold W; gcongr; exact ch.trans lb
  have step : 16*n*ζ*B = E*(1+|t|) := by unfold B E; ring
  have p0 : 0 ≤ h*x^2 := by positivity
  have sb : B ≤ 2*(3/4*B) := by linarith only [one,lb]
  have yb : |y| ≤ 2*(3/4*B) := by linarith only [hy,one,lb]
  have xb := hx.trans (tx.trans sb)
  have r := difference_error he hz (one.trans (lb.trans sb)) (A := 3/4*B) le_rfl count small
    ((abs_of_nonneg hh).trans_le (ch.trans (lb.trans sb))) xb xb
    ((abs_of_nonneg hl).trans_le (cl.trans (lb.trans sb))) (tt.trans sb) yb left right sub
  have a1 := allowance (jac.evaluation hz w jh x' x') he hz (zero_le_one.trans w)
    (A := B) le_rfl (by omega) small le_rfl (abs_nonneg _)
  have a2 := allowance (jac'.evaluation hz w l' t' y') he hz (zero_le_one.trans w)
    (A := B) le_rfl (by omega) small le_rfl (abs_nonneg _)
  rw [show h*x*x = h*x^2 by ring,abs_of_nonneg p0,
    show 16*n*ζ*(3/4*B) = 3/4*E*(1+|t|) by unfold B E; ring] at r
  rw [show 2*h*x*x = 2*(h*x^2) by ring,abs_of_nonneg (by positivity : 0 ≤ 2*(h*x^2)),step] at a1
  rw [step] at a2
  exact ⟨r,a1,a2⟩

end Cone

private theorem absolute_of_error {γ E : ℝ} (err : |x-a| ≤ γ*|a|+E) :
    |x| ≤ (1+γ)*|a|+E := by
  have h := abs_add_le (x-a) a
  rw [sub_add_cancel] at h
  linarith only [h,err]

/-- A maximum of absolute Jacobian terms is affected by a single
absolute allowance, even if several entries are tied. -/
theorem scale_bound {γ E : ℝ} (hg : 0 ≤ γ) (he : 0 ≤ E)
    (err₁ : |x-a| ≤ γ*|a|+E) (err₂ : |y-b| ≤ γ*|b|+E) :
    max (max 1 |x|) |y| ≤ (1+γ)*max (max 1 |a|) |b|+E := by
  have pos : 0 ≤ 1+γ := by positivity
  rw [mul_max_of_nonneg _ _ pos,mul_max_of_nonneg _ _ pos,mul_one,
    ← max_add_add_right,← max_add_add_right]
  exact max_le_max (max_le_max (by linarith) (absolute_of_error err₁))
    (absolute_of_error err₂)

/-- From the measured cone residual and the two Jacobian products to
the allowance with a linear carrier term. The two acceptance profiles
use different denominators. -/
theorem cone_residual {p q B t ν γ E e ρ v j l : ℝ}
    (ht : -ν ≤ t) (hn : 0 ≤ ν) (he : 0 ≤ e) (hE : 0 ≤ E) (hg : 0 ≤ γ) (hr : 0 ≤ ρ)
    (hp : 0 ≤ p) (hB : p ≤ B) (hd : 0 < 1-γ-e*(1+γ))
    (err : |v-(p-q)| ≤ γ*(p+|q|)+E*(1+|t|))
    (jac : |j-2*p| ≤ γ*(2*p)+E*(1+|t|)) (carrier : |l-q| ≤ γ*|q|+E*(1+|t|))
    (accept : v ≤ ρ ∨ v ≤ e*max (max 1 |j|) |l|) :
    let d := 1-γ-e*(1+γ)
    let C := (1+e)*E
    p-q ≤ max ((ρ+2*γ*B+C*(1+ν))/(1-γ))
      ((e*(1+γ)*max 1 (2*B)+2*γ*B+C*(1+ν))/d) + C/d*(t+ν) := by
  apply Paid.cone_residual ht he hE hg (hp.trans hB) hn hr hd
  intro side
  obtain ⟨sum,scale'⟩ := Paid.cone_scales hp hB side
  have cov := err.trans (add_le_add_left (mul_le_mul_of_nonneg_left sum hg) _)
  rcases accept with ok|ok
  · exact .inl (by linarith only [ok,(abs_le.mp cov).1])
  · have jac' : |j-2*p| ≤ γ*|2*p|+E*(1+|t|) := by rwa [abs_of_nonneg (by positivity : 0 ≤ 2*p)]
    have scale := scale_bound hg (by positivity) jac' carrier
    rw [abs_of_nonneg (by positivity : 0 ≤ 2*p)] at scale
    have envelope := scale.trans
      (add_le_add_left (mul_le_mul_of_nonneg_left scale' (by positivity)) _)
    exact .inr (by linarith only [(abs_le.mp cov).1,ok,mul_le_mul_of_nonneg_left envelope he])

/-- The affine link residual and its absolute term sum can be evaluated
independently, with the same allowance for each. -/
theorem link_errors {p q v m : ℝ}
    (he : 0 ≤ ε) (hz : 0 ≤ ζ) (one : 1 ≤ A) (count : 3 ≤ n) (small : 16*n*ε < 1)
    (lp : Local ε ζ a p) (lq : Local ε ζ b q)
    (sub : Local ε ζ (p-q) v) (total : Local ε ζ (|p|+|q|) m) :
    let γ := 16*n*ε
    let E := 8*n*ζ*A
    |v-(a-b)| ≤ γ*(|a|+|b|)+E ∧ |m-(|a|+|b|)| ≤ γ*(|a|+|b|)+E ∧
      |p-a| ≤ γ*|a|+E ∧ |q-b| ≤ γ*|b|+E := by
  have leaf {x y : ℝ} (h : Local ε ζ x y) :
      SumEval (8*ε) (4*ζ*1) 1 x |x| y :=
    (SumEval.input _).round (local_wide hz le_rfl h)
  have magnitude {x y : ℝ} (h : Local ε ζ x y) :
      SumEval (8*ε) (4*ζ*1) 1 |x| |x| |y| := by
    have a : Local ε ζ |x| |y| := by
      rw [Local,Rounded,abs_abs]
      exact (abs_abs_sub_abs_le_abs_sub _ _).trans h
    simpa only [abs_abs] using leaf a
  have charge {d e f : ℝ} {k : ℕ} (s : SumEval (8*ε) (4*ζ*1) k d e f)
      (c : k ≤ n) (hn : 0 ≤ e) : |f-d| ≤ 16*n*ε*e+8*n*ζ*A := by
    have h := allowance s he hz zero_le_one (A := A/2) (by linarith) c small le_rfl hn
    linarith only [h]
  exact ⟨charge (difference (leaf lp) (leaf lq) (local_wide hz le_rfl sub)) count (by positivity),
    charge (((magnitude lp).add (magnitude lq)).round (local_wide hz le_rfl total))
      count (by positivity),
    charge (leaf lp) (by omega) (abs_nonneg _),charge (leaf lq) (by omega) (abs_nonneg _)⟩

/-- The unknown flow need not have a finite upper box side. Separate
the absolute and scaled acceptance tests and solve for that side. -/
theorem flow_cap {α β V p q v m γ E e ρ m₀ m₁ : ℝ}
    (ha : 0 < α) (hb : 0 ≤ β) (hv : |y| ≤ V) (hg : 0 ≤ γ) (hE : 0 ≤ E)
    (he : 0 ≤ e) (hr : 0 ≤ ρ) (hm : 0 ≤ m₁)
    (den : 0 < 1-γ-max e m₁*(1+γ))
    (err : |v-(α*x-β*y)| ≤ γ*(|α*x|+|β*y|)+E)
    (mag : |m-(|α*x|+|β*y|)| ≤ γ*(|α*x|+|β*y|)+E)
    (jac : |p-α*x| ≤ γ*|α*x|+E) (jac' : |q-β*y| ≤ γ*|β*y|+E)
    (accept : v ≤ ρ ∨ v ≤ e*max (max 1 |p|) |q| ∨ v ≤ m₀+m₁*m) :
    let W := β*V
    let H := max (e*((1+γ)*max 1 W+E)) (m₀+m₁*((1+γ)*W+E))
    x ≤ max (((1+γ)*W+E+ρ)/(1-γ)) (((1+γ)*W+E+H)/(1-γ-max e m₁*(1+γ))) / α := by
  intro W H
  have hV := (abs_nonneg _).trans hv
  have hW : 0 ≤ W := mul_nonneg hb hV
  have hg' : γ < 1 := by
    linarith only [den,mul_nonneg (show 0 ≤ max e m₁ from le_max_of_le_left he)
      (show 0 ≤ 1+γ by positivity)]
  apply Paid.link_cap ha hg' den (by positivity)
  intro hx
  have hu := mul_nonneg ha.le hx
  have bound : |β*y| ≤ W := by
    rw [abs_mul,abs_of_nonneg hb]
    exact mul_le_mul_of_nonneg_left hv hb
  have sum := add_le_add_right bound (α*x)
  rw [abs_of_nonneg hu] at err mag
  have lower : α*x ≤ W+γ*(α*x+W)+E+v := by
    linarith only [(abs_le.mp err).1,(le_abs_self _).trans bound,mul_le_mul_of_nonneg_left sum hg]
  rcases accept with test|test|test
  · exact .inl (by linarith only [test,lower])
  · have scale := scale_bound hg hE jac jac'
    rw [abs_of_nonneg hu] at scale
    have sz : max (max 1 (α*x)) |β*y| ≤ max 1 W + α*x := by
      have := le_max_left (1:ℝ) W
      have := le_max_right (1:ℝ) W
      exact max_le (max_le (by linarith) (by linarith)) (by linarith)
    have sup := scale.trans
      (add_le_add_left (mul_le_mul_of_nonneg_left sz (by positivity)) _)
    have H₁ : e*((1+γ)*max 1 W+E) ≤ H := le_max_left _ _
    have part := mul_le_mul_of_nonneg_right (le_max_left e m₁)
      (show 0 ≤ (1+γ)*(α*x) by positivity)
    exact .inr (by linarith only [lower,test,mul_le_mul_of_nonneg_left sup he,H₁,part])
  · have sup : m ≤ (1+γ)*(α*x+W)+E := by
      linarith only [(abs_le.mp mag).2,sum,mul_le_mul_of_nonneg_left sum hg]
    have H₂ : m₀+m₁*((1+γ)*W+E) ≤ H := le_max_right _ _
    have part := mul_le_mul_of_nonneg_right (le_max_right e m₁)
      (show 0 ≤ (1+γ)*(α*x) by positivity)
    exact .inr (by linarith only [lower,test,mul_le_mul_of_nonneg_left sup hm,H₂,part])

end Minlp.AllocationProjection.RowError
