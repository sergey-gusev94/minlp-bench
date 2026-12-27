module

public import Minlp.AllocationRationalDirection
public import Minlp.AllocationFaces
public import Minlp.AllocationStationarySearch
public import Mathlib.Data.Set.Finite.Lattice

@[expose] public section

/-!
# Exact rational support of allocation product hulls

For each listed closed face, the finitely many stationary systems give at
most one allocation per status. Every feasible allocation gives a feasible
point on some listed face after terminal splitting. For nonnegative square
coefficients this preserves or improves the objective. Maximizing over the
finite list therefore gives the exact support of the whole real hull.
-/

noncomputable section
namespace Minlp.AllocationSupport.Rational

open Finset Module AllocationStationary

variable {V J L : Type*} {E : V → V → Prop}

/-- Without feasible allocations the upper support is over the empty set. -/
theorem empty_iff (ℓ : L → V) {P : (V → ℝ) → Prop} :
    convexHull ℝ (atoms E ℓ P) = ∅ ↔ ¬∃ x, P x := by
  constructor
  · rintro e ⟨x,hx⟩
    have h : Direction.tight ℓ x ∈ convexHull ℝ (atoms E ℓ P) :=
      subset_convexHull ℝ _ ⟨x,_,hx,fun _ => le_rfl,rfl⟩
    rw [e] at h
    exact h
  intro h
  have he : atoms E ℓ P = ∅ := by
    refine Set.eq_empty_of_forall_notMem ?_
    rintro _ ⟨x,_,hx,_⟩
    exact h ⟨x,hx⟩
  rw [he, convexHull_empty]

def point {I : Type*} (x : I → ℚ) (i : I) : ℝ := x i

variable [Fintype V] (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ)

def rows : (V → ℝ) →ₗ[ℝ] (J → ℝ) where
  toFun x j := ∑ i, (A j i : ℝ) * x i
  map_add' x y := by ext; simp [mul_add, sum_add_distrib]
  map_smul' c x := by ext; simp [mul_sum, mul_left_comm]

def domain (x : V → ℝ) : Prop := rows A x = point h ∧ Box (point u) x

def uncapped (x : V → ℝ) : Prop := rows A x = point h ∧ ∀ i, 0 ≤ x i

def capBound (k : ℕ) : Prop := ∀ x, domain A h u x → (active (point u) x).card ≤ k

/-- Conservation allows a redundant upper bound of two. No feasible
coordinate can then meet its upper bound. -/
theorem redundant (hm : ∀ x, rows A x = point h → (∑ i, x i) = 1) :
    domain A h (fun _ => 2) = uncapped A h ∧ capBound A h (fun _ => 2) 0 := by
  have small (x) (hx : uncapped A h x) (i : V) : x i < point (fun _ => 2) i := by
    have hi := single_le_sum (f := x) (fun j _ => hx.2 j) (mem_univ i)
    rw [hm x hx.1] at hi
    exact hi.trans_lt (by simp [point])
  constructor
  · ext x
    exact ⟨fun h => ⟨h.1, fun i => (h.2 i).1⟩,
      fun h => ⟨h.1,fun i => ⟨h.2 i,(small x h i).le⟩⟩⟩
  intro x hx
  have hlt := small x ⟨hx.1, fun i => (hx.2 i).1⟩
  simp [active, fun i => (hlt i).ne]

variable [DecidableEq V]

private theorem face_iff {x : V → ℝ} {T F : Finset V} :
    Feasible A h (faceLower u T) (faceUpper u T F) x ↔
      x ∈ Set.Icc (faceLower (point u) T) (faceUpper (point u) T F) ∧ rows A x = point h := by
  have lo (i : V) : ((faceLower u T i : ℚ) : ℝ) = faceLower (point u) T i := by
    unfold faceLower; split <;> simp [point]
  have hi (i : V) : ((faceUpper u T F i : ℚ) : ℝ) = faceUpper (point u) T F i := by
    unfold faceUpper; split <;> simp [point]
  simp only [Feasible, lo, hi, forall_and, Set.mem_Icc, Pi.le_def, funext_iff, rows, point,
    LinearMap.coe_mk, AddHom.coe_mk]

private theorem on_face {x : V → ℝ} (hx : domain A h u x) :
    Feasible A h (faceLower u (active (point u) x))
      (faceUpper u (active (point u) x) (free (point u) x)) x :=
  (face_iff A h u).mpr ⟨mem_closed_face hx.2, hx.1⟩

