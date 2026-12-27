module

public import Minlp.RecourseCone

@[expose] public section

/-!
# The reachable-cell criterion in the original coordinates

Start with the shared polytope and independent private intervals, which may be
singletons. A rational affine chart makes the domain full dimensional. Terms
whose minimizers are constant on the chart are absorbed into the affine part.
The remaining terms give precisely the model of `ReachableCurvature`.
-/

open Set
open scoped Classical
noncomputable section
universe u
namespace Minlp.ReachableCurvature
open Model

/-- The input data before eliminating any private terms. -/
structure Source (ι n : Type*) [Fintype n] where
  R : (n → ℝ) →L[ℝ] (n → ℝ) →L[ℝ] ℝ
  c : (n → ℝ) →L[ℝ] ℝ
  k : ℝ
  b : ι → (n → ℝ) →L[ℝ] ℝ
  a : ι → ℝ
  d : ι → ℝ
  lo : ι → ℝ
  hi : ι → ℝ
  pos : ∀ i, 0 < d i
  bounds : ∀ i, lo i ≤ hi i

namespace Source

variable {ι κ : Type*} {n D : Type u} [Fintype n] (S : Source ι n)

structure Rational (S : Source ι n) : Prop where
  R : ∀ x y, (∀ i, x i ∈ rats) → (∀ i, y i ∈ rats) → S.R x y ∈ rats
  c : ∀ x, (∀ i, x i ∈ rats) → S.c x ∈ rats
  k : S.k ∈ rats
  b : ∀ i x, (∀ j, x j ∈ rats) → S.b i x ∈ rats
  a : ∀ i, S.a i ∈ rats
  d : ∀ i, S.d i ∈ rats
  lo : ∀ i, S.lo i ∈ rats
  hi : ∀ i, S.hi i ∈ rats

def opt (x : n → ℝ) (i : ι) := min (S.hi i) (max (S.lo i) ((S.b i x - S.a i) / S.d i))
def cost (x : n → ℝ) (i : ι) (v : ℝ) := S.d i * v^2 / 2 - (S.b i x - S.a i) * v
def base (x : n → ℝ) := S.R x x / 2 + S.c x + S.k

theorem opt_mem (x : n → ℝ) (i : ι) : S.opt x i ∈ Icc (S.lo i) (S.hi i) :=
  ⟨le_min (S.bounds i) (le_max_left _ _), min_le_left _ _⟩

theorem optimal (x : n → ℝ) (i : ι) (v : ℝ) (hv : v ∈ Icc (S.lo i) (S.hi i)) :
    S.cost x i (S.opt x i) ≤ S.cost x i v ∧
      (S.cost x i (S.opt x i) = S.cost x i v → v = S.opt x i) := by
  rcases (S.bounds i).eq_or_lt with he | ht
  · have h : v = S.opt x i := by
      have := S.opt_mem x i
      exact le_antisymm (hv.2.trans (he.ge.trans this.1)) (this.2.trans (he.ge.trans hv.1))
    rw [h]
    simp
  let q : Term ℝ :=
    ⟨ContinuousLinearMap.id ℝ ℝ, S.a i, S.d i, S.lo i, S.hi i, S.pos i, ht, by
      intro h
      simpa using DFunLike.congr_fun h (1:ℝ)⟩
  have h : S.cost x i (S.opt x i) + S.d i * (v - S.opt x i)^2 / 2 ≤ S.cost x i v :=
    q.cost_gap (S.b i x) hv
  have hp : 0 ≤ S.d i * (v - S.opt x i)^2 / 2 :=
    div_nonneg (mul_nonneg (S.pos i).le (sq_nonneg _)) (by norm_num)
  refine ⟨(le_add_of_nonneg_right hp).trans h, fun he => ?_⟩
  by_contra hne
  have hpos := half_pos (mul_pos (S.pos i) (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)))
  linarith

variable [Fintype ι]

def objective (x : n → ℝ) (v : ι → ℝ) := S.base x + ∑ i, S.cost x i (v i)
def marginal (x : n → ℝ) := S.objective x (S.opt x)

/-- Clipping recovers the unique minimizing private vector, including
degenerate intervals and constant scores. -/
theorem recover (x : n → ℝ) :
    (∀ i, S.opt x i ∈ Icc (S.lo i) (S.hi i)) ∧ S.objective x (S.opt x) = S.marginal x ∧
      ∀ v : ι → ℝ, (∀ i, v i ∈ Icc (S.lo i) (S.hi i)) →
        S.marginal x ≤ S.objective x v ∧ (S.objective x v = S.marginal x → v = S.opt x) := by
  refine ⟨S.opt_mem x, rfl, fun v hv => ?_⟩
  have h (i) := S.optimal x i (v i) (hv i)
  have hl : ∀ i ∈ Finset.univ, S.cost x i (S.opt x i) ≤ S.cost x i (v i) :=
    fun i _ => (h i).1
  refine ⟨add_le_add_right (Finset.sum_le_sum hl) _, fun he => ?_⟩
  funext i
  exact (h i).2 ((Finset.sum_eq_sum_iff_of_le hl).mp (add_left_cancel he.symm) i
    (Finset.mem_univ _))

