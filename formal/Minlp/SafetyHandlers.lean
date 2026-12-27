module

public import Minlp.PartitionPatternsSafety

@[expose] public section

/-!
# SCIP allowances for binary constraint handlers

The index set lists literal occurrences. Activity errors cover the evaluation
order used by a check, including negations. A checked LP side has an effective
absolute tolerance. For set rows we distinguish full tests from early exits
and use the actual rounded threshold to exclude an early packing exit.
-/

noncomputable section
namespace Minlp.SafetyHandlers

open Finset
open scoped Classical
open PatternSafety (Rounds)

variable {I : Type*} [Fintype I] {x p β : I → ℝ} {τ E ι : ℝ}

/-! ## Knapsack -/

/-- The absolute test applies to the combined activity. -/
theorem knapsack_checked (w : I → ℕ) (B : ℤ) {y : ℝ}
    (eval : |y - ∑ i, (w i : ℝ) * x i| ≤ E) (check : y - B ≤ τ) :
    (∑ i, (w i : ℝ) * x i) - B ≤ τ + E := by
  linarith only [(abs_le.mp eval).1,check]

/-- Combine the separate sums of ordinary and large contributions.
The last addition has its own rounding charge. -/
theorem knapsack_handler (w : I → ℕ) (B : ℤ) (normal : Finset I)
    {a b y ea eb u η : ℝ}
    (first : |a - ∑ i ∈ normal, (w i : ℝ) * x i| ≤ ea)
    (second : |b - ∑ i ∈ normalᶜ, (w i : ℝ) * x i| ≤ eb)
    (add : |y - (a+b)| ≤ u * |a+b| + η)
    (budget : ea + eb + (u * |a+b| + η) ≤ E)
    (check : y - B ≤ τ) :
    (∑ i, (w i : ℝ) * x i) - B ≤ τ + E := by
  refine knapsack_checked w B ?_ check
  rw [← sum_add_sum_compl normal, abs_le]
  constructor <;> linarith only [abs_le.mp first, abs_le.mp second, abs_le.mp add, budget]

/-- The LP uses the original columns. Negating a literal changes its
coefficient sign and subtracts its weight from the side. -/
theorem knapsack_lp (w : I → ℕ) (B : ℤ) (neg : I → Bool) {y : ℝ}
    (eval : |y - ∑ i, (if neg i then -(w i : ℝ) else w i) * x i| ≤ E)
    (check : y - (B - ∑ i, if neg i then (w i : ℝ) else 0) ≤ τ) :
    (∑ i, (w i : ℝ) * (if neg i then 1 - x i else x i)) - B ≤ τ + E := by
  have eq : (∑ i, (w i : ℝ) * (if neg i then 1 - x i else x i)) =
      (∑ i, (if neg i then -(w i : ℝ) else w i) * x i) +
      ∑ i, if neg i then (w i : ℝ) else 0 := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    split <;> ring
  rw [eq]
  linarith only [(abs_le.mp eval).1, check]

/-- The exact accumulator includes every literal still allowed to be one.
A literal whose binary upper bound is zero can contribute only its bound error. -/
theorem knapsack_deleted (w : I → ℕ) (B : ℤ) (possible : Finset I)
    (bound : ∀ i, x i ≤ (if i ∈ possible then 1 else 0) + β i)
    (deleted : ((∑ i ∈ possible, w i : ℕ) : ℤ) ≤ B) :
    (∑ i, (w i : ℝ) * x i) - B ≤ ∑ i, (w i : ℝ) * β i := by
  have h := sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_left (bound i) (Nat.cast_nonneg (α := ℝ) (w i))
  have hb : (∑ i ∈ possible, (w i : ℝ)) ≤ B := by exact_mod_cast deleted
  simp only [mul_add, sum_add_distrib, mul_ite, mul_one, mul_zero, ← sum_filter,
    filter_mem_eq_inter, univ_inter] at h
  linarith only [h,hb]

/-! ## Set partitioning and packing -/

/-- Native arithmetic used to compare an activity against one. The subtraction
of one is exact on binary64 inputs in [1,4]. Above four, the difference is
normal and needs only the ordinary relative rounding rule. -/
structure Arithmetic where
  fl : ℝ → ℝ
  mono : Monotone fl
  rounded : ∀ x, fl (fl x) = fl x
  one : fl 1 = 1
  three : fl 3 = 3
  sub_exact : ∀ x, fl x = x → 1 ≤ x → x ≤ 4 → fl (x-1) = x-1
  sub_large : ∀ x, fl x = x → 4 ≤ x → |fl (x-1) - (x-1)| ≤ (x-1) / 2^53

