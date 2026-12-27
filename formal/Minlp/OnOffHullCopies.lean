module

public import Minlp.FiniteLog
public import Minlp.Quadratic

@[expose] public section

/-!
# Eliminating private continuous copies

Supplement A, `onoff-hull-forms`. Each row r belongs to just one alternative.
Missing copies have link bounds [0,0]. The retained set can encode other rows
at fixed values of the selectors and all variables outside the disjunction.
-/

noncomputable section
namespace Minlp.OnOffHull
open Set Finset FiniteLog

variable {I K R : Type*} [Fintype K]

structure Block (I K R : Type*) where
  L : K → I → ℝ
  U : K → I → ℝ
  lo : K → I → ℝ
  hi : K → I → ℝ
  colZero : ∀ k i, 0 ∈ Icc (lo k i) (hi k i)
  retained : Set (I → ℝ)
  owner : R → K
  row : R → (I → ℝ) → ℝ → ℝ
  M : R → K → ℝ
  diag : ∀ r, M r (owner r) = 0

namespace Block
variable (P : Block I K R) {x : I → ℝ} {y : K → ℝ} {v : K → I → ℝ} {j : K}

def lower (k : K) (i : I) := max (P.L k i) (P.lo k i)
def upper (k : K) (i : I) := min (P.U k i) (P.hi k i)

def box (j : K) (x : I → ℝ) :=
  x ∈ P.retained ∧ ∀ i, x i ∈ Icc (P.lower j i) (P.upper j i)

def bounds : Prop :=
  ∀ r j, j ≠ P.owner r → ∀ x, P.box j x → P.row r x 1 ≤ P.M r j

def links (x : I → ℝ) (y : K → ℝ) (v : K → I → ℝ) :=
  x ∈ P.retained ∧ (∀ i, ∑ k, v k i = x i) ∧
    ∀ k i, v k i ∈ Icc (P.L k i * y k) (P.U k i * y k) ∧
           v k i ∈ Icc (P.lo k i) (P.hi k i)

def rows (y : K → ℝ) (v : K → I → ℝ) :=
  ∀ r, P.row r (v (P.owner r)) (y (P.owner r)) ≤ 0

def compactRows (x : I → ℝ) (y : K → ℝ) :=
  ∀ r, P.row r x 1 ≤ value (P.M r) y

def compact (x : I → ℝ) (y : K → ℝ) :=
  x ∈ P.retained ∧ (∀ i, x i ∈ Icc (value (fun k => P.lower k i) y)
    (value (fun k => P.upper k i) y)) ∧ P.compactRows x y

/-- The aggregate determines every copy, including the missing coordinates. -/
theorem unique_lift :
    P.links x (choice j) v ↔ P.box j x ∧ v = fun k => choice j k • x := by
  constructor
  · rintro ⟨hx, ha, hv⟩
    have hoff (k : K) (h : k ≠ j) (i : I) : v k i = 0 := by
      simpa [choice, h.symm] using (hv k i).1
    have hon (i : I) : v j i = x i := by
      rw [← ha i, sum_eq_single_of_mem j (mem_univ j) (fun k _ h => hoff k h i)]
    refine ⟨⟨hx, fun i => ?_⟩, ?_⟩
    · have h := hv j i
      simp only [hon, choice, ite_true, mul_one] at h
      exact ⟨max_le h.1.1 h.2.1, le_min h.1.2 h.2.2⟩
    · funext k i
      by_cases hk : k = j
      · simp [hk, hon, choice]
      · simp [hoff k hk, choice, Ne.symm hk]
  · rintro ⟨⟨hx, hb⟩, rfl⟩
    refine ⟨hx, fun i => ?_, fun k i => ?_⟩
    · simp only [Pi.smul_apply, smul_eq_mul, ← sum_mul, (choice_weights j).2, one_mul]
    by_cases hk : k = j
    · subst k
      have hl := max_le_iff.mp (hb i).1
      have hu := le_min_iff.mp (hb i).2
      simp only [choice, ite_true, one_smul, mul_one]
      exact ⟨⟨hl.1, hu.1⟩, ⟨hl.2, hu.2⟩⟩
    · simpa [choice, Ne.symm hk] using P.colZero k i

/-- Equivalence in all original variables when the copies are kept. -/
theorem exchange (hb : P.bounds) (ho : ∀ r, P.row r 0 0 ≤ 0)
    (hl : P.links x (choice j) v) :
    P.rows (choice j) v ↔ P.compactRows x (choice j) := by
  obtain ⟨hx, rfl⟩ := P.unique_lift.mp hl
  unfold rows compactRows
  apply forall_congr'
  intro r
  rw [choice_value]
  by_cases hk : j = P.owner r
  · simp [choice, hk, P.diag]
  · simp [choice, hk, ho r, hb r j hk x hx]

