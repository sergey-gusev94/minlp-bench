module

public import Minlp.RectangleLayout
public import Mathlib.Basic.Real.Basic
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Bounds for flexible rooms in a fixed outline

Supplement A, `dissection-layouts`. Each residual premise includes evaluation error.
All calculations after these premises use real arithmetic. The search needs no
assumption on area slack or on the quality of a floating-point multiplier proposal.
-/

namespace Minlp.Dissection

open Finset Matrix
open Minlp.RectangleLayout
noncomputable section

/-! ## Outer bounds and area rows -/

variable {ρ : ℝ}

/-- Widen an upper side. Negate both arguments to widen a lower side. -/
theorem widen {x b : ℝ} (small : ρ < 1) (hρ : 0 ≤ ρ)
    (h : x - b ≤ ρ * (1 + |b| + |x - b|)) :
    x - b ≤ ρ * (1 + |b|) / (1 - ρ) := by
  by_cases hxb : x ≤ b
  · exact (sub_nonpos.mpr hxb).trans (div_nonneg (by positivity) (sub_nonneg.mpr small.le))
  rw [abs_of_nonneg (sub_nonneg.mpr (le_of_not_ge hxb))] at h
  rw [le_div_iff₀ (sub_pos.mpr small)]
  linarith

theorem center_radius {x w v W : ℝ} (hρ : ρ < 1) (hw : 0 ≤ w) (hv : w ≤ v)
    (hW : 0 ≤ W)
    (left : w/2 - x ≤ ρ * (1 + W + v/2 + |x|))
    (right : x + w/2 - W ≤ ρ * (1 + W + v/2 + |x|)) :
    |x| ≤ (W + v/2 + ρ * (1 + W + v/2)) / (1 - ρ) := by
  rw [le_div_iff₀ (by linarith : 0 < 1 - ρ)]
  rcases le_total 0 x with h | h
  · rw [abs_of_nonneg h] at right ⊢
    linarith
  · rw [abs_of_nonpos h] at left ⊢
    linarith

variable {J : Type*} [Fintype J]

theorem affine {a z R : J → ℝ} {b : ℝ} (hρ : 0 ≤ ρ) (hz : ∀ j, |z j| ≤ R j)
    (row : a ⬝ᵥ z - b ≤ ρ * (1 + |b| + ∑ j, |a j * z j|)) :
    a ⬝ᵥ z - b ≤ ρ * (1 + |b| + ∑ j, |a j| * R j) := by
  refine row.trans (mul_le_mul_of_nonneg_left (add_le_add_right
    (sum_le_sum fun j _ => ?_) _) hρ)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hz j) (abs_nonneg _)

