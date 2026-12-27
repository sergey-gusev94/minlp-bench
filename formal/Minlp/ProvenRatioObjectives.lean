module

public import Minlp.RatioObjectives
public import Minlp.RatioObjectivesBits
public import Mathlib.Tactic.Choose

@[expose] public section

/-!
# Carrier optima, private bits and finite branching for fractional objectives

Tightening a private one-sided carrier preserves every attained optimal value.
At one common scale the bit witnesses can be chosen simultaneously. A tree
of scaled integer splits preserves the global bound, including at a split
whose children inherit the parent's bound.
-/

noncomputable section
namespace Minlp.Ratio
open Set Finset
open scoped Classical

variable {X : Type*} {P : Set X} {F : X → ℝ} {p : X}

section Carrier

variable {κ α B : ℝ}

/-- Every attained minimum is recovered with the tight carrier, in either
direction of elimination. This includes infeasible and unbounded problems. -/
theorem carrier_min (P : Set X) (f : X → ℝ) (hα : 0 < α) :
    IsLeast ((fun x => κ + α*f x) '' P) B ↔
      IsLeast {v : ℝ | ∃ x ∈ P, ∃ z : ℝ, f x ≤ z ∧ κ + α*z = v} B := by
  constructor
  · rintro ⟨⟨x,hx,he⟩,hb⟩
    refine ⟨⟨x,hx,f x,le_rfl,he⟩, ?_⟩
    rintro _ ⟨u,hu,z,hz,rfl⟩
    exact (one_sided hα).1.mpr (hb ⟨u,hu,rfl⟩) z hz
  · rintro ⟨⟨x,hx,z,hz,rfl⟩,hb⟩
    have h (u : X) (hu : u ∈ P) := hb ⟨u,hu,f u,le_rfl,rfl⟩
    refine ⟨⟨x,hx,le_antisymm ?_ (h x hx)⟩, ?_⟩
    · exact add_le_add_right (mul_le_mul_of_nonneg_left hz hα.le) _
    · rintro _ ⟨u,hu,rfl⟩
      exact h u hu

theorem carrier_max (P : Set X) (f : X → ℝ) (hα : 0 < α) :
    IsGreatest ((fun x => κ + α*f x) '' P) B ↔
      IsGreatest {v : ℝ | ∃ x ∈ P, ∃ z : ℝ, z ≤ f x ∧ κ + α*z = v} B := by
  constructor
  · rintro ⟨⟨x,hx,he⟩,hb⟩
    refine ⟨⟨x,hx,f x,le_rfl,he⟩, ?_⟩
    rintro _ ⟨u,hu,z,hz,rfl⟩
    exact (one_sided hα).2.mpr (hb ⟨u,hu,rfl⟩) z hz
  · rintro ⟨⟨x,hx,z,hz,rfl⟩,hb⟩
    have h (u : X) (hu : u ∈ P) := hb ⟨u,hu,f u,le_rfl,rfl⟩
    refine ⟨⟨x,hx,le_antisymm (h x hx) ?_⟩, ?_⟩
    · exact add_le_add_right (mul_le_mul_of_nonneg_left hz hα.le) _
    · rintro _ ⟨u,hu,rfl⟩
      exact h u hu

end Carrier

/-- The coordinates share a scale. All other constraints on the scaled
coordinates can be arbitrary, provided they do not use the private bits. -/
theorem project_block {I : Type*} {s L U : ℝ} {m width : I → ℕ}
    (hw : ∀ i, width i < 2^(m i)) (hl : 0 < L) (hs : s ∈ Icc L U)
    (l y : I → ℝ) (other : (I → ℝ) → Prop) :
    (other y ∧ ∃ a z : I → ℕ → ℝ, ∀ i,
      y i ∈ Icc (l i*s) ((l i+width i)*s) ∧
      (∀ j ∈ range (m i), a i j ∈ Icc (0 : ℝ) 1 ∧ Rows L U s (a i j) (z i j)) ∧
      weighted (m i) (a i) ≤ width i ∧ y i = l i*s + weighted (m i) (z i)) ↔
    other y ∧ ∀ i, y i ∈ Icc (l i*s) ((l i+width i)*s) := by
  constructor
  · rintro ⟨hy,a,z,h⟩
    exact ⟨hy, fun i => (h i).1⟩
  · rintro ⟨hy,h⟩
    have liftBits := fun i => ((project_integer (hw i) hl hs (l i) (y i)).mpr (h i)).2
    choose a z ha using liftBits
    exact ⟨hy,a,z,fun i => ⟨h i,ha i⟩⟩

