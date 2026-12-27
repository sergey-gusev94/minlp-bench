module

public import Minlp.OneCore
public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Algebra.Bilinear

@[expose] public section

/-!
# The shared Shor/RLT value for one core

The proof orders leaves by their means, adding the least mean of a prefix
last. It keeps one affine form for the clipped scalar minimizers. The shared
positive semidefinite constraint controls its square. An order between leaf
means suffices for precedence rows, since an unordered prefix can have only
zero weight in the threshold decomposition.
-/

noncomputable section
namespace Minlp.OneCore
open Finset

variable {I E : Type*} [AddCommGroup E] [Module ℝ E]

/-- The four box inequalities for a product. -/
def Rlt (x y z : ℝ) : Prop := 0 ≤ z ∧ x + y - 1 ≤ z ∧ z ≤ x ∧ z ≤ y

/-- The shared moment matrix is a bilinear form on affine expressions.
The constant, core and leaf expressions are denoted by c, x and z. -/
structure Lift (I E : Type*) [AddCommGroup E] [Module ℝ E] where
  B : E →ₗ[ℝ] E →ₗ[ℝ] ℝ
  c : E
  x : E
  z : I → E
  symm : ∀ u v, B u v = B v u
  psd : ∀ u, 0 ≤ B u u
  norm : B c c = 1
  core : B x c ∈ Set.Icc (0 : ℝ) 1
  cap : B x x ≤ B x c
  leaves : ∀ i, B c (z i) ∈ Set.Icc (0 : ℝ) 1
  mixed : ∀ i, Rlt (B x c) (B c (z i)) (B x (z i))
  pairs : ∀ i j, Rlt (B c (z i)) (B c (z j)) (B (z i) (z j))

namespace Lift
variable (P : Lift I E)

def mean (i : I) := P.B P.c (P.z i)
def product (i : I) := P.B P.x (P.z i)

def Ordered (m : Model I ℝ) : Prop := ∀ i j, m.prec i j → P.mean i ≤ P.mean j

def flip : Lift I E where
  B := P.B
  c := P.c
  x := P.c - P.x
  z := P.z
  symm := P.symm
  psd := P.psd
  norm := P.norm
  core := by
    rw [map_sub, LinearMap.sub_apply, P.norm]
    exact ⟨sub_nonneg.mpr P.core.2, sub_le_self _ P.core.1⟩
  cap := by
    simp only [map_sub, LinearMap.sub_apply, P.symm P.c P.x]
    linarith only [P.cap]
  leaves := P.leaves
  mixed i := by
    obtain ⟨a,b,d,e⟩ := P.mixed i
    simp only [Rlt, map_sub, LinearMap.sub_apply, P.norm]
    constructor
    · exact sub_nonneg.mpr e
    exact ⟨by linarith, by linarith, by linarith⟩
  pairs := P.pairs

private theorem product_box {x y : ℝ} (hx : x ∈ Set.Icc (0 : ℝ) 1)
    (hy : y ∈ Set.Icc (0 : ℝ) 1) : Rlt x y (x*y) :=
  ⟨mul_nonneg hx.1 hy.1, by linarith only [mul_nonneg (sub_nonneg.mpr hx.2) (sub_nonneg.mpr hy.2)],
    mul_le_of_le_one_right hx.1 hy.2, mul_le_of_le_one_left hy.1 hx.2⟩

/-- A box point gives a rank-one moment matrix. -/
def point (x : ℝ) (z : I → ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1)
    (hz : ∀ i, z i ∈ Set.Icc (0 : ℝ) 1) : Lift I ℝ where
  B := LinearMap.mul ℝ ℝ
  c := 1
  x := x
  z := z
  symm := mul_comm
  psd := mul_self_nonneg
  norm := one_mul _
  core := by change x * 1 ∈ _; rwa [mul_one]
  cap := by change x * x ≤ x * 1; rw [mul_one]; exact mul_le_of_le_one_right hx.1 hx.2
  leaves i := by change 1 * z i ∈ _; rw [one_mul]; exact hz i
  mixed i := by
    change Rlt (x * 1) (1 * z i) (x * z i)
    rw [mul_one, one_mul]
    exact product_box hx (hz i)
  pairs i j := by
    change Rlt (1 * z i) (1 * z j) (z i * z j)
    rw [one_mul, one_mul]
    exact product_box (hz i) (hz j)

end Lift

