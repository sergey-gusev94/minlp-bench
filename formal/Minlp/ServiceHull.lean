module

public import Mathlib.Analysis.Convex.Approximation
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# The hull of exclusive modes sharing one service variable

Supplement A, `shared-service-perspective`. A mode may have a signed load,
an interval not containing zero, and a service floor that depends on the load.
The off atom may have nonzero service. The active domain can exclude a pole
where the affine supports are unbounded. The compact and rational cases below
supply the support representations from their own hypotheses.
-/

namespace Minlp.ServiceHull
noncomputable section

open Finset
open Set (Icc ofPred_forall)

/-- An affine support is stored as its slope and intercept. -/
abbrev Line := ℝ × ℝ

structure Mode where
  lo : ℝ
  hi : ℝ
  domain : Set ℝ
  cost : ℝ → ℝ
  lines : Set Line
  active : domain.Nonempty
  bounded : domain ⊆ Icc lo hi
  available : lines.Nonempty
  exact : ∀ r ∈ Icc lo hi, ∀ z : ℝ,
    (∀ q ∈ lines, q.1 * r + q.2 ≤ z) ↔ r ∈ domain ∧ cost r ≤ z

/-- A service floor only needs one extra support per mode. This also
applies to noncompact domains whose missing endpoints are poles. -/
def Mode.atLeast (m : Mode) (L : ℝ) : Mode where
  lo := m.lo
  hi := m.hi
  domain := m.domain
  cost := fun r => max L (m.cost r)
  lines := insert (0,L) m.lines
  active := m.active
  bounded := m.bounded
  available := ⟨(0,L),Set.mem_insert _ _⟩
  exact := by
    intro r hr z
    rw [Set.forall_mem_insert, m.exact _ hr]
    simp only [zero_mul, zero_add, max_le_iff]
    exact and_left_comm

/-- Either no upper bound, or a finite cap on the service. -/
def Under (U : Option ℝ) (s : ℝ) : Prop := ∀ u ∈ U, s ≤ u

variable {J : Type*}

abbrev Point (J : Type*) := ℝ × (J → ℝ) × (J → ℝ)

def block [DecidableEq J] (L : ℝ) (U : Option ℝ) (m : J → Mode) : Set (Point J) :=
  {x | Under U x.1 ∧
    ((L ≤ x.1 ∧ x.2.1 = 0 ∧ x.2.2 = 0) ∨
      ∃ j r, r ∈ (m j).domain ∧ (m j).cost r ≤ x.1 ∧
        x.2.1 = Pi.single j r ∧ x.2.2 = Pi.single j 1)}

def Links (m : J → Mode) (t y : J → ℝ) : Prop :=
  ∀ j, 0 ≤ y j ∧ (m j).lo * y j ≤ t j ∧ t j ≤ (m j).hi * y j

variable [Fintype J]

def Family (L : ℝ) (m : J → Mode) (s : ℝ) (t y : J → ℝ) : Prop :=
  ∀ q : J → Line, (∀ j, q j ∈ (m j).lines) →
    L * (1 - ∑ j, y j) + ∑ j, ((q j).1 * t j + (q j).2 * y j) ≤ s

def Perspective (L : ℝ) (m : J → Mode) (s : ℝ) (t y : J → ℝ) : Prop :=
  (∀ j, 0 < y j → t j / y j ∈ (m j).domain) ∧
  L * (1 - ∑ j, y j) + ∑ j, y j * (m j).cost (t j / y j) ≤ s

