module

public import Minlp.FiniteFarkas
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Data.Matrix.Basic
public import Mathlib.Data.Finset.Max

@[expose] public section

/-!
# An optimal basis for a feasible box LP at a fixed scalar

See `report/theory/common-factor-linking-oracle/details.tex`.
The active constraints give dual prices at a minimizer. We then move the
prices to a boundary of their sign region until the zero reduced costs
determine the prices uniquely. Coincident bounds are allowed.
-/

noncomputable section
namespace Minlp.LinkingOracle
open Finset Filter
open scoped Topology Classical

variable {I J : Type*} [Fintype J]

private def linearCost (c : J → ℝ) : (J → ℝ) →ₗ[ℝ] ℝ :=
  ∑ j, c j • LinearMap.proj j

private theorem linearCost_apply (c z : J → ℝ) : linearCost c z = ∑ j, c j * z j := by
  simp [linearCost, LinearMap.sum_apply]

private def sides (M : Matrix I J ℝ) : J ⊕ J ⊕ I ⊕ I → (J → ℝ) →ₗ[ℝ] ℝ :=
  Sum.elim (fun j => LinearMap.proj j) (Sum.elim (fun j => -LinearMap.proj j)
    (Sum.elim (fun i => linearCost (M i)) (fun i => -linearCost (M i))))

private def slack (l u z : J → ℝ) : J ⊕ J ⊕ I ⊕ I → ℝ :=
  Sum.elim (z - l) (Sum.elim (u - z) (fun _ => 0))

private def domain (M : Matrix I J ℝ) (b : I → ℝ) (l u : J → ℝ) : Set (J → ℝ) :=
  Set.Icc l u ∩ {z | ∀ i, linearCost (M i) z = b i}

private theorem compact_domain (M : Matrix I J ℝ) (b : I → ℝ) (l u : J → ℝ) :
    IsCompact (domain M b l u) := by
  apply isCompact_Icc.inter_right
  simp only [Set.ofPred_forall]
  exact isClosed_iInter fun i => isClosed_eq
    (linearCost (M i)).continuous_of_finiteDimensional continuous_const

private theorem active_cost (M : Matrix I J ℝ) (b : I → ℝ) (c l u z : J → ℝ)
    (hz : z ∈ domain M b l u) (hmin : IsMinOn (linearCost c) (domain M b l u) z)
    (v : J → ℝ) (hv : ∀ j, slack l u z j = 0 → 0 ≤ sides M j v) :
    0 ≤ linearCost c v := by
  have he (i : I) : linearCost (M i) v = 0 :=
    le_antisymm (neg_nonneg.mp (hv (.inr (.inr (.inr i))) rfl))
      (hv (.inr (.inr (.inl i))) rfl)
  have lo : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ j, 0 ≤ z j - l j + t * v j :=
    eventually_all.mpr fun j => small_step _ _ (sub_nonneg.mpr (hz.1.1 j)) (hv (.inl j))
  have hi : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ j, 0 ≤ u j - z j + t * -v j :=
    eventually_all.mpr fun j => small_step _ _ (sub_nonneg.mpr (hz.1.2 j)) (hv (.inr (.inl j)))
  obtain ⟨t, ⟨ht, hu⟩, pos⟩ := ((lo.and hi).and
    (show ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t from self_mem_nhdsWithin)).exists
  have step : z + t • v ∈ domain M b l u := by
    refine ⟨⟨fun j => ?_, fun j => ?_⟩, fun i => ?_⟩
    · change l j ≤ z j + t * v j
      linarith only [ht j]
    · change z j + t * v j ≤ u j
      linarith only [hu j]
    · rw [map_add, map_smul, he, smul_zero, add_zero, hz.2]
  have h : linearCost c z ≤ linearCost c (z + t • v) := hmin step
  rw [map_add, map_smul, smul_eq_mul] at h
  exact nonneg_of_mul_nonneg_right (by linarith only [h] : 0 ≤ t * linearCost c v) pos

variable [Fintype I]

private def red (M : Matrix I J ℝ) (c : J → ℝ) (p : I → ℝ) (j : J) : ℝ :=
  c j - ∑ i, p i * M i j

private def compatible (M : Matrix I J ℝ) (c l u z : J → ℝ) (p : I → ℝ) : Prop :=
  (∀ j, 0 < red M c p j → z j = l j) ∧ (∀ j, red M c p j < 0 → z j = u j)

