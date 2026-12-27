module

public import Minlp.AllocationStationary
public import Minlp.RationalFeasibility
public import Mathlib.LinearAlgebra.Dual.Lemmas
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul

@[expose] public section

/-!
# Exact support by rational face enumeration

A maximizer with largest squared norm cannot have a nonzero flat direction
on its face. This gives the nonsingularity argument of
`report/theory/resource-rank-product-hulls/details.tex` directly on the
equality tangent space. We then transfer the stationarity equations to ℚ.
The argument also covers point faces and dependent equality rows.
-/

namespace Minlp.AllocationStationary

open BoxRational Finset Filter Set
open scoped Topology

noncomputable section

variable {V J : Type*} [Fintype V] (A : J → V → ℚ) (h : J → ℚ) (l u : V → ℚ)
    (Q : V → V → ℚ) (b : V → ℚ)

private def status (x : V → ℝ) (i : V) : Option Bool :=
  if x i = l i then some false else if x i = u i then some true else none

private def Tangent (s : V → Option Bool) (d : V → ℝ) : Prop :=
  (∀ i, s i ≠ none → d i = 0) ∧ ∀ j, (∑ i, (A j i : ℝ) * d i) = 0

private def lin (s : V → Option Bool) (a : V → ℝ) : (V → ℝ) →ₗ[ℝ] ℝ where
  toFun d := ∑ i, a i * if s i = none then d i else 0
  map_add' d e := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    by_cases he : s i = none <;> simp [he, mul_add]
  map_smul' c d := by
    rw [RingHom.id_apply, smul_eq_mul, mul_sum]
    refine sum_congr rfl fun i _ => ?_
    by_cases he : s i = none <;> simp [he, mul_left_comm]

variable {A h l u Q b} {x d : V → ℝ} {s : V → Option Bool}

private theorem nearby (hx : Feasible A h l u x) (hd : Tangent A (status l u x) d) :
    ∀ᶠ t : ℝ in 𝓝 0, Feasible A h l u (x + t • d) := by
  have hb : ∀ᶠ t : ℝ in 𝓝 0, ∀ i, x i + t*d i ∈ Icc (l i : ℝ) (u i : ℝ) := by
    apply eventually_all.mpr
    intro i
    by_cases he : status l u x i = none
    · have he : x i ≠ l i ∧ x i ≠ u i := by unfold status at he; split_ifs at he; grind
      have hl := lt_of_le_of_ne (hx.1 i).1 (Ne.symm he.1)
      have hu := lt_of_le_of_ne (hx.1 i).2 he.2
      have ht : Tendsto (fun t : ℝ => x i + t*d i) (𝓝 0) (𝓝 (x i)) := by
        simpa using! ((continuous_const.add (continuous_id.mul continuous_const) :
          Continuous (fun t : ℝ => x i + t*d i)).tendsto 0)
      exact ht.eventually (Icc_mem_nhds hl hu)
    · exact Eventually.of_forall fun _ => by simpa [hd.1 i he] using hx.1 i
  filter_upwards [hb] with t ht
  refine ⟨ht,fun j => ?_⟩
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, sum_add_distrib, hx.2,
    mul_left_comm _ t, ← mul_sum, hd.2, mul_zero, add_zero]

private theorem along (symm : ∀ i j, Q i j = Q j i) (b : V → ℚ) (x d : V → ℝ) (t : ℝ) :
    cost Q b (x + t • d) = cost Q b x + t * (2 * ∑ i, d i * grad Q b x i) +
      t^2 * cost Q 0 d := by
  rw [expand Q b symm]
  have lin : (∑ i, (t • d) i * grad Q b x i) = t*(∑ i, d i * grad Q b x i) := by
    simp only [mul_sum, Pi.smul_apply, smul_eq_mul, mul_assoc]
  rw [lin, mul_left_comm 2 t]
  congr 1
  simp only [cost, Pi.zero_apply, Rat.cast_zero, mul_zero, sub_zero, mul_sum, Pi.smul_apply,
    smul_eq_mul]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  ring

