module

public import Mathlib.Topology.MetricSpace.HausdorffDistance
public import Mathlib.Analysis.InnerProductSpace.Continuous
public import Mathlib.Analysis.Normed.Module.Convex
public import Mathlib.Topology.Sion
public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Tours through neighborhoods

See `report/topics/neighborhood-tours/method.tex`. Orient each cycle and let
`H` send every vertex to its successor. The predecessor is `H.symm`. All sums
count an oriented edge once, including when the cover has several cycles.
The bounds hold for every permutation, so restricting to simple cycles of
length at least three or imposing further edge restrictions is harmless.

The geographic bounds use infima and need neither convexity nor attainment.
Only the dual certificates use a real inner product space.
-/

noncomputable section
namespace Minlp.NeighborhoodTours

open Metric
variable {V X : Type*}

section Geometry

variable [PseudoMetricSpace X]

/-- Cheapest distance between two regions. -/
def edge (A B : Set X) : ℝ := ⨅ x : A, infDist x.val B

/-- A single visit point in the central region must serve both neighbors. -/
def star (K : V → Set X) (j : V) (ik : V × V) : ℝ :=
  ⨅ p : K j, infDist p.val (K ik.1) + infDist p.val (K ik.2)

theorem edge_le_dist {A B : Set X} {x y : X} (hx : x ∈ A) (hy : y ∈ B) :
    edge A B ≤ dist x y := by
  refine ciInf_le_of_le ?_ (⟨x,hx⟩ : A) (infDist_le_dist_of_mem hy)
  exact ⟨0, by rintro _ ⟨z,rfl⟩; exact infDist_nonneg⟩

theorem star_le_dist {K : V → Set X} {i j k : V} {x y z : X}
    (hx : x ∈ K i) (hy : y ∈ K j) (hz : z ∈ K k) :
    star K j (i,k) ≤ dist x y + dist y z := by
  rw [dist_comm x y]
  refine ciInf_le_of_le ?_ (⟨y,hy⟩ : K j)
    (add_le_add (infDist_le_dist_of_mem hx) (infDist_le_dist_of_mem hz))
  exact ⟨0, by rintro _ ⟨p,rfl⟩; exact add_nonneg infDist_nonneg infDist_nonneg⟩

theorem edge_pair_le_star {K : V → Set X} (hne : ∀ j, (K j).Nonempty) (i j k : V) :
    edge (K i) (K j) + edge (K j) (K k) ≤ star K j (i,k) := by
  have := (hne j).to_subtype
  apply le_ciInf
  intro p
  apply add_le_add
  · apply (le_infDist (hne i)).mpr
    intro x hx
    rw [dist_comm]
    exact edge_le_dist hx p.property
  · apply (le_infDist (hne k)).mpr
    intro z hz
    exact edge_le_dist p.property hz

/-- The stored bound may improve the raw certificate using both edge floors. -/
theorem strengthened_star {K : V → Set X} (hne : ∀ j, (K j).Nonempty) {i j k : V}
    {d₁ d₂ t : ℝ} (h₁ : d₁ ≤ edge (K i) (K j)) (h₂ : d₂ ≤ edge (K j) (K k))
    (ht : t ≤ star K j (i,k)) : max 0 (max t (d₁+d₂)) ≤ star K j (i,k) := by
  refine max_le ?_ (max_le ht ((add_le_add h₁ h₂).trans (edge_pair_le_star hne i j k)))
  have := (hne j).to_subtype
  exact le_ciInf fun _ ↦ add_nonneg infDist_nonneg infDist_nonneg

variable [Fintype V]

/-- Sum of independent edge costs, once per oriented edge. -/
def edgeTotal (H : Equiv.Perm V) (K : V → Set X) : ℝ :=
  ∑ i, edge (K i) (K (H i))

/-- Half the sum of local star values for the prescribed cover. -/
def starTotal (H : Equiv.Perm V) (T : V → V × V → ℝ) : ℝ :=
  (∑ j, T j (H.symm j,H j)) / 2

/-- Optimal location cost on the original neighborhoods. -/
def locationValue (H : Equiv.Perm V) (N : V → Set X) : ℝ :=
  ⨅ p : (j : V) → N j, ∑ j, dist (p j).val (p (H j)).val

