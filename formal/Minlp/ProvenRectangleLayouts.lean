module

public import Minlp.RectanglePublication
public import Minlp.AxisOptimality
public import Minlp.ChordalShorBounds
public import Mathlib.Analysis.Calculus.Deriv.Slope
public import Mathlib.LinearAlgebra.Dual.Lemmas
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul

@[expose] public section

/-!
# Rationality of the real minimizers of a rectangle layout

Move each coordinate by a small multiple of its image under a rational
linear functional that kills the rationals. All tight difference rows stay
tight and all zero distances stay zero. Applying the same functional to
the vanishing slope gives twice the strictly positive quadratic part of
any nonzero movement. Hence every such functional vanishes on the point.
-/

noncomputable section
open Finset Filter
open scoped Topology
namespace Minlp.RectangleLayout

/-- A rational number considered as a real coordinate or coefficient. -/
def Rational (x : ℝ) : Prop := ∃ q : ℚ, x = q

private theorem detect {x : ℝ} (h : ¬ Rational x) :
    ∃ φ : ℝ →ₗ[ℚ] ℝ, φ 1 = 0 ∧ (∀ z, Rational (φ z)) ∧ φ x ≠ 0 := by
  let p := Submodule.span ℚ ({1} : Set ℝ)
  have hx : x ∉ p := by
    intro he
    obtain ⟨q,hq⟩ := Submodule.mem_span_singleton.mp he
    exact h ⟨q, by simpa [Rat.smul_def] using hq.symm⟩
  obtain ⟨f,hf,hm⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hx inferInstance
  have h1 : f 1 ∈ p.map f := ⟨1,Submodule.mem_span_singleton_self _,rfl⟩
  rw [hm,Submodule.mem_bot] at h1
  refine ⟨f.smulRight (1 : ℝ),by simp [h1],fun z => ⟨f z,?_⟩,?_⟩
  · simp [Rat.smul_def]
  · simpa [Rat.smul_def] using hf

variable (φ : ℝ →ₗ[ℚ] ℝ)

private theorem rat_mul {q : ℝ} (hq : Rational q) (x : ℝ) :
    φ (q*x) = q * φ x := by
  obtain ⟨r,rfl⟩ := hq
  simpa only [Rat.smul_def] using φ.map_smul r x

private def shift (t x : ℝ) := x + t * φ x

private theorem preserve {a b : ℝ} (h : a ≤ b) :
    ∀ᶠ t in 𝓝 0, shift φ t a ≤ shift φ t b := by
  rcases h.eq_or_lt with rfl|h
  · exact Eventually.of_forall fun _ => le_rfl
  have ht (x : ℝ) : Tendsto (fun t => shift φ t x) (𝓝 0) (𝓝 x) := by
    have hc : Continuous (fun t => shift φ t x) := by unfold shift; fun_prop
    simpa [shift] using (hc.tendsto 0)
  obtain ⟨m,ha,hb⟩ := exists_between h
  filter_upwards [(ht a).eventually (eventually_lt_nhds ha),
    (ht b).eventually (eventually_gt_nhds hb)] with t h₁ h₂
  exact (lt_trans h₁ h₂).le

private theorem shift_sub (t x y : ℝ) :
    shift φ t x - shift φ t y = shift φ t (x-y) := by
  simp only [shift,map_sub]
  ring

private theorem shift_abs (z : ℝ) :
    ∀ᶠ t in 𝓝 0, |shift φ t z| = shift φ t |z| := by
  have hzero (t : ℝ) : shift φ t 0 = 0 := by simp [shift]
  rcases le_total 0 z with h|h
  · filter_upwards [preserve φ h] with t ht
    rw [hzero] at ht
    rw [abs_of_nonneg ht,abs_of_nonneg h]
  · filter_upwards [preserve φ h] with t ht
    rw [hzero] at ht
    rw [abs_of_nonpos ht,abs_of_nonpos h]
    simp [shift,add_comm]

variable {φ}

private theorem vanishes (hφ : φ 1 = 0) {x : ℝ} (hx : Rational x) : φ x = 0 := by
  simpa [hφ] using rat_mul φ hx 1

private theorem fixed (hφ : φ 1 = 0) {x : ℝ} (hx : Rational x) (t : ℝ) :
    shift φ t x = x := by simp [shift,vanishes hφ hx]

namespace Axis
variable {V E R : Type*} {A : Axis ℝ V E R}

structure RationalData (A : Axis ℝ V E R) : Prop where
  lo : ∀ i, Rational (A.lo i)
  hi : ∀ i, Rational (A.hi i)
  quad : ∀ i, Rational (A.quad i)
  linear : ∀ i, Rational (A.linear i)
  weight : ∀ i, Rational (A.weight i)
  gap : ∀ i, Rational (A.gap i)

