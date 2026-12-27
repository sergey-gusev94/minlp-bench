module

public import Minlp.AllocationRational
public import Minlp.AllocationVertex
public import Minlp.AllocationStationaryCheck
public import Minlp.RationalFeasibility

@[expose] public section

/-!
# Rational vertices of allocation faces

A rational linear retraction fixes the equations and the active coordinates.
Those determine an extreme point uniquely, even for redundant rows.
-/

namespace Minlp.AllocationSupport.Rational

variable {V J : Type*} [Fintype V] (A : J → V → ℚ) (h : J → ℚ)

/-- An extreme point of a rational box slice is rational. -/
theorem vertex (l u : V → ℚ) {x : V → ℝ}
    (hx : x ∈ Set.extremePoints ℝ {y | rows A y = point h ∧ y ∈ Set.Icc (point l) (point u)}) :
    ∃ y : V → ℚ, x = point y := by
  obtain ⟨eq, _, pin⟩ := (face_extreme_iff _ _ _ _ _).mp hx
  obtain ⟨L, one, _⟩ := positive_retraction (fun _ : Unit => (0 : ℝ)) (fun _ => le_rfl)
  refine ⟨fun i => L (x i), (pin _ ?_ ?_).symm⟩
  · funext j
    have e : L (∑ i, (A j i : ℝ) * x i) = L (h j : ℝ) := congrArg L (congrFun eq j)
    simp only [map_sum, retract_mul, retract_rat L one] at e
    change (∑ i, (A j i : ℝ) * (L (x i) : ℝ)) = (h j : ℝ)
    exact_mod_cast e
  · intro i hi
    change (L (x i) : ℝ) = _
    rcases hi with e|e <;> rw [e, point, retract_rat L one]

/-- Specialization to an enumerated face with fixed upper set T and
potentially free coordinates F. -/
theorem face_vertex [DecidableEq V] (u : V → ℚ) (T F : Finset V) {x : V → ℝ}
    (hx : x ∈ Set.extremePoints ℝ {y | rows A y = point h ∧
      y ∈ Set.Icc (faceLower (point u) T) (faceUpper (point u) T F)}) :
    ∃ y : V → ℚ, x = point y := by
  have lo : faceLower (point u) T = point (faceLower u T) := by
    ext i
    by_cases e : i ∈ T <;> simp [faceLower, point, e]
  have hi : faceUpper (point u) T F = point (faceUpper u T F) := by
    ext i
    by_cases e : i ∈ T ∨ i ∈ F <;> simp [faceUpper, point, e]
  rw [lo, hi] at hx
  exact vertex A h _ _ hx

open AllocationStationary

/-- With zero objective, the stationary-system checker reduces to a
rational check of the equations, the bounds and uniqueness at a given
status. It accepts exactly the vertices. -/
theorem vertex_iff_valid [Fintype J] [DecidableEq J] [DecidableEq V] (l u : V → ℚ) (x : V → ℝ) :
    x ∈ Set.extremePoints ℝ {z | rows A z = point h ∧ z ∈ Set.Icc (point l) (point u)} ↔
      ∃ s y w, x = point y ∧ Valid A h l u 0 0 s y w := by
  constructor
  · intro hx
    obtain ⟨y, rfl⟩ := vertex A h l u hx
    obtain ⟨eq, box, pin⟩ := (face_extreme_iff _ _ _ _ _).mp hx
    let s (i : V) := if y i = l i then some false else if y i = u i then some true else none
    have lo (i : V) (hi : s i = some false) : y i = l i := by
      unfold s at hi
      split_ifs at hi <;> grind
    have up (i : V) (hi : s i = some true) : y i = u i := by
      unfold s at hi
      split_ifs at hi <;> grind
    have hcan : Canonical l u s := by
      intro i hi
      have he : point y i = point l i :=
        le_antisymm ((box.2 i).trans_eq (by simp [point, hi])) (box.1 i)
      simp [s, show y i = l i from Rat.cast_injective (α := ℝ) he]
    have candidate : Candidate A h l u 0 0 s y := by
      have row (j : J) : (∑ i, (A j i : ℝ) * (y i : ℝ)) = (h j : ℝ) := congrFun eq j
      refine ⟨hcan, ⟨fun i => ⟨box.1 i, box.2 i⟩, row⟩,
        ⟨fun i hi => by rw [lo i hi], fun i hi => by rw [up i hi], row,
          0, by simp [BoxRational.grad]⟩, ?_, 0, by simp [BoxRational.slope]⟩
      intro z hz
      refine pin z (funext hz.eqn) fun i hi => ?_
      change z i = (y i : ℝ)
      simp only [point, Rat.cast_inj] at hi
      by_cases hlow : y i = l i
      · rw [hlow]
        exact hz.lower i (by simp [s, hlow])
      have hu := hi.resolve_left hlow
      rw [hu]
      exact hz.upper i (by simp only [s, ite_eq_right hlow, ite_eq_left hu])
    obtain ⟨w, hw⟩ := (candidate_iff A h l u 0 0 s y).mp candidate
    exact ⟨s, y, w, rfl, hw⟩
  · rintro ⟨s, y, w, rfl, hw⟩
    have c := (candidate_iff A h l u 0 0 s y).mpr ⟨w, hw⟩
    refine (face_extreme_iff _ _ _ _ _).mpr ⟨funext c.feasible.2,
      ⟨fun i => (c.feasible.1 i).1, fun i => (c.feasible.1 i).2⟩, ?_⟩
    intro z hz hb
    apply c.isolated z
    refine ⟨fun i hi => ?_, fun i hi => ?_, fun j => congrFun hz j,
      0, by simp [BoxRational.grad]⟩
    · exact (hb i (.inl (c.stationary.lower i hi))).trans (c.stationary.lower i hi)
    · exact (hb i (.inr (c.stationary.upper i hi))).trans (c.stationary.upper i hi)

end Minlp.AllocationSupport.Rational