theorem location_le_cost (H : Equiv.Perm V) {N : V → Set X} {p : V → X}
    (hp : ∀ j, p j ∈ N j) : locationValue H N ≤ ∑ j, dist (p j) (p (H j)) := by
  unfold locationValue
  refine ciInf_le_of_le ?_ (fun j ↦ ⟨p j, hp j⟩) le_rfl
  exact ⟨0, by rintro _ ⟨z,rfl⟩; exact Finset.sum_nonneg fun _ _ ↦ dist_nonneg⟩

private lemma bothEnds (H : Equiv.Perm V) (f : V → ℝ) :
    (∑ j, (f (H.symm j) + f j)) / 2 = ∑ j, f j := by
  rw [Finset.sum_add_distrib, H.symm.sum_comp, add_self_div_two]

/-- The star floor dominates independent edge bounds and is valid for
all placements, including when neighborhoods overlap. -/
theorem star_floor (H : Equiv.Perm V) {N K : V → Set X}
    (hne : ∀ j, (N j).Nonempty) (hsub : ∀ j, N j ⊆ K j) :
    edgeTotal H K ≤ starTotal H (star K) ∧ starTotal H (star K) ≤ locationValue H N := by
  have outer : ∀ j, (K j).Nonempty := fun j ↦ (hne j).mono (hsub j)
  constructor
  · unfold edgeTotal starTotal
    rw [← bothEnds H (fun i ↦ edge (K i) (K (H i)))]
    apply div_le_div_of_nonneg_right _ (by norm_num)
    refine Finset.sum_le_sum fun j _ ↦ ?_
    simpa only [Equiv.apply_symm_apply] using
      edge_pair_le_star outer (H.symm j) j (H j)
  · have : Nonempty ((j : V) → N j) :=
      ⟨fun j ↦ Classical.choice (hne j).to_subtype⟩
    apply le_ciInf
    intro p
    let q : V → X := fun j ↦ (p j).val
    change _ ≤ ∑ j, dist (q j) (q (H j))
    rw [← bothEnds H (fun j ↦ dist (q j) (q (H j)))]
    unfold starTotal
    apply div_le_div_of_nonneg_right _ (by norm_num)
    refine Finset.sum_le_sum fun j _ ↦ ?_
    rw [Equiv.apply_symm_apply]
    exact star_le_dist (K := K) (hsub (H.symm j) (p _).property)
      (hsub j (p _).property) (hsub (H j) (p _).property)

end Geometry

section Search

/-- A partial search node allows some neighbor pairs at each vertex.
Candidates may overestimate what is jointly feasible. -/
def completes (C : V → Finset (V × V)) (H : Equiv.Perm V) : Prop :=
  ∀ j, (H.symm j,H j) ∈ C j

/-- An empty pair list is detected before using any numerical bound. -/
theorem no_completion {C : V → Finset (V × V)} {j : V} (hj : C j = ∅) :
    ¬ ∃ H, completes C H := by
  rintro ⟨H,hH⟩
  simpa [hj] using hH j

variable [Fintype V]

def partialBound (C : V → Finset (V × V)) (T : V → V × V → ℝ) : ℝ :=
  (∑ j, ⨅ ik : C j, T j ik.val) / 2

theorem partial_le_total {C : V → Finset (V × V)} {H : Equiv.Perm V}
    (hH : completes C H) (T : V → V × V → ℝ) : partialBound C T ≤ starTotal H T := by
  unfold partialBound starTotal
  apply div_le_div_of_nonneg_right _ (by norm_num)
  refine Finset.sum_le_sum fun j _ ↦ ?_
  exact ciInf_le (Set.finite_range _).bddBelow (⟨_, hH j⟩ : C j)

theorem certified_total_le_location [PseudoMetricSpace X] {N K : V → Set X}
    (hne : ∀ j, (N j).Nonempty) (hsub : ∀ j, N j ⊆ K j)
    (H : Equiv.Perm V) {T : V → V × V → ℝ} (cert : ∀ j ik, T j ik ≤ star K j ik) :
    starTotal H T ≤ locationValue H N := by
  apply le_trans _ (star_floor H hne hsub).2
  unfold starTotal
  exact div_le_div_of_nonneg_right (Finset.sum_le_sum fun j _ ↦ cert j _) (by norm_num)

/-- A certified lower estimate for each pair suffices to prune all
completions, without a feasible solution of cost equal to the cutoff. -/
theorem prune [PseudoMetricSpace X] {N K : V → Set X}
    (hne : ∀ j, (N j).Nonempty) (hsub : ∀ j, N j ⊆ K j)
    {C : V → Finset (V × V)} {H : Equiv.Perm V} (hH : completes C H)
    {T : V → V × V → ℝ} (cert : ∀ j ik, T j ik ≤ star K j ik)
    {κ : ℝ} (cut : κ ≤ partialBound C T) : κ ≤ locationValue H N := by
  exact (cut.trans (partial_le_total hH T)).trans (certified_total_le_location hne hsub H cert)

