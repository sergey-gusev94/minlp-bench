module

public import Minlp.StationPatterns
public import Minlp.FiniteFarkas
public import Mathlib.Analysis.Normed.Module.FiniteDimension

@[expose] public section

/-!
# The supremum of corrected pattern prices

For a feasible master with nonempty columns the primal feasible set is
compact. Apply the finite multiplier theorem at a minimizer to obtain
prices without assuming any strong-duality oracle. These prices attain
the maximum of the corrected bound from `StationPatterns`.
-/

noncomputable section
namespace Minlp.PartitionPatterns
open Finset StationPatterns
open scoped Topology

variable {I J : Type*} [DecidableEq I] [Fintype J] (s : J → Finset I) (f : J → ℝ)

def Fractional (p : J → ℝ) : Prop := (∀ j, 0 ≤ p j) ∧
  ∀ i, (∑ j with i ∈ s j, p j) = 1

private theorem compact_master (hn : ∀ j, (s j).Nonempty) :
    IsCompact {p | Fractional s p} := by
  apply (isCompact_Icc (a := fun _ : J => (0 : ℝ)) (b := fun _ => (1 : ℝ))).of_isClosed_subset
  · simp only [Fractional, Set.ofPred_and, Set.ofPred_forall]
    exact (isClosed_iInter fun _ => isClosed_le continuous_const (continuous_apply _)).inter
      (isClosed_iInter fun _ => isClosed_eq (by fun_prop) continuous_const)
  · intro p hp
    refine ⟨hp.1, fun j => ?_⟩
    obtain ⟨i, hi⟩ := hn j
    exact (single_le_sum (f := p) (s := univ.filter (fun k => i ∈ s k))
      (fun k _ => hp.1 k) (mem_filter.mpr ⟨mem_univ j, hi⟩)).trans_eq (hp.2 i)

private def incidence (i : I) : (J → ℝ) →ₗ[ℝ] ℝ :=
  ∑ j with i ∈ s j, LinearMap.proj j

private def objective : (J → ℝ) →ₗ[ℝ] ℝ :=
  ∑ j, f j • LinearMap.proj j

private theorem hit (i : I) (p : J → ℝ) :
    incidence s i p = ∑ j with i ∈ s j, p j := by
  simp [incidence, LinearMap.sum_apply]

private theorem cost (p : J → ℝ) : objective f p = ∑ j, p j * f j := by
  simp [objective, LinearMap.sum_apply, mul_comm]

private def rows : J ⊕ I ⊕ I → (J → ℝ) →ₗ[ℝ] ℝ :=
  Sum.elim (fun j => LinearMap.proj j) (Sum.elim (incidence s) (fun i => -incidence s i))

private def slack (p : J → ℝ) : J ⊕ I ⊕ I → ℝ := Sum.elim p (fun _ => 0)

private theorem first_order {p : J → ℝ} (hp : Fractional s p)
    (opt : ∀ q, Fractional s q → objective f p ≤ objective f q)
    (x : J → ℝ) (hx : ∀ i, slack (I := I) p i = 0 → 0 ≤ rows s i x) :
    0 ≤ objective f x := by
  have dir (i : I) : incidence s i x = 0 :=
    le_antisymm (neg_nonneg.mp (hx (.inr (.inr i)) rfl)) (hx (.inr (.inl i)) rfl)
  have positive : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ j, 0 ≤ p j + t * x j :=
    Filter.eventually_all.mpr fun j => small_step _ _ (hp.1 j) (hx (.inl j))
  obtain ⟨t, ht, h⟩ := (Filter.Eventually.and positive
    (show ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t from self_mem_nhdsWithin)).exists
  have step : Fractional s (p + t • x) := by
    refine ⟨ht, fun i => ?_⟩
    rw [← hit, map_add, map_smul, dir, smul_zero, add_zero, hit, hp.2]
  have value := opt _ step
  rw [map_add, map_smul, smul_eq_mul] at value
  exact nonneg_of_mul_nonneg_right (by linarith only [value] : 0 ≤ t * objective f x) h

variable [Fintype I]

private theorem extract {p : J → ℝ} (hp : Fractional s p)
    (m : J ⊕ I ⊕ I → ℝ) (hn : ∀ i, 0 ≤ m i) (hs : ∀ i, m i * slack p i = 0)
    (h : ∀ x, objective f x = ∑ i, m i * rows s i x) :
    ∃ w : I → ℝ, (∀ j, (∑ i ∈ s j, w i) ≤ f j) ∧ (∑ i, w i) = ∑ j, p j * f j := by
  classical
  let w := fun i => m (.inr (.inl i)) - m (.inr (.inr i))
  have repr (x : J → ℝ) : (∑ j, x j * f j) =
      (∑ j, m (.inl j) * x j) + ∑ i, w i * incidence s i x := by
    have e := h x
    simp only [Fintype.sum_sum_type, rows, Sum.elim_inl, Sum.elim_inr, LinearMap.proj_apply,
      LinearMap.neg_apply, mul_neg, sum_neg_distrib, cost] at e
    simp only [w, sub_mul, sum_sub_distrib]
    rw [sub_eq_add_neg]
    exact e
  refine ⟨w, fun j => ?_, ?_⟩
  · have t := repr (fun k => if j = k then 1 else 0)
    simp only [ite_mul, mul_ite, one_mul, mul_one, zero_mul, mul_zero, sum_ite_eq,
      mem_univ, ↓reduceIte, hit, mem_filter, true_and] at t
    rw [t, ← sum_filter]
    simpa using le_add_of_nonneg_left (hn (.inl j)) (a := ∑ i ∈ s j, w i)
  · rw [repr]
    have zeros (j : J) : m (.inl j) * p j = 0 := hs (.inl j)
    simp only [zeros, sum_const_zero, zero_add, hit, hp.2, mul_one]