variable [Fintype D] (p : n → ℝ) (T : (D → ℝ) →L[ℝ] (n → ℝ))

/-- Exactly the private terms with two proper threshold hyperplanes. -/
def keep (i : ι) := S.lo i < S.hi i ∧ (S.b i).comp T ≠ 0

abbrev Active := {i // S.keep T i}
abbrev Fixed := {i // ¬ S.keep T i}

def reduced : Model (S.Active T) (D → ℝ) where
  R := (ContinuousLinearMap.precomp ℝ T).comp (S.R.comp T)
  c := S.c.comp T + (2 : ℝ)⁻¹ • ((S.R p).comp T + (S.R.flip p).comp T) -
    ∑ i : S.Fixed T, S.opt p i • (S.b i).comp T
  k := S.base p + ∑ i : S.Fixed T, S.cost p i (S.opt p i)
  q := fun i => ⟨(S.b i).comp T, S.a i - S.b i p, S.d i, S.lo i, S.hi i,
    S.pos i, i.property.1, i.property.2⟩

omit [Fintype ι] [Fintype D] in
private theorem fixed_opt (i : S.Fixed T) (y : D → ℝ) :
    S.opt (p + T y) i = S.opt p i := by
  rcases (S.bounds i).eq_or_lt with he | ht
  · have h₁ := S.opt_mem (p + T y) i
    have h₂ := S.opt_mem p i
    exact le_antisymm (h₁.2.trans (he.ge.trans h₂.1)) (h₂.2.trans (he.ge.trans h₁.1))
  have h : (S.b i).comp T = 0 := by
    by_contra hn
    exact i.property ⟨ht,hn⟩
  have e : S.b i (T y) = 0 := DFunLike.congr_fun h y
  simp only [opt, map_add, e, add_zero]

/-- The reduction preserves the marginal on every point of the chart. -/
theorem reduce_marginal (y : D → ℝ) :
    S.marginal (p + T y) = (S.reduced p T).marginal y := by
  have ha (i : S.Active T) : S.cost (p + T y) i (S.opt (p + T y) i) =
      ((S.reduced p T).q i).value y := by
    simp only [cost, opt, reduced, Term.value, Term.cost, Term.opt, Term.raw,
      ContinuousLinearMap.comp_apply, map_add,
      show S.b i p + S.b i (T y) - S.a i = S.b i (T y) - (S.a i - S.b i p) by ring]
  have hf (i : S.Fixed T) : S.cost (p + T y) i (S.opt (p + T y) i) =
      S.cost p i (S.opt p i) - S.opt p i * S.b i (T y) := by
    rw [S.fixed_opt p T i y]
    simp only [cost, map_add]
    ring
  unfold marginal objective Model.marginal
  rw [← Fintype.sum_subtype_add_sum_subtype (S.keep T)]
  simp only [ha, hf, Finset.sum_sub_distrib]
  simp only [base, Model.base, reduced, ContinuousLinearMap.precomp_apply,
    ContinuousLinearMap.comp_apply, ContinuousLinearMap.flip_apply, sub_apply,
    add_apply, smul_apply, sum_apply,
    smul_eq_mul, map_add]
  ring

theorem reduce_rational (h : S.Rational) (hp : ∀ j, p j ∈ rats)
    (hT : ∀ y, (∀ j, y j ∈ rats) → ∀ j, T y j ∈ rats) : (S.reduced p T).RationalData := by
  have ho (i) := clip_rational (h.lo i) (h.hi i) (h.a i) (h.b i _ hp) (h.d i)
  have two : (2 : ℝ) ∈ rats := by simp
  refine ⟨fun x y hx hy => h.R _ _ (hT x hx) (hT y hy), fun y hy => ?_, ?_,
    fun i x hx => h.b i _ (hT x hx), fun i => rats.sub_mem (h.a i) (h.b i _ hp),
    fun i => h.d i, fun i => h.lo i, fun i => h.hi i⟩
  · have ht := hT y hy
    simp only [reduced, sub_apply, add_apply, sum_apply, smul_apply, smul_eq_mul,
      ContinuousLinearMap.comp_apply, ContinuousLinearMap.flip_apply]
    exact rats.sub_mem (rats.add_mem (h.c _ ht) (rats.mul_mem (rats.inv_mem two)
      (rats.add_mem (h.R _ _ hp ht) (h.R _ _ ht hp))))
      (sum_mem fun i _ => rats.mul_mem (ho i) (h.b i _ ht))
  · refine rats.add_mem (rats.add_mem (rats.add_mem (rats.div_mem (h.R _ _ hp hp) two)
      (h.c _ hp)) h.k) (sum_mem fun i _ => ?_)
    exact rats.sub_mem (rats.div_mem (rats.mul_mem (h.d i) (rats.pow_mem (ho i) 2)) two)
      (rats.mul_mem (rats.sub_mem (h.b i _ hp) (h.a i)) (ho i))

/-- Restricting the lifted formulation to any shared declarations such as
integrality preserves the projection onto shared coordinates and height. -/
theorem project (A : Rows κ (n → ℝ)) (hs : ∀ w ∈ A.domain, ∃ y, w = p + T y)
    (hb : Bornology.IsBounded (A.pull p T).domain)
    (hfull : (interior (A.pull p T).domain).Nonempty)
    (hr : (S.reduced p T).RationalData)
    (hpass : (S.reduced p T).passes (A.pull p T).domain) :
    let M := S.reduced p T
    let B := A.pull p T
    ∃ P : ∀ m : M.Patterns B.domain, M.Piece B.domain m.val, (∀ m, (P m).Rational) ∧
      ∀ (decl : (n → ℝ) → Prop) w θ,
        (decl w ∧ w ∈ A.domain ∧ ∃ y, w = p + T y ∧ M.conicEpigraph B P y θ) ↔
          decl w ∧ w ∈ A.domain ∧ S.marginal w ≤ θ := by
  obtain ⟨P,hP,he⟩ := rational_reformulation hr (A.pull p T) hb hfull hpass
  refine ⟨P,hP,fun decl w θ => ?_⟩
  constructor
  · rintro ⟨hd,hw,y,rfl,hy⟩
    exact ⟨hd,hw,by rw [S.reduce_marginal]; exact ((he y θ).mp hy).2⟩
  · rintro ⟨hd,hw,hθ⟩
    obtain ⟨y,rfl⟩ := hs w hw
    rw [S.reduce_marginal] at hθ
    exact ⟨hd,hw,y,rfl,(he y θ).mpr ⟨(A.mem_pull p T y).mpr hw,hθ⟩⟩

/-- For every nonempty bounded rational input, the reachable cell test in
rational chart coordinates decides convexity on the original polytope.
On success the cone description has rational coefficients throughout. -/
theorem exact_reformulation [Fintype κ] (A : Rows κ (n → ℝ)) (h : S.Rational)
    (hr : ∀ i, A.rhs i ∈ rats) (hl : ∀ i x, (∀ j, x j ∈ rats) → A.lhs i x ∈ rats)
    (hne : A.domain.Nonempty) (hb : Bornology.IsBounded A.domain) :
    ∃ (D : Type u) (_ : Fintype D) (p : n → ℝ) (T : (D → ℝ) →L[ℝ] (n → ℝ)),
      let M := S.reduced p T
      let B := A.pull p T
      p ∈ A.domain ∧ (∀ j, p j ∈ rats) ∧ Function.Injective T ∧
      (∀ y, (∀ j, y j ∈ rats) → ∀ j, T y j ∈ rats) ∧
      (∀ w ∈ A.domain, ∃ y, w = p + T y) ∧
      (interior B.domain).Nonempty ∧ Bornology.IsBounded B.domain ∧
      (∀ i, B.rhs i ∈ rats) ∧ (∀ i y, (∀ j, y j ∈ rats) → B.lhs i y ∈ rats) ∧
      M.RationalData ∧ (ConvexOn ℝ A.domain S.marginal ↔ M.passes B.domain) ∧
      (M.passes B.domain →
        ∃ P : ∀ m : M.Patterns B.domain, M.Piece B.domain m.val, (∀ m, (P m).Rational) ∧
          ∀ (decl : (n → ℝ) → Prop) w θ,
            (decl w ∧ w ∈ A.domain ∧ ∃ y, w = p + T y ∧ M.conicEpigraph B P y θ) ↔
              decl w ∧ w ∈ A.domain ∧ S.marginal w ≤ θ) := by
  obtain ⟨D,inst,p,T,hp,hpr,hi,hT,hs,hf,hb'⟩ := A.chart hr hl hne hb
  have hM := S.reduce_rational p T h hpr hT
  obtain ⟨hr',hl'⟩ := A.pull_rational hr hl hpr hT
  refine ⟨D,inst,p,T,hp,hpr,hi,hT,hs,hf,hb',hr',hl',hM,?_,S.project p T A hs hb' hf hM⟩
  rw [A.convexOn_iff_pull S.marginal p T hs]
  simp only [S.reduce_marginal]
  exact (S.reduced p T).convexOn_iff (A.pull p T).convex hf

end Source
end Minlp.ReachableCurvature