private theorem face_subset (hu : ∀ i, 0 ≤ u i) {T F : Finset V} {x : V → ℝ}
    (hx : Feasible A h (faceLower u T) (faceUpper u T F) x) :
    domain A h u x ∧ support x ⊆ T ∪ F := by
  obtain ⟨hb,he⟩ := (face_iff A h u).mp hx
  refine ⟨⟨he,face_box hb fun i => Rat.cast_nonneg.mpr (hu i)⟩, fun i hi => ?_⟩
  rw [mem_union]
  by_contra hno
  have ub := hb.2 i
  rw [faceUpper, ite_eq_right hno] at ub
  exact (mem_filter.mp hi).2.not_ge ub

variable [Fintype J] [Fintype L] [DecidableRel E] (D : Direction E L) (ℓ : L → V) (k : ℕ)

/-- A candidate is the unique allocation from a feasible stationary system
on a listed face. Its coordinates and multipliers are rational. -/
def Listed (y : V → ℚ) : Prop :=
  ∃ T F, (T,F) ∈ faces (rows A) E k ∧ ∃ s,
    Candidate A h (faceLower u T) (faceUpper u T F) (D.matrix ℓ) D.linear s y

theorem finite_listed : {y | Listed A h u D ℓ k y}.Finite := by
  classical
  let C (p : Finset V × Finset V × (V → Option Bool)) :=
    {y | Candidate A h (faceLower u p.1) (faceUpper u p.1 p.2.1) (D.matrix ℓ) D.linear p.2.2 y}
  have fin (p) : (C p).Finite :=
    Set.Subsingleton.finite fun _ hy _ hz => Candidate.unique hy hz
  apply (Set.finite_iUnion fin).subset
  rintro _ ⟨T, F, _, s, hs⟩
  exact Set.mem_iUnion.mpr ⟨(T,F,s), hs⟩

/-- The support value of each candidate is itself rational. -/
def score (y : V → ℚ) : ℚ := BoxRational.value (D.matrix ℓ) D.linear y

omit [Fintype J] in
theorem score_eq (y : V → ℚ) :
    (score D ℓ y : ℝ) = D.form (Direction.tight ℓ (point y)) :=
  (BoxRational.cost_cast (D.matrix ℓ) D.linear y).symm.trans (D.cost_eq ℓ (point y))

variable (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)

include hc in
theorem listed_sound (hu : ∀ i, 0 ≤ u i) {y : V → ℚ} (hy : Listed A h u D ℓ k y) :
    domain A h u (point y) ∧
    (support (point y)).card ≤ k + 2 * finrank ℝ (LinearMap.range (rows A)) := by
  obtain ⟨T,F,hf,_,c⟩ := hy
  obtain ⟨hd,sub⟩ := face_subset A h u hu c.feasible
  exact ⟨hd,(card_le_card sub).trans ((card_union_le _ _).trans
    (Nat.add_le_add ((mem_faces color hc).mp hf).1 (face_bounds color hc hf).1))⟩

omit [DecidableEq V] [Fintype J] in
private theorem terminal {z : Moments ℝ L E}
    (hz : z ∈ convexHull ℝ (atoms E ℓ (domain A h u))) :
    ∃ x t, domain A h u x ∧ Admissible (rows A) E (free (point u) x) ∧
      (∀ j, t j ≤ x (ℓ j)^2) ∧ D.form z ≤ D.form (lift E x t) := by
  unfold domain at hz
  rw [terminal_hull] at hz
  by_contra! hall
  have bad : D.form z < D.form z := by
    refine convexHull_min ?_ (convex_halfSpace_lt D.form.isLinear (D.form z)) hz
    rintro _ ⟨x,t,⟨ha,hx,had⟩,ht,rfl⟩
    exact hall x t ⟨ha,hx⟩ had ht
  exact lt_irrefl _ bad

include hc

/-- A single listed face suffices to dominate any specified hull point.
The witness exists even for a direction with a negative square coefficient. -/
theorem dominating_candidate (hcap : capBound A h u k) {z : Moments ℝ L E}
    (hz : z ∈ convexHull ℝ (atoms E ℓ (domain A h u))) :
    ∃ y, Listed A h u D ℓ k y ∧ ((∀ j, 0 ≤ D.square j) → D.form z ≤ (score D ℓ y : ℝ)) := by
  obtain ⟨x,t,hx,had,ht,hle⟩ := terminal A h u D ℓ hz
  let T := active (point u) x
  let F := free (point u) x
  have hd : Disjoint T F := by
    refine disjoint_left.mpr fun i hi hf => ?_
    exact (mem_free.mp hf).2.ne (mem_filter.mp hi).2
  have hf : (T,F) ∈ faces (rows A) E k := (mem_faces color hc).mpr ⟨hcap x hx,had,hd⟩
  obtain ⟨s,y,c,best⟩ := exists_candidate A h (faceLower u T) (faceUpper u T F)
    (D.matrix ℓ) D.linear (D.symmetric ℓ) ⟨x,on_face A h u hx⟩
  refine ⟨y, ⟨T,F,hf,s,c⟩, fun hs => ?_⟩
  have opt := best x (on_face A h u hx)
  rw [D.cost_eq, D.cost_eq] at opt
  rw [score_eq]
  exact hle.trans ((D.tight_dominates ℓ hs ht).trans opt)