omit [Fintype J] in
/-- The per-mode choice is independent. Elimination one term at a time
also works when a supremum is infinite or is not attained. -/
private theorem independent (A : J → Set Line) (hne : ∀ j, (A j).Nonempty)
    (v : J → Line → ℝ) (p : J → ℝ) (E : J → Prop)
    (h : ∀ j z, (∀ q ∈ A j, v j q ≤ z) ↔ E j ∧ p j ≤ z)
    (I : Finset J) (s : ℝ) :
    (∀ f : J → Line, (∀ j, f j ∈ A j) → ∑ j ∈ I, v j (f j) ≤ s) ↔
      (∀ j ∈ I, E j) ∧ ∑ j ∈ I, p j ≤ s := by
  classical
  choose f₀ hf₀ using hne
  induction I using Finset.induction_on generalizing s with
  | empty =>
    simp only [sum_empty, notMem_empty, false_implies, implies_true, true_and]
    exact ⟨fun hall => hall f₀ hf₀, fun hs _ _ => hs⟩
  | @insert i I hi ih =>
    simp only [sum_insert hi, forall_mem_insert]
    constructor
    · intro hall
      have step (f : J → Line) (hf : ∀ j, f j ∈ A j) :
          E i ∧ p i ≤ s - ∑ j ∈ I, v j (f j) := by
        apply (h i _).mp
        intro q hq
        have hq' := hall (Function.update f i q) (by
          intro j
          by_cases hj : j = i
          · simpa [hj]
          · simpa [Function.update_of_ne hj] using hf j)
        rw [Function.update_self] at hq'
        have he : ∑ j ∈ I, v j (Function.update f i q j) = ∑ j ∈ I, v j (f j) :=
          sum_congr rfl fun j hj => by
            rw [Function.update_of_ne (show j ≠ i from fun e => hi (e ▸ hj))]
        rw [he] at hq'
        exact le_sub_iff_add_le.mpr hq'
      have rest := (ih (s - p i)).mp fun f hf => by linarith only [(step f hf).2]
      exact ⟨⟨(step f₀ hf₀).1, rest.1⟩, by linarith only [rest.2]⟩
    · rintro ⟨⟨hei, her⟩, hs⟩ f hf
      refine le_trans (add_le_add ?_ ?_) hs
      · exact (h i _).mpr ⟨hei, le_rfl⟩ (f i) (hf i)
      · exact (ih _).mpr ⟨her, le_rfl⟩ f hf

private theorem scaled (m : Mode) {t y : ℝ} (hy : 0 ≤ y)
    (hl : m.lo * y ≤ t) (hu : t ≤ m.hi * y) (z : ℝ) :
    (∀ q ∈ m.lines, q.1 * t + q.2 * y ≤ z) ↔
      (0 < y → t / y ∈ m.domain) ∧ y * m.cost (t / y) ≤ z := by
  rcases hy.eq_or_lt with h | h
  · subst y
    have ht : t = 0 := by linarith
    obtain ⟨q,hq⟩ := m.available
    simp only [ht, mul_zero, add_zero, zero_mul, lt_self_iff_false, false_implies, true_and]
    exact ⟨fun hall => hall q hq, fun hz _ _ => hz⟩
  have hr : t / y ∈ Icc m.lo m.hi := ⟨(le_div_iff₀ h).mpr hl, (div_le_iff₀ h).mpr hu⟩
  have he (q : Line) : (q.1 * (t / y) + q.2) * y = q.1 * t + q.2 * y := by
    field_simp
  rw [show (0 < y → t / y ∈ m.domain) ↔ t / y ∈ m.domain from ⟨fun hh => hh h,fun hh _ => hh⟩,
    mul_comm y, ← le_div_iff₀ h, ← m.exact _ hr]
  simp_rw [le_div_iff₀ h, he]

