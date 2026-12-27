module

public import Minlp.AnchorEnvelope

@[expose] public section

/-!
# Rational supporting inequalities for the reciprocal anchor

At each positive-mass atom of the minimizing law we use a tangent to the
reciprocal. Adjacent tangents meet at a rational strike. Their upper envelope
is an affine function plus nonnegative rational multiples of calls. Replacing
each call by an active leaf line gives a globally valid lower inequality,
tight at the candidate leaf data. On the integer interval each strike only
needs the two adjacent integer calls, regardless of the width of the interval.
-/

namespace Minlp.AnchorEnvelope.Reciprocal
noncomputable section
open Finset

/-- A continuous convex broken line with rational coefficients and at most
the indicated number of slope changes. -/
inductive Hinges : ℕ → (ℝ → ℝ) → Prop
  | affine (a b : ℚ) : Hinges 0 (fun x => (a : ℝ) + (b : ℝ)*x)
  | step {k h} (hh : Hinges k h) (d s : ℚ) (hd : 0 ≤ d) :
      Hinges (k+1) (fun x => h x + (d : ℝ)*max (x-(s : ℝ)) 0)

private def tangent (p : ℚ) (x : ℝ) := (2/(p : ℝ)) + (-1/(p : ℝ)^2)*x

private theorem tangent_le {p : ℚ} (hp : 0 < p) {x : ℝ} (hx : 0 < x) :
    tangent p x ≤ 1/x := by
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  unfold tangent
  field_simp
  nlinarith [sq_nonneg (x - p)]

