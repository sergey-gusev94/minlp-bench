module

public import Minlp.AffineLaws
public import Minlp.FiniteFarkas
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Martingale couplings for the common-factor hull

The affine-input test in `report/theory/common-factor-compatible-laws/method.tex`
needs joint masses with prescribed row sums, column sums and row moments.
Apply the finite multiplier theorem to affine minorants, one per source atom.
Their pointwise maximum is convex, so convex order gives the dual inequality.
The resulting multipliers are exactly the joint masses.
-/

noncomputable section
namespace Minlp.AffineLaws
open Minlp.AnchorEnvelope Finset

/-- A finite family of lines has a convex upper envelope. -/
private theorem envelope {I : Type*} [Fintype I] (ne : (univ : Finset I).Nonempty)
    (u v : I → ℝ) :
    ∃ f : ℝ → ℝ, ConvexOn ℝ Set.univ f ∧
      (∀ t i, u i + v i * t ≤ f t) ∧ (∀ t, ∃ i, f t = u i + v i * t) := by
  choose k _ hk using fun t => exists_max_image univ (fun i => u i + v i*t) ne
  let f (t : ℝ) := u (k t) + v (k t)*t
  have bound (t i) : u i + v i*t ≤ f t := hk t i (mem_univ _)
  refine ⟨f, ⟨convex_univ, ?_⟩, bound, fun t => ⟨k t, rfl⟩⟩
  intro x _ y _ a b ha hb hab
  simp only [smul_eq_mul]
  let i := k (a*x+b*y)
  calc
    f (a*x+b*y) = a*(u i + v i*x) + b*(u i + v i*y) := by
      change u i + v i * (a*x+b*y) = _
      linear_combination -u i * hab
    _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left (bound x i) ha)
      (mul_le_mul_of_nonneg_left (bound y i) hb)

private abbrev Test (μ ν : Law) :=
  (Fin μ.size → ℝ) × (Fin μ.size → ℝ) × (Fin ν.size → ℝ)

private def slack (μ ν : Law) (ij : Fin μ.size × Fin ν.size) : Test μ ν →ₗ[ℝ] ℝ where
  toFun x := x.2.2 ij.2 - (x.1 ij.1 + x.2.1 ij.1 * ν.x ij.2)
  map_add' x y := by simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply]; ring
  map_smul' a x := by simp [mul_sub, mul_add, mul_assoc]

private def margin (μ ν : Law) : Test μ ν →ₗ[ℝ] ℝ where
  toFun x := (∑ j, ν.p j * x.2.2 j) - ∑ i, μ.p i * (x.1 i + x.2.1 i * μ.x i)
  map_add' x y := by
    simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, add_mul,
      add_add_add_comm (x.1 _) (y.1 _), mul_add, sum_add_distrib]
    ring
  map_smul' a x := by
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, RingHom.id_apply,
      mul_sub, mul_sum, mul_assoc, mul_add]
    simp only [mul_left_comm a]

/-- Discrete Strassen for any two finite probability laws, allowing repeated
atoms, different support sizes and zero masses. -/
theorem finite_strassen : FiniteStrassen := by
  intro μ ν hp hq ht _ ord
  have ne : (univ : Finset (Fin μ.size)).Nonempty := by
    by_contra! he
    simp [Law.total, he] at ht
  have nonneg (x : Test μ ν) (hx : ∀ ij, (0 : ℝ) = 0 → 0 ≤ slack μ ν ij x) :
      0 ≤ margin μ ν x := by
    obtain ⟨f, hf, hle, hit⟩ := envelope ne x.1 x.2.1
    apply sub_nonneg.mpr
    calc
      _ ≤ μ.expect f := sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (hle (μ.x i) i) (hp i)
      _ ≤ ν.expect f := ord f hf
      _ ≤ _ := by
        refine sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (hq j)
        obtain ⟨i, hi⟩ := hit (ν.x j)
        rw [hi]
        exact sub_nonneg.mp (hx (i,j) rfl)
  obtain ⟨m, hm, _, identity⟩ := finite_farkas (slack μ ν) (fun _ => 0) (margin μ ν) nonneg
  have eq (u v : Fin μ.size → ℝ) (w : Fin ν.size → ℝ) :
      (∑ j, ν.p j * w j) - (∑ i, μ.p i * (u i + v i * μ.x i)) =
        ∑ i, ∑ j, m (i,j) * (w j - (u i + v i * ν.x j)) := by
    simpa only [margin, slack, LinearMap.coe_mk, AddHom.coe_mk,
      Fintype.sum_prod_type] using identity (u,v,w)
  refine ⟨fun i j => m (i,j), fun i j => hm _, fun i => ?_, fun j => ?_, fun i => ?_⟩
  · simpa [Pi.single_apply, mul_ite] using (eq (Pi.single i 1) 0 0).symm
  · simpa [Pi.single_apply, mul_ite] using (eq 0 0 (Pi.single j 1)).symm
  · simpa [Pi.single_apply, mul_ite, ite_mul] using (eq 0 (Pi.single i 1) 0).symm

variable {d n : ℕ} {a b m : ℝ} {α z : Fin d → ℝ} {q w : Fin n → ℝ}

