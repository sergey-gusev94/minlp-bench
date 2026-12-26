module

public import Minlp.ChordalShorBounds
public import Minlp.ChordalShorCompletion
public import Minlp.ChordalShorSlater

@[expose] public section

/-!
# Strength of the Shor certificate

All retained rows, including the two sides of every norm interval, use
the chordal pattern. Strict feasibility is required only for nonlinear
rows in affine coordinates on the lifted domain. A finite optimal value
then has an abstract certificate with zero shift.
-/

noncomputable section
open Matrix Finset
open scoped ComplexOrder Classical
namespace Minlp.ChordalShor

variable {ι κ ρ X Y : Type*} [Fintype ι] [Fintype κ] [Fintype ρ]
  [AddCommGroup Y] [Module ℝ Y] {C : κ → Set ι} {rank : ι → ℕ}

/-- Nonnegativity of a trace price on the PSD cone follows as soon as
there is a uniform finite lower bound there, by scaling rank-one matrices. -/
private theorem price_psd {A : Mat ι} (ha : A.IsHermitian)
    {b : ℝ} (hb : ∀ W : Mat ι, W.PosSemidef → b ≤ pair A W) :
    A.PosSemidef := by
  apply PosSemidef.of_dotProduct_mulVec_nonneg ha
  intro x
  apply Complex.nonneg_iff.mpr
  constructor
  · rw [← pair_rank_one]
    let W := vecMulVec x (star x)
    have hw := posSemidef_vecMulVec_self_star x
    by_contra! h
    have hn : b ≤ 0 := by simpa [pair] using hb _ PosSemidef.zero
    have hp : 0 ≤ (b - 1) / pair A W := div_nonneg_of_nonpos (by linarith) h.le
    have hl := hb _ (hw.smul hp)
    have he (t : ℝ) : pair A (t • W) = t * pair A W := by
      simp [pair, trace_smul]
    rw [he, div_mul_cancel₀ _ h.ne] at hl
    linarith
  · have h := congrArg Complex.im (ha.star_dotProduct_mulVec_comm x x)
    simp only [Complex.star_def, Complex.conj_im] at h
    linarith only [h]

namespace Model

variable (M : Model ι ρ X)

/-- Equality rows are both orientations of a single residual. -/
def side (r : ρ × Bool) (p : X) (W : Mat ι) : ℝ :=
  if r.2 then M.residual p W r.1
  else if M.equality r.1 then -M.residual p W r.1 else 0

/-- The stored rows include the explicit norm bounds used for duality. -/
def NormRows : Prop :=
  ∀ p ∈ M.domain, ∀ W : Mat ι, W.IsHermitian → LocalPSD C W →
    (∀ r, M.side r p W ≤ 0) → ∀ i, (W i i).re ∈ Set.Icc (M.lo i) (M.hi i)

/-- Full affine coordinates on the product of the network domain and
the unbounded lifted cone. Coordinates are centered at the Slater point. -/
structure Chart (C : κ → Set ι) (Y : Type*) [AddCommGroup Y] [Module ℝ Y] where
  D : Set Y
  p : Y → X
  W : Y → Mat ι
  range : ∀ x V, (x ∈ M.domain ∧ V.IsHermitian ∧ LocalPSD C V) ↔
    ∃ y ∈ D, p y = x ∧ W y = V
  obj : ConvexOn ℝ D (fun y => M.obj (p y))
  rows : Slater D (fun r y => M.side r (p y) (W y))

/-- The objective only depends on the network coordinates. -/
def values (C : κ → Set ι) : Set ℝ :=
  {v | ∃ p W, M.Accepted 0 p W ∧ W.IsHermitian ∧ LocalPSD C W ∧ v = M.obj p}

omit [Fintype ρ] in
/-- Projection preserves the feasible objective values exactly. -/
theorem dense_values (hc : Perfect C rank) (hs : ∀ r, Sparse C (M.matrix r)) :
    M.values C = {v | ∃ p W, M.Accepted 0 p W ∧ W.PosSemidef ∧ v = M.obj p} := by
  ext v
  constructor
  · rintro ⟨p,W,⟨hp,hd,hg⟩,hh,hw,rfl⟩
    obtain ⟨V,hv,he,ht⟩ := (completion hc hh).mp hw
    refine ⟨p,V,⟨hp,fun i => ?_,fun r => ?_⟩,hv,rfl⟩
    · obtain ⟨c,hi,_⟩ := hc i
      rw [he i i ⟨c,hi,hi⟩]
      exact hd i
    · simpa only [residual, ht _ (hs r)] using hg r
  · rintro ⟨p,W,hp,hw,rfl⟩
    exact ⟨p,W,hp,hw.isHermitian,local_of_psd C hw,rfl⟩

