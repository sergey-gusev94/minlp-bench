module

public import Minlp.AllocationStationarySearch
public import Mathlib.Data.Fintype.Sum

@[expose] public section

/-!
# Checking a stationary allocation by rational arithmetic

A witness gives multipliers and rational combinations of equations
recovering each primal coordinate. These combinations check uniqueness
without requiring the original equality rows to be independent.
-/

namespace Minlp.AllocationStationary

open BoxRational Finset Sum

variable {V J : Type*} [Fintype V] [Fintype J] [DecidableEq V]
    (A : J → V → ℚ) (h : J → ℚ) (l u : V → ℚ) (Q : V → V → ℚ) (b : V → ℚ)
    (s : V → Option Bool)

/-- Free rows impose stationarity. A bound row instead fixes the corresponding entry. -/
def matrix : V ⊕ J → V ⊕ J → ℚ
  | inl i, inl k => if s i = none then Q i k else if i = k then 1 else 0
  | inl i, inr j => if s i = none then -A j i else 0
  | inr j, inl k => A j k
  | inr _, inr _ => 0

def rhs : V ⊕ J → ℚ
  | inl i => match s i with
    | none => b i
    | some false => l i
    | some true => u i
  | inr j => h j

def Solution (C : V ⊕ J → V ⊕ J → ℚ) (r : V ⊕ J → ℚ) (z : V ⊕ J → ℝ) : Prop :=
  ∀ i, (∑ k, (C i k : ℝ) * z k) = r i

theorem system (x : V → ℝ) (m : J → ℝ) :
    Solution (matrix A Q s) (rhs h l u b s) (Sum.elim x m) ↔
      (∀ i, s i = some false → x i = l i) ∧
      (∀ i, s i = some true → x i = u i) ∧
      (∀ j, (∑ i, (A j i : ℝ) * x i) = h j) ∧
      ∀ i, s i = none → grad Q b x i = ∑ j, (A j i : ℝ) * m j := by
  constructor
  · intro hs
    refine ⟨fun i hi => ?_,fun i hi => ?_,fun j => ?_,fun i hi => ?_⟩
    · simpa [rhs, matrix, Fintype.sum_sum_type, hi, apply_ite (Rat.cast : ℚ → ℝ), ite_mul] using hs (inl i)
    · simpa [rhs, matrix, Fintype.sum_sum_type, hi, apply_ite (Rat.cast : ℚ → ℝ), ite_mul] using hs (inl i)
    · simpa [rhs, matrix, Fintype.sum_sum_type] using hs (inr j)
    · have e := hs (inl i)
      simp [rhs, matrix, Fintype.sum_sum_type, hi] at e
      unfold grad
      linarith
  · rintro ⟨lo,hi,eqn,g⟩ (i | j)
    · cases e : s i with
      | none =>
        have he := g i e
        unfold grad at he
        simp [rhs, matrix, Fintype.sum_sum_type, e]
        linarith
      | some t =>
        cases t
        · simp [rhs, matrix, Fintype.sum_sum_type, e, apply_ite (Rat.cast : ℚ → ℝ), ite_mul, lo i e]
        · simp [rhs, matrix, Fintype.sum_sum_type, e, apply_ite (Rat.cast : ℚ → ℝ), ite_mul, hi i e]
    · simpa [rhs, matrix, Fintype.sum_sum_type] using eqn j

private theorem characterize (x : V → ℝ) :
    Stationary A h l u Q b s x ↔
      ∃ m : J → ℝ, Solution (matrix A Q s) (rhs h l u b s) (Sum.elim x m) := by
  simp only [system]
  constructor
  · rintro ⟨lo,hi,e,m,g⟩
    exact ⟨m,lo,hi,e,g⟩
  · rintro ⟨m,lo,hi,e,g⟩
    exact ⟨lo,hi,e,m,g⟩

variable (C : V ⊕ J → V ⊕ J → ℚ)

