module

public import Minlp.RationalPolytopeQP

@[expose] public section

/-!
# Rational records for a finite cover of fixed-mask quadratic programs

An index may include a core mode and a full activation mask. Each job
supplies either a rational point and multipliers, or multipliers refuting
feasibility. Comparing only the accepted costs gives a rational optimizer.
The proof uses sublevel equivalence, exactly the interface of the signed
feature reduction in `ActivationCovers`.
-/

open Finset

namespace Minlp.RationalPolytopeQP

/-- The linear term uses the convention `-2 bᵀ x`. -/
structure Program (I J : Type*) where
  rows : Rows I J
  Q : I → I → ℚ
  b : I → ℚ
  k : ℚ

/-- For an infeasible program only the dual vector is used. -/
structure Witness (I J : Type*) where
  feasible : Bool
  x : I → ℚ
  u : J → ℚ

variable {I J K T : Type*} [Fintype I]

namespace Program

variable (P : Program I J)

noncomputable def eval (y : I → ℝ) := BoxRational.cost P.Q P.b y + P.k
def value (x : I → ℚ) := BoxRational.value P.Q P.b x + P.k

theorem eval_cast (x : I → ℚ) : P.eval (fun i => (x i : ℝ)) = (P.value x : ℝ) := by
  simp only [eval, value, BoxRational.cost_cast, Rat.cast_add]

section Mask

variable [DecidableEq I] [DecidableEq K] (coord : K → I) (lo hi fee : K → ℚ)
  (M : Finset K)

/-- Fix the indicators, add the activation charges and impose the corresponding
private intervals. All original rows, including any equalities, remain. -/
def mask : Program I (J ⊕ K ⊕ K) where
  rows := {
    lhs := Sum.elim P.rows.lhs
      (Sum.elim (fun k => Pi.single (coord k) 1) (fun k => Pi.single (coord k) (-1)))
    rhs := Sum.elim P.rows.rhs (Sum.elim (fun k => if k ∈ M then lo k else 0)
      (fun k => -(if k ∈ M then hi k else 0))) }
  Q := P.Q
  b := P.b
  k := P.k + ∑ k ∈ M, fee k

theorem mask_domain (y : I → ℝ) :
    y ∈ (P.mask coord lo hi fee M).rows.domain ↔ y ∈ P.rows.domain ∧
      ∀ k, y (coord k) ∈ Set.Icc (if k ∈ M then (lo k : ℝ) else 0)
        (if k ∈ M then (hi k : ℝ) else 0) := by
  simp [Rows.domain, mask, Sum.forall, Pi.single_apply, apply_ite (Rat.cast : ℚ → ℝ),
    ite_mul, forall_and]

theorem mask_cost (y : I → ℝ) :
    (P.mask coord lo hi fee M).eval y = P.eval y + ∑ k ∈ M, (fee k : ℝ) := by
  simp [eval, mask, add_assoc]

/-- Every coordinate either has a bound from the core or is a private coordinate. -/
theorem mask_bounded
    (hb : ∀ i, (∃ l u : ℝ, ∀ y ∈ P.rows.domain, y i ∈ Set.Icc l u) ∨ ∃ k, coord k = i) :
    Bornology.IsBounded (P.mask coord lo hi fee M).rows.domain := by
  have h (i) : ∃ l u : ℝ, ∀ y ∈ (P.mask coord lo hi fee M).rows.domain, y i ∈ Set.Icc l u := by
    rcases hb i with ⟨l,u,h⟩|⟨k,rfl⟩
    · exact ⟨l,u,fun y hy => h y ((P.mask_domain coord lo hi fee M y).mp hy).1⟩
    · exact ⟨_,_,fun y hy => ((P.mask_domain coord lo hi fee M y).mp hy).2 k⟩
  choose l u hu using h
  apply (isCompact_Icc (a := l) (b := u)).isBounded.subset
  exact fun y hy => ⟨fun i => (hu i y hy).1, fun i => (hu i y hy).2⟩

end Mask

variable [Fintype J]

def Check (w : Witness I J) : Prop :=
  if w.feasible then P.rows.Certificate P.Q P.b w.x w.u else P.rows.homogeneous.Dual w.u

instance (w : Witness I J) : Decidable (P.Check w) := by
  unfold Check
  infer_instance

theorem check_exists (symm : ∀ i j, P.Q i j = P.Q j i)
    (hb : Bornology.IsBounded P.rows.domain) : ∃ w, P.Check w := by
  rcases P.rows.alternatives P.Q P.b symm hb with ⟨u,h⟩|⟨x,u,h,_⟩
  · exact ⟨⟨false,0,u⟩,h⟩
  · exact ⟨⟨true,x,u⟩,h⟩

variable {P} {w : Witness I J}

theorem Check.attained (h : P.Check w) (hw : w.feasible) :
    (fun i => (w.x i : ℝ)) ∈ P.rows.domain := by
  simp only [Check, hw, ↓reduceIte] at h
  exact h.feasible

