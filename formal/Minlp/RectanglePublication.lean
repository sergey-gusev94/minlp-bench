module

public import Minlp.RectangleLayout

@[expose] public section

/-!
# Rounded witnesses and publication of rectangle bounds

The exact search uses the decoded cost at the rounded coordinates. The
stored witness can cost more because its epigraph variables round upward.
Both costs dominate the recorded minimum of the leaf that supplied them.

The bound is transported to internal objective units before the precision
test. The native objective reported by the solver is a separate number.
All inequalities apply to exact feasibility, including at an unresolved
terminal node. No accuracy property of a floating-point operation is assumed
beyond the explicit checks on its result.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.RectangleLayout

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- A common change of offset preserves every difference inside a block.
An anchored block uses no change of offset. -/
theorem block_shift {V B : Type*} (block : V → B) (p : V → K) (shift : B → K) :
    let q := fun i => p i + shift (block i)
    (∀ i j, block i = block j → q i - q j = p i - p j) ∧
    (∀ i, shift (block i) = 0 → q i = p i) := by
  exact ⟨fun i j h => by simp [h], fun i h => by simp [h]⟩

/-- Once the chosen separation has been rechecked on the rounded point,
the selected copies can be set to its coordinates and all others to zero. -/
theorem Group.rounded_rows {V : Type*} (g : Group K V) (valid : g.Recognized)
    {p : V → K} (inactive : g.Inactive p) (caps : g.Caps p) (s : Relation)
    (chosen : g.gap s ≤ p (g.dst s) - p (g.src s)) :
    let q := fun i r => if r = s then p i else 0
    g.Links p s q ∧ ∀ r, g.Row p s q r := by
  let q := fun i r => if r = s then p i else 0
  have links : g.Links p s q := fun i hi => (copies_iff _ _ _ _).mpr ⟨caps i hi, fun _ => rfl⟩
  exact ⟨links, fun r => (g.row_iff valid inactive links r).mpr fun h => h.symm ▸ chosen⟩

namespace Layout

variable {X Y G E : Type*} [Fintype E] {I : Layout K X Y G} {n : Node X Y G}

/-- At the rounded coordinates the decoded price is a base cost plus
weighted absolute differences. The stored auxiliary values and objective
epigraph are checked separately. An absent epigraph uses the base itself. -/
structure Witness (I : Layout K X Y G) (n : Node X Y G) (E : Type*) [Fintype E] where
  x : X
  y : Y
  checked : I.feasible n x y
  base : K
  diff : E → K
  weight : E → K
  nonneg : ∀ e, 0 ≤ weight e
  decoded : I.value x y = base + ∑ e, weight e * |diff e|
  aux : E → K
  epigraph : K
  upAbs : ∀ e, |diff e| ≤ aux e
  upBase : base ≤ epigraph

def Witness.price (w : I.Witness n E) : K := w.epigraph + ∑ e, w.weight e * w.aux e

theorem Witness.lift (w : I.Witness n E) :
    (∀ e, w.diff e ≤ w.aux e ∧ -w.diff e ≤ w.aux e) ∧ I.value w.x w.y ≤ w.price := by
  refine ⟨fun e => ⟨(le_abs_self _).trans (w.upAbs e), (neg_le_abs _).trans (w.upAbs e)⟩, ?_⟩
  rw [w.decoded]
  exact add_le_add w.upBase (sum_le_sum fun e _ =>
    mul_le_mul_of_nonneg_left (w.upAbs e) (w.nonneg e))

/-- The exact point and the rounded point must both survive the checks
on the same leaf. The two lower bounds can be supplied by `Axis.dual_le`. -/
structure Receipt (I : Layout K X Y G) (n : Node X Y G) (E : Type*) [Fintype E]
    extends I.Witness n E where
  leaf : Node X Y G
  px : X
  py : Y
  exactPoint : I.feasible leaf px py
  roundedX : leaf.xs x
  roundedY : leaf.ys y
  a : K
  b : K
  boundX : ∀ u, leaf.xs u → a ≤ I.fx u
  boundY : ∀ v, leaf.ys v → b ≤ I.fy v
  tight : I.constant + a + b = I.value px py

