module

public import Minlp.AnchorReciprocal
public import Minlp.AnchorRationalLaw

@[expose] public section

/-!
# Strict rational separation on both reciprocal domains

A failed linear bound or secant gives a rational cut directly. If these all
pass, the only possible rejection is below the minimizing expectation.
A tight piecewise-linear minorant at its atoms then gives a strict cut.
-/

namespace Minlp.AnchorEnvelope.Reciprocal
noncomputable section

variable {n : ℕ} {G : Set (Point n)} {z : Point n} {a b : ℝ}

def Separated (G : Set (Point n)) (z : Point n) : Prop :=
  ∃ f, AffineQ (n := n) f ∧ (∀ y ∈ G, f y ≤ 0) ∧ 0 < f z

theorem passes (h : ¬ Separated G z) {f g : Point n → ℝ}
    (hf : AffineQ f) (hg : AffineQ g) (hv : ∀ y ∈ G, f y ≤ g y) : f z ≤ g z := by
  by_contra! he
  exact h ⟨_,.sub hf hg,fun y hy => sub_nonpos.mpr (hv y hy),sub_pos.mpr he⟩

theorem passes_bounds (h : ¬ Separated G z)
    (haq : ∃ p : ℚ, a = (p : ℝ)) (hbq : ∃ p : ℚ, b = (p : ℝ))
    (hb : ∀ y ∈ G, Bounds a b y.1 y.2.2.1 y.2.2.2) :
    Bounds a b z.1 z.2.2.1 z.2.2.2 := by
  obtain ⟨r,rfl⟩ := haq
  obtain ⟨s,rfl⟩ := hbq
  refine ⟨passes h (.const r) .mean (fun y hy => (hb y hy).1),
    passes h .mean (.const s) (fun y hy => (hb y hy).2.1),fun j => ?_⟩
  have hj (y) (hy : y ∈ G) := (hb y hy).2.2 j
  exact ⟨passes h .zero (.mass j) (fun y hy => (hj y hy).1),
    passes h (.mass j) .one (fun y hy => (hj y hy).2.1),
    passes h (.scale r (.mass j)) (.moment j) (fun y hy => (hj y hy).2.2.1),
    passes h (.moment j) (.scale s (.mass j)) (fun y hy => (hj y hy).2.2.2.1),
    passes h (.scale r (.sub .one (.mass j))) (.sub .mean (.moment j))
      (fun y hy => (hj y hy).2.2.2.2.1),
    passes h (.sub .mean (.moment j)) (.scale s (.sub .one (.mass j)))
      (fun y hy => (hj y hy).2.2.2.2.2)⟩

private theorem affine_secant (ha : 0 < a) (hab : a < b)
    (haq : ∃ p : ℚ, a = (p : ℝ)) (hbq : ∃ p : ℚ, b = (p : ℝ)) :
    AffineQ (n := n) (fun y => secantValue a b y.1 (fun x => 1/x)) := by
  obtain ⟨r,rfl⟩ := haq
  obtain ⟨s,rfl⟩ := hbq
  convert AffineQ.scale (n := n) (1/(r*s)) (.sub (.const (r+s)) .mean) using 1
  funext y
  rw [(reciprocal ha hab).2]
  push_cast
  ring

