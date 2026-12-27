module

public import Minlp.Quadratic
public import Mathlib.Algebra.Order.Ring.Abs
public import Mathlib.Data.Finset.Union
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Finset.Max
public import Mathlib.Data.Fintype.Basic
public import Mathlib.Order.Interval.Set.ProjIcc
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Certified relation search for rectangle layouts

See `report/topics/rectangle-layouts/method.tex`. The arguments use a linearly
ordered field for both rational and real layouts. The axis certificate works
with any dual-feasible multipliers. It needs no convergence assumption.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.RectangleLayout

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-! ## Integral decoding -/

/-- At an inactive binary the original big-M row must hold on the box. -/
theorem bigM_iff {p q a M r : K} (ha : 0 < a) (inactive : a*(p-q) ≤ r)
    (chosen : Prop) :
    a*(p-q) + M*(if chosen then 1 else 0) ≤ r ↔ (chosen → (M-r)/a ≤ q-p) := by
  by_cases hc : chosen
  · simp only [hc, ite_true, mul_one, true_implies, div_le_iff₀ ha]
    constructor <;> intro h <;> linarith
  · simp [hc, inactive]

omit [IsStrictOrderedRing K] in
/-- The copies linked to a single selected alternative have unique values.
The cap applies to the original coordinate. -/
theorem copies_iff {T : Type*} [Fintype T] (s : T) (p cap : K) (q : T → K) :
    ((∑ i, q i) = p ∧ ∀ i, q i ∈ Set.Icc 0 (if i = s then cap else 0)) ↔
      p ∈ Set.Icc 0 cap ∧ ∀ i, q i = if i = s then p else 0 := by
  constructor
  · rintro ⟨sum,box⟩
    have off (i) (hi : i ≠ s) : q i = 0 := by simpa [hi] using box i
    have selected : q s = p := by
      rw [← sum]
      exact (sum_eq_single_of_mem s (mem_univ _) (fun i _ hi => off i hi)).symm
    refine ⟨by simpa [selected] using box s, ?_⟩
    intro i
    split
    · subst i; exact selected
    · exact off _ ‹_›
  · rintro ⟨hp,hq⟩
    simp only [hq]
    refine ⟨by simp, fun i => ?_⟩
    split <;> simp [hp]

theorem hull_row_iff {p q a d : K} (ha : 0 < a) (chosen : Prop) :
    a*((if chosen then p else 0) - (if chosen then q else 0)) +
      d*(if chosen then 1 else 0) ≤ 0 ↔ (chosen → d/a ≤ q-p) := by
  by_cases hc : chosen
  · simp only [hc, ite_true, mul_one, true_implies, div_le_iff₀ ha]
    constructor <;> intro h <;> linarith
  · simp [hc]

theorem epigraph_iff {p q w v : K} (hw : 0 ≤ w) :
    (∃ s, p-q ≤ s ∧ q-p ≤ s ∧ w*s ≤ v) ↔ w*|p-q| ≤ v := by
  constructor
  · rintro ⟨s,hs,ht,hv⟩
    exact (mul_le_mul_of_nonneg_left (abs_le.mpr ⟨by linarith,hs⟩) hw).trans hv
  · exact fun h => ⟨|p-q|, le_abs_self _, by rw [abs_sub_comm]; exact le_abs_self _, h⟩

/-! ## Canonical cover -/

inductive Relation where
  | left | right | below | above

open Minlp.RectangleLayout.Relation

def directions : Finset Relation := {left,right,below,above}

@[simp] theorem mem_directions (r : Relation) : r ∈ directions := by
  cases r <;> simp [directions]

instance : Fintype Relation := ⟨directions, mem_directions⟩

def horizontal (dx x : K) : Relation → Prop
  | left => dx ≤ x
  | right => dx ≤ -x
  | below | above => |x| ≤ dx

def vertical (dy y : K) : Relation → Prop
  | left | right => True
  | below => dy ≤ y
  | above => dy ≤ -y

def separate (dx dy x y : K) := dx ≤ x ∨ dx ≤ -x ∨ dy ≤ y ∨ dy ≤ -y