/-- Equivalence on the links alone, without a packing or service upper bound. -/
theorem family_iff {L s : ℝ} {m : J → Mode} {t y : J → ℝ} (h : Links m t y) :
    Family L m s t y ↔ Perspective L m s t y := by
  unfold Family Perspective
  simp_rw [← le_sub_iff_add_le']
  simpa only [mem_univ, forall_const] using
    independent (fun j => (m j).lines) (fun j => (m j).available)
      (fun j q => q.1 * t j + q.2 * y j) (fun j => y j * (m j).cost (t j / y j))
      (fun j => 0 < y j → t j / y j ∈ (m j).domain)
      (fun j => scaled _ (h j).1 (h j).2.1 (h j).2.2) univ (s - L * (1 - ∑ j, y j))

def rows (L : ℝ) (U : Option ℝ) (m : J → Mode) : Set (Point J) :=
  {x | Under U x.1 ∧ Links m x.2.1 x.2.2 ∧ ∑ j, x.2.2 j ≤ 1 ∧
    Family L m x.1 x.2.1 x.2.2}

theorem rows_closed (L : ℝ) (U : Option ℝ) (m : J → Mode) : IsClosed (rows L U m) := by
  unfold rows Under Links Family
  simp only [Set.ofPred_and, ofPred_forall]
  repeat' first | apply IsClosed.inter | (apply isClosed_iInter; intro) | (apply isClosed_le <;> fun_prop)

private theorem rows_convex (L : ℝ) (U : Option ℝ) (m : J → Mode) : Convex ℝ (rows L U m) := by
  rintro x ⟨hx,hxt,hsx,hfx⟩ z ⟨hz,hzt,hsz,hfz⟩ a b ha hb hab
  simp only [rows, Set.mem_ofPred_eq, Under, Links, Family, Prod.fst_add, Prod.snd_add,
    Prod.smul_fst, Prod.smul_snd, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    sum_add_distrib, ← mul_sum]
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro u hu
    linarith only [mul_le_mul_of_nonneg_left (hx u hu) ha,
      mul_le_mul_of_nonneg_left (hz u hu) hb, congrArg (· * u) hab]
  · intro j
    exact ⟨add_nonneg (mul_nonneg ha (hxt j).1) (mul_nonneg hb (hzt j).1),
      by linarith only [mul_le_mul_of_nonneg_left (hxt j).2.1 ha,
        mul_le_mul_of_nonneg_left (hzt j).2.1 hb],
      by linarith only [mul_le_mul_of_nonneg_left (hxt j).2.2 ha,
        mul_le_mul_of_nonneg_left (hzt j).2.2 hb]⟩
  · linarith only [mul_le_mul_of_nonneg_left hsx ha, mul_le_mul_of_nonneg_left hsz hb, hab]
  · intro q hq
    have hlin (f g k : J → ℝ) : ∑ j, f j * (a * g j + b * k j) =
        a * ∑ j, f j * g j + b * ∑ j, f j * k j := by
      rw [mul_sum, mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun j _ => by ring
    rw [hlin (fun j => (q j).1), hlin (fun j => (q j).2)]
    specialize hfx q hq
    specialize hfz q hq
    simp only [sum_add_distrib] at hfx hfz
    linarith only [mul_le_mul_of_nonneg_left hfx ha, mul_le_mul_of_nonneg_left hfz hb,
      congrArg (L * ·) hab]

variable [DecidableEq J]

private theorem block_subset (L : ℝ) (U : Option ℝ) (m : J → Mode) :
    block L U m ⊆ rows L U m := by
  rintro ⟨s,t,y⟩ ⟨hu,ho⟩
  change (L ≤ s ∧ t = 0 ∧ y = 0) ∨ ∃ j r, r ∈ (m j).domain ∧ (m j).cost r ≤ s ∧
    t = Pi.single j r ∧ y = Pi.single j 1 at ho
  rcases ho with ⟨hl,rfl,rfl⟩ | ⟨i,r,hr,hs,rfl,rfl⟩
  · exact ⟨hu, by simp [Links], by simp, by intro _ _; simpa using hl⟩
  refine ⟨hu, ?_, by simp [Pi.single_apply], ?_⟩
  · intro j
    by_cases hij : j = i
    · simpa [hij] using (m i).bounded hr
    · simp [hij]
  · intro q hq
    have h := ((m i).exact _ ((m i).bounded hr) _).mpr ⟨hr,hs⟩ (q i) (hq i)
    simpa [Pi.single_apply, mul_ite, sum_add_distrib] using h

/-- A single affine adjustment raises the mean service to the required
value and keeps each individual atom feasible. -/
private theorem raise_service {U : Option ℝ} {h s : ℝ} (hh : h ≤ s) (hs : Under U s) :
    ∃ a b : ℝ, a*h+b = s ∧ ∀ x, Under U x → x ≤ a*x+b ∧ Under U (a*x+b) := by
  cases U with
  | none =>
    refine ⟨1,s-h, by ring, fun x _ => ⟨by linarith, by simp [Under]⟩⟩
  | some u =>
    have su : s ≤ u := hs u rfl
    rcases hh.eq_or_lt with he | he
    · exact ⟨1,0,by linarith, fun x hx => by simpa using hx⟩
    let d := (s-h)/(u-h)
    have pos : 0 < u-h := sub_pos.mpr (lt_of_lt_of_le he su)
    have hd : 0 ≤ d := div_nonneg (sub_nonneg.mpr hh) pos.le
    have hd' : d ≤ 1 := (div_le_one pos).mpr (by linarith)
    refine ⟨1-d, d*u, ?_, ?_⟩
    · have heq : d * (u-h) = s-h := div_mul_cancel₀ _ pos.ne'
      linarith
    · intro x hx
      have xu : x ≤ u := hx u rfl
      refine ⟨by nlinarith, ?_⟩
      simp only [Under, Option.mem_def, Option.some.injEq, forall_eq']
      nlinarith

/-- Give the off state the unused weight and normalize each nonzero load.
Zero-weight atoms may use any active load. -/
private theorem mixture {L s : ℝ} {U : Option ℝ} {m : J → Mode} {t y : J → ℝ}
    (hL : Under U L) (hU : ∀ j r, r ∈ (m j).domain → Under U ((m j).cost r))
    (hs : Under U s) (ht : Links m t y) (hy : ∑ j, y j ≤ 1)
    (hp : Perspective L m s t y) : (s,t,y) ∈ convexHull ℝ (block L U m) := by
  have pick (j : J) : ∃ r ∈ (m j).domain, y j * r = t j ∧
      y j * (m j).cost r = y j * (m j).cost (t j / y j) := by
    rcases ht j with ⟨hj,hl,hu⟩
    rcases hj.eq_or_lt with he | he
    · obtain ⟨r,hr⟩ := (m j).active
      exact ⟨r, hr, by rw [← he] at hl hu ⊢; linarith, by simp [← he]⟩
    · exact ⟨_,hp.1 j he,mul_div_cancel₀ _ he.ne',rfl⟩
  choose r hr hrt hrc using pick
  let w : Option J → ℝ := fun i => i.elim (1 - ∑ j, y j) y
  let c : Option J → ℝ := fun i => i.elim L (fun j => (m j).cost (r j))
  have hw : ∑ i, w i = 1 := by simp [Fintype.sum_option, w]
  have hmean : ∑ i, w i * c i ≤ s := by
    rw [Fintype.sum_option]
    change (1 - ∑ j, y j) * L + ∑ j, y j * (m j).cost (r j) ≤ s
    rw [mul_comm _ L]
    simp_rw [hrc]
    exact hp.2
  obtain ⟨a,b,hab,hrise⟩ := raise_service hmean hs
  let z : Option J → Point J := fun i =>
    (a*c i + b, i.elim 0 (fun j => Pi.single j (r j)), i.elim 0 (fun j => Pi.single j 1))
  have hz (i : Option J) : z i ∈ block L U m := by
    cases i with
    | none =>
      exact ⟨(hrise L hL).2, Or.inl ⟨(hrise L hL).1,rfl,rfl⟩⟩
    | some j =>
      have hj := hrise _ (hU j _ (hr j))
      exact ⟨hj.2, Or.inr ⟨j, r j, hr j, hj.1, rfl,rfl⟩⟩
  have hsum : ∑ i, w i • z i = (s,t,y) := by
    ext j
    · simp only [Prod.fst_sum, Prod.smul_fst, smul_eq_mul, z]
      calc
        _ = a * ∑ i, w i * c i + (∑ i, w i) * b := by
          rw [mul_sum, sum_mul, ← sum_add_distrib]
          exact sum_congr rfl fun i _ => by ring
        _ = s := by rw [hw,one_mul,hab]
    · simp [Fintype.sum_option, Prod.snd_sum, Prod.fst_sum, Finset.sum_apply, w, z,
        Pi.single_apply, mul_ite, hrt]
    · simp [Fintype.sum_option, Prod.snd_sum, Finset.sum_apply, w, z, Pi.single_apply, mul_ite]
  rw [← hsum]
  exact (convex_convexHull ℝ _).sum_mem (fun i _ => by
    cases i with
    | none => exact sub_nonneg.mpr hy
    | some j => exact (ht j).1) hw (fun i _ => subset_convexHull ℝ _ (hz i))

theorem hull_rows {L : ℝ} {U : Option ℝ} {m : J → Mode} (hL : Under U L)
    (hU : ∀ j r, r ∈ (m j).domain → Under U ((m j).cost r)) :
    convexHull ℝ (block L U m) = rows L U m := by
  refine Set.Subset.antisymm (convexHull_min (block_subset L U m) (rows_convex L U m)) ?_
  rintro ⟨s,t,y⟩ ⟨hs,ht,hy,hf⟩
  exact mixture hL hU hs ht hy ((family_iff ht).mp hf)

theorem hull {L s : ℝ} {U : Option ℝ} {m : J → Mode} {t y : J → ℝ} (hL : Under U L)
    (hU : ∀ j r, r ∈ (m j).domain → Under U ((m j).cost r)) :
    (s,t,y) ∈ convexHull ℝ (block L U m) ↔
    Under U s ∧ Links m t y ∧ ∑ j, y j ≤ 1 ∧ Perspective L m s t y := by
  rw [hull_rows hL hU]
  exact and_congr_right fun _ => and_congr_right fun ht =>
    and_congr_right fun _ => family_iff ht

theorem closed {L : ℝ} {U : Option ℝ} {m : J → Mode} (hL : Under U L)
    (hU : ∀ j r, r ∈ (m j).domain → Under U ((m j).cost r)) :
    IsClosed (convexHull ℝ (block L U m)) := by
  rw [hull_rows hL hU]
  exact rows_closed L U m

/-- The full support family, including intervals with vertical endpoint
tangents or a single point. Finite cap truncation is imposed before taking
this interval. -/
def interval (L lo hi : ℝ) (f : ℝ → ℝ) (hne : lo ≤ hi)
    (hcv : ConvexOn ℝ (Icc lo hi) f) (hc : ContinuousOn f (Icc lo hi)) : Mode where
  lo := lo
  hi := hi
  domain := Icc lo hi
  cost := fun r => max L (f r)
  lines := {q | ∀ r ∈ Icc lo hi, q.1 * r + q.2 ≤ max L (f r)}
  active := ⟨lo,le_rfl,hne⟩
  bounded := Set.Subset.rfl
  available := ⟨(0,L),fun r _ => by simp⟩
  exact := by
    intro r hr z
    refine ⟨fun hall => ⟨hr, ?_⟩, fun hz q hq => (hq r hr).trans hz.2⟩
    have hg : ConvexOn ℝ (Icc lo hi) (fun x => max L (f x)) :=
      (convexOn_const L hcv.1).sup hcv
    have hgc : ContinuousOn (fun x => max L (f x)) (Icc lo hi) :=
      continuousOn_const.sup hc
    by_contra! h
    obtain ⟨a,hza,har⟩ := exists_between h
    obtain ⟨b,d,hle,he⟩ := hg.exists_affine_le_of_lt_real hr har isClosed_Icc
      hgc.lowerSemicontinuousOn
    exact hza.not_ge (he ▸ hall (b,d) hle)

/-- With a finite upper bound it suffices to bound the original function
and the off floor separately. -/
theorem interval_hull {L s : ℝ} {U : Option ℝ} {lo hi t y : J → ℝ} {f : J → ℝ → ℝ}
    (hne : ∀ j, lo j ≤ hi j) (hcv : ∀ j, ConvexOn ℝ (Icc (lo j) (hi j)) (f j))
    (hc : ∀ j, ContinuousOn (f j) (Icc (lo j) (hi j)))
    (hL : Under U L) (hU : ∀ j r, r ∈ Icc (lo j) (hi j) → Under U (f j r)) :
    (s,t,y) ∈ convexHull ℝ (block L U
      (fun j => interval L (lo j) (hi j) (f j) (hne j) (hcv j) (hc j))) ↔
    Under U s ∧ (∀ j, 0 ≤ y j ∧ lo j * y j ≤ t j ∧ t j ≤ hi j * y j) ∧
      ∑ j, y j ≤ 1 ∧ L * (1 - ∑ j, y j) + ∑ j, y j * max L (f j (t j / y j)) ≤ s := by
  let m := fun j => interval L (lo j) (hi j) (f j) (hne j) (hcv j) (hc j)
  have hu : ∀ j r, r ∈ (m j).domain → Under U ((m j).cost r) :=
    fun j r hr u h => max_le (hL u h) (hU j r hr u h)
  rw [hull hL hu]
  refine and_congr_right fun _ => and_congr_right fun ht => and_congr_right fun _ =>
    ⟨fun hp => hp.2, fun h => ⟨?_,h⟩⟩
  exact fun j hj => ⟨(le_div_iff₀ hj).mpr (ht j).2.1, (div_le_iff₀ hj).mpr (ht j).2.2⟩

omit [DecidableEq J] in
/-- Rewriting the off weight gives the original linear cuts. -/
theorem cut_form {L s : ℝ} {m : J → Mode} {t y : J → ℝ} (h : Links m t y) :
    Perspective L m s t y ↔ ∀ q : J → Line, (∀ j, q j ∈ (m j).lines) →
      L + ∑ j, ((q j).1 * t j + ((q j).2 - L) * y j) ≤ s := by
  rw [← family_iff h]
  unfold Family
  apply forall_congr'
  intro q
  apply imp_congr_right
  intro _
  have he : ∑ j, ((q j).1 * t j + ((q j).2 - L) * y j) =
      ∑ j, ((q j).1 * t j + (q j).2 * y j) - L * ∑ j, y j := by
    rw [mul_sum, ← sum_sub_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [he]
  constructor <;> intro <;> linarith

end
end Minlp.ServiceHull
