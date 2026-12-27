module

public import Mathlib.Analysis.Calculus.Deriv.Comp
public import Mathlib.Analysis.Calculus.Deriv.AffineMap
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Analysis.Convex.Deriv
public import Minlp.ChordalShorDuality
public import Mathlib.Analysis.Convex.Intrinsic
public import Mathlib.Topology.Instances.Matrix
public import Mathlib.Topology.Order.IntermediateValue

@[expose] public section

/-!
# Feasibility, attainment and tightness of chordal Shor bounds

The polar image keeps each retained row and the network objective.
A point in the relative interior of the lifted domain gives the coordinates
used by the Slater proof. The resulting abstract bound attains the optimum
with the exact network infimum.
-/

noncomputable section
namespace Minlp.ChordalShor
open Matrix Finset Set Filter Topology
open scoped ComplexOrder Classical

/-- Every value between the squared endpoints is attained, using zero
for the lower endpoint when the original interval contains zero. -/
theorem square_image {l h : ℝ} (hl : l ≤ h) :
    (fun x : ℝ => x^2) '' Icc l h = Icc (squareLo l h) (max (l^2) (h^2)) := by
  have lo : ∃ x ∈ Icc l h, x^2 = squareLo l h := by
    unfold squareLo
    split
    · rename_i hz
      exact ⟨0,hz,by norm_num⟩
    rcases le_total (l^2) (h^2) with h'|h'
    · exact ⟨l,left_mem_Icc.mpr hl,(min_eq_left h').symm⟩
    · exact ⟨h,right_mem_Icc.mpr hl,(min_eq_right h').symm⟩
  have hi : ∃ x ∈ Icc l h, x^2 = max (l^2) (h^2) := by
    rcases le_total (l^2) (h^2) with h'|h'
    · exact ⟨h,right_mem_Icc.mpr hl,(max_eq_right h').symm⟩
    · exact ⟨l,left_mem_Icc.mpr hl,(max_eq_left h').symm⟩
  obtain ⟨x,hx,ex⟩ := lo
  obtain ⟨y,hy,ey⟩ := hi
  apply Set.Subset.antisymm
  · rintro _ ⟨z,hz,rfl⟩
    exact square_range hz.1 hz.2
  · rw [← ex,← ey]
    exact isPreconnected_Icc.intermediate_value hx hy (f := fun x : ℝ => x^2) (by fun_prop)

/-- Translate the affine hull to a vector space with the interior point
at zero. Every direction then admits a positive step in the domain. -/
private theorem center {E : Type*} [AddCommGroup E] [Module ℝ E] [TopologicalSpace E]
    [ContinuousAdd E] [ContinuousSMul ℝ E] {D : Set E} {z : E}
    (hz : z ∈ intrinsicInterior ℝ D) :
    ∃ A : (vectorSpan ℝ D) →ᵃ[ℝ] E, A 0 = z ∧
      (∀ u ∈ D, ∃ v, A v = u) ∧ ∀ v, ∃ t : ℝ, 0 < t ∧ A (t • v) ∈ D := by
  obtain ⟨w,hw,rfl⟩ := mem_intrinsicInterior.mp hz
  let A : (vectorSpan ℝ D) →ᵃ[ℝ] E :=
    (AffineEquiv.vaddConst ℝ (w : E)).toAffineMap.comp (vectorSpan ℝ D).subtype.toAffineMap
  have he (v : vectorSpan ℝ D) : A v = (v : E) + w := rfl
  refine ⟨A,by rw [he]; simp,fun u hu => ?_,fun v => ?_⟩
  · have h : w ∈ ((↑) ⁻¹' D : Set (affineSpan ℝ D)) := interior_subset hw
    exact ⟨⟨u-w,vsub_mem_vectorSpan ℝ hu h⟩,by rw [he]; exact sub_add_cancel _ _⟩
  · let f : ℝ → affineSpan ℝ D := fun t => ⟨A (t • v),
      vadd_mem_affineSpan_of_mem_affineSpan_of_mem_vectorSpan w.property (t • v).property⟩
    have cont : Continuous f := by
      apply Continuous.subtype_mk
      simp only [he]
      fun_prop
    have base : f 0 = w := Subtype.ext (by change A _ = _; rw [he]; simp)
    have atZero : f ⁻¹' ((↑) ⁻¹' D : Set (affineSpan ℝ D)) ∈ 𝓝[>] (0 : ℝ) :=
      mem_nhdsWithin_of_mem_nhds (cont.continuousAt.preimage_mem_nhds (by
        rw [base]
        exact mem_interior_iff_mem_nhds.mp hw))
    obtain ⟨t,ht,ht'⟩ := Filter.nonempty_of_mem (inter_mem self_mem_nhdsWithin atZero)
    exact ⟨t,ht,ht'⟩

namespace Model
variable {ι κ ρ X : Type*} [Fintype ι] (M : Model ι ρ X)

/-- In each retained row the phasor term is the trace pairing against the
polar matrix. Its rank-one rectangular image has the same network objective. -/
theorem polar_feasible (C : κ → Set ι) {v θ l h : ι → ℝ}
    (hv : ∀ i, v i ∈ Icc (l i) (h i))
    (hlo : ∀ i, M.lo i ≤ squareLo (l i) (h i))
    (hhi : ∀ i, max (l i ^ 2) (h i ^ 2) ≤ M.hi i)
    {p : X} (hp : p ∈ M.domain)
    (hr : ∀ r, if M.equality r then M.residual p (polar v θ) r = 0
      else M.residual p (polar v θ) r ≤ 0) :
    let u := rectangular v θ
    M.Accepted 0 p (vecMulVec u (star u)) ∧ M.obj p ∈ M.values C := by
  intro u
  obtain ⟨hw,hb⟩ := polar_lift C v θ l h hv
  have hx : M.Accepted 0 p (polar v θ) := by
    refine ⟨hp,fun i => ⟨(hlo i).trans (hb i).1,(hb i).2.trans (hhi i)⟩,fun r => ?_⟩
    by_cases h : M.equality r <;> simpa [h] using hr r
  rw [polar_image] at hx hw
  exact ⟨hx,p,_,hx,(posSemidef_vecMulVec_self_star u).isHermitian,hw,rfl⟩

variable [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- The unrestricted lifted domain, before imposing any priced rows. -/
def lifted (C : κ → Set ι) : Set (X × Mat ι) :=
  M.domain ×ˢ {W | W.IsHermitian ∧ LocalPSD C W}

omit [Fintype ι] in
private theorem lifted_convex (C : κ → Set ι) (h : Convex ℝ M.domain) :
    Convex ℝ (M.lifted C) := by
  apply h.prod
  rintro A ⟨ha,la⟩ B ⟨hb,lb⟩ u v hu hv _
  refine ⟨?_,fun c => ?_⟩
  · rw [IsHermitian,conjTranspose_add,conjTranspose_smul,conjTranspose_smul,
      star_trivial,star_trivial,ha.eq,hb.eq]
  obtain ⟨U,pu,eu⟩ := la c
  obtain ⟨V,pv,ev⟩ := lb c
  refine ⟨u • U + v • V,(pu.smul hu).add (pv.smul hv),fun i hi j hj => ?_⟩
  simp only [Matrix.add_apply,Matrix.smul_apply,eu i hi j hj,ev i hi j hj]

omit [NormedAddCommGroup X] [NormedSpace ℝ X] in
/-- A row side is its network part plus a linear functional of the lift. -/
private theorem side_price (r : ρ × Bool) :
    ∃ L : Mat ι →ₗ[ℝ] ℝ, ∀ x W, M.side r x W = M.side r x 0 + L W := by
  let P : Mat ι →ₗ[ℝ] ℝ :=
    { toFun := fun W => pair (M.matrix r.1) W
      map_add' := by intros; simp [pair,mul_add]
      map_smul' := by intros; simp [pair,trace_smul] }
  refine ⟨if r.2 then P else if M.equality r.1 then -P else 0,fun x W => ?_⟩
  unfold side residual
  split_ifs <;> simp [P,pair,add_comm]

private theorem chart {C : κ → Set ι} {z : X × Mat ι}
    (hz : z ∈ intrinsicInterior ℝ (M.lifted C))
    (hobj : ConvexOn ℝ M.domain M.obj)
    (hnet : ∀ r, ConvexOn ℝ M.domain (fun x => M.side r x 0))
    (hfeas : ∀ r, M.side r z.1 z.2 ≤ 0)
    (hbind : ∀ r, M.side r z.1 z.2 = 0 →
      ∃ F : X →ᵃ[ℝ] ℝ, ∀ x ∈ M.domain, F x = M.side r x 0) :
    Nonempty (M.Chart C (vectorSpan ℝ (M.lifted C))) := by
  obtain ⟨A,hA,onto,steps⟩ := center hz
  have base : A 0 ∈ M.lifted C := hA.symm ▸ intrinsicInterior_subset hz
  have lift {f : X → ℝ} (hf : ConvexOn ℝ M.domain f) :
      ConvexOn ℝ (M.lifted C) (fun y => f y.1) :=
    (hf.comp_linearMap (LinearMap.fst ℝ X (Mat ι))).subset (fun _ h => h.1)
      (M.lifted_convex C hobj.1)
  let D := A ⁻¹' M.lifted C
  refine ⟨D,fun y => (A y).1,fun y => (A y).2,?_,(lift hobj).comp_affineMap A,
    ⟨base,steps,?_,?_,?_⟩⟩
  · intro x W
    constructor
    · intro hx
      obtain ⟨y,hy⟩ := onto (x,W) hx
      exact ⟨y,show A y ∈ M.lifted C by rw [hy]; exact hx,
        congrArg Prod.fst hy,congrArg Prod.snd hy⟩
    · rintro ⟨y,hy,rfl,rfl⟩
      exact hy
  · intro r
    obtain ⟨L,eq⟩ := M.side_price r
    simp_rw [eq _ (A _).2]
    exact ((lift (hnet r)).add ((L.comp (LinearMap.snd ℝ X (Mat ι))).convexOn
      (M.lifted_convex C hobj.1))).comp_affineMap A
  · intro r
    rw [hA]
    exact hfeas r
  · intro r hr
    rw [hA] at hr
    obtain ⟨F,hF⟩ := hbind r hr
    obtain ⟨L,eq⟩ := M.side_price r
    let B := ((F.comp (LinearMap.fst ℝ X (Mat ι)).toAffineMap) +
      (L.comp (LinearMap.snd ℝ X (Mat ι))).toAffineMap).comp A
    have hB (y) (hy : A y ∈ M.lifted C) : B y = M.side r (A y).1 (A y).2 := by
      change F (A y).1 + L (A y).2 = _
      rw [hF _ hy.1,eq (A y).1 (A y).2]
    have zero : B 0 = 0 := by rw [hB _ base,hA,hr]
    refine ⟨B.linear,fun y hy => ?_⟩
    rw [B.decomp',Pi.sub_apply,zero,sub_zero,hB y hy]

variable [Fintype κ] [Fintype ρ] {C : κ → Set ι} {rank : ι → ℕ}

/-- The set of abstract bounds with the exact network infimum. -/
def exactPrices (C : κ → Set ι) : Set ℝ :=
  {v | ∃ m φ δ, M.Signs m ∧ IsGLB (M.F m '' M.domain) φ ∧
    Split C (M.H m) δ ∧ v = φ + M.omega δ}

/-- A Slater point can lie on affine row boundaries. Its relative interior
condition is imposed on the product of the network domain and the lifted
cone. All norm bounds must also follow from the explicit rows. -/
theorem attained_price (hc : Perfect C rank)
    (hs : ∀ r, Sparse C (M.matrix r)) (hh : ∀ r, (M.matrix r).IsHermitian)
    (hd : M.NormRows (C := C)) {z : X × Mat ι}
    (hz : z ∈ intrinsicInterior ℝ (M.lifted C))
    (hobj : ConvexOn ℝ M.domain M.obj)
    (hnet : ∀ r, ConvexOn ℝ M.domain (fun x => M.side r x 0))
    (hfeas : ∀ r, M.side r z.1 z.2 ≤ 0)
    (hbind : ∀ r, M.side r z.1 z.2 = 0 →
      ∃ F : X →ᵃ[ℝ] ℝ, ∀ x ∈ M.domain, F x = M.side r x 0)
    {v : ℝ} (hv : IsGLB (M.values C) v) :
    IsGreatest (M.exactPrices C) v := by
  obtain ⟨T⟩ := M.chart hz hobj hnet hfeas hbind
  have best := M.strong_duality hc hs hh hd T hv
  refine ⟨?_,?_⟩
  · obtain ⟨m,φ,δ,hm,hφ,split,eq⟩ := best.1
    refine ⟨m,φ,δ,hm,⟨?_,?_⟩,split,eq⟩
    · rintro _ ⟨x,hx,rfl⟩
      exact hφ x hx
    · intro b hb
      have h : b + M.omega δ ≤ v :=
        best.2 ⟨m,b,δ,hm,fun x hx => hb ⟨x,hx,rfl⟩,split,rfl⟩
      exact (add_le_add_iff_right _).mp (h.trans_eq eq)
  · rintro _ ⟨m,φ,δ,hm,hφ,split,rfl⟩
    exact best.2 ⟨m,φ,δ,hm,fun x hx => hφ.1 ⟨x,hx,rfl⟩,split,rfl⟩

private theorem stationary {D : Set X} {p : X} {f : X → ℝ}
    (hp : p ∈ D) (hc : ConvexOn ℝ D f) (hd : DifferentiableAt ℝ f p) :
    (∀ q ∈ D, f p ≤ f q) ↔ ∀ q ∈ D, 0 ≤ fderiv ℝ f p (q-p) := by
  constructor
  · intro h q hq
    have hm : IsMinOn f D p := fun _ h' => h _ h'
    exact hm.isLocalMinOn.hasFDerivWithinAt_nonneg hd.hasFDerivAt.hasFDerivWithinAt
      (sub_mem_posTangentConeAt_of_segment_subset (hc.1.segment_subset hp hq))
  · intro h q hq
    let L : ℝ →ᵃ[ℝ] X := AffineMap.lineMap p q
    have dh : HasDerivAt (f ∘ L) (fderiv ℝ f p (q-p)) 0 :=
      hd.hasFDerivAt.comp_hasDerivAt_of_eq 0
        (AffineMap.hasDerivAt_lineMap (a := p) (b := q)) (by simp [L])
    have le := (hc.comp_affineMap L).le_slope_of_hasDerivAt
      (by simpa [L] using hp) (by simpa [L] using hq) zero_lt_one dh
    simpa [L,slope_def_field] using (h q hq).trans le

/-- Stationarity in the network domain uses the normal cone, so the point
may lie on any number of variable bounds. -/
def kkt (p : X) (u : ι → ℂ) : Set (ρ → ℝ) :=
  {m | M.Signs m ∧ M.H m *ᵥ u = 0 ∧
    (∀ q ∈ M.domain, 0 ≤ fderiv ℝ (M.F m) p (q-p)) ∧
    ∀ r, m r * M.residual p (vecMulVec u (star u)) r = 0}

def tightDual (C : κ → Set ι) (p : X) : Set (ρ → ℝ) :=
  {m | M.Signs m ∧ Split C (M.H m) 0 ∧ IsGLB (M.F m '' M.domain) (M.obj p)}

/-- The zero-shift dual multipliers attaining a feasible cost are precisely
the KKT multipliers with PSD voltage matrix. In particular an attained,
tight dual identifies the multiplier whenever the KKT vector is unique. -/
theorem tight_multipliers {p : X} {u : ι → ℂ} (hc : Perfect C rank)
    (hs : ∀ r, Sparse C (M.matrix r))
    (hp : M.Accepted 0 p (vecMulVec u (star u)))
    (hconv : ∀ m, M.Signs m → ConvexOn ℝ M.domain (M.F m))
    (hd : ∀ m, M.Signs m → DifferentiableAt ℝ (M.F m) p) :
    M.tightDual C p = {m ∈ M.kkt p u | (M.H m).PosSemidef} ∧
    ((M.kkt p u).Subsingleton → (M.tightDual C p).Nonempty → M.kkt p u = M.tightDual C p) := by
  have eq : M.tightDual C p = {m ∈ M.kkt p u | (M.H m).PosSemidef} := by
    ext m
    constructor
    · rintro ⟨hm,⟨A,hA,eq⟩,low⟩
      have psd : (M.H m).PosSemidef := by
        rw [eq]
        simpa [diagR] using posSemidef_sum univ (fun c _ => (hA c).1)
      have lower (q) (hq : q ∈ M.domain) := low.1 (show M.F m q ∈ M.F m '' M.domain
        from ⟨q,hq,rfl⟩)
      obtain ⟨hf,hu,comp⟩ := (M.tight_iff hm hp psd lower).mp rfl
      exact ⟨⟨hm,hu,(stationary hp.1 (hconv m hm) (hd m hm)).mp
        (fun q hq => hf.trans_le (lower q hq)),comp⟩,psd⟩
    · rintro ⟨⟨hm,hu,deriv,comp⟩,psd⟩
      have sparse : Sparse C (M.H m) := by
        intro i j hij
        by_contra h
        apply hij
        rw [H,Matrix.sum_apply]
        exact sum_eq_zero fun r _ => by
          have zero : M.matrix r i j = 0 := by_contra fun he => h (hs r _ _ he)
          simp [zero]
      have arg := (stationary hp.1 (hconv m hm) (hd m hm)).mpr deriv
      have cost := (M.tight_iff hm hp psd arg).mpr ⟨rfl,hu,comp⟩
      refine ⟨hm,sparse_split hc psd sparse,?_⟩
      rw [cost]
      exact IsLeast.isGLB ⟨⟨p,hp.1,rfl⟩,by rintro _ ⟨q,hq,rfl⟩; exact arg q hq⟩
  refine ⟨eq,fun unique h => ?_⟩
  rw [eq] at h ⊢
  obtain ⟨m,hm⟩ := h
  exact Set.Subset.antisymm (fun _ hx => (unique hx hm.1).symm ▸ hm) (fun _ hx => hx.1)

end Model
variable {ι κ : Type*}

/-- Put a bus shift at its diagonal home. -/
def assigned (home : ι → ι → κ) (d : ι → ℝ) (t : ℝ) (c : κ) (i : ι) : ℝ :=
  if home i i = c then d i - t else 0

/-- With each residual entry placed in one clique, the prescribed blocks
themselves reconstruct H and have PSD differences. Their diagonal
corrections add to the requested shift less one global row charge. -/
theorem installed [Fintype ι] [Fintype κ]
    {C : κ → Set ι} {Z : κ → Mat ι} {H R : Mat ι}
    {d : ι → ℝ} {t : ℝ} {home : ι → ι → κ}
    (hz : ∀ c, (Z c).PosSemidef ∧ Supported (C c) (Z c))
    (hr : R.IsHermitian)
    (he : R = H - diagR (fun i => d i - t) - ∑ c, Z c)
    (hs : ∀ i j, home j i = home i j)
    (hc : ∀ i j, R i j ≠ 0 → i ∈ C (home i j) ∧ j ∈ C (home i j))
    (hd : ∀ i, i ∈ C (home i i)) :
    let S := fun c => Z c + piece home R c + diagR (assigned home d t c)
    let D := fun c => assigned home d t c - rowMass (piece home R c)
    H = ∑ c, S c ∧
    (∀ c, Supported (C c) (S c) ∧ Supported (C c) (diagR (D c)) ∧
      (S c - diagR (D c)).PosSemidef) ∧
    ∀ i, (∑ c, D c i) = d i - t - rowMass R i := by
  intro S D
  have reconstruct : ∑ c, piece home R c = R := by
    ext i j
    simp [piece,Matrix.sum_apply]
  have diag : ∑ c, diagR (assigned home d t c) = diagR (fun i => d i - t) := by
    ext i j
    by_cases h : i = j <;> simp [diagR,assigned,Matrix.sum_apply,h,apply_ite Complex.ofReal]
  refine ⟨?_,fun c => ?_,fun i => ?_⟩
  · unfold S
    rw [sum_add_distrib,sum_add_distrib,reconstruct,diag,he]
    abel
  · have sp : Supported (C c) (piece home R c) := by
      intro i j hij
      by_cases e : home i j = c
      · subst c
        exact hc i j (by simpa [piece] using hij)
      · simp [piece,e] at hij
    have sd : Supported (C c) (diagR (assigned home d t c)) := by
      intro i j hij
      by_cases e : i = j
      · subst j
        by_cases h : home i i = c
        · subst c
          exact ⟨hd i,hd i⟩
        · simp [diagR,assigned,h] at hij
      · simp [diagR,e] at hij
    have eq : S c - diagR (D c) = Z c + (piece home R c + diagR (rowMass (piece home R c))) := by
      have e : diagR (D c) + diagR (rowMass (piece home R c)) = diagR (assigned home d t c) := by
        unfold D
        rw [← diagR_add,sub_add_cancel]
      unfold S
      rw [← e]
      abel
    have sc := ((hz c).2.add sp).add sd
    refine ⟨sc,?_,by rw [eq]; exact (hz c).1.add (residual_psd (piece_hermitian hr hs c))⟩
    have su : Supported (C c) (S c - diagR (D c)) := eq.symm ▸ (hz c).2.add sp.repaired
    intro i j hij
    by_cases h : S c i j = 0
    · exact su i j (by simp [h,hij])
    exact sc i j h
  · simp [D,Pi.sub_apply,sum_sub_distrib,charge_once,assigned]

end Minlp.ChordalShor
