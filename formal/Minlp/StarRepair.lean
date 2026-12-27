module

public import Minlp.StarHelly
public import Minlp.CompactHull
public import Mathlib.Topology.Algebra.Module.FiniteDimension
public import Mathlib.Topology.Order.Compact
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Repair of local moment laws on a star

The local approximation theorem in `report/theory/signed-star-hulls/method.tex`.
The coordinates at a leaf are its mean, square and product with the center.
Finite distributions are represented by convex hulls. Conditional laws on a
grid can be glued independently at each node by `mem_convexHull_pi`.
-/

noncomputable section
open Set
namespace Minlp.StarRepair

abbrev Triple := ℝ × ℝ × ℝ
abbrev Point (ι : Type*) := ℝ × ℝ × (ι → Triple)

def leaf (t y : ℝ) : Triple := (y, y^2, t*y)

def atoms (ι : Type*) : Set (Point ι) :=
  {p | ∃ t ∈ Icc (0 : ℝ) 1, ∃ y : ι → ℝ, (∀ i, y i ∈ Icc (0 : ℝ) 1) ∧
    p = (t, t^2, fun i ↦ leaf t (y i))}

/-- All moment vectors realizable by a finite law on the unit box. -/
def hull (ι : Type*) : Set (Point ι) := convexHull ℝ (atoms ι)

/-- Each small set of leaves has a witness in the full hull. Such a witness
exists precisely when the projected data are realizable on those leaves
(`localHull_iff`). A law on the selected leaves extends by zeros. -/
def localHull (ι : Type*) (k : ℕ) : Set (Point ι) :=
  {p | ∀ I : Finset ι, I.card ≤ k - 1 →
    ∃ q ∈ hull ι, q.1 = p.1 ∧ q.2.1 = p.2.1 ∧ ∀ i ∈ I, q.2.2 i = p.2.2 i}

variable {ι : Type*} {k : ℕ}
private abbrev Node (k : ℕ) := Fin (k+1)
private abbrev Weight (k : ℕ) := Node k → ℝ
private def grid (j : Node k) := (j.val : ℝ) / k

private structure Mass (w : Weight k) (m s : ℝ) : Prop where
  nonneg : ∀ j, 0 ≤ w j
  total : ∑ j, w j = 1
  mean : ∑ j, w j * grid j = m
  square : ∑ j, w j * (grid j)^2 = s

/-- Conditional leaf moment triples at the grid nodes average to the prescribed triple. -/
private def Fits (w : Weight k) (z : Triple) : Prop :=
  ∃ u : Node k → Triple, (∀ j, u j ∈ convexHull ℝ (leaf (grid j) '' Icc 0 1)) ∧
    ∑ j, w j • u j = z

private def Rounded (w : Weight k) (p : Point ι) (s : ℝ) : Prop :=
  Mass w p.1 s ∧ ∀ i, Fits w (p.2.2 i)

private lemma Mass.mix {w v : Weight k} {m s n t a b : ℝ}
    (hw : Mass w m s) (hv : Mass v n t) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) :
    Mass (a • w + b • v) (a*m+b*n) (a*s+b*t) := by
  constructor
  · intro j
    exact add_nonneg (mul_nonneg ha (hw.nonneg j)) (mul_nonneg hb (hv.nonneg j))
  · simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_add_distrib,
      ← Finset.mul_sum, hw.total, hv.total, mul_one, hab]
  · simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, add_mul, mul_assoc,
      Finset.sum_add_distrib, ← Finset.mul_sum, hw.mean, hv.mean]
  · simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, add_mul, mul_assoc,
      Finset.sum_add_distrib, ← Finset.mul_sum, hw.square, hv.square]

