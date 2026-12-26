module

public import Mathlib.Algebra.Order.Group.Pointwise.Interval
public import Mathlib.Algebra.Order.Interval.Basic
public import Mathlib.Algebra.Polynomial.Degree.SmallDegree
public import Mathlib.Topology.Algebra.Polynomial
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Division-free projection around a bilinear cycle

See `report/theory/bilinear-cycle-contractor/method.tex`. A walk lists the oriented
rows in traversal order. Its values may repeat. Each row carries a closed band
for the actual residual. A point satisfies a closed walk at `t` when the values
start and end at `t` and each residual is in its band.

`projection` proves that the interval quadratic retains every such point.
`finite_intervals` describes the retained set, including all possible endpoints.
The statements over ℝ also apply to rational input data.
-/

noncomputable section
namespace Minlp.BilinearCycle

open Set Polynomial

abbrev Band := NonemptyInterval ℝ

/-- A signed scalar times a band, with the endpoints put in order. -/
def scale (x : ℝ) (I : Band) : Band :=
  NonemptyInterval.pure (x * I.fst) ⊔ NonemptyInterval.pure (x * I.snd)

private lemma scale_mem (x : ℝ) {I : Band} {y : ℝ} (hy : y ∈ I) :
    x * y ∈ scale x I := by
  change x * y ∈ Set.uIcc (x * I.fst) (x * I.snd)
  rw [← Set.image_const_mul_uIcc]
  exact mem_image_of_mem _ (by rwa [uIcc_of_le I.fst_le_snd])

/-- Enclose the product by its four corners. Mathlib's multiplication
on nonempty intervals requires monotonicity, which fails for signed reals. -/
def corners (I J : Band) : Band := scale I.fst J ⊔ scale I.snd J

private lemma corners_mem {I J : Band} {x y : ℝ} (hx : x ∈ I) (hy : y ∈ J) :
    x * y ∈ corners I J := by
  have lo : I.fst * y ∈ corners I J :=
    (NonemptyInterval.coe_subset_coe.mpr le_sup_left) (scale_mem _ hy)
  have hi : I.snd * y ∈ corners I J :=
    (NonemptyInterval.coe_subset_coe.mpr le_sup_right) (scale_mem _ hy)
  apply Set.uIcc_subset_Icc lo hi
  rw [← Set.image_mul_const_uIcc]
  exact mem_image_of_mem _ (by rwa [uIcc_of_le I.fst_le_snd])

private lemma plus_mem {I J : Band} {x y : ℝ} (hx : x ∈ I) (hy : y ∈ J) :
    x + y ∈ I + J :=
  ⟨add_le_add hx.1 hy.1, add_le_add hx.2 hy.2⟩

structure Row where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  band : Band

def Row.residual (e : Row) (u v : ℝ) : ℝ := e.a * u * v + e.b * u + e.c * v + e.d

/-- A chain from `u` to `v` fits if some choice of intermediate values
satisfies every residual band. An assignment to walk vertices supplies
these values, even for repeated rows or vertices. -/
def Fits (u : ℝ) : List Row → ℝ → Prop
  | [], v => u = v
  | e :: es, v => ∃ w, e.residual u w ∈ e.band ∧ Fits w es v

/-- The four entries of the product enclosure in row-major order. -/
structure Box where
  A : Band
  B : Band
  C : Band
  D : Band

/-- Right multiplication by the first step's interval matrix. -/
def appendStep (P : Box) (e : Row) : Box :=
  let r := e.band - NonemptyInterval.pure e.d
  ⟨scale (-e.b) P.A + scale e.a P.B, corners r P.A + scale e.c P.B,
   scale (-e.b) P.C + scale e.a P.D, corners r P.C + scale e.c P.D⟩

/-- The first step is the rightmost matrix. -/
def product : List Row → Box
  | [] => ⟨1, 0, 0, 1⟩
  | e :: es => appendStep (product es) e