private theorem nearby [Fintype V] [Fintype R] (d : A.RationalData) (hφ : φ 1 = 0)
    {x : V → ℝ} (hx : A.feasible x) :
    ∀ᶠ t in 𝓝 0, A.feasible (shift φ t ∘ x) := by
  have box := eventually_all.mpr (fun i =>
    (preserve φ (hx.1 i).1).and (preserve φ (hx.1 i).2))
  have rows := eventually_all.mpr (fun r => preserve φ (hx.2 r))
  filter_upwards [box, rows] with t ht hr
  constructor
  · intro i
    simpa only [Function.comp_apply, fixed hφ (d.lo i), fixed hφ (d.hi i), Set.mem_Icc]
      using ht i
  · intro r
    simpa only [Function.comp_apply, shift_sub, fixed hφ (d.gap r)] using hr r

variable [Fintype V] [Fintype E] (A φ)

private def slope (x : V → ℝ) :=
  (∑ i, (A.quad i * (φ (x i)*x i + φ (x i)*x i) + A.linear i * φ (x i))) +
    ∑ e, A.weight e * φ |x (A.src e) - x (A.dst e)|

private def energy (x : V → ℝ) := ∑ i, A.quad i * (φ (x i))^2

private theorem expansion (x : V → ℝ) :
    ∀ᶠ t in 𝓝 0, A.value (shift φ t ∘ x) =
      A.value x + t * A.slope φ x + t^2 * A.energy φ x := by
  have h := eventually_all.mpr (fun e => shift_abs φ (x (A.src e) - x (A.dst e)))
  filter_upwards [h] with t ht
  have hq (i) : A.quad i * (shift φ t (x i))^2 + A.linear i * shift φ t (x i) =
      (A.quad i * (x i)^2 + A.linear i * x i) +
      t * (A.quad i * (φ (x i)*x i + φ (x i)*x i) + A.linear i * φ (x i)) +
      t^2 * (A.quad i * (φ (x i))^2) := by unfold shift; ring
  have he (e) : A.weight e * |shift φ t (x (A.src e)) - shift φ t (x (A.dst e))| =
      A.weight e * |x (A.src e) - x (A.dst e)| +
      t * (A.weight e * φ |x (A.src e) - x (A.dst e)|) := by
    rw [shift_sub, ht e]
    unfold shift
    ring
  simp only [value, Function.comp_apply, hq, he, slope, energy, sum_add_distrib, ← mul_sum]
  ring

variable {A φ}

private theorem transform (d : A.RationalData) (hφ : φ 1 = 0)
    (hr : ∀ z, Rational (φ z)) (x : V → ℝ) :
    φ (A.slope φ x) = 2 * A.energy φ x := by
  simp only [slope,energy,map_add,map_sum,rat_mul φ (d.quad _),rat_mul φ (d.linear _),
    rat_mul φ (d.weight _),rat_mul φ (hr _),vanishes hφ (hr _),mul_zero,add_zero,
    sum_const_zero,mul_sum]
  exact sum_congr rfl fun i _ => by ring

omit [Fintype E] in
private theorem energy_nonneg (x : V → ℝ) : 0 ≤ A.energy φ x :=
  sum_nonneg fun i _ => mul_nonneg (A.positive i).le (sq_nonneg _)

omit [Fintype E] in
private theorem energy_pos (x : V → ℝ) (i : V) (h : φ (x i) ≠ 0) : 0 < A.energy φ x :=
  sum_pos' (fun j _ => mul_nonneg (A.positive j).le (sq_nonneg _))
    ⟨i,mem_univ i,mul_pos (A.positive i) (sq_pos_of_ne_zero h)⟩

end Axis

private theorem separation_near (hφ : φ 1 = 0) {dx dy x y : ℝ}
    (hx : Rational dx) (hy : Rational dy) (h : separate dx dy x y) :
    ∀ᶠ t in 𝓝 0, separate dx dy (shift φ t x) (shift φ t y) := by
  have neg (t z : ℝ) : shift φ t (-z) = -shift φ t z := by simp [shift,add_comm]
  rcases h with h|h|h|h
  · filter_upwards [preserve φ h] with t ht
    exact Or.inl (by rwa [fixed hφ hx] at ht)
  · filter_upwards [preserve φ h] with t ht
    exact Or.inr (Or.inl (by rwa [fixed hφ hx,neg] at ht))
  · filter_upwards [preserve φ h] with t ht
    exact Or.inr (Or.inr (Or.inl (by rwa [fixed hφ hy] at ht)))
  · filter_upwards [preserve φ h] with t ht
    exact Or.inr (Or.inr (Or.inr (by rwa [fixed hφ hy,neg] at ht)))

