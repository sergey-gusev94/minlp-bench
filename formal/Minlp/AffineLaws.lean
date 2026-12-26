module

public import Minlp.AnchorEnvelope

@[expose] public section

/-!
# Affine inputs and independent leaves

The affine theorem of `report/theory/common-factor-compatible-laws/method.tex`.
We construct the staircase law and prove its call maximality by cutting its
uniform parameter at arbitrary masses. The one external premise, `FiniteStrassen`,
is the finite matrix version of the martingale coupling theorem. Econlib's
[DiscreteLaw.exists_martingaleCoupling](https://lean4.party/docs/Econlib/Probability/Order/Strassen/DiscreteGeneral.html)
returns a measure and targets Lean 4.29. Here we state the matrix interface
explicitly against the local Lean 4.35 toolchain.
-/

namespace Minlp.AffineLaws

noncomputable section
open Minlp.AnchorEnvelope Finset

variable {d n : ℕ} {μ ν : Law} {a b m t : ℝ}
    {α z : Fin d → ℝ} {q w : Fin n → ℝ} {φ : ℝ → ℝ}

def value (a : ℝ) (α z : Fin d → ℝ) := a + ∑ j, α j * z j

/-- Finite law of an affine image with a witness for every input coordinate. -/
def Input (μ : Law) (a : ℝ) (α z : Fin d → ℝ) : Prop :=
  μ.total = 1 ∧ (∀ i, 0 ≤ μ.p i) ∧ ∃ Z : Fin μ.size → Fin d → ℝ,
    (∀ i j, 0 ≤ Z i j ∧ Z i j ≤ 1) ∧
    (∀ j, ∑ i, μ.p i * Z i j = z j) ∧ ∀ i, μ.x i = value a α (Z i)

/-- At each mass, the upper leaf bound obtained by expanding the product. -/
def top (a : ℝ) (α z : Fin d → ℝ) (r : ℝ) :=
  a*r + ∑ j, α j * min r (z j)

/-- Staircase law with simultaneous selectors for all upper leaf bounds. -/
def Staircase (ν : Law) (a : ℝ) (α z : Fin d → ℝ) : Prop :=
  ν.size ≤ d+1 ∧ Input ν a α z ∧
    ∀ r : ℝ, 0 ≤ r → r ≤ 1 → ν.Select r (top a α z r)

private theorem moment {k : ℕ} (p : Fin k → ℝ) (Z : Fin k → Fin d → ℝ)
    (a : ℝ) (α : Fin d → ℝ) :
    ∑ i, p i * value a α (Z i) =
      a * (∑ i, p i) + ∑ j, α j * ∑ i, p i * Z i j := by
  simp only [value, mul_add, sum_add_distrib, mul_sum]
  congr 1
  · exact sum_congr rfl fun i _ => mul_comm _ _
  · rw [sum_comm]
    exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => mul_left_comm _ _ _

theorem Input.mean (h : Input μ a α z) : μ.mean = value a α z := by
  obtain ⟨ht,_,Z,_,hz,hx⟩ := h
  unfold Law.total at ht
  simp_rw [Law.mean,hx,moment,ht,mul_one,hz]
  rfl

theorem Input.valid (h : Input μ a α z) (ha : ∀ j, 0 ≤ α j)
    (hb : b = a + ∑ j, α j) : μ.Valid a b := by
  obtain ⟨_,hp,Z,hZ,_,hx⟩ := h
  intro i
  rw [hx,hb,value]
  exact ⟨hp i,le_add_of_nonneg_right (sum_nonneg fun j _ => mul_nonneg (ha j) (hZ i j).1),
    add_le_add_right (sum_le_sum fun j _ => mul_le_of_le_one_right (ha j) (hZ i j).2) _⟩

theorem Input.box (h : Input μ a α z) (j) : 0 ≤ z j ∧ z j ≤ 1 := by
  obtain ⟨ht,hp,Z,hZ,hz,_⟩ := h
  rw [← hz]
  exact ⟨sum_nonneg fun i _ => mul_nonneg (hp i) (hZ i j).1,
    (sum_le_sum fun i _ => mul_le_of_le_one_right (hp i) (hZ i j).2).trans_eq ht⟩

/-- The mass of a cell cut off at r is R r i. -/
private theorem partition (S : Finset ℝ) (hs : ∀ s ∈ S, 0 ≤ s ∧ s ≤ 1) :
    ∃ (k : ℕ) (c : ℝ) (U : Fin k → ℝ) (R : ℝ → Fin k → ℝ),
      k ≤ S.card ∧ 0 ≤ c ∧ c ≤ 1 ∧ (∀ s ∈ S, s ≤ c) ∧
      (∀ u : ℝ, 0 ≤ u → (∀ s ∈ S, s ≤ u) → c ≤ u) ∧ (∀ i, U i ∈ S) ∧
      ∀ r : ℝ, 0 ≤ r → (∀ i, 0 ≤ R r i ∧ R r i ≤ R 1 i) ∧
        (∑ i, R r i) = min r c ∧
        ∀ s ∈ S, ∑ i, R r i * (if U i ≤ s then 1 else 0) = min r s := by
  classical
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with rfl|hn
    · refine ⟨0,0,Fin.elim0,fun _ => Fin.elim0,by simp,le_rfl,zero_le_one,
        by simp,fun _ hu _ => hu,fun i => Fin.elim0 i,fun r hr => ?_⟩
      simp [min_eq_right hr]
    let t := S.max' hn
    have ht : t ∈ S := S.max'_mem _
    obtain ⟨ht0,ht1⟩ := hs _ ht
    have hmax (s) (h : s ∈ S) : s ≤ t := S.le_max' s h
    obtain ⟨k,c,U,R,hk,hc0,hc1,_,least,hU,hR⟩ :=
      ih (S.erase t) (erase_ssubset ht) (fun s h => hs _ (mem_of_mem_erase h))
    have hct := least t ht0 (fun _ h => hmax _ (mem_of_mem_erase h))
    refine ⟨k+1,t,Fin.cons t U,fun r => Fin.cons (min r t-min r c) (R r),?_,
      ht0,ht1,hmax,fun _ _ h => h _ ht,?_,fun r hr => ?_⟩
    · rw [card_erase_of_mem ht] at hk
      have := card_pos.mpr hn
      omega
    · intro i
      refine Fin.cases ?_ (fun j => ?_) i
      · simpa using ht
      · simpa using mem_of_mem_erase (hU j)
    obtain ⟨bound,total,cdf⟩ := hR r hr
    refine ⟨fun i => ?_,?_,fun s h => ?_⟩
    · refine Fin.cases ?_ (fun j => ?_) i
      · simp only [Fin.cons_zero,min_eq_right ht1,min_eq_right hc1]
        exact ⟨sub_nonneg.mpr (min_le_min_left _ hct), by
          rcases le_total r c with h|h
          · rw [min_eq_left h,min_eq_left (h.trans hct)]
            linarith
          rw [min_eq_right h]
          linarith [min_le_right r t]⟩
      · simpa using bound j
    · simp [Fin.sum_univ_succ,total]
    · rw [Fin.sum_univ_succ]
      by_cases he : s = t
      · subst s
        have hl (i) : U i ≤ t := hmax _ (mem_of_mem_erase (hU i))
        simp [hl,total]
      have hlt := lt_of_le_of_ne (hmax _ h) he
      simpa [not_le.mpr hlt] using cdf s (mem_erase.mpr ⟨he,h⟩)

/-- Thresholding one uniform variable yields at most d+1 atoms, including ties. -/
theorem staircase (a : ℝ) (α : Fin d → ℝ) (hz : ∀ j, 0 ≤ z j ∧ z j ≤ 1) :
    ∃ ν : Law, Staircase ν a α z := by
  classical
  let S := insert 1 (univ.image z)
  have hs (s) (h : s ∈ S) : 0 ≤ s ∧ s ≤ 1 := by
    rcases mem_insert.mp h with rfl|hs
    · exact ⟨zero_le_one,le_rfl⟩
    obtain ⟨j,_,rfl⟩ := mem_image.mp hs
    exact hz j
  have hj (j) : z j ∈ S := mem_insert_of_mem (mem_image_of_mem _ (mem_univ _))
  obtain ⟨k,c,U,R,hk,_,hc,hm,_,_,hR⟩ := partition S hs
  have he : c = 1 := hc.antisymm (hm _ (mem_insert_self _ _))
  subst c
  let Z (i : Fin k) (j : Fin d) : ℝ := if U i ≤ z j then 1 else 0
  let ν : Law := ⟨k,R 1,fun i => value a α (Z i)⟩
  obtain ⟨hp,ht,hz'⟩ := hR 1 zero_le_one
  refine ⟨ν, ?_, ⟨?_, fun i => (hp i).1, Z, ?_, ?_, fun i => rfl⟩, ?_⟩
  · have hcard : S.card ≤ d+1 :=
      (card_insert_le _ _).trans (Nat.add_le_add_right (card_image_le.trans
        (by simp : (univ : Finset (Fin d)).card ≤ d)) _)
    exact hk.trans hcard
  · exact ht.trans (min_self _)
  · intro i j
    simp only [Z]
    split <;> simp
  · intro j
    exact (hz' _ (hj j)).trans (min_eq_right (hz j).2)
  · intro r hr hr'
    obtain ⟨bound,total,cdf⟩ := hR r hr
    refine ⟨R r,bound,total.trans (min_eq_left hr'),?_⟩
    change ∑ i, R r i * value a α (Z i) = top a α z r
    rw [moment,total,min_eq_left hr']
    exact congrArg (a*r + ·) (sum_congr rfl fun j _ => congrArg (α j * ·) (cdf _ (hj j)))

theorem Input.upper (h : Input μ a α z) (ha : ∀ j, 0 ≤ α j)
    {r y : ℝ} (sel : μ.Select r y) : y ≤ top a α z r := by
  obtain ⟨_,_,Z,hZ,hz,hx⟩ := h
  obtain ⟨p,hp,rfl,rfl⟩ := sel
  simp_rw [hx,moment,top]
  refine add_le_add le_rfl (sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (ha j))
  refine le_min (sum_le_sum fun i _ => mul_le_of_le_one_right (hp i).1 (hZ i j).2) ?_
  rw [← hz]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hp i).2 (hZ i j).1

private theorem select_line {r y : ℝ} (h : μ.Select r y) (s : ℝ) :
    y-r*s ≤ μ.call s := by
  obtain ⟨p,hp,rfl,rfl⟩ := h
  rw [sum_mul,← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_sub]
  exact (mul_le_mul_of_nonneg_left (le_max_left _ _) (hp i).1).trans
    (mul_le_mul_of_nonneg_right (hp i).2 (le_max_right _ _))

/-- The staircase dominates every other affine input law in call order. -/
theorem Staircase.maximal (h : Staircase ν a α z) (ha : ∀ j, 0 ≤ α j)
    (hμ : Input μ a α z) (s : ℝ) : μ.call s ≤ ν.call s := by
  let p (i) := if s ≤ μ.x i then μ.p i else 0
  have hp (i) : 0 ≤ p i ∧ p i ≤ μ.p i := by
    dsimp only [p]
    split <;> simp [hμ.2.1 i]
  let r := ∑ i, p i
  let y := ∑ i, p i * μ.x i
  have hr : 0 ≤ r := sum_nonneg fun i _ => (hp i).1
  have hr' : r ≤ 1 := (sum_le_sum fun i _ => (hp i).2).trans_eq hμ.1
  have e : μ.call s = y-r*s := by
    dsimp only [y,r]
    rw [sum_mul,← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    dsimp only [p]
    split
    · rename_i hi
      rw [max_eq_left (sub_nonneg.mpr hi),mul_sub]
    · rename_i hi
      rw [max_eq_right (sub_nonpos.mpr (le_of_not_ge hi))]
      ring
  rw [e]
  exact (sub_le_sub (hμ.upper ha (r := r) (y := y) ⟨p,hp,rfl,rfl⟩) le_rfl).trans
    (select_line (h.2.2 r hr hr') s)

/-- Finite Strassen theorem, with joint masses rather than a probability measure.
The last identity is the martingale condition for each source atom. -/
def FiniteStrassen : Prop :=
  ∀ (μ ν : Law), (∀ i, 0 ≤ μ.p i) → (∀ j, 0 ≤ ν.p j) → μ.total = 1 → ν.total = 1 →
    (∀ f : ℝ → ℝ, ConvexOn ℝ Set.univ f → μ.expect f ≤ ν.expect f) →
    ∃ γ : Fin μ.size → Fin ν.size → ℝ,
      (∀ i j, 0 ≤ γ i j) ∧ (∀ i, ∑ j, γ i j = μ.p i) ∧
      (∀ j, ∑ i, γ i j = ν.p j) ∧ ∀ i, ∑ j, γ i j * ν.x j = μ.p i * μ.x i

/-- Pull the input vector back through the martingale kernel, with an explicit
fallback inside the box for atoms of mass zero. -/
theorem Input.pullback (hs : FiniteStrassen) (hν : Input ν a α z)
    (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j) (hab : a < b)
    (hμ : μ.Valid a b) (ht : μ.total = 1) (hm : μ.mean = ν.mean)
    (hc : ∀ s, μ.call s ≤ ν.call s) : Input μ a α z := by
  have hle (f : ℝ → ℝ) (hf : ConvexOn ℝ Set.univ f) : μ.expect f ≤ ν.expect f :=
    expect_le_of_call_le hab (hf.subset (Set.subset_univ _) (convex_Icc _ _)) hμ
      (hν.valid ha hb) (ht.trans hν.1.symm) hm hc
  obtain ⟨γ,hγ,row,col,mart⟩ := hs μ ν (fun i => (hμ i).1) hν.2.1 ht hν.1 hle
  obtain ⟨_,_,Z,hZ,hz,hx⟩ := hν
  let W (i) (k) := ∑ j, γ i j * Z j k
  have bound (i k) : 0 ≤ W i k ∧ W i k ≤ μ.p i :=
    ⟨sum_nonneg fun j _ => mul_nonneg (hγ i j) (hZ j k).1,
      (sum_le_sum fun j _ => mul_le_of_le_one_right (hγ i j) (hZ j k).2).trans_eq (row i)⟩
  let X i k := if μ.p i = 0 then (μ.x i-a)/(b-a) else W i k / μ.p i
  have prod (i k) : μ.p i * X i k = W i k := by
    unfold X
    split
    · rename_i h
      rw [h,zero_mul]
      exact (bound i k).1.antisymm ((bound i k).2.trans_eq h)
    · exact mul_div_cancel₀ _ (by assumption)
  refine ⟨ht,fun i => (hμ i).1,X,fun i k => ?_,fun k => ?_,fun i => ?_⟩
  · unfold X
    split
    · exact ⟨div_nonneg (sub_nonneg.mpr (hμ i).2.1) (sub_nonneg.mpr hab.le),
        (div_le_one (sub_pos.mpr hab)).mpr (sub_le_sub (hμ i).2.2 le_rfl)⟩
    · rename_i h
      exact ⟨div_nonneg (bound i k).1 (hμ i).1,
        (div_le_one ((hμ i).1.lt_of_ne (Ne.symm h))).mpr (bound i k).2⟩
  · simp_rw [prod,W]
    rw [sum_comm]
    simp_rw [← sum_mul,col,hz]
  · by_cases h : μ.p i = 0
    · have hsum : ∑ j, α j = b-a := by linarith
      simp only [value,X,h,↓reduceIte,← sum_mul,hsum,mul_div_cancel₀ _ (sub_pos.mpr hab).ne']
      ring
    have e := mart i
    simp_rw [hx,moment,row] at e
    apply mul_left_cancel₀ h
    rw [← e,value,mul_add,mul_sum,mul_comm (μ.p i) a]
    refine congrArg (_ + ·) (sum_congr rfl fun k _ => ?_)
    rw [mul_left_comm (μ.p i),prod]

/-- Interpolate two laws by concatenating their atoms. -/
private theorem between (hμ : μ.Valid a b) (hν : ν.Valid a b)
    (ht : μ.total = 1) (ht' : ν.total = 1) (hm : μ.mean = m) (hm' : ν.mean = m)
    (hc : ∀ s, μ.call s ≤ ν.call s) (hl : μ.expect φ ≤ t) (hu : t ≤ ν.expect φ) :
    ∃ ρ : Law, ρ.size ≤ μ.size+ν.size ∧ ρ.Valid a b ∧ ρ.total = 1 ∧ ρ.mean = m ∧
      (∀ s, μ.call s ≤ ρ.call s ∧ ρ.call s ≤ ν.call s) ∧ ρ.expect φ = t := by
  rcases hl.eq_or_lt with he|hlt
  · exact ⟨μ,Nat.le_add_right _ _,hμ,ht,hm,fun s => ⟨le_rfl,hc s⟩,he⟩
  have hp := sub_pos.mpr (hlt.trans_le hu)
  let r := (t-μ.expect φ)/(ν.expect φ-μ.expect φ)
  have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr hl) hp.le
  have hr' : 0 ≤ 1-r := sub_nonneg.mpr ((div_le_one hp).mpr (by linarith))
  let ρ : Law := ⟨μ.size+ν.size,Fin.append (fun i => (1-r)*μ.p i)
    (fun j => r*ν.p j), Fin.append μ.x ν.x⟩
  have E (f : ℝ → ℝ) : ρ.expect f = (1-r)*μ.expect f+r*ν.expect f := by
    simp [Law.expect,ρ,Fin.sum_univ_add,mul_assoc,mul_sum]
  refine ⟨ρ,le_rfl,?_,?_,?_,?_,?_⟩
  · intro i
    refine Fin.addCases (fun k => ?_) (fun k => ?_) i
    · simpa [ρ] using And.intro (mul_nonneg hr' (hμ k).1) (hμ k).2
    · simpa [ρ] using And.intro (mul_nonneg hr (hν k).1) (hν k).2
  · have e := E (fun _ => 1)
    simp only [Law.expect,mul_one] at e
    unfold Law.total at *
    rw [e,ht,ht']
    ring
  · change ρ.expect (fun x => x) = m
    rw [E]
    change (1-r)*μ.mean+r*ν.mean = m
    rw [hm,hm']
    ring
  · intro s
    have e : ρ.call s = (1-r)*μ.call s+r*ν.call s := E (fun x => max (x-s) 0)
    constructor <;> linarith [mul_le_mul_of_nonneg_left (hc s) hr,
      mul_le_mul_of_nonneg_left (hc s) hr']
  · rw [E]
    have hmul : r*(ν.expect φ-μ.expect φ) = t-μ.expect φ := div_mul_cancel₀ _ hp.ne'
    linarith

private theorem all_strikes (hμ : μ.Valid a b) (hν : ν.Valid a b) (hm : μ.mean = ν.mean)
    (ht : μ.total = ν.total) (h : ∀ s ∈ Set.Icc a b, μ.call s ≤ ν.call s) :
    ∀ s, μ.call s ≤ ν.call s := by
  intro s
  by_cases hx : s < a
  · have e (ρ : Law) (hρ : ρ.Valid a b) : ρ.call s = ρ.mean-ρ.total*s := by
      unfold Law.call Law.mean Law.total
      rw [sum_mul,← sum_sub_distrib]
      refine sum_congr rfl fun i _ => ?_
      rw [max_eq_left (sub_nonneg.mpr (hx.le.trans (hρ i).2.1)),mul_sub]
    rw [e μ hμ,e ν hν,hm,ht]
  by_cases hy : b < s
  · have e (ρ : Law) (hρ : ρ.Valid a b) : ρ.call s = 0 := by
      refine sum_eq_zero fun i _ => ?_
      rw [max_eq_right (sub_nonpos.mpr ((hρ i).2.2.trans hy.le)),mul_zero]
    rw [e μ hμ,e ν hν]
  exact h _ ⟨le_of_not_gt hx,le_of_not_gt hy⟩

/-- Graph representation with an actual vector of independent leaves at each atom. -/
def Joint (μ : Law) (a : ℝ) (α z : Fin d → ℝ) (m : ℝ) (q w : Fin n → ℝ) : Prop :=
  Input μ a α z ∧ μ.mean = m ∧
    ∃ Y : Fin μ.size → Fin n → ℝ, (∀ i j, 0 ≤ Y i j ∧ Y i j ≤ 1) ∧
      (∀ j, ∑ i, μ.p i * Y i j = q j) ∧ ∀ j, ∑ i, μ.p i * Y i j * μ.x i = w j

theorem joint_iff (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j) :
    Joint μ a α z m q w ↔ Input μ a α z ∧ μ.Fits a b m q w := by
  constructor
  · rintro ⟨h,hm,Y,hY,hq,hw⟩
    exact ⟨h,h.valid ha hb,h.1,hm,fun j => ⟨fun i => μ.p i * Y i j,
      fun i => ⟨mul_nonneg (h.2.1 i) (hY i j).1,
        mul_le_of_le_one_right (h.2.1 i) (hY i j).2⟩,hq j,hw j⟩⟩
  · rintro ⟨h,_,_,hm,sel⟩
    unfold Law.Select at sel
    choose r hr hq hw using sel
    let Y i j := r j i / μ.p i
    have he (i j) : μ.p i * Y i j = r j i := by
      rcases (h.2.1 i).eq_or_lt with hz|hp
      · rw [← hz,zero_mul]
        exact (hr j i).1.antisymm ((hr j i).2.trans_eq hz.symm)
      exact mul_div_cancel₀ _ hp.ne'
    refine ⟨h,hm,Y,fun i j => ?_,fun j => ?_,fun j => ?_⟩
    · rcases (h.2.1 i).eq_or_lt with hz|hp
      · simp [Y,← hz]
      exact ⟨div_nonneg (hr j i).1 hp.le,(div_le_one hp).mpr (hr j i).2⟩
    · simp_rw [he,hq]
    · simp_rw [he,hw]

theorem Joint.necessary (h : Joint μ a α z m q w) (ha : ∀ j, 0 ≤ α j)
    (hb : b = a + ∑ j, α j) :
    (∀ j, 0 ≤ z j ∧ z j ≤ 1) ∧ m = value a α z ∧ Bounds a b m q w :=
  ⟨h.1.box,h.2.1.symm.trans h.1.mean,((joint_iff ha hb).mp h).2.bounds⟩

private theorem lift_of_order (hμ : μ.Fits a b m q w) (valid : ν.Valid a b)
    (total : ν.total = 1) (mean : ν.mean = m) (order : ∀ s, μ.call s ≤ ν.call s) :
    ν.Fits a b m q w := by
  have hq (j) : 0 ≤ q j ∧ q j ≤ 1 := ⟨(hμ.bounds.2.2 j).1,(hμ.bounds.2.2 j).2.1⟩
  refine (Law.fits_iff valid total mean hq).mpr (fun s j => ?_)
  obtain ⟨h₀,h₁⟩ := (hμ.lower s).2.2 j
  exact ⟨h₀.trans (order s),h₁.trans (order s)⟩

/-- The call inequalities alone characterize the projection, with the staircase
itself as a witness. No coupling theorem is needed. -/
theorem call_projection (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j)
    (hm : m = value a α z) (hμ : μ.Fits a b m q w) (env : μ.Envelope m q w)
    (hν : Staircase ν a α z) :
    (∃ ρ : Law, Joint ρ a α z m q w) ↔ ∀ s ∈ Set.Icc a b, μ.call s ≤ ν.call s := by
  constructor
  · rintro ⟨ρ,hρ⟩ s _
    have fit := ((joint_iff ha hb).mp hρ).2
    exact ((env s _).mpr (fit.lower s)).trans (hν.maximal ha hρ.1 s)
  · intro hc
    have hv := hν.2.1.valid ha hb
    have ht := hν.2.1.1
    have hmean := hν.2.1.mean.trans hm.symm
    have ord := all_strikes hμ.1 hv (hμ.2.2.1.trans hmean.symm) (hμ.2.1.trans ht.symm) hc
    exact ⟨ν,(joint_iff ha hb).mpr ⟨hν.2.1,lift_of_order hμ hv ht hmean ord⟩⟩

/-- Every joint law lies in the anchor interval, independently of Strassen. -/
theorem Joint.interval {ρ : Law} (hρ : Joint ρ a α z m q w)
    (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j) (hab : a < b)
    (hμ : μ.Fits a b m q w) (env : μ.Envelope m q w) (hν : Staircase ν a α z)
    (hf : ConvexOn ℝ (Set.Icc a b) φ) :
    μ.expect φ ≤ ρ.expect φ ∧ ρ.expect φ ≤ ν.expect φ := by
  obtain ⟨hi,fit⟩ := (joint_iff ha hb).mp hρ
  exact ⟨expect_le_of_call_le hab hf hμ.1 fit.1 (hμ.2.1.trans fit.2.1.symm)
    (hμ.2.2.1.trans fit.2.2.1.symm) (fun s => (env s _).mpr (fit.lower s)),
    expect_le_of_call_le hab hf fit.1 (hν.2.1.valid ha hb) (fit.2.1.trans hν.2.1.1.symm)
      (hi.mean.trans hν.2.1.mean.symm) (hν.maximal ha hi)⟩

/-- At fixed input and leaf moments, the entire interval and the support bound.
The finite Strassen premise is used only to pull a mixed law back to the input box. -/
theorem affine (hs : FiniteStrassen) (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j)
    (hab : a < b) (hz : ∀ j, 0 ≤ z j ∧ z j ≤ 1) (hm : m = value a α z)
    (hB : Bounds a b m q w) :
    ∃ μ ν : Law, μ.size ≤ n+1 ∧ μ.Fits a b m q w ∧
      μ.Envelope m q w ∧ Staircase ν a α z ∧
      ((∃ ρ : Law, Joint ρ a α z m q w) ↔ ∀ s ∈ Set.Icc a b, μ.call s ≤ ν.call s) ∧
      ∀ φ : ℝ → ℝ, ConvexOn ℝ (Set.Icc a b) φ → ∀ t : ℝ,
        ((∃ ρ : Law, Joint ρ a α z m q w ∧ ρ.expect φ = t) →
          (∀ s ∈ Set.Icc a b, μ.call s ≤ ν.call s) ∧ μ.expect φ ≤ t ∧ t ≤ ν.expect φ) ∧
        (((∀ s ∈ Set.Icc a b, μ.call s ≤ ν.call s) ∧ μ.expect φ ≤ t ∧ t ≤ ν.expect φ) →
          ∃ ρ : Law, ρ.size ≤ d+n+2 ∧ Joint ρ a α z m q w ∧ ρ.expect φ = t) := by
  obtain ⟨μ,hk,hμ,env⟩ := small_law hB
  obtain ⟨ν,hν⟩ := staircase a α hz
  have hv := hν.2.1.valid ha hb
  have ht := hν.2.1.1
  have hmean := hν.2.1.mean.trans hm.symm
  have bridge := all_strikes hμ.1 hv (hμ.2.2.1.trans hmean.symm) (hμ.2.1.trans ht.symm)
  have proj := call_projection ha hb hm hμ env hν
  refine ⟨μ,ν,hk,hμ,env,hν,proj,fun f hf t => ⟨?_,?_⟩⟩
  · rintro ⟨ρ,hρ,rfl⟩
    exact ⟨proj.mp ⟨ρ,hρ⟩,hρ.interval ha hb hab hμ env hν hf⟩
  · rintro ⟨hc,hl,hu⟩
    obtain ⟨ρ,hsize,valid,total,mean,order,he⟩ :=
      between hμ.1 hv hμ.2.1 ht hμ.2.2.1 hmean (bridge hc) hl hu
    have hn := hν.1
    refine ⟨ρ,by omega,(joint_iff ha hb).mpr ⟨hν.2.1.pullback hs ha hb hab valid total
      (mean.trans hmean.symm) (fun s => (order s).2),?_⟩,he⟩
    exact lift_of_order hμ valid total mean (fun s => (order s).1)

/-- Upper bounds on the complementary leaf are the expanded McCormick lower bounds. -/
theorem lower_eq (a : ℝ) (α z : Fin d → ℝ) (r : ℝ) :
    value a α z - top a α z (1-r) = a*r + ∑ j, α j * max 0 (z j+r-1) := by
  have he (j) : z j - min (1-r) (z j) = max 0 (z j+r-1) := by
    rcases le_total (1-r) (z j) with h|h
    · rw [min_eq_left h,max_eq_right (by linarith)]
      ring
    rw [min_eq_right h,max_eq_left (by linarith),sub_self]
  simp_rw [← he,mul_sub,sum_sub_distrib]
  unfold value top
  ring

/-- Projection dropping the anchor, with no Strassen premise. All leaves use the
same staircase witness. -/
theorem projection (ha : ∀ j, 0 ≤ α j) (hz : ∀ j, 0 ≤ z j ∧ z j ≤ 1)
    (hm : m = value a α z) :
    (∃ μ : Law, Joint μ a α z m q w) ↔
      ∀ j, 0 ≤ q j ∧ q j ≤ 1 ∧
        a*q j + (∑ k, α k * max 0 (z k + q j - 1)) ≤ w j ∧ w j ≤ top a α z (q j) := by
  let b := a+∑ j, α j
  have hb : b = a+∑ j, α j := rfl
  constructor
  · rintro ⟨ρ,hρ⟩ j
    obtain ⟨hin,hfit⟩ := (joint_iff ha hb).mp hρ
    obtain ⟨hj,hj',_⟩ := hfit.bounds.2.2 j
    refine ⟨hj,hj',?_,hin.upper ha (hfit.2.2.2 j)⟩
    have sel : ρ.Select (1-q j) (m-w j) := by
      obtain ⟨p,hp,he,he'⟩ := hfit.2.2.2 j
      refine ⟨fun i => ρ.p i - p i, fun i => ?_, ?_, ?_⟩
      · exact ⟨sub_nonneg.mpr (hp i).2, sub_le_self _ (hp i).1⟩
      · rw [sum_sub_distrib,he]
        exact congrArg (· - q j) hfit.2.1
      · simp_rw [sub_mul,sum_sub_distrib,he']
        exact congrArg (· - w j) hfit.2.2.1
    rw [← lower_eq, ← hm]
    linarith [hin.upper ha sel]
  · intro h
    obtain ⟨ν,hν⟩ := staircase a α hz
    have hq (j) : 0 ≤ q j ∧ q j ≤ 1 := ⟨(h j).1,(h j).2.1⟩
    refine ⟨ν,(joint_iff ha hb).mpr ⟨hν.2.1, (Law.fits_iff (hν.2.1.valid ha hb) hν.2.1.1
      (hν.2.1.mean.trans hm.symm) hq).mpr ?_⟩⟩
    intro s j
    obtain ⟨hq₀,hq₁,hlo,hhi⟩ := h j
    rw [← lower_eq,← hm] at hlo
    exact ⟨(sub_le_sub hhi le_rfl).trans (select_line (hν.2.2 _ hq₀ hq₁) s),
      (sub_le_sub (by linarith : m-w j ≤ top a α z (1-q j)) le_rfl).trans
        (select_line (hν.2.2 _ (by linarith) (by linarith)) s)⟩


/-- The continuous family of call comparisons can be tested just at a, b,
and the atoms of the upper law. -/
theorem finite_strikes (hμ : μ.Valid a b) (hν : ν.Valid a b) (hab : a ≤ b) :
    (∀ s ∈ Set.Icc a b, μ.call s ≤ ν.call s) ↔
      ∀ s ∈ insert a (insert b (univ.image ν.x)), μ.call s ≤ ν.call s := by
  classical
  constructor
  · intro h s hs
    apply h
    rcases mem_insert.mp hs with rfl|hs
    · exact ⟨le_rfl,hab⟩
    rcases mem_insert.mp hs with rfl|hs
    · exact ⟨hab,le_rfl⟩
    obtain ⟨i,_,rfl⟩ := mem_image.mp hs
    exact (hν i).2
  intro h s hs
  let T := insert a (insert b (univ.image ν.x))
  let L := T.filter fun u => u ≤ s
  let H := T.filter fun u => s ≤ u
  have hL : L.Nonempty := ⟨a,mem_filter.mpr ⟨mem_insert_self _ _,hs.1⟩⟩
  have hH : H.Nonempty := ⟨b,mem_filter.mpr ⟨mem_insert_of_mem (mem_insert_self _ _),hs.2⟩⟩
  let l := L.max' hL
  let u := H.min' hH
  have ⟨hl,ls⟩ : l ∈ T ∧ l ≤ s := mem_filter.mp (L.max'_mem hL)
  have ⟨hu,su⟩ : u ∈ T ∧ s ≤ u := mem_filter.mp (H.min'_mem hH)
  rcases ls.eq_or_lt with he|hlt
  · exact he ▸ h l hl
  have pos := sub_pos.mpr (hlt.trans_le su)
  have outside (i) : ν.x i ≤ l ∨ u ≤ ν.x i := by
    have hx : ν.x i ∈ T := mem_insert_of_mem (mem_insert_of_mem
      (mem_image_of_mem _ (mem_univ i)))
    rcases le_total (ν.x i) s with h|h
    · exact Or.inl (L.le_max' _ (mem_filter.mpr ⟨hx,h⟩))
    exact Or.inr (H.min'_le _ (mem_filter.mpr ⟨hx,h⟩))
  apply le_of_mul_le_mul_left _ pos
  calc
    (u-l)*μ.call s ≤ (u-s)*μ.call l+(s-l)*μ.call u := by
      simp only [Law.call,mul_sum,← sum_add_distrib]
      refine sum_le_sum fun i _ => ?_
      rw [mul_left_comm, mul_left_comm (u-s), mul_left_comm (s-l), ← mul_add]
      apply mul_le_mul_of_nonneg_left _ (hμ i).1
      rcases max_choice (μ.x i-s) 0 with h|h <;> rw [h]
      · linarith [mul_le_mul_of_nonneg_left (le_max_left (μ.x i-l) 0) (sub_nonneg.mpr su),
          mul_le_mul_of_nonneg_left (le_max_left (μ.x i-u) 0) (sub_nonneg.mpr ls)]
      · linarith [mul_le_mul_of_nonneg_left (le_max_right (μ.x i-l) 0) (sub_nonneg.mpr su),
          mul_le_mul_of_nonneg_left (le_max_right (μ.x i-u) 0) (sub_nonneg.mpr ls)]
    _ ≤ (u-s)*ν.call l+(s-l)*ν.call u := add_le_add
      (mul_le_mul_of_nonneg_left (h _ hl) (sub_nonneg.mpr su))
      (mul_le_mul_of_nonneg_left (h _ hu) (sub_nonneg.mpr ls))
    _ = (u-l)*ν.call s := by
      simp only [Law.call,mul_sum,← sum_add_distrib]
      refine sum_congr rfl fun i _ => ?_
      rcases outside i with hi|hi
      · rw [max_eq_right (sub_nonpos.mpr hi), max_eq_right (sub_nonpos.mpr (hi.trans (ls.trans su))),
          max_eq_right (sub_nonpos.mpr (hi.trans ls))]
        ring
      · rw [max_eq_left (sub_nonneg.mpr ((ls.trans su).trans hi)), max_eq_left (sub_nonneg.mpr hi),
          max_eq_left (sub_nonneg.mpr (su.trans hi))]
        ring

end

end Minlp.AffineLaws