/-- If all covers below the cutoff are listed, any lower bound on their
leaf values capped at the cutoff bounds every feasible cover. The listed
set may be empty and the cutoff need not come from a feasible tour. -/
theorem cutoff [PseudoMetricSpace X] {N K : V → Set X}
    (hne : ∀ j, (N j).Nonempty) (hsub : ∀ j, N j ⊆ K j)
    {T : V → V × V → ℝ} (cert : ∀ j ik, T j ik ≤ star K j ik)
    {feasible listed : Set (Equiv.Perm V)} {κ L : ℝ}
    (covered : ∀ H ∈ feasible, starTotal H T < κ → H ∈ listed)
    (leaf : ∀ H ∈ listed, L ≤ locationValue H N) :
    ∀ H ∈ feasible, min κ L ≤ locationValue H N := by
  intro H hH
  rcases lt_or_ge (starTotal H T) κ with low | high
  · exact (min_le_right _ _).trans (leaf H (covered H hH low))
  · exact (min_le_left _ _).trans (high.trans (certified_total_le_location hne hsub H cert))

end Search

section Certificates

open scoped RealInnerProductSpace
variable [NormedAddCommGroup X] [InnerProductSpace ℝ X]

/-- Support in direction `u` on one region. -/
def support (A : Set X) (u : X) : ℝ := sSup ((fun p ↦ ⟪u,p⟫) '' A)

private lemma le_support {A : Set X} (hc : IsCompact A) (u : X) {p : X} (hp : p ∈ A) :
    ⟪u,p⟫ ≤ support A u := by
  have hcont : Continuous (fun x : X ↦ ⟪u,x⟫) := continuous_const.inner continuous_id
  exact le_csSup (hc.bddAbove_image hcont.continuousOn) ⟨p,hp,rfl⟩

private lemma support_le {A : Set X} (hne : A.Nonempty) (u : X) {b : ℝ}
    (hb : ∀ p ∈ A, ⟪u,p⟫ ≤ b) : support A u ≤ b :=
  csSup_le (hne.image _) (by rintro _ ⟨p,hp,rfl⟩; exact hb p hp)

private lemma project {u : X} (hu : ‖u‖ ≤ 1) (p q : X) :
    ⟪u,p⟫ - ⟪u,q⟫ ≤ dist p q := by
  rw [← inner_sub_right, dist_eq_norm]
  exact (real_inner_le_norm _ _).trans (mul_le_of_le_one_left (norm_nonneg _) hu)

private lemma projected_distance {A : Set X} (hc : IsCompact A) (hne : A.Nonempty)
    {u : X} (hu : ‖u‖ ≤ 1) (p : X) :
    ⟪u,p⟫ - support A u ≤ infDist p A := by
  apply (le_infDist hne).mpr
  intro q hq
  exact (sub_le_sub_left (le_support hc u hq) _).trans (project hu p q)

theorem edge_certificate {A B : Set X}
    (ha : IsCompact A) (hb : IsCompact B) (hA : A.Nonempty) (hB : B.Nonempty)
    {u : X} (hu : ‖u‖ ≤ 1) :
    -support A (-u) - support B u ≤ edge A B := by
  have := hA.to_subtype
  apply le_ciInf
  intro x
  have h := le_support ha (-u) x.property
  rw [inner_neg_left] at h
  apply le_trans _ (projected_distance hb hB hu x.val)
  linarith

variable {K : V → Set X}

theorem star_certificate (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty)
    (i j k : V) {u w : X} (hu : ‖u‖ ≤ 1) (hw : ‖w‖ ≤ 1) :
    -support (K j) (-(u+w)) - support (K i) u - support (K k) w ≤ star K j (i,k) := by
  have := (hne j).to_subtype
  apply le_ciInf
  intro y
  have h := le_support (hc j) (-(u+w)) y.property
  rw [inner_neg_left, inner_add_left] at h
  apply le_trans _ (add_le_add (projected_distance (hc i) (hne i) hu y.val)
    (projected_distance (hc k) (hne k) hw y.val))
  linarith

variable [Fintype V]

