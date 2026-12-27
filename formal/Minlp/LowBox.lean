module

public import Minlp.QuadraticBox
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Comp
public import Mathlib.Analysis.Calculus.FDeriv.Symmetric

@[expose] public section

/-!
# Certified cell bounds for low-dimensional branch and bound

See `report/topics/low-dimension-engine/method.tex`. Enclosure endpoints are
assumed to contain the indicated values. The signed quadratic is bounded by
checking its faces, even with zero-width coordinates or a singular Hessian.
The argument works in any finite dimension.
-/

noncomputable section
namespace Minlp.LowBox
open Set QuadraticBox

variable {ι : Type*}
variable {l u c y ρ : ι → ℝ}

/-- Any radii rounded up from both distances suffice. -/
theorem radii (hy : y ∈ Icc l u)
    (hr : ∀ i, max (c i - l i) (u i - c i) ≤ ρ i) :
    ∀ i, |(y - c) i| ≤ ρ i := by
  intro i
  obtain ⟨hl, hu⟩ := max_le_iff.mp (hr i)
  rw [Pi.sub_apply, abs_le]
  constructor <;> linarith [hy.1 i, hy.2 i]

/-- A face is indexed by the active bound, with 2 for a free coordinate.
When the bounds coincide, use the lower bound. -/
def faceIndex (l u x : ι → ℝ) (i : ι) : Fin 3 :=
  if x i = l i then 0 else if x i = u i then 1 else 2

variable [Fintype ι]

/-- An enclosure contains the solutions of the free stationarity system
on its face. A failed pivot may use the whole face. An excluded face
has no point in the intersection and needs no reported value. -/
structure FaceBounds (Q : Model ι) (l u : ι → ℝ) where
  enclosure : (ι → Fin 3) → Set (ι → ℝ)
  report : (ι → Fin 3) → Option ℝ
  encloses : ∀ x ∈ Icc l u, (∀ d, tangent l u x d → Q.g d + Q.H x d = 0) →
    x ∈ enclosure (faceIndex l u x)
  checked : ∀ x ∈ Icc l u, x ∈ enclosure (faceIndex l u x) →
    ∃ b, report (faceIndex l u x) = some b ∧ b ≤ value Q x

variable {Q : Model ι}

/-- The finite set of all published face contributions. -/
def FaceBounds.values (A : FaceBounds Q l u) : Finset ℝ := by
  classical
  exact Finset.univ.biUnion fun k => (A.report k).toFinset

