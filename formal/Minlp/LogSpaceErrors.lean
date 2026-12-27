module

public import Minlp.ProvenLogSpaceMonomials
public import Minlp.SafetyAffine
public import Minlp.NumericalSafety
public import Mathlib.Analysis.Complex.ExponentialBounds

@[expose] public section

/-!
# Error allowances for the additive logarithmic lift

Local errors, operation counts, exact expressions and the solver's tests
are premises. The bounds below propagate the local errors through products,
quotients and signed sums, including both sides of the objective comparison.
-/

noncomputable section
namespace Minlp.LogSpace
open Real Finset FiniteLog SafetyAffine

/-- Four subnormal units at the smallest admitted magnitude fit even
in half of a source charge. -/
theorem cutoff {x : ℝ} (hx : exp (-714) ≤ |x|) :
    4 / 2^1074 < 1 / 2^41 * |x| := by
  have h : (1:ℝ) / 2^1031 < exp (-714) := by
    rw [← log_lt_iff_lt_exp (by positivity), log_div one_ne_zero (by positivity),
      log_one, log_pow]
    push_cast
    linarith only [log_two_gt_d9]
  apply lt_of_le_of_lt _ (mul_lt_mul_of_pos_left (h.trans_le hx)
    (show (0:ℝ) < 1 / 2^41 by positivity))
  rw [show 1074 = 2+41+1031 by rfl, pow_add, pow_add]
  field_simp
  norm_num

/-- The extra room in the charge covers inversion of a rounded divisor.
Each step records the factor and its reciprocal. -/
inductive Factor (u : ℝ) : ℕ → ℝ → ℝ → Prop
  | exactValue (x : ℝ) : Factor u 0 x x
  | step {k x y d} (prev : Factor u k x y) (hd : |d-1| ≤ u) (hi : |d⁻¹-1| ≤ u) :
      Factor u (k+1) x (y*d)

namespace Factor

variable {u v η x y z w : ℝ} {k l : ℕ}