private lemma Fits.mix {w v : Weight k} {z z' : Triple} {a b : ℝ}
    (hz : Fits w z) (hz' : Fits v z') (hw : ∀ j, 0 ≤ w j) (hv : ∀ j, 0 ≤ v j)
    (ha : 0 ≤ a) (hb : 0 ≤ b) : Fits (a • w + b • v) (a • z + b • z') := by
  obtain ⟨u, hu, rfl⟩ := hz
  obtain ⟨u', hu', rfl⟩ := hz'
  choose f hf heq using fun j ↦
    (convex_convexHull ℝ _).exists_mem_add_smul_eq (hu j) (hu' j)
      (mul_nonneg ha (hw j)) (mul_nonneg hb (hv j))
  refine ⟨f, hf, ?_⟩
  rw [Finset.smul_sum, Finset.smul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun j _ ↦ by
    simpa only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_smul] using heq j

private lemma Rounded.mix {w v : Weight k} {p q : Point ι} {s t a b : ℝ}
    (hw : Rounded w p s) (hv : Rounded v q t) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) :
    Rounded (a • w + b • v) (a • p + b • q) (a*s+b*t) :=
  ⟨hw.1.mix hv.1 ha hb hab,
   fun i ↦ (hw.2 i).mix (hv.2 i) hw.1.nonneg hv.1.nonneg ha hb⟩

private lemma Mass.fixed_leaf {w : Weight k} {m s y : ℝ}
    (hw : Mass w m s) (hy : y ∈ Icc (0 : ℝ) 1) : Fits w (leaf m y) := by
  refine ⟨fun j ↦ leaf (grid j) y,
    fun j ↦ subset_convexHull ℝ _ ⟨y, hy, rfl⟩, ?_⟩
  ext <;> simp only [leaf, Prod.fst_sum, Prod.snd_sum, Prod.smul_fst, Prod.smul_snd,
    smul_eq_mul, ← mul_assoc, ← Finset.sum_mul, hw.total, hw.mean, one_mul]

private lemma atomic (j : Node k) :
    Mass (fun i ↦ if i = j then 1 else 0) (grid j) (grid j ^ 2) := by
  constructor
  · intro i; split <;> norm_num
  · simp
  · simp [ite_mul]
  · simp [ite_mul]

private lemma between {x y z : ℝ} (hx : x ≤ z) (hy : z ≤ y) :
    ∃ a b : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ a+b=1 ∧ a*x+b*y=z := by
  have hz : z ∈ segment ℝ x y := by rw [segment_eq_Icc (hx.trans hy)]; exact ⟨hx,hy⟩
  exact hz

private lemma grid_mem (hk : 2 ≤ k) (j : Node k) : grid j ∈ Icc (0 : ℝ) 1 := by
  have hp : (0 : ℝ) < k := by exact_mod_cast (show 0 < k by omega)
  refine ⟨div_nonneg (by positivity) hp.le, (div_le_one hp).mpr ?_⟩
  exact_mod_cast (show j.val ≤ k by omega)

private lemma enclose (hk : 2 ≤ k) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) :
    ∃ i j : Node k, grid i ≤ t ∧ t ≤ grid j ∧ grid j - grid i ≤ 1 / (k : ℝ) := by
  have hp : (0 : ℝ) < k := by exact_mod_cast (show 0 < k by omega)
  rcases ht.2.eq_or_lt with h | h
  · have hv : grid (Fin.last k) = 1 := by simp [grid, hp.ne']
    exact ⟨_, _, (hv.trans h.symm).le, (h.trans hv.symm).le, by rw [sub_self]; positivity⟩
  · have h₀ := mul_nonneg ht.1 hp.le
    have hf : ⌊t * k⌋₊ < k := (Nat.floor_lt h₀).mpr (by nlinarith)
    refine ⟨⟨⌊t * k⌋₊, by omega⟩, ⟨⌊t * k⌋₊+1, by omega⟩,
      (div_le_iff₀ hp).mpr (Nat.floor_le h₀), (le_div_iff₀ hp).mpr ?_, ?_⟩
    · simp only [Nat.cast_add, Nat.cast_one]
      simpa only [Nat.cast_succ] using (Nat.lt_succ_floor (t * (k : ℝ))).le
    · simp only [grid, Nat.cast_add, Nat.cast_one, ← sub_div, add_sub_cancel_left, le_refl]

def error (k : ℕ) : ℝ := 1 / (4 * (k : ℝ)^2)

/-- Conditional rounding to two neighboring grid points. -/
private lemma two_nodes (hk : 2 ≤ k) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) :
    ∃ u : ℝ, ∃ w : Weight k, Mass w t u ∧ t^2 ≤ u ∧ u ≤ t^2 + error k ∧ u ≤ t := by
  obtain ⟨i,j,hi,hj,gap⟩ := enclose hk ht
  obtain ⟨a,b,ha,hb,hab,havg⟩ := between hi hj
  have hw := (atomic i).mix (atomic j) ha hb hab
  rw [havg] at hw
  refine ⟨_, _, hw, ?_⟩
  have heq : a * grid i ^ 2 + b * grid j ^ 2 - t^2 = (t - grid i)*(grid j-t) := by
    linear_combination (grid i + grid j)*havg - (grid i * grid j)*hab
  have hlow := mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hj)
  have hsq : (grid j - grid i)^2 ≤ (1 / (k : ℝ))^2 :=
    pow_le_pow_left₀ (sub_nonneg.mpr (hi.trans hj)) gap 2
  have hδ : (1 / (k : ℝ))^2 = 4 * error k := by
    unfold error; rw [div_pow, one_pow]; ring
  have hunit (l : Node k) : grid l ^ 2 ≤ grid l :=
    by rw [sq]; exact mul_le_of_le_one_right (grid_mem hk l).1 (grid_mem hk l).2
  refine ⟨by linarith, ?_, ?_⟩
  · linarith [sq_nonneg (grid j + grid i - 2*t)]
  · linarith [mul_le_mul_of_nonneg_left (hunit i) ha, mul_le_mul_of_nonneg_left (hunit j) hb]

