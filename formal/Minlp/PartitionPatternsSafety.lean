module

public import Minlp.PolarPairsSafety
public import Mathlib.Algebra.Order.BigOperators.Group.Finset

@[expose] public section

/-!
# From an exact pattern bound to a bound at solver-accepted points

Supplement A, `partition-patterns`, sections on final acceptance and publication.
A monomial lists its raw factor occurrences. Repeated variables and cancelling
terms contribute to the allowance. The evaluation errors and acceptance rules
are inputs to the certificates.
-/

noncomputable section
namespace Minlp.PatternSafety

open Finset

variable {V T : Type*} {η : ℝ} {x p : V → ℝ}

/-- The rounded point is binary. Each coordinate moved at most η. -/
structure Rounds (x p : V → ℝ) (η : ℝ) : Prop where
  nonneg : 0 ≤ η
  bit : ∀ v, p v = 0 ∨ p v = 1
  moves : ∀ v, |x v - p v| ≤ η

def atom (x : V → ℝ) (vs : List V) : ℝ := (vs.map x).prod

theorem Rounds.bit_bound (h : Rounds x p η) (v : V) : |p v| ≤ 1 := by
  rcases h.bit v with hv | hv <;> simp [hv]

theorem Rounds.atom_bound (h : Rounds x p η) (vs : List V) :
    |atom x vs| ≤ (1 + η)^vs.length := by
  induction vs with
  | nil => simp [atom]
  | cons v vs ih =>
    have hv : |x v| ≤ 1 + η := by
      rw [← sub_add_cancel (x v) (p v)]
      exact (abs_add_le ..).trans ((add_le_add (h.moves v) (h.bit_bound v)).trans_eq
        (add_comm ..))
    rw [List.length_cons, pow_succ', show atom x (v :: vs) = x v * atom x vs by simp [atom],
      abs_mul]
    exact mul_le_mul hv ih (abs_nonneg _) ((abs_nonneg _).trans hv)

/-- Replacing one occurrence at a time costs one displacement times the
product bound for the remaining factors. -/
theorem Rounds.product_error (h : Rounds x p η) (vs : List V) :
    |atom x vs - atom p vs| ≤ η * vs.length * (1 + η)^(vs.length - 1) := by
  induction vs with
  | nil => simp [atom]
  | cons v vs ih =>
    have hh := h.nonneg
    have hs : (1 + η)^(vs.length - 1) ≤ (1 + η)^vs.length :=
      pow_le_pow_right₀ (le_add_of_nonneg_right hh) (Nat.sub_le ..)
    have ht := ih.trans (mul_le_mul_of_nonneg_left hs
      (mul_nonneg hh (Nat.cast_nonneg _)))
    rw [show atom x (v :: vs) = x v * atom x vs by simp [atom],
      show atom p (v :: vs) = p v * atom p vs by simp [atom],
      show x v * atom x vs - p v * atom p vs =
        (x v - p v) * atom x vs + p v * (atom x vs - atom p vs) by ring]
    refine (abs_add_le ..).trans ?_
    rw [abs_mul, abs_mul, List.length_cons, Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one]
    refine (add_le_add (mul_le_mul (h.moves v) (h.atom_bound vs) (abs_nonneg _) hh)
      (mul_le_mul (h.bit_bound v) ht (abs_nonneg _) zero_le_one)).trans_eq ?_
    ring

/-- Distinct term indices can have identical factor lists. -/
structure Expansion (V T : Type*) where
  terms : Finset T
  coeff : T → ℝ
  factors : T → List V

namespace Expansion

variable (f : Expansion V T)

def eval (x : V → ℝ) : ℝ :=
  ∑ i ∈ f.terms, f.coeff i * atom x (f.factors i)

def sensitivity (η : ℝ) : ℝ :=
  ∑ i ∈ f.terms, |f.coeff i| * (f.factors i).length *
    (1 + η)^((f.factors i).length - 1)

theorem displacement (h : Rounds x p η) :
    |f.eval x - f.eval p| ≤ η * f.sensitivity η := by
  rw [eval, eval, ← sum_sub_distrib, sensitivity, mul_sum]
  refine (abs_sum_le_sum_abs ..).trans (sum_le_sum fun i _ => ?_)
  rw [← mul_sub, abs_mul]
  refine (mul_le_mul_of_nonneg_left (h.product_error (f.factors i)) (abs_nonneg _)).trans_eq ?_
  ring

