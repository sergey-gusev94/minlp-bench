module

public import Mathlib.Analysis.Convex.Hull
public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# The rank-four allocation path and the four-variable box

The two edge families are the four within-pair products and the three
products across consecutive pairs. The final theorem reduces the obstruction
to the four-variable box. `Minlp.ScaleHulls` proves that obstruction and
combines the results in `AllocationPath.rank_four_nonliftable`.
-/

namespace Minlp.AllocationPath
noncomputable section

abbrev Vertex := Fin 4 × Bool
abbrev Allocation := Vertex → ℝ
abbrev Four := Fin 4 → ℝ
abbrev PathPoint := Allocation × Four × (Fin 3 → ℝ)
abbrev BoxPoint := Four × Four × (Fin 3 → ℝ)

/-- The path order is p₁,q₁,p₂,q₂,p₃,q₃,p₄,q₄. -/
def position : Vertex ≃ Fin 8 where
  toFun v := ⟨2*v.1.val + if v.2 then 1 else 0, by split <;> omega⟩
  invFun i := (⟨i.val / 2, by omega⟩, decide (i.val % 2 = 1))
  left_inv := by decide
  right_inv := by decide

theorem path_edges : ∀ u v : Vertex, (position u).val + 1 = (position v).val ↔
    (∃ i : Fin 4, u = (i,false) ∧ v = (i,true)) ∨
    (∃ i : Fin 3, u = (i.castSucc,true) ∧ v = (i.succ,false)) := by decide

def pairRow (K : Type*) [Field K] (i : Fin 4) (v : Vertex) : K :=
  if i = v.1 then 1 else 0

/-- Rank four over both the rational and real fields. -/
theorem rank_four (K : Type*) [Field K] : LinearIndependent K (pairRow K) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc i
  simpa [Finset.sum_apply,pairRow] using congrFun hc (i,false)

theorem sum_rows (K : Type*) [Field K] : (∑ i, pairRow K i) = 1 := by
  ext v
  simp [Finset.sum_apply,pairRow]

theorem row_eq (u : Allocation) (i : Fin 4) :
    (∑ v, pairRow ℝ i v * u v) = u (i,false) + u (i,true) := by
  simp [Fintype.sum_prod_type,pairRow,Finset.sum_add_distrib,add_comm]

/-- With caps, every coordinate is also bounded by the rational number 3/16. -/
def domain (capped : Bool) : Set Allocation :=
  {u | (∀ i, u (i,false) + u (i,true) = 1/4) ∧
    (∀ v, 0 ≤ u v) ∧ (capped = true → ∀ v, u v ≤ 3/16)}

theorem conservation {c : Bool} {u : Allocation} (hu : u ∈ domain c) :
    ∑ v, u v = 1 := by
  rw [Fintype.sum_prod_type]
  simp_rw [Fintype.sum_bool,add_comm (u (_,true)), hu.1]
  norm_num

def box : Set Four := {x | ∀ i, x i ∈ Set.Icc 0 1}

def scale (c : Bool) : ℝ := if c then 2 else 1
def shift (c : Bool) : ℝ := if c then -1/2 else 0

def toBox (c : Bool) (u : Allocation) : Four :=
  fun i => scale c*(4*u (i,false)) + shift c

def fromBox (c : Bool) (x : Four) : Allocation := fun v =>
  let p := if c then (x v.1 + 1/2)/8 else x v.1/4
  if v.2 then 1/4 - p else p

theorem toBox_mem {c : Bool} {u : Allocation} (hu : u ∈ domain c) :
    toBox c u ∈ box := by
  intro i
  have h := hu.1 i
  have hp := hu.2.1 (i,false)
  have hq := hu.2.1 (i,true)
  cases c
  · simp [toBox,scale,shift]
    constructor <;> linarith
  · have hp' := hu.2.2 rfl (i,false)
    have hq' := hu.2.2 rfl (i,true)
    simp [toBox,scale,shift]
    constructor <;> linarith

theorem fromBox_mem (c : Bool) {x : Four} (hx : x ∈ box) : fromBox c x ∈ domain c := by
  refine ⟨fun i => ?_,?_,?_⟩
  · simp [fromBox]
  · rintro ⟨i,b⟩
    obtain ⟨hl,hu⟩ := hx i
    cases c <;> cases b <;> simp [fromBox] <;> linarith
  · rintro hc ⟨i,b⟩
    obtain ⟨hl,hu⟩ := hx i
    cases b <;> simp [fromBox,hc] <;> linarith

theorem to_from (c : Bool) (x : Four) : toBox c (fromBox c x) = x := by
  funext i
  cases c <;> simp [toBox,scale,shift,fromBox] <;> ring

