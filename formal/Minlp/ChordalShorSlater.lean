module

public import Minlp.FiniteFarkas
public import Mathlib.Analysis.Convex.Cone.Extension
public import Mathlib.Analysis.Convex.Function

@[expose] public section

/-!
# Slater prices with affine rows allowed to bind

Work in affine coordinates on the domain, with the Slater point at zero.
For each row use a linear form on an auxiliary space. Affine rows act
on homogeneous coordinates. A strict nonlinear row gets its own coordinate.
The resulting cone has a positive price on the cost axis. Extending that
price and applying the finite alternative gives nonnegative multipliers.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.ChordalShor

variable {X I Y : Type*} [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]

private theorem combine {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    {D : Set X} (hd : Convex ℝ D) {x y : X} (hx : x ∈ D) (hy : y ∈ D) :
    ∃ z ∈ D, ∀ f : X → ℝ, ConvexOn ℝ D f → (a+b) * f z ≤ a * f x + b * f y := by
  rcases (add_nonneg ha hb).eq_or_lt with h|h
  · exact ⟨x, hx, fun f _ => by rw [show a = 0 by linarith, show b = 0 by linarith]; simp⟩
  have he : a/(a+b) + b/(a+b) = 1 := by rw [← add_div, div_self h.ne']
  have ha' := div_nonneg ha h.le
  have hb' := div_nonneg hb h.le
  refine ⟨_, hd hx hy ha' hb' he, fun f hf => ?_⟩
  have ht := mul_le_mul_of_nonneg_left (hf.2 hx hy ha' hb' he) h.le
  rwa [smul_eq_mul, smul_eq_mul, mul_add, ← mul_assoc, mul_div_cancel₀ _ h.ne',
    ← mul_assoc, mul_div_cancel₀ _ h.ne'] at ht

private def epigraph {D : Set X} {f : X → ℝ} {r : I → X → ℝ}
    (hd : (0 : X) ∈ D) (hf : ConvexOn ℝ D f) (hr : ∀ i, ConvexOn ℝ D (r i))
    (a : I → Y →ₗ[ℝ] ℝ) : PointedCone ℝ (Y × ℝ) where
  carrier := {z | ∃ x ∈ D, ∃ t : ℝ, 0 ≤ t ∧ t * f x ≤ z.2 ∧ ∀ i, t * r i x ≤ a i z.1}
  zero_mem' := ⟨0, hd, 0, le_rfl, by simp, by simp⟩
  add_mem' := by
    rintro u v ⟨x, hx, t, ht, hc, ha⟩ ⟨y, hy, s, hs, he, hb⟩
    obtain ⟨z, hz, h⟩ := combine ht hs hf.1 hx hy
    refine ⟨z, hz, t+s, add_nonneg ht hs, (h f hf).trans (add_le_add hc he), fun i => ?_⟩
    rw [Prod.fst_add, map_add]
    exact (h (r i) (hr i)).trans (add_le_add (ha i) (hb i))
  smul_mem' := by
    rintro ⟨k,hk⟩ u ⟨x,hx,t,ht,hc,ha⟩
    refine ⟨x, hx, k*t, mul_nonneg hk ht, ?_, fun i => ?_⟩
    · rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left hc hk
    · change k*t * r i x ≤ a i (k • u.1)
      rw [map_smul, smul_eq_mul, mul_assoc]
      exact mul_le_mul_of_nonneg_left (ha i) hk

variable [Fintype I]

private theorem price_rows {D : Set X} {f : X → ℝ} {r : I → X → ℝ}
    (hd : (0 : X) ∈ D) (hf : ConvexOn ℝ D f) (hr : ∀ i, ConvexOn ℝ D (r i))
    (a : I → Y →ₗ[ℝ] ℝ)
    (hval : ∀ x ∈ D, (∀ i, r i x ≤ 0) → 0 ≤ f x)
    (hdir : ∀ y, ∃ x ∈ D, ∃ t : ℝ, 0 ≤ t ∧ ∀ i, t * r i x ≤ a i y)
    (hemb : ∀ x ∈ D, ∃ y, ∀ i, a i y = r i x) :
    ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧ ∀ x ∈ D, 0 ≤ f x + ∑ i, m i * r i x := by
  let S := epigraph hd hf hr a
  let axis := LinearMap.ker (LinearMap.fst ℝ Y ℝ)
  let p := (LinearMap.snd ℝ Y ℝ).toPMap axis
  have pos : ∀ x : p.domain, (x : Y × ℝ) ∈ S → 0 ≤ p x := by
    rintro ⟨⟨y,c⟩,hy⟩ ⟨x,hx,t,ht,he,h⟩
    change y = 0 at hy
    subst y
    change 0 ≤ c
    rcases ht.eq_or_lt with ht|ht
    · subst t; simpa using he
    · refine le_trans (mul_nonneg ht.le (hval x hx fun i => ?_)) he
      have hi : t * r i x ≤ 0 := by simpa using h i
      exact nonpos_of_mul_nonpos_right hi ht
  have dense : ∀ y, ∃ x : p.domain, (x : Y × ℝ) + y ∈ S := by
    rintro ⟨y,c⟩
    obtain ⟨x,hx,t,ht,h⟩ := hdir y
    exact ⟨⟨(0,t * f x - c), rfl⟩, x,hx,t,ht, by simp, fun i => by simpa using h i⟩
  obtain ⟨g, he, hg⟩ := riesz_extension S p pos dense
  let L := g.comp (LinearMap.inl ℝ Y ℝ)
  have hL (y : Y) (hy : ∀ i, (0 : ℝ) = 0 → 0 ≤ a i y) : 0 ≤ L y :=
    hg (y,0) ⟨0,hd,0,le_rfl,by simp,fun i => by simpa using hy i rfl⟩
  obtain ⟨m, hm, _, eq⟩ := Minlp.finite_farkas a 0 L hL
  refine ⟨m, hm, fun x hx => ?_⟩
  obtain ⟨y, hy⟩ := hemb x hx
  have ht := hg (y,f x) ⟨x,hx,1,zero_le_one,by simp,fun i => by simp [hy]⟩
  have he' : g (0,f x) = f x := he ⟨(0,f x),rfl⟩
  have hl' : g (y,0) = ∑ i, m i * a i y := eq y
  rw [show (y, f x) = (0, f x) + (y, 0) by simp, map_add, he', hl'] at ht
  simpa only [hy] using ht

/-- Direction form of a relative-interior Slater condition. In coordinates
on the affine hull, every direction admits a positive step from zero.
Only rows that are not strict require an affine expression. -/
structure Slater (D : Set X) (r : I → X → ℝ) : Prop where
  base : (0 : X) ∈ D
  interior : ∀ x : X, ∃ d : ℝ, 0 < d ∧ d • x ∈ D
  convex : ∀ i, ConvexOn ℝ D (r i)
  feasible : ∀ i, r i 0 ≤ 0
  affine : ∀ i, r i 0 = 0 → ∃ L : X →ₗ[ℝ] ℝ, ∀ x ∈ D, L x = r i x

/-- A finite lower bound on the constrained cost gives a nonnegative
price vector achieving the same bound over the original domain. -/
theorem Slater.multipliers {D : Set X} {r : I → X → ℝ} {f : X → ℝ} {v : ℝ}
    (h : Slater D r) (hf : ConvexOn ℝ D f)
    (hv : ∀ x ∈ D, (∀ i, r i x ≤ 0) → v ≤ f x) :
    ∃ m : I → ℝ, (∀ i, 0 ≤ m i) ∧ ∀ x ∈ D, v ≤ f x + ∑ i, m i * r i x := by
  have lift (i : I) : ∃ L : X →ₗ[ℝ] ℝ, r i 0 = 0 → ∀ x ∈ D, L x = r i x := by
    by_cases hi : r i 0 = 0
    · obtain ⟨L,hL⟩ := h.affine i hi
      exact ⟨L, fun _ => hL⟩
    · exact ⟨0, fun e => (hi e).elim⟩
  choose L hL using lift
  let a : I → (X × (I → ℝ)) →ₗ[ℝ] ℝ := fun i =>
    if r i 0 = 0 then (L i).comp (LinearMap.fst ℝ _ _)
    else (LinearMap.proj i).comp (LinearMap.snd ℝ _ _)
  have emb (x : X) (hx : x ∈ D) : ∃ y, ∀ i, a i y = r i x := by
    refine ⟨(x,fun i => r i x), fun i => ?_⟩
    by_cases hi : r i 0 = 0 <;> simp [a, hi]
    exact hL i hi x hx
  have hdir (y : X × (I → ℝ)) : ∃ z ∈ D, ∃ t : ℝ, 0 ≤ t ∧ ∀ i, t * r i z ≤ a i y := by
    obtain ⟨d,hd,hx⟩ := h.interior y.1
    let x := d • y.1
    let b := fun i => (a i y - d⁻¹ * r i x) / r i 0
    obtain ⟨k,hk⟩ := (Set.finite_range b).bddAbove
    have hpos : 0 ≤ max k 0 := le_max_right _ _
    obtain ⟨z,hz,he⟩ := combine (inv_nonneg.mpr hd.le) hpos hf.1 hx h.base
    refine ⟨z,hz,_,add_nonneg (inv_nonneg.mpr hd.le) hpos,fun i =>
      le_trans (he _ (h.convex i)) ?_⟩
    rcases (h.feasible i).eq_or_lt with hi|hi
    · rw [hL i hi _ hx |>.symm, map_smul, smul_eq_mul, hi]
      simp [a, hi, hd.ne']
    · have hb : b i ≤ max k 0 := (hk (Set.mem_range_self i)).trans (le_max_left _ _)
      have he' := (div_le_iff_of_neg hi).mp hb
      change max k 0 * r i 0 ≤ a i y - d⁻¹ * r i x at he'
      change d⁻¹ * r i x + _ ≤ _
      linarith only [he']
  obtain ⟨m,hm,he⟩ := price_rows h.base (hf.add_const (-v)) h.convex a
    (fun x hx hr => by simpa [sub_eq_add_neg] using sub_nonneg.mpr (hv x hx hr)) hdir emb
  refine ⟨m, hm, fun x hx => ?_⟩
  have hx' := he x hx
  simp only [Pi.add_apply] at hx'
  linarith

end Minlp.ChordalShor
