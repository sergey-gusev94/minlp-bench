module

public import Mathlib.Data.Finset.Lattice.Fold
public import Mathlib.Topology.Algebra.Ring.Real
public import Mathlib.Topology.Order.Compact
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Affine supports from covers and convergence for scalar composites

The two propositions in `report/topics/composite-envelopes/method.tex`.
The first only requires covering the points where the function is defined.
The scalar error estimate works for overlapping covers and allows a uniform
rounding reserve on the intercept. It needs no derivative bound.
-/

namespace Minlp.ScalarCover

open Set Filter Topology

/-- A slope is represented by its action on a point, for example a dot product.
Local certificates only have to hold on defined points of each cell. -/
theorem support {X ι : Type*} {P : Finset ι} (hne : P.Nonempty)
    (D : Set X) (cell : ι → Set X) (F slope : X → ℝ) (b : ι → ℝ)
    (cover : ∀ x ∈ D, ∃ i ∈ P, x ∈ cell i)
    (cert : ∀ i ∈ P, ∀ x ∈ D, x ∈ cell i → b i ≤ F x - slope x)
    {x : X} (hx : x ∈ D) :
    slope x + P.inf' hne b ≤ F x := by
  obtain ⟨i, hi, hxi⟩ := cover x hx
  rw [add_comm]
  exact le_sub_iff_add_le.mp ((P.inf'_le b hi).trans (cert i hi x hx hxi))

/-- Applying the lower-support construction to the opposite function
and slope gives an upper support. -/
theorem upper_support {X ι : Type*} {P : Finset ι} (hne : P.Nonempty)
    (D : Set X) (cell : ι → Set X) (F slope : X → ℝ) (b : ι → ℝ)
    (cover : ∀ x ∈ D, ∃ i ∈ P, x ∈ cell i)
    (cert : ∀ i ∈ P, ∀ x ∈ D, x ∈ cell i → b i ≤ -F x - (-slope x))
    {x : X} (hx : x ∈ D) :
    F x ≤ slope x - P.inf' hne b := by
  have h := support hne D cell (fun t => -F t) (fun t => -slope t) b cover cert hx
  linarith

/-- Replacing cells by children that inherit at least their parent's bound
cannot reduce the intercept. The support theorem handles validity separately. -/
theorem refine_mono {ι κ : Type*} {P : Finset ι} {Q : Finset κ}
    (hp : P.Nonempty) (hq : Q.Nonempty) {b : ι → ℝ} {c : κ → ℝ}
    (inheritBounds : ∀ j ∈ Q, ∃ i ∈ P, b i ≤ c j) :
    P.inf' hp b ≤ Q.inf' hq c := by
  apply Finset.le_inf'
  intro j hj
  obtain ⟨i, hi, h⟩ := inheritBounds j hj
  exact (P.inf'_le b hi).trans h

/-- An interval and a finite enclosure of the function on it. -/
structure Cell where
  lo : ℝ
  hi : ℝ
  lower : ℝ
  upper : ℝ

def Cell.bound (s : ℝ) (J : Cell) := J.lower - max (s * J.lo) (s * J.hi)

/-- The inclusion estimate for one cell and either sign of the slope. -/
theorem cell_error {J : Cell} {t y : ℝ} (ht : t ∈ Icc J.lo J.hi)
    (hy : y ∈ Icc J.lower J.upper) (s : ℝ) :
    y - s * t - J.bound s ∈ Icc 0 (J.upper - J.lower + |s| * (J.hi - J.lo)) := by
  obtain ⟨hl, hr⟩ := ht
  obtain ⟨ha, hb⟩ := hy
  unfold Cell.bound
  rcases le_total 0 s with h | h
  · rw [max_eq_right (mul_le_mul_of_nonneg_left (hl.trans hr) h), abs_of_nonneg h]
    constructor <;> linarith [mul_le_mul_of_nonneg_left hl h, mul_le_mul_of_nonneg_left hr h]
  · rw [max_eq_left (mul_le_mul_of_nonpos_left (hl.trans hr) h), abs_of_nonpos h]
    constructor <;> linarith [mul_le_mul_of_nonpos_left hl h, mul_le_mul_of_nonpos_left hr h]

/-- The cells may overlap. Each endpoint lies in the domain of minimization. -/
structure Cover (I : Set ℝ) (g : ℝ → ℝ) where
  cells : Finset Cell
  nonempty : cells.Nonempty
  covers : ∀ t ∈ I, ∃ J ∈ cells, t ∈ Icc J.lo J.hi
  inside : ∀ J ∈ cells, J.lo ∈ I ∧ J.lo ≤ J.hi ∧ J.hi ∈ I
  encloses : ∀ J ∈ cells, ∀ t ∈ Icc J.lo J.hi, g t ∈ Icc J.lower J.upper

variable {I : Set ℝ} {g : ℝ → ℝ}

noncomputable def Cover.intercept (P : Cover I g) (s : ℝ) :=
  P.cells.inf' P.nonempty (Cell.bound s)

noncomputable def Cover.mesh (P : Cover I g) :=
  P.cells.sup' P.nonempty fun J => J.hi - J.lo

noncomputable def Cover.imageMesh (P : Cover I g) :=
  P.cells.sup' P.nonempty fun J => J.upper - J.lower

theorem scalar_support (P : Cover I g) (s : ℝ) {t : ℝ} (ht : t ∈ I) :
    s * t + P.intercept s ≤ g t := by
  refine support P.nonempty I (fun J => Icc J.lo J.hi) g (fun x => s * x)
    (Cell.bound s) P.covers ?_ ht
  intro J hJ x _ hx
  exact sub_nonneg.mp (cell_error hx (P.encloses J hJ x hx) s).1

/-- Largest possible intercept for a fixed slope on a compact domain. -/
noncomputable def best (I : Set ℝ) (g : ℝ → ℝ) (s : ℝ) :=
  sInf ((fun t => g t - s * t) '' I)

theorem best_isLeast (hI : IsCompact I) (ne : I.Nonempty) (hg : ContinuousOn g I) (s : ℝ) :
    IsLeast ((fun t => g t - s * t) '' I) (best I g s) :=
  (hI.image_of_continuousOn (hg.sub (continuousOn_const.mul continuousOn_id))).isLeast_sInf
    (ne.image _)

/-- The maximum enclosure width and maximum cell width need not occur
on the same cell. -/
theorem uniform_error (P : Cover I g) (hI : IsCompact I) (hg : ContinuousOn g I) (s : ℝ) :
    best I g s - P.intercept s ∈ Icc 0 (P.imageMesh + |s| * P.mesh) := by
  obtain ⟨J, hJ, eq⟩ := Finset.exists_mem_eq_inf' P.nonempty (Cell.bound s)
  obtain ⟨hl, hlr, _⟩ := P.inside J hJ
  have hmin := best_isLeast hI ⟨_, hl⟩ hg s
  constructor
  · obtain ⟨x, hx, eqx⟩ := hmin.1
    have := scalar_support P s hx
    dsimp at eqx
    linarith
  · have hj : J.lo ∈ Icc J.lo J.hi := ⟨le_rfl, hlr⟩
    have near := (cell_error hj (P.encloses J hJ _ hj) s).2
    have ub : best I g s ≤ g J.lo - s * J.lo := hmin.2 (mem_image_of_mem _ hl)
    have hw : J.hi - J.lo ≤ P.mesh := Finset.le_sup' (fun K => K.hi - K.lo) hJ
    have hi : J.upper - J.lower ≤ P.imageMesh :=
      Finset.le_sup' (fun K => K.upper - K.lower) hJ
    unfold Cover.intercept
    rw [eq]
    exact (sub_le_sub ub (le_refl (J.bound s))).trans
      (near.trans (add_le_add hi (mul_le_mul_of_nonneg_left hw (abs_nonneg s))))

/-- A uniform downward error on the individual cell bounds is also
a bound on the resulting error of their minimum. -/
theorem rounding_error (P : Cover I g) (s : ℝ) {b : Cell → ℝ} {ε : ℝ}
    (hb : ∀ J ∈ P.cells, J.bound s - b J ∈ Icc 0 ε) :
    P.intercept s - P.cells.inf' P.nonempty b ∈ Icc 0 ε := by
  obtain ⟨J, hJ, eq⟩ := Finset.exists_mem_eq_inf' P.nonempty b
  constructor
  · apply sub_nonneg.mpr
    exact refine_mono P.nonempty P.nonempty fun K hK => ⟨K, hK, sub_nonneg.mp (hb K hK).1⟩
  · rw [eq]
    exact (sub_le_sub (P.cells.inf'_le (Cell.bound s) hJ) (le_refl (b J))).trans (hb J hJ).2

/-- Arbitrary pointwise downward rounding of the intercept is allowed if
the error tends to zero. No nesting of the covers is required. -/
theorem limit_rounded (P : ℕ → Cover I g) (hI : IsCompact I) (hg : ContinuousOn g I) (s : ℝ)
    (hm : Tendsto (fun n => (P n).mesh) atTop (𝓝 0))
    (hw : Tendsto (fun n => (P n).imageMesh) atTop (𝓝 0))
    {b ε : ℕ → ℝ} (hb : ∀ n, (P n).intercept s - b n ∈ Icc 0 (ε n))
    (he : Tendsto ε atTop (𝓝 0)) :
    Tendsto b atTop (𝓝 (best I g s)) := by
  have hlim : Tendsto (fun n => best I g s - ((P n).imageMesh + |s| * (P n).mesh + ε n))
      atTop (𝓝 (best I g s)) := by
    simpa using (tendsto_const_nhds (x := best I g s)).sub ((hw.add (hm.const_mul |s|)).add he)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le hlim tendsto_const_nhds
  · intro n
    linarith only [(uniform_error (P n) hI hg s).2, (hb n).2]
  · intro n
    linarith only [(uniform_error (P n) hI hg s).1, (hb n).1]

theorem limit (P : ℕ → Cover I g) (hI : IsCompact I) (hg : ContinuousOn g I) (s : ℝ)
    (hm : Tendsto (fun n => (P n).mesh) atTop (𝓝 0))
    (hw : Tendsto (fun n => (P n).imageMesh) atTop (𝓝 0)) :
    Tendsto (fun n => (P n).intercept s) atTop (𝓝 (best I g s)) :=
  limit_rounded P hI hg s hm hw (ε := fun _ => 0) (by simp) tendsto_const_nhds

end Minlp.ScalarCover