/-- This derives the ordering used by the search, without assuming
that rounding the optimal coordinates preserves their objective. -/
theorem Receipt.dominates (c : I.Receipt n E) :
    I.value c.px c.py ≤ I.value c.x c.y ∧ I.value c.px c.py ≤ c.price := by
  have h := I.leaf_certificate c.leaf c.boundX c.boundY c.tight c.x c.y c.roundedX c.roundedY
  exact ⟨h, h.trans c.lift.2⟩

namespace Trace
variable {U O L : Finset K}

/-- Every incumbent identifies its checked source leaf. The search can
track either the decoded price or the exact price of the stored lift.
With no pending bounds, the actual frontier minimum equals the minimum
recorded leaf and is attained at a feasible point. -/
theorem complete_rounded (tr : I.Trace U n ∅ L) (witness : U.Nonempty)
    (source : ∀ u ∈ U, ∃ c : I.Receipt n E, I.value c.px c.py ∈ L ∧
      (u = I.value c.x c.y ∨ u = c.price)) :
    ∃ (ne : (U ∪ ∅ ∪ L).Nonempty) (hl : L.Nonempty),
      (U ∪ ∅ ∪ L).min' ne = L.min' hl ∧
      ∃ x y, I.feasible n x y ∧ I.value x y = L.min' hl ∧
        ∀ u v, I.feasible n u v → L.min' hl ≤ I.value u v := by
  have recorded (u : K) (hu : u ∈ U) : ∃ l ∈ L, l ≤ u := by
    obtain ⟨c, h, rfl | rfl⟩ := source u hu
    · exact ⟨_, h, c.dominates.1⟩
    · exact ⟨_, h, c.dominates.2⟩
  obtain ⟨l, hl, low, attained⟩ := tr.complete witness recorded
  have hn : L.Nonempty := ⟨l, hl⟩
  have eq : L.min' hn = l :=
    le_antisymm (min'_le _ _ hl) (low _ (mem_union_right _ (min'_mem _ hn)))
  have ne : (U ∪ ∅ ∪ L).Nonempty := ⟨l, mem_union_right _ hl⟩
  refine ⟨ne, hn, ?_⟩
  rw [eq]
  refine ⟨le_antisymm (min'_le _ _ (mem_union_right _ hl)) ?_, attained⟩
  exact low _ (by simpa only [union_empty] using (min'_mem _ ne))

end Trace
end Layout

/-- The objective transformation at publication time. Identity units have
scale one and both offsets zero. -/
structure Units (K : Type*) [Field K] [LinearOrder K] where
  original : K
  scale : K
  transformed : K
  positive : 0 < scale

def Units.internal (J : Units K) (t : K) := (t - J.original) / J.scale - J.transformed

theorem Units.monotone (J : Units K) : Monotone J.internal :=
  fun _ _ h => sub_le_sub_right (div_le_div_of_nonneg_right
    (sub_le_sub_right h _) J.positive.le) _

theorem Units.restore (J : Units K) (x y δ : K) :
    J.internal x - J.internal y ≤ δ ↔ x - y ≤ J.scale * δ := by
  rw [show J.internal x - J.internal y = (x - y) / J.scale by unfold internal; ring,
    div_le_iff₀ J.positive, mul_comm δ]

def precision (ε : K) : K := min ε (1 / 10^9)

/-- The external proved bound is moved down until its internal image is
no larger than the exact transformed frontier minimum. An unresolved
terminal bound is permitted. The exact lifted price lies above the
transported bound. The maximum test alone gives a one-sided upper estimate
for the native price, since native arithmetic can also underestimate it. -/
theorem Layout.Trace.publish {X Y G E : Type*} [Fintype E]
    {I : Layout K X Y G} {n : Node X Y G} {U O L : Finset K}
    (tr : I.Trace U n O L) (w : I.Witness n E) (hu : I.value w.x w.y ∈ U)
    (J : Units K) {m down native ε : K}
    (frontier : m = (U ∪ O ∪ L).min' ⟨_, mem_union_left _ (mem_union_left _ hu)⟩)
    (rounded : down ≤ J.internal m)
    (guard : max (J.internal w.price) native - down ≤ precision ε) :
    J.internal m ≤ J.internal w.price ∧
    J.internal w.price - down ∈ Set.Icc 0 (precision ε) ∧
    native - down ≤ precision ε ∧
    ∀ u v, I.feasible n u v → down ≤ J.internal (I.value u v) ∧
      w.price - I.value u v ≤ J.scale * precision ε := by
  have bound (u v) (h : I.feasible n u v) : m ≤ I.value u v := by
    rw [frontier]
    exact tr.frontier_lower _ h
  have upper := J.monotone ((bound _ _ w.checked).trans w.lift.2)
  have exactGap := (sub_le_sub_right (le_max_left (J.internal w.price) native) down).trans guard
  have nativeGap := (sub_le_sub_right (le_max_right (J.internal w.price) native) down).trans guard
  refine ⟨upper, ⟨sub_nonneg.mpr (rounded.trans upper), exactGap⟩, nativeGap, ?_⟩
  intro u v h
  have lower := rounded.trans (J.monotone (bound u v h))
  exact ⟨lower, (J.restore _ _ _).mp (by linarith only [lower, exactGap])⟩

/-- With the stored incumbent checked also on the lower side, the native
gap to the transported bound is two-sided. If that bound reaches the
cutoff, no exactly feasible objective can lie below the cutoff. The
candidate bound and both upper estimates come from `Layout.Trace.publish`. -/
theorem scip_publication {down native price candidate cutoff ε : K}
    (lower : down ≤ candidate) (exactGap : price - down ∈ Set.Icc 0 (precision ε))
    (nativeGap : native - down ≤ precision ε) (stored : down - precision ε ≤ native)
    (reaches : cutoff ≤ down) :
    cutoff ≤ candidate ∧ |native - down| ≤ precision ε ∧ native - candidate ≤ precision ε ∧
    |native - price| ≤ 2 * precision ε := by
  refine ⟨reaches.trans lower, abs_le.mpr ⟨by linarith, nativeGap⟩,
    (sub_le_sub_left lower _).trans nativeGap, abs_le.mpr ?_⟩
  constructor <;> linarith [exactGap.1, exactGap.2]

/-- Discopt reports the smaller of the transported bound and the native
price. Given the two additional proximity checks, the native price and
the exact transformed frontier are both within one tolerance of this
reported lower bound. The exact lifted price is within two tolerances,
even if the native price has rounded below the transported bound. -/
theorem discopt_publication {down native bound price ε : K} (rounded : down ≤ bound)
    (upper : bound ≤ price) (gap : price - down ∈ Set.Icc 0 (precision ε))
    (nearBound : |native - bound| ≤ precision ε) (nearDown : |native - down| ≤ precision ε) :
    min down native ≤ bound ∧
    native - min down native ∈ Set.Icc 0 (precision ε) ∧
    bound - min down native ∈ Set.Icc 0 (precision ε) ∧
    price - min down native ∈ Set.Icc 0 (2 * precision ε) := by
  have lo := (min_le_left down native).trans rounded
  obtain ⟨hb, _⟩ := abs_le.mp nearBound
  obtain ⟨hd, hn⟩ := abs_le.mp nearDown
  refine ⟨lo, ⟨sub_nonneg.mpr (min_le_right _ _), ?_⟩, ⟨sub_nonneg.mpr lo, ?_⟩,
    ⟨sub_nonneg.mpr (lo.trans upper), ?_⟩⟩
  all_goals
    rcases le_total down native with h | h
    · rw [min_eq_left h]
      linarith [gap.1, gap.2]
    · rw [min_eq_right h]
      linarith [gap.1, gap.2]

end Minlp.RectangleLayout