/-- The corrected-price maximum equals the fractional partition minimum.
Only feasibility and the column conditions are needed. -/
theorem master (hn : ∀ j, (s j).Nonempty) (feas : ∃ p, Fractional s p)
    {m : (I → ℝ) → I → ℝ} (hm : ExactShares s f m) :
    ∃ p, Fractional s p ∧ (∀ q, Fractional s q → (∑ j, p j * f j) ≤ ∑ j, q j * f j) ∧
      IsGreatest (Set.range (corrected m)) (∑ j, p j * f j) := by
  have c : Continuous (objective f) := (objective f).continuous_of_finiteDimensional
  obtain ⟨p, hp, hm'⟩ := (compact_master s hn).exists_isMinOn feas c.continuousOn
  have opt : ∀ q, Fractional s q → objective f p ≤ objective f q := fun _ h => hm' h
  obtain ⟨μ, hμ, comp, repr⟩ := finite_farkas (rows s) (slack p) (objective f)
    (first_order s f hp opt)
  obtain ⟨w, hw, eq⟩ := extract s f hp μ hμ comp repr
  exact ⟨p, hp, fun q hq => by simpa only [cost] using opt q hq,
    partition_supremum hn hm p w hp.1 hp.2 hw eq⟩

omit [Fintype I] in
/-- Feasibility guarantees a nonempty pool at each element. -/
theorem shares_exist (feas : ∃ p, Fractional s p) :
    ∃ m, ExactShares s f m := by
  obtain ⟨p, hp⟩ := feas
  have active (π : I → ℝ) (i : I) :
      ∃ j, i ∈ s j ∧ ∀ k, i ∈ s k → share s f π j ≤ share s f π k := by
    have ne : (univ.filter (fun j => i ∈ s j)).Nonempty := by
      by_contra h
      have t := hp.2 i
      simp [not_nonempty_iff_eq_empty.mp h] at t
    obtain ⟨j, hj, hmin⟩ := exists_min_image _ (share s f π) ne
    exact ⟨j, (mem_filter.mp hj).2, fun k hk => hmin k (mem_filter.mpr ⟨mem_univ k, hk⟩)⟩
  choose j hj hmin using active
  refine ⟨fun π i => share s f π (j π i), fun π i => ⟨⟨j π i, hj π i, rfl⟩, ?_⟩⟩
  rintro _ ⟨k, hk, rfl⟩
  exact hmin π i k hk

/-- The report restricts proposals to rationals. Approximate the optimal
corrected prices from below so the new corrections are nonnegative. -/
theorem rational_supremum (hn : ∀ j, (s j).Nonempty) (feas : ∃ p, Fractional s p)
    {m : (I → ℝ) → I → ℝ} (hm : ExactShares s f m) :
    ∃ p, Fractional s p ∧ (∀ q, Fractional s q → (∑ j, p j * f j) ≤ ∑ j, q j * f j) ∧
      IsLUB (Set.range fun r : I → ℚ => corrected m (fun i => (r i : ℝ))) (∑ j, p j * f j) := by
  obtain ⟨p, hp, opt, max⟩ := master s f hn feas hm
  refine ⟨p, hp, opt, ?_, ?_⟩
  · rintro _ ⟨r, rfl⟩
    exact max.2 ⟨_, rfl⟩
  intro U hub
  by_contra! lt
  obtain ⟨π, hπ⟩ := max.1
  let w := fun i => π i + m π i
  have eq : (∑ i, w i) = ∑ j, p j * f j := hπ
  let d := ((∑ j, p j * f j) - U) / (Fintype.card I + 1 : ℝ)
  have pos : 0 < d := div_pos (sub_pos.mpr lt) (by positivity)
  have gap : d * (Fintype.card I + 1 : ℝ) = (∑ j, p j * f j) - U :=
    div_mul_cancel₀ _ (by positivity)
  choose r hr hr' using fun i => exists_rat_btwn (sub_lt_self (w i) pos)
  let x := fun i => (r i : ℝ)
  have dual (j : J) : (∑ i ∈ s j, x i) ≤ f j :=
    (sum_le_sum fun i _ => (hr' i).le).trans
      (corrected_column (hn j) π _ _ fun i hi => (hm π i).2 ⟨j, hi, rfl⟩)
  have lower (i : I) : w i - d ≤ x i + m x i := by
    obtain ⟨j, _, h⟩ := (hm x i).1
    rw [← h]
    exact (hr i).le.trans (le_add_of_nonneg_right
      (div_nonneg (sub_nonneg.mpr (dual j)) (by positivity)))
  have bound := (sum_le_sum (s := univ) (fun i _ => lower i)).trans
    (show corrected m x ≤ U from hub ⟨r, rfl⟩)
  rw [sum_sub_distrib, eq, sum_const, card_univ, nsmul_eq_mul] at bound
  linarith only [bound, gap, pos]

end Minlp.PartitionPatterns
