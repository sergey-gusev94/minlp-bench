module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Topology.Algebra.GroupWithZero
public import Mathlib.Topology.Instances.Matrix
public import Mathlib.Topology.Algebra.Ring.Real
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Terminal eigenvalue bounds

The exact model from `report/topics/nuclear-root-bounds/method.tex`. A cycle
records only the rows needed for the bounds. The time range is `0, …, T`.
The three reload lemmas each give a cap at every time, for use in the peaking
theorem. No positive lower bound on the terminal fuel or flux is needed.
-/

noncomputable section
open Finset Matrix
namespace Minlp.TerminalBound

variable {I J : Type*} {T : ℕ} {K : ℝ}

structure Cycle (I : Type*) (T : ℕ) where
  k : ℕ → I → ℝ
  p : ℕ → I → ℝ
  a : ℕ → I → ℝ
  c : ℕ → I → ℝ
  fuel : ∀ i t, t ≤ T → 0 ≤ k t i
  power : ∀ i t, t ≤ T → 0 ≤ p t i ∧ p t i ≤ c t i
  rate : ∀ i t, t < T → 0 ≤ a t i
  burn : ∀ i t, t < T → k (t + 1) i = k t i - a t i * p t i

namespace Cycle
variable (b : Cycle I T)

theorem loss (i : I) {t : ℕ} (ht : t ≤ T) :
    b.k 0 i - b.k t i = ∑ s ∈ range t, b.a s i * b.p s i := by
  rw [← neg_sub, ← sum_range_sub (fun s => b.k s i) t, ← sum_neg_distrib]
  refine sum_congr rfl fun s hs => ?_
  rw [b.burn i s ((mem_range.mp hs).trans_le ht)]
  ring

theorem le_initial (i : I) {t : ℕ} (ht : t ≤ T) : b.k t i ≤ b.k 0 i := by
  rw [← sub_nonneg, b.loss i ht]
  refine sum_nonneg fun s hs => ?_
  have h := (mem_range.mp hs).trans_le ht
  exact mul_nonneg (b.rate i s h) (b.power i s h.le).1

theorem terminal_lt (i : I) (h : ∃ s < T, 0 < b.a s i * b.p s i) :
    b.k T i < b.k 0 i := by
  rw [← sub_pos, b.loss i le_rfl]
  obtain ⟨s, hs, hs'⟩ := h
  exact sum_pos' (fun j hj => mul_nonneg (b.rate i j (mem_range.mp hj))
    (b.power i j (mem_range.mp hj).le).1) ⟨s, mem_range.mpr hs, hs'⟩

variable [Fintype I]

/-- F3 allows any amount under the selector cap, without an assumption
that the amount equals the product with the donor's terminal fuel. -/
theorem amount_cap (f : I → ℝ) (y z : I → I → ℝ)
    (row : ∀ i, f i + ∑ j, y i j = 1)
    (reload : ∀ i, b.k 0 i = K * f i + ∑ j, z i j)
    (bound : ∀ i j, z i j ≤ K * y i j) (i : I) {t : ℕ} (ht : t ≤ T) :
    b.k t i ≤ K := by
  refine (b.le_initial i ht).trans ?_
  rw [reload i]
  calc
    _ ≤ K * f i + ∑ j, K * y i j := add_le_add_right (sum_le_sum fun j _ => bound i j) _
    _ = K := by rw [← mul_sum, ← mul_add, row, mul_one]

