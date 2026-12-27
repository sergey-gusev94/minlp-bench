module

public import Minlp.TreatmentPaths
public import Minlp.WalkSum

@[expose] public section

/-!
# Finite support for treatment histories

The arc model is the one in `TreatmentPaths`. Each walk vector records
traversals and masses before retention at the tail of each arc. The
retained arc masses follow by a linear map. A separate tag records the
source arc so that compressing a mixture also preserves each supply.

Complete paths are summed according to their exact lengths. The fraction
of unfinished paths times their length bounds the visits omitted from
each finite sum. Its convergence follows from the inventory bound in
`TreatmentPaths`, with no transience assumption on the whole network.
-/

noncomputable section
open Finset Filter Topology
open scoped Classical

namespace Minlp.TreatmentPaths.Network

variable {U K : Type*} [Fintype U] (N : Network U K)

/-- A complete path with its vector of quantities before treatment. Its first visit
contributes γ to arc u. Repeated visits to that arc are additive. -/
inductive History : U → (K → ℝ) → (U → K → ℝ) → Prop
  | exit (u γ) (he : ∑ v, N.P u v < 1) : History u γ (Pi.single u γ)
  | next {u v γ x} (huv : 0 < N.P u v)
      (h : History v (fun k => N.keep u k * γ k) x) :
      History u γ (Pi.single u γ + x)

private def prefixMap (u : U) (γ : K → ℝ) :
    (U → K → ℝ) × ℝ →ₗ[ℝ] (U → K → ℝ) × ℝ :=
  let A := LinearMap.fst ℝ (U → K → ℝ) ℝ
  let B := LinearMap.snd ℝ (U → K → ℝ) ℝ
  ((B.smulRight (Pi.single u γ)) + A).prod B

omit [Fintype U] in
private theorem prefix_apply (u : U) (γ : K → ℝ) (d : (U → K → ℝ) × ℝ) :
    prefixMap u γ d = (d.2 • (Pi.single u γ : U → K → ℝ) + d.1, d.2) := rfl

/-- Mixture of paths with exactly n transitions and a final discharge. -/
private def exactLength : ℕ → U → (K → ℝ) → (U → K → ℝ) × ℝ
  | 0, u, γ => (1 - ∑ v, N.P u v) • (Pi.single u γ, 1)
  | n+1, u, γ => ∑ v, N.P u v • prefixMap u γ
      (exactLength n v (fun k => N.keep u k * γ k))

/-- The linear map may prepend any fixed sequence of visits and tag
the starting arc. A forbidden transition contributes zero. -/
private theorem exact_mem {E : Type*} [AddCommGroup E] [Module ℝ E] (C : PointedCone ℝ E)
    (n : ℕ) (u : U) (γ : K → ℝ) (L : (U → K → ℝ) × ℝ →ₗ[ℝ] E)
    (h : ∀ x, N.History u γ x → L (x, 1) ∈ C) :
    L (N.exactLength n u γ) ∈ C := by
  induction n generalizing u γ L with
  | zero =>
    rw [exactLength, map_smul]
    rcases (N.row u).eq_or_lt with eq | lt
    · simp [eq]
    exact C.smul_mem (sub_nonneg.mpr lt.le) (h _ (.exit u γ lt))
  | succ n ih =>
    rw [exactLength, map_sum]
    refine C.sum_mem fun v _ => ?_
    rw [map_smul]
    rcases (N.pos u v).eq_or_lt with eq | lt
    · simp [← eq]
    apply C.smul_mem lt.le
    apply ih v _ (L.comp (prefixMap u γ))
    intro x hx
    simpa only [LinearMap.comp_apply, prefix_apply, one_smul] using h _ (.next lt hx)

/-- Paths terminate after at most n visits. -/
private def completed (n : ℕ) (u : U) (γ : K → ℝ) :=
  ∑ j ∈ range n, N.exactLength j u γ

