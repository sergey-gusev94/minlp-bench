module

public import Minlp.AllocationSupport
public import Minlp.DNNBasic
public import Mathlib.Analysis.Convex.Combination

@[expose] public section

/-!
# Allocation moments on a finite cover

Each block is indexed by the vertices of one simplex. The completely positive
formulation works for vertex sets of any size, even if the vertices are
affinely dependent. A rank-one block represents a single allocation. In the
opposite direction each nonzero factor gives one allocation, and subtracting
the global square surplus from all its hypograph coordinates realizes every
feasible slack.
-/

namespace Minlp.AllocationSupport
noncomputable section

open Matrix Finset

variable {V L : Type*}

abbrev MomentBlocks (C : Finset (Finset (V → ℝ))) :=
  (s : C) → Matrix s.val s.val ℝ

variable {C : Finset (Finset (V → ℝ))} {E : V → V → Prop} {ℓ : L → V}

/-- The sum of the block bilinear forms. The two arguments evaluate
either a coordinate or the constant one on each vertex. -/
def blockMoment (W : MomentBlocks C) (f g : (V → ℝ) → ℝ) : ℝ :=
  ∑ s : C, ∑ i : s.val, ∑ j : s.val, W s i j * f i.val * g j.val

/-- The four families of affine rows are the mass equation, means, edge
products and upper bounds on the retained square hypographs. -/
def MomentRows (W : MomentBlocks C) (E : V → V → Prop) (ℓ : L → V)
    (p : Moments ℝ L E) : Prop :=
  blockMoment W 1 1 = 1 ∧
  (∀ i, blockMoment W (fun x => x i) 1 = p.1 i) ∧
  (∀ e, blockMoment W (fun x => x e.val.1) (fun x => x e.val.2) = p.2.1 e) ∧
  ∀ j, p.2.2 j ≤ blockMoment W (fun x => x (ℓ j)) (fun x => x (ℓ j))

def momentCP (C : Finset (Finset (V → ℝ))) (E : V → V → Prop) (ℓ : L → V) :
    Set (Moments ℝ L E) :=
  {p | ∃ W : MomentBlocks C, (∀ s, DNN.CP (W s)) ∧ MomentRows W E ℓ p}

/-- One positive semidefinite, entrywise nonnegative block per simplex. -/
def momentSDP (C : Finset (Finset (V → ℝ))) (E : V → V → Prop) (ℓ : L → V) :
    Set (Moments ℝ L E) :=
  {p | ∃ W : MomentBlocks C, (∀ s, (W s).PosSemidef ∧ ∀ i j, 0 ≤ W s i j) ∧
    MomentRows W E ℓ p}

private theorem blockMoment_mix (W Z : MomentBlocks C) (a b : ℝ) (f g : (V → ℝ) → ℝ) :
    blockMoment (a • W + b • Z) f g = a * blockMoment W f g + b * blockMoment Z f g := by
  simp only [blockMoment, Pi.add_apply, Pi.smul_apply, Matrix.add_apply, Matrix.smul_apply,
    smul_eq_mul, add_mul, mul_assoc, sum_add_distrib, mul_sum]

theorem convex_momentCP : Convex ℝ (momentCP C E ℓ) := by
  rintro p ⟨W, hW, hw, hwx, hwz, hwt⟩ q ⟨Z, hZ, hz, hzx, hzz, hzt⟩ a b ha hb hab
  refine ⟨a • W + b • Z, fun s => ((hW s).smul ha).add ((hZ s).smul hb),
    ?_, fun i => ?_, fun e => ?_, fun j => ?_⟩
  · rw [blockMoment_mix, hw, hz, mul_one, mul_one, hab]
  · rw [blockMoment_mix, hwx, hzx]
    rfl
  · rw [blockMoment_mix, hwz, hzz]
    rfl
  · rw [blockMoment_mix]
    exact add_le_add (mul_le_mul_of_nonneg_left (hwt j) ha) (mul_le_mul_of_nonneg_left (hzt j) hb)

private theorem rank_one_moment [DecidableEq C] (s : C) (w : (V → ℝ) → ℝ)
    (f g : (V → ℝ) → ℝ) :
    blockMoment (C := C)
      (Pi.single s (vecMulVec (fun i : s.val => w i.val) (fun i : s.val => w i.val))) f g =
      (∑ i ∈ s.val, w i * f i) * (∑ j ∈ s.val, w j * g j) := by
  unfold blockMoment
  rw [Fintype.sum_eq_single s, Pi.single_eq_same, ← sum_coe_sort s.val, ← sum_coe_sort s.val,
    sum_mul_sum]
  · refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [vecMulVec_apply]
    ring
  · intro t ht
    simp [Pi.single_eq_of_ne ht]