/-- Some matrix inside the enclosure maps `(u,1)` to a scalar multiple
of `(v,1)`. The scalar may vanish at any step. -/
theorem transport {es : List Row} {u v : ℝ} (h : Fits u es v) :
    ∃ A ∈ (product es).A, ∃ B ∈ (product es).B,
    ∃ C ∈ (product es).C, ∃ D ∈ (product es).D, A * u + B = (C * u + D) * v := by
  induction es generalizing u with
  | nil =>
    change u = v at h
    refine ⟨1, NonemptyInterval.one_mem_one, 0, NonemptyInterval.zero_mem_zero,
      0, NonemptyInterval.zero_mem_zero, 1, NonemptyInterval.one_mem_one, ?_⟩
    simp [h]
  | cons e es ih =>
    obtain ⟨w, hw, rest⟩ := h
    obtain ⟨A, hA, B, hB, C, hC, D, hD, hp⟩ := ih rest
    have hr := NonemptyInterval.sub_mem_sub _ _ hw (NonemptyInterval.mem_pure_self e.d)
    refine ⟨_, plus_mem (scale_mem (-e.b) hA) (scale_mem e.a hB),
      _, plus_mem (corners_mem hr hA) (scale_mem e.c hB),
      _, plus_mem (scale_mem (-e.b) hC) (scale_mem e.a hD),
      _, plus_mem (corners_mem hr hC) (scale_mem e.c hD), ?_⟩
    calc
      _ = (e.a * u + e.c) * (A * w + B) := by unfold Row.residual; ring
      _ = _ := by rw [hp]; unfold Row.residual; ring

/-- Zero must lie in the interval quadratic C t² + (D − A) t − B. -/
def retained (I : Band) (P : Box) : Set ℝ :=
  {t | t ∈ I ∧ 0 ∈ scale (t^2) P.C + scale t (P.D - P.A) - P.B}

/-- Widening any entry of the product enclosure preserves the inclusion. -/
theorem projection_of_enclosure {I : Band} {t : ℝ} {es : List Row} {P : Box}
    (ht : t ∈ I) (h : Fits t es t)
    (hA : (product es).A ≤ P.A) (hB : (product es).B ≤ P.B)
    (hC : (product es).C ≤ P.C) (hD : (product es).D ≤ P.D) :
    t ∈ retained I P := by
  obtain ⟨A, ha, B, hb, C, hc, D, hd, hp⟩ := transport h
  have zero : t^2 * C + t * (D - A) - B = 0 := by
    calc
      _ = (C * t + D) * t - (A * t + B) := by ring
      _ = 0 := by rw [hp, sub_self]
  have linear := NonemptyInterval.sub_mem_sub P.D P.A
    (NonemptyInterval.coe_subset_coe.mpr hD hd) (NonemptyInterval.coe_subset_coe.mpr hA ha)
  have leading := scale_mem (t^2) (NonemptyInterval.coe_subset_coe.mpr hC hc)
  exact ⟨ht, zero ▸ NonemptyInterval.sub_mem_sub _ _ (plus_mem leading (scale_mem t linear))
    (NonemptyInterval.coe_subset_coe.mpr hB hb)⟩

/-- Every assignment compatible with the residual bands survives the cycle filter. -/
theorem projection {I : Band} {t : ℝ} {es : List Row} (ht : t ∈ I) (h : Fits t es t) :
    t ∈ retained I (product es) :=
  projection_of_enclosure ht h le_rfl le_rfl le_rfl le_rfl

/-! ## The four quadratic tests -/

/-- Lower and upper polynomials for one sign of the starting value.
Only the endpoints of the linear coefficient depend on that sign. -/
def lower (P : Box) (positive : Bool) : ℝ[X] :=
  C P.C.fst * X^2 +
  C (if positive then (P.D - P.A).fst else (P.D - P.A).snd) * X + C (-P.B.snd)

def upper (P : Box) (positive : Bool) : ℝ[X] :=
  C P.C.snd * X^2 +
  C (if positive then (P.D - P.A).snd else (P.D - P.A).fst) * X + C (-P.B.fst)

theorem degrees (P : Box) (s : Bool) :
    (lower P s).natDegree ≤ 2 ∧ (upper P s).natDegree ≤ 2 :=
  ⟨natDegree_quadratic_le, natDegree_quadratic_le⟩

def tests (P : Box) (s : Bool) : Set ℝ :=
  {t | (lower P s).eval t ≤ 0} ∩ {t | 0 ≤ (upper P s).eval t}

