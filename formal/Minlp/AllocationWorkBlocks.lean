module

public import Minlp.AllocationMomentDNN

@[expose] public section

/-!
# Semidefinite blocks with repeated vertices

A construction can emit blocks in enumeration order without testing
equalities among their vertices. Give each occurrence of a vertex a
separate unit coordinate. The extra coordinates occur only in the mean
rows. Forgetting those means gives the desired projection.
-/

noncomputable section
namespace Minlp.AllocationWork.Blocks
open AllocationSupport Finset Sum
open scoped Classical

variable {V L B I : Type*} (x : B → I → V → ℝ) (D : Finset B)

/-- The extra coordinate for a vertex records its block and its position
in that block. -/
def vertex (b : B) (i : I) : V ⊕ (B × I) → ℝ
  | inl v => x b i v
  | inr p => if (b,i) = p then 1 else 0

theorem distinct {b c : B} {i j : I} (he : vertex x b i = vertex x c j) :
    (b,i) = (c,j) := by
  have h := congrFun he (inr (b,i))
  by_contra hn
  simp [vertex,Ne.symm hn] at h

variable [Fintype I]

def block (b : B) := univ.image (vertex x b)
def family := D.image (block x)

theorem from_family {s} (hs : s ∈ family x D) : ∃ b ∈ D, block x b = s :=
  mem_image.mp hs

theorem from_block {b : B} {y} (hy : y ∈ block x b) : ∃ i, vertex x b i = y := by
  obtain ⟨i,_,e⟩ := mem_image.mp hy
  exact ⟨i,e⟩

theorem order (b : B) : (block x b).card = Fintype.card I := by
  rw [block,card_image_of_injective,card_univ]
  exact fun _ _ e => (Prod.mk.inj (distinct x e)).2

theorem count [Nonempty I] : (family x D).card = D.card := by
  refine card_image_of_injective D ?_
  intro b c he
  obtain ⟨i⟩ := ‹Nonempty I›
  have hm : vertex x b i ∈ block x c := he ▸ mem_image_of_mem (vertex x b) (mem_univ i)
  obtain ⟨j,_,eq⟩ := mem_image.mp hm
  exact (Prod.mk.inj (distinct x eq.symm)).1

variable (E : V → V → Prop) (ℓ : L → V)

def observed (B I : Type*) : V ⊕ (B × I) → V ⊕ (B × I) → Prop
  | inl i,inl j => E i j
  | _,_ => False

def restrict (B I : Type*) : ((V ⊕ (B × I)) → ℝ) →ₗ[ℝ] (V → ℝ) where
  toFun y v := y (inl v)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

def project (B I : Type*) :
    Moments ℝ L (observed E B I) →ₗ[ℝ] Moments ℝ L E where
  toFun z := (restrict B I z.1, fun e => z.2.1 ⟨(inl e.val.1,inl e.val.2),e.property⟩,z.2.2)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem restrict_block (b : B) :
    restrict B I '' convexHull ℝ (block x b : Set _) = convexHull ℝ (Set.range (x b)) := by
  rw [LinearMap.image_convexHull]
  congr 1
  ext y
  constructor
  · rintro ⟨z,hz,rfl⟩
    obtain ⟨i,_,rfl⟩ := mem_image.mp hz
    exact ⟨i,rfl⟩
  rintro ⟨i,rfl⟩
  exact ⟨vertex x b i,mem_image_of_mem (vertex x b) (mem_univ i),rfl⟩

/-- The projection uses one matrix per active block, of order equal to
the tuple length, including when the same allocation occurs twice. -/
theorem exact_projection (hi : Fintype.card I ≤ 4) :
    project E (L := L) B I '' momentSDP (family x D) (observed E B I) (inl ∘ ℓ) =
      convexHull ℝ (atoms E ℓ fun y => ∃ b ∈ D, y ∈ convexHull ℝ (Set.range (x b))) := by
  have h : ∀ s ∈ family x D, s.card ≤ 4 := by
    intro s hs
    obtain ⟨b,_,rfl⟩ := mem_image.mp hs
    exact (order x b).trans_le hi
  rw [← exact_blocks _ h,LinearMap.image_convexHull]
  congr 1
  ext p
  constructor
  · rintro ⟨_,⟨z,t,⟨s,hs,hz⟩,ht,rfl⟩,rfl⟩
    obtain ⟨b,hb,rfl⟩ := mem_image.mp hs
    refine ⟨restrict B I z,t,⟨b,hb,?_⟩,ht,rfl⟩
    rw [← restrict_block]
    exact ⟨z,hz,rfl⟩
  rintro ⟨y,t,⟨b,hb,hy⟩,ht,rfl⟩
  rw [← restrict_block] at hy
  obtain ⟨z,hz,rfl⟩ := hy
  exact ⟨_,⟨z,t,⟨block x b,mem_image_of_mem (block x) hb,hz⟩,ht,rfl⟩,rfl⟩

end Minlp.AllocationWork.Blocks