/-- Exact projection. No convexity or nonnegative big-M assumption is used. -/
theorem compact_exact (hb : P.bounds) (ho : ∀ r, P.row r 0 0 ≤ 0)
    (hy : ∃ j, y = choice j) :
    (∃ v, P.links x y v ∧ P.rows y v) ↔ P.compact x y := by
  obtain ⟨j, rfl⟩ := hy
  simp only [compact, choice_value]
  constructor
  · rintro ⟨v, hl, hr⟩
    have hx := (P.unique_lift.mp hl).1
    exact ⟨hx.1, hx.2, (P.exchange hb ho hl).mp hr⟩
  · rintro ⟨hx, hx', hr⟩
    have hl := (P.unique_lift (v := fun k => choice j k • x) (j := j) (x := x)).mpr
      ⟨⟨hx, hx'⟩, rfl⟩
    exact ⟨_, hl, (P.exchange hb ho hl).mpr hr⟩

/-- A positive off residual mandates slack in the lifted rows. The active row
still holds exactly. -/
theorem relaxed_lift {δ : R → ℝ} (ho : ∀ r, P.row r 0 0 ≤ δ r)
    (hc : P.compact x (choice j)) :
    ∃ v, P.links x (choice j) v ∧
      ∀ r, P.row r (v (P.owner r)) (choice j (P.owner r)) ≤
        (1 - choice j (P.owner r)) * δ r := by
  refine ⟨fun k => choice j k • x, P.unique_lift.mpr ⟨?_, rfl⟩, fun r => ?_⟩
  · exact ⟨hc.1, by simpa only [choice_value] using hc.2.1⟩
  · by_cases hk : j = P.owner r
    · simpa [choice_value, hk, P.diag, choice] using hc.2.2 r
    · simpa [choice, hk] using ho r

end Block

/-- If the accepted sum and selector errors total less than one, rounding
identifies a single active alternative. Exact binary inputs use zero errors. -/
theorem rounded_choice {y η : K → ℝ} {k : K → ℤ} {δ : ℝ}
    (hk : ∀ i, 0 ≤ k i) (he : ∀ i, |y i - k i| ≤ η i)
    (hp : |∑ i, y i - 1| ≤ δ) (hs : δ + ∑ i, η i < 1) :
    ∃ j, (fun i => (k i : ℝ)) = choice j := by
  apply integer_choice hk
  obtain ⟨hl, hu⟩ := abs_le.mp hp
  exact (packing_margin (ρ := δ) (ρ' := δ) zero_lt_one he
    (by linarith) (by linarith)).2 (by linarith) (by linarith)

private theorem endpoint {q : Quadratic ℝ} {l u x : ℝ} (ha : 0 ≤ q.a)
    (hx : x ∈ Icc l u) : q.eval x ≤ max (q.eval l) (q.eval u) := by
  let p : Quadratic ℝ := ⟨-q.a, -q.b, -q.c⟩
  have he (z : ℝ) : p.eval z = -q.eval z := by simp [p, Quadratic.eval]; ring
  have ht := (p.lower_Icc_iff (hx.1.trans hx.2) (-max (q.eval l) (q.eval u))).mpr
    ⟨by rw [he]; exact neg_le_neg (le_max_left _ _),
     by rw [he]; exact neg_le_neg (le_max_right _ _),
     fun hp => False.elim ((not_lt.mpr (neg_nonpos.mpr ha)) hp)⟩
  simpa only [he, neg_le_neg_iff] using ht x hx

/-- Exact constant for an affine or convex diagonal quadratic row. Each
square is grouped with its own linear coefficient before maximization. -/
theorem quadratic_maximum [Fintype I] (q : I → Quadratic ℝ) (c : ℝ)
    {l u : I → ℝ} (ha : ∀ i, 0 ≤ (q i).a) (h : ∀ i, l i ≤ u i) :
    IsGreatest ((fun x : I → ℝ => c + ∑ i, (q i).eval (x i)) ''
      {x | ∀ i, x i ∈ Icc (l i) (u i)})
      (c + ∑ i, max ((q i).eval (l i)) ((q i).eval (u i))) := by
  have point (i : I) : ∃ z ∈ Icc (l i) (u i),
      (q i).eval z = max ((q i).eval (l i)) ((q i).eval (u i)) := by
    rcases le_total ((q i).eval (l i)) ((q i).eval (u i)) with hi | hi
    · exact ⟨_, right_mem_Icc.mpr (h i), (max_eq_right hi).symm⟩
    · exact ⟨_, left_mem_Icc.mpr (h i), (max_eq_left hi).symm⟩
  choose x hx he using point
  refine ⟨⟨x, hx, by simp only [he]⟩, ?_⟩
  rintro _ ⟨z, hz, rfl⟩
  exact add_le_add le_rfl (sum_le_sum fun i _ => endpoint (ha i) (hz i))

end Minlp.OnOffHull
