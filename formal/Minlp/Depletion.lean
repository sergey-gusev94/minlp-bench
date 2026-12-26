module

public import Minlp.TerminalBound
public import Mathlib.LinearAlgebra.Matrix.Irreducible.Defs
public import Mathlib.Analysis.Convex.Jensen
public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Logarithmic depletion bound

The exact-point theorem in `report/topics/nuclear-root-bounds/details.tex`.
Reload conservation gives a lower bound on the weighted log loss. The
dynamics give an upper bound after multiplication by the terminal eigenvalue.
No division by a stage eigenvalue is required.
-/

noncomputable section
open Finset Real
namespace Minlp.Depletion

open Minlp.TerminalBound
variable {I : Type*} [Fintype I] {K F b : ℝ} {T : ℕ}

/-- The stage factor used to turn fuel loss into a log-loss majorant. -/
def factor (θ : ℝ) : ℝ := 1 + θ / (2 * (1 - θ))

theorem log_loss_le {x θ : ℝ} (hx : 0 ≤ x) (h : x ≤ θ) (hθ : θ < 1) :
    -log (1 - x) ≤ factor θ * x := by
  have hx1 := h.trans_lt hθ
  have tail := (hasSum_nat_add_iff' 1).mpr
    (hasSum_pow_div_log_of_abs_lt_one (by rwa [abs_of_nonneg hx] : |x| < 1))
  have bound := (hasSum_geometric_of_lt_one hx hx1).mul_left (x^2 / 2)
  have ht := hasSum_le (fun n : ℕ => calc
    x ^ (n + 1 + 1) / (↑(n + 1) + 1 : ℝ) ≤ x ^ (n + 1 + 1) / 2 :=
      div_le_div_of_nonneg_left (by positivity) (by norm_num) (by push_cast; linarith)
    _ = x^2 / 2 * x^n := by rw [pow_succ, pow_succ]; ring) tail bound
  simp only [sum_range_one, pow_one, Nat.cast_zero, zero_add, div_one] at ht
  have hc : factor x ≤ factor θ :=
    add_le_add_right (div_le_div₀ (hx.trans h) h (by linarith) (by linarith)) _
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hc hx)
  unfold factor
  rw [show (1 + x / (2 * (1 - x))) * x = x + x^2 / 2 * (1-x)⁻¹ by
    rw [div_mul_eq_div_div, div_eq_mul_inv (x / 2)]; ring]
  linarith

/-- Truncating the positive series gives a certified denominator at every order. -/
def partialLog (z : ℝ) (m : ℕ) := ∑ q ∈ range m, z^(q+1) / (q + 1 : ℝ)