/-- Edge multipliers follow the successor orientation. -/
def dual (H : Equiv.Perm V) (K : V → Set X) (u : V → X) : ℝ :=
  ∑ j, -support (K j) (u (H.symm j) - u j)

private def payoff (H : Equiv.Perm V) (p u : V → X) : ℝ :=
  ∑ j, ⟪u j,p j - p (H j)⟫

private lemma collect_payoff (H : Equiv.Perm V) (p u : V → X) :
    payoff H p u = ∑ j, (⟪u j,p j⟫ - ⟪u (H.symm j),p j⟫) := by
  simp only [payoff, inner_sub_right, Finset.sum_sub_distrib]
  rw [← Equiv.sum_comp H (fun j ↦ ⟪u (H.symm j),p j⟫)]
  simp only [Equiv.symm_apply_apply]

/-- Weak duality for any admissible edge directions and any outer regions. -/
theorem dual_le_location (H : Equiv.Perm V) {N : V → Set X}
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (N j).Nonempty) (hsub : ∀ j, N j ⊆ K j)
    {u : V → X} (hu : ∀ j, ‖u j‖ ≤ 1) :
    dual H K u ≤ locationValue H N := by
  have : Nonempty ((j : V) → N j) := ⟨fun j ↦ Classical.choice (hne j).to_subtype⟩
  apply le_ciInf
  intro p
  let q : V → X := fun j ↦ (p j).val
  calc
    dual H K u ≤ ∑ j, (⟪u j,q j⟫ - ⟪u (H.symm j),q j⟫) := by
      refine Finset.sum_le_sum fun j _ ↦ ?_
      have h := le_support (hc j) (u (H.symm j) - u j) (p := q j) (hsub j (p j).property)
      rw [inner_sub_left] at h
      linarith
    _ = payoff H q u := (collect_payoff H q u).symm
    _ ≤ _ := by
      simp only [payoff, inner_sub_right]
      exact Finset.sum_le_sum fun j _ ↦ project (hu j) (q j) (q (H j))

/-- At `j`, `l j` points from the predecessor and `r j` from the successor.
Average the two directions associated with each edge after reversing one. -/
def averaged (H : Equiv.Perm V) (l r : V → X) (j : V) : X :=
  (1/2 : ℝ) • (r j - l (H j))

omit [Fintype V] in
theorem averaged_feasible (H : Equiv.Perm V) {l r : V → X}
    (hl : ∀ j, ‖l j‖ ≤ 1) (hr : ∀ j, ‖r j‖ ≤ 1) (j : V) :
    ‖averaged H l r j‖ ≤ 1 := by
  rw [averaged, norm_smul, Real.norm_eq_abs, abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
  linarith [norm_sub_le (r j) (l (H j)), hr j, hl (H j)]

/-- The raw pair certificates use the very same support functions as the dual.
This conclusion does not extend to the maximum of several unrelated bounds. -/
theorem leaf_dual_from_stars (H : Equiv.Perm V)
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty) (l r : V → X) :
    starTotal H (fun j ik ↦ -support (K j) (-(l j + r j)) -
      support (K ik.1) (l j) - support (K ik.2) (r j)) ≤ dual H K (averaged H l r) := by
  have collect :
      starTotal H (fun j ik ↦ -support (K j) (-(l j + r j)) -
        support (K ik.1) (l j) - support (K ik.2) (r j)) =
      ∑ j, (-support (K j) (-(l j + r j)) - support (K j) (l (H j)) -
        support (K j) (r (H.symm j))) / 2 := by
    unfold starTotal
    rw [← Finset.sum_div]
    simp only [Finset.sum_sub_distrib]
    rw [← Equiv.sum_comp H (fun j ↦ support (K (H.symm j)) (l j)),
        ← H.symm.sum_comp (fun j ↦ support (K (H j)) (r j))]
    simp only [Equiv.symm_apply_apply, Equiv.apply_symm_apply]
  rw [collect]
  refine Finset.sum_le_sum fun j _ ↦ ?_
  rw [le_neg]
  apply support_le (hne j)
  intro p hp
  have h₀ := le_support (hc j) (-(l j + r j)) hp
  have h₁ := le_support (hc j) (l (H j)) hp
  have h₂ := le_support (hc j) (r (H.symm j)) hp
  rw [inner_neg_left, inner_add_left] at h₀
  simp only [averaged, Equiv.apply_symm_apply, inner_sub_left, real_inner_smul_left]
  linarith

/-! ### Exactness of the location dual

