module

public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Order.MonotoneConvergence
public import Mathlib.Topology.Algebra.Monoid
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Pricing treatment histories and closed circulations

For Supplement B, `treatment-path-cuts`. A state is a traversed arc.
Its channels are water and inlet masses, before the treatment at its tail.
Its price already incorporates retention on the outgoing mass columns.
The internal transitions are the split fractions at the head, with any
missing probability assigned to discharge. On source arcs the injection
is the source flow and the retention is one.

The proof prices finite walks directly. It iterates the transition on
the given balances and identifies the limiting inventory as a closed
circulation. This avoids assuming that a recycle chain is transient.
-/

noncomputable section
open Finset Filter Topology

namespace Minlp.TreatmentPaths

variable {U K : Type*} [Fintype U] [Fintype K]

structure Network (U K : Type*) [Fintype U] where
  water : K
  P : U → U → ℝ
  pos : ∀ u v, 0 ≤ P u v
  row : ∀ u, ∑ v, P u v ≤ 1
  keep : U → K → ℝ
  lo : ∀ u k, 0 ≤ keep u k
  hi : ∀ u k, keep u k ≤ 1
  conserve : ∀ u, keep u water = 1

namespace Network

variable (N : Network U K)

/-- Received quantities from the preceding visits. -/
def step (q : U → K → ℝ) (v : U) (k : K) : ℝ :=
  ∑ u, N.P u v * (N.keep u k * q u k)

/-- Pull back linear prices by a single treatment and split. -/
def back (p : U → K → ℝ) (u : U) (k : K) : ℝ :=
  N.keep u k * ∑ v, N.P u v * p v k

def cost (p : U → K → ℝ) (u : U) (γ : K → ℝ) : ℝ := ∑ k, p u k * γ k

def bill (p q : U → K → ℝ) : ℝ := ∑ u, cost p u (q u)

theorem adjoint (p q : U → K → ℝ) : bill (N.back p) q = bill p (N.step q) := by
  unfold bill cost back step
  simp only [mul_sum, sum_mul]
  conv_lhs =>
    arg 2; ext u; rw [sum_comm]
  rw [sum_comm]
  refine sum_congr rfl fun v _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun k _ => sum_congr rfl fun u _ => by ring

def visits (p : U → K → ℝ) : ℕ → U → K → ℝ
  | 0 => 0
  | n+1 => p + N.back (visits p n)

/-- Price of a walk with a specified initial composition. Each `next` step
retains the contaminant fractions and permits repeated visits. -/
inductive Walk (p : U → K → ℝ) : U → (K → ℝ) → ℝ → Prop
  | exit (u γ) (he : ∑ v, N.P u v < 1) : Walk p u γ (cost p u γ)
  | next {u v γ r} (huv : 0 < N.P u v)
      (h : Walk p v (fun k => N.keep u k * γ k) r) : Walk p u γ (cost p u γ + r)

def survive : ℕ → U → ℝ
  | 0 => fun _ => 1
  | n+1 => fun u => ∑ v, N.P u v * survive n v

omit [Fintype K] in
lemma survive_anti (u : U) : Antitone (fun n => N.survive n u) := by
  apply antitone_nat_of_succ_le
  intro n
  induction n generalizing u with
  | zero => simpa [survive] using N.row u
  | succ n ih =>
    simp only [survive]
    exact sum_le_sum fun v _ => mul_le_mul_of_nonneg_left (ih v) (N.pos u v)

lemma visits_succ (p : U → K → ℝ) (n : ℕ) (u : U) (γ : K → ℝ) :
    cost (N.visits p (n+1)) u γ = cost p u γ +
      ∑ v, N.P u v * cost (N.visits p n) v (fun k => N.keep u k * γ k) := by
  simp only [cost, visits, Pi.add_apply, add_mul, sum_add_distrib, back, mul_sum, sum_mul]
  congr 1
  rw [sum_comm]
  exact sum_congr rfl fun v _ => sum_congr rfl fun k _ => by ring

