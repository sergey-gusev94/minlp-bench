module

public import Minlp.TreatmentMaster
public import Minlp.TreatmentModel

@[expose] public section

/-!
# Arc prices and potentials in the restricted master

A nonnegative balanced water flow with no source flow is supported on
cycles. On this support the inlet lower bounds allow a water circulation
with zero contaminant mass. Testing the master's price on this circulation
proves the lower weights have no negative cycle. Finite Farkas duality
then gives potentials with outlet value zero.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.TreatmentPaths.Plant

variable {A U S D K : Type*} [Fintype A] (G : Plant A U S D K)

/-- The channels of an arc are either water or contaminants. -/
def pureWater (a : A) : (A → K → ℝ) × (S → ℝ) :=
  (Pi.single a (Pi.single G.water 1), 0)

/-- The head can reach the tail along unit arcs. -/
def Cyclic (a : A) : Prop := ∃ u v, G.tail a = .inr u ∧ G.head a = .inr v ∧
  Relation.ReflTransGen (fun i j => ∃ b, G.tail b = .inr i ∧ G.head b = .inr j) v u

/-- Unit water balances, with no injections. -/
structure WaterFlow (t : A → ℝ) : Prop where
  nonneg : 0 ≤ t
  source : ∀ a s, G.tail a = .inl s → t a = 0
  balance : ∀ u, ∑ a ∈ G.outgoing u, t a = ∑ a ∈ G.incoming u, t a

variable {G} {t : A → ℝ}

private lemma collect [Fintype U] {B : Type*} (e : A → B ⊕ U) (x : A → ℝ) (π : U → ℝ) :
    (∑ u, (∑ a with e a = .inr u, x a) * π u) =
      ∑ a, x a * (e a).elim (fun _ => 0) π := by
  simp only [sum_filter, sum_mul, ite_mul, zero_mul]
  rw [sum_comm]
  exact sum_congr rfl fun a _ => by cases e a <;> simp

theorem WaterFlow.potentials [Fintype U] (h : G.WaterFlow t) (π : U → ℝ) :
    ∑ a, t a * (G.tail a).elim (fun _ => 0) π = ∑ a, t a * (G.head a).elim (fun _ => 0) π := by
  rw [← collect, ← collect]
  exact sum_congr rfl fun u _ => congrArg (· * π u) (h.balance u)

theorem WaterFlow.discharge [Fintype U] (h : G.WaterFlow t) (a : A) (d : D)
    (ha : G.head a = .inl d) : t a = 0 := by
  let π := fun _ : U => (1 : ℝ)
  have left (b : A) : t b * (G.tail b).elim (fun _ => 0) π = t b := by
    cases e : G.tail b with
    | inl s => simp [h.source _ _ e]
    | inr u => simp [π]
  have right (b : A) : t b * (G.head b).elim (fun _ => 0) π ≤ t b := by
    cases G.head b <;> simp [π, show 0 ≤ t b from h.nonneg b]
  have e := h.potentials π
  simp_rw [left] at e
  have eq := (sum_eq_sum_iff_of_le (fun b _ => right b)).mp e.symm a (mem_univ _)
  simpa [ha] using eq.symm

