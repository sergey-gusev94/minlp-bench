module

public import Minlp.ActivationChartsAffine
public import Minlp.BoxRational
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

@[expose] public section

/-!
# The restricted linear system of an activation chart

See `report/theory/indicator-activation-covers/details.tex`. Keep the original
index set, replacing each fixed row by its identity row. Elimination of those
rows leaves the principal system on the free variables. This works unchanged
when no coordinate is free.
-/

noncomputable section

namespace Minlp.ActivationCharts

open Finset Matrix ActivationCovers

inductive Status
  | off | lower | free | upper
  deriving DecidableEq

instance : Fintype Status :=
  ⟨{.off, .lower, .free, .upper}, by intro s; cases s <;> simp⟩

theorem status_count : Fintype.card Status = 4 := by decide

namespace Status

def fixed (s : Status) (l u : ℚ) : ℚ :=
  match s with
  | .lower => l
  | .upper => u
  | _ => 0

/-- Two tests per coordinate, with unused tests set to zero. Off and fixed
singleton intervals impose no gradient restriction. -/
def test (s : Status) (l u : ℚ) (x g : ℝ) (k : Bool) : ℝ :=
  match s with
  | .off => 0
  | .lower => if k || l == u then 0 else g
  | .upper => if k || l == u then 0 else -g
  | .free => if k then u - x else x - l

def equation (s : Status) (l u : ℚ) (x g : ℝ) : Prop :=
  if s = .free then g = 0 else x = (s.fixed l u : ℝ)

theorem sound {s : Status} {l u : ℚ} {x g : ℝ} (hlu : l ≤ u)
    (he : equation s l u x g) (ht : ∀ k, 0 ≤ test s l u x g k) :
    let L : ℝ := if s ≠ .off then l else 0
    let U : ℝ := if s ≠ .off then u else 0
    L ≤ x ∧ x ≤ U ∧ (x < U → 0 ≤ g) ∧ (L < x → g ≤ 0) := by
  have h0 := ht false
  have h1 := ht true
  cases s <;> simp [test, equation, fixed] at h0 h1 he ⊢
  · simp [he]
  · subst x
    by_cases h : l = u
    · simp [h]
    · simp [h] at h0
      simp [hlu, h0]
  · exact ⟨h0, h1, fun _ => he.ge, fun _ => he.le⟩
  · subst x
    by_cases h : l = u
    · simp [h]
    · simp [h] at h0
      simp [hlu, h0]