private theorem atom_mem_momentCP {x : V → ℝ} {t : L → ℝ} {s : Finset (V → ℝ)}
    (hs : s ∈ C) (hx : x ∈ convexHull ℝ (s : Set (V → ℝ))) (ht : ∀ j, t j ≤ x (ℓ j)^2) :
    lift E x t ∈ momentCP C E ℓ := by
  classical
  obtain ⟨w, hw, hsum, hwx⟩ := Finset.mem_convexHull'.mp hx
  let u : C := ⟨s, hs⟩
  let β : u.val → ℝ := fun i => w i.val
  have hv (i : V) : ∑ y ∈ u.val, w y * y i = x i := by
    simpa [Finset.sum_apply] using congrFun hwx i
  have h1 : ∑ y ∈ u.val, w y * (1 : (V → ℝ) → ℝ) y = 1 := by
    simpa [u] using hsum
  refine ⟨Pi.single u (vecMulVec β β), fun a => ?_, ?_, fun i => ?_, fun e => ?_, fun j => ?_⟩
  · by_cases ha : a = u
    · subst a
      rw [Pi.single_eq_same]
      exact DNN.CP.rankOne fun i => hw _ i.property
    · rw [Pi.single_eq_of_ne ha]
      exact DNN.CP.zero
  · rw [rank_one_moment u w, h1, mul_one]
  · rw [rank_one_moment u w, hv, h1, mul_one]
    rfl
  · rw [rank_one_moment u w, hv, hv]
    rfl
  · rw [rank_one_moment u w, hv, ← sq]
    exact ht j

/-- A finite mixture that has enough square mass can realize all hypographs
simultaneously. The point at a zero-weight index can be arbitrary. -/
private theorem mixture_mem {I : Type*} [Fintype I] {P : (V → ℝ) → Prop}
    (p : Moments ℝ L E) (w : I → ℝ) (x : I → V → ℝ)
    (hn : ∀ i, 0 ≤ w i) (hw : ∑ i, w i = 1) (hx : ∀ i, w i ≠ 0 → P (x i))
    (hm : ∀ j, ∑ i, w i * x i j = p.1 j)
    (he : ∀ e, ∑ i, w i * (x i e.val.1 * x i e.val.2) = p.2.1 e)
    (ht : ∀ j, p.2.2 j ≤ ∑ i, w i * x i (ℓ j)^2) :
    p ∈ convexHull ℝ (atoms E ℓ P) := by
  let d := fun j => (∑ i, w i * x i (ℓ j)^2) - p.2.2 j
  let t := fun i j => x i (ℓ j)^2 - d j
  let y := fun i => lift E (x i) (t i)
  have hy (i : I) (hi : w i ≠ 0) : y i ∈ convexHull ℝ (atoms E ℓ P) :=
    subset_convexHull ℝ _ ⟨x i, t i, hx i hi,
      fun j => sub_le_self _ (sub_nonneg.mpr (ht j)), rfl⟩
  have hp : ∑ i, w i • y i = p := by
    refine Prod.ext (funext fun j => ?_) (Prod.ext (funext fun e => ?_) (funext fun j => ?_))
    · simpa [Prod.fst_sum, Finset.sum_apply, y, lift] using hm j
    · simpa [Prod.snd_sum, Prod.fst_sum, Finset.sum_apply, y, lift] using he e
    · simp only [Prod.snd_sum, Finset.sum_apply, y, lift, Prod.smul_snd, Pi.smul_apply,
        smul_eq_mul, t, mul_sub, sum_sub_distrib, ← sum_mul, hw, one_mul, d, sub_sub_cancel]
  have h := (convex_convexHull ℝ _).finsum_mem hn
    ((finsum_eq_sum_of_fintype w).trans hw) hy
  rwa [finsum_eq_sum_of_fintype, hp] at h

/-- A missing coordinate means the constant one. -/
def probe : Option V → (V → ℝ) → ℝ
  | none => 1
  | some i => fun x => x i

variable {s : Finset (V → ℝ)}

private def normalized (w : s → ℝ) (j : V) : ℝ :=
  (∑ i, w i * i.val j) / (∑ i, w i)