/-- The coarser allowance for a live quadratic objective also covers
unsimplified squares. -/
theorem quadratic_error (h : Rounds x p η) (hd : ∀ i ∈ f.terms, (f.factors i).length ≤ 2) :
    |f.eval x - f.eval p| ≤ η * (1 + η) *
      ∑ i ∈ f.terms, |f.coeff i| * (f.factors i).length := by
  refine (f.displacement h).trans ?_
  rw [mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ h.nonneg
  rw [sensitivity, mul_sum]
  refine sum_le_sum fun i hi => ?_
  rw [mul_comm (1 + η)]
  have hpow : (1 + η)^((f.factors i).length - 1) ≤ 1 + η := by
    have hi' := hd i hi
    simpa using (pow_le_pow_right₀ (le_add_of_nonneg_right h.nonneg)
      (show (f.factors i).length - 1 ≤ 1 by omega))
  exact mul_le_mul_of_nonneg_left hpow (mul_nonneg (abs_nonneg _) (Nat.cast_nonneg _))

/-- Transfer a bound on the rounded model to a live model, paying the
live evaluation error in addition to displacement. -/
theorem published (h : Rounds x p η) {B live err : ℝ}
    (bound : B ≤ f.eval p) (he : |live - f.eval x| ≤ err) :
    B - η * f.sensitivity η - err ≤ live := by
  linarith only [bound, (abs_le.mp he).1, (abs_le.mp (f.displacement h)).1]

end Expansion

structure Side (V T : Type*) extends Expansion V T where
  rhs : ℝ
  tolerance : ℝ
  error : ℝ

namespace Side

variable (g : Side V T)

def allowance (η : ℝ) := 2 * (g.tolerance + g.error + η * g.sensitivity η)

def accepted (x : V → ℝ) : Prop :=
  ∃ y, y - g.rhs ≤ g.tolerance ∧ |y - g.eval x| ≤ g.error

theorem rounded (h : Rounds x p η) (test : g.accepted x) :
    g.eval p - g.rhs ≤ g.allowance η / 2 := by
  obtain ⟨y,hy,he⟩ := test
  unfold allowance
  linarith only [hy, (abs_le.mp he).1, (abs_le.mp (g.displacement h)).1]

theorem integral (h : Rounds x p η) (test : g.accepted x)
    (margin : g.allowance η < 1) (hz : ∃ z : ℤ, g.eval p - g.rhs = z) :
    g.eval p ≤ g.rhs := by
  obtain ⟨z,hz⟩ := hz
  have hz' : (z : ℝ) < 1 := by linarith only [hz, margin, g.rounded h test]
  have hi : z < 1 := by exact_mod_cast hz'
  have he : (z : ℝ) ≤ 0 := by exact_mod_cast (show z ≤ 0 by omega)
  linarith only [he,hz]

end Side

/-- Every excluded rounded point has a strict violation certificate on
some source side. The allowance may differ between final and live checks. -/
theorem in_pool {I : Type*} (row : I → Side V T) (pool : (V → ℝ) → Prop)
    (h : Rounds x p η) (tests : ∀ i, (row i).accepted x)
    (excluded : ∀ q, (∀ v, q v = 0 ∨ q v = 1) → ¬pool q →
      ∃ i, 0 ≤ (row i).allowance η ∧
        (row i).allowance η < (row i).eval q - (row i).rhs) :
    pool p := by
  by_contra hn
  obtain ⟨i,hnn,hv⟩ := excluded p h.bit hn
  linarith only [hnn,hv,(row i).rounded h (tests i)]

/-- Aliasing can change the raw polynomial and its rounding allowance.
Compare residuals on the rounded aliases, then use the live objective's
own evaluation and displacement errors. The source case uses the identity
map and the same sides on both models. -/
theorem publish_alias {I J W U : Type*} (source : I → Side W U) (active : J → Side V T)
    (lift : (V → ℝ) → W → ℝ) (pool : (W → ℝ) → Prop)
    (cost : (W → ℝ) → ℝ) (f : Expansion V T)
    {B live err : ℝ} (h : Rounds x p η)
    (tests : ∀ j, (active j).accepted x)
    (matched : ∀ i, ∃ j, (source i).eval (lift p) - (source i).rhs =
      (active j).eval p - (active j).rhs ∧ (active j).allowance η ≤ (source i).allowance η)
    (excluded : ∀ q, (∀ v, q v = 0 ∨ q v = 1) → ¬pool (lift q) →
      ∃ i, 0 ≤ (source i).allowance η ∧
        (source i).allowance η < (source i).eval (lift q) - (source i).rhs)
    (bound : ∀ q, pool q → B ≤ cost q) (obj : f.eval p = cost (lift p))
    (error : |live - f.eval x| ≤ err) :
    B - η * f.sensitivity η - err ≤ live := by
  apply f.published h _ error
  rw [obj]
  apply bound
  by_contra hn
  obtain ⟨i,hnn,hv⟩ := excluded p h.bit hn
  obtain ⟨j,eq,hle⟩ := matched i
  linarith only [hnn,hv,eq,hle,(active j).rounded h (tests j)]

/-- Express the relative test for an upper side by negating it. -/
theorem relative_upper {ε y b : ℝ} (he : 0 ≤ ε) (hlt : ε < 1)
    (h : y - b ≤ ε * max (max 1 |b|) |y|) :
    y - b ≤ ε * max 1 |b| / (1-ε) := by
  simpa only [neg_sub_neg, abs_neg] using Minlp.PolarPairs.relative (x := -y) (l := -b) he hlt
    (by simpa only [neg_sub_neg, abs_neg] using h)

/-- Node acceptance uses the source side's scale. Here h bounds absolute
linear activity on binary points. -/
theorem node_test {ε y b h : ℝ} (he : 0 ≤ ε) (hlt : ε < 1)
    (hy : |y| ≤ h) (test : y - b ≤ ε * (1 + |b|)) :
    y - b ≤ ε * (1 + h) / (1 - ε) := by
  have hn := (abs_nonneg _).trans hy
  rcases le_or_gt y b with hb | hb
  · exact (sub_nonpos.mpr hb).trans (div_nonneg (mul_nonneg he (by linarith))
      (sub_nonneg.mpr hlt.le))
  have hm : |b| ≤ h + (y-b) := by
    calc
      |b| = |y + (b-y)| := by ring_nf
      _ ≤ |y| + |b-y| := abs_add_le ..
      _ ≤ _ := by rw [abs_of_nonpos (sub_nonpos.mpr hb.le)]; linarith
  rw [le_div_iff₀ (sub_pos.mpr hlt)]
  linarith only [test, mul_le_mul_of_nonneg_left hm he]

/-- These loose rational conditions allow the stored tolerances. The
additive matrix allowance supplies the coefficient-dependent part. -/
theorem node_budget {ε h τ : ℝ} (he : 0 ≤ ε) (hs : ε ≤ 1 / 90000) (hh : 0 ≤ h)
    (hl : ε ≤ η) (base : 1 / 20000 ≤ τ) (scaled : h / 2000000000 ≤ τ) :
    ε * (1 + h) / (1 - ε) ≤ τ + η * h := by
  have hd : 0 < 1 - ε := by linarith
  have hc : 2 * ε ≤ (1 - ε) * τ := by
    apply le_trans _ (mul_le_mul_of_nonneg_left base hd.le)
    linarith
  have hx : 2 * ε^2 * h ≤ (1 - ε) * τ := by
    apply le_trans _ (mul_le_mul_of_nonneg_left scaled hd.le)
    have hsq := pow_le_pow_left₀ he hs 2
    have h1 : 2 * ε^2 ≤ (1 - ε) / 2000000000 := by linarith
    linarith only [mul_le_mul_of_nonneg_right h1 hh]
  refine le_trans ?_ (add_le_add le_rfl (mul_le_mul_of_nonneg_right hl hh))
  rw [div_le_iff₀ hd]
  linarith only [hc,hx]

/-- A free carrier receives a separate relative error allowance. -/
def epigraphError (α β τ M : ℝ) := (τ + β + 2 * α * M) / (1 - α)

theorem epigraph {α β τ M G t y : ℝ} (ha : 0 ≤ α) (hlt : α < 1)
    (hb : 0 ≤ β) (ht : 0 ≤ τ) (hg : |G| ≤ M)
    (test : y ≤ τ) (error : |y - (G - t)| ≤ α * (M + |t|) + β) :
    G - t ≤ epigraphError α β τ M := by
  have hm := (abs_nonneg _).trans hg
  unfold epigraphError
  rw [le_div_iff₀ (sub_pos.mpr hlt)]
  rcases le_or_gt G t with hv|hv
  · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hv)
      (sub_nonneg.mpr hlt.le)).trans (by positivity)
  have h : |t| ≤ M + (G-t) := by
    rw [abs_le] at hg ⊢
    constructor <;> linarith
  linarith only [test, (abs_le.mp error).1, mul_le_mul_of_nonneg_left h ha]

