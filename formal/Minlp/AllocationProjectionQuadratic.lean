module

public import Minlp.AllocationProjection
public import Mathlib.Topology.Order.IntermediateValue

@[expose] public section

/-!
# Quadratic allocation at fixed openings

See Supplement A, allocation-projection. The finite price at full saturation,
the reciprocal formula and the witness all allow repeated opening labels.
-/

noncomputable section
namespace Minlp.AllocationProjection
open Finset

/-- Truncated response of an arc at a weighted price. -/
def response (u q r : ℝ) := min u (max 0 (r / (2*q)))

private theorem response_box {u : ℝ} (hu : 0 ≤ u) (q r : ℝ) :
    response u q r ∈ Set.Icc 0 u :=
  ⟨le_min hu (le_max_left _ _),min_le_left _ _⟩

/-- The scalar optimality gap dominates a square, even at a cap. -/
theorem response_gap {u q r x : ℝ} (hq : 0 < q) (hx : x ∈ Set.Icc 0 u) :
    q * (x - response u q r)^2 ≤
      (r * response u q r - q * response u q r ^ 2) - (r * x - q*x^2) := by
  have h : 0 < 2*q := by positivity
  unfold response
  rcases le_total u (max 0 (r / (2*q))) with hu|hu
  · rw [min_eq_left hu]
    rcases le_max_iff.mp hu with h₀|h₀
    · rw [show x = u by linarith only [hx.1,hx.2,h₀]]
      simp
    linarith only [mul_nonneg (sub_nonneg.mpr ((le_div_iff₀ h).mp h₀))
      (sub_nonneg.mpr hx.2)]
  rw [min_eq_right hu]
  rcases le_total (r / (2*q)) 0 with hr|hr
  · rw [max_eq_left hr]
    linarith only [mul_le_mul_of_nonneg_right ((div_le_iff₀ h).mp hr) hx.1]
  rw [max_eq_right hr]
  apply le_of_eq
  field_simp
  ring

theorem conjugate_response {u q : ℝ} (hu : 0 ≤ u) (hq : 0 < q) (r : ℝ) :
    conjugate 0 u (fun x => q*x^2) r =
      r * response u q r - q * response u q r ^ 2 := by
  apply IsGreatest.csSup_eq
  refine ⟨⟨response u q r,response_box hu q r,rfl⟩,?_⟩
  rintro _ ⟨x,hx,rfl⟩
  exact sub_nonneg.mp ((mul_nonneg hq.le (sq_nonneg _)).trans (response_gap hq hx))

theorem conjugate_quadratic {u q : ℝ} (hu : 0 ≤ u) (hq : 0 < q) (r : ℝ) :
    conjugate 0 u (fun x => q*x^2) r =
      if r ≤ 0 then 0 else if r ≤ 2*q*u then r^2 / (4*q) else r*u - q*u^2 := by
  rw [conjugate_response hu hq]
  have h : 0 < 2*q := by positivity
  unfold response
  split
  next hr => rw [max_eq_left (div_nonpos_of_nonpos_of_nonneg hr h.le), min_eq_right hu]; ring
  next hr =>
    rw [max_eq_right (div_nonneg (le_of_not_ge hr) h.le)]
    split
    next ht =>
      rw [min_eq_right ((div_le_iff₀ h).mpr (by linarith only [ht]))]
      field_simp
      ring
    next ht =>
      rw [min_eq_left ((le_div_iff₀ h).mpr (by linarith only [ht]))]

structure Quads (I : Type*) where
  a : I → ℝ
  u : I → ℝ
  q : I → ℝ
  z : I → ℝ
  ha : ∀ i, 0 < a i
  hu : ∀ i, 0 ≤ u i
  hq : ∀ i, 0 < q i
  hz : ∀ i, 0 ≤ z i

namespace Quads
variable {I : Type*} [Fintype I] (Q : Quads I)

/-- Per-unit variables y give physical flows zᵢyᵢ. -/
def supply (y : I → ℝ) := ∑ i, Q.z i * (Q.a i * y i)
def value (y : I → ℝ) := ∑ i, Q.z i * (Q.q i * y i ^ 2)
def alloc (p : ℝ) (i : I) := response (Q.u i) (Q.q i) (p * Q.a i)
def feasible (d : ℝ) (y : I → ℝ) := y ∈ Set.Icc 0 Q.u ∧ Q.supply y = d
def dual (d p : ℝ) :=
  p*d - ∑ i, Q.z i * conjugate 0 (Q.u i) (fun x => Q.q i*x^2) (p * Q.a i)