theorem complete (on : Prop) [Decidable on] (l u : ℚ) (x g : ℝ)
    (hx : (if on then (l : ℝ) else 0) ≤ x) (hy : x ≤ (if on then (u : ℝ) else 0))
    (hl : x < (if on then (u : ℝ) else 0) → 0 ≤ g)
    (hu : (if on then (l : ℝ) else 0) < x → g ≤ 0) :
    ∃ s : Status, (s ≠ .off ↔ on) ∧
      (s = .free ↔ (if on then (l : ℝ) else 0) < x ∧ x < (if on then (u : ℝ) else 0)) ∧
      equation s l u x g ∧ ∀ k, 0 ≤ test s l u x g k := by
  by_cases h : on
  · simp only [ite_eq_left h] at hx hy hl hu ⊢
    rcases hx.eq_or_lt with e | e
    · refine ⟨.lower, by simp [h], by simp [e], by simp [equation, fixed, e], ?_⟩
      intro k
      rcases hy.eq_or_lt with t | t
      · have hu' : l = u := Rat.cast_inj.mp (e.trans t)
        simp [test, hu']
      · cases k <;> simp [test]; split <;> simp [hl t]
    · rcases hy.eq_or_lt with t | t
      · refine ⟨.upper, by simp [h], by simp [t], by simp [equation, fixed, t], ?_⟩
        intro k
        cases k <;> simp [test]; split <;> simp [hu e]
      · exact ⟨.free, by simp [h], by simp [e,t], by simp [equation, (hu e).antisymm (hl t)],
          fun k => by cases k <;> simp [test, e.le, t.le]⟩
  · simp only [ite_eq_right h] at hx hy ⊢
    have he := hy.antisymm hx
    exact ⟨.off, by simp [h], by simp [he], by simp [equation, fixed, he], by simp [test]⟩

theorem affine_test (s : Status) (l u : ℚ) {x g : Plane → ℝ}
    (hx : Aff x) (hg : Aff g) (k : Bool) : Aff (fun h => test s l u (x h) (g h) k) := by
  cases s
  · exact Aff.zero
  · by_cases b : (k || l == u) = true <;> simp only [test, b, ↓reduceIte] <;> first | exact Aff.zero | exact hg
  · cases k
    · exact hx.sub (Aff.const l)
    · exact (Aff.const u).sub hx
  · by_cases b : (k || l == u) = true <;> simp only [test, b, ↓reduceIte] <;> first | exact Aff.zero | exact hg.neg

end Status

variable {I : Type*} [Fintype I]

structure Block (I : Type*) [Fintype I] where
  Q : I → I → ℚ
  symm : ∀ i j, Q i j = Q j i
  psd : BoxRational.PSD Q
  lo : I → ℚ
  hi : I → ℚ
  bounds : ∀ i, lo i ≤ hi i
  p : I → Plane → ℝ
  affine : ∀ i, Aff (p i)
  c : I → ℚ

namespace Block
variable [DecidableEq I] (P : Block I)

def matrix (s : I → Status) : Matrix I I ℚ :=
  Matrix.of fun i j => if s i = .free then P.Q i j else if i = j then 1 else 0

def rhs (s : I → Status) (h : Plane) (i : I) : ℝ :=
  if s i = .free then P.p i h else (s i).fixed (P.lo i) (P.hi i)

def grad (h : Plane) (x : I → ℝ) (i : I) : ℝ :=
  (∑ j, (P.Q i j : ℝ) * x j) - P.p i h

def mask (s : I → Status) : Finset I := univ.filter fun i => s i ≠ .off

abbrev Description := {s : I → Status // IsUnit (P.matrix s).det}

def candidate (s : P.Description) (h : Plane) : I → ℝ :=
  (Rat.castHom ℝ).mapMatrix ((P.matrix s.val)⁻¹) *ᵥ P.rhs s.val h

theorem equations (s : P.Description) (h : Plane) (x : I → ℝ) :
    P.candidate s h = x ↔ ∀ i,
      (s.val i).equation (P.lo i) (P.hi i) (x i) (P.grad h x i) := by
  let M := P.matrix s.val
  let C := (Rat.castHom ℝ).mapMatrix (m := I)
  have iff : P.candidate s h = x ↔ C M *ᵥ x = P.rhs s.val h := by
    change C M⁻¹ *ᵥ _ = x ↔ _
    constructor
    · rintro rfl
      rw [mulVec_mulVec, ← map_mul, M.mul_nonsing_inv s.property, map_one, one_mulVec]
    · intro hx
      rw [← hx, mulVec_mulVec, ← map_mul, M.nonsing_inv_mul s.property, map_one, one_mulVec]
  rw [iff, funext_iff]
  refine forall_congr' fun i => ?_
  by_cases hi : s.val i = .free
  · simp [C, M, mulVec, dotProduct, matrix, hi, Status.equation, rhs, grad, sub_eq_zero]
  · have cast (j : I) : ((if i = j then 1 else 0 : ℚ) : ℝ) = if i = j then 1 else 0 := by
      split <;> simp
    simp [C, M, mulVec, dotProduct, matrix, hi, Status.equation, rhs, cast, ite_mul]

theorem regular (s : I → Status)
    (hk : ∀ v : I → ℝ, (∀ i, s i ≠ .free → v i = 0) →
      (∀ i, s i = .free → ∑ j, (P.Q i j : ℝ) * v j = 0) → v = 0) :
    IsUnit (P.matrix s).det := by
  rw [← isUnit_iff_isUnit_det, ← mulVec_injective_iff_isUnit]
  intro x y hxy
  have hz (i) : ((P.matrix s) *ᵥ (x - y)) i = 0 := by rw [mulVec_sub, hxy, sub_self]; rfl
  have hv : (fun j => ((x - y) j : ℝ)) = 0 := by
    apply hk
    · intro i hi
      have hi' := hz i
      simpa [mulVec, dotProduct, matrix, hi, ite_mul] using congrArg (Rat.cast : ℚ → ℝ) hi'
    · intro i hi
      simpa [mulVec, dotProduct, matrix, hi] using congrArg (Rat.cast : ℚ → ℝ) (hz i)
  funext i
  simpa [sub_eq_zero] using congrFun hv i

theorem aff_candidate (s : P.Description) (i : I) : Aff (fun h => P.candidate s h i) := by
  unfold candidate mulVec dotProduct
  apply Aff.sum
  intro j
  apply Aff.scale (((P.matrix s.val)⁻¹) i j)
  by_cases hj : s.val j = .free
  · simpa only [rhs, ite_eq_left hj] using P.affine j
  · simp only [rhs, ite_eq_right hj]
    exact Aff.const _

theorem aff_response (s : P.Description) (i : I) :
    Aff (fun h => ∑ j, (P.Q i j : ℝ) * P.candidate s h j) :=
  Aff.sum fun j => (P.aff_candidate s j).scale (P.Q i j)

theorem aff_grad (s : P.Description) (i : I) :
    Aff (fun h => P.grad h (P.candidate s h) i) :=
  (P.aff_response s i).sub (P.affine i)

end Block
end Minlp.ActivationCharts
