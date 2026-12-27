module

public import Minlp.AllocationFacesCount
public import Minlp.AllocationLiftRational
public import Minlp.AllocationMomentCounts
public import Minlp.AllocationStationarySolve
public import Minlp.ProvenBorderedZMatrixLifts

@[expose] public section

/-!
# Rational support tests and encoding lengths for allocation hulls

A stationary system determines the allocation uniquely, even if its multipliers
are not unique. A small solution of the system therefore bounds the allocation.
The zero objective gives the same result for vertices. The bounds below apply
to the full systems and do not require fixed rank. They concern the sizes of
the outputs, independently of how the systems are solved.

For support tests we can skip the column rank checks entirely. We try
each union of edges and singletons. Every extra feasible candidate is
still in the domain, so the same rational comparisons suffice.
-/

namespace Minlp.AllocationSupport
open AllocationStationary BorderedZ Matrix Rational

variable {V J L : Type*} [Fintype V] [Fintype J] [DecidableEq V]
  {A : J → V → ℚ} {h : J → ℚ} {l u : V → ℚ} {Q : V → V → ℚ} {b : V → ℚ}
  {s : V → Option Bool} {y : V → ℚ} {B : ℕ}

/-- An isolated primal solution has this size even when the equality
rows are redundant and the full system is singular. -/
theorem candidate_size (c : Candidate A h l u Q b s y)
    (ha : ∀ i j, Small B (A i j)) (hh : ∀ i, Small B (h i))
    (hl : ∀ i, Small B (l i)) (hu : ∀ i, Small B (u i))
    (hq : ∀ i j, Small B (Q i j)) (hb : ∀ i, Small B (b i)) (i : V) :
    Small (solveBits (Fintype.card V + Fintype.card J) B) (y i) := by
  classical
  let M : Matrix (V ⊕ J) (V ⊕ J) ℚ := of (matrix A Q s)
  let r := rhs h l u b s
  have hm : ∀ j k, Small B (M j k) := by
    rintro (j|j) (k|k)
    · simp only [M, of_apply, matrix]
      split_ifs
      · exact hq j k
      · exact Small.one B
      · exact Small.zero B
    · simp only [M, of_apply, matrix]
      split
      · exact (ha k j).neg
      · exact Small.zero B
    · exact ha j k
    · exact Small.zero B
  have hr : ∀ j, Small B (r j) := by
    rintro (j|j)
    · cases he : s j with
      | none => simpa [r,rhs,he] using hb j
      | some t =>
        cases t
        · simpa [r,rhs,he] using hl j
        · simpa [r,rhs,he] using hu j
    · exact hh j
  obtain ⟨m,grad⟩ := c.multipliers
  let p := Sum.elim y m
  have eq : M *ᵥ p = r := by
    have sol : Solution (matrix A Q s) r (fun k => (p k : ℝ)) := by
      rw [show (fun k => (p k : ℝ)) = Sum.elim (point y) (point m) by ext (j|j) <;> rfl]
      refine (system A h l u Q b s _ _).mpr
        ⟨c.stationary.lower,c.stationary.upper,c.stationary.eqn,fun j hj => ?_⟩
      unfold point
      rw [BoxRational.grad_cast, grad j hj]
      simp
    funext j
    exact Rat.cast_injective (α := ℝ) (by simpa [M,mulVec,dotProduct] using sol j)
  obtain ⟨z,hz,keep⟩ := small_point hm hr p
  have ez : M *ᵥ z = r := by
    rw [eq] at keep
    exact funext fun j => ((keep j).2 le_rfl).antisymm ((keep j).1 le_rfl)
  let x := fun j => (z (.inl j) : ℝ)
  let w := fun j => (z (.inr j) : ℝ)
  have sol : Solution (matrix A Q s) r (Sum.elim x w) := by
    rw [show Sum.elim x w = fun j => (z j : ℝ) by ext (j|j) <;> rfl]
    intro j
    simpa [M,mulVec,dotProduct] using congrArg (Rat.cast : ℚ → ℝ) (congrFun ez j)
  obtain ⟨lo,hi,eqn,g⟩ := (system A h l u Q b s x w).mp sol
  have e : z (.inl i) = y i := Rat.cast_injective (α := ℝ)
    (congrFun (c.isolated x ⟨lo,hi,eqn,w,g⟩) i)
  rw [← e, ← Fintype.card_sum]
  exact hz _

