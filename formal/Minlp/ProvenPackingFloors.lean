module

public import Minlp.PackingWindows
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
public import Mathlib.Data.Finset.Interval

@[expose] public section

/-!
# Tables and certificates for planar packing

The window table has one entry per ordered pair of increasing ranks.
The subset table counts each possible last object, and every transition
also marks its predecessor. These counts concern a single evaluation of
each table entry.
-/

namespace Minlp.PackingWindows
noncomputable section
open Finset

/-- Number of candidate windows across all ranks in a table of size n. -/
theorem window_count (n : ℕ) :
    (∑ j ∈ range n, (univ : Finset (Fin j)).card) = n * (n - 1) / 2 := by
  simp only [card_univ, Fintype.card_fin, sum_range_id]

variable {ι : Type*} [DecidableEq ι]

/-- Count all states (S,j) with S a subset of the objects and j in S. -/
theorem state_count (s : Finset ι) :
    (∑ S ∈ s.powerset, S.card) = s.card * 2 ^ (s.card - 1) := by
  calc
    _ = ∑ S ∈ s.powerset, ∑ _j ∈ S, 1 := by simp
    _ = ∑ j ∈ s, ∑ _S ∈ Icc {j} s, 1 := by
      apply sum_comm' (t := id) (s' := fun j => Icc {j} s)
      intro S j
      simp only [id, mem_powerset, mem_Icc, singleton_subset_iff]
      exact ⟨fun h => ⟨⟨h.2, h.1⟩, h.1 h.2⟩, fun h => ⟨h.1.2, h.1.1⟩⟩
    _ = ∑ _j ∈ s, 2 ^ (s.card - 1) := by
      apply sum_congr rfl
      intro j hj
      simp [card_Icc_finset (singleton_subset_iff.mpr hj)]
    _ = _ := by simp

/-- For each state (S,j) count the choices of predecessor in S without j. -/
theorem transition_count (s : Finset ι) :
    (∑ S ∈ s.powerset, ∑ j ∈ S, (S.erase j).card) =
      s.card * (s.card - 1) * 2 ^ (s.card - 2) := by
  calc
    _ = ∑ S ∈ s.powerset, ∑ _p ∈ S.offDiag, 1 := by
      apply sum_congr rfl
      intro S _
      rw [sum_congr rfl (fun j hj => card_erase_of_mem (s := S) (a := j) hj)]
      simp [Nat.mul_sub]
    _ = ∑ p ∈ s.offDiag, ∑ _S ∈ Icc {p.1, p.2} s, 1 := by
      apply sum_comm' (t := Finset.offDiag) (s' := fun p => Icc {p.1, p.2} s)
      intro S p
      simp only [mem_powerset, mem_offDiag, mem_Icc, insert_subset_iff,
        singleton_subset_iff]
      exact ⟨fun ⟨hS, hi, hj, hne⟩ => ⟨⟨⟨hi, hj⟩, hS⟩, hS hi, hS hj, hne⟩,
        fun ⟨⟨⟨hi, hj⟩, hS⟩, _, _, hne⟩ => ⟨hS, hi, hj, hne⟩⟩
    _ = ∑ _p ∈ s.offDiag, 2 ^ (s.card - 2) := by
      apply sum_congr rfl
      intro p hp
      obtain ⟨hi, hj, hne⟩ := mem_offDiag.mp hp
      have hs : {p.1, p.2} ⊆ s := insert_subset_iff.mpr ⟨hi, singleton_subset_iff.mpr hj⟩
      simp [card_Icc_finset hs, hne]
    _ = _ := by simp [Nat.mul_sub]

/-- Raising singleton bounds or pair costs can only raise the endpoint
bound. This also handles clipping each height interval at a lower cap. -/
theorem path_mono {start start' : ι → ℝ} {cost cost' : ι → ι → ℝ}
    (hs : start ≤ start') (hc : ∀ i j, i ≠ j → cost i j ≤ cost' i j)
    (S : Finset ι) (j : ι) : path start cost S j ≤ path start' cost' S j := by
  conv => lhs; rw [path]
  conv => rhs; rw [path]
  split
  · rename_i h
    apply le_inf'
    intro i hi
    apply inf'_le_of_le _ hi
    exact add_le_add (path_mono hs hc (S.erase j) i) (hc i j (mem_erase.mp hi).1)
  · exact hs j