/-- F2. A single strictly positive loss on each selected donor rules out
a maximum above K even when the copy graph contains a directed cycle.
The selectors may be nonnegative fractions. -/
theorem copy_cap (f : I → ℝ) (y : I → I → ℝ)
    (hf : ∀ i, 0 ≤ f i) (hy : ∀ i j, 0 ≤ y i j)
    (row : ∀ i, f i + ∑ j, y i j = 1)
    (reload : ∀ i, b.k 0 i = K * f i + ∑ j, y i j * b.k T j)
    (strict : ∀ i j, 0 < y i j → ∃ s < T, 0 < b.a s j * b.p s j)
    (i : I) {t : ℕ} (ht : t ≤ T) : b.k t i ≤ K := by
  obtain ⟨m, _, hm⟩ := univ.exists_max_image (b.k 0) ⟨i, mem_univ _⟩
  refine (b.le_initial i ht).trans ((hm i (mem_univ _)).trans ?_)
  by_contra! h
  have hle : ∀ j ∈ univ, y m j * b.k T j ≤ y m j * b.k 0 m :=
    fun j hj => mul_le_mul_of_nonneg_left ((b.le_initial j le_rfl).trans (hm j hj)) (hy m j)
  have hn : K * f m + ∑ j, y m j * b.k T j <
      b.k 0 m * f m + ∑ j, y m j * b.k 0 m := by
    by_cases hp : ∃ j, 0 < y m j
    · obtain ⟨j, hj⟩ := hp
      refine add_lt_add_of_le_of_lt (mul_le_mul_of_nonneg_right h.le (hf _))
        (sum_lt_sum hle ⟨j, mem_univ _, ?_⟩)
      exact mul_lt_mul_of_pos_left ((b.terminal_lt j (strict m j hj)).trans_le
        (hm j (mem_univ _))) hj
    · push Not at hp
      have hz : ∀ j, y m j = 0 := fun j => le_antisymm (hp j) (hy m j)
      have hone : f m = 1 := by simpa [hz] using row m
      simpa [hone, hz] using h
  rw [← reload m, ← sum_mul, mul_comm _ (b.k 0 m), ← mul_add, row, mul_one] at hn
  exact lt_irrefl _ hn

variable [Nonempty I]

/-- Worst possible total loss, summing a separate maximum for each time. -/
def budget : ℝ :=
  ∑ s ∈ range T, univ.sup' univ_nonempty (fun i => b.a s i * b.c s i)