omit [Fintype V] [Fintype J] in
private theorem face_size (hu : ∀ i, Small B (u i)) (T F : Finset V) :
    (∀ i, Small B (faceLower u T i)) ∧ (∀ i, Small B (faceUpper u T F i)) := by
  constructor <;> intro i <;> simp only [faceLower,faceUpper] <;> split
  all_goals first | exact hu i | exact Small.zero B

variable {E : V → V → Prop} {ℓ : L → V} {P : (V → ℝ) → Prop} {r N H : ℕ}

/-- The mass, mean, product and square rows all have coefficients with
polynomial-size numerators and denominators. A missing index denotes one. -/
theorem ExactLift.coefficient_size (c : ExactLift (rows A) (point h) (point u) P E ℓ r N H)
    (ha : ∀ i j, Small B (A i j)) (hh : ∀ i, Small B (h i)) (hu : ∀ i, Small B (u i))
    (S : c.simplices) (i j : S.val) (a d : Option V) :
    let t := solveBits (Fintype.card V + Fintype.card J) B
    ∃ q : ℚ, Small (t+t) q ∧ probe a i.val * probe d j.val = (q : ℝ) := by
  classical
  intro t
  obtain ⟨T,F,_,he⟩ := c.face S.val S.property
  have entry (x : S.val) (k : Option V) : ∃ q : ℚ, Small t q ∧ probe k x.val = (q : ℝ) := by
    cases k with
    | none => exact ⟨1,Small.one _,by simp [probe]⟩
    | some k =>
      have hx := he x.val x.property
      have lo : faceLower (point u) T = point (faceLower u T) := by
        ext v
        by_cases hv : v ∈ T <;> simp [faceLower,point,hv]
      have hi : faceUpper (point u) T F = point (faceUpper u T F) := by
        ext v
        by_cases hv : v ∈ T ∨ v ∈ F <;> simp [faceUpper,point,hv]
      rw [lo,hi] at hx
      obtain ⟨s,y,w,e,v⟩ := (vertex_iff_valid A h _ _ _).mp hx
      obtain ⟨low,high⟩ := face_size hu T F
      have can := (candidate_iff A h _ _ _ _ s y).mpr ⟨w,v⟩
      exact ⟨y k,candidate_size can ha hh low high
        (fun _ _ => Small.zero _) (fun _ => Small.zero _) k,by rw [e]; rfl⟩
  obtain ⟨p,hp,ep⟩ := entry i a
  obtain ⟨q,hq,eq⟩ := entry j d
  exact ⟨p*q,hp.mul hq,by rw [ep,eq,Rat.cast_mul]⟩

section
open Finset
open scoped Classical

