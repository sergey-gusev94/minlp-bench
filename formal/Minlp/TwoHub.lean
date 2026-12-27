module

public import Mathlib.Data.Fintype.Prod
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.Data.Finset.Max
public import Mathlib.Analysis.Convex.Function
public import Mathlib.LinearAlgebra.BilinearMap
public import Mathlib.Algebra.Module.Pi
public import Mathlib.Algebra.Module.LinearMap.Basic
public import Mathlib.Tactic.Module
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Topology.Order.IntermediateValue
public import Mathlib.Topology.Order.Compact
public import Mathlib.Topology.Algebra.Ring.Real
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Two-hub marginal submodularity

See `report/theory/two-hub-indicator-submodularity/method.tex`. We compare
two box minimizers directly. A decrease of either response forces the
unconstrained minimizer into the strict interior at an intermediate input.
The Schur sign gives a second way to control the same response difference.
-/

noncomputable section
open Set
namespace Minlp.TwoHub

structure Hub where
  a : ℝ
  b : ℝ
  c : ℝ
  u : ℝ
  v : ℝ
  ha : 0 < a
  hb : 0 < b
  hc : 0 < c
  det : 0 < a*c-b^2
  hu : 0 ≤ u
  hv : 0 ≤ v

namespace Hub

def obj (H : Hub) (d e x y : ℝ) :=
  H.a*x^2 + 2*H.b*x*y + H.c*y^2 - 2*d*x - 2*e*y

structure Best (H : Hub) (d e x y : ℝ) : Prop where
  hx : x ∈ Icc 0 H.u
  hy : y ∈ Icc 0 H.v
  least : ∀ z ∈ Icc 0 H.u, ∀ w ∈ Icc 0 H.v, H.obj d e x y ≤ H.obj d e z w

theorem exists_best (H : Hub) (d e : ℝ) : ∃ z : ℝ × ℝ, H.Best d e z.1 z.2 := by
  have hc : Continuous (fun z : ℝ × ℝ => H.obj d e z.1 z.2) := by
    unfold obj
    fun_prop
  obtain ⟨z,⟨hx,hy⟩,hm⟩ := (isCompact_Icc.prod isCompact_Icc).exists_isMinOn
    ⟨((0,0) : ℝ × ℝ),⟨le_rfl,H.hu⟩,⟨le_rfl,H.hv⟩⟩ hc.continuousOn
  exact ⟨z,hx,hy,fun x h y k => isMinOn_iff.mp hm (x,y) ⟨h,k⟩⟩

def opt (H : Hub) (d e : ℝ) := (H.exists_best d e).choose

def value (H : Hub) (d e : ℝ) :=
  H.obj d e (H.opt d e).1 (H.opt d e).2

theorem optimum (H : Hub) (d e : ℝ) :
    H.Best d e (H.opt d e).1 (H.opt d e).2 := (H.exists_best d e).choose_spec

private theorem sign {a g l : ℝ} (ha : 0 < a) (hl : 0 < l)
    (h : ∀ t : ℝ, 0 < t → t ≤ l → 0 ≤ a*t^2 + 2*g*t) : 0 ≤ g := by
  by_contra! hg
  let t := min l (-g / a)
  have ht : 0 < t := lt_min hl (div_pos (neg_pos.mpr hg) ha)
  have hta : t*a ≤ -g := (le_div_iff₀ ha).mp (min_le_right ..)
  nlinarith only [h t ht (min_le_left ..), mul_le_mul_of_nonneg_right hta ht.le,
    mul_neg_of_neg_of_pos hg ht]

variable {H : Hub} {d e x y d' e' x' y' : ℝ}