private theorem completed_succ (n : ℕ) (u : U) (γ : K → ℝ) :
    N.completed (n+1) u γ =
      (∑ v, N.P u v • prefixMap u γ (N.completed n v (fun k => N.keep u k * γ k))) +
      (1 - ∑ v, N.P u v) • (Pi.single u γ, 1) := by
  unfold completed
  rw [sum_range_succ']
  simp only [exactLength, map_sum, smul_sum]
  rw [sum_comm]

private theorem discharge (n : ℕ) (u : U) (γ : K → ℝ) :
    (N.completed n u γ).2 = 1 - N.survive n u := by
  induction n generalizing u γ with
  | zero => simp [completed, survive]
  | succ n ih =>
    simp only [completed_succ, Prod.snd_add, Prod.snd_sum, Prod.smul_snd, prefix_apply,
      ih, survive, smul_eq_mul, mul_sub, mul_one, sum_sub_distrib]
    ring

private theorem count_succ (n : ℕ) (u : U) (γ : K → ℝ) (v : U) (k : K) :
    (N.completed (n+1) u γ).1 v k =
      (1 - N.survive (n+1) u) * ((Pi.single u γ : U → K → ℝ) v k) +
      ∑ w, N.P u w * (N.completed n w (fun i => N.keep u i * γ i)).1 v k := by
  rw [completed_succ]
  simp only [Prod.fst_add, Prod.fst_sum, Prod.smul_fst, Pi.add_apply, Finset.sum_apply, Pi.smul_apply,
    prefix_apply, discharge, smul_eq_mul, mul_add, sum_add_distrib, ← mul_assoc, ← sum_mul,
    mul_sub, mul_one, sum_sub_distrib, survive]
  ring

theorem survive_nonneg (n : ℕ) (u : U) : 0 ≤ N.survive n u := by
  induction n generalizing u with
  | zero => simp [survive]
  | succ n ih =>
    rw [survive]
    exact sum_nonneg fun v _ => mul_nonneg (N.pos u v) (ih v)

variable [Fintype K]

private def test (v : U) (k : K) : U → K → ℝ := Pi.single v (Pi.single k 1)

omit [Fintype U] in
private theorem cost_test (u : U) (γ : K → ℝ) (v : U) (k : K) :
    cost (test v k) u γ = (Pi.single u γ : U → K → ℝ) v k := by
  by_cases e : u = v
  · subst u
    simp [cost, test, Pi.single_apply]
  simp [cost, test, e, Ne.symm e]

private theorem bill_test (r : U → K → ℝ) (v : U) (k : K) :
    bill (test v k) r = r v k := by
  simp [bill, cost_test, Pi.single_apply, ite_apply]

/-- The weighted visits omitted from the mixture of completed paths
are bounded by length times the chance of failing to leave. -/
private theorem leftover (n : ℕ) (u : U) (γ : K → ℝ) (v : U) (k : K) (G : ℝ)
    (h₀ : 0 ≤ γ k) (hg : γ k ≤ G) :
    let d := cost (N.visits (test v k) n) u γ - (N.completed n u γ).1 v k
    0 ≤ d ∧ d ≤ n * G * N.survive n u := by
  induction n generalizing u γ with
  | zero => simp [cost, visits, completed]
  | succ n ih =>
    let y := (Pi.single u γ : U → K → ℝ) v k
    let b (i : K) := N.keep u i * γ i
    let D (w : U) := cost (N.visits (test v k) n) w b - (N.completed n w b).1 v k
    have hy : 0 ≤ y ∧ y ≤ G := by
      by_cases he : v = u
      · simpa [he, y] using And.intro h₀ hg
      · simpa [he, y] using h₀.trans hg
    have hb : 0 ≤ b k := mul_nonneg (N.lo u k) h₀
    have hb' : b k ≤ G := (mul_le_of_le_one_left h₀ (N.hi u k)).trans hg
    have hd (w) : 0 ≤ D w ∧ D w ≤ n * G * N.survive n w := ih w b hb hb'
    have hs := N.survive_nonneg (n+1) u
    dsimp only
    rw [visits_succ, cost_test, count_succ, show _ - ((1 - N.survive (n+1) u) * y +
        ∑ w, N.P u w * (N.completed n w b).1 v k) =
        N.survive (n+1) u * y + ∑ w, N.P u w * D w from by
      simp only [D, mul_sub, sum_sub_distrib, y, b]
      ring]
    refine ⟨add_nonneg (mul_nonneg hs hy.1)
      (sum_nonneg fun w _ => mul_nonneg (N.pos u w) (hd w).1), ?_⟩
    calc
      _ ≤ N.survive (n+1) u * G + ∑ w, N.P u w * (n * G * N.survive n w) :=
        add_le_add (mul_le_mul_of_nonneg_left hy.2 hs)
          (sum_le_sum fun w _ => mul_le_mul_of_nonneg_left (hd w).2 (N.pos u w))
      _ = _ := by
        simp only [survive, mul_left_comm (N.P u _) ((n : ℝ) * G), ← mul_sum]
        push_cast
        ring

private def tag (u : U) :
    (U → K → ℝ) × ℝ →ₗ[ℝ] (U → K → ℝ) × (U → ℝ) :=
  LinearMap.id.prodMap (LinearMap.single ℝ (fun _ : U => ℝ) u)

private def layer (W : U → ℝ) (c : U → K → ℝ) (n : ℕ) :=
  ∑ u, W u • tag u (N.exactLength n u (c u))

variable {N : Network U K} {W : U → ℝ} {c q : U → K → ℝ}

namespace Balance

variable (h : N.Balance W c q)
include h

omit [Fintype K] in
private theorem water_limit :
    Tendsto (fun n => N.waterSum (N.remaining q n)) atTop
      (𝓝 (N.waterSum (N.residual q))) :=
  tendsto_finsetSum _ fun u _ => N.converges h.nonneg h.decreases u N.water

omit [Fintype K] in
private theorem tail_scaled :
    Tendsto (fun n : ℕ => (n : ℝ) * ∑ u, W u * N.survive n u) atTop (𝓝 0) := by
  have hi : Tendsto (fun n : ℕ => n + (n + 1)) atTop atTop :=
    tendsto_atTop_mono (fun n => Nat.le_add_right n (n+1)) tendsto_id
  have hj := Nat.tendsto_div_const_atTop (by decide : (3 : ℕ) ≠ 0)
  have ht := (tendsto_const_nhds (x := (3 : ℝ))).mul
    ((h.water_limit.sub (h.water_limit.comp hi)).comp hj)
  rw [sub_self, mul_zero] at ht
  refine squeeze_zero' (Eventually.of_forall fun n => mul_nonneg (Nat.cast_nonneg _)
    (sum_nonneg fun u _ => mul_nonneg (h.weights u) (N.survive_nonneg n u))) ?_ ht
  filter_upwards [eventually_ge_atTop 1] with n hn
  let m := n / 3
  have em : m + (m+1) ≤ n := by unfold m; omega
  have en : (n : ℝ) ≤ 3 * (m + 1 : ℝ) := by
    exact_mod_cast (show n ≤ 3 * (m+1) by unfold m; omega)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (h.tail_bound m) (by norm_num : (0:ℝ) ≤ 3))
  rw [← mul_assoc]
  refine mul_le_mul en ?_ (sum_nonneg fun u _ =>
    mul_nonneg (h.weights u) (N.survive_nonneg n u)) (by positivity)
  exact sum_le_sum fun u _ => mul_le_mul_of_nonneg_left (N.survive_anti u em) (h.weights u)

