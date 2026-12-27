module

public import Minlp.DoubleAnchorLaw
public import Minlp.AnchorReciprocalCuts

@[expose] public section

/-! # Rational affine cuts for the linear bounds and both secants -/

namespace Minlp.DoubleAnchor
open AnchorEnvelope
noncomputable section

variable {n : ℕ}

/-- Rational affine expressions on the ambient coordinates. Each
single-anchor expression can use the corresponding projection. -/
inductive AffineQ : (Point n → ℝ) → Prop
  | square {f} (hf : Reciprocal.AffineQ (n := n) f) :
      AffineQ (fun z => f (z.1,z.2.1,z.2.2.2))
  | reciprocal {f} (hf : Reciprocal.AffineQ (n := n) f) :
      AffineQ (fun z => f (z.1,z.2.2.1,z.2.2.2))
  | add {f g} (hf : AffineQ f) (hg : AffineQ g) : AffineQ (fun z => f z + g z)
  | sub {f g} (hf : AffineQ f) (hg : AffineQ g) : AffineQ (fun z => f z - g z)
  | scale (a : ℚ) {f} (hf : AffineQ f) : AffineQ (fun z => (a : ℝ)*f z)

def Separated (G : Set (Point n)) (z : Point n) : Prop :=
  ∃ f, AffineQ (n := n) f ∧ (∀ y ∈ G, f y ≤ 0) ∧ 0 < f z

theorem passes {G : Set (Point n)} {z : Point n} (h : ¬ Separated G z)
    {f g : Point n → ℝ} (hf : AffineQ f) (hg : AffineQ g) (hv : ∀ y ∈ G, f y ≤ g y) :
    f z ≤ g z := by
  by_contra! he
  exact h ⟨_,.sub hf hg,fun y hy => sub_nonpos.mpr (hv y hy),sub_pos.mpr he⟩

private theorem secant {f : ℝ → ℝ} {a b c d : ℚ} (hc : f a = c) (hd : f b = d) :
    Reciprocal.AffineQ (n := n) (fun y => secantValue a b y.1 f) := by
  convert Reciprocal.AffineQ.scale (n := n) (1/(b-a))
    (.add (.scale c (.sub (.const b) .mean)) (.scale d (.sub .mean (.const a)))) using 1
  funext y
  rw [secantValue,hc,hd]
  push_cast
  ring

/-- If no rational affine cut rejects a point, it obeys the linear
constraints and the two upper secants. Only the endpoints need be rational. -/
theorem passes_linear {z : Point n} {a b : ℚ} (ha : 0 < a) (hab : a < b)
    (h : ¬ Separated (convexHull ℝ (graph n a b)) z) :
    Bounds a b z.1 z.2.2.2.1 z.2.2.2.2 ∧
      z.2.1 ≤ secantValue a b z.1 (fun x => x^2) ∧
      z.2.2.1 ≤ secantValue a b z.1 (fun x => 1/x) := by
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hab' : (a : ℝ) < b := by exact_mod_cast hab
  let S := convexHull ℝ (graph n a b)
  let π : Point n → AnchorEnvelope.Point n := fun y => (y.1,y.2.1,y.2.2.2)
  have hp : ¬ Reciprocal.Separated (π '' S) (π z) := by
    rintro ⟨f,hf,hv,he⟩
    exact h ⟨_,.square hf,fun y hy => hv (π y) ⟨y,hy,rfl⟩,he⟩
  refine ⟨Reciprocal.passes_bounds hp ⟨a,rfl⟩ ⟨b,rfl⟩ ?_,?_,?_⟩
  · rintro _ ⟨⟨m,v,t,q,w⟩,hy,rfl⟩
    obtain ⟨ρ,hρ,_⟩ := hull_law hy
    exact hρ.bounds
  · apply passes h (.square .anchor)
      (.square (secant (c := a^2) (d := b^2) (by push_cast; rfl) (by push_cast; rfl)))
    rintro ⟨m,v,t,q,w⟩ hy
    obtain ⟨ρ,hρ,rfl,_⟩ := hull_law hy
    exact upper hab' ((Even.convexOn_pow (𝕜 := ℝ) even_two).subset
      (Set.subset_univ _) (convex_Icc _ _)) hρ
  · apply passes h (.reciprocal .anchor)
      (.reciprocal (secant (c := 1/a) (d := 1/b) (by push_cast; rfl) (by push_cast; rfl)))
    rintro ⟨m,v,t,q,w⟩ hy
    obtain ⟨ρ,hρ,_,rfl⟩ := hull_law hy
    exact upper hab' (reciprocal (m := m) ha' hab').1 hρ

theorem affine_rejection {a b m v t : ℚ} {q w : Fin n → ℚ} (ha : 0 < a) (hab : a < b)
    (h : ¬ (Bounds a b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)) ∧
      (v:ℝ) ≤ secantValue a b m (fun x => x^2) ∧ (t:ℝ) ≤ secantValue a b m (fun x => 1/x))) :
    ∃ f, AffineQ (n := n) f ∧ 0 < f (m,v,t,fun j => (q j : ℝ),fun j => (w j : ℝ)) ∧
      ∀ y ∈ convexHull ℝ (graph n a b), f y ≤ 0 := by
  have hs : Separated (convexHull ℝ (graph n a b))
      (m,v,t,fun j => (q j : ℝ),fun j => (w j : ℝ)) :=
    Classical.byContradiction fun hn => h (passes_linear ha hab hn)
  obtain ⟨f,hf,hv,he⟩ := hs
  exact ⟨f,hf,he,hv⟩

end
end Minlp.DoubleAnchor
