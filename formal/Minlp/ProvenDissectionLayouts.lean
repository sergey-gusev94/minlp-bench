module

public import Minlp.Dissection
public import Minlp.DissectionTiling
public import Mathlib.Algebra.Field.Subfield.Basic
public import Mathlib.Data.EReal.Basic
public import Mathlib.Data.Finset.Powerset

@[expose] public section

/-!
# Finite search covers and exact fixed-outline layouts

For accepted points the only branching hypothesis is coverage by deeper nodes.
For exact layouts even a nonbinary pair code enforces a direction. The four
stored rows therefore imply packing and fixed-code rigidity without a margin
assumption on the big-M constants.
-/

namespace Minlp.Dissection

open Finset Minlp.ColumnArea

/-- A complete assignment chooses one of four directions for every
unordered room pair, whether or not those choices can be realized. -/
theorem direction_count (I : Type*) [Fintype I] [DecidableEq I] :
    Fintype.card (↥((univ : Finset I).powersetCard 2) → RectangleLayout.Relation) =
      4 ^ (Fintype.card I * (Fintype.card I - 1) / 2) := by
  have four : Fintype.card RectangleLayout.Relation = 4 := by
    change RectangleLayout.directions.card = 4
    simp [RectangleLayout.directions]
  rw [Fintype.card_fun, four, Fintype.card_coe, card_powersetCard, card_univ, Nat.choose_two_right]

/-- Pick a deepest node containing each accepted point. This also handles
an empty frontier and an empty accepted set in the extended reals. -/
theorem frontier_bound {X N : Type*} [Fintype N] (T : Set X) (S : N → Set X)
    (g : X → ℝ) (q : N → ℝ) (root : N) (V : Finset N) (depth : N → ℕ)
    (cover : T ⊆ S root)
    (step : ∀ i, i ∉ V → ∀ x ∈ T, x ∈ S i → ∃ j, depth i < depth j ∧ x ∈ S j)
    (bound : ∀ i ∈ V, ∀ x ∈ S i, q i ≤ g x) :
    (⨅ i ∈ V, (q i : EReal)) ≤ ⨅ x ∈ T, (g x : EReal) := by
  classical
  refine le_iInf fun x => le_iInf fun hx => ?_
  obtain ⟨i,hi,last⟩ := (univ.filter fun i => x ∈ S i).exists_max_image depth
    ⟨root, mem_filter.mpr ⟨mem_univ _, cover hx⟩⟩
  have here := (mem_filter.mp hi).2
  have terminal : i ∈ V := by
    by_contra notmem
    obtain ⟨j,deeper,hj⟩ := step i notmem x hx here
    exact deeper.not_ge (last j (mem_filter.mpr ⟨mem_univ _, hj⟩))
  exact iInf_le_of_le i (iInf_le_of_le terminal (EReal.coe_le_coe_iff.mpr
    (bound i terminal x here)))

/-- A signed sum of exact terms such as the weighted distance products.
The indices record the number of rounded operations, the exact sum, the
sum of absolute terms and the computed sum. A product can round at its
leaf. An addition can round after joining any two subexpressions. -/
inductive ObjectiveEval (u δ : ℝ) : ℕ → ℝ → ℝ → ℝ → Prop where
  | term (x : ℝ) : ObjectiveEval u δ 0 x |x| x
  | add {m n : ℕ} {x y a b p q : ℝ} (l : ObjectiveEval u δ m x a p)
      (r : ObjectiveEval u δ n y b q) : ObjectiveEval u δ (m+n) (x+y) (a+b) (p+q)
  | round {n : ℕ} {x a p q : ℝ} (prev : ObjectiveEval u δ n x a p)
      (step : |q-p| ≤ u*|p| + δ) : ObjectiveEval u δ (n+1) x a q

