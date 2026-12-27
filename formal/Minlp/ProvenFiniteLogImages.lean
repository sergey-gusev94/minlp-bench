module

public import Minlp.FiniteLog
public import Minlp.DiagonalAttainment
public import Mathlib.Data.Int.Interval

@[expose] public section

/-!
# Projections and shared lifts for finite images

For a free choice, the two extreme entries suffice to recover the whole
McCormick envelope. For fixed choices with two values, a native envelope on
any smaller box suffices. The numerical construction shares the same exact
selectors across function, product, root and quotient bands.
-/

noncomputable section
namespace Minlp.FiniteLog

open Set Finset
open scoped Classical

variable {ι : Type*} [Fintype ι]
variable {v p z : ι → ℝ} {a b L U s t w : ℝ}

section Projections

/-- Tightening either interval can only tighten the McCormick set. -/
theorem nested_boxes {a' b' L' U' : ℝ} (ha : a ≤ a') (hb : b' ≤ b)
    (hL : L ≤ L') (hU : U' ≤ U) (h : McCormick a' b' L' U' s t w) :
    McCormick a b L U s t w := by
  obtain ⟨hs, ht, h₁, h₂⟩ := h
  have lt := hL.trans ht.1
  have tu := ht.2.trans hU
  refine ⟨⟨ha.trans hs.1, hs.2.trans hb⟩, ⟨lt, tu⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · linarith only [h₁.1, mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr lt),
      mul_nonneg (sub_nonneg.mpr hL) (sub_nonneg.mpr hs.1)]
  · linarith only [h₁.2, mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr tu),
      mul_nonneg (sub_nonneg.mpr hU) (sub_nonneg.mpr hs.1)]
  · linarith only [h₂.1, mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr lt),
      mul_nonneg (sub_nonneg.mpr hL) (sub_nonneg.mpr hs.2)]
  · linarith only [h₂.2, mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr tu),
      mul_nonneg (sub_nonneg.mpr hU) (sub_nonneg.mpr hs.2)]

/-- At most two distinct values, with all individual weights fixed. -/
theorem subbox_lift (hp : Weights p) (hv : ∀ i, v i = a ∨ v i = b)
    {a' b' L' U' : ℝ} (ha : a ≤ a') (hb : b' ≤ b) (hL : L ≤ L') (hU : U' ≤ U)
    (h : McCormick a' b' L' U' (value v p) t w) :
    ∃ z, Rows L U p t z ∧ value v z = w := by
  have hh := nested_boxes ha hb hL hU h
  exact (two_values hp (hh.1.1.trans hh.1.2) hv).mpr hh

/-- Every separate bit product satisfies its four McCormick inequalities. -/
theorem individual_planes (hp : Weights p) (hz : Rows L U p t z) (i : ι) :
    McCormick 0 1 L U (p i) t (z i) := by
  have hb : ∀ j, choice i j ∈ Set.Icc 0 1 := by
    intro j
    unfold choice
    split <;> simp
  simpa [value, choice] using planes hp hb hz