Use the saddle point theorem in mathlib for compact convex regions and compact
unit balls. Normalization also works at a zero-length edge.
-/

/-- Each linear displacement is priced by one unit-ball direction. At
the saddle point normalize the displacements, including zero, to recover
the sum of norms on the left. -/
private lemma support_saddle [ProperSpace X] {Y : Type*}
    [NormedAddCommGroup Y] [NormedSpace ℝ Y] {P : Set Y}
    (hne : P.Nonempty) (hv : Convex ℝ P) (hc : IsCompact P)
    (d : V → Y →L[ℝ] X) :
    ∃ p ∈ P, ∃ u : V → X, (∀ j, ‖u j‖ ≤ 1) ∧
      ∀ q ∈ P, ∑ j, ‖d j p‖ ≤ ∑ j, ⟪u j,d j q⟫ := by
  let U := Set.univ.pi (fun _ : V ↦ closedBall (0 : X) 1)
  have hU : Convex ℝ U := convex_pi (fun _ _ ↦ convex_closedBall _ _)
  let f (p : Y) (u : V → X) := ∑ j, ⟪u j,d j p⟫
  have hs : ∃ p ∈ P, ∃ u ∈ U, IsSaddlePointOn P U f p u := by
    apply Sion.exists_isSaddlePointOn hne hv hc _ _ hU _
      (isCompact_univ_pi (fun _ ↦ isCompact_closedBall _ _))
    · intro p _
      have h : Continuous (f p) :=
        continuous_finsetSum _ fun j _ ↦ (continuous_apply j).inner continuous_const
      exact h.continuousOn.upperSemicontinuousOn
    · intro p _
      apply ConcaveOn.quasiconcaveOn
      refine ⟨hU, ?_⟩
      intro u _ v _ a b _ _ _
      simp only [f, Pi.add_apply, Pi.smul_apply, inner_add_left, real_inner_smul_left,
        smul_eq_mul, Finset.mul_sum, Finset.sum_add_distrib, le_refl]
    · intro u _
      have h : Continuous fun p ↦ f p u :=
        continuous_finsetSum _ fun j _ ↦ continuous_const.inner (d j).continuous
      exact h.continuousOn.lowerSemicontinuousOn
    · intro u _
      apply ConvexOn.quasiconvexOn
      refine ⟨hv, ?_⟩
      intro p _ q _ a b _ _ _
      simp only [f, map_add, map_smul, inner_add_right, real_inner_smul_right,
        smul_eq_mul, Finset.mul_sum, Finset.sum_add_distrib, le_refl]
    · exact ⟨0, Set.mem_univ_pi.mpr fun _ ↦ by simp⟩
  obtain ⟨p,hp,u,hu,h⟩ := hs
  refine ⟨p,hp,u,fun j ↦ mem_closedBall_zero_iff.mp (Set.mem_univ_pi.mp hu j), ?_⟩
  intro q hq
  let v : V → X := fun j ↦ ‖d j p‖⁻¹ • d j p
  have hv' : v ∈ U := Set.mem_univ_pi.mpr fun _ ↦ inv_norm_smul_mem_unitClosedBall _
  refine le_trans (le_of_eq ?_) (h q hq v hv')
  refine Finset.sum_congr rfl fun j _ ↦ ?_
  dsimp only [v]
  rw [real_inner_smul_left, real_inner_self_eq_norm_mul_norm]
  by_cases hzero : ‖d j p‖ = 0
  · simp [hzero]
  · rw [← mul_assoc, inv_mul_cancel₀ hzero, one_mul]

private lemma support_point {A : Set X} (hc : IsCompact A) (hne : A.Nonempty) (v : X) :
    ∃ x ∈ A, support A v ≤ ⟪v,x⟫ := by
  have hcont : Continuous (fun x : X ↦ ⟪v,x⟫) := continuous_const.inner continuous_id
  obtain ⟨x,hx,h⟩ := hc.exists_isMaxOn hne hcont.continuousOn
  exact ⟨x,hx,support_le hne _ (fun _ hy ↦ h hy)⟩

private lemma local_directions [ProperSpace X] {A : Set X}
    (ca : IsCompact A) (na : A.Nonempty) (va : Convex ℝ A)
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty) (hv : ∀ j, Convex ℝ (K j)) :
    ∃ x ∈ A, ∃ u : V → X, (∀ j, ‖u j‖ ≤ 1) ∧
      ∑ j, infDist x (K j) ≤ -support A (-(∑ j, u j)) - ∑ j, support (K j) (u j) := by
  let d (j : V) : (X × (V → X)) →L[ℝ] X := ContinuousLinearMap.fst ℝ X (V → X) -
    (ContinuousLinearMap.proj j : (V → X) →L[ℝ] X).comp (ContinuousLinearMap.snd ℝ X (V → X))
  have hn : (Set.univ.pi K).Nonempty :=
    ⟨fun j ↦ (hne j).choose, Set.mem_univ_pi.mpr fun j ↦ (hne j).choose_spec⟩
  obtain ⟨p,hp,u,hu,hs⟩ := support_saddle (na.prod hn)
    (va.prod (convex_pi fun j _ ↦ hv j)) (ca.prod (isCompact_univ_pi hc)) d
  obtain ⟨x,hx,h₀⟩ := support_point ca na (-(∑ j, u j))
  choose q hq h₁ using fun j ↦ support_point (hc j) (hne j) (u j)
  refine ⟨p.1,hp.1,u,hu,?_⟩
  apply le_trans _ ((hs (x,q) ⟨hx,Set.mem_univ_pi.mpr hq⟩).trans ?_)
  · refine Finset.sum_le_sum fun j _ ↦ ?_
    change infDist p.1 (K j) ≤ ‖p.1-p.2 j‖
    rw [← dist_eq_norm]
    exact infDist_le_dist_of_mem (Set.mem_univ_pi.mp hp.2 j)
  · change ∑ j, ⟪u j,x-q j⟫ ≤ _
    simp only [inner_sub_right, Finset.sum_sub_distrib]
    rw [inner_neg_left, sum_inner] at h₀
    exact sub_le_sub (by linarith) (Finset.sum_le_sum fun j _ ↦ h₁ j)

