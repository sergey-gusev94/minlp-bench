module

public import Minlp.PartitionPatterns

@[expose] public section

/-!
# Pair encoding of partitions

The binary value `true` means separation. Both star rows and nonlinear
star costs may be arbitrary functions of the separation bits at their
centre. The pair coefficient is paid in two equal halves.
-/

noncomputable section
namespace Minlp.PartitionPatterns
open Finset

variable {I : Type*} [DecidableEq I] [Fintype I]

structure Triangles (s : I → I → Bool) : Prop where
  diag : ∀ i, s i i = false
  symm : ∀ i j, s i j = s j i
  triangle : ∀ i j k, (s i k).toNat ≤ (s i j).toNat + (s j k).toNat

def block (s : I → I → Bool) (i : I) := univ.filter (fun j => s i j = false)

def partition (s : I → I → Bool) := univ.image (block s)

def ClusterCover (P : Finset (Finset I)) :=
  (∀ C ∈ P, C.Nonempty) ∧ CoversOn id univ P

def outside (C : Finset I) (v : I) := decide (v ∉ C)

def separate (P : Finset (Finset I)) (u v : I) : Bool :=
  decide (¬ ∃ C ∈ P, u ∈ C ∧ v ∈ C)

variable {s : I → I → Bool} {P : Finset (Finset I)}

omit [DecidableEq I] in
@[simp] theorem mem_block {u v : I} : v ∈ block s u ↔ s u v = false := by simp [block]

omit [DecidableEq I] in
private theorem same (h : Triangles s) {u v : I} (hu : v ∈ block s u) :
    block s v = block s u := by
  have hv := mem_block.mp hu
  ext k
  rw [mem_block, mem_block]
  have h₁ := h.triangle u v k
  have h₂ := h.triangle v u k
  rw [h.symm v u, hv] at h₂
  rw [hv] at h₁
  cases ha : s u k <;> cases hb : s v k <;> simp_all

theorem pair_to_cover (h : Triangles s) : ClusterCover (partition s) := by
  refine ⟨?_, fun _ _ => subset_univ _, fun i _ => ?_⟩
  · intro C hC
    obtain ⟨i, _, rfl⟩ := mem_image.mp hC
    exact ⟨i, mem_block.mpr (h.diag i)⟩
  · refine ⟨block s i, ⟨mem_image_of_mem _ (mem_univ i), mem_block.mpr (h.diag i)⟩, ?_⟩
    rintro C ⟨hc, hi⟩
    obtain ⟨j, _, rfl⟩ := mem_image.mp hc
    exact (same h hi).symm

private theorem row_eq (h : ClusterCover P) {C : Finset I} (hc : C ∈ P) {u : I} (hu : u ∈ C) :
    separate P u = outside C := by
  funext v
  have e : (∃ D ∈ P, u ∈ D ∧ v ∈ D) ↔ v ∈ C := by
    constructor
    · rintro ⟨D, hd, hu', hv⟩
      have eq : D = C := (h.2.2 u (mem_univ u)).unique ⟨hd, hu'⟩ ⟨hc, hu⟩
      exact eq ▸ hv
    · exact fun hv => ⟨C, hc, hu, hv⟩
  simp [separate, outside, e]

theorem cover_to_pair (h : ClusterCover P) : Triangles (separate P) := by
  constructor
  · intro i
    obtain ⟨C, hc, hi⟩ := (h.2.2 i (mem_univ i)).exists
    rw [row_eq h hc hi]
    simp [outside, show i ∈ C from hi]
  · intro i j
    simp only [separate, and_comm]
  · intro i j k
    obtain ⟨C, hc, hi⟩ := (h.2.2 i (mem_univ i)).exists
    rw [row_eq h hc hi]
    by_cases hj : j ∈ C
    · rw [row_eq h hc hj]
      simp [outside, hj]
    · have h₁ : (outside C k).toNat ≤ 1 := by cases outside C k <;> decide
      simpa [outside, hj] using h₁.trans (Nat.le_add_right 1 (separate P j k).toNat)

