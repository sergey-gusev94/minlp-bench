module

public import Minlp.ActivationFacesLP
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Finset.Union
public import Mathlib.Data.Fintype.Order

@[expose] public section

/-!
# Enumerating activation faces with a verification record

Prefix signs have one slot per row, set to equality outside the prefix.
Each step tests the three extensions of each retained prefix and includes
a rational primal witness for acceptance or a rational dual witness for
rejection. Correctness applies to *any* record satisfying these checks.
-/

noncomputable section
open Finset

namespace Minlp.ActivationFaces

variable {I : Type*} [Fintype I] [DecidableEq I] {d : ℕ}

def prefixRows (r : I → Row d) (S : Finset I) (i : I) : Row d :=
  if i ∈ S then r i else ⟨0,0⟩

def trials (L : Finset (I → Ordering)) (i : I) : Finset (I → Ordering) :=
  L.biUnion fun s => univ.image (Function.update s i)

/-- The third index counts all LP tests, including unsuccessful ones. -/
inductive Tree (r : I → Row d) : Finset I → Finset (I → Ordering) → ℕ → Prop
  | start : Tree r ∅ {fun _ => .eq} 0
  | extend {S : Finset I} {L K : Finset (I → Ordering)} {n : ℕ} {i : I}
      (prev : Tree r S L n) (fresh : i ∉ S) (sub : K ⊆ trials L i)
      (yes : ∀ s ∈ K, ∃ y, Primal (prefixRows r (insert i S)) s y)
      (no : ∀ s ∈ trials L i, s ∉ K → ∃ w, (margin (prefixRows r (insert i S)) s).Dual w) :
      Tree r (insert i S) K (n + (trials L i).card)

variable {r : I → Row d} {S : Finset I} {L : Finset (I → Ordering)} {n : ℕ}

theorem exists_tree (r : I → Row d) (S : Finset I) : ∃ L n, Tree r S L n := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨_,_,.start⟩
  | @insert i S h ih =>
    obtain ⟨L,n,tree⟩ := ih
    let rows := prefixRows r (insert i S)
    let K := (trials L i).filter fun s => ∃ y, Primal rows s y
    refine ⟨K,_,.extend tree h (filter_subset _ _) (fun s hs => (mem_filter.mp hs).2) ?_⟩
    intro s hs hn
    exact (rejected rows s).mpr fun he => hn (mem_filter.mpr ⟨hs, (accepted rows s).mpr he⟩)

omit [Fintype I] in
private theorem update (r : I → Row d) (S : Finset I) (i : I) (x : Fin d → ℝ) :
    Function.update (signs (prefixRows r S) x) i (signs r x i) =
      signs (prefixRows r (insert i S)) x := by
  funext j
  by_cases h : j = i
  · subst j; simp [signs, prefixRows]
  simp [h, signs, prefixRows]

/-- No face can be lost at a rejected branch, including equality faces. -/
theorem Tree.correct (t : Tree r S L n) (s : I → Ordering) :
    s ∈ L ↔ ∃ x, signs (prefixRows r S) x = s := by
  induction t generalizing s with
  | start =>
    have h (x : Fin d → ℝ) : signs (prefixRows r ∅) x = fun _ => .eq := by
      funext i
      simp [signs, prefixRows, Row.eval]
    simp [h, eq_comm]
  | @extend S L K n i _ _ _ yes no ih =>
    constructor
    · exact fun hs => (accepted _ _).mp (yes _ hs)
    rintro ⟨x,rfl⟩
    have mem : signs (prefixRows r (insert i S)) x ∈ trials L i :=
      mem_biUnion.mpr ⟨_, (ih _).mpr ⟨x,rfl⟩, mem_image.mpr ⟨_,mem_univ _,update r S i x⟩⟩
    exact by_contra fun hn => (rejected _ _).mp (no _ mem hn) ⟨x,rfl⟩

theorem Tree.full (t : Tree r univ L n) (s : I → Ordering) :
    s ∈ L ↔ ∃ x, signs r x = s := by
  simpa [show prefixRows r univ = r from by funext i; simp [prefixRows]] using t.correct s

/-- A sample in the lifted space need not satisfy the monomial equations. -/
theorem Tree.samples (t : Tree r univ L n) :
    ∃ x : L → Fin d → ℚ, ∀ s : L, signs r (fun i => x s i) = s.val := by
  choose y hy using fun s : L => (accepted r s.val).mpr ((t.full _).mp s.property)
  exact ⟨fun s i => y s (some i) / y s none, fun s => sample _ _ (hy s)⟩

theorem trials_count (L : Finset (I → Ordering)) (i : I) :
    (trials L i).card ≤ L.card * 3 := by
  refine card_biUnion_le.trans ((sum_le_sum fun s _ => ?_).trans (b := ∑ _ ∈ L, 3) ?_)
  · exact card_image_le.trans (by decide)
  simp

/-- All retained prefixes satisfy the arrangement bound. Inactive rows
are identically zero and introduce no new sign patterns. -/
theorem Tree.face_count (t : Tree r S L n) :
    L.card ≤ ∑ j ∈ range (d + 1), 2^j * (Fintype.card I).choose j := by
  let a : I → (Fin d → ℝ) →ₗ[ℝ] ℝ := fun i =>
    ∑ j, ((prefixRows r S i).slope j : ℝ) • LinearMap.proj j
  let b := fun i => ((prefixRows r S i).offset : ℝ)
  have e : (L : Set (I → Ordering)) =
      Set.range (fun x => fun i => compare (a i x + b i) 0) := by
    ext s
    simp only [mem_coe, t.correct, Set.mem_range, a, b,
      LinearMap.sum_apply, LinearMap.smul_apply, LinearMap.proj_apply, smul_eq_mul]
    rfl
  rw [← Set.ncard_coe_finset, e]
  simpa only [Module.finrank_pi, Fintype.card_fin] using Arrangement.face_bound a b

/-- Total LP tests through this level, including rejected children. -/
theorem Tree.test_count (t : Tree r S L n) :
    n ≤ S.card * ((∑ j ∈ range (d + 1), 2^j * (Fintype.card I).choose j) * 3) := by
  induction t with
  | start => exact Nat.zero_le _
  | @extend S L K n i prev fresh _ _ _ ih =>
    rw [card_insert_of_notMem fresh, Nat.succ_mul]
    exact Nat.add_le_add ih ((trials_count L i).trans (Nat.mul_le_mul_right _ prev.face_count))

end Minlp.ActivationFaces
