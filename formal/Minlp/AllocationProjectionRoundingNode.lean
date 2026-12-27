module

public import Minlp.AllocationProjectionRounding
public import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# Error bounds for the two opening-node prices

An evaluation specifies only the local rounding inequalities at reads,
additions, differences, multiplications and divisions. The inputs are the
squared demands, aggregate arc weights, opening fees and the constant.
Every sum may use its own binary parenthesization. A second evaluation
computes the sum of magnitudes, including every individual saving before
clipping. These two evaluations need not make the same rounding choices.
-/

noncomputable section
namespace Minlp.AllocationProjection.Rounding
open Finset SafetyAffine

variable {F J : Type*} [DecidableEq F] [DecidableEq J] [Fintype J]
variable {u x y z : ℝ} {n : ℕ} {P : Opening ℝ F J} {O R : Finset F}

/-- Four final sums can be combined in any order, paying at most
three more rounding factors for each individual term. -/
def combine (u : ℝ) (a b c d : ℝ → Prop) := Sum u ![a,b,c,d] univ

private theorem combine_bound {a b c d : ℝ → Prop} {v₁ v₂ v₃ v₄ m₁ m₂ m₃ m₄ : ℝ}
    (h : Unit u) (s : combine u a b c d x)
    (ha : ∀ z, a z → Bound u n v₁ m₁ z) (hb : ∀ z, b z → Bound u n v₂ m₂ z)
    (hc : ∀ z, c z → Bound u n v₃ m₃ z) (hd : ∀ z, d z → Bound u n v₄ m₄ z) :
    Bound u (n+3) (v₁+v₂+v₃+v₄) (m₁+m₂+m₃+m₄) x := by
  have result := Sum.signed (f := ![v₁,v₂,v₃,v₄]) (m := ![m₁,m₂,m₃,m₄]) (k := n) s h
    (by
      intro i _
      fin_cases i
      · exact ha
      · exact hb
      · exact hc
      · exact hd)
  simpa [Fin.sum_univ_four,add_assoc] using result

/-- Inputs for the signed sum and its magnitude. Free fees in the
coarse bound are clipped only in the signed calculation. -/
def scalar (u : ℝ) (mag clip : Bool) (v x : ℝ) :=
  ∃ y, Rounded u 0 v y ∧ x = if mag then |y| else if clip then min 0 y else y

def amount (mag clip : Bool) (v : ℝ) :=
  if mag then |v| else if clip then min 0 v else v

private theorem scalar_bound (h : Unit u) {mag clip : Bool} {v : ℝ}
    (s : scalar u mag clip v x) : Bound u 1 (amount mag clip v) |v| x := by
  obtain ⟨y,op,rfl⟩ := s
  have a := Bound.input h op
  cases mag
  · cases clip
    · exact a
    · exact a.clip h
  · exact a.abs h

omit [DecidableEq J] [Fintype J] in
private theorem fees_bound (h : Unit u) {mag clip : Bool}
    (s : Sum u (fun i => scalar u mag clip (P.fee i)) O x) :
    Bound u (1+(O.card-1)) (∑ i ∈ O, amount mag clip (P.fee i)) (∑ i ∈ O, |P.fee i|) x :=
  s.signed h fun _ _ _ op => scalar_bound h op

def denominator (u : ℝ) (P : Opening ℝ F J) (O : Finset F) (j : J) :=
  Sum u (fun i => Rounded u 0 (P.w j i)) O

def reciprocal (u : ℝ) (P : Opening ℝ F J) (O : Finset F) (j : J) (x : ℝ) :=
  ∃ d s, Rounded u 0 ((P.demand j)^2) d ∧ denominator u P O j s ∧
    Rounded u 0 (d/s) x