private theorem prices (M : Matrix I J ℝ) (b : I → ℝ) (c l u z : J → ℝ)
    (hz : z ∈ domain M b l u) (hmin : IsMinOn (linearCost c) (domain M b l u) z) :
    ∃ p, compatible M c l u z p := by
  obtain ⟨m, hm, comp, rep⟩ := finite_farkas (sides M) (slack l u z)
    (linearCost c) (active_cost M b c l u z hz hmin)
  let p (i : I) := m (.inr (.inr (.inl i))) - m (.inr (.inr (.inr i)))
  have hr (j : J) : red M c p j = m (.inl j) - m (.inr (.inl j)) := by
    have h := rep (fun k => if j = k then 1 else 0)
    simp only [Fintype.sum_sum_type, sides, Sum.elim_inl, Sum.elim_inr, LinearMap.proj_apply,
      LinearMap.neg_apply, linearCost_apply, mul_neg, sum_neg_distrib, mul_ite, mul_one,
      mul_zero, sum_ite_eq, mem_univ, ↓reduceIte] at h
    simp only [red, p, sub_mul, sum_sub_distrib]
    linarith only [h]
  refine ⟨p, fun j hj => ?_, fun j hj => ?_⟩
  · rw [hr] at hj
    have pos := (hm (.inr (.inl j))).trans_lt (sub_pos.mp hj)
    exact sub_eq_zero.mp ((mul_eq_zero.mp (comp (.inl j))).resolve_left pos.ne')
  · rw [hr] at hj
    have pos := (hm (.inl j)).trans_lt (sub_neg.mp hj)
    exact (sub_eq_zero.mp ((mul_eq_zero.mp (comp (.inr (.inl j)))).resolve_left pos.ne')).symm

/-- The first new zero reached in either direction along a line.
At that distance no nonzero reduced cost can cross to the opposite sign. -/
private theorem first_zero (r v : J → ℝ) (hne : ∃ j, v j ≠ 0) :
    ∃ t : ℝ, (∀ j, |t * v j| ≤ |r j|) ∧ ∃ k, v k ≠ 0 ∧ r k = t * v k := by
  obtain ⟨j, hj⟩ := hne
  obtain ⟨k, hk, least⟩ := exists_min_image (univ.filter fun i => v i ≠ 0)
    (fun i => |r i / v i|) ⟨j, mem_filter.mpr ⟨mem_univ _, hj⟩⟩
  have hv := (mem_filter.mp hk).2
  refine ⟨r k / v k, fun i => ?_, k, hv, (div_mul_cancel₀ _ hv).symm⟩
  by_cases hi : v i = 0
  · simp [hi]
  have bound := least i (mem_filter.mpr ⟨mem_univ _, hi⟩)
  rw [abs_mul]
  exact (le_div_iff₀ (abs_pos.mpr hi)).mp (by rwa [← abs_div])

private theorem determined_prices (M : Matrix I J ℝ) (c l u z : J → ℝ)
    (rank : ∀ d : I → ℝ, (∀ j, ∑ i, d i * M i j = 0) → d = 0)
    (h : ∃ p, compatible M c l u z p) :
    ∃ p, compatible M c l u z p ∧
      ∀ d : I → ℝ, (∀ j, red M c p j = 0 → ∑ i, d i * M i j = 0) → d = 0 := by
  let nz (p : I → ℝ) := univ.filter fun j => red M c p j ≠ 0
  have hex : ∃ n, ∃ p, compatible M c l u z p ∧ (nz p).card = n := by
    obtain ⟨p, hp⟩ := h
    exact ⟨_, p, hp, rfl⟩
  obtain ⟨p, hp, hsize⟩ := Nat.find_spec hex
  refine ⟨p, hp, fun d hd => ?_⟩
  by_contra ne
  let v (j : J) := ∑ i, d i * M i j
  obtain ⟨t, ht, k, hk, hit⟩ := first_zero (red M c p) v
    (not_forall.mp (fun e => ne (rank d e)))
  let q := p + t • d
  have change (j : J) : red M c q j = red M c p j - t * v j := by
    simp only [red, q, v, Pi.add_apply, Pi.smul_apply, smul_eq_mul, add_mul,
      mul_assoc, sum_add_distrib, mul_sum, sub_add_eq_sub_sub]
  have keep (j : J) : red M c p j = 0 → red M c q j = 0 := by
    intro eq
    rw [change, eq, show v j = 0 from hd j eq, mul_zero, sub_zero]
  have hq : compatible M c l u z q := by
    constructor
    · intro j hj
      apply hp.1 j
      by_contra! le
      have hb := ht j
      rw [abs_of_nonpos le] at hb
      rw [change] at hj
      linarith only [hj, (abs_le.mp hb).1]
    · intro j hj
      apply hp.2 j
      by_contra! le
      have hb := ht j
      rw [abs_of_nonneg le] at hb
      rw [change] at hj
      linarith only [hj, (abs_le.mp hb).2]
  have ss : nz q ⊂ nz p := by
    constructor
    · intro j hj
      exact mem_filter.mpr ⟨mem_univ _, mt (keep j) (mem_filter.mp hj).2⟩
    · intro sub
      have mem : k ∈ nz p := mem_filter.mpr ⟨mem_univ _, fun e => hk (hd k e)⟩
      exact (mem_filter.mp (sub mem)).2 (by rw [change, hit, sub_self])
  have bound : Nat.find hex ≤ (nz q).card := Nat.find_min' hex ⟨q, hq, rfl⟩
  exact (not_lt_of_ge (hsize ▸ bound)) (card_lt_card ss)

/-- For a feasible LP with independent equality rows, there is a feasible
point and a multiplier obeying complementary slackness whose zero reduced
cost columns span the multiplier space. The final condition states
this by excluding any nonzero common annihilator. -/
theorem fixed_complete (M : Matrix I J ℝ) (b : I → ℝ) (c l u : J → ℝ)
    (rank : ∀ d : I → ℝ, (∀ j, ∑ i, d i * M i j = 0) → d = 0)
    (feas : ∃ z : J → ℝ, (∀ i, ∑ j, M i j * z j = b i) ∧ ∀ j, z j ∈ Set.Icc (l j) (u j)) :
    ∃ (z : J → ℝ) (p : I → ℝ),
      (∀ i, ∑ j, M i j * z j = b i) ∧ (∀ j, z j ∈ Set.Icc (l j) (u j)) ∧
      (∀ j, 0 < c j - ∑ i, p i * M i j → z j = l j) ∧
      (∀ j, c j - ∑ i, p i * M i j < 0 → z j = u j) ∧
      (∀ d : I → ℝ, (∀ j, c j - ∑ i, p i * M i j = 0 → ∑ i, d i * M i j = 0) → d = 0) := by
  obtain ⟨w, hw, box⟩ := feas
  have ne : (domain M b l u).Nonempty :=
    ⟨w, ⟨fun j => (box j).1, fun j => (box j).2⟩, fun i => by rw [linearCost_apply, hw]⟩
  obtain ⟨z, hz, hmin⟩ := (compact_domain M b l u).exists_isMinOn ne
    (linearCost c).continuous_of_finiteDimensional.continuousOn
  obtain ⟨p, hp, hd⟩ := determined_prices M c l u z rank (prices M b c l u z hz hmin)
  exact ⟨z, p, fun i => by rw [← linearCost_apply, hz.2],
    fun j => ⟨hz.1.1 j, hz.1.2 j⟩, hp.1, hp.2, hd⟩

/-- The Lagrangian minimum over the box. Each linear term takes its minimum
at one of the two endpoints. -/
def dualValue (M : Matrix I J ℝ) (b : I → ℝ) (c l u : J → ℝ) (p : I → ℝ) : ℝ :=
  (∑ i, p i * b i) + ∑ j, min ((c j - ∑ i, p i * M i j) * l j)
    ((c j - ∑ i, p i * M i j) * u j)

/-- The prices from `fixed_complete` attain the maximum of the box dual.
This verification only needs feasibility and the two sign tests. -/
theorem dual_maximum (M : Matrix I J ℝ) (b : I → ℝ) (c l u z : J → ℝ) (p : I → ℝ)
    (rows : ∀ i, ∑ j, M i j * z j = b i) (box : ∀ j, z j ∈ Set.Icc (l j) (u j))
    (lo : ∀ j, 0 < c j - ∑ i, p i * M i j → z j = l j)
    (hi : ∀ j, c j - ∑ i, p i * M i j < 0 → z j = u j) :
    dualValue M b c l u p = ∑ j, c j * z j ∧
      IsGreatest (Set.range (dualValue M b c l u)) (∑ j, c j * z j) := by
  have expand (q : I → ℝ) : (∑ j, c j * z j) =
      (∑ i, q i * b i) + ∑ j, red M c q j * z j := by
    have pay : (∑ j, (∑ i, q i * M i j) * z j) = ∑ i, q i * b i := by
      simp only [sum_mul, mul_assoc]
      rw [sum_comm]
      simp only [← mul_sum, rows]
    simp only [red, sub_mul, sum_sub_distrib, pay, add_sub_cancel]
  have weak (q : I → ℝ) : dualValue M b c l u q ≤ ∑ j, c j * z j := by
    rw [expand q]
    refine add_le_add le_rfl (sum_le_sum fun j _ => ?_)
    rcases le_total 0 (red M c q j) with h|h
    · exact min_le_of_left_le (mul_le_mul_of_nonneg_left (box j).1 h)
    · exact min_le_of_right_le (mul_le_mul_of_nonpos_left (box j).2 h)
  have eq : dualValue M b c l u p = ∑ j, c j * z j := by
    apply le_antisymm (weak p)
    rw [expand p]
    refine add_le_add le_rfl (sum_le_sum fun j _ => ?_)
    change red M c p j * z j ≤ min (red M c p j * l j) (red M c p j * u j)
    rcases lt_trichotomy (red M c p j) 0 with h|h|h
    · rw [hi j h]
      exact le_min (mul_le_mul_of_nonpos_left ((box j).1.trans (box j).2) h.le) le_rfl
    · simp [h]
    · rw [lo j h]
      exact le_min le_rfl (mul_le_mul_of_nonneg_left ((box j).1.trans (box j).2) h.le)
  refine ⟨eq, ⟨p, eq⟩, ?_⟩
  rintro _ ⟨q, rfl⟩
  exact weak q

end Minlp.LinkingOracle
