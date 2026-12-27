module

public import Minlp.AllocationPath
public import Mathlib.Algebra.Order.Star.Real
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.FiniteDimensional.Basic

@[expose] public section

/-!
# Finite semidefinite lift calculus

A lift can use any finite-dimensional real vector spaces for its variables
and equations. This lets a finite intersection use one tuple of independent
witnesses and one common output, even when the blocks have different sizes.
-/

noncomputable section
namespace Minlp.AllocationPath.Liftable

open Set

variable {E F X Y ι : Type*} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
  [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]

/-- Choose coordinates for the variables, equations and block indices. -/
theorem of_system [FiniteDimensional ℝ X] [FiniteDimensional ℝ Y] [Finite ι]
    (d : ι → ℕ) (A : (i : ι) → X →ᵃ[ℝ] Matrix (Fin (d i)) (Fin (d i)) ℝ)
    (B : X →ᵃ[ℝ] Y) (π : X →ᵃ[ℝ] E) :
    Liftable (π '' {x | B x = 0 ∧ ∀ i, (A i x).PosSemidef}) := by
  let _ := Fintype.ofFinite ι
  let v := (Module.finBasis ℝ X).equivFun.symm
  let w := (Module.finBasis ℝ Y).equivFun
  let e := (Fintype.equivFin ι).symm
  let C := v.toLinearMap.toAffineMap
  refine ⟨_,_,_,fun j => d (e j), fun j => (A (e j)).comp C,
    w.toLinearMap.toAffineMap.comp (B.comp C),π.comp C,?_⟩
  ext z
  constructor
  · rintro ⟨x,⟨hx,hA⟩,rfl⟩
    obtain ⟨y,rfl⟩ := v.surjective x
    exact ⟨y,⟨w.map_eq_zero_iff.mpr hx,fun j => hA (e j)⟩,rfl⟩
  · rintro ⟨y,⟨hy,hA⟩,rfl⟩
    refine ⟨v y,⟨w.map_eq_zero_iff.mp hy,?_⟩,rfl⟩
    intro i
    obtain ⟨j,rfl⟩ := e.surjective i
    exact hA j

variable [FiniteDimensional ℝ E]

/-- A tuple of affine equations requires no matrix blocks. -/
theorem eq_zero [FiniteDimensional ℝ F] (f : E →ᵃ[ℝ] F) :
    Liftable {x | f x = 0} := by
  simpa using of_system (fun _ : Empty => 0) (fun _ => 0) f (AffineMap.id ℝ E)

theorem eq [FiniteDimensional ℝ F] (f g : E →ᵃ[ℝ] F) :
    Liftable {x | f x = g x} := by
  have h := eq_zero (f-g)
  change Liftable {x | f x - g x = 0} at h
  simpa only [sub_eq_zero] using h

/-- A scalar inequality is a one-by-one positive semidefinite block. -/
theorem nonneg (f : E →ᵃ[ℝ] ℝ) : Liftable {x | 0 ≤ f x} := by
  let A := (Matrix.diagonalLinearMap (Fin 1) ℝ ℝ).toAffineMap.comp
    (AffineMap.pi (fun _ : Fin 1 => f))
  have h := of_system (fun _ : Unit => 1) (fun _ => A) (0 : E →ᵃ[ℝ] ℝ) (AffineMap.id ℝ E)
  have test (x : E) : (A x).PosSemidef ↔ 0 ≤ f x := by
    change (Matrix.diagonal (fun _ : Fin 1 => f x)).PosSemidef ↔ _
    rw [Matrix.posSemidef_diagonal_iff]
    exact ⟨fun h => h 0,fun h _ => h⟩
  simpa [test] using h

theorem le (f g : E →ᵃ[ℝ] ℝ) : Liftable {x | f x ≤ g x} := by
  have h := nonneg (g-f)
  change Liftable {x | 0 ≤ g x - f x} at h
  simpa only [sub_nonneg] using h