/-- A direct error estimate from individual roundings allows cancellation
and carries the absolute underflow terms through subsequent additions. -/
theorem ObjectiveEval.error {u δ x a p : ℝ} {n : ℕ} (ev : ObjectiveEval u δ n x a p)
    (hu : 0 ≤ u) (hd : 0 ≤ δ) (small : n*u ≤ 1/2) :
    |x| ≤ a ∧ |p-x| ≤ n * (2*u*a + 2*δ) := by
  induction ev with
  | term => simp
  | @add m n x y a b p q _ _ l r =>
    rw [Nat.cast_add, add_mul] at small
    obtain ⟨hxa,hp⟩ := l (by linarith [mul_nonneg (Nat.cast_nonneg n) hu])
    obtain ⟨hyb,hq⟩ := r (by linarith [mul_nonneg (Nat.cast_nonneg m) hu])
    refine ⟨(abs_add_le x y).trans (add_le_add hxa hyb), ?_⟩
    rw [show p+q-(x+y) = p-x+(q-y) by ring, Nat.cast_add]
    apply ((abs_add_le _ _).trans (add_le_add hp hq)).trans
    have ha := (abs_nonneg x).trans hxa
    have hb := (abs_nonneg y).trans hyb
    linarith only [mul_nonneg (mul_nonneg (Nat.cast_nonneg m) hu) hb,
      mul_nonneg (mul_nonneg (Nat.cast_nonneg n) hu) ha]
  | @round k x a p q _ step ih =>
    rw [Nat.cast_succ] at small ⊢
    have half : k*u ≤ 1/2 := by linarith
    obtain ⟨hxa,hp⟩ := ih half
    have ha := (abs_nonneg x).trans hxa
    have scale : 0 ≤ 2*u*a + 2*δ := by positivity
    have hmag : |p| ≤ k * (2*u*a + 2*δ) + a := by
      apply le_trans _ (add_le_add hp hxa)
      simpa using abs_add_le (p-x) x
    refine ⟨hxa, (abs_sub_le q p x).trans ?_⟩
    linarith only [step, hp, mul_le_mul_of_nonneg_left hmag hu,
      mul_le_mul_of_nonneg_right half scale]

/-- These constants suffice for the evaluation premise of the published
bound, assuming the binary64 per-operation estimate and at most 128 steps. -/
theorem ObjectiveEval.reserve {x a p : ℝ} {n : ℕ}
    (ev : ObjectiveEval (1/2^53) (1/2^1074) n x a p) (budget : n ≤ 128) :
    x - 1/2^40*a - 1/2^1000 ≤ p := by
  have hn : (n : ℝ) ≤ 128 := by exact_mod_cast budget
  have small : (n : ℝ)*(1/2^53) ≤ 1/2 := by
    exact (mul_le_mul_of_nonneg_right hn (by positivity)).trans (by norm_num)
  obtain ⟨hxa,hp⟩ := ev.error (by positivity) (by positivity) small
  have ha := (abs_nonneg x).trans hxa
  have low := hp.trans (mul_le_mul_of_nonneg_right hn (by positivity))
  have rel : (128 : ℝ)*(2*(1/2^53)) ≤ 1/2^40 := by norm_num
  have under : (128 : ℝ)*(2*(1/2^1074)) ≤ 1/2^1000 := by
    rw [show 1074 = 74 + 1000 from rfl, pow_add, ← div_div, ← mul_div_assoc, ← mul_div_assoc]
    exact div_le_div_of_nonneg_right (by norm_num) (by positivity)
  rw [mul_add, ← mul_assoc] at low
  rw [sub_sub, sub_le_comm]
  apply (le_abs_self _).trans
  rw [abs_sub_comm]
  exact low.trans (add_le_add (mul_le_mul_of_nonneg_right rel ha) under)

noncomputable section

/-- Follow either child of a cut in a labelled slicing tree. Swapping the
axes before and after a cut gives a horizontal slice. -/
inductive SlicePath {I : Type*} (W H : ℝ) (a : I → ℝ) : Side → Side → Prop where
  | outline : SlicePath W H a ⟨0,W⟩ ⟨0,H⟩
  | swap {x y : Side} (parent : SlicePath W H a x y) : SlicePath W H a y x
  | cut {x y next : Side} {z : ℝ} (parent : SlicePath W H a x y) (rooms : Finset I)
      (pos : 0 < y.len) (area : (z - x.lo)*y.len = ∑ i ∈ rooms, a i)
      (child : next = ⟨x.lo,z⟩ ∨ next = ⟨z,x.hi⟩) : SlicePath W H a next y

