module

public import Minlp.PumpFloors
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Order.Interval.Set.OrdConnectedComponent

@[expose] public section

/-!
# Interval certificates and tariff bounds for pumps

Midpoint tests on a finite bisection tree certify the pump price.
The widened gate bounds cover both binary neighborhoods.
A tariff step charges exactly the periods in the corresponding superlevel set.
Its maximal consecutive runs partition this set. Summing individual pump rows
then gives the station bound from total and consecutive-window volumes.
-/

noncomputable section
namespace Minlp.PumpFloors
open Finset
open scoped Classical

section Bisection

/-- Coefficients in increasing order, including the quadratic reachability tests. -/
structure Cubic where
  a : ℝ
  b : ℝ
  c : ℝ
  e : ℝ

def Cubic.eval (p : Cubic) (s : ℝ) := p.a + p.b*s + p.c*s^2 + p.e*s^3

def Cubic.lower (p : Cubic) (l u : ℝ) :=
  let m := (l+u)/2
  let r := (u-l)/2
  p.eval m - |p.b + 2*p.c*m + 3*p.e*m^2| * r +
    min 0 (p.c+3*p.e*m) * r^2 - |p.e| * r^3

theorem Cubic.lower_le (p : Cubic) {l u s : ℝ} (hl : l ≤ s) (hu : s ≤ u) :
    p.lower l u ≤ p.eval s :=
  cubic_midpoint (m := (l+u)/2) (r := (u-l)/2) (x := s)
    (abs_le.mpr ⟨by linarith, by linarith⟩) _ _ _ _

/-- Each leaf proves either a price bound or strict exclusion by the head test. -/
inductive Discharged (price negPhi : Cubic) : ℝ → ℝ → Prop
  | valid {l u} (h : 0 ≤ price.lower l u) : Discharged price negPhi l u
  | excluded {l u} (h : 0 < negPhi.lower l u) : Discharged price negPhi l u
  | split {l u} (left : Discharged price negPhi l ((l+u)/2))
      (right : Discharged price negPhi ((l+u)/2) u) : Discharged price negPhi l u

theorem Discharged.sound {p g : Cubic} {l u s : ℝ} (h : Discharged p g l u)
    (hl : l ≤ s) (hu : s ≤ u) (hg : g.eval s ≤ 0) : 0 ≤ p.eval s := by
  induction h with
  | valid h => exact h.trans (p.lower_le hl hu)
  | excluded h => exact (h.not_ge ((g.lower_le hl hu).trans hg)).elim
  | @split l u _ _ il ir =>
    rcases le_total s ((l+u)/2) with h | h
    · exact il hl h
    · exact ir h hu

def Fit.pricePolynomial (F : Fit) (k c : ℝ) : Cubic :=
  ⟨F.a₀, F.a₁-k*c*F.b₀, F.a₂-k*c*F.b₁, F.a₃-k*c*F.b₂⟩

def Fit.speedLimit (F : Fit) (D : Box) (d : ℝ) : Cubic :=
  ⟨d-D.wU^2*F.b₀, -D.wU^2*F.b₁, -D.wU^2*F.b₂, 0⟩

def Fit.flowLimit (F : Fit) (D : Box) (d : ℝ) : Cubic :=
  ⟨-D.qU^2*F.b₀, -D.qU^2*F.b₁, d-D.qU^2*F.b₂, 0⟩

/-- The two closed pieces include every positive reachable ratio, even
when a piece consists only of a shared endpoint. -/
theorem bisection {F : Fit} {D : Box} {k c d : ℝ}
    (left : Discharged (F.pricePolynomial k c) (F.speedLimit D d)
      (D.qL/D.wU) (D.qU/D.wU))
    (right : Discharged (F.pricePolynomial k c) (F.flowLimit D d)
      (D.qU/D.wU) (D.qU/D.wL)) : Certified F D d k c := by
  intro s hs
  have hp := (reachable_phi hs.1).mp hs
  rw [show F.a s - k*c*s*F.b s = (F.pricePolynomial k c).eval s by
    simp only [Fit.a, Fit.b, Fit.pricePolynomial, Cubic.eval]
    ring]
  unfold Fit.phi at hp
  split at hp
  · rename_i h
    refine left.sound hs.1.2.1 h ?_
    simp only [Fit.b, Fit.speedLimit, Cubic.eval] at hp ⊢
    linarith only [hp]
  · rename_i h
    refine right.sound (le_of_not_ge h) hs.1.2.2 ?_
    simp only [Fit.b, Fit.flowLimit, Cubic.eval] at hp ⊢
    linarith only [hp]

end Bisection