private theorem normalized_mem {w : s → ℝ} (hw : ∀ i, 0 ≤ w i) (hp : (∑ i, w i) ≠ 0) :
    normalized w ∈ convexHull ℝ (s : Set (V → ℝ)) := by
  refine mem_convexHull_of_exists_fintype (fun i => w i / (∑ j, w j))
    (fun i : s => i.val) (fun i => div_nonneg (hw i) (sum_nonneg fun j _ => hw j))
    ?_ (fun i => i.property) ?_
  · simp only [div_eq_mul_inv, ← sum_mul, mul_inv_cancel₀ hp]
  · ext i
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, div_mul_eq_mul_div, normalized]
    simp only [div_eq_mul_inv, ← sum_mul]

private theorem probe_normalized {w : s → ℝ} (hw : ∀ i, 0 ≤ w i) (o : Option V) :
    (∑ i, w i * probe o i.val) = (∑ i, w i) * probe o (normalized w) := by
  cases o with
  | none => simp [probe]
  | some j =>
    by_cases h : ∑ i, w i = 0
    · have hz : ∀ i, w i = 0 := fun i =>
        (sum_eq_zero_iff_of_nonneg (fun k _ => hw k)).mp h i (mem_univ i)
      simp [hz]
    · simp only [probe, normalized, mul_div_cancel₀ _ h]

private theorem factor_moment {k : ℕ} {W : Matrix s s ℝ} {v : Fin k → s → ℝ}
    (hv : ∀ t i, 0 ≤ v t i) (he : ∀ i j, W i j = ∑ t, v t i * v t j)
    (a b : Option V) :
    (∑ i, ∑ j, W i j * probe a i.val * probe b j.val) =
    ∑ t, (∑ i, v t i)^2 * (probe a (normalized (v t)) * probe b (normalized (v t))) := by
  calc
    _ = ∑ t, (∑ i, v t i * probe a i.val) * (∑ j, v t j * probe b j.val) := by
      simp only [he, sum_mul]
      simp only [mul_sum]
      rw [sum_comm (f := fun t i => ∑ j, v t i * probe a i.val * (v t j * probe b j.val))]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun t _ => sum_congr rfl fun j _ => ?_
      ring
    _ = _ := by
      refine sum_congr rfl fun t _ => ?_
      rw [probe_normalized (hv t) a, probe_normalized (hv t) b]
      ring

private theorem momentCP_mem {p : Moments ℝ L E} (hp : p ∈ momentCP C E ℓ) :
    p ∈ convexHull ℝ (atoms E ℓ (fun x => ∃ s ∈ C, x ∈ convexHull ℝ (s : Set (V → ℝ)))) := by
  obtain ⟨W, hW, h1, hm, he, ht⟩ := hp
  choose k v hv hw using (show ∀ s : C, ∃ k : ℕ, ∃ v : Fin k → s.val → ℝ,
    (∀ t i, 0 ≤ v t i) ∧ ∀ i j, W s i j = ∑ t, v t i * v t j from hW)
  let I := (s : C) × Fin (k s)
  let w := fun t : I => (∑ i, v t.1 t.2 i)^2
  let x := fun t : I => normalized (v t.1 t.2)
  have h (a b : Option V) : blockMoment W (probe a) (probe b) =
      ∑ t : I, w t * (probe a (x t) * probe b (x t)) := by
    rw [Fintype.sum_sigma]
    exact sum_congr rfl fun i _ => factor_moment (hv i) (hw i) a b
  refine mixture_mem p w x (fun _ => sq_nonneg _) ?_ ?_ ?_ ?_ ?_
  · simpa [probe] using (h none none).symm.trans h1
  · rintro ⟨s, t⟩ hp
    refine ⟨s.val, s.property, normalized_mem (hv s t) ?_⟩
    intro hz
    exact hp ((congrArg (fun z : ℝ => z^2) hz).trans (by simp))
  · intro i
    simpa [probe] using (h (some i) none).symm.trans (hm i)
  · intro e
    exact (h (some e.val.1) (some e.val.2)).symm.trans (he e)
  · intro j
    simpa [probe, sq] using (ht j).trans_eq (h (some (ℓ j)) (some (ℓ j)))

/-- The completely positive lift is exact without any bound on simplex
dimension. Empty covers give the empty hull. -/
theorem exact_cp_blocks (C : Finset (Finset (V → ℝ))) (E : V → V → Prop) (ℓ : L → V) :
    convexHull ℝ (atoms E ℓ (fun x => ∃ s ∈ C, x ∈ convexHull ℝ (s : Set (V → ℝ)))) =
    momentCP C E ℓ := by
  refine Set.Subset.antisymm (convexHull_min ?_ convex_momentCP) (fun _ => momentCP_mem)
  rintro _ ⟨x, t, ⟨s, hs, hx⟩, ht, rfl⟩
  exact atom_mem_momentCP hs hx ht

end
end Minlp.AllocationSupport