theorem canonical_cover (dx dy x y : K) :
    separate dx dy x y ↔ ∃ r, horizontal dx x r ∧ vertical dy y r := by
  constructor
  · intro h
    by_cases l : dx ≤ x
    · exact ⟨left,l,trivial⟩
    by_cases r : dx ≤ -x
    · exact ⟨right,r,trivial⟩
    have band := abs_le.mpr (show -dx ≤ x ∧ x ≤ dx by constructor <;> linarith)
    rcases (h.resolve_left l).resolve_left r with b|a
    · exact ⟨below,band,b⟩
    · exact ⟨above,band,a⟩
  · rintro ⟨r,hx,hy⟩
    cases r
    · exact Or.inl hx
    · exact Or.inr (Or.inl hx)
    · exact Or.inr (Or.inr (Or.inl hy))
    · exact Or.inr (Or.inr (Or.inr hy))

theorem opposite_disjoint {dx dy x y : K} (hx : 0 < dx) (hy : 0 < dy) :
    ¬(horizontal dx x left ∧ horizontal dx x right) ∧
    ¬(vertical dy y below ∧ vertical dy y above) := by
  simp only [horizontal, vertical]
  constructor <;> rintro ⟨_,_⟩ <;> linarith

theorem overlap_boundary {dx dy x y : K} (hx : 0 < dx) (hy : 0 < dy)
    {r s : Relation} (ne : r ≠ s)
    (hr : horizontal dx x r ∧ vertical dy y r)
    (hs : horizontal dx x s ∧ vertical dy y s) : |x| = dx := by
  have := le_abs_self x
  have := neg_le_abs x
  cases r <;> cases s <;> simp only [horizontal, vertical] at * <;>
    first | exact (ne rfl).elim | linarith

/-! ## Axis bounds -/

structure Axis (K V E R : Type*) [Field K] [LinearOrder K] where
  lo : V → K
  hi : V → K
  quad : V → K
  linear : V → K
  src : E → V
  dst : E → V
  weight : E → K
  tail : R → V
  head : R → V
  gap : R → K
  ordered : ∀ i, lo i ≤ hi i
  positive : ∀ i, 0 < quad i
  nonneg : ∀ e, 0 ≤ weight e

namespace Axis

variable {V E R : Type*} [Fintype V] [Fintype E] [Fintype R] (A : Axis K V E R)

def feasible (p : V → K) : Prop :=
  (∀ i, p i ∈ Set.Icc (A.lo i) (A.hi i)) ∧ ∀ r, A.gap r ≤ p (A.head r) - p (A.tail r)

def value (p : V → K) : K :=
  (∑ i, (A.quad i * (p i)^2 + A.linear i * p i)) +
  ∑ e, A.weight e * |p (A.src e) - p (A.dst e)|

def admissible (τ : E → K) (μ : R → K) : Prop :=
  (∀ e, |τ e| ≤ A.weight e) ∧ ∀ r, 0 ≤ μ r

def incidence {T : Type*} [Fintype T] (s t : T → V) (u : T → K) (i : V) :=
  ∑ e, ((if s e = i then u e else 0) - (if t e = i then u e else 0))

