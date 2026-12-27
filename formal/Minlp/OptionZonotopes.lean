module

public import Minlp.CompactHull
public import Minlp.FiniteLog
public import Minlp.OptionZonotopesNormals
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Analysis.LocallyConvex.Separation
public import Mathlib.Topology.Algebra.Module.FiniteDimension
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset

@[expose] public section

/-!
# Projected hulls of affine operating alternatives

For a finite family of polytopes given by generating points, the Cayley hull
at a fixed selector is the weighted Minkowski sum. The finite row theorem
works in the span of the within-option differences, even for a degenerate
slice, and permits the facet filter computed at *any* positive selectors.
-/

open Set Submodule Module

namespace Minlp.OptionZonotopes

variable {K E : Type*} [Fintype K] [AddCommGroup E] [Module ℝ E]

/-- One point in the option polytope for every selector. -/
def slice (P : K → Set E) (y : K → ℝ) : Set E :=
  {x | ∃ p : K → E, (∀ i, p i ∈ P i) ∧ ∑ i, y i • p i = x}

variable {V : K → Set E} {x : E} {y : K → ℝ}

def options (V : K → Set E) (k : K) : Set E := convexHull ℝ (V k)

/-- Original selector and continuous variables. -/
def atoms [DecidableEq K] (P : K → Set E) : Set ((K → ℝ) × E) :=
  {q | ∃ i, q.1 = Pi.single i 1 ∧ q.2 ∈ P i}

/-- All upper estimates, including exact supports. -/
def row (V : K → Set E) (y : K → ℝ) (x : E) (n : E →ₗ[ℝ] ℝ) : Prop :=
  ∀ h : K → ℝ, (∀ i, ∀ v ∈ V i, n v ≤ h i) → n x ≤ ∑ i, y i * h i

omit [Fintype K] in
private theorem lift_le {S : Set E} {n : E →ₗ[ℝ] ℝ} {b : ℝ}
    (h : ∀ v ∈ S, n v ≤ b) : ∀ v ∈ convexHull ℝ S, n v ≤ b :=
  fun _ hv => convexHull_min (fun v hv => h v hv) (convex_halfSpace_le n.isLinear b) hv

/-- Support rows are valid even for bounds that overestimate each support. -/
theorem valid (hy : ∀ i, 0 ≤ y i) (hx : x ∈ slice (options V) y)
    (n : E →ₗ[ℝ] ℝ) : row V y x n := by
  obtain ⟨p,hp,rfl⟩ := hx
  intro h hh
  simp only [map_sum,map_smul,smul_eq_mul]
  exact Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (lift_le (hh i) _ (hp i)) (hy i)

