module

public import Minlp.LineCells
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Counting budget-star cells

Insert the vertical lines first. Every old label that splits across a new
line also occurs on the line itself, by interpolation. Restricting the old
forms to that line turns them into univariate tests. The argument allows
parallel and coincident lines, constant forms and patterns supported only
on boundaries.
-/

noncomputable section
namespace Minlp.LineCells
open Finset

variable {I : Type*} (a b c : I → ℝ)

private def mix (x y : ℝ × ℝ) (t : ℝ) : ℝ × ℝ :=
  ((1-t)*x.1 + t*y.1, (1-t)*x.2 + t*y.2)

private theorem mix_eval (x y : ℝ × ℝ) (t : ℝ) (i : I) :
    eval a b c i (mix x y t) = (1-t)*eval a b c i x + t*eval a b c i y := by
  unfold eval mix
  dsimp only
  ring

private theorem crossing {s : Finset I} {i : I} {x y : ℝ × ℝ}
    (eq : pattern a b c s x = pattern a b c s y)
    (hx : eval a b c i x < 0) (hy : 0 ≤ eval a b c i y) :
    ∃ z, eval a b c i z = 0 ∧ pattern a b c s z = pattern a b c s x := by
  let t := -eval a b c i x / (eval a b c i y - eval a b c i x)
  have h : 0 < eval a b c i y - eval a b c i x := by linarith
  have ht : 0 < t := div_pos (neg_pos.mpr hx) h
  have ht' : 0 ≤ 1-t := sub_nonneg.mpr ((div_le_iff₀ h).mpr (by linarith))
  refine ⟨mix x y t, ?_, filter_congr fun j hj => ?_⟩
  · rw [mix_eval]
    have e : t * (eval a b c i y - eval a b c i x) = -eval a b c i x :=
      div_mul_cancel₀ _ h.ne'
    linarith only [e]
  · have same : 0 ≤ eval a b c j x ↔ 0 ≤ eval a b c j y := by
      have iff : j ∈ pattern a b c s x ↔ j ∈ pattern a b c s y := by rw [eq]
      simpa only [pattern, mem_filter, hj, true_and] using iff
    rw [mix_eval]
    by_cases p : 0 ≤ eval a b c j x
    · exact iff_of_true (add_nonneg (mul_nonneg ht' p) (mul_nonneg ht.le (same.mp p))) p
    · exact iff_of_false (not_le.mpr (add_neg_of_nonpos_of_neg
        (mul_nonpos_of_nonneg_of_nonpos ht' (le_of_not_ge p))
        (mul_neg_of_pos_of_neg ht (lt_of_not_ge (mt same.mpr p))))) p

variable [DecidableEq I]

private theorem growth (s : Finset I) (i : I) (cuts : Finset (Finset I))
    (onLine : ∀ z, eval a b c i z = 0 → (a i ≠ 0 ∨ b i ≠ 0) →
      pattern a b c s z ∈ cuts) :
    (patterns a b c (insert i s)).card ≤ (patterns a b c s).card + cuts.card := by
  classical
  let A := (patterns a b c s).filter fun u =>
    ∃ p, pattern a b c s p = u ∧ 0 ≤ eval a b c i p
  let B := (patterns a b c s).filter fun u =>
    ∃ p, pattern a b c s p = u ∧ eval a b c i p < 0
  have sub : patterns a b c (insert i s) ⊆ A.image (insert i) ∪ B := by
    intro u hu
    obtain ⟨p,rfl⟩ := (mem_patterns a b c).mp hu
    have old : pattern a b c s p ∈ patterns a b c s := (mem_patterns a b c).mpr ⟨p,rfl⟩
    rw [pattern, filter_insert]
    split
    next h => exact mem_union_left _ (mem_image.mpr
      ⟨_, mem_filter.mpr ⟨old,p,rfl,h⟩,rfl⟩)
    next h => exact mem_union_right _ (mem_filter.mpr ⟨old,p,rfl,lt_of_not_ge h⟩)
  have inside : A ∪ B ⊆ patterns a b c s :=
    union_subset (filter_subset _ _) (filter_subset _ _)
  have shared : A ∩ B ⊆ cuts := by
    intro u hu
    obtain ⟨ha,hb⟩ := mem_inter.mp hu
    obtain ⟨x,xx,hx⟩ := (mem_filter.mp hb).2
    obtain ⟨y,yy,hy⟩ := (mem_filter.mp ha).2
    obtain ⟨z,hz,eq⟩ := crossing a b c (xx.trans yy.symm) hx hy
    rw [← xx, ← eq]
    apply onLine z hz
    by_contra! h
    simp [eval,h.1,h.2] at hx hy
    exact hx.not_ge hy
  calc
    _ ≤ _ := card_le_card sub
    _ ≤ (A.image (insert i)).card + B.card := card_union_le _ _
    _ ≤ A.card + B.card := Nat.add_le_add_right card_image_le _
    _ = _ := (card_union_add_card_inter A B).symm
    _ ≤ _ := Nat.add_le_add (card_le_card inside) (card_le_card shared)

/-- When all forms ignore the multiplier, at most one old pattern
can split at each insertion. -/
theorem vertical (v : Finset I) (hv : ∀ i ∈ v, b i = 0) :
    (patterns a b c v).card ≤ 1 + v.card := by
  classical
  induction v using Finset.induction_on with
  | empty =>
    simp only [card_empty, Nat.add_zero]
    exact (card_le_card (filter_subset _ (∅ : Finset I).powerset)).trans (by simp)
  | @insert i s hi ih =>
    have bi := hv i (mem_insert_self _ _)
    have bs (j) (hj : j ∈ s) := hv j (mem_insert_of_mem hj)
    let q : ℝ × ℝ := (-c i / a i, 0)
    have step := growth a b c s i {pattern a b c s q} (by
      intro z hz nz
      have an := nz.resolve_right (not_not.mpr bi)
      have h : z.1 = q.1 := by
        simp only [eval, bi, zero_mul, add_zero] at hz
        apply (eq_div_iff an).mpr
        linarith
      apply mem_singleton.mpr
      exact filter_congr fun j hj => by simp only [eval, bs _ hj, zero_mul, h])
    rw [card_singleton] at step
    rw [card_insert_of_notMem hi]
    exact step.trans (by rw [← Nat.add_assoc]; exact Nat.add_le_add_right (ih bs) _)

private def line (q d : ℝ × ℝ) (t : ℝ) : ℝ × ℝ := (q.1 + d.1*t, q.2 + d.2*t)

omit [DecidableEq I] in
private theorem restrict (s : Finset I) (q d : ℝ × ℝ) (t : ℝ) :
    pattern a b c s (line q d t) =
    pattern (fun i => a i*d.1 + b i*d.2) 0 (fun i => eval a b c i q) s (t,0) := by
  refine filter_congr fun i _ => ?_
  simp only [eval, line, Pi.zero_apply]
  have e : a i * (q.1 + d.1*t) + b i * (q.2 + d.2*t) + c i =
      (a i*d.1 + b i*d.2)*t + 0 * 0 + (a i*q.1 + b i*q.2 + c i) := by ring
  rw [e]

private theorem growth_le (s : Finset I) (i : I) :
    (patterns a b c (insert i s)).card ≤ (patterns a b c s).card + (1+s.card) := by
  obtain ⟨q,d,h⟩ : ∃ q d, ∀ z, eval a b c i z = 0 → (a i ≠ 0 ∨ b i ≠ 0) →
      ∃ t, z = line q d t := by
    by_cases bi : b i = 0
    · refine ⟨(-c i / a i,0), (0,1), fun z hz nz => ⟨z.2, Prod.ext ?_ ?_⟩⟩
      · simp only [line, zero_mul, add_zero]
        apply (eq_div_iff (nz.resolve_right (not_not.mpr bi))).mpr
        simp only [eval, bi, zero_mul, add_zero] at hz
        linarith
      · simp [line]
    · refine ⟨(0,-c i / b i), (1,-a i / b i), fun z hz _ => ⟨z.1, Prod.ext ?_ ?_⟩⟩
      · simp [line]
      · simp only [line]
        unfold eval at hz
        field_simp
        linarith
  let A (j : I) := a j*d.1 + b j*d.2
  let C (j : I) := eval a b c j q
  refine (growth a b c s i (patterns A 0 C s) ?_).trans
    (Nat.add_le_add_left (vertical A 0 C s (by simp)) _)
  intro z hz nz
  obtain ⟨t,rfl⟩ := h z hz nz
  exact (mem_patterns _ _ _).mpr ⟨(t,0),(restrict a b c s q d t).symm⟩

/-- The bound counts closed cells sufficient to cover the whole plane.
Intersecting the cover with any rectangle or segment cannot increase this count. -/
theorem card_le (v s : Finset I) (hv : ∀ i ∈ v, b i = 0) :
    (patterns a b c (v ∪ s)).card ≤
      1 + v.card + s.card + s.card.choose 2 + s.card * v.card := by
  induction s using Finset.induction_on with
  | empty => simpa using vertical a b c v hv
  | @insert i t hi ih =>
    rw [union_insert, card_insert_of_notMem hi, Nat.choose_succ_succ, Nat.choose_one_right,
      Nat.succ_mul]
    rw [show Nat.succ 1 = 2 by rfl]
    have bound := growth_le a b c (v ∪ t) i
    have sub := card_union_le v t
    omega

end Minlp.LineCells
