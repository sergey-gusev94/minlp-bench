module

public import Minlp.SignedGraphProjection
public import Minlp.SignedLiftClosure
public import Minlp.SignedComponentsGlue
public import Mathlib.Algebra.Order.Star.Real

@[expose] public section

/-!
# Homogeneous moment blocks

Homogenize every affine map of a finite lift with the assignment probability.
At zero mass an admissible output is a recession direction. The visible
coordinates of a compact component lie in the unit interval, so that
direction must vanish.
-/

noncomputable section
namespace Minlp.SignedGraph

open Set
open Minlp.AllocationPath (Liftable)

section Scaling

variable {E F : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

private def homogenize (f : E →ᵃ[ℝ] F) : (ℝ × E) →ₗ[ℝ] F :=
  f.linear.comp (LinearMap.snd ℝ ℝ E) + (LinearMap.fst ℝ ℝ E).smulRight (f 0)

private theorem at_one (f : E →ᵃ[ℝ] F) (x : E) : homogenize f (1,x) = f x := by
  change f.linear x + (1 : ℝ) • f 0 = f x
  rw [one_smul]
  simpa using (f.map_vadd (0 : E) x).symm

/-- A finite lift for the homogeneous constraints. Only nonnegative masses
are used. No boundedness of the auxiliary lift variables is needed. -/
theorem scaled_lift {S : Set E} (h : Liftable S) (h₀ : 0 ∈ S)
    (hr : ∀ z : E, (∀ t : ℝ, 0 ≤ t → t • z ∈ S) → z = 0) :
    ∃ T : Set (ℝ × E), Liftable T ∧
      ∀ (p : ℝ) (y : E), 0 ≤ p → ((p,y) ∈ T ↔ ∃ z ∈ S, p • z = y) := by
  obtain ⟨n,k,r,d,A,B,π,rfl⟩ := h
  let D := ℝ × (Fin n → ℝ)
  let L : D →ₗ[ℝ] ℝ × E := (LinearMap.fst ℝ ℝ _).prod (homogenize π)
  let C : Set D := {u | homogenize B u = 0 ∧ ∀ j, (homogenize (A j) u).PosSemidef}
  have mul {u : D} (hu : u ∈ C) {a : ℝ} (ha : 0 ≤ a) : a • u ∈ C := by
    refine ⟨by rw [map_smul,hu.1,smul_zero],fun j => ?_⟩
    rw [map_smul]
    exact (hu.2 j).smul ha
  have sum {u v : D} (hu : u ∈ C) (hv : v ∈ C) : u+v ∈ C := by
    refine ⟨by rw [map_add,hu.1,hv.1,add_zero],fun j => ?_⟩
    rw [map_add]
    exact (hu.2 j).add (hv.2 j)
  have unit (x : Fin n → ℝ) : (1,x) ∈ C ↔ B x = 0 ∧ ∀ j, (A j x).PosSemidef := by
    change (homogenize B (1,x) = 0 ∧ ∀ j, (homogenize (A j) (1,x)).PosSemidef) ↔ _
    simp only [at_one]
  have base (x : Fin n → ℝ) : L (1,x) = (1,π x) := Prod.ext rfl (at_one _ _)
  refine ⟨L '' C,?_,fun p y hp => ⟨?_,?_⟩⟩
  · exact Liftable.of_system d (fun j => (homogenize (A j)).toAffineMap)
      (homogenize B).toAffineMap L.toAffineMap
  · rintro ⟨⟨q,x⟩,hx,he⟩
    have hq : q = p := congrArg Prod.fst he
    subst q
    rcases hp.eq_or_lt with rfl | hp
    · obtain ⟨x₀,hx₀,hzero⟩ := h₀
      have hy : y = 0 := by
        apply hr
        intro a ha
        have hc := sum ((unit x₀).mpr hx₀) (mul hx ha)
        have eq : L ((1,x₀) + a • ((0,x) : D)) = (1,a • y) := by
          rw [map_add,map_smul,base,hzero,he]
          simp
        have hcomb : (1,x₀) + a • ((0,x) : D) = (1,x₀+a • x) := by
          apply Prod.ext <;> simp
        rw [hcomb] at hc eq
        rw [base] at eq
        exact ⟨_,(unit _).mp hc,congrArg Prod.snd eq⟩
      exact ⟨0,⟨x₀,hx₀,hzero⟩,by rw [hy,zero_smul]⟩
    · have hc := mul hx (inv_nonneg.mpr hp.le)
      have eq : L (p⁻¹ • ((p,x) : D)) = (1,p⁻¹ • y) := by
        rw [map_smul,he]
        apply Prod.ext <;> simp [hp.ne']
      have hcomb : p⁻¹ • ((p,x) : D) = (1,p⁻¹ • x) := by
        apply Prod.ext <;> simp [hp.ne']
      rw [hcomb] at hc eq
      rw [base] at eq
      exact ⟨_,⟨_,(unit _).mp hc,congrArg Prod.snd eq⟩,smul_inv_smul₀ hp.ne' y⟩
  · rintro ⟨_,⟨x,hx,rfl⟩,rfl⟩
    refine ⟨_,mul ((unit _).mpr hx) hp,?_⟩
    rw [map_smul,base]
    apply Prod.ext <;> simp

end Scaling

variable {V : Type} {G : SimpleGraph V} {P : Set V}

/-- Keep exactly the means, edges and all squares of a compact block. -/
def compactBlock (G : SimpleGraph V) :=
  observe G univ '' moments V

private theorem unit_bound {v : Point V} (hv : v ∈ moments V) (i j : V) :
    v.1 i ∈ Icc (0 : ℝ) 1 ∧ v.2.1 i j ∈ Icc (0 : ℝ) 1 ∧ v.2.2 i ∈ Icc (0 : ℝ) 1 := by
  apply mem_convexHull_iff.mp hv {w | w.1 i ∈ Icc (0 : ℝ) 1 ∧
    w.2.1 i j ∈ Icc (0 : ℝ) 1 ∧ w.2.2 i ∈ Icc (0 : ℝ) 1}
  · rintro _ ⟨x,hx,rfl⟩
    have hp (k) : x i*x k ∈ Icc (0 : ℝ) 1 := ⟨mul_nonneg (hx i).1 (hx k).1,
      (mul_le_of_le_one_right (hx i).1 (hx k).2).trans (hx i).2⟩
    exact ⟨hx i,hp j,by simpa [atom,sq] using hp i⟩
  · rintro x ⟨hm,he,hs⟩ y ⟨hm',he',hs'⟩ a b ha hb hab
    have hc := convex_Icc (𝕜 := ℝ) (0 : ℝ) 1
    exact ⟨hc hm hm' ha hb hab,hc he he' ha hb hab,hc hs hs' ha hb hab⟩

private theorem no_ray {x : ℝ} (h : ∀ t : ℝ, 0 ≤ t → t*x ∈ Icc (0 : ℝ) 1) : x = 0 := by
  have hx : 0 ≤ x := by simpa using (h 1 zero_le_one).1
  rcases hx.eq_or_lt with he | hp
  · exact he.symm
  · have hu := (h (2/x) (by positivity)).2
    rw [div_mul_cancel₀ _ hp.ne'] at hu
    norm_num at hu

theorem compact_scaled_lift (h : Liftable (compactBlock G)) :
    ∃ T : Set (ℝ × Observations G univ), Liftable T ∧ ∀ (p : ℝ) y, 0 ≤ p →
      ((p,y) ∈ T ↔ ∃ z ∈ compactBlock G, p • z = y) := by
  apply scaled_lift h
  · have hz : atom (0 : V → ℝ) ∈ moments V :=
      subset_convexHull ℝ _ ⟨0,fun _ => ⟨le_rfl,zero_le_one⟩,rfl⟩
    exact ⟨_,hz,by ext <;> simp [observe,atom]⟩
  · intro z hr
    refine Prod.ext (funext fun i => no_ray ?_)
      (Prod.ext (funext fun e => no_ray ?_) (funext fun i => no_ray ?_))
    · intro t ht
      obtain ⟨v,hv,he⟩ := hr t ht
      change (t • z).1 i ∈ _
      rw [← he]
      exact (unit_bound hv i i).1
    · intro t ht
      obtain ⟨v,hv,he⟩ := hr t ht
      change (t • z).2.1 e ∈ _
      rw [← he]
      exact (unit_bound hv e.val.1 e.val.2).2.1
    · intro t ht
      obtain ⟨v,hv,he⟩ := hr t ht
      change (t • z).2.2 i ∈ _
      rw [← he]
      exact (unit_bound hv i i).2.2

def componentMap (c : Component G P) :
    Point V →ₗ[ℝ] Observations c.toSimpleGraph univ :=
  (observe c.toSimpleGraph univ).comp (restrict (fun i : Vert c => i.1.1))

theorem agrees_iff {u : Point V} {c : Component G P} {v : Point (Vert c)} :
    Agrees u c v ↔ observe c.toSimpleGraph univ v = componentMap c u := by
  constructor
  · intro h
    exact Prod.ext (funext fun i => (h.mean i).symm)
      (Prod.ext (funext fun e => (h.edge e.1.1 e.1.2 e.property).symm)
        (funext fun i => (h.square i.val).symm))
  · intro h
    refine ⟨fun i => ?_,fun i => ?_,fun i j e => ?_⟩
    · exact congrArg (fun z => z.1 i) h.symm
    · exact congrArg (fun z => z.2.2 ⟨i,mem_univ i⟩) h.symm
    · exact congrArg (fun z => z.2.1 ⟨(i,j),e⟩) h.symm

end Minlp.SignedGraph
