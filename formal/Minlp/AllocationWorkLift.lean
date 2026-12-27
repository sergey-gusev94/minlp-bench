module

public import Minlp.AllocationWorkVertices
public import Minlp.AllocationWorkSupport

@[expose] public section

/-!
# Constructing the lift without independence or duplicate tests

For every upper set and every collection of objects, try every tuple of
r+1 vertex statuses. Keep a block if every vertex test succeeds. The
convex hull on any extra block is contained in the original domain.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset AllocationSupport AllocationSupport.Rational Module
open scoped Classical

variable {V J L : Type*} [DecidableEq V] [Fintype V]
    (E : V → V → Prop) (k r : ℕ)

/-- The combinatorial indices depend only on the graph, k and r. -/
abbrev BlockId :=
  Σ T : ↥(small (univ : Finset V) k), Σ C : ↥(small (objects E) r),
    Fin (r+1) → ↥(statuses true (changing T.val (C.val.biUnion id)))

/-- The number of status assignments per face is independent of the
number of fixed caps. -/
theorem vertex_tests (T : Finset V) {C : Finset (Finset V)}
    (hc : C ∈ small (objects E) r) :
    (statuses true (changing T (C.biUnion id))).card ≤ 3^(2*r) := by
  rw [card_statuses]
  apply Nat.pow_le_pow_right (by decide)
  refine le_trans ?_ (union_size hc)
  exact card_le_card_of_injOn Subtype.val (fun _ hi => (mem_filter.mp hi).2)
    Subtype.val_injective.injOn

def tupleCount (r : ℕ) := (3^(2*r))^(r+1)

theorem block_limit : Fintype.card (BlockId E k r) ≤
    choices (Fintype.card V) k * choices (Fintype.card V + (edges E).card) r * tupleCount r := by
  rw [mul_assoc,← card_objects,← card_small,← card_univ (α := V),← card_small]
  simp only [BlockId,Fintype.card_sigma,Fintype.card_fun,Fintype.card_fin,
    Fintype.card_coe]
  rw [← Nat.nsmul_eq_mul,← Nat.nsmul_eq_mul (small (objects E) r).card]
  rw [← Fintype.card_coe (small (univ : Finset V) k),← Fintype.card_coe (small (objects E) r)]
  refine (sum_le_card_nsmul _ _ _ ?_).trans_eq (by rw [card_univ])
  intro T _
  refine (sum_le_card_nsmul _ _ _ ?_).trans_eq (by rw [card_univ])
  intro C _
  exact Nat.pow_le_pow_left (vertex_tests E r T.val C.property) _

variable {E k r}
    [DecidableEq J] [Fintype J] (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ)

abbrev localVars (a : BlockId E k r) := Coordinates a.1.val (a.2.1.val.biUnion id)

def vertices (a : BlockId E k r) := zeroCost A h u a.1.val (a.2.1.val.biUnion id)

def passes (a : BlockId E k r) :=
  every fun i => (vertices A h u a).keep (a.2.2 i).val

def corner (a : BlockId E k r) (i : Fin (r+1)) :=
  allocation A h u a.1.val (a.2.1.val.biUnion id) (a.2.2 i).val

def retained (E : V → V → Prop) (k r : ℕ) :=
  univ.filter fun a : BlockId E k r => (passes A h u a).result = true

theorem retained_iff (a : BlockId E k r) :
    a ∈ retained A h u E k r ↔ ∀ i, ((vertices A h u a).keep (a.2.2 i).val).result = true := by
  simp [retained,passes]

theorem block_valid (hu : ∀ i, 0 ≤ u i) (a : BlockId E k r)
    (ha : a ∈ retained A h u E k r) {x : V → ℝ} (hx : x ∈ convexHull ℝ (Set.range (corner A h u a))) :
    domain A h u x := by
  have hs : Set.range (corner A h u a) ⊆
      (points A h u a.1.val (a.2.1.val.biUnion id) : Set _) := by
    rintro _ ⟨i,rfl⟩
    exact mem_image.mpr ⟨(a.2.2 i).val,mem_filter.mpr
      ⟨mem_univ _,(retained_iff A h u a).mp ha i⟩,rfl⟩
  have hf := convexHull_mono (𝕜 := ℝ) hs hx
  rw [points_hull] at hf
  exact ⟨hf.1,face_box hf.2 (fun i => Rat.cast_nonneg.mpr (hu i))⟩