omit [Fintype E] [Fintype R] [LinearOrder K] [IsStrictOrderedRing K] in
private theorem collect {T : Type*} [Fintype T] (s t : T → V) (u : T → K) (p : V → K) :
    (∑ i, incidence s t u i * p i) = ∑ e, u e * (p (s e) - p (t e)) := by
  simp only [incidence, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun e _ => ?_
  simp [sub_mul, sum_sub_distrib, ite_mul, mul_sub]

/-- The coefficient of each coordinate includes its signed incidence sums. -/
def term (τ : E → K) (μ : R → K) (i : V) : Quadratic K :=
  ⟨A.quad i, A.linear i + incidence A.src A.dst τ i + incidence A.tail A.head μ i, 0⟩

def proposal (τ : E → K) (μ : R → K) (i : V) : K :=
  Set.projIcc (A.lo i) (A.hi i) (A.ordered i) (A.term τ μ i).vertex

def dual (τ : E → K) (μ : R → K) : K :=
  (∑ i, (A.term τ μ i).eval (A.proposal τ μ i)) + ∑ r, μ r * A.gap r

omit [IsStrictOrderedRing K] in
private theorem lagrangian (p : V → K) (τ : E → K) (μ : R → K) :
    (∑ i, (A.term τ μ i).eval (p i)) + ∑ r, μ r * A.gap r =
      (∑ i, (A.quad i * (p i)^2 + A.linear i * p i)) +
      (∑ e, τ e * (p (A.src e) - p (A.dst e))) +
      ∑ r, μ r * (A.gap r - (p (A.head r) - p (A.tail r))) := by
  simp only [term, Quadratic.eval, add_mul, sum_add_distrib, add_zero, collect,
    pow_two, mul_assoc, mul_sub, sum_sub_distrib]
  ring

private theorem clipped {p : Quadratic K} (hp : 0 < p.a) {l u x : K} (h : l ≤ u)
    (hx : x ∈ Set.Icc l u) : p.eval (Set.projIcc l u h p.vertex) ≤ p.eval x := by
  rcases le_or_gt p.vertex l with hl|hl
  · rw [Set.projIcc_of_le_left h hl]
    apply p.fromLeft hx.1
    have hr := (div_le_iff₀ (mul_pos two_pos hp)).mp hl
    linarith only [hr, mul_nonneg hp.le (sub_nonneg.mpr hx.1)]
  rcases le_or_gt u p.vertex with hu|hu
  · rw [Set.projIcc_of_right_le h hu]
    apply p.fromRight hx.2
    have hr := (le_div_iff₀ (mul_pos two_pos hp)).mp hu
    linarith only [hr, mul_nonneg hp.le (sub_nonneg.mpr hx.2)]
  rw [Set.projIcc_of_mem h ⟨hl.le, hu.le⟩]
  exact p.fromVertex hp x

/-- The exact clipped formula gives a lower bound for every choice of
admissible multipliers, even if the proposed point violates a difference row. -/
theorem dual_le {p : V → K} (hp : A.feasible p) {τ : E → K} {μ : R → K}
    (ha : A.admissible τ μ) : A.dual τ μ ≤ A.value p := by
  calc
    _ ≤ (∑ i, (A.term τ μ i).eval (p i)) + ∑ r, μ r * A.gap r :=
      add_le_add_left (sum_le_sum fun i _ =>
        clipped (p := A.term τ μ i) (A.positive i) (A.ordered i) (hp.1 i)) _
    _ ≤ _ := by
      rw [lagrangian]
      apply le_trans (add_le_of_nonpos_right (sum_nonpos fun r _ =>
        mul_nonpos_of_nonneg_of_nonpos (ha.2 r) (sub_nonpos.mpr (hp.2 r))))
      apply add_le_add_right
      apply sum_le_sum
      intro e _
      refine (le_abs_self _).trans ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_right (ha.1 e) (abs_nonneg _)

/-- Complementarity and agreement with the clipped proposal suffice to
certify both optima. This implication does not assume multiplier existence. -/
theorem exact_of_complementarity {p : V → K} (hp : A.feasible p) {τ : E → K} {μ : R → K}
    (ha : A.admissible τ μ) (stationary : A.proposal τ μ = p)
    (tight : ∀ e, τ e * (p (A.src e) - p (A.dst e)) =
      A.weight e * |p (A.src e) - p (A.dst e)|)
    (slack : ∀ r, μ r * (A.gap r - (p (A.head r) - p (A.tail r))) = 0) :
    A.dual τ μ = A.value p ∧ (∀ q, A.feasible q → A.value p ≤ A.value q) ∧
      ∀ σ ν, A.admissible σ ν → A.dual σ ν ≤ A.dual τ μ := by
  have eq : A.dual τ μ = A.value p := by
    unfold dual
    rw [stationary, lagrangian]
    simp only [tight, slack, sum_const_zero, add_zero, value]
  refine ⟨eq, fun q hq => ?_, fun σ ν h => ?_⟩
  · rw [← eq]
    exact A.dual_le hq ha
  · rw [eq]
    exact A.dual_le hp h

end Axis

/-! ## Product nodes and relation search

An axis state can be any type of point. A node stores the two factors of its
relaxation and the groups whose disjunctions remain to be enforced.
-/

structure Layout (K X Y G : Type*) where
  dx : G → K
  dy : G → K
  xdiff : G → X → K
  ydiff : G → Y → K
  fx : X → K
  fy : Y → K
  constant : K

structure Node (X Y G : Type*) where
  xs : X → Prop
  ys : Y → Prop
  free : Finset G

namespace Layout

variable {X Y G : Type*} (I : Layout K X Y G) (n : Node X Y G)

def value (x : X) (y : Y) := I.constant + I.fx x + I.fy y

def feasible (x : X) (y : Y) : Prop :=
  n.xs x ∧ n.ys y ∧ ∀ g ∈ n.free, separate (I.dx g) (I.dy g) (I.xdiff g x) (I.ydiff g y)

def child (g : G) (r : Relation) : Node X Y G :=
  ⟨fun x => n.xs x ∧ horizontal (I.dx g) (I.xdiff g x) r,
    fun y => n.ys y ∧ vertical (I.dy g) (I.ydiff g y) r, n.free.erase g⟩

theorem child_cover {g : G} (hg : g ∈ n.free) (x : X) (y : Y) :
    I.feasible n x y ↔ ∃ r, I.feasible (I.child n g r) x y := by
  constructor
  · rintro ⟨hx,hy,hs⟩
    obtain ⟨r,hrx,hry⟩ := (canonical_cover _ _ _ _).mp (hs g hg)
    exact ⟨r, ⟨hx,hrx⟩, ⟨hy,hry⟩, fun i hi => hs i (mem_erase.mp hi).2⟩
  · rintro ⟨r,⟨hx,hrx⟩,⟨hy,hry⟩,hs⟩
    refine ⟨hx, hy, fun i hi => ?_⟩
    by_cases eq : i = g
    · subst i
      exact (canonical_cover _ _ _ _).mpr ⟨r,hrx,hry⟩
    · exact hs i (mem_erase.mpr ⟨eq,hi⟩)

def ValidBound (b : K) : Prop :=
  ∀ x y, n.xs x → n.ys y → b ≤ I.value x y

/-- Dropping all undecided groups gives a product relaxation. -/
theorem split_bound {a b : K} (hx : ∀ x, n.xs x → a ≤ I.fx x)
    (hy : ∀ y, n.ys y → b ≤ I.fy y) : I.ValidBound n (I.constant + a + b) :=
  fun x y h k => add_le_add (add_le_add_right (hx x h) _) (hy y k)

omit [IsStrictOrderedRing K] in
theorem inherit_bound {a b : K} {g : G} {r : Relation} (ha : I.ValidBound n a)
    (hb : I.ValidBound (I.child n g r) b) : I.ValidBound (I.child n g r) (max a b) :=
  fun x y h k => max_le (ha x y h.1 k.1) (hb x y h k)

/-- An equality certificate needs no constraint qualification or independence
of the active rows. The two bounds can come from `Axis.dual_le`. -/
theorem leaf_certificate {a b : K} (hx : ∀ x, n.xs x → a ≤ I.fx x)
    (hy : ∀ y, n.ys y → b ≤ I.fy y) {x : X} {y : Y}
    (eq : I.constant + a + b = I.value x y) : I.ValidBound n (I.value x y) :=
  eq ▸ I.split_bound n hx hy

/-- The optimization problem separates exactly when no groups remain. -/
theorem split_exact (done : n.free = ∅) {x : X} {y : Y} (hx : n.xs x) (hy : n.ys y)
    (xmin : ∀ z, n.xs z → I.fx x ≤ I.fx z) (ymin : ∀ z, n.ys z → I.fy y ≤ I.fy z) :
    I.feasible n x y ∧ ∀ u v, I.feasible n u v → I.value x y ≤ I.value u v := by
  refine ⟨⟨hx,hy,by simp [done]⟩, fun u v h => ?_⟩
  exact I.split_bound n xmin ymin u v h.1 h.2.1

omit [IsStrictOrderedRing K] in
/-- The sum of these natural-number weights over open nodes decreases at
every expansion, regardless of the policy for selecting the next node. -/
theorem branch_decreases {g : G} (hg : g ∈ n.free) :
    (∑ r ∈ directions, 5 ^ (I.child n g r).free.card) < (5 : ℕ) ^ n.free.card := by
  have size : directions.card = 4 := by simp [directions]
  have card : n.free.card = (n.free.erase g).card + 1 := (card_erase_add_one hg).symm
  simp only [child, sum_const, size, nsmul_eq_mul, Nat.cast_id]
  rw [card, pow_succ]
  have pos : 0 < 5 ^ (n.free.erase g).card := Nat.pow_pos (by decide)
  omega

/-- A step removes an arbitrary open node. It may insert any subcollection
of its four children, allowing immediate pruning. -/
def Step (after before : Multiset (Node X Y G)) : Prop :=
  ∃ n rest new, before = n ::ₘ rest ∧ after = new + rest ∧
    (new = 0 ∨ ∃ g ∈ n.free, new ≤ directions.val.map (I.child n g))

private def work (s : Multiset (Node X Y G)) : ℕ := (s.map (fun n => 5 ^ n.free.card)).sum

omit [IsStrictOrderedRing K] in
theorem termination : WellFounded I.Step := by
  refine Subrelation.wf ?_ (measure work).wf
  rintro _ _ ⟨n,rest,new,rfl,rfl,h⟩
  change work (new + rest) < work (n ::ₘ rest)
  have plus (s t : Multiset (Node X Y G)) : work (s+t) = work s + work t := by
    simp [work]
  rw [plus, show work (n ::ₘ rest) = 5^n.free.card + work rest by simp [work]]
  apply Nat.add_lt_add_right
  rcases h with rfl|⟨g,hg,sub⟩
  · simp [work]
  · obtain ⟨s,hs⟩ := Multiset.le_iff_exists_add.mp sub
    have bound : work (directions.val.map (I.child n g)) < 5 ^ n.free.card := by
      unfold work
      rw [Multiset.map_map]
      exact I.branch_decreases n hg
    rw [hs, plus] at bound
    exact lt_of_le_of_lt (Nat.le_add_right _ _) bound

/-- A finite search record at any interruption. `U` contains incumbent
values, `O` the open and unresolved bounds, and `L` exact leaf values.
An empty incumbent set represents an infinite cutoff. -/
inductive Trace (I : Layout K X Y G) (U : Finset K) : Node X Y G → Finset K → Finset K → Prop
  | pending (n : Node X Y G) (b : K) (bound : I.ValidBound n b) : Trace I U n {b} ∅
  | empty (n : Node X Y G) (h : ∀ x y, ¬I.feasible n x y) : Trace I U n ∅ ∅
  | discarded (n : Node X Y G) (u : K) (hu : u ∈ U) (h : I.ValidBound n u) : Trace I U n ∅ ∅
  | solved (n : Node X Y G) (x : X) (y : Y) (hf : I.feasible n x y)
      (h : I.ValidBound n (I.value x y)) : Trace I U n ∅ {I.value x y}
  | branch (n : Node X Y G) (g : G) (hg : g ∈ n.free) (O L : Relation → Finset K)
      (children : ∀ r, Trace I U (I.child n g r) (O r) (L r)) :
      Trace I U n (directions.biUnion O) (directions.biUnion L)

namespace Trace
variable {I n} {U O L : Finset K}

theorem covers (tr : I.Trace U n O L) {x : X} {y : Y} (hf : I.feasible n x y) :
    ∃ b ∈ U ∪ O ∪ L, b ≤ I.value x y := by
  induction tr with
  | pending n b h => exact ⟨b, by simp, h x y hf.1 hf.2.1⟩
  | empty n h => exact (h x y hf).elim
  | discarded n u hu h => exact ⟨u, by simp [hu], h x y hf.1 hf.2.1⟩
  | solved n u v _ h => exact ⟨I.value u v, by simp, h x y hf.1 hf.2.1⟩
  | branch n g hg O L _ ih =>
    obtain ⟨r,hr⟩ := (I.child_cover n hg x y).mp hf
    obtain ⟨b,hb,le⟩ := ih r hr
    refine ⟨b, ?_, le⟩
    simp only [mem_union, mem_biUnion] at hb ⊢
    rcases hb with (h|h)|h
    · exact Or.inl (Or.inl h)
    · exact Or.inl (Or.inr ⟨r, mem_directions _, h⟩)
    · exact Or.inr ⟨r, mem_directions _, h⟩

theorem attained (tr : I.Trace U n O L) {l : K} (hl : l ∈ L) :
    ∃ x y, I.feasible n x y ∧ I.value x y = l := by
  induction tr with
  | pending | empty | discarded => simp at hl
  | solved n x y hf _ => exact ⟨x, y, hf, (mem_singleton.mp hl).symm⟩
  | branch n g hg O L _ ih =>
    obtain ⟨r,_,hr⟩ := mem_biUnion.mp hl
    obtain ⟨x,y,hxy,eq⟩ := ih r hr
    exact ⟨x,y, (I.child_cover n hg x y).mpr ⟨r,hxy⟩, eq⟩

theorem frontier_lower (tr : I.Trace U n O L) (ne : (U ∪ O ∪ L).Nonempty)
    {x : X} {y : Y} (hf : I.feasible n x y) :
    (U ∪ O ∪ L).min' ne ≤ I.value x y := by
  obtain ⟨b,hb,h⟩ := tr.covers hf
  exact (min'_le _ _ hb).trans h

/-- Each incumbent comes from a witness in a certified leaf, so it is
at least the value recorded at that leaf. This is the only rounding
property needed for an attained optimum. -/
theorem complete (tr : I.Trace U n ∅ L) (witness : U.Nonempty)
    (recorded : ∀ u ∈ U, ∃ l ∈ L, l ≤ u) :
    ∃ l ∈ L, (∀ b ∈ U ∪ L, l ≤ b) ∧ ∃ x y, I.feasible n x y ∧ I.value x y = l ∧
      ∀ u v, I.feasible n u v → l ≤ I.value u v := by
  obtain ⟨u,hu⟩ := witness
  obtain ⟨a,ha,_⟩ := recorded u hu
  have ne : L.Nonempty := ⟨a,ha⟩
  have minimal (b) (hb : b ∈ U ∪ L) : L.min' ne ≤ b := by
    rcases mem_union.mp hb with h|h
    · obtain ⟨z,hz,le⟩ := recorded b h
      exact (min'_le _ _ hz).trans le
    · exact min'_le _ _ h
  obtain ⟨x,y,hxy,eq⟩ := tr.attained (min'_mem L ne)
  refine ⟨_, min'_mem L ne, minimal, x,y,hxy,eq, fun v w hvw => ?_⟩
  obtain ⟨b,hb,le⟩ := tr.covers hvw
  rw [union_empty] at hb
  exact (minimal b hb).trans le

end Trace
end Layout

/-! ## Whole-model projection

A selected relation is the index of the one in a one-hot vector. Each row
has either a big-M coefficient or a hull encoding. The gap and effective
copy caps are the normalized data from the recognition test.
-/

structure Group (K V : Type*) where
  x₁ : V
  x₂ : V
  y₁ : V
  y₂ : V
  dx : K
  dy : K
  scale : Relation → K
  bigM : Relation → Option K
  copied : V → Prop
  cap : V → K

namespace Group
variable {V : Type*} (g : Group K V)

def src : Relation → V
  | left => g.x₁
  | right => g.x₂
  | below => g.y₁
  | above => g.y₂

def dst : Relation → V
  | left => g.x₂
  | right => g.x₁
  | below => g.y₂
  | above => g.y₁

def gap : Relation → K
  | left | right => g.dx
  | below | above => g.dy

def Recognized : Prop :=
  (∀ r, 0 < g.scale r) ∧
  ∀ r, g.bigM r = none → g.copied (g.src r) ∧ g.copied (g.dst r)

def Caps (p : V → K) := ∀ i, g.copied i → p i ∈ Set.Icc 0 (g.cap i)

def Inactive (p : V → K) :=
  ∀ r M, g.bigM r = some M →
    g.scale r * (p (g.src r) - p (g.dst r)) ≤ M - g.scale r * g.gap r

def Links (p : V → K) (s : Relation) (q : V → Relation → K) : Prop :=
  ∀ i, g.copied i →
    (∑ r, q i r) = p i ∧ ∀ r, q i r ∈ Set.Icc 0 (if r = s then g.cap i else 0)

def Row (p : V → K) (s : Relation) (q : V → Relation → K) (r : Relation) : Prop :=
  match g.bigM r with
  | some M => g.scale r * (p (g.src r) - p (g.dst r)) +
      M * (if r = s then 1 else 0) ≤ M - g.scale r * g.gap r
  | none => g.scale r * (q (g.src r) r - q (g.dst r) r) +
      g.scale r * g.gap r * (if r = s then 1 else 0) ≤ 0

def Separated (p : V → K) :=
  separate g.dx g.dy (p g.x₂ - p g.x₁) (p g.y₂ - p g.y₁)

omit [IsStrictOrderedRing K] in
theorem links_caps {p : V → K} {s : Relation} {q : V → Relation → K}
    (links : g.Links p s q) : g.Caps p :=
  fun i hi => ((copies_iff _ _ _ _).mp (links i hi)).1

theorem row_iff (valid : g.Recognized) {p : V → K} (inactive : g.Inactive p)
    {s : Relation} {q : V → Relation → K} (links : g.Links p s q) (r : Relation) :
    g.Row p s q r ↔ (r = s → g.gap r ≤ p (g.dst r) - p (g.src r)) := by
  unfold Row
  have pos := valid.1 r
  cases hm : g.bigM r with
  | some m =>
    dsimp only
    rw [bigM_iff pos (inactive r m hm), sub_sub_cancel, mul_div_cancel_left₀ _ pos.ne']
  | none =>
    obtain ⟨hx,hy⟩ := valid.2 r hm
    rw [((copies_iff _ _ _ _).mp (links _ hx)).2 r,
        ((copies_iff _ _ _ _).mp (links _ hy)).2 r,
        hull_row_iff pos, mul_div_cancel_left₀ _ pos.ne']

omit [IsStrictOrderedRing K] in
theorem separated_iff (p : V → K) :
    g.Separated p ↔ ∃ s, g.gap s ≤ p (g.dst s) - p (g.src s) := by
  unfold Separated separate
  rw [neg_sub, neg_sub]
  constructor
  · rintro (h|h|h|h)
    · exact ⟨left,h⟩
    · exact ⟨right,h⟩
    · exact ⟨below,h⟩
    · exact ⟨above,h⟩
  · rintro ⟨r,h⟩
    cases r
    · exact Or.inl h
    · exact Or.inr (Or.inl h)
    · exact Or.inr (Or.inr (Or.inl h))
    · exact Or.inr (Or.inr (Or.inr h))

theorem projection (valid : g.Recognized) {p : V → K} (inactive : g.Inactive p) :
    (∃ s q, g.Links p s q ∧ ∀ r, g.Row p s q r) ↔ g.Caps p ∧ g.Separated p := by
  rw [separated_iff]
  constructor
  · rintro ⟨s,q,links,rows⟩
    exact ⟨g.links_caps links, s, (g.row_iff valid inactive links s).mp (rows s) rfl⟩
  · rintro ⟨caps,s,h⟩
    let q := fun i r => if r = s then p i else 0
    have links : g.Links p s q := fun i hi =>
      (copies_iff _ _ _ _).mpr ⟨caps i hi, fun _ => rfl⟩
    refine ⟨s,q,links,fun r => (g.row_iff valid inactive links r).mpr ?_⟩
    rintro rfl
    exact h

end Group

/-- For each point and objective threshold, the original model has a lift
at that cost exactly when the point satisfies the decoded model at that cost.
The private epigraph of the remaining objective can be eliminated by choosing
its least permitted value. No assumption on the form of that term is needed. -/
theorem exact_decoding {V G E : Type*} [Fintype E] (groups : G → Group K V)
    (box : (V → K) → Prop) (base : (V → K) → K) (diff : (V → K) → E → K)
    (w : E → K) (hw : ∀ e, 0 ≤ w e) (valid : ∀ g, (groups g).Recognized)
    (inactive : ∀ p, box p → (∀ g, (groups g).Caps p) → ∀ g, (groups g).Inactive p)
    (p : V → K) (v : K) :
    (∃ (s : G → Relation) (q : G → V → Relation → K) (a : E → K) (t : K),
      box p ∧ (∀ g, (groups g).Links p (s g) (q g) ∧ ∀ r, (groups g).Row p (s g) (q g) r) ∧
      (∀ e, diff p e ≤ a e ∧ -diff p e ≤ a e) ∧ base p ≤ t ∧
      t + ∑ e, w e * a e ≤ v) ↔
    box p ∧ (∀ g, (groups g).Caps p ∧ (groups g).Separated p) ∧
      base p + ∑ e, w e * |diff p e| ≤ v := by
  constructor
  · rintro ⟨s,q,a,t,hbox,hg,ha,ht,hcost⟩
    have caps := fun g => (groups g).links_caps (hg g).1
    refine ⟨hbox, fun g => ((groups g).projection (valid g) (inactive p hbox caps g)).mp
      ⟨s g, q g, hg g⟩, (add_le_add ht (sum_le_sum fun e _ => ?_)).trans hcost⟩
    exact mul_le_mul_of_nonneg_left (abs_le.mpr ⟨neg_le.mp (ha e).2, (ha e).1⟩) (hw e)
  · rintro ⟨hbox,hg,hcost⟩
    have caps := fun g => (hg g).1
    choose s q h using fun g =>
      ((groups g).projection (valid g) (inactive p hbox caps g)).mpr (hg g)
    exact ⟨s,q,fun e => |diff p e|, base p, hbox, h,
      fun _ => ⟨le_abs_self _, neg_le_abs _⟩, le_rfl, hcost⟩

end Minlp.RectangleLayout