omit [Fintype V] in
theorem edge_certificate_attained [ProperSpace X] {A B : Set X}
    (ha : IsCompact A) (hb : IsCompact B) (hA : A.Nonempty) (hB : B.Nonempty)
    (va : Convex ℝ A) (vb : Convex ℝ B) :
    ∃ u : X, ‖u‖ ≤ 1 ∧ -support A (-u) - support B u = edge A B := by
  obtain ⟨x,hx,u,hu,h⟩ := local_directions (K := fun _ : Unit ↦ B)
    ha hA va (fun _ ↦ hb) (fun _ ↦ hB) (fun _ ↦ vb)
  refine ⟨u (),hu (),le_antisymm (edge_certificate ha hb hA hB (hu ())) ?_⟩
  unfold edge
  refine ciInf_le_of_le ?_ (⟨x,hx⟩ : A) ?_
  · exact ⟨0, by rintro _ ⟨z,rfl⟩; exact infDist_nonneg⟩
  · simpa using h

omit [Fintype V] in
theorem star_certificate_attained [ProperSpace X]
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty) (hv : ∀ j, Convex ℝ (K j))
    (i j k : V) :
    ∃ u w : X, ‖u‖ ≤ 1 ∧ ‖w‖ ≤ 1 ∧
      -support (K j) (-(u+w)) - support (K i) u - support (K k) w = star K j (i,k) := by
  let F : Bool → Set X := fun b ↦ if b then K i else K k
  obtain ⟨y,hy,a,ha,h⟩ := local_directions (K := F) (hc j) (hne j) (hv j)
    (by rintro (_|_); exact hc k; exact hc i) (by rintro (_|_); exact hne k; exact hne i)
    (by rintro (_|_); exact hv k; exact hv i)
  refine ⟨a true,a false,ha true,ha false,
    le_antisymm (star_certificate hc hne i j k (ha true) (ha false)) ?_⟩
  unfold star
  refine ciInf_le_of_le ?_ (⟨y,hy⟩ : K j) ?_
  · exact ⟨0, by rintro _ ⟨p,rfl⟩; exact add_nonneg infDist_nonneg infDist_nonneg⟩
  · simpa [F, sub_add_eq_sub_sub] using h

private lemma payoff_min (H : Equiv.Perm V) (hc : ∀ j, IsCompact (K j))
    (hne : ∀ j, (K j).Nonempty) (u : V → X) :
    ∃ p ∈ Set.univ.pi K, payoff H p u ≤ dual H K u := by
  choose p hp h using fun j ↦ support_point (hc j) (hne j) (u (H.symm j) - u j)
  refine ⟨p, Set.mem_univ_pi.mpr hp, ?_⟩
  calc
    payoff H p u = ∑ j, (⟪u j,p j⟫ - ⟪u (H.symm j),p j⟫) := collect_payoff H p u
    _ ≤ dual H K u := by
      refine Finset.sum_le_sum fun j _ ↦ ?_
      have hj := h j
      rw [inner_sub_left] at hj
      linarith