/-! ## A clipped scalar minimizer and its two endpoint derivatives -/

private def clip (r b : ℝ) :=
  if r = 0 then (if 0 ≤ b then (0 : ℝ) else 1)
  else min 1 (max 0 (-b / (2*r)))

private def up (b : ℝ) := max b 0
private def down (r b : ℝ) := max (-(2*r + b)) 0
private def optimum (r b c : ℝ) := (r * clip r b + b) * clip r b + c

private theorem clip_mono {r b d : ℝ} (hr : 0 ≤ r) (h : d ≤ b) :
    clip r b ≤ clip r d := by
  by_cases hz : r = 0
  · simp only [clip, hz, ↓reduceIte]
    split <;> split <;> linarith
  simp only [clip, ite_eq_right hz]
  exact min_le_min le_rfl (max_le_max le_rfl
    (div_le_div_of_nonneg_right (neg_le_neg h) (by linarith)))

private theorem contact {r : ℝ} (hr : 0 ≤ r) (b c : ℝ) :
    clip r b ∈ Set.Icc (0 : ℝ) 1 ∧
    b = up b - down r b - 2*r*clip r b ∧
    c = optimum r b c + r * clip r b ^ 2 + down r b := by
  unfold optimum up down
  rcases hr.eq_or_lt with h|h
  · subst r
    rcases le_total 0 b with hb|hb
    · simp [clip, hb]
    · by_cases he : 0 ≤ b
      · simp [clip, le_antisymm hb he]
      simp [clip, he, max_eq_right hb, max_eq_left (neg_nonneg.mpr hb), add_assoc, add_comm]
  have h2 : 0 < 2 * r := by linarith
  simp only [clip, ite_eq_right h.ne']
  rcases le_total 0 b with hb|hb
  · rw [max_eq_left hb, max_eq_right (show -(2*r+b) ≤ 0 by linarith),
      max_eq_left (div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hb) h2.le), min_eq_right zero_le_one]
    simp
  rw [max_eq_right hb, max_eq_right (div_nonneg (neg_nonneg.mpr hb) h2.le)]
  rcases le_total (2*r+b) 0 with hd|hd
  · rw [max_eq_left (neg_nonneg.mpr hd), min_eq_left ((le_div_iff₀ h2).mpr (by linarith))]
    exact ⟨Set.right_mem_Icc.mpr zero_le_one, by ring, by ring⟩
  have hu : -b / (2*r) ≤ 1 := (div_le_iff₀ h2).mpr (by linarith)
  rw [max_eq_right (neg_nonpos.mpr hd), min_eq_right hu]
  have he := mul_div_cancel₀ (-b) h2.ne'
  exact ⟨⟨div_nonneg (neg_nonneg.mpr hb) h2.le, hu⟩, by linarith,
    by linarith only [congrArg (· * (-b / (2*r))) he]⟩

/-- The change of the scalar lower bound after appending one leaf of
mean y and core product w. The last hypothesis controls the square term. -/
private theorem move {r L b c d e x y w A D : ℝ} (hr : 0 ≤ r) (hd : d ≤ b)
    (hwx : w ≤ x) (hwy : w ≤ y)
    (hsq : D ≤ A - 2 * (clip r d - clip r b) * w + (clip r d ^ 2 - clip r b ^ 2) * y) :
    L + (optimum r d e - L) * y + up d * x + r * D ≤
    L + (optimum r b c - L) * y + up b * x + r * A + (e-c) * y + (d-b) * w := by
  have hp : up d ≤ up b := max_le_max hd le_rfl
  have hn : down r b ≤ down r d := max_le_max (by linarith) le_rfl
  obtain ⟨_,hb,hc⟩ := contact hr b c
  obtain ⟨_,hd',he⟩ := contact hr d e
  linarith only [mul_le_mul_of_nonneg_left hsq hr, congrArg (· * w) hb,
    congrArg (· * w) hd', congrArg (· * y) hc, congrArg (· * y) he,
    mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hwx),
    mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hwy)]

/-! ## Prefix costs -/

variable [Fintype I] [DecidableEq I]
namespace Model
variable (m : Model I ℝ) (P : Lift I E)

/-- The objective evaluated at the shared moments. -/
def relaxed :=
  m.r * P.B P.x P.x + m.v * P.B P.x P.c + m.c +
    (∑ i, ((m.a i - m.p * m.w i) * P.mean i + m.d i * P.B (P.z i) (P.z i))) +
    (∑ i, ∑ j, m.pair i j * P.B (P.z i) (P.z j)) -
    m.q * (∑ i, m.w i * P.product i)

