module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Binary balances with a small chord set

Leaf elimination and the exact enumeration bound in
`report/topics/finite-energy-cover/method.tex`. A column is an edge and a
row is a vertex. We use the leaf characterization of a finite forest.
The proofs work for arbitrary nonzero coefficients at leaves, including
weighted incidence matrices, with no restriction on the chord columns.
-/

noncomputable section
namespace Minlp.EnergyCover.Chords
open Finset

variable {V E : Type*} {A : V → E → ℝ} {S T : Finset E}
  {b : V → ℝ} {x z : E → Bool} {e : E} {v : V}

def bit (a : Bool) : ℝ := if a then 1 else 0

def load (A : V → E → ℝ) (S : Finset E) (x : E → Bool) (v : V) :=
  ∑ e ∈ S, A v e * bit (x e)

def Fits (A : V → E → ℝ) (S : Finset E) (b : V → ℝ) (x : E → Bool) :=
  ∀ v, load A S x v = b v

theorem scale (d : V → ℝ) (hd : ∀ v, d v ≠ 0) :
    Fits (fun v i => d v * A v i) S (fun v => d v * b v) x ↔ Fits A S b x := by
  simp only [Fits, load, mul_assoc, ← mul_sum, mul_right_inj' (hd _)]

def Leaf (A : V → E → ℝ) (S : Finset E) (e : E) (v : V) : Prop :=
  e ∈ S ∧ A v e ≠ 0 ∧ ∀ i ∈ S, i ≠ e → A v i = 0

def Forest (A : V → E → ℝ) (T : Finset E) :=
  ∀ S ⊆ T, S.Nonempty → ∃ e v, Leaf A S e v

theorem Leaf.forced (leaf : Leaf A S e v) (h : Fits A S b x) : A v e * bit (x e) = b v := by
  rw [← h v, load, sum_eq_single_of_mem e leaf.1]
  intro i hi ne
  rw [leaf.2.2 i hi ne, zero_mul]

variable [DecidableEq E]

/-- `z` holds the fixed chord values and the already peeled tree values.
A failed step rejects the pattern. The empty forest still checks all
residual rows, including isolated vertices. -/
inductive Trace (A : V → E → ℝ) :
    Finset E → (V → ℝ) → (E → Bool) → Option (E → Bool) → Prop
  | finish {b : V → ℝ} {z : E → Bool} : (∀ v, b v = 0) → Trace A ∅ b z (some z)
  | fail {b : V → ℝ} {z : E → Bool} : (∃ v, b v ≠ 0) → Trace A ∅ b z none
  | reject {S : Finset E} {b : V → ℝ} {z : E → Bool} {e : E} {v : V} : Leaf A S e v →
      (∀ a, A v e * bit a ≠ b v) → Trace A S b z none
  | step {S : Finset E} {b : V → ℝ} {z : E → Bool} {e : E} {v : V}
      {a : Bool} {out : Option (E → Bool)} : Leaf A S e v → A v e * bit a = b v →
      Trace A (S.erase e) (fun w => b w - A w e * bit a) (Function.update z e a) out →
      Trace A S b z out

theorem total (forest : Forest A T) (b : V → ℝ) (z : E → Bool) :
    ∃ out, Trace A T b z out := by
  classical
  induction T using Finset.strongInductionOn generalizing b z with
  | _ T ih =>
    rcases T.eq_empty_or_nonempty with rfl | ne
    · by_cases good : ∀ v, b v = 0
      · exact ⟨_, .finish good⟩
      · exact ⟨_, .fail (not_forall.mp good)⟩
    obtain ⟨e, v, leaf⟩ := forest T (Subset.refl _) ne
    by_cases hit : ∃ a, A v e * bit a = b v
    · obtain ⟨a, ha⟩ := hit
      obtain ⟨out, h⟩ := ih (T.erase e) (erase_ssubset leaf.1)
        (fun R hr => forest R (hr.trans (erase_subset _ _)))
        (fun w => b w - A w e * bit a) (Function.update z e a)
      exact ⟨out, .step leaf ha h⟩
    exact ⟨_, .reject leaf (not_exists.mp hit)⟩

private theorem peel (leaf : Leaf A S e v) {a : Bool} (ha : A v e * bit a = b v) :
    Fits A (S.erase e) (fun w => b w - A w e * bit a) x ∧
      (∀ i ∉ S.erase e, x i = Function.update z e a i) ↔
    Fits A S b x ∧ (∀ i ∉ S, x i = z i) := by
  have balance (he : x e = a) :
      Fits A (S.erase e) (fun w => b w - A w e * bit a) x ↔ Fits A S b x := by
    apply forall_congr'
    intro w
    rw [load, load, ← add_sum_erase S _ leaf.1, he, eq_sub_iff_add_eq, add_comm]
  constructor
  · rintro ⟨h, fixed⟩
    have he : x e = a := by simpa using fixed e (notMem_erase e S)
    refine ⟨(balance he).mp h, fun i hi => ?_⟩
    have ne : i ≠ e := by rintro rfl; exact hi leaf.1
    simpa [ne] using fixed i (fun h => hi (mem_of_mem_erase h))
  · rintro ⟨h, fixed⟩
    have bitEq := mul_left_cancel₀ leaf.2.1 ((leaf.forced h).trans ha.symm)
    have he : x e = a := by
      have inj : Function.Injective bit := by intro u w; cases u <;> cases w <;> simp [bit]
      exact inj bitEq
    refine ⟨(balance he).mpr h, fun i hi => ?_⟩
    by_cases ne : i = e
    · simpa [ne] using he
    simpa [ne] using fixed i (fun hin => hi (mem_erase.mpr ⟨ne, hin⟩))

theorem Trace.correct {out : Option (E → Bool)} (run : Trace A S b z out) (x : E → Bool) :
    out = some x ↔ Fits A S b x ∧ (∀ i ∉ S, x i = z i) := by
  induction run with
  | @finish b z h =>
    simp only [Option.some.injEq, Fits, load, sum_empty, h, implies_true, true_and,
      notMem_empty, not_false_eq_true, true_implies]
    exact ⟨fun eq => eq ▸ fun _ => rfl, fun eq => (funext eq).symm⟩
  | fail h =>
    obtain ⟨v, hv⟩ := h
    exact ⟨by simp, fun h => (hv (by simpa [load] using (h.1 v).symm)).elim⟩
  | reject leaf miss => exact ⟨by simp, fun h => (miss _ (leaf.forced h.1)).elim⟩
  | step leaf ha _ ih => exact ih.trans (peel leaf ha)


variable [Fintype E]

def seed (u : ↥(Tᶜ) → Bool) (e : E) :=
  if h : e ∈ Tᶜ then u ⟨e, h⟩ else false

def pattern (T : Finset E) (x : E → Bool) (e : ↥(Tᶜ)) := x e

/-- Subtract the known chord loads before starting the peel. -/
def extend (forest : Forest A T) (b : V → ℝ) (u : ↥(Tᶜ) → Bool) :=
  (total forest (fun w => b w - load A Tᶜ (seed u) w) (seed u)).choose

theorem extension (forest : Forest A T) (u : ↥(Tᶜ) → Bool) :
    extend forest b u = some x ↔ Fits A univ b x ∧ pattern T x = u := by
  have h := (total forest (fun w => b w - load A Tᶜ (seed u) w) (seed u)).choose_spec
  rw [extend, h.correct x]
  have eq : (∀ i ∉ T, x i = seed u i) ↔ pattern T x = u := by
    constructor
    · intro fixed
      funext i
      simpa [pattern, seed, i.property] using fixed i (mem_compl.mp i.property)
    · rintro rfl i hi
      simp [seed, pattern, hi]
  rw [eq]
  refine and_congr_left fun he => ?_
  apply forall_congr'
  intro w
  have heq : load A Tᶜ (seed u) w = load A Tᶜ x w := by
    refine sum_congr rfl fun i hi => ?_
    rw [(eq.mpr he i (mem_compl.mp hi)).symm]
  dsimp only
  rw [heq, eq_sub_iff_add_eq, load, load, load, sum_add_sum_compl]

theorem unique_extension (forest : Forest A T) {y : E → Bool}
    (hx : Fits A univ b x) (hy : Fits A univ b y) (eq : pattern T x = pattern T y) : x = y :=
  Option.some.inj (((extension forest _).mpr ⟨hx, eq⟩).symm.trans
    ((extension forest _).mpr ⟨hy, rfl⟩))

theorem complete (forest : Forest A T) (hx : Fits A univ b x) :
    ∃! u, extend forest b u = some x := by
  refine ⟨_, (extension forest _).mpr ⟨hx, rfl⟩, fun u h => ?_⟩
  exact ((extension forest u).mp h).2.symm

/-- Exactly one trial for each of the `2^κ` chord patterns. -/
theorem trials (T : Finset E) : Fintype.card (↥(Tᶜ) → Bool) = 2 ^ (Tᶜ).card := by
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe]

/-- The result is a finite cover suitable for filtering by other constraints
and minimizing even a nonseparable objective. -/
theorem chords (forest : Forest A T) (b : V → ℝ) :
    ∃ C : Finset (E → Bool), (∀ x, x ∈ C ↔ Fits A univ b x) ∧ C.card ≤ 2 ^ (Tᶜ).card := by
  classical
  let C := univ.filter (Fits A univ b)
  have hc (x) : x ∈ C ↔ Fits A univ b x := by simp [C]
  refine ⟨C, hc, ?_⟩
  rw [← trials T, ← Fintype.card_coe]
  exact Fintype.card_le_of_injective (fun x : ↥C => pattern T x.val) fun x y eq =>
    Subtype.ext (unique_extension forest ((hc x).mp x.property) ((hc y).mp y.property) eq)

end Minlp.EnergyCover.Chords
