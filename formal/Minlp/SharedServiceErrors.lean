module

public import Minlp.ProvenSharedServiceModels
public import Minlp.ProvenSharedServicePerspective
public import Minlp.SafetyAffine
public import Minlp.NumericalSafety
public import Minlp.FiniteLog

@[expose] public section

/-!
# Acceptance errors for station patterns

Supplement A, `shared-service-models`. Evaluate the affine objective before
cancellation. An absolute unit at each rounded node travels through all
outer scalar multiplications. The resulting error bound gives a finite
service box below the cutoff. Source rows use individual operation errors
and effective acceptance thresholds on that box.
-/

noncomputable section
namespace Minlp.StationPatterns.Paid

open Finset SafetyAffine
open scoped Classical

variable {V I J M : Type*} {u h : ℝ}

/-- The input vector, rounding count, real value, constant part of the
absolute bound, uncancelled weights and evaluated value of an affine
expression. A difference is a sum with an exact negation. Scalar products
and sums are rounded by applying the last constructor at the corresponding
node. This also permits an exact intermediate in a fused operation. -/
inductive Program (u h : ℝ) (x : V → ℝ) : ℕ → ℝ → ℝ → (V → ℝ) → ℝ → Prop
  | literal (c : ℝ) : Program u h x 0 c |c| 0 c
  | column (i : V) : Program u h x 0 (x i) 0 (Pi.single i 1) (x i)
  | scale {k a C A v} (c : ℝ) (p : Program u h x k a C A v) :
      Program u h x k (c*a) (|c| * C) (fun i => |c| * A i) (c*v)
  | plus {k l a b C D A B v w} (p : Program u h x k a C A v)
      (q : Program u h x l b D B w) :
      Program u h x (k+l) (a+b) (C+D) (A+B) (v+w)
  | round {k a C A v w} (p : Program u h x k a C A v) (op : Rounded u h v w) :
      Program u h x (k+1) a (C+1) A w

variable {x A : V → ℝ} {k n : ℕ} {a C v : ℝ}

theorem Program.nonneg (p : Program u h x k a C A v) : 0 ≤ C ∧ ∀ i, 0 ≤ A i := by
  induction p with
  | literal => exact ⟨abs_nonneg _, fun _ => le_rfl⟩
  | column i =>
    simp [Pi.single_apply]
    intro
    split <;> norm_num
  | scale c _ ih => exact ⟨mul_nonneg (abs_nonneg _) ih.1,
      fun i => mul_nonneg (abs_nonneg _) (ih.2 i)⟩
  | plus _ _ ih iq => exact ⟨add_nonneg ih.1 iq.1, fun i => add_nonneg (ih.2 i) (iq.2 i)⟩
  | round _ _ ih => exact ⟨add_nonneg ih.1 zero_le_one, ih.2⟩

variable [Fintype V]

private def size (x : V → ℝ) (C : ℝ) (A : V → ℝ) := C + ∑ i, A i * |x i|

private theorem Program.invariant (p : Program u h x k a C A v) (hu : 0 ≤ u)
    (hh : h ≤ u) (small : k*u < 1) :
    |a| ≤ size x C A ∧ (1-k*u)*|v-a| ≤ k*u*size x C A := by
  induction p with
  | literal c => simp [size]
  | column i => simp [size, Pi.single_apply, ite_mul]
  | @scale k a C A v c _ ih =>
    obtain ⟨ha, he⟩ := ih small
    have hm : size x (|c| * C) (fun i => |c| * A i) = |c| * size x C A := by
      simp only [size, mul_add, mul_sum, mul_assoc]
    rw [hm, abs_mul, ← mul_sub, abs_mul]
    exact ⟨mul_le_mul_of_nonneg_left ha (abs_nonneg _),
      by linarith only [mul_le_mul_of_nonneg_left he (abs_nonneg c)]⟩
  | @plus k l a b C D A B v w _ _ ih iq =>
    have hm : size x (C+D) (A+B) = size x C A + size x D B := by
      simp only [size, Pi.add_apply, add_mul, sum_add_distrib]
      ring
    rw [hm, Nat.cast_add, add_sub_add_comm]
    rw [Nat.cast_add] at small
    have hk := mul_nonneg (Nat.cast_nonneg k) hu
    have hl := mul_nonneg (Nat.cast_nonneg l) hu
    obtain ⟨ha, he⟩ := ih (by linarith only [small,hl])
    obtain ⟨hb, hf⟩ := iq (by linarith only [small,hk])
    refine ⟨(abs_add_le _ _).trans (add_le_add ha hb), ?_⟩
    have hsum := mul_le_mul_of_nonneg_left (abs_add_le (v-a) (w-b)) (sub_nonneg.mpr small.le)
    linarith only [he, hf, hsum, mul_nonneg hk (abs_nonneg (w-b)),
      mul_nonneg hl (abs_nonneg (v-a)), mul_nonneg hk ((abs_nonneg _).trans hb),
      mul_nonneg hl ((abs_nonneg _).trans ha)]
  | @round k a C A v w _ op ih =>
    rw [Nat.cast_succ] at small ⊢
    obtain ⟨ha, he⟩ := ih (by linarith only [small,hu])
    have hm : size x (C+1) A = size x C A + 1 := by unfold size; ring
    rw [hm]
    refine ⟨ha.trans (le_add_of_nonneg_right zero_le_one), ?_⟩
    have hv : |v| ≤ |v-a| + size x C A := by
      simpa only [sub_add_cancel] using
        (abs_add_le (v-a) a).trans (add_le_add le_rfl ha)
    have hw : |w-a| ≤ |v-a| + (u*(|v-a| + size x C A) + u) := by
      unfold Rounded at op
      linarith only [abs_sub_le w v a, op, hh, mul_le_mul_of_nonneg_left hv hu]
    have hx := (abs_nonneg _).trans ha
    have hmore : 0 ≤ ((k:ℝ)+1)*u*(u*(|v-a| + size x C A) + u) := by positivity
    linarith only [he, mul_le_mul_of_nonneg_left hw (sub_nonneg.mpr small.le),
      hmore, mul_nonneg (Nat.cast_nonneg k) hu]