/-- The carrier coefficient scales the whole carrier error. A zero coefficient
also gives the no-carrier formula. B includes any objective offset. -/
theorem publish_carrier (f : Expansion V T) (h : Rounds x p η)
    {κ L B a G t E : ℝ} (ha : 0 ≤ a) (bound : κ + L ≤ f.eval p)
    (subst : f.eval x = B + a * G) (epi : G - t ≤ E) :
    κ + L - η * f.sensitivity η - a * E ≤ B + a * t := by
  linarith only [bound, subst, mul_le_mul_of_nonneg_left epi ha,
    (abs_le.mp (f.displacement h)).1]

/-- A checked winner of the substituted model attains the original optimum.
Only a lower bound on all feasible substituted values and an attaining,
originally feasible winner are needed. -/
theorem exact_finish {X : Type*} (feasible : X → ℝ → Prop) (B G : X → ℝ)
    {a opt : ℝ} (ha : 0 ≤ a)
    (epi : ∀ u t, feasible u t → G u ≤ t)
    (bound : ∀ u t, feasible u t → opt ≤ B u + a * G u)
    {w : X} (win : feasible w (G w)) (cost : B w + a * G w = opt) :
    IsLeast {z | ∃ u t, feasible u t ∧ z = B u + a * t} opt := by
  refine ⟨⟨w,G w,win,cost.symm⟩, ?_⟩
  rintro z ⟨u,t,h,rfl⟩
  exact (bound u t h).trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left (epi u t h) ha))

end Minlp.PatternSafety
