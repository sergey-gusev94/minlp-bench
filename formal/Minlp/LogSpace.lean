module

public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Positive monomials in logarithmic coordinates

The continuous reformulation and one-sided link in
`report/topics/log-space-monomials/method.tex`. The original objective
keeps its units. Only the positive variables are reparametrized.
-/

namespace Minlp.LogSpace
noncomputable section
open Finset Real

variable {I J K R : Type*}

structure Atom (I : Type*) where
  c : ℝ
  pos : 0 < c
  power : I → ℝ

variable [Fintype I]

def Atom.eval (m : Atom I) (x : I → ℝ) := m.c * ∏ i, (x i) ^ (m.power i)

def affine (c : ℝ) (a u : I → ℝ) := c + ∑ i, a i * u i

def Atom.lin (m : Atom I) := affine (log m.c) m.power

theorem Atom.eval_exp (m : Atom I) (u : I → ℝ) :
    m.eval (fun i => exp (u i)) = exp (m.lin u) := by
  unfold eval lin affine
  rw [exp_add, exp_log m.pos, Real.exp_sum]
  congr 1
  apply prod_congr rfl
  intro i _
  rw [rpow_def_of_pos (exp_pos _), log_exp, mul_comm]

private theorem affine_mix (c : ℝ) (a u v : I → ℝ) {s t : ℝ} (hst : s + t = 1) :
    affine c a (s • u + t • v) = s * affine c a u + t * affine c a v := by
  unfold affine
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, sum_add_distrib, mul_sum]
  have h (w : I → ℝ) (p : ℝ) :
      (∑ i, a i * (p * w i)) = ∑ i, p * (a i * w i) := by
    apply sum_congr rfl
    intros
    ring
  rw [h u, h v]
  linarith only [congrArg (fun x => x * c) hst]

def lse (S : Finset K) (z : K → ℝ) := log (∑ k ∈ S, exp (z k))

