module

public import Mathlib.Analysis.Convex.Jensen
public import Mathlib.LinearAlgebra.QuadraticForm.IsometryEquiv
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Analysis.Normed.Operator.BoundedLinearMaps
public import Mathlib.Analysis.Convex.Topology
public import Mathlib.Analysis.Normed.Operator.Bilinear
public import Mathlib.Topology.Baire.CompleteMetrizable
public import Mathlib.Topology.Baire.Lemmas
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Module
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.FunProp
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Convexity after eliminating independent boxed quadratic variables

See Supplement B, `reachable-recourse-curvature`. Coordinates in `E` are in the affine
hull of the shared domain. Fixed private variables and constant scores have already
been substituted. A cell is reachable when its **strict** inequalities hold together
at an interior point. The Hessian is specified by its quadratic form on directions.

The proof uses exact quadratic increments and continuous induction along a segment.
It needs no assumption about where the segment crosses the threshold hyperplanes.
-/

open Set Filter Topology
noncomputable section

namespace Minlp.ReachableCurvature

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- A remaining private variable with score `b x - a`. -/
structure Term (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  b : E →L[ℝ] ℝ
  a : ℝ
  d : ℝ
  lo : ℝ
  hi : ℝ
  pos : 0 < d
  bounds : lo < hi
  proper : b ≠ 0

inductive Mode | low | free | high
  deriving DecidableEq

instance : Fintype Mode :=
  ⟨{.low, .free, .high}, fun m => by cases m <;> simp⟩

namespace Term

variable (q : Term E)

def raw (x : E) := (q.b x - q.a) / q.d
def opt (x : E) := min q.hi (max q.lo (q.raw x))
def cost (x : E) (u : ℝ) := q.d * u ^ 2 / 2 - (q.b x - q.a) * u
def value (x : E) := q.cost x (q.opt x)

lemma opt_mem (x : E) : q.opt x ∈ Icc q.lo q.hi :=
  ⟨le_min q.bounds.le (le_max_left _ _), min_le_left _ _⟩

/-- The error controls the squared distance to the clipped solution, even at a bound. -/
lemma cost_gap (x : E) {u : ℝ} (hu : u ∈ Icc q.lo q.hi) :
    q.value x + q.d * (u - q.opt x) ^ 2 / 2 ≤ q.cost x u := by
  have h : q.d * q.raw x = q.b x - q.a := by
    unfold raw
    field_simp [q.pos.ne']
  have hnormal : 0 ≤ (q.d * q.opt x - (q.b x - q.a)) * (u - q.opt x) := by
    unfold opt
    rcases le_total (q.raw x) q.lo with hl | hl
    · rw [max_eq_left hl, min_eq_right q.bounds.le]
      exact mul_nonneg (sub_nonneg.mpr (h ▸ mul_le_mul_of_nonneg_left hl q.pos.le))
        (sub_nonneg.mpr hu.1)
    rw [max_eq_right hl]
    rcases le_total q.hi (q.raw x) with hh | hh
    · rw [min_eq_left hh]
      exact mul_nonneg_of_nonpos_of_nonpos
        (sub_nonpos.mpr (h ▸ mul_le_mul_of_nonneg_left hh q.pos.le)) (sub_nonpos.mpr hu.2)
    rw [min_eq_right hh, h, sub_self, zero_mul]
  unfold value cost
  linarith only [hnormal]

def strict (x : E) : Mode → Prop
  | .low => q.raw x < q.lo
  | .free => q.lo < q.raw x ∧ q.raw x < q.hi
  | .high => q.hi < q.raw x

def weak (x : E) : Mode → Prop
  | .low => q.raw x ≤ q.lo
  | .free => q.lo ≤ q.raw x ∧ q.raw x ≤ q.hi
  | .high => q.hi ≤ q.raw x

lemma weaken {x : E} {m : Mode} (h : q.strict x m) : q.weak x m := by
  cases m <;> simp only [weak, strict] at * <;> grind

lemma strict_open (m : Mode) : IsOpen {x | q.strict x m} := by
  have hc : Continuous q.raw := by unfold raw; fun_prop
  cases m
  · exact isOpen_lt hc continuous_const
  · exact (isOpen_lt continuous_const hc).inter (isOpen_lt hc continuous_const)
  · exact isOpen_lt continuous_const hc

lemma weak_closed (m : Mode) : IsClosed {x | q.weak x m} := by
  have hc : Continuous q.raw := by unfold raw; fun_prop
  cases m
  · exact isClosed_le hc continuous_const
  · exact (isClosed_le continuous_const hc).inter (isClosed_le hc continuous_const)
  · exact isClosed_le continuous_const hc

/-- By perturbing in any direction on which the loading is nonzero, one can
avoid a prescribed score in every open neighborhood. -/
lemma avoid (c : ℝ) : Dense {x | q.raw x ≠ c} := by
  obtain ⟨v, hv⟩ : ∃ v, q.b v ≠ 0 := by
    by_contra! h
    exact q.proper (ContinuousLinearMap.ext h)
  intro x
  by_cases h : q.raw x ≠ c
  · exact subset_closure h
  have heq := not_not.mp h
  have hlim : Tendsto (fun t : ℝ => x + t • v) (𝓝[>] 0) (𝓝 x) := by
    have hc : Continuous (fun t : ℝ => x + t • v) := by fun_prop
    simpa using hc.continuousWithinAt (x := 0) (s := Ioi 0) |>.tendsto
  apply mem_closure_of_tendsto hlim
  filter_upwards [self_mem_nhdsWithin] with t ht
  rw [← heq, raw, raw, map_add, map_smul, smul_eq_mul]
  intro hh
  have he := (div_left_inj' q.pos.ne').mp hh
  exact (mul_ne_zero (show 0 < t from ht).ne' hv) (by linarith)

lemma generic_dense : Dense {x | ∃ m, q.strict x m} := by
  have hc : Continuous q.raw := by unfold raw; fun_prop
  apply ((q.avoid q.lo).inter_of_isOpen_left (q.avoid q.hi)
    (isOpen_ne_fun hc continuous_const)).mono
  rintro x ⟨hl, hu⟩
  rcases lt_or_gt_of_ne hl with h | h
  · exact ⟨.low, h⟩
  rcases lt_or_gt_of_ne hu with hh | hh
  · exact ⟨.free, h, hh⟩
  exact ⟨.high, hh⟩

def loss (m : Mode) (v : E) := if m = .free then (q.b v)^2 / q.d else 0

lemma increment (x v : E) (t : ℝ) (m : Mode) (hx : q.weak x m)
    (hy : q.weak (x + t • v) m) :
    q.value (x + t • v) =
      q.value x - t * (q.opt x * q.b v) - t^2 * q.loss m v / 2 := by
  unfold value cost opt loss
  cases m with
  | low =>
    rw [max_eq_left hx, max_eq_left hy, map_add, map_smul, smul_eq_mul, ite_eq_right (by decide)]
    ring
  | high =>
    rw [min_eq_left (le_max_of_le_right hx), min_eq_left (le_max_of_le_right hy),
      map_add, map_smul, smul_eq_mul, ite_eq_right (by decide)]
    ring
  | free =>
    rw [max_eq_right hx.1, max_eq_right hy.1, min_eq_right hx.2, min_eq_right hy.2,
      ite_eq_left rfl]
    unfold raw
    rw [map_add, map_smul, smul_eq_mul]
    field_simp [q.pos.ne']
    ring

end Term

variable {ι : Type*} [Fintype ι]

/-- The common quadratic and finitely many boxed private terms, in chart coordinates.
Only the symmetric part of `R` contributes to its quadratic form. -/
structure Model (ι E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  R : E →L[ℝ] E →L[ℝ] ℝ
  c : E →L[ℝ] ℝ
  k : ℝ
  q : ι → Term E

namespace Model

variable (M : Model ι E)

def base (x : E) := M.R x x / 2 + M.c x + M.k
def objective (x : E) (u : ι → ℝ) := M.base x + ∑ i, (M.q i).cost x (u i)
def marginal (x : E) := M.base x + ∑ i, (M.q i).value x

theorem recover (x : E) :
    let u := fun i => (M.q i).opt x
    (∀ i, u i ∈ Icc (M.q i).lo (M.q i).hi) ∧
    M.objective x u = M.marginal x ∧
    ∀ z : ι → ℝ, (∀ i, z i ∈ Icc (M.q i).lo (M.q i).hi) →
      M.marginal x ≤ M.objective x z ∧
      (M.objective x z = M.marginal x → z = u) := by
  refine ⟨fun i => (M.q i).opt_mem x, rfl, fun z hz => ?_⟩
  let penalty (i : ι) := (M.q i).d * (z i - (M.q i).opt x) ^ 2 / 2
  have hp (i : ι) : 0 ≤ penalty i := by
    have := (M.q i).pos
    unfold penalty
    positivity
  have hsum : M.marginal x + ∑ i, penalty i ≤ M.objective x z := by
    unfold marginal objective
    rw [add_assoc, ← Finset.sum_add_distrib]
    exact add_le_add_right (Finset.sum_le_sum fun i _ => (M.q i).cost_gap x (hz i)) _
  have hz' := Finset.sum_nonneg (s := Finset.univ) (fun i _ => hp i)
  refine ⟨by linarith, fun he => ?_⟩
  funext i
  have hi := Finset.single_le_sum (f := penalty) (fun j _ => hp j) (Finset.mem_univ i)
  by_contra h
  have hpos : 0 < penalty i := half_pos (mul_pos (M.q i).pos (sq_pos_of_ne_zero (sub_ne_zero.mpr h)))
  linarith

/-- Weak cells include ties, but a pattern is tested only if all signs can be strict
simultaneously at an interior point. -/
def cell (m : ι → Mode) : Set E := {x | ∀ i, (M.q i).weak x (m i)}
def reachable (Y : Set E) (m : ι → Mode) :=
  ∃ x ∈ interior Y, ∀ i, (M.q i).strict x (m i)

omit [Fintype ι] in
lemma cell_closed (m : ι → Mode) : IsClosed (M.cell m) := by
  unfold cell
  simp only [ofPred_forall]
  exact isClosed_iInter fun i => (M.q i).weak_closed (m i)

lemma nearby (x : E) : ∀ᶠ y in 𝓝 x, ∀ m, y ∈ M.cell m → x ∈ M.cell m := by
  apply eventually_all.mpr
  intro m
  by_cases h : x ∈ M.cell m
  · exact Eventually.of_forall fun _ _ => h
  filter_upwards [(M.cell_closed m).isOpen_compl.mem_nhds h] with y hy
  exact fun h' => (hy h').elim

/-- The weak cells of reachable patterns cover the whole convex domain, including
its boundary. The Baire instance can, in particular, come from completeness. -/
theorem covered [BaireSpace E] {Y : Set E} (hY : Convex ℝ Y)
    (hfull : (interior Y).Nonempty) {x : E} (hx : x ∈ Y) :
    ∃ m, M.reachable Y m ∧ x ∈ M.cell m := by
  have hd : Dense (⋂ i, {z | ∃ m, (M.q i).strict z m}) := by
    refine dense_iInter_of_isOpen ?_ fun i => (M.q i).generic_dense
    intro i
    rw [ofPred_exists]
    exact isOpen_iUnion (M.q i).strict_open
  have hxi : x ∈ closure (interior Y) := by
    rw [hY.closure_interior_eq_closure_of_nonempty_interior hfull]
    exact subset_closure hx
  obtain ⟨U,hU,ho,hxU⟩ := mem_nhds_iff.mp (M.nearby x)
  obtain ⟨y,hy,hyU⟩ := mem_closure_iff.mp hxi U ho hxU
  obtain ⟨z,⟨hzU,hz⟩,hz'⟩ := hd.inter_open_nonempty (U ∩ interior Y)
    (ho.inter isOpen_interior) ⟨y,hy,hyU⟩
  have hm : ∀ i, ∃ m, (M.q i).strict z m := mem_iInter.mp hz'
  choose m hm using hm
  exact ⟨m, ⟨z,hz,hm⟩, hU hzU m fun i => (M.q i).weaken (hm i)⟩

def slope (x v : E) : ℝ :=
  (M.R x v + M.R v x) / 2 + M.c v - ∑ i, (M.q i).opt x * (M.q i).b v

def hessian (m : ι → Mode) (v : E) : ℝ :=
  M.R v v - ∑ i, (M.q i).loss (m i) v

/-- The same linear term works for every cell containing the starting point. -/
theorem increment {x : E} (v : E) (t : ℝ) {m : ι → Mode} (hx : x ∈ M.cell m)
    (hy : x + t • v ∈ M.cell m) :
    M.marginal (x + t • v) =
      M.marginal x + t * M.slope x v + t^2 * M.hessian m v / 2 := by
  have hsum := Finset.sum_congr (s₁ := Finset.univ) rfl fun i _ =>
    (M.q i).increment x v t (m i) (hx i) (hy i)
  unfold marginal slope hessian base
  rw [hsum, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.sum_div, ← Finset.mul_sum]
  simp only [map_add, map_smul, add_apply,
    smul_apply, smul_eq_mul]
  ring

lemma continuous_marginal : Continuous M.marginal := by
  unfold marginal base Term.value Term.cost Term.opt Term.raw
  have h : Continuous fun x => M.R x x := M.R.continuous.clm_apply continuous_id
  fun_prop

lemma continuous_slope (v : E) : Continuous fun x => M.slope x v := by
  unfold slope Term.opt Term.raw
  fun_prop

/-- Pointwise positive semidefiniteness in the coordinates of the affine hull. -/
def passes (Y : Set E) := ∀ m, M.reachable Y m → ∀ v, 0 ≤ M.hessian m v

/-- The strict witness admits perturbations of both signs in every direction.
Their midpoint inequality forces the corresponding directional curvature. -/
theorem passes_of_convex {Y : Set E} (h : ConvexOn ℝ Y M.marginal) : M.passes Y := by
  rintro m ⟨x,hx,hstrict⟩ v
  have hcell : x ∈ M.cell m := fun i => (M.q i).weaken (hstrict i)
  have hnear : ∀ᶠ z in 𝓝 x, z ∈ Y ∧ z ∈ M.cell m := by
    refine (eventually_mem_set.mpr (mem_interior_iff_mem_nhds.mp hx)).and ?_
    apply eventually_all.mpr
    intro i
    filter_upwards [((M.q i).strict_open (m i)).mem_nhds (hstrict i)] with z hz
    exact (M.q i).weaken hz
  have hplus : Tendsto (fun t : ℝ => x + t • v) (𝓝[>] 0) (𝓝 x) := by
    have hc : Continuous (fun t : ℝ => x + t • v) := by fun_prop
    simpa using hc.continuousWithinAt (x := 0) (s := Ioi 0) |>.tendsto
  have hminus : Tendsto (fun t : ℝ => x + (-t) • v) (𝓝[>] 0) (𝓝 x) := by
    have hc : Continuous (fun t : ℝ => x + (-t) • v) := by fun_prop
    simpa using hc.continuousWithinAt (x := 0) (s := Ioi 0) |>.tendsto
  obtain ⟨t,ht,⟨h₁,h₂⟩,h₃,h₄⟩ := ((eventually_mem_set.mpr self_mem_nhdsWithin).and
    ((hplus.eventually hnear).and (hminus.eventually hnear))).exists
  have hmid := h.2 h₁ h₃ (show (0:ℝ) ≤ 1/2 by norm_num)
    (show (0:ℝ) ≤ 1/2 by norm_num) (by norm_num)
  have he : (1/2:ℝ) • (x + t • v) + (1/2:ℝ) • (x + (-t) • v) = x := by module
  rw [he, M.increment v t hcell h₂, M.increment v (-t) hcell h₄,
    smul_eq_mul, smul_eq_mul] at hmid
  exact nonneg_of_mul_nonneg_right (show 0 ≤ t^2 * M.hessian m v by linarith)
    (sq_pos_of_pos (show 0 < t from ht))

/-- On a common cell the old tangent is a lower bound. The reverse estimate
proves that the slope in the direction of travel cannot decrease. -/
lemma advance {Y : Set E} (hp : M.passes Y) {m : ι → Mode} (hm : M.reachable Y m)
    (x v : E) {t : ℝ} (ht : 0 < t) (hx : x ∈ M.cell m) (hy : x + t • v ∈ M.cell m) :
    M.marginal x + t * M.slope x v ≤ M.marginal (x + t • v) ∧
    M.slope x v ≤ M.slope (x + t • v) v := by
  have hf := M.increment v t hx hy
  have hback : x + t • v + (-t) • v = x := by module
  have hr := M.increment v (-t) hy (hback.symm ▸ hx : x + t • v + (-t) • v ∈ M.cell m)
  rw [hback] at hr
  have hh := mul_nonneg (sq_nonneg t) (hp m hm v)
  refine ⟨by linarith, ?_⟩
  apply le_of_mul_le_mul_left _ ht
  linarith

/-- Continuous induction along the segment. At each parameter, any sufficiently
close future point lies in a reachable cell also containing the current point.
The two closed inequalities survive passage to the limit at any junction. -/
theorem support [BaireSpace E] {Y : Set E} (hY : Convex ℝ Y)
    (hfull : (interior Y).Nonempty) (hp : M.passes Y) {x y : E} (hx : x ∈ Y) (hy : y ∈ Y) :
    M.marginal x + M.slope x (y-x) ≤ M.marginal y := by
  let v := y - x
  let z (t : ℝ) := x + t • v
  have hz : Continuous z := by unfold z; fun_prop
  have hYz (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) : z t ∈ Y := by
    have he : z t = (1-t) • x + t • y := by unfold z v; module
    rw [he]
    exact hY hx hy (sub_nonneg.mpr ht.2) ht.1 (by ring)
  let P := {t : ℝ | M.marginal x + t * M.slope x v ≤ M.marginal (z t) ∧
    M.slope x v ≤ M.slope (z t) v}
  have hclosed : IsClosed P :=
    (isClosed_le (by fun_prop) (M.continuous_marginal.comp hz)).inter
      (isClosed_le continuous_const ((M.continuous_slope v).comp hz))
  have h0 : (0:ℝ) ∈ P := by simp [P,z]
  have hstep : ∀ t ∈ P ∩ Ico (0:ℝ) 1, P ∈ 𝓝[>] t := by
    rintro t ⟨⟨hval,hslope⟩,hlo,hhi⟩
    have hnear := (hz.continuousAt (x := t)).eventually (M.nearby (z t))
    filter_upwards [self_mem_nhdsWithin, Icc_mem_nhdsGT hhi,
      eventually_nhdsWithin_of_eventually_nhds hnear] with u hu hub hclose
    obtain ⟨m,hm,hum⟩ := M.covered hY hfull (hYz u ⟨hlo.trans hub.1,hub.2⟩)
    have he : z t + (u-t) • v = z u := by unfold z; module
    have ht : 0 < u-t := sub_pos.mpr hu
    have h := M.advance hp hm (z t) v ht (hclose m hum) (by rw [he]; exact hum)
    rw [he] at h
    exact ⟨by linarith [h.1, mul_le_mul_of_nonneg_left hslope ht.le], hslope.trans h.2⟩
  have h1 : (1:ℝ) ∈ P :=
    (hclosed.inter isClosed_Icc).Icc_subset_of_forall_mem_nhdsWithin h0 hstep
      (right_mem_Icc.mpr zero_le_one)
  simpa [z,v] using h1.1

lemma slope_smul (x v : E) (t : ℝ) : M.slope x (t • v) = t * M.slope x v := by
  have e : ∑ i, (M.q i).opt x * (t * (M.q i).b v) =
      t * ∑ i, (M.q i).opt x * (M.q i).b v := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => by ring
  simp only [slope, map_smul, smul_apply, smul_eq_mul, e]
  ring

/-- Exact convexity criterion for the marginal on the continuous shared domain.
No Hessian is tested at a sign pattern that is reachable only on a boundary. -/
theorem convexOn_iff [BaireSpace E] {Y : Set E} (hY : Convex ℝ Y)
    (hfull : (interior Y).Nonempty) : ConvexOn ℝ Y M.marginal ↔ M.passes Y := by
  refine ⟨M.passes_of_convex, fun hp => ⟨hY, ?_⟩⟩
  intro x hx y hy a b ha hb hab
  let z := a • x + b • y
  have hz : z ∈ Y := hY hx hy ha hb hab
  have hx' := M.support hY hfull hp hz hx
  have hy' := M.support hY hfull hp hz hy
  have ea : a = 1 - b := by linarith
  have ex : x - z = (-b) • (y - x) := by unfold z; rw [ea]; module
  have ey : y - z = a • (y - x) := by unfold z; rw [ea]; module
  rw [ex, M.slope_smul] at hx'
  rw [ey, M.slope_smul] at hy'
  change M.marginal z ≤ a * M.marginal x + b * M.marginal y
  linarith only [mul_le_mul_of_nonneg_left hx' ha, mul_le_mul_of_nonneg_left hy' hb,
    congrArg (fun t => t * M.marginal z) hab]

/-! ## A rotated-cone lift for the convex case

The constraints below expand each quadratic about one point of its cell. All terms
in `slope` at that point are fixed linear functions of the displacement.
-/

/-- Homogenized inequalities for one private term. -/
def scaled (q : Term E) (w : ℝ) (z : E) (m : Mode) : Prop :=
  let r := (q.b z - w * q.a) / q.d
  match m with
  | .low => r ≤ w * q.lo
  | .free => w * q.lo ≤ r ∧ r ≤ w * q.hi
  | .high => w * q.hi ≤ r

omit [Fintype ι] in
lemma scaled_smul (q : Term E) {w : ℝ} (hw : 0 < w) (x : E) (m : Mode) :
    scaled q w (w • x) m ↔ q.weak x m := by
  have e : (q.b (w • x) - w * q.a) / q.d = w * q.raw x := by
    rw [map_smul, smul_eq_mul, ← mul_sub, mul_div_assoc, Term.raw]
  cases m <;> simp only [scaled, e, Term.weak, mul_le_mul_iff_right₀ hw]

/-- One copy of the shared rows and a Hessian factorization are used for
each reachable cell. Padding the factorization by zero weights is harmless. -/
structure Piece (M : Model ι E) (Y : Set E) (m : ι → Mode) where
  center : E
  inDomain : center ∈ Y
  inCell : center ∈ M.cell m
  coef : Fin (Module.finrank ℝ E) → ℝ
  axis : Fin (Module.finrank ℝ E) → E →ₗ[ℝ] ℝ
  nonneg : ∀ i, 0 ≤ coef i
  factor : ∀ v, M.hessian m v = ∑ i, coef i * (axis i v)^2

/-- Produce all coefficients of a cell expansion, using mathlib's diagonalization
theorem for real quadratic forms. No matrix factor is assumed in the input. -/
theorem piece_exists [FiniteDimensional ℝ E] {Y : Set E} (hp : M.passes Y)
    {m : ι → Mode} (hm : M.reachable Y m) : Nonempty (M.Piece Y m) := by
  let _ : Invertible (2:ℝ) := invertibleOfNonzero (by norm_num)
  let Q : QuadraticForm ℝ E := LinearMap.BilinMap.toQuadraticMap M.R.toLinearMap₁₂ -
    ∑ i, (if m i = .free then (M.q i).d⁻¹ else (0:ℝ)) •
       QuadraticMap.linMulLin (M.q i).b.toLinearMap (M.q i).b.toLinearMap
  have hQ (v : E) : Q v = M.hessian m v := by
    simp only [Q, sub_apply, sum_apply, smul_apply, smul_eq_mul, hessian]
    refine congrArg (fun r => M.R v v - r) (Finset.sum_congr rfl fun i _ => ?_)
    simp only [Term.loss, QuadraticMap.linMulLin_apply, ContinuousLinearMap.coe_coe]
    split <;> ring
  obtain ⟨b,hb⟩ := LinearMap.BilinForm.exists_orthogonal_basis (B := Q.associated)
    (QuadraticForm.associated_isSymm ℝ Q)
  let e := Q.isometryEquivWeightedSumSquares b hb
  have hn (i) : 0 ≤ Q (b i) := (hQ (b i)).symm ▸ hp m hm (b i)
  obtain ⟨x,hx,hxm⟩ := hm
  refine ⟨⟨x, interior_subset hx, fun i => (M.q i).weaken (hxm i), fun i => Q (b i),
    fun i => (LinearMap.proj i).comp e.toLinearEquiv.toLinearMap, hn, ?_⟩⟩
  intro v
  rw [← hQ, ← e.map_app v, QuadraticMap.weightedSumSquares_apply]
  simp only [sq, smul_eq_mul]
  rfl

variable {κ : Type*}

/-- A finite system of shared affine rows after passing to chart coordinates. -/
structure Rows (κ E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  lhs : κ → E →ₗ[ℝ] ℝ
  rhs : κ → ℝ

def Rows.domain (A : Rows κ E) : Set E := {x | ∀ i, A.lhs i x ≤ A.rhs i}

omit [Fintype ι] in
lemma Rows.convex (A : Rows κ E) : Convex ℝ A.domain := by
  intro x hx y hy a b ha hb hab i
  rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
  have he : a * A.rhs i + b * A.rhs i = A.rhs i := by rw [← add_mul, hab, one_mul]
  exact (add_le_add (mul_le_mul_of_nonneg_left (hx i) ha)
    (mul_le_mul_of_nonneg_left (hy i) hb)).trans he.le

omit [Fintype ι] in
/-- Boundedness rules out every nonzero recession direction. -/
lemma Rows.noRay (A : Rows κ E) (hb : Bornology.IsBounded A.domain)
    {x : E} (hx : x ∈ A.domain) {z : E} (hz : ∀ i, A.lhs i z ≤ 0) : z = 0 := by
  by_contra hn
  have hzn := norm_pos_iff.mpr hn
  let t := (Metric.diam A.domain + 1) / ‖z‖
  have ht : 0 ≤ t := div_nonneg (by linarith [Metric.diam_nonneg (s := A.domain)]) hzn.le
  have htmem : x + t • z ∈ A.domain := by
    intro i
    rw [map_add, map_smul, smul_eq_mul]
    exact (add_le_of_nonpos_right (mul_nonpos_of_nonneg_of_nonpos ht (hz i))).trans (hx i)
  have he := Metric.dist_le_diam_of_mem hb hx htmem
  rw [dist_self_add_right, norm_smul, Real.norm_eq_abs, abs_of_nonneg ht,
    show t * ‖z‖ = _ from div_mul_cancel₀ _ hzn.ne'] at he
  linarith

namespace Piece

variable {M : Model ι E} {A : Rows κ E} {m : ι → Mode}

/-- The lifted constraints for one cell. Each square occurs in a rotated second-order
cone inequality. The remaining inequalities are linear in the variables. -/
def lift (P : M.Piece A.domain m) (w : ℝ) (z : E) (θ : ℝ) : Prop :=
  0 ≤ w ∧ (∀ i, A.lhs i z ≤ w * A.rhs i) ∧
  (∀ i, scaled (M.q i) w z (m i)) ∧
  ∃ u : Fin (Module.finrank ℝ E) → ℝ,
    (∀ i, 0 ≤ u i) ∧ (∀ i, (P.axis i (z - w • P.center))^2 ≤ 2*w*u i) ∧
    w * M.marginal P.center + M.slope P.center (z - w • P.center) +
      ∑ i, P.coef i * u i ≤ θ

lemma expand (P : M.Piece A.domain m) {x : E} (hx : x ∈ M.cell m) :
    M.marginal x = M.marginal P.center + M.slope P.center (x - P.center) +
      (∑ i, P.coef i * (P.axis i (x - P.center)) ^ 2) / 2 := by
  have e : P.center + (1:ℝ) • (x - P.center) = x := by module
  have h := M.increment (x - P.center) 1 P.inCell (by rw [e]; exact hx)
  rw [e, P.factor] at h
  simpa using h

lemma upper (P : M.Piece A.domain m) {w : ℝ} {x : E} {θ : ℝ} (hw : 0 ≤ w)
    (hx : x ∈ A.domain) (hm : x ∈ M.cell m) (he : w * M.marginal x ≤ θ) :
    P.lift w (w • x) θ := by
  refine ⟨hw, fun i => ?_, fun i => ?_,
      fun i => w * (P.axis i (x - P.center)) ^ 2 / 2, ?_, ?_, ?_⟩
  · rw [map_smul, smul_eq_mul]
    exact mul_le_mul_of_nonneg_left (hx i) hw
  · rcases hw.eq_or_lt with rfl | h
    · cases m i <;> simp [scaled]
    exact (scaled_smul _ h _ _).mpr (hm i)
  · intro i
    exact div_nonneg (mul_nonneg hw (sq_nonneg _)) (by norm_num)
  · intro i
    rw [← smul_sub, map_smul, smul_eq_mul]
    exact le_of_eq (by ring)
  · rw [← smul_sub, M.slope_smul]
    rw [P.expand hm] at he
    refine le_trans ?_ he
    rw [mul_add, mul_add, ← mul_div_assoc, Finset.mul_sum, Finset.sum_div]
    exact add_le_add le_rfl (Finset.sum_le_sum fun i _ => le_of_eq (by ring))

lemma lower (P : M.Piece A.domain m) (hb : Bornology.IsBounded A.domain)
    {w : ℝ} {z : E} {θ : ℝ} (h : P.lift w z θ) :
    ∃ x ∈ A.domain, x ∈ M.cell m ∧ z = w • x ∧ w * M.marginal x ≤ θ := by
  obtain ⟨hw,rows,hs,u,hu,hcone,hh⟩ := h
  rcases hw.eq_or_lt with rfl | hw
  · have hz := A.noRay hb P.inDomain (z := z) (by simpa using rows)
    have hn := Finset.sum_nonneg (s := Finset.univ)
      (fun i _ => mul_nonneg (P.nonneg i) (hu i))
    refine ⟨P.center,P.inDomain,P.inCell,by simp [hz],?_⟩
    simpa using hn.trans (show ∑ i, P.coef i * u i ≤ θ by simpa [hz, slope] using hh)
  let x := w⁻¹ • z
  have hz : z = w • x := (smul_inv_smul₀ hw.ne' z).symm
  rw [hz] at rows hs hcone hh
  have hcell : x ∈ M.cell m := fun i => (scaled_smul _ hw _ _).mp (hs i)
  refine ⟨x,?_,hcell,hz,?_⟩
  · intro i
    apply le_of_mul_le_mul_left _ hw
    simpa only [map_smul, smul_eq_mul] using rows i
  · rw [← smul_sub, M.slope_smul] at hh
    rw [P.expand hcell, mul_add, mul_add, ← mul_div_assoc, Finset.mul_sum, Finset.sum_div]
    refine le_trans (add_le_add le_rfl (Finset.sum_le_sum fun i _ => ?_)) hh
    have hc := hcone i
    rw [← smul_sub, map_smul, smul_eq_mul] at hc
    have hsq : w * (P.axis i (x - P.center)) ^ 2 / 2 ≤ u i := by
      apply le_of_mul_le_mul_left _ hw
      linarith
    exact (le_of_eq (by ring : w * (P.coef i * (P.axis i (x - P.center))^2) / 2 =
       P.coef i * (w * (P.axis i (x - P.center))^2 / 2))).trans
      (mul_le_mul_of_nonneg_left hsq (P.nonneg i))

end Piece

open scoped Classical

abbrev Patterns (Y : Set E) := {m // M.reachable Y m}

/-- A single weight, shared-variable copy, and height per reachable pattern.
All auxiliary variables are real-valued. -/
def conicEpigraph (A : Rows κ E) (P : ∀ m : M.Patterns A.domain, M.Piece A.domain m.val)
    (y : E) (θ : ℝ) : Prop :=
  ∃ (w : M.Patterns A.domain → ℝ) (z : M.Patterns A.domain → E)
    (h : M.Patterns A.domain → ℝ),
      (∀ i, (P i).lift (w i) (z i) (h i)) ∧ (∑ i, w i) = 1 ∧
      (∑ i, z i) = y ∧ (∑ i, h i) ≤ θ

/-- Every family of valid cell factorizations gives exactly the same projection. -/
theorem projection [BaireSpace E] (A : Rows κ E) (hb : Bornology.IsBounded A.domain)
    (hfull : (interior A.domain).Nonempty) (hp : M.passes A.domain)
    (P : ∀ m : M.Patterns A.domain, M.Piece A.domain m.val) (y : E) (θ : ℝ) :
    M.conicEpigraph A P y θ ↔ y ∈ A.domain ∧ M.marginal y ≤ θ := by
  constructor
  · rintro ⟨w,z,h,hlift,hw,hz,hh⟩
    choose x hx _ hz' hh' using fun i => (P i).lower hb (hlift i)
    have hw' : ∀ i ∈ Finset.univ, 0 ≤ w i := fun i _ => (hlift i).1
    have hmem : ∀ i ∈ Finset.univ, x i ∈ A.domain := fun i _ => hx i
    have hy : (∑ i, w i • x i) = y := by simpa only [hz'] using hz
    rw [← hy]
    refine ⟨A.convex.sum_mem hw' hw hmem, ?_⟩
    have cv := (M.convexOn_iff A.convex hfull).mpr hp
    exact (cv.map_sum_le hw' hw hmem).trans
      ((Finset.sum_le_sum fun i _ => hh' i).trans hh)
  · rintro ⟨hy,ht⟩
    obtain ⟨m,hm,hcell⟩ := M.covered A.convex hfull hy
    let j : M.Patterns A.domain := ⟨m,hm⟩
    refine ⟨fun i => if i = j then 1 else 0, fun i => if i = j then y else 0,
      fun i => if i = j then M.marginal y else 0, ?_, by simp, by simp, by simpa⟩
    intro i
    by_cases e : i = j
    · subst i
      simpa using (P j).upper (w := 1) zero_le_one hy hcell
        (show 1 * M.marginal y ≤ M.marginal y by simp)
    · simpa [e] using (P i).upper (w := 0) le_rfl (P i).inDomain (P i).inCell
        (show 0 * M.marginal (P i).center ≤ 0 by simp)

/-- On a bounded full-dimensional chart, the reachable Hessian test supplies
a conic formulation whose projection is exact, even after adding arbitrary
restrictions on the shared variables. In particular these may impose integrality. -/
theorem conic_reformulation [BaireSpace E] [FiniteDimensional ℝ E] (A : Rows κ E)
    (hb : Bornology.IsBounded A.domain) (hfull : (interior A.domain).Nonempty)
    (hp : M.passes A.domain) :
    ∃ P : ∀ m : M.Patterns A.domain, M.Piece A.domain m.val,
      ∀ (restrictions : Set E) (y : E) (θ : ℝ),
        (y ∈ restrictions ∧ M.conicEpigraph A P y θ) ↔
        (y ∈ restrictions ∧ y ∈ A.domain ∧ ∃ u : ι → ℝ,
          (∀ i, u i ∈ Icc (M.q i).lo (M.q i).hi) ∧ M.objective y u ≤ θ) := by
  refine ⟨fun m => Classical.choice (M.piece_exists hp m.property), ?_⟩
  intro restrictions y θ
  rw [M.projection A hb hfull hp]
  obtain ⟨ho,he,hmin⟩ := M.recover y
  constructor
  · rintro ⟨h,hY,ht⟩
    exact ⟨h,hY,_,ho,he.le.trans ht⟩
  · rintro ⟨h,hY,u,hu,ht⟩
    exact ⟨h,hY,(hmin u hu).1.trans ht⟩

end Model

end Minlp.ReachableCurvature