/-- After checking the input box, mean and linear moment bounds, the same
two laws work for every convex anchor. Test calls only at the endpoints
and staircase atoms. Success gives at most d+n+2 graph points. -/
theorem affine_test (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j)
    (hab : a < b) (hz : ∀ j, 0 ≤ z j ∧ z j ≤ 1) (hm : m = value a α z)
    (hB : Bounds a b m q w) :
    ∃ μ ν : Law, μ.size ≤ n+1 ∧ μ.Fits a b m q w ∧
      μ.Envelope m q w ∧ Staircase ν a α z ∧
      ∀ φ : ℝ → ℝ, ConvexOn ℝ (Set.Icc a b) φ → ∀ t : ℝ,
        let test := (∀ s ∈ insert a (insert b (univ.image ν.x)), μ.call s ≤ ν.call s) ∧
          μ.expect φ ≤ t ∧ t ≤ ν.expect φ
        ((∃ ρ : Law, Joint ρ a α z m q w ∧ ρ.expect φ = t) ↔ test) ∧
        (test → ∃ ρ : Law, ρ.size ≤ d+n+2 ∧ Joint ρ a α z m q w ∧ ρ.expect φ = t) := by
  obtain ⟨μ,ν,hk,hμ,env,hν,_,I⟩ := affine finite_strassen ha hb hab hz hm hB
  refine ⟨μ,ν,hk,hμ,env,hν,fun φ hf t => ?_⟩
  have test := finite_strikes hμ.1 (hν.2.1.valid ha hb) hab.le
  obtain ⟨lower,upper⟩ := I φ hf t
  simp only [test] at lower upper
  refine ⟨⟨lower,fun pass => ?_⟩,upper⟩
  obtain ⟨ρ,_,hρ,he⟩ := upper pass
  exact ⟨ρ,hρ,he⟩

/-- The support bound applies to every feasible joint moment vector. -/
theorem affine_witness {φ : ℝ → ℝ} {t : ℝ}
    (ha : ∀ j, 0 ≤ α j) (hb : b = a + ∑ j, α j)
    (hab : a < b) (hf : ConvexOn ℝ (Set.Icc a b) φ)
    (h : ∃ ρ : Law, Joint ρ a α z m q w ∧ ρ.expect φ = t) :
    ∃ ρ : Law, ρ.size ≤ d+n+2 ∧ Joint ρ a α z m q w ∧ ρ.expect φ = t := by
  obtain ⟨ρ,hρ,ht⟩ := h
  obtain ⟨hz,hm,hB⟩ := hρ.necessary ha hb
  obtain ⟨_,_,_,_,_,_,I⟩ := affine_test ha hb hab hz hm hB
  exact (I φ hf t).2 ((I φ hf t).1.mp ⟨ρ,hρ,ht⟩)

/-- Fixing the branches of each expanded product bound gives an affine cut.
The family is exact. A violated bound yields a violated cut by taking the
active branch separately in each coordinate. -/
theorem projection_cuts (ha : ∀ j, 0 ≤ α j) (hz : ∀ j, 0 ≤ z j ∧ z j ≤ 1)
    (hm : m = value a α z) :
    (∃ μ : Law, Joint μ a α z m q w) ↔
      ∀ j, 0 ≤ q j ∧ q j ≤ 1 ∧ ∀ S : Finset (Fin d),
        a*q j + (∑ k, α k * (if k ∈ S then z k + q j - 1 else 0)) ≤ w j ∧
        w j ≤ a*q j + ∑ k, α k * (if k ∈ S then z k else q j) := by
  classical
  rw [projection ha hz hm]
  constructor
  · intro h j
    obtain ⟨hl,hu,lo,hi⟩ := h j
    refine ⟨hl,hu,fun S => ⟨le_trans ?_ lo,le_trans hi ?_⟩⟩
    · refine add_le_add le_rfl (sum_le_sum fun k _ => mul_le_mul_of_nonneg_left ?_ (ha k))
      split
      · exact le_max_right _ _
      exact le_max_left _ _
    · refine add_le_add le_rfl (sum_le_sum fun k _ => mul_le_mul_of_nonneg_left ?_ (ha k))
      split
      · exact min_le_right _ _
      exact min_le_left _ _
  · intro h j
    obtain ⟨hl,hu,cuts⟩ := h j
    refine ⟨hl,hu,?_,?_⟩
    · refine le_trans (le_of_eq ?_) (cuts (univ.filter fun k => 0 ≤ z k + q j - 1)).1
      congr 1
      refine sum_congr rfl fun k _ => ?_
      simp only [mem_filter,mem_univ,true_and]
      split <;> rename_i h
      · rw [max_eq_right h]
      rw [max_eq_left (le_of_not_ge h)]
    · refine le_trans (cuts (univ.filter fun k => z k ≤ q j)).2 (le_of_eq ?_)
      unfold top
      congr 1
      refine sum_congr rfl fun k _ => ?_
      simp only [mem_filter,mem_univ,true_and]
      split <;> rename_i h
      · rw [min_eq_right h]
      rw [min_eq_left (le_of_not_ge h)]

end Minlp.AffineLaws