private def displacement (H : Equiv.Perm V) (j : V) : (V → X) →L[ℝ] X :=
  (ContinuousLinearMap.proj j : (V → X) →L[ℝ] X) -
  (ContinuousLinearMap.proj (H j) : (V → X) →L[ℝ] X)

/-- A feasible multiplier attains the location optimum over the regions
used for the support functions. No interior-point assumption is needed. -/
theorem location_dual_attained [ProperSpace X] (H : Equiv.Perm V)
    (hc : ∀ j, IsCompact (K j)) (hne : ∀ j, (K j).Nonempty) (hv : ∀ j, Convex ℝ (K j)) :
    ∃ u : V → X, (∀ j, ‖u j‖ ≤ 1) ∧ dual H K u = locationValue H K := by
  have hn : (Set.univ.pi K).Nonempty :=
    ⟨fun j ↦ (hne j).choose, Set.mem_univ_pi.mpr fun j ↦ (hne j).choose_spec⟩
  obtain ⟨p,hp,u,hu,hs⟩ := support_saddle hn (convex_pi fun j _ ↦ hv j)
    (isCompact_univ_pi hc) (displacement H)
  refine ⟨u,hu,le_antisymm (dual_le_location H hc hne (fun _ ↦ Set.Subset.rfl) hu) ?_⟩
  obtain ⟨q,hq,hdual⟩ := payoff_min H hc hne u
  refine le_trans (location_le_cost H (Set.mem_univ_pi.mp hp)) ?_
  simp only [dist_eq_norm]
  exact (hs q hq).trans hdual

/-! ### Gap bound at a smoothed primal iterate -/

/-- The denominator is positive even on an edge of length zero. -/
def smooth (μ : ℝ) (x : X) : X := (Real.sqrt (‖x‖^2 + μ^2))⁻¹ • x

omit [Fintype V] in
private lemma smooth_edge {μ : ℝ} (hm : 0 < μ) (x : X) :
    ‖smooth μ x‖ ≤ 1 ∧ ‖x‖ ≤ ⟪smooth μ x,x⟫ + μ := by
  let s := Real.sqrt (‖x‖^2 + μ^2)
  have hs : 0 < s := Real.sqrt_pos.mpr (add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_pos hm))
  have hx : ‖x‖ ≤ s := by
    calc
      ‖x‖ = Real.sqrt (‖x‖^2) := (Real.sqrt_sq (norm_nonneg x)).symm
      _ ≤ s := Real.sqrt_le_sqrt (le_add_of_nonneg_right (sq_nonneg μ))
  have hy : μ ≤ s := by
    calc
      μ = Real.sqrt (μ^2) := (Real.sqrt_sq hm.le).symm
      _ ≤ s := Real.sqrt_le_sqrt (le_add_of_nonneg_left (sq_nonneg _))
  constructor
  · rw [smooth, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hs)]
    rw [← div_eq_inv_mul, div_le_one hs]
    exact hx
  · rw [smooth, real_inner_smul_left, real_inner_self_eq_norm_mul_norm,
      ← div_eq_inv_mul, ← sub_le_iff_le_add, le_div_iff₀ hs]
    have hsq : s^2 = ‖x‖^2 + μ^2 := Real.sq_sqrt (add_nonneg (sq_nonneg _) (sq_nonneg _))
    change (‖x‖ - μ) * s ≤ ‖x‖ * ‖x‖
    nlinarith only [hsq, mul_le_mul_of_nonneg_right hx hs.le, mul_le_mul_of_nonneg_left hy hm.le]

/-- Support residual at a given feasible placement and edge multiplier. -/
def residual (H : Equiv.Perm V) (K : V → Set X) (p u : V → X) : ℝ :=
  ∑ j, (⟪u j,p j⟫ - ⟪u (H.symm j),p j⟫ + support (K j) (u (H.symm j)-u j))