omit [DecidableEq I] in
theorem relaxed_point {x : ℝ} {z : I → ℝ} (hx : x ∈ Set.Icc (0 : ℝ) 1)
    (hz : ∀ i, z i ∈ Set.Icc (0 : ℝ) 1) :
    m.relaxed (Lift.point x z hx hz) = m.objective x z := by
  simp only [relaxed, Lift.point, Lift.mean, Lift.product, LinearMap.mul_apply',
    objective, leaf, mul_one, one_mul, mul_sum]
  rw [add_sub_right_comm, add_sub_assoc, ← sum_sub_distrib, ← add_assoc]
  congr 2
  · ring
  exact sum_congr rfl fun i _ => by ring

private def masked (S : Finset I) (v : I → ℝ) (i : I) := bit S i * v i

/-- Prefixes use the smaller mean as the joint mass of two leaves. -/
private def estimate (S : Finset I) :=
  m.r * P.B P.x P.x + m.v * P.B P.x P.c + m.c +
    m.extension m.p (masked S P.mean) - m.q * (∑ i, m.w i * masked S P.product i)

private theorem estimate_le : m.estimate P univ ≤ m.relaxed P := by
  simp only [estimate, relaxed, extension, masked, bit, mem_univ, ↓reduceIte, one_mul]
  rw [← add_assoc]
  refine sub_le_sub ?_ le_rfl
  apply add_le_add
  · refine add_le_add le_rfl (sum_le_sum fun i _ => ?_)
    have hd := mul_le_mul_of_nonpos_left (P.pairs i i).2.2.2 (m.hd i)
    unfold Lift.mean
    linarith only [hd]
  · refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    exact mul_le_mul_of_nonpos_left (le_min (P.pairs i j).2.2.1 (P.pairs i j).2.2.2)
      (m.hp i j)

omit [Fintype I] in
private theorem mask_change {S : Finset I} {i : I} (hi : i ∉ S) (v : I → ℝ) (j : I) :
    masked (insert i S) v j - masked S v j =
      ((bit (insert i S) j : ℝ) - bit S j) * v i := by
  by_cases h : j = i
  · simp [masked, h, bit, hi]
  simp [masked, bit, h]

omit [Fintype I] in
private theorem min_change {S : Finset I} {i : I} (hi : i ∉ S)
    (h : ∀ j ∈ S, P.mean i ≤ P.mean j) (j k : I) :
    min (masked (insert i S) P.mean j) (masked (insert i S) P.mean k) -
    min (masked S P.mean j) (masked S P.mean k) =
    (min (bit (insert i S) j : ℝ) (bit (insert i S) k) -
      min (bit S j) (bit S k)) * P.mean i := by
  have edge (l : I) :
      min (masked (insert i S) P.mean i) (masked (insert i S) P.mean l) -
      min (masked S P.mean i) (masked S P.mean l) =
      (min (bit (insert i S) i : ℝ) (bit (insert i S) l) -
        min (bit S i) (bit S l)) * P.mean i := by
    by_cases he : l = i
    · simp [masked, bit, he, hi]
    by_cases hl : l ∈ S
    · simp [masked, bit, hi, hl, min_eq_left (h l hl), min_eq_left
        (show 0 ≤ P.mean l from (P.leaves l).1)]
    simp [masked, bit, hi, he, hl, min_eq_right (show 0 ≤ P.mean i from (P.leaves i).1)]
  by_cases hj : j = i
  · subst j
    exact edge k
  by_cases hk : k = i
  · subst k
    simpa only [min_comm] using edge j
  simp [masked, bit, hj, hk]

private theorem extension_change {S : Finset I} {i : I} (hi : i ∉ S)
    (h : ∀ j ∈ S, P.mean i ≤ P.mean j) :
    m.extension m.p (masked (insert i S) P.mean) - m.extension m.p (masked S P.mean) =
      (m.cost m.p (insert i S) - m.cost m.p S) * P.mean i := by
  unfold cost extension
  rw [add_sub_add_comm, add_sub_add_comm (∑ j, _ * bit (insert i S) j), add_mul]
  simp only [← sum_sub_distrib, sum_mul, ← mul_sub, mask_change hi, min_change P hi h,
    mul_assoc]

