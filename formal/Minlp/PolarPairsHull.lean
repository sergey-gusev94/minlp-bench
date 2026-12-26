module

public import Minlp.PolarPairs
public import Mathlib.Analysis.Convex.Hull

@[expose] public section

/-!
# Switched polar cone hull

The hull concerns the isolated cone disjunction in Supplement A,
`polar-pair-cones`. The two diagonals share the same switch. At an endpoint
a branch of weight zero can use any in-box value for its unused diagonal.
-/

noncomputable section
open Set

namespace Minlp.PolarPairs

/-- The four on/off rows for one bounded diagonal and its switched copy. -/
def Rows (l h z u U : ℝ) : Prop :=
  l*z ≤ U ∧ U ≤ h*z ∧ l*(1-z) ≤ u-U ∧ u-U ≤ h*(1-z)

variable {l h z u U v V p q : ℝ}

theorem Rows.off (hu : u ∈ Icc l h) : Rows l h 0 u 0 := by
  simpa [Rows] using hu

theorem Rows.on (hu : u ∈ Icc l h) : Rows l h 1 u u := by
  simpa [Rows] using hu

theorem Rows.mix {z' u' U' a b : ℝ}
    (hx : Rows l h z u U) (hy : Rows l h z' u' U')
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) :
    Rows l h (a*z + b*z') (a*u + b*u') (a*U + b*U') := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination a * hx.1 + b * hy.1
  · linear_combination a * hx.2.1 + b * hy.2.1
  · linear_combination a * hx.2.2.1 + b * hy.2.2.1 - l * hab
  · linear_combination a * hx.2.2.2 + b * hy.2.2.2 + h * hab

private theorem split_value {x t : ℝ} (ht : 0 ≤ t) (hlh : l ≤ h)
    (hx : l*t ≤ x) (hx' : x ≤ h*t) : ∃ r ∈ Icc l h, t*r = x := by
  rcases ht.eq_or_lt with he | hpos
  · subst t
    exact ⟨l, ⟨le_rfl, hlh⟩, by linarith⟩
  · exact ⟨x/t, ⟨(le_div_iff₀ hpos).mpr hx, (div_le_iff₀ hpos).mpr hx'⟩,
      mul_div_cancel₀ x hpos.ne'⟩

theorem Rows.split (hx : Rows l h z u U) (hz : z ∈ Icc (0:ℝ) 1) :
    ∃ r ∈ Icc l h, ∃ s ∈ Icc l h, z*r = U ∧ (1-z)*s = u-U := by
  obtain ⟨h₁, h₂, h₃, h₄⟩ := hx
  have hlh : l ≤ h := by linarith
  obtain ⟨r,hr,er⟩ := split_value hz.1 hlh h₁ h₂
  obtain ⟨s,hs,es⟩ := split_value (sub_nonneg.mpr hz.2) hlh h₃ h₄
  exact ⟨r,hr,s,hs,er,es⟩

private theorem mix_switch {z' a b : ℝ} (hz : z ∈ Icc (0:ℝ) 1) (hz' : z' ∈ Icc (0:ℝ) 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) : a*z + b*z' ∈ Icc (0:ℝ) 1 :=
  convex_Icc (𝕜 := ℝ) _ _ hz hz' ha hb hab

/-- Scalar McCormick hull in the coordinates (z, u, U). -/
theorem product_hull (l h : ℝ) :
    convexHull ℝ {x : ℝ × ℝ × ℝ | (x.1 = 0 ∨ x.1 = 1) ∧ x.2.1 ∈ Icc l h ∧
      x.2.2 = x.1*x.2.1} =
      {x | x.1 ∈ Icc (0:ℝ) 1 ∧ Rows l h x.1 x.2.1 x.2.2} := by
  apply Subset.antisymm
  · apply convexHull_min
    · rintro ⟨z,u,U⟩ ⟨hz,hu,he⟩
      change z = 0 ∨ z = 1 at hz
      change U = z*u at he
      subst U
      rcases hz with rfl | rfl
      · rw [zero_mul]
        exact ⟨⟨le_rfl, zero_le_one⟩, Rows.off hu⟩
      · rw [one_mul]
        exact ⟨⟨zero_le_one, le_rfl⟩, Rows.on hu⟩
    · rintro _ ⟨hz,hx⟩ _ ⟨hz',hy⟩ a b ha hb hab
      exact ⟨mix_switch hz hz' ha hb hab, hx.mix hy ha hb hab⟩
  · rintro ⟨z,u,U⟩ ⟨hz,hx⟩
    obtain ⟨r,hr,s,hs,er,es⟩ := hx.split hz
    change z*r = U at er
    change (1-z)*s = u-U at es
    have e : (z,u,U) = z • ((1,r,r) : ℝ × ℝ × ℝ) + (1-z) • ((0,s,0) : ℝ × ℝ × ℝ) := by
      ext <;> simp [er]
      linarith
    rw [e]
    refine convex_convexHull ℝ _ ?_ ?_ hz.1 (sub_nonneg.mpr hz.2) (by ring)
    · apply subset_convexHull
      exact ⟨Or.inr rfl,hr,(one_mul _).symm⟩
    · apply subset_convexHull
      exact ⟨Or.inl rfl,hs,(zero_mul _).symm⟩

/-- Coordinates (z, u, v, U, V, P, Q). -/
abbrev State := ℝ × ℝ × ℝ × ℝ × ℝ × ℝ × ℝ

def branches (l h m k : ℝ) : Set State :=
  {x | let (z,u,v,U,V,p,q) := x
       u ∈ Icc l h ∧ v ∈ Icc m k ∧
        ((z = 0 ∧ U = 0 ∧ V = 0 ∧ p = 0 ∧ q = 0) ∨
         (z = 1 ∧ U = u ∧ V = v ∧ Cone p q U V))}

def relaxation (l h m k : ℝ) : Set State :=
  {x | let (z,u,v,U,V,p,q) := x
       z ∈ Icc 0 1 ∧ Rows l h z u U ∧ Rows m k z v V ∧ Cone p q U V}

theorem convex_relaxation (l h m k : ℝ) : Convex ℝ (relaxation l h m k) := by
  rintro ⟨z,u,v,U,V,p,q⟩ ⟨hz,hx,hy,hc⟩ ⟨z',u',v',U',V',p',q'⟩
    ⟨hz',hx',hy',hc'⟩ a b ha hb hab
  exact ⟨mix_switch hz hz' ha hb hab, hx.mix hx' ha hb hab, hy.mix hy' ha hb hab,
    hc.mix hc' ha hb⟩

/-- Divide out the switch only on the strictly positive branch.
If it vanishes the cone forces both scaled components to vanish. -/
private theorem split_cone (hz : 0 ≤ z) (hc : Cone p q U V) (ex : z*u = U)
    (ey : z*v = V) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    ∃ r s, Cone r s u v ∧ z*r = p ∧ z*s = q := by
  subst U V
  rcases hz.eq_or_lt with he | hp
  · subst z
    obtain ⟨hp,hq⟩ := hc.zero (Or.inl (zero_mul _))
    exact ⟨0,0,⟨hu,hv,by simpa using mul_nonneg hu hv⟩,by simp [hp],by simp [hq]⟩
  · refine ⟨z⁻¹*p, z⁻¹*q, ?_, mul_inv_cancel_left₀ hp.ne' _, mul_inv_cancel_left₀ hp.ne' _⟩
    simpa only [inv_mul_cancel_left₀ hp.ne'] using hc.scale (inv_nonneg.mpr hp.le)

theorem switched_hull {m k : ℝ} (hl : 0 ≤ l) (hm : 0 ≤ m) :
    convexHull ℝ (branches l h m k) = relaxation l h m k := by
  apply Subset.antisymm
  · apply convexHull_min _ (convex_relaxation l h m k)
    rintro ⟨z,u,v,U,V,p,q⟩ ⟨hu,hv,hd⟩
    rcases hd with ⟨rfl,rfl,rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl,hc⟩
    · exact ⟨⟨le_rfl,zero_le_one⟩, Rows.off hu, Rows.off hv, le_rfl,le_rfl,by norm_num⟩
    · exact ⟨⟨zero_le_one,le_rfl⟩, Rows.on hu, Rows.on hv, hc⟩
  · rintro ⟨z,u,v,U,V,p,q⟩ ⟨hz,hx,hy,hc⟩
    obtain ⟨x,hx,y,hy₀,ex,ey⟩ := hx.split hz
    obtain ⟨w,hw,t,ht,ew,et⟩ := hy.split hz
    obtain ⟨r,s,hrs,er,es⟩ := split_cone hz.1 hc ex ew (hl.trans hx.1) (hm.trans hw.1)
    have h_on : (1,x,w,x,w,r,s) ∈ branches l h m k := ⟨hx,hw,Or.inr ⟨rfl,rfl,rfl,hrs⟩⟩
    have h_off : (0,y,t,0,0,0,0) ∈ branches l h m k := ⟨hy₀,ht,Or.inl ⟨rfl,rfl,rfl,rfl,rfl⟩⟩
    have e : (z,u,v,U,V,p,q) = z • ((1,x,w,x,w,r,s) : State) +
        (1-z) • ((0,y,t,0,0,0,0) : State) := by
      ext <;> simp [ex, ew, er, es] <;> linarith
    rw [e]
    exact convex_convexHull ℝ _ (subset_convexHull ℝ _ h_on) (subset_convexHull ℝ _ h_off)
      hz.1 (sub_nonneg.mpr hz.2) (by ring)

end Minlp.PolarPairs