/-- The reserve also applies after inserting tangent coefficients. -/
theorem round_row {a a' z R : J → ℝ} {b : ℝ} (hz : ∀ j, |z j| ≤ R j)
    (row : a ⬝ᵥ z ≤ b) :
    a' ⬝ᵥ z ≤ b + ∑ j, |a' j - a j| * R j := by
  have h : (a' - a) ⬝ᵥ z ≤ ∑ j, |a' j - a j| * R j := by
    refine sum_le_sum fun j _ => (le_abs_self _).trans ?_
    rw [abs_mul, Pi.sub_apply]
    exact mul_le_mul_of_nonneg_left (hz j) (abs_nonneg _)
  rw [sub_dotProduct] at h
  linarith

theorem reciprocal {a w h l u : ℝ} (hρ : 0 ≤ ρ) (ha : 0 ≤ a) (hl : 0 < l)
    (hw : l ≤ w) (hu : h ≤ u) (row : a/w - h ≤ ρ * (1 + a/w + h)) :
    a/w - h ≤ ρ * (1 + a/l + u) :=
  row.trans (mul_le_mul_of_nonneg_left
    (add_le_add (add_le_add_right (div_le_div_of_nonneg_left ha hl hw) _) hu) hρ)

/-- Lower bound reduction and arbitrary positive tangent points, also with
the two dimensions exchanged. -/
theorem area {a w h u τ : ℝ} (ha : 0 < a) (hw : 0 < w) (hu : h ≤ u)
    (row : a/w - h ≤ τ) :
    a/(u + τ) ≤ w ∧ ∀ t : ℝ, 0 < t → 2*a/t - a/t^2*w - h ≤ τ := by
  constructor
  · have pos : 0 < u + τ := by linarith [div_pos ha hw]
    rw [div_le_iff₀ pos, mul_comm]
    exact (div_le_iff₀ hw).mp (by linarith)
  · intro t ht
    have tang : 2*a/t - a/t^2*w ≤ a/w := by
      field_simp
      nlinarith only [mul_nonneg ha.le (sq_nonneg (w - t))]
    linarith

/-! ## Rounded integer codes -/

/-- The two axis differences are centre of i minus centre of j. -/
structure Rows (x y s t M N b c e f : ℝ) : Prop where
  right : s - M*(b+c) ≤ x + e
  left : s - M*(1+b-c) ≤ -x + e
  above : t - N*(1-b+c) ≤ y + f
  below : t - N*(2-b-c) ≤ -y + f

variable {x y s t M N b c e f η : ℝ} {p q : ℕ}

/-- The side zero is widened too. An integer within η of that widened
domain is nonnegative whenever the two allowances sum to less than one. -/
theorem rounded_nonneg {n : ℤ} (side : -ρ/(1-ρ) ≤ b)
    (near : |b - n| ≤ η) (small : ρ/(1-ρ) + η < 1) : 0 ≤ n := by
  have h : (-1:ℝ) < n := by
    rw [neg_div] at side
    linarith [(abs_le.mp near).2]
  have k : (-1:ℤ) < n := by exact_mod_cast h
  omega

/-- Integrality error is paid once per binary term, including on the
source domain before the two rounded integers are known to be binary. -/
theorem Rows.round (h : Rows x y s t M N b c e f) (hm : 0 ≤ M) (hn : 0 ≤ N)
    (hb : |b - p| ≤ η) (hc : |c - q| ≤ η) :
    Rows x y s t M N p q (e + 2*M*η) (f + 2*N*η) := by
  obtain ⟨bl,bu⟩ := abs_le.mp hb
  obtain ⟨cl,cu⟩ := abs_le.mp hc
  constructor
  · linarith only [h.right, mul_le_mul_of_nonneg_left bu hm, mul_le_mul_of_nonneg_left cu hm]
  · linarith only [h.left, mul_le_mul_of_nonneg_left bu hm, mul_le_mul_of_nonneg_left cl hm]
  · linarith only [h.above, mul_le_mul_of_nonneg_left bl hn, mul_le_mul_of_nonneg_left cu hn]
  · linarith only [h.below, mul_le_mul_of_nonneg_left bl hn, mul_le_mul_of_nonneg_left cl hn]

/-- The wall estimates follow by subtracting widened containment rows. -/
theorem walls {i j w v W l r : ℝ}
    (il : w/2 ≤ i+l) (iu : i+w/2 ≤ W+r) (jl : v/2 ≤ j+l) (ju : j+v/2 ≤ W+r) :
    |i-j| ≤ W - (w+v)/2 + (l+r) := by
  rw [abs_le]
  constructor <;> linarith

/-- The strict margin excludes all other nonnegative integer codes, even
when the original bounds on the two variables exceed one. -/
theorem Rows.binary {W H l u sw sh : ℝ}
    (h : Rows x y s t M N p q e f) (hm : 0 ≤ M) (hn : 0 ≤ N)
    (hx : |x| ≤ W-s+l) (hy : |y| ≤ H-t+u) (hs : sw ≤ s) (ht : sh ≤ t)
    (mx : 0 < 2*sw+M-W-l-e) (my : 0 < 2*sh+N-H-u-f) :
    p ≤ 1 ∧ q ≤ 1 := by
  obtain ⟨xl,_⟩ := abs_le.mp hx
  obtain ⟨yl,yu⟩ := abs_le.mp hy
  have a : (q:ℝ) < p + 2 := by
    by_contra! bad
    linarith only [xl, hs, mx, h.left, mul_le_mul_of_nonneg_left bad hm]
  have d : (p:ℝ) < q + 2 := by
    by_contra! bad
    linarith only [yu, ht, my, h.above, mul_le_mul_of_nonneg_left bad hn]
  have k : (p:ℝ) + q < 3 := by
    by_contra! bad
    linarith only [yl, ht, my, h.below, mul_le_mul_of_nonneg_left bad hn]
  have a' : q < p + 2 := by exact_mod_cast a
  have d' : p < q + 2 := by exact_mod_cast d
  have k' : p + q < 3 := by exact_mod_cast k
  omega

def Decoded (p q : ℕ) (x y s t : ℝ) : Prop :=
  (p = 0 ∧ q = 0 ∧ s ≤ x) ∨ (p = 0 ∧ q = 1 ∧ s ≤ -x) ∨
  (p = 1 ∧ q = 0 ∧ t ≤ y) ∨ (p = 1 ∧ q = 1 ∧ t ≤ -y)

theorem Rows.decode (h : Rows x y s t M N p q e f) (codes : p ≤ 1 ∧ q ≤ 1) :
    Decoded p q x y (s-e) (t-f) := by
  rcases (show p = 0 ∨ p = 1 by omega) with rfl|rfl <;>
    rcases (show q = 0 ∨ q = 1 by omega) with rfl|rfl
  · exact Or.inl ⟨rfl,rfl,by push_cast at h; linarith [h.right]⟩
  · exact Or.inr (Or.inl ⟨rfl,rfl,by push_cast at h; linarith [h.left]⟩)
  · exact Or.inr (Or.inr (Or.inl ⟨rfl,rfl,by push_cast at h; linarith [h.above]⟩))
  · exact Or.inr (Or.inr (Or.inr ⟨rfl,rfl,by push_cast at h; linarith [h.below]⟩))

/-- For outline-sized M, containment pays for every inactive row. -/
theorem exact_codes (hs : 0 < s) (ht : 0 < t) (hx : |x| ≤ M-s) (hy : |y| ≤ N-t) :
    Rows x y s t M N p q 0 0 ↔ Decoded p q x y s t := by
  have hm : 0 ≤ M := by linarith [abs_nonneg x]
  have hn : 0 ≤ N := by linarith [abs_nonneg y]
  constructor
  · intro h
    have pair := h.binary (l := 0) (u := 0) (W := M) (H := N) hm hn
      (by simpa using hx) (by simpa using hy) (le_refl s) (le_refl t) (by linarith) (by linarith)
    simpa using h.decode pair
  · obtain ⟨xl,xu⟩ := abs_le.mp hx
    obtain ⟨yl,yu⟩ := abs_le.mp hy
    rintro (⟨rfl,rfl,h⟩|⟨rfl,rfl,h⟩|⟨rfl,rfl,h⟩|⟨rfl,rfl,h⟩) <;>
      constructor <;> push_cast <;> linarith

/-- At the common centre, fractional codes satisfy all four rows. -/
theorem fractional_overlap (hx : s ≤ M) (hy : t ≤ N) :
    Rows 0 0 s t M N (1/2) (1/2) 0 0 := by
  constructor <;> linarith

/-- Once the margin passes, source row errors may be recomputed over
the smaller domain. Exact decoding is the special case of zero errors. -/
theorem accepted_code {W H l u sw sh e' f' : ℝ}
    (h : Rows x y s t M N b c e f) (hm : 0 ≤ M) (hn : 0 ≤ N)
    (hb : |b - p| ≤ η) (hc : |c - q| ≤ η)
    (hx : |x| ≤ W-s+l) (hy : |y| ≤ H-t+u) (hs : sw ≤ s) (ht : sh ≤ t)
    (mx : 0 < 2*sw+M-W-l-e-2*M*η) (my : 0 < 2*sh+N-H-u-f-2*N*η)
    (refined : b ∈ Set.Icc (-η) (1+η) → c ∈ Set.Icc (-η) (1+η) →
      Rows x y s t M N b c e' f') :
    Decoded p q x y (s-(e'+2*M*η)) (t-(f'+2*N*η)) := by
  have codes := (h.round hm hn hb hc).binary hm hn hx hy hs ht (by linarith) (by linarith)
  have small {z : ℝ} {n : ℕ} (hz : |z - n| ≤ η) (h₁ : n ≤ 1) :
      z ∈ Set.Icc (-η) (1+η) := by
    have hn' : (n:ℝ) ≤ 1 := by exact_mod_cast h₁
    obtain ⟨lo,hi⟩ := abs_le.mp hz
    constructor <;> linarith [Nat.cast_nonneg (α := ℝ) n]
  exact ((refined (small hb codes.1) (small hc codes.2)).round hm hn hb hc).decode codes

theorem Decoded.separated (d : Decoded p q x y s t) : separate s t x y := by
  rcases d with h|h|h|h
  · exact Or.inl h.2.2
  · exact Or.inr (Or.inl h.2.2)
  · exact Or.inr (Or.inr (Or.inl h.2.2))
  · exact Or.inr (Or.inr (Or.inr h.2.2))

theorem pair_floor {l u : ℝ} (h : separate s t x y) (hs : l ≤ s) (ht : u ≤ t) :
    max 0 (min l u) ≤ |x| + |y| := by
  refine max_le (add_nonneg (abs_nonneg _) (abs_nonneg _)) ?_
  rcases h with h|h|h|h
  · exact (min_le_left _ _).trans (by linarith [le_abs_self x, abs_nonneg y])
  · exact (min_le_left _ _).trans (by linarith [neg_le_abs x, abs_nonneg y])
  · exact (min_le_right _ _).trans (by linarith [le_abs_self y, abs_nonneg x])
  · exact (min_le_right _ _).trans (by linarith [neg_le_abs y, abs_nonneg x])

/-- The optional normalized cut requires positive paid spacings. -/
theorem pair_hull (h : separate s t x y) (hs : 0 < s) (ht : 0 < t) :
    1 ≤ |x|/s + |y|/t := by
  have hx : 0 ≤ |x|/s := by positivity
  have hy : 0 ≤ |y|/t := by positivity
  rcases h with h|h|h|h
  · exact le_add_of_le_of_nonneg ((one_le_div hs).mpr (h.trans (le_abs_self _))) hy
  · exact le_add_of_le_of_nonneg ((one_le_div hs).mpr (h.trans (neg_le_abs _))) hy
  · exact le_add_of_nonneg_of_le hx ((one_le_div ht).mpr (h.trans (le_abs_self _)))
  · exact le_add_of_nonneg_of_le hx ((one_le_div ht).mpr (h.trans (neg_le_abs _)))

/-! ## Node multipliers -/

variable {I : Type*} [Fintype I]

def dual (A : Matrix I J ℝ) (b μ : I → ℝ) (l u c : J → ℝ) :=
  let v := c + μ ᵥ* A;
  -(μ ⬝ᵥ b) + ∑ j, min (v j * l j) (v j * u j)

variable {A : Matrix I J ℝ} {rhs μ : I → ℝ} {l u z : J → ℝ}

/-- A dyadic proposal may be inaccurate. Only its sign matters. -/
theorem safe (obj : J → ℝ) (sign : ∀ i, 0 ≤ μ i) (rows : A *ᵥ z ≤ rhs)
    (box : ∀ j, z j ∈ Set.Icc (l j) (u j)) :
    dual A rhs μ l u obj ≤ obj ⬝ᵥ z := by
  have pr : μ ⬝ᵥ (A *ᵥ z) ≤ μ ⬝ᵥ rhs :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (rows i) (sign i)
  let v := obj + μ ᵥ* A
  have low : (∑ j, min (v j * l j) (v j * u j)) ≤ v ⬝ᵥ z := by
    refine sum_le_sum fun j _ => ?_
    rcases le_total 0 (v j) with hj | hj
    · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_left (box j).1 hj)
    · exact (min_le_right _ _).trans (mul_le_mul_of_nonpos_left (box j).2 hj)
  change -(μ ⬝ᵥ rhs) + _ ≤ _
  refine (add_le_add_right low _).trans ?_
  rw [show v = obj + μ ᵥ* A from rfl, add_dotProduct, ← dotProduct_mulVec]
  linarith

theorem refute (sign : ∀ i, 0 ≤ μ i) (pos : 0 < dual A rhs μ l u 0)
    (rows : A *ᵥ z ≤ rhs) (box : ∀ j, z j ∈ Set.Icc (l j) (u j)) : False := by
  have bad := pos.trans_le (safe 0 sign rows box)
  rw [zero_dotProduct] at bad
  exact lt_irrefl _ bad

/-! ## Search interrupted at an arbitrary frontier -/

variable {X : Type*} {T S : Set X} {g : X → ℝ} {V : Finset ℝ}

/-- A branch adds one of the four paid direction rows to the parent.
Terminals and pending nodes have the same effect on the final certificate.
The two difference functions are relative to the chosen pair. -/
def child (S : Set X) (sx sy dx dy : X → ℝ) (r : Relation) : Set X :=
  {a ∈ S | match r with
    | .right => sx a ≤ dx a
    | .left => sx a ≤ -dx a
    | .above => sy a ≤ dy a
    | .below => sy a ≤ -dy a}

theorem child_cover {sx sy dx dy : X → ℝ} {a : X} (ha : a ∈ S)
    (h : separate (sx a) (sy a) (dx a) (dy a)) :
    ∃ r, a ∈ child S sx sy dx dy r := by
  rcases h with h|h|h|h
  · exact ⟨.right, ha, h⟩
  · exact ⟨.left, ha, h⟩
  · exact ⟨.above, ha, h⟩
  · exact ⟨.below, ha, h⟩

theorem inherit_bound {sx sy dx dy : X → ℝ} {r : Relation} {a : X} {m n : ℝ}
    (h : ∀ z ∈ S, m ≤ g z) (ha : a ∈ child S sx sy dx dy r) (hn : n ≤ g a) :
    max m n ≤ g a :=
  max_le (h a ha.1) hn

inductive Trace (T : Set X) (g : X → ℝ) : Set X → Finset ℝ → Prop
  | pending (S : Set X) (m : ℝ) (bound : ∀ a ∈ S, m ≤ g a) : Trace T g S {m}
  | empty (S : Set X) (h : ∀ a ∈ T, a ∉ S) : Trace T g S ∅
  | branch (S : Set X) (sx sy dx dy : X → ℝ) (V : Relation → Finset ℝ)
      (pair : ∀ a ∈ T, a ∈ S → separate (sx a) (sy a) (dx a) (dy a))
      (sub : ∀ r, Trace T g (child S sx sy dx dy r) (V r)) :
      Trace T g S (directions.biUnion V)

theorem Trace.covers (tr : Trace T g S V) {a : X} (ha : a ∈ T) (hs : a ∈ S) :
    ∃ m ∈ V, m ≤ g a := by
  induction tr with
  | pending S m bound => exact ⟨m, mem_singleton_self _, bound a hs⟩
  | empty S h => exact (h a ha hs).elim
  | branch S sx sy dx dy V pair _ ih =>
    obtain ⟨r,hr⟩ := child_cover (sx := sx) (sy := sy) (dx := dx) (dy := dy) hs (pair a ha hs)
    obtain ⟨m,hm,h⟩ := ih r hr
    exact ⟨m, mem_biUnion.mpr ⟨r,mem_directions _,hm⟩, h⟩

theorem Trace.frontier (tr : Trace T g S V) (root : T ⊆ S) (ne : V.Nonempty)
    {a : X} (ha : a ∈ T) : V.min' ne ≤ g a := by
  obtain ⟨m,hm,h⟩ := tr.covers ha (root ha)
  exact (min'_le _ _ hm).trans h

theorem Trace.exhausted (tr : Trace T g S ∅) (root : T ⊆ S) : T = ∅ := by
  apply Set.eq_empty_of_forall_notMem
  intro a ha
  obtain ⟨_,hm,_⟩ := tr.covers ha (root ha)
  exact notMem_empty _ hm

/-! ## Surrogates and the published objective -/

def reserve (ρ R : ℝ) := ρ * (1 + 2*R) / (1-ρ)

theorem distance {R D : ℝ} (hρ : 0 ≤ ρ) (small : ρ < 1) (hx : |x| ≤ R)
    (right : x - D ≤ ρ * (1 + R + |D|)) (left : -x - D ≤ ρ * (1 + R + |D|)) :
    |x| - D ≤ reserve ρ R := by
  have hr := (abs_nonneg x).trans hx
  have used : |x| - D ≤ ρ * (1 + R + |D|) := by
    rcases le_total 0 x with h | h
    · rwa [abs_of_nonneg h]
    · rwa [abs_of_nonpos h]
  unfold reserve
  rw [le_div_iff₀ (by linarith : 0 < 1-ρ)]
  by_cases ok : |x| ≤ D
  · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ok) (by linarith)).trans
      (by positivity)
  rcases le_total 0 D with h|h
  · rw [abs_of_nonneg h] at used
    linarith [mul_le_mul_of_nonneg_left (le_of_not_ge ok) hρ, mul_le_mul_of_nonneg_left hx hρ]
  · rw [abs_of_nonpos h] at used
    linarith [mul_nonneg hρ (abs_nonneg x), mul_nonneg hρ hr]