namespace Layout
variable {V W E F R S G : Type*} [Fintype V] [Fintype W] [Fintype E] [Fintype F]
  {I : Layout ℝ (V → ℝ) (W → ℝ) G} {n : Node (V → ℝ) (W → ℝ) G}
  {A : Axis ℝ V E R} {B : Axis ℝ W F S}

/-- The node has rational axis data and rational gaps on each remaining
disjunction. The constant offset may be arbitrary. -/
structure RationalModel (I : Layout ℝ (V → ℝ) (W → ℝ) G) (n : Node (V → ℝ) (W → ℝ) G)
    (A : Axis ℝ V E R) (B : Axis ℝ W F S) : Prop where
  xdata : A.RationalData
  ydata : B.RationalData
  xs : n.xs = A.feasible
  ys : n.ys = B.feasible
  fx : I.fx = A.value
  fy : I.fy = B.value
  dx : ∀ g ∈ n.free, Rational (I.dx g)
  dy : ∀ g ∈ n.free, Rational (I.dy g)
  xdiff : ∀ g ∈ n.free, ∃ i j, ∀ p, I.xdiff g p = p i - p j
  ydiff : ∀ g ∈ n.free, ∃ i j, ∀ p, I.ydiff g p = p i - p j

variable [Fintype R] [Fintype S] {x : V → ℝ} {y : W → ℝ}

private theorem RationalModel.nearby (d : I.RationalModel n A B) (hφ : φ 1 = 0)
    (h : I.feasible n x y) :
    ∀ᶠ t in 𝓝 0, I.feasible n (shift φ t ∘ x) (shift φ t ∘ y) := by
  have hsep (g : ↥n.free) :
      ∀ᶠ t in 𝓝 0, separate (I.dx g) (I.dy g) (I.xdiff g (shift φ t ∘ x))
        (I.ydiff g (shift φ t ∘ y)) := by
    obtain ⟨i,j,hx⟩ := d.xdiff g g.2
    obtain ⟨k,l,hy⟩ := d.ydiff g g.2
    simpa only [hx,hy,Function.comp_apply,shift_sub] using
      separation_near hφ (d.dx g g.2) (d.dy g g.2) (h.2.2 g g.2)
  unfold feasible at h ⊢
  rw [d.xs,d.ys] at h
  filter_upwards [Axis.nearby d.xdata hφ h.1, Axis.nearby d.ydata hφ h.2.1,
    eventually_all.mpr hsep] with t hx hy hs
  rw [d.xs,d.ys]
  exact ⟨hx,hy,fun g hg => hs ⟨g,hg⟩⟩