/-- The finite set records all distinct floors of live leaves. Each split
uses a scaled source coordinate and its label tolerance at that node. -/
inductive BranchCover (F : X → ℝ) (p : X) : Set X → Finset ℝ → Prop
  | live {S : Set X} {b : ℝ} (hb : ∀ x ∈ S, b ≤ F x) : BranchCover F p S {b}
  | closed {S : Set X} (hc : ∀ x ∈ S, F p ≤ F x) : BranchCover F p S ∅
  | split {S : Set X} {L R : Finset ℝ} (v s : X → ℝ) (m : ℤ) (η : ℝ)
      (hs : ∀ x ∈ S, 0 < s x) (hi : ∀ x ∈ S, ∃ k : ℤ, |v x-k| ≤ η)
      (left : BranchCover F p {x ∈ S | v x*s x ≤ ((m:ℝ)+η)*s x} L)
      (right : BranchCover F p {x ∈ S | ((m:ℝ)+1-η)*s x ≤ v x*s x} R) :
      BranchCover F p S (L ∪ R)

variable {B : Finset ℝ}

/-- A checked dual at a live leaf gives its source floor. The embedding
accounts for the selected row sides, the box and the objective error. -/
theorem BranchCover.of_dual {I J : Type*} [Fintype I] [Fintype J]
    (Q : LP I J) (π : I → ℝ) (embed : X → J → ℝ) (ε : ℝ)
    (hc : ∀ x ∈ P, Q.covers π (embed x))
    (he : ∀ x ∈ P, Q.value (embed x) ≤ F x + ε) :
    BranchCover F p P {Q.bound π - ε} :=
  .live (fun x hx => Q.source_bound π (hc x hx) (he x hx))

theorem BranchCover.covers (tree : BranchCover F p P B) (x : X) (hx : x ∈ P) :
    F p ≤ F x ∨ ∃ b ∈ B, b ≤ F x := by
  induction tree with
  | live hb => exact .inr ⟨_, mem_singleton_self _, hb x hx⟩
  | closed hc => exact .inl (hc x hx)
  | split v s m η hs hi _ _ il ir =>
    obtain ⟨k,hk⟩ := hi x hx
    rcases branch m (hs x hx) hk with h|h
    · rcases il ⟨hx,h⟩ with hp|⟨b,hb,hle⟩
      · exact .inl hp
      · exact .inr ⟨b,mem_union_left _ hb,hle⟩
    · rcases ir ⟨hx,h⟩ with hp|⟨b,hb,hle⟩
      · exact .inl hp
      · exact .inr ⟨b,mem_union_right _ hb,hle⟩

/-- The incumbent is a source point. At zero tolerance the same proof
applies to exact integers. Empty leaves can close by vacuity. -/
theorem BranchCover.bound (tree : BranchCover F p P B) (hp : p ∈ P) :
    (∀ x ∈ P, (insert (F p) B).min' (insert_nonempty _ _) ≤ F x) ∧
    (B = ∅ → IsLeast (F '' P) (F p)) := by
  constructor
  · intro x hx
    rcases tree.covers x hx with h|⟨b,hb,h⟩
    · exact (min'_le _ _ (mem_insert_self _ _)).trans h
    · exact (min'_le _ _ (mem_insert_of_mem hb)).trans h
  · intro he
    refine ⟨⟨p,hp,rfl⟩, ?_⟩
    rintro _ ⟨x,hx,rfl⟩
    simpa [he] using tree.covers x hx

end Minlp.Ratio