/-- A single marginal term. Reusing the rounded denominator s in both
factors is allowed. Its error enters the bound twice. -/
def saving (u : ℝ) (P : Opening ℝ F J) (O : Finset F) (i : F) (j : J) (x : ℝ) :=
  ∃ d w s t a b, Rounded u 0 ((P.demand j)^2) d ∧ Rounded u 0 (P.w j i) w ∧
    denominator u P O j s ∧ Rounded u 0 (s+w) t ∧
    Rounded u 0 (d*w) a ∧ Rounded u 0 (s*t) b ∧ Rounded u 0 (a/b) x

omit [Fintype J] [DecidableEq J] [DecidableEq F] in
private theorem open_pos {j : J} (hc : 0 < P.den O j) : 0 < O.card := by
  by_contra! zero
  have : O = ∅ := card_eq_zero.mp (Nat.eq_zero_of_le_zero zero)
  simp [this,Opening.den] at hc

omit [Fintype J] [DecidableEq J] in
theorem denominator_bound (h : Unit u) {j : J} (hc : 0 < P.den O j)
    (s : denominator u P O j x) : Ratio u O.card (P.den O j) x := by
  have pos := open_pos hc
  have a := Sum.positive (k := 1) (f := P.w j) s h
    (fun i _ _ op => Ratio.input h (P.nonneg j i) op)
  exact a.mono h (by omega)

omit [Fintype J] [DecidableEq J] in
theorem reciprocal_bound (h : Unit u) {j : J} (hc : 0 < P.den O j)
    (s : reciprocal u P O j x) : Ratio u (O.card+2) ((P.demand j)^2/P.den O j) x := by
  obtain ⟨d,v,hd,hv,op⟩ := s
  have a := Ratio.input h (sq_nonneg _) hd
  have b := (denominator_bound h hc hv).inv h hc
  rw [div_eq_mul_inv] at op ⊢
  exact ((a.mul b h).round h op).mono h (by omega)