def Arithmetic.threshold (r : Arithmetic) (f : ℝ) := r.fl (1+2*f)

def Arithmetic.compare (r : Arithmetic) (y : ℝ) := r.fl (r.fl (y-1) / max 1 |y|)

/-- The rounded ratio need only be monotone up to four. Beyond four,
even a downward rounding of the numerator cannot lower the ratio as far
as the one at the threshold, which is at most three. -/
theorem Arithmetic.below_threshold (r : Arithmetic) {f y : ℝ}
    (hf : 0 ≤ f) (hf' : f < 1) (stored : r.fl y = y)
    (reject : f < r.compare (r.threshold f)) (check : r.compare y ≤ f) :
    y < r.threshold f := by
  let t := r.threshold f
  have low : 1 ≤ t := r.one.symm.le.trans (r.mono (by linarith : (1:ℝ) ≤ 1+2*f))
  have high : t ≤ 3 := (r.mono (by linarith : 1+2*f ≤ (3:ℝ))).trans_eq r.three
  by_contra! bad
  change t ≤ y at bad
  have y1 := low.trans bad
  have tp : 0 < t := zero_lt_one.trans_le low
  have yp := tp.trans_le bad
  apply (check.trans_lt reject).not_ge
  unfold compare
  apply r.mono
  rw [abs_of_pos tp, abs_of_pos yp, max_eq_right low, max_eq_right y1,
    r.sub_exact t (r.rounded _) low (by linarith)]
  rcases le_total y 4 with small | large
  · rw [r.sub_exact y stored y1 small, div_le_div_iff₀ tp yp]
    linarith
  · apply le_trans (b := (2:ℝ)/3)
    · rw [div_le_div_iff₀ tp (by norm_num : (0:ℝ) < 3)]
      linarith
    · rw [div_le_div_iff₀ (by norm_num : (0:ℝ) < 3) yp]
      linarith only [large, (abs_le.mp (r.sub_large y stored large)).1]

/-- The effective tolerance pays the difference between the exact and
computed comparison ratios as well as the configured tolerance. -/
def Compared (fl : ℝ → ℝ) (f τ a b : ℝ) : Prop :=
  let d := max (max 1 |b|) |a|
  let q := fl (fl (a-b) / d)
  q ≤ f ∧ (a-b) / d - q ≤ τ - f

/-- One possible effective tolerance, derived from rounding the
subtraction and then the division. Tighter comparison budgets can be
used directly in Compared. -/
theorem compared_of_rounding {fl : ℝ → ℝ} {u η f a b : ℝ}
    (hu : 0 ≤ u) (he : 0 ≤ η)
    (budget : f + (2*u + η) + u * (2 + (2*u + η)) + η ≤ τ)
    (sub : |fl (a-b) - (a-b)| ≤ u * |a-b| + η) :
    let d := max (max 1 |b|) |a|
    let q := fl (a-b) / d
    |fl q - q| ≤ u * |q| + η → fl q ≤ f → Compared fl f τ a b := by
  intro d q div check
  have one : 1 ≤ d := (le_max_left _ _).trans (le_max_left _ _)
  have pos := zero_lt_one.trans_le one
  have ma : |a| ≤ d := le_max_right _ _
  have mb : |b| ≤ d := (le_max_right _ _).trans (le_max_left _ _)
  have diff : |a-b| ≤ 2*d := by linarith only [abs_sub a b,ma,mb]
  have scaled : |(a-b)/d| ≤ 2 := by
    rw [abs_div,abs_of_pos pos,div_le_iff₀ pos]
    exact diff
  have err : |q - (a-b)/d| ≤ 2*u + η := by
    dsimp only [q]
    rw [← sub_div,abs_div,abs_of_pos pos,div_le_iff₀ pos]
    linarith only [sub,mul_le_mul_of_nonneg_left diff hu,mul_le_mul_of_nonneg_left one he]
  have size : |q| ≤ 2 + (2*u + η) := by
    have h := (abs_add_le (q - (a-b)/d) ((a-b)/d)).trans (add_le_add err scaled)
    rwa [sub_add_cancel, add_comm (2*u + η)] at h
  refine ⟨check,?_⟩
  change (a-b)/d - fl q ≤ τ - f
  linarith only [(abs_le.mp err).1,(abs_le.mp div).1,budget,mul_le_mul_of_nonneg_left size hu]

theorem Compared.effective {fl : ℝ → ℝ} {f a b : ℝ} (h : Compared fl f τ a b) :
    a - b ≤ τ * max (max 1 |b|) |a| := by
  have pos : 0 < max (max 1 |b|) |a| := zero_lt_one.trans_le
    ((le_max_left _ _).trans (le_max_left _ _))
  apply (div_le_iff₀ pos).mp
  linarith only [h.1,h.2]

def radius (τ E : ℝ) := τ / (1-τ) + E

private theorem abs_le_rel {y : ℝ} (hs : τ < 1) (h : y ≤ τ) :
    y ≤ τ / (1-τ) := by
  apply h.trans
  rw [le_div_iff₀ (sub_pos.mpr hs)]
  linarith only [sq_nonneg τ]

/-- An LP checks each finite unit side on the full activity. -/
theorem set_lp (hs : τ < 1) {y : ℝ} (eval : |y - ∑ i, x i| ≤ E) :
    (y-1 ≤ τ → (∑ i, x i) - 1 ≤ radius τ E) ∧
    (1-y ≤ τ → 1 - (∑ i, x i) ≤ radius τ E) := by
  unfold radius
  constructor
  · intro h
    linarith only [abs_le_rel hs h, (abs_le.mp eval).1]
  · intro h
    linarith only [abs_le_rel hs h, (abs_le.mp eval).2]

/-- The upper comparison excludes early termination. A partitioning
row also tests its lower side on the same full activity. -/
theorem packing_checked (r : Arithmetic) {f y : ℝ} (read : Finset I)
    (hf : 0 ≤ f) (hf' : f < 1) (hτ : 0 ≤ τ) (hs : τ < 1)
    (reject : f < r.compare (r.threshold f)) (stored : r.fl y = y)
    (stop : read = univ ∨ r.threshold f ≤ y)
    (eval : |y - ∑ i ∈ read, x i| ≤ E) (upper : Compared r.fl f τ y 1) :
    read = univ ∧ (∑ i, x i) - 1 ≤ radius τ E ∧
    (Compared r.fl f τ 1 y → 1 - (∑ i, x i) ≤ radius τ E) := by
  have raw : r.compare y ≤ f := by simpa [Arithmetic.compare] using upper.1
  have all := stop.resolve_right (r.below_threshold hf hf' stored reject raw).not_ge
  subst read
  have up : y-1 ≤ τ / (1-τ) := by
    simpa using PatternSafety.relative_upper hτ hs upper.effective
  unfold radius
  refine ⟨rfl, by linarith only [up, (abs_le.mp eval).1], ?_⟩
  intro test
  have lo : 1-y ≤ τ / (1-τ) := by
    simpa using PolarPairs.relative hτ hs (x := y) (l := 1)
      (by simpa [max_assoc, max_left_comm, max_comm] using test.effective)
  linarith only [lo, (abs_le.mp eval).2]

/-! ## Covering rows and logic-or -/

/-- At a full lower check the LP uses an absolute comparison and the
handler a relative comparison. Either handler may stop at a nonempty
prefix as soon as its computed sum reaches one. -/
def CoverCheck (x : I → ℝ) (τ E : ℝ) : Prop :=
  ∃ (read : Finset I) (y : ℝ), |y - ∑ i ∈ read, x i| ≤ E ∧
    ((read = univ ∧ (1-y ≤ τ ∨ ∃ fl f, Compared fl f τ 1 y)) ∨
    (read.Nonempty ∧ 1 ≤ y))

private theorem CoverCheck.prefix (h : CoverCheck x τ E) (hτ : 0 ≤ τ) (hs : τ < 1)
    [Nonempty I] :
    ∃ read : Finset I, read.Nonempty ∧ 1 - (∑ i ∈ read, x i) ≤ radius τ E := by
  obtain ⟨read,y,err,check⟩ := h
  have lo : 1-y ≤ τ / (1-τ) := by
    rcases check with ⟨_,h|⟨fl,f,c⟩⟩ | ⟨_,ge⟩
    · exact abs_le_rel hs h
    · simpa using PolarPairs.relative hτ hs (x := y) (l := 1)
        (by simpa [max_assoc, max_left_comm, max_comm] using c.effective)
    · exact (sub_nonpos.mpr ge).trans (div_nonneg hτ (sub_nonneg.mpr hs.le))
  have ne : read.Nonempty := check.elim (fun z => z.1.symm ▸ univ_nonempty) And.left
  exact ⟨read,ne,by unfold radius; linarith only [lo,(abs_le.mp err).2]⟩

def coverRadius (I : Type*) [Fintype I] (τ E ι : ℝ) :=
  radius τ E + (Fintype.card I - 1 : ℝ) * ι

/-- Negative omitted literals are possible. There are at most n-1 of them. -/
theorem covering_checked [Nonempty I] (hτ : 0 ≤ τ) (hs : τ < 1)
    (near : Rounds x p ι) (h : CoverCheck x τ E) :
    1 - (∑ i, x i) ≤ coverRadius I τ E ι := by
  obtain ⟨read,ne,lo⟩ := h.prefix hτ hs
  have omitted : ∑ i ∈ readᶜ, -x i ≤ ∑ _i ∈ readᶜ, ι := by
    apply sum_le_sum
    intro i _
    have pos : 0 ≤ p i := (near.bit i).elim (fun h => h.ge) (fun h => zero_le_one.trans_eq h.symm)
    linarith only [pos,(abs_le.mp (near.moves i)).1]
  rw [sum_neg_distrib, sum_const, nsmul_eq_mul] at omitted
  have card : ((readᶜ).card : ℝ) ≤ (Fintype.card I : ℝ) - 1 := by
    rw [le_sub_iff_add_le]
    have count : (readᶜ).card + 1 ≤ Fintype.card I := by
      rw [card_compl]
      have := card_pos.mpr ne
      have := card_le_univ read
      omega
    exact_mod_cast count
  rw [← sum_add_sum_compl read, coverRadius]
  linarith only [lo, omitted, mul_le_mul_of_nonneg_right card near.nonneg]

/-- To certify the rounded row, compare the rounded literals on the
prefix that was actually checked. The integer margin needs no tail charge. -/
theorem covering_rounded [Nonempty I] (hτ : 0 ≤ τ) (hs : τ < 1)
    (near : Rounds x p ι) (h : CoverCheck x τ E)
    (margin : radius τ E + Fintype.card I * ι < 1) :
    ∃ i, p i = 1 := by
  obtain ⟨read,_,lo⟩ := h.prefix hτ hs
  by_contra! bad
  have small : ∑ i ∈ read, x i ≤ ∑ _i ∈ read, ι := by
    refine sum_le_sum fun i _ => ?_
    have zero := (near.bit i).resolve_right (bad i)
    simpa [zero] using (abs_le.mp (near.moves i)).2
  rw [sum_const, nsmul_eq_mul] at small
  have card : (read.card : ℝ) ≤ Fintype.card I := Nat.cast_le.mpr (card_le_univ read)
  linarith only [lo, margin, small, mul_le_mul_of_nonneg_right card near.nonneg]

/-- A packing is redundant with at most one possible one. A covering or
logic-or is redundant with at least one fixed one. A partition requires both. -/
theorem set_deleted (possible fixed : Finset I)
    (upper : ∀ i, x i ≤ (if i ∈ possible then 1 else 0) + β i)
    (lower : ∀ i, (if i ∈ fixed then 1 else 0) - β i ≤ x i) :
    (possible.card ≤ 1 → (∑ i, x i) - 1 ≤ ∑ i, β i) ∧
    (fixed.Nonempty → 1 - (∑ i, x i) ≤ ∑ i, β i) := by
  constructor
  · intro h
    have test : ((∑ _i ∈ possible, 1 : ℕ) : ℤ) ≤ 1 := by simpa using h
    simpa using knapsack_deleted (fun _ => 1) 1 possible upper test
  · intro h
    have count : (1 : ℝ) ≤ fixed.card := by exact_mod_cast card_pos.mpr h
    have lb := sum_le_sum (s := univ) fun i _ => lower i
    simp only [sum_sub_distrib, ← sum_filter, filter_mem_eq_inter, univ_inter,
      sum_const, nsmul_eq_mul, mul_one] at lb
    linarith only [lb,count]

omit [Fintype I] in
theorem fixed_literal (near : Rounds x p ι) {i : I}
    (fixed : 1 - β i ≤ x i) (small : β i + ι < 1) : p i = 1 := by
  rcases near.bit i with zero | one
  · linarith only [fixed,small,zero,(abs_le.mp (near.moves i)).2]
  · exact one

/-! ## AND envelopes -/

/-- The upper rows each have their own allowance. The final allowance
is for the single summed lower row. -/
def AndBounds (x : I → ℝ) (z : ℝ) (upper : I → ℝ) (lower : ℝ) : Prop :=
  (∀ i, z - x i ≤ upper i) ∧
  (∑ i, x i) - z - ((Fintype.card I : ℝ) - 1) ≤ lower

def largestViolation (d : I → ℝ) (v : ℝ) :=
  (insert v (univ.image d)).max' (insert_nonempty _ _)

/-- The handler tests the largest computed violation. The LP alternative
requires the whole family of individual upper comparisons. -/
theorem and_checked {z v : ℝ} {d : I → ℝ}
    (upper : ∀ i, |d i - (z - x i)| ≤ E)
    (lower : |v - ((∑ i, x i) - z - ((Fintype.card I : ℝ) - 1))| ≤ E)
    (check : largestViolation d v ≤ τ ∨ ((∀ i, d i ≤ τ) ∧ v ≤ τ)) :
    AndBounds x z (fun _ => τ + E) (τ + E) := by
  have tests : (∀ i, d i ≤ τ) ∧ v ≤ τ := by
    rcases check with h | h
    · exact ⟨fun i => (le_max' _ _ (mem_insert_of_mem (mem_image_of_mem d (mem_univ i)))).trans h,
        (le_max' _ _ (mem_insert_self _ _)).trans h⟩
    · exact h
  exact ⟨fun i => by linarith only [tests.1 i, (abs_le.mp (upper i)).1],
    by linarith only [tests.2,(abs_le.mp lower).1]⟩

/-- Projecting onto a deletion box moves the resultant once on each
side, and moves all operands in the summed side. -/
theorem and_deleted {z w δ : ℝ} {y : I → ℝ}
    (inside : AndBounds y w (fun _ => 0) 0)
    (hz : |z-w| ≤ δ) (hx : ∀ i, |x i - y i| ≤ β i) :
    AndBounds x z (fun i => δ + β i) (δ + ∑ i, β i) := by
  constructor
  · intro i
    linarith only [inside.1 i, (abs_le.mp hz).2, (abs_le.mp (hx i)).1]
  · have h := sum_le_sum (s := univ) fun i _ => (abs_le.mp (hx i)).2
    rw [sum_sub_distrib] at h
    linarith only [inside.2, (abs_le.mp hz).1, h]

/-- A lower allowance for the disjunction of the negations transfers to
the lower AND side. The upper sides need only variable bound allowances. -/
theorem and_replaced {z δ C : ℝ} (fixed : |z| ≤ δ) (bound : ∀ i, -β i ≤ x i)
    (cover : 1 - ∑ i, (1 - x i) ≤ C) :
    AndBounds x z (fun i => δ + β i) (δ + C) := by
  constructor
  · intro i
    linarith only [(abs_le.mp fixed).2, bound i]
  · rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at cover
    linarith only [(abs_le.mp fixed).1, cover]

/-- The logic-or replacement may stop at a prefix of the negated operands. -/
theorem and_logicor [Nonempty I] {z δ : ℝ} (fixed : |z| ≤ δ) (bound : ∀ i, -β i ≤ x i)
    (hτ : 0 ≤ τ) (hs : τ < 1) (near : Rounds x p ι)
    (checked : CoverCheck (fun i => 1 - x i) τ E) :
    AndBounds x z (fun i => δ + β i) (δ + coverRadius I τ E ι) := by
  have neg : Rounds (fun i => 1 - x i) (fun i => 1 - p i) ι := by
    refine ⟨near.nonneg,?_,?_⟩
    · intro i
      rcases near.bit i with h | h <;> simp [h]
    · intro i
      rw [sub_sub_sub_cancel_left, abs_sub_comm]
      exact near.moves i
  exact and_replaced fixed bound (covering_checked hτ hs neg checked)

end Minlp.SafetyHandlers
