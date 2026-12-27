module

public import Minlp.ScaleBasisDefs
public import Minlp.ScaleWeight
public import Mathlib.LinearAlgebra.Basis.VectorSpace

@[expose] public section

/-!
# Extracting a leading scale

A finite spanning family has a member against which every sequence in
the space has a finite limiting ratio. Extend the ratio functional from
all convergent ratios, so it vanishes on *every* eventually zero sequence.
-/

noncomputable section
namespace Minlp.Scale
open Filter
open scoped Topology

private def ratios (g : Seq) : Submodule ℝ Seq where
  carrier := {f | ∃ c : ℝ, Tendsto (fun n => f n / g n) U (𝓝 c)}
  zero_mem' := ⟨0, by simp⟩
  add_mem' := by
    rintro f h ⟨a,ha⟩ ⟨b,hb⟩
    exact ⟨a+b, by simpa only [Pi.add_apply,add_div] using ha.add hb⟩
  smul_mem' := by
    rintro a f ⟨b,hb⟩
    exact ⟨a*b, by simpa only [Pi.smul_apply,smul_eq_mul,mul_div_assoc]
      using tendsto_const_nhds.mul hb⟩

private theorem self_ratio {g : Seq} (hg : NZ g) :
    Tendsto (fun n => g n / g n) U (𝓝 1) := by
  apply tendsto_const_nhds.congr'
  filter_upwards [hg] with n hn
  exact (div_self hn).symm

private theorem ratios_le {g h : Seq} (hg : NZ g) (hgh : g ∈ ratios h) :
    ratios g ≤ ratios h := by
  obtain ⟨b,hb⟩ := hgh
  rintro f ⟨a,ha⟩
  refine ⟨a*b, (ha.mul hb).congr' ?_⟩
  filter_upwards [hg] with n hn
  exact div_mul_div_cancel₀ hn

private theorem largest (V : Submodule ℝ Seq) (h : ∃ f ∈ V, NZ f)
    (s : Finset Seq) (hs : (s : Set Seq) ⊆ V) :
    ∃ g ∈ V, NZ g ∧ (s : Set Seq) ⊆ ratios g := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    obtain ⟨f,hf,hf'⟩ := h
    exact ⟨f,hf,hf',by simp⟩
  | @insert f s _ ih =>
    simp only [Finset.coe_insert, Set.insert_subset_iff] at hs ⊢
    obtain ⟨g,hg,ng,sg⟩ := ih hs.2
    rcases nz_or_zero f with nf | hf
    · rcases ratio_or_ratio f g with fg | gf
      · exact ⟨g,hg,ng,fg,sg⟩
      · exact ⟨f,hs.1,nf,⟨1,self_ratio nf⟩,fun _ hi =>
          ratios_le ng (h := f) ⟨0,gf⟩ (sg hi)⟩
    · refine ⟨g,hg,ng,⟨0,tendsto_const_nhds.congr' ?_⟩,sg⟩
      filter_upwards [hf] with n hn
      simp [hn]

private theorem extend_ratio (g : Seq) :
    ∃ L : Seq →ₗ[ℝ] ℝ, ∀ f ∈ ratios g, Tendsto (fun n => f n / g n) U (𝓝 (L f)) := by
  choose c hc using fun f : ratios g =>
    (show ∃ c : ℝ, Tendsto (fun n => f.val n / g n) U (𝓝 c) from f.property)
  let l : ratios g →ₗ[ℝ] ℝ :=
    { toFun := c
      map_add' := fun f h => tendsto_nhds_unique (hc (f+h)) (by
        simpa only [Submodule.coe_add,Pi.add_apply,add_div] using (hc f).add (hc h))
      map_smul' := fun a f => tendsto_nhds_unique (hc (a • f)) (by
        simpa only [Submodule.coe_smul_of_tower, Pi.smul_apply, smul_eq_mul,
          RingHom.id_apply, mul_div_assoc] using (tendsto_const_nhds (x := a)).mul (hc f)) }
  obtain ⟨L,hL⟩ := l.exists_extend
  refine ⟨L, fun f hf => ?_⟩
  change Tendsto _ _ (𝓝 ((L ∘ₗ (ratios g).subtype) ⟨f,hf⟩))
  rw [hL]
  exact hc ⟨f,hf⟩

theorem extract (V : Submodule ℝ Seq) [FiniteDimensional ℝ V] (h : ∃ f ∈ V, NZ f) :
    ∃ (g : Seq) (L : Seq →ₗ[ℝ] ℝ), g ∈ V ∧ NZ g ∧ L g = 1 ∧
      (∀ f : Seq, f =ᶠ[U] 0 → L f = 0) ∧
      ∀ f ∈ V, Tendsto (fun n => f n / g n) U (𝓝 (L f)) := by
  obtain ⟨s,hs⟩ := (Module.Finite.iff_fg.mp (inferInstance : FiniteDimensional ℝ V))
  obtain ⟨g,hg,ng,sg⟩ := largest V h s (Submodule.span_le.mp hs.le)
  obtain ⟨L,hL⟩ := extend_ratio g
  have le : V ≤ ratios g := hs ▸ Submodule.span_le.mpr sg
  refine ⟨g,L,hg,ng,tendsto_nhds_unique (hL g (le hg)) (self_ratio ng),?_,fun f hf => hL f (le hf)⟩
  intro f hf
  have tz : Tendsto (fun n => f n / g n) U (𝓝 0) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [hf] with n hn
    simp [hn]
  exact tendsto_nhds_unique (hL f ⟨0,tz⟩) tz

end Minlp.Scale