termination_by S.card
decreasing_by apply card_lt_card; apply erase_ssubset; tauto

/-- Continuity of the endpoint costs as the height varies. -/
theorem continuous_path {start : ι → ℝ} {cost : ℝ → ι → ι → ℝ}
    (hc : ∀ i j, i ≠ j → Continuous (fun h => cost h i j)) (S : Finset ι) (j : ι) :
    Continuous (fun h => path start (cost h) S j) := by
  conv => arg 1; ext z; rw [path]
  split
  · rename_i h
    apply Continuous.finset_inf'_apply
    intro i hi
    exact (continuous_path hc (S.erase j) i).add (hc i j (mem_erase.mp hi).1)
  · exact continuous_const
termination_by S.card
decreasing_by apply card_lt_card; apply erase_ssubset; tauto

/-- Any family of completed subsets gives a valid floor, including when
the initial positions incorporate the original coordinate lower bounds. -/
theorem chain_floor {κ : Type*} {sets : κ → Finset ι} {done : Finset κ}
    (hd : done.Nonempty) (hs : ∀ k, (sets k).Nonempty)
    {start x y r lo hi : ι → ℝ} {sep : ι → ι → ℝ} {X : ℝ}
    (hx : ∀ i, x i ∈ Set.Icc (start i) (X - r i))
    (hy : ∀ i, y i ∈ Set.Icc (lo i) (hi i))
    (hsep : ∀ i j, i ≠ j → (sep i j)^2 ≤ (x i - x j)^2 + (y i - y j)^2) :
    (done.sup' hd fun k => (sets k).inf' (hs k) fun j =>
      path start (fun i j => ThreeCenters.gap (sep i j) (max (hi i - lo j) (hi j - lo i)))
        (sets k) j + r j) ≤ X := by
  apply sup'_le
  intro k _
  let cost := fun i j => ThreeCenters.gap (sep i j) (max (hi i - lo j) (hi j - lo i))
  have hc : ∀ i j, i ≠ j → x i ≤ x j → cost i j ≤ x j - x i := by
    intro i j hne hij
    apply gap_le (sub_nonneg.mpr hij) (sub_sq_comm (x i) (x j)).le _ (hsep i j hne)
    exact sq_le_sq' (by linarith [(hy i).1, (hy j).2, le_max_right (hi i-lo j) (hi j-lo i)])
      (by linarith [(hy i).2, (hy j).1, le_max_left (hi i-lo j) (hi j-lo i)])
  obtain ⟨j, hj, he⟩ := path_endpoint (fun i => (hx i).1) hc _ (hs k)
  exact inf'_le_of_le _ hj (le_sub_iff_add_le.mp (he.trans (hx j).2))

