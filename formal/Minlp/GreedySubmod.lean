module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Fin.Tuple.Sort
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Greedy lower bounds for submodular set functions

See `report/theory/two-hub-indicator-submodularity/details.tex`.
An order maps each element to its rank. The same summation identity
proves optimality of a sorted order in the Lovász extension and recovers
a prefix whose value is no greater than that extension.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.GreedySubmod

variable {ι : Type*} [Fintype ι]

def greedy (f : Set ι → ℝ) (σ : ι ≃ Fin (Fintype.card ι)) (i : ι) : ℝ :=
  f (insert i {j | σ j < σ i}) - f {j | σ j < σ i}

variable (f : Set ι → ℝ) (σ : ι ≃ Fin (Fintype.card ι))

def first (k : ℕ) : Set ι := {i | (σ i).val < k}

theorem first_zero : first σ 0 = ∅ := by ext; simp [first]

theorem first_insert (i : ι) :
    first σ ((σ i).val + 1) = insert i (first σ (σ i).val) := by
  ext j
  simp only [first, Set.mem_ofPred_eq, Set.mem_insert_iff, Nat.lt_succ_iff]
  rw [le_iff_eq_or_lt, Fin.val_inj, σ.injective.eq_iff]

theorem greedy_first (i : ι) :
    greedy f σ i = f (first σ ((σ i).val + 1)) - f (first σ (σ i).val) := by
  rw [first_insert]
  rfl

def partialSum (w : ι → ℝ) (k : ℕ) : ℝ :=
  ∑ i with i ∈ first σ k, w i

private theorem partial_zero (w : ι → ℝ) : partialSum σ w 0 = 0 := by
  simp [partialSum, first_zero]

private theorem partial_all (w : ι → ℝ) : partialSum σ w (Fintype.card ι) = ∑ i, w i := by
  simp [partialSum, first]

private theorem partial_step (w : ι → ℝ) (i : ι) :
    partialSum σ w ((σ i).val + 1) = w i + partialSum σ w (σ i).val := by
  have eq : (univ.filter fun j => j ∈ first σ ((σ i).val + 1)) =
      insert i (univ.filter fun j => j ∈ first σ (σ i).val) := by
    ext j
    simp [first_insert]
  unfold partialSum
  rw [eq, sum_insert (by simp [first])]

private theorem step (k : ℕ) (hk : k < Fintype.card ι) :
    ∃ i, (σ i).val = k := ⟨σ.symm ⟨k,hk⟩, by simp⟩

/-- Every prefix saturates its associated bound. -/
theorem telescoping (k : ℕ) (hk : k ≤ Fintype.card ι) :
    f ∅ + partialSum σ (greedy f σ) k = f (first σ k) := by
  induction k with
  | zero => simp [first_zero, partial_zero]
  | succ k ih =>
    obtain ⟨i,rfl⟩ := step σ k hk
    rw [partial_step, greedy_first]
    linarith [ih (σ i).isLt.le]

