module

public import Minlp.SignedGraph
public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Positive component formulation of a signed box hull

For each assignment of the vertices outside the upward-slack set, use a
nonnegative mass and a scaled compact moment block for each component inside
that set. Only edges of the component are read from its moment block. Edges
incident to fixed binary coordinates use linear equations in the first
moments. `Slice` also covers mass zero without division.
-/

noncomputable section
namespace Minlp.SignedGraph

open Set
open scoped Classical

variable {V : Type} {G : SimpleGraph V} {P : Set V}

abbrev Assignment (P : Set V) := ↥(Pᶜ) → Bool

/-- The value at an outside vertex. The value inside P is never used. -/
def bit (ω : Assignment P) (i : V) : ℝ :=
  if hi : i ∈ P then 0 else if ω ⟨i,hi⟩ then 1 else 0

abbrev Component (G : SimpleGraph V) (P : Set V) := (G.induce P).ConnectedComponent

abbrev Vert (c : Component G P) :=
  {i : P // (G.induce P).connectedComponentMk i = c}

/-- Agreement on the visible coordinates of a component, with all its squares. -/
structure Agrees (u : Point V) (c : Component G P) (v : Point (Vert c)) : Prop where
  mean : ∀ i : Vert c, u.1 i.1.1 = v.1 i
  square : ∀ i : Vert c, u.2.2 i.1.1 = v.2.2 i
  edge : ∀ i j : Vert c, G.Adj i.1.1 j.1.1 → u.2.1 i.1.1 j.1.1 = v.2.1 i j

/-- One copy of the formulation for a fixed outside assignment.
The same probability scales every component, even if it is zero. -/
structure Slice (G : SimpleGraph V) (P : Set V) (ω : Assignment P)
    (p : ℝ) (u : Point V) : Prop where
  nonneg : 0 ≤ p
  outside : ∀ i, i ∉ P → u.1 i = p * bit ω i
  left : ∀ i j, G.Adj i j → i ∉ P → u.2.1 i j = bit ω i * u.1 j
  right : ∀ i j, G.Adj i j → j ∉ P → u.2.1 i j = u.1 i * bit ω j
  block : ∀ c : Component G P, ∃ v ∈ moments (Vert c), Agrees u c (p • v)

variable {ω : Assignment P} {p q : ℝ} {u v : Point V}

private theorem scaled_mix {W : Type} {x y : Point W} (hx : x ∈ moments W)
    (hy : y ∈ moments W) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    ∃ z ∈ moments W, (p+q) • z = p • x + q • y := by
  rcases (add_nonneg hp hq).eq_or_lt with he | he
  · refine ⟨x,hx,?_⟩
    rw [show p = 0 by linarith,show q = 0 by linarith]
    simp
  · refine ⟨_,(convex_convexHull ℝ _) hx hy (div_nonneg hp he.le)
      (div_nonneg hq he.le) (by rw [← add_div,div_self he.ne']),?_⟩
    rw [smul_add,smul_smul,smul_smul,mul_div_cancel₀ _ he.ne',mul_div_cancel₀ _ he.ne']

theorem Slice.mix (h : Slice G P ω p u) (h' : Slice G P ω q v)
    {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Slice G P ω (a*p+b*q) (a • u + b • v) := by
  have hp := mul_nonneg ha h.nonneg
  have hq := mul_nonneg hb h'.nonneg
  refine ⟨add_nonneg hp hq,fun i hi => ?_,fun i j e hi => ?_,fun i j e hj => ?_,fun c => ?_⟩
  · change a*u.1 i+b*v.1 i = _
    rw [h.outside _ hi,h'.outside _ hi]
    ring
  · change a*u.2.1 i j+b*v.2.1 i j = bit ω i*(a*u.1 j+b*v.1 j)
    rw [h.left _ _ e hi,h'.left _ _ e hi]
    ring
  · change a*u.2.1 i j+b*v.2.1 i j = (a*u.1 i+b*v.1 i)*bit ω j
    rw [h.right _ _ e hj,h'.right _ _ e hj]
    ring
  · obtain ⟨x,hx,hu⟩ := h.block c
    obtain ⟨y,hy,hv⟩ := h'.block c
    obtain ⟨z,hz,he⟩ := scaled_mix hx hy hp hq
    refine ⟨z,hz,?_⟩
    rw [he,← smul_smul,← smul_smul]
    refine ⟨fun i => ?_,fun i => ?_,fun i j e => ?_⟩
    · simp only [Prod.fst_add,Prod.smul_fst,Pi.add_apply,Pi.smul_apply,hu.mean i,hv.mean i]
    · simp only [Prod.snd_add,Prod.smul_snd,Pi.add_apply,Pi.smul_apply,hu.square i,hv.square i]
    · simp only [Prod.snd_add,Prod.fst_add,Prod.smul_snd,Prod.smul_fst,
        Pi.add_apply,Pi.smul_apply,hu.edge i j e,hv.edge i j e]

variable [Fintype V]

/-- All means and edge coordinates are prescribed. On P we prescribe the true
square moments, before restoring upward slack. -/
def Mixture (G : SimpleGraph V) (P : Set V) (z : Point V) : Prop :=
  ∃ (p : Assignment P → ℝ) (u : Assignment P → Point V),
    (∀ ω, Slice G P ω (p ω) (u ω)) ∧ (∑ ω, p ω) = 1 ∧
    (∀ i, ∑ ω, (u ω).1 i = z.1 i) ∧
    (∀ i j, G.Adj i j → ∑ ω, (u ω).2.1 i j = z.2.1 i j) ∧
    ∀ i ∈ P, ∑ ω, (u ω).2.2 i = z.2.2 i

theorem mixture_convex (G : SimpleGraph V) (P : Set V) :
    Convex ℝ {z | Mixture G P z} := by
  rintro u ⟨p,x,hx,hp,hm,he,hs⟩ v ⟨q,y,hy,hq,hm',he',hs'⟩ a b ha hb hab
  refine ⟨fun ω => a*p ω+b*q ω,fun ω => a • x ω+b • y ω,
    fun ω => (hx ω).mix (hy ω) ha hb,?_,fun i => ?_,fun i j e => ?_,fun i hi => ?_⟩
  · rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,hp,hq,mul_one,mul_one,hab]
  · simp only [Prod.fst_add,Prod.smul_fst,Pi.add_apply,Pi.smul_apply,smul_eq_mul,
      Finset.sum_add_distrib,← Finset.mul_sum,hm i,hm' i]
  · simp only [Prod.snd_add,Prod.fst_add,Prod.smul_snd,Prod.smul_fst,Pi.add_apply,
      Pi.smul_apply,smul_eq_mul,Finset.sum_add_distrib,← Finset.mul_sum,he i j e,he' i j e]
  · simp only [Prod.snd_add,Prod.smul_snd,Pi.add_apply,Pi.smul_apply,smul_eq_mul,
      Finset.sum_add_distrib,← Finset.mul_sum,hs i hi,hs' i hi]

end Minlp.SignedGraph