/-- At least one face contributes, and the smallest contribution is a
lower bound on the full box. No exact solve of the quadratic is required. -/
theorem faces (A : FaceBounds Q l u) (hlu : l ≤ u) :
    ∃ h : A.values.Nonempty, ∀ x ∈ Icc l u, A.values.min' h ≤ value Q x := by
  classical
  obtain ⟨z, hz, hmin⟩ := exists_minimizing_candidate Q hlu
  obtain ⟨b, hb, hval⟩ := A.checked z hz.1 (A.encloses z hz.1 hz.2.1)
  have hmem : b ∈ A.values := Finset.mem_biUnion.mpr
    ⟨faceIndex l u z, Finset.mem_univ _, by simp [hb]⟩
  exact ⟨⟨b, hmem⟩, fun x hx => (A.values.min'_le b hmem).trans
    (hval.trans (isMinOn_iff.mp hmin x hx))⟩

variable {F : (ι → ℝ) → ℝ}
variable {g : (ι → ℝ) → (ι → ℝ) →L[ℝ] ℝ}
variable {H : (ι → ℝ) → (ι → ℝ) →L[ℝ] (ι → ℝ) →L[ℝ] ℝ}

private theorem path_deriv (c y : ι → ℝ) (t : ℝ) :
    HasDerivAt (fun s : ℝ => c + s • (y-c)) (y-c) t := by
  simpa using ((hasDerivAt_id' t).smul_const (y-c)).const_add c

/-- The bound from the gradient enclosure on the whole cell. -/
theorem mean_value [DecidableEq ι] (hc : c ∈ Icc l u) (hy : y ∈ Icc l u)
    (hr : ∀ i, |(y-c) i| ≤ ρ i) (df : ∀ x ∈ Icc l u, HasFDerivAt F (g x) x)
    {a : ℝ} (ha : a ≤ F c) {G : ι → ℝ}
    (hg : ∀ x ∈ Icc l u, ∀ i, |g x (Pi.single i 1)| ≤ G i) :
    a - ∑ i, G i * ρ i ≤ F y := by
  let p := fun t : ℝ => c + t • (y-c)
  have inside (t : ℝ) (ht : t ∈ Icc 0 1) : p t ∈ Icc l u :=
    (convex_Icc l u).add_smul_sub_mem hc hy ht
  have d (t : ℝ) (ht : t ∈ Icc 0 1) : HasDerivAt (F ∘ p) (g (p t) (y-c)) t :=
    (df _ (inside t ht)).comp_hasDerivAt t (path_deriv c y t)
  obtain ⟨t, ht, heq⟩ := exists_hasDerivAt_eq_slope (F ∘ p) (fun t => g (p t) (y-c))
    zero_lt_one (fun s hs => (d s hs).continuousAt.continuousWithinAt)
    (fun s hs => d s (Ioo_subset_Icc_self hs))
  have eq : g (p t) (y-c) = F y - F c := by simpa [p] using heq
  have expand : ∑ i, (y-c) i • (Pi.single i (1 : ℝ) : ι → ℝ) = y-c := by
    simp only [← Pi.single_smul', smul_eq_mul, mul_one, Finset.univ_sum_single]
  have h : |F y - F c| ≤ ∑ i, G i * ρ i := by
    rw [← eq, ← expand, map_sum]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum ?_)
    intro i _
    rw [map_smul, smul_eq_mul, mul_comm, abs_mul]
    have hi := hg _ (inside t (Ioo_subset_Icc_self ht)) i
    exact mul_le_mul hi (hr i) (abs_nonneg _) ((abs_nonneg _).trans hi)
  linarith only [ha, (abs_le.mp h).1]

/-- Taylor's formula on a segment from Cauchy's mean value theorem
applied to the tangent value at the far endpoint and the squared distance
to that endpoint. This only needs derivatives along this segment. -/
private theorem segment_taylor {f d h : ℝ → ℝ}
    (df : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivAt f (d t) t)
    (dd : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivAt d (h t) t) :
    ∃ t ∈ Ioo (0 : ℝ) 1, f 1 = f 0 + d 0 + h t / 2 := by
  let v := fun t => f t + (1 - t) * d t
  have dv (t : ℝ) (ht : t ∈ Icc 0 1) : HasDerivAt v ((1-t)*h t) t := by
    convert! (df t ht).add (((hasDerivAt_id' t).const_sub 1).mul (dd t ht)) using 1
    ring
  have dw (t : ℝ) : HasDerivAt (fun s : ℝ => (1-s)^2) (-2*(1-t)) t := by
    convert! (((hasDerivAt_id' t).const_sub 1).pow 2) using 1
    norm_num
  obtain ⟨t, ht, hratio⟩ := exists_ratio_hasDerivAt_eq_ratio_slope v (fun s => (1-s)*h s)
    zero_lt_one (fun s hs => (dv s hs).continuousAt.continuousWithinAt)
    (fun s hs => dv s (Ioo_subset_Icc_self hs)) (fun s => (1-s)^2) (fun s => -2*(1-s))
    (fun s _ => (dw s).continuousAt.continuousWithinAt) (fun s _ => dw s)
  simp [v] at hratio
  refine ⟨t, ht, mul_left_cancel₀ (sub_ne_zero.mpr ht.2.ne') ?_⟩
  linarith only [hratio]

/-- At one point on the segment the Hessian gives the exact quadratic
term. This statement also covers a zero displacement. -/
theorem taylor_point (hc : c ∈ Icc l u) (hy : y ∈ Icc l u)
    (df : ∀ x ∈ Icc l u, HasFDerivAt F (g x) x)
    (dg : ∀ x ∈ Icc l u, HasFDerivAt g (H x) x) :
    ∃ x ∈ Icc l u, F y = F c + g c (y-c) + H x (y-c) (y-c) / 2 := by
  let p := fun t : ℝ => c + t • (y-c)
  have inside (t : ℝ) (ht : t ∈ Icc 0 1) : p t ∈ Icc l u :=
    (convex_Icc l u).add_smul_sub_mem hc hy ht
  have d (t : ℝ) (ht : t ∈ Icc 0 1) : HasDerivAt (F ∘ p) (g (p t) (y-c)) t :=
    (df _ (inside t ht)).comp_hasDerivAt t (path_deriv c y t)
  have dd (t : ℝ) (ht : t ∈ Icc 0 1) : HasDerivAt
      (fun s => g (p s) (y-c)) (H (p t) (y-c) (y-c)) t := by
    have e := ((dg _ (inside t ht)).comp_hasDerivAt t (path_deriv c y t)).clm_apply
      (hasDerivAt_const t (y-c))
    simpa only [p, map_zero, add_zero, Function.comp_apply] using e
  obtain ⟨t, ht, heq⟩ := segment_taylor (d := fun t => g (p t) (y-c))
    (h := fun t => H (p t) (y-c) (y-c)) d dd
  exact ⟨_, inside t (Ioo_subset_Icc_self ht), by simpa [p] using heq⟩

variable [DecidableEq ι]

/-- Reserve for the difference between exact derivatives and the signed
polynomial used to bound the cell. The Hessian budget counts both entries
of every off-diagonal pair. -/
def reserve (ρ E : ι → ℝ) (D : ι → ι → ℝ) :=
  (∑ i, E i * ρ i) + (∑ i, ∑ j, D i j * ρ i * ρ j) / 2

/-- Deduct the coefficient errors and a separate analytic remainder. The
ordinary interval Taylor estimate takes `R = 0` and a Hessian on the
segment. A Lipschitz estimate uses the Hessian at the center and the
cubic remainder. -/
theorem with_reserve (P : Model ι) {E : ι → ℝ} {D : ι → ι → ℝ}
    (hr : ∀ i, |(y-c) i| ≤ ρ i)
    (hg : ∀ i, |P.g (Pi.single i 1) - Q.g (Pi.single i 1)| ≤ E i)
    (hH : ∀ i j, |P.H (Pi.single i 1) (Pi.single j 1) -
      Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j)
    {a q R : ℝ} (ha : a ≤ F c)
    (model : F c + value P (y-c) - P.c - R ≤ F y)
    (lower : ∀ v ∈ Icc (-ρ) ρ, q ≤ value Q v) :
    a + q - Q.c - reserve ρ E D - R ≤ F y := by
  have box : y-c ∈ Icc (-ρ) ρ :=
    ⟨fun i => (abs_le.mp (hr i)).1, fun i => (abs_le.mp (hr i)).2⟩
  let P' := { P with c := Q.c }
  have herr := (abs_le.mp (coefficient_error P' Q (E₀ := 0)
    (by simp [P']) hg hH hr)).1
  simp only [value, P', zero_add] at herr
  specialize lower (y-c) box
  unfold value at model lower
  unfold reserve
  linarith only [herr, ha, model, lower]

/-- Interval-Hessian Taylor bound from the chapter. The signed polynomial
may be indefinite. Its constant term is zero. The gradient only needs an
enclosure at the center. -/
theorem taylor (hc : c ∈ Icc l u)
    (smooth : ∀ x ∈ Icc l u, ContDiffAt ℝ 2 F x)
    (hr : ∀ i, max (c i - l i) (u i - c i) ≤ ρ i)
    (zero : Q.c = 0) {E : ι → ℝ} {D : ι → ι → ℝ}
    (hg : ∀ i, |fderiv ℝ F c (Pi.single i 1) - Q.g (Pi.single i 1)| ≤ E i)
    (hH : ∀ x ∈ Icc l u, ∀ i j, |fderiv ℝ (fderiv ℝ F) x (Pi.single i 1) (Pi.single j 1) -
      Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j)
    {a q : ℝ} (ha : a ≤ F c)
    (lower : ∀ v ∈ Icc (-ρ) ρ, q ≤ value Q v) :
    ∀ y ∈ Icc l u, a + q - reserve ρ E D ≤ F y := by
  intro y hy
  have df (x) (hx : x ∈ Icc l u) := ((smooth x hx).differentiableAt two_ne_zero).hasFDerivAt
  have dg (x) (hx : x ∈ Icc l u) :=
    (((smooth x hx).fderiv_right (m := 1) (by norm_num)).differentiableAt one_ne_zero).hasFDerivAt
  obtain ⟨x, hx, heq⟩ := taylor_point hc hy df dg
  let P : Model ι := ⟨0, fderiv ℝ F c, fderiv ℝ (fderiv ℝ F) x,
    (smooth x hx).isSymmSndFDerivAt (by simp)⟩
  have exact_model : F c + value P (y-c) - P.c - 0 ≤ F y := by
    rw [heq]
    simp [value, P, add_assoc]
  simpa [zero] using with_reserve P (radii hy hr) hg (hH x hx) ha exact_model lower

/-- The cell can take the largest of its natural enclosure, mean-value
and interval-Taylor bounds when the derivative checks succeed. -/
theorem cell_bound (hc : c ∈ Icc l u)
    (smooth : ∀ x ∈ Icc l u, ContDiffAt ℝ 2 F x)
    (hr : ∀ i, max (c i - l i) (u i - c i) ≤ ρ i)
    (zero : Q.c = 0) (A : FaceBounds Q (-ρ) ρ)
    {E G : ι → ℝ} {D : ι → ι → ℝ}
    (hG : ∀ x ∈ Icc l u, ∀ i, |fderiv ℝ F x (Pi.single i 1)| ≤ G i)
    (hg : ∀ i, |fderiv ℝ F c (Pi.single i 1) - Q.g (Pi.single i 1)| ≤ E i)
    (hH : ∀ x ∈ Icc l u, ∀ i j, |fderiv ℝ (fderiv ℝ F) x (Pi.single i 1) (Pi.single j 1) -
      Q.H (Pi.single i 1) (Pi.single j 1)| ≤ D i j)
    {a b : ℝ} (ha : a ≤ F c) (hb : ∀ x ∈ Icc l u, b ≤ F x) :
    ∃ h : A.values.Nonempty, ∀ y ∈ Icc l u,
      max b (max (a - ∑ i, G i * ρ i) (a + A.values.min' h - reserve ρ E D)) ≤ F y := by
  have hρ : -ρ ≤ ρ := by
    intro i
    have hn := (abs_nonneg _).trans (radii hc hr i)
    exact (neg_nonpos.mpr hn).trans hn
  obtain ⟨h, hmin⟩ := faces A hρ
  refine ⟨h, fun y hy => max_le (hb _ hy) (max_le ?_ (taylor hc smooth hr zero hg hH ha hmin y hy))⟩
  exact mean_value hc hy (radii hy hr)
    (fun x hx => ((smooth x hx).differentiableAt two_ne_zero).hasFDerivAt) ha hG

end Minlp.LowBox