private def Rigid : Prop :=
  ∀ d : V ⊕ J → ℝ, (∀ i, (∑ k, (C i k : ℝ) * d k) = 0) → ∀ i, d (inl i) = 0

private theorem isolation (x : V → ℝ) (hx : Stationary A h l u Q b s x) :
    (∀ z, Stationary A h l u Q b s z → z = x) ↔ Rigid (matrix A Q s) := by
  obtain ⟨m,hm⟩ := (characterize A h l u Q b s x).mp hx
  constructor
  · intro hiso d hd i
    have hs : Stationary A h l u Q b s (fun k => x k + d (inl k)) := by
      refine (characterize A h l u Q b s _).mpr ⟨fun j => m j + d (inr j),fun k => ?_⟩
      have he : Sum.elim (fun k => x k + d (inl k)) (fun j => m j + d (inr j)) =
          Sum.elim x m + d := by ext (a|a) <;> rfl
      simp [he, mul_add, sum_add_distrib, hd, hm k]
    exact add_left_cancel (a := x i) ((congrFun (hiso _ hs) i).trans (add_zero _).symm)
  · intro hr z hz
    obtain ⟨v,hv⟩ := (characterize A h l u Q b s z).mp hz
    have hd := hr (Sum.elim z v - Sum.elim x m) (by
      intro i
      simp [mul_sub, sum_sub_distrib, hv i, hm i])
    exact funext fun i => sub_eq_zero.mp (hd i)

variable [DecidableEq J]

/-- Rows recover each primal coordinate from the linear system. -/
def Recovers (W : V → V ⊕ J → ℚ) : Prop :=
  ∀ i k, (∑ j, C j k * W i j) = if inl i = k then 1 else 0