/-- Abstract bound values include any checked underestimate of the
network infimum. -/
def prices (C : κ → Set ι) : Set ℝ :=
  {v | ∃ m φ δ, M.Signs m ∧ (∀ q ∈ M.domain, φ ≤ M.F m q) ∧
    Split C (M.H m) δ ∧ v = φ + M.omega δ}

private def merge (μ : ρ × Bool → ℝ) (r : ρ) : ℝ :=
  μ (r,true) - if M.equality r then μ (r,false) else 0

private theorem combined (μ : ρ × Bool → ℝ) (p : X) (W : Mat ι) :
    ∑ r, μ r * M.side r p W = ∑ r, M.merge μ r * M.residual p W r := by
  rw [Fintype.sum_prod_type]
  refine sum_congr rfl fun i _ => ?_
  by_cases h : M.equality i <;> simp [side, merge, h, add_mul, sub_eq_add_neg]

omit [Fintype ι] in
private theorem matrix_hermitian (hh : ∀ r, (M.matrix r).IsHermitian) (m : ρ → ℝ) :
    (M.H m).IsHermitian := by
  rw [IsHermitian, H, conjTranspose_sum]
  exact sum_congr rfl fun i _ => by rw [conjTranspose_smul, (hh i).eq]; simp

omit [Fintype ι] [Fintype κ] in
private theorem matrix_sparse (hs : ∀ r, Sparse C (M.matrix r)) (m : ρ → ℝ) :
    Sparse C (M.H m) := by
  intro i j h
  by_contra hn
  apply h
  rw [H, Matrix.sum_apply]
  exact sum_eq_zero fun r _ => by
    have hz : M.matrix r i j = 0 := by
      by_contra h'
      exact hn (hs r _ _ h')
    simp [hz]

/-- No relaxation gap between dense and clique certificates is lost
in this step. A real multiplier vector suffices, and the network infimum
need not be supplied by a minimizer. -/
theorem strong_duality (hc : Perfect C rank)
    (hs : ∀ r, Sparse C (M.matrix r)) (hh : ∀ r, (M.matrix r).IsHermitian)
    (hd : M.NormRows (C := C)) (T : M.Chart C Y)
    {v : ℝ} (hv : IsGLB (M.values C) v) : IsGreatest (M.prices C) v := by
  have hdom (y : Y) (hy : y ∈ T.D) := (T.range (T.p y) (T.W y)).mpr ⟨y,hy,rfl,rfl⟩
  have hval (y : Y) (hy : y ∈ T.D) (hr : ∀ r, M.side r (T.p y) (T.W y) ≤ 0) :
      v ≤ M.obj (T.p y) := by
    obtain ⟨hp,he,hw⟩ := hdom y hy
    refine hv.1 ⟨T.p y,T.W y,⟨hp,hd _ hp _ he hw hr,fun r => ?_⟩,he,hw,rfl⟩
    have h₁ : M.residual (T.p y) (T.W y) r ≤ 0 := hr (r,true)
    by_cases h : M.equality r
    · have h₂ := hr (r,false)
      simp [side,h] at h₂
      simpa [h] using le_antisymm h₁ h₂
    · simpa [h] using h₁
  obtain ⟨μ,hm,he⟩ := T.rows.multipliers T.obj hval
  let m := M.merge μ
  have hs' : M.Signs m := by
    intro r hr
    simpa [m,merge,hr] using hm (r,true)
  have lower (q : X) (hq : q ∈ M.domain) (V : Mat ι) (hV : V.PosSemidef) :
      v ≤ M.F m q + pair (M.H m) V := by
    obtain ⟨y,hy,rfl,rfl⟩ := (T.range q V).mp ⟨hq,hV.isHermitian,local_of_psd _ hV⟩
    rw [lagrangian, ← combined]
    exact he y hy
  have hf (q : X) (hq : q ∈ M.domain) : v ≤ M.F m q := by
    simpa [pair] using lower q hq _ PosSemidef.zero
  have hpsd : (M.H m).PosSemidef := by
    have hp := (hdom 0 T.rows.base).1
    apply price_psd (M.matrix_hermitian hh m) (b := v - M.F m (T.p 0))
    intro V hV
    linarith only [lower _ hp V hV]
  refine ⟨⟨m,v,0,hs',hf,sparse_split hc hpsd (M.matrix_sparse hs m),by simp [omega]⟩, ?_⟩
  rintro _ ⟨w,b,d,hw,hb,hc',rfl⟩
  apply hv.2
  rintro _ ⟨p,W,hp,_,hW,rfl⟩
  exact M.checked_bound hw hp hW hb hc'

end Model
end Minlp.ChordalShor