theorem Check.lower (h : P.Check w) (symm : ∀ i j, P.Q i j = P.Q j i)
    (psd : BoxRational.PSD P.Q) {y : I → ℝ} (hy : y ∈ P.rows.domain) :
    w.feasible ∧ (P.value w.x : ℝ) ≤ P.eval y := by
  unfold Check at h
  split at h
  · refine ⟨by assumption,?_⟩
    rw [value, eval, Rat.cast_add]
    exact add_le_add_left (h.sound symm psd hy) _
  · exact ((Set.eq_empty_iff_forall_notMem.mp (P.rows.infeasible_iff.mpr ⟨_,h⟩)) y hy).elim

end Program

variable [Fintype J] (F : T → Program I J) (jobs : Finset T)

/-- One check for each listed mode-mask pair. -/
def Valid (r : jobs → Witness I J) := ∀ j : jobs, (F j).Check (r j)

instance (r : jobs → Witness I J) : Decidable (Valid F jobs r) := by
  unfold Valid
  infer_instance

theorem valid_exists (symm : ∀ t ∈ jobs, ∀ i j, (F t).Q i j = (F t).Q j i)
    (hb : ∀ t ∈ jobs, Bornology.IsBounded (F t).rows.domain) :
    ∃ r, Valid F jobs r := by
  choose w hw using fun j : jobs => (F j).check_exists (symm _ j.property) (hb _ j.property)
  exact ⟨w,hw⟩

/-- The rational comparisons needed to verify a winning mask. -/
def Winner (r : jobs → Witness I J) (j : jobs) : Prop :=
  (r j).feasible ∧ ∀ k : jobs, (r k).feasible → (F j).value (r j).x ≤ (F k).value (r k).x

instance (r : jobs → Witness I J) (j : jobs) : Decidable (Winner F jobs r j) := by
  unfold Winner
  infer_instance

omit [Fintype J] in
theorem choose_winner (r : jobs → Witness I J) :
    (∀ j, (r j).feasible = false) ∨ ∃ j, Winner F jobs r j := by
  by_cases h : ∃ j, (r j).feasible
  · let s := univ.filter fun j => (r j).feasible
    have hs : s.Nonempty := by simpa [s, Finset.Nonempty] using h
    obtain ⟨j,hj,hmin⟩ := s.exists_min_image (fun j => (F j).value (r j).x) hs
    exact Or.inr ⟨j,(mem_filter.mp hj).2,fun k hk => hmin k (mem_filter.mpr ⟨mem_univ _,hk⟩)⟩
  · exact Or.inl (by simpa using h)

variable {F jobs} {r : jobs → Witness I J}

/-- For every checked record, an arbitrary real sublevel query is equivalent
to comparing against the accepted rational values. -/
theorem Valid.sublevel (h : Valid F jobs r)
    (symm : ∀ t ∈ jobs, ∀ i j, (F t).Q i j = (F t).Q j i)
    (psd : ∀ t ∈ jobs, BoxRational.PSD (F t).Q) (a : ℝ) :
    (∃ t ∈ jobs, ∃ y ∈ (F t).rows.domain, (F t).eval y ≤ a) ↔
      ∃ j : jobs, (r j).feasible ∧ ((F j).value (r j).x : ℝ) ≤ a := by
  constructor
  · rintro ⟨t,ht,y,hy,ha⟩
    obtain ⟨hf,hl⟩ := (h ⟨t,ht⟩).lower (symm t ht) (psd t ht) hy
    exact ⟨⟨t,ht⟩,hf,hl.trans ha⟩
  · rintro ⟨j,hj,hv⟩
    exact ⟨j,j.property,_,(h j).attained hj,by rw [Program.eval_cast]; exact hv⟩

/-- Apply a mode-mask cover to the original sublevel predicate. An empty job
list or all-infeasible list rules out every real sublevel. Otherwise a winner
supplies a feasible rational point and the exact global objective threshold. -/
theorem Valid.solve (h : Valid F jobs r)
    (symm : ∀ t ∈ jobs, ∀ i j, (F t).Q i j = (F t).Q j i)
    (psd : ∀ t ∈ jobs, BoxRational.PSD (F t).Q)
    (sublevel : ℝ → Prop) (cover : ∀ a, sublevel a ↔
      ∃ t ∈ jobs, ∃ y ∈ (F t).rows.domain, (F t).eval y ≤ a) :
    ((∀ j, (r j).feasible = false) ∧ ∀ a, ¬sublevel a) ∨
      ∃ j : jobs, Winner F jobs r j ∧ (fun i => ((r j).x i : ℝ)) ∈ (F j).rows.domain ∧
        ∀ a, sublevel a ↔ ((F j).value (r j).x : ℝ) ≤ a := by
  have he (a) := (cover a).trans (h.sublevel symm psd a)
  rcases choose_winner F jobs r with hn|⟨j,hj⟩
  · exact Or.inl ⟨hn,fun a => by simp [he a,hn]⟩
  refine Or.inr ⟨j,hj,(h j).attained hj.1,fun a => (he a).trans ⟨?_,fun ha => ⟨j,hj.1,ha⟩⟩⟩
  rintro ⟨k,hk,ha⟩
  exact (Rat.cast_le.mpr (hj.2 k hk)).trans ha

end Minlp.RationalPolytopeQP
