module

public import Minlp.Pedigree
public import Mathlib.Data.Nat.Sqrt
public import Mathlib.Data.Finset.Max
public import Mathlib.Order.Filter.Extr

@[expose] public section

/-!
# Exact ellipsoid search for integer quadratics

See `report/topics/integer-quadratic/method.tex`. We work over exact reals,
including the rationals embedded in them. The factorization and stationary
solve are certificates checked by identities. Rows are arbitrary functions
of the integer point. No convexity or continuity assumption on them is needed.
-/

noncomputable section
namespace Minlp.IntegerQuadratic
open Matrix Finset Pedigree
open scoped Matrix

/-- The upper triangular matrix `T` is the transpose of the unit lower
triangular factor in the paper. -/
structure Model (I : Type*) [Fintype I] [LinearOrder I] where
  Q : Matrix I I ℝ
  b : I → ℝ
  c : ℝ
  T : Matrix I I ℝ
  D : I → ℝ
  u : I → ℝ
  factor : Q = Tᵀ * diagonal D * T
  upper : ∀ i j, j < i → T i j = 0
  unit : ∀ i, T i i = 1
  pivot : ∀ i, 0 < D i
  stationary : Q *ᵥ u = (-1/2 : ℝ) • b

variable {I : Type*} [Fintype I] [LinearOrder I]

namespace Model
variable (M : Model I)

def value (x : I → ℝ) := quad M.Q x + M.b ⬝ᵥ x + M.c

def minimum := M.c + (M.b ⬝ᵥ M.u) / 2

def above (i : I) := univ.filter fun j => i < j

def center (x : I → ℝ) (i : I) :=
  M.u i - ∑ j ∈ above i, M.T i j * (x j - M.u j)

def term (x : I → ℝ) (i : I) := M.D i * (x i - M.center x i)^2

def partialCost (x : I → ℝ) (i : I) := ∑ j ∈ above i, M.term x j

theorem symmetric : M.Qᵀ = M.Q := by
  rw [M.factor, transpose_mul, transpose_mul, diagonal_transpose, transpose_transpose, mul_assoc]

theorem triangular (v : I → ℝ) (i : I) :
    (M.T *ᵥ v) i = v i + ∑ j ∈ above i, M.T i j * v j := by
  change (∑ j, M.T i j * v j) = _
  rw [← add_sum_erase _ _ (mem_univ i), M.unit, one_mul]
  congr 1
  symm
  apply sum_subset
  · intro j hj
    exact mem_erase.mpr ⟨(mem_filter.mp hj).2.ne', mem_univ j⟩
  · intro j hj h
    have hji : j < i := lt_of_le_of_ne
      (le_of_not_gt fun hij => h (mem_filter.mpr ⟨mem_univ _, hij⟩)) (mem_erase.mp hj).1
    rw [M.upper _ _ hji, zero_mul]

theorem nonneg (v : I → ℝ) : 0 ≤ quad M.Q v := by
  rw [M.factor, gram]
  exact sum_nonneg fun i _ => mul_nonneg (M.pivot i).le (sq_nonneg _)