private lemma scale_pos {x : ℝ} (hx : 0 ≤ x) (I : Band) :
    (scale x I).fst = I.fst * x ∧ (scale x I).snd = I.snd * x := by
  have h := mul_le_mul_of_nonneg_left I.fst_le_snd hx
  exact ⟨(inf_eq_left.mpr h).trans (mul_comm ..), (sup_eq_right.mpr h).trans (mul_comm ..)⟩

private lemma scale_neg {x : ℝ} (hx : x ≤ 0) (I : Band) :
    (scale x I).fst = I.snd * x ∧ (scale x I).snd = I.fst * x := by
  have h := mul_le_mul_of_nonpos_left I.fst_le_snd hx
  exact ⟨(inf_eq_right.mpr h).trans (mul_comm ..), (sup_eq_left.mpr h).trans (mul_comm ..)⟩

theorem sign_split (I : Band) (P : Box) :
    retained I P = Icc I.fst I.snd ∩
      ((Ici 0 ∩ tests P true) ∪ (Iic 0 ∩ tests P false)) := by
  ext t
  have hsq := scale_pos (sq_nonneg t) P.C
  change (t ∈ Icc I.fst I.snd ∧
    (scale (t^2) P.C).fst + (scale t (P.D - P.A)).fst - P.B.snd ≤ 0 ∧
    0 ≤ (scale (t^2) P.C).snd + (scale t (P.D - P.A)).snd - P.B.fst) ↔ _
  rw [hsq.1, hsq.2]
  rcases lt_trichotomy t 0 with ht | ht | ht
  · rw [(scale_neg ht.le _).1, (scale_neg ht.le _).2]
    simp [tests, lower, upper, ht.le, ht.not_ge, sub_eq_add_neg]
  · subst t
    simp [tests, lower, upper, scale, sub_eq_add_neg]
  · rw [(scale_pos ht.le _).1, (scale_pos ht.le _).2]
    simp [tests, lower, upper, ht.le, ht.not_ge, sub_eq_add_neg]

private lemma closed_tests (P : Box) (s : Bool) : IsClosed (tests P s) :=
  (isClosed_le (lower P s).continuous continuous_const).inter
    (isClosed_le continuous_const (upper P s).continuous)

private lemma closed_retained (I : Band) (P : Box) : IsClosed (retained I P) := by
  rw [sign_split]
  exact isClosed_Icc.inter ((isClosed_Ici.inter (closed_tests P true)).union
    (isClosed_Iic.inter (closed_tests P false)))

/-- Mathlib's multiset of roots is empty for the zero polynomial. -/
def zeros (P : Box) (s : Bool) : Set ℝ :=
  {t | t ∈ (lower P s).roots} ∪ {t | t ∈ (upper P s).roots}

private lemma inter_boundary (s t : Set ℝ) :
    frontier (s ∩ t) ⊆ frontier s ∪ frontier t :=
  (frontier_inter_subset s t).trans (union_subset_union inter_subset_left inter_subset_right)

private lemma frontier_tests (P : Box) (s : Bool) :
    frontier (tests P s) ⊆ zeros P s := by
  intro t ht
  rcases inter_boundary _ _ ht with h | h
  · left
    by_cases hp : lower P s = 0
    · simp [hp] at h
    exact (mem_roots hp).mpr (frontier_le_subset_eq (lower P s).continuous continuous_const h)
  · right
    by_cases hp : upper P s = 0
    · simp [hp] at h
    exact (mem_roots hp).mpr (Eq.symm
      (frontier_le_subset_eq continuous_const (upper P s).continuous h))

/-- Endpoints to check, independently of which sign tests are active. -/
def candidates (I : Band) (P : Box) : Set ℝ :=
  {I.fst, I.snd} ∪ (({0} ∪ zeros P true) ∪ ({0} ∪ zeros P false))

theorem endpoint_bound (I : Band) (P : Box) :
    frontier (retained I P) ⊆ candidates I P := by
  rw [sign_split]
  refine (inter_boundary _ _).trans (union_subset_union ?_
    ((frontier_union_subset _ _).trans (union_subset_union (inter_subset_left.trans ?_)
      (inter_subset_right.trans ?_))))
  · rw [frontier_Icc I.fst_le_snd]
  · exact (inter_boundary _ _).trans
      (union_subset_union (frontier_Ici_subset 0) (frontier_tests _ _))
  · exact (inter_boundary _ _).trans
      (union_subset_union (frontier_Iic_subset 0) (frontier_tests _ _))