private theorem weight_change {S : Finset I} {i : I} (hi : i ∉ S) (v : I → ℝ) :
    (∑ j, m.w j * masked (insert i S) v j) - (∑ j, m.w j * masked S v j) =
      (m.weight (insert i S) - m.weight S) * v i := by
  simp only [weight, ← sum_sub_distrib, sum_mul, ← mul_sub, mask_change hi, mul_assoc]

private theorem weight_mono {S : Finset I} {i : I} :
    m.weight S ≤ m.weight (insert i S) := by
  refine sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (m.hw j)
  by_cases hj : j ∈ S
  · simp [bit, hj]
  simp only [bit, ite_eq_right hj]
  split <;> simp

private theorem estimate_change {S : Finset I} {i : I} (hi : i ∉ S)
    (h : ∀ j ∈ S, P.mean i ≤ P.mean j) :
    m.estimate P (insert i S) = m.estimate P S +
      ((m.scalar (insert i S)).c - (m.scalar S).c) * P.mean i +
      ((m.scalar (insert i S)).b - (m.scalar S).b) * P.product i := by
  simp only [estimate, scalar]
  linarith only [m.extension_change P hi h,
    congrArg (m.q * ·) (m.weight_change hi P.product)]

end Model

namespace Lift
variable (P : Lift I E)

omit [Fintype I] [DecidableEq I] in
private theorem step {A : E} {t u : ℝ} (ht : t ≤ u)
    (hA : ∀ j, P.B A (P.z j) ≤ t * P.mean j) (i : I) :
    let D := A + (u-t) • P.z i
    (∀ j, P.B D (P.z j) ≤ u * P.mean j) ∧
    P.B (P.x-D) (P.x-D) ≤ P.B (P.x-A) (P.x-A) -
      2 * (u-t) * P.product i + (u^2-t^2) * P.mean i := by
  intro D
  have hp (j) : P.B (P.z i) (P.z j) ≤ P.mean j := (P.pairs i j).2.2.2
  constructor
  · intro j
    simp only [D, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
    linarith only [hA j, mul_le_mul_of_nonneg_left (hp j) (sub_nonneg.mpr ht)]
  simp only [D, map_sub, map_add, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
    LinearMap.smul_apply, smul_eq_mul, product, P.symm (P.z i) A, P.symm (P.z i) P.x]
  linarith only [mul_le_mul_of_nonneg_left (hA i) (sub_nonneg.mpr ht),
    mul_le_mul_of_nonneg_left (hp i) (sq_nonneg (u-t))]

omit [Fintype I] [DecidableEq I] in
private theorem start {r b c L η : ℝ} (hr : 0 ≤ r) (low : L ≤ optimum r b c)
    (he : η ≤ 1) :
    let A := clip r b • P.c
    L + (optimum r b c - L)*η + up b * P.B P.x P.c + r * P.B (P.x-A) (P.x-A) ≤
      r * P.B P.x P.x + b * P.B P.x P.c + c := by
  obtain ⟨_,hb,hc⟩ := contact hr b c
  have hn : 0 ≤ down r b := le_max_right _ _
  simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul,
    P.norm, P.symm P.c P.x]
  linarith only [congrArg (· * P.B P.x P.c) hb, hc,
    mul_nonneg (sub_nonneg.mpr low) (sub_nonneg.mpr he),
    mul_nonneg hn (sub_nonneg.mpr P.core.2)]

end Lift

namespace Model
variable (m : Model I ℝ) (P : Lift I E)

/-- Only feasible Boolean leaf masks are needed for the scalar lower bound. -/
def ScalarBound (L : ℝ) := ∀ S, m.valid S → ∀ x ∈ Set.Icc (0 : ℝ) 1, L ≤ (m.scalar S).eval x

private theorem contact_lower {L : ℝ} (low : m.ScalarBound L) (hr : 0 ≤ m.r)
    {S : Finset I} (hv : m.valid S) :
    L ≤ optimum m.r (m.scalar S).b (m.scalar S).c :=
  low S hv _ (contact hr _ (m.scalar S).c).1