private theorem subset (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    (A : Set ι) (k : ℕ) (hk : k ≤ Fintype.card ι) :
    f ∅ + partialSum σ (fun i => greedy f σ i * (if i ∈ A then 1 else 0)) k ≤
      f (A ∩ first σ k) := by
  induction k with
  | zero => simp [first_zero, partial_zero]
  | succ k ih =>
    obtain ⟨i,rfl⟩ := step σ k hk
    specialize ih (σ i).isLt.le
    rw [partial_step, first_insert]
    set P := first σ (σ i).val
    by_cases hi : i ∈ A
    · have h₁ : (A ∩ insert i P) ∩ P = A ∩ P := by grind
      have h₂ : (A ∩ insert i P) ∪ P = insert i P := by grind
      have h := sub (A ∩ insert i P) P
      rw [h₁, h₂] at h
      have e : greedy f σ i = f (insert i P) - f P := rfl
      rw [e, ite_eq_left hi, mul_one]
      linarith
    · have h : A ∩ insert i P = A ∩ P := by grind
      simpa [hi, h] using ih

/-- Every greedy vector gives a lower bound at every Boolean point. -/
theorem row (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    (σ : ι ≃ Fin (Fintype.card ι)) (A : Set ι) :
    f ∅ + ∑ i, greedy f σ i * (if i ∈ A then 1 else 0) ≤ f A := by
  have h := subset f σ sub A (Fintype.card ι) le_rfl
  have e : A ∩ first σ (Fintype.card ι) = A := by ext; simp [first]
  rwa [e, partial_all] at h

/-- Any tie breaking that keeps the values nonincreasing is allowed. -/
def Sorted (ρ : ι → ℝ) : Prop := ∀ i j, σ i ≤ σ j → ρ j ≤ ρ i

theorem schedule (ρ : ι → ℝ) : ∃ σ, Sorted σ ρ := by
  let e := Fintype.equivFin ι
  let g := fun i => -ρ (e.symm i)
  let π := Tuple.sort g
  refine ⟨e.trans π.symm, fun i j hij => ?_⟩
  have h := Tuple.monotone_sort g (a := π.symm (e i)) (b := π.symm (e j)) hij
  change -ρ (e.symm (π (π.symm (e i)))) ≤ -ρ (e.symm (π (π.symm (e j)))) at h
  simpa using h

/-- Heights in descending order with an initial 1 and a final 0.
This convention covers the empty ground set. -/
def height (ρ : ι → ℝ) : ℕ → ℝ
  | 0 => 1
  | k+1 => if h : k < Fintype.card ι then ρ (σ.symm ⟨k,h⟩) else 0

theorem height_rank (ρ : ι → ℝ) (i : ι) : height σ ρ ((σ i).val + 1) = ρ i := by
  simp [height]

theorem height_last (ρ : ι → ℝ) : height σ ρ (Fintype.card ι + 1) = 0 := by
  simp [height]

theorem heights {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) :
    Antitone (height σ ρ) := by
  intro a b hab
  cases b with
  | zero => obtain rfl := Nat.eq_zero_of_le_zero hab; exact le_rfl
  | succ b =>
    cases a with
    | zero => simp only [height]; split; exact (hρ _).2; exact zero_le_one
    | succ a =>
      simp only [height]
      have h := Nat.le_of_succ_le_succ hab
      split
      · next hb =>
        rw [dite_eq_left (h.trans_lt hb)]
        apply ord
        simp [h]
      · split
        · exact (hρ _).1
        · exact le_rfl

/-- The prefix is exactly the superlevel set throughout this interval.
Repeated heights give empty intervals. -/
theorem threshold {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1)
    (k : ℕ) {s : ℝ} (hs : s ∈ Set.Ioc (height σ ρ (k+1)) (height σ ρ k)) :
    first σ k = {i | s ≤ ρ i} := by
  ext i
  change (σ i).val < k ↔ s ≤ ρ i
  rw [← height_rank σ ρ i]
  exact ⟨fun h => hs.2.trans (heights σ ord hρ h), fun h => by
    by_contra! hn
    exact hs.1.not_ge (h.trans (heights σ ord hρ (Nat.succ_le_succ hn)))⟩

/-- The nonempty threshold intervals partition (0,1]. -/
theorem partition {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1)
    {s : ℝ} (hs : s ∈ Set.Ioc (0:ℝ) 1) :
    ∃! k, k ≤ Fintype.card ι ∧ s ∈ Set.Ioc (height σ ρ (k+1)) (height σ ρ k) := by
  have hex : ∃ k, height σ ρ (k+1) < s :=
    ⟨Fintype.card ι, by rw [height_last]; exact hs.1⟩
  have ha := Nat.find_spec hex
  have hb : s ≤ height σ ρ (Nat.find hex) := by
    generalize he : Nat.find hex = n
    cases n with
    | zero => exact hs.2
    | succ n =>
      have hn : n < Nat.find hex := he.symm ▸ Nat.lt_succ_self _
      exact le_of_not_gt (Nat.find_min hex hn)
  refine ⟨Nat.find hex, ⟨Nat.find_min' hex (by rw [height_last]; exact hs.1), ha, hb⟩, ?_⟩
  intro k hk
  exact le_antisymm (le_of_not_gt fun h => ha.not_ge (hk.2.2.trans (heights σ ord hρ h)))
    (Nat.find_min' hex hk.2.1)

def gap (ρ : ι → ℝ) (k : ℕ) := height σ ρ k - height σ ρ (k+1)

theorem gap_nonneg {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1)
    (k : ℕ) : 0 ≤ gap σ ρ k := sub_nonneg.mpr (heights σ ord hρ (Nat.le_succ k))

theorem gap_sum (ρ : ι → ℝ) : ∑ k ∈ range (Fintype.card ι + 1), gap σ ρ k = 1 := by
  simp only [gap, sum_range_sub', height_last]
  simp [height]

/-- Summation by parts, leaving the last prefix with the remaining height. -/
private theorem layers (w ρ : ι → ℝ) (k : ℕ) (hk : k ≤ Fintype.card ι) :
    (∑ j ∈ range k, partialSum σ w j * gap σ ρ j) + partialSum σ w k * height σ ρ k =
      partialSum σ (fun i => w i * ρ i) k := by
  induction k with
  | zero => simp [partial_zero]
  | succ k ih =>
    obtain ⟨i,rfl⟩ := step σ k hk
    rw [sum_range_succ, partial_step, partial_step, ← ih (σ i).isLt.le, gap, height_rank]
    ring

theorem layers_sum (w ρ : ι → ℝ) :
    (∑ k ∈ range (Fintype.card ι + 1), partialSum σ w k * gap σ ρ k) =
      ∑ i, w i * ρ i := by
  rw [sum_range_succ, gap, height_last, sub_zero, layers σ w ρ _ le_rfl, partial_all]

theorem layers_bound (w ρ : ι → ℝ) (ord : Sorted σ ρ)
    (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) {c : ℝ}
    (bound : ∀ k, k ≤ Fintype.card ι → c ≤ partialSum σ w k) :
    c ≤ ∑ i, w i * ρ i := by
  rw [← layers_sum σ w ρ]
  calc
    c = ∑ k ∈ range (Fintype.card ι + 1), c * gap σ ρ k := by
      rw [← mul_sum, gap_sum, mul_one]
    _ ≤ _ := sum_le_sum fun k hk =>
      mul_le_mul_of_nonneg_right (bound k (Nat.le_of_lt_succ (mem_range.mp hk)))
        (gap_nonneg σ ord hρ k)

/-- The least prefix of a sorted order costs no more than the
corresponding affine function at the fractional point. -/
theorem recover (ρ : ι → ℝ) (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) :
    ∃ k ≤ Fintype.card ι, f (first σ k) ≤ f ∅ + ∑ i, greedy f σ i * ρ i := by
  obtain ⟨k, hk, h⟩ := (range (Fintype.card ι + 1)).exists_min_image
    (fun j => f (first σ j)) (by simp)
  refine ⟨k, Nat.le_of_lt_succ (mem_range.mp hk), ?_⟩
  have b (j : ℕ) (hj : j ≤ Fintype.card ι) :
      f (first σ k) - f ∅ ≤ partialSum σ (greedy f σ) j := by
    have hm := h j (mem_range.mpr (Nat.lt_succ_of_le hj))
    linarith [telescoping f σ j hj]
  linarith [layers_bound σ (greedy f σ) ρ ord hρ b]

theorem ceiling (ρ : ι → ℝ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) :
    ∃ (σ : ι ≃ Fin (Fintype.card ι)) (A : Set ι),
      f A ≤ f ∅ + ∑ i, greedy f σ i * ρ i := by
  obtain ⟨σ,ord⟩ := schedule ρ
  obtain ⟨k,_,h⟩ := recover f σ ρ ord hρ
  exact ⟨σ, first σ k, h⟩

def plane (ρ : ι → ℝ) := f ∅ + ∑ i, greedy f σ i * ρ i

theorem plane_zero : plane f σ 0 = f ∅ := by simp [plane]

/-- Any order that puts members of A first gives the exact value at
the indicator of A, including A empty and A equal to the whole set. -/
theorem indicator (A : Set ι) (ord : Sorted σ (fun i => if i ∈ A then 1 else 0)) :
    plane f σ (fun i => if i ∈ A then 1 else 0) = f A := by
  have hρ : ∀ i, (if i ∈ A then 1 else 0) ∈ Set.Icc (0:ℝ) 1 := by
    intro i
    by_cases hi : i ∈ A <;> simp [hi]
  obtain ⟨k,⟨hk,hs⟩,_⟩ := partition σ ord hρ (s := 1) ⟨zero_lt_one, le_rfl⟩
  have e : first σ k = A := by
    rw [threshold σ ord hρ k hs]
    ext i
    by_cases hi : i ∈ A <;> simp [hi]
  simpa only [plane, partialSum, e, sum_filter, mul_ite, mul_one, mul_zero] using
    telescoping f σ k hk

/-- For a sorted order this is the average over uniform thresholds in (0,1].
Each interval's length is its probability and its value is given by `threshold`. -/
theorem average (ρ : ι → ℝ) :
    plane f σ ρ = ∑ k ∈ range (Fintype.card ι + 1), f (first σ k) * gap σ ρ k := by
  have e (k : ℕ) (hk : k ∈ range (Fintype.card ι + 1)) :
      f (first σ k) * gap σ ρ k =
      f ∅ * gap σ ρ k + partialSum σ (greedy f σ) k * gap σ ρ k := by
    rw [← telescoping f σ k (Nat.le_of_lt_succ (mem_range.mp hk)), add_mul]
  rw [sum_congr rfl e, sum_add_distrib, ← mul_sum, gap_sum, mul_one, layers_sum]
  rfl

/-- A sorted order attains the Lovász extension. Applying the layer bound
to the difference of the two vectors reduces comparison to the ordinary
subset inequalities on the sorted prefixes. -/
theorem maximum (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1)
    (τ : ι ≃ Fin (Fintype.card ι)) : plane f τ ρ ≤ plane f σ ρ := by
  have h (k : ℕ) (hk : k ≤ Fintype.card ι) :
      0 ≤ partialSum σ (fun i => greedy f σ i - greedy f τ i) k := by
    have hτ := row f sub τ (first σ k)
    have e := telescoping f σ k hk
    simp only [partialSum, sum_sub_distrib, sum_filter, mul_ite, mul_one, mul_zero] at hτ e ⊢
    linarith
  have diff := layers_bound σ _ ρ ord hρ h
  simp only [sub_mul, sum_sub_distrib] at diff
  exact add_le_add_right (sub_nonneg.mp diff) _

/-- Exact separation of the greedy rows requires only one sorted order.
Every such row is tight at the zero vector. -/
theorem separate (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) (η : ℝ) :
    (∀ τ, plane f τ ρ ≤ η) ↔ plane f σ ρ ≤ η :=
  ⟨fun h => h σ, fun h τ => (maximum f σ sub ord hρ τ).trans h⟩

/-- A uniform bound on the discrete costs gives a strict upper face
for the bounded LP. -/
theorem upper (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    {E : ℝ} (bound : ∀ A, f A ≤ E)
    {ρ : ι → ℝ} (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) :
    plane f σ ρ ≤ E := by
  obtain ⟨τ,ho⟩ := schedule ρ
  apply (maximum f τ sub ho hρ σ).trans
  rw [average]
  calc
    _ ≤ ∑ k ∈ range (Fintype.card ι + 1), E * gap τ ρ k :=
      sum_le_sum fun k _ => mul_le_mul_of_nonneg_right (bound _) (gap_nonneg τ ho hρ k)
    _ = _ := by rw [← mul_sum, gap_sum, mul_one]

def lpValues : Set ℝ :=
  {v | ∃ ρ : ι → ℝ, (∀ i, ρ i ∈ Set.Icc (0:ℝ) 1) ∧ ∀ σ, plane f σ ρ ≤ v}

theorem embed (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B) (A : Set ι) :
    f A ∈ lpValues f :=
  ⟨fun i => if i ∈ A then 1 else 0,
    fun i => by by_cases hi : i ∈ A <;> simp [hi], fun τ => row f sub τ A⟩

theorem round {v : ℝ} (hv : v ∈ lpValues f) : ∃ A, f A ≤ v := by
  obtain ⟨ρ,hρ,rows⟩ := hv
  obtain ⟨τ,A,hA⟩ := ceiling f ρ hρ
  exact ⟨A, hA.trans (rows τ)⟩

/-- Each optimal LP point yields a minimizing prefix of any order sorting it. -/
theorem recover_optimum (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    {ρ : ι → ℝ} (ord : Sorted σ ρ) (hρ : ∀ i, ρ i ∈ Set.Icc (0:ℝ) 1)
    {v : ℝ} (rows : ∀ τ, plane f τ ρ ≤ v) (opt : IsLeast (lpValues f) v) :
    ∃ k ≤ Fintype.card ι, f (first σ k) = v := by
  obtain ⟨k,hk,h⟩ := recover f σ ρ ord hρ
  exact ⟨k, hk, (h.trans (rows σ)).antisymm (opt.2 (embed f sub _))⟩

theorem exact_minimum (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B) (u : ℝ) :
    IsLeast (Set.range f) u ↔ IsLeast (lpValues f) u := by
  constructor
  · rintro ⟨⟨A,rfl⟩,lower⟩
    refine ⟨embed f sub A, fun v hv => ?_⟩
    obtain ⟨B,hB⟩ := round f hv
    exact (lower (Set.mem_range_self B)).trans hB
  · rintro ⟨hu,lower⟩
    obtain ⟨A,hA⟩ := round f hu
    refine ⟨⟨A,hA.antisymm (lower (embed f sub A))⟩, ?_⟩
    rintro _ ⟨B,rfl⟩
    exact lower (embed f sub B)

/-- The greedy rows already imply a lower bound on the LP objective. -/
theorem lp_lower {E : ℝ} (bound : ∀ A, -E ≤ f A) {v : ℝ} (hv : v ∈ lpValues f) :
    -E ≤ v := by
  obtain ⟨A,h⟩ := round f hv
  exact (bound A).trans h

/-- Adding the upper face at E+1 preserves the minimum and leaves that
constraint slack at every optimum. -/
theorem bounded_minimum (sub : ∀ A B, f (A ∩ B) + f (A ∪ B) ≤ f A + f B)
    {E : ℝ} (bound : ∀ A, f A ≤ E) (u : ℝ) :
    IsLeast (lpValues f ∩ Set.Iic (E + 1)) u ↔ IsLeast (Set.range f) u ∧ u < E + 1 := by
  have e : E < E + 1 := by linarith
  constructor
  · rintro ⟨⟨hu,_⟩,lo⟩
    have small (A : Set ι) : u ≤ f A := lo ⟨embed f sub A, (bound A).trans e.le⟩
    obtain ⟨A,hA⟩ := round f hu
    refine ⟨⟨⟨A,hA.antisymm (small A)⟩, ?_⟩, ((small A).trans (bound A)).trans_lt e⟩
    rintro _ ⟨B,rfl⟩
    exact small B
  · rintro ⟨opt,h⟩
    have h' := (exact_minimum f sub u).mp opt
    exact ⟨⟨h'.1,h.le⟩, fun _ hv => h'.2 hv.1⟩

end Minlp.GreedySubmod