omit [DecidableEq V] [Fintype J] in
theorem ordered_edges (hl : ∀ i, ¬ E i i) :
    Fintype.card {p : V × V // E p.1 p.2} ≤ (edges E).card * 4 := by
    let all := (edges E).biUnion fun e => e ×ˢ e
    have sub : Fintype.card {p : V × V // E p.1 p.2} ≤ all.card := by
      rw [← card_univ]
      refine card_le_card_of_injOn Subtype.val ?_ Subtype.val_injective.injOn
      rintro ⟨⟨i,j⟩,hij⟩ _
      have ne : i ≠ j := by rintro rfl; exact hl _ hij
      have mem : ({i,j} : Finset V) ∈ edges E :=
        mem_image.mpr ⟨(i,j),mem_filter.mpr ⟨mem_univ _,ne,hij⟩,rfl⟩
      exact mem_biUnion.mpr ⟨_,mem,by simp⟩
    refine sub.trans (card_biUnion_le_card_mul _ _ _ ?_)
    intro D hD
    obtain ⟨⟨i,j⟩,_,rfl⟩ := mem_image.mp hD
    rw [card_product]
    exact Nat.mul_le_mul (card_le_two) (card_le_two)

omit [Fintype J] in
/-- Total scalar variables, constraints and nonzero affine coefficients,
counting both entries of a symmetric pair. Each block contributes one
cone constraint on its matrix variable. The bound allows either or both
orientations of an observed edge. -/
theorem ExactLift.formulation_size [Fintype L] {W : Type*} [AddCommGroup W] [Module ℝ W]
    {A : (V → ℝ) →ₗ[ℝ] W} {h : W} {U : V → ℝ}
    (c : ExactLift A h U P E ℓ r N H) (hℓ : Function.Injective ℓ) (hl : ∀ i, ¬ E i i) :
    let outputs := Fintype.card V + Fintype.card {p : V × V // E p.1 p.2} + Fintype.card L
    let entries := ∑ S ∈ c.simplices, S.card^2
    let vars := entries + outputs
    let constraints := entries + outputs + 1 + c.simplices.card
    let nonzeros := entries + outputs + ∑ S ∈ c.simplices, momentNonzeros S E ℓ
    vars + constraints + nonzeros ≤
      1 + 12 * (Fintype.card V + (edges E).card) +
        N * (1 + 3 * (r+1)^2 + (H+1)^2 * (r+1)^2) := by
  have edge_count := ordered_edges hl
  have square_count := Fintype.card_le_of_injective ℓ hℓ
  have mats := c.matrix_entries
  have nz := c.moment_nonzeros hℓ
  have blocks := c.count
  dsimp only
  rw [mul_add N, mul_add N, mul_one, ← mul_assoc N 3, mul_comm N 3, mul_assoc 3]
  omega

end

namespace Rational

/-- A common size bound after forming the symmetric objective matrix. -/
def directionBits (edges squares B : ℕ) :=
  2 * (edges * (B+1) + squares * (B+1) + 1) + B + 2

variable [Fintype L] [DecidableRel E] {D : Direction E L} {k : ℕ}

/-- Every listed allocation and its score have polynomial encoding length.
The result includes the optimizer whenever the support is finite and attained. -/
theorem listed_size (hy : Listed A h u D ℓ k y)
    (ha : ∀ i j, Small B (A i j)) (hh : ∀ i, Small B (h i)) (hu : ∀ i, Small B (u i))
    (hm : ∀ i, Small B (D.mean i)) (he : ∀ i, Small B (D.edge i))
    (hs : ∀ i, Small B (D.square i)) :
    let n := Fintype.card V
    let b := directionBits (Fintype.card {p : V × V // E p.1 p.2}) (Fintype.card L) B
    let t := solveBits (n + Fintype.card J) b
    (∀ i, Small t (y i)) ∧ Small (n * (t + (n * (b+t+1) + (1+b) + 1) + 1)) (score D ℓ y) := by
  intro n b t
  have two : Small 1 2 := ⟨2,1,one_ne_zero,by norm_num,by norm_num,by norm_num⟩
  have le : B ≤ b := by unfold b directionBits; omega
  have lin (i) : Small b (D.linear i) :=
    ((hm i).neg.div two).mono (by unfold b directionBits; omega)
  have raw (i j) : Small
      (Fintype.card {p : V × V // E p.1 p.2} * (B+1) + Fintype.card L * (B+1) + 1)
      (D.raw ℓ i j) := by
    unfold Direction.raw Direction.products
    apply Small.add
    · apply Small.sum_all
      intro e
      split_ifs <;> first | exact he e | exact Small.zero B
    · apply Small.sum_all
      intro v
      split_ifs <;> first | exact hs v | exact Small.zero B
  have mat (i j) : Small b (D.matrix ℓ i j) :=
    (((raw i j).add (raw j i)).div two).mono (by unfold b directionBits; omega)
  obtain ⟨T,F,_,_,can⟩ := hy
  obtain ⟨lo,hi⟩ := face_size hu T F
  have size : ∀ i, Small t (y i) := candidate_size can
    (fun i j => (ha i j).mono le) (fun i => (hh i).mono le)
    (fun i => (lo i).mono le) (fun i => (hi i).mono le) mat lin
  exact ⟨size,Small.sum_all fun i => (size i).mul
    ((Small.sum_all fun j => (mat i j).mul (size j)).sub (two.mul (lin i)))⟩

open Finset Module

/-- Only these coordinates can be nonzero in a face subproblem. -/
abbrev Coordinates (T F : Finset V) := ↥(T ∪ F : Finset V)

def changing (T F : Finset V) : Finset (Coordinates T F) :=
  univ.filter fun i => i.val ∈ F

omit [Fintype J] [Fintype L] [DecidableRel E] in
theorem union_size {C : Finset (Finset V)} (hC : C ∈ small (objects E) r) :
    (C.biUnion id).card ≤ 2*r := by
  have test : (C.biUnion id).powerset.card ≤ 2^(2*r) := by
    convert subset_tests hC using 4
  rw [card_powerset] at test
  exact (pow_le_pow_iff_right₀ (show (1:ℕ) < 2 by decide)).mp test

omit [Fintype L] [DecidableRel E] in
/-- A stationary system on a reduced face has at most k+2r allocation
coordinates and one multiplier per resource row. -/
theorem system_order {T : Finset V} {C : Finset (Finset V)}
    (ht : T ∈ small (univ : Finset V) k) (hC : C ∈ small (objects E) r) :
    Fintype.card (Coordinates T (C.biUnion id) ⊕ J) ≤ k + 2*r + Fintype.card J := by
  rw [Fintype.card_sum, Fintype.card_coe]
  exact Nat.add_le_add_right ((card_union_le _ _).trans
    (Nat.add_le_add (mem_small.mp ht).2 (union_size hC))) _

omit [Fintype J] [Fintype L] [DecidableRel E] in
/-- Count the stationary systems even if the unions are not deduplicated
or filtered for admissibility. Only two statuses are needed when k = 0. -/
theorem unfiltered_count (E : V → V → Prop) (k r : ℕ) :
    (∑ T ∈ small (univ : Finset V) k, ∑ C ∈ small (objects E) r,
      (statuses (decide (0 < k)) (changing T (C.biUnion id))).card) ≤
    choices (Fintype.card V) k * choices (Fintype.card V + (edges E).card) r *
      (if 0 < k then 3 else 2)^(2*r) := by
  rw [mul_assoc,← card_objects, ← card_small, ← card_univ, ← card_small,
    ← Nat.nsmul_eq_mul, ← Nat.nsmul_eq_mul (small (objects E) r).card]
  refine sum_le_card_nsmul _ _ _ fun T _ => sum_le_card_nsmul _ _ _ fun C hC => ?_
  simp only [card_statuses,decide_eq_true_eq]
  apply Nat.pow_le_pow_right (by split <;> decide)
  refine le_trans ?_ (union_size hC)
  exact card_le_card_of_injOn Subtype.val (fun _ hi => (mem_filter.mp hi).2)
    Subtype.val_injective.injOn

section
omit [Fintype J] [Fintype L] [DecidableRel E]

def pad (S : Finset V) (x : S → ℝ) (i : V) : ℝ :=
  if hi : i ∈ S then x ⟨i,hi⟩ else 0

omit [DecidableEq V] in
private theorem sum_on (S : Finset V) (f : V → ℝ) (off : ∀ i ∉ S, f i = 0) :
    (∑ i, f i) = ∑ i : S, f i :=
  (sum_subset (subset_univ S) (fun i _ hi => off i hi)).symm.trans (sum_coe_sort S f).symm

private theorem pad_cost (S : Finset V) (x : S → ℝ) :
    BoxRational.cost Q b (pad S x) =
      BoxRational.cost (fun i j : S => Q i j) (fun i : S => b i) x := by
  unfold BoxRational.cost
  rw [sum_on S _ (fun i hi => by simp [pad,hi])]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_on S _ (fun j hj => by simp [pad,hj])]
  simp [pad]

theorem pad_feasible (T F : Finset V) (x : Coordinates T F → ℝ) :
    Feasible (fun j (i : Coordinates T F) => A j i) h
      (fun i => faceLower u T i) (fun i => u i) x ↔
    Feasible A h (faceLower u T) (faceUpper u T F) (pad (T ∪ F) x) := by
  have eq (j) : (∑ i, (A j i : ℝ) * pad (T ∪ F) x i) =
      ∑ i : Coordinates T F, (A j i : ℝ) * x i := by
    rw [sum_on (T ∪ F) _ (fun i hi => by simp [pad,hi])]
    simp [pad]
  simp only [Feasible,eq,and_congr_left_iff]
  intro _
  constructor
  · intro box i
    by_cases hi : i ∈ T ∪ F
    · simpa only [pad,dite_eq_left hi,faceUpper,ite_eq_left (mem_union.mp hi)]
        using box ⟨i,hi⟩
    simp only [pad,dite_eq_right hi,faceUpper,ite_eq_right (mt mem_union.mpr hi),
      faceLower,ite_eq_right (show i ∉ T from fun h => hi (mem_union_left _ h)),Rat.cast_zero,
      le_refl,and_self]
  intro box i
  simpa only [pad,dite_eq_left i.property,faceUpper,ite_eq_left (mem_union.mp i.property)]
    using box i

theorem domain_of_face {T F : Finset V} {x : V → ℝ}
    (hu : ∀ i, 0 ≤ u i) (hx : Feasible A h (faceLower u T) (faceUpper u T F) x) :
    domain A h u x := by
  refine ⟨funext hx.2,fun i => ?_⟩
  obtain ⟨lo,hi⟩ := hx.1 i
  refine ⟨le_trans ?_ lo,hi.trans ?_⟩
  · unfold faceLower
    split <;> simp [hu]
  unfold faceUpper point
  split <;> simp [hu]

theorem project_face {T F : Finset V} {x : V → ℝ}
    (hx : Feasible A h (faceLower u T) (faceUpper u T F) x) :
    pad (T ∪ F) (fun i => x i) = x := by
  ext i
  by_cases hi : i ∈ T ∪ F
  · simp [pad,hi]
  have h := hx.1 i
  simp only [faceUpper,ite_eq_right (mt mem_union.mpr hi),faceLower,
    ite_eq_right (show i ∉ T from fun h => hi (mem_union_left _ h)), Rat.cast_zero] at h
  exact (dite_eq_right hi).trans (h.1.antisymm h.2)

end

variable [DecidableEq J]

/-- Eliminate only the coordinates of the face and the multipliers.
Coordinates in T outside F are fixed by their bounds. -/
noncomputable def faceSearch (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ) (Q : V → V → ℚ)
    (b : V → ℚ) (k : ℕ) (T F : Finset V) : Finset (Coordinates T F → ℚ) :=
  search (fun j (i : Coordinates T F) => A j i) h (fun i => faceLower u T i)
    (fun i => u i) (fun i j => Q i j) (fun i => b i) univ.toList
    (statuses (decide (0 < k)) (changing T F))

def faceScore (Q : V → V → ℚ) (b : V → ℚ) (T F : Finset V) (y : Coordinates T F → ℚ) : ℚ :=
  BoxRational.value (fun i j : Coordinates T F => Q i j) (fun i => b i) y

private theorem local_test (hu : ∀ i, 0 ≤ u i) (hk : capBound A h u k)
    (β : ℚ) (T F : Finset V) :
    (∀ y ∈ faceSearch A h u (D.matrix ℓ) D.linear k T F,
      (∀ j, 0 ≤ D.square j) ∧ faceScore (D.matrix ℓ) D.linear T F y ≤ β) ↔
    ∀ x, Feasible A h (faceLower u T) (faceUpper u T F) x →
      (∀ j, 0 ≤ D.square j) ∧ BoxRational.cost (D.matrix ℓ) D.linear x ≤ (β : ℝ) := by
  let M := fun j (i : Coordinates T F) => A j i
  let lo := fun i : Coordinates T F => faceLower u T i
  let hi := fun i : Coordinates T F => u i
  let R := fun i j : Coordinates T F => D.matrix ℓ i j
  let v := fun i : Coordinates T F => D.linear i
  let S := statuses (decide (0 < k)) (changing T F)
  have all : ∀ i : Coordinates T F ⊕ J, i ∈ univ.toList := fun _ => by simp
  have cover : ∀ s y, Candidate M h lo hi R v s y → s ∈ S := by
    intro s y can
    refine mem_statuses.mpr ⟨fun i _ => ?_,fun i off => can.canonical i ?_⟩
    · by_cases hp : 0 < k
      · simp [alphabet,hp]
      have ne : s i ≠ some true := by
        intro eq
        have hd := domain_of_face hu ((pad_feasible T F (point y)).mp can.feasible)
        have active_i : i.val ∈ active (point u) (pad (T ∪ F) (point y)) := by
          refine mem_filter.mpr ⟨mem_univ _,?_⟩
          simpa only [pad,point,dite_eq_left i.property,hi] using can.stationary.upper i eq
        exact hp ((card_pos.mpr ⟨i.val,active_i⟩).trans_le (hk _ hd))
      cases hsi : s i with
      | none => simp [alphabet,hp]
      | some t =>
        cases t
        · simp [alphabet,hp]
        · exact (ne hsi).elim
    · have mem : i.val ∈ T := (mem_union.mp i.property).resolve_right fun hin =>
        off (mem_filter.mpr ⟨mem_univ _,hin⟩)
      exact ite_eq_left mem
  constructor
  · intro test x hx
    let z : Coordinates T F → ℝ := fun i => x i
    have hz : Feasible M h lo hi z :=
      (pad_feasible T F z).mpr (by rw [show pad (T ∪ F) z = x from project_face hx]; exact hx)
    obtain ⟨y,hy,best⟩ := search_exact M h lo hi R v univ.toList S
      (fun i j => D.symmetric ℓ i j) all cover ⟨z,hz⟩
    obtain ⟨pos,le⟩ := test y hy
    refine ⟨pos,?_⟩
    calc
      _ = BoxRational.cost R v z := by
        rw [← pad_cost (Q := D.matrix ℓ) (b := D.linear) (T ∪ F) z,
          show pad (T ∪ F) z = x from project_face hx]
      _ ≤ _ := (best z hz).trans (Rat.cast_le.mpr le)
  intro valid y hy
  obtain ⟨_,_,can⟩ := (mem_search M h lo hi R v univ.toList S all y).mp hy
  obtain ⟨pos,le⟩ := valid _ ((pad_feasible T F (point y)).mp can.feasible)
  rw [pad_cost] at le
  unfold point at le
  rw [BoxRational.cost_cast] at le
  exact ⟨pos,Rat.cast_le.mp le⟩

/-- To test a rational support bound, try all unions of at most r edges
and singletons. A negative square coefficient refutes every finite bound
once a feasible allocation is found. The test is vacuous on an empty domain. -/
theorem support_test (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hu : ∀ i, 0 ≤ u i) (hk : capBound A h u k)
    (hr : finrank ℝ (LinearMap.range (rows A)) ≤ r) (β : ℚ) :
    (∀ z ∈ convexHull ℝ (atoms E ℓ (domain A h u)), D.form z ≤ (β : ℝ)) ↔
      ∀ T ∈ small (univ : Finset V) k, ∀ C ∈ small (objects E) r,
        ∀ y ∈ faceSearch A h u (D.matrix ℓ) D.linear k T (C.biUnion id),
          (∀ j, 0 ≤ D.square j) ∧
          faceScore (D.matrix ℓ) D.linear T (C.biUnion id) y ≤ β := by
  simp_rw [local_test hu hk β]
  constructor
  · intro bound T _ C _ x hx
    have hd := domain_of_face hu hx
    constructor
    · intro j
      by_contra! hn
      obtain ⟨z,hz,bad⟩ := D.unbounded ℓ ⟨_,hd⟩ ⟨j,hn⟩ β
      exact bad.not_ge (bound z hz)
    · rw [D.cost_eq]
      exact bound _ (subset_convexHull ℝ _ ⟨_,_,hd,fun _ => le_rfl,rfl⟩)
  intro test z hz
  obtain ⟨y,hy,dom⟩ := dominating_candidate A h u D ℓ k color hc hk hz
  obtain ⟨T,F,hf,s,can⟩ := hy
  obtain ⟨ht,had,_⟩ := (mem_faces color hc).mp hf
  obtain ⟨C,hC,eq⟩ := collection color hc had
  have hF : C.biUnion id = F := by
    rw [← eq]
    ext i
    simp
  obtain ⟨sub,size⟩ := mem_small.mp hC
  have accept := test T (mem_small.mpr ⟨subset_univ _,ht⟩) C
    (mem_small.mpr ⟨sub,size.trans hr⟩)
  rw [hF] at accept
  obtain ⟨pos,le⟩ := accept (point y) can.feasible
  rw [D.cost_eq, ← score_eq] at le
  exact (dom pos).trans le

end Rational
end Minlp.AllocationSupport
