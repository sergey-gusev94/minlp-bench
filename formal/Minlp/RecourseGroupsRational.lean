module

public import Minlp.RecourseGroups
public import Minlp.RecourseConeAnalysis
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul

@[expose] public section

/-!
# Rational score ranges and coefficients for the proportional-group formulation

A linear score on a bounded rational domain attains rational endpoints.
At a maximizer, take a rational point in the face given by the tight rows.
Extending the segment from this point slightly beyond the maximizer shows
that both points have the same score. This also works for a constant score.
-/

open Set Filter Topology
noncomputable section
open scoped Classical
namespace Minlp.ReachableCurvature
variable {n κ μ ι : Type*} [Fintype n]

namespace Model.Rows

variable [Fintype μ] (D : Model.Rows μ (n → ℝ))

private lemma rational_max (hr : ∀ i, D.rhs i ∈ rats)
    (hl : ∀ i x, (∀ j, x j ∈ rats) → D.lhs i x ∈ rats) (hb : Bornology.IsBounded D.domain)
    (f : (n → ℝ) →L[ℝ] ℝ) (hf : ∀ x, (∀ j, x j ∈ rats) → f x ∈ rats)
    {x : n → ℝ} (hx : x ∈ D.domain) (hm : IsMaxOn f D.domain x) : f x ∈ rats := by
  classical
  let tight := {i : μ // D.lhs i x = D.rhs i}
  let face : Model.Rows (μ ⊕ tight) (n → ℝ) :=
    ⟨Sum.elim D.lhs (fun i => -D.lhs i.val), Sum.elim D.rhs (fun i => -D.rhs i.val)⟩
  have sub : face.domain ⊆ D.domain := fun _ hy i => hy (Sum.inl i)
  have mem : x ∈ face.domain := by
    rintro (i|i)
    · exact hx i
    exact neg_le_neg i.property.ge
  have left (i) : face.rhs i ∈ rats := by
    cases i with
    | inl i => exact hr i
    | inr i => exact rats.neg_mem (hr i.val)
  have right (i y) (hy : ∀ j, y j ∈ rats) : face.lhs i y ∈ rats := by
    cases i with
    | inl i => exact hl i y hy
    | inr i => exact rats.neg_mem (hl i.val y hy)
  obtain ⟨_,_,p,_,hp,hp',_⟩ := face.chart left right ⟨x,mem⟩ (hb.subset sub)
  have hev : ∀ᶠ t : ℝ in 𝓝[>] 0, x + t • (x - p) ∈ D.domain := by
    apply eventually_all.mpr
    intro i
    rcases (hx i).eq_or_lt with h|h
    · have he : D.lhs i p = D.rhs i :=
        le_antisymm (sub hp i) (neg_le_neg_iff.mp (hp (Sum.inr ⟨i,h⟩)))
      exact Eventually.of_forall fun t => by simp [map_add, map_smul, map_sub,h,he]
    have hc : Continuous (fun t : ℝ => D.lhs i (x + t • (x - p))) :=
      (D.lhs i).continuous_of_finiteDimensional.comp (by fun_prop)
    exact ((hc.continuousWithinAt (s := Ioi 0) (x := 0)).tendsto.eventually
      (gt_mem_nhds (by simpa using h : D.lhs i (x + (0:ℝ) • (x - p)) < D.rhs i))).mono
        fun _ h' => le_of_lt h'
  obtain ⟨t,ht,ht'⟩ := (hev.and self_mem_nhdsWithin).exists
  have ht0 : 0 < t := ht'
  have eq : f x = f p := by
    have h : f (x + t • (x - p)) ≤ f x := hm ht
    rw [map_add, map_smul, smul_eq_mul, map_sub] at h
    exact le_antisymm (sub_nonpos.mp (nonpos_of_mul_nonpos_right
      ((add_le_iff_nonpos_right _).mp h) ht0)) (hm (sub hp))
  exact eq.symm ▸ hf p hp'

/-- Exact endpoints of the score interval after affine reduction. -/
theorem score_range (hr : ∀ i, D.rhs i ∈ rats)
    (hl : ∀ i x, (∀ j, x j ∈ rats) → D.lhs i x ∈ rats) (hb : Bornology.IsBounded D.domain)
    (hint : (interior D.domain).Nonempty) (f : (n → ℝ) →L[ℝ] ℝ) (hn : f ≠ 0)
    (hf : ∀ x, (∀ j, x j ∈ rats) → f x ∈ rats) :
    ∃ a b, a ∈ rats ∧ b ∈ rats ∧ a < b ∧ f '' D.domain = Icc a b := by
  have hc : IsClosed D.domain := by
    unfold domain
    rw [ofPred_forall]
    exact isClosed_iInter fun i => isClosed_le (D.lhs i).continuous_of_finiteDimensional
      continuous_const
  have hk := Metric.isCompact_iff_isClosed_bounded.mpr ⟨hc, hb⟩
  have ne := hint.mono interior_subset
  obtain ⟨x,hx,hmin⟩ := hk.exists_isMinOn ne f.continuous.continuousOn
  obtain ⟨y,hy,hmax⟩ := hk.exists_isMaxOn ne f.continuous.continuousOn
  have hneg : IsMaxOn (-f) D.domain x := fun _ hz => neg_le_neg (hmin hz)
  have hrat := D.rational_max hr hl hb (-f) (fun z hz => rats.neg_mem (hf z hz)) hx hneg
  refine ⟨f x, f y, ?_, D.rational_max hr hl hb f hf hy hmax, ?_, ?_⟩
  · simpa using rats.neg_mem hrat
  · by_contra! h
    obtain ⟨z,hz⟩ := hint
    apply hn
    refine ContinuousLinearMap.ext fun v => ?_
    have he (w) (hw : w ∈ D.domain) : f w = f x :=
      le_antisymm (le_trans (hmax hw) h) (hmin hw)
    have ht : Tendsto (fun t : ℝ => z + t • v) (𝓝[>] 0) (𝓝 z) := by
      have cc : Continuous fun t : ℝ => z + t • v := by fun_prop
      simpa using (cc.continuousWithinAt (s := Ioi 0) (x := 0)).tendsto
    obtain ⟨t,ht',ht0⟩ :=
      ((ht.eventually (mem_interior_iff_mem_nhds.mp hz)).and self_mem_nhdsWithin).exists
    have hw := he _ ht'
    rw [map_add, map_smul, smul_eq_mul, he z (interior_subset hz)] at hw
    exact (mul_eq_zero.mp ((add_eq_left).mp hw)).resolve_left (show 0 < t from ht0).ne'
  · have hI := (D.convex.isPreconnected.image f f.continuous.continuousOn).ordConnected
    refine Subset.antisymm ?_ (hI.out ⟨x,hx,rfl⟩ ⟨y,hy,rfl⟩)
    rintro _ ⟨z,hz,rfl⟩
    exact ⟨hmin hz,hmax hz⟩

end Model.Rows

namespace Group

variable [Fintype ι] (G : Group ι)

/-- Apply the source derivative in one dimension. In particular, the slope
used as a linear coefficient is valid at a breakpoint of any multiplicity. -/
theorem profile_derivative (γ t : ℝ) : HasDerivAt (G.profile γ) (G.slope γ t) t := by
  let proj : (Unit → ℝ) →L[ℝ] ℝ := ContinuousLinearMap.proj ()
  let line : ℝ →L[ℝ] (Unit → ℝ) := ContinuousLinearMap.pi fun _ => ContinuousLinearMap.id ℝ ℝ
  let S : Source ι Unit := {
    R := (γ • proj).smulRight proj
    c := 0
    k := 0
    b := fun i => (G.q i).b.comp proj
    a := fun i => (G.q i).a
    d := fun i => (G.q i).d
    lo := fun i => (G.q i).lo
    hi := fun i => (G.q i).hi
    pos := fun i => (G.q i).pos
    bounds := fun i => (G.q i).bounds.le }
  have he : S.marginal ∘ line = G.profile γ := by
    ext y
    change γ * y * y / 2 + 0 + 0 + ∑ i, (G.q i).value y = _
    unfold profile
    ring
  have hs : (S.gradient (line t)).comp line 1 = G.slope γ t := by
    simp only [Source.gradient, S, ContinuousLinearMap.comp_apply, ContinuousLinearMap.flip_apply,
      add_apply, smul_apply, sum_apply, ContinuousLinearMap.smulRight_apply,
      zero_apply, smul_eq_mul, neg_mul, Finset.sum_neg_distrib]
    change (2:ℝ)⁻¹ * (γ * t * 1 + γ * 1 * t) + 0 + -(∑ i, (G.q i).opt t * (G.q i).b 1) = _
    unfold slope
    ring
  rw [← he, ← hs]
  exact ((S.marginal_derivative (line t)).comp t line.hasFDerivAt).hasDerivAt

theorem continuous_slope (γ : ℝ) : Continuous (G.slope γ) := by
  unfold slope Term.opt Term.raw
  fun_prop

theorem slope_derivative (γ : ℝ) (j : G.Segment) {t : ℝ} (ht : t ∈ Ioo j.val (G.right j)) :
    HasDerivAt (G.slope γ) (γ - G.active j) t := by
  have hd := (((hasDerivAt_id' t).sub_const t).const_mul (γ - G.active j)).const_add (G.slope γ t)
  rw [mul_one] at hd
  apply hd.congr_of_eventuallyEq
  filter_upwards [isOpen_Ioo.mem_nhds ht] with u hu
  exact G.slope_increment γ j (Ioo_subset_Icc_self ht) (Ioo_subset_Icc_self hu)

/-- All additional scalar data appearing in the lifted program. -/
structure Rational : Prop where
  offset : G.A ∈ rats
  gamma : G.gamma ∈ rats
  initial : G.profile G.gamma G.A ∈ rats
  width : ∀ j, G.right j - j.val ∈ rats
  linear : ∀ j : G.Segment, G.slope G.gamma j.val ∈ rats
  quadratic : ∀ j, G.gamma - G.active j ∈ rats

theorem rational (hA : G.A ∈ rats) (hB : G.B ∈ rats) (hr : ∀ i, (G.q i).b 1 ∈ rats)
    (ha : ∀ i, (G.q i).a ∈ rats) (hd : ∀ i, (G.q i).d ∈ rats)
    (hl : ∀ i, (G.q i).lo ∈ rats) (hu : ∀ i, (G.q i).hi ∈ rats) : G.Rational := by
  have hb {x} (hx : x ∈ G.breaks) : x ∈ rats := by
    simp only [breaks, Finset.mem_insert, Finset.mem_filter, Finset.mem_union,
      Finset.mem_image] at hx
    rcases hx with rfl|rfl|⟨(⟨i,_,rfl⟩ | ⟨i,_,rfl⟩),_⟩
    · exact hA
    · exact hB
    · exact rats.div_mem (rats.add_mem (ha i) (rats.mul_mem (hd i) (hl i))) (hr i)
    · exact rats.div_mem (rats.add_mem (ha i) (rats.mul_mem (hd i) (hu i))) (hr i)
  have hac (j) : G.active j ∈ rats := by
    apply sum_mem
    intro i _
    unfold Term.loss
    split
    · exact rats.div_mem (rats.pow_mem (hr i) _) (hd i)
    · exact rats.zero_mem
  have hg : G.gamma ∈ rats := by
    unfold gamma
    obtain ⟨j,_,hj⟩ := Finset.exists_mem_eq_sup' (s := Finset.univ)
      ⟨⟨G.A,G.first_mem⟩, Finset.mem_univ _⟩ G.active
    rw [hj]
    exact hac j
  have hr' (i) {t} (ht : t ∈ rats) : (G.q i).b t ∈ rats := by
    rw [show (G.q i).b t = t * (G.q i).b 1 by simpa using (G.q i).b.map_smul t (1:ℝ)]
    exact rats.mul_mem ht (hr i)
  have ho (i) {t} (ht : t ∈ rats) : (G.q i).opt t ∈ rats :=
    Model.clip_rational (hl i) (hu i) (ha i) (hr' i ht) (hd i)
  have htwo : (2:ℝ) ∈ rats := ⟨2,by simp⟩
  refine ⟨hA,hg,?_,fun j => rats.sub_mem (hb (G.right_spec j).1) (hb (G.start_mem j)),
    ?_,fun j => rats.sub_mem hg (hac j)⟩
  · refine rats.add_mem (rats.div_mem (rats.mul_mem hg (rats.pow_mem hA _)) htwo)
      (sum_mem fun i _ => ?_)
    exact rats.sub_mem (rats.div_mem (rats.mul_mem (hd i) (rats.pow_mem (ho i hA) _)) htwo)
      (rats.mul_mem (rats.sub_mem (hr' i hA) (ha i)) (ho i hA))
  intro j
  have hj := hb (G.start_mem j)
  exact rats.sub_mem (rats.mul_mem hg hj)
    (sum_mem fun i _ => rats.mul_mem (ho i hj) (hr i))

end Group

namespace Model

variable (M : Model ι (n → ℝ))

/-- The classes of proportional loadings use real multiples of either sign. -/
def proportional : Setoid ι where
  r i j := ∃ r : ℝ, r ≠ 0 ∧ ∀ y, (M.q i).b y = r * (M.q j).b y
  iseqv := by
    constructor
    · exact fun i => ⟨1,one_ne_zero,fun _ => (one_mul _).symm⟩
    · rintro i j ⟨r,hr,h⟩
      exact ⟨r⁻¹,inv_ne_zero hr,fun y => by rw [h y,inv_mul_cancel_left₀ hr]⟩
    rintro i j k ⟨r,hr,h⟩ ⟨s,hs,h'⟩
    exact ⟨r*s,mul_ne_zero hr hs,fun y => by rw [h y,h' y,mul_assoc]⟩

abbrev Classes := Quotient M.proportional

private lemma factor_rational (h : M.RationalData) {i j : ι} {r : ℝ}
    (hm : ∀ y, (M.q i).b y = r * (M.q j).b y) : r ∈ rats := by
  have nz : ∃ k, (M.q j).b (Pi.single k 1) ≠ 0 := by
    by_contra! he
    apply (M.q j).proper
    apply ContinuousLinearMap.ext
    have hz : (M.q j).b.toLinearMap = 0 :=
      (Pi.basisFun ℝ n).ext fun k => by simp [he]
    exact fun x => DFunLike.congr_fun hz x
  obtain ⟨k,hk⟩ := nz
  have hy (l) : (Pi.single k 1 : n → ℝ) l ∈ rats := by
    simp only [Pi.single_apply]
    split <;> simp
  rw [show r = (M.q i).b (Pi.single k 1) / (M.q j).b (Pi.single k 1) by
    rw [hm,mul_div_cancel_right₀ _ hk]]
  exact rats.div_mem (h.b i _ hy) (h.b j _ hy)

variable [Fintype ι]

/-- Choose one member of each class to supply its score. The score intervals
and every added coefficient are rational. -/
theorem group_classes [Fintype μ] (h : M.RationalData) (D : Rows μ (n → ℝ))
    (hr : ∀ i, D.rhs i ∈ rats)
    (hl : ∀ i x, (∀ j, x j ∈ rats) → D.lhs i x ∈ rats) (hb : Bornology.IsBounded D.domain)
    (hint : (interior D.domain).Nonempty) :
    ∃ P : Grouping M M.Classes, P.tag = Quotient.mk M.proportional ∧
      (∀ g, P.score g = (M.q g.out).b) ∧
      (∀ g, P.score g '' D.domain = Icc (P.A g) (P.B g)) ∧
      (∀ g, (P.group g).Rational) ∧
      Fintype.card (Σ g, (P.group g).Segment) ≤ 3 * Fintype.card ι := by
  let f (g : M.Classes) := (M.q g.out).b
  let tag := Quotient.mk M.proportional
  have hp (i) : ∃ r : ℝ, r ≠ 0 ∧ ∀ y, (M.q i).b y = r * f (tag i) y :=
    M.proportional.symm (Quotient.mk_out i)
  choose r hn hm using hp
  choose a b ha hb' hlt hI using fun g => D.score_range hr hl hb hint (f g)
    (M.q g.out).proper (h.b g.out)
  let P : Grouping M M.Classes := ⟨tag,f,r,hn,hm,a,b,hlt⟩
  refine ⟨P,rfl,fun _ => rfl,hI,?_,?_⟩
  · intro g
    refine (P.group g).rational (ha g) (hb' g) ?_ (fun i => h.a i.val) (fun i => h.d i.val)
      (fun i => h.lo i.val) (fun i => h.hi i.val)
    intro i
    have hrat := M.factor_rational h (i := i.val) (j := (tag i.val).out) (hm i.val)
    simpa only [P, Grouping.group, smul_apply, ContinuousLinearMap.id_apply, smul_eq_mul,
      mul_one] using hrat
  · have hcard : Fintype.card M.Classes ≤ Fintype.card ι :=
      Fintype.card_le_of_surjective tag Quotient.mk_surjective
    exact P.variable_count.trans (by omega)

end Model

namespace Source
universe u

/-- The original-coordinate quadratic representation. The score intervals
are exact, the data are rational, and the height comparison holds even before
testing the residual Hessian. Passing the test ensures a convex objective. -/
theorem quadratic_reformulation {n : Type u} [Fintype n] [Fintype ι] [Fintype κ]
    (S : Source ι n) (A : Model.Rows κ (n → ℝ)) (h : S.Rational)
    (hr : ∀ i, A.rhs i ∈ rats) (hl : ∀ i x, (∀ j, x j ∈ rats) → A.lhs i x ∈ rats)
    (hne : A.domain.Nonempty) (hb : Bornology.IsBounded A.domain) :
    ∃ (D : Type u) (_ : Fintype D) (p : n → ℝ) (T : (D → ℝ) →L[ℝ] (n → ℝ)),
      let M := S.reduced p T
      let B := A.pull p T
      ∃ P : Grouping M M.Classes,
        (∀ j, p j ∈ rats) ∧ (∀ y, (∀ i, y i ∈ rats) → ∀ j, T y j ∈ rats) ∧
        M.RationalData ∧ P.tag = Quotient.mk M.proportional ∧
        (∀ g, P.score g = (M.q g.out).b) ∧
        (∀ g, P.score g '' B.domain = Icc (P.A g) (P.B g)) ∧
        (∀ g, (P.group g).Rational) ∧
        Fintype.card (Σ g, (P.group g).Segment) ≤ 3 * Fintype.card (S.Active T) ∧
        ((∀ v, 0 ≤ P.hessian v) → ConvexOn ℝ univ P.lifted ∧ ConvexOn ℝ A.domain S.marginal) ∧
        ∀ (decl : (n → ℝ) → Prop) w θ,
          (decl w ∧ w ∈ A.domain ∧ ∃ y x, w = p + T y ∧ P.feasible y x ∧ P.lifted (y,x) ≤ θ) ↔
            decl w ∧ w ∈ A.domain ∧ ∃ u, (∀ i, u i ∈ Icc (S.lo i) (S.hi i)) ∧ S.objective w u ≤ θ := by
  obtain ⟨D,inst,p,T,_,hp,_,hT,hs,hint,hb',hr',hl',hM,_⟩ := S.exact_reformulation A h hr hl hne hb
  obtain ⟨P,ht,hf,hI,hq,hc⟩ := (S.reduced p T).group_classes hM (A.pull p T) hr' hl' hb' hint
  have hrange (y) (hy : y ∈ (A.pull p T).domain) : P.InRange y := by
    intro g
    rw [← hI]
    exact ⟨y,hy,rfl⟩
  refine ⟨D,inst,p,T,P,hp,hT,hM,ht,hf,hI,hq,hc,?_,?_⟩
  · intro hpsd
    refine ⟨P.lifted_convex hpsd,?_⟩
    rw [A.convexOn_iff_pull S.marginal p T hs]
    simp only [S.reduce_marginal]
    exact P.marginal_convex (A.pull p T).convex hrange hpsd
  intro decl w θ
  constructor
  · rintro ⟨hd,hw,y,x,rfl,hx,hθ⟩
    refine ⟨hd,hw,_,(S.recover _).1,(S.recover _).2.1.trans_le ?_⟩
    rw [S.reduce_marginal]
    exact (P.lower (hrange y ((A.mem_pull p T y).mpr hw)) hx).trans hθ
  rintro ⟨hd,hw,u,hu,hθ⟩
  obtain ⟨y,rfl⟩ := hs w hw
  have hy := hrange y ((A.mem_pull p T y).mpr hw)
  refine ⟨hd,hw,y,P.ordered y,rfl,P.feasible_ordered hy,?_⟩
  rw [P.attained hy, ← S.reduce_marginal]
  exact ((S.recover _).2.2 u hu).1.trans hθ

end Source
end Minlp.ReachableCurvature