/-- Both endpoints of the gap are certified at arbitrary feasible placements.
The smoothing allowance alone need not cover an inexact iterate. -/
theorem smooth_gap (H : Equiv.Perm V) {p : V → X} (hp : ∀ j, p j ∈ K j)
    (hc : ∀ j, IsCompact (K j)) {μ : ℝ} (hm : 0 < μ) :
    let u := fun j ↦ smooth μ (p j - p (H j))
    dual H K u ≤ locationValue H K ∧
    locationValue H K ≤ ∑ j, dist (p j) (p (H j)) ∧
    (∑ j, dist (p j) (p (H j))) ≤
      dual H K u + Fintype.card V * μ + residual H K p u ∧
    0 ≤ residual H K p u := by
  intro u
  have hu : ∀ j, ‖u j‖ ≤ 1 := fun j ↦ (smooth_edge hm _).1
  refine ⟨dual_le_location H hc (fun j ↦ ⟨_,hp j⟩) (fun _ ↦ Set.Subset.rfl) hu,
    location_le_cost H hp, ?_, ?_⟩
  · calc
      _ ≤ ∑ j, (⟪u j,p j - p (H j)⟫ + μ) := by
        refine Finset.sum_le_sum fun j _ ↦ ?_
        rw [dist_eq_norm]
        exact (smooth_edge hm _).2
      _ = payoff H p u + Fintype.card V * μ := by
        simp only [payoff, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
      _ = _ := by
        rw [collect_payoff, residual, Finset.sum_add_distrib, dual, Finset.sum_neg_distrib]
        linarith
  · apply Finset.sum_nonneg
    intro j _
    have h := le_support (hc j) (u (H.symm j)-u j) (hp j)
    rw [inner_sub_left] at h
    linarith

private lemma edge_derivative {μ : ℝ} (hm : 0 < μ)
    (d : (V → X) →L[ℝ] X) (p : V → X) :
    HasFDerivAt (fun q ↦ Real.sqrt (‖d q‖^2 + μ^2))
      ((innerSL ℝ (smooth μ (d p))).comp d) p := by
  have hpos : 0 < ‖d p‖^2 + μ^2 :=
    add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_pos hm)
  have hd : HasFDerivAt d d p := d.hasFDerivAt
  convert! (hd.norm_sq.add_const (μ^2)).sqrt hpos.ne' using 1
  ext q
  simp only [ContinuousLinearMap.comp_apply, innerSL_apply_apply, smooth, real_inner_smul_left,
    smul_apply, smul_eq_mul, two_smul, add_apply, one_div, mul_inv_rev]
  ring

/-- First-order optimality annihilates the support residual on the very
same regions used in the minimization. -/
theorem smooth_min_residual_zero (H : Equiv.Perm V) {p : V → X} (hp : ∀ j, p j ∈ K j)
    (hc : ∀ j, IsCompact (K j)) (hv : ∀ j, Convex ℝ (K j))
    {μ : ℝ} (hm : 0 < μ)
    (hmin : IsMinOn (fun q : V → X ↦ ∑ j, Real.sqrt (‖q j - q (H j)‖^2 + μ^2))
      (Set.univ.pi K) p) :
    residual H K p (fun j ↦ smooth μ (p j - p (H j))) = 0 := by
  let u := fun j ↦ smooth μ (p j - p (H j))
  obtain ⟨q,hq,hdual⟩ := payoff_min H hc (fun j ↦ ⟨_,hp j⟩) u
  have hconv : Convex ℝ (Set.univ.pi K) := convex_pi (fun j _ ↦ hv j)
  have ht := sub_mem_posTangentConeAt_of_segment_subset
    (hconv.segment_subset (Set.mem_univ_pi.mpr hp) hq)
  have hd : HasFDerivAt (fun z : V → X ↦ ∑ j, Real.sqrt (‖z j - z (H j)‖^2 + μ^2))
      (∑ j, (innerSL ℝ (u j)).comp (displacement H j)) p :=
    HasFDerivAt.fun_sum fun j _ ↦ edge_derivative hm (displacement H j) p
  have h := hmin.isLocalMinOn.hasFDerivWithinAt_nonneg hd.hasFDerivWithinAt ht
  have hle : payoff H p u ≤ payoff H q u := by
    rw [← sub_nonneg]
    simp only [sum_apply, ContinuousLinearMap.comp_apply, innerSL_apply_apply,
      map_sub] at h
    exact h
  have hi := hle.trans hdual
  rw [collect_payoff, dual, Finset.sum_neg_distrib] at hi
  refine le_antisymm ?_ (smooth_gap H hp hc hm).2.2.2
  change residual H K p u ≤ 0
  rw [residual, Finset.sum_add_distrib]
  linarith

end Certificates

end Minlp.NeighborhoodTours