theorem partialLog_bounds {z : ℝ} (hz : 0 < z) (hu : z < 1) {m : ℕ} (hm : 0 < m) :
    0 < partialLog z m ∧ partialLog z m ≤ -log (1-z) := by
  have hsum := hasSum_pow_div_log_of_abs_lt_one (by rwa [abs_of_pos hz] : |z| < 1)
  exact ⟨sum_pos (fun _ _ => by positivity) (nonempty_range_iff.mpr hm.ne'),
    sum_le_hasSum _ (fun _ _ => by positivity) hsum⟩

/-- Exact conservative reload. Fractional weights are allowed. -/
structure Reload (V : I → ℝ) (K F : ℝ) (initial terminal : I → ℝ) where
  f : I → ℝ
  R : I → I → ℝ
  fresh : ∀ i, 0 ≤ f i
  donor : ∀ i j, 0 ≤ R i j
  row : ∀ i, f i + ∑ j, R i j = 1
  cap : ∀ j, ∑ i, V i * R i j ≤ V j
  volume : ∑ i, V i * f i = F
  reload : ∀ i, initial i = K * f i + ∑ j, R i j * terminal j

namespace Reload
variable {V initial terminal : I → ℝ} (r : Reload V K F initial terminal)

/-- The type-average formulation induces a conservative reload when old
types have distinct predecessors. The fresh volume is the number of fresh types. -/
def ofTypes {J : Type*} [Fintype J] [DecidableEq J] (fresh old : Finset J)
    (pred : J → J) (y : I → J → ℝ) (hv : ∀ i, 0 ≤ V i) (hy : ∀ i j, 0 ≤ y i j)
    (hd : Disjoint fresh old) (hU : fresh ∪ old = univ)
    (hinj : Set.InjOn pred old) (hrow : ∀ i, ∑ j, y i j = 1)
    (hvol : ∀ j, ∑ i, V i * y i j = 1)
    (hstart : ∀ i, initial i = K * (∑ g ∈ fresh, y i g) +
      ∑ h ∈ old, y i h * ∑ j, (V j * y j (pred h)) * terminal j) :
    Reload V K fresh.card initial terminal where
  f i := ∑ g ∈ fresh, y i g
  R i j := ∑ h ∈ old, y i h * (V j * y j (pred h))
  fresh i := sum_nonneg fun j _ => hy i j
  donor i j := sum_nonneg fun h _ => mul_nonneg (hy i h) (mul_nonneg (hv j) (hy j _))
  row i := by
    rw [sum_comm (s := univ) (t := old)]
    simp_rw [← mul_sum, hvol, mul_one]
    rw [← sum_union hd, hU, hrow]
  cap j := by
    simp_rw [mul_sum,← mul_assoc]
    rw [sum_comm]
    simp_rw [← sum_mul,hvol,one_mul]
    rw [← mul_sum]
    have hs : ∑ h ∈ old, y j (pred h) ≤ 1 := by
      rw [← sum_image hinj,← hrow j]
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun h _ _ => hy j h
    exact mul_le_of_le_one_right (hv j) hs
  volume := by
    simp_rw [mul_sum]
    rw [sum_comm]
    simp [hvol]
  reload i := by
    rw [hstart i]
    congr 1
    simp_rw [sum_mul,mul_sum,mul_assoc]
    rw [sum_comm]

/-- Discarded mass at each donor. -/
def discarded (j : I) : ℝ := V j - ∑ i, V i * r.R i j

theorem balance (g : I → ℝ) (k : ℝ) :
    ∑ i, V i * (k * r.f i + ∑ j, r.R i j * g j - g i) =
      F * k - ∑ j, r.discarded j * g j := by
  have trans : (∑ i, V i * ∑ j, r.R i j * g j) =
      ∑ j, (∑ i, V i * r.R i j) * g j := by
    simp_rw [mul_sum, sum_mul, mul_assoc]
    rw [sum_comm]
  simp_rw [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib]
  rw [trans]
  simp_rw [discarded, sub_mul, sum_sub_distrib, ← r.volume, sum_mul, mul_comm k, mul_assoc]
  ring

theorem mass : ∑ i, r.discarded i = F := by
  have h := r.balance (fun _ => 1) 1
  simp [r.row] at h
  exact (sub_eq_zero.mp h.symm).symm

include r in
theorem log_lower (hv : ∀ i, 0 ≤ V i) (hK : 0 < K) (hF : 0 < F)
    (ht : ∀ i, 0 < terminal i)
    (hb : b ≤ ∑ i, V i * (initial i - terminal i)) :
    F * log (K / (K - b/F)) ≤ ∑ i, V i * (log (initial i) - log (terminal i)) := by
  have hd (i : I) : 0 ≤ r.discarded i := sub_nonneg.mpr (r.cap i)
  have hm : 0 < ∑ i, r.discarded i := r.mass.symm ▸ hF
  have hsum : 0 < ∑ i, r.discarded i * terminal i := by
    obtain ⟨i, hi, hp⟩ := exists_ne_zero_of_sum_ne_zero hm.ne'
    exact sum_pos' (fun j _ => mul_nonneg (hd j) (ht j).le) ⟨i, hi, mul_pos ((hd i).lt_of_ne hp.symm) (ht _)⟩
  have lower : (∑ i, r.discarded i * terminal i) / F ≤ K - b/F := by
    rw [div_le_iff₀ hF, sub_mul, div_mul_cancel₀ _ hF.ne']
    simp_rw [r.reload] at hb
    rw [r.balance] at hb
    linarith
  have jensen := strictConcaveOn_log_Ioi.concaveOn.le_map_centerMass (p := terminal)
    (fun i _ => hd i) hm (fun i _ => ht i)
  simp only [centerMass, Function.comp_apply, smul_eq_mul, r.mass, ← div_eq_inv_mul] at jensen
  have hp := div_pos hsum hF
  have hlog := (div_le_iff₀ hF).mp (jensen.trans (log_le_log hp lower))
  rw [log_div hK.ne' (hp.trans_le lower).ne']
  calc
    _ ≤ F * log K - ∑ i, r.discarded i * log (terminal i) := by linarith
    _ = _ := (r.balance (fun i => log (terminal i)) (log K)).symm
    _ ≤ _ := by
      refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (sub_le_sub_right ?_ _) (hv i)
      have row := strictConcaveOn_log_Ioi.concaveOn.map_add_sum_le (p := terminal) (q := K)
        (fun j _ => r.donor i j) (r.row i) (fun j _ => ht j) (r.fresh i) hK
      rw [r.reload i]
      simpa only [smul_eq_mul, mul_comm (r.f i)] using row
end Reload


/-- A burn cycle with a conservative reload. The numbers `δ t` can be any
lower bounds on all ratios `V i * a t i / W t i`. In particular they can
be the exact per-stage minima. The support bound `D t` need only hold on
normalized nonnegative powers under the stage caps. -/
structure Model (I : Type*) [Fintype I] (T : ℕ) extends Cycle I T where
  V : I → ℝ
  K : ℝ
  F : ℝ
  W : ℕ → I → ℝ
  φ : ℕ → I → ℝ
  G : ℕ → I → I → ℝ
  Λ : ℕ → ℝ
  ℓ : ℕ → I → ℝ
  δ : ℕ → ℝ
  Γ : ℕ → ℝ
  D : ℕ → ℝ
  nonempty : 0 < T
  fresh_pos : 0 < K
  volume_pos : 0 < F
  volume_weight : ∀ i, 0 ≤ V i
  conservative : Reload V K F (k 0) (k T)
  fuel_floor : ∀ t < T, ∀ i, 0 < ℓ t i ∧ ℓ t i ≤ k t i
  ratio : ∀ t < T, ∀ i, a t i * c t i / ℓ t i < 1
  product : ∀ t < T, ∀ i, p t i = k t i * φ t i
  flux : ∀ t < T, ∀ i, 0 ≤ φ t i
  normalized : ∀ t < T, ∑ i, W t i * p t i = 1
  lower : ∀ t < T, ∀ i, δ t * W t i ≤ V i * a t i
  eigen : ∀ t < T, ∀ i, Λ t * φ t i = ∑ j, G t i j * p t j
  terminal_nonneg : 0 ≤ Λ T
  scale : ∀ t < T, 0 < Γ t
  comparison : ∀ t < T, Λ T / Γ t ≤ Λ t
  support : ∀ t < T, ∀ q : I → ℝ, (∀ i, 0 ≤ q i ∧ q i ≤ c t i) →
    ∑ i, W t i * q i = 1 →
    ∑ j, (∑ i, G t i j * (V i * a t i * factor (a t i * c t i / ℓ t i))) * q j ≤ D t

namespace Model
variable (M : Model I T)

def burnFloor := ∑ t ∈ range T, M.δ t
def budget := ∑ t ∈ range T, M.Γ t * M.D t
def weight (t : ℕ) (i : I) :=
  M.V i * M.a t i * factor (M.a t i * M.c t i / M.ℓ t i)

/-- Every burn leaves strictly positive fuel, including the last one. -/
theorem stage (t : ℕ) (ht : t < T) (i : I) :
    0 < M.k (t+1) i ∧
    M.V i * (log (M.k t i) - log (M.k (t+1) i)) ≤ M.weight t i * M.φ t i := by
  obtain ⟨hl, hk⟩ := M.fuel_floor t ht i
  have ha := M.rate i t ht
  have hφ := M.flux t ht i
  have hp := (M.power i t ht.le).2
  have hθ := M.ratio t ht i
  have hx : M.a t i * M.φ t i ≤ M.a t i * M.c t i / M.ℓ t i := by
    rw [le_div_iff₀ hl]
    calc
      _ = M.a t i * (M.ℓ t i * M.φ t i) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left ((mul_le_mul_of_nonneg_right hk hφ).trans
        ((M.product t ht i).symm.le.trans hp)) ha
  have hstep : M.k (t+1) i = M.k t i * (1 - M.a t i * M.φ t i) := by
    rw [M.burn i t ht, M.product t ht i]
    ring
  have hkpos := hl.trans_le hk
  have hret := sub_pos.mpr (hx.trans_lt hθ)
  rw [hstep]
  refine ⟨mul_pos hkpos hret, ?_⟩
  rw [log_mul hkpos.ne' hret.ne', sub_add_cancel_left]
  exact (mul_le_mul_of_nonneg_left (log_loss_le (mul_nonneg ha hφ) hx hθ)
    (M.volume_weight i)).trans (by unfold weight; exact le_of_eq (by ring))

theorem burn_le : M.burnFloor ≤ ∑ i, M.V i * (M.k 0 i - M.k T i) := by
  simp_rw [M.loss _ le_rfl, mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun t ht => ?_
  have ht' := mem_range.mp ht
  calc
    M.δ t = M.δ t * ∑ i, M.W t i * M.p t i := by rw [M.normalized t ht', mul_one]
    _ ≤ _ := by
      rw [mul_sum]
      refine sum_le_sum fun i _ => ?_
      rw [← mul_assoc, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (M.lower t ht' i) (M.power i t ht'.le).1

theorem stage_budget (t : ℕ) (ht : t < T) :
    M.Λ T * ∑ i, M.weight t i * M.φ t i ≤ M.Γ t * M.D t := by
  have power := fun i => M.power i t ht.le
  have he := M.support t ht (M.p t) power (M.normalized t ht)
  have nonneg (i : I) : 0 ≤ M.weight t i * M.φ t i := by
    have hV := M.volume_weight i
    have ha := M.rate i t ht
    have hc := (power i).1.trans (power i).2
    have hl := (M.fuel_floor t ht i).1
    have hf := sub_pos.mpr (M.ratio t ht i)
    have hφ := M.flux t ht i
    unfold weight factor
    positivity
  calc
    _ ≤ (M.Λ t * M.Γ t) * ∑ i, M.weight t i * M.φ t i :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ (M.scale t ht)).mp (M.comparison t ht))
        (sum_nonneg fun i _ => nonneg i)
    _ = M.Γ t * ∑ j, (∑ i, M.G t i j * M.weight t i) * M.p t j := by
      rw [mul_comm (M.Λ t), mul_assoc]
      congr 1
      simp_rw [mul_sum, sum_mul]
      rw [sum_comm (s := univ) (t := univ) (f := fun j i => M.G t i j * M.weight t i * M.p t j)]
      refine sum_congr rfl fun i _ => ?_
      rw [mul_left_comm, M.eigen t ht i, mul_sum]
      exact sum_congr rfl fun j _ => by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left he (M.scale t ht).le


/-- Multiplication by the terminal eigenvalue is safe even when it is zero. -/
theorem log_budget :
    M.Λ T * ∑ i, M.V i * (log (M.k 0 i) - log (M.k T i)) ≤ M.budget := by
  have tel (i : I) := sum_range_sub' (fun t => log (M.k t i)) T
  simp_rw [← tel, mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun t ht => ?_
  have h := mem_range.mp ht
  rw [← mul_sum]
  exact (mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => (M.stage t h i).2)
    M.terminal_nonneg).trans (M.stage_budget t h)

/-- A lower bound on the normalized log loss gives an upper bound on the eigenvalue. -/
private theorem use_denominator {d : ℝ} (hd : 0 < d)
    (hd' : d ≤ log (M.K / (M.K - M.burnFloor / M.F))) :
    M.Λ T ≤ M.budget / (M.F * d) := by
  have terminal (i : I) : 0 < M.k T i := by
    obtain ⟨t, h⟩ := Nat.exists_eq_succ_of_ne_zero M.nonempty.ne'
    have eq : t + 1 = T := h.symm
    have p := (M.stage t (by omega) i).1
    rwa [eq] at p
  have hl := M.conservative.log_lower M.volume_weight M.fresh_pos
    M.volume_pos terminal M.burn_le
  rw [le_div_iff₀ (mul_pos M.volume_pos hd)]
  exact (mul_le_mul_of_nonneg_left
    ((mul_le_mul_of_nonneg_left hd' M.volume_pos.le).trans hl)
    M.terminal_nonneg).trans M.log_budget

/-- The logarithmic upper bound from the depletion theorem. -/
theorem logarithmic_bound (h : 0 < M.burnFloor) (hu : M.burnFloor < M.K * M.F) :
    M.Λ T ≤ M.budget / (M.F * log (M.K / (M.K - M.burnFloor / M.F))) := by
  have h₀ := sub_pos.mpr ((div_lt_iff₀ M.volume_pos).mpr hu)
  have h₁ := div_pos h M.volume_pos
  exact M.use_denominator (log_pos ((one_lt_div h₀).mpr (sub_lt_self _ h₁))) le_rfl

/-- For rational data, the right-hand side uses only rational operations.
Here `m` counts terms, including the linear term. -/
theorem rational_bound (h : 0 < M.burnFloor) (hu : M.burnFloor < M.K * M.F)
    (m : ℕ) (hm : 0 < m) :
    M.Λ T ≤ M.budget / (M.F * partialLog (M.burnFloor / (M.K * M.F)) m) := by
  have hp := mul_pos M.fresh_pos M.volume_pos
  obtain ⟨hd, he⟩ := partialLog_bounds (div_pos h hp) ((div_lt_one hp).mpr hu) hm
  refine M.use_denominator hd (he.trans_eq ?_)
  rw [← log_inv]
  congr 1
  have hk := M.fresh_pos
  have hf := M.volume_pos
  have h₀ := sub_pos.mpr ((div_lt_iff₀ hf).mpr hu)
  have h₁ := sub_pos.mpr ((div_lt_one hp).mpr hu)
  field_simp

/-- A geometric minorant of the log series gives the short denominator
`2b / (2K - b/F)` without choosing a truncation order. -/
theorem short_bound (h : 0 < M.burnFloor) (hu : M.burnFloor < M.K * M.F) :
    M.Λ T ≤ M.budget / (2*M.burnFloor / (2*M.K - M.burnFloor/M.F)) := by
  let z := M.burnFloor / (M.K * M.F)
  have hk := M.fresh_pos
  have hf := M.volume_pos
  have h₀ := sub_pos.mpr ((div_lt_iff₀ hf).mpr hu)
  have hz : 0 < z := div_pos h (mul_pos hk hf)
  have hz' : z < 1 := (div_lt_one (mul_pos hk hf)).mpr hu
  have hg := (hasSum_geometric_of_lt_one (by positivity : 0 ≤ z/2)
    (by linarith : z/2 < 1)).mul_left z
  have hs := hasSum_pow_div_log_of_abs_lt_one (by rwa [abs_of_pos hz] : |z| < 1)
  have he := hasSum_le (fun n : ℕ => calc
      z * (z/2)^n = z^(n+1) / 2^n := by rw [div_pow,pow_succ]; ring
      _ ≤ z^(n+1) / (n+1 : ℝ) := div_le_div_of_nonneg_left (by positivity)
        (by positivity) (by exact_mod_cast n.lt_two_pow_self)) hg hs
  have hr : (M.K / (M.K - M.burnFloor/M.F)) = (1-z)⁻¹ := by
    unfold z
    have h₁ := sub_pos.mpr hz'
    unfold z at h₁
    field_simp
  rw [← log_inv, ← hr] at he
  have hw := M.use_denominator (mul_pos hz (inv_pos.mpr (by linarith))) he
  have eq : M.F * (z * (1-z/2)⁻¹) =
      2*M.burnFloor / (2*M.K-M.burnFloor/M.F) := by
    have ht : 0 < 2*M.K - M.burnFloor/M.F := by linarith
    have hz₂ : 0 < 1-z/2 := by linarith
    unfold z at hz₂ ⊢
    field_simp
  rwa [eq] at hw

end Model

section Comparison

variable {G H : Matrix I I ℝ} {k l φ ψ : I → ℝ} {μ ν γ : ℝ}

/-- A nonzero nonnegative flux has full support. A zero entry would
propagate along every path of positive entries of the irreducible matrix. -/
theorem flux_positive (hG : G.IsIrreducible) (hk : ∀ i, 0 < k i)
    (hp : ∀ i, 0 ≤ φ i) (hn : ∃ j, 0 < φ j)
    (he : ∀ i, μ * φ i = ∑ j, G i j * (k j * φ j)) (i : I) : 0 < φ i := by
  let := G.toQuiver
  have propagate {a b : I} (p : Quiver.Path a b) : 0 < φ b → 0 < φ a := by
    induction p with
    | nil => exact id
    | @cons b c p e ih =>
      intro h
      apply ih
      have hsum : 0 < μ * φ b := by
        rw [he]
        exact sum_pos' (fun j _ => mul_nonneg (hG.nonneg b j) (mul_nonneg (hk j).le (hp j)))
          ⟨c,mem_univ _,mul_pos e.down (mul_pos (hk c) h)⟩
      exact (hp b).lt_of_ne (by intro hz; rw [← hz,mul_zero] at hsum; exact lt_irrefl _ hsum)
  obtain ⟨j,hj⟩ := hn
  obtain ⟨p,_⟩ := hG.connected i j
  exact propagate p hj

/-- A sufficient condition for the stage comparison in `Model`.
Use the largest ratio of terminal flux to stage flux. The terminal matrix
need not itself be irreducible. -/
theorem comparison_of_matrix (hG : G.IsIrreducible)
    (hγ : 0 < γ) (hc : ∀ i j, H i j ≤ γ*G i j)
    (hk : ∀ i, 0 < k i) (hl : ∀ i, 0 ≤ l i ∧ l i ≤ k i)
    (hp : ∀ i, 0 ≤ φ i) (hn : ∃ j, 0 < φ j)
    (hq : ∀ i, 0 ≤ ψ i) (hn' : ∃ j, 0 < ψ j)
    (he : ∀ i, μ * φ i = ∑ j, G i j * (k j * φ j))
    (ht : ∀ i, ν * ψ i = ∑ j, H i j * (l j * ψ j)) :
    ν/γ ≤ μ := by
  have hpos := flux_positive hG hk hp hn he
  obtain ⟨j,hj⟩ := hn'
  obtain ⟨i,_,hi⟩ := exists_max_image univ (fun a => ψ a / φ a) ⟨j,mem_univ _⟩
  let r := ψ i / φ i
  have hr : 0 < r := (div_pos hj (hpos j)).trans_le (hi j (mem_univ _))
  have hi' : r * φ i = ψ i := div_mul_cancel₀ _ (hpos i).ne'
  have hpsi : 0 < ψ i := hi' ▸ mul_pos hr (hpos i)
  rw [div_le_iff₀ hγ]
  apply le_of_mul_le_mul_right _ hpsi
  calc
    _ = _ := ht i
    _ ≤ ∑ a, (γ*r)*(G i a*(k a*φ a)) := by
      apply sum_le_sum
      intro a _
      have hpa : ψ a ≤ r * φ a := (div_le_iff₀ (hpos a)).mp (hi a (mem_univ _))
      have ha := mul_le_mul (hl a).2 hpa (hq a) (hk a).le
      exact (mul_le_mul (hc i a) ha (mul_nonneg (hl a).1 (hq a))
        (mul_nonneg hγ.le (hG.nonneg i a))).trans_eq (by ring)
    _ = _ := by rw [← mul_sum,← he,← hi']; ring

end Comparison
end Minlp.Depletion