/-- The unit allowances already absorb underflow when the absolute
operation error is at most the relative roundoff parameter. -/
theorem Program.error (p : Program u h x k a C A v) (hu : 0 ≤ u) (hh : h ≤ u)
    (count : k ≤ n) (small : n*u < 1) :
    |v-a| ≤ n*u/(1-n*u) * (C + ∑ i, A i * |x i|) := by
  have le := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr count : (k:ℝ) ≤ n) hu
  obtain ⟨ha, he⟩ := p.invariant hu hh (le.trans_lt small)
  change |v-a| ≤ n*u/(1-n*u) * size x C A
  rw [div_mul_eq_mul_div, le_div_iff₀ (sub_pos.mpr small), mul_comm |v-a|]
  exact (mul_le_mul_of_nonneg_right (sub_le_sub_left le _) (abs_nonneg _)).trans
    (he.trans (mul_le_mul_of_nonneg_right le ((abs_nonneg _).trans ha)))

private theorem moved_bit {x z δ : ℝ} (a : ℝ) (hz : z = 0 ∨ z = 1)
    (hx : |x-z| ≤ δ) : |x| ≤ 1+δ ∧ min 0 a - δ*|a| ≤ a*x := by
  have ht : |z| ≤ 1 ∧ min 0 a ≤ a*z := by
    rcases hz with rfl | rfl <;> simp
  have h : |x| ≤ |x-z| + |z| := by simpa using abs_add_le (x-z) z
  have m := mul_le_mul_of_nonneg_left hx (abs_nonneg a)
  rw [← abs_mul] at m
  constructor
  · linarith only [h,hx,ht.1]
  · linarith only [(abs_le.mp m).1,ht.2]