theorem WaterFlow.cyclic [Fintype U] (h : G.WaterFlow t) (a : A) (ha : 0 < t a) :
    G.Cyclic a := by
  obtain ⟨u, hu⟩ : ∃ u, G.tail a = .inr u := by
    cases e : G.tail a with
    | inl s => exact (ha.ne' (h.source _ _ e)).elim
    | inr u => exact ⟨_, rfl⟩
  obtain ⟨v, hv⟩ : ∃ v, G.head a = .inr v := by
    cases e : G.head a with
    | inl d => exact (ha.ne' (h.discharge _ _ e)).elim
    | inr v => exact ⟨_, rfl⟩
  let reach := Relation.ReflTransGen (fun i j => ∃ b, G.tail b = .inr i ∧ G.head b = .inr j) v
  let π (j : U) := if reach j then (1 : ℝ) else 0
  have le (b : A) : t b * (G.tail b).elim (fun _ => 0) π ≤ t b * (G.head b).elim (fun _ => 0) π := by
    cases eb : G.tail b with
    | inl s => simp [h.source _ _ eb]
    | inr i =>
      cases hb : G.head b with
      | inl d => simp [h.discharge _ _ hb]
      | inr j =>
        apply mul_le_mul_of_nonneg_left _ (h.nonneg b)
        by_cases hi : reach i
        · have hj : reach j := hi.tail ⟨b,eb,hb⟩
          simp [π,hi,hj]
        · simp [π,hi]; split <;> simp
  have eq := (sum_eq_sum_iff_of_le (fun b _ => le b)).mp (h.potentials π) a (mem_univ _)
  refine ⟨u,v,hu,hv,?_⟩
  change reach u
  by_contra hn
  have hr : reach v := .refl
  simp [hu,hv,π,hn,hr,ha.ne] at eq

variable (G)

def waterOnly (t : A → ℝ) (a : A) (k : K) := if k = G.water then t a else 0

omit [Fintype A] in
theorem water_treated (t : A → ℝ) : G.treated (G.waterOnly t) = G.waterOnly t := by
  funext a k
  by_cases hk : k = G.water
  · cases ht : G.tail a <;> simp [treated, keep, waterOnly, hk, ht, G.conserve]
  · simp [treated, waterOnly, hk]

/-- The condition for inserting a pure water cycle. A water row, if
included in the boxes, must admit unit water concentration. -/
def DryBox := ∀ a u, G.Cyclic a → G.tail a = .inr u → G.Box u (Pi.single G.water 1)

omit [Fintype A] in
theorem dryBox_of_zero_lower
    (lo : ∀ a u, G.Cyclic a → G.tail a = .inr u → ∀ k, k ≠ G.water → G.lower u k = 0)
    (hi : ∀ u k b, G.upper u k = some b → 0 ≤ b)
    (waterLo : ∀ u, G.lower u G.water ≤ 1)
    (waterHi : ∀ u b, G.upper u G.water = some b → 1 ≤ b) :
    G.DryBox := by
  intro a u hc hu k
  by_cases hk : k = G.water
  · subst k
    simpa using And.intro (waterLo u) (waterHi u)
  · simp [Pi.single_eq_of_ne hk, lo a u hc hu k hk]
    exact hi u k

variable {G}

theorem WaterFlow.closed [Fintype U] (h : G.WaterFlow t) (hb : G.DryBox) :
    G.Closed (G.waterOnly t) := by
  refine ⟨fun a k => ?_, fun a s ha => ?_, fun a d ha => ?_, fun u k => ?_,
    fun u a ha k => ?_⟩
  · by_cases hk : k = G.water <;> simp [waterOnly, hk, show 0 ≤ t a from h.nonneg a]
  · funext k
    simp [waterOnly, h.source _ _ ha]
  · funext k
    simp [waterOnly, h.discharge _ _ ha]
  · rw [water_treated]
    by_cases hk : k = G.water <;> simp [inlet, waterOnly, hk, h.balance]
  · rcases (show 0 ≤ t a from h.nonneg a).eq_or_lt with e|hp
    · simp [waterOnly, ← e]
    have box := hb a u (h.cyclic a hp) (mem_filter.mp ha).2 k
    have scale (j : K) : G.waterOnly t a j = (Pi.single G.water 1 : K → ℝ) j * t a := by
      by_cases hj : j = G.water <;> simp [waterOnly, hj]
    rw [scale k, scale G.water, ← mul_assoc]
    refine ⟨mul_le_mul_of_nonneg_right box.1 hp.le, fun b he => ?_⟩
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (box.2 b he) hp.le

variable (G) (p : ((A → K → ℝ) × (S → ℝ)) →ₗ[ℝ] ℝ)

/-- The coefficient of a unit inlet concentration already includes the
retention at the tail. For water this is the arc flow price. -/
def coefficient (a : A) (k : K) :=
  p (Pi.single a (Pi.single k (G.keep a k)), 0)

def cheapest (Γ : K → ℝ) (a : A) (k : K) : ℝ :=
  if k = G.water then 1 else if 0 ≤ G.coefficient p a k then 0 else Γ k

def lowerWeight (Γ : K → ℝ) (a : A) :=
  p (Pi.single a (fun k => G.keep a k * G.cheapest p Γ a k), 0)

omit [Fintype A] in
theorem cheapest_mem {Γ : K → ℝ} (hn : 0 ≤ Γ) (hw : Γ G.water = 1) (a : A) :
    0 ≤ G.cheapest p Γ a ∧ G.cheapest p Γ a ≤ Γ ∧ G.cheapest p Γ a G.water = 1 := by
  refine ⟨fun k => ?_, fun k => ?_, by simp [cheapest]⟩
  · simp only [cheapest, Pi.zero_apply]
    split_ifs <;> first | exact hn _ | exact le_rfl | exact zero_le_one
  · unfold cheapest
    split_ifs with hk
    · rw [hk,hw]
    · exact hn _
    · exact le_rfl

omit [Fintype A] in
theorem step_coefficients [Fintype K] (a : A) (γ : K → ℝ) :
    p (Pi.single a (fun k => G.keep a k * γ k), 0) =
      ∑ k, γ k * G.coefficient p a k := by
  have e : ((Pi.single a (fun k => G.keep a k * γ k), 0) : (A → K → ℝ) × (S → ℝ)) =
      ∑ k, γ k • ((Pi.single a (Pi.single k (G.keep a k)), 0) : (A → K → ℝ) × (S → ℝ)) := by
    ext b j
    · by_cases h : b = a
      · simp [Prod.fst_sum, Finset.sum_apply, h, Pi.single_apply, mul_ite, mul_comm]
      · simp [Prod.fst_sum, Finset.sum_apply, h]
    · simp [Prod.snd_sum]
  rw [e, map_sum]
  simp only [coefficient, map_smul, smul_eq_mul]

omit [Fintype A] in
theorem lowerWeight_le [Fintype K] (Γ : K → ℝ) (a : A) (γ : K → ℝ)
    (hn : 0 ≤ γ) (hu : γ ≤ Γ) (hw : γ G.water = 1) :
    G.lowerWeight p Γ a ≤ p (Pi.single a (fun k => G.keep a k * γ k), 0) := by
  rw [lowerWeight, step_coefficients, step_coefficients]
  refine sum_le_sum fun k _ => ?_
  unfold cheapest
  split_ifs with hk hp
  · rw [hk, hw]
  · exact mul_le_mul_of_nonneg_right (hn k) hp
  · exact mul_le_mul_of_nonpos_right (hu k) (le_of_not_ge hp)

omit [Fintype A] in
theorem cyclic_weight (Γ : K → ℝ) (a : A)
    (hg : ∀ k, k ≠ G.water → 0 ≤ G.coefficient p a k) :
    G.lowerWeight p Γ a = p (G.pureWater a) := by
  have he : (fun k => G.keep a k * G.cheapest p Γ a k) = Pi.single G.water 1 := by
    funext k
    by_cases hk : k = G.water
    · cases ht : G.tail a <;> simp [keep, cheapest, hk, ht, G.conserve]
    · simp [cheapest, hk, hg _ hk]
  rw [lowerWeight, he]
  rfl

theorem no_negative_cycle [Fintype U] (Γ : K → ℝ)
    (hc : ∀ r, G.Closed r → 0 ≤ p (G.treated r, 0)) (hb : G.DryBox)
    (hg : ∀ a, G.Cyclic a → ∀ k, k ≠ G.water → 0 ≤ G.coefficient p a k)
    (t : A → ℝ) (ht : G.WaterFlow t) :
    0 ≤ ∑ a, t a * G.lowerWeight p Γ a := by
  have e : ((G.waterOnly t, 0) : (A → K → ℝ) × (S → ℝ)) = ∑ a, t a • G.pureWater a := by
    ext b j
    · by_cases h : j = G.water <;>
        simp [pureWater, waterOnly, h, Prod.fst_sum, Finset.sum_apply, Pi.single_apply, ite_apply]
    · simp [pureWater, Prod.snd_sum]
  have h := hc _ (ht.closed hb)
  rw [water_treated, e, map_sum] at h
  refine h.trans (sum_le_sum fun a _ => ?_)
  rw [map_smul, smul_eq_mul]
  rcases (show 0 ≤ t a from ht.nonneg a).eq_or_lt with hz|hp
  · simp [← hz]
  · rw [G.cyclic_weight p Γ a (hg a (ht.cyclic a hp))]

private def imbalance (u : U) : (A → ℝ) →ₗ[ℝ] ℝ :=
  (∑ a ∈ G.outgoing u, LinearMap.proj a) - ∑ a ∈ G.incoming u, LinearMap.proj a

private def waterRows : A ⊕ A ⊕ U ⊕ U → (A → ℝ) →ₗ[ℝ] ℝ :=
  Sum.elim LinearMap.proj (Sum.elim
    (fun a => (G.tail a).elim (fun _ => -LinearMap.proj a) (fun _ => 0))
    (Sum.elim G.imbalance (fun u => -G.imbalance u)))

private lemma waterRows_flow (h : ∀ i, 0 ≤ G.waterRows i t) : G.WaterFlow t := by
  refine ⟨fun a => h (.inl a), fun a s e => ?_, fun u => ?_⟩
  · apply le_antisymm _ (h (.inl a))
    simpa [waterRows, e] using h (.inr (.inl a))
  · have hn : G.imbalance u t = 0 :=
      le_antisymm (neg_nonneg.mp (h (.inr (.inr (.inr u))))) (h (.inr (.inr (.inl u))))
    simpa [imbalance, LinearMap.sum_apply, sub_eq_zero] using hn

/-- Potentials exist for every price nonnegative on balanced water flows.
The equality rows supply an unrestricted multiplier at each unit. -/
theorem water_potentials [Fintype U] (w : A → ℝ)
    (hw : ∀ t, G.WaterFlow t → 0 ≤ ∑ a, t a * w a) :
    ∃ δ : U → ℝ, ∀ a u, G.tail a = .inr u →
      δ u ≤ w a + (G.head a).elim (fun _ => 0) δ := by
  let L : (A → ℝ) →ₗ[ℝ] ℝ := ∑ a, w a • LinearMap.proj a
  have hL : ∀ t, (∀ i, (0 : ℝ) = 0 → 0 ≤ G.waterRows i t) → 0 ≤ L t := by
    intro t h
    simpa [L, LinearMap.sum_apply, mul_comm] using hw t (G.waterRows_flow fun i => h i rfl)
  obtain ⟨m,hm,_,he⟩ := Minlp.finite_farkas G.waterRows (fun _ => 0) L hL
  let δ := fun u => m (.inr (.inr (.inl u))) - m (.inr (.inr (.inr u)))
  refine ⟨δ,fun a u hu => ?_⟩
  have e := he (Pi.single a 1)
  have x (b : A) : G.waterRows (.inr (.inl b)) (Pi.single a 1) = 0 := by
    by_cases h : b = a
    · simp [waterRows,h,hu]
    · cases hb : G.tail b <;> simp [waterRows,hb,h]
  simp only [Fintype.sum_sum_type, x, mul_zero, sum_const_zero, zero_add] at e
  have row (i : U) : G.imbalance i (Pi.single a 1) =
      (if u = i then 1 else 0) - (if G.head a = .inr i then 1 else 0) := by
    simp [imbalance, LinearMap.sum_apply, outgoing, incoming, Pi.single_apply, hu]
  simp only [L, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, LinearMap.proj_apply,
    waterRows, Sum.elim_inl, Sum.elim_inr, LinearMap.neg_apply, row, Pi.single_apply, mul_ite,
    mul_neg, mul_sub, mul_one, mul_zero, sum_sub_distrib, sum_neg_distrib] at e
  cases ht : G.head a <;> simp [ht] at e ⊢ <;> unfold δ <;> linarith only [e,hm (.inl a)]

theorem lowerWeight_potentials [Fintype U] (Γ : K → ℝ)
    (hc : ∀ r, G.Closed r → 0 ≤ p (G.treated r, 0)) (hb : G.DryBox)
    (hg : ∀ a, G.Cyclic a → ∀ k, k ≠ G.water → 0 ≤ G.coefficient p a k) :
    ∃ δ : U → ℝ, ∀ a u, G.tail a = .inr u →
      δ u ≤ G.lowerWeight p Γ a + (G.head a).elim (fun _ => 0) δ :=
  G.water_potentials _ (G.no_negative_cycle p Γ hc hb hg)

end Minlp.TreatmentPaths.Plant