/-- The same search detects infeasibility before checking the signs of
the square coefficients. -/
theorem domain_iff_listed (hu : ∀ i, 0 ≤ u i) (hcap : capBound A h u k) :
    (∃ x, domain A h u x) ↔ ∃ y, Listed A h u D ℓ k y := by
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨y,hy,_⟩ := dominating_candidate A h u D ℓ k color hc hcap
      (z := Direction.tight ℓ x) (subset_convexHull ℝ _ ⟨x,_,hx,fun _ => le_rfl,rfl⟩)
    exact ⟨y,hy⟩
  rintro ⟨y,hy⟩
  exact ⟨_,(listed_sound A h u D ℓ k color hc hu hy).1⟩

/-- A rational maximizing atom on a capped domain. Its score is the
greatest support value over all real finite convex combinations. -/
theorem capped_maximum (hu : ∀ i, 0 ≤ u i) (hcap : capBound A h u k)
    (hne : ∃ x, domain A h u x) (hs : ∀ j, 0 ≤ D.square j) :
    ∃ y, Listed A h u D ℓ k y ∧ domain A h u (point y) ∧
      (support (point y)).card ≤ k + 2 * finrank ℝ (LinearMap.range (rows A)) ∧
      IsGreatest (D.form '' convexHull ℝ (atoms E ℓ (domain A h u))) (score D ℓ y : ℝ) := by
  have fin := finite_listed A h u D ℓ k
  have ne := (domain_iff_listed A h u D ℓ k color hc hu hcap).mp hne
  obtain ⟨y,hy,opt⟩ := exists_max_image fin.toFinset (score D ℓ)
    (by obtain ⟨x,hx⟩ := ne; exact ⟨x, fin.mem_toFinset.mpr hx⟩)
  have listed := fin.mem_toFinset.mp hy
  obtain ⟨hd,hsize⟩ := listed_sound A h u D ℓ k color hc hu listed
  refine ⟨y,listed,hd,hsize,⟨_,subset_convexHull ℝ _ ?_,(score_eq D ℓ y).symm⟩,?_⟩
  · exact ⟨point y,_,hd,fun _ => le_rfl,rfl⟩
  rintro _ ⟨z,hz,rfl⟩
  obtain ⟨v,hv,dom⟩ := dominating_candidate A h u D ℓ k color hc hcap hz
  exact (dom hs).trans (Rat.cast_le.mpr (opt v (fin.mem_toFinset.mpr hv)))

/-- With conservation, the capped procedure at k = 0 detects empty
uncapped domains as well. -/
theorem uncapped_iff_listed (hm : ∀ x, rows A x = point h → (∑ i, x i) = 1) :
    (∃ x, uncapped A h x) ↔ ∃ y, Listed A h (fun _ => 2) D ℓ 0 y := by
  obtain ⟨eq, hc'⟩ := redundant A h hm
  rw [← eq]
  exact domain_iff_listed A h _ D ℓ 0 color hc (fun _ => by norm_num) hc'

/-- Rational attainment with at most twice the row rank in positive
coordinates, for the original uncapped problem. -/
theorem uncapped_maximum (hm : ∀ x, rows A x = point h → (∑ i, x i) = 1)
    (hne : ∃ x, uncapped A h x) (hs : ∀ j, 0 ≤ D.square j) :
    ∃ y, Listed A h (fun _ => 2) D ℓ 0 y ∧ uncapped A h (point y) ∧
      (support (point y)).card ≤ 2 * finrank ℝ (LinearMap.range (rows A)) ∧
      IsGreatest (D.form '' convexHull ℝ (atoms E ℓ (uncapped A h))) (score D ℓ y : ℝ) := by
  obtain ⟨eq, hc'⟩ := redundant A h hm
  rw [← eq] at hne ⊢
  simpa only [zero_add] using
    capped_maximum A h _ D ℓ 0 color hc (fun _ => by norm_num) hc' hne hs

end Minlp.AllocationSupport.Rational
