module

public import Minlp.AllocationProjectionRoundingRows

@[expose] public section

/-!
# Lower models for accepted allocation points

Pass from measured row values and measured scales to exact inequalities.
An absolute payment is split between evaluation and scale errors. A
carrier has a lower bound but may be unbounded above. After paying the
objective error, the eroded demand is feasible in the widened block.
-/

noncomputable section
namespace Minlp.AllocationProjection.RowError

open Finset SafetyAffine

variable {x y b h t v k p q j l m γ E e ρ m₀ m₁ S V ν : ℝ}

/-- The upper band endpoint also bounds the absolute selector under
the box allowances used for binary labels. -/
theorem band_abs {r d η w : ℝ} (hb : 0 ≤ b) (hr : b ≤ r) (hd : 0 ≤ d)
    (hw : ν ≤ w) (hy : y ∈ Set.Icc (max (d-ν) (b-η)) (min (r+w) (b+η))) :
    |y| ≤ min (r+w) (b+η) := by
  refine abs_le.mpr ⟨?_, hy.2⟩
  rw [neg_le,le_min_iff]
  have lo := max_le_iff.mp hy.1
  constructor <;> linarith only [lo.1,lo.2,hd,hb,hr,hw]

/-- The master combines the unscaled and relative acceptance profiles.
The additive allowance for the scale is multiplied by e. -/
private theorem measured {a : ℝ} (he : 0 ≤ e) (little : e ≤ 1/4)
    (hr : 0 ≤ ρ) (hg : 0 ≤ γ) (hE : 0 ≤ E)
    (sum : |p|+|q| ≤ S) (scale : max (max 1 |a|) |q| ≤ S)
    (err : |v-(p-q)| ≤ γ*(|p|+|q|)+3/4*E)
    (jac : |j-a| ≤ γ*|a|+E) (jac' : |l-q| ≤ γ*|q|+E)
    (accept : v ≤ ρ ∨ v ≤ e*max (max 1 |j|) |l|) :
    p-q ≤ ρ+(γ+e*(1+γ))*S+E := by
  have sup := (scale_bound hg hE jac jac').trans
    (add_le_add_left (mul_le_mul_of_nonneg_left scale (by positivity)) _)
  have hs := (show 0 ≤ |p|+|q| by positivity).trans sum
  have cost := (abs_le.mp err).1
  have term := mul_le_mul_of_nonneg_left sum hg
  rcases accept with ok|ok
  · linarith only [cost,term,ok,hE,show 0 ≤ e*(1+γ)*S by positivity]
  · linarith only [cost,term,ok,hr,mul_le_mul_of_nonneg_left sup he,
      mul_le_mul_of_nonneg_right little hE]

/-- A measured demand residual and its two measured scales. The
affine activity and scale computations each have room for half of E. -/
theorem demand {d r B : ℝ} (hg : 0 ≤ γ) (hB : 0 ≤ B) (hE : 0 ≤ E)
    (he : 0 ≤ e) (le : e ≤ 1/2) (hm : 0 ≤ m₁) (lm : m₁ ≤ 1/2)
    (err : |v-(d-r)| ≤ γ*(|d|+B)+E/2)
    (jac : j ≤ (1+γ)*S+E) (mag : m ≤ (1+γ)*B+E)
    (accept : v ≤ ρ ∨ v ≤ e*j ∨ v ≤ m₀+m₁*m) :
    d-(max ρ (max (e*(1+γ)*S) (m₀+m₁*(1+γ)*B))+4*γ*(1+|d|+B)+E) ≤ r := by
  apply Paid.demand (native := v-E/2) hg hB
  · rcases accept with ok|ok|ok
    · exact .inl (by linarith only [ok,hE])
    · exact .inr (.inl (by linarith only [ok, mul_le_mul_of_nonneg_left jac he,
        mul_le_mul_of_nonneg_right le hE]))
    · exact .inr (.inr (by linarith only [ok, mul_le_mul_of_nonneg_left mag hm,
        mul_le_mul_of_nonneg_right lm hE]))
  · rw [abs_le] at err ⊢
    constructor <;> linarith only [err.1,err.2,hE]

/-- The matrix test is subsumed by the sum bound for the unit link. -/
theorem unit_link (hk : 0 ≤ k) (hy : |y| ≤ V) (he : 0 ≤ e) (little : e ≤ 1/4)
    (hr : 0 ≤ ρ) (hg : 0 ≤ γ) (hE : 0 ≤ E) (small : γ+e*(1+γ) < 1)
    (hm : 0 ≤ m₁) (lm : m₁ ≤ e) (h₀ : m₀ ≤ ρ)
    (err : |v-(x-k*y)| ≤ γ*(|x|+|k*y|)+E/2)
    (jac : |j-x| ≤ γ*|x|+E/2) (jac' : |l-k*y| ≤ γ*|k*y|+E/2)
    (mag : |m-(|x|+|k*y|)| ≤ γ*(|x|+|k*y|)+E/2)
    (accept : v ≤ ρ ∨ v ≤ e*max (max 1 |j|) |l| ∨ v ≤ m₀+m₁*m) :
    let g := γ+e*(1+γ)
    x ≤ (k*(1+g)*V+ρ+g+E)/(1-g) := by
  have hV := (abs_nonneg _).trans hy
  have hq : |k*y| ≤ k*V := by
    rw [abs_mul,abs_of_nonneg hk]
    exact mul_le_mul_of_nonneg_left hy hk
  apply Paid.unit_link small hk ((le_abs_self _).trans hy) (by positivity)
  intro hx
  have bound : |x|+|k*y| ≤ 1+x+k*V := by rw [abs_of_nonneg hx]; linarith only [hq]
  have peak : max (max 1 |x|) |k*y| ≤ 1+x+k*V := by
    rw [abs_of_nonneg hx]
    have := mul_nonneg hk hV
    exact max_le (max_le (by linarith) (by linarith)) (by linarith)
  rw [← or_assoc] at accept
  rcases accept with test|test
  · exact measured he little hr hg hE bound peak (by linarith only [hE,err])
      (by linarith only [hE,jac] : |j-x| ≤ γ*|x|+E)
      (by linarith only [hE,jac'] : |l-k*y| ≤ γ*|k*y|+E) test
  · have sup : m ≤ (1+γ)*(1+x+k*V)+E :=
      by linarith only [hE,(abs_le.mp mag).2,bound,mul_le_mul_of_nonneg_left bound hg]
    have wt := mul_le_mul_of_nonneg_right lm (show 0 ≤ (1+γ)*(1+x+k*V) by positivity)
    have add := mul_le_mul_of_nonneg_right (lm.trans little) hE
    linarith only [wt,add,hE,h₀,(abs_le.mp err).1,mul_le_mul_of_nonneg_left bound hg,
      test,mul_le_mul_of_nonneg_left sup hm]

/-- No upper bound on the carrier is needed. The error on the product
involving it contributes both a slope change and a constant. -/
theorem master_cone {L : ℝ} (hk : 0 < k) (hh : 0 ≤ h) (hn : 0 ≤ ν)
    (ht : -ν ≤ t) (hy : y ∈ Set.Icc L V) (hY : |y| ≤ V)
    (he : 0 ≤ e) (little : e ≤ 1/4) (hr : 0 ≤ ρ) (hg : 0 ≤ γ) (hE : 0 ≤ E)
    (err : |v-(h*x^2-k*t*y)| ≤ γ*(h*x^2+|k*t*y|)+3/4*E*(1+|t|))
    (jac : |j-2*(h*x^2)| ≤ γ*(2*(h*x^2))+E*(1+|t|))
    (jac' : |l-k*t*y| ≤ γ*|k*t*y|+E*(1+|t|))
    (accept : v ≤ ρ ∨ v ≤ e*max (max 1 |j|) |l|) :
    let g := γ+e*(1+γ)
    (1-2*g)*h*x^2 ≤ k*((1+g)*V+E/k)*(t+ν)+ρ+g+E+ν*(g*k*V+E-k*L) := by
  have hV := (abs_nonneg _).trans hY
  have hp : 0 ≤ h*x^2 := by positivity
  have hp' : 0 ≤ 2*(h*x^2) := by positivity
  have hq : |k*t*y| ≤ k*|t| *V := by
    rw [abs_mul,abs_mul,abs_of_pos hk]
    exact mul_le_mul_of_nonneg_left hY (by positivity)
  apply Paid.widened_cone hk hn ht hy hV (by positivity) hE
  apply measured (a := 2*(h*x^2)) he little hr hg (by positivity) _ _ _ _ jac' accept
  · rw [abs_of_nonneg hp]
    linarith only [hp,hq]
  · rw [abs_of_nonneg hp']
    have := (abs_nonneg _).trans hq
    exact max_le (max_le (by linarith) (by linarith)) (by linarith)
  · rw [abs_of_nonneg hp,← mul_assoc (3/4:ℝ)]
    exact err
  · rwa [abs_of_nonneg hp']

section Blocks

variable {I J K : Type*} [Fintype I] [Fintype J] [Fintype K]

/-- Transfer an accepted affine row to the labels. The continuous
contribution t stays fixed. Rebuilding the intercept may introduce a
second error independently of the one in the native activity. -/
theorem affine_row {a y b η : I → ℝ} {M c c' : ℝ}
    (hg : 0 ≤ γ) (hE : 0 ≤ E) (hm : 0 ≤ M) (he : 0 ≤ e) (hp : 0 ≤ m₁)
    (near : ∀ i, |b i-y i| ≤ η i)
    (err : |v-(c+t+∑ i, a i*y i)| ≤ γ*(|c|+M)+E)
    (rebuilt : |c'-c| ≤ γ*(|c|+M)+E)
    (jac : j ≤ (1+γ)*S+E) (mag : m ≤ (1+γ)*M+E)
    (accept : v ≤ ρ ∨ v ≤ e*j ∨ v ≤ m₀+m₁*m) :
    let H := max ρ (max (e*((1+γ)*S+E)) (m₀+m₁*((1+γ)*M+E)))
    c'+t+(∑ i, a i*b i) ≤ H+4*(γ*(1+|c|+M)+E)+(∑ i, |a i| *η i) := by
  intro H
  have bound : v ≤ H := by
    rcases accept with ok|ok|ok
    · exact le_max_of_le_left ok
    · exact le_max_of_le_right (le_max_of_le_left (ok.trans (mul_le_mul_of_nonneg_left jac he)))
    · exact le_max_of_le_right (le_max_of_le_right (ok.trans
        (add_le_add_right (mul_le_mul_of_nonneg_left mag hp) _)))
  linarith only [selector_loss near a,bound,(abs_le.mp err).1,(abs_le.mp rebuilt).2,hg,hE,
    mul_nonneg hg (add_nonneg (abs_nonneg c) hm)]

/-- From any price or pooled support on the widened costs to stored
coefficients on the original selector box. The charge includes both the
label displacement and the worst change of affine value on that box. -/
theorem stored_support {a a' y b η L U : I → ℝ} {α α' C r θ D : ℝ}
    (near : ∀ i, |y i-b i| ≤ η i) (box : ∀ i, y i ∈ Set.Icc (L i) (U i))
    (low : α+(∑ i, a i*b i) ≤ C) (owned : C-r ≤ θ)
    (pay : α'-α+(∑ i, max ((a' i-a i)*L i) ((a' i-a i)*U i)) ≤ D) :
    α'+(∑ i, a' i*y i)-D-r-(∑ i, |a i| *η i) ≤ θ := by
  have delta : (∑ i, a' i*y i)-(∑ i, a i*y i) ≤
      ∑ i, max ((a' i-a i)*L i) ((a' i-a i)*U i) := by
    rw [← sum_sub_distrib]
    refine sum_le_sum fun i _ => ?_
    rw [← sub_mul]
    rcases le_total 0 (a' i-a i) with pos|neg
    · exact le_max_of_le_right (mul_le_mul_of_nonneg_left (box i).2 pos)
    · exact le_max_of_le_left (mul_le_mul_of_nonpos_left (box i).1 neg)
  linarith only [delta,low,owned,pay,selector_loss near a]

private theorem carrier_sum {c t d : K → ℝ} (hg : 0 ≤ γ) (hE : 0 ≤ E) (hn : 0 ≤ ν)
    (hc : ∀ i, 0 ≤ c i) (ht : ∀ i, -ν ≤ t i) (out : ∀ i, d i ≤ (1-γ)*c i-E) :
    (∑ i, d i*t i)-ν*(∑ i, ((1-γ)*c i-E-d i))-
      2*ν*(γ*(∑ i, c i)+Fintype.card K*E) ≤
    (∑ i, c i*t i)-γ*(∑ i, c i*|t i|)-E*(∑ i, |t i|) := by
  have one (i : K) : d i*t i-ν*((1-γ)*c i-E-d i)-2*ν*(γ*c i+E) ≤
      c i*t i-γ*(c i*|t i|)-E*|t i| := by
    have loss := mul_nonneg (sub_nonneg.mpr (out i)) (show 0 ≤ t i+ν by linarith [ht i])
    linarith only [loss,Paid.carrier_slope hn (ht i) hg (hc i) hE]
  have all := sum_le_sum (s := univ) fun i _ => one i
  simp only [sum_sub_distrib,sum_add_distrib,← mul_sum,sum_const,card_univ,nsmul_eq_mul] at all ⊢
  exact all

/-- Affine evaluations take B = 0. For square and cone objectives take
A = B equal to the coefficient bound times the squared flow radius.
The last deduction covers rounding a carrier slope farther down on its
possible negative interval. Fee terms may now be bounded state by state. -/
theorem carrier_objective {c₀ ε ζ A B W : ℝ} {f y X : I → ℝ} {q x : J → ℝ}
    {c t d : K → ℝ} {r n : ℕ}
    (he : 0 ≤ ε) (hz : 0 ≤ ζ) (hw : 0 ≤ W) (hB : 0 ≤ B) (hn : 0 ≤ ν)
    (amp : W ≤ 2*(A+B*(∑ i, |t i|))) (count : r ≤ n) (small : 16*n*ε < 1)
    (hy : ∀ i, |y i| ≤ X i) (hq : ∀ j, 0 ≤ q j)
    (hc : ∀ i, 0 ≤ c i) (ht : ∀ i, -ν ≤ t i)
    (out : ∀ i, d i ≤ (1-16*n*ε)*c i-16*n*ζ*B)
    (eval : SumEval (8*ε) (4*ζ*W) r
      (c₀+(∑ i, f i*y i)+(∑ j, q j*x j^2)+(∑ i, c i*t i))
      (|c₀|+(∑ i, |f i*y i|)+(∑ j, |q j*x j^2|)+(∑ i, |c i*t i|)) v) :
    let γ := 16*n*ε
    let E := 16*n*ζ*B
    c₀+(∑ i, f i*y i)-γ*(|c₀|+∑ i, |f i| *X i)-16*n*ζ*A+
      (1-γ)*(∑ j, q j*x j^2)+(∑ i, d i*t i)-
      2*ν*(γ*(∑ i, c i)+Fintype.card K*E)-ν*(∑ i, ((1-γ)*c i-E-d i)) ≤ v := by
  intro γ E
  have fees : (∑ i, |f i*y i|) ≤ ∑ i, |f i| * X i := sum_le_sum fun i _ =>
    (abs_mul _ _).trans_le (mul_le_mul_of_nonneg_left (hy i) (abs_nonneg _))
  have squares : (∑ j, |q j*x j^2|) = ∑ j, q j*x j^2 := sum_congr rfl fun j _ =>
    abs_of_nonneg (mul_nonneg (hq j) (sq_nonneg _))
  have costs : (∑ i, |c i*t i|) = ∑ i, c i*|t i| := by
    exact sum_congr rfl fun i _ => by rw [abs_mul, abs_of_nonneg (hc i)]
  have bound := allowance eval he hz hw amp count small le_rfl (by positivity)
  rw [squares,costs] at bound
  have hg : 0 ≤ γ := by unfold γ; positivity
  have effect := carrier_sum hg (show 0 ≤ E by unfold E; positivity) hn hc ht out
  linarith only [effect,(abs_le.mp bound).1,mul_le_mul_of_nonneg_left fees hg]

/-- Link allowances for both possible labels. -/
theorem widened_link {u η g : ℝ} (hu : 0 ≤ u) (near : |y-b| ≤ η)
    (row : x-u*y ≤ g) :
    (b = 0 → x ≤ u*η+g) ∧ (b = 1 → x ≤ u+(u*η+g)) := by
  have bound := mul_le_mul_of_nonneg_left (abs_le.mp near).2 hu
  constructor <;> intro s <;> rw [s] at bound <;> linarith only [row,bound]

/-- Widened capacities suffice even at zero eroded demand. At positive
demand the full capped value lies between the reciprocal bound and the
observed square cost. The price cut holds for every real price. -/
theorem repaired_block (Q : Quads I) (unit : ∀ i, Q.a i = 1) (hb : Q.binary)
    (x l : I → ℝ) (v B : J → ℝ) (d r : ℝ) (hl : ∀ i, 0 ≤ l i)
    (off : ∀ i, Q.z i = 0 → x i ≤ l i) (on : ∀ i, Q.z i = 1 → x i ≤ Q.u i)
    (omitted : ∀ j, v j ≤ B j) (supply : d-r ≤ (∑ i, x i)+∑ j, v j) :
    let D := max 0 (d-r-(∑ i, l i)-∑ j, B j)
    D ≤ Q.supply Q.u ∧ Q.optimum D ≤ Q.cost x ∧
      (∀ p, Q.dual D p ≤ Q.optimum D) ∧
      (0 < D → 0 < Q.denom ∧ D^2/Q.denom ≤ Q.optimum D) := by
  intro D
  obtain ⟨y,box,total,low⟩ := eroded_flow x Q.z Q.u Q.q l v B d r hb Q.hu
    (fun i => (Q.hq i).le) hl off on omitted supply
  have src : Q.source D y := ⟨box,by simpa only [unit,one_mul] using total⟩
  have cap := Q.capacity (Q.normalize hb src).1
  obtain ⟨p,_,hp,optimal,_⟩ := Q.fixed_optimum hb (show 0 ≤ D from le_max_left _ _) cap
  obtain ⟨fp,fixed⟩ := Q.normalize hb hp
  have eqp : Q.optimum D = Q.value (Q.flow (Q.alloc p)) := by
    rw [← Q.physical hb,fixed,optimal]
  refine ⟨cap,(Q.cost_le src).trans low,?_,?_⟩
  · intro p'
    rw [eqp]
    exact Q.dual_bound fp p'
  · intro hd
    have hp := Q.denom_pos hd cap
    rw [eqp]
    exact ⟨hp,Q.reciprocal_bound hp fp.2⟩

end Blocks
end Minlp.AllocationProjection.RowError