/-- When the last included and first excluded means differ, the prefix
respects every order. At a tie its scalar minimum receives weight zero. -/
private theorem prefix_bound {L : ℝ} (low : m.ScalarBound L) (hr : 0 ≤ m.r)
    (hq : 0 ≤ m.q) (ord : P.Ordered m) (S : Finset I) (η : ℝ) (hη : η ∈ Set.Icc (0 : ℝ) 1)
    (inside : ∀ j ∈ S, η ≤ P.mean j) (outside : ∀ j ∉ S, P.mean j ≤ η) :
    ∃ A : E, (∀ j, P.B A (P.z j) ≤ clip m.r (m.scalar S).b * P.mean j) ∧
    L + (optimum m.r (m.scalar S).b (m.scalar S).c - L) * η +
      up (m.scalar S).b * P.B P.x P.c + m.r * P.B (P.x-A) (P.x-A) ≤ m.estimate P S := by
  induction S using Finset.strongInductionOn generalizing η with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with he|hs
    · subst S
      have hb := m.contact_lower low hr (show m.valid ∅ by simp [valid])
      refine ⟨clip m.r (m.scalar ∅).b • P.c, ?_, ?_⟩
      · intro j
        rw [map_smul, LinearMap.smul_apply, smul_eq_mul]
        exact le_rfl
      simpa [estimate, scalar, cost, extension, weight, bit, masked] using P.start hr hb hη.2
    obtain ⟨i,hi,hmin⟩ := exists_min_image S P.mean hs
    have hprev (j) (hj : j ∈ S.erase i) := hmin j (mem_erase.mp hj).2
    have hnext (j) (hj : j ∉ S.erase i) : P.mean j ≤ P.mean i := by
      by_cases eq : j = i
      · rw [eq]
      exact (outside j (fun h => hj (mem_erase.mpr ⟨eq,h⟩))).trans (inside i hi)
    obtain ⟨A,hA,ha⟩ := ih _ (erase_ssubset hi) (P.mean i) (P.leaves i) hprev hnext
    have hw : m.weight (S.erase i) ≤ m.weight S := by
      simpa [insert_erase hi] using (m.weight_mono (S := S.erase i) (i := i))
    have hb : (m.scalar S).b ≤ (m.scalar (S.erase i)).b :=
      sub_le_sub_left (mul_le_mul_of_nonneg_left hw hq) _
    have change := m.estimate_change P (notMem_erase i S) hprev
    rw [insert_erase hi] at change
    obtain ⟨hD,hsq⟩ := P.step (clip_mono hr hb) hA i
    refine ⟨_, hD, ?_⟩
    have ratio : (optimum m.r (m.scalar S).b (m.scalar S).c - L) * η ≤
        (optimum m.r (m.scalar S).b (m.scalar S).c - L) * P.mean i := by
      rcases (inside i hi).eq_or_lt with eq|lt
      · rw [eq]
      have hv : m.valid S := by
        intro j k hjk hj
        by_contra hk
        exact lt.not_ge ((hmin j hj).trans ((ord j k hjk).trans (outside k hk)))
      exact mul_le_mul_of_nonneg_left lt.le (sub_nonneg.mpr (m.contact_lower low hr hv))
    have inc := move (L := L) (c := (m.scalar (S.erase i)).c) (e := (m.scalar S).c) hr hb
      (P.mixed i).2.2.1 (P.mixed i).2.2.2 hsq
    rw [change]
    exact (add_le_add_left (add_le_add_left (add_le_add_right ratio _) _) _).trans
      (inc.trans (add_le_add_left (add_le_add_left ha _) _))

private theorem shor_convex {L : ℝ} (low : m.ScalarBound L) (hr : 0 ≤ m.r)
    (hq : 0 ≤ m.q) (ord : P.Ordered m) : L ≤ m.relaxed P := by
  obtain ⟨A,_,h⟩ := m.prefix_bound P low hr hq ord univ 0 (Set.left_mem_Icc.mpr zero_le_one)
    (fun j _ => (P.leaves j).1) (fun j hj => (hj (mem_univ j)).elim)
  rw [mul_zero, add_zero] at h
  have hp : 0 ≤ up (m.scalar univ).b := le_max_right _ _
  have hs := mul_nonneg hr (P.psd (P.x-A))
  exact le_trans (le_add_of_nonneg_right (mul_nonneg hp P.core.1))
    ((le_add_of_nonneg_right hs).trans (h.trans (m.estimate_le P)))

end Model

namespace Model

variable (m : Model I ℝ) (P : Lift I E)