/-- Shrinking a cell increases its area bound as long as the inverse
width at the new upper endpoint is defined. -/
theorem area_refinement {x₀ x₁ l l' h h' : ℝ} {Rx Ry : ℝ → ℝ}
    (hx : 0 ≤ x₀) (hl : 0 ≤ l) (hl' : l ≤ l') (hh : h' ≤ h) (hm : Antitone Rx)
    (hn : ∃ x ∈ Set.Icc x₀ x₁, Ry x ≤ h') :
    l * width Rx Ry x₀ x₁ h ≤ l' * width Rx Ry x₀ x₁ h' := by
  have hinv : inverseWidth Ry x₀ x₁ h ≤ inverseWidth Ry x₀ x₁ h' :=
    csInf_le_csInf ⟨x₀, fun _ hx => hx.1.1⟩ hn fun _ hy => ⟨hy.1, hy.2.trans hh⟩
  exact mul_le_mul hl' (max_le_max le_rfl (max_le_max (hm hh) hinv))
    (hx.trans (le_max_left _ _)) (hl.trans hl')

/-- A downward bound on the other axis can certify an inverse bisection step. -/
theorem inverse_bisection {x₀ x₁ h m b : ℝ} {Ry : ℝ → ℝ}
    (hm : Antitone Ry) (hn : ∃ x ∈ Set.Icc x₀ x₁, Ry x ≤ h)
    (hb : b ≤ Ry m) (he : h < b) : m ≤ inverseWidth Ry x₀ x₁ h := by
  apply le_csInf hn
  intro x hx
  exact le_of_not_gt fun hxm => (he.trans_le (hb.trans (hm hxm.le))).not_ge hx.2

/-- The consequence of Oler's inequality in a rectangle. The geometric
inequality itself is an input, and the two side lengths may vanish. -/
theorem oler_cap {a b d m : ℝ} (hm : 0 < m)
    (h : m * d^2 ≤ (a + b) * d + 2*a*b/Real.sqrt 3) :
    d ≤ (a + b + Real.sqrt ((a + b)^2 + 8*m*a*b/Real.sqrt 3)) / (2*m) := by
  have hsq : (2*m*d - (a + b))^2 ≤ (a + b)^2 + 8*m*a*b/Real.sqrt 3 := by
    rw [div_eq_mul_inv] at h ⊢
    linarith only [mul_le_mul_of_nonneg_left h hm.le]
  have hr := Real.sqrt_le_sqrt hsq
  rw [Real.sqrt_sq_eq_abs] at hr
  rw [le_div_iff₀ (by positivity)]
  linarith only [(le_abs_self _).trans hr]

/-- Clipping the span from Oler's inequality at zero cannot make a
composition stronger than the full window. The denominator is common
to all windows and the subtracted strip width is nonnegative. -/
theorem oler_windows {d e D : ℝ} (hd : 0 ≤ d) (he : 0 ≤ e) (hD : 0 < D)
    (ts : List ℕ) :
    (ts.map (fun t : ℕ => max 0 ((d * t - e) / D))).sum ≤ max 0 ((d * ts.sum - e) / D) := by
  induction ts with
  | nil => exact le_max_left _ _
  | cons t ts ih =>
    rw [List.map_cons, List.sum_cons, List.sum_cons, Nat.cast_add, mul_add]
    refine (add_le_add le_rfl ih).trans ?_
    rw [← max_add_add_right, ← max_add_add_left, ← max_add_add_left]
    have ht : 0 ≤ d * t := by positivity
    have hs : 0 ≤ d * ts.sum := by positivity
    refine max_le (max_le (by rw [zero_add]; exact le_max_left _ _) ?_) (max_le ?_ ?_)
    · rw [zero_add]
      exact le_max_of_le_right (div_le_div_of_nonneg_right (by linarith) hD.le)
    · rw [add_zero]
      exact le_max_of_le_right (div_le_div_of_nonneg_right (by linarith) hD.le)
    · rw [← add_div]
      exact le_max_of_le_right (div_le_div_of_nonneg_right (by linarith) hD.le)

/-! ## Dependence of the side requirements on height -/

/-- The upper endpoints may be clipped by the original coordinate bounds.
Below the feasible range they can be extended by their lower endpoints. -/
theorem chain_shape {κ : Type*} {sets : κ → Finset ι} {done : Finset κ}
    (hd : done.Nonempty) (hs : ∀ k, (sets k).Nonempty)
    (start r lo : ι → ℝ) (sep : ι → ι → ℝ) {hi : ℝ → ι → ℝ}
    (hn : ∀ h i, lo i ≤ hi h i) (hc : ∀ i, Continuous fun h => hi h i)
    (hm : ∀ i, Monotone fun h => hi h i) :
    let cost := fun h i j => ThreeCenters.gap (sep i j) (max (hi h i-lo j) (hi h j-lo i))
    let R := fun h => done.sup' hd fun k => (sets k).inf' (hs k) fun j =>
      path start (cost h) (sets k) j + r j
    Continuous R ∧ Antitone R := by
  intro cost R
  have hcont (i j : ι) (_ : i ≠ j) : Continuous (fun h => cost h i j) := by
    unfold cost ThreeCenters.gap
    fun_prop
  constructor
  · unfold R
    apply Continuous.finset_sup'_apply
    intro k _
    apply Continuous.finset_inf'_apply
    intro j _
    exact (continuous_path hcont (sets k) j).add continuous_const
  · intro h h' hle
    apply sup'_mono_fun
    intro k _
    apply inf'_mono_fun
    intro j _
    refine add_le_add (path_mono le_rfl ?_ _ _) le_rfl
    intro i j _
    have hp : 0 ≤ max (hi h i-lo j) (hi h j-lo i) := by
      rcases le_total (lo j) (lo i) with a | a
      · exact le_max_of_le_left (sub_nonneg.mpr (a.trans (hn h i)))
      · exact le_max_of_le_right (sub_nonneg.mpr (a.trans (hn h j)))
    exact Real.sqrt_le_sqrt (sub_le_sub le_rfl (pow_le_pow_left₀ hp
      (max_le_max (sub_le_sub (hm i hle) le_rfl) (sub_le_sub (hm j hle) le_rfl)) 2))

variable {n : ℕ}

private theorem order_gap_shape {sep : Fin (n+1) → Fin (n+1) → ℝ}
    (hs : ∀ i j, i ≠ j → 0 ≤ sep i j) (r : Fin (n+1) → ℝ) (b : ℝ)
    {i j : Fin (n+1)} (hij : i < j) :
    Continuous (fun h => orderGap window r sep (h-b) i j) ∧
    Antitone (fun h => orderGap window r sep (h-b) i j) := by
  simp only [orderGap, dite_eq_left hij]
  split
  · constructor
    · unfold ThreeCenters.gap
      fun_prop
    · intro h h' hh
      apply Real.sqrt_le_sqrt
      apply sub_le_sub le_rfl
      apply pow_le_pow_left₀ (le_max_left _ _)
      gcongr
  · let d := (Icc i j).offDiag.inf' (pairs_nonempty hij) (fun p => sep p.1 p.2)
    have hd : 0 ≤ d := le_inf' _ _ (fun _ hp => hs _ _ (mem_offDiag.mp hp).2.2)
    unfold window
    split
    · constructor
      · unfold ThreeCenters.span ThreeCenters.offset ThreeCenters.gap
        fun_prop
      · intro h h' hh
        apply ThreeCenters.span_mono hd le_rfl (le_max_left _ _)
        gcongr
    · constructor
      · unfold ThreeCenters.gap
        fun_prop
      · intro h h' hh
        apply Real.sqrt_le_sqrt
        apply sub_le_sub le_rfl
        apply pow_le_pow_left₀ (div_nonneg (le_max_left _ _) (Nat.cast_nonneg _))
        gcongr

/-- Minimize over all permutations, with the individual containment
constraint included even when the margins have mixed signs. -/
theorem order_shape {sep : Fin (n+1) → Fin (n+1) → ℝ}
    (hs : ∀ i j, i ≠ j → 0 ≤ sep i j) (r : Fin (n+1) → ℝ) (a b : ℝ) :
    let R := fun h => a + max (2 * univ.sup' univ_nonempty r)
      (univ.inf' univ_nonempty fun σ : Equiv.Perm (Fin (n+1)) =>
        r (σ 0) + longest (orderGap window (r ∘ σ) (fun i j => sep (σ i) (σ j)) (h-b))
          (Fin.last n) + r (σ (Fin.last n)))
    Continuous R ∧ Antitone R := by
  intro R
  have shape (σ : Equiv.Perm (Fin (n+1))) (i j : Fin (n+1)) (hij : i < j) :=
    order_gap_shape (sep := fun u v => sep (σ u) (σ v))
      (fun _ _ h => hs _ _ (σ.injective.ne h)) (r ∘ σ) b hij
  constructor
  · refine continuous_const.add (continuous_const.max ?_)
    apply Continuous.finset_inf'_apply
    intro σ _
    refine (continuous_const.add ?_).add continuous_const
    exact continuous_longest (fun i j hij => (shape σ i j hij).1) _
  · intro h h' hh
    refine add_le_add le_rfl (max_le_max le_rfl (inf'_mono_fun ?_))
    intro σ _
    exact add_le_add (add_le_add le_rfl (longest_mono
      (fun i j hij => (shape σ i j hij).2 hh) _)) le_rfl

/-- Each threshold may retain a different number of objects and a
different minimum separation. An index of zero gaps means a singleton. -/
theorem threshold_shape {κ : Type*} {s : Finset κ} (hs : s.Nonempty)
    (n : κ → ℕ) (ρ d : κ → ℝ) (hd : ∀ k ∈ s, 0 ≤ d k) (a b : ℝ) :
    let R := fun h => a + s.sup' hs fun k =>
      2*ρ k + composed window (n k) (d k) (max 0 (h-b-2*ρ k))
    Continuous R ∧ Antitone R := by
  intro R
  constructor
  · refine continuous_const.add (Continuous.finset_sup'_apply _ ?_)
    intro k _
    refine continuous_const.add ?_
    exact (continuous_composed (n k)).comp
      (show Continuous (fun h => (d k, max 0 (h-b-2*ρ k))) by fun_prop)
  · intro h h' hh
    refine add_le_add le_rfl (sup'_mono_fun ?_)
    intro k hk
    refine add_le_add le_rfl (composed_mono (hd k hk) le_rfl (le_max_left _ _) ?_ _)
    gcongr

/-- Nonempty inverse sets attain their infimum for continuous requirements. -/
theorem inverse_attained {x₀ x₁ h : ℝ} {Ry : ℝ → ℝ}
    (hc : Continuous Ry) (hn : ∃ x ∈ Set.Icc x₀ x₁, Ry x ≤ h) :
    let x := inverseWidth Ry x₀ x₁ h
    x ∈ Set.Icc x₀ x₁ ∧ Ry x ≤ h := by
  have closed : IsClosed {x | x ∈ Set.Icc x₀ x₁ ∧ Ry x ≤ h} :=
    isClosed_Icc.inter (isClosed_le hc continuous_const)
  exact closed.csInf_mem hn ⟨x₀, fun _ hx => hx.1.1⟩

/-- A rejected trial separation is a strict upper bound on the distance
of every packing, even if the computed span underestimates the table value. -/
theorem dispersion_bisection {d t a b X Y L : ℝ} (hd : 0 ≤ d) (ht : 0 ≤ t)
    (hX : 0 ≤ X) (hY : 0 ≤ Y) {x y : Fin (n+1) → ℝ}
    (hx : ∀ k, x k ∈ Set.Icc a (a+X)) (hy : ∀ k, y k ∈ Set.Icc b (b+Y))
    (hsep : ∀ i j, i ≠ j → d^2 ≤ (x i - x j)^2 + (y i - y j)^2)
    (hl : L ≤ composed window n t Y) (hbad : X < L) : d < t := by
  have hw := (dispersion hd hX hY hx hy hsep).1
  exact lt_of_not_ge fun h => hbad.not_ge (hl.trans ((composed_mono ht h hY le_rfl n).trans hw))

/-- A certified violation at a trial side yields a square area floor. -/
theorem square_floor {S t L : ℝ} {R : ℝ → ℝ} (hm : Antitone R)
    (hS : R S ≤ S) (ht : 0 ≤ t) (hl : L ≤ R t) (hbad : t < L) : t^2 ≤ S^2 := by
  have h : t ≤ S := le_of_not_gt fun hs => hbad.not_ge
    (hl.trans ((hm hs.le).trans (hS.trans hs.le)))
  exact pow_le_pow_left₀ ht h 2

/-- Initial cap for a separation carrier whose row allowance and evaluation
error each include a term proportional to the carrier magnitude. -/
theorem initial_cap {t D ε E f α : ℝ} (hn : 0 ≤ D + ε + E) (hp : 0 < 1-f-α)
    (h : t ≤ D + (ε + f*|t|) + (E + α*|t|)) : t ≤ (D + ε + E)/(1-f-α) := by
  rcases le_total t 0 with ht | ht
  · exact ht.trans (div_nonneg hn hp.le)
  · rw [abs_of_nonneg ht] at h
    rw [le_div_iff₀ hp]
    linarith only [h]

/-- Transfer a distance cap through either kind of separation carrier. -/
theorem paid_dispersion (t ε U : ℝ) :
    (Real.sqrt (max 0 (t-ε)) ≤ U → t ≤ U^2 + ε) ∧ (max 0 (t-ε) ≤ U → t ≤ U + ε) := by
  constructor
  · intro h
    exact sub_le_iff_le_add.mp ((le_max_right _ _).trans (Real.sqrt_le_iff.mp h).2)
  · intro h
    exact sub_le_iff_le_add.mp ((le_max_right _ _).trans h)

/-- A shared margin reduction covers different residuals at both walls.
The margin itself need not be positive. -/
theorem widened_interval {x a X r δ₀ δ₁ ε : ℝ}
    (hl : a + r - δ₀ ≤ x) (hu : x ≤ X - r + δ₁) (h₀ : δ₀ ≤ ε) (h₁ : δ₁ ≤ ε) :
    x ∈ Set.Icc (a + (r - ε)) (X - (r - ε)) := by
  constructor <;> linarith

/-- The lower separation can be clipped at zero before taking its root. -/
theorem widened_pair {dx dy s ε : ℝ} (h : s - ε ≤ dx^2 + dy^2) :
    Real.sqrt (max 0 (s-ε)) ^ 2 ≤ dx^2 + dy^2 := by
  rw [Real.sq_sqrt (le_max_left _ _)]
  exact max_le (by positivity) h

/-- Deduct the allowances of the area and objective links once each. -/
theorem paid_area {F X Y A z c εA εz : ℝ} (h : F ≤ X * Y)
    (hA : X * Y - εA ≤ A) (hz : A - c - εz ≤ z) : F - c - εA - εz ≤ z := by
  linarith

/-- A representative of each class sequence suffices when the margins
and the separations of distinct objects agree at corresponding ranks.
The unused diagonal entries need not agree. -/
theorem representative_orders (r : Fin (n+1) → ℝ) (sep : Fin (n+1) → Fin (n+1) → ℝ)
    (h : ℝ) (w : ℕ → ℝ → ℝ → ℝ) {orders : Finset (Equiv.Perm (Fin (n+1)))}
    (hn : orders.Nonempty)
    (cover : ∀ σ : Equiv.Perm (Fin (n+1)), ∃ τ ∈ orders, r ∘ σ = r ∘ τ ∧
      ∀ i j, i ≠ j → sep (σ i) (σ j) = sep (τ i) (τ j)) :
    let score := fun σ : Equiv.Perm (Fin (n+1)) =>
      r (σ 0) + longest (orderGap w (r ∘ σ) (fun i j => sep (σ i) (σ j)) h) (Fin.last n)
        + r (σ (Fin.last n))
    orders.inf' hn score = univ.inf' univ_nonempty score := by
  intro score
  apply le_antisymm _ (inf'_mono score (subset_univ _) hn)
  apply le_inf'
  intro σ _
  obtain ⟨τ, ht, hr, hs⟩ := cover σ
  have he : orderGap w (r ∘ σ) (fun i j => sep (σ i) (σ j)) h =
      orderGap w (r ∘ τ) (fun i j => sep (τ i) (τ j)) h := by
    rw [hr]
    funext i j
    unfold orderGap
    split
    · rename_i hij
      have hmin : (Icc i j).offDiag.inf' (pairs_nonempty hij) (fun p => sep (σ p.1) (σ p.2)) =
          (Icc i j).offDiag.inf' (pairs_nonempty hij) (fun p => sep (τ p.1) (τ p.2)) := by
        apply inf'_congr _ rfl
        exact fun p hp => hs _ _ (mem_offDiag.mp hp).2.2
      simp only [hs i j hij.ne, hmin]
    · rfl
  apply inf'_le_of_le _ ht
  unfold score
  rw [he, show r (σ 0) = r (τ 0) from congrFun hr 0,
    show r (σ (Fin.last n)) = r (τ (Fin.last n)) from congrFun hr _]

end
end Minlp.PackingWindows