/-- Every real optimizer of a rational layout has rational coordinates,
including when some of the disjunctions are still undecided. -/
theorem rational_of_minimum (d : I.RationalModel n A B) (h : I.feasible n x y)
    (best : ∀ u v, I.feasible n u v → I.value x y ≤ I.value u v) :
    (∀ i, Rational (x i)) ∧ ∀ j, Rational (y j) := by
  have zero (φ : ℝ →ₗ[ℚ] ℝ) (hφ : φ 1 = 0) (hr : ∀ z, Rational (φ z)) :
      A.energy φ x + B.energy φ y = 0 := by
    let g := A.slope φ x + B.slope φ y
    let q := A.energy φ x + B.energy φ y
    let f := fun t : ℝ => I.value x y + t*g + t^2*q
    have hm : IsLocalMin f 0 := by
      change ∀ᶠ t in 𝓝 (0 : ℝ), f 0 ≤ f t
      filter_upwards [d.nearby hφ h, A.expansion φ x, B.expansion φ y] with t ht hx hy
      have hl := best _ _ ht
      simp only [value,d.fx,d.fy,hx,hy] at hl
      simp only [f,g,q,value,d.fx,d.fy]
      linarith only [hl]
    have hf : HasDerivAt f g 0 := by
      convert! (((hasDerivAt_id' (0 : ℝ)).mul_const g).const_add (I.value x y)).add
        (((hasDerivAt_id' (0 : ℝ)).pow 2).mul_const q) using 1
      norm_num
    have hg := congrArg φ (hm.hasDerivAt_eq_zero hf)
    rw [show g = _ from rfl, map_add,Axis.transform d.xdata hφ hr,
      Axis.transform d.ydata hφ hr,map_zero] at hg
    linarith only [hg]
  constructor
  · intro i
    by_contra h
    obtain ⟨φ,hφ,hr,ne⟩ := detect h
    exact (add_pos_of_pos_of_nonneg (A.energy_pos x i ne)
      (Axis.energy_nonneg (A := B) (φ := φ) y)).ne' (zero φ hφ hr)
  · intro j
    by_contra h
    obtain ⟨φ,hφ,hr,ne⟩ := detect h
    exact (add_pos_of_nonneg_of_pos (Axis.energy_nonneg (A := A) (φ := φ) x)
      (B.energy_pos y j ne)).ne' (zero φ hφ hr)

/-- A finished trace attains the minimum of the recorded leaf values at
a rational point optimal among all real feasible points. -/
theorem Trace.complete_rational {T : Type*} [Fintype T] {U L : Finset ℝ}
    (tr : I.Trace U n ∅ L) (d : I.RationalModel n A B) (witness : U.Nonempty)
    (source : ∀ u ∈ U, ∃ c : I.Receipt n T, I.value c.px c.py ∈ L ∧
      (u = I.value c.x c.y ∨ u = c.price)) :
    ∃ (ne : (U ∪ ∅ ∪ L).Nonempty) (hl : L.Nonempty),
      (U ∪ ∅ ∪ L).min' ne = L.min' hl ∧
      ∃ x y, (∀ i, Rational (x i)) ∧ (∀ j, Rational (y j)) ∧
        I.feasible n x y ∧ I.value x y = L.min' hl ∧
        ∀ u v, I.feasible n u v → L.min' hl ≤ I.value u v := by
  obtain ⟨ne,hl,eq,x,y,h,hv,best⟩ := tr.complete_rounded witness source
  have hr := rational_of_minimum d h (fun u v h => hv.le.trans (best u v h))
  exact ⟨ne,hl,eq,x,y,hr.1,hr.2,h,hv,best⟩

end Layout

/-! ## Exact infeasibility via difference constraints

Add a reference vertex for the box. Starting every label at zero allows
a walk to start at any vertex. An improvement in round k requires k+1
distinct vertices unless there is a positive closed walk.
-/

namespace Axis
open scoped Classical

variable {K V E R : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
  (A : Axis K V E R)

/-- Lower bounds leave the reference vertex and upper bounds return to it. -/
abbrev Arc (V R : Type*) := V ⊕ V ⊕ R

def start : Arc V R → Option V :=
  Sum.elim (fun _ => none) (Sum.elim some (fun r => some (A.tail r)))

def finish : Arc V R → Option V :=
  Sum.elim some (Sum.elim (fun _ => none) (fun r => some (A.head r)))

def length : Arc V R → K := Sum.elim A.lo (Sum.elim (fun i => -A.hi i) A.gap)

inductive Walk : Option V → Option V → ℕ → K → Prop
  | nil (x) : Walk x x 0 0
  | snoc {x k c} (e : Arc V R) : Walk x (A.start e) k c →
      Walk x (A.finish e) (k+1) (c + A.length e)

def NoPositiveCycle : Prop := ∀ x k c, A.Walk x x k c → c ≤ 0

theorem no_positive_cycle {p : V → K} (hp : A.feasible p) : A.NoPositiveCycle := by
  let d : Option V → K := fun v => v.elim 0 p
  have arc (e : Arc V R) : d (A.start e) + A.length e ≤ d (A.finish e) := by
    rcases e with i|i|r
    · change 0 + A.lo i ≤ p i
      simpa using (hp.1 i).1
    · change p i + -A.hi i ≤ 0
      linarith only [(hp.1 i).2]
    · change p (A.tail r) + A.gap r ≤ p (A.head r)
      linarith only [hp.2 r]
  have path {x y k c} (h : A.Walk x y k c) : d x + c ≤ d y := by
    induction h with
    | nil => simp
    | snoc e _ ih =>
      rw [← add_assoc]
      exact (add_le_add_left ih _).trans (arc e)
  exact fun _ _ _ h => by linarith only [path h]

variable [Fintype V] [Fintype R]

def candidates (d : Option V → K) (x : Option V) : Finset K :=
  insert (d x) ((univ.filter fun e => A.finish e = x).image fun e => d (A.start e) + A.length e)

omit [IsStrictOrderedRing K] in
theorem retained (d : Option V → K) (x : Option V) : d x ∈ A.candidates d x :=
  mem_insert_self _ _

/-- Synchronous longest-walk labels after a given number of rounds. -/
def label (A : Axis K V E R) : ℕ → Option V → K
  | 0, _ => 0
  | k+1, x => (A.candidates (A.label k) x).max' ⟨_,A.retained _ _⟩

omit [IsStrictOrderedRing K] in
private theorem incoming (k : ℕ) (x : Option V) :
    A.label (k+1) x = A.label k x ∨
      ∃ e, A.finish e = x ∧ A.label k (A.start e) + A.length e = A.label (k+1) x := by
  have h : A.label (k+1) x ∈ A.candidates (A.label k) x := by
    rw [label]
    apply max'_mem
  rcases mem_insert.mp h with old | new
  · exact Or.inl old
  obtain ⟨e,he,eq⟩ := mem_image.mp new
  exact Or.inr ⟨e,(mem_filter.mp he).2,eq⟩

omit [IsStrictOrderedRing K] in
private theorem mono_label (x : Option V) : Monotone (fun k => A.label k x) := by
  apply monotone_nat_of_le_succ
  intro k
  exact le_max' _ _ (A.retained (A.label k) x)

omit [IsStrictOrderedRing K] in
private theorem arc_le (k : ℕ) (e : Arc V R) :
    A.label k (A.start e) + A.length e ≤ A.label (k+1) (A.finish e) := by
  rw [label]
  apply le_max'
  exact mem_insert_of_mem (mem_image.mpr ⟨e,by simp,rfl⟩)

omit [IsStrictOrderedRing K] in
theorem label_walk (k : ℕ) (x : Option V) :
    ∃ y j, j ≤ k ∧ A.Walk y x j (A.label k x) := by
  induction k generalizing x with
  | zero => exact ⟨x,0,le_rfl,.nil x⟩
  | succ k ih =>
    rcases A.incoming k x with old|⟨e,rfl,eq⟩
    · obtain ⟨y,j,hj,h⟩ := ih x
      rw [old]
      exact ⟨y,j,by omega,h⟩
    obtain ⟨y,j,hj,h⟩ := ih (A.start e)
    rw [← eq]
    exact ⟨y,j+1,by omega,.snoc e h⟩

private theorem distinct (nc : A.NoPositiveCycle) (k : ℕ) (x : Option V)
    (new : ∀ l, l < k → A.label l x < A.label k x) :
    ∃ s : Finset (Option V), s.card = k+1 ∧
      ∀ y ∈ s, ∃ i j c, i ≤ k ∧ A.Walk y x j c ∧ A.label i y + c = A.label k x := by
  induction k generalizing x with
  | zero =>
    refine ⟨{x},card_singleton _,fun y hy => ?_⟩
    obtain rfl := mem_singleton.mp hy
    exact ⟨0,0,0,le_rfl,.nil _,add_zero _⟩
  | succ k ih =>
    obtain ⟨e,rfl,eq⟩ := (A.incoming k x).resolve_left (new k (by omega)).ne'
    have prev (l : ℕ) (hl : l < k) : A.label l (A.start e) < A.label k (A.start e) := by
      have improved := (A.arc_le l e).trans_lt (new (l+1) (by omega))
      linarith only [eq,improved]
    obtain ⟨s,hs,h⟩ := ih (A.start e) prev
    have fresh : A.finish e ∉ s := by
      intro he
      obtain ⟨i,j,c,hi,w,hw⟩ := h _ he
      have bound := nc _ _ _ (.snoc e w)
      linarith only [hw,eq,bound,new i (by omega)]
    refine ⟨insert (A.finish e) s, by rw [card_insert_of_notMem fresh,hs], fun y hy => ?_⟩
    rcases mem_insert.mp hy with rfl|hy
    · exact ⟨k+1,0,0,le_rfl,.nil _,add_zero _⟩
    obtain ⟨i,j,c,hi,w,hw⟩ := h _ hy
    exact ⟨i,j+1,c+A.length e,by omega,.snoc e w,by rw [← add_assoc,hw,eq]⟩

/-- If there is no positive closed walk, one round per coordinate
suffices. Subtract the reference label to recover a feasible point. -/
theorem bellman_ford (nc : A.NoPositiveCycle) :
    A.feasible (fun i => A.label (Fintype.card V) (some i) - A.label (Fintype.card V) none) := by
  let k := Fintype.card V
  have stable (x) : A.label (k+1) x ≤ A.label k x := by
    by_contra! h
    obtain ⟨s,sz,_⟩ := A.distinct nc (k+1) x fun l hl =>
      (A.mono_label x (show l ≤ k by omega)).trans_lt h
    have hc := card_le_univ s
    rw [sz,Fintype.card_option] at hc
    unfold k at hc
    omega
  have arc (e : Arc V R) : A.label k (A.start e) + A.length e ≤ A.label k (A.finish e) :=
    (A.arc_le k e).trans (stable _)
  refine ⟨fun i => ?_,fun r => ?_⟩
  · have lo : A.label k none + A.lo i ≤ A.label k (some i) := arc (.inl i)
    have hi : A.label k (some i) + -A.hi i ≤ A.label k none := arc (.inr (.inl i))
    change A.label k (some i) - A.label k none ∈ Set.Icc (A.lo i) (A.hi i)
    constructor <;> linarith only [lo,hi]
  · have hr : A.label k (some (A.tail r)) + A.gap r ≤ A.label k (some (A.head r)) :=
      arc (.inr (.inr r))
    unfold k at hr
    linarith only [hr]

/-- Difference constraints with both box bounds are feasible exactly
when every closed walk has nonpositive length. -/
theorem cycle_criterion : (∃ p, A.feasible p) ↔ A.NoPositiveCycle :=
  ⟨fun ⟨_,hp⟩ => A.no_positive_cycle hp,fun nc => ⟨_,A.bellman_ford nc⟩⟩

end Axis

namespace Layout
open scoped Classical
open Minlp.RectangleLayout.Relation

variable {K X Y G : Type*} [Field K] [LinearOrder K]
  (I : Layout K X Y G) (n : Node X Y G)

/-- The two vertical children share their horizontal constraints. The
two horizontal children inherit all vertical constraints unchanged.
A branch therefore adds at most three horizontal and two vertical domains. -/
theorem sibling_count (g : G) :
    (directions.image (fun r => (I.child n g r).xs)).card ≤ 3 ∧
    ((directions.image (fun r => (I.child n g r).ys)).erase n.ys).card ≤ 2 := by
  let x := fun r => (I.child n g r).xs
  let y := fun r => (I.child n g r).ys
  have hx : directions.image x ⊆ {x left, x right, x below} := by
    intro a ha
    obtain ⟨r,_,rfl⟩ := mem_image.mp ha
    cases r <;> simp [x,child,horizontal]
  have hy : (directions.image y).erase n.ys ⊆ {y below, y above} := by
    intro b hb
    obtain ⟨ne,mem⟩ := mem_erase.mp hb
    obtain ⟨r,_,rfl⟩ := mem_image.mp mem
    cases r <;> simp [y,child,vertical] at ne ⊢
  constructor
  · refine (card_le_card hx).trans ?_
    have h₁ := card_insert_le (x left) {x right, x below}
    have h₂ := card_insert_le (x right) {x below}
    rw [card_singleton] at h₂
    omega
  · refine (card_le_card hy).trans ?_
    simpa using card_insert_le (y below) {y above}

end Layout

/-! ## One-coordinate ascent on the clipped dual -/

namespace Axis
open scoped Classical

variable {V E R : Type*} [Fintype V] [Fintype E] [Fintype R] (A : Axis ℝ V E R)

/-- A change to just one multiplier affects two endpoints and can add
a linear term to the dual. The endpoints may coincide. -/
structure Line (A : Axis ℝ V E R) where
  τ : ℝ → E → ℝ
  μ : ℝ → R → ℝ
  i : V
  j : V
  h : ℝ
  coeff : ∀ t v, (A.term (τ t) (μ t) v).b = (A.term (τ 0) (μ 0) v).b +
    (if i = v then t else 0) - (if j = v then t else 0)
  offset : ∀ t, (∑ r, μ t r * A.gap r) = (∑ r, μ 0 r * A.gap r) + t*h

def put {I : Type*} (q : I → ℝ) (i : I) (t : ℝ) (j : I) := if j = i then t else q j

omit [Fintype V] in
private theorem incidence_put {I : Type*} [Fintype I] (s d : I → V) (q : I → ℝ)
    (i : I) (t : ℝ) (v : V) :
    incidence s d (put q i t) v = incidence s d (put q i 0) v +
      ((if s i = v then t else 0) - (if d i = v then t else 0)) := by
  let f (t : ℝ) (e : I) := (if s e = v then put q i t e else 0) -
    (if d e = v then put q i t e else 0)
  have eq (e : I) : f t e = f 0 e + if e = i then f t i else 0 := by
    by_cases h : e = i <;> simp [h,f,put]
  change (∑ e, f t e) = (∑ e, f 0 e) + _
  rw [sum_congr rfl (fun e _ => eq e),sum_add_distrib]
  simp [f,put]

def connectionLine (τ : E → ℝ) (μ : R → ℝ) (e : E) : A.Line where
  τ := put τ e
  μ := fun _ => μ
  i := A.src e
  j := A.dst e
  h := 0
  coeff := by
    intro t v
    simp only [term]
    rw [incidence_put _ _ _ _ t]
    ring
  offset := by simp

def differenceLine (τ : E → ℝ) (μ : R → ℝ) (r : R) : A.Line where
  τ := fun _ => τ
  μ := put μ r
  i := A.tail r
  j := A.head r
  h := A.gap r
  coeff := by
    intro t v
    simp only [term]
    rw [incidence_put _ _ _ _ t]
    ring
  offset := by
    intro t
    have eq (e) : put μ r t e * A.gap e =
        put μ r 0 e * A.gap e + if e = r then t * A.gap r else 0 := by
      by_cases h : e = r <;> simp [h,put]
    rw [sum_congr rfl (fun e _ => eq e),sum_add_distrib]
    simp

namespace Line
variable {A} (L : A.Line)

def val (t : ℝ) := A.dual (L.τ t) (L.μ t)
def site (t : ℝ) := A.proposal (L.τ t) (L.μ t)
def rate (t : ℝ) := L.site t L.i - L.site t L.j + L.h

private def price (t : ℝ) (p : V → ℝ) :=
  (∑ v, (A.term (L.τ t) (L.μ t) v).eval (p v)) + ∑ r, L.μ t r * A.gap r

private theorem affine (t : ℝ) (p : V → ℝ) :
    L.price t p = L.price 0 p + t*(p L.i - p L.j + L.h) := by
  have he (v) : (A.term (L.τ t) (L.μ t) v).eval (p v) =
      (A.term (L.τ 0) (L.μ 0) v).eval (p v) +
        ((if L.i = v then t else 0) - (if L.j = v then t else 0))*p v := by
    simp only [Quadratic.eval, L.coeff t]
    change (A.quad v * p v + _) * p v + 0 = (A.quad v * p v + _) * p v + 0 + _
    ring
  unfold price
  simp only [he,sum_add_distrib,L.offset t,sub_mul,sum_sub_distrib,ite_mul,zero_mul]
  simp
  ring

/-- The current clipped coordinates give an affine upper bound for the
dual along this multiplier, with equality at the current value. -/
theorem support (s t : ℝ) :
    L.val t ≤ L.val s + (t-s)*L.rate s := by
  have lb : L.val t ≤ L.price t (L.site s) := by
    refine add_le_add (sum_le_sum fun v _ => ?_) le_rfl
    exact (ChordalShor.clipped_vertex (q := A.term (L.τ t) (L.μ t) v)
      (A.positive v) (A.ordered v)).minimum (Subtype.property
        (Set.projIcc _ _ (A.ordered v) (A.term (L.τ s) (L.μ s) v).vertex))
  change _ ≤ L.price s (L.site s) + _
  rw [L.affine] at lb ⊢
  unfold rate
  linarith only [lb]

theorem antitone : Antitone L.rate := by
  intro s t h
  rcases h.eq_or_lt with rfl|hlt
  · exact le_rfl
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hlt)
  linarith only [L.support s t,L.support t s]

def raw (v : V) (t : ℝ) := -((A.term (L.τ 0) (L.μ 0) v).b +
    (if L.i = v then t else 0) - (if L.j = v then t else 0)) / (2*A.quad v)

omit [Fintype V] in
/-- The derivative is a difference of two clipped affine functions
plus the gap. Only encounters with box endpoints can change the formula. -/
theorem site_eq (v : V) (t : ℝ) :
    L.site t v = max (A.lo v) (min (A.hi v) (L.raw v t)) := by
  simp only [site,proposal,Set.coe_projIcc,Quadratic.vertex,L.coeff t,raw]
  rfl

omit [Fintype V] in
theorem continuous_rate : Continuous L.rate := by
  have hc (v : V) : Continuous (fun t => L.site t v) := by
    simp only [site_eq,raw]
    split_ifs <;> fun_prop
  exact ((hc _).sub (hc _)).add continuous_const

theorem derivative (s : ℝ) : HasDerivAt L.val (L.rate s) s := by
  apply hasDerivAt_iff_tendsto_slope_left_right.mpr
  constructor
  · refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds
      (L.continuous_rate.continuousWithinAt.tendsto) ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with t ht
      rw [slope_def_field,le_div_iff_of_neg (sub_neg.mpr ht)]
      linarith only [L.support s t]
    · filter_upwards [self_mem_nhdsWithin] with t ht
      rw [slope_def_field,div_le_iff_of_neg (sub_neg.mpr ht)]
      linarith only [L.support t s]
  · refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
      (L.continuous_rate.continuousWithinAt.tendsto) tendsto_const_nhds ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with t ht
      rw [slope_def_field,le_div_iff₀ (sub_pos.mpr ht)]
      linarith only [L.support t s]
    · filter_upwards [self_mem_nhdsWithin] with t ht
      rw [slope_def_field,div_le_iff₀ (sub_pos.mpr ht)]
      linarith only [L.support s t]

private theorem stationary {s : ℝ} (h : L.rate s = 0) (t : ℝ) : L.val t ≤ L.val s := by
  simpa [h] using L.support s t

private theorem lower {s t : ℝ} (h : L.rate s ≤ 0) (le : s ≤ t) :
    L.val t ≤ L.val s :=
  (L.support s t).trans (add_le_of_nonpos_right
    (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr le) h))

/-- On a bounded interval it suffices to consider the endpoints
and a zero of the derivative, if one exists. -/
theorem interval_max {a b : ℝ} (h : a ≤ b) :
    ∃ s ∈ Set.Icc a b, (s = a ∨ s = b ∨ L.rate s = 0) ∧
      ∀ t ∈ Set.Icc a b, L.val t ≤ L.val s := by
  rcases le_total (L.rate a) 0 with ha|ha
  · exact ⟨a,⟨le_rfl,h⟩,Or.inl rfl,fun _ ht => L.lower ha ht.1⟩
  rcases le_total 0 (L.rate b) with hb|hb
  · refine ⟨b,⟨h,le_rfl⟩,Or.inr (Or.inl rfl),fun t ht => ?_⟩
    exact (L.support b t).trans (add_le_of_nonpos_right
      (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ht.2) hb))
  obtain ⟨s,hs,he⟩ := intermediate_value_Icc' h L.continuous_rate.continuousOn
    (show (0:ℝ) ∈ Set.Icc _ _ from ⟨hb,ha⟩)
  exact ⟨s,hs,Or.inr (Or.inr he),fun t _ => L.stationary he t⟩

omit [Fintype V] in
/-- If the difference row is feasible, the derivative cannot stay
positive along the nonnegative multiplier ray. -/
theorem nonpositive_rate (row : L.h ≤ A.hi L.j - A.lo L.i)
    (loop : L.i = L.j → L.h ≤ 0) :
    ∃ t, 0 ≤ t ∧ L.rate t ≤ 0 := by
  by_cases same : L.i = L.j
  · exact ⟨0,le_refl _,by simpa [rate,same] using loop same⟩
  let b := fun v => (A.term (L.τ 0) (L.μ 0) v).b
  let l := -b L.i - 2*A.quad L.i * A.lo L.i
  let h := b L.j + 2*A.quad L.j * A.hi L.j
  let t := max 0 (max l h)
  have lo : l ≤ t := (le_max_left _ _).trans (le_max_right _ _)
  have hi : h ≤ t := (le_max_right _ _).trans (le_max_right _ _)
  have left : L.raw L.i t ≤ A.lo L.i := by
    simp only [raw,Ne.symm same,↓reduceIte]
    apply (div_le_iff₀ (mul_pos two_pos (A.positive L.i))).mpr
    unfold l b at lo
    linarith only [lo]
  have right : A.hi L.j ≤ L.raw L.j t := by
    simp only [raw,same,↓reduceIte]
    apply (le_div_iff₀ (mul_pos two_pos (A.positive L.j))).mpr
    unfold h b at hi
    linarith only [hi]
  refine ⟨t,le_max_left _ _,?_⟩
  rw [rate,site_eq,site_eq,max_eq_left ((min_le_right _ _).trans left),
    min_eq_left right,max_eq_right (A.ordered _)]
  linarith only [row]

end Line

/-- For an admissible connection multiplier an optimum is at an endpoint
or has equal clipped endpoint coordinates. -/
theorem connection_update (τ : E → ℝ) (μ : R → ℝ) (e : E) :
    let L := A.connectionLine τ μ e
    ∃ s ∈ Set.Icc (-A.weight e) (A.weight e),
      (s = -A.weight e ∨ s = A.weight e ∨ L.rate s = 0) ∧
      ∀ t ∈ Set.Icc (-A.weight e) (A.weight e), L.val t ≤ L.val s :=
  (A.connectionLine τ μ e).interval_max (neg_le_self (A.nonneg e))

/-- Feasibility of the axis guarantees an attained optimum for each
difference multiplier on its entire unbounded domain. -/
theorem difference_update (τ : E → ℝ) (μ : R → ℝ) (r : R) {p : V → ℝ}
    (feas : A.feasible p) :
    let L := A.differenceLine τ μ r
    ∃ s, 0 ≤ s ∧ (s = 0 ∨ L.rate s = 0) ∧ ∀ t, 0 ≤ t → L.val t ≤ L.val s := by
  let L := A.differenceLine τ μ r
  have row : L.h ≤ A.hi L.j - A.lo L.i :=
    (feas.2 r).trans (sub_le_sub (feas.1 _).2 (feas.1 _).1)
  have loop (h : L.i = L.j) : L.h ≤ 0 := by
    have hh : L.h ≤ p L.j - p L.i := feas.2 r
    simpa [h] using hh
  obtain ⟨t,ht,hn⟩ := L.nonpositive_rate row loop
  rcases le_total (L.rate 0) 0 with h|h
  · exact ⟨0,le_rfl,Or.inl rfl,fun _ h' => L.lower h h'⟩
  obtain ⟨s,hs,he⟩ := intermediate_value_Icc' ht L.continuous_rate.continuousOn
    (show (0:ℝ) ∈ Set.Icc _ _ from ⟨hn,h⟩)
  exact ⟨s,hs.1,Or.inr he,fun _ _ => L.stationary he _⟩

end Axis
end Minlp.RectangleLayout