/-- With binary and service columns as the two input groups, the same
cutoff covers a point below it in either exact or evaluated objective.
The resulting box bounds each service value and the full accumulation
error. Any upper bound on the relative service error ratios may be used. -/
theorem objective_cutoff [Fintype J] {s F ℓ δs : J → ℝ} {b z : V → ℝ}
    {δ c₀ U η native : ℝ} {A : V ⊕ J → ℝ}
    (p : Program u h (Sum.elim x s) k
      (c₀ + (∑ j, F j * s j) + ∑ i, b i * x i) C A native)
    (hu : 0 ≤ u) (hh : 0 ≤ h) (ht : h ≤ u) (count : k ≤ n) (small : n*u < 1)
    (bit : ∀ i, z i = 0 ∨ z i = 1) (near : ∀ i, |x i - z i| ≤ δ)
    (floor : ∀ j, ℓ j - δs j ≤ s j) (rate : ∀ j, 0 < F j)
    (he : 0 ≤ η) (den : η < 1) (ratio : ∀ j, n*u/(1-n*u) * A (.inr j) ≤ η * F j)
    (below : native ≤ U ∨ c₀ + (∑ j, F j * s j) + (∑ i, b i * x i) ≤ U) :
    let γ := n*u/(1-n*u)
    let d := fun j => max (δs j - ℓ j) 0
    let B := ∑ i, (min 0 (b i) - δ*|b i|)
    let W := fun j => γ * A (.inr j)
    let C₀ := γ * (C + ∑ i, A (.inl i) * (1+δ)) + n*h
    let cost := C₀ + ∑ j, W j * d j
    let H := (U - c₀ + (∑ j, F j * d j) - B + cost)/(1-η)
    (∑ j, F j * max (s j) 0) ≤ H ∧
    (∀ j, -d j ≤ s j ∧ s j ≤ H/F j) ∧
    let charge := γ * (C + ∑ i, A i * |Sum.elim x s i|)
    |native - (c₀ + (∑ j, F j * s j) + ∑ i, b i * x i)| ≤ charge ∧
      charge ≤ cost + η * H := by
  intro γ d B W C₀ cost H
  have hg := div_nonneg (mul_nonneg (Nat.cast_nonneg n) hu) (sub_nonneg.mpr small.le)
  have ha := p.nonneg.2
  have hw (j : J) : 0 ≤ W j := mul_nonneg hg (ha _)
  have hd (j : J) : 0 ≤ d j := le_max_right _ _
  have hs (j : J) : -d j ≤ s j := by
    unfold d
    linarith only [floor j, le_max_left (δs j - ℓ j) (0 : ℝ)]
  have hb (i : V) := moved_bit (b i) (bit i) (near i)
  have hb' : B ≤ ∑ i, b i * x i := sum_le_sum fun i _ => (hb i).2
  have hbin := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left (hb i).1 (ha (.inl i))
  have charge : γ * (C + ∑ i, A i * |Sum.elim x s i|) ≤ C₀ + ∑ j, W j * |s j| := by
    rw [Fintype.sum_sum_type]
    simp only [Sum.elim_inl, Sum.elim_inr, W, mul_assoc, ← mul_sum]
    unfold C₀ γ
    linarith only [mul_le_mul_of_nonneg_left hbin hg,
      mul_nonneg (Nat.cast_nonneg n) hh]
  have err := (p.error hu ht count small).trans charge
  have low : c₀ + (∑ j, F j * s j) + B - (C₀ + ∑ j, W j * |s j|) ≤ U := by
    rcases below with below | below
    · linarith only [hb', below, (abs_le.mp err).1]
    · linarith only [hb', below, (abs_nonneg _).trans err]
  have box : (∑ j, F j * max (s j) 0) ≤ H :=
    cutoff_box F W s d c₀ B C₀ U η rate hw hs hd ratio den low
  refine ⟨box, fun j => ⟨hs j, ?_⟩, p.error hu ht count small, charge.trans ?_⟩
  · apply (le_max_left (s j) 0).trans
    rw [le_div_iff₀ (rate j), mul_comm]
    exact (single_le_sum (f := fun i => F i * max (s i) 0)
      (fun i _ => mul_nonneg (rate i).le (le_max_right _ _)) (mem_univ j)).trans box
  have aux (j : J) : W j * |s j| ≤ W j * d j + η * (F j * max (s j) 0) := by
    have hs' : |s j| ≤ d j + max (s j) 0 := by
      rw [abs_le]
      constructor <;> linarith only [hs j,hd j,le_max_left (s j) 0,le_max_right (s j) 0]
    refine (mul_le_mul_of_nonneg_left hs' (hw j)).trans ?_
    rw [mul_add, ← mul_assoc]
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (ratio j) (le_max_right _ _))
  have total := sum_le_sum (s := univ) fun j _ => aux j
  rw [sum_add_distrib, ← mul_sum] at total
  unfold cost
  linarith only [total, mul_le_mul_of_nonneg_left box he]

/-! ## Scaled row residuals -/

open ServiceHull.Arithmetic

/-- Real value, absolute magnitude bound, evaluated value and forward
error of a source expression. The reciprocal requires a strictly positive
gap between the magnitude floor and the operand error. -/
inductive RowEval (u h : ℝ) : ℝ → ℝ → ℝ → ℝ → Prop
  | input {x A : ℝ} (hx : |x| ≤ A) : RowEval u h x A x 0
  | neg {x A p e : ℝ} (left : RowEval u h x A p e) : RowEval u h (-x) A (-p) e
  | add {x y A B p q z e f : ℝ} (left : RowEval u h x A p e) (right : RowEval u h y B q f)
      (op : Rounded u h (p+q) z) :
      RowEval u h (x+y) (A+B) z (e + f + u*(A+B+e+f) + h)
  | mul {x y A B p q z e f : ℝ} (left : RowEval u h x A p e) (right : RowEval u h y B q f)
      (op : Rounded u h (p*q) z) :
      RowEval u h (x*y) (A*B) z (A*f + B*e + e*f + u*(A+e)*(B+f) + h)
  | inv {x A p z e l : ℝ} (left : RowEval u h x A p e) (low : l ≤ |x|)
      (safe : e < l) (op : Rounded u h p⁻¹ z) :
      RowEval u h x⁻¹ l⁻¹ z (e/(l*(l-e)) + u/(l-e) + h)

theorem RowEval.bound {x A p e : ℝ} (ev : RowEval u h x A p e) (hu : 0 ≤ u) :
    |x| ≤ A ∧ |p-x| ≤ e := by
  induction ev with
  | input hx => exact ⟨hx, by simp⟩
  | neg _ ih =>
    rw [abs_neg, neg_sub_neg, abs_sub_comm]
    exact ih
  | add _ _ op ih iq =>
    exact ⟨(abs_add_le _ _).trans (add_le_add ih.1 iq.1),
      add_error hu ih.1 iq.1 ih.2 iq.2 op⟩
  | mul _ _ op ih iq =>
    rw [abs_mul]
    exact ⟨mul_le_mul ih.1 iq.1 (abs_nonneg _) ((abs_nonneg _).trans ih.1),
      mul_error hu ih.1 iq.1 ih.2 iq.2 op⟩
  | inv _ low safe op ih =>
    rw [abs_inv]
    refine ⟨?_, reciprocal_error hu low ih.2 safe op⟩
    simpa only [one_div] using
      one_div_le_one_div_of_le (((abs_nonneg _).trans ih.2).trans_lt safe) low

/-- A single division needs no rounding of an intermediate reciprocal.
The same bound used for a separate reciprocal and product still applies. -/
theorem RowEval.div {x y A B p q z e f l : ℝ} (hu : 0 ≤ u) (hh : 0 ≤ h)
    (left : RowEval u h x A p e) (right : RowEval u h y B q f)
    (low : l ≤ |y|) (safe : f < l) (op : Rounded u h (p/q) z) :
    let r := f/(l*(l-f)) + u/(l-f) + h
    RowEval u h (x/y) (A*l⁻¹) z (A*r + l⁻¹*e + e*r + u*(A+e)*(l⁻¹+r) + h) := by
  have exactInv : Rounded u h q⁻¹ q⁻¹ := by
    rw [Rounded, sub_self, abs_zero]
    positivity
  rw [div_eq_mul_inv p q] at op
  rw [div_eq_mul_inv x y]
  exact left.mul (right.inv low safe exactInv) op

/-- The computed residual of a positively scaled row is below its
effective tolerance. The last comparison permits outward rounding. -/
def CheckedRow (u h r ε : ℝ) : Prop :=
  ∃ q B z e τ : ℝ, 0 < q ∧ RowEval u h (q*r) B z e ∧ 0 ≤ τ ∧ z ≤ τ ∧ (τ+e)/q ≤ ε

theorem CheckedRow.bound {r ε : ℝ} (row : CheckedRow u h r ε) (hu : 0 ≤ u) :
    0 ≤ ε ∧ r ≤ ε := by
  obtain ⟨q,B,z,e,τ,hq,op,ht,hz,he⟩ := row
  have err := (op.bound hu).2
  have check := NumericalSafety.absolute_allowance (b := 0) err (by simpa using hz : z-0 ≤ τ)
  exact ⟨(div_nonneg (add_nonneg ht ((abs_nonneg _).trans err)) hq.le).trans he,
    (le_div_iff₀ hq).mpr (by linarith only [check]) |>.trans he⟩

/-! ## Capacity and load allowances -/

open ConditionalService

/-- The dependence on the selector disappears for the two plain rows. -/
def selectorBound (form : Form) (α c S T : ℝ) : ℝ :=
  match form with
  | .ratio | .plain => 0
  | .switched => α*S
  | .perspective => c*T + α*S

/-- The polynomial residual after clipping both continuous variables
and projecting the selector to one. Here S and T bound absolute inputs. -/
def projectedError (form : Form) (α c S T δs δt δy ε : ℝ) : ℝ :=
  max (ε + ((T+α)*δs + (S+c)*δt + selectorBound form α c S T * δy)) 0

variable {α c s t y S T δs δt δy ε : ℝ}

private theorem clipped_polynomial {form : Form} (hform : form ≠ .ratio)
    (ha : 0 < α) (hc : 0 < c) (bs : |s| ≤ S) (bt : |t| ≤ T)
    (hs0 : 0 ≤ δs) (ht0 : 0 ≤ δt) (hs : -δs ≤ s) (ht : -δt ≤ t)
    (hy : |y-1| ≤ δy) (row : source form α c s t y ≤ ε) :
    (max s 0 + c)*max t 0 - α*max s 0 ≤ projectedError form α c S T δs δt δy ε := by
  have hd : clearing form c s = 1 := by cases form <;> first | rfl | contradiction
  have proj := project_active form zero_lt_one (by rw [hd]; exact zero_lt_one)
    hs0 ht0 hs ht hy (by simpa using row : 1 * source form α c s t y ≤ ε)
  rw [hd, one_mul, one_mul, one_mul] at proj
  have at' : |max t 0| ≤ T := by
    rw [abs_of_nonneg (le_max_right _ _)]
    exact max_le ((le_abs_self _).trans bt) ((abs_nonneg _).trans bt)
  have ht' : |max t 0 - α| ≤ T + α := by
    simpa only [abs_of_pos ha] using
      (abs_sub _ _).trans (add_le_add at' (le_refl |α|))
  have hs' : |s + c| ≤ S + c := by
    simpa only [abs_of_pos hc] using
      (abs_add_le _ _).trans (add_le_add bs (le_refl |c|))
  have hα : |α*s| ≤ α*S := by
    rw [abs_mul, abs_of_pos ha]
    exact mul_le_mul_of_nonneg_left bs ha.le
  have hsel : |selectorSlope form α c s t| ≤ selectorBound form α c S T := by
    cases form with
    | ratio | plain => simp [selectorSlope, selectorBound]
    | switched => simpa [selectorSlope, selectorBound] using hα
    | perspective =>
      have hct : |c*t| ≤ c*T := by
        rw [abs_mul, abs_of_pos hc]
        exact mul_le_mul_of_nonneg_left bt hc.le
      exact (abs_sub _ _).trans (add_le_add hct hα)
  exact proj.trans ((add_le_add le_rfl (add_le_add
    (add_le_add (mul_le_mul_of_nonneg_right ht' hs0) (mul_le_mul_of_nonneg_right hs' ht0))
    (mul_le_mul_of_nonneg_right hsel ((abs_nonneg _).trans hy)))).trans (le_max_left _ _))

/-- The direct rational estimate needs no factor depending on the
largest service. At negative service the fraction is nonpositive. -/
theorem direct_ratio (ha : 0 < α) (hc : 0 < c) (hd : 0 < c+s)
    (he : 0 ≤ ε) (row : t - α*s/(c+s) ≤ ε) :
    max t 0 ≤ α * max s 0 / (c + max s 0) + ε := by
  refine max_le ?_ (by positivity)
  rcases le_total 0 s with hs | hs
  · rw [max_eq_left hs]
    linarith only [row]
  rw [max_eq_right hs, mul_zero, zero_div, zero_add]
  linarith only [row, div_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonneg_of_nonpos ha.le hs) hd.le]

/-- The direct bounds use the actual rational residual or the positive
denominator of the fully conditional expression. The cleared polynomial
estimate also works when the latter denominator cannot be certified. -/
def utilizationError (form : Form) (α c S T δs δt δy ε : ℝ) : ℝ :=
  if form = .ratio then ε
  else if form = .perspective ∧ 0 < c*(1-δy)-δs then
    α*δy + ε/(c*(1-δy)-δs)
  else projectedError form α c S T δs δt δy ε / c

/-- A checked capacity expression and a load inequality imply the
service estimate for every encoding, including the zero-load band. -/
theorem accepted_service {form : Form} {K D ρ ℓ : ℝ}
    (hu : 0 ≤ u) (ha : 0 < α) (hc : 0 < c) (hk : 0 < K)
    (bs : |s| ≤ S) (bt : |t| ≤ T) (hs0 : 0 ≤ δs) (ht0 : 0 ≤ δt)
    (hl : 0 ≤ ℓ) (hs : ℓ-δs ≤ s) (ht : -δt ≤ t) (hy : |y-1| ≤ δy)
    (hd : form = .ratio → 0 < c+s)
    (row : CheckedRow u h (source form α c s t y) ε)
    (supply : D ≤ K * max t 0 + ρ) :
    let R := ρ + K * utilizationError form α c S T δs δt δy ε
    load D R < K*α ∧ minorant (K*α) c ℓ δs R D ≤ service (K*α) c ℓ δs D R ∧
      service (K*α) c ℓ δs D R ≤ s := by
  intro R
  apply service_bound (mul_pos hk ha) hc hl hs0 hs
  obtain ⟨he,hr⟩ := row.bound hu
  have hs' : -δs ≤ s := by linarith only [hl,hs]
  unfold R utilizationError
  split
  next hf =>
    apply direct_load hk supply
    exact direct_ratio ha hc (hd hf) he (by simpa [hf,source] using hr)
  next hf =>
    split
    next hp =>
      apply direct_load hk supply
      exact conditional ha hc he hs0 hs' hy hp.2 (by simpa [hp.1,source] using hr)
    next =>
      rw [← mul_div_assoc]
      exact projected_load hk hc (le_max_right _ _) supply
        (clipped_polynomial hf ha hc bs bt hs0 ht0 hs' ht hy hr)

/-! ## Rounded patterns -/

/-- The actual link coefficient need not equal the effective upper bound
in the exact pattern problem. The latter may include a column bound. -/
structure Allowances (I M : Type*) where
  link : M → ℝ
  link_nonneg : ∀ k, 0 ≤ link k
  assignment : I → ℝ
  selector : M → ℝ
  service : ℝ
  utilization : M → ℝ
  loadRow : ℝ
  linkRow : M → ℝ
  capacityRow : M → ℝ
  serviceBox : ℝ
  utilizationBox : M → ℝ

structure Reading (I M : Type*) where
  z : I → ℝ
  y : M → ℝ
  t : M → ℝ
  s : ℝ

def assigned (p : Pattern I M) (i : I) : ℝ := if i ∈ p.1 then 1 else 0
def selected (m : Option M) (k : M) : ℝ := if m = some k then 1 else 0

variable [Fintype M]

/-- The rounded packing need not be assumed. Its uncertainty has to be
strictly less than one selector unit. -/
theorem rounded_mode {y b δ : M → ℝ} (hu : 0 ≤ u)
    (bit : ∀ k, b k = 0 ∨ b k = 1) (near : ∀ k, |y k-b k| ≤ δ k)
    (row : CheckedRow u h ((∑ k, y k)-1) ε) (budget : ε + ∑ k, δ k < 1) :
    ∃ m : Option M, b = selected m := by
  have total := sum_le_sum (s := univ) fun k _ => (abs_le.mp (near k)).1
  rw [sum_neg_distrib, sum_sub_distrib] at total
  have bound : ∑ k, b k < 2 := by linarith only [total,(row.bound hu).2,budget]
  rcases one_or_none bit bound with h0 | ⟨k,hk⟩
  · exact ⟨none, by ext i; simp [selected,h0]⟩
  · exact ⟨some k, by ext i; simp [selected,hk,Pi.single_apply,eq_comm]⟩

variable [Fintype I]

/-- An arbitrary binary assignment and the rounded packing give one
station pattern. No test of the exact capacity at that pattern is used. -/
theorem rounded_pattern {y b δ : M → ℝ} {z : I → ℝ} (hu : 0 ≤ u)
    (bits : ∀ i, z i = 0 ∨ z i = 1) (modes : ∀ k, b k = 0 ∨ b k = 1)
    (near : ∀ k, |y k-b k| ≤ δ k) (row : CheckedRow u h ((∑ k, y k)-1) ε)
    (budget : ε + ∑ k, δ k < 1) :
    ∃ p : Pattern I M, z = assigned p ∧ b = selected p.2 := by
  obtain ⟨m,hm⟩ := rounded_mode hu modes near row budget
  refine ⟨(univ.filter (fun i => z i = 1),m), funext fun i => ?_, hm⟩
  rcases bits i with hi | hi <;> simp [assigned,hi]

/-- Station observations on one accepted realization. Only an inactive
mode needs its off link, and only an active mode needs its capacity law. -/
structure StationChecks (u h : ℝ) (j : Station I M) (b : Allowances I M)
    (r : Reading I M) (p : Pattern I M) : Prop where
  items : ∀ i, |r.z i - assigned p i| ≤ b.assignment i
  modes : ∀ k, |r.y k - selected p.2 k| ≤ b.selector k
  load : CheckedRow u h ((∑ i, j.d i * r.z i) - ∑ k, (j.mode k).K * r.t k) b.loadRow
  links : ∀ k, p.2 ≠ some k → CheckedRow u h (r.t k - b.link k * r.y k) (b.linkRow k)
  floor : j.ℓ - b.service ≤ r.s
  service_nonneg : 0 ≤ b.service
  box : |r.s| ≤ b.serviceBox
  active : ∀ k, p.2 = some k →
    let m := j.mode k
    0 ≤ b.utilization k ∧ -b.utilization k ≤ r.t k ∧ |r.t k| ≤ b.utilizationBox k ∧
    (m.form = .ratio → 0 < m.c + r.s) ∧
    CheckedRow u h (source m.form m.α m.c r.s (r.t k) (r.y k)) (b.capacityRow k)

def slack (j : Station I M) (b : Allowances I M) (m : Option M) :=
  b.loadRow + (∑ i, j.d i * b.assignment i) +
    ∑ k, if m = some k then 0 else (j.mode k).K * (b.link k * b.selector k + b.linkRow k)

variable {j : Station I M} {b : Allowances I M} {r : Reading I M} {p : Pattern I M}

omit [Fintype M] in
private theorem item_move (a : I → ℝ) (h : ∀ i, |r.z i - assigned p i| ≤ b.assignment i) :
    (∑ i ∈ p.1, a i) - (∑ i, |a i| * b.assignment i) ≤ ∑ i, a i * r.z i := by
  have hr := (abs_le.mp (FiniteLog.value_error a h)).1
  simp only [FiniteLog.value, assigned, mul_ite, mul_one, mul_zero, ← sum_filter,
    filter_mem_eq_inter, univ_inter] at hr
  linarith only [hr]

/-- The assignment error and every inactive mode contribute to the
allowance, including all modes when the rounded station is closed. -/
theorem StationChecks.supply (check : StationChecks u h j b r p) (hu : 0 ≤ u) :
    j.load p.1 ≤ p.2.elim 0 (fun k => (j.mode k).K * max (r.t k) 0) + slack j b p.2 := by
  have term (k : M) : (j.mode k).K * r.t k ≤
      (if p.2 = some k then (j.mode k).K * max (r.t k) 0 else 0) +
      (if p.2 = some k then 0 else (j.mode k).K * (b.link k * b.selector k + b.linkRow k)) := by
    by_cases hk : p.2 = some k
    · simp only [hk, ite_true, add_zero]
      exact mul_le_mul_of_nonneg_left (le_max_left _ _) (j.mode k).Kpos.le
    simp only [ite_eq_right hk, zero_add]
    have hy : |r.y k| ≤ b.selector k := by
      simpa only [selected, ite_eq_right hk, sub_zero] using check.modes k
    apply mul_le_mul_of_nonneg_left _ (j.mode k).Kpos.le
    linarith only [((check.links k hk).bound hu).2,
      mul_le_mul_of_nonneg_left ((le_abs_self _).trans hy) (b.link_nonneg k)]
  have total := sum_le_sum (s := univ) fun k _ => term k
  have active : (∑ k, if p.2 = some k then (j.mode k).K * max (r.t k) 0 else 0) =
      p.2.elim 0 (fun k => (j.mode k).K * max (r.t k) 0) := by
    cases p.2 <;> simp
  rw [sum_add_distrib,active] at total
  have hd := item_move j.d check.items
  simp only [abs_of_pos (j.dpos _)] at hd
  unfold Station.load slack
  linarith only [hd,total,(check.load.bound hu).2]

def rawFee (j : Station I M) (r : Reading I M) :=
  (∑ i, j.a i * r.z i) + ∑ k, (j.mode k).b * r.y k

def fee (j : Station I M) (p : Pattern I M) :=
  (∑ i ∈ p.1, j.a i) + p.2.elim 0 (fun k => (j.mode k).b)

def feeError (j : Station I M) (b : Allowances I M) :=
  (∑ i, |j.a i| * b.assignment i) + ∑ k, |(j.mode k).b| * b.selector k

/-- Fees may have either sign, including those of empty open patterns. -/
theorem StationChecks.fee_bound (check : StationChecks u h j b r p) :
    fee j p - feeError j b ≤ rawFee j r := by
  have hsel := (abs_le.mp (FiniteLog.value_error (fun k => (j.mode k).b) check.modes)).1
  have he : FiniteLog.value (fun k => (j.mode k).b) (selected p.2) =
      p.2.elim 0 (fun k => (j.mode k).b) := by
    cases p.2 <;> simp [FiniteLog.value,selected,mul_ite]
  rw [he] at hsel
  unfold FiniteLog.value at hsel
  unfold fee feeError rawFee
  linarith only [hsel, item_move j.a check.items]

def loadError (j : Station I M) (b : Allowances I M) (k : M) :=
  let m := j.mode k
  slack j b (some k) + m.K * utilizationError m.form m.α m.c
    b.serviceBox (b.utilizationBox k) b.service (b.utilization k) (b.selector k) (b.capacityRow k)

/-- The relaxed pattern test drops the optional upper bounds. -/
def qualifies (j : Station I M) (b : Allowances I M) (p : Pattern I M) : Prop :=
  match p.2 with
  | none => j.load p.1 ≤ slack j b none
  | some k => load (j.load p.1) (loadError j b k) < (j.mode k).K * (j.mode k).α

def pricedService (j : Station I M) (b : Allowances I M) (p : Pattern I M) :=
  match p.2 with
  | none => j.ℓ - b.service
  | some k =>
    let m := j.mode k
    minorant (m.K*m.α) m.c j.ℓ b.service (loadError j b k) (j.load p.1)

/-- Every accepted station gives a pattern in the relaxed pricing domain.
This includes closed stations whose rounded assignment is nonempty. -/
theorem StationChecks.relaxed (check : StationChecks u h j b r p) (hu : 0 ≤ u) :
    qualifies j b p ∧ pricedService j b p ≤ r.s := by
  obtain ⟨S,_ | k⟩ := p
  · exact ⟨by simpa [qualifies] using check.supply hu, check.floor⟩
  obtain ⟨hn,ht,bt,hd,hr⟩ := check.active k rfl
  have hy : |r.y k - 1| ≤ b.selector k := by simpa [selected] using check.modes k
  obtain ⟨pole,minor,lower⟩ := accepted_service hu (j.mode k).apos (j.mode k).cpos
    (j.mode k).Kpos check.box bt check.service_nonneg hn j.lower check.floor ht hy hd hr
    (check.supply hu)
  exact ⟨pole,minor.trans lower⟩

variable [Fintype J]

/-- The objective has no utilization columns. -/
def inputs (r : J → Reading I M) : (J × (I ⊕ M)) ⊕ J → ℝ :=
  Sum.elim (fun p => Sum.elim (r p.1).z (r p.1).y p.2) (fun j => (r j).s)

/-- Regroup the station costs into separate binary and service sums for
the cutoff calculation. This only changes the exact value expression in
the program relation, never the order in which operations were rounded. -/
theorem split_objective (q : J → Station I M) (r : J → Reading I M) (c₀ : ℝ) :
    c₀ + (∑ j, (rawFee (q j) (r j) + (q j).F * (r j).s)) =
    c₀ + (∑ j, (q j).F * (r j).s) +
      ∑ i : J × (I ⊕ M), Sum.elim (q i.1).a (fun k => ((q i.1).mode k).b) i.2 *
        inputs r (.inl i) := by
  simp only [Fintype.sum_prod_type, Fintype.sum_sum_type, inputs, Sum.elim_inl,
    Sum.elim_inr, rawFee, sum_add_distrib]
  ring

/-- The effective checks on either side of an assignment row, the station
expressions and the affine objective suffice to publish the clipped
Lagrangian bound. The pricing premise refers to all qualifying patterns,
independently of which ones arose at the accepted point. -/
theorem checked_publication (q : J → Station I M) (b : J → Allowances I M)
    (r : J → Reading I M) (p : Choice I M J) (π : I → ℝ) (μ : J → ℝ)
    (c₀ U native ω₀ : ℝ) {A : (J × (I ⊕ M)) ⊕ J → ℝ}
    (hu : 0 ≤ u) (hh : h ≤ u) (count : k ≤ n) (small : n*u < 1)
    (stations : native < U → ∀ j, StationChecks u h (q j) (b j) (r j) (p j))
    (items : native < U → ∀ i, ∃ τ : ℝ,
      CheckedRow u h ((∑ j, (r j).z i) - 1) τ ∧
      CheckedRow u h (1 - ∑ j, (r j).z i) τ ∧ τ + (∑ j, (b j).assignment i) < 1)
    (obj : native < U → Program u h (inputs r) k
      (c₀ + ∑ j, (rawFee (q j) (r j) + (q j).F * (r j).s)) C A native)
    (budget : native < U → n*u/(1-n*u) * (C + ∑ i, A i * |inputs r i|) ≤ ω₀)
    (prices : ∀ j w, qualifies (q j) (b j) w →
      μ j ≤ fee (q j) w + (q j).F * pricedService (q j) (b j) w -
        feeError (q j) (b j) - ∑ i ∈ w.1, π i) :
    min (bound (c₀ - ω₀) π μ) U ≤ native := by
  refine publish c₀ U native ω₀ π μ (fun j => (p j).1)
    (fun j => fee (q j) (p j)) (fun j => rawFee (q j) (r j))
    (fun j => (q j).F) (fun j => feeError (q j) (b j))
    (fun j => pricedService (q j) (b j) (p j)) (fun j => (r j).s)
    (fun j => (q j).rate) ?_ (fun low j => (stations low j).fee_bound)
    (fun low j => ((stations low j).relaxed hu).2) ?_
    (fun low j => prices j _ ((stations low j).relaxed hu).1)
  · intro low i
    obtain ⟨τ,up,dn,margin⟩ := items low i
    have bits (j : J) : assigned (p j) i = 0 ∨ assigned (p j) i = 1 := by
      unfold assigned
      split <;> simp
    have rows : |(∑ j, (r j).z i) - 1| ≤ τ := abs_le.mpr
      ⟨by linarith only [(dn.bound hu).2], (up.bound hu).2⟩
    simpa [assigned] using rounded_assignment _ _ _ τ bits
      (fun j => (stations low j).items i) rows margin
  · intro low
    have err := ((obj low).error hu hh count small).trans (budget low)
    linarith only [(abs_le.mp err).1]

/-- Transfer a published objective lower bound to its final stored row
on a certified box. The row evaluation includes the subtraction of the
stored side. The reserve uses the actual side after conversion. -/
theorem stored_floor {a stored X : V → ℝ} {L c₀ native q side B computed e : ℝ}
    (hu : 0 ≤ u) (hh : h ≤ u) (count : k ≤ n) (small : n*u < 1)
    (obj : Program u h x k (c₀ + FiniteLog.value a x) C A native)
    (lower : L ≤ native) (hq : 0 < q) (box : ∀ i, |x i| ≤ X i)
    (row : RowEval u h (FiniteLog.value stored x - side) B computed e)
    (reserve : side + e ≤
      q * (L - c₀ - n*u/(1-n*u) * (C + ∑ i, A i * X i)) -
        ∑ i, |stored i - q*a i| * X i) :
    0 ≤ computed := by
  have hγ := div_nonneg (mul_nonneg (Nat.cast_nonneg n) hu) (sub_nonneg.mpr small.le)
  have mag := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left (box i) (obj.nonneg.2 i)
  have err := (obj.error hu hh count small).trans
    (mul_le_mul_of_nonneg_left (add_le_add le_rfl mag) hγ)
  have exactLower :
      L - c₀ - n*u/(1-n*u) * (C + ∑ i, A i * X i) ≤ FiniteLog.value a x := by
    linarith only [lower, (abs_le.mp err).2]
  have kept := (FiniteLog.stored_row (a := a) (A := stored) box hq ⟨exactLower, le_rfl⟩).1
  linarith only [reserve, kept, (abs_le.mp (row.bound hu).2).1]

end Minlp.StationPatterns.Paid