/-- Even an unfinished prefix has a controlled effect. With step prices
at least `-M`, a walk lower bound can lose at most `B` times the probability
of still being in the network after `n` steps, for `B ≥ η + n*M`. -/
theorem prefix_bound (p : U → K → ℝ) (G : K → ℝ) (M : ℝ)
    (hm : ∀ u γ, 0 ≤ γ → γ ≤ G → -M ≤ cost p u γ)
    (n : ℕ) (u : U) (γ : K → ℝ) (hγ : 0 ≤ γ) (hg : γ ≤ G) (η B : ℝ)
    (hb : η + (n : ℝ)*M ≤ B) (hw : ∀ r, N.Walk p u γ r → η ≤ r) :
    η ≤ cost (N.visits p n) u γ + N.survive n u * B := by
  induction n generalizing u γ η with
  | zero => simpa [cost, visits, survive] using hb
  | succ n ih =>
    rw [visits_succ, survive, add_assoc, sum_mul, ← sum_add_distrib, ← sub_le_iff_le_add']
    calc
      η - cost p u γ ≤ (∑ v, N.P u v) * (η - cost p u γ) := by
        rcases (N.row u).eq_or_lt with h | h
        · rw [h, one_mul]
        · simpa using mul_le_mul_of_nonpos_right (N.row u)
            (sub_nonpos.mpr (hw _ (.exit u γ h)))
      _ ≤ _ := by
        rw [sum_mul]
        refine sum_le_sum fun v _ => ?_
        by_cases hz : N.P u v = 0
        · simp [hz]
        have hp := lt_of_le_of_ne (N.pos u v) (Ne.symm hz)
        have hl : 0 ≤ (fun k => N.keep u k * γ k) :=
          fun k => mul_nonneg (N.lo u k) (hγ k)
        have hu : (fun k => N.keep u k * γ k) ≤ G :=
          fun k => (mul_le_of_le_one_left (hγ k) (N.hi u k)).trans (hg k)
        have bound := ih v _ hl hu (η - cost p u γ)
          (by push_cast at hb; linarith [hm u γ hγ hg])
          (fun r h => sub_le_iff_le_add'.mpr (hw _ (.next hp h)))
        rw [mul_assoc, ← mul_add]
        exact mul_le_mul_of_nonneg_left bound hp.le

def remaining (q : U → K → ℝ) : ℕ → U → K → ℝ
  | 0 => q
  | n+1 => N.step (remaining q n)

section Inventory
omit [Fintype K]

lemma step_mono {q q' : U → K → ℝ} (h : q ≤ q') : N.step q ≤ N.step q' :=
  fun v k => sum_le_sum fun u _ => mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (h u k) (N.lo u k)) (N.pos u v)

lemma remaining_nn {q : U → K → ℝ} (hq : 0 ≤ q) (n : ℕ) : 0 ≤ N.remaining q n := by
  induction n with
  | zero => exact hq
  | succ n ih =>
    exact fun v k => sum_nonneg fun u _ => mul_nonneg (N.pos u v)
      (mul_nonneg (N.lo u k) (ih u k))

lemma remaining_anti {q : U → K → ℝ} (hq : N.step q ≤ q) : Antitone (N.remaining q) := by
  apply antitone_nat_of_succ_le
  intro n
  induction n with
  | zero => exact hq
  | succ n ih => exact N.step_mono ih

def residual (q : U → K → ℝ) (u : U) (k : K) := ⨅ n, N.remaining q n u k

lemma converges {q : U → K → ℝ} (hq : 0 ≤ q) (hs : N.step q ≤ q) (u : U) (k : K) :
    Tendsto (fun n => N.remaining q n u k) atTop (𝓝 (N.residual q u k)) :=
  tendsto_atTop_ciInf (fun _ _ h => N.remaining_anti hs h u k)
    ⟨0, by rintro _ ⟨n,rfl⟩; exact N.remaining_nn hq n u k⟩

theorem circulation {q : U → K → ℝ} (hq : 0 ≤ q) (hs : N.step q ≤ q) :
    0 ≤ N.residual q ∧ N.step (N.residual q) = N.residual q := by
  refine ⟨fun u k => ge_of_tendsto (N.converges hq hs u k)
    (Eventually.of_forall fun n => N.remaining_nn hq n u k), ?_⟩
  funext v k
  apply tendsto_nhds_unique _ ((N.converges hq hs v k).comp (tendsto_add_atTop_nat 1))
  exact tendsto_finsetSum _ fun u _ =>
    (tendsto_const_nhds.mul (tendsto_const_nhds.mul (N.converges hq hs u k)))

lemma remaining_shift (q : U → K → ℝ) (n : ℕ) :
    N.remaining (N.step q) n = N.remaining q (n+1) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [remaining, ih]; rfl

def waterSum (q : U → K → ℝ) := ∑ u, q u N.water

lemma survival_sum (q : U → K → ℝ) (n : ℕ) :
    ∑ u, q u N.water * N.survive n u = N.waterSum (N.remaining q n) := by
  induction n generalizing q with
  | zero => simp [survive, waterSum, remaining]
  | succ n ih =>
    rw [← N.remaining_shift, ← ih]
    simp only [survive, step, N.conserve, one_mul, sum_mul, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun v _ => sum_congr rfl fun u _ => by ring

end Inventory

lemma bill_steps (p q : U → K → ℝ) (n : ℕ) :
    bill (N.visits p n) q - bill (N.visits p n) (N.step q) =
    bill p q - bill p (N.remaining q n) := by
  have succ (m : ℕ) (r : U → K → ℝ) :
      bill (N.visits p (m+1)) r = bill p r + bill (N.visits p m) (N.step r) := by
    rw [← adjoint]
    simp only [visits, bill, cost, Pi.add_apply, add_mul, sum_add_distrib]
  induction n generalizing q with
  | zero => simp [bill, cost, visits, remaining]
  | succ n ih =>
    have e := ih (N.step q)
    rw [N.remaining_shift] at e
    rw [succ, succ]
    linarith

variable {N : Network U K} {W : U → ℝ} {c q : U → K → ℝ}

structure Balance (N : Network U K) (W : U → ℝ) (c q : U → K → ℝ) : Prop where
  weights : 0 ≤ W
  sources : 0 ≤ c
  unit : ∀ u, c u N.water = 1
  nonneg : 0 ≤ q
  eq : ∀ u k, q u k = W u * c u k + N.step q u k

namespace Balance

variable (h : N.Balance W c q)
include h

omit [Fintype K] in
lemma decreases : N.step q ≤ q := by
  intro u k
  exact (le_add_of_nonneg_left (mul_nonneg (h.weights u) (h.sources u k))).trans_eq
    (h.eq u k).symm

omit [Fintype K] in
lemma tail (n : ℕ) :
    ∑ u, W u * N.survive n u =
      N.waterSum (N.remaining q n) - N.waterSum (N.remaining q (n+1)) := by
  rw [← N.remaining_shift, ← N.survival_sum, ← N.survival_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun u _ => ?_
  have hw := h.eq u N.water
  rw [h.unit, mul_one] at hw
  rw [hw]
  ring

omit [Fintype K] in
/-- Monotonicity controls a length-weighted unfinished tail by the drop in
inventory over the second half of the expansion. -/
lemma tail_bound (n : ℕ) :
    (n+1 : ℝ)*(∑ u, W u * N.survive (n+(n+1)) u) ≤
      N.waterSum (N.remaining q n) - N.waterSum (N.remaining q (n+(n+1))) := by
  let d (i : ℕ) := N.waterSum (N.remaining q (n+i))
  calc
    _ = ∑ _i ∈ range (n+1), ∑ u, W u * N.survive (n+(n+1)) u := by simp
    _ ≤ ∑ i ∈ range (n+1), (d i - d (i+1)) := by
      refine sum_le_sum fun i hi => ?_
      dsimp only [d]
      rw [← Nat.add_assoc n i 1, ← h.tail]
      exact sum_le_sum fun u _ => mul_le_mul_of_nonneg_left
        (N.survive_anti u (Nat.add_le_add_left (mem_range.mp hi).le n)) (h.weights u)
    _ = _ := by rw [sum_range_sub' d]; simp [d]

lemma cost_steps (p : U → K → ℝ) (n : ℕ) :
    ∑ u, W u * cost (N.visits p n) u (c u) =
      bill p q - bill p (N.remaining q n) := by
  rw [← N.bill_steps]
  simp only [bill, cost, ← sum_sub_distrib, mul_sum]
  refine sum_congr rfl fun u _ => sum_congr rfl fun k _ => ?_
  rw [h.eq u k]
  ring

lemma finite_price (p : U → K → ℝ) (η : U → ℝ) (G : K → ℝ) (M : ℝ)
    (hc : ∀ u, c u ≤ G) (he : ∀ u, η u ≤ M) (hm0 : 0 ≤ M)
    (hm : ∀ u γ, 0 ≤ γ → γ ≤ G → -M ≤ cost p u γ)
    (hw : ∀ u, 0 < W u → ∀ r, N.Walk p u (c u) r → η u ≤ r)
    (n : ℕ) :
    ∑ u, W u * η u ≤ bill p q - bill p (N.remaining q (n+(n+1))) +
      2*M*(N.waterSum (N.remaining q n) - N.waterSum (N.remaining q (n+(n+1)))) := by
  let j := n+(n+1)
  let B := 2*M*(n+1 : ℝ)
  calc
    _ ≤ ∑ u, W u * (cost (N.visits p j) u (c u) + N.survive j u * B) := by
      apply sum_le_sum
      intro u _
      rcases (h.weights u : 0 ≤ W u).eq_or_lt with hz | hp
      · simp [← hz]
      refine mul_le_mul_of_nonneg_left
        (N.prefix_bound p G M hm _ _ _ (h.sources u) (hc u) _ _ ?_ (hw u hp)) hp.le
      dsimp [B, j]
      push_cast
      linarith [he u]
    _ = bill p q - bill p (N.remaining q j) + 2*M*((n+1 : ℝ)*∑ u, W u*N.survive j u) := by
      simp only [mul_add, ← mul_assoc, sum_add_distrib, ← sum_mul, h.cost_steps]
      unfold B
      ring
    _ ≤ _ := add_le_add_right (mul_le_mul_of_nonneg_left (h.tail_bound n)
      (by positivity)) _

/-- Price the source-generated part using every finite walk, allowing any
number of repeats. No uniform exit rate or path length bound is assumed. -/
theorem walk_price (p : U → K → ℝ) (η : U → ℝ)
    (hw : ∀ u, 0 < W u → ∀ r, N.Walk p u (c u) r → η u ≤ r) :
    ∑ u, W u * η u ≤ bill p q - bill p (N.residual q) := by
  let G (k : K) := ∑ u, c u k
  let M := (∑ u, |η u|) + (∑ u, ∑ k, |p u k| * G k)
  have gg (k) : 0 ≤ G k := sum_nonneg fun u _ => h.sources u k
  have gp (u : U) (k : K) : 0 ≤ |p u k| * G k := mul_nonneg (abs_nonneg _) (gg k)
  have hp (u : U) : 0 ≤ ∑ k, |p u k| * G k := sum_nonneg fun k _ => gp u k
  have h₁ : 0 ≤ ∑ u, |η u| := sum_nonneg fun _ _ => abs_nonneg _
  have h₂ : 0 ≤ ∑ u, ∑ k, |p u k| * G k := sum_nonneg fun u _ => hp u
  have hc (u) : c u ≤ G :=
    fun k => single_le_sum (f := fun v => c v k) (fun v _ => h.sources v k) (mem_univ u)
  have he (u) : η u ≤ M := (le_abs_self _).trans
    ((single_le_sum (f := fun v => |η v|) (fun _ _ => abs_nonneg _) (mem_univ u)).trans
      (le_add_of_nonneg_right h₂))
  have hm (u γ) (hγ : 0 ≤ γ) (hg : γ ≤ G) : -M ≤ cost p u γ := by
    rw [neg_le]
    unfold cost
    rw [← sum_neg_distrib]
    refine (sum_le_sum (f := fun k => -(p u k * γ k))
      (g := fun k => |p u k| * G k) ?_).trans ?_
    · intro k _
      exact (neg_mul (p u k) (γ k)) ▸ mul_le_mul (neg_le_abs _) (hg k) (hγ k) (abs_nonneg _)
    · exact (single_le_sum (f := fun v => ∑ k, |p v k| * G k) (fun v _ => hp v)
        (mem_univ u)).trans (le_add_of_nonneg_left h₁)
  have hw' : Tendsto (fun n => N.waterSum (N.remaining q n)) atTop
      (𝓝 (N.waterSum (N.residual q))) :=
    tendsto_finsetSum _ fun u _ => N.converges h.nonneg h.decreases u N.water
  have hp' : Tendsto (fun n => bill p (N.remaining q n)) atTop
      (𝓝 (bill p (N.residual q))) :=
    tendsto_finsetSum _ fun u _ => tendsto_finsetSum _ fun k _ =>
      tendsto_const_nhds.mul (N.converges h.nonneg h.decreases u k)
  have hidx : Tendsto (fun n : ℕ => n+(n+1)) atTop atTop :=
    tendsto_atTop_mono (fun n => Nat.le_add_right n (n+1)) tendsto_id
  have lim := ((tendsto_const_nhds (x := bill p q)).sub (hp'.comp hidx)).add
    ((tendsto_const_nhds (x := 2*M)).mul (hw'.sub (hw'.comp hidx)))
  rw [sub_self, mul_zero, add_zero] at lim
  exact ge_of_tendsto' lim (fun n => h.finite_price p η G M hc he (add_nonneg h₁ h₂) hm hw n)

end Balance

section Support
omit [Fintype K]

/-- A positive stationary component cannot be treated or discharged. It also
remains positive on every transition of positive probability. -/
theorem stationary_support {r : U → K → ℝ} (hr : 0 ≤ r) (he : N.step r = r)
    {u : U} {k : K} (hu : 0 < r u k) :
    N.keep u k = 1 ∧ ∑ v, N.P u v = 1 ∧ ∀ v, 0 < N.P u v → 0 < r v k := by
  let out (w : U) := (∑ v, N.P w v) * (N.keep w k * r w k)
  have h₁ (w : U) : out w ≤ N.keep w k * r w k :=
    mul_le_of_le_one_left (mul_nonneg (N.lo w k) (hr w k)) (N.row w)
  have h₂ (w : U) : N.keep w k * r w k ≤ r w k :=
    mul_le_of_le_one_left (hr w k) (N.hi w k)
  have sum : ∑ w, out w = ∑ v, r v k := by
    simp only [out, sum_mul]
    rw [sum_comm]
    exact congrArg (fun x : U → K → ℝ => ∑ v, x v k) he
  have eq : out u = r u k :=
    (sum_eq_sum_iff_of_le (fun w _ => (h₁ w).trans (h₂ w))).mp sum u (mem_univ u)
  have keep : N.keep u k * r u k = r u k := le_antisymm (h₂ u) (eq ▸ h₁ u)
  have row : (∑ v, N.P u v) * r u k = r u k := by simpa [out, keep] using eq
  refine ⟨mul_right_cancel₀ hu.ne' (keep.trans (one_mul _).symm),
    mul_right_cancel₀ hu.ne' (row.trans (one_mul _).symm), fun v hp => ?_⟩
  have hstep : 0 < N.step r v k :=
    lt_of_lt_of_le (mul_pos hp (show 0 < N.keep u k * r u k from keep.symm ▸ hu))
      (single_le_sum (f := fun w => N.P w v * (N.keep w k * r w k))
        (fun w _ => mul_nonneg (N.pos w v) (mul_nonneg (N.lo w k) (hr w k))) (mem_univ u))
  rwa [he] at hstep

namespace Balance

variable (h : N.Balance W c q)
include h

/-- A closed set containing all dry states receives neither source water
nor transitions from outside. Closure need only hold on wet states. -/
lemma isolated (S : Finset U) (hdry : ∀ u, q u N.water = 0 → u ∈ S)
    (hclosed : ∀ u ∈ S, q u N.water ≠ 0 → ∑ v ∈ S, N.P u v = 1) :
    (∀ v ∈ S, W v = 0) ∧ (∀ u ∉ S, ∀ v ∈ S, N.P u v = 0) := by
  classical
  let out (u : U) := ∑ v ∈ S, N.P u v * q u N.water
  have nn (u : U) : 0 ≤ out u :=
    sum_nonneg fun v _ => mul_nonneg (N.pos u v) (h.nonneg u N.water)
  have closure : ∑ u ∈ S, out u = ∑ u ∈ S, q u N.water := by
    refine sum_congr rfl fun u hu => ?_
    dsimp only [out]
    by_cases hz : q u N.water = 0
    · simp [hz]
    · rw [← sum_mul, hclosed u hu hz, one_mul]
  have eq : ∑ v ∈ S, q v N.water = ∑ v ∈ S, W v + ∑ u, out u := by
    simp only [out]
    rw [sum_comm (s := univ) (t := S), ← sum_add_distrib]
    exact sum_congr rfl fun v _ => by simpa [h.unit, step, N.conserve] using h.eq v N.water
  rw [← sum_sdiff (f := out) (subset_univ S), closure] at eq
  have hW : 0 ≤ ∑ v ∈ S, W v := sum_nonneg fun v _ => h.weights v
  have hO : 0 ≤ ∑ u ∈ univ \ S, out u := sum_nonneg fun u _ => nn u
  constructor
  · exact (sum_eq_zero_iff_of_nonneg (fun v _ => (h.weights v : 0 ≤ W v))).mp (by linarith)
  · intro u hu v hv
    have hz : out u = 0 := (sum_eq_zero_iff_of_nonneg
      (s := univ \ S) (fun w _ => nn w)).mp (by linarith) u (mem_sdiff.mpr ⟨mem_univ _, hu⟩)
    exact (mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg (fun v _ =>
      mul_nonneg (N.pos u v) (h.nonneg u N.water))).mp hz v hv)).resolve_right
        (fun dry => hu (hdry u dry))

/-- The residual keeps whole arc vectors or discards them. This preserves
every homogeneous inlet box, even if a dry arc carries nonzero mass. -/
theorem residual_vectors (v : U) :
    N.residual q v = 0 ∨ (N.residual q v = q v ∧ W v = 0) := by
  classical
  let S := univ.filter fun u => q u N.water = 0 ∨ ∃ k, 0 < N.residual q u k
  obtain ⟨nn, fixed⟩ := N.circulation h.nonneg h.decreases
  have hdry (u) (hu : q u N.water = 0) : u ∈ S :=
    mem_filter.mpr ⟨mem_univ _, Or.inl hu⟩
  have hclosed (u) (hu : u ∈ S) (hwet : q u N.water ≠ 0) : ∑ w ∈ S, N.P u w = 1 := by
    obtain ⟨k, hk⟩ := ((mem_filter.mp hu).2).resolve_left hwet
    obtain ⟨_, he, hpos⟩ := stationary_support nn fixed hk
    refine (sum_subset (subset_univ S) ?_).trans he
    intro w _ hw
    exact le_antisymm (not_lt.mp fun hp =>
      hw (mem_filter.mpr ⟨mem_univ _, Or.inr ⟨k, hpos w hp⟩⟩)) (N.pos u w)
  by_cases hv : v ∈ S
  · obtain ⟨hW, hP⟩ := h.isolated S hdry hclosed
    refine Or.inr ⟨?_, hW v hv⟩
    funext k
    have hold (n : ℕ) (w : U) (hw : w ∈ S) : N.remaining q n w k = q w k := by
      induction n generalizing w with
      | zero => rfl
      | succ n ih =>
        have e := h.eq w k
        rw [hW w hw, zero_mul, zero_add] at e
        refine Eq.trans ?_ e.symm
        rw [remaining]
        refine sum_congr rfl fun u _ => ?_
        by_cases hu : u ∈ S
        · rw [ih u hu]
        · simp [hP u hu w hw]
    exact tendsto_nhds_unique (N.converges h.nonneg h.decreases v k)
      (by simp_rw [hold _ v hv]; exact tendsto_const_nhds)
  · left
    funext k
    exact le_antisymm (not_lt.mp fun hp =>
      hv (mem_filter.mpr ⟨mem_univ _, Or.inr ⟨k, hp⟩⟩)) (nn v k)

end Balance
end Support

/-- Projected cut for a whole family of linear prices. The circulation
test may use any per-arc restrictions that hold for both zero and the given
inventory. It only needs to cover transitions of the chosen feasible splits. -/
theorem Balance.pricing (h : N.Balance W c q) (p : U → K → ℝ) (η : U → ℝ)
    (hw : ∀ u, 0 < W u → ∀ r, N.Walk p u (c u) r → η u ≤ r)
    (hc : ∀ r, 0 ≤ r → N.step r = r →
      (∀ v, r v = 0 ∨ (r v = q v ∧ W v = 0)) → 0 ≤ bill p r) :
    ∑ u, W u * η u ≤ bill p q := by
  obtain ⟨nn, fixed⟩ := N.circulation h.nonneg h.decreases
  exact (h.walk_price p η hw).trans (sub_le_self _ (hc _ nn fixed h.residual_vectors))

omit [Fintype K] in
/-- A stationary vector vanishes on source arcs and on discharging arcs. -/
theorem stationary_internal {r : U → K → ℝ} (hr : 0 ≤ r) (he : N.step r = r)
    {v : U} (hv : (∀ u, N.P u v = 0) ∨ ∑ w, N.P v w < 1) : r v = 0 := by
  funext k
  rcases hv with hs | hd
  · rw [← he]
    simp [step, hs]
  · exact le_antisymm (not_lt.mp fun hp =>
      hd.ne (stationary_support hr he hp).2.1) (hr v k)

end Network

section Splits

/-- Each finite endpoint of the inlet box scales through a split and
treatment. Taking one factor equal to one also covers the concentration
form and the pre-treatment allocation. -/
theorem scale_box {α x l m : ℝ} (ha : 0 ≤ α) (hx : 0 ≤ x) (h : l ≤ m) :
    x * (α * l) ≤ x * (α * m) :=
  mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h ha) hx

/-- Outlet rows from a finite inlet box in the split-fraction form. -/
theorem outlet_box {α x F l h M : ℝ} (ha : 0 ≤ α) (hx : 0 ≤ x)
    (hl : l * F ≤ M) (hh : M ≤ h * F) :
    α * l * (x * F) ≤ x * (α * M) ∧ x * (α * M) ≤ α * h * (x * F) := by
  constructor
  · convert scale_box ha hx hl using 1
    ring
  · convert scale_box ha hx hh using 1
    ring

variable {B : Type*} [Fintype B] [Nonempty B]

/-- Recover proportional fractions from outgoing flows, including a unit
or source with zero throughput. -/
theorem recover_split (f : B → ℝ) (F : ℝ) (hn : 0 ≤ f) (he : ∑ b, f b = F) :
    ∃ x : B → ℝ, 0 ≤ x ∧ ∑ b, x b = 1 ∧ ∀ b, f b = x b * F := by
  classical
  have hf : 0 ≤ F := he ▸ (show 0 ≤ ∑ b, f b from sum_nonneg fun b _ => hn b)
  rcases hf.eq_or_lt with hz | hp
  · obtain ⟨b⟩ := ‹Nonempty B›
    refine ⟨fun a => if a = b then 1 else 0, fun a => ?_, by simp, fun a => ?_⟩
    · simp only [Pi.zero_apply]; split <;> simp
    · rw [← hz, mul_zero]
      exact (sum_eq_zero_iff_of_nonneg (fun i _ => (hn i : 0 ≤ f i))).mp
        (he.trans hz.symm) a (mem_univ a)
  · exact ⟨fun b => f b / F, fun b => div_nonneg (hn b) hp.le,
      by simp only [div_eq_mul_inv, ← sum_mul, he, mul_inv_cancel₀ hp.ne'],
      fun b => (div_mul_cancel₀ _ hp.ne').symm⟩

omit [Fintype K] in
/-- Point inlet and outlet rows reconstruct the split-fraction equations
for every channel using a single split. The same statement with retention
one covers a source. Water and inlet balances are taken as given. -/
theorem point_split (f : B → ℝ) (F : ℝ) (m : B → K → ℝ) (M c α : K → ℝ)
    (hn : 0 ≤ f) (he : ∑ b, f b = F) (hin : ∀ k, M k = c k * F) :
    (∀ b k, m b k = α k * c k * f b) ↔
      ∃ x : B → ℝ, 0 ≤ x ∧ ∑ b, x b = 1 ∧ (∀ b, f b = x b * F) ∧
        ∀ b k, m b k = x b * (α k * M k) := by
  constructor
  · intro h
    obtain ⟨x,hx,hs,hf⟩ := recover_split f F hn he
    refine ⟨x,hx,hs,hf,fun b k => ?_⟩
    rw [h, hin, hf]
    ring
  · rintro ⟨x,_,_,hf,hm⟩ b k
    rw [hm, hin, hf]
    ring

end Splits

section Master
open Network

variable {I J S : Type*} [Fintype I] [Fintype J] [Fintype S]

def boxValue (p l h : J → ℝ) := ∑ j, min (l j * p j) (h j * p j)

lemma box_le {x l h : J → ℝ} (p : J → ℝ) (hl : l ≤ x) (hh : x ≤ h) :
    boxValue p l h ≤ ∑ j, x j * p j := by
  refine sum_le_sum fun j _ => ?_
  rcases le_total 0 (p j) with hp | hp
  · exact min_le_of_left_le (mul_le_mul_of_nonneg_right (hl j) hp)
  · exact min_le_of_right_le (mul_le_mul_of_nonpos_right (hh j) hp)

lemma price_rows (w q : U → K → ℝ) (A : I → U → K → ℝ) (φ : I → ℝ) :
    bill (fun u k => w u k + ∑ i, φ i * A i u k) q =
      bill w q + ∑ i, φ i * bill (A i) q := by
  simp only [bill, cost, add_mul, sum_add_distrib, sum_mul, mul_sum, mul_assoc]
  congr 1
  conv_lhs =>
    arg 2; ext u; rw [sum_comm]
  rw [sum_comm]

/-- Side-row bound for arbitrary finite supply and auxiliary boxes. Use
the pricing cut after grouping the injections by their common source.
Rows with a zero multiplier need not be present in the relaxation. -/
theorem side_bound (q w : U → K → ℝ) (A : I → U → K → ℝ)
    (B : I → J → ℝ) (r φ : I → ℝ) (η W a b : S → ℝ) (v y l h : J → ℝ)
    (hφ : 0 ≤ φ) (ha : a ≤ W) (hb : W ≤ b) (hl : l ≤ y) (hh : y ≤ h)
    (hrow : ∀ i, 0 < φ i → bill (A i) q + ∑ j, y j * B i j ≤ r i)
    (hcut : ∑ s, W s * η s ≤ bill (fun u k => w u k + ∑ i, φ i * A i u k) q) :
    boxValue η a b + boxValue (fun j => v j + ∑ i, φ i * B i j) l h -
      ∑ i, φ i * r i ≤ bill w q + ∑ j, y j * v j := by
  rw [price_rows] at hcut
  have aux := box_le (fun j => v j + ∑ i, φ i * B i j) hl hh
  simp only [mul_add, sum_add_distrib, mul_sum] at aux
  rw [sum_comm (s := univ) (t := univ) (f := fun j i => y j * (φ i * B i j))] at aux
  have hrs : (∑ i, φ i * bill (A i) q) + (∑ i, ∑ j, y j * (φ i * B i j)) ≤
      ∑ i, φ i * r i := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun i _ => ?_
    rcases (hφ i : 0 ≤ φ i).eq_or_lt with hz | hp
    · simp [← hz]
    have e := mul_le_mul_of_nonneg_left (hrow i hp) hp.le
    simpa only [mul_add, mul_sum, mul_left_comm (φ i)] using e
  linarith only [aux, hrs, (box_le η ha hb).trans hcut]

/-- For nonnegative supplies, improving the certified walk prices to at
least the linking prices closes the bound whenever the restricted master
has matching primal and dual values. -/
theorem master_exact (σ η a b : S → ℝ) (C lifted restricted : ℝ)
    (ha : 0 ≤ a) (hb : a ≤ b) (hη : σ ≤ η)
    (dual : restricted = boxValue σ a b + C)
    (lower : boxValue η a b + C ≤ lifted) (upper : lifted ≤ restricted) :
    lifted = restricted ∧ boxValue η a b + C = lifted := by
  have mono : boxValue σ a b ≤ boxValue η a b :=
    sum_le_sum fun s _ => min_le_min (mul_le_mul_of_nonneg_left (hη s) (ha s))
      (mul_le_mul_of_nonneg_left (hη s) (ha.trans hb s))
  constructor <;> linarith only [mono, lower, upper, dual]

/-- Water potentials cancel on any nonnegative circulation, including
the incidence vector of a directed cycle. The deduction accounts for
nonnegative upper-bound terms in the reduced costs. -/
theorem cycle_price [DecidableEq U] (t κ penalty : I → ℝ) (src dst : I → U) (π : U → ℝ)
    (ht : 0 ≤ t) (hp : 0 ≤ penalty)
    (balance : ∀ u, ∑ i, (if src i = u then t i else 0) =
                         ∑ i, (if dst i = u then t i else 0))
    (reduced : ∀ i, 0 < t i → 0 ≤ κ i + π (dst i) - π (src i) - penalty i) :
    0 ≤ ∑ i, t i * κ i := by
  classical
  have potentials (e : I → U) : (∑ i, t i * π (e i)) =
      ∑ u, (∑ i, (if e i = u then t i else 0)) * π u := by
    simp only [sum_mul, ite_mul, zero_mul]
    rw [sum_comm (s := univ) (t := univ) (f := fun u i => if e i = u then t i * π u else 0)]
    simp
  have cost : (∑ i, t i * π (src i)) ≤ (∑ i, t i * κ i) + ∑ i, t i * π (dst i) := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun i _ => ?_
    rcases (ht i : 0 ≤ t i).eq_or_lt with hz | hpos
    · simp [← hz]
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (sub_nonneg.mp
      ((show 0 ≤ penalty i from hp i).trans (sub_nonneg.mp (reduced i hpos)))) hpos.le
  rw [potentials src, potentials dst] at cost
  simp_rw [balance] at cost
  linarith only [cost]

end Master
end Minlp.TreatmentPaths