private theorem recovery : Rigid C ↔ ∃ W, Recovers C W := by
  constructor
  · intro hr
    let L (i : V ⊕ J) : (V ⊕ J → ℝ) →ₗ[ℝ] ℝ :=
      { toFun d := ∑ k, (C i k : ℝ) * d k
        map_add' d e := by simp [mul_add, sum_add_distrib]
        map_smul' c d := by simp [-Fintype.sum_sum_type, mul_sum, mul_left_comm] }
    have combinations (i : V) : ∃ w : V ⊕ J → ℚ,
        ∀ k, (∑ j, C j k * w j) = if inl i = k then 1 else 0 := by
      let p : (V ⊕ J → ℝ) →ₗ[ℝ] ℝ := LinearMap.proj (inl i)
      have hk : ⨅ j, LinearMap.ker (L j) ≤ LinearMap.ker p := fun d hd =>
        hr d (fun j => (Submodule.mem_iInf _).mp hd j) i
      obtain ⟨m,hm⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp
        (mem_span_of_iInf_ker_le_ker hk)
      obtain ⟨f,one,_⟩ := strict_retraction (fun _ : Unit => (1 : ℝ)) (by simp)
      refine ⟨fun j => f (m j),fun k => ?_⟩
      have e : (∑ j, (C j k : ℝ) * m j) = if inl i = k then 1 else 0 := by
        have e' := congrArg (fun g : (V ⊕ J → ℝ) →ₗ[ℝ] ℝ => g (Pi.single k 1)) hm
        simpa [-Fintype.sum_sum_type, L, p, LinearMap.sum_apply, Pi.single_apply, mul_ite, mul_comm] using e'
      simpa only [map_sum, retract_mul, apply_ite f, one, map_zero] using congrArg f e
    choose W hW using combinations
    exact ⟨W,hW⟩
  · rintro ⟨W,hw⟩ d hd i
    calc
      d (inl i) = ∑ k, (∑ j, (C j k : ℝ) * (W i j : ℝ)) * d k := by
        have he (k) : (∑ j, (C j k : ℝ) * (W i j : ℝ)) = if inl i = k then 1 else 0 := by
          simpa [apply_ite (Rat.cast : ℚ → ℝ)] using congrArg (Rat.cast : ℚ → ℝ) (hw i k)
        simp [he, ite_mul]
      _ = ∑ j, (W i j : ℝ) * ∑ k, (C j k : ℝ) * d k := by
        simp only [sum_mul, mul_sum]
        rw [sum_comm]
        refine sum_congr rfl fun j _ => sum_congr rfl fun k _ => ?_
        ring
      _ = 0 := by simp [hd]

structure Witness (V J : Type*) where
  multiplier : J → ℚ
  recovery : V → V ⊕ J → ℚ

/-- All tests use only rational linear equations and comparisons. -/
def Valid (y : V → ℚ) (w : Witness V J) : Prop :=
  Canonical l u s ∧ (∀ i, l i ≤ y i ∧ y i ≤ u i) ∧
    (∀ i, s i = some false → y i = l i) ∧ (∀ i, s i = some true → y i = u i) ∧
    (∀ j, (∑ i, A j i * y i) = h j) ∧
    (∀ i, s i = none → slope Q b y i = ∑ j, A j i * w.multiplier j) ∧
    Recovers (matrix A Q s) w.recovery

instance (y : V → ℚ) (w : Witness V J) : Decidable (Valid A h l u Q b s y w) := by
  unfold Valid Canonical Recovers
  infer_instance

theorem candidate_iff (y : V → ℚ) :
    Candidate A h l u Q b s y ↔ ∃ w, Valid A h l u Q b s y w := by
  constructor
  · intro hy
    obtain ⟨m,hm⟩ := hy.multipliers
    obtain ⟨W,hW⟩ := (recovery _).mp
      ((isolation A h l u Q b s _ hy.stationary).mp hy.isolated)
    refine ⟨⟨m,W⟩,hy.canonical,fun i => ?_,fun i hi => ?_,fun i hi => ?_,fun j => ?_,hm,hW⟩
    · simpa using hy.feasible.1 i
    · exact_mod_cast hy.stationary.lower i hi
    · exact_mod_cast hy.stationary.upper i hi
    · exact_mod_cast hy.stationary.eqn j
  · rintro ⟨w,hc,hb,lo,hi,e,g,r⟩
    have hs : Stationary A h l u Q b s (fun i => (y i : ℝ)) := by
      refine ⟨fun i he => ?_,fun i he => ?_,fun j => ?_,?_⟩
      · exact_mod_cast lo i he
      · exact_mod_cast hi i he
      · exact_mod_cast e j
      · refine ⟨fun j => (w.multiplier j : ℝ),fun i he => ?_⟩
        rw [grad_cast]
        simp [g i he]
    exact ⟨hc,⟨fun i => by simpa using hb i,hs.eqn⟩,hs,
      (isolation A h l u Q b s _ hs).mpr ((recovery _).mpr ⟨_,r⟩),w.multiplier,g⟩

/-- Comparing against the accepted rational allocations suffices for
an exact support test. The equivalence also holds for empty domains. -/
theorem support_iff (symm : ∀ i j, Q i j = Q j i) (v : ℚ) :
    (∀ x, Feasible A h l u x → cost Q b x ≤ v) ↔
      ∀ s y w, Valid A h l u Q b s y w → value Q b y ≤ v := by
  constructor
  · intro hall s y w hw
    have hy := (candidate_iff A h l u Q b s y).mpr ⟨w,hw⟩
    simpa only [cost_cast, Rat.cast_le] using hall _ hy.feasible
  · intro hall x hx
    obtain ⟨s,y,hy,best⟩ := exists_candidate A h l u Q b symm ⟨x,hx⟩
    obtain ⟨w,hw⟩ := (candidate_iff A h l u Q b s y).mp hy
    exact (best x hx).trans ((cost_cast Q b y).trans_le (Rat.cast_le.mpr (hall s y w hw)))

end Minlp.AllocationStationary
