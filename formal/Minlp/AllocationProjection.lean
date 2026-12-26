module

public import Mathlib.Analysis.LocallyConvex.Separation
public import Mathlib.Analysis.Convex.Function
public import Mathlib.Topology.Instances.Real.Lemmas
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Capped perspective projection

Supplement A, allocation-projection. A closed opening has zero mass, so its
per-unit allocation may take any value in its interval. The epigraph identity
also covers infeasible demands and endpoints with no finite maximizing price.
-/

noncomputable section
namespace Minlp.AllocationProjection

open Set Finset

variable {I : Type*}

/-- A lower balance can have surplus. An exact balance pins both sides. -/
def balance (lower : Bool) (d a : ℝ) := d ≤ a ∧ (lower = false → a ≤ d)

/-- A closed upward extension of a compact demand-cost image. -/
private theorem closed_image {B : Set (I → ℝ)} {A C : (I → ℝ) → ℝ}
    (hk : IsCompact B) (ha : ContinuousOn A B)
    (hc : ContinuousOn C B) (lower : Bool) :
    IsClosed {v : ℝ × ℝ | ∃ x ∈ B, balance lower v.1 (A x) ∧ C x ≤ v.2} := by
  let : CompactSpace B := isCompact_iff_compactSpace.mp hk
  let T : Set ((ℝ × ℝ) × B) := {u | balance lower u.1.1 (A u.2) ∧ C u.2 ≤ u.1.2}
  have ht : IsClosed T := by
    have ha' : Continuous (fun w : (ℝ × ℝ) × B => A w.2) := ha.domRestrict.comp continuous_snd
    have hd : Continuous (fun w : (ℝ × ℝ) × B => w.1.1) := continuous_fst.comp continuous_fst
    refine IsClosed.inter ?_
      (isClosed_le (hc.domRestrict.comp continuous_snd) (continuous_snd.comp continuous_fst))
    refine IsClosed.inter (isClosed_le hd ha') ?_
    cases lower
    · simp; exact isClosed_le ha' hd
    · simp; exact isClosed_univ
  have eq : {v : ℝ × ℝ | ∃ x ∈ B, balance lower v.1 (A x) ∧ C x ≤ v.2} = Prod.fst '' T := by
    ext v
    constructor
    · rintro ⟨x,hx,hx'⟩
      exact ⟨(v,⟨x,hx⟩),hx',rfl⟩
    rintro ⟨⟨v,⟨x,hx⟩⟩,hx',rfl⟩
    exact ⟨x,hx,hx'⟩
  rw [eq]
  exact isClosedMap_fst_of_compactSpace _ ht

/-- Separate a point outside the demand-cost epigraph by a finite price.
A vertical separator can occur at an infeasible demand. Adding a small positive
cost coefficient preserves strict separation by compactness. -/
private theorem strict_price {B : Set (I → ℝ)} {A C : (I → ℝ) → ℝ}
    (hn : B.Nonempty) (hk : IsCompact B) (ha : ContinuousOn A B)
    (hc : ContinuousOn C B) (hv : ConvexOn ℝ B C)
    (hlin : ∀ x y : I → ℝ, ∀ a b : ℝ, A (a • x + b • y) = a * A x + b * A y)
    {d t : ℝ} {lower : Bool} (h : ¬ ∃ x ∈ B, balance lower d (A x) ∧ C x ≤ t) :
    ∃ p : ℝ, (lower = true → 0 ≤ p) ∧ ∀ x ∈ B, t < p * (d - A x) + C x := by
  let G : Set (ℝ × ℝ) := {v | ∃ x ∈ B, balance lower v.1 (A x) ∧ C x ≤ v.2}
  have hconv : Convex ℝ G := by
    rintro v ⟨x,hx,⟨ex,ex'⟩,hcx⟩ w ⟨y,hy,⟨ey,ey'⟩,hcy⟩ a b ha' hb' hab
    refine ⟨_, hv.1 hx hy ha' hb' hab, ?_, ?_⟩
    · rw [hlin]
      exact ⟨add_le_add (mul_le_mul_of_nonneg_left ex ha') (mul_le_mul_of_nonneg_left ey hb'),
        fun hl => add_le_add (mul_le_mul_of_nonneg_left (ex' hl) ha')
          (mul_le_mul_of_nonneg_left (ey' hl) hb')⟩
    exact (hv.2 hx hy ha' hb' hab).trans
      (add_le_add (mul_le_mul_of_nonneg_left hcx ha') (mul_le_mul_of_nonneg_left hcy hb'))
  obtain ⟨L,u,hu,hs⟩ := geometric_hahn_banach_point_closed hconv (closed_image hk ha hc lower)
    (show (d,t) ∉ G from h)
  let a := L (1,0)
  let b := L (0,1)
  have coord (x y : ℝ) : L (x,y) = a * x + b * y := by
    have e : (x,y) = x • (1,0) + y • (0,1) := by ext <;> simp
    rw [e, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul, mul_comm x, mul_comm y]
  rw [coord] at hu
  obtain ⟨x₀,h₀,hmin⟩ := hk.exists_isMinOn hn hc
  have hb : 0 ≤ b := by
    by_contra! hn'
    let v := max (C x₀) ((u - a * A x₀) / b)
    have hL := hs (A x₀,v) ⟨x₀,h₀,⟨le_rfl, fun _ => le_rfl⟩,le_max_left _ _⟩
    rw [coord] at hL
    have he : (u - a * A x₀) / b ≤ v := le_max_right _ _
    linarith only [hL, (div_le_iff_of_neg hn').mp he]
  let δ := (u - (a*d + b*t)) / (|t - C x₀| + 1)
  have hp : 0 < |t - C x₀| + 1 := by positivity
  have hδ : 0 < δ := div_pos (sub_pos.mpr hu) hp
  have hsum := add_pos_of_nonneg_of_pos hb hδ
  refine ⟨-a / (b + δ), ?_, fun x hx => ?_⟩
  · intro hl
    refine div_nonneg (neg_nonneg.mpr ?_) hsum.le
    by_contra! hap
    let v := min (A x₀) ((u - b * C x₀) / a)
    have hL := hs (v,C x₀) ⟨x₀,h₀,⟨min_le_left _ _, by simp [hl]⟩,le_rfl⟩
    rw [coord] at hL
    have he : v ≤ (u - b * C x₀) / a := min_le_right _ _
    linarith only [hL, (le_div_iff₀ hap).mp he]
  have hL := hs (A x,C x) ⟨x,hx,⟨le_rfl, fun _ => le_rfl⟩,le_rfl⟩
  rw [coord] at hL
  have hj : t - C x < |t - C x₀| + 1 := by
    linarith only [le_abs_self (t - C x₀), show C x₀ ≤ C x from hmin hx]
  have he := mul_lt_mul_of_pos_left hj hδ
  rw [show δ * (|t - C x₀| + 1) = _ from div_mul_cancel₀ _ hp.ne'] at he
  rw [← sub_lt_iff_lt_add, div_mul_eq_mul_div, lt_div_iff₀ hsum]
  linarith only [he,hL]

/-- The compact interval conjugate. Its argument includes the balance coefficient. -/
def conjugate (l u : ℝ) (f : ℝ → ℝ) (r : ℝ) :=
  sSup ((fun x => r*x - f x) '' Icc l u)

theorem conjugate_attained {l u : ℝ} {f : ℝ → ℝ} (hu : l ≤ u) (hf : ContinuousOn f (Icc l u))
    (r : ℝ) : ∃ x ∈ Icc l u, conjugate l u f r = r*x - f x ∧
      ∀ y ∈ Icc l u, r*y - f y ≤ r*x - f x := by
  obtain ⟨x,hx,hm⟩ := isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.mpr hu)
    ((continuousOn_const.mul continuousOn_id).sub hf :
      ContinuousOn (fun y => r*y - f y) (Icc l u))
  refine ⟨x,hx,IsGreatest.csSup_eq ?_,fun _ hy => hm hy⟩
  exact ⟨⟨x,hx,rfl⟩, by rintro _ ⟨y,hy,rfl⟩; exact hm hy⟩

structure Block (I : Type*) where
  lo : I → ℝ
  cap : I → ℝ
  weight : I → ℝ
  mass : I → ℝ
  cost : I → ℝ → ℝ
  ordered : ∀ i, lo i ≤ cap i
  mass_nonneg : ∀ i, 0 ≤ mass i
  cont : ∀ i, ContinuousOn (cost i) (Icc (lo i) (cap i))
  convex : ∀ i, ConvexOn ℝ (Icc (lo i) (cap i)) (cost i)

namespace Block
variable [Fintype I] (P : Block I)

def amount (x : I → ℝ) := ∑ i, P.mass i * (P.weight i * x i)
def total (x : I → ℝ) := ∑ i, P.mass i * P.cost i (x i)
def support (d p : ℝ) :=
  p*d - ∑ i, P.mass i * conjugate (P.lo i) (P.cap i) (P.cost i) (p * P.weight i)

private theorem compact_data :
    ContinuousOn P.amount (Icc P.lo P.cap) ∧ ContinuousOn P.total (Icc P.lo P.cap) ∧
    ConvexOn ℝ (Icc P.lo P.cap) P.total := by
  refine ⟨?_, ?_, convex_Icc _ _, ?_⟩
  · unfold amount
    fun_prop
  · unfold total
    apply continuousOn_finsetSum
    intro i _
    exact continuousOn_const.mul ((P.cont i).comp (continuous_apply i).continuousOn
      (fun _ hx => ⟨hx.1 i,hx.2 i⟩))
  · intro x hx y hy a b ha hb hab
    simp only [total, Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun i _ => ?_
    have he := (P.convex i).2 (x := x i) (y := y i)
      ⟨hx.1 i,hx.2 i⟩ ⟨hy.1 i,hy.2 i⟩ ha hb hab
    simp only [smul_eq_mul] at he
    linarith only [mul_le_mul_of_nonneg_left he (P.mass_nonneg i)]

theorem weak {x : I → ℝ} (hx : x ∈ Icc P.lo P.cap) (p : ℝ) :
    P.support (P.amount x) p ≤ P.total x := by
  unfold support amount total
  rw [mul_sum, ← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  obtain ⟨_,_,he,hm⟩ := conjugate_attained (P.ordered i) (P.cont i) (p * P.weight i)
  rw [he]
  linarith only [mul_le_mul_of_nonneg_left (hm (x i) ⟨hx.1 i,hx.2 i⟩) (P.mass_nonneg i)]

/-- Every point satisfying the entire bank of affine price cuts has a
feasible allocation at that cost or cheaper. No constraint qualification or
price attainment assumption is used, including at full saturation.

For lower demand and two states per arc, index the block by pairs (arc, state),
take masses 1-b and b and the respective accepted flow intervals and costs.
This yields the statewise perspective relaxation with nonnegative prices. -/
theorem complete_bank (lower : Bool) (d t : ℝ) :
    (∃ x ∈ Icc P.lo P.cap, balance lower d (P.amount x) ∧ P.total x ≤ t) ↔
      ∀ p, (lower = true → 0 ≤ p) → P.support d p ≤ t := by
  constructor
  · rintro ⟨x,hx,⟨hd,hd'⟩,ht⟩ p hp
    refine le_trans ?_ ((P.weak hx p).trans ht)
    unfold support
    refine sub_le_sub ?_ le_rfl
    cases lower
    · exact le_of_eq (congrArg (p * ·) (hd.antisymm (hd' rfl)))
    · exact mul_le_mul_of_nonneg_left hd (hp rfl)
  intro h
  by_contra hn
  obtain ⟨ha,hc,hv⟩ := P.compact_data
  have hlin : ∀ x y : I → ℝ, ∀ a b : ℝ, P.amount (a • x + b • y) =
      a * P.amount x + b * P.amount y := by
    intro x y a b
    simp only [amount, Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => by ring
  obtain ⟨p,hs,hp⟩ := strict_price (Set.nonempty_Icc.mpr P.ordered) isCompact_Icc ha hc hv hlin hn
  choose x hx he _ using fun i => conjugate_attained (P.ordered i) (P.cont i) (p * P.weight i)
  have hm : x ∈ Icc P.lo P.cap := ⟨fun i => (hx i).1, fun i => (hx i).2⟩
  have eq : P.support d p = p * (d - P.amount x) + P.total x := by
    unfold support amount total
    rw [mul_sub, show ∀ a b c : ℝ, a-b+c=a-(b-c) from by intros; ring, mul_sum, ← sum_sub_distrib]
    exact congrArg (p*d - ·) (sum_congr rfl fun i _ => by rw [he]; ring)
  exact (hp x hm).not_ge (eq ▸ h p hs)

/-- Express the exact balance projection in physical variables x rather
than per-unit variables. At mass zero the flow vanishes and the perspective
term is zero regardless of the per-unit cost at the origin. -/
theorem perspective (h₀ : P.lo = 0) (d t : ℝ) :
    (∃ x : I → ℝ, (∀ i, 0 ≤ x i ∧ x i ≤ P.cap i * P.mass i) ∧
      (∑ i, P.weight i * x i) = d ∧
      (∑ i, P.mass i * P.cost i (x i / P.mass i)) ≤ t) ↔ ∀ p, P.support d p ≤ t := by
  have he := P.complete_bank false d t
  simp only [Bool.false_eq_true, false_implies, forall_const] at he
  rw [← he]
  constructor
  · rintro ⟨x,hx,hd,hc⟩
    let y (i : I) := x i / P.mass i
    have hy (i : I) : y i ≤ P.cap i ∧ y i * P.mass i = x i := by
      rcases (P.mass_nonneg i).eq_or_lt with hm|hm
      · have hz : x i = 0 := (by simpa [← hm] using (hx i).2 : x i ≤ 0).antisymm (hx i).1
        have hh := P.ordered i
        simpa [y,← hm,hz,h₀] using hh
      exact ⟨(div_le_iff₀ hm).mpr (hx i).2,div_mul_cancel₀ _ hm.ne'⟩
    have ha : P.amount y = d := by
      rw [← hd]
      exact sum_congr rfl fun i _ => by rw [← (hy i).2]; ring
    refine ⟨y,?_,⟨ha.ge,fun _ => ha.le⟩,hc⟩
    rw [h₀]
    exact ⟨fun i => div_nonneg (hx i).1 (P.mass_nonneg i),fun i => (hy i).1⟩
  rintro ⟨y,hy,⟨ha,hb⟩,hc⟩
  rw [h₀] at hy
  refine ⟨fun i => y i * P.mass i,fun i => ⟨mul_nonneg (hy.1 i) (P.mass_nonneg i),
    mul_le_mul_of_nonneg_right (hy.2 i) (P.mass_nonneg i)⟩,?_,?_⟩
  · exact (sum_congr rfl fun i _ => by ring :
      (∑ i, P.weight i * (y i * P.mass i)) = ∑ i, P.mass i * (P.weight i * y i)).trans
        ((hb rfl).antisymm ha)
  refine le_trans (le_of_eq (sum_congr rfl fun i _ => ?_)) hc
  rcases (P.mass_nonneg i).eq_or_lt with hm|hm
  · simp [← hm]
  rw [mul_div_cancel_right₀ _ hm.ne']

end Block

/-- Independent prices admit simultaneous upper budgets. No price has
to attain its supremum. -/
private theorem sum_budgets {J A : Type*} [Fintype J] (a : A) (g : J → A → ℝ)
    (t : ℝ) (h : ∀ p : J → A, (∑ j, g j (p j)) ≤ t) :
    ∃ m : J → ℝ, (∑ j, m j) ≤ t ∧ ∀ j r, g j r ≤ m j := by
  classical
  let m j := sSup (range (g j))
  have bound (j : J) (p : J → A) (r : A) :
      g j r ≤ t - ∑ k ∈ univ.erase j, g k (p k) := by
    have hh := h (Function.update p j r)
    rw [← add_sum_erase _ _ (mem_univ j), Function.update_self] at hh
    have eq : (∑ k ∈ univ.erase j, g k (Function.update p j r k)) =
        ∑ k ∈ univ.erase j, g k (p k) := by
      refine sum_congr rfl fun k hk => ?_
      rw [Function.update_of_ne (mem_erase.mp hk).1]
    rwa [eq, ← le_sub_iff_add_le] at hh
  have bh (j : J) : BddAbove (range (g j)) := by
    refine ⟨t - ∑ k ∈ univ.erase j, g k a,?_⟩
    rintro _ ⟨r,rfl⟩
    exact bound j (fun _ => a) r
  refine ⟨m,?_,fun j r => le_csSup (bh j) (mem_range_self _)⟩
  have hs (s : Finset J) (p : J → A) :
      (∑ j, if j ∈ s then m j else g j (p j)) ≤ t := by
    induction s using Finset.induction_on generalizing p with
    | empty => simpa using h p
    | @insert j s hj ih =>
      rw [← add_sum_erase _ _ (mem_univ j), ite_eq_left (mem_insert_self _ _),
        ← le_sub_iff_add_le]
      refine csSup_le ⟨_,mem_range_self a⟩ ?_
      rintro _ ⟨r,rfl⟩
      have hi := ih (Function.update p j r)
      rw [← add_sum_erase _ _ (mem_univ j), ite_eq_right hj, Function.update_self] at hi
      rw [le_sub_iff_add_le]
      refine le_trans (le_of_eq (congrArg (g j r + ·) (sum_congr rfl fun k hk => ?_))) hi
      simp [(mem_erase.mp hk).1]
  simpa using hs univ (fun _ => a)

/-- For a common cost carrier the aggregate support family still describes
the exact projection, with an independent price for each customer. -/
theorem aggregate_bank {J : Type*} [Fintype J] {E : J → Type*} [∀ j, Fintype (E j)]
    (P : ∀ j, Block (E j)) (d : J → ℝ) (lower : Bool) (t : ℝ) :
    (∃ x : ∀ j, E j → ℝ, (∀ j, x j ∈ Icc (P j).lo (P j).cap ∧
        balance lower (d j) ((P j).amount (x j))) ∧ (∑ j, (P j).total (x j)) ≤ t) ↔
    ∀ p : J → ℝ, (lower = true → ∀ j, 0 ≤ p j) → (∑ j, (P j).support (d j) (p j)) ≤ t := by
  constructor
  · rintro ⟨x,hx,ht⟩ p hp
    exact le_trans (sum_le_sum fun j _ =>
      ((P j).complete_bank lower (d j) ((P j).total (x j))).mp
        ⟨x j,(hx j).1,(hx j).2,le_rfl⟩ (p j) (fun hl => hp hl j)) ht
  intro h
  let A := {p : ℝ // lower = true → 0 ≤ p}
  obtain ⟨m,hm,hm'⟩ := sum_budgets (⟨0,fun _ => le_rfl⟩ : A)
    (fun j p => (P j).support (d j) p.val) t
    (fun p => h (fun j => (p j).val) fun hl j => (p j).property hl)
  choose x hx hd hv using fun j => ((P j).complete_bank lower (d j) (m j)).mpr
    (fun p hp => hm' j ⟨p,hp⟩)
  exact ⟨x,fun j => ⟨hx j, hd j⟩,(sum_le_sum fun j _ => hv j).trans hm⟩

end Minlp.AllocationProjection