omit [Fintype K] in
private theorem source_limit (v : U) :
    Tendsto (fun n => W v * (1 - N.survive n v)) atTop (𝓝 (W v)) := by
  have ht : Tendsto (fun n => ∑ u, W u * N.survive n u) atTop (𝓝 0) := by
    simp_rw [h.tail]
    simpa only [sub_self, Function.comp_def] using h.water_limit.sub
      (h.water_limit.comp (tendsto_add_atTop_nat 1))
  have hh : Tendsto (fun n => W v * N.survive n v) atTop (𝓝 0) :=
    squeeze_zero (fun n => mul_nonneg (h.weights v) (N.survive_nonneg n v))
      (fun n => single_le_sum (f := fun u => W u * N.survive n u)
        (fun u _ => mul_nonneg (h.weights u) (N.survive_nonneg n u)) (mem_univ v)) ht
  simpa only [mul_sub, mul_one, sub_zero] using (tendsto_const_nhds (x := W v)).sub hh

private theorem inventory_limit (v : U) (k : K) :
    Tendsto (fun n => ∑ u, W u * (N.completed n u (c u)).1 v k) atTop
      (𝓝 (q v k - N.residual q v k)) := by
  let G := ∑ u, c u k
  let D (n : ℕ) (u : U) := cost (N.visits (test v k) n) u (c u) -
    (N.completed n u (c u)).1 v k
  have hd (n : ℕ) (u : U) : 0 ≤ D n u ∧ D n u ≤ n * G * N.survive n u :=
    N.leftover n u (c u) v k G (h.sources u k)
      (single_le_sum (f := fun w => c w k) (fun w _ => h.sources w k) (mem_univ u))
  have hG := (tendsto_const_nhds (x := G)).mul h.tail_scaled
  rw [mul_zero] at hG
  have he : Tendsto (fun n => ∑ u, W u * D n u) atTop (𝓝 0) := by
    refine squeeze_zero (fun n => sum_nonneg fun u _ =>
      mul_nonneg (h.weights u) (hd n u).1) ?_ hG
    intro n
    simp only [mul_sum]
    exact sum_le_sum fun u _ => (mul_le_mul_of_nonneg_left (hd n u).2 (h.weights u)).trans_eq
      (by ring)
  have ht := ((tendsto_const_nhds (x := q v k)).sub
    (N.converges h.nonneg h.decreases v k)).sub he
  simpa only [D, mul_sub, sum_sub_distrib, h.cost_steps, bill_test, sub_sub_cancel, sub_zero]
    using ht