theorem from_to {c : Bool} {u : Allocation} (hu : u ∈ domain c) :
    fromBox c (toBox c u) = u := by
  funext ⟨i,b⟩
  have h := hu.1 i
  cases c <;> cases b <;> simp [toBox,scale,shift,fromBox] <;> linarith

theorem bijection (c : Bool) : Set.BijOn (toBox c) (domain c) box :=
  ⟨fun _ hu => toBox_mem hu,
    fun _ hu _ hv h => (from_to hu).symm.trans ((congrArg (fromBox c) h).trans (from_to hv)),
    fun x hx => ⟨fromBox c x,fromBox_mem c hx,to_from c x⟩⟩

def pathAtom (u : Allocation) : PathPoint :=
  (u, fun i => u (i,false)*u (i,true), fun j => u (j.castSucc,true)*u (j.succ,false))

def boxAtom (x : Four) : BoxPoint :=
  (x,fun i => x i^2,fun j => x j.castSucc*x j.succ)

def pathHull (c : Bool) := convexHull ℝ (pathAtom '' domain c)
def boxHull := convexHull ℝ (boxAtom '' box)

def moments (a b : ℝ) (z : PathPoint) : BoxPoint :=
  (fun i => a*(4*z.1 (i,false))+b,
    fun i => a^2*(4*z.1 (i,false)-16*z.2.1 i) + 8*a*b*z.1 (i,false) + b^2,
    fun j => a^2*(4*z.1 (j.succ,false)-16*z.2.2 j) +
      4*a*b*(z.1 (j.castSucc,false)+z.1 (j.succ,false)) + b^2)

/-- Apply the scalar change of variables and its action on retained moments. -/
def project (c : Bool) : PathPoint →ᵃ[ℝ] BoxPoint :=
  let f := moments (scale c) (shift c)
  let L : PathPoint →ₗ[ℝ] BoxPoint :=
    { toFun := fun z => f z - f 0
      map_add' := by intros; ext <;> simp [f,moments] <;> ring
      map_smul' := by intros; ext <;> simp [f,moments] <;> ring }
  AffineMap.mk' f L 0 (by intro z; simp [L])

theorem project_atom {c : Bool} {u : Allocation} (hu : u ∈ domain c) :
    project c (pathAtom u) = boxAtom (toBox c u) := by
  have eq (i : Fin 4) : u (i,true) = 1/4 - u (i,false) := by linarith only [hu.1 i]
  change moments (scale c) (shift c) (pathAtom u) = _
  ext <;> simp [moments,pathAtom,boxAtom,toBox,eq] <;> ring

theorem path_projection (c : Bool) : project c '' pathHull c = boxHull := by
  rw [pathHull,boxHull,AffineMap.image_convexHull]
  congr 1
  ext z
  constructor
  · rintro ⟨_,⟨u,hu,rfl⟩,rfl⟩
    exact ⟨toBox c u,toBox_mem hu,(project_atom hu).symm⟩
  · rintro ⟨x,hx,rfl⟩
    refine ⟨_,⟨fromBox c x,fromBox_mem c hx,rfl⟩,?_⟩
    rw [project_atom (fromBox_mem c hx),to_from]

/-- A finite affine system with finitely many semidefinite blocks and
an affine output map. The dimensions of the blocks may differ. -/
def Liftable {E : Type*} [AddCommGroup E] [Module ℝ E] (S : Set E) : Prop :=
  ∃ (n k r : ℕ) (d : Fin r → ℕ)
    (A : (j : Fin r) → (Fin n → ℝ) →ᵃ[ℝ] Matrix (Fin (d j)) (Fin (d j)) ℝ)
    (B : (Fin n → ℝ) →ᵃ[ℝ] (Fin k → ℝ)) (π : (Fin n → ℝ) →ᵃ[ℝ] E),
    S = π '' {x | B x = 0 ∧ ∀ j, (A j x).PosSemidef}

theorem Liftable.image {E F : Type*} [AddCommGroup E] [Module ℝ E]
    [AddCommGroup F] [Module ℝ F] {S : Set E} (h : Liftable S) (f : E →ᵃ[ℝ] F) :
    Liftable (f '' S) := by
  obtain ⟨n,k,r,d,A,B,π,rfl⟩ := h
  exact ⟨n,k,r,d,A,B,f.comp π, Set.image_image _ _ _⟩

/-- The same obstruction applies without caps and with all caps equal to 3/16. -/
theorem nonliftable (obstruction : ¬ Liftable boxHull) (c : Bool) :
    ¬ Liftable (pathHull c) := by
  intro h
  exact obstruction (path_projection c ▸ h.image (project c))

end
end Minlp.AllocationPath