private theorem derivative (symm : ∀ i j, Q i j = Q j i) (hx : Feasible A h l u x)
    (best : ∀ z, Feasible A h l u z → cost Q b z ≤ cost Q b x)
    (hd : Tangent A (status l u x) d) : (∑ i, d i * grad Q b x i) = 0 := by
  let g := 2 * ∑ i, d i * grad Q b x i
  let f := fun t : ℝ => cost Q b x + t*g + t^2 * cost Q 0 d
  have hm : IsLocalMax f 0 := by
    change ∀ᶠ t : ℝ in 𝓝 0, f t ≤ f 0
    filter_upwards [nearby hx hd] with t ht
    simpa [along symm, f, g] using best _ ht
  have hf : HasDerivAt f g 0 := by
    convert! (((hasDerivAt_id' (0 : ℝ)).mul_const g).const_add (cost Q b x)).add
      (((hasDerivAt_id' (0 : ℝ)).pow 2).mul_const (cost Q 0 d)) using 1
    norm_num
  exact (mul_eq_zero.mp (hm.hasDerivAt_eq_zero hf)).resolve_left two_ne_zero

variable [Fintype J]

private theorem multipliers (s : V → Option Bool) (a : V → ℝ)
    (hz : ∀ d, Tangent A s d → (∑ i, d i * a i) = 0) :
    ∃ m : J → ℝ, ∀ i, s i = none → a i = ∑ j, (A j i : ℝ) * m j := by
  classical
  let L := fun j => lin s (fun i => (A j i : ℝ))
  have hk : ⨅ j, LinearMap.ker (L j) ≤ LinearMap.ker (lin s a) := by
    intro d hd
    have ht : Tangent A s (fun i => if s i = none then d i else 0) :=
      ⟨fun i hi => ite_eq_right hi, fun j => (Submodule.mem_iInf _).mp hd j⟩
    exact LinearMap.mem_ker.mpr (by simpa [lin, mul_comm] using hz _ ht)
  obtain ⟨m,hm⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp (mem_span_of_iInf_ker_le_ker hk)
  refine ⟨m,fun i hi => ?_⟩
  have h := congrArg (fun f : (V → ℝ) →ₗ[ℝ] ℝ => f (Pi.single i 1)) hm
  have single (v : V → ℝ) : lin s v (Pi.single i 1) = v i := by
    change (∑ j, v j * if s j = none then (Pi.single i (1 : ℝ) : V → ℝ) j else 0) = _
    rw [sum_eq_single i]
    · simp [hi]
    · intro j _ hj
      simp [hj]
    · simp
  simpa [L, LinearMap.sum_apply, single, mul_comm] using h.symm

private theorem annihilate (hs : Stationary A h l u Q b s x) (hd : Tangent A s d) :
    (∑ i, d i * grad Q b x i) = 0 := by
  obtain ⟨m, hm⟩ := hs.gradient
  calc
    _ = ∑ i, ∑ j, m j * ((A j i : ℝ) * d i) := by
      refine sum_congr rfl fun i _ => ?_
      by_cases he : s i = none
      · rw [hm i he, mul_sum]
        refine sum_congr rfl fun j _ => ?_
        ring
      · simp [hd.1 i he]
    _ = 0 := by rw [sum_comm]; simp [← mul_sum, hd.2]

/-- Two solutions on one face give a flat direction between them. -/
private theorem flat {z : V → ℝ} (hx : Stationary A h l u Q b s x)
    (hz : Stationary A h l u Q b s z) :
    Tangent A s (z-x) ∧ cost Q 0 (z-x) = 0 := by
  have hd : Tangent A s (z-x) := by
    constructor
    · intro i hi
      cases he : s i with
      | none => exact (hi he).elim
      | some t =>
        cases t
        · simp [hx.lower i he, hz.lower i he]
        · simp [hx.upper i he, hz.upper i he]
    · intro j
      simp [mul_sub, sum_sub_distrib, hx.eqn, hz.eqn]
  refine ⟨hd, ?_⟩
  have h := congrArg₂ (· - ·) (annihilate hz hd) (annihilate hx hd)
  rw [sub_self, ← sum_sub_distrib] at h
  refine Eq.trans ?_ h
  refine sum_congr rfl fun i _ => ?_
  simp only [grad, Pi.zero_apply, Rat.cast_zero, mul_zero, sub_zero, Pi.sub_apply,
    mul_sub, sum_sub_distrib]
  ring

private def energy (x : V → ℝ) := ∑ i, (x i)^2

private theorem isolated (symm : ∀ i j, Q i j = Q j i)
    (hx : Feasible A h l u x) (hs : Stationary A h l u Q b (status l u x) x)
    (hmax : ∀ y, Feasible A h l u y → cost Q b y = cost Q b x → energy y ≤ energy x)
    (z : V → ℝ) (hz : Stationary A h l u Q b (status l u x) z) : z = x := by
  let d := z-x
  obtain ⟨hd,hflat⟩ : Tangent A (status l u x) d ∧ cost Q 0 d = 0 := flat hs hz
  have bound (t : ℝ) (ht : Feasible A h l u (x + t • d)) : energy (x + t • d) ≤ energy x :=
    hmax _ ht (by simp [along symm, annihilate hs hd, hflat])
  have hneg : Tendsto (fun t : ℝ => -t) (𝓝 0) (𝓝 0) := by
    simpa using (continuous_neg.tendsto (0 : ℝ))
  have hp := ((nearby hx hd).and (hneg.eventually (nearby hx hd))).filter_mono
    (nhdsWithin_le_nhds (s := Ioi 0))
  obtain ⟨t, ⟨h₁,h₂⟩,ht⟩ := (hp.and (self_mem_nhdsWithin (s := Ioi (0 : ℝ)))).exists
  change 0 < t at ht
  apply sub_eq_zero.mp
  by_contra hne
  obtain ⟨i,hi⟩ := Function.ne_iff.mp hne
  have he : 0 < energy d := sum_pos' (fun _ _ => sq_nonneg _)
    ⟨i, mem_univ i, sq_pos_of_ne_zero hi⟩
  have eq : energy (x + t • d) + energy (x + (-t) • d) =
      2 * energy x + 2 * t^2 * energy d := by
    simp only [energy, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  have hpos : 0 < 2 * t^2 * energy d := by positivity
  linarith only [hpos, eq, bound _ h₁, bound _ h₂]

private theorem rational (hc : Canonical l u s) (hx : Feasible A h l u x)
    (hs : Stationary A h l u Q b s x)
    (hiso : ∀ z, Stationary A h l u Q b s z → z = x) :
    ∃ y : V → ℚ, Candidate A h l u Q b s y ∧ (fun i => (y i : ℝ)) = x := by
  obtain ⟨L,one,_⟩ := strict_retraction (fun _ : Unit => (1 : ℝ)) (by simp)
  obtain ⟨m,hm⟩ := hs.gradient
  let y := fun i => L (x i)
  have hg (i) (hi : s i = none) : slope Q b y i = ∑ j, A j i * L (m j) := by
    simpa only [grad, slope, y, map_sub, map_sum, retract_mul, retract_rat L one]
      using congrArg L (hm i hi)
  have hs' : Stationary A h l u Q b s (fun i => (y i : ℝ)) := by
    refine ⟨fun i hi => ?_,fun i hi => ?_,fun j => ?_,?_⟩
    · simp [y, hs.lower i hi, retract_rat L one]
    · simp [y, hs.upper i hi, retract_rat L one]
    · have eq : (∑ i, A j i * y i) = h j := by
        simpa only [map_sum, retract_mul, retract_rat L one, y] using congrArg L (hs.eqn j)
      exact_mod_cast eq
    · refine ⟨fun j => (L (m j) : ℝ),fun i hi => ?_⟩
      rw [grad_cast, hg i hi]
      simp
  have he := hiso _ hs'
  exact ⟨y,⟨hc,he.symm ▸ hx,hs',fun z hz => (hiso z hz).trans he.symm,
    ⟨fun j => L (m j),hg⟩⟩,he⟩

variable (A h l u Q b)

omit [Fintype J] in
/-- The feasibility set is compact even without a conservation row. -/
theorem compact : IsCompact {x | Feasible A h l u x} := by
  let f : (V → ℝ) → J → ℝ := fun x j => ∑ i, (A j i : ℝ) * x i
  have hf : Continuous f := by unfold f; fun_prop
  have he : {x | Feasible A h l u x} = Icc (fun i => (l i : ℝ)) (fun i => (u i : ℝ)) ∩
      {x | f x = fun j => (h j : ℝ)} := by
    ext x
    simp only [Feasible, mem_ofPred_eq, mem_inter_iff, Set.mem_Icc, Pi.le_def, funext_iff,
      forall_and, f]
  rw [he]
  exact isCompact_Icc.inter_right (isClosed_eq hf continuous_const)

/-- Some nonsingular face system attains the exact real optimum. -/
theorem exists_candidate (symm : ∀ i j, Q i j = Q j i)
    (hne : ∃ x, Feasible A h l u x) :
    ∃ s y, Candidate A h l u Q b s y ∧
      ∀ x, Feasible A h l u x → cost Q b x ≤ cost Q b (fun i => (y i : ℝ)) := by
  have hc : Continuous (cost Q b) := by unfold cost; fun_prop
  have hk := compact A h l u
  obtain ⟨w,hw,hopt⟩ := hk.exists_isMaxOn hne hc.continuousOn
  have hk' := hk.inter_right (isClosed_eq hc (continuous_const (y := cost Q b w)))
  have he : Continuous (energy (V := V)) := by unfold energy; fun_prop
  obtain ⟨x,⟨hx,hxw⟩,hmax⟩ := hk'.exists_isMaxOn ⟨w,hw,rfl⟩ he.continuousOn
  change Feasible A h l u x at hx
  change cost Q b x = cost Q b w at hxw
  have best : ∀ z, Feasible A h l u z → cost Q b z ≤ cost Q b x :=
    fun z hz => (isMaxOn_iff.mp hopt z hz).trans_eq hxw.symm
  have hcan : Canonical l u (status l u x) := by
    intro i hi
    have hxi : x i = l i := le_antisymm (by simpa [hi] using (hx.1 i).2) (hx.1 i).1
    simp [status, hxi]
  have hs : Stationary A h l u Q b (status l u x) x := by
    refine ⟨fun i hi => ?_,fun i hi => ?_,hx.2,multipliers _ _ fun _ hd => derivative symm hx best hd⟩
    · unfold status at hi
      split_ifs at hi <;> first | assumption | contradiction
    · unfold status at hi
      split_ifs at hi <;> first | assumption | contradiction
  have iso := isolated symm hx hs fun z hz eq => isMaxOn_iff.mp hmax z ⟨hz,eq.trans hxw⟩
  obtain ⟨y,hy,eq⟩ := rational hcan hx hs iso
  exact ⟨_,y,hy,by rw [eq]; exact best⟩

theorem exists_maximum (symm : ∀ i j, Q i j = Q j i)
    (hne : ∃ x, Feasible A h l u x) :
    ∃ y : V → ℚ, Feasible A h l u (fun i => (y i : ℝ)) ∧
      ∀ x, Feasible A h l u x → cost Q b x ≤ cost Q b (fun i => (y i : ℝ)) := by
  obtain ⟨_,y,hy,opt⟩ := exists_candidate A h l u Q b symm hne
  exact ⟨y,hy.feasible,opt⟩

end
end Minlp.AllocationStationary