private theorem first_down (h : H.Best d e x y) (hx : 0 < x) :
    H.a*x + H.b*y ≤ d := by
  apply sub_nonneg.mp
  refine sign H.ha hx ?_
  intro t ht htx
  have h' := h.least (x-t) ⟨sub_nonneg.mpr htx, (sub_le_self _ ht.le).trans h.hx.2⟩ y h.hy
  unfold obj at h'
  linarith only [h']

private theorem first_up (h : H.Best d e x y) (hx : x < H.u) :
    d ≤ H.a*x + H.b*y := by
  apply sub_nonneg.mp
  refine sign H.ha (sub_pos.mpr hx) ?_
  intro t ht htx
  have h' := h.least (x+t) ⟨add_nonneg h.hx.1 ht.le, by linarith⟩ y h.hy
  unfold obj at h'
  linarith only [h']

def swap (H : Hub) : Hub :=
  ⟨H.c,H.b,H.a,H.v,H.u,H.hc,H.hb,H.ha,by rw [mul_comm]; exact H.det,H.hv,H.hu⟩

theorem Best.flip (h : H.Best d e x y) : H.swap.Best e d y x := by
  refine ⟨h.hy,h.hx,?_⟩
  intro z hz w hw
  have h' := h.least w hw z hz
  simp only [obj,swap] at h' ⊢
  linarith only [h']

/-- The strict interior is reached by the unconstrained response somewhere
on the segment between the two inputs. We use the stationarity equations
instead of dividing by the determinant. -/
def Visits (H : Hub) (d e d' e' : ℝ) : Prop :=
  ∃ t ∈ Icc (0 : ℝ) 1, ∃ X ∈ Ioo 0 H.u, ∃ Y ∈ Ioo 0 H.v,
    H.a*X + H.b*Y = d + t*(d'-d) ∧ H.b*X + H.c*Y = e + t*(e'-e)

private theorem opposite (h : H.Best d e x y) (h' : H.Best d' e' x' y')
    (hd : d ≤ d') (drop : x' < x) : y < y' := by
  have hx := first_down h (h'.hx.1.trans_lt drop)
  have hx' := first_up h' (drop.trans_le h.hx.2)
  exact lt_of_mul_lt_mul_left (a := H.b)
    (by linarith only [hx,hx',hd,mul_lt_mul_of_pos_left drop H.ha]) H.hb.le

theorem drop_visits (h : H.Best d e x y) (h' : H.Best d' e' x' y')
    (hd : d ≤ d') (drop : x' < x) : H.Visits d e d' e' := by
  have rise := opposite h h' hd drop
  have hx := first_down h (h'.hx.1.trans_lt drop)
  have hx' := first_up h' (drop.trans_le h.hx.2)
  have hy : e ≤ H.c*y + H.b*x := first_up h.flip (rise.trans_le h'.hy.2)
  have hy' : H.c*y' + H.b*x' ≤ e' := first_down h'.flip (h.hy.1.trans_lt rise)
  let X := (x+x')/2
  have lo : x' < X := by unfold X; linarith
  have hi : X < x := by unfold X; linarith
  let F := fun t : ℝ => H.c*(d+t*(d'-d)) - H.b*(e+t*(e'-e))
  have h0 : (H.a*H.c-H.b^2)*X ≤ F 0 := by
    unfold F
    linarith only [mul_le_mul_of_nonneg_left hx H.hc.le, mul_le_mul_of_nonneg_left hy H.hb.le,
      mul_lt_mul_of_pos_left hi H.det]
  have h1 : F 1 ≤ (H.a*H.c-H.b^2)*X := by
    unfold F
    linarith only [mul_le_mul_of_nonneg_left hx' H.hc.le,
      mul_le_mul_of_nonneg_left hy' H.hb.le, mul_lt_mul_of_pos_left lo H.det]
  have cont : Continuous F := by unfold F; fun_prop
  obtain ⟨t,ht,he⟩ := intermediate_value_Icc' zero_le_one cont.continuousOn ⟨h1,h0⟩
  let Y := (d+t*(d'-d)-H.a*X)/H.b
  have hY : Y * H.b = d+t*(d'-d)-H.a*X := div_mul_cancel₀ _ H.hb.ne'
  have hY₁ : y < Y := by
    apply lt_of_mul_lt_mul_right _ H.hb.le
    linarith only [hY,hx,mul_lt_mul_of_pos_left hi H.ha,mul_nonneg ht.1 (sub_nonneg.mpr hd)]
  have hY₂ : Y < y' := by
    apply lt_of_mul_lt_mul_right _ H.hb.le
    linarith only [hY,hx',mul_lt_mul_of_pos_left lo H.ha,
      mul_le_mul_of_nonneg_right ht.2 (sub_nonneg.mpr hd)]
  refine ⟨t,ht,X,⟨h'.hx.1.trans_lt lo,hi.trans_le h.hx.2⟩,
    Y,⟨h.hy.1.trans_lt hY₁,hY₂.trans_le h'.hy.2⟩,by linarith only [hY],?_⟩
  apply mul_left_cancel₀ H.hb.ne'
  unfold F at he
  linarith only [he,congrArg (H.c * ·) hY]

/-- Clearing the positive determinant in the Schur sign test. Here p,q
and r,s are the two nonnegative drive increments and k the uneliminated
mixed coefficient. -/
def Schur (H : Hub) (p q r s k : ℝ) : Prop :=
  k*(H.a*H.c-H.b^2) ≤ p*(H.c*r-H.b*s) + q*(H.a*s-H.b*r)

variable {p q r s k : ℝ}

private theorem response_drop (h : H.Best d e x y) (h' : H.Best d' e' x' y')
    (hq : 0 ≤ q) (hd : d ≤ d') (hk : k ≤ 0)
    (test : H.Schur p q (d'-d) (e'-e) k ∨ ¬H.Visits d e d' e')
    (drop : x' < x) : k ≤ p*(x'-x)+q*(y'-y) := by
  have ok := test.resolve_right (not_not.mpr (drop_visits h h' hd drop))
  unfold Schur at ok
  have rise := opposite h h' hd drop
  have hx := first_down h (h'.hx.1.trans_lt drop)
  have hx' := first_up h' (drop.trans_le h.hx.2)
  have hy : e ≤ H.c*y + H.b*x := first_up h.flip (rise.trans_le h'.hy.2)
  have hy' : H.c*y' + H.b*x' ≤ e' := first_down h'.flip (h.hy.1.trans_lt rise)
  have a1 : d'-d ≤ H.a*(x'-x)+H.b*(y'-y) := by linarith only [hx,hx']
  have a2 : H.b*(x'-x)+H.c*(y'-y) ≤ e'-e := by linarith only [hy,hy']
  apply le_of_mul_le_mul_left _ H.hb
  by_cases sign : p*H.b ≤ q*H.a
  · linarith only [mul_le_mul_of_nonneg_left a1 hq, mul_nonneg hq (sub_nonneg.mpr hd),
      mul_le_mul_of_nonpos_right sign (sub_nonpos.mpr drop.le),
      mul_nonpos_of_nonneg_of_nonpos H.hb.le hk]
  · have low : H.c*(d'-d)-H.b*(e'-e) ≤ (H.a*H.c-H.b^2)*(x'-x) := by
      linarith only [mul_le_mul_of_nonneg_left a1 H.hc.le,mul_le_mul_of_nonneg_left a2 H.hb.le]
    apply le_of_mul_le_mul_left _ H.det
    linarith only [mul_le_mul_of_nonneg_left ok H.hb.le,
      mul_le_mul_of_nonneg_left low (sub_nonneg.mpr (le_of_not_ge sign)),
      mul_le_mul_of_nonneg_left a1 (mul_nonneg hq H.det.le)]

/-- A finite-difference comparison. No differentiability of the box response
is required and the inactive hub may have zero width. -/
theorem response (h : H.Best d e x y) (h' : H.Best d' e' x' y')
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hd : d ≤ d') (he : e ≤ e') (hk : k ≤ 0)
    (test : H.Schur p q (d'-d) (e'-e) k ∨ ¬H.Visits d e d' e') :
    k ≤ p*(x'-x)+q*(y'-y) := by
  rcases lt_or_ge x' x with drop|hx
  · exact response_drop h h' hq hd hk test drop
  rcases lt_or_ge y' y with drop|hy
  · have alt : H.swap.Schur q p (e'-e) (d'-d) k ∨ ¬H.swap.Visits e d e' d' := by
      rcases test with ht|miss
      · left
        simp only [Schur,swap] at ht ⊢
        linarith only [ht]
      · right
        rintro ⟨t,ht,Y,hY,X,hX,h₁,h₂⟩
        refine miss ⟨t,ht,X,hX,Y,hY,?_,?_⟩ <;>
          simp only [swap] at h₁ h₂ <;> linarith only [h₁,h₂]
    rw [add_comm]
    exact response_drop h.flip h'.flip hp he hk alt drop
  exact hk.trans (add_nonneg (mul_nonneg hp (sub_nonneg.mpr hx))
    (mul_nonneg hq (sub_nonneg.mpr hy)))

private theorem step (H : Hub) (p q d e r s k t t' n : ℝ)
    (hn : 0 < n) (dt : n*(t'-t) = 1) :
    let A := fun t => H.value (d+t*p) (e+t*q)
    let B := fun t => H.value (d+t*p+r) (e+t*q+s)
    let w := fun t => p*(H.opt (d+t*p) (e+t*q)).1 + q*(H.opt (d+t*p) (e+t*q)).2
    let y := H.opt (d+t*p+r) (e+t*q+s)
    k ≤ p*y.1+q*y.2-w t →
    n*((A t-B t)-(A t'-B t')) ≤ 2*(w t'-w t-k) := by
  intro A B w y cmp
  let x := H.opt (d+t'*p) (e+t'*q)
  have hx : H.Best (d+t'*p) (e+t'*q) x.1 x.2 := H.optimum _ _
  have hy : H.Best (d+t*p+r) (e+t*q+s) y.1 y.2 := H.optimum _ _
  have h₁ : A t ≤ H.obj (d+t*p) (e+t*q) x.1 x.2 :=
    (H.optimum _ _).least _ hx.hx _ hx.hy
  have h₂ : B t' ≤ H.obj (d+t'*p+r) (e+t'*q+s) y.1 y.2 :=
    (H.optimum _ _).least _ hy.hx _ hy.hy
  have a : A t - A t' ≤ 2*(t'-t)*w t' := by
    change A t - H.obj (d+t'*p) (e+t'*q) x.1 x.2 ≤ 2*(t'-t)*(p*x.1+q*x.2)
    unfold obj at h₁ ⊢
    linarith only [h₁]
  have b : B t' - B t ≤ -2*(t'-t)*(p*y.1+q*y.2) := by
    change B t' - H.obj (d+t*p+r) (e+t*q+s) y.1 y.2 ≤ _
    unfold obj at h₂ ⊢
    linarith only [h₂]
  linarith only [mul_le_mul_of_nonneg_left a hn.le, mul_le_mul_of_nonneg_left b hn.le, cmp,
    congrArg (· * w t') dt, congrArg (· * (p*y.1+q*y.2)) dt]

/-- Rectangle test. The two retained nonnegative, disjoint directions
produce hub drive increments (p,q), (r,s), and mixed quadratic term 2k.
The bound is the lattice inequality after cancelling the two pure terms. -/
theorem rectangle (H : Hub) (d e : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (hk : k ≤ 0)
    (test : H.Schur p q r s k ∨ ∀ t ∈ Icc (0:ℝ) 1,
      ¬ H.Visits (d+t*p) (e+t*q) (d+t*p+r) (e+t*q+s)) :
    H.value d e + H.value (d+p+r) (e+q+s) + 2*k ≤
      H.value (d+p) (e+q) + H.value (d+r) (e+s) := by
  let A := fun t => H.value (d+t*p) (e+t*q)
  let B := fun t => H.value (d+t*p+r) (e+t*q+s)
  let w := fun t => p*(H.opt (d+t*p) (e+t*q)).1 + q*(H.opt (d+t*p) (e+t*q)).2
  suffices bound : A 0 - B 0 - (A 1 - B 1) + 2*k ≤ 0 by
    simp only [A,B,zero_mul,one_mul,add_zero] at bound
    linarith only [bound]
  by_contra! bad
  let gap := A 0 - B 0 - (A 1 - B 1) + 2*k
  obtain ⟨n, hn⟩ := exists_nat_gt (max (2*(w 1-w 0)/gap) 0)
  have npos : (0:ℝ) < n := (le_max_right ..).trans_lt hn
  have big := (div_lt_iff₀ bad).mp ((le_max_left ..).trans_lt hn)
  have telescope (i : ℕ) (hi : i ≤ n) :
      (n:ℝ)*((A 0-B 0)-(A (i/n)-B (i/n))) ≤ 2*(w (i/n)-w 0-i*k) := by
    induction i with
    | zero => simp
    | succ i ih =>
      have le := Nat.le_of_succ_le hi
      let t := (i:ℝ)/n
      let y := H.opt (d+t*p+r) (e+t*q+s)
      have stepTest : H.Schur p q (d+t*p+r-(d+t*p)) (e+t*q+s-(e+t*q)) k ∨
          ¬ H.Visits (d+t*p) (e+t*q) (d+t*p+r) (e+t*q+s) := by
        rcases test with ok|miss
        · left
          simpa only [add_sub_cancel_left] using ok
        · right
          apply miss
          exact ⟨div_nonneg (Nat.cast_nonneg i) npos.le,
            (div_le_one npos).mpr (Nat.cast_le.mpr le)⟩
      have cmp : k ≤ p*y.1+q*y.2-w t := by
        have h := response (H.optimum (d+t*p) (e+t*q))
          (H.optimum (d+t*p+r) (e+t*q+s)) hp hq
          (le_add_of_nonneg_right hr) (le_add_of_nonneg_right hs) hk stepTest
        unfold y w
        linarith only [h]
      have stepBound := H.step p q d e r s k t (((i+1 : ℕ) : ℝ)/n) n npos
        (by unfold t; push_cast; field_simp; ring) cmp
      dsimp only [A,B,w,t] at stepBound ih ⊢
      push_cast at stepBound ⊢
      linarith only [stepBound,ih le]
  have total := telescope n le_rfl
  rw [div_self npos.ne'] at total
  linarith only [total,big]


open Filter
open scoped Topology

def freeX (H : Hub) (d e : ℝ) := (H.c*d-H.b*e)/(H.a*H.c-H.b^2)
def freeY (H : Hub) (d e : ℝ) := (H.a*e-H.b*d)/(H.a*H.c-H.b^2)

def Interior (H : Hub) (d e : ℝ) :=
  H.freeX d e ∈ Ioo 0 H.u ∧ H.freeY d e ∈ Ioo 0 H.v

private theorem interior_of_eq (hx : x ∈ Ioo 0 H.u) (hy : y ∈ Ioo 0 H.v)
    (he₁ : H.a*x + H.b*y = d) (he₂ : H.b*x + H.c*y = e) : H.Interior d e := by
  have X : H.freeX d e = x := by
    apply (div_eq_iff H.det.ne').mpr
    rw [← he₁,← he₂]
    ring
  have Y : H.freeY d e = y := by
    apply (div_eq_iff H.det.ne').mpr
    rw [← he₁,← he₂]
    ring
  unfold Interior
  exact ⟨X.symm ▸ hx,Y.symm ▸ hy⟩

/-- Strict feasibility gives the unconstrained value. -/
theorem free_value (h : H.Interior d e) :
    (H.a*H.c-H.b^2) * H.value d e = -(H.c*d^2-2*H.b*d*e+H.a*e^2) := by
  let X := H.freeX d e
  let Y := H.freeY d e
  have xx : X * (H.a*H.c-H.b^2) = H.c*d-H.b*e := div_mul_cancel₀ _ H.det.ne'
  have yy : Y * (H.a*H.c-H.b^2) = H.a*e-H.b*d := div_mul_cancel₀ _ H.det.ne'
  have h₁ : H.a*X + H.b*Y = d := by
    apply mul_right_cancel₀ H.det.ne'
    linarith only [congrArg (H.a * ·) xx,congrArg (H.b * ·) yy]
  have h₂ : H.b*X + H.c*Y = e := by
    apply mul_right_cancel₀ H.det.ne'
    linarith only [congrArg (H.b * ·) xx,congrArg (H.c * ·) yy]
  have glob (x y : ℝ) : H.obj d e X Y ≤ H.obj d e x y := by
    apply le_of_mul_le_mul_left _ H.ha
    unfold obj
    rw [← h₁,← h₂]
    linarith only [sq_nonneg (H.a*(x-X) + H.b*(y-Y)),mul_nonneg H.det.le (sq_nonneg (y-Y))]
  have eq : H.value d e = H.obj d e X Y :=
    le_antisymm ((H.optimum d e).least X (Ioo_subset_Icc_self h.1) Y (Ioo_subset_Icc_self h.2))
      (glob _ _)
  rw [eq, obj, ← h₁,← h₂]
  ring

/-- Two independent retained directions in a unit square. Pure terms in
one coordinate cancel out of every rectangle inequality. -/
def driving (d p r x y : ℝ) := d + x*p + y*r

def Reaches (H : Hub) (d e p q r s : ℝ) : Prop :=
  ∃ x ∈ Icc (0:ℝ) 1, ∃ y ∈ Icc (0:ℝ) 1,
    H.Interior (driving d p r x y) (driving e q s x y)

def Diminishing (H : Hub) (d e p q r s k : ℝ) : Prop :=
  ∀ i j l m : ℝ, 0 ≤ i → 0 ≤ j → 0 ≤ l → 0 ≤ m → i+l ≤ 1 → j+m ≤ 1 →
    let g := fun x y => H.value (driving d p r x y) (driving e q s x y)
    g i j + g (i+l) (j+m) + 2*k*l*m ≤ g (i+l) j + g i (j+m)

private theorem inside_near (d e p q r s i j a b : ℝ)
    (h : H.Interior (driving d p r i j) (driving e q s i j)) :
    ∀ᶠ t : ℝ in 𝓝 0,
      H.Interior (driving d p r ((1-t)*i+t*a) ((1-t)*j+t*b))
        (driving e q s ((1-t)*i+t*a) ((1-t)*j+t*b)) := by
  let D := fun t => driving d p r ((1-t)*i+t*a) ((1-t)*j+t*b)
  let E := fun t => driving e q s ((1-t)*i+t*a) ((1-t)*j+t*b)
  have X : Continuous fun t => H.freeX (D t) (E t) := by
    unfold D E driving freeX
    fun_prop
  have Y : Continuous fun t => H.freeY (D t) (E t) := by
    unfold D E driving freeY
    fun_prop
  have h0 : H.Interior (D 0) (E 0) := by simpa [D,E] using h
  exact ((X.tendsto 0).eventually (isOpen_Ioo.eventually_mem h0.1)).and
    ((Y.tendsto 0).eventually (isOpen_Ioo.eventually_mem h0.2))

theorem necessary (sub : H.Diminishing d e p q r s k) (reach : H.Reaches d e p q r s) :
    H.Schur p q r s k := by
  obtain ⟨i,hi,j,hj,hit⟩ := reach
  have near := inside_near d e p q r s i j (H := H)
  have small : ∀ᶠ t : ℝ in 𝓝[>] 0, t < 1 :=
    (gt_mem_nhds (show (0:ℝ) < 1 by norm_num) : ∀ᶠ t : ℝ in 𝓝 0, t < 1).filter_mono
      nhdsWithin_le_nhds
  have pos : ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t := self_mem_nhdsWithin
  have corners := ((near 0 0 hit).and ((near 1 0 hit).and ((near 0 1 hit).and
    (near 1 1 hit)))).filter_mono (nhdsWithin_le_nhds (s := Ioi 0))
  obtain ⟨t,⟨hpos,hsmall⟩,h00,h10,h01,h11⟩ := ((pos.and small).and corners).exists
  simp only [mul_zero, add_zero, mul_one] at h00 h10 h01 h11
  have hmul := mul_le_mul_of_nonneg_left
    (sub ((1-t)*i) ((1-t)*j) t t (mul_nonneg (sub_nonneg.mpr hsmall.le) hi.1)
      (mul_nonneg (sub_nonneg.mpr hsmall.le) hj.1) hpos.le hpos.le
      (by nlinarith [hi.2]) (by nlinarith [hj.2])) H.det.le
  dsimp only at hmul
  simp only [mul_add,free_value h00,free_value h10,free_value h01,free_value h11] at hmul
  unfold Schur
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hpos)
  unfold driving at hmul
  linarith only [hmul]

theorem sufficient (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s) (hk : k ≤ 0)
    (ok : H.Schur p q r s k ∨ ¬H.Reaches d e p q r s) :
    H.Diminishing d e p q r s k := by
  intro i j l m hi hj hl hm hil hjm g
  let D := driving d p r i j
  let E := driving e q s i j
  have test : H.Schur (l*p) (l*q) (m*r) (m*s) (k*l*m) ∨
      ∀ t ∈ Icc (0:ℝ) 1, ¬H.Visits (D+t*(l*p)) (E+t*(l*q))
        (D+t*(l*p)+m*r) (E+t*(l*q)+m*s) := by
    rcases ok with sch|miss
    · left
      unfold Schur at sch ⊢
      linarith only [mul_le_mul_of_nonneg_right sch (mul_nonneg hl hm)]
    · right
      rintro t ht ⟨z,hz,X,hX,Y,hY,h₁,h₂⟩
      apply miss
      refine ⟨i+t*l,⟨add_nonneg hi (mul_nonneg ht.1 hl),?_⟩,
        j+z*m,⟨add_nonneg hj (mul_nonneg hz.1 hm),?_⟩,interior_of_eq hX hY ?_ ?_⟩
      · linarith only [hil,mul_le_mul_of_nonneg_right ht.2 hl]
      · linarith only [hjm,mul_le_mul_of_nonneg_right hz.2 hm]
      · unfold D driving at h₁
        rw [h₁]
        unfold driving
        ring
      · unfold E driving at h₂
        rw [h₂]
        unfold driving
        ring
  have rr := H.rectangle D E (mul_nonneg hl hp) (mul_nonneg hl hq)
    (mul_nonneg hm hr) (mul_nonneg hm hs)
    (mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg hk hl) hm) test
  unfold g driving
  unfold D E driving at rr
  convert! rr using 1 <;> ring_nf

/-- Exact iff for the family of all subrectangles of any fixed two-direction
slice. Applies also to slices of a higher dimensional retained box. -/
theorem test_iff (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s) (hk : k ≤ 0) :
    H.Diminishing d e p q r s k ↔ H.Schur p q r s k ∨ ¬ H.Reaches d e p q r s :=
  ⟨fun h => or_iff_not_imp_right.mpr (fun hr => necessary h (not_not.mp hr)),
    sufficient hp hq hr hs hk⟩

end Hub

open Filter
open scoped Topology

variable {ι : Type*}
abbrev Vec (ι : Type*) := ι → ℝ

/-- Directions with no common positive coordinate. -/
structure Separate (u v : Vec ι) : Prop where
  left : 0 ≤ u
  right : 0 ≤ v
  apart : ∀ i, u i = 0 ∨ v i = 0

/-- The two nonnegative rows of V are P and Q. We express the sign of
the off-diagonal entries of R on nonnegative vectors with disjoint supports. -/
structure Problem (ι : Type*) where
  hub : Hub
  cap : Vec ι
  d : ℝ
  e : ℝ
  P : Vec ι →ₗ[ℝ] ℝ
  Q : Vec ι →ₗ[ℝ] ℝ
  posP : ∀ u, 0 ≤ u → 0 ≤ P u
  posQ : ∀ u, 0 ≤ u → 0 ≤ Q u
  R : Vec ι →ₗ[ℝ] Vec ι →ₗ[ℝ] ℝ
  sym : ∀ x y, R x y = R y x
  off : ∀ x y, Separate x y → R x y ≤ 0
  b : Vec ι →ₗ[ℝ] ℝ

namespace Problem
variable (m : Problem ι)
def reduced (x : Vec ι) := m.R x x - 2*m.b x
def marginal (x : Vec ι) := m.reduced x + m.hub.value (m.d+m.P x) (m.e+m.Q x)

def Submodular : Prop :=
  ∀ x ∈ Icc 0 m.cap, ∀ y ∈ Icc 0 m.cap,
    m.marginal (x ⊓ y) + m.marginal (x ⊔ y) ≤ m.marginal x + m.marginal y

def InteriorReach : Prop :=
  ∃ x ∈ Icc 0 m.cap, m.hub.Interior (m.d+m.P x) (m.e+m.Q x)

/-- The Schur sign applies on every pair of feasible independent directions.
Direction tests include all pairs of different coordinates of positive width. -/
def Sign : Prop :=
  ∀ a b, Separate a b → a+b ≤ m.cap →
    m.hub.Schur (m.P a) (m.Q a) (m.P b) (m.Q b) (m.R a b)

private theorem mixed (w a b : Vec ι) :
    m.reduced w + m.reduced (w+a+b) =
      m.reduced (w+a)+m.reduced (w+b)+2*m.R a b := by
  simp only [reduced, map_add, LinearMap.add_apply, m.sym b a]
  ring

private def atPoint (w a b : Vec ι) (i j : ℝ) := w+i • a+j • b

private theorem inBox {w a b : Vec ι} (hw : 0 ≤ w) (sep : Separate a b)
    (box : w+a+b ≤ m.cap) {i j : ℝ} (hi : i ∈ Icc (0:ℝ) 1) (hj : j ∈ Icc (0:ℝ) 1) :
    atPoint w a b i j ∈ Icc 0 m.cap := by
  constructor
  · intro u
    change 0 ≤ w u+i*a u+j*b u
    exact add_nonneg (add_nonneg (hw u) (mul_nonneg hi.1 (sep.left u)))
      (mul_nonneg hj.1 (sep.right u))
  · intro u
    change w u+i*a u+j*b u ≤ _
    apply le_trans _ (box u)
    change _ ≤ w u+a u+b u
    linarith only [mul_le_mul_of_nonneg_right hi.2 (sep.left u),
      mul_le_mul_of_nonneg_right hj.2 (sep.right u)]

private theorem slice {w a b : Vec ι} (hw : 0 ≤ w) (sep : Separate a b)
    (box : w+a+b ≤ m.cap) (sub : m.Submodular) :
    m.hub.Diminishing (m.d+m.P w) (m.e+m.Q w) (m.P a) (m.Q a) (m.P b) (m.Q b) (m.R a b) := by
  intro i j l n hi hj hl hn hil hjn g
  let T := atPoint w a b
  have ij : i ∈ Icc (0:ℝ) 1 := ⟨hi,by linarith⟩
  have jj : j ∈ Icc (0:ℝ) 1 := ⟨hj,by linarith⟩
  have ord := sub _ (m.inBox hw sep box ⟨add_nonneg hi hl,hil⟩ jj)
    _ (m.inBox hw sep box ij ⟨add_nonneg hj hn,hjn⟩)
  have meet : T (i+l) j ⊓ T i (j+n) = T i j := by
    ext t
    simp only [T,atPoint,Pi.inf_apply,Pi.add_apply,Pi.smul_apply,smul_eq_mul]
    rcases sep.apart t with h|h
    · simp only [h,mul_zero,add_zero]
      exact min_eq_left (by linarith only [mul_nonneg hn (sep.right t)])
    · simp only [h,mul_zero,add_zero]
      exact min_eq_right (by linarith only [mul_nonneg hl (sep.left t)])
  have join : T (i+l) j ⊔ T i (j+n) = T (i+l) (j+n) := by
    ext t
    simp only [T,atPoint,Pi.sup_apply,Pi.add_apply,Pi.smul_apply,smul_eq_mul]
    rcases sep.apart t with h|h
    · simp only [h,mul_zero,add_zero]
      exact max_eq_right (by linarith only [mul_nonneg hn (sep.right t)])
    · simp only [h,mul_zero,add_zero]
      exact max_eq_left (by linarith only [mul_nonneg hl (sep.left t)])
  rw [meet,join] at ord
  have gg (z t : ℝ) : m.marginal (T z t) = m.reduced (T z t) + g z t := by
    simp only [marginal,T,atPoint,g,Hub.driving,map_add,map_smul,smul_eq_mul,add_assoc]
  have cc := m.mixed (T i j) (l • a) (n • b)
  rw [show T i j+l • a+n • b = T (i+l) (j+n) by unfold T atPoint; module,
      show T i j+l • a = T (i+l) j by unfold T atPoint; module,
      show T i j+n • b = T i (j+n) by unfold T atPoint; module] at cc
  simp only [map_smul,LinearMap.smul_apply,smul_eq_mul] at cc
  change m.marginal (T i j) + m.marginal (T (i+l) (j+n)) ≤
    m.marginal (T (i+l) j) + m.marginal (T i (j+n)) at ord
  rw [gg,gg,gg,gg] at ord
  linarith only [cc,ord]

private theorem necessary (sub : m.Submodular) (hi : m.InteriorReach) : m.Sign := by
  obtain ⟨w,hw,hit⟩ := hi
  intro a b sep hab
  have near : ∀ᶠ t : ℝ in 𝓝 0,
      m.hub.Interior (m.d+(1-t)*m.P w) (m.e+(1-t)*m.Q w) := by
    have aux := Hub.inside_near m.d m.e (m.P w) (m.Q w) 0 0 1 0 0 0 (H := m.hub)
      (by simpa [Hub.driving] using hit)
    simpa [Hub.driving] using aux
  have small : ∀ᶠ t : ℝ in 𝓝[>] 0, t < 1 :=
    (gt_mem_nhds (show (0:ℝ) < 1 by norm_num) : ∀ᶠ t : ℝ in 𝓝 0, t < 1).filter_mono
      nhdsWithin_le_nhds
  have pos : ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t := self_mem_nhdsWithin
  obtain ⟨t,ht,lt,reach⟩ := (pos.and (small.and (near.filter_mono nhdsWithin_le_nhds))).exists
  have s0 : 0 ≤ (1-t) • w := fun i => mul_nonneg (sub_nonneg.mpr lt.le) (hw.1 i)
  have ss : Separate (t • a) (t • b) :=
    ⟨fun i => mul_nonneg ht.le (sep.left i),fun i => mul_nonneg ht.le (sep.right i),
      fun i => by rcases sep.apart i with h|h <;> simp [h]⟩
  have sb : (1-t) • w + t • a + t • b ≤ m.cap := by
    intro i
    change (1-t)*w i+t*a i+t*b i ≤ _
    have hh : a i+b i ≤ m.cap i := hab i
    have hw' : w i ≤ m.cap i := hw.2 i
    linarith only [mul_le_mul_of_nonneg_left hh ht.le,
      mul_le_mul_of_nonneg_left hw' (sub_nonneg.mpr lt.le)]
  have key := Hub.necessary (m.slice s0 ss sb sub) ⟨0,⟨le_rfl,zero_le_one⟩,
    0,⟨le_rfl,zero_le_one⟩,by simpa [Hub.driving] using reach⟩
  simp only [Hub.Schur,map_smul,LinearMap.smul_apply,smul_eq_mul] at key
  unfold Hub.Schur
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos ht)
  linarith only [key]


private theorem sufficient (ok : m.Sign ∨ ¬ m.InteriorReach) : m.Submodular := by
  intro x hx y hy
  let w := x ⊓ y
  let a := x - w
  let b := y - w
  have hw : 0 ≤ w := le_inf hx.1 hy.1
  have sep : Separate a b := by
    refine ⟨fun i => sub_nonneg.mpr (inf_le_left (a := x i) (b := y i)),
      fun i => sub_nonneg.mpr (inf_le_right (a := x i) (b := y i)),?_⟩
    intro i
    rcases le_total (x i) (y i) with h|h
    · exact Or.inl (sub_eq_zero.mpr (inf_eq_left.mpr h).symm)
    · exact Or.inr (sub_eq_zero.mpr (inf_eq_right.mpr h).symm)
  have wa : w+a = x := add_sub_cancel ..
  have wb : w+b = y := add_sub_cancel ..
  have wab : w+a+b = x ⊔ y := by
    rw [wa]
    ext i
    change x i+(y i-(x i ⊓ y i)) = x i ⊔ y i
    rcases le_total (x i) (y i) with h|h
    · rw [inf_eq_left.mpr h,sup_eq_right.mpr h]; ring
    · rw [inf_eq_right.mpr h,sup_eq_left.mpr h]; ring
  have box : w+a+b ≤ m.cap := wab ▸ sup_le hx.2 hy.2
  have alt : m.hub.Schur (m.P a) (m.Q a) (m.P b) (m.Q b) (m.R a b) ∨
      ¬m.hub.Reaches (m.d+m.P w) (m.e+m.Q w) (m.P a) (m.Q a) (m.P b) (m.Q b) := by
    rcases ok with ok|miss
    · left
      apply ok a b sep
      rw [add_assoc] at box
      exact fun i => (le_add_of_nonneg_left (hw i)).trans (box i)
    · right
      rintro ⟨i,hi,j,hj,hit⟩
      apply miss
      refine ⟨_,m.inBox hw sep box hi hj,?_⟩
      simpa only [atPoint,map_add,map_smul,smul_eq_mul,add_assoc,Hub.driving] using hit
  have h := Hub.sufficient (m.posP _ sep.left) (m.posQ _ sep.left) (m.posP _ sep.right)
    (m.posQ _ sep.right) (m.off _ _ sep) alt 0 0 1 1 le_rfl le_rfl zero_le_one
    zero_le_one (by norm_num) (by norm_num)
  change m.marginal w + m.marginal (x ⊔ y) ≤ m.marginal x + m.marginal y
  rw [← wab,← wa,← wb]
  unfold marginal
  simp only [Hub.driving,zero_add,add_zero,zero_mul,one_mul,mul_one,add_assoc] at h
  simp only [map_add,add_assoc]
  have eq := m.mixed w a b
  rw [add_assoc w a b] at eq
  linarith only [h,eq]

/-- Exact characterization of the lattice inequality on the full retained box.
A zero-width hub makes the strict interior empty. No hypothesis on signs of
the unary terms is needed, nor is convexity in the retained variables. -/
theorem submodular_iff : m.Submodular ↔ m.Sign ∨ ¬m.InteriorReach :=
  ⟨fun h => or_iff_not_imp_right.mpr (fun h' => m.necessary h (not_not.mp h')),
    m.sufficient⟩

/-- Feasibility for the indicators active on A. -/
def Admits (A : Set ι) (x : Vec ι) : Prop :=
  x ∈ Icc 0 m.cap ∧ ∀ i ∉ A, x i = 0

/-- Activation costs may include arbitrary modular charges. An active
indicator may have a zero continuous variable. -/
theorem indicator_submodular (ok : m.Sign ∨ ¬m.InteriorReach)
    (charge f : Set ι → ℝ)
    (modular : ∀ A B, charge (A ∩ B) + charge (A ∪ B) = charge A + charge B)
    (attain : ∀ A, ∃ x, m.Admits A x ∧ f A = charge A + m.marginal x)
    (lower : ∀ A x, m.Admits A x → f A ≤ charge A + m.marginal x)
    (A B : Set ι) : f (A ∩ B) + f (A ∪ B) ≤ f A + f B := by
  obtain ⟨x,⟨hx,hx'⟩,ex⟩ := attain A
  obtain ⟨y,⟨hy,hy'⟩,ey⟩ := attain B
  have meet : m.Admits (A ∩ B) (x ⊓ y) := by
    refine ⟨⟨le_inf hx.1 hy.1,inf_le_left.trans hx.2⟩,?_⟩
    intro i h
    by_cases hA : i ∈ A
    · have e := hy' i (fun hB => h ⟨hA,hB⟩)
      exact (inf_eq_right.mpr (e.le.trans (hx.1 i))).trans e
    · have e := hx' i hA
      exact (inf_eq_left.mpr (e.le.trans (hy.1 i))).trans e
  have join : m.Admits (A ∪ B) (x ⊔ y) := by
    refine ⟨⟨hx.1.trans le_sup_left,sup_le hx.2 hy.2⟩,?_⟩
    intro i h
    simp only [Pi.sup_apply,hx' i (fun ha => h (.inl ha)),hy' i (fun hb => h (.inr hb)),sup_idem]
  linarith only [m.sufficient ok x hx y hy, modular A B, lower _ _ meet, lower _ _ join, ex, ey]

/-- Nonnegativity of the full quadratic form, including its two hub coordinates. -/
def PSD : Prop := ∀ (x : Vec ι) (h k : ℝ),
  0 ≤ m.R x x + m.hub.obj (m.P x) (m.Q x) h k

/-- Partial minimization preserves convexity when the full form is PSD. -/
theorem convex (psd : m.PSD) : ConvexOn ℝ univ m.marginal := by
  refine ⟨convex_univ,?_⟩
  intro x _ y _ α β hα hβ hs
  let X := m.hub.opt (m.d+m.P x) (m.e+m.Q x)
  let Y := m.hub.opt (m.d+m.P y) (m.e+m.Q y)
  have hx : m.hub.Best (m.d+m.P x) (m.e+m.Q x) X.1 X.2 := m.hub.optimum _ _
  have hy : m.hub.Best (m.d+m.P y) (m.e+m.Q y) Y.1 Y.2 := m.hub.optimum _ _
  have blend := (m.hub.optimum (m.d+m.P (α • x + β • y)) (m.e+m.Q (α • x + β • y))).least
    _ (convex_Icc _ _ hx.hx hy.hx hα hβ hs) _ (convex_Icc _ _ hx.hy hy.hy hα hβ hs)
  unfold marginal
  apply le_trans (add_le_add_right blend _)
  change _ ≤ α * (m.reduced x + m.hub.obj (m.d+m.P x) (m.e+m.Q x) X.1 X.2) +
    β * (m.reduced y + m.hub.obj (m.d+m.P y) (m.e+m.Q y) Y.1 Y.2)
  have e := mul_nonneg (mul_nonneg hα hβ) (psd (x-y) (X.1-Y.1) (X.2-Y.2))
  simp only [reduced, Hub.obj, map_add, map_sub, map_smul, LinearMap.add_apply,
    LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, m.sym y x] at e ⊢
  rw [show β = 1-α by linarith] at e ⊢
  linarith only [e]

/-- A branch with either hub fixed automatically satisfies the test. -/
theorem fixed_hub (fixed : m.hub.u = 0 ∨ m.hub.v = 0) : m.Submodular := by
  apply m.sufficient
  right
  rintro ⟨x,_,hx,hy⟩
  rcases fixed with h|h
  · exact (hx.1.trans hx.2).ne h.symm
  · exact (hy.1.trans hy.2).ne h.symm

/-- Determinant times the Schur complement, as a bilinear form. -/
def schurForm : Vec ι →ₗ[ℝ] Vec ι →ₗ[ℝ] ℝ :=
  (m.hub.a*m.hub.c-m.hub.b^2) • m.R -
    (m.P.smulRight (m.hub.c • m.P - m.hub.b • m.Q) +
      m.Q.smulRight (m.hub.a • m.Q - m.hub.b • m.P))

private theorem schur_iff (a b : Vec ι) :
    m.hub.Schur (m.P a) (m.Q a) (m.P b) (m.Q b) (m.R a b) ↔ m.schurForm a b ≤ 0 := by
  simp only [Hub.Schur,schurForm,LinearMap.smul_apply,LinearMap.sub_apply,
    LinearMap.add_apply,LinearMap.smulRight_apply,smul_eq_mul,sub_nonpos]
  rw [mul_comm (m.R a b)]

section Coordinates
variable [Fintype ι] [DecidableEq ι]
private theorem decomp (a : Vec ι) : ∑ i, a i • (Pi.single i 1 : Vec ι) = a := by
  ext j
  simp [Finset.sum_apply,Pi.single_apply]

private theorem extend_nonpos (L : Vec ι →ₗ[ℝ] ℝ) {a : Vec ι} (ha : 0 ≤ a)
    (h : ∀ i, 0 < a i → L (Pi.single i 1) ≤ 0) : L a ≤ 0 := by
  rw [← decomp a,map_sum]
  apply Finset.sum_nonpos
  intro i _
  rw [map_smul, smul_eq_mul]
  rcases (show 0 ≤ a i from ha i).eq_or_lt with e|e
  · rw [← e,zero_mul]
  exact mul_nonpos_of_nonneg_of_nonpos e.le (h i e)

/-- On a finite box after removal of zero-width coordinates the sign test
reduces to checking each off-diagonal entry of the Schur complement. -/
theorem coordinate_test (width : ∀ i, 0 < m.cap i) : m.Submodular ↔
    (∀ i j : ι, i ≠ j → m.schurForm (Pi.single i 1) (Pi.single j 1) ≤ 0) ∨
      ¬m.InteriorReach := by
  rw [m.submodular_iff]
  refine or_congr ?_ Iff.rfl
  constructor
  · intro h i j hij
    let u : Vec ι := Pi.single i 1
    let v : Vec ι := Pi.single j 1
    have sep : Separate (m.cap i • u) (m.cap j • v) := by
      refine ⟨fun k => mul_nonneg (width i).le ?_,fun k => mul_nonneg (width j).le ?_,?_⟩
      · by_cases e : k = i <;> simp [u,e]
      · by_cases e : k = j <;> simp [v,e]
      intro k
      by_cases e : k = i
      · subst k
        right
        simp [v,hij]
      left
      simp [u,e]
    have box : m.cap i • u + m.cap j • v ≤ m.cap := by
      intro k
      by_cases e : k = i
      · subst k; simp [u,v,hij]
      by_cases f : k = j
      · subst k; simp [u,v,hij.symm]
      simpa [u,v,Pi.single_apply,e,f] using (width k).le
    have ok := (m.schur_iff _ _).mp (h _ _ sep box)
    simp only [map_smul,LinearMap.smul_apply,smul_eq_mul] at ok
    exact nonpos_of_mul_nonpos_right (nonpos_of_mul_nonpos_right ok (width j)) (width i)
  intro h a b sep _
  rw [m.schur_iff]
  apply extend_nonpos (m.schurForm.flip b) sep.left
  intro i hi
  apply extend_nonpos (m.schurForm (Pi.single i 1)) sep.right
  intro j hj
  apply h
  rintro rfl
  exact (sep.apart i).elim hi.ne' hj.ne'

end Coordinates

variable [Fintype ι]
private theorem continuous_linear (L : Vec ι →ₗ[ℝ] ℝ) : Continuous L := by
  classical
  have eq : (⇑L) = fun x => ∑ i, x i * L (Pi.single i 1) := by
    ext x
    simpa only [map_sum,map_smul,smul_eq_mul] using congrArg L (decomp x).symm
  rw [eq]
  fun_prop

private theorem continuous_quad : Continuous (fun x => m.R x x) := by
  classical
  have eq : (fun x => m.R x x) = fun x => ∑ i, x i * m.R (Pi.single i 1) x := by
    ext x
    simpa only [map_sum,map_smul,smul_eq_mul,LinearMap.flip_apply] using
      congrArg (m.R.flip x) (decomp x).symm
  rw [eq]
  exact continuous_finsetSum _ fun i _ => (continuous_apply i).mul (continuous_linear _)

/-- The value function for a branch of fixed hub indicators. -/
def branch (charge : Set ι → ℝ) (A : Set ι) :=
  charge A + sInf (m.marginal '' {x | m.Admits A x})

theorem attained (width : 0 ≤ m.cap) (charge : Set ι → ℝ) (A : Set ι) :
    ∃ x, m.Admits A x ∧ m.branch charge A = charge A + m.marginal x ∧
      ∀ y, m.Admits A y → m.marginal x ≤ m.marginal y := by
  classical
  have box : {x | m.Admits A x} = Icc 0 (A.indicator m.cap) := by
    ext x
    change (x ∈ Icc 0 m.cap ∧ ∀ i ∉ A, x i = 0) ↔ (0 ≤ x ∧ x ≤ A.indicator m.cap)
    constructor
    · rintro ⟨⟨l,u⟩,h⟩
      refine ⟨l,fun i => ?_⟩
      by_cases hi : i ∈ A
      · rw [indicator_of_mem hi]; exact u i
      rw [indicator_of_notMem hi, h i hi]
    rintro ⟨l,u⟩
    refine ⟨⟨l,fun i => (u i).trans ?_⟩,fun i hi => ?_⟩
    · by_cases h : i ∈ A
      · rw [indicator_of_mem h]
      rw [indicator_of_notMem h]
      exact width i
    exact le_antisymm ((u i).trans_eq (indicator_of_notMem hi _)) (l i)
  let K := Icc (0:ℝ) m.hub.u ×ˢ Icc (0:ℝ) m.hub.v
  let f (x : Vec ι) (z : ℝ × ℝ) := m.hub.obj (m.d+m.P x) (m.e+m.Q x) z.1 z.2
  have cf : Continuous (fun z : Vec ι × (ℝ × ℝ) => f z.1 z.2) := by
    have cP := continuous_linear m.P
    have cQ := continuous_linear m.Q
    unfold f Hub.obj
    fun_prop
  have ck : IsCompact K := isCompact_Icc.prod isCompact_Icc
  have val : m.marginal = fun x => m.reduced x + sInf (f x '' K) := by
    ext x
    obtain ⟨z,hz,e,low⟩ := ck.exists_sInf_image_eq_and_le
      ⟨(0,0),⟨le_rfl,m.hub.hu⟩,⟨le_rfl,m.hub.hv⟩⟩
      ((cf.comp (continuous_const (y := x) |>.prodMk continuous_id)).continuousOn)
    have h := m.hub.optimum (m.d+m.P x) (m.e+m.Q x)
    unfold marginal
    congr 1
    exact le_antisymm ((h.least _ hz.1 _ hz.2).trans_eq e.symm)
      (e.le.trans (low _ ⟨h.hx,h.hy⟩))
  have cm : Continuous m.marginal := by
    rw [val]
    exact (m.continuous_quad.sub (continuous_const.mul (continuous_linear m.b))).add
      (ck.continuous_sInf (f := f) cf)
  have comp : IsCompact {x | m.Admits A x} := box.symm ▸ isCompact_Icc
  obtain ⟨x,hx,e,low⟩ := comp.exists_sInf_image_eq_and_le
    ⟨0,⟨le_rfl,width⟩,fun _ _ => rfl⟩ cm.continuousOn
  exact ⟨x,hx,congrArg (charge A + ·) e,low⟩

theorem branch_submodular (width : 0 ≤ m.cap) (sub : m.Submodular)
    (charge : Set ι → ℝ)
    (modular : ∀ A B, charge (A ∩ B) + charge (A ∪ B) = charge A + charge B)
    (A B : Set ι) :
    m.branch charge (A ∩ B) + m.branch charge (A ∪ B) ≤
      m.branch charge A + m.branch charge B := by
  apply m.indicator_submodular (m.submodular_iff.mp sub) charge _ modular
  · intro C
    obtain ⟨x,hx,e,_⟩ := m.attained width charge C
    exact ⟨x,hx,e⟩
  intro C y hy
  obtain ⟨x,_,e,low⟩ := m.attained width charge C
  rw [e]
  exact add_le_add_right (low y hy) _

/-- The two indicator bits either retain a hub's width or fix it to zero. -/
def activate (δ : Bool × Bool) : Problem ι :=
  { m with hub := { m.hub with
    u := if δ.1 then m.hub.u else 0
    v := if δ.2 then m.hub.v else 0
    hu := by split; exact m.hub.hu; exact le_rfl
    hv := by split; exact m.hub.hv; exact le_rfl } }

theorem four_branches (width : 0 ≤ m.cap) (sub : m.Submodular)
    (charge : (Bool × Bool) → Set ι → ℝ)
    (modular : ∀ δ A B, charge δ (A ∩ B) + charge δ (A ∪ B) = charge δ A + charge δ B)
    (δ : Bool × Bool) (A B : Set ι) :
    let f := (m.activate δ).branch (charge δ)
    f (A ∩ B) + f (A ∪ B) ≤ f A + f B := by
  apply (m.activate δ).branch_submodular width _ _ (modular δ)
  rcases δ with ⟨a,b⟩
  cases a
  · exact fixed_hub _ (.inl rfl)
  cases b
  · exact fixed_hub _ (.inr rfl)
  exact sub

/-- Attainable objective values of the original joint quadratic problem
for given hub indicators, retaining all possible indicator subsets. -/
def values (charge : Set ι → ℝ) : Set ℝ :=
  {v | ∃ A x h k, m.Admits A x ∧ h ∈ Icc 0 m.hub.u ∧ k ∈ Icc 0 m.hub.v ∧
    v = charge A + (m.reduced x + m.hub.obj (m.d+m.P x) (m.e+m.Q x) h k)}

theorem exact_branch (width : 0 ≤ m.cap) (charge : Set ι → ℝ) {A : Set ι}
    (minimizes : ∀ B, m.branch charge A ≤ m.branch charge B) :
    IsLeast (m.values charge) (m.branch charge A) := by
  constructor
  · obtain ⟨x,hx,e,_⟩ := m.attained width charge A
    have h := m.hub.optimum (m.d+m.P x) (m.e+m.Q x)
    exact ⟨A,x,_,_,hx,h.hx,h.hy,e⟩
  rintro _ ⟨B,x,h,k,hx,hh,hk,rfl⟩
  obtain ⟨y,_,e,low⟩ := m.attained width charge B
  apply (minimizes B).trans
  rw [e]
  exact add_le_add_right ((low x hx).trans (add_le_add_right
    ((m.hub.optimum _ _).least h hh k hk) _)) _

/-- Selecting the best of the four set minima solves the joint problem.
The first conjunct records that all four values are subset minima. -/
theorem solve (width : 0 ≤ m.cap) (charge : (Bool × Bool) → Set ι → ℝ) :
    let f := fun δ => (m.activate δ).branch (charge δ)
    ∃ (opt : (Bool × Bool) → Set ι) (best : Bool × Bool),
      (∀ δ A, f δ (opt δ) ≤ f δ A) ∧
      IsLeast (⋃ δ, (m.activate δ).values (charge δ)) (f best (opt best)) := by
  classical
  intro f
  have each (δ : Bool × Bool) : ∃ A, ∀ B, f δ A ≤ f δ B := by
    obtain ⟨A,_,ha⟩ := Finset.univ.exists_min_image (f δ) Finset.univ_nonempty
    exact ⟨A,fun B => ha B (Finset.mem_univ _)⟩
  choose opt ho using each
  obtain ⟨best,_,hb⟩ := Finset.univ.exists_min_image (fun δ => f δ (opt δ)) Finset.univ_nonempty
  have branchMin (δ : Bool × Bool) := (m.activate δ).exact_branch width (charge δ) (ho δ)
  refine ⟨opt,best,ho,mem_iUnion.mpr ⟨best,(branchMin best).1⟩,?_⟩
  intro v hv
  obtain ⟨δ,hv⟩ := mem_iUnion.mp hv
  exact (hb δ (Finset.mem_univ _)).trans ((branchMin δ).2 hv)

end Problem
end Minlp.TwoHub