theorem loss_le_budget (i : I) {t : ℕ} (ht : t ≤ T) :
    b.k 0 i - b.k t i ≤ b.budget := by
  rw [b.loss i ht]
  calc
    _ ≤ ∑ s ∈ range T, b.a s i * b.p s i := by
      exact sum_le_sum_of_subset_of_nonneg (range_mono ht) fun s hs _ =>
        mul_nonneg (b.rate i s (mem_range.mp hs)) (b.power i s (mem_range.mp hs).le).1
    _ ≤ b.budget := by
      refine sum_le_sum fun s hs => ?_
      have h := mem_range.mp hs
      exact (mul_le_mul_of_nonneg_left (b.power i s h.le).2 (b.rate i s h)).trans
        (le_sup' (f := fun j => b.a s j * b.c s j) (mem_univ i))

variable [Fintype J]

/-- The only nonzero entry in a binary assignment row selects its value. -/
private theorem selected {y : J → ℝ} (v : J → ℝ)
    (hy : ∀ j, y j = 0 ∨ y j = 1) (row : ∑ j, y j = 1)
    {g : J} (hg : y g ≠ 0) : ∑ j, y j * v j = v g := by
  classical
  have hone := (hy g).resolve_left hg
  have hzero : ∑ j ∈ univ.erase g, y j = 0 := by
    rw [sum_erase_eq_sub (mem_univ g), row, hone, sub_self]
  have hn : ∀ j ∈ univ.erase g, 0 ≤ y j := by
    intro j _
    rcases hy j with h | h <;> simp [h]
  rw [sum_eq_single_of_mem g (mem_univ _) (fun j hj hne => by
    rw [(sum_eq_zero_iff_of_nonneg hn).mp hzero j (mem_erase.mpr ⟨hne,hj⟩), zero_mul]),
    hone, one_mul]

/-- F1. A depth certificate counts the fresh type as level one.
An old type averages terminal values from a strictly lower level. -/
theorem type_caps (v : J → ℝ) (V : I → ℝ) (y : I → J → ℝ) (depth : J → ℕ) (L : ℕ)
    (hv : ∀ i, 0 ≤ V i)
    (hy : ∀ i j, y i j = 0 ∨ y i j = 1)
    (row : ∀ i, ∑ j, y i j = 1)
    (vol : ∀ j, ∑ i, V i * y i j = 1)
    (reload : ∀ i, b.k 0 i = ∑ j, y i j * v j)
    (level : ∀ j, 1 ≤ depth j ∧ depth j ≤ L)
    (source : ∀ j, v j = K ∨ ∃ g, depth g < depth j ∧
      v j = ∑ i, (V i * y i g) * b.k T i)
    (i : I) {t : ℕ} (ht : t ≤ T) :
    K - L * b.budget ≤ b.k t i ∧ b.k t i ≤ K := by
  have hQ : 0 ≤ b.budget := by simpa using b.loss_le_budget i (Nat.zero_le T)
  have init (l : I) (j : J) (h : y l j ≠ 0) : b.k 0 l = v j :=
    (reload l).trans (selected v (hy l) (row l) h)
  have aux (j : J) : K - ((depth j : ℝ) - 1) * b.budget ≤ v j ∧ v j ≤ K := by
    induction j using WellFounded.induction (measure depth).wf with
    | h j ih =>
      rcases source j with fresh | ⟨g, hgj, hvg⟩
      · have hpos : (1 : ℝ) ≤ depth j := by exact_mod_cast (level j).1
        rw [fresh]
        exact ⟨sub_le_self _ (mul_nonneg (sub_nonneg.mpr hpos) hQ), le_rfl⟩
      obtain ⟨hl, hu⟩ := ih g hgj
      have hd : (depth g : ℝ) + 1 ≤ depth j := by exact_mod_cast hgj
      let lo := K - ((depth j : ℝ) - 1) * b.budget
      have limits (l : I) :
          (V l * y l g) * lo ≤ (V l * y l g) * b.k T l ∧
          (V l * y l g) * b.k T l ≤ (V l * y l g) * K := by
        by_cases h : y l g = 0
        · simp [h]
        have w : 0 ≤ V l * y l g := by rw [(hy l g).resolve_left h, mul_one]; exact hv l
        constructor <;> apply mul_le_mul_of_nonneg_left _ w
        · unfold lo
          linarith [init l g h, b.loss_le_budget l le_rfl, mul_le_mul_of_nonneg_right hd hQ]
        · exact (b.le_initial l le_rfl).trans ((init l g h).le.trans hu)
      rw [hvg]
      constructor
      · have hh := sum_le_sum (s := univ) fun l _ => (limits l).1
        rwa [← sum_mul, vol, one_mul] at hh
      · have hh := sum_le_sum (s := univ) fun l _ => (limits l).2
        rwa [← sum_mul, vol, one_mul] at hh
  obtain ⟨g, _, hg⟩ := exists_ne_zero_of_sum_ne_zero (show ∑ j, y i j ≠ 0 by rw [row]; simp)
  obtain ⟨hl, hu⟩ := aux g
  have hd : (depth g : ℝ) ≤ L := by exact_mod_cast (level g).2
  exact ⟨by linarith [init i g hg, b.loss_le_budget i ht, mul_le_mul_of_nonneg_right hd hQ],
    (b.le_initial i ht).trans ((init i g hg).le.trans hu)⟩

end Cycle

variable [Fintype I] {G : Matrix I I ℝ} {W c p k φ y : I → ℝ} {μ : ℝ}

/-- A residual band gives a constant error and a coefficient on the
eigenvalue. The latter needs only a flux bound, even if the eigenvalue has
no finite upper bound yet. -/
theorem eigen_allowance {P Φ ε τ : I → ℝ}
    (hμ : 0 ≤ μ) (hG : ∀ i j, 0 ≤ G i j) (hτ : 0 ≤ τ)
    (hp : ∀ j, |p j| ≤ P j) (hφ : ∀ i, |φ i| ≤ Φ i)
    (band : ∀ i, |μ * φ i - (G *ᵥ p) i| ≤
      ε i + τ i * (|μ * φ i| + ∑ j, |G i j * p j|)) (i : I) :
    μ * φ i ≤ (G *ᵥ p) i + (ε i + τ i * (G *ᵥ P) i) + μ * (τ i * Φ i) := by
  have rows : ∑ j, |G i j * p j| ≤ (G *ᵥ P) i := by
    refine sum_le_sum fun j _ => ?_
    rw [abs_mul, abs_of_nonneg (hG i j)]
    exact mul_le_mul_of_nonneg_left (hp j) (hG i j)
  have flux : |μ * φ i| ≤ μ * Φ i := by
    rw [abs_mul, abs_of_nonneg hμ]
    exact mul_le_mul_of_nonneg_left (hφ i) hμ
  linarith only [(le_abs_self _).trans (band i),
    mul_le_mul_of_nonneg_left (add_le_add flux rows) (hτ i)]

/-- The signed terminal estimate of the appendix. The two error vectors
bound, respectively, the constant and eigenvalue-dependent parts of each
row violation. The lower bounds on fuel and flux may be negative. -/
theorem weighted_allowance (e₀ e₁ : I → ℝ) {δk δφ : ℝ}
    (hK : 0 ≤ K) (hμ : 0 ≤ μ) (hy : 0 ≤ y) (hδ : 0 ≤ δφ)
    (hk : ∀ i, -δk ≤ k i ∧ k i ≤ K) (hφ : ∀ i, -δφ ≤ φ i)
    (prod : ∀ i, p i = k i * φ i)
    (eigen : ∀ i, μ * φ i ≤ (G *ᵥ p) i + e₀ i + μ * e₁ i) :
    μ * (y ⬝ᵥ p - ((K + δk) * δφ * ∑ i, y i + K * (y ⬝ᵥ e₁))) ≤
      K * (y ⬝ᵥ (G *ᵥ p) + y ⬝ᵥ e₀) := by
  simp only [dotProduct, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  have slack : p i - K * φ i ≤ (K + δk) * δφ := by
    rw [prod]
    linarith only [mul_le_mul_of_nonneg_left (hφ i) (sub_nonneg.mpr (hk i).2),
      mul_le_mul_of_nonneg_right (hk i).1 hδ]
  linarith only [mul_le_mul_of_nonneg_left slack (mul_nonneg hμ (hy i)),
    mul_le_mul_of_nonneg_left (eigen i) (mul_nonneg hK (hy i))]

/-- Weighted terminal inequality for the exact model. -/
theorem weighted_bound (hK : 0 ≤ K) (hμ : 0 ≤ μ) (hy : 0 ≤ y)
    (hk : ∀ i, 0 ≤ k i ∧ k i ≤ K) (hφ : 0 ≤ φ)
    (prod : ∀ i, p i = k i * φ i)
    (eigen : ∀ i, μ * φ i = (G *ᵥ p) i) :
    μ * (y ⬝ᵥ p) ≤ K * (y ⬝ᵥ (G *ᵥ p)) := by
  simpa using weighted_allowance (G := G) 0 0 (δk := 0) (δφ := 0)
    hK hμ hy le_rfl (by simpa using hk) (fun i => by simpa using hφ i)
    prod (fun i => by simp [eigen i])

/-- Terminal powers in the box satisfying the normalization equation. -/
def powers (W c : I → ℝ) : Set (I → ℝ) :=
  Set.Icc 0 c ∩ {p | W ⬝ᵥ p = 1}

/-- The peaking bound is an attained maximum. The observed power vector
supplies nonemptiness. Any of `Cycle.type_caps`, `Cycle.copy_cap` and
`Cycle.amount_cap` supplies `cap` at the final time. -/
theorem peaking (b : Cycle I T) (hK : 0 ≤ K) (hμ : 0 ≤ μ) (hy : 0 ≤ y)
    (cap : ∀ i, b.k T i ≤ K) (hφ : 0 ≤ φ)
    (prod : ∀ i, b.p T i = b.k T i * φ i)
    (eigen : ∀ i, μ * φ i = (G *ᵥ b.p T) i)
    (mass : W ⬝ᵥ b.p T = 1) (reserve : ∀ q ∈ powers W (b.c T), 0 < y ⬝ᵥ q) :
    ∃ q ∈ powers W (b.c T),
      IsMaxOn (fun r => (y ⬝ᵥ (G *ᵥ r)) / (y ⬝ᵥ r)) (powers W (b.c T)) q ∧
      μ ≤ K * ((y ⬝ᵥ (G *ᵥ q)) / (y ⬝ᵥ q)) := by
  let p := b.p T
  let c := b.c T
  have hp : p ∈ powers W c :=
    ⟨⟨fun i => (b.power i T le_rfl).1, fun i => (b.power i T le_rfl).2⟩, mass⟩
  have hk (i : I) := And.intro (b.fuel i T le_rfl) (cap i)
  have compact : IsCompact (powers W c) :=
    isCompact_Icc.inter_right (isClosed_eq (continuous_const.dotProduct continuous_id)
      continuous_const)
  have num : Continuous fun r => y ⬝ᵥ (G *ᵥ r) :=
    continuous_const.dotProduct (continuous_const.matrix_mulVec continuous_id)
  have den : Continuous fun r => y ⬝ᵥ r := continuous_const.dotProduct continuous_id
  obtain ⟨q, hq, hmax⟩ := compact.exists_isMaxOn ⟨p, hp⟩
    (num.continuousOn.div den.continuousOn fun r hr => (reserve r hr).ne')
  refine ⟨q, hq, hmax, le_trans ?_ (mul_le_mul_of_nonneg_left (hmax hp) hK)⟩
  change μ ≤ K * ((y ⬝ᵥ (G *ᵥ p)) / (y ⬝ᵥ p))
  rw [← mul_div_assoc, le_div_iff₀ (reserve p hp)]
  exact weighted_bound hK hμ hy hk hφ prod eigen

/-- A price for the mass equation gives an upper bound for any linear
functional over the allowed powers. No optimality of the price is needed. -/
def price (W c h : I → ℝ) (β : ℝ) : ℝ :=
  β + ∑ i, c i * max 0 (h i - β * W i)

theorem price_bound (h : I → ℝ) (β : ℝ) (hp : p ∈ powers W c) :
    h ⬝ᵥ p ≤ price W c h β := by
  have mass : W ⬝ᵥ p = 1 := hp.2
  calc
    _ = β * (W ⬝ᵥ p) + ∑ i, (h i - β * W i) * p i := by
      simp only [dotProduct, mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun i _ => by ring
    _ ≤ price W c h β := by
      rw [mass, mul_one, price]
      refine add_le_add_right (sum_le_sum fun i _ => ?_) _
      rw [mul_comm (c i)]
      exact (mul_le_mul_of_nonneg_right (le_max_right _ _) (hp.1.1 i)).trans
        (mul_le_mul_of_nonneg_left (hp.1.2 i) (le_max_left _ _))

/-- Check the support inequality, including possible additive numerator
error and lost denominator reserve. Bounds on the whole polytope imply
these inequalities at its actual member `p`. -/
theorem support_certificate {U e s : ℝ}
    (weighted : μ * (y ⬝ᵥ p - s) ≤ K * (y ⬝ᵥ (G *ᵥ p) + e))
    (reserve : s < y ⬝ᵥ p)
    (support : (K • (Gᵀ *ᵥ y) - U • y) ⬝ᵥ p + K * e + U * s ≤ 0) :
    μ ≤ U := by
  rw [sub_dotProduct, smul_dotProduct, smul_dotProduct, dotProduct_comm (Gᵀ *ᵥ y),
    dotProduct_transpose_mulVec, smul_eq_mul, smul_eq_mul] at support
  exact le_of_mul_le_mul_right (by linarith only [weighted, support]) (sub_pos.mpr reserve)

/-- Two scalar prices suffice to certify the exact bound. The first
certifies a strictly positive denominator and the second the proposed U. -/
theorem price_certificate {U β γ : ℝ}
    (weighted : μ * (y ⬝ᵥ p) ≤ K * (y ⬝ᵥ (G *ᵥ p))) (hp : p ∈ powers W c)
    (reserve : price W c (-y) β < 0)
    (support : price W c (K • (Gᵀ *ᵥ y) - U • y) γ ≤ 0) : μ ≤ U := by
  refine support_certificate (G := G) (K := K) (p := p) (y := y) (e := 0) (s := 0)
    (by simpa using weighted) ?_ ?_
  · have neg := (price_bound (-y) β hp).trans_lt reserve
    simpa using neg
  · simpa using (price_bound _ γ hp).trans support

/-- Repair any proposed ratio r using a positive denominator bound d
and an upper bound H on the residual linear functional. -/
theorem repair {r H d : ℝ} (hK : 0 ≤ K)
    (weighted : μ * (y ⬝ᵥ p) ≤ K * (y ⬝ᵥ (G *ᵥ p))) (hd : 0 < d)
    (reserve : d ≤ y ⬝ᵥ p)
    (residual : (Gᵀ *ᵥ y - r • y) ⬝ᵥ p ≤ H) :
    μ ≤ K * (r + max 0 H / d) := by
  rw [sub_dotProduct, smul_dotProduct, dotProduct_comm (Gᵀ *ᵥ y),
    dotProduct_transpose_mulVec, smul_eq_mul] at residual
  have paid : max 0 H ≤ max 0 H / d * (y ⬝ᵥ p) := by
    calc
      _ = max 0 H / d * d := (div_mul_cancel₀ _ hd.ne').symm
      _ ≤ _ := mul_le_mul_of_nonneg_left reserve (div_nonneg (le_max_left _ _) hd.le)
  refine le_of_mul_le_mul_right (weighted.trans ?_) (hd.trans_le reserve)
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (by linarith only [residual, le_max_right (0 : ℝ) H, paid]) hK

end Minlp.TerminalBound