omit [Fintype J] [DecidableEq J] in
theorem saving_bound (h : Unit u) {j : J} {i : F} (hc : 0 < P.den O j)
    (s : saving u P O i j x) :
    Ratio u (2*O.card+6) ((P.demand j)^2*P.w j i/(P.den O j*(P.den O j+P.w j i))) x := by
  obtain ⟨d,w,v,t,a,b,hd,hw,hv,ht,ha,hb,op⟩ := s
  have pos := open_pos hc
  have rd := Ratio.input h (sq_nonneg _) hd
  have rw' := Ratio.input h (P.nonneg j i) hw
  have rv := denominator_bound h hc hv
  have rt := (rv.add (rw'.mono h pos)).round h ht
  have num := (rd.mul rw' h).round h ha
  have den := (rv.mul rt h).round h hb
  have nz := mul_pos hc (add_pos_of_pos_of_nonneg hc (P.nonneg j i))
  rw [div_eq_mul_inv] at op ⊢
  exact ((num.mul (den.inv h nz) h).round h op).mono h (by omega)

def base (P : Opening ℝ F J) (O : Finset F) := ∑ j, (P.demand j)^2/P.den O j

private theorem base_bound (h : Unit u) (hc : P.covered O)
    (s : Sum u (reciprocal u P O) univ x) :
    Bound u (O.card+2+(Fintype.card J-1)) (base P O) (base P O) x := by
  have b := s.positive (f := fun j => (P.demand j)^2/P.den O j) h
    (fun j _ _ op => reciprocal_bound h (hc j) op)
  rw [card_univ] at b
  exact b.signed h

private theorem delta_bound (h : Unit u) {i : F} (hc : P.covered O)
    (s : Sum u (saving u P O i) univ x) :
    Bound u (2*O.card+6+(Fintype.card J-1)) (P.delta O i) (P.delta O i) x := by
  have b := s.positive (f := fun j => (P.demand j)^2*P.w j i/(P.den O j*(P.den O j+P.w j i)))
    h (fun j _ _ op => saving_bound h (hc j) op)
  rw [card_univ] at b
  exact b.signed h

def freeTerm (u : ℝ) (mag : Bool) (P : Opening ℝ F J) (O : Finset F) (i : F) (x : ℝ) :=
  ∃ f d z, Rounded u 0 (P.fee i) f ∧ Sum u (saving u P O i) univ d ∧
    Rounded u 0 (if mag then |f|+d else f-d) z ∧ x = if mag then z else min 0 z

def freeValue (mag : Bool) (P : Opening ℝ F J) (O : Finset F) (i : F) :=
  if mag then |P.fee i|+P.delta O i else min 0 (P.fee i-P.delta O i)

private theorem free_bound (h : Unit u) {mag : Bool} {i : F} (hc : P.covered O)
    (s : freeTerm u mag P O i x) :
    Bound u (2*O.card+6+(Fintype.card J-1)+1) (freeValue mag P O i)
      (|P.fee i|+P.delta O i) x := by
  obtain ⟨f,d,t,hf,hd,op,rfl⟩ := s
  have fee := (Bound.input h hf).mono h
    (show 1 ≤ 2*O.card+6+(Fintype.card J-1) by omega)
  have saving := delta_bound h hc hd
  cases mag
  · rw [sub_eq_add_neg] at op
    unfold freeValue
    simp only [Bool.false_eq_true,ite_false,sub_eq_add_neg]
    exact ((fee.add (saving.neg h) h).round h op).clip h
  · exact ((fee.abs h).add saving h).round h op

def coarseRun (u : ℝ) (mag : Bool) (P : Opening ℝ F J) (O R : Finset F) :=
  combine u (scalar u mag false P.c) (Sum u (fun i => scalar u mag false (P.fee i)) O)
    (Sum u (fun i => scalar u mag true (P.fee i)) R)
    (Sum u (reciprocal u P (O ∪ R)) univ)

def marginalRun (u : ℝ) (mag : Bool) (P : Opening ℝ F J) (O R : Finset F) :=
  combine u (scalar u mag false P.c) (Sum u (fun i => scalar u mag false (P.fee i)) O)
    (Sum u (reciprocal u P O) univ) (Sum u (freeTerm u mag P O) R)

def coarseSize (P : Opening ℝ F J) (O R : Finset F) :=
  |P.c| + (∑ i ∈ O, |P.fee i|) + (∑ i ∈ R, |P.fee i|) + base P (O ∪ R)

def marginalSize (P : Opening ℝ F J) (O R : Finset F) :=
  |P.c| + (∑ i ∈ O, |P.fee i|) + base P O + ∑ i ∈ R, (|P.fee i|+P.delta O i)

variable [Nonempty J]

/-- The coarse bound needs just one rounded denominator per customer. -/
theorem coarse_chain (h : Unit u) {mag : Bool} (hc : P.covered (O ∪ R))
    (s : coarseRun u mag P O R x) :
    Bound u ((O ∪ R).card + Fintype.card J + 4)
      (if mag then coarseSize P O R else P.coarse O R) (coarseSize P O R) x := by
  have j := Fintype.card_pos (α := J)
  have a := card_le_card (subset_union_left (s₁ := O) (s₂ := R))
  have b := card_le_card (subset_union_right (s₁ := O) (s₂ := R))
  have bound := combine_bound (n := (O ∪ R).card + Fintype.card J + 1) h s
    (fun _ op => (scalar_bound h op).mono h (by omega))
    (fun _ op => (fees_bound h op).mono h (by omega))
    (fun _ op => (fees_bound h op).mono h (by omega))
    (fun _ op => (base_bound h hc op).mono h (by omega))
  cases mag <;> simpa [amount,coarseSize,Opening.coarse,base] using bound

/-- The reused open sum is charged twice. The minimum with zero pays
no rounding, regardless of which branch the computed difference selects. -/
theorem marginal_chain (h : Unit u) {mag : Bool} (hc : P.covered O)
    (s : marginalRun u mag P O R x) :
    Bound u (2*O.card + R.card + Fintype.card J + 8)
      (if mag then marginalSize P O R else P.marginal O R) (marginalSize P O R) x := by
  have j := Fintype.card_pos (α := J)
  have free (y : ℝ) (op : Sum u (freeTerm u mag P O) R y) :
      Bound u (2*O.card+R.card+Fintype.card J+5)
        (∑ i ∈ R, freeValue mag P O i) (∑ i ∈ R, (|P.fee i|+P.delta O i)) y := by
    rcases R.eq_empty_or_nonempty with rfl|ne
    · have zero := op.signed (f := freeValue mag P O) (m := fun i => |P.fee i|+P.delta O i)
        (k := 0) h (by simp)
      exact zero.mono h (by simp)
    · have card := card_pos.mpr ne
      exact (op.signed (f := freeValue mag P O) (m := fun i => |P.fee i|+P.delta O i)
        h (fun _ _ _ p => free_bound h hc p)).mono h (by omega)
  have bound := combine_bound (n := 2*O.card + R.card + Fintype.card J + 5) h s
    (fun _ op => (scalar_bound h op).mono h (by omega))
    (fun _ op => (fees_bound h op).mono h (by omega))
    (fun _ op => (base_bound h hc op).mono h (by omega)) free
  cases mag <;> simpa [amount,freeValue,marginalSize,Opening.marginal,Opening.value,base] using bound

/-- A second permissible grouping sums the absolute free fees and the
unclipped savings separately. The same depth bound holds even if all
five partial sums enter the final combination in a different order. -/
def separateRun (u : ℝ) (P : Opening ℝ F J) (O R : Finset F) :=
  Sum u ![scalar u true false P.c, Sum u (fun i => scalar u true false (P.fee i)) O,
    Sum u (reciprocal u P O) univ, Sum u (fun i => scalar u true false (P.fee i)) R,
    Sum u (fun i => Sum u (saving u P O i) univ) R] univ

theorem separate_chain (h : Unit u) (hc : P.covered O) (s : separateRun u P O R x) :
    Bound u (2*O.card + R.card + Fintype.card J + 8) (marginalSize P O R)
      (marginalSize P O R) x := by
  have j := Fintype.card_pos (α := J)
  let n := 2*O.card + R.card + Fintype.card J + 4
  let parts : Fin 5 → ℝ := ![|P.c|,∑ i ∈ O, |P.fee i|,base P O,∑ i ∈ R, |P.fee i|,
    ∑ i ∈ R, P.delta O i]
  have bound := Sum.signed (f := parts) (m := parts) (k := n) s h
    (by
      intro i _ y op
      fin_cases i
      · exact (scalar_bound (mag := true) (clip := false) (v := P.c) h op).mono h
          (by unfold n; omega)
      · exact (fees_bound (mag := true) (clip := false) (P := P) (O := O) h op).mono h
          (by unfold n; omega)
      · exact (base_bound h hc op).mono h (by unfold n; omega)
      · exact (fees_bound (mag := true) (clip := false) (P := P) (O := R) h op).mono h
          (by unfold n; omega)
      · change Sum u (fun i => Sum u (saving u P O i) univ) R y at op
        rcases R.eq_empty_or_nonempty with er|ne
        · have zero := op.signed (f := P.delta O) (m := P.delta O) (k := 0) h
            (by simp [er])
          exact zero.mono h (by simp [er])
        · have card := card_pos.mpr ne
          exact (op.signed (f := P.delta O) (m := P.delta O)
            h (fun _ _ _ t => delta_bound h hc t)).mono h (by unfold n; omega))
  simpa [parts,Fin.sum_univ_succ,n,add_assoc,marginalSize,sum_add_distrib] using bound

/-- A computed node price and the accompanying magnitude estimate.
The latter includes absolute fees on all open and free facilities. -/
inductive Node (u : ℝ) (P : Opening ℝ F J) (O R : Finset F) : ℝ → ℝ → ℝ → ℝ → Prop
  | coarse {x s : ℝ} (hc : P.covered (O ∪ R))
      (price : coarseRun u false P O R x) (size : coarseRun u true P O R s) :
      Node u P O R (P.coarse O R) (coarseSize P O R) x s
  | marginal {x s : ℝ} (hc : P.covered O)
      (price : marginalRun u false P O R x)
      (size : marginalRun u true P O R s ∨ separateRun u P O R s) :
      Node u P O R (P.marginal O R) (marginalSize P O R) x s

variable [Fintype F] {v M s : ℝ}

def budget (F J : Type*) [Fintype F] [Fintype J] := 2*Fintype.card F + Fintype.card J + 10

/-- The two extra units in the published budget are not needed for
the price and magnitude calculations. -/
theorem Node.chains (node : Node u P O R v M x s) (h : Unit u) (dis : Disjoint O R) :
    Bound u (2*Fintype.card F + Fintype.card J + 8) v M x ∧
    Bound u (2*Fintype.card F + Fintype.card J + 8) M M s := by
  have len := card_le_univ (O ∪ R)
  have sizes := card_union_of_disjoint dis
  cases node with
  | coarse hc price size =>
    exact ⟨(coarse_chain h hc price).mono h (by omega),
      (coarse_chain h hc size).mono h (by omega)⟩
  | marginal hc price size =>
    refine ⟨(marginal_chain h hc price).mono h (by omega),?_⟩
    rcases size with together|apart
    · exact (marginal_chain h hc together).mono h (by omega)
    · exact (separate_chain h hc apart).mono h (by omega)

/-- Both rounding errors are bounded by the same gamma times the
exact sum of magnitudes before any cancellation or clipping. -/
theorem Node.errors (node : Node u P O R v M x s) (h : Unit u) (dis : Disjoint O R)
    (small : budget F J * u < 1) :
    let t := (budget F J : ℝ)*u
    0 ≤ M ∧ |x-v| ≤ t/(1-t)*M ∧ |s-M| ≤ t/(1-t)*M := by
  obtain ⟨a,b⟩ := node.chains h dis
  have count : 2*Fintype.card F + Fintype.card J + 8 ≤ budget F J := by unfold budget; omega
  exact ⟨a.nonneg,(a.mono h count).gamma h small,(b.mono h count).gamma h small⟩

/-- Local relative error on the margin is enough. In particular the
magnitude need not be rounded upwards. -/
theorem Node.lowered (node : Node u P O R v M x s) (h : Unit u) (dis : Disjoint O R)
    (small : budget F J * u < 1/4) (half : u ≤ 1/2)
    (op : Rounded u 0 (8*(budget F J*u)*s) z) : x-z ≤ v := by
  let t := (budget F J : ℝ)*u
  have ht : 0 ≤ t := mul_nonneg (by positivity) h.nonneg
  have tiny : t < 1/4 := small
  obtain ⟨hm,px,ms⟩ := node.errors h dis (by linarith only [small])
  have mag : M-s ≤ t/(1-t)*M := by linarith only [(abs_le.mp ms).1]
  have price : x-v ≤ t/(1-t)*M := (abs_le.mp px).2
  apply rounded_lowered_bound ht tiny hm mag price
  have unit : t/(1-t) ≤ 1 := (div_le_iff₀ (by linarith : 0 < 1-t)).mpr (by linarith)
  have hs : 0 ≤ s := by linarith only [mag,mul_le_of_le_one_left hm unit]
  change Rounded u 0 (8*t*s) z at op
  rw [Rounded,add_zero,abs_of_nonneg (show 0 ≤ 8*t*s by positivity)] at op
  exact op.trans ((mul_le_mul_of_nonneg_right half (by positivity)).trans_eq (by ring))

/-- A pruning comparison against any downward enclosure of the
adjusted value discharges the exact search-tree obligation. -/
theorem Node.prune (node : Node u P O R v M x s) (h : Unit u) (dis : Disjoint O R)
    (small : budget F J * u < 1/4) (half : u ≤ 1/2)
    (op : Rounded u 0 (8*(budget F J*u)*s) z) {m : ℝ} (test : m ≤ x-z) :
    P.Trace m O R := by
  have le := test.trans (node.lowered h dis small half op)
  cases node with
  | coarse _ _ _ => exact .prune (.inl le)
  | marginal hc _ _ => exact .prune (.inr ⟨hc,le⟩)

/-- If the last subtraction is itself rounded, any strictly smaller
representable number is a lower bound under monotone rounding. -/
theorem step_down {r : ℝ → ℝ} (mono : Monotone r) {m : ℝ} (fixed : r m = m)
    (step : m < r (x-z)) : m ≤ x-z := by
  by_contra! bad
  exact step.not_ge ((mono bad.le).trans_eq fixed)

end Minlp.AllocationProjection.Rounding

namespace Minlp.AllocationProjection.NodeRange

/-- A sum of magnitudes has no negative terms. The flag records
whether a positive reciprocal term has entered this partial sum. -/
inductive Magnitude (r : ℝ → ℝ) : ℕ → Bool → ℝ → Prop
  | zero : Magnitude r 0 false 0
  | term (a : ℝ) (size : Band (-844) 800 |r a|) : Magnitude r 1 false |r a|
  | cost (a : ℝ) (size : Band (-420) 400 (r a)) : Magnitude r 1 true (r a)
  | add {i j x y b c} (l : Magnitude r i b x) (s : Magnitude r j c y) :
      Magnitude r (i+j) (b || c) (r (x+y))

variable {r : ℝ → ℝ} {n k : ℕ} {s : ℝ}

private theorem ordered_power {i j : ℤ} (ij : i ≤ j) : p i ≤ p j :=
  zpow_le_zpow_right₀ (by norm_num) ij

private theorem power_add (i j : ℤ) : p (i+j) = p i * p j :=
  zpow_add₀ (by norm_num : (2:ℝ) ≠ 0) _ _

private theorem fixed_power (h : Rounding r) (i : ℤ) (lo : -1022 ≤ i) (hi : i ≤ 900) :
    r (p i) = p i := by simpa using h.exact_mul 1 i (by norm_num) lo hi

theorem Magnitude.bounds {b : Bool} (m : Magnitude r k b s) (h : Rounding r) :
    Total r k s ∧ 0 ≤ s ∧ (b = true → p (-420) ≤ s) := by
  induction m with
  | zero => exact ⟨.zero,le_rfl,by simp⟩
  | term a size =>
    refine ⟨?_,abs_nonneg _,by simp⟩
    rcases le_total 0 (r a) with pos|neg
    · rw [abs_of_nonneg pos]
      exact .atom a size
    · rw [abs_of_nonpos neg]
      exact .neg (.atom a size)
  | cost a size =>
    have q := (show 0 ≤ p (-420) by unfold p; positivity).trans size.1
    have small : Band (-844) 800 (r a) :=
      ⟨le_trans (ordered_power (by decide)) size.1,size.2.trans (ordered_power (by decide))⟩
    exact ⟨.atom a (by rwa [abs_of_nonneg q]),q,fun _ => size.1⟩
  | @add i j x y b c l t hl ht =>
    have z : r 0 = 0 := by simpa using h.exact_mul 0 0 (by norm_num) (by decide) (by decide)
    refine ⟨.sum hl.1 ht.1,z.ge.trans (h.mono (add_nonneg hl.2.1 ht.2.1)),?_⟩
    intro flag
    apply (fixed_power h (-420) (by decide) (by decide)).ge.trans
    apply h.mono
    rcases Bool.or_eq_true_iff.mp flag with e|e
    · exact (hl.2.2 e).trans (le_add_of_nonneg_right ht.2.1)
    · exact (ht.2.2 e).trans (le_add_of_nonneg_left hl.2.1)

/-- Both the chain budget and the number of terms including one final
subtraction fit these limits. -/
theorem margin_counts {F J : ℕ} (hf : 0 < F) (hj : 0 < J) (cap : F*J ≤ 2^20) :
    2*F+J+10 ≤ 2^22 ∧ (F+1)*(J+1)+1 ≤ 2^22 := by
  have f := (Nat.le_mul_of_pos_right F hj).trans cap
  have j := (Nat.le_mul_of_pos_left J hf).trans cap
  constructor
  · omega
  · nlinarith only [cap,f,j]

/-- The multiplier 8nu is exactly representable. The published count
limit improves the upper bound on the rounded margin to 2^800, so it
is on the same grid as the terms entering the price. -/
theorem margin_range (h : Rounding r) (m : Magnitude r k true s)
    (terms : k ≤ 2^22) (one : 1 ≤ n) (count : n ≤ 2^22) :
    let a := 8*((n:ℝ)*(1/2^53))
    r a = a ∧ Band (-470) 800 (a*s) ∧ Band (-470) 800 (r (a*s)) ∧ Grid (r (a*s)) := by
  intro a
  obtain ⟨total,nonneg,low⟩ := m.bounds h
  have lower := low rfl
  have upper := (nonzero_total h total terms
    ((show 0 < p (-420) by unfold p; positivity).trans_le lower).ne').2
  rw [abs_of_nonneg nonneg] at upper
  have l : 1 ≤ (n:ℝ) := by exact_mod_cast one
  have u : (n:ℝ) ≤ 2^22 := by exact_mod_cast count
  have actual : Band (-470) 800 (a*s) := by
    constructor
    · calc
        _ = p (-50)*p (-420) := power_add (-50) (-420)
        _ = 8*(1*(1/2^53))*p (-420) := by congr 1; norm_num [p]
        _ ≤ _ := mul_le_mul (by unfold a; gcongr) lower
          (by unfold p; positivity) (by unfold a; positivity)
    · calc
        _ ≤ 8*((2:ℝ)^22*(1/2^53))*p 822 :=
          mul_le_mul (by unfold a; gcongr) upper nonneg (by positivity)
        _ = p (-28) * p 822 := by congr 1; norm_num [p]
        _ = p 794 := (power_add (-28) 822).symm
        _ ≤ _ := ordered_power (by decide)
  have stored : Band (-470) 800 (r (a*s)) :=
    ⟨(fixed_power h _ (by decide) (by decide)).ge.trans (h.mono actual.1),
      (h.mono actual.2).trans (fixed_power h _ (by decide) (by decide)).le⟩
  have band : Band (-844) 800 |r (a*s)| := by
    rw [abs_of_nonneg ((show 0 ≤ p (-470) by unfold p; positivity).trans stored.1)]
    exact ⟨le_trans (ordered_power (by decide)) stored.1,stored.2⟩
  refine ⟨?_,actual,stored,(total_grid h (.atom (a*s) band) (by decide)).1⟩
  have eq : a = (n:ℝ)*p (-50) := by unfold a; norm_num [p]; ring
  rw [eq]
  have fx := h.exact_mul (n : ℤ) (-50) (by rw [abs_of_nonneg (by positivity)]; omega)
    (by decide) (by decide)
  simpa using fx

/-- The final subtraction can cancel too. Its nonzero rounded result
still belongs to the range covered by the local relative error model. -/
theorem subtraction_range {j : ℕ} {x : ℝ} (h : Rounding r)
    (price : Total r j x) (m : Magnitude r k true s)
    (terms : k ≤ 2^22) (length : j+1 ≤ 2^22) (one : 1 ≤ n) (count : n ≤ 2^22) :
    let a := 8*((n:ℝ)*(1/2^53))
    let z := r (x-r (a*s))
    Grid z ∧ (z = 0 ∨ Band (-896) 822 |z|) := by
  intro a z
  have band : Band (-844) 800 |r (a*s)| := by
    have b := (margin_range h m terms one count).2.2.1
    rw [abs_of_nonneg ((show 0 ≤ p (-470) by unfold p; positivity).trans b.1)]
    exact ⟨le_trans (ordered_power (by decide)) b.1,b.2⟩
  have total : Total r (j+1) z := by
    unfold z
    rw [sub_eq_add_neg]
    exact .sum price (.neg (.atom _ band))
  exact ⟨(total_grid h total length).1,or_iff_not_imp_left.mpr (nonzero_total h total length)⟩

end Minlp.AllocationProjection.NodeRange