theorem candidates_finite (I : Band) (P : Box) : (candidates I P).Finite := by
  have half (s : Bool) : ({0} ∪ zeros P s).Finite :=
    (finite_singleton _).union
      ((lower P s).roots.finite_toSet.union (upper P s).roots.finite_toSet)
  exact ((finite_singleton I.snd).insert I.fst).union ((half true).union (half false))

/-! ## Closed interval components -/

/-- Any point of a bounded closed real set lies in a closed interval
contained in the set with both endpoints on its boundary. Take the
connected component and use maximality to locate its boundary. -/
private lemma component {S : Set ℝ} {x : ℝ} (hx : x ∈ S)
    (hs : IsClosed S) (hb : BddBelow S) (ha : BddAbove S) :
    ∃ l ∈ frontier S, ∃ u ∈ frontier S, x ∈ Icc l u ∧ Icc l u ⊆ S := by
  let T := connectedComponentIn S x
  have sub : T ⊆ S := connectedComponentIn_subset S x
  have xt : x ∈ T := mem_connectedComponentIn hx
  have conn : IsConnected T := isConnected_connectedComponentIn_iff.mpr hx
  have cl : IsClosed T := closure_subset_iff_isClosed.mp
    (conn.closure.2.subset_connectedComponentIn (subset_closure xt) (closure_minimal sub hs))
  have bound : frontier T ⊆ frontier S := by
    intro z hz
    have zt : z ∈ T := cl.closure_eq ▸ hz.1
    refine ⟨subset_closure (sub zt), ?_⟩
    intro h
    obtain ⟨l, u, hu, hlu⟩ := mem_nhds_iff_exists_Ioo_subset.mp (mem_interior_iff_mem_nhds.mp h)
    apply hz.2
    change z ∈ interior (connectedComponentIn S x)
    rw [connectedComponentIn_eq zt]
    exact interior_maximal (isPreconnected_Ioo.subset_connectedComponentIn hu hlu)
      isOpen_Ioo hu
  have eq := eq_Icc_csInf_csSup_of_connected_bdd_closed conn (hb.mono sub) (ha.mono sub) cl
  have inside := eq ▸ xt
  have ends : frontier T = {sInf T, sSup T} := by
    exact (congrArg frontier eq).trans (frontier_Icc (inside.1.trans inside.2))
  rw [ends] at bound
  exact ⟨_, bound (Or.inl rfl), _, bound (Or.inr rfl), inside, eq ▸ sub⟩

/-- Finite closed-interval representation. Both endpoints of each interval
come from the original bounds, zero, or the roots of the four tests.
Empty sets and degenerate closed intervals require no special convention. -/
theorem finite_intervals (I : Band) (P : Box) :
    ∃ parts : Set (ℝ × ℝ), parts.Finite ∧
      (∀ p ∈ parts, p.1 ≤ p.2 ∧ p.1 ∈ candidates I P ∧ p.2 ∈ candidates I P) ∧
      retained I P = ⋃ p ∈ parts, Icc p.1 p.2 := by
  let S := retained I P
  let E := candidates I P
  let parts := {p : ℝ × ℝ | p ∈ E ×ˢ E ∧ p.1 ≤ p.2 ∧ Icc p.1 p.2 ⊆ S}
  have fin : E.Finite := candidates_finite I P
  refine ⟨parts, (fin.prod fin).subset (fun _ h => h.1),
    fun _ h => ⟨h.2.1, h.1.1, h.1.2⟩, subset_antisymm ?_ ?_⟩
  · intro x hx
    obtain ⟨l, hl, u, hu, hxu, hsub⟩ := component hx (closed_retained I P)
      ⟨I.fst, fun _ h => h.1.1⟩ ⟨I.snd, fun _ h => h.1.2⟩
    have hp : (l, u) ∈ parts :=
      ⟨⟨endpoint_bound I P hl, endpoint_bound I P hu⟩, hxu.1.trans hxu.2, hsub⟩
    exact mem_iUnion₂.mpr ⟨(l, u), hp, hxu⟩
  · exact iUnion₂_subset fun _ hp => hp.2.2

end Minlp.BilinearCycle