private theorem separate {P : Law → Prop} (ha : 0 < a) (hab : a < b)
    (haq : ∃ p : ℚ, a = (p : ℝ)) (hbq : ∃ p : ℚ, b = (p : ℝ))
    (hG : ∀ y ∈ G, Bounds a b y.1 y.2.2.1 y.2.2.2 ∧
      y.2.1 ≤ secantValue a b y.1 (fun x => 1/x) ∧
      ∃ ν : Law, ν.Fits a b y.1 y.2.2.1 y.2.2.2 ∧ P ν ∧ ν.expect (fun x => 1/x) ≤ y.2.1)
    (hmin : Bounds a b z.1 z.2.2.1 z.2.2.2 → ∃ μ : Law,
      μ.Fits a b z.1 z.2.2.1 z.2.2.2 ∧ Supports μ z a b P ∧
      (∀ i, 0 < μ.p i → ∃ x : ℚ, μ.x i = (x : ℝ)) ∧
      (μ.expect (fun x => 1/x) ≤ z.2.1 ∧ z.2.1 ≤ secantValue a b z.1 (fun x => 1/x) → z ∈ G))
    (hz : z ∉ G) : Separated G z := by
  by_contra h
  obtain ⟨μ,hf,hs,hr,hin⟩ := hmin (passes_bounds h haq hbq (fun y hy => (hG y hy).1))
  obtain ⟨_,_,_,hh,hl,ht⟩ := reciprocal_hinges ha hf.1 hr
  obtain ⟨f,hf',he,hv⟩ := hs.lower (φ := fun x => 1/x) hf hh hl ht
  apply hz
  apply hin
  refine ⟨?_,passes h .anchor (affine_secant ha hab haq hbq) (fun y hy => (hG y hy).2.1)⟩
  rw [← he]
  apply passes h hf' .anchor
  intro y hy
  obtain ⟨ν,hν,hP,hle⟩ := (hG y hy).2.2
  exact (hv y ν hν hP).trans hle

/-- Any rejected candidate with rational mean and rational leaf data admits a
strict rational affine separator. Its reciprocal coordinate may be any real. -/
theorem continuous_separation {a b m : ℚ} {q w : Fin n → ℚ} {t : ℝ}
    (ha : 0 < a) (hab : a < b)
    (hz : ((m : ℝ),t,fun j => (q j : ℝ),fun j => (w j : ℝ)) ∉
      convexHull ℝ (graph n a b (fun x => 1/x))) :
    Separated (convexHull ℝ (graph n a b (fun x => 1/x)))
      ((m : ℝ),t,fun j => (q j : ℝ),fun j => (w j : ℝ)) := by
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hab' := Rat.cast_lt (K := ℝ) |>.mpr hab
  have hc := (reciprocal (m := (m : ℝ)) ha' hab').1
  refine separate (P := fun _ => True) ha' hab' ⟨a,rfl⟩ ⟨b,rfl⟩ ?_ ?_ hz
  · rintro ⟨m',t',q',w'⟩ hy
    have hb := (hull_witness hab' hc hy).1
    obtain ⟨ν,_,hf,_,hi⟩ := hull_interval hab' hb
    obtain ⟨hl,hu⟩ := (hi _ hc _).mp hy
    exact ⟨hb,hu,ν,hf,trivial,hl⟩
  · intro hb
    obtain ⟨μ,_,hf,he,hi⟩ := hull_interval hab' hb
    exact ⟨μ,hf,supports he _ _,he.rational_atom hf,(hi _ hc _).mpr⟩

/-- Strict separation on the consecutive integer interval. Only the endpoints
must be integers. Rounding the minimizing law makes its support rational. -/
theorem integer_separation {l u : ℤ} (hl : 0 < l) (hlu : l < u)
    (hz : z ∉ convexHull ℝ (integerGraph n l u (fun x => 1/x))) :
    Separated (convexHull ℝ (integerGraph n l u (fun x => 1/x))) z := by
  have ha : (0 : ℝ) < l := by exact_mod_cast hl
  have hab : (l : ℝ) < u := by exact_mod_cast hlu
  have hc := (reciprocal (m := z.1) ha hab).1
  refine separate (P := Law.Integral) ha hab ⟨(l : ℚ),by simp⟩ ⟨(u : ℚ),by simp⟩ ?_ ?_ hz
  · rintro ⟨m',t',q',w'⟩ hy
    have hb := (integer_hull_witness hlu hc hy).1
    obtain ⟨ν,_,_,_,_,hf,hi⟩ := integer_hull_interval hlu hb
    obtain ⟨hl',hu⟩ := (hi _ hc _).mp hy
    exact ⟨hb,hu,ν.rounded,hf,ν.rounded_integral,hl'⟩
  · intro hb
    obtain ⟨μ,_,hf,he,_,hr,hi⟩ := integer_hull_interval hlu hb
    refine ⟨μ.rounded,hr,rounded_supports he hf.1,fun i _ => ?_,(hi _ hc _).mpr⟩
    obtain ⟨k,hk⟩ := μ.rounded_integral i
    exact ⟨(k : ℚ),by simpa using hk⟩

end
end Minlp.AnchorEnvelope.Reciprocal