private theorem tangents (S : Finset ℚ) (hs : ∀ p ∈ S, 0 < p) :
    ∃ k ≤ S.card, ∃ h, Hinges k h ∧ (∀ x : ℝ, 0 < x → h x ≤ 1/x) ∧
      (∀ p ∈ S, h p = 1/(p : ℝ)) ∧
      (∀ p ∈ S, (∀ q ∈ S, q ≤ p) → ∀ x : ℝ, p ≤ x → h x = tangent p x) := by
  induction S using Finset.induction_on_max with
  | empty =>
    refine ⟨0,by simp,_,.affine 0 0,fun x hx => ?_,by simp,by simp⟩
    simpa using (one_div_pos.mpr hx).le
  | insert p S hlt ih =>
    have hp := hs p (mem_insert_self _ _)
    have hp' : (0 : ℝ) < p := by exact_mod_cast hp
    have heq : tangent p p = 1/(p : ℝ) := by unfold tangent; field_simp; ring
    have last (h : ℝ → ℝ) (hh : ∀ x : ℝ, p ≤ x → h x = tangent p x)
        (q) (hq : q ∈ insert p S) (hu : ∀ r ∈ insert p S, r ≤ q) :
        ∀ x : ℝ, q ≤ x → h x = tangent q x := by
      have : q = p := le_antisymm ((mem_insert.mp hq).elim le_of_eq fun h => (hlt _ h).le)
        (hu _ (mem_insert_self _ _))
      rwa [this]
    rcases S.eq_empty_or_nonempty with rfl | hn
    · refine ⟨0,Nat.zero_le _,tangent p,?_,fun _ => tangent_le hp,?_,last _ (fun _ _ => rfl)⟩
      · convert Hinges.affine (2/p) (-1/p^2) using 1
        funext x
        unfold tangent
        push_cast
        ring
      · simpa using heq
    have hs' : ∀ q ∈ S, 0 < q := fun q hq => hs _ (mem_insert_of_mem hq)
    obtain ⟨k,hk,h,hh,hl,hS,ht⟩ := ih hs'
    let q := S.max' hn
    have hq : q ∈ S := max'_mem _ hn
    have hq' := hs' q hq
    have hqp := hlt q hq
    let s := 2*p*q/(p+q)
    let d := 1/q^2-1/p^2
    have hd : 0 ≤ d := sub_nonneg.mpr (one_div_le_one_div_of_le (by positivity)
      (by nlinarith))
    have hqs : q ≤ s := (le_div_iff₀ (add_pos hp hq')).mpr (by nlinarith)
    have hsp : s ≤ p := (div_le_iff₀ (add_pos hp hq')).mpr (by nlinarith)
    let g (x : ℝ) := h x + (d : ℝ)*max (x-(s : ℝ)) 0
    have h₁ (x : ℝ) (hx : x ≤ s) : g x = h x := by
      simp [g,max_eq_right (sub_nonpos.mpr hx)]
    have h₂ (x : ℝ) (hx : s ≤ x) : g x = tangent p x := by
      have hq'' : (0 : ℝ) < q := by exact_mod_cast hq'
      unfold g
      rw [max_eq_left (sub_nonneg.mpr hx),
        ht q hq (fun _ hr => le_max' _ _ hr) x ((Rat.cast_le.mpr hqs).trans hx)]
      unfold d s tangent
      push_cast
      field_simp
      ring
    have h₃ (x : ℝ) (hx : p ≤ x) := h₂ x ((Rat.cast_le.mpr hsp).trans hx)
    refine ⟨k+1,?_,g,.step hh d s hd,fun x hx => ?_,fun r hr => ?_,last g h₃⟩
    · rw [card_insert_of_notMem (fun h => (hlt p h).false)]
      omega
    · rcases le_total x (s : ℝ) with hxs | hxs
      · rw [h₁ _ hxs]
        exact hl _ hx
      · rw [h₂ _ hxs]
        exact tangent_le hp hx
    · rcases mem_insert.mp hr with rfl | hr
      · exact (h₃ _ le_rfl).trans heq
      · rw [h₁ _ (Rat.cast_le.mpr ((le_max' _ _ hr).trans hqs))]
        exact hS _ hr

variable {n : ℕ}

/-- Rational affine expressions on the ambient coordinates, including the
constant term. Coefficients are shared by the candidate and every hull point. -/
inductive AffineQ : (Point n → ℝ) → Prop
  | const (a : ℚ) : AffineQ (fun _ => (a : ℝ))
  | mean : AffineQ (fun z => z.1)
  | anchor : AffineQ (fun z => z.2.1)
  | mass (j : Fin n) : AffineQ (fun z => z.2.2.1 j)
  | moment (j : Fin n) : AffineQ (fun z => z.2.2.2 j)
  | add {f g} (hf : AffineQ f) (hg : AffineQ g) : AffineQ (fun z => f z + g z)
  | sub {f g} (hf : AffineQ f) (hg : AffineQ g) : AffineQ (fun z => f z - g z)
  | scale (a : ℚ) {f} (hf : AffineQ f) : AffineQ (fun z => (a : ℝ)*f z)

theorem AffineQ.zero : AffineQ (n := n) (fun _ => 0) := by simpa using AffineQ.const (n := n) 0
theorem AffineQ.one : AffineQ (n := n) (fun _ => 1) := by simpa using AffineQ.const (n := n) 1

/-- A rational supporting expression for each rational strike. -/
def Supports (μ : Law) (z : Point n) (a b : ℝ) (P : Law → Prop) : Prop :=
  ∀ s : ℚ, ∃ f, AffineQ (n := n) f ∧ f z = μ.call s ∧
    ∀ (y : Point n) (ν : Law), ν.Fits a b y.1 y.2.2.1 y.2.2.2 → P ν → f y ≤ ν.call s

private abbrev Line (n : ℕ) := Option (Option (Fin n × Bool))

private def line (s : ℚ) : Line n → Point n → ℝ
  | none => fun _ => 0
  | some none => fun z => z.1 - (s : ℝ)
  | some (some (j,false)) => fun z => z.2.2.2 j - (s : ℝ)*z.2.2.1 j
  | some (some (j,true)) => fun z => z.1 - z.2.2.2 j - (s : ℝ)*(1-z.2.2.1 j)

private theorem affine_line (s : ℚ) : ∀ i : Line n, AffineQ (line s i)
  | none => .zero
  | some none => .sub .mean (.const s)
  | some (some (j,false)) => .sub (.moment j) (.scale s (.mass j))
  | some (some (j,true)) => .sub (.sub .mean (.moment j)) (.scale s (.sub .one (.mass j)))

private theorem lines_le (s : ℚ) (z : Point n) (c : ℝ) :
    (∀ i : Line n, line s i z ≤ c) ↔ 0 ≤ c ∧ z.1-s ≤ c ∧ ∀ j,
      z.2.2.2 j-z.2.2.1 j*s ≤ c ∧ z.1-z.2.2.2 j-(1-z.2.2.1 j)*s ≤ c := by
  simp only [Line,Option.forall,Prod.forall,Bool.forall_bool,line,mul_comm]

variable {μ : Law} {z : Point n} {a b : ℝ} {P : Law → Prop}

theorem supports (he : μ.Envelope z.1 z.2.2.1 z.2.2.2) (a b : ℝ) :
    Supports μ z a b (fun _ => True) := by
  intro s
  obtain ⟨i,_,hi⟩ := exists_max_image univ (fun i : Line n => line s i z) univ_nonempty
  refine ⟨line s i,affine_line s i,le_antisymm ?_ ?_,fun y ν hf _ => ?_⟩
  · exact (lines_le s z _).mpr ((he s _).mp le_rfl) i
  · exact (he s _).mpr ((lines_le s z _).mp (fun j => hi j (mem_univ j)))
  · exact (lines_le s y _).mpr (hf.lower _) i

theorem rounded_supports (he : μ.Envelope z.1 z.2.2.1 z.2.2.2) (hv : μ.Valid a b) :
    Supports μ.rounded z a b Law.Integral := by
  intro s
  let k := ⌊(s : ℝ)⌋
  let r := s - (k : ℚ)
  have hr : (r : ℝ) = frac s := by simp only [r,frac,k,Rat.cast_sub,Rat.cast_intCast]
  have hr₀ : 0 ≤ frac s := sub_nonneg.mpr (Int.floor_le _)
  have hr₁ : 0 ≤ 1-frac s := by unfold frac; linarith [Int.lt_floor_add_one (s : ℝ)]
  have atInt (i : ℤ) : ∃ f, AffineQ (n := n) f ∧ f z = μ.rounded.call i ∧
      ∀ (y : Point n) (ν : Law), ν.Fits a b y.1 y.2.2.1 y.2.2.2 → f y ≤ ν.call i := by
    obtain ⟨f,hf,hz,hy⟩ := supports he a b (i : ℚ)
    rw [(Law.rounded_call hv).2]
    exact ⟨f,hf,by simpa using hz,fun y ν h => by simpa using hy y ν h trivial⟩
  obtain ⟨f,hf,hfz,hfy⟩ := atInt k
  obtain ⟨g,hg,hgz,hgy⟩ := atInt (k+1)
  refine ⟨_,.add (.scale (1-r) hf) (.scale r hg),?_,fun y ν hν hi => ?_⟩
  · rw [integral_call μ.rounded_integral, hfz,hgz,Rat.cast_sub,Rat.cast_one,hr,
      Int.cast_add,Int.cast_one]
  · rw [integral_call hi,Rat.cast_sub,Rat.cast_one,hr]
    exact add_le_add (mul_le_mul_of_nonneg_left (hfy y ν hν) hr₁)
      (mul_le_mul_of_nonneg_left (by simpa [k] using hgy y ν hν) hr₀)

private theorem affine_expect {y : Point n} (hf : μ.Fits a b y.1 y.2.2.1 y.2.2.2)
    (r t : ℚ) :
    μ.expect (fun x => (r : ℝ) + (t : ℝ)*x) = (r : ℝ) + (t : ℝ)*y.1 := by
  have hu (i) : μ.p i * ((r : ℝ) + (t : ℝ)*μ.x i) =
      μ.p i * r + (t : ℝ) * (μ.p i*μ.x i) := by ring
  unfold Law.expect
  simp only [hu,sum_add_distrib,← sum_mul,← mul_sum]
  change μ.total*r + (t : ℝ)*μ.mean = _
  rw [hf.2.1,hf.2.2.1,one_mul]

private theorem step_expect (ν : Law) (h : ℝ → ℝ) (d s : ℚ) :
    ν.expect (fun x => h x + (d : ℝ)*max (x-(s : ℝ)) 0) =
      ν.expect h + (d : ℝ)*ν.call s := by
  unfold Law.expect Law.call
  rw [mul_sum,← sum_add_distrib]
  exact sum_congr rfl (fun i _ => by ring)

theorem Supports.hinges (hs : Supports μ z a b P)
    (hm : μ.Fits a b z.1 z.2.2.1 z.2.2.2) {k h} (hh : Hinges k h) :
    ∃ f, AffineQ (n := n) f ∧ f z = μ.expect h ∧
      ∀ (y : Point n) (ν : Law), ν.Fits a b y.1 y.2.2.1 y.2.2.2 → P ν → f y ≤ ν.expect h := by
  induction hh with
  | affine r t =>
    exact ⟨_,.add (.const r) (.scale t .mean),(affine_expect (y := z) hm r t).symm,
      fun y ν hf _ => (affine_expect (y := y) hf r t).symm.le⟩
  | step _ d s hd ih =>
    obtain ⟨f,hf,hfz,hfy⟩ := ih
    obtain ⟨g,hg,hgz,hgy⟩ := hs s
    refine ⟨_,.add hf (.scale d hg),?_,fun y ν hν hp => ?_⟩
    · rw [step_expect,hfz,hgz]
    · rw [step_expect]
      exact add_le_add (hfy y ν hν hp)
        (mul_le_mul_of_nonneg_left (hgy y ν hν hp) (Rat.cast_nonneg.mpr hd))

/-- Lifting a tight rational piecewise-linear minorant through the minimizing
law gives a rational supporting inequality in the original coordinates. -/
theorem Supports.lower {φ : ℝ → ℝ} (hs : Supports μ z a b P)
    (hm : μ.Fits a b z.1 z.2.2.1 z.2.2.2) {k h} (hh : Hinges k h)
    (hl : ∀ x ∈ Set.Icc a b, h x ≤ φ x) (ht : ∀ i, 0 < μ.p i → h (μ.x i) = φ (μ.x i)) :
    ∃ f, AffineQ (n := n) f ∧ f z = μ.expect φ ∧
      ∀ (y : Point n) (ν : Law), ν.Fits a b y.1 y.2.2.1 y.2.2.2 → P ν → f y ≤ ν.expect φ := by
  obtain ⟨f,hf,hfz,hfy⟩ := hs.hinges hm hh
  refine ⟨f,hf,hfz.trans ?_,fun y ν hν hp => (hfy y ν hν hp).trans ?_⟩
  · refine sum_congr rfl fun i _ => ?_
    rcases (hm.1 i).1.eq_or_lt with he | hp
    · simp [← he]
    · rw [ht i hp]
  · exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
      (hl _ (hν.1 i).2) (hν.1 i).1

/-- A rational reciprocal minorant with at most one hinge per atom. -/
theorem reciprocal_hinges (ha : 0 < a) (hv : μ.Valid a b)
    (hr : ∀ i, 0 < μ.p i → ∃ x : ℚ, μ.x i = (x : ℝ)) :
    ∃ k ≤ μ.size, ∃ h, Hinges k h ∧ (∀ x ∈ Set.Icc a b, h x ≤ 1/x) ∧
      ∀ i, 0 < μ.p i → h (μ.x i) = 1/μ.x i := by
  classical
  let I := {i : Fin μ.size // 0 < μ.p i}
  let r (i : I) := (hr i i.property).choose
  have eq (i : I) : μ.x i = (r i : ℝ) := (hr i i.property).choose_spec
  let S := univ.image r
  have hs : ∀ p ∈ S, 0 < p := by
    intro p hp
    obtain ⟨i,_,rfl⟩ := mem_image.mp hp
    have hx := ha.trans_le (hv i).2.1
    rw [eq i] at hx
    exact_mod_cast hx
  obtain ⟨k,hk,h,hh,hl,ht,_⟩ := tangents S hs
  refine ⟨k,hk.trans (card_image_le.trans ?_),h,hh,
    fun x hx => hl _ (ha.trans_le hx.1),fun i hi => ?_⟩
  · rw [card_univ]
    simpa using (Fintype.card_le_of_injective (Subtype.val : I → Fin μ.size)
      Subtype.val_injective)
  · rw [eq ⟨i,hi⟩]
    exact ht _ (mem_image_of_mem _ (mem_univ _))

end
end Minlp.AnchorEnvelope.Reciprocal