/-- Resolve the two binary neighborhoods using the stored gate and link residuals.
The additional upper bound U may be the gate bound itself. The conclusion gives
both the station flow cap and the premises of the individual allowance proof. -/
theorem accepted_of_gate {F : Fit} {D : Box} {B : Bands}
    {q P w y H Δ k d c E M δ Rh Rl qL qU U RL RU : ℝ}
    (hk : 0 < k) (hc : 0 < c) (he : 0 ≤ E) (hn : d - E ≤ Δ)
    (hd : 0 < d - (E + B.head)) (hcert : Certified F D (d - (E + B.head)) k c)
    (hP : -B.β ≤ P) (hl : 0 ≤ qL) (hu : 0 ≤ qU) (hm : 0 ≤ M)
    (hy : y ≤ δ ∨ |y-1| ≤ δ)
    (hql : qL*y - RL ≤ q) (hqu : q ≤ qU*y + RU) (hcol : q ≤ U)
    (hL : D.qL = max 0 (qL*(1-δ) - RL))
    (hU : D.qU = min U (qU*(1+δ) + RU)) (hoff : B.off = max 0 (qU*δ + RU))
    (hw : D.wL ≤ w ∧ w ≤ D.wU) (hp : |y-1| ≤ δ → F.power q w - B.power ≤ c*P)
    (hh : H - Rh ≤ F.head q w) (hlink : Δ - M*(1-y) - Rl ≤ H)
    (hb : B.head = Rh + M*δ + Rl) :
    q ≤ D.qU ∧ Accepted F D B d k c Δ E q P := by
  have htop : q ≤ D.qU := by
    rw [hU]
    refine le_min hcol (hqu.trans (add_le_add_left (mul_le_mul_of_nonneg_left ?_ hu) _))
    rcases hy with h|h
    · linarith
    · linarith [(abs_le.mp h).2]
  refine ⟨htop, hk, hc, he, hn, hd, hcert, hP, ?_⟩
  intro hq h
  have hon : |y-1| ≤ δ := hy.resolve_left fun ho => by
    rw [hoff] at h
    exact h.not_ge (hqu.trans ((add_le_add_left (mul_le_mul_of_nonneg_left ho hu) _).trans
      (le_max_right _ _)))
  have hy' : 1-δ ≤ y := by linarith [(abs_le.mp hon).1]
  refine ⟨w, ⟨?_, htop, hw⟩, ?_, hp hon⟩
  · rw [hL]
    exact max_le hq.le ((sub_le_sub_right (mul_le_mul_of_nonneg_left hy' hl) _).trans hql)
  · rw [hb]
    linarith only [hh, hlink, mul_le_mul_of_nonneg_left hy' hm]

variable {τ : Type*} [LinearOrder τ]

/-- All periods that can be joined to t without leaving S. -/
def runThrough (S : Finset τ) (t : τ) : Finset τ :=
  S.filter (fun u => u ∈ Set.ordConnectedComponent (↑S) t)

def maximalRuns (S : Finset τ) : Finset (Finset τ) := S.image (runThrough S)

private theorem coe_run (S : Finset τ) (t : τ) :
    (runThrough S t : Set τ) = Set.ordConnectedComponent (↑S) t := by
  ext u
  exact ⟨fun h => (mem_filter.mp h).2,
    fun h => mem_filter.mpr ⟨Set.ordConnectedComponent_subset h, h⟩⟩

/-- The image contains precisely the maximal nonempty consecutive subsets. -/
theorem mem_maximalRuns {S W : Finset τ} :
    W ∈ maximalRuns S ↔ W.Nonempty ∧ W ⊆ S ∧ (W : Set τ).OrdConnected ∧
      ∀ U : Finset τ, W ⊆ U → U ⊆ S → (U : Set τ).OrdConnected → U ⊆ W := by
  have self (t : τ) (ht : t ∈ S) : t ∈ runThrough S t :=
    mem_filter.mpr ⟨ht, Set.self_mem_ordConnectedComponent.mpr ht⟩
  have conn (t : τ) : (runThrough S t : Set τ).OrdConnected := by
    rw [coe_run]
    infer_instance
  constructor
  · intro h
    obtain ⟨t, ht, rfl⟩ := mem_image.mp h
    refine ⟨⟨t, self t ht⟩, filter_subset _ _, conn t, ?_⟩
    intro U hw hu hc u h
    exact mem_filter.mpr ⟨hu h, hc.uIcc_subset (hw (self t ht)) h |>.trans hu⟩
  · rintro ⟨⟨t, ht⟩, hw, hc, hm⟩
    have sub : W ⊆ runThrough S t := fun u hu =>
      mem_filter.mpr ⟨hw hu, (hc.uIcc_subset ht hu).trans hw⟩
    exact mem_image.mpr ⟨t, hw ht, Subset.antisymm
      (hm _ sub (filter_subset _ _) (conn t)) sub⟩

theorem sum_runs (S : Finset τ) (f : τ → ℝ) :
    (∑ W ∈ maximalRuns S, ∑ t ∈ W, f t) = ∑ t ∈ S, f t := by
  have h (W : Finset τ) (hW : W ∈ maximalRuns S) :
      S.filter (fun u => runThrough S u = W) = W := by
    obtain ⟨t, _, rfl⟩ := mem_image.mp hW
    ext u
    rw [mem_filter]
    constructor
    · rintro ⟨hu, he⟩
      rw [← he]
      exact mem_filter.mpr ⟨hu, Set.self_mem_ordConnectedComponent.mpr hu⟩
    · intro hu
      obtain ⟨hs, hc⟩ := mem_filter.mp hu
      refine ⟨hs, ?_⟩
      apply Finset.coe_injective
      rw [coe_run, coe_run]
      exact (Set.ordConnectedComponent_eq hc).symm
  rw [← sum_fiberwise_of_maps_to (t := maximalRuns S) (g := runThrough S)
    (fun t ht => mem_image_of_mem _ ht)]
  exact sum_congr rfl fun W hW => by rw [h W hW]

variable [Fintype τ] {m : ℕ} {w : τ → ℝ} {level : ℕ → ℝ}

def periodsAbove (w : τ → ℝ) (a : ℝ) := univ.filter (fun t => a ≤ w t)

/-- The tariff increments telescope up to the level of each period. -/
theorem tariff_layers (h₀ : level 0 = 1) (hs : StrictMonoOn level (Set.Iic m))
    (hw : ∀ t, ∃ n ≤ m, w t = level n) (t : τ) :
    w t = 1 + ∑ j : Fin m, if t ∈ periodsAbove w (level (j.val+1))
      then level (j.val+1) - level j.val else 0 := by
  obtain ⟨n, hn, he⟩ := hw t
  let f (j : ℕ) := if t ∈ periodsAbove w (level (j+1)) then level (j+1) - level j else 0
  have hf : (∑ j ∈ range n, f j) = level n - level 0 := by
    rw [← sum_range_sub level n]
    refine sum_congr rfl fun j hj => ite_eq_left (mem_filter.mpr ⟨mem_univ _, ?_⟩)
    rw [he]
    exact hs.monotoneOn (Nat.le_trans (mem_range.mp hj) hn) hn (mem_range.mp hj)
  have hz : (∑ j ∈ range n, f j) = ∑ j ∈ range m, f j := by
    refine sum_subset (range_mono hn) ?_
    intro j hj hj'
    refine ite_eq_right fun h => ?_
    have hu := (mem_filter.mp h).2
    rw [he] at hu
    exact (hs hn (mem_range.mp hj : j+1 ≤ m) (Nat.lt_succ_of_le
      (le_of_not_gt (mt mem_range.mpr hj')))).not_ge hu
  rw [Fin.sum_univ_eq_sum_range f, ← hz, hf, he, h₀]
  ring

/-- Each station has its own finite pump set. The flow and allowance terms
are summed once per pump and period. The windows use only consecutive periods. -/
theorem volume_by_runs {G : Type*} [Fintype G] {I : G → Type*} [∀ g, Fintype (I g)]
    {μ v : G → ℝ} {V : G → Finset τ → ℝ} {q A C : ∀ g, I g → τ → ℝ}
    (h₀ : level 0 = 1) (hs : StrictMonoOn level (Set.Iic m))
    (hw : ∀ t, ∃ n ≤ m, w t = level n) (hμ : ∀ g, 0 ≤ μ g)
    (hv : ∀ g, v g ≤ ∑ t, ∑ i, q g i t)
    (hV : ∀ g (W : Finset τ), W.Nonempty → (W : Set τ).OrdConnected →
      V g W ≤ ∑ t ∈ W, ∑ i, q g i t)
    (hC : ∀ g i t, w t * μ g * q g i t - A g i t ≤ C g i t) :
    (∑ g, μ g * (v g + ∑ j : Fin m, (level (j.val+1) - level j.val) *
      ∑ W ∈ maximalRuns (periodsAbove w (level (j.val+1))), V g W)) -
      (∑ g, ∑ t, ∑ i, A g i t) ≤ ∑ g, ∑ t, ∑ i, C g i t := by
  refine volume (tariff_layers h₀ hs hw) ?_ hμ hv ?_ ?_
  · exact fun j => sub_nonneg.mpr (hs j.isLt.le j.isLt (Nat.lt_succ_self _)).le
  · intro g j
    rw [← sum_runs (periodsAbove w (level (j.val+1)))]
    exact sum_le_sum fun W hW => hV g W (mem_maximalRuns.mp hW).1
      (mem_maximalRuns.mp hW).2.2.1
  · intro g t
    rw [mul_sum, ← sum_sub_distrib]
    exact sum_le_sum fun i _ => hC g i t

end Minlp.PumpFloors
