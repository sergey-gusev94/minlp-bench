module

public import Minlp.ThreeCenters
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.Fin.Tuple.Sort
public import Mathlib.Data.Finset.Prod
public import Mathlib.Order.Interval.Finset.Fin
public import Mathlib.Data.Fintype.Perm
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Topology.Order.Lattice

@[expose] public section

/-!
# Packing floors from consecutive windows and subset chains

Supplement A, "Packing floors from consecutive windows and subset chains".
The index of a window is its number of gaps, so a window of index t has t+1
points. Squared distances avoid any assumption that the points are distinct.
-/

namespace Minlp.PackingWindows
open Finset
open ThreeCenters (gap)
noncomputable section

variable {n t : ℕ} {a b d e X Y : ℝ}

/-- A gap in the sorted heights is at most the average available space per gap. -/
theorem close_heights (ht : 0 < t) (y : Fin (t+1) → ℝ)
    (hy : ∀ i, y i ∈ Set.Icc 0 e) :
    ∃ i j, i ≠ j ∧ 0 ≤ y j - y i ∧ y j - y i ≤ e / t := by
  let z := y ∘ Tuple.sort y
  have hsum : ∑ i : Fin t, (z i.succ - z i.castSucc) ≤ ∑ _ : Fin t, e / (t : ℝ) := by
    have hz : ∀ i, z i ∈ Set.Icc 0 e := fun i => hy _
    have ht' : (t : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr ht.ne'
    rw [sum_sub_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul,
      mul_div_cancel₀ _ ht']
    linarith only [(hz 0).1, (hz (Fin.last t)).2, Fin.sum_univ_succ z, Fin.sum_univ_castSucc z]
  obtain ⟨i, _, h⟩ := exists_le_of_sum_le ⟨⟨0, ht⟩, mem_univ _⟩ hsum
  have hlt : i.castSucc < i.succ := Fin.castSucc_lt_succ
  exact ⟨_, _, (Tuple.sort y).injective.ne hlt.ne,
    sub_nonneg.mpr (Tuple.monotone_sort y hlt.le), h⟩

/-- Translate a bound on the vertical gap to one on the horizontal span. -/
theorem gap_le {w dx dy : ℝ} (hw : 0 ≤ w) (hx : dx^2 ≤ w^2)
    (hy : dy^2 ≤ e^2) (h : d^2 ≤ dx^2 + dy^2) : gap d e ≤ w :=
  Real.sqrt_le_iff.mpr ⟨hw, by linarith⟩

/-- Validity of a window value for arbitrary separated points sorted by first coordinate. -/
def WindowBound (w : ℕ → ℝ → ℝ → ℝ) : Prop :=
  ∀ {t : ℕ} {d e : ℝ}, 0 < t → 0 ≤ d → 0 ≤ e → ∀ x y : Fin (t+1) → ℝ,
    Monotone x → (∀ i, y i ∈ Set.Icc 0 e) →
    (∀ i j, i ≠ j → d^2 ≤ (x i - x j)^2 + (y i - y j)^2) →
    w t d e ≤ x (Fin.last t) - x 0

/-- Window bound by the pigeonhole principle. Ties in either coordinate are allowed. -/
theorem pigeonhole : WindowBound (fun t d e => gap d (e / t)) := by
  intro t d e ht _ _ x y hx hy hdist
  obtain ⟨i, j, hij, h₁, h₂⟩ := close_heights ht y hy
  have bounds (k : Fin (t+1)) : x 0 ≤ x k ∧ x k ≤ x (Fin.last t) :=
    ⟨hx (Fin.zero_le k), hx (Fin.le_last k)⟩
  apply gap_le _ _ (sq_le_sq' (by linarith) h₂) (hdist j i hij.symm)
  · exact sub_nonneg.mpr (bounds 0).2
  · exact sq_le_sq' (by linarith [(bounds i).2, (bounds j).1])
      (by linarith [(bounds i).1, (bounds j).2])

/-- Use the sharp strip bound for three centers and the pigeonhole bound otherwise. -/
def window (t : ℕ) (d e : ℝ) : ℝ :=
  if t = 2 then ThreeCenters.span d e else gap d (e / t)

theorem window_valid : WindowBound window := by
  intro t d e ht hd he x y hx hy hdist
  unfold window
  split
  · subst t
    have h₀ := ThreeCenters.span_le hd he (sub_nonneg.mpr (hx (show 0 ≤ (1 : Fin 3) by decide)))
      (sub_nonneg.mpr (hx (show (1 : Fin 3) ≤ 2 by decide))) (hy 0) (hy 1) (hy 2)
      (by rw [sub_sq_comm (x 1)]; exact hdist 0 1 (by decide))
      (by rw [sub_sq_comm (x 2)]; exact hdist 1 2 (by decide))
      (by rw [show x 1 - x 0 + (x 2 - x 1) = x 2 - x 0 by ring, sub_sq_comm (x 2)]
          exact hdist 0 2 (by decide))
    change ThreeCenters.span d e ≤ x 2 - x 0
    linarith
  · exact pigeonhole ht hd he x y hx hy hdist

/-- Longest path on increasing ranks. Every edge represents a consecutive window.
Rank zero is the initial position, so the value at rank n uses n+1 objects. -/
def longest (G : Fin (n+1) → Fin (n+1) → ℝ) (j : Fin (n+1)) : ℝ :=
  if hj : j.val = 0 then 0 else
    univ.sup' ⟨⟨0, Nat.pos_of_ne_zero hj⟩, mem_univ _⟩ fun i : Fin j.val =>
      longest G (i.castLE j.isLt.le) + G (i.castLE j.isLt.le) j
termination_by j.val
decreasing_by exact i.isLt

/-- Composition of possibly different gap bounds for every ordered pair of ranks. -/
theorem longest_le (G : Fin (n+1) → Fin (n+1) → ℝ) (x : Fin (n+1) → ℝ)
    (hg : ∀ i j, i < j → G i j ≤ x j - x i) (j : Fin (n+1)) :
    longest G j ≤ x j - x 0 := by
  rw [longest]
  split
  · have : j = 0 := Fin.ext (by assumption)
    simp [this]
  · apply sup'_le
    intro i _
    have lo := longest_le G x hg (i.castLE j.isLt.le)
    have hi := hg (i.castLE j.isLt.le) j i.isLt
    linarith
termination_by j.val
decreasing_by exact i.isLt

variable {w : ℕ → ℝ → ℝ → ℝ}

/-- Strengthening any window value strengthens the composed bound. -/
theorem longest_mono {G F : Fin (n+1) → Fin (n+1) → ℝ}
    (h : ∀ i j, i < j → G i j ≤ F i j) (j : Fin (n+1)) : longest G j ≤ longest F j := by
  conv => lhs; rw [longest]
  conv => rhs; rw [longest]
  split
  · exact le_rfl
  · apply sup'_le
    intro i hi
    apply le_sup'_of_le _ hi
    exact add_le_add (longest_mono h (i.castLE j.isLt.le)) (h _ _ i.isLt)
termination_by j.val
decreasing_by exact i.isLt

theorem continuous_longest {α : Type*} [TopologicalSpace α]
    {G : α → Fin (n+1) → Fin (n+1) → ℝ} (h : ∀ i j, i < j → Continuous (fun z => G z i j))
    (j : Fin (n+1)) : Continuous (fun z => longest (G z) j) := by
  conv => arg 1; ext z; rw [longest]
  split
  · exact continuous_const
  · refine Continuous.finset_sup'_apply _ ?_
    intro i _
    exact (continuous_longest h (i.castLE j.isLt.le)).add (h _ _ i.isLt)
termination_by j.val
decreasing_by exact i.isLt

/-- Restrict to the interval of ranks from i to j, translating its heights.
Only hypotheses on points of that interval are needed. -/
theorem on_window (hw : WindowBound w) (hd : 0 ≤ d) (he : 0 ≤ e)
    {x y : Fin (n+1) → ℝ} (hx : Monotone x) {i j : Fin (n+1)} (hij : i < j)
    (hy : ∀ k, i ≤ k → k ≤ j → y k ∈ Set.Icc b (b+e))
    (hsep : ∀ k l, i ≤ k → k ≤ j → i ≤ l → l ≤ j → k ≠ l →
      d^2 ≤ (x k - x l)^2 + (y k - y l)^2) :
    w (j.val - i.val) d e ≤ x j - x i := by
  let idx : Fin (j.val - i.val + 1) → Fin (n+1) := fun k => ⟨i.val + k.val, by omega⟩
  have bounds (k) : i ≤ idx k ∧ idx k ≤ j := by
    change i.val ≤ i.val + k.val ∧ i.val + k.val ≤ j.val
    omega
  have strict : StrictMono idx := by
    intro k l hkl
    change i.val + k.val < i.val + l.val
    omega
  have h₀ : idx 0 = i := Fin.ext (Nat.add_zero _)
  have h₁ : idx (Fin.last _) = j := Fin.ext (Nat.add_sub_of_le hij.le)
  have h := hw (t := j.val-i.val) (by omega) hd he (fun k => x (idx k)) (fun k => y (idx k) - b)
    (hx.comp strict.monotone) (by
      intro k
      obtain ⟨hl, hu⟩ := hy (idx k) (bounds k).1 (bounds k).2
      exact ⟨by linarith, by linarith⟩) (by
      intro k l hkl
      rw [sub_sub_sub_cancel_right]
      exact hsep _ _ (bounds k).1 (bounds k).2 (bounds l).1 (bounds l).2
        (strict.injective.ne hkl))
  rwa [h₀, h₁] at h

/-- The uniform window recurrence L for n+1 points. -/
def composed (w : ℕ → ℝ → ℝ → ℝ) (n : ℕ) (d e : ℝ) : ℝ :=
  longest (fun i j => w (j.val - i.val) d e) (Fin.last n)

/-- The horizontal span of n+1 centers in a strip of height e is at least
the composition of any valid window bounds. No order of input points is assumed. -/
theorem composition (hw : WindowBound w) (hd : 0 ≤ d) (he : 0 ≤ e)
    {x y : Fin (n+1) → ℝ} (hy : ∀ k, y k ∈ Set.Icc b (b+e))
    (hsep : ∀ k l, k ≠ l → d^2 ≤ (x k - x l)^2 + (y k - y l)^2) :
    composed w n d e ≤ x (Tuple.sort x (Fin.last n)) - x (Tuple.sort x 0) := by
  refine longest_le (fun i j => w (j.val - i.val) d e) (x ∘ Tuple.sort x) ?_ (Fin.last n)
  intro i j hij
  exact on_window hw hd he (y := y ∘ Tuple.sort x) (b := b) (Tuple.monotone_sort x) hij
    (fun _ _ _ => hy _) (fun _ _ _ _ _ _ h => hsep _ _ ((Tuple.sort x).injective.ne h))

/-- Smaller strip heights or larger separations can only increase the span requirement. -/
theorem composed_mono {d' e' : ℝ} (hd : 0 ≤ d) (hdd : d ≤ d') (he : 0 ≤ e) (hee : e ≤ e')
    (n : ℕ) : composed window n d e' ≤ composed window n d' e := by
  apply longest_mono
  intro i j hij
  unfold window
  split
  · exact ThreeCenters.span_mono hd hdd he hee
  · apply Real.sqrt_le_sqrt
    apply sub_le_sub (pow_le_pow_left₀ hd hdd 2)
    exact pow_le_pow_left₀ (div_nonneg he (Nat.cast_nonneg _))
      (div_le_div_of_nonneg_right hee (Nat.cast_nonneg _)) 2

theorem continuous_composed (n : ℕ) :
    Continuous (fun z : ℝ × ℝ => composed window n z.1 z.2) := by
  unfold composed
  apply continuous_longest
  intro i j hij
  unfold window
  split
  · exact ThreeCenters.continuous_span
  · exact ((continuous_fst.pow 2).sub ((continuous_snd.div_const _).pow 2)).sqrt

/-- Separation in a fixed rectangle must satisfy both span inequalities. -/
theorem dispersion (hd : 0 ≤ d) (hX : 0 ≤ X) (hY : 0 ≤ Y)
    {x y : Fin (n+1) → ℝ} (hx : ∀ k, x k ∈ Set.Icc a (a+X)) (hy : ∀ k, y k ∈ Set.Icc b (b+Y))
    (hsep : ∀ k l, k ≠ l → d^2 ≤ (x k - x l)^2 + (y k - y l)^2) :
    composed window n d Y ≤ X ∧ composed window n d X ≤ Y := by
  constructor
  · have h := composition window_valid hd hY hy hsep
    linarith [(hx (Tuple.sort x 0)).1, (hx (Tuple.sort x (Fin.last n))).2]
  · have h := composition window_valid hd hX (x := y) hx
      (fun k l h => by rw [add_comm]; exact hsep k l h)
    linarith [(hy (Tuple.sort y 0)).1, (hy (Tuple.sort y (Fin.last n))).2]

/-- Margin-threshold bound for any chosen subset indexed by its n+1 labels.
The common lower bound ρ on the margins may be negative. -/
theorem threshold (hw : WindowBound w) (hd : 0 ≤ d)
    {x y r : Fin (n+1) → ℝ} {ρ : ℝ} (hr : ∀ k, ρ ≤ r k)
    (hx : ∀ k, x k ∈ Set.Icc (a+r k) (X-r k))
    (hy : ∀ k, y k ∈ Set.Icc (b+r k) (Y-r k))
    (hsep : ∀ k l, k ≠ l → d^2 ≤ (x k - x l)^2 + (y k - y l)^2) :
    a + 2*ρ + composed w n d (max 0 (Y-b-2*ρ)) ≤ X := by
  have h := composition hw hd (le_max_left 0 (Y-b-2*ρ)) (b := b+ρ) (by
    intro k
    exact ⟨by linarith [(hy k).1, hr k], by linarith [(hy k).2, hr k, le_max_right 0 (Y-b-2*ρ)]⟩)
    hsep
  linarith [(hx (Tuple.sort x 0)).1, (hx (Tuple.sort x (Fin.last n))).2,
    hr (Tuple.sort x 0), hr (Tuple.sort x (Fin.last n))]

/-! ## Unequal margins and separations -/

theorem pairs_nonempty {i j : Fin (n+1)} (hij : i < j) :
    (Icc i j).offDiag.Nonempty :=
  ⟨(i, j), mem_offDiag.mpr ⟨left_mem_Icc.mpr hij.le, right_mem_Icc.mpr hij.le, hij.ne⟩⟩

/-- With labels in the proposed order, use the exact margins on adjacent pairs
and the smallest margin and separation in each longer window. -/
def orderGap (w : ℕ → ℝ → ℝ → ℝ) (r : Fin (n+1) → ℝ)
    (sep : Fin (n+1) → Fin (n+1) → ℝ) (height : ℝ) (i j : Fin (n+1)) : ℝ :=
  if hij : i < j then
    if j.val = i.val + 1 then gap (sep i j) (max 0 (height - r i - r j))
    else
      let ρ := (Icc i j).inf' (nonempty_Icc.mpr hij.le) r
      let d := (Icc i j).offDiag.inf' (pairs_nonempty hij) (fun p => sep p.1 p.2)
      w (j.val - i.val) d (max 0 (height - 2*ρ))
  else 0

theorem orderGap_le (hw : WindowBound w) {r x y : Fin (n+1) → ℝ}
    {sep : Fin (n+1) → Fin (n+1) → ℝ}
    (hs : ∀ i j, i ≠ j → 0 ≤ sep i j)
    (hx : Monotone x) (hy : ∀ k, y k ∈ Set.Icc (b+r k) (Y-r k))
    (hsep : ∀ k l, k ≠ l → (sep k l)^2 ≤ (x k - x l)^2 + (y k - y l)^2)
    (i j : Fin (n+1)) (hij : i < j) : orderGap w r sep (Y-b) i j ≤ x j - x i := by
  rw [orderGap, dite_eq_left hij]
  split
  · have h := le_max_right 0 (Y-b-r i-r j)
    exact gap_le (sub_nonneg.mpr (hx hij.le)) (sub_sq_comm (x i) (x j)).le
      (sq_le_sq' (by linarith [(hy i).1, (hy j).2]) (by linarith [(hy i).2, (hy j).1]))
      (hsep i j hij.ne)
  · let ρ := (Icc i j).inf' (nonempty_Icc.mpr hij.le) r
    let d := (Icc i j).offDiag.inf' (pairs_nonempty hij) (fun p => sep p.1 p.2)
    have hd : 0 ≤ d := le_inf' _ _ (fun _ hp => hs _ _ (mem_offDiag.mp hp).2.2)
    apply on_window hw hd (le_max_left 0 _) hx hij (y := y) (b := b+ρ)
    · intro k hik hkj
      have hr : ρ ≤ r k := inf'_le _ (mem_Icc.mpr ⟨hik, hkj⟩)
      exact ⟨by linarith [(hy k).1],
        by linarith [(hy k).2, le_max_right 0 (Y-b-2*ρ)]⟩
    · intro k l hik hkj hil hlj hkl
      have mem : (k,l) ∈ (Icc i j).offDiag :=
        mem_offDiag.mpr ⟨mem_Icc.mpr ⟨hik,hkj⟩, mem_Icc.mpr ⟨hil,hlj⟩, hkl⟩
      have le : d ≤ sep k l := inf'_le (fun p => sep p.1 p.2) mem
      exact (sq_le_sq' (by linarith) le).trans (hsep k l hkl)

/-- Taking the minimum over all permutations is safe because it includes
the actual horizontal order, with any tie breaking. -/
theorem order_bound (hw : WindowBound w) {r x y : Fin (n+1) → ℝ}
    {sep : Fin (n+1) → Fin (n+1) → ℝ}
    (hs : ∀ i j, i ≠ j → 0 ≤ sep i j)
    (hx : ∀ k, x k ∈ Set.Icc (a+r k) (X-r k))
    (hy : ∀ k, y k ∈ Set.Icc (b+r k) (Y-r k))
    (hsep : ∀ k l, k ≠ l → (sep k l)^2 ≤ (x k - x l)^2 + (y k - y l)^2) :
    a + max (2 * univ.sup' univ_nonempty r)
      (univ.inf' univ_nonempty fun σ : Equiv.Perm (Fin (n+1)) =>
        r (σ 0) + longest (orderGap w (r ∘ σ) (fun i j => sep (σ i) (σ j)) (Y-b))
          (Fin.last n) + r (σ (Fin.last n))) ≤ X := by
  rw [← le_sub_iff_add_le']
  apply max_le
  · obtain ⟨i, _, hi⟩ := exists_mem_eq_sup' univ_nonempty r
    rw [hi]
    linarith [(hx i).1, (hx i).2]
  · let σ := Tuple.sort x
    refine inf'_le_of_le _ (mem_univ σ) ?_
    have gh := orderGap_le hw (r := r ∘ σ) (x := x ∘ σ) (y := y ∘ σ)
      (sep := fun i j => sep (σ i) (σ j)) (fun _ _ h => hs _ _ (σ.injective.ne h))
      (Tuple.monotone_sort x) (b := b) (Y := Y) (fun i => hy (σ i))
      (fun _ _ h => hsep _ _ (σ.injective.ne h))
    have span := longest_le _ _ gh (Fin.last n)
    simp only [Function.comp_apply] at span
    linarith [(hx (σ 0)).1, (hx (σ (Fin.last n))).2]

section Chains
variable {ι : Type*} [DecidableEq ι]

/-- The least endpoint cost over chains through S ending at j. Only states
with j in S are used. Starting values can include tighter lower bounds. -/
def path (start : ι → ℝ) (cost : ι → ι → ℝ) (S : Finset ι) (j : ι) : ℝ :=
  if h : j ∈ S ∧ (S.erase j).Nonempty then
    (S.erase j).inf' h.2 fun i => path start cost (S.erase j) i + cost i j
  else start j
termination_by S.card
decreasing_by exact card_lt_card (erase_ssubset h.1)

/-- The actual order witnesses at least one endpoint whose chain fits.
For equal coordinates either order admits the required pair gaps. -/
theorem path_endpoint {start x : ι → ℝ} {cost : ι → ι → ℝ}
    (hs : ∀ j, start j ≤ x j) (hg : ∀ i j, i ≠ j → x i ≤ x j → cost i j ≤ x j - x i)
    (S : Finset ι) (hS : S.Nonempty) : ∃ j ∈ S, path start cost S j ≤ x j := by
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    obtain ⟨j, hj, hmax⟩ := S.exists_max_image x hS
    refine ⟨j, hj, ?_⟩
    rw [path]
    split
    · rename_i h
      obtain ⟨i, hi, hi'⟩ := ih _ (erase_ssubset hj) h.2
      apply inf'_le_of_le _ hi
      obtain ⟨hne, him⟩ := mem_erase.mp hi
      linarith [hg i j hne (hmax i him)]
    · exact hs j

/-- Each completely evaluated nonempty subset gives a lower bound on X,
hence so does the maximum over any collection of such subsets. Here the
height intervals may already include all original coordinate bounds. -/
theorem pair_chains {x y r lo hi : ι → ℝ} {sep : ι → ι → ℝ}
    (hx : ∀ k, x k ∈ Set.Icc (a+r k) (X-r k))
    (hy : ∀ k, y k ∈ Set.Icc (lo k) (hi k))
    (hsep : ∀ k l, k ≠ l → (sep k l)^2 ≤ (x k - x l)^2 + (y k - y l)^2)
    (S : Finset ι) (hS : S.Nonempty) :
    (S.inf' hS fun j => path (fun i => a+r i)
      (fun i k => gap (sep i k) (max (hi i - lo k) (hi k - lo i))) S j + r j) ≤ X := by
  let cost := fun i k => gap (sep i k) (max (hi i - lo k) (hi k - lo i))
  have hcost : ∀ i j, i ≠ j → x i ≤ x j → cost i j ≤ x j - x i := by
    intro i j hne hij
    apply gap_le (sub_nonneg.mpr hij) (sub_sq_comm (x i) (x j)).le _ (hsep i j hne)
    exact sq_le_sq' (by linarith [(hy i).1, (hy j).2, le_max_right (hi i-lo j) (hi j-lo i)])
      (by linarith [(hy i).2, (hy j).1, le_max_left (hi i-lo j) (hi j-lo i)])
  obtain ⟨j, hj, h⟩ := path_endpoint (fun i => (hx i).1) hcost S hS
  exact inf'_le_of_le _ hj (le_sub_iff_add_le.mp (h.trans (hx j).2))

end Chains

/-! ## Coupling the two axes -/

/-- Inverse height bound on the horizontal side domain. -/
def inverseWidth (Ry : ℝ → ℝ) (x₀ x₁ h : ℝ) : ℝ :=
  sInf {x | x ∈ Set.Icc x₀ x₁ ∧ Ry x ≤ h}

/-- An upper bound on the height gives a lower bound on the width. -/
def width (Rx Ry : ℝ → ℝ) (x₀ x₁ h : ℝ) : ℝ :=
  max x₀ (max (Rx h) (inverseWidth Ry x₀ x₁ h))

/-- Area floor from any finite cover of admissible heights. The upper endpoint
of the cell bounds the width and its lower endpoint bounds the height. -/
theorem area_floor {ι : Type*} {lo hi : ι → ℝ} {cells : Finset ι} (hc : cells.Nonempty)
    {x₀ x₁ : ℝ} (hx : X ∈ Set.Icc x₀ x₁) (hx₀ : 0 ≤ x₀)
    {Rx Ry : ℝ → ℝ} (hmono : Antitone Rx) (hX : Rx Y ≤ X) (hY : Ry X ≤ Y)
    (cover : ∃ i ∈ cells, Y ∈ Set.Icc (lo i) (hi i)) (hy : 0 ≤ Y) :
    (cells.inf' hc fun i => lo i * width Rx Ry x₀ x₁ (hi i)) ≤ X * Y := by
  obtain ⟨i, hi', hl, hu⟩ := cover
  have hinv : inverseWidth Ry x₀ x₁ (hi i) ≤ X :=
    csInf_le ⟨x₀, fun _ h => h.1.1⟩ ⟨hx, hY.trans hu⟩
  have hwidth : width Rx Ry x₀ x₁ (hi i) ≤ X :=
    max_le hx.1 (max_le ((hmono hu).trans hX) hinv)
  have hn : 0 ≤ width Rx Ry x₀ x₁ (hi i) := hx₀.trans (le_max_left _ _)
  refine inf'_le_of_le _ hi' ?_
  rw [mul_comm X Y]
  exact mul_le_mul hl hwidth hn hy

/-- The mesh estimate needs attainment of the inverse width and feasibility
of each retained upper height. The minimizing cell then supplies a shape
satisfying both axis requirements within Mδ of the area floor. -/
theorem area_mesh_error {ι : Type*} {lo hi : ι → ℝ} {cells : Finset ι} (hc : cells.Nonempty)
    {x₀ x₁ y₀ y₁ M δ : ℝ} (hx₀ : 0 ≤ x₀) (hδ : 0 ≤ δ)
    {Rx Ry : ℝ → ℝ} (hmono : Antitone Ry)
    (bounds : ∀ i ∈ cells, hi i ∈ Set.Icc y₀ y₁ ∧ hi i - lo i ≤ δ)
    (attain : ∀ i ∈ cells, Ry (inverseWidth Ry x₀ x₁ (hi i)) ≤ hi i)
    (upper : ∀ i ∈ cells, width Rx Ry x₀ x₁ (hi i) ≤ min M x₁) :
    ∃ x ∈ Set.Icc x₀ x₁, ∃ y ∈ Set.Icc y₀ y₁, Rx y ≤ x ∧ Ry x ≤ y ∧
      x*y ≤ (cells.inf' hc fun i => lo i * width Rx Ry x₀ x₁ (hi i)) + M*δ := by
  obtain ⟨i, hi', heq⟩ := exists_mem_eq_inf' hc (fun j => lo j * width Rx Ry x₀ x₁ (hi j))
  let x := width Rx Ry x₀ x₁ (hi i)
  have lower : x₀ ≤ x := le_max_left _ _
  obtain ⟨hM, hx⟩ := le_min_iff.mp (upper i hi')
  obtain ⟨hy, mesh⟩ := bounds i hi'
  refine ⟨x, ⟨lower, hx⟩, hi i, hy, le_max_of_le_right (le_max_left _ _),
    (hmono (le_max_of_le_right (le_max_right _ _))).trans (attain i hi'), ?_⟩
  rw [heq]
  have h₁ := mul_le_mul_of_nonneg_left mesh (hx₀.trans lower)
  have h₂ := mul_le_mul_of_nonneg_right hM hδ
  change x * δ ≤ M * δ at h₂
  change x * hi i ≤ lo i * x + M * δ
  linarith only [h₁, h₂]

end
end Minlp.PackingWindows