omit [Fintype V] in
private theorem fixed_status {T F : Finset V} {s : Coordinates T F → Option Bool}
    (ok : ((zeroCost A h u T F).keep s).result = true) :
    s ∈ statuses true (changing T F) := by
  have can := ((zeroCost A h u T F).keep_eq s).mp ok |>.1
  refine mem_statuses.mpr ⟨fun _ _ => by simp [alphabet],fun i hi => can i ?_⟩
  have ht : i.val ∈ T := (mem_union.mp i.property).resolve_right
    (fun hf => hi (mem_filter.mpr ⟨mem_univ _,hf⟩))
  change faceLower u T i = u i
  exact ite_eq_left ht

theorem coverage (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hu : ∀ i, 0 ≤ u i) (hk : capBound A h u k)
    (hr : finrank ℝ (LinearMap.range (rows A)) ≤ r) (ℓ : L → V) :
    convexHull ℝ (atoms E ℓ (domain A h u)) =
      convexHull ℝ (atoms E ℓ fun y => ∃ a ∈ retained A h u E k r,
        y ∈ convexHull ℝ (Set.range (corner A h u a))) := by
  apply Set.Subset.antisymm
  · have hh := capped_faces_hull (rows A) (point h) E ℓ (point u) color hc k
      (fun i => Rat.cast_nonneg.mpr (hu i)) (fun x hx hb => hk x ⟨hx,hb⟩)
    unfold domain
    rw [hh]
    apply convexHull_mono
    rintro _ ⟨x,t,⟨hx,⟨T,F⟩,hf,hbox⟩,ht,rfl⟩
    obtain ⟨hT,had,_⟩ := (mem_faces color hc).mp hf
    obtain ⟨C,hC,e⟩ := collection color hc had
    have hF : C.biUnion id = F := by
      rw [← e]
      ext i
      simp
    clear e
    subst F
    obtain ⟨w,ok,mem⟩ := cover_face A h u T (C.biUnion id)
      ((face_bounds color hc hf).2.trans hr) (x := x) ⟨hx,hbox⟩
    obtain ⟨sub,size⟩ := mem_small.mp hC
    let a : BlockId E k r := ⟨⟨T,mem_small.mpr ⟨subset_univ _,hT⟩⟩,
      ⟨C,mem_small.mpr ⟨sub,size.trans hr⟩⟩,fun i => ⟨w i,fixed_status A h u (ok i)⟩⟩
    exact ⟨x,t,⟨a,(retained_iff A h u a).mpr ok,mem⟩,ht,rfl⟩
  apply convexHull_mono
  rintro _ ⟨x,t,⟨a,ha,hx⟩,ht,rfl⟩
  exact ⟨x,t,block_valid A h u hu a ha hx,ht,rfl⟩

def matrices (E : V → V → Prop) (k r : ℕ) :=
  Blocks.family (corner A h u) (retained A h u E k r)

theorem constructed_order {s} (hs : s ∈ matrices A h u E k r) : s.card = r+1 := by
  obtain ⟨a,_,rfl⟩ := Blocks.from_family _ _ hs
  exact (Blocks.order _ _).trans (Fintype.card_fin _)

theorem constructed_count (E : V → V → Prop) (k r : ℕ) :
    (matrices A h u E k r).card ≤ Fintype.card (BlockId E k r) := by
  rw [matrices,Blocks.count]
  exact card_le_univ _

theorem constructed_lift (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hu : ∀ i, 0 ≤ u i) (hk : capBound A h u k)
    (hr : finrank ℝ (LinearMap.range (rows A)) ≤ r) (hr3 : r ≤ 3) (ℓ : L → V) :
    convexHull ℝ (atoms E ℓ (domain A h u)) =
      Blocks.project E (L := L) (BlockId E k r) (Fin (r+1)) ''
        momentSDP (matrices A h u E k r) (Blocks.observed E _ _) (Sum.inl ∘ ℓ) := by
  rw [matrices,Blocks.exact_projection _ _ _ _ (by rw [Fintype.card_fin]; omega)]
  exact coverage A h u color hc hu hk hr ℓ

end Minlp.AllocationWork