private theorem normalized (S : Finset K) (hs : S.Nonempty) (z : K → ℝ) :
    (∑ k ∈ S, exp (z k - lse S z)) = 1 := by
  have hp : 0 < ∑ k ∈ S, exp (z k) := sum_pos (fun _ _ => exp_pos _) hs
  simp only [lse, exp_sub, exp_log hp, div_eq_mul_inv, ← sum_mul, mul_inv_cancel₀ hp.ne']

/-- Normalize each endpoint by its log-sum-exp. Jensen's inequality for
`exp` then bounds the sum at the mixture by one. -/
theorem lse_mix (S : Finset K) (hs : S.Nonempty) (x y : K → ℝ)
    {s t : ℝ} (hs' : 0 ≤ s) (ht : 0 ≤ t) (hst : s + t = 1) :
    lse S (fun k => s * x k + t * y k) ≤ s * lse S x + t * lse S y := by
  let a := s * lse S x + t * lse S y
  have h :
      (∑ k ∈ S, exp (s * x k + t * y k - a)) ≤ 1 := by
    calc
      _ ≤ ∑ k ∈ S, (s * exp (x k - lse S x) + t * exp (y k - lse S y)) := by
        apply sum_le_sum
        intro k _
        rw [show s * x k + t * y k - a =
          s * (x k - lse S x) + t * (y k - lse S y) by unfold a; ring]
        exact convexOn_exp.2 (Set.mem_univ _) (Set.mem_univ _) hs' ht hst
      _ = 1 := by
        rw [sum_add_distrib, ← mul_sum, ← mul_sum, normalized S hs, normalized S hs,
          mul_one, mul_one, hst]
  simp only [exp_sub, div_eq_mul_inv, ← sum_mul] at h
  rw [← div_eq_mul_inv] at h
  apply (log_le_iff_le_exp (sum_pos (fun _ _ => exp_pos _) hs)).mpr
  simpa only [one_mul] using (div_le_iff₀ (exp_pos a)).mp h

/-- GP constraint in the form actually used for a nonempty posynomial. -/
def gp (S : Finset K) (m : K → Atom I) (d : Atom I) (u : I → ℝ) :=
  lse S (fun k => (m k).lin u - d.lin u)

theorem gp_exact (S : Finset K) (m : K → Atom I) (d : Atom I) (u : I → ℝ) :
    gp S m d u ≤ 0 ↔
      (∑ k ∈ S, (m k).eval (fun i => exp (u i))) ≤ d.eval (fun i => exp (u i)) := by
  unfold gp lse
  rw [log_nonpos_iff (sum_nonneg fun _ _ => (exp_pos _).le)]
  simp only [Atom.eval_exp, exp_sub, div_eq_mul_inv, ← sum_mul]
  rw [← div_eq_mul_inv, div_le_iff₀ (exp_pos _), one_mul]

theorem gp_convex (S : Finset K) (hs : S.Nonempty) (m : K → Atom I) (d : Atom I) :
    ConvexOn ℝ Set.univ (gp S m d) := by
  refine ⟨convex_univ, ?_⟩
  intro u _ v _ s t hs' ht hst
  unfold gp
  have h (k : K) :
      (m k).lin (s • u + t • v) - d.lin (s • u + t • v) =
        s * ((m k).lin u - d.lin u) + t * ((m k).lin v - d.lin v) := by
    unfold Atom.lin
    rw [affine_mix _ _ _ _ hst, affine_mix _ _ _ _ hst]
    ring
  simp only [h]
  exact lse_mix S hs (fun k => (m k).lin u - d.lin u)
    (fun k => (m k).lin v - d.lin v) hs' ht hst

abbrev Point (I J : Type*) := (I → ℝ) × (J → ℝ)

def toPhysical (p : Point I J) : Point I J := (fun i => exp (p.1 i), p.2)

/-- Hybrid rows and costs can have no nonlinear terms. -/
structure Cost (I J K : Type*) where
  terms : Finset K
  atom : K → Atom I
  offset : ℝ
  slope : J → ℝ

variable [Fintype J]

def Cost.original (f : Cost I J K) (p : Point I J) :=
  (∑ k ∈ f.terms, (f.atom k).eval p.1) + affine f.offset f.slope p.2

def Cost.transformed (f : Cost I J K) (p : Point I J) :=
  (∑ k ∈ f.terms, exp ((f.atom k).lin p.1)) + affine f.offset f.slope p.2

theorem Cost.preserve (f : Cost I J K) (p : Point I J) :
    f.original (toPhysical p) = f.transformed p := by
  simp only [Cost.original, Cost.transformed, toPhysical, Atom.eval_exp]

theorem Cost.convex (f : Cost I J K) : ConvexOn ℝ Set.univ f.transformed := by
  refine ⟨convex_univ, ?_⟩
  intro p _ q _ s t hs ht hst
  simp only [Cost.transformed, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
    smul_eq_mul, mul_add, mul_sum, Atom.lin, affine_mix _ _ _ _ hst]
  rw [add_add_add_comm (∑ k ∈ f.terms, s * _) _ _ _, ← sum_add_distrib]
  exact add_le_add_left (sum_le_sum fun _ _ =>
    convexOn_exp.2 (Set.mem_univ _) (Set.mem_univ _) hs ht hst) _

/-- Bounds on a positive variable are also GP rows, with a single
constant atom on one side. Absent bounds need no encoding. -/
inductive Row (I J K : Type*)
  | upper (S : Finset K) (hs : S.Nonempty) (m : K → Atom I) (d : Atom I)
  | equal (m d : Atom I)
  | hybrid (f : Cost I J K)

def Row.physical (r : Row I J K) (p : Point I J) : Prop :=
  match r with
  | .upper S _ m d => (∑ k ∈ S, (m k).eval p.1) ≤ d.eval p.1
  | .equal m d => m.eval p.1 = d.eval p.1
  | .hybrid f => f.original p ≤ 0

def Row.lifted (r : Row I J K) (p : Point I J) : Prop :=
  match r with
  | .upper S _ m d => gp S m d p.1 ≤ 0
  | .equal m d => m.lin p.1 = d.lin p.1
  | .hybrid f => f.transformed p ≤ 0

theorem Row.exact (r : Row I J K) (p : Point I J) :
    r.lifted p ↔ r.physical (toPhysical p) := by
  cases r with
  | upper S _ m d => exact gp_exact S m d p.1
  | equal m d => simp only [lifted, physical, toPhysical, Atom.eval_exp, exp_eq_exp]
  | hybrid f => simp only [lifted, physical, f.preserve]

theorem Row.convex (r : Row I J K) : Convex ℝ {p | r.lifted p} := by
  intro p hp q hq s t hs ht hst
  cases r with
  | upper S h m d =>
    have hh := (gp_convex S h m d).convex_le 0
    exact (hh (x := p.1) (y := q.1) ⟨Set.mem_univ _, hp⟩ ⟨Set.mem_univ _, hq⟩ hs ht hst).2
  | equal m d =>
    simp only [Set.mem_ofPred_eq, lifted, Prod.fst_add, Prod.smul_fst, Atom.lin] at *
    rw [affine_mix _ _ _ _ hst, affine_mix _ _ _ _ hst, hp, hq]
  | hybrid f =>
    exact (f.convex.convex_le 0 (x := p) (y := q)
      ⟨Set.mem_univ _, hp⟩ ⟨Set.mem_univ _, hq⟩ hs ht hst).2

def source (rs : R → Row I J K) (Z : Set (J → ℝ)) : Set (Point I J) :=
  {p | (∀ i, 0 < p.1 i) ∧ p.2 ∈ Z ∧ ∀ r, (rs r).physical p}

def lifted (rs : R → Row I J K) (Z : Set (J → ℝ)) : Set (Point I J) :=
  {p | p.2 ∈ Z ∧ ∀ r, (rs r).lifted p}

/-- Arbitrary simultaneous rows, including retained constraints in Z.
The objective equality is in the source units. -/
theorem continuous (rs : R → Row I J K) (Z : Set (J → ℝ)) (hZ : Convex ℝ Z)
    (f : Cost I J K) :
    Set.BijOn toPhysical (lifted rs Z) (source rs Z) ∧
    Convex ℝ (lifted rs Z) ∧ ConvexOn ℝ (lifted rs Z) f.transformed ∧
    ∀ p, f.original (toPhysical p) = f.transformed p := by
  have hc : Convex ℝ (lifted rs Z) := by
    intro p hp q hq s t hs ht hst
    exact ⟨hZ hp.1 hq.1 hs ht hst,
      fun r => (rs r).convex (x := p) (y := q) (hp.2 r) (hq.2 r) hs ht hst⟩
  refine ⟨⟨?_, ?_, ?_⟩, hc, f.convex.subset (Set.subset_univ _) hc, f.preserve⟩
  · intro p hp
    exact ⟨fun _ => exp_pos _, hp.1, fun r => ((rs r).exact p).mp (hp.2 r)⟩
  · intro p _ q _ he
    exact Prod.ext (funext fun i => exp_injective (congrArg (fun w => w.1 i) he))
      (show (toPhysical p).2 = (toPhysical q).2 from congrArg Prod.snd he)
  · intro p hp
    let q : Point I J := (fun i => log (p.1 i), p.2)
    have hq : toPhysical q = p :=
      Prod.ext (funext fun i => exp_log (hp.1 i)) rfl
    exact ⟨q, ⟨hp.2.1, fun r => ((rs r).exact q).mpr (hq.symm ▸ hp.2.2 r)⟩, hq⟩

omit [Fintype I] in
theorem link_convex : Convex ℝ {p : (I → ℝ) × (I → ℝ) | ∀ i, exp (p.1 i) ≤ p.2 i} := by
  intro p hp q hq s t hs ht hst i
  exact (convexOn_exp.2 (Set.mem_univ (p.1 i)) (Set.mem_univ (q.1 i)) hs ht hst).trans
    (add_le_add (mul_le_mul_of_nonneg_left (hp i) hs) (mul_le_mul_of_nonneg_left (hq i) ht))

omit [Fintype I] in
/-- Fix the physical point and all retained variables. Equality of the projected
objective sublevels for every cap gives equality of the infima as well. -/
theorem one_sided {A B : Type*} (x : I → ℝ) (f : (I → ℝ) → ℝ)
    (g : A → (I → ℝ) → ℝ) (e : B → (I → ℝ) → ℝ)
    (hf : Antitone f) (hg : ∀ a, Antitone (g a))
    (he : ∀ b, ∀ u v, u ≤ v → e b u = e b v) (cap : ℝ) :
    (∃ u, (∀ i, exp (u i) ≤ x i) ∧ (∀ a, g a u ≤ 0) ∧ (∀ b, e b u = 0) ∧ f u ≤ cap) ↔
    (∃ u, (∀ i, exp (u i) = x i) ∧ (∀ a, g a u ≤ 0) ∧ (∀ b, e b u = 0) ∧ f u ≤ cap) := by
  constructor
  · rintro ⟨u, hu, hgu, heu, hfu⟩
    have hx (i : I) : 0 < x i := (exp_pos _).trans_le (hu i)
    have hlu : u ≤ fun i => log (x i) := by
      intro i
      apply exp_le_exp.mp
      simpa only [exp_log (hx i)] using hu i
    exact ⟨_, fun i => exp_log (hx i), fun a => (hg a hlu).trans (hgu a),
      fun b => (he b _ _ hlu).symm.trans (heu b), (hf hlu).trans hfu⟩
  · rintro ⟨u, hu, h⟩
    exact ⟨u, fun i => (hu i).le, h⟩

end
end Minlp.LogSpace