/-- Bernoulli rounding puts the entire mass on the two extreme grid points. -/
private lemma endpoints (hk : 2 ≤ k) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) :
    ∃ w : Weight k, Mass w t t := by
  have hp : (0 : ℝ) < k := by exact_mod_cast (show 0 < k by omega)
  have hw := (atomic (0 : Node k)).mix (atomic (Fin.last k)) (sub_nonneg.mpr ht.2)
    ht.1 (by ring)
  exact ⟨_, by simpa [grid, hp.ne'] using hw⟩

/-- Two grid laws that bracket the desired second moment while preserving
all remaining coordinates. The set is convex, so it suffices to round atoms. -/
private def brackets (k : ℕ) : Set (Point ι) :=
  {p | ∃ u : ℝ, ∃ w v : Weight k, Rounded w p u ∧ Rounded v p p.1 ∧
      p.2.1 ≤ u ∧ u ≤ p.2.1 + error k ∧ u ≤ p.1}

private theorem bracketed (hk : 2 ≤ k) : hull ι ⊆ brackets k := by
  apply convexHull_min
  · rintro _ ⟨t, ht, y, hy, rfl⟩
    obtain ⟨u,w,hw,hb⟩ := two_nodes hk ht
    obtain ⟨v,hv⟩ := endpoints hk ht
    exact ⟨u,w,v,⟨hw,fun i ↦ hw.fixed_leaf (hy i)⟩,
      ⟨hv,fun i ↦ hv.fixed_leaf (hy i)⟩,hb⟩
  · rintro p ⟨u,w,v,hw,hv,lo,hi,cap⟩ q ⟨d,g,r,hg,hr,lo',hi',cap'⟩ a b ha hb hab
    refine ⟨_,_,_,hw.mix hg ha hb hab,hv.mix hr ha hb hab,?_,?_,?_⟩
    · exact add_le_add (mul_le_mul_of_nonneg_left lo ha) (mul_le_mul_of_nonneg_left lo' hb)
    · change a*u+b*d ≤ a*p.2.1 + b*q.2.1 + error k
      linarith [mul_le_mul_of_nonneg_left hi ha, mul_le_mul_of_nonneg_left hi' hb,
        congrArg (fun x ↦ x * error k) hab]
    · exact add_le_add (mul_le_mul_of_nonneg_left cap ha) (mul_le_mul_of_nonneg_left cap' hb)

def repairedSquare (k : ℕ) (m s : ℝ) := min (s + error k) m

private lemma round_point (hk : 2 ≤ k) {p : Point ι} (hp : p ∈ hull ι) :
    ∃ w : Weight k, Rounded w p (repairedSquare k p.1 p.2.1) := by
  obtain ⟨u,w,v,hw,hv,_,hi,cap⟩ := bracketed hk hp
  obtain ⟨a,b,ha,hb,hab,heq⟩ := between (le_min hi cap) (min_le_right _ _)
  have h := hw.mix hv ha hb hab
  rw [← add_smul, hab, one_smul, heq] at h
  exact ⟨_,h⟩

variable [Fintype ι]

/-- For a fixed center, all conditional leaf moments can be realized jointly. -/
theorem fixed_center {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) {u : ι → Triple}
    (hu : ∀ i, u i ∈ convexHull ℝ (leaf t '' Icc 0 1)) :
    (t,t^2,u) ∈ hull ι := by
  have hprod : u ∈ convexHull ℝ (Set.univ.pi (fun _ : ι ↦ leaf t '' Icc 0 1)) :=
    mem_convexHull_pi (fun i _ ↦ hu i)
  apply mem_convexHull_iff.mp hprod {v | (t,t^2,v) ∈ hull ι}
  · intro v hv
    choose y hy heq using fun i ↦ hv i (mem_univ i)
    exact subset_convexHull ℝ _ ⟨t,ht,y,hy,by rw [show v = fun i ↦ leaf t (y i) from
      funext (fun i ↦ (heq i).symm)]⟩
  · intro v hv v' hv' a b ha hb hab
    change (t,t^2,v) ∈ convexHull ℝ (atoms ι) at hv
    change (t,t^2,v') ∈ convexHull ℝ (atoms ι) at hv'
    have h := convex_convexHull ℝ _ hv hv' ha hb hab
    have ht' (x : ℝ) : a*x+b*x = x := by rw [← add_mul, hab, one_mul]
    change (t,t^2,a • v + b • v') ∈ convexHull ℝ (atoms ι)
    simpa only [Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, ht'] using h

private lemma assemble (hk : 2 ≤ k) {w : Weight k} {m s : ℝ} {u : ι → Triple}
    (hw : Mass w m s) (hu : ∀ i, Fits w (u i)) : (m,s,u) ∈ hull ι := by
  choose v hv heq using hu
  let z (j : Node k) : Point ι := (grid j, (grid j)^2, fun i ↦ v i j)
  have hz (j : Node k) : z j ∈ hull ι :=
    fixed_center (grid_mem hk j) (fun i ↦ hv i j)
  have hsum : ∑ j, w j • z j ∈ hull ι :=
    (convex_convexHull ℝ _).sum_mem (fun j _ ↦ hw.nonneg j) hw.total (fun j _ ↦ hz j)
  have e : (∑ j, w j • z j) = (m,s,u) := by
    refine Prod.ext ?_ (Prod.ext ?_ ?_)
    · simpa only [z, Prod.fst_sum, Prod.smul_fst, smul_eq_mul] using hw.mean
    · simpa only [z, Prod.snd_sum, Prod.fst_sum, Prod.smul_snd, Prod.smul_fst,
        smul_eq_mul] using hw.square
    · funext i
      simp only [z, Prod.snd_sum, Prod.smul_snd, Finset.sum_apply, Pi.smul_apply, heq]
  exact e ▸ hsum

private def feasible (k : ℕ) (m s : ℝ) (z : Triple) : Set (Weight k) :=
  {w | Mass w m s ∧ Fits w z}

private theorem convex_feasible (k : ℕ) (m s : ℝ) (z : Triple) :
    Convex ℝ (feasible k m s z) := by
  rintro w ⟨hw,hz⟩ v ⟨hv,hz'⟩ a b ha hb hab
  have hm := hw.mix hv ha hb hab
  have hf := hz.mix hz' hw.nonneg hv.nonneg ha hb
  rw [← add_mul, ← add_mul, hab, one_mul, one_mul] at hm
  rw [← add_smul, hab, one_smul] at hf
  exact ⟨hm,hf⟩

/-- The correction raises just the center second moment by the smaller of
the grid error and the remaining distance to the Bernoulli second moment. -/
def repair (k : ℕ) (p : Point ι) : Point ι :=
  (p.1, repairedSquare k p.1 p.2.1, p.2.2)

omit [Fintype ι] in
theorem correction (k : ℕ) (p : Point ι) :
    (repair k p).2.1 = p.2.1 + min (error k) (p.1 - p.2.1) := by
  change min _ _ = _
  rw [← min_add_add_left, add_sub_cancel]

omit [Fintype ι] in
theorem hull_subset_local (k : ℕ) : hull ι ⊆ localHull ι k :=
  fun p hp _ _ ↦ ⟨p,hp,rfl,rfl,fun _ _ ↦ rfl⟩

/-- The local star repair theorem, including the empty set of leaves.
In particular there is no dependence on the total number of leaves. -/
theorem repair_mem (hk : 2 ≤ k) {p : Point ι} (hp : p ∈ localHull ι k) :
    repair k p ∈ hull ι := by
  classical
  rcases isEmpty_or_nonempty ι with h | h
  · obtain ⟨q,hq,hm,hs,_⟩ := hp ∅ (by simp)
    obtain ⟨w,hw,_⟩ := round_point hk hq
    rw [hm,hs] at hw
    exact assemble hk hw (fun i ↦ isEmptyElim i)
  · let t := repairedSquare k p.1 p.2.1
    let F (i : ι) := feasible k p.1 t (p.2.2 i)
    have hloc : ∀ I : Finset ι, I.card ≤ k-1 → ∃ w, ∀ i ∈ I, w ∈ F i := by
      intro I hI
      obtain ⟨q,hq,hm,hs,hmatch⟩ := hp I hI
      obtain ⟨w,hw,hfits⟩ := round_point hk hq
      rw [hm,hs] at hw
      exact ⟨w,fun i hi ↦ ⟨hw, hmatch i hi ▸ hfits i⟩⟩
    obtain ⟨w,hw⟩ := StarHelly.common_weights k hk p.1 t F
      (fun i ↦ convex_feasible _ _ _ _)
      (fun i _ h ↦ ⟨h.1.total,h.1.mean,h.1.square⟩) hloc
    exact assemble hk (hw (Classical.choice h)).1 (fun i ↦ (hw i).2)

theorem compact_hull : IsCompact (hull ι) := by
  let g : ℝ × (ι → ℝ) → Point ι :=
    fun x ↦ (x.1, x.1 ^ 2, fun i ↦ leaf x.1 (x.2 i))
  have hg : Continuous g := by unfold g leaf; fun_prop
  let B := {y : ι → ℝ | ∀ i, y i ∈ Icc (0 : ℝ) 1}
  have hB : IsCompact B := isCompact_pi_infinite fun _ ↦ isCompact_Icc
  have e : atoms ι = g '' ((Icc (0 : ℝ) 1) ×ˢ B) := by
    ext p
    constructor
    · rintro ⟨t,ht,y,hy,rfl⟩
      exact ⟨(t,y), ⟨ht,hy⟩, rfl⟩
    · rintro ⟨⟨t,y⟩,⟨ht,hy⟩,rfl⟩
      exact ⟨t,ht,y,hy,rfl⟩
  unfold hull
  rw [e]
  exact isCompact_convexHull ((isCompact_Icc.prod hB).image hg)

def project (I : Finset ι) (p : Point ι) : Point I :=
  (p.1, p.2.1, fun i ↦ p.2.2 i)

omit [Fintype ι] in
private theorem image_hull (I : Finset ι) :
    project I '' hull ι = hull I := by
  classical
  have hlin : IsLinearMap ℝ (project I) := ⟨fun _ _ ↦ rfl, fun _ _ ↦ rfl⟩
  unfold hull
  rw [hlin.image_convexHull]
  congr 1
  ext p
  constructor
  · rintro ⟨_,⟨t,ht,y,hy,rfl⟩,rfl⟩
    exact ⟨t,ht,fun i ↦ y i,fun i ↦ hy i,rfl⟩
  · rintro ⟨t,ht,y,hy,rfl⟩
    let f (i : ι) := if hi : i ∈ I then y ⟨i,hi⟩ else 0
    have hf (i : ι) : f i ∈ Icc (0 : ℝ) 1 := by
      unfold f
      split
      · apply hy
      · simp
    refine ⟨_,⟨t,ht,f,hf,rfl⟩,Prod.ext rfl (Prod.ext rfl ?_)⟩
    funext i
    simp [project, f]

omit [Fintype ι] in
/-- Equivalence with testing each projected moment vector on its smaller star. -/
theorem localHull_iff {p : Point ι} :
    p ∈ localHull ι k ↔ ∀ I : Finset ι, I.card ≤ k - 1 → project I p ∈ hull I := by
  constructor
  · intro hp I hI
    obtain ⟨q,hq,hm,hs,hu⟩ := hp I hI
    rw [← image_hull I]
    exact ⟨q,hq,Prod.ext hm (Prod.ext hs (funext (fun i ↦ hu i i.2)))⟩
  · intro hp I hI
    obtain ⟨q,hq,h⟩ := (image_hull I).symm ▸ hp I hI
    exact ⟨q,hq,congrArg (fun x : Point I ↦ x.1) h,congrArg (fun x : Point I ↦ x.2.1) h,
      fun i hi ↦ congrArg (fun x : Point I ↦ x.2.2 ⟨i,hi⟩) h⟩

theorem compact_local (hk : 2 ≤ k) : IsCompact (localHull ι k) := by
  classical
  have hc : IsCompact (hull ι) := compact_hull
  have heq : localHull ι k = ⋂ I : Finset ι, ⋂ (_ : I.card ≤ k-1),
      project I ⁻¹' hull I := by
    ext p
    simp only [localHull_iff, mem_iInter, mem_preimage]
  have hclosed : IsClosed (localHull ι k) := by
    rw [heq]
    refine isClosed_iInter fun I ↦ isClosed_iInter fun _ ↦ ?_
    have hproj : Continuous (project I) := by unfold project; fun_prop
    exact compact_hull.isClosed.preimage hproj
  let U (i : ι) := (fun p : Point ι ↦ p.2.2 i) '' hull ι
  have hU : IsCompact (Set.univ.pi U) :=
    isCompact_univ_pi fun i ↦ hc.image (by fun_prop)
  apply ((hc.image continuous_fst).prod
    ((hc.image (continuous_fst.comp continuous_snd)).prod hU)).of_isClosed_subset hclosed
  intro p hp
  obtain ⟨q,hq,hm,hs,_⟩ := hp ∅ (by simp)
  refine ⟨⟨q,hq,hm⟩,⟨q,hq,hs⟩,?_⟩
  intro i _
  obtain ⟨u,hu,_,_,hmatch⟩ := hp {i} (by simp; omega)
  exact ⟨u,hu,hmatch i (by simp)⟩

/-- The basis vector for the only coordinate that is corrected. -/
def squareAxis (ι : Type*) : Point ι := (0,1,0)

omit [Fintype ι] in
private theorem gap_point (hk : 2 ≤ k) {p : Point ι} (hp : p ∈ localHull ι k)
    (L : Point ι →ₗ[ℝ] ℝ) :
    L (repair k p) - L p ≤ max (L (squareAxis ι)) 0 / (4 * (k : ℝ)^2) := by
  obtain ⟨q,hq,hm,hs,_⟩ := hp ∅ (by simp)
  obtain ⟨u,_,_,_,_,lo,_,cap⟩ := bracketed hk hq
  let δ := min (error k) (p.1 - p.2.1)
  have hδ : 0 ≤ δ := le_min (by unfold error; positivity) (sub_nonneg.mpr (by linarith))
  have e : repair k p = p + δ • squareAxis ι := by
    refine Prod.ext ?_ (Prod.ext ?_ ?_)
    · simp [repair,squareAxis]
    · rw [correction]
      simp [squareAxis, δ]
    · simp [repair,squareAxis]
  rw [e, map_add, map_smul, add_sub_cancel_left, smul_eq_mul]
  calc
    _ ≤ δ * max (L (squareAxis ι)) 0 := mul_le_mul_of_nonneg_left (le_max_left _ _) hδ
    _ ≤ error k * max (L (squareAxis ι)) 0 :=
      mul_le_mul_of_nonneg_right (min_le_left _ _) (le_max_right _ _)
    _ = _ := by unfold error; ring

omit [Fintype ι] in
/-- A row with nonpositive coefficient on the center square cannot increase. -/
theorem row_le (hk : 2 ≤ k) {p : Point ι} (hp : p ∈ localHull ι k)
    (L : Point ι →ₗ[ℝ] ℝ) (ha : L (squareAxis ι) ≤ 0) :
    L (repair k p) ≤ L p := by
  have h := gap_point hk hp L
  rw [max_eq_right ha, zero_div] at h
  exact sub_nonpos.mp h

omit [Fintype ι] in
/-- Rows with no center-square term are preserved exactly. -/
theorem row_eq (hk : 2 ≤ k) {p : Point ι} (hp : p ∈ localHull ι k)
    (L : Point ι →ₗ[ℝ] ℝ) (ha : L (squareAxis ι) = 0) :
    L (repair k p) = L p :=
  le_antisymm (row_le hk hp L ha.le)
    (by simpa using row_le hk hp (-L) (by simp [ha]))

/-- Objective bound for any closed side constraints preserved by repair.
Both minima are attained and the relaxation loss is independent of the leaf count. -/
theorem objective_gap (hk : 2 ≤ k) (L : Point ι →ₗ[ℝ] ℝ)
    (A : Set (Point ι)) (hA : IsClosed A)
    (hne : (localHull ι k ∩ A).Nonempty)
    (hpres : ∀ p ∈ localHull ι k ∩ A, repair k p ∈ A) :
    ∃ x ∈ hull ι ∩ A, ∃ y ∈ localHull ι k ∩ A,
      IsMinOn L (hull ι ∩ A) x ∧ IsMinOn L (localHull ι k ∩ A) y ∧
      0 ≤ L x - L y ∧ L x - L y ≤ max (L (squareAxis ι)) 0 / (4 * (k : ℝ)^2) := by
  have hL := L.continuous_of_finiteDimensional
  obtain ⟨y,hy,hmy⟩ := ((compact_local hk).inter_right hA).exists_isMinOn hne hL.continuousOn
  have hrep : repair k y ∈ hull ι ∩ A := ⟨repair_mem hk hy.1, hpres y hy⟩
  obtain ⟨x,hx,hmx⟩ := (compact_hull.inter_right hA).exists_isMinOn ⟨_,hrep⟩ hL.continuousOn
  refine ⟨x,hx,y,hy,hmx,hmy,?_,?_⟩
  · exact sub_nonneg.mpr (isMinOn_iff.mp hmy x ⟨hull_subset_local k hx.1, hx.2⟩)
  · linarith [isMinOn_iff.mp hmx _ hrep, gap_point hk hy.1 L]

/-- The relaxation gap without additional constraints. -/
theorem star_gap (hk : 2 ≤ k) (L : Point ι →ₗ[ℝ] ℝ) :
    ∃ x ∈ hull ι, ∃ y ∈ localHull ι k,
      IsMinOn L (hull ι) x ∧ IsMinOn L (localHull ι k) y ∧
      0 ≤ L x - L y ∧ L x - L y ≤ max (L (squareAxis ι)) 0 / (4 * (k : ℝ)^2) := by
  have hne : (hull ι).Nonempty := by
    refine ⟨_,subset_convexHull ℝ _ ⟨0,by simp,fun _ ↦ 0,fun _ ↦ by simp,rfl⟩⟩
  have hloc := hne.mono (hull_subset_local k)
  simpa only [inter_univ] using
    objective_gap hk L univ isClosed_univ (by simpa using hloc) (by simp)

end Minlp.StarRepair
