module

public import Minlp.AllocationWorkData
public import Minlp.AllocationWorkBlocks

@[expose] public section

/-!
# Recovering an allocation face from reduced vertex tests

With the zero objective the stationary test recognizes exactly the
vertices. Pad each accepted allocation with zeros outside the face.
On a face of nullity at most r, tuples of r+1 accepted statuses suffice,
allowing repeated entries.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset AllocationSupport AllocationSupport.Rational Module
open AllocationStationary (Feasible)
open scoped Classical

variable {V J : Type*} [DecidableEq V] [DecidableEq J] [Fintype V] [Fintype J]
    (P : Problem V J)

def accepted := univ.filter fun s => (P.keep s).result = true

def localPoint (s : V → Option Bool) := point fun i => (P.alloc s i).result

theorem vertex_hull (hq : P.quad = 0) (hv : P.lin = 0) :
    convexHull ℝ (↑((accepted P).image (localPoint P)) : Set (V → ℝ)) =
      {y | Feasible P.rows P.rhs P.lo P.hi y} := by
  obtain ⟨R,_,he,hc⟩ := vertex_list (rows P.rows) (point P.rhs) (point P.lo) (point P.hi)
    univ (fun i hi => (hi (mem_univ i)).elim)
  have eq : (↑((accepted P).image (localPoint P)) : Set (V → ℝ)) = R := by
    rw [he]
    ext y
    rw [vertex_iff_valid]
    constructor
    · intro hy
      obtain ⟨s,hs,rfl⟩ := mem_image.mp hy
      have h := (P.keep_eq s).mp (mem_filter.mp hs).2
      rw [hq,hv] at h
      refine ⟨s,_,_,?_,h⟩
      simp only [localPoint,Problem.alloc_eq,hq,hv]
    · rintro ⟨s,y,w,rfl,h⟩
      have c := (AllocationStationary.candidate_iff _ _ _ _ _ _ _ _).mpr ⟨w,h⟩
      obtain ⟨eq,valid⟩ := AllocationStationary.solve_candidate _ _ _ _ _ _ univ.toList
        (by simp) c
      refine mem_image.mpr ⟨s,mem_filter.mpr ⟨mem_univ _,(P.keep_eq s).mpr ?_⟩,?_⟩
      · rwa [hq,hv,eq]
      · simp only [localPoint,Problem.alloc_eq,hq,hv,eq]
  rw [eq,hc]
  ext y
  exact ⟨fun h => ⟨fun i => ⟨h.2.1 i,h.2.2 i⟩,fun j => congrFun h.1 j⟩,
    fun h => ⟨funext h.2,fun i => (h.1 i).1,fun i => (h.1 i).2⟩⟩

variable (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ) (T F : Finset V)

omit [Fintype V] [Fintype J] [DecidableEq J] in
private def padMap (S : Finset V) : (S → ℝ) →ₗ[ℝ] (V → ℝ) where
  toFun := pad S
  map_add' x y := by ext i; by_cases h : i ∈ S <;> simp [pad,h]
  map_smul' a x := by ext i; by_cases h : i ∈ S <;> simp [pad,h]

def allocation (s : Coordinates T F → Option Bool) :=
  pad (T ∪ F) (localPoint (zeroCost A h u T F) s)

def points := (accepted (zeroCost A h u T F)).image (allocation A h u T F)

theorem points_hull :
    convexHull ℝ (points A h u T F : Set (V → ℝ)) =
      {y | rows A y = point h ∧
        y ∈ Set.Icc (faceLower (point u) T) (faceUpper (point u) T F)} := by
  let Z := zeroCost A h u T F
  have e : (points A h u T F : Set (V → ℝ)) =
      padMap (T ∪ F) '' (↑((accepted Z).image (localPoint Z)) : Set _) := by
    rw [coe_image,Set.image_image,points,coe_image]
    rfl
  rw [e,← LinearMap.image_convexHull,vertex_hull Z rfl rfl]
  have lo : faceLower (point u) T = point (faceLower u T) := by
    ext i
    by_cases e : i ∈ T <;> simp [faceLower, point, e]
  have hi : faceUpper (point u) T F = point (faceUpper u T F) := by
    ext i
    by_cases e : i ∈ T ∨ i ∈ F <;> simp [faceUpper, point, e]
  rw [lo,hi]
  ext y
  constructor
  · rintro ⟨x,hx,rfl⟩
    have hq := (pad_feasible (A := A) (h := h) (u := u) T F x).mp hx
    exact ⟨funext hq.2,fun i => (hq.1 i).1,fun i => (hq.1 i).2⟩
  intro hy
  have hf : Feasible A h (faceLower u T) (faceUpper u T F) y :=
    ⟨fun i => ⟨hy.2.1 i,hy.2.2 i⟩,fun j => congrFun hy.1 j⟩
  refine ⟨fun i => y i,?_,project_face hf⟩
  exact (pad_feasible T F _).mpr (by rw [project_face hf]; exact hf)

/-- A nonempty small set of vertices can be covered by a tuple with
repetitions, using one chosen status per vertex. -/
theorem cover_face {r : ℕ} {x : V → ℝ}
    (hd : finrank ℝ (LinearMap.ker (columns (rows A) F)) ≤ r)
    (hx : rows A x = point h ∧ x ∈ Set.Icc (faceLower (point u) T) (faceUpper (point u) T F)) :
    ∃ w : Fin (r+1) → Coordinates T F → Option Bool,
      (∀ i, ((zeroCost A h u T F).keep (w i)).result = true) ∧
      x ∈ convexHull ℝ (Set.range fun i => allocation A h u T F (w i)) := by
  obtain ⟨s,sub,size,ne,_,mem⟩ :=
    face_simplex (face_fixed (point u) T F) (points_hull A h u T F) hx
  have hs : Fintype.card s ≤ Fintype.card (Fin (r+1)) := by
    rw [Fintype.card_coe,Fintype.card_fin]
    exact size.trans (Nat.succ_le_succ hd)
  obtain ⟨f⟩ := Function.Embedding.nonempty_of_card_le hs
  let : Nonempty s := ne.to_subtype
  have h (a : s) := mem_image.mp (sub a.property)
  choose v hv he using h
  refine ⟨fun i => v (Function.invFun f i),fun i => (mem_filter.mp (hv _)).2,
    convexHull_mono ?_ mem⟩
  intro y hy
  refine ⟨f ⟨y,hy⟩,?_⟩
  dsimp only
  rw [Function.leftInverse_invFun f.injective]
  exact he ⟨y,hy⟩

end Minlp.AllocationWork
