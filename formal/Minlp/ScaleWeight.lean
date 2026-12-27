module

public import Minlp.ScaleDefs

@[expose] public section

/-!
# Relative growth of two scales

A free ultrafilter sees every bounded real sequence converge. Applied to
ratios this distinguishes strict dominance from equality of weights, even
for sequences with oscillating sign.
-/

noncomputable section
namespace Minlp.Scale
open Filter Topology

variable {f g : Seq}

theorem nz_or_zero (f : Seq) : NZ f ∨ f =ᶠ[U] 0 :=
  Ultrafilter.eventually_or.mp (Eventually.of_forall fun n => ne_or_eq (f n) 0)

theorem nz_one : NZ 1 := Eventually.of_forall fun _ => one_ne_zero

theorem NZ.mul (hf : NZ f) (hg : NZ g) : NZ (f * g) :=
  (hf.and hg).mono fun _ h => mul_ne_zero h.1 h.2

theorem wt_one : wt 1 = 0 := by simp [wt, show (fun _ : ℕ => (0 : ℝ)) = (0 : Seq) from rfl]

theorem wt_mul (hf : NZ f) (hg : NZ g) : wt (f * g) = wt f + wt g := by
  unfold wt
  rw [← Submodule.Quotient.mk_add, Submodule.Quotient.eq]
  refine ⟨0, ?_⟩
  filter_upwards [hf, hg] with n hn kn
  simp only [Pi.sub_apply, Pi.mul_apply, Pi.add_apply, abs_mul, Real.log_mul (abs_ne_zero.mpr hn)
    (abs_ne_zero.mpr kn), sub_self, abs_zero, le_refl]

private theorem ultra_limit (f : Seq) {s : Set ℝ} (hc : IsCompact s)
    (h : ∀ᶠ n in U, f n ∈ s) : ∃ c ∈ s, Tendsto f U (𝓝 c) :=
  hc.ultrafilter_le_nhds' (Ultrafilter.map f (hyperfilter ℕ)) (Ultrafilter.mem_map.mpr h)

theorem ratio_or_ratio (f g : Seq) :
    (∃ c, Tendsto (fun n => f n / g n) U (𝓝 c)) ∨
    Tendsto (fun n => g n / f n) U (𝓝 0) := by
  by_cases h : ∃ M, ∀ᶠ n in U, |f n / g n| ≤ M
  · obtain ⟨M, hM⟩ := h
    obtain ⟨c, _, hc⟩ := ultra_limit (fun n => f n / g n) (isCompact_Icc (a := -M) (b := M))
      (hM.mono fun _ hn => abs_le.mp hn)
    exact .inl ⟨c, hc⟩
  · right
    apply Metric.tendsto_nhds.mpr
    intro ε he
    have hM : ∀ᶠ n in U, ¬ |f n / g n| ≤ ε⁻¹ :=
      Ultrafilter.eventually_not.mpr fun k => h ⟨_, k⟩
    filter_upwards [hM] with n hn
    rw [Real.dist_eq, sub_zero, ← inv_div, abs_inv]
    exact (inv_lt_comm₀ ((inv_pos.mpr he).trans (lt_of_not_ge hn)) he).mpr (lt_of_not_ge hn)

/-- Equality of weights is exactly asymptotic proportionality along the ultrafilter. -/
theorem wt_eq_iff (hf : NZ f) (hg : NZ g) :
    wt f = wt g ↔ ∃ c : ℝ, c ≠ 0 ∧ Tendsto (fun n => f n / g n) U (𝓝 c) := by
  unfold wt
  rw [Submodule.Quotient.eq]
  constructor
  · rintro ⟨M, hM⟩
    have compact : IsCompact (Set.Icc (- Real.exp M) (Real.exp M) ∩
        {x : ℝ | Real.exp (-M) ≤ |x|}) :=
      isCompact_Icc.inter_right (isClosed_le continuous_const continuous_id.abs)
    have ev : ∀ᶠ n in U, f n / g n ∈ Set.Icc (- Real.exp M) (Real.exp M) ∩
        {x : ℝ | Real.exp (-M) ≤ |x|} := by
      filter_upwards [hf, hg, hM] with n hn kn h
      change abs (Real.log |f n| - Real.log |g n|) ≤ M at h
      rw [← Real.log_div (abs_ne_zero.mpr hn) (abs_ne_zero.mpr kn), ← abs_div] at h
      have eq := Real.exp_log (abs_pos.mpr (div_ne_zero hn kn))
      obtain ⟨lo, hi⟩ := abs_le.mp h
      refine ⟨abs_le.mp ?_, ?_⟩
      · exact eq ▸ Real.exp_le_exp.mpr hi
      · exact (Real.exp_le_exp.mpr lo).trans_eq eq
    obtain ⟨c, hc, h⟩ := ultra_limit (fun n => f n / g n) compact ev
    exact ⟨c, abs_pos.mp ((Real.exp_pos _).trans_le hc.2), h⟩
  · rintro ⟨c, hc, h⟩
    have ht := ((Real.continuousAt_log (abs_ne_zero.mpr hc)).tendsto.comp h.abs).abs
    refine ⟨abs (Real.log |c|) + 1, ?_⟩
    filter_upwards [hf, hg, ht.eventually_lt_const (lt_add_one _)] with n hn kn h
    change abs (Real.log |f n| - Real.log |g n|) ≤ _
    rw [← Real.log_div (abs_ne_zero.mpr hn) (abs_ne_zero.mpr kn), ← abs_div]
    exact h.le

theorem wt_zero_of_tendsto {c : ℝ} (hc : c ≠ 0) (h : Tendsto f U (𝓝 c)) : wt f = 0 := by
  rw [← wt_one]
  exact (wt_eq_iff (h.eventually_ne hc) nz_one).mpr ⟨c, hc, by simpa⟩

theorem wt_ne (hf : NZ f) (hg : NZ g) (h : wt f ≠ wt g) :
    Tendsto (fun n => f n / g n) U (𝓝 0) ∨ Tendsto (fun n => g n / f n) U (𝓝 0) := by
  rcases ratio_or_ratio f g with ⟨c, hc⟩ | hc
  · have he : c = 0 := by_contra fun hn => h ((wt_eq_iff hf hg).mpr ⟨c, hn, hc⟩)
    exact .inl (he ▸ hc)
  · exact .inr hc

end Minlp.Scale