theorem slice_convex (V : K → Set E) (y : K → ℝ) : Convex ℝ (slice (options V) y) := by
  rintro _ ⟨p,hp,rfl⟩ _ ⟨q,hq,rfl⟩ a b ha hb hab
  refine ⟨fun i => a • p i + b • q i,fun i =>
    (convex_convexHull ℝ (V i)) (hp i) (hq i) ha hb hab,?_⟩
  rw [Finset.smul_sum,Finset.smul_sum,← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by
    rw [smul_add,smul_comm (y i) a,smul_comm (y i) b]

def simplex (K : Type*) [Fintype K] : Set (K → ℝ) :=
  {y | FiniteLog.Weights y}

theorem convex_simplex (K : Type*) [Fintype K] : Convex ℝ (simplex K) := by
  intro p hp q hq a b ha hb hab
  refine ⟨fun i => add_nonneg (mul_nonneg ha (hp.1 i)) (mul_nonneg hb (hq.1 i)),?_⟩
  simp [Finset.sum_add_distrib, ← Finset.mul_sum, hp.2, hq.2, hab]

private theorem atom_rows [DecidableEq K] (hx : (y,x) ∈ convexHull ℝ (atoms (options V))) :
    y ∈ simplex K ∧ ∀ n, row V y x n := by
  constructor
  · refine convexHull_min ?_ ((convex_simplex K).linear_preimage
      (LinearMap.fst ℝ (K → ℝ) E)) hx
    rintro q ⟨i,hi,_⟩
    change q.1 ∈ simplex K
    rw [hi]
    exact ⟨fun j => by simp [Pi.single_apply]; split <;> simp, by simp [Pi.single_apply]⟩
  · intro n h hh
    let S := {q : (K → ℝ) × E | n q.2 ≤ ∑ i, q.1 i * h i}
    have hs : Convex ℝ S := by
      intro p hp q hq a b ha hb _
      change n (a • p.2 + b • q.2) ≤ ∑ i, (a * p.1 i + b * q.1 i) * h i
      simp only [map_add,map_smul,smul_eq_mul,add_mul,mul_assoc,Finset.sum_add_distrib,
        ← Finset.mul_sum]
      exact add_le_add (mul_le_mul_of_nonneg_left hp ha) (mul_le_mul_of_nonneg_left hq hb)
    refine convexHull_min ?_ hs hx
    rintro q ⟨i,hi,hq⟩
    change n q.2 ≤ ∑ j, q.1 j * h j
    rw [hi]
    simpa [Pi.single_apply,ite_mul] using lift_le (hh i) _ hq

theorem slice_in_hull [DecidableEq K] {P : K → Set E} (hy : y ∈ simplex K)
    (hx : x ∈ slice P y) : (y,x) ∈ convexHull ℝ (atoms P) := by
  obtain ⟨p,hp,rfl⟩ := hx
  refine mem_convexHull_of_exists_fintype y (fun i => (Pi.single i 1,p i)) hy.1 hy.2
    (fun i => ⟨i,rfl,hp i⟩) ?_
  apply Prod.ext
  · ext j
    simp [Prod.fst_sum, Finset.sum_apply, Pi.single_apply,mul_ite]
  · simp [Prod.snd_sum]

/-- A maximizing vertex for each option. -/
def maximizes (V : K → Set E) (p : K → E) (n : E →ₗ[ℝ] ℝ) : Prop :=
  (∀ i, p i ∈ V i) ∧ ∀ i, ∀ v ∈ V i, n v ≤ n (p i)

omit [Fintype K] in
theorem exists_maximizers (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty)
    (n : E →ₗ[ℝ] ℝ) : ∃ p, maximizes V p n := by
  choose p hp using fun i => (hV i).exists_maximalFor n (V i) (hne i)
  exact ⟨p,fun i => (hp i).1,fun i v hv => le_of_not_gt fun h =>
    h.not_ge ((hp i).2 hv h.le)⟩

section Separation

variable [FiniteDimensional ℝ E] [TopologicalSpace E] [T2Space E] [IsTopologicalAddGroup E]
  [ContinuousSMul ℝ E] [LocallyConvexSpace ℝ E]

omit [T2Space E] [LocallyConvexSpace ℝ E] in
theorem slice_compact (hV : ∀ i, (V i).Finite) (y : K → ℝ) :
    IsCompact (slice (options V) y) := by
  have hp : IsCompact {p : K → E | ∀ i, p i ∈ options V i} :=
    isCompact_pi_infinite (fun i => Minlp.isCompact_convexHull (hV i).isCompact)
  exact hp.image (f := fun p => ∑ i, y i • p i)
    (continuous_finsetSum _ fun i _ => continuous_const.smul (continuous_apply i))

private theorem separate (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty)
    (hx : x ∉ slice (options V) y) :
    ∃ (n : E →ₗ[ℝ] ℝ) (p : K → E), maximizes V p n ∧ n (∑ i, y i • p i) < n x := by
  obtain ⟨n,b,hs,hb⟩ := geometric_hahn_banach_closed_point (slice_convex V y)
    (slice_compact hV y).isClosed hx
  obtain ⟨p,hp⟩ := exists_maximizers hV hne n.toLinearMap
  exact ⟨n.toLinearMap,p,hp,(hs _ ⟨p,fun i => subset_convexHull ℝ _ (hp.1 i),rfl⟩).trans hb⟩

theorem all_rows (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty)
    (hy : ∀ i, 0 ≤ y i) :
    x ∈ slice (options V) y ↔ ∀ n, row V y x n := by
  refine ⟨valid hy,fun h => by_contra fun hx => ?_⟩
  obtain ⟨n,p,hp,hlt⟩ := separate hV hne hx
  simp only [map_sum,map_smul,smul_eq_mul] at hlt
  exact hlt.not_ge (h n (fun i => n (p i)) hp.2)

/-- Projecting the Cayley hull gives exactly the weighted Minkowski sum. -/
theorem cayley [DecidableEq K] (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty) :
    (y,x) ∈ convexHull ℝ (atoms (options V)) ↔ y ∈ simplex K ∧
      x ∈ slice (options V) y := by
  refine ⟨fun hx => ?_,fun h => slice_in_hull h.1 h.2⟩
  obtain ⟨hy,hr⟩ := atom_rows hx
  exact ⟨hy,(all_rows hV hne hy.1).mpr hr⟩

end Separation

/-- All within-option differences, before identifying parallel vectors. -/
def differences (V : K → Set E) : Set E := ⋃ i, image2 (· - ·) (V i) (V i)

/-- Displacements from one distinguished point in each option. -/
def rays (V : K → Set E) (p : K → E) : Set E := ⋃ i, (fun v => v - p i) '' V i

def space (V : K → Set E) := span ℝ (differences V)

variable {p : K → E} {n : E →ₗ[ℝ] ℝ}

omit [Fintype K] [Module ℝ E] in
private theorem ray {i : K} {v : E} (h : v ∈ V i) (p : K → E) :
    v - p i ∈ rays V p := mem_iUnion.mpr ⟨i, v, h, rfl⟩

omit [Fintype K] [Module ℝ E] in
private theorem rays_sub (hp : ∀ i, p i ∈ V i) : rays V p ⊆ differences V := by
  intro d hd
  obtain ⟨i,v,hv,rfl⟩ := mem_iUnion.mp hd
  exact mem_iUnion.mpr ⟨i,v,hv,p i,hp i,rfl⟩

omit [Fintype K] in
theorem span_rays (hp : ∀ i, p i ∈ V i) : span ℝ (rays V p) = space V := by
  refine le_antisymm (span_mono (rays_sub hp)) (span_le.mpr ?_)
  intro d hd
  obtain ⟨i,v,hv,w,hw,rfl⟩ := mem_iUnion.mp hd
  have h := (span ℝ (rays V p)).sub_mem (subset_span (ray hv p)) (subset_span (ray hw p))
  rwa [sub_sub_sub_cancel_right] at h

omit [Module ℝ E] in
theorem differences_finite (hV : ∀ i, (V i).Finite) : (differences V).Finite :=
  finite_iUnion fun i => (hV i).image2 _ (hV i)

/-- Using every displacement as a direction works, so a finite list
always exists. A shorter list needs only one representative of each line. -/
theorem exists_directions (hV : ∀ i, (V i).Finite) : ∃ D, covers D (differences V) :=
  ⟨(differences_finite hV).toFinset,fun v hv _ =>
    ⟨v,(differences_finite hV).mem_toFinset.mpr hv,1,one_ne_zero,one_smul _ _⟩⟩

omit [Fintype K] in
private theorem displacement_mem {S : Set E} {p : E} {W : Submodule ℝ E}
    (h : ∀ v ∈ S, v - p ∈ W) {x : E} (hx : x ∈ convexHull ℝ S) : x - p ∈ W := by
  have hc : Convex ℝ {v | v - p ∈ W} := by
    intro v hv w hw a b _ _ hab
    change a • v + b • w - p ∈ W
    have ht := W.add_mem (W.smul_mem a hv) (W.smul_mem b hw)
    change a • (v-p) + b • (w-p) ∈ W at ht
    rwa [smul_sub,smul_sub,sub_add_sub_comm,← add_smul,hab,one_smul] at ht
  exact convexHull_min (fun v hv => h v hv) hc hx

/-- The affine-hull equalities, expressed as membership in the direction space. -/
theorem affine_rows {a : K → E} (ha : ∀ i, a i ∈ options V i)
    (hx : x ∈ slice (options V) y) : x - ∑ i, y i • a i ∈ space V := by
  obtain ⟨q,hq,rfl⟩ := hx
  rw [← Finset.sum_sub_distrib]
  apply sum_mem
  intro i _
  rw [← smul_sub]
  apply smul_mem
  refine displacement_mem (S := V i) ?_ (hq i)
  intro v hv
  apply (space V).neg_mem_iff.mp
  rw [neg_sub]
  exact displacement_mem (S := V i)
    (fun w hw => subset_span (show w - v ∈ differences V from mem_iUnion.mpr ⟨i,w,hw,v,hv,rfl⟩)) (ha i)

/-- The rank filter can be computed once, before selecting weights. -/
def facetFilter (V : K → Set E) (n : E →ₗ[ℝ] ℝ) : Prop :=
  ∃ p, maximizes V p n ∧ finrank ℝ (span ℝ (ties (rays V p) n)) + 1 = finrank ℝ (space V)

section Separation

variable [FiniteDimensional ℝ E] [TopologicalSpace E] [T2Space E] [IsTopologicalAddGroup E]
  [ContinuousSMul ℝ E] [LocallyConvexSpace ℝ E]

/-- Exact projected hull using only affine rows and the finite, filtered normals.
For ranks 1, 2 and 3 their generating frames respectively have 0, 1 and 2 members.
For rank 0 the affine rows alone suffice. Nonnegative weights may vanish. -/
theorem finite_rows (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty)
    (hy : ∀ i, 0 ≤ y i) {a : K → E} (ha : ∀ i, a i ∈ options V i)
    {D : Finset E} (hD : covers D (differences V))
    {u : Finset E → E →ₗ[ℝ] ℝ} (hu : normalRule (space V) u) :
    x ∈ slice (options V) y ↔ x - ∑ i, y i • a i ∈ space V ∧
      ∀ g ∈ candidates (space V) D u, facetFilter V g → row V y x g := by
  refine ⟨fun hx => ⟨affine_rows ha hx,fun g _ _ => valid hy hx g⟩,?_⟩
  rintro ⟨hull,hrows⟩
  by_contra hx
  obtain ⟨n,p,hp,hlt⟩ := separate hV hne hx
  let z := x - ∑ i, y i • p i
  have hz : z ∈ span ℝ (rays V p) := by
    rw [span_rays hp.1]
    have ht := affine_rows (y := y) ha (show ∑ i, y i • p i ∈ slice (options V) y from
      ⟨p,fun i => subset_convexHull ℝ _ (hp.1 i),rfl⟩)
    simpa only [sub_sub_sub_cancel_right] using (space V).sub_mem hull ht
  have hsep : separates (rays V p) z n := by
    refine ⟨?_,by unfold z; rw [map_sub]; exact sub_pos.mpr hlt⟩
    intro d hd
    obtain ⟨i,v,hv,rfl⟩ := mem_iUnion.mp hd
    rw [map_sub]
    exact sub_nonpos.mpr (hp.2 i v hv)
  have hd : covers D (rays V p) := fun v hv => hD v (rays_sub hp.1 hv)
  have hu' : normalRule (span ℝ (rays V p)) u := by rwa [span_rays hp.1]
  obtain ⟨g,hg,hgs,hr⟩ := finite_separator ((differences_finite hV).subset (rays_sub hp.1))
    hz hd hu' ⟨n,hsep⟩
  rw [span_rays hp.1] at hg hr
  have hpg : maximizes V p g := by
    refine ⟨hp.1,fun i v hv => ?_⟩
    have h := hgs.1 _ (ray hv p)
    rwa [map_sub,sub_nonpos] at h
  have hle := hrows g hg ⟨p,hpg,hr⟩ (fun i => g (p i)) hpg.2
  have hpos := hgs.2
  simp only [z,map_sub,map_sum,map_smul,smul_eq_mul,sub_pos] at hpos
  exact hpos.not_ge hle

end Separation

/-- The maximizing subset of a set, with no prescribed support value. -/
def face (S : Set E) (n : E →ₗ[ℝ] ℝ) : Set E :=
  {x ∈ S | ∀ q ∈ S, n q ≤ n x}

/-- Direction space of the affine hull. -/
def directions (S : Set E) := span ℝ (image2 (· - ·) S S)

/-- An exposed facet has codimension one in the affine hull of its own slice. -/
def isFacet (S : Set E) (n : E →ₗ[ℝ] ℝ) : Prop :=
  finrank ℝ (directions (face S n)) + 1 = finrank ℝ (directions S)

theorem directions_slice (hp : ∀ i, p i ∈ V i) (hy : ∀ i, 0 < y i) :
    directions (slice (options V) y) = space V := by
  classical
  have hpo : ∀ i, p i ∈ options V i := fun i => subset_convexHull ℝ _ (hp i)
  refine le_antisymm (span_le.mpr ?_) ?_
  · rintro _ ⟨x,hx,z,hz,rfl⟩
    change x - z ∈ space V
    simpa only [sub_sub_sub_cancel_right] using
      (space V).sub_mem (affine_rows hpo hx) (affine_rows hpo hz)
  · rw [← span_rays hp]
    apply span_le.mpr
    intro d hd
    obtain ⟨i,v,hv,rfl⟩ := mem_iUnion.mp hd
    let q := Function.update p i v
    have hq : ∀ j, q j ∈ options V j := by
      intro j
      by_cases h : j = i
      · subst j
        simpa [q] using (show v ∈ options V i from subset_convexHull ℝ _ hv)
      · simpa [q,h] using hpo j
    have he : (∑ j, y j • q j) - (∑ j, y j • p j) = y i • (v - p i) := by
      rw [← Finset.sum_sub_distrib,Finset.sum_eq_single i]
      · simp [q,smul_sub]
      · intro j _ h
        simp [q,h]
      · simp
    apply ((directions _).smul_mem_iff (hy i).ne').mp
    apply subset_span
    exact ⟨_,⟨q,hq,rfl⟩,_,⟨p,hpo,rfl⟩,he⟩

omit [Fintype K] in
private theorem face_hull {S : Set E} {a : E} (ha : a ∈ S)
    (hm : ∀ v ∈ S, n v ≤ n a) :
    face (convexHull ℝ S) n = convexHull ℝ (face S n) := by
  classical
  ext z
  constructor
  · rintro ⟨hz,hmax⟩
    have he := le_antisymm (lift_le hm z hz) (hmax a (subset_convexHull ℝ _ ha))
    obtain ⟨ι,_,w,p,hw,h1,hp,rfl⟩ := mem_convexHull_iff_exists_fintype.mp hz
    have hsum : ∑ i, w i * n (p i) = ∑ i, w i * n a := by
      simp only [map_sum,map_smul,smul_eq_mul] at he
      rw [← Finset.sum_mul,h1,one_mul,he]
    have ht := (Finset.sum_eq_sum_iff_of_le (fun i _ =>
      mul_le_mul_of_nonneg_left (hm _ (hp i)) (hw i))).mp hsum
    refine mem_convexHull_of_exists_fintype w (fun i => if w i = 0 then a else p i)
      hw h1 ?_ (Finset.sum_congr rfl ?_)
    · intro i
      split
      · exact ⟨ha,hm⟩
      · rename_i hi
        exact ⟨hp i,fun v hv => (hm v hv).trans_eq
          (mul_left_cancel₀ hi (ht i (Finset.mem_univ i))).symm⟩
    · intro i _
      by_cases hi : w i = 0 <;> simp [hi]
  · intro hz
    have hsub : face S n ⊆ S := fun _ hv => hv.1
    have hge : ∀ v ∈ face S n, (-n) v ≤ -n a :=
      fun v hv => neg_le_neg (hv.2 a ha)
    have hz' := lift_le hge z hz
    rw [LinearMap.neg_apply,neg_le_neg_iff] at hz'
    exact ⟨convexHull_mono hsub hz,fun v hv => (lift_le hm v hv).trans hz'⟩

/-- With positive selectors every component of an exposed point must itself
maximize the normal. In particular the face is a weighted sum of option faces. -/
theorem face_slice (hp : maximizes V p n) (hy : ∀ i, 0 < y i) :
    face (slice (options V) y) n = slice (options (fun i => face (V i) n)) y := by
  have best : ∀ i, p i ∈ options V i := fun i => subset_convexHull ℝ _ (hp.1 i)
  ext z
  constructor
  · rintro ⟨⟨q,hq,rfl⟩,ht⟩
    have hle (i : K) := lift_le (hp.2 i) (q i) (hq i)
    have hge := ht _ ⟨p,best,rfl⟩
    simp only [map_sum,map_smul,smul_eq_mul] at hge
    have hterm (i : K) (_ : i ∈ Finset.univ) :=
      mul_le_mul_of_nonneg_left (hle i) (hy i).le
    have he := (Finset.sum_eq_sum_iff_of_le hterm).mp (le_antisymm (Finset.sum_le_sum hterm) hge)
    refine ⟨q,fun i => ?_,rfl⟩
    rw [options,← face_hull (hp.1 i) (hp.2 i)]
    exact ⟨hq i,fun v hv => (lift_le (hp.2 i) v hv).trans_eq
      (mul_left_cancel₀ (hy i).ne' (he i (Finset.mem_univ i))).symm⟩
  · rintro ⟨q,hq,rfl⟩
    have hface (i : K) : q i ∈ face (options V i) n := by
      rw [options,face_hull (hp.1 i) (hp.2 i)]
      exact hq i
    refine ⟨⟨q,fun i => (hface i).1,rfl⟩,?_⟩
    rintro _ ⟨r,hr,rfl⟩
    simp only [map_sum,map_smul,smul_eq_mul]
    exact Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left ((hface i).2 _ (hr i)) (hy i).le

omit [Fintype K] in
private theorem ties_face (hp : maximizes V p n) :
    ties (rays V p) n = rays (fun i => face (V i) n) p := by
  ext d
  constructor
  · rintro ⟨hd,he⟩
    obtain ⟨i,v,hv,rfl⟩ := mem_iUnion.mp hd
    rw [map_sub,sub_eq_zero] at he
    exact mem_iUnion.mpr ⟨i,v,⟨hv,fun w hw => (hp.2 i w hw).trans_eq he.symm⟩,rfl⟩
  · intro hd
    obtain ⟨i,v,hv,rfl⟩ := mem_iUnion.mp hd
    refine ⟨ray hv.1 p,?_⟩
    rw [map_sub,sub_eq_zero]
    exact le_antisymm (hp.2 i v hv.1) (hv.2 _ (hp.1 i))

/-- Facet rank is independent of positive selector weights. This justifies the
same filter for all slices in `finite_rows`, including boundary selectors. -/
theorem facet_iff (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty)
    (hy : ∀ i, 0 < y i) :
    isFacet (slice (options V) y) n ↔ facetFilter V n := by
  have he {p} (hp : maximizes V p n) :
      isFacet (slice (options V) y) n ↔
      finrank ℝ (span ℝ (ties (rays V p) n)) + 1 = finrank ℝ (space V) := by
    have hpf : ∀ i, p i ∈ face (V i) n := fun i => ⟨hp.1 i,hp.2 i⟩
    rw [isFacet,face_slice hp hy,directions_slice hpf hy,directions_slice hp.1 hy,
      ties_face hp,span_rays hpf]
  constructor
  · intro h
    obtain ⟨p,hp⟩ := exists_maximizers hV hne n
    exact ⟨p,hp,(he hp).mp h⟩
  · rintro ⟨p,hp,hr⟩
    exact (he hp).mpr hr

/-- Just one upper bound per candidate is needed when it is exact. -/
theorem row_iff (hp : maximizes V p n) (hy : ∀ i, 0 ≤ y i) :
    row V y x n ↔ n x ≤ ∑ i, y i * n (p i) := by
  refine ⟨fun h => h _ hp.2,fun h c hc => h.trans ?_⟩
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hc i _ (hp.1 i)) (hy i)

/-- Orthogonal equalities can be tested on any basis of the annihilator,
in particular on its finite basis in two or three free coordinates. -/
theorem affine_iff {ι : Type*} (L : Submodule ℝ E) (b : Basis ι ℝ L.dualAnnihilator)
    (a : K → E) :
    x - ∑ i, y i • a i ∈ L ↔ ∀ j, (b j).val x = ∑ i, y i * (b j).val (a i) := by
  let z := x - ∑ i, y i • a i
  let f := (Module.Dual.eval ℝ E z).comp L.dualAnnihilator.subtype
  have ht (j) : f (b j) = 0 ↔ (b j).val x = ∑ i, y i * (b j).val (a i) := by
    change (b j).val z = 0 ↔ _
    simp only [z,map_sub,map_sum,map_smul,smul_eq_mul,sub_eq_zero]
  constructor
  · intro hz j
    exact (ht j).mp ((mem_dualAnnihilator _).mp (b j).property z hz)
  · intro h
    have hf : f = 0 := b.ext fun j => (ht j).mpr (h j)
    apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff L z).mp
    intro g hg
    change f ⟨g,hg⟩ = 0
    rw [hf]
    rfl

/-- Exact elimination of continuous equalities commutes with mixing. -/
theorem affine_lift {F : Type*} [AddCommGroup F] [Module ℝ F] {P : K → Set E}
    (x₀ : F) (N : E →ₗ[ℝ] F) (hy : ∑ i, y i = 1) :
    slice (fun i => (fun t => x₀ + N t) '' P i) y =
      (fun t => x₀ + N t) '' slice P y := by
  have he (p : K → E) : (∑ i, y i • (x₀ + N (p i))) = x₀ + N (∑ i, y i • p i) := by
    simp only [smul_add,Finset.sum_add_distrib,← Finset.sum_smul,hy,one_smul,map_sum,map_smul]
  ext w
  constructor
  · rintro ⟨q,hq,rfl⟩
    choose p hp heq using hq
    exact ⟨_,⟨p,hp,rfl⟩,(he p).symm.trans (Finset.sum_congr rfl fun i _ =>
      congrArg (fun v => y i • v) (heq i))⟩
  · rintro ⟨_,⟨p,hp,rfl⟩,rfl⟩
    exact ⟨_,fun i => ⟨p i,hp i,rfl⟩,he p⟩

/-- Combined finite description of the hull in free coordinates. Each
normal uses one exact support coefficient for each option. Neither the
normals nor the supports depend on the selector weights. -/
theorem finite_cayley [DecidableEq K] [FiniteDimensional ℝ E] [TopologicalSpace E]
    [T2Space E] [IsTopologicalAddGroup E] [ContinuousSMul ℝ E] [LocallyConvexSpace ℝ E]
    (hV : ∀ i, (V i).Finite) (hne : ∀ i, (V i).Nonempty)
    {a : K → E} (ha : ∀ i, a i ∈ options V i)
    {ι : Type*} [Finite ι] (b : Basis ι ℝ (space V).dualAnnihilator)
    {D : Finset E} (hD : covers D (differences V))
    {u : Finset E → E →ₗ[ℝ] ℝ} (hu : normalRule (space V) u)
    {q : (E →ₗ[ℝ] ℝ) → K → E} (hq : ∀ g, maximizes V (q g) g) :
    (y,x) ∈ convexHull ℝ (atoms (options V)) ↔ y ∈ simplex K ∧
      (∀ j, (b j).val x = ∑ i, y i * (b j).val (a i)) ∧
      ∀ g ∈ candidates (space V) D u, facetFilter V g → g x ≤ ∑ i, y i * g (q g i) := by
  rw [cayley hV hne]
  apply and_congr_right
  intro hy
  rw [finite_rows hV hne hy.1 ha hD hu,affine_iff _ b]
  simp_rw [row_iff (hq _) hy.1]

end Minlp.OptionZonotopes