theorem capacity {d : ℝ} {y : I → ℝ} (hy : Q.feasible d y) : d ≤ Q.supply Q.u := by
  rw [← hy.2]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (hy.1.2 i) (Q.ha i).le) (Q.hz i)

omit [Fintype I] in
theorem alloc_box (p : ℝ) : Q.alloc p ∈ Set.Icc 0 Q.u :=
  ⟨fun i => (response_box (Q.hu i) _ _).1, fun i => (response_box (Q.hu i) _ _).2⟩

/-- The sum of all nonnegative breakpoints is a finite endpoint.
It also works for zero masses, zero caps, and the empty product. -/
theorem water_fill {d : ℝ} (hd : 0 ≤ d) (hd' : d ≤ Q.supply Q.u) :
    ∃ p : ℝ, 0 ≤ p ∧ Q.feasible d (Q.alloc p) := by
  let b (i : I) := 2*Q.q i*Q.u i/Q.a i
  let B := ∑ i, b i
  have hb (i : I) : 0 ≤ b i :=
    div_nonneg (mul_nonneg (mul_nonneg (by norm_num) (Q.hq i).le) (Q.hu i)) (Q.ha i).le
  have hl : Q.alloc 0 = 0 := by
    ext i
    simp [alloc,response,min_eq_right (Q.hu i)]
  have hu : Q.alloc B = Q.u := by
    ext i
    have hi : b i ≤ B := single_le_sum (f := b) (fun j _ => hb j) (mem_univ i)
    unfold alloc response
    apply min_eq_left
    refine le_max_of_le_right ((le_div_iff₀ (mul_pos two_pos (Q.hq i))).mpr ?_)
    linarith only [(div_le_iff₀ (Q.ha i)).mp hi]
  have hc : Continuous (fun p => Q.supply (Q.alloc p)) := by
    unfold supply alloc response
    fun_prop
  have h0 : 0 ≤ B := sum_nonneg fun i _ => hb i
  have he : d ∈ Set.Icc (Q.supply (Q.alloc 0)) (Q.supply (Q.alloc B)) := by
    rw [hl,hu]
    exact ⟨by simpa [supply] using hd,hd'⟩
  obtain ⟨p,hp,hx⟩ := intermediate_value_Icc h0 hc.continuousOn he
  exact ⟨p,hp.1,Q.alloc_box p,hx⟩

/-- Exact decomposition of the price gap into nonnegative arc gaps. -/
theorem gap {d : ℝ} {y : I → ℝ} (hy : Q.feasible d y) (p : ℝ) :
    Q.value y - Q.dual d p = ∑ i, Q.z i *
      ((p * Q.a i * Q.alloc p i - Q.q i * Q.alloc p i ^ 2) -
        (p * Q.a i * y i - Q.q i * y i ^ 2)) := by
  unfold dual value
  rw [← hy.2, supply, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [conjugate_response (Q.hu i) (Q.hq i)]
  unfold alloc
  ring

/-- In particular the fixed-price lower bound is valid without finding a root. -/
theorem gap_bound {d : ℝ} {y : I → ℝ} (hy : Q.feasible d y) (p : ℝ) :
    (∑ i, Q.z i * (Q.q i * (y i - Q.alloc p i)^2)) ≤ Q.value y - Q.dual d p := by
  rw [Q.gap hy]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
    (response_gap (Q.hq i) ⟨hy.1.1 i,hy.1.2 i⟩) (Q.hz i)

theorem dual_bound {d : ℝ} {y : I → ℝ} (hy : Q.feasible d y) (p : ℝ) :
    Q.dual d p ≤ Q.value y :=
  sub_nonneg.mp ((sum_nonneg fun i _ =>
    mul_nonneg (Q.hz i) (mul_nonneg (Q.hq i).le (sq_nonneg _))).trans (Q.gap_bound hy p))

/-- Every balancing price is optimal. Equality uniquely determines the
physical flows, including at closed arcs. -/
theorem water_fill_optimum {d p : ℝ} (hp : Q.feasible d (Q.alloc p)) :
    Q.dual d p = Q.value (Q.alloc p) ∧
    (∀ r, Q.dual d r ≤ Q.dual d p) ∧
    (∀ y, Q.feasible d y → Q.value (Q.alloc p) ≤ Q.value y) ∧
    ∀ y, Q.feasible d y → Q.value y ≤ Q.value (Q.alloc p) →
      ∀ i, Q.z i * y i = Q.z i * Q.alloc p i := by
  have he : Q.dual d p = Q.value (Q.alloc p) := by
    have hg := Q.gap hp p
    simp only [sub_self, mul_zero, sum_const_zero] at hg
    exact (sub_eq_zero.mp hg).symm
  refine ⟨he, fun r => he.symm ▸ Q.dual_bound hp r, fun y hy => he ▸ Q.dual_bound hy p, ?_⟩
  intro y hy hv i
  have hs := single_le_sum (f := fun j => Q.z j * (Q.q j * (y j - Q.alloc p j)^2))
    (fun j _ => mul_nonneg (Q.hz j) (mul_nonneg (Q.hq j).le (sq_nonneg _))) (mem_univ i)
  have hl := hs.trans (Q.gap_bound hy p)
  rw [he] at hl
  rcases (Q.hz i).eq_or_lt with hc|hc
  · simp [← hc]
  by_contra! h
  have hn : y i ≠ Q.alloc p i := fun hh => h (congrArg _ hh)
  exact (mul_pos hc (mul_pos (Q.hq i) (sq_pos_of_ne_zero (sub_ne_zero.mpr hn)))).not_ge
    (hl.trans (sub_nonpos.mpr hv))

/-- The uncapped reciprocal relaxation. -/
def weight (i : I) := Q.a i ^ 2 / Q.q i
def denom := ∑ i, Q.z i * Q.weight i
def share (d : ℝ) (i : I) := d * Q.a i / (Q.q i * Q.denom)

theorem share_supply (d : ℝ) (hs : 0 < Q.denom) : Q.supply (Q.share d) = d := by
  calc
    _ = (d / Q.denom) * Q.denom := by
      conv_rhs => rhs; unfold denom
      rw [mul_sum]
      refine sum_congr rfl fun i _ => ?_
      unfold share weight
      have hq := Q.hq i
      field_simp
    _ = _ := div_mul_cancel₀ _ hs.ne'

theorem share_value (d : ℝ) (hs : 0 < Q.denom) :
    Q.value (Q.share d) = d^2 / Q.denom := by
  calc
    _ = (d / Q.denom) * Q.supply (Q.share d) := by
      rw [supply, mul_sum]
      refine sum_congr rfl fun i _ => ?_
      unfold share
      have hq := Q.hq i
      field_simp
    _ = _ := by rw [Q.share_supply _ hs,div_mul_eq_mul_div,sq]

/-- The difference between a feasible allocation and the uncapped optimum
is a weighted sum of squares. This statement needs only the balance. -/
theorem reciprocal_gap {d : ℝ} (hs : 0 < Q.denom) {y : I → ℝ} (hy : Q.supply y = d) :
    Q.value y - d^2 / Q.denom = ∑ i, Q.z i * (Q.q i * (y i - Q.share d i)^2) := by
  have haux : Q.value y - Q.value (Q.share d) -
      2*(d/Q.denom)*(Q.supply y - Q.supply (Q.share d)) =
      ∑ i, Q.z i * (Q.q i * (y i - Q.share d i)^2) := by
    unfold value supply
    rw [← sum_sub_distrib, ← sum_sub_distrib, mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    unfold share
    have hq := Q.hq i
    field_simp
    ring
  simpa only [hy,Q.share_value d hs,Q.share_supply d hs, sub_self, mul_zero,sub_zero] using haux

theorem reciprocal_bound {d : ℝ} (hs : 0 < Q.denom) {y : I → ℝ} (hy : Q.supply y = d) :
    d^2 / Q.denom ≤ Q.value y := by
  rw [← sub_nonneg, Q.reciprocal_gap hs hy]
  exact sum_nonneg fun i _ => mul_nonneg (Q.hz i) (mul_nonneg (Q.hq i).le (sq_nonneg _))

/-- Physical variables of a private block. -/
def source (d : ℝ) (x : I → ℝ) :=
  (∀ i, 0 ≤ x i ∧ x i ≤ Q.u i * Q.z i) ∧ ∑ i, Q.a i * x i = d

def binary := ∀ i, Q.z i = 0 ∨ Q.z i = 1
def flow (y : I → ℝ) (i : I) := Q.z i * y i
def cost (x : I → ℝ) := ∑ i, Q.q i * x i ^ 2
def optimum (d : ℝ) := sInf (Q.cost '' {x | Q.source d x})

theorem physical (hb : Q.binary) {y : I → ℝ} :
    Q.cost (Q.flow y) = Q.value y := by
  unfold cost flow value
  refine sum_congr rfl fun i _ => ?_
  rcases hb i with h|h <;> simp [h]

theorem realize {d : ℝ} {y : I → ℝ} (hy : Q.feasible d y) : Q.source d (Q.flow y) := by
  constructor
  · intro i
    exact ⟨mul_nonneg (Q.hz i) (hy.1.1 i),
      (mul_le_mul_of_nonneg_left (hy.1.2 i) (Q.hz i)).trans_eq (mul_comm _ _)⟩
  · rw [← hy.2]
    exact sum_congr rfl fun i _ => mul_left_comm _ _ _

theorem normalize (hb : Q.binary) {d : ℝ} {x : I → ℝ} (hx : Q.source d x) :
    Q.feasible d x ∧ Q.flow x = x := by
  have h (i : I) (hi : Q.z i = 0) : x i = 0 :=
    (by simpa [hi] using (hx.1 i).2 : x i ≤ 0).antisymm (hx.1 i).1
  have hf : Q.flow x = x := by
    ext i
    rcases hb i with hi|hi
    · simp [flow,hi,h i hi]
    · simp [flow,hi]
  refine ⟨⟨⟨fun i => (hx.1 i).1, ?_⟩,?_⟩,hf⟩
  · intro i
    rcases hb i with hi|hi
    · rw [h i hi]
      exact Q.hu i
    simpa [hi] using (hx.1 i).2
  · conv_rhs => rw [← hx.2, ← hf]
    exact sum_congr rfl fun i _ => mul_left_comm _ _ _

theorem cost_le {d : ℝ} {x : I → ℝ} (hx : Q.source d x) :
    Q.optimum d ≤ Q.cost x := by
  refine csInf_le ⟨0,?_⟩ ⟨x,hx,rfl⟩
  rintro _ ⟨y,_,rfl⟩
  exact sum_nonneg fun i _ => mul_nonneg (Q.hq i).le (sq_nonneg _)

/-- Exact feasible caps, price attainment and uniqueness in physical variables. -/
theorem fixed_optimum (hb : Q.binary) {d : ℝ} (hd : 0 ≤ d) (hc : d ≤ Q.supply Q.u) :
    ∃ p : ℝ, 0 ≤ p ∧ Q.source d (Q.flow (Q.alloc p)) ∧
      Q.cost (Q.flow (Q.alloc p)) = Q.optimum d ∧ Q.dual d p = Q.optimum d ∧
      ∀ x, Q.source d x → Q.cost x ≤ Q.optimum d → x = Q.flow (Q.alloc p) := by
  obtain ⟨p,h₀,hp⟩ := Q.water_fill hd hc
  obtain ⟨he,_,hmin,huniq⟩ := Q.water_fill_optimum hp
  have hs := Q.realize hp
  have hval : Q.optimum d = Q.value (Q.alloc p) := by
    apply IsLeast.csInf_eq
    refine ⟨⟨_,hs,Q.physical hb⟩,?_⟩
    rintro _ ⟨x,hx,rfl⟩
    obtain ⟨hy,hf⟩ := Q.normalize hb hx
    rw [← hf,Q.physical hb]
    exact hmin x hy
  refine ⟨p,h₀,hs,(Q.physical hb).trans hval.symm,he.trans hval.symm,?_⟩
  intro x hx he'
  obtain ⟨hy,hf⟩ := Q.normalize hb hx
  rw [hval,← hf,Q.physical hb] at he'
  exact hf.symm.trans (funext (huniq x hy he'))

theorem denom_pos {d : ℝ} (hd : 0 < d) (hc : d ≤ Q.supply Q.u) : 0 < Q.denom := by
  have h : ∃ i, 0 < Q.z i := by
    by_contra! hn
    have hz : ∀ i, Q.z i = 0 := fun i => (hn i).antisymm (Q.hz i)
    simp [supply,hz] at hc
    exact hd.not_ge hc
  obtain ⟨i,hi⟩ := h
  exact sum_pos' (fun j _ => mul_nonneg (Q.hz j)
    (div_nonneg (sq_nonneg _) (Q.hq j).le))
    ⟨i,mem_univ i,mul_pos hi (div_pos (pow_pos (Q.ha i) _) (Q.hq i))⟩

/-- Every open arc can carry the whole demand. The formula for closed arcs
is harmless after multiplication by their zero opening. -/
theorem reciprocal_optimum (hb : Q.binary) {d : ℝ} (hd : 0 ≤ d) (hs : 0 < Q.denom)
    (hc : ∀ i, d ≤ Q.a i * Q.u i) :
    Q.source d (Q.flow (Q.share d)) ∧
    Q.cost (Q.flow (Q.share d)) = d^2 / Q.denom ∧ Q.optimum d = d^2 / Q.denom := by
  have hcost := (Q.physical hb).trans (Q.share_value d hs)
  have hsrc : Q.source d (Q.flow (Q.share d)) := by
    have hl (j : I) : 0 ≤ Q.flow (Q.share d) j :=
      mul_nonneg (Q.hz j) (div_nonneg (mul_nonneg hd (Q.ha j).le)
        (mul_pos (Q.hq j) hs).le)
    have he : (∑ i, Q.a i * Q.flow (Q.share d) i) = d :=
      (sum_congr rfl fun _ _ => mul_left_comm _ _ _).trans (Q.share_supply d hs)
    refine ⟨fun i => ⟨hl i,?_⟩,he⟩
    rcases hb i with hi|hi
    · simp [flow,hi]
    rw [hi,mul_one]
    apply le_of_mul_le_mul_left _ (Q.ha i)
    exact (single_le_sum (f := fun j => Q.a j * Q.flow (Q.share d) j)
      (fun j _ => mul_nonneg (Q.ha j).le (hl j)) (mem_univ i)).trans (he.le.trans (hc i))
  refine ⟨hsrc,hcost,IsLeast.csInf_eq ⟨⟨_,hsrc,hcost⟩,?_⟩⟩
  rintro _ ⟨x,hx,rfl⟩
  obtain ⟨hy,hf⟩ := Q.normalize hb hx
  rw [← hf,Q.physical hb]
  exact Q.reciprocal_bound hs hy.2

/-- The affine piece of the supply curve on one side of each breakpoint.
Ties may be assigned to either side. -/
theorem affine_piece [DecidableEq I] (S : Finset I) {p : ℝ} (hp : 0 ≤ p)
    (hs : ∀ i ∈ S, 2 * Q.q i * Q.u i ≤ p * Q.a i)
    (ht : ∀ i ∉ S, p * Q.a i ≤ 2 * Q.q i * Q.u i) :
    Q.supply (Q.alloc p) =
      (∑ i ∈ S, Q.z i * (Q.a i * Q.u i)) +
      p * ∑ i ∈ Sᶜ, Q.z i * Q.a i ^ 2 / (2 * Q.q i) := by
  unfold supply
  rw [← sum_add_sum_compl S, mul_sum]
  congr 1
  · refine sum_congr rfl fun i hi => ?_
    have hul : Q.u i ≤ p * Q.a i / (2*Q.q i) :=
      (le_div_iff₀ (mul_pos two_pos (Q.hq i))).mpr (by linarith only [hs i hi])
    rw [alloc,response,min_eq_left (le_max_of_le_right hul)]
  refine sum_congr rfl fun i hi => ?_
  have hq := mul_pos two_pos (Q.hq i)
  have huu : p * Q.a i / (2*Q.q i) ≤ Q.u i :=
    (div_le_iff₀ hq).mpr (by linarith only [ht i (mem_compl.mp hi)])
  rw [alloc,response,max_eq_right (div_nonneg (mul_nonneg hp (Q.ha i).le) hq.le),
    min_eq_right huu]
  ring

/-- On exact rational input one can choose a rational optimum price, even
on a flat segment where dividing by the slope would be invalid. -/
theorem rational_price (a u q z : I → ℚ)
    (ha : ∀ i, Q.a i = a i) (hu : ∀ i, Q.u i = u i)
    (hq : ∀ i, Q.q i = q i) (hz : ∀ i, Q.z i = z i)
    (d : ℚ) (hd : 0 ≤ (d : ℝ)) (hc : (d : ℝ) ≤ Q.supply Q.u) :
    ∃ p : ℚ, 0 ≤ (p : ℝ) ∧ Q.feasible d (Q.alloc p) := by
  classical
  obtain ⟨p,hp,hfeas⟩ := Q.water_fill hd hc
  let S := univ.filter fun i => 2 * Q.q i * Q.u i ≤ p * Q.a i
  have hs (i) (hi : i ∈ S) := (mem_filter.mp hi).2
  have ht (i) (hi : i ∉ S) : p * Q.a i ≤ 2 * Q.q i * Q.u i :=
    le_of_not_ge (fun h => hi (mem_filter.mpr ⟨mem_univ _,h⟩))
  let m := ∑ i ∈ S, z i * (a i * u i)
  let b := ∑ i ∈ Sᶜ, z i * a i ^ 2 / (2 * q i)
  have he : (d : ℝ) = (m : ℝ) + p * (b : ℝ) := by
    rw [← hfeas.2,Q.affine_piece S hp hs ht]
    simp [m,b,ha,hu,hq,hz,Rat.cast_sum]
  by_cases hn : (b : ℝ) = 0
  · obtain ⟨r,hr⟩ := exists_rat_gt p
    refine ⟨r,hp.trans hr.le,Q.alloc_box r,?_⟩
    have hz' (i) (hi : i ∉ S) : Q.z i = 0 := by
      have zero : ∑ i ∈ Sᶜ, Q.z i * Q.a i ^ 2 / (2 * Q.q i) = 0 := by
        simpa [b,ha,hq,hz,Rat.cast_sum] using hn
      have hi' := (sum_eq_zero_iff_of_nonneg fun j _ =>
        div_nonneg (mul_nonneg (Q.hz j) (sq_nonneg (Q.a j)))
          (mul_pos two_pos (Q.hq j)).le).mp zero i (mem_compl.mpr hi)
      rcases (Q.hz i).eq_or_lt with h|h
      · exact h.symm
      exact ((div_pos (mul_pos h (pow_pos (Q.ha i) 2))
        (mul_pos two_pos (Q.hq i))).ne' hi').elim
    rw [← hfeas.2]
    refine sum_congr rfl fun i _ => ?_
    by_cases hi : i ∈ S
    · have top (v : ℝ) (hv : p ≤ v) : Q.alloc v i = Q.u i := by
        refine min_eq_left (le_max_of_le_right ((le_div_iff₀ (mul_pos two_pos (Q.hq i))).mpr ?_))
        rw [mul_comm (Q.u i)]
        exact (hs i hi).trans (mul_le_mul_of_nonneg_right hv (Q.ha i).le)
      rw [top _ hr.le,top _ le_rfl]
    simp [hz' i hi]
  have hrat : (((d-m)/b : ℚ) : ℝ) = p := by
    push_cast
    rw [div_eq_iff hn]
    linarith only [he]
  exact ⟨(d-m)/b, by rw [hrat]; exact hp, by rw [hrat]; exact hfeas⟩

/-- On rational data an exact optimum of the capped block is represented
by rational physical flows. Both clipping and multiplication by the opening
commute with the embedding into the real model. -/
theorem rational_flows (a u q z : I → ℚ)
    (ha : ∀ i, Q.a i = a i) (hu : ∀ i, Q.u i = u i)
    (hq : ∀ i, Q.q i = q i) (hz : ∀ i, Q.z i = z i)
    (hb : Q.binary) (d : ℚ) (hd : 0 ≤ (d : ℝ)) (hc : (d : ℝ) ≤ Q.supply Q.u) :
    ∃ x : I → ℚ, Q.source d (fun i => x i) ∧ Q.cost (fun i => x i) = Q.optimum d := by
  obtain ⟨p,_,hp⟩ := Q.rational_price a u q z ha hu hq hz d hd hc
  let x (i : I) := z i * min (u i) (max 0 (p*a i/(2*q i)))
  have hx : (fun i => (x i : ℝ)) = Q.flow (Q.alloc p) := by
    ext i
    simp [x,flow,alloc,response,ha,hu,hq,hz]
  refine ⟨x,?_⟩
  rw [hx]
  refine ⟨Q.realize hp, le_antisymm ?_ (Q.cost_le (Q.realize hp))⟩
  rw [Q.physical hb]
  unfold optimum
  refine le_csInf ⟨_,_,Q.realize hp,rfl⟩ ?_
  rintro _ ⟨y,hy,rfl⟩
  obtain ⟨hf,he⟩ := Q.normalize hb hy
  rw [← he,Q.physical hb]
  exact (Q.water_fill_optimum hp).2.2.1 y hf

end Quads

/-- Independent customer blocks admit simultaneous optimal recovery. The
dependent index sets allow missing arcs. An arbitrary function of the opening
vector can supply the residual fee. -/
theorem fixed_master {J : Type*} [Fintype J] {E : J → Type*} [∀ j, Fintype (E j)]
    (Q : ∀ j, Quads (E j)) (d : J → ℝ) (hb : ∀ j, (Q j).binary) (hd : ∀ j, 0 ≤ d j)
    (fee t : ℝ) :
    (∃ x : ∀ j, E j → ℝ, (∀ j, (Q j).source (d j) (x j)) ∧
      fee + (∑ j, (Q j).cost (x j)) ≤ t) ↔
    (∀ j, d j ≤ (Q j).supply (Q j).u) ∧ fee + (∑ j, (Q j).optimum (d j)) ≤ t := by
  constructor
  · rintro ⟨x,hx,hc⟩
    exact ⟨fun j => (Q j).capacity ((Q j).normalize (hb j) (hx j)).1,
      le_trans (add_le_add_right (sum_le_sum fun j _ => (Q j).cost_le (hx j)) _) hc⟩
  rintro ⟨hc,ht⟩
  choose p _ hs he _ _ using fun j => (Q j).fixed_optimum (hb j) (hd j) (hc j)
  exact ⟨_,hs,by simpa only [he] using ht⟩

/-- The source and projected objectives have precisely the same attainable
upper bounds, including when opening restrictions leave no feasible vector. -/
theorem master {B J : Type*} [Fintype J] {E : J → Type*} [∀ j, Fintype (E j)]
    (Q : B → ∀ j, Quads (E j)) (d : J → ℝ) (Y : Set B) (fee : B → ℝ)
    (hb : ∀ b ∈ Y, ∀ j, (Q b j).binary) (hd : ∀ j, 0 ≤ d j) (t : ℝ) :
    (∃ b ∈ Y, ∃ x : ∀ j, E j → ℝ, (∀ j, (Q b j).source (d j) (x j)) ∧
      fee b + (∑ j, (Q b j).cost (x j)) ≤ t) ↔
    ∃ b ∈ Y, (∀ j, d j ≤ (Q b j).supply (Q b j).u) ∧
      fee b + (∑ j, (Q b j).optimum (d j)) ≤ t :=
  exists_congr fun b => and_congr_right fun hy => fixed_master (Q b) d (hb b hy) hd (fee b) t

/-- A private cone carrier is minimized at the normalized square. -/
theorem cone_carrier {z x h k c : ℝ} (hb : z = 0 ∨ z = 1) (hoff : z = 0 → x = 0)
    (hh : 0 < h) (hk : 0 < k) (hc : 0 < c) :
    IsLeast ((fun t => c*t) '' {t | 0 ≤ t ∧ h*x^2 ≤ k*t*z}) (c*h/k*x^2) := by
  refine ⟨⟨h*x^2/k,⟨by positivity,?_⟩,by field_simp⟩,?_⟩
  · rcases hb with hb|hb
    · simp [hoff hb]
    rw [hb,mul_one,mul_div_cancel₀ _ hk.ne']
  rintro _ ⟨t,⟨ht,he⟩,rfl⟩
  rcases hb with hb|hb
  · rw [hoff hb]
    simpa using mul_nonneg hc.le ht
  rw [hb,mul_one] at he
  calc
    _ = c * (h*x^2/k) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left ((div_le_iff₀ hk).mpr (he.trans_eq (mul_comm _ _))) hc.le

/-- A private aggregate epigraph with a nonbinding lower bound. -/
theorem aggregate_carrier {l c v : ℝ} (hl : l ≤ 0) (hv : 0 ≤ v) (hc : 0 < c) :
    IsLeast ((fun t => c*t) '' {t | l ≤ t ∧ v ≤ t}) (c*v) := by
  refine ⟨⟨v,⟨hl.trans hv,le_rfl⟩,rfl⟩,?_⟩
  rintro _ ⟨t,⟨_,he⟩,rfl⟩
  exact mul_le_mul_of_nonneg_left he hc.le

end Minlp.AllocationProjection