/-- Keep the input as a variable, and match its affine image to the
output of the original witness. -/
theorem preimage [FiniteDimensional ℝ F] {S : Set F} (h : Liftable S) (f : E →ᵃ[ℝ] F) :
    Liftable (f ⁻¹' S) := by
  obtain ⟨n,k,r,d,A,B,π,rfl⟩ := h
  let p : E × (Fin n → ℝ) →ᵃ[ℝ] E := AffineMap.fst
  let q : E × (Fin n → ℝ) →ᵃ[ℝ] (Fin n → ℝ) := AffineMap.snd
  let C := (B.comp q).prod (π.comp q - f.comp p)
  suffices f ⁻¹' (π '' {x | B x = 0 ∧ ∀ i, (A i x).PosSemidef}) =
      p '' {y | C y = 0 ∧ ∀ i, (A i (q y)).PosSemidef} by
    rw [this]
    exact of_system d (fun i => (A i).comp q) C p
  ext x
  constructor
  · rintro ⟨y,⟨hy,hA⟩,eqn⟩
    exact ⟨(x,y),⟨Prod.ext hy (sub_eq_zero.mpr eqn),hA⟩,rfl⟩
  · rintro ⟨⟨u,y⟩,⟨hy,hA⟩,rfl⟩
    exact ⟨y,⟨congrArg Prod.fst hy,hA⟩,sub_eq_zero.mp (congrArg Prod.snd hy)⟩


/-- Witness dimensions, equation counts, numbers and orders of blocks can
all vary across the finite family, which can also be empty. -/
theorem iInter [Finite ι] {S : ι → Set E} (h : ∀ i, Liftable (S i)) :
    Liftable (⋂ i, S i) := by
  unfold Liftable at h
  choose n k r d A B π repr using h
  let D := E × ((i : ι) → Fin (n i) → ℝ)
  let p : D →ᵃ[ℝ] E := AffineMap.fst
  let q (i : ι) : D →ᵃ[ℝ] (Fin (n i) → ℝ) :=
    (AffineMap.proj (P := fun j => Fin (n j) → ℝ) i).comp AffineMap.snd
  let C : D →ᵃ[ℝ] ((i : ι) → (Fin (k i) → ℝ) × E) :=
    AffineMap.pi fun i => ((B i).comp (q i)).prod ((π i).comp (q i) - p)
  let I := Σ i, Fin (r i)
  let a (j : I) := (A j.1 j.2).comp (q j.1)
  suffices (⋂ i, S i) = p '' {y | C y = 0 ∧ ∀ j : I, (a j y).PosSemidef} by
    rw [this]
    exact of_system (fun j : I => d j.1 j.2) a C p
  ext x
  rw [mem_iInter]
  constructor
  · intro hx
    have hx' (i) := repr i ▸ hx i
    choose y hy eqn using hx'
    refine ⟨(x,y),⟨funext fun i => ?_,fun j => (hy j.1).2 j.2⟩,rfl⟩
    exact Prod.ext (hy i).1 (sub_eq_zero.mpr (eqn i))
  · rintro ⟨⟨u,y⟩,⟨hy,hA⟩,rfl⟩ i
    rw [repr i]
    exact ⟨y i,⟨congrArg Prod.fst (congrFun hy i),fun j => hA ⟨i,j⟩⟩,
      sub_eq_zero.mp (congrArg Prod.snd (congrFun hy i))⟩

theorem all [Finite ι] {P : ι → E → Prop} (hp : ∀ i, Liftable {x | P i x}) :
    Liftable {x | ∀ i, P i x} := by
  rw [ofPred_forall]
  exact iInter hp

theorem and {P Q : E → Prop} (hp : Liftable {x | P x}) (hq : Liftable {x | Q x}) :
    Liftable {x | P x ∧ Q x} := by
  have h := all (P := fun b : Bool => cond b Q P) (by
    intro b
    cases b
    · exact hp
    · exact hq)
  simpa only [Bool.forall_bool,Bool.cond_false,Bool.cond_true] using h

theorem inter {S T : Set E} (hs : Liftable S) (ht : Liftable T) : Liftable (S ∩ T) :=
  and (P := fun x => x ∈ S) (Q := fun x => x ∈ T) hs ht

end Minlp.AllocationPath.Liftable