/-- Index all weighted pair-axis columns together. One sum bounds the
surrogate loss. The other bounds the absolute evaluation scale when
some of the original columns have small negative values. -/
theorem objectives {w d v τ : J → ℝ} (hw : ∀ j, 0 ≤ w j)
    (ht : ∀ j, 0 ≤ τ j) (cols : ∀ j, |v j| - d j ≤ τ j) :
    (∑ j, w j * |v j|) - w ⬝ᵥ τ ≤ w ⬝ᵥ d ∧
    (∑ j, w j * |d j|) ≤ w ⬝ᵥ d + 2*(w ⬝ᵥ τ) := by
  constructor
  · rw [dotProduct, ← sum_sub_distrib]
    refine sum_le_sum fun j _ => ?_
    rw [← mul_sub]
    exact mul_le_mul_of_nonneg_left (by linarith [cols j]) (hw j)
  · simp only [dotProduct, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun j _ => ?_
    rw [mul_left_comm (2:ℝ), ← mul_add]
    apply mul_le_mul_of_nonneg_left _ (hw j)
    exact abs_le.mpr ⟨by linarith [cols j, abs_nonneg (v j)], by linarith [ht j]⟩

def paid (L E u δ : ℝ) := (1-u)*(L-E) - 2*u*E - δ - 1/10^8

/-- The operation-count analysis supplies the evaluation premise with
u = 2⁻⁴⁰ and δ = 2⁻¹⁰⁰⁰. The published binary64 bound is rounded down. -/
theorem Trace.publish {a : X} (tr : Trace T g S V) (root : T ⊆ S) (ne : V.Nonempty)
    (ha : a ∈ T) {d v w R : J → ℝ} (geom : g a = ∑ j, w j * |v j|)
    (hw : ∀ j, 0 ≤ w j) (hρ : 0 ≤ ρ) (small : ρ < 1) (hv : ∀ j, |v j| ≤ R j)
    (right : ∀ j, v j - d j ≤ ρ * (1 + R j + |d j|))
    (left : ∀ j, -v j - d j ≤ ρ * (1 + R j + |d j|))
    {u δ incumbent pub : ℝ} (hu : u ∈ Set.Icc (0:ℝ) 1)
    (eval : w ⬝ᵥ d - u*(∑ j, w j * |d j|) - δ ≤ incumbent)
    (down : pub ≤ paid (V.min' ne) (w ⬝ᵥ fun j => reserve ρ (R j)) u δ) :
    pub + 1/10^9 < incumbent := by
  have low := tr.frontier root ne ha
  rw [geom] at low
  let τ := fun j => reserve ρ (R j)
  have ht (j : J) : 0 ≤ τ j := by
    have := (abs_nonneg _).trans (hv j)
    exact div_nonneg (by positivity) (sub_nonneg.mpr small.le)
  obtain ⟨obj,scale⟩ := objectives hw ht
    (fun j => distance hρ small (hv j) (right j) (left j))
  have hL : V.min' ne - w ⬝ᵥ τ ≤ w ⬝ᵥ d := by linarith
  unfold paid at down
  linarith only [down, eval, mul_le_mul_of_nonneg_left scale hu.1,
    mul_le_mul_of_nonneg_left hL (sub_nonneg.mpr hu.2)]

theorem zero_withheld {E u δ : ℝ} (hE : 0 ≤ E) (hu : 0 ≤ u) (hd : 0 ≤ δ) :
    paid 0 E u δ ≤ -E := by
  unfold paid
  linarith [mul_nonneg hu hE]

end
end Minlp.Dissection