/-- Every endpoint belongs to the same subfield as the outline and room
areas. Taking the field of rationals gives the slicing assertion. -/
theorem SlicePath.coordinates {I : Type*} {W H : ℝ} {a : I → ℝ} {x y : Side}
    (p : SlicePath W H a x y) (K : Subfield ℝ) (hw : W ∈ K) (hh : H ∈ K)
    (ha : ∀ i, a i ∈ K) : x.lo ∈ K ∧ x.hi ∈ K ∧ y.lo ∈ K ∧ y.hi ∈ K := by
  induction p with
  | outline => exact ⟨K.zero_mem,hw,K.zero_mem,hh⟩
  | swap _ ih => exact ⟨ih.2.2.1,ih.2.2.2,ih.1,ih.2.1⟩
  | @cut x y next z _ rooms pos area child ih =>
    obtain ⟨xl,xh,yl,yh⟩ := ih
    have scale : y.len ∈ K := K.sub_mem yh yl
    have total : (z - x.lo)*y.len ∈ K := area.symm ▸ K.sum_mem (fun i _ => ha i)
    have width := K.div_mem total scale
    rw [mul_div_cancel_right₀ _ pos.ne'] at width
    have cut := K.add_mem width xl
    rw [sub_add_cancel] at cut
    rcases child with rfl|rfl
    · exact ⟨xl,cut,yl,yh⟩
    · exact ⟨cut,xh,yl,yh⟩

variable {I : Type*} [LinearOrder I] {W H : ℝ} {a : I → ℝ} {b c : I → I → ℕ}
  {X Y w h X' Y' w' h' : I → ℝ}

/-- The geometric rows of the original model. Additional side rows and
restrictions on distance variables can only reduce this set. -/
structure ExactLayout (W H : ℝ) (a : I → ℝ) (b c : I → I → ℕ)
    (X Y w h : I → ℝ) : Prop where
  width : ∀ i, 0 < w i ∧ w i/2 ≤ X i ∧ X i ≤ W - w i/2
  height : ∀ i, 0 < h i ∧ h i/2 ≤ Y i ∧ Y i ≤ H - h i/2
  area : ∀ i, a i / w i - h i ≤ 0 ∨ a i / h i - w i ≤ 0
  pair : ∀ i j, i < j → ∃ M N : ℝ, 0 < M ∧ 0 < N ∧
    Rows (X i - X j) (Y i - Y j) ((w i + w j)/2) ((h i + h j)/2)
      M N (b i j) (c i j) 0 0

def sideAt (x s : I → ℝ) (i : I) : Side := ⟨x i - s i/2, x i + s i/2⟩

namespace ExactLayout

/-- A sum of at least two activates or strengthens the fourth row.
The other three possibilities each have a zero multiplier of big-M. -/
theorem direction (p : ExactLayout W H a b c X Y w h) {i j : I} (ij : i < j) :
    if 2 ≤ b i j + c i j then (sideAt Y h i).hi ≤ (sideAt Y h j).lo
    else if b i j = 1 then (sideAt Y h j).hi ≤ (sideAt Y h i).lo
    else if c i j = 1 then (sideAt X w i).hi ≤ (sideAt X w j).lo
    else (sideAt X w j).hi ≤ (sideAt X w i).lo := by
  obtain ⟨M,N,_,hn,rows⟩ := p.pair i j ij
  simp only [sideAt]
  split
  · next high =>
    have big : (2 : ℝ) ≤ (b i j : ℝ) + c i j := by exact_mod_cast high
    have nonpos : 2 - (b i j : ℝ) - c i j ≤ 0 := by linarith
    linarith only [rows.below, mul_nonpos_of_nonneg_of_nonpos hn.le nonpos]
  · rcases rows.decode (by omega) with ⟨hb,hc,h⟩|⟨hb,hc,h⟩|⟨hb,hc,h⟩|⟨hb,hc,h⟩
    · simp [hb, hc]
      linarith
    · simp [hb, hc]
      linarith
    · simp [hb]
      linarith
    · omega

theorem same (p : ExactLayout W H a b c X Y w h) (q : ExactLayout W H a b c X' Y' w' h') :
    Same (sideAt X w) (sideAt Y h) (sideAt X' w') (sideAt Y' h') := by
  intro i j hne
  wlog hij : i < j generalizing i j
  · rcases this j i hne.symm (lt_of_le_of_ne (le_of_not_gt hij) hne.symm) with r|r|r|r
    · exact .inr (.inl r)
    · exact .inl r
    · exact .inr (.inr (.inr r))
    · exact .inr (.inr (.inl r))
  have first := p.direction hij
  have second := q.direction hij
  split_ifs at first second
  · exact .inr (.inr (.inl ⟨first,second⟩))
  · exact .inr (.inr (.inr ⟨first,second⟩))
  · exact .inl ⟨first,second⟩
  · exact .inr (.inl ⟨first,second⟩)

omit [LinearOrder I] in
private theorem inside {x s : I → ℝ} {i : I}
    (hs : 0 < s i ∧ s i/2 ≤ x i ∧ x i ≤ W - s i/2) : (sideAt x s i).inside W := by
  simp only [Side.inside, sideAt]
  obtain ⟨_,_,_⟩ := hs
  exact ⟨by linarith, by linarith, by linarith⟩

omit [LinearOrder I] in
private theorem length (x s : I → ℝ) (i : I) : (sideAt x s i).len = s i := by
  simp only [sideAt, Side.len]
  ring

theorem packing (p : ExactLayout W H a b c X Y w h) :
    Packing W H (sideAt X w) (sideAt Y h) a where
  x_in i := inside (p.width i)
  y_in i := inside (p.height i)
  area i := by
    rw [length, length]
    rcases p.area i with r|r
    · rw [mul_comm]
      exact (div_le_iff₀ (p.width i).1).mp (sub_nonpos.mp r)
    · exact (div_le_iff₀ (p.height i).1).mp (sub_nonpos.mp r)
  disjoint i j hij := by
    refine Set.disjoint_left.mpr fun z hi hj => ?_
    rcases p.same p i j hij with r|r|r|r
    · exact (hi.1.2.trans_le r.1).not_ge hj.1.1.le
    · exact (hj.1.2.trans_le r.1).not_ge hi.1.1.le
    · exact (hi.2.2.trans_le r.1).not_ge hj.2.1.le
    · exact (hj.2.2.trans_le r.1).not_ge hi.2.1.le

omit [LinearOrder I] in
private theorem sides {x s x' s' : I → ℝ} (eq : sideAt x s = sideAt x' s') :
    x = x' ∧ s = s' := by
  have se : s = s' := by
    funext i
    rw [← length x s, eq, length]
  refine ⟨?_,se⟩
  funext i
  have lo := congrArg Side.lo (congrFun eq i)
  simp only [sideAt, se] at lo
  linarith

variable [Fintype I]

/-- Exact area and coverage follow directly from the original geometric rows. -/
theorem tiles (p : ExactLayout W H a b c X Y w h) (hw : 0 < W) (hh : 0 < H)
    (zero : ∑ i, a i = W*H) :
    (∀ i, w i * h i = a i) ∧
    ∀ r ∈ Set.Icc 0 W, ∀ s ∈ Set.Icc 0 H, ∃ i,
      r ∈ Set.Icc (X i - w i/2) (X i + w i/2) ∧
      s ∈ Set.Icc (Y i - h i/2) (Y i + h i/2) := by
  refine ⟨fun i => ?_, fun _ hr _ hs => tiling hw hh zero p.packing hr hs⟩
  simpa only [length] using (exact_area hw hh zero p.packing i).symm

theorem unique (p : ExactLayout W H a b c X Y w h) (q : ExactLayout W H a b c X' Y' w' h')
    (hw : 0 < W) (hh : 0 < H) (zero : ∑ i, a i = W*H) (pos : ∀ i, 0 < a i) :
    X = X' ∧ Y = Y' ∧ w = w' ∧ h = h' := by
  obtain ⟨x,y⟩ := rigid hw hh zero pos p.packing q.packing (p.same q)
  exact ⟨(sides x).1, (sides y).1, (sides x).2, (sides y).2⟩

end ExactLayout

/-! ## No linear objective correction for reciprocal tolerance

Use a container of size 2a by 2b. Fix a room of size a by b at (a/2,b).
The other room is to its right, with centre (x,b), dimensions (w,h)
and minimum area ab. Its shape row is b w + a h ≤ 2ab. Only the two
reciprocal inequalities receive a tolerance. The objective is horizontal
distance d. -/

structure RoomPair (a b τ w h x d : ℝ) : Prop where
  width : w ∈ Set.Icc (a/2) a
  height : h ∈ Set.Icc b (3*b/2)
  horizontal : w/2 ≤ x ∧ x ≤ 2*a - w/2
  vertical : h/2 ≤ b ∧ b ≤ 2*b - h/2
  shape : b*w + a*h ≤ 2*a*b
  pair : Rows (x-a/2) 0 ((w+a)/2) ((h+b)/2) (2*a) (2*b) 0 0 0 0
  distance : |x-a/2| ≤ d
  reciprocal_w : a*b/w - h ≤ τ
  reciprocal_h : a*b/h - w ≤ τ

namespace RoomPair

variable {a b τ w h x d t : ℝ}

private theorem deviation {B : ℝ} (ha : 0 < a) (hb : 0 < b) (hB : b ≤ B)
    (small : t ≤ 1/2) :
    a*b/(a*(1-t)) - b*(1+t) ≤ 2*B*t^2 := by
  have pos : 0 < 1-t := by linarith
  have eq : a*b/(a*(1-t)) - b*(1+t) = b*t^2/(1-t) := by
    field_simp
    ring
  rw [eq, div_le_iff₀ pos]
  have le : b ≤ 2*B*(1-t) := by
    linarith [mul_le_mul_of_nonneg_left small (hb.le.trans hB)]
  linarith only [mul_le_mul_of_nonneg_right le (sq_nonneg t)]

/-- The width decreases in the same proportion as the height increases.
The distance improves to first order and the reciprocal errors are quadratic. -/
theorem move (ha : 0 < a) (hb : 0 < b) (ht : t ∈ Set.Icc (0 : ℝ) (1/2)) :
    RoomPair a b (2*max a b*t^2) (a*(1-t)) (b*(1+t)) (a+a*(1-t)/2) (a-a*t/2) := by
  have a₀ := mul_nonneg ha.le ht.1
  have b₀ := mul_nonneg hb.le ht.1
  have a₁ := mul_le_mul_of_nonneg_left ht.2 ha.le
  have b₁ := mul_le_mul_of_nonneg_left ht.2 hb.le
  constructor
  · exact ⟨by linarith, by linarith⟩
  · exact ⟨by linarith, by linarith⟩
  · exact ⟨by linarith, by linarith⟩
  · exact ⟨by linarith, by linarith⟩
  · linarith
  · constructor <;> linarith
  · rw [abs_le]
    constructor <;> linarith
  · exact deviation ha hb (le_max_right a b) ht.2
  · simpa only [mul_comm b a, sub_neg_eq_add, ← sub_eq_add_neg, neg_sq] using
      deviation (t := -t) hb ha (le_max_left a b) (by linarith [ht.1])

theorem lower (ha : 0 < a) (hb : 0 < b) (p : RoomPair a b 0 w h x d) : a ≤ d := by
  have hw : 0 < w := by linarith [p.width.1]
  have area : a*b ≤ h*w := (div_le_iff₀ hw).mp (sub_nonpos.mp p.reciprocal_w)
  have eq : w = a := by
    by_contra ne
    linarith only [mul_pos hb (sq_pos_of_ne_zero (sub_ne_zero.mpr ne)),
      mul_le_mul_of_nonneg_right p.shape hw.le, mul_le_mul_of_nonneg_left area ha.le]
  linarith [p.pair.right, (le_abs_self _).trans p.distance]

/-- Even one fixed model violates every proposed linear correction for
arbitrarily small positive reciprocal tolerances. -/
theorem no_linear_allowance (ha : 0 < a) (hb : 0 < b) :
    (∃ w h x, RoomPair a b 0 w h x a) ∧
    (∀ w h x d, RoomPair a b 0 w h x d → a ≤ d) ∧
    ∀ K δ : ℝ, 0 < K → 0 < δ → ∃ ε, 0 < ε ∧ ε < δ ∧
      ∃ w h x d, RoomPair a b ε w h x d ∧ d + K*ε < a := by
  refine ⟨?_, fun _ _ _ _ h => h.lower ha hb, ?_⟩
  · refine ⟨a,b,a+a/2,?_⟩
    simpa using move ha hb (t := 0) ⟨le_rfl, by norm_num⟩
  intro K δ hk hd
  let M := max a b
  have hm : 0 < M := ha.trans_le (le_max_left a b)
  obtain ⟨t,ht,small⟩ := exists_between
    (show (0 : ℝ) < min (1/2) (min (δ/(2*M)) (a/(4*K*M))) by positivity)
  obtain ⟨half,other⟩ := lt_min_iff.mp small
  obtain ⟨near,gap⟩ := lt_min_iff.mp other
  rw [lt_div_iff₀ (by positivity)] at near gap
  refine ⟨2*M*t^2, by positivity, ?_, _,_,_,_, move ha hb ⟨ht.le,half.le⟩, ?_⟩
  · have tt : t^2 ≤ t := by nlinarith
    linarith only [near, mul_le_mul_of_nonneg_left tt (by positivity : 0 ≤ 2*M)]
  · linarith only [mul_lt_mul_of_pos_right gap ht]

end RoomPair

end
end Minlp.Dissection