/-- If the selectors are free, the projection depends only on the two
extreme entries, even for larger menus. Endpoints may coincide. -/
theorem free_projection (hv : ∀ i, v i ∈ Set.Icc a b) (ha : a ∈ Set.range v)
    (hb : b ∈ Set.range v) :
    (∃ p z, Weights p ∧ value v p = s ∧ Rows L U p t z ∧ value v z = w) ↔
      McCormick a b L U s t w := by
  constructor
  · rintro ⟨p, z, hp, rfl, hz, rfl⟩
    exact planes hp hv hz
  obtain ⟨i, hi⟩ := ha
  obtain ⟨j, hj⟩ := hb
  intro h
  rcases (h.1.1.trans h.1.2).eq_or_lt with rfl | lt
  · have hs := le_antisymm h.1.2 h.1.1
    have hz := lift (choice_weights i) h.2.1
    refine ⟨_, _, choice_weights i, by rw [choice_value, hi, hs], hz, ?_⟩
    have he : value v _ = v i * t := (product i id v hz).2
    rw [he, hi]
    have hh := h.2.2.1
    rw [hs] at hh
    simp only [sub_self, mul_zero, Set.mem_Icc] at hh
    linarith [hh.1, hh.2]
  obtain ⟨hs, ht, hw₁, hw₂⟩ := h
  let mix (u v : ℝ) := fun k => (u * choice i k + v * choice j k) / (b-a)
  have den := sub_pos.mpr lt
  have total (u v : ℝ) : ∑ k, mix u v k = (u+v)/(b-a) := by
    simp only [mix, div_eq_mul_inv, ← sum_mul, sum_add_distrib, ← mul_sum, (choice_weights _).2, mul_one]
  have weighted (u y : ℝ) : value v (mix u y) = (u*a+y*b)/(b-a) := by
    unfold value
    simp only [mix, ← mul_div_assoc]
    simp only [div_eq_mul_inv, ← sum_mul, mul_add, sum_add_distrib]
    simp [choice, hi, hj, mul_comm]
  have between {d x y u v : ℝ} (hx : d*x ≤ u) (hy : d*y ≤ v) (k : ι) :
      d * mix x y k ≤ mix u v k := by
    unfold mix
    rw [← mul_div_assoc, mul_add, ← mul_assoc, ← mul_assoc]
    exact div_le_div_of_nonneg_right
      (add_le_add (mul_le_mul_of_nonneg_right hx ((choice_weights i).1 k))
        (mul_le_mul_of_nonneg_right hy ((choice_weights j).1 k))) den.le
  refine ⟨mix (b-s) (s-a), mix (b*t-w) (w-a*t), ⟨?_, ?_⟩, ?_, ⟨?_, fun k => ⟨?_, ?_⟩⟩, ?_⟩
  · intro k
    exact div_nonneg (add_nonneg (mul_nonneg (sub_nonneg.mpr hs.2) ((choice_weights i).1 k))
      (mul_nonneg (sub_nonneg.mpr hs.1) ((choice_weights j).1 k))) den.le
  · rw [total, div_eq_iff den.ne']
    ring
  · rw [weighted, div_eq_iff den.ne']
    ring
  · rw [total, div_eq_iff den.ne']
    ring
  · exact between hw₂.1 hw₁.1 k
  · unfold mix
    rw [← mul_div_assoc, mul_add U, ← mul_assoc U, ← mul_assoc U]
    exact div_le_div_of_nonneg_right
      (add_le_add (mul_le_mul_of_nonneg_right hw₂.2 ((choice_weights i).1 k))
        (mul_le_mul_of_nonneg_right hw₁.2 ((choice_weights j).1 k))) den.le
  · rw [weighted, div_eq_iff den.ne']
    ring

end Projections

/-- Substituting every shared output preserves the projected feasible points
together with their objective values, under arbitrary remaining constraints. -/
theorem table_substitution {X K : Type*} (v : ι → ℝ) (s : X → ℝ) (f : K → ℝ → ℝ)
    (feasible : X → (K → ℝ) → Prop) (obj : X → (K → ℝ) → ℝ)
    (cover : ∀ x, feasible x (fun k => f k (s x)) → s x ∈ Set.range v) :
    {q : X × ℝ | ∃ (r : K → ℝ) (p : ι → ℝ), (∃ i, p = choice i) ∧ s q.1 = value v p ∧
      (∀ k, r k = value (f k ∘ v) p) ∧ feasible q.1 r ∧ obj q.1 r = q.2} =
    {q : X × ℝ | feasible q.1 (fun k => f k (s q.1)) ∧
      obj q.1 (fun k => f k (s q.1)) = q.2} := by
  ext ⟨x, y⟩
  constructor
  · rintro ⟨r, p, hp, hs, hr, ok, eq⟩
    have e := (shared_tables (s := s x) v f r).mp ⟨p, hp, hs, hr⟩
    rw [funext e.2] at ok eq
    exact ⟨ok, eq⟩
  · rintro ⟨ok, eq⟩
    obtain ⟨p, hp, hs, hr⟩ := (shared_tables (s := s x) v f (fun k => f k (s x))).mpr
      ⟨cover x ok, fun _ => rfl⟩
    exact ⟨_, p, hp, hs, hr, ok, eq⟩

/-- Integral marginals concentrate a nonnegative joint table in one cell. -/
theorem joint_cell {κ : Type*} [Fintype κ] (i : ι) (j : κ) (h : ι → κ → ℝ)
    (hn : ∀ u v, 0 ≤ h u v) (hr : ∀ u, ∑ v, h u v = choice i u)
    (hc : ∀ v, ∑ u, h u v = choice j v) :
    ∀ u v, h u v = choice i u * choice j v := by
  have zero (u : ι) (ne : u ≠ i) (v : κ) : h u v = 0 := by
    have he := single_le_sum (s := univ) (f := h u) (fun k _ => hn u k) (mem_univ v)
    rw [hr, choice, ite_eq_right ne.symm] at he
    exact le_antisymm he (hn u v)
  intro u v
  by_cases ne : u = i
  · subst u
    rw [← hc, sum_eq_single_of_mem i (mem_univ i) (fun u _ hu => zero u hu v)]
    simp [choice]
  · simp [choice, Ne.symm ne, zero u ne]

/-- An attempted insertion has an index, a previous partial sum and a
last-coordinate choice. Equal resulting sums still count separately. -/
theorem convolution_attempts (n : ℕ) (S : ℕ → Finset ℝ) (l u : ℕ → ℤ) :
    ((range n).sigma fun i => S i ×ˢ Finset.Icc (l i) (u i)).card =
      ∑ i ∈ range n, (S i).card * (u i + 1 - l i).toNat := by
  simp only [card_sigma, card_product, Int.card_Icc]

/-- Eliminating the base selector and its product leaves two inequalities
per explicit product and one pair on their residual sum. -/
theorem reduced_partition (c : ℝ) (v : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (hs : ∑ i, p i ≤ 1) (z : ι → ℝ) (L U t : ℝ) :
    let q := fun i : Option ι => i.elim (1 - ∑ j, p j) p
    let y := fun i : Option ι => i.elim (t - ∑ j, z j) z
    Weights q ∧ (Rows L U q t y ↔
      (t - ∑ j, z j) ∈ Set.Icc (L * (1 - ∑ j, p j)) (U * (1 - ∑ j, p j)) ∧
      ∀ j, z j ∈ Set.Icc (L * p j) (U * p j)) ∧
      value (fun i : Option ι => i.elim c v) y = c*t + ∑ j, (v j - c) * z j := by
  intro q y
  refine ⟨(base_choice c v hp hs).1, ?_, ?_⟩
  · constructor
    · exact fun h => ⟨h.2 none, fun j => h.2 (some j)⟩
    · rintro ⟨h₀, h⟩
      refine ⟨by simp [y, Fintype.sum_option], ?_⟩
      rintro (_ | j)
      · exact h₀
      · exact h j
  · simp only [value, y, Fintype.sum_option, Option.elim_none, Option.elim_some, sub_mul,
      sum_sub_distrib, ← mul_sum]
    ring

/-- The four endpoint quotients suffice over a denominator interval of
either sign. Apply this separately in each selected neighbourhood. -/
theorem quotient_endpoints {n l u : ℝ} (hn : n ∈ Set.Icc l u)
    (hs : s ∈ Set.Icc a b) (nz : (0 : ℝ) ∉ Set.Icc a b)
    (hla : l/a ∈ Set.Icc L U) (hlb : l/b ∈ Set.Icc L U)
    (hua : u/a ∈ Set.Icc L U) (hub : u/b ∈ Set.Icc L U) :
    n/s ∈ Set.Icc L U := by
  have low (c x : ℝ) (ha : c*a ≤ x) (hb : c*b ≤ x) : c*s ≤ x := by
    rcases le_total 0 c with hc | hc
    · exact (mul_le_mul_of_nonneg_left hs.2 hc).trans hb
    · exact (mul_le_mul_of_nonpos_left hs.1 hc).trans ha
  have high (c x : ℝ) (ha : x ≤ c*a) (hb : x ≤ c*b) : x ≤ c*s := by
    rcases le_total 0 c with hc | hc
    · exact ha.trans (mul_le_mul_of_nonneg_left hs.1 hc)
    · exact hb.trans (mul_le_mul_of_nonpos_left hs.2 hc)
  by_cases ha : 0 < a
  · have hpos := ha.trans_le hs.1
    have hb := hpos.trans_le hs.2
    exact ⟨(le_div_iff₀ hpos).mpr ((low L l ((le_div_iff₀ ha).mp hla.1)
      ((le_div_iff₀ hb).mp hlb.1)).trans hn.1),
      (div_le_iff₀ hpos).mpr (hn.2.trans (high U u ((div_le_iff₀ ha).mp hua.2)
        ((div_le_iff₀ hb).mp hub.2)))⟩
  have hb : b < 0 := lt_of_not_ge (fun h => nz ⟨le_of_not_gt ha, h⟩)
  have hneg := hs.2.trans_lt hb
  have ha' := hs.1.trans_lt hneg
  exact ⟨(le_div_iff_of_neg hneg).mpr (hn.2.trans (high L u ((le_div_iff_of_neg ha').mp hua.1)
    ((le_div_iff_of_neg hb).mp hub.1))),
    (div_le_iff_of_neg hneg).mpr ((low U l ((div_le_iff_of_neg ha').mp hla.2)
      ((div_le_iff_of_neg hb).mp hlb.2)).trans hn.1)⟩

section Nominal

open scoped Pointwise in
/-- The same rounded tuple both belongs to the widened convolution and
bounds displacement of the observed argument, including evaluation error. -/
theorem convolution_radius {x l u β η : ι → ℝ} {k : ι → ℤ} (c e : ℝ)
    (hx : ∀ i, x i ∈ Set.Icc (l i - β i) (u i + β i))
    (hk : ∀ i, |x i - (k i : ℝ)| ≤ η i)
    (he : |s - (c + value v x)| ≤ e) :
    let y := c + value v (fun i => k i)
    (y - c ∈ ∑ i, (fun n : ℤ => v i * n) ''
      Set.Icc ⌈l i - β i - η i⌉ ⌊u i + β i + η i⌋) ∧
    |s-y| ≤ e + ∑ i, |v i| * η i := by
  intro y
  refine ⟨(convolution c v _ _).mpr ⟨k, fun i => canonical_box (hx i) (hk i), rfl⟩, ?_⟩
  rw [show s-y = (s - (c + value v x)) + (value v x - value v (fun i => k i)) by
    dsimp [y]; ring]
  exact (abs_add_le _ _).trans (add_le_add he (value_error v hk))

/-- The strict packing margin produces an integral partition with its base
choice. Every copied bit is within its own link allowance. -/
theorem copied_partition {c ρ : ℝ} {x η : ι → ℝ} {k : ι → ℤ} (hc : 0 < c)
    (hk : ∀ i, |x i - (k i : ℝ)| ≤ η i) (hn : ∀ i, 0 ≤ k i)
    (hupper : c * (∑ i, x i) ≤ c + ρ) (hu : ρ < c * (1 - ∑ i, η i)) :
    ∃ i : Option ι, (∀ j, choice i (some j) = k j ∧ |x j - choice i (some j)| ≤ η j) ∧
      choice i none = 1 - ∑ j, (k j : ℝ) := by
  have hle := (packing_margin (ρ' := 0) hc hk hupper hu).1
  let b : Option ι → ℤ := fun i => i.elim (1 - ∑ j, k j) k
  have hb : ∀ i, 0 ≤ b i := by
    rintro (_ | j)
    · exact sub_nonneg.mpr hle
    · exact hn j
  obtain ⟨i, hi⟩ := integer_choice hb (by simp [b, Fintype.sum_option])
  refine ⟨i, fun j => ?_, ?_⟩
  · rw [← hi]
    exact ⟨rfl, hk j⟩
  · rw [← hi]
    simp [b]

private theorem scaled_product (v p : ι → ℝ) (t A T : ℝ) :
    value (fun i => v i / A) (fun i => p i * (t/T)) =
      value v (fun i => p i * t) / (A*T) := by
  simp only [value, ← mul_div_assoc (p _) t T, div_mul_div_comm]
  simp only [div_eq_mul_inv, ← sum_mul]

/-- Direct encoding uses α = 1. For a carrier equality the constant c
is its right side and d contains the negated choice coefficients. -/
theorem scaled_quotient {c α n W s₀ δ M : ℝ} (d p : ι → ℝ)
    (hc : c + value d p = α * s₀) (hW : 0 < W) (hs : s ≠ 0)
    (hd : |s - s₀| ≤ δ) (hm : |n/s| ≤ M) :
    let w := (n/s)/W
    |c * W * w + value (fun i => d i * W) (fun i => p i * w) - α*n| ≤ |α| * δ * M := by
  intro w
  have he : W * w = n/s := mul_div_cancel₀ _ hW.ne'
  have hv : value (fun i => d i * W) (fun i => p i * w) = value d p * (W * w) := by
    rw [value, value, sum_mul]
    exact sum_congr rfl fun i _ => mul_mul_mul_comm _ _ _ _
  rw [hv, mul_assoc c, ← add_mul, hc, he,
    show α * s₀ * (n/s) - α*n = α * (s₀-s) * (n/s) by
      rw [mul_sub, sub_mul, mul_assoc α s, mul_div_cancel₀ _ hs],
    abs_mul, abs_mul, abs_sub_comm s₀]
  exact mul_le_mul (mul_le_mul_of_nonneg_left hd (abs_nonneg _)) hm (abs_nonneg _)
    (mul_nonneg (abs_nonneg _) ((abs_nonneg _).trans hd))

/-- Given the chosen entry in each certified neighbourhood, one selector
family and the products with these selectors satisfy all scaled nominal bands.
The index type may vary across groups. In particular, the two operands of a
root product can use the same group. -/
theorem shared_bands {G : Type*} {J : G → Type*} [∀ g, Fintype (J g)]
    (v : ∀ g, J g → ℝ) (s δ : G → ℝ) (pick : ∀ g, J g)
    (hs : ∀ g, |s g - v g (pick g)| ≤ δ g) :
    ∃ p : ∀ g, J g → ℝ,
      (∀ g, p g = choice (pick g) ∧ Weights (p g) ∧ |s g - value (v g) (p g)| ≤ δ g) ∧
      (∀ g L U t, t ∈ Set.Icc L U → Rows L U (p g) t (fun i => p g i * t)) ∧
      (∀ g (l u : J g → ℝ) (f : ℝ → ℝ),
        (∀ j x, |x - v g j| ≤ δ g → f x ∈ Set.Icc (l j) (u j)) →
        f (s g) ∈ Set.Icc (value l (p g)) (value u (p g)) ∧
        ∀ t β W A T : ℝ, -β ≤ t → 0 ≤ β → u (pick g) - l (pick g) ≤ W → 0 < A → 0 < T →
          f (s g) * t / (A*T) ∈ Set.Icc
            (value (fun i => l i / A) (fun i => p g i * (t/T)) - W*β/(A*T))
            (value (fun i => u i / A) (fun i => p g i * (t/T)) + W*β/(A*T))) ∧
      (∀ g h (a : J g → ℝ) (b : J h → ℝ) A B ea eb (D E : ℝ),
        0 ≤ s g → 0 ≤ s h → 0 < D → 0 < E →
        |Real.sqrt (s g) - a (pick g)| ≤ ea → |Real.sqrt (s h) - b (pick h)| ≤ eb →
        |a (pick g)| ≤ A → |b (pick h)| ≤ B →
        |Real.sqrt (s g * s h)/(D*E) -
          value (fun i => a i/D) (fun i => p g i * value (fun j => b j/E) (p h))| ≤
          (A*eb + B*ea + ea*eb)/(D*E)) ∧
      ∀ g n M (W : ℝ) c α (d : J g → ℝ), 0 < W → s g ≠ 0 → |n / s g| ≤ M →
        c + value d (p g) = α * v g (pick g) →
        let w := (n / s g) / W
        |c * W * w + value (fun i => d i * W) (fun i => p g i * w) - α*n| ≤ |α| * δ g * M := by
  refine ⟨fun g => choice (pick g), fun g => ⟨rfl, choice_weights _, by simpa using hs g⟩,
    fun _ _ _ _ ht => lift (choice_weights _) ht, ?_, ?_, ?_⟩
  · intro g l u f hf
    have hy := hf (pick g) (s g) (hs g)
    refine ⟨by simpa using hy, fun t β W A T ht hβ hw hA hT => ?_⟩
    have band := product_band (pick g) ht hβ hy hw
      (lift (choice_weights _) (show t ∈ Set.Icc t t from ⟨le_rfl, le_rfl⟩))
    rw [scaled_product, scaled_product, ← sub_div, ← add_div]
    exact ⟨div_le_div_of_nonneg_right band.1 (mul_pos hA hT).le,
      div_le_div_of_nonneg_right band.2 (mul_pos hA hT).le⟩
  · intro g h a b A B ea eb D E hg _ hD hE ha hb hA hB
    have eq (t : ℝ) : value a (fun i => choice (pick g) i * t) = a (pick g) * t :=
      (product (pick g) id a (lift (choice_weights _)
        (show t ∈ Set.Icc t t from ⟨le_rfl, le_rfl⟩))).2
    rw [choice_value, scaled_product, eq, ← sub_div, abs_div, abs_of_pos (mul_pos hD hE)]
    exact div_le_div_of_nonneg_right (root_band hg ha hb hA hB) (mul_pos hD hE).le
  · intro g n M W c α d hW hn hm hc
    exact scaled_quotient d _ hc hW hn (hs g) hm

end Nominal

section Enclosures
open Real

/-- Rounding the series argument down by at most ε costs at most 3ε in
the logarithm on the reduced interval. Bounding the log of a ratio suffices. -/
theorem rounded_log_series {z r ε : ℝ} (hr : 0 ≤ r) (hle : r ≤ z)
    (hz : z ≤ 1/3) (hε : z - r ≤ ε) (n : ℕ) :
    log ((1+z)/(1-z)) - 2 * ∑ i ∈ range n, r^(2*i+1) / (2*(i:ℝ)+1) ∈
      Set.Icc 0 (2 * r^(2*n+1) / ((2*(n:ℝ)+1) * (1-r^2)) + 3*ε) := by
  have h₁ : 0 < 1-z := by linarith
  have h₂ : 0 < 1-r := by linarith
  have h₃ : 0 < 1+r := by linarith
  have h₄ : 0 < 1+z := by linarith
  have pos : 0 < (1+r)/(1-r) := div_pos h₃ h₂
  have pos' : 0 < (1+z)/(1-z) := div_pos h₄ h₁
  have lower := (log_le_log_iff pos pos').mpr
    ((div_le_div_iff₀ h₂ h₁).mpr (by nlinarith))
  have upper : log ((1+z)/(1-z)) - log ((1+r)/(1-r)) ≤ 3*ε := by
    rw [← log_div pos'.ne' pos.ne']
    apply (log_le_sub_one_of_pos (div_pos pos' pos)).trans
    rw [show (1+z)/(1-z)/((1+r)/(1-r)) - 1 = 2*(z-r)/((1-z)*(1+r)) by
      field_simp; ring, div_le_iff₀ (mul_pos h₁ h₃)]
    have hd : (2:ℝ)/3 ≤ (1-z)*(1+r) := by
      linarith only [hz, mul_nonneg h₁.le hr]
    linarith only [hε, mul_le_mul_of_nonneg_left hd ((sub_nonneg.mpr hle).trans hε)]
  obtain ⟨lo, hi⟩ := DiagonalAttainment.log_tail hr (by linarith) n
  exact ⟨by linarith only [lower, lo], by linarith only [upper, hi]⟩

/-- The reduced argument is nonnegative. For n = 33 this gives the
degree-32 remainder before repeated squaring and possible inversion. -/
theorem reduced_exp_series {y : ℝ} (hy : 0 ≤ y) (hle : y ≤ 1/2) (n : ℕ) :
    exp y - ∑ i ∈ range n, y^i / i.factorial ∈
      Set.Icc 0 (2 * y^n / n.factorial) := by
  have hd : (1:ℝ)/2 ≤ 1 - y / (n+1 : ℝ) := by
    have hu : y / (n+1 : ℝ) ≤ 1/2 := by
      rw [div_le_iff₀ (by positivity)]
      linarith [(Nat.cast_nonneg (α := ℝ) n)]
    linarith
  obtain ⟨lo, hi⟩ := DiagonalAttainment.exp_tail hy (by linarith) n
  refine ⟨lo, hi.trans ?_⟩
  rw [div_le_iff₀ (by linarith : 0 < 1 - y / (n+1 : ℝ)), mul_div_assoc]
  linarith only [mul_le_mul_of_nonneg_left hd
    (show 0 ≤ y^n / (n.factorial : ℝ) by positivity)]

end Enclosures
end Minlp.FiniteLog