theorem round (p : Factor (3*u/2) k x y) (hu : 0 ≤ u) (hs : u ≤ 1/4)
    (e : |z-y| ≤ u*|y|) : Factor (3*u/2) (k+1) x z := by
  by_cases h : y = 0
  · have hz : z = 0 := by simpa [h] using e
    rw [show z = y*1 by rw [h,hz,zero_mul]]
    exact p.step (by simp; positivity) (by simp; positivity)
  let d := z/y
  have hd : |d-1| ≤ u := by
    unfold d
    rw [div_sub_one h, abs_div, div_le_iff₀ (abs_pos.mpr h)]
    exact e
  have hlow : 3/4 ≤ d := by linarith only [(abs_le.mp hd).1,hs]
  have hp : 0 < d := by linarith
  rw [show z = y*d from (mul_div_cancel₀ _ h).symm]
  refine p.step (by linarith) ?_
  rw [← one_div, div_sub_one hp.ne', abs_div, abs_sub_comm, abs_of_pos hp, div_le_iff₀ hp]
  linarith only [hd,hu,mul_le_mul_of_nonneg_left hlow hu]

/-- The cutoff and a local normal or subnormal ulp bound suffice for
one multiplication, division or elementary-function operation. -/
theorem binary_step (p : Factor (3/2^42) k x y) (hy : exp (-714) ≤ |y|)
    (e : |z-y| ≤ max (4/2^52 * |y|) (4/2^1074)) :
    Factor (3/2^42) (k+1) x z := by
  rw [show (3:ℝ)/2^42 = 3*(1/2^41)/2 by norm_num] at p ⊢
  apply p.round (by norm_num) (by norm_num)
  exact e.trans (max_le (mul_le_mul_of_nonneg_right (by norm_num) (abs_nonneg _)) (cutoff hy).le)

theorem mul (p : Factor u k x y) (q : Factor u l z w) :
    Factor u (k+l) (x*z) (y*w) := by
  induction q with
  | exactValue z =>
    rw [Nat.add_zero]
    induction p with
    | exactValue x => exact exactValue _
    | step _ hd hi ih =>
      rw [mul_right_comm]
      exact ih.step hd hi
  | step _ hd hi ih =>
    rw [← Nat.add_assoc, ← mul_assoc]
    exact ih.step hd hi

theorem inv (p : Factor u k x y) : Factor u k x⁻¹ y⁻¹ := by
  induction p with
  | exactValue x => exact exactValue _
  | step _ hd hi ih =>
    rw [mul_inv]
    exact ih.step hi (by rwa [inv_inv])

theorem div (p : Factor u k x y) (q : Factor u l z w) :
    Factor u (k+l) (x/z) (y/w) := by
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact p.mul q.inv

/-- After collecting a product, replay its rounding factors on its
exact value. A signed sum can then use the ordinary affine error bound. -/
theorem sumEval (p : Factor u k x y) (h : u ≤ v) (he : 0 ≤ η) :
    SumEval v η k x |x| y := by
  induction p with
  | exactValue x => exact .input _
  | @step k x y d _ hd _ ih =>
    apply ih.round
    unfold Rounded
    rw [← mul_sub_one, abs_mul, mul_comm]
    exact (mul_le_mul_of_nonneg_right (hd.trans h) (abs_nonneg _)).trans
      (le_add_of_nonneg_right he)

end Factor

/-- Relative error allocated to an expression with B charges. -/
def charge (B : ℕ) : ℝ := B * (1 / 2^40)

theorem work_cap {N n r : ℕ} (hN : N ≤ 200000) (hn : n ≤ 4096) (hr : r ≤ 8192) :
    N+8*n+8*r+1 ≤ 298305 := by omega

theorem charge_small {B : ℕ} (hB : B ≤ 298305) : charge B ≤ 1/1000 := by
  unfold charge
  have h : (B:ℝ) ≤ 298305 := by exact_mod_cast hB
  linarith only [h]

/-- Operation counts include all visits to repeated factors. The input
magnitudes M count both signs even when the final residual is small. -/
theorem source_error {B k : ℕ} {a M x : ℝ}
    (ev : SumEval (3/2^42) 0 k a M x)
    (count : k ≤ B) (small : charge B ≤ 1/1000) :
    |x-a| ≤ charge B * M := by
  have hu : (B:ℝ)*(3/2^42) = 3/4*charge B := by unfold charge; ring
  have hε : 0 ≤ charge B := by unfold charge; positivity
  have h := ev.error (by norm_num) le_rfl le_rfl count
    (by rw [hu]; linarith only [small])
  rw [hu, mul_zero, add_zero] at h
  have hM : 0 ≤ M := by
    clear h
    induction ev with
    | input => exact abs_nonneg _
    | round _ _ ih => exact ih (by omega)
    | add _ _ ih ij => exact add_nonneg (ih (by omega)) (ij (by omega))
  apply h.trans (mul_le_mul_of_nonneg_right _ hM)
  rw [div_le_iff₀ (by linarith only [small])]
  linarith only [hε,mul_le_mul_of_nonneg_left small hε]

section Objective

private theorem scale_eval {u v η a c M x : ℝ} {k : ℕ} (ev : SumEval u 0 k a M x)
    (hv : u ≤ v) (he : 0 ≤ η) :
    SumEval v η k (c*a) (|c| * M) (c*x) := by
  induction ev with
  | input a => rw [← abs_mul]; exact .input _
  | round _ op ih =>
    apply ih.round
    unfold Rounded at *
    rw [← mul_sub, abs_mul, abs_mul, mul_left_comm v]
    rw [add_zero] at op
    exact (mul_le_mul_of_nonneg_left (op.trans (mul_le_mul_of_nonneg_right hv
      (abs_nonneg _))) (abs_nonneg c)).trans (le_add_of_nonneg_right he)
  | add _ _ ih ij =>
    rw [mul_add,mul_add,mul_add]
    exact ih.add ij

theorem subnormal_budget {B : ℕ} {Ω τ : ℝ} (hB : B ≤ 298305)
    (hΩ : Ω ≤ 2^1024) (hτ : 1/10^6 ≤ τ) :
    128*B*Ω/2^1074 < τ/8 := by
  have h : (B:ℝ) ≤ 298305 := by exact_mod_cast hB
  calc
    _ ≤ 128*(B:ℝ)*2^1024/2^1074 := by gcongr
    _ = 128*(B:ℝ)/2^50 := by
      rw [show 1074 = 1024+50 by rfl, pow_add]
      field_simp
    _ < τ/8 := by linarith only [h,hτ]

/-- Reserve space for the generated arithmetic before directed rounding.
The estimate uses the reported finite objective and the bound on the
negative terms, with no separate upper bound on positive terms. -/
theorem quarter_range {B k : ℕ} {P M m Ω f : ℝ} (hB : B ≤ 298305)
    (ev : SumEval (3/2^42) 0 k (P-M) (P+M) f) (count : k ≤ B)
    (hM : 0 ≤ M) (hm : M ≤ m) (hm' : m ≤ Ω/16)
    (hΩ : 0 < Ω) (hf : |f| ≤ Ω) :
    P+M ≤ (Ω+2*m)/(1-charge B) ∧
      (2+2*(128*charge B))*(Ω+2*m)/(4*(1-charge B)) < 0.64*Ω := by
  have h := charge_small hB
  have h1 : 0 < 1-charge B := by linarith only [h]
  have h2 := (abs_le.mp (source_error ev count h)).1
  constructor
  · rw [le_div_iff₀ h1]
    linarith only [h2,(abs_le.mp hf).2,hm]
  · rw [div_lt_iff₀ (by positivity)]
    have he := mul_le_mul_of_nonneg_right h (show 0 ≤ Ω+2*m by linarith)
    linarith only [he,mul_le_mul_of_nonneg_right h hΩ.le,hm',hΩ]

private theorem neg_round {x y u η : ℝ} (op : Rounded u η x y) : Rounded u η (-x) (-y) := by
  unfold Rounded at *
  rw [neg_sub_neg, abs_sub_comm, abs_neg]
  exact op

/-- The reported right side rounds both the quarter scaling and the
addition of the tolerance. Extra downward slack D can enlarge the sum
of magnitudes by D without consuming the margin. -/
theorem objective_comparison {B k l : ℕ} {P M p Gp Gm f g t r Ω τ : ℝ}
    (hB : B ≤ 298305) (hΩ : 0 < Ω) (hmax : Ω ≤ 2^1024) (hτ : 1/10^6 ≤ τ)
    (hp : p ≤ P) (hP : 0 ≤ P) (hM : 0 ≤ M)
    (src : SumEval (3/2^42) 0 k (P-M) (P+M) f)
    (gen : SumEval (1/2^40) (4*Ω/2^1074) l (Gp-Gm) (Gp+Gm) g)
    (hplus : Gp ≤ (1-128*charge B)*p/4) (hminus : (1+128*charge B)*M/4 ≤ Gm)
    (scale : Rounded (1/2^40) (4*Ω/2^1074) (f/4) t)
    (side : Rounded (1/2^40) (4*Ω/2^1074) (t+τ/4) r)
    (count : k+l+2 ≤ 16*B) :
    g ≤ r := by
  let ε := charge B
  let γ := 16*ε/(1-16*ε)
  have he : 0 ≤ ε := by unfold ε charge; positivity
  have hs : ε ≤ 1/1000 := charge_small hB
  have hd : 0 < 1-16*ε := by linarith
  have hγ : 0 ≤ γ := div_nonneg (by positivity) hd.le
  have hγ' : γ ≤ 1/2 := (div_le_iff₀ hd).mpr (by linarith)
  have ht : 0 ≤ τ := by linarith only [hτ]
  have hm : 0 ≤ 1-128*ε := by linarith only [hs]
  have combined := scale_eval (c := -(1/4)) src
    (show (3:ℝ)/2^42 ≤ 1/2^40 by norm_num) (show 0 ≤ 4*Ω/2^1074 by positivity)
  rw [abs_neg,abs_of_pos (by norm_num : (0:ℝ) < 1/4),show -(1/4)*f = -(f/4) by ring] at combined
  have rhs := (combined.round (neg_round scale)).add (SumEval.input (-(τ/4)))
  rw [abs_neg, abs_of_nonneg (by positivity : 0 ≤ τ/4), ← neg_add] at rhs
  have all := gen.add (rhs.round (neg_round side))
  have hh : ((16*B:ℕ):ℝ)*(1/2^40) = 16*ε := by unfold ε charge; push_cast; ring
  have h := all.error (q := 16*B) (by norm_num) (by positivity) le_rfl (by omega)
    (by rw [hh]; linarith only [hs])
  rw [hh] at h
  have under : 2*((16*B:ℕ):ℝ)*(4*Ω/2^1074) < τ/8 := by
    convert subnormal_budget hB hmax hτ using 1
    push_cast
    generalize (2:ℝ)^1074 = d
    ring
  let L := ((1-128*ε)*p - (1+128*ε)*M)/4
  let D := L - (Gp-Gm)
  change Gp ≤ (1-128*ε)*p/4 at hplus
  change (1+128*ε)*M/4 ≤ Gm at hminus
  have hD : 0 ≤ D := by unfold D L; linarith only [hplus,hminus]
  have ha : Gp+Gm + (1/4*(P+M) + τ/4) ≤ (2+2*(128*ε))*(P+M)/4 + D + τ/4 := by
    unfold D L
    linarith only [hplus,mul_le_mul_of_nonneg_left hp hm,mul_nonneg he hP,mul_nonneg he hM]
  have H : g-r-L+(P-M)/4+τ/4 ≤ γ*(2+2*(128*ε))*(P+M)/4 + τ/4 := by
    have hu := (abs_le.mp h).2
    change g + -r - (Gp-Gm + (-(1/4)*(P-M) + -(τ/4))) ≤
      γ * (Gp+Gm + (1/4*(P+M)+τ/4)) + _ at hu
    have de : L = Gp-Gm + D := by unfold D; ring
    generalize (2:ℝ)^1074 = d at hu under
    linarith only [de,hu,under,mul_le_mul_of_nonneg_left ha hγ,
      mul_le_mul_of_nonneg_right hγ' ht,mul_le_mul_of_nonneg_right hγ' hD,hD]
  have done := objective hp (add_nonneg hP hM) he hs H
  change L + _ ≤ _ at done
  linarith only [done]

end Objective

variable {I K : Type*} [Fintype I]

/-- T contains exactly the coordinates allowed to move for verification.
Only their absolute exponents enter the correction. The same
affine part a is evaluated at the stored point on both sides. -/
theorem integer_minorant (T : Finset I) (S : Finset K) (m : K → Atom I) (a : ℝ)
    {x y : I → ℝ} {δ : ℝ} (hy : ∀ i, 0 < y i) (hδ : δ ≤ 1/2)
    (hm : ∀ i ∈ T, 1 ≤ y i ∧ |x i - y i| ≤ δ) (he : ∀ i ∉ T, x i = y i) :
    a + ∑ k ∈ S, (1-2*δ*(∑ i ∈ T, |(m k).power i|)) * (m k).eval y ≤
      a + ∑ k ∈ S, (m k).eval x := by
  classical
  let e := fun i => if i ∈ T then 2*δ else 0
  have h (i : I) : 0 < x i ∧ |log (x i) - log (y i)| ≤ e i := by
    by_cases hi : i ∈ T
    · simpa [e,hi] using rounded_log (hm i hi).1 hδ (hm i hi).2
    · simp [e,hi,he i hi,hy i]
  apply add_le_add_right
  apply sum_le_sum
  intro k _
  have t := term_minorant (m k) (fun i => (h i).1) hy (fun i => (h i).2)
  have eq : (∑ i, |(m k).power i| * e i) = 2*δ*(∑ i ∈ T, |(m k).power i|) := by
    simp only [e,mul_ite,mul_zero,sum_ite_mem,univ_inter,← sum_mul]
    rw [mul_comm]
  rwa [eq] at t

/-- A carrier uses the stored affine terms. Each positive weight is at
most 1 and each negative weight has magnitude at most 1+β. -/
theorem hybrid_movement {β P M A : ℝ} {c d x y ι : I → ℝ}
    (hβ : 0 ≤ β) (hβ' : β < 1/2) (ha : P-M ≤ A+β*(P+M))
    (hx : ∀ i, |x i-y i| ≤ ι i) (hd : ∀ i, |d i| ≤ (1+β) * |c i|) :
    let s := (1-2*β)/(1+β)
    (1-β)*s*P - (1-2*β)*M + s*(value d x - value d y) ≤
      (A + (1+β)*(∑ i, |c i| * ι i))*s := by
  obtain ⟨hs,hr⟩ := hybrid hβ hβ' ha
  intro s
  have he : value d x - value d y ≤ (1+β)*(∑ i, |c i| * ι i) := by
    apply (le_abs_self _).trans ((value_error d hx).trans _)
    rw [mul_sum]
    exact sum_le_sum fun i _ => by
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (hd i) ((abs_nonneg _).trans (hx i))
  rw [add_mul,mul_comm s]
  exact add_le_add hr (mul_le_mul_of_nonneg_right he hs.le)

section Decoder

open NumericalSafety

private theorem largest_le {J x : I → ℝ} {t : ℝ} (ht : 0 ≤ t)
    (h : ∀ i, |J i * x i| ≤ t) : largestTerm univ J x ≤ t := by
  unfold largestTerm
  split
  · exact sup'_le _ _ (fun i _ => h i)
  · exact ht

variable {B k : ℕ} {a n c f δ : ℝ} {w x b : I → ℝ}

/-- Divide by the physical row coefficient only after charging evaluation
of the full activity. The interpreted bits affect the last radius term. -/
theorem checked_decoder {A τ : ℝ} (hτ : 0 ≤ τ) (ha : a ≠ 0)
    (small : charge B ≤ 1/1000) (hβ : charge B + τ < 1)
    (hb : ∀ i, Bit (b i)) (hx : ∀ i, |x i-b i| ≤ δ)
    (ev : SumEval (3/2^42) 0 k (a*(n-value w x))
      (|a| * (|n| + ∑ i, |w i| * |x i|)) f) (count : k ≤ B)
    (check : |f-a*c| ≤ A + τ * (|a| * (|n| + ∑ i, |w i| * |x i|))) :
    let β := charge B + τ
    let S := |c| + ∑ i, |w i| * (1+δ)
    |n-(c+value w b)| ≤ (A/|a| + 2*β*S)/(1-β) + δ*(∑ i, |w i|) := by
  intro β S
  have hβ₀ : 0 ≤ β := by unfold β charge; positivity
  apply decoder_radius hβ₀ hβ hb hx
  have hS : (∑ i, |w i| * |x i|) ≤ S := by
    apply le_trans _ (le_add_of_nonneg_left (abs_nonneg c))
    apply sum_le_sum
    intro i _
    have hi : |b i| ≤ 1 := by rcases hb i with h|h <;> simp [h]
    exact mul_le_mul_of_nonneg_left (by
      linarith only [abs_sub_abs_le_abs_sub (x i) (b i),hi,hx i]) (abs_nonneg _)
  have hp := abs_pos.mpr ha
  have he := source_error ev count small
  have hr := abs_sub_le (a*(n-value w x)) f (a*c)
  rw [abs_sub_comm _ f,← mul_sub, abs_mul] at hr
  rw [show n-(c+value w x) = n-value w x-c by ring,← sub_le_iff_le_add,
    le_div_iff₀ hp]
  have h := mul_le_mul_of_nonneg_left hS (mul_nonneg hβ₀ hp.le)
  unfold β at h ⊢
  unfold S at h
  linarith only [h,he,hr,check]

/-- The verifier scales by the side and the largest column, while the
tree uses an absolute test. Both yield the same decoder radius. -/
theorem discopt_decoder (ha : a ≠ 0) (small : charge B ≤ 1/1000)
    (hb : ∀ i, Bit (b i)) (hx : ∀ i, |x i-b i| ≤ δ)
    (ev : SumEval (3/2^42) 0 k (a*(n-value w x))
      (|a| * (|n| + ∑ i, |w i| * |x i|)) f) (count : k ≤ B)
    (check : |f-a*c| ≤ 1/10^4 ∨ |f-a*c| ≤ 1/10^6 * max 1
      (max |a*c| (max |a*n| (largestTerm univ (fun i => -a*w i) x)))) :
    let β := charge B + 1/10^6
    let A := 1/10^4 + 1/10^6 * |a*c|
    let S := |c| + ∑ i, |w i| * (1+δ)
    |n-(c+value w b)| ≤ (A/|a| + 2*β*S)/(1-β) + δ*(∑ i, |w i|) := by
  intro β A S
  apply checked_decoder (A := A) (τ := 1/10^6) (by norm_num) ha small
    (by linarith only [small]) hb hx ev count
  let t := |a| * (|n| + ∑ i, |w i| * |x i|)
  have ht : 0 ≤ t := by unfold t; positivity
  have hA : 1/10^4 ≤ A := le_add_of_nonneg_right (by positivity)
  rcases check with h|h
  · exact (h.trans hA).trans (le_add_of_nonneg_right (by positivity))
  have hs : max |a*n| (largestTerm univ (fun i => -a*w i) x) ≤ t := by
    apply max_le
    · rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (by positivity)) (abs_nonneg _)
    apply largest_le ht
    intro i
    rw [abs_mul,abs_mul,abs_neg,mul_assoc]
    exact mul_le_mul_of_nonneg_left ((single_le_sum (f := fun j => |w j| * |x j|)
      (fun _ _ => by positivity) (mem_univ i)).trans
      (le_add_of_nonneg_left (abs_nonneg n))) (abs_nonneg a)
  have hm : max 1 (max |a*c| (max |a*n| (largestTerm univ (fun i => -a*w i) x))) ≤
      1 + |a*c| + t := by
    have hn := abs_nonneg (a*c)
    exact max_le (by linarith) (max_le (by linarith) (by linarith only [hs,hn]))
  change |f-a*c| ≤ A + 1/10^6*t
  unfold A
  linarith only [h,hm]

end Decoder

/-- At side zero the relative check reduces to its absolute tolerance.
At a general side the activity can enter the scale with either sign. -/
theorem linear_side {f s τ : ℝ} (hτ : 0 ≤ τ) (h1 : τ < 1)
    (check : |f-s| ≤ τ * max (max 1 |s|) |f|) :
    |f-s| ≤ if s = 0 then τ else τ * max 1 |s| / (1-τ) := by
  split
  · subst s
    rw [sub_zero]
    simp only [sub_zero,abs_zero,max_eq_left (zero_le_one' ℝ)] at check
    rcases le_total |f| 1 with h|h
    · rwa [max_eq_left h,mul_one] at check
    rw [max_eq_right h] at check
    exact False.elim ((mul_lt_of_lt_one_left (zero_lt_one.trans_le h) h1).not_ge check)
  · have h : max (max 1 |s|) |f| ≤ max 1 |s| + |f-s| := by
      exact max_le (le_add_of_nonneg_right (abs_nonneg _)) (by
        linarith only [abs_sub_abs_le_abs_sub f s,le_max_right (1:ℝ) |s|])
    rw [le_div_iff₀ (sub_pos.mpr h1)]
    linarith only [check,mul_le_mul_of_nonneg_left h hτ]

/-- The default SCIP decoder test uses the side even when the activity
has larger magnitude. Its activity error is still coefficient weighted. -/
theorem scip_decoder {B k : ℕ} {a n c f δ τ : ℝ} {w x b : I → ℝ}
    (ha : a ≠ 0) (small : charge B ≤ 1/1000) (hτ : 0 ≤ τ) (h1 : τ < 1)
    (hb : ∀ i, Bit (b i)) (hx : ∀ i, |x i-b i| ≤ δ)
    (ev : SumEval (3/2^42) 0 k (a*(n-value w x))
      (|a| * (|n| + ∑ i, |w i| * |x i|)) f) (count : k ≤ B)
    (check : |f-a*c| ≤ τ * max (max 1 |a*c|) |f|) :
    let A := if a*c = 0 then τ else τ * max 1 |a*c| / (1-τ)
    let S := |c| + ∑ i, |w i| * (1+δ)
    |n-(c+value w b)| ≤ (A/|a| + 2*charge B*S)/(1-charge B) + δ*(∑ i, |w i|) := by
  intro A S
  have hA : |f-a*c| ≤ A := linear_side hτ h1 check
  simpa only [zero_mul,add_zero] using
    checked_decoder (A := A) (τ := 0) le_rfl ha small (by linarith only [small])
      hb hx ev count (by simpa using hA)

/-- Exact unit numerator and absolute allowance, before outward rounding. -/
theorem unit_numerator {A m : ℝ} (ha : 0 ≤ A) (hs : A < 1) :
    log (1+A/max m (1-A)) ≤ -log (1-A) := by
  have hh := sub_pos.mpr hs
  have hd := le_max_right m (1-A)
  rw [← log_inv]
  apply log_le_log (add_pos_of_pos_of_nonneg zero_lt_one
    (div_nonneg ha (hh.le.trans hd)))
  apply le_trans (add_le_add_right (div_le_div_of_nonneg_left ha hh hd) _)
  rw [← one_div,add_div' _ _ _ hh.ne',div_le_div_iff_of_pos_right hh]
  linarith

/-- Positivity follows before the sign of a carrier is known. -/
theorem carrier_positive {P L M A β : ℝ} (hl : L ≤ P) (hb : 0 ≤ β) (hs : β < 1)
    (h : P-M ≤ A+β*(P+|M|)) (ht : A < (1-β)*L) :
    0 < M ∧ (1-β)*P ≤ (1+β)*M+A := by
  have hn := sub_pos.mpr ht
  have hm := implication_bound (a := 1) (b := 1) (y := M) zero_le_one zero_lt_one
    hl hb hs (A := A) (by simpa only [one_mul] using h)
  simp only [mul_one,ite_eq_left hn.le] at hm
  have hp := (div_pos hn (by linarith only [hb] : 0 < 1+β)).trans_le hm
  rw [abs_of_pos hp] at h
  exact ⟨hp,by linarith only [h]⟩

section Premises

open NumericalSafety

variable [DecidableEq I] {x : I → ℝ} {B k : ℕ} {f : ℝ}

def rowJacobian (S : Finset K) (m : K → Atom I) (d : Atom I) (x : I → ℝ) (j : I) :=
  deriv (fun t => (∑ k ∈ S, (m k).eval (Function.update x j t)) -
    d.eval (Function.update x j t)) (x j)

/-- The column scale is evaluated at the point used for the check.
This includes the tree, verifier and the two narrow matrix tests. -/
theorem discopt_premise (S : Finset K) (m : K → Atom I) (d : Atom I)
    {α : ℝ} (hα : 1 ≤ α) (hx : ∀ i, 0 < x i)
    (hm : ∀ j, ∀ i ∈ S, |(m i).power j| ≤ α) (hd : ∀ j, |d.power j| ≤ α)
    (small : charge B ≤ 1/1000) (count : k ≤ B) :
    let P := ∑ i ∈ S, (m i).eval x
    let M := d.eval x
    let J := rowJacobian S m d x
    let L := largestTerm univ J x
    let β := charge B + 0.000001*α
    SumEval (3/2^42) 0 k (P-M) (P+M) f →
    (f ≤ 0.0001 ∨ f ≤ 0.000001 * max 1 L ∨
      (Fintype.card I ≤ 1000 ∧
        f ≤ max (0.000001 + 0.000000001 * ∑ j, |J j*x j|) (2/2^52 * L))) →
    (1-β)*P ≤ (1+β)*M+0.0001 := by
  intro P M J L β ev check
  have hp (a : Atom I) : 0 ≤ a.eval x :=
    mul_nonneg a.pos.le (prod_nonneg fun i _ => rpow_nonneg (hx i).le _)
  have ht : 0 ≤ α*(P+M) := mul_nonneg (zero_le_one.trans hα)
    (add_nonneg (sum_nonneg fun i _ => hp _) (hp d))
  have hl : L ≤ α*(P+M) := largest_le ht (fun j => jacobian_column S m d hx j (hm j) (hd j))
  have hc : f ≤ 0.0001 + 0.000001*(α*(P+M)) := by
    rcases check with h|h|⟨hw,h⟩
    · linarith only [h,ht]
    · have hh : max 1 L ≤ 1 + α*(P+M) := max_le (by linarith) (by linarith)
      linarith only [hh,h]
    · have hh := (matrix_terms univ J x (by simpa using hw)).2
      change _ ≤ 0.000001 + 0.000001 * L at hh
      exact h.trans (max_le (by linarith only [hh,hl]) (by linarith only [hl,ht]))
  unfold β
  linarith only [hc,(abs_le.mp (source_error ev count small)).1]

/-- The term-scaled test on a rewritten premise uses a total instead of
a maximum. An equality pays for both directions with the same budget. -/
theorem factorable_premise (S : Finset K) (m : K → Atom I) (d : Atom I)
    {E : ℝ} (hx : ∀ i, 0 < x i) (hm : ∀ i ∈ S, ∑ j, |(m i).power j| ≤ E)
    (hd : ∑ j, |d.power j| ≤ E) (small : charge B ≤ 1/1000) (count : k ≤ B) :
    let P := ∑ i ∈ S, (m i).eval x
    let M := d.eval x
    let J := rowJacobian S m d x
    let T := 0.0001 + (0.000000002+1/2^51)*(∑ j, |J j*x j|)
    let β := charge B + (0.000000002+1/2^51)*E
    SumEval (3/2^42) 0 k (P-M) (P+M) f →
    (f ≤ T → (1-β)*P ≤ (1+β)*M+0.0001) ∧
    (|f| ≤ T → |P-M| ≤ 0.0001+β*(P+M)) := by
  intro P M J T β ev
  have ht : T ≤ 0.0001 + (0.000000002+1/2^51)*(E*(P+M)) :=
    add_le_add_right (mul_le_mul_of_nonneg_left (jacobian_total S m d hx hm hd)
      (by norm_num)) _
  have he := source_error ev count small
  unfold β
  constructor
  · intro h
    linarith only [ht,h,(abs_le.mp he).1]
  · intro h
    rw [abs_sub_comm] at he
    linarith only [ht,h,abs_sub_abs_le_abs_sub (P-M) f,he]

end Premises

section AddedRows

/-- A missing upper endpoint does not prevent bounding the logarithm
of a finite positive binary64 value. -/
theorem finite_log {x : ℝ} (hl : 1/2^1074 ≤ x) (hu : x ≤ 2^1024) : |log x| ≤ 745 := by
  have hx : 0 < x := lt_of_lt_of_le (by positivity) hl
  have h := log_le_log (by positivity) hl
  have k := log_le_log hx hu
  rw [log_div one_ne_zero (by positivity),log_one,log_pow] at h
  rw [log_pow] at k
  push_cast at h k
  exact abs_le.mpr ⟨by linarith only [h,log_two_lt_d9],by linarith only [k,log_two_lt_d9]⟩

/-- Each of the eight downward moves and the four library ulps can
cost two units at the enclosing scale W. -/
theorem log_completion {W e x : ℝ} (z : ℕ → ℝ)
    (lib : |z 0 - log x| ≤ 4*(2*e*W))
    (next : ∀ i < 8, |z (i+1) - z i| ≤ 2*e*W) :
    |z 8 - log x| ≤ 24*e*W := by
  have h (n : ℕ) (hn : n ≤ 8) : |z n - log x| ≤ (4+n)*(2*e*W) := by
    induction n with
    | zero => simpa using lib
    | succ n ih =>
      push_cast
      linarith only [abs_sub_le (z (n+1)) (z n) (log x),next n (by omega),ih (by omega)]
  simpa only [Nat.cast_ofNat,show (4+8)*(2*e*W) = 24*e*W by ring] using h 8 le_rfl

/-- Rounding the coefficients and completing the logarithms are
independent sources of error. The last premise gives room for the
absolute error in subnormal products and additions. -/
theorem affine_margin [DecidableEq I] {a c u v W : I → ℝ} {e η f : ℝ}
    (he : 0 ≤ e) (hs : e ≤ 1/24) (hη : 0 ≤ η)
    (hu : ∀ i, |u i| ≤ W i) (hv : ∀ i, |v i-u i| ≤ 24*e*W i)
    (dot : Direct (e/2) η (fun i => c i*v i) univ f) :
    let q := (Fintype.card I : ℝ)
    let M := ∑ i, |c i| * W i
    q*e < 1/2 → q*η ≤ e*M →
    |f-value a u| ≤ (∑ i, |c i-a i| * W i) + (32+4*q)*e*M := by
  intro q M hq hn
  have hW (i : I) := (abs_nonneg _).trans (hu i)
  have hM : 0 ≤ M := sum_nonneg fun i _ => mul_nonneg (abs_nonneg _) (hW i)
  have slope : |value c u - value a u| ≤ ∑ i, |c i-a i| * W i := by
    unfold value
    rw [← sum_sub_distrib]
    apply (abs_sum_le_sum_abs _ _).trans
    apply sum_le_sum
    intro i _
    rw [← sub_mul,abs_mul]
    exact mul_le_mul_of_nonneg_left (hu i) (abs_nonneg _)
  have logs : |value c v - value c u| ≤ 24*e*M := by
    apply (value_error c hv).trans
    unfold M
    rw [mul_sum]
    exact sum_le_sum fun _ _ => le_of_eq (mul_left_comm _ _ _)
  have mag : (∑ i, |c i*v i|) ≤ (1+24*e)*M := by
    unfold M
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    rw [abs_mul,mul_left_comm (1+24*e)]
    apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
    linarith only [abs_sub_abs_le_abs_sub (v i) (u i),hv i,hu i]
  obtain ⟨k,hk,ev⟩ := dot.operations
  have hq' : 0 ≤ q := by unfold q; positivity
  have eq : ((2*Fintype.card I:ℕ):ℝ)*(e/2) = q*e := by unfold q; push_cast; ring
  have heval := ev.error (q := 2*Fintype.card I) (by positivity) hη mag
    (by rw [card_univ] at hk; omega) (by rw [eq]; exact hq)
  rw [eq, Nat.cast_mul,Nat.cast_ofNat] at heval
  have hr : q*e/(1-q*e)*(1+24*e) ≤ 4*q*e := by
    rw [div_mul_eq_mul_div,div_le_iff₀ (by linarith only [hq])]
    have ht := mul_nonneg hq' he
    linarith only [mul_le_mul_of_nonneg_left hs ht,mul_le_mul_of_nonneg_left hq.le ht]
  change |f-value c v| ≤ q*e/(1-q*e)*((1+24*e)*M)+2*(2*q)*η at heval
  linarith only [heval, mul_le_mul_of_nonneg_right hr hM,hn,mul_nonneg he hM,
    abs_sub_le f (value c v) (value a u),abs_sub_le (value c v) (value c u) (value a u),
    logs,slope]

/-- Power-of-two normalization with a coefficient of magnitude at
least one leaves room for absolute errors in subnormal arithmetic. -/
theorem scaled_affine_margin [DecidableEq I] {a c u v W : I → ℝ} {f : ℝ}
    (hcard : Fintype.card I ≤ 4096) (hc : ∃ j, 1 ≤ |c j|) (hW : ∀ i, 1 ≤ W i)
    (hu : ∀ i, |u i| ≤ W i) (hv : ∀ i, |v i-u i| ≤ 24*(1/2^52)*W i)
    (dot : Direct ((1/2^52)/2) (1/2^1074) (fun i => c i*v i) univ f) :
    |f-value a u| ≤ (∑ i, |c i-a i| * W i) +
      (32+4*(Fintype.card I:ℝ))*(1/2^52)*(∑ i, |c i| * W i) := by
  obtain ⟨j,hj⟩ := hc
  have hm : 1 ≤ ∑ i, |c i| * W i := by
    apply le_trans _ (single_le_sum (f := fun i => |c i| * W i)
      (fun i _ => mul_nonneg (abs_nonneg _) (zero_le_one.trans (hW i))) (mem_univ j))
    exact one_le_mul_of_one_le_of_one_le hj (hW j)
  have hq : (Fintype.card I:ℝ) ≤ 4096 := by exact_mod_cast hcard
  apply affine_margin (by norm_num) (by norm_num) (by positivity) hu hv dot
  · linarith only [hq]
  calc
    _ ≤ (4096:ℝ)*(1/2^64) := by
      apply mul_le_mul hq _ (by positivity) (by norm_num)
      exact div_le_div_of_nonneg_left zero_le_one (by positivity)
        (pow_le_pow_right₀ (by norm_num) (by norm_num))
    _ ≤ _ := by linarith only [hm]

/-- The link subtracts κ in log coordinates, even when the physical
value is large. The final operation can use either a relative upper
bound or nearest rounding when the checked value is representable. -/
theorem link_margin {e x y u v g ι : ℝ} (he : 0 ≤ e) (hy : 0 < y) (hx : y ≤ x+ι)
    (hu : |u-log y| ≤ 24*e*745)
    (hv : |v-(u-32768*e)| ≤ 746*e)
    (hg : g ≤ (1+8*e)*exp v ∨ |g-exp v| ≤ |y-exp v|) :
    g ≤ x+ι := by
  apply le_trans _ hx
  have h : 8*e+v ≤ log y := by linarith only [he,(abs_le.mp hu).2,(abs_le.mp hv).2]
  rcases hg with hr|hr
  · apply le_trans hr
    calc
      _ ≤ exp (8*e) * exp v := mul_le_mul_of_nonneg_right
        (by linarith only [add_one_le_exp (8*e)]) (exp_pos _).le
      _ ≤ y := by rw [← exp_add]; exact (le_log_iff_exp_le hy).mp h
  · have hy' : exp v ≤ y := (le_log_iff_exp_le hy).mp (by linarith only [h,he])
    rw [abs_of_nonneg (sub_nonneg.mpr hy')] at hr
    linarith only [(abs_le.mp hr).2]

/-- The rounding of the subtraction in the link fits its remaining
allowance even at the largest finite logarithm. -/
theorem binary_link {x y u v g ι : ℝ} (hl : 1/2^1074 ≤ y) (hr : y ≤ 2^1024)
    (hx : y ≤ x+ι) (hu : |u-log y| ≤ 24*(1/2^52)*745)
    (sub : Rounded ((1/2^52)/2) (1/2^1074) (u-32768*(1/2^52)) v)
    (hg : g ≤ (1+8*(1/2^52))*exp v ∨ |g-exp v| ≤ |y-exp v|) :
    g ≤ x+ι := by
  have hy : 0 < y := lt_of_lt_of_le (by positivity) hl
  apply link_margin (by norm_num) hy hx hu _ hg
  have huv : |u-32768*(1/2^52)| ≤ 746 := by
    obtain ⟨ha,hb⟩ := abs_le.mp (finite_log hl hr)
    exact abs_le.mpr ⟨by linarith only [ha,(abs_le.mp hu).1],by linarith only [hb,(abs_le.mp hu).2]⟩
  apply sub.trans
  have he : (1:ℝ)/2^1074 ≤ 1/2^52 :=
    div_le_div_of_nonneg_left zero_le_one (by positivity)
      (pow_le_pow_right₀ (by norm_num) (by norm_num))
  exact (add_le_add (mul_le_mul_of_nonneg_left huv (by positivity)) he).trans (by norm_num)

end AddedRows
end Minlp.LogSpace