/-- For nonpositive curvature, replace the core square by its chord. -/
private theorem shor_oriented {L : ℝ} (low : m.ScalarBound L)
    (hq : 0 ≤ m.q) (ord : P.Ordered m) : L ≤ m.relaxed P := by
  rcases le_total 0 m.r with hr|hr
  · exact m.shor_convex P low hr hq ord
  let n := {m with r := 0, v := m.r + m.v}
  have h : n.ScalarBound L := by
    intro S hv x hx
    have he : (n.scalar S).eval x =
        (1-x) * (m.scalar S).eval 0 + x * (m.scalar S).eval 1 := by
      simp only [Quadratic.eval, scalar, n, weight, cost, extension]
      ring
    rw [he]
    have hz := low S hv 0 (Set.left_mem_Icc.mpr zero_le_one)
    have ho := low S hv 1 (Set.right_mem_Icc.mpr zero_le_one)
    linarith only [mul_le_mul_of_nonneg_left hz (sub_nonneg.mpr hx.2),
      mul_le_mul_of_nonneg_left ho hx.1]
  refine (n.shor_convex P h le_rfl hq ord).trans ?_
  simp only [relaxed, n]
  linarith only [mul_le_mul_of_nonpos_left P.cap hr]

private def reflected : Model I ℝ :=
  {m with v := -(2*m.r+m.v), c := m.r+m.v+m.c, p := m.p+m.q, q := -m.q}

private theorem scalar_reflected (S : Finset I) (x : ℝ) :
    (m.reflected.scalar S).eval x = (m.scalar S).eval (1-x) := by
  rw [scalar_eq, scalar_eq]
  simp only [objective, reflected, leaf]
  rw [show m.p + m.q + -m.q * x = m.p + m.q * (1-x) by ring]
  congr 1
  ring

omit [DecidableEq I] in
private theorem relaxed_reflected : m.reflected.relaxed P.flip = m.relaxed P := by
  simp only [relaxed, reflected, Lift.flip, Lift.mean, Lift.product, map_sub,
    LinearMap.sub_apply, P.symm P.c P.x, P.norm, mul_sum]
  conv_lhs => rw [add_sub_right_comm, add_sub_assoc, ← sum_sub_distrib]
  conv_rhs => rw [add_sub_right_comm, add_sub_assoc, ← sum_sub_distrib]
  congr 2
  · ring
  exact sum_congr rfl fun _ _ => by ring

/-- Every lower bound on the scalar quadratics of the valid masks is
also a bound on every shared moment matrix satisfying the mean orders. -/
theorem shor_lower {L : ℝ} (low : m.ScalarBound L) (ord : P.Ordered m) :
    L ≤ m.relaxed P := by
  rcases le_total 0 m.q with hq|hq
  · exact m.shor_oriented P low hq ord
  rw [← m.relaxed_reflected P]
  refine m.reflected.shor_oriented P.flip ?_ (neg_nonneg.mpr hq) ord
  intro S hv x hx
  rw [scalar_reflected]
  exact low S hv _ ⟨sub_nonneg.mpr hx.2, sub_le_self _ hx.1⟩

/-- The original ordered box and its shared Shor/RLT relaxation have
a common attained minimum. The moment matrix only needs the precedence
constraints on its means, including when the orders contain cycles. -/
theorem shor_exact :
    ∃ S : Finset I, ∃ x ∈ Set.Icc (0 : ℝ) 1, m.feasible (bit S) ∧
      (∀ y ∈ Set.Icc (0 : ℝ) 1, ∀ z, m.feasible z → m.objective x (bit S) ≤ m.objective y z) ∧
      (∃ Q : Lift I ℝ, Q.Ordered m ∧ m.relaxed Q = m.objective x (bit S)) ∧
      ∀ {F : Type*} [AddCommGroup F] [Module ℝ F] (R : Lift I F), R.Ordered m →
        m.objective x (bit S) ≤ m.relaxed R := by
  obtain ⟨D,_,_,hc,_⟩ := m.oracle
  obtain ⟨S,_,x,hx,_,hs,best⟩ := m.solve (D := D) hc
  refine ⟨S,x,hx,hs,best,⟨Lift.point x (bit S) hx hs.1, ?_, m.relaxed_point hx hs.1⟩, ?_⟩
  · intro i j h
    simpa only [Lift.mean, Lift.point, LinearMap.mul_apply', one_mul] using hs.2 i j h
  intro F _ _ R ord
  refine m.shor_lower R ?_ ord
  intro T ht y hy
  rw [scalar_eq]
  exact best _ hy _ (m.feasible_bit ht)

end Model

end Minlp.OneCore