theorem pair_inverse (h : Triangles s) : separate (partition s) = s := by
  funext i
  have hi : i ∈ block s i := mem_block.mpr (h.diag i)
  rw [row_eq (pair_to_cover h) (mem_image_of_mem _ (mem_univ i)) hi]
  funext v
  simp [outside]

theorem cover_inverse (h : ClusterCover P) : partition (separate P) = P := by
  have e (C : Finset I) (hc : C ∈ P) (u : I) (hu : u ∈ C) :
      block (separate P) u = C := by
    ext v
    rw [mem_block, row_eq h hc hu]
    simp [outside]
  ext C
  constructor
  · intro hc
    obtain ⟨i, _, rfl⟩ := mem_image.mp hc
    obtain ⟨D, hd, hi⟩ := (h.2.2 i (mem_univ i)).exists
    rwa [e D hd i hi]
  · intro hc
    obtain ⟨i, hi⟩ := h.1 C hc
    exact mem_image.mpr ⟨i, mem_univ _, e C hc i hi⟩

theorem star_rows (h : ClusterCover P) (good : I → (I → Bool) → Prop) :
    (∀ u, good u (separate P u)) ↔ ∀ C ∈ P, ∀ u ∈ C, good u (outside C) := by
  constructor
  · intro g C hc u hu
    rw [← row_eq h hc hu]
    exact g u
  · intro g u
    obtain ⟨C, hc, hu⟩ := (h.2.2 u (mem_univ u)).exists
    rw [row_eq h hc hu]
    exact g C hc u hu

/-- With symmetric pair costs, summing the two oriented half costs pays
one coefficient per separated unordered pair. -/
def centreCost (c : I → I → ℝ) (g : I → (I → Bool) → ℝ) (u : I) (row : I → Bool) :=
  (∑ v with row v, c u v) / 2 + g u row

def clusterCost (c : I → I → ℝ) (g : I → (I → Bool) → ℝ) (C : Finset I) :=
  ∑ u ∈ C, centreCost c g u (outside C)

theorem pair_cost (h : ClusterCover P) (c : I → I → ℝ) (g : I → (I → Bool) → ℝ) :
    (∑ C ∈ P, clusterCost c g C) = ∑ u, centreCost c g u (separate P u) := by
  have hu : P.biUnion id = univ := by
    ext u
    exact iff_of_true (mem_biUnion.mpr (h.2.2 u (mem_univ u)).exists) (mem_univ u)
  have hd : Set.PairwiseDisjoint (↑P : Set (Finset I)) (id : Finset I → Finset I) := by
    intro C hc D hd ne
    exact disjoint_left.mpr fun u hu hv =>
      ne ((h.2.2 u (mem_univ u)).unique ⟨hc, hu⟩ ⟨hd, hv⟩)
  rw [← hu, sum_biUnion hd]
  refine sum_congr rfl fun C hc => sum_congr rfl fun u hu => ?_
  rw [row_eq h hc hu]

/-- Counting each unordered pair only once gives the same objective.
The order serves only to choose its representative. -/
theorem pair_value {V : Type*} [LinearOrder V] [Fintype V]
    {P : Finset (Finset V)} (h : ClusterCover P)
    (c : V → V → ℝ) (symm : ∀ u v, c u v = c v u) (g : V → (V → Bool) → ℝ) :
    (∑ C ∈ P, clusterCost c g C) =
      (∑ u, ∑ v with u < v ∧ separate P u v, c u v) + ∑ u, g u (separate P u) := by
  let t (u v : V) := if u < v ∧ separate P u v then c u v else 0
  have split (u v : V) : (if separate P u v then c u v else 0) = t u v + t v u := by
    rcases lt_trichotomy u v with huv | rfl | hvu
    · simp [t, huv, not_lt.mpr huv.le]
    · simp [t, (cover_to_pair h).diag]
    · simp [t, hvu, not_lt.mpr hvu.le, (cover_to_pair h).symm v u, symm v u]
  rw [pair_cost h c g]
  simp only [centreCost, sum_add_distrib, div_eq_mul_inv, ← sum_mul]
  congr 1
  simp only [sum_filter, split, sum_add_distrib]
  rw [sum_comm (f := fun u v => t v u)]
  unfold t
  ring

end Minlp.PartitionPatterns