private theorem layer_limit :
    Tendsto (fun n => ∑ j ∈ range n, N.layer W c j) atTop (𝓝 (q - N.residual q, W)) := by
  have hl (n : ℕ) : ∑ j ∈ range n, N.layer W c j =
      ∑ u, W u • tag u (N.completed n u (c u)) := by
    simp only [layer, completed, map_sum, smul_sum]
    rw [sum_comm]
  simp_rw [hl]
  refine Tendsto.prodMk_nhds
    (mx := fun n => (∑ u, W u • tag u (N.completed n u (c u))).1)
    (my := fun n => (∑ u, W u • tag u (N.completed n u (c u))).2) ?_ ?_
  · refine tendsto_pi_nhds.mpr fun v => tendsto_pi_nhds.mpr fun k => ?_
    simpa only [Prod.fst_sum, Prod.smul_fst, tag, LinearMap.prodMap_apply, LinearMap.id_apply,
      Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.sub_apply] using h.inventory_limit v k
  · refine tendsto_pi_nhds.mpr fun v => ?_
    simpa [Prod.snd_sum, Prod.smul_snd, tag, Finset.sum_apply, discharge, Pi.single_apply]
      using h.source_limit v

/-- The original inventory is a stationary residual and a finite mixture
of terminating histories. The weights reproduce each source arc supply,
including zero supplies. All histories start on positive injections. -/
theorem decomposition :
    ∃ (F : Finset ((U → K → ℝ) × (U → ℝ))) (w : ((U → K → ℝ) × (U → ℝ)) → ℝ),
      (∀ x ∈ F, ∃ u, 0 < W u ∧ N.History u (c u) x.1 ∧ x.2 = Pi.single u 1) ∧
      (∀ x, 0 ≤ w x) ∧ q = N.residual q + ∑ x ∈ F, w x • x.1 ∧
      W = ∑ x ∈ F, w x • x.2 := by
  let s := {x : (U → K → ℝ) × (U → ℝ) |
    ∃ u, 0 < W u ∧ N.History u (c u) x.1 ∧ x.2 = Pi.single u 1}
  let C := PointedCone.hull ℝ s
  have hm (n) : N.layer W c n ∈ C := by
    apply C.sum_mem
    intro u _
    rcases (h.weights u : 0 ≤ W u).eq_or_lt with hz | hp
    · simp [← hz]
    apply C.smul_mem hp.le
    apply N.exact_mem
    exact fun x hx => PointedCone.subset_hull (s := s) ⟨u, hp, hx, rfl⟩
  obtain ⟨F, w, hF, hw, he⟩ := finite_walks (sum_mem_hull h.layer_limit hm)
  refine ⟨F, w, hF, hw, ?_, ?_⟩
  · have hf := congrArg Prod.fst he
    simp only [Prod.fst_sum, Prod.smul_fst] at hf
    rw [hf, add_sub_cancel]
  · simpa only [Prod.snd_sum, Prod.smul_snd] using congrArg Prod.snd he.symm

end Balance

private theorem bill_one (p : U → K → ℝ) (u : U) (γ : K → ℝ) :
    bill p (Pi.single u γ) = cost p u γ := by
  unfold bill
  rw [sum_eq_single u]
  · rw [Pi.single_eq_same]
  · intro v _ h
    simp [cost, h]
  · simp

private theorem bill_add (p x y : U → K → ℝ) :
    bill p (x+y) = bill p x + bill p y := by
  simp only [bill, cost, Pi.add_apply, mul_add, sum_add_distrib]

/-- The walk prices in `TreatmentPaths` are exactly the linear images
of the histories used in the decomposition. -/
theorem walk_iff_history (p : U → K → ℝ) (u : U) (γ : K → ℝ) (r : ℝ) :
    N.Walk p u γ r ↔ ∃ x, N.History u γ x ∧ bill p x = r := by
  constructor
  · intro hw
    induction hw with
    | exit u γ he => exact ⟨_, .exit u γ he, bill_one p u γ⟩
    | next huv _ ih =>
      obtain ⟨x, hx, he⟩ := ih
      exact ⟨_, .next huv hx, by rw [bill_add, bill_one, he]⟩
  · rintro ⟨x, hx, rfl⟩
    induction hx with
    | exit u γ he => rw [bill_one]; exact .exit u γ he
    | next huv _ ih => rw [bill_add, bill_one]; exact .next huv ih


/-- Recover the arc masses after treatment. This linear map leaves water
unchanged and commutes with the finite mixture in `Balance.decomposition`. -/
def retained (N : Network U K) : (U → K → ℝ) →ₗ[ℝ] (U → K → ℝ) where
  toFun q u k := N.keep u k * q u k
  map_add' a b := by ext u k; exact mul_add _ _ _
  map_smul' a b := by ext u k; exact mul_left_comm _ _ _

end Minlp.TreatmentPaths.Network