/-- The largest nonzero coordinate cannot be canceled in the triangular factor. -/
theorem positive {v : I → ℝ} (hv : v ≠ 0) : 0 < quad M.Q v := by
  let S := univ.filter fun i => v i ≠ 0
  have hS : S.Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hv
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  let i := S.max' hS
  have hi : v i ≠ 0 := (mem_filter.mp (max'_mem S hS)).2
  have hz : ∑ j ∈ above i, M.T i j * v j = 0 := by
    apply sum_eq_zero
    intro j hj
    have : v j = 0 := by
      by_contra h
      exact (mem_filter.mp hj).2.not_ge
        (le_max' S _ (mem_filter.mpr ⟨mem_univ _, h⟩))
    rw [this, mul_zero]
  rw [M.factor, gram]
  apply sum_pos' (fun j _ => mul_nonneg (M.pivot j).le (sq_nonneg _))
  refine ⟨i, mem_univ _, mul_pos (M.pivot i) ?_⟩
  rw [M.triangular, hz, add_zero]
  exact sq_pos_of_ne_zero hi

theorem square (x : I → ℝ) :
    M.value x = M.minimum + quad M.Q (x - M.u) := by
  have hs : M.u ⬝ᵥ M.Q *ᵥ x = x ⬝ᵥ M.Q *ᵥ M.u := by
    simpa only [M.symmetric] using dotProduct_transpose_mulVec M.Q M.u x
  unfold value minimum quad
  rw [mulVec_sub, sub_dotProduct, dotProduct_sub, dotProduct_sub, hs, M.stationary,
    dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul,
    dotProduct_comm x M.b, dotProduct_comm M.u M.b]
  ring

theorem continuous_minimum (x : I → ℝ) :
    M.value M.u = M.minimum ∧ M.minimum ≤ M.value x := by
  rw [M.square M.u, M.square x, sub_self]
  exact ⟨by simp [quad], le_add_of_nonneg_right (M.nonneg _)⟩

/-- The coordinate form of the completed square. -/
theorem decomposition (x : I → ℝ) :
    M.value x = M.minimum + ∑ i, M.term x i := by
  rw [M.square, M.factor, gram]
  congr 1
  apply sum_congr rfl
  intro i _
  rw [M.triangular]
  simp only [Pi.sub_apply, term, center]
  ring

theorem budget (x : I → ℝ) (i : I) :
    M.minimum + M.partialCost x i + M.term x i ≤ M.value x := by
  have hi : i ∉ above i := by simp [above]
  rw [M.decomposition, add_assoc, add_comm (M.partialCost x i), partialCost,
    ← sum_insert hi]
  exact add_le_add_right (sum_le_sum_of_subset_of_nonneg (subset_univ _)
    fun j _ _ => mul_nonneg (M.pivot j).le (sq_nonneg _)) _

theorem fixed_suffix {x y : I → ℝ} {i : I} (h : ∀ j, i < j → x j = y j) :
    M.center x i = M.center y i ∧ M.partialCost x i = M.partialCost y i := by
  have hc (k : I) (hk : i ≤ k) : M.center x k = M.center y k := by
    unfold center
    congr 1
    apply sum_congr rfl
    intro j hj
    rw [h j (hk.trans_lt (mem_filter.mp hj).2)]
  refine ⟨hc i le_rfl, sum_congr rfl fun j hj => ?_⟩
  have hl := (mem_filter.mp hj).2
  rw [term, term, h _ hl, hc _ hl.le]

/-- All farther values on a stopped side are safe to prune. The boundary
test may be tight, since the search only needs one minimizer. -/
theorem prune {x y : I → ℝ} {i : I} {t w : ℝ}
    (fixed : ∀ j, i < j → x j = y j)
    (far : |t - M.center y i| ≤ |x i - M.center y i|)
    (stop : w - M.minimum ≤ M.partialCost y i + M.D i * (t - M.center y i)^2) :
    w ≤ M.value x := by
  obtain ⟨hc,hp⟩ := M.fixed_suffix fixed
  have hb := M.budget x i
  rw [term, hc, hp] at hb
  have hd := mul_le_mul_of_nonneg_left (sq_le_sq.mpr far) (M.pivot i).le
  linarith only [hb, hd, stop]

/-- A column solve gives the diagonal of the inverse without forming it.
Apply nonnegativity to the displacement after eliminating its ith coordinate. -/
theorem extent {x v : I → ℝ} {i : I} {B : ℝ}
    (column : M.Q *ᵥ v = Pi.single i 1) (sublevel : M.value x ≤ B) :
    (x i - M.u i)^2 ≤ v i * (B - M.minimum) := by
  let y := x - M.u
  have hs : v ⬝ᵥ M.Q *ᵥ y = y i := by
    have he := dotProduct_transpose_mulVec M.Q v y
    rwa [M.symmetric, column, dotProduct_single_one] at he
  have hv : 0 < v i := by
    have hn : v ≠ 0 := by
      intro he
      have hc := congrFun column i
      simp [he] at hc
    simpa only [quad, column, dotProduct_single_one] using M.positive hn
  have hn := M.nonneg (v i • y - y i • v)
  simp only [quad, mulVec_sub, mulVec_smul, sub_dotProduct, dotProduct_sub, smul_dotProduct,
    dotProduct_smul, smul_eq_mul, hs, column, dotProduct_single_one, Pi.sub_apply, Pi.smul_apply] at hn
  have hq : (y i)^2 ≤ v i * quad M.Q y := by
    apply le_of_mul_le_mul_left _ hv
    unfold quad
    linarith only [hn]
  rw [M.square] at sublevel
  exact hq.trans (mul_le_mul_of_nonneg_left (by unfold y; linarith only [sublevel]) hv.le)

end Model

/-- The weak budget has an exact integer interval. The strict test discards
a possible equality at an endpoint. No floating-point root is needed. -/
theorem interval {a b t : ℤ} (hb : 0 < b) {r : ℝ} (hr : 0 ≤ r) :
    let k := Nat.sqrt ⌊(b : ℝ)^2 * r⌋₊
    ((t : ℝ) - a / (b : ℝ))^2 ≤ r ↔
      ⌈((a : ℝ) - k) / b⌉ ≤ t ∧ t ≤ ⌊((a : ℝ) + k) / b⌋ := by
  intro k
  have hb' : 0 < (b : ℝ) := by exact_mod_cast hb
  have hs : (b*t-a).natAbs ≤ k ↔ ((b : ℝ) * t - a)^2 ≤ (b : ℝ)^2 * r := by
    rw [Nat.le_sqrt', Nat.le_floor_iff (by positivity), Nat.cast_pow, Nat.cast_natAbs,
      Int.cast_abs, sq_abs, Int.cast_sub, Int.cast_mul]
  have hc : (b : ℝ) * t - a = b * ((t : ℝ) - a / (b : ℝ)) := by
    field_simp
  rw [hc, mul_pow, mul_le_mul_iff_right₀ (by positivity : 0 < (b : ℝ)^2)] at hs
  rw [← hs, ← Nat.cast_le (α := ℝ), Nat.cast_natAbs, Int.cast_abs, Int.cast_sub,
    Int.cast_mul, abs_le, Int.ceil_le, Int.le_floor, div_le_iff₀ hb', le_div_iff₀ hb']
  constructor <;> rintro ⟨h₁,h₂⟩ <;> constructor <;> linarith

/-- Moving away from the conditional center on either side only increases
the absolute deviation. -/
theorem farther {t h x : ℝ} (side : (x ≤ t ∧ t ≤ h) ∨ (h ≤ t ∧ t ≤ x)) :
    |t-h| ≤ |x-h| := by
  rcases side with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
  · rw [abs_of_nonpos (sub_nonpos.mpr h₂), abs_of_nonpos (sub_nonpos.mpr (h₁.trans h₂))]
    linarith
  · rw [abs_of_nonneg (sub_nonneg.mpr h₁), abs_of_nonneg (sub_nonneg.mpr (h₁.trans h₂))]
    linarith

def point (x : I → ℤ) : I → ℝ := fun i => x i

/-- Each oriented row has its own pointwise allowance. The search region can
include integers admitted by widened bounds. -/
structure Search (I R : Type*) [Fintype I] [LinearOrder I] where
  M : Model I
  box : Set (I → ℤ)
  row : (I → ℤ) → R → ℝ
  allowance : (I → ℤ) → R → ℝ
  nonneg : ∀ x r, 0 ≤ allowance x r

namespace Search
variable {R : Type*} (P : Search I R)

def cost (x : I → ℤ) := P.M.value (point x)

def feasible (x : I → ℤ) := x ∈ P.box ∧ ∀ r, P.row x r ≤ 0

def allowed (x : I → ℤ) := ∀ r, P.row x r ≤ P.allowance x r

/-- A finished traversal of a region with an incoming and an outgoing
incumbent. A split passes its first child's incumbent into the second.
A stopped side may discard many points in one step. A leaf with a positive
violation within allowance has no row-test constructor. -/
inductive Trace : Set (I → ℤ) → (I → ℤ) → (I → ℤ) → Prop where
  | empty (p) : Trace ∅ p p
  | split {S T p q r} : Trace S p q → Trace T q r → Trace (S ∪ T) p r
  | stop {S p} (y : I → ℝ) (i : I) (t : ℝ)
      (fixed : ∀ x ∈ S, ∀ j, i < j → point x j = y j)
      (far : ∀ x ∈ S, |t - P.M.center y i| ≤ |point x i - P.M.center y i|)
      (test : P.cost p - P.M.minimum ≤
        P.M.partialCost y i + P.M.D i * (t - P.M.center y i)^2) : Trace S p p
  | exclude {x p} (r : R) (viol : P.allowance x r < P.row x r) : Trace {x} p p
  | improve {x p} (ok : P.feasible x) (better : P.cost x < P.cost p) : Trace {x} p x
  | keep {x p} (test : P.cost p ≤ P.cost x) : Trace {x} p p

variable {P} {S : Set (I → ℤ)} {p q : I → ℤ}

/-- The invariant includes monotonicity, so a late improvement preserves
all earlier pruning decisions. -/
theorem Trace.sound (tr : P.Trace S p q) (seed : P.feasible p) :
    P.feasible q ∧ P.cost q ≤ P.cost p ∧
    ∀ x ∈ S, P.allowed x → P.cost q ≤ P.cost x := by
  induction tr with
  | empty => exact ⟨seed, le_rfl, by simp⟩
  | split _ _ left right =>
    obtain ⟨hq, hqp, hs⟩ := left seed
    obtain ⟨hr, hrq, ht⟩ := right hq
    refine ⟨hr, hrq.trans hqp, ?_⟩
    rintro x (hx | hx) ok
    · exact hrq.trans (hs x hx ok)
    · exact ht x hx ok
  | stop y i t fixed far test =>
    exact ⟨seed, le_rfl, fun x hx _ => P.M.prune (fixed x hx) (far x hx) test⟩
  | exclude r viol =>
    refine ⟨seed, le_rfl, ?_⟩
    rintro x hx ok
    obtain rfl := Set.mem_singleton_iff.mp hx
    exact (viol.not_ge (ok r)).elim
  | improve ok better =>
    refine ⟨ok, better.le, ?_⟩
    intro x hx _
    rw [Set.mem_singleton_iff.mp hx]
  | keep test =>
    refine ⟨seed, le_rfl, ?_⟩
    intro x hx _
    rwa [Set.mem_singleton_iff.mp hx]

/-- In the absence of ambiguous improving leaves, a finite region always
admits a finished traversal, even if no subtree is pruned. -/
theorem traversal (finite : S.Finite) (seed : P.feasible p)
    (inside : S ⊆ P.box)
    (decided : ∀ x ∈ S, P.cost x < P.cost p → P.allowed x → ∀ r, P.row x r ≤ 0) :
    ∃ q, P.Trace S p q := by
  classical
  induction S, finite using Set.Finite.induction_on generalizing p with
  | empty => exact ⟨p, .empty p⟩
  | @insert x T _ _ ih =>
    have hT : T ⊆ P.box := (Set.subset_insert x T).trans inside
    obtain ⟨q, tr⟩ := ih seed hT fun y hy => decided y (Set.mem_insert_of_mem _ hy)
    have hq := (tr.sound seed).2.1
    rw [← Set.union_singleton]
    rcases le_or_gt (P.cost q) (P.cost x) with skip | improve
    · exact ⟨q, .split tr (.keep skip)⟩
    by_cases ok : P.allowed x
    · have feas := decided x (Set.mem_insert _ _) (improve.trans_le hq) ok
      exact ⟨x, .split tr (.improve ⟨inside (Set.mem_insert _ _), feas⟩ improve)⟩
    · unfold allowed at ok
      push Not at ok
      obtain ⟨r, hr⟩ := ok
      exact ⟨q, .split tr (.exclude r hr)⟩

/-- A successful search minimizes the stored objective for exact feasibility.
The accepted-point guarantee uses only the stated validity of allowances. -/
theorem complete (tr : P.Trace P.box p q) (seed : P.feasible p) :
    P.feasible q ∧ (∀ x, P.feasible x → P.cost q ≤ P.cost x) ∧
      ∀ accepted : (I → ℤ) → Prop,
        (∀ x ∈ P.box, accepted x → P.allowed x) →
        ∀ x ∈ P.box, accepted x → P.cost q ≤ P.cost x := by
  obtain ⟨ok, _, h⟩ := tr.sound seed
  exact ⟨ok, fun x hx => h x hx.1 (fun r => (hx.2 r).trans (P.nonneg x r)),
    fun _ valid x hx ha => h x hx (valid x hx ha)⟩

/-- The retained point must lie in the declared box before publishing the
result of a search over wider bounds. -/
theorem declared (tr : P.Trace P.box p q) (seed : P.feasible p)
    {B : Set (I → ℤ)} (contains : B ⊆ P.box) (hq : q ∈ B) :
    IsMinOn P.cost {x | x ∈ B ∧ ∀ r, P.row x r ≤ 0} q ∧
      q ∈ B ∧ ∀ r, P.row q r ≤ 0 := by
  obtain ⟨feas, opt, _⟩ := complete tr seed
  exact ⟨isMinOn_iff.mpr fun x hx => opt x ⟨contains hx.1, hx.2⟩, hq, feas.2⟩

/-- A coarse global evaluator bound restricts the points that need the
tighter error estimate. A checked inverse column for each coordinate
defines the smaller box around the continuous minimizer. -/
theorem published (tr : P.Trace P.box p q) (seed : P.feasible p)
    {native : (I → ℤ) → ℝ} {e₀ e : ℝ} (he : 0 ≤ e)
    (v : I → I → ℝ) (columns : ∀ i, P.M.Q *ᵥ v i = Pi.single i 1)
    (coarse : ∀ x ∈ P.box, |native x - P.cost x| ≤ e₀)
    (tight : ∀ x ∈ P.box, (∀ i, (point x i - P.M.u i)^2 ≤
      v i i * (P.cost q + e₀ - P.M.minimum)) → |native x - P.cost x| ≤ e)
    {x : I → ℤ} (hx : x ∈ P.box) (ok : P.allowed x) :
    P.cost q - e ≤ native x := by
  have h := (tr.sound seed).2.2 x hx ok
  rcases le_or_gt (P.cost x) (P.cost q + e₀) with hs | hs
  · have ha := tight x hx fun i => P.M.extent (columns i) hs
    linarith only [h, (abs_le.mp ha).1]
  · linarith only [he, hs, (abs_le.mp (coarse x hx)).1]

end Search

/-! ## Objective carrier and presolved model -/

/-- A free carrier appears only in its objective and one oriented row. Every
feasible value of the carrier costs at least the tight value. -/
theorem carrier {X : Type*} {S : Set X} (p base : X → ℝ)
    {α γ B : ℝ} (ha : α ≠ 0) (hr : 0 < -γ / α) {x : X} (hx : x ∈ S)
    (opt : IsMinOn (fun y => base y + (-γ / α)*(p y-B)) S x) :
    let z := (B-p x) / α
    x ∈ S ∧ p x + α*z = B ∧ base x + γ*z = base x + (-γ / α)*(p x-B) ∧
      ∀ y ∈ S, ∀ t : ℝ, p y + α*t ≤ B → base x + γ*z ≤ base y + γ*t := by
  intro z
  have tight : p x + α*z = B := by
    unfold z
    field_simp
    ring
  have same : base x + γ*z = base x + (-γ / α)*(p x-B) := by
    unfold z
    field_simp
    ring
  refine ⟨hx, tight, same, fun y hy t row => ?_⟩
  rw [same]
  apply (isMinOn_iff.mp opt y hy).trans
  have scale : (-γ / α)*α = -γ := div_mul_cancel₀ _ ha
  have h := mul_le_mul_of_nonneg_left row hr.le
  rw [mul_add, ← mul_assoc, scale] at h
  linarith only [h]

/-- An original or live linear objective with arbitrary oriented row sides.
An unchanged integrality predicate can also encode free continuous variables. -/
structure Form (I : Type*) where
  bounds : I → Set ℝ
  rows : Set ((I → ℝ) → ℝ)
  coeff : I → ℝ
  offset : ℝ

namespace Form

def points (P : Form I) (integral : (I → ℝ) → Prop) : Set (I → ℝ) :=
  {x | integral x ∧ (∀ i, x i ∈ P.bounds i) ∧ ∀ r ∈ P.rows, r x ≤ 0}

def cost (P : Form I) (x : I → ℝ) := P.coeff ⬝ᵥ x + P.offset

omit [LinearOrder I] in
/-- Transfer optimality to the live model. Objective coefficients on fixed
variables may differ arbitrarily, since their contributions cancel. -/
theorem live {orig now : Form I} {integral : (I → ℝ) → Prop}
    (bounds : ∀ i, now.bounds i ⊆ orig.bounds i)
    (keep : orig.rows ⊆ now.rows) {ρ : ℝ} (pos : 0 < ρ)
    (scale : ∀ i, ¬ (now.bounds i).Subsingleton → now.coeff i = ρ * orig.coeff i)
    {x : I → ℝ} (opt : IsMinOn orig.cost (orig.points integral) x)
    (ok : x ∈ now.points integral) : IsMinOn now.cost (now.points integral) x := by
  refine isMinOn_iff.mpr fun y hy => ?_
  have h : y ∈ orig.points integral :=
    ⟨hy.1, fun i => bounds i (hy.2.1 i),
      fun r hr => hy.2.2 r (keep hr)⟩
  have diff : now.cost y - now.cost x = ρ * (orig.cost y - orig.cost x) := by
    simp only [cost, add_sub_add_right_eq_sub, dotProduct, ← sum_sub_distrib, mul_sum]
    apply sum_congr rfl
    intro i _
    by_cases fixed : (now.bounds i).Subsingleton
    · have he : x i = y i := fixed (ok.2.1 i) (hy.2.1 i)
      simp [he]
    · rw [scale i fixed, mul_sub, mul_assoc, mul_assoc]
  exact sub_nonneg.mp (diff.symm ▸ mul_nonneg pos.le (sub_nonneg.mpr (isMinOn_iff.mp opt y h)))

end Form

/-! ## Row allowances -/

section Rows
variable {V J : Type*} [Fintype J]

/-- The two indices in a quadratic term may coincide. -/
inductive Term (V : Type*) where
  | linear (a : ℝ) (i : V)
  | pair (a : ℝ) (i j : V)

namespace Term

def eval (x : V → ℝ) : Term V → ℝ
  | linear a i => a*x i
  | pair a i j => a*(x i*x j)

def movement (x : V → ℝ) (ε : ℝ) : Term V → ℝ
  | linear a _ => |a| * ε
  | pair a i j => |a| * ε*(|x i|+|x j|+ε)

def degree : Term V → ℝ
  | linear _ _ => 1
  | pair _ _ _ => 2

theorem change {x y : V → ℝ} {ε : ℝ} (near : ∀ i, |y i-x i| ≤ ε) (t : Term V) :
    |eval x t - eval y t| ≤ movement x ε t := by
  cases t with
  | linear a i =>
    rw [eval, eval, movement, ← mul_sub, abs_mul, abs_sub_comm]
    exact mul_le_mul_of_nonneg_left (near i) (abs_nonneg a)
  | pair a i j =>
    rw [eval, eval, movement, ← mul_sub, abs_mul]
    refine (mul_le_mul_of_nonneg_left (Pedigree.product_error (near i) (near j))
      (abs_nonneg a)).trans_eq ?_
    ring

end Term

/-- Uncollected terms avoid treating cancellation as a smaller error. -/
structure Row (V J : Type*) where
  constant : ℝ
  terms : J → Term V

namespace Row
variable (g : Row V J) {x y : V → ℝ} {ε : ℝ}

def eval (x : V → ℝ) := g.constant + ∑ j, Term.eval x (g.terms j)

def movement (x : V → ℝ) (ε : ℝ) := ∑ j, Term.movement x ε (g.terms j)

def scale (x : V → ℝ) :=
  max (max 1 |g.constant|) (∑ j, (g.terms j).degree * |Term.eval x (g.terms j)|)

theorem change (near : ∀ i, |y i-x i| ≤ ε) :
    |g.eval x - g.eval y| ≤ g.movement x ε := by
  rw [eval, eval, add_sub_add_left_eq_sub, ← sum_sub_distrib]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => Term.change near (g.terms j))

/-- An accepted comparison on a computed activity implies the SCIP allowance
at the integer point. The input comparison includes its rounding reserve. -/
theorem relative_allowance (near : ∀ i, |y i-x i| ≤ ε) {a b E τ η : ℝ}
    (ht : 0 ≤ τ) (error : |g.eval y - a| ≤ E)
    (accepted : a-b ≤ 2*τ*max (max 1 |a|) |b| + η) :
    let D := g.movement x ε + E
    g.eval x-b ≤ D + 2*τ*max (max 1 (|g.eval x| + D)) |b| + η := by
  intro D
  have hd : |g.eval x - a| ≤ D := (abs_sub_le _ (g.eval y) _).trans
    (add_le_add (g.change near) error)
  have ha : |a| ≤ |g.eval x| + D := by
    rw [abs_sub_comm] at hd
    simpa using (abs_add_le (g.eval x) (a-g.eval x)).trans (add_le_add le_rfl hd)
  have hs := mul_le_mul_of_nonneg_left
    (max_le_max (max_le_max (le_refl (1:ℝ)) ha) (le_refl |b|)) (by positivity : 0 ≤ 2*τ)
  linarith only [hs, accepted, (abs_le.mp hd).2]

/-- The degree-weighted scale changes by at most twice the movement. -/
theorem scale_change (near : ∀ i, |y i-x i| ≤ ε) :
    g.scale y ≤ g.scale x + 2*g.movement x ε := by
  have hm := (abs_nonneg _).trans (g.change near)
  unfold scale
  apply max_le
  · exact (le_max_left _ _).trans (le_add_of_nonneg_right (by positivity))
  refine le_trans ?_ (add_le_add_left (le_max_right _ _) _)
  rw [movement, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro j _
  have h := Term.change near (g.terms j)
  have hn := (abs_nonneg _).trans h
  have hd : |Term.eval y (g.terms j)| ≤
      |Term.eval x (g.terms j)| + Term.movement x ε (g.terms j) := by
    rw [abs_sub_comm] at h
    simpa using (abs_add_le (Term.eval x (g.terms j))
      (Term.eval y (g.terms j) - Term.eval x (g.terms j))).trans (add_le_add le_rfl h)
  have hdeg : (g.terms j).degree = 1 ∨ (g.terms j).degree = 2 := by
    cases g.terms j <;> simp [Term.degree]
  rcases hdeg with hdeg | hdeg <;> rw [hdeg] <;> linarith only [hn, hd]

/-- Allow separate errors in the activity and the threshold. The spare
part of the doubled margin depends on the scale and the displacement. -/
theorem computed_allowance (near : ∀ i, |y i-x i| ≤ ε) {τ a t E : ℝ}
    (ht : 0 ≤ τ) (accepted : a ≤ t) (error : t + |g.eval y - a| ≤ τ*g.scale y + E)
    (budget : E ≤ τ*g.scale x + (1-2*τ)*g.movement x ε) :
    g.eval x ≤ 2*(τ*g.scale x + g.movement x ε) := by
  linarith only [(abs_le.mp (g.change near)).2, accepted, error, le_abs_self (g.eval y-a),
    mul_le_mul_of_nonneg_left (g.scale_change near) ht, budget]

/-- At an exact activity and threshold, nonnegative slack suffices. -/
theorem degree_allowance (near : ∀ i, |y i-x i| ≤ ε) {τ : ℝ}
    (ht : 0 ≤ τ) (small : 2*τ ≤ 1) (accepted : g.eval y ≤ τ*g.scale y) :
    g.eval x ≤ 2*(τ*g.scale x + g.movement x ε) := by
  have hn : 0 ≤ g.scale x :=
    le_trans (le_trans zero_le_one (le_max_left _ _)) (le_max_left _ _)
  exact g.computed_allowance near ht accepted (E := 0) (by simp)
    (add_nonneg (mul_nonneg ht hn) (mul_nonneg (sub_nonneg.mpr small)
      ((abs_nonneg _).trans (g.change near))))

end Row
end Rows

end Minlp.IntegerQuadratic
