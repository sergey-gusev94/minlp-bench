module

public import Minlp.TreatmentMasterPlant
public import Minlp.TreatmentDecompositionPoint
public import Mathlib.Algebra.Group.Submonoid.Pointwise

@[expose] public section

/-!
# Exact distances and restricted-master prices for treatment histories

A feasible potential turns continuation costs into sums of nonnegative
arc costs. Their well-foundedness gives an attained shortest distance
at every unit with a route to an outlet. The other units receive finite
potentials that preserve all the inequalities used in prefix pricing.

For the restricted master, the ordinary row multipliers give exactly the
optimal prices used by the pricing argument. When the certified walk
bounds dominate the linking prices, an attaining restricted solution
also attains the minimum over all lifted solutions.
-/

noncomputable section
namespace Minlp.TreatmentPaths
open Finset
open scoped Classical

namespace Plant

variable {A U S D K : Type*} (G : Plant A U S D K) (w : A → ℝ)

/-- The indicated arc lies on a cycle with unit retention and no
finite upper concentration bound. Counting its traversals constructs
a positive contaminant circulation with no water or supply. -/
theorem dry_cycle [Fintype A] {a : A} {u v : U} {k : K} (hk : k ≠ G.water)
    (ha : G.tail a = .inr u) (he : G.head a = .inr v)
    (hu : G.α u k = 1 ∧ G.upper u k = none)
    (path : Relation.ReflTransGen (fun i j => ∃ b,
      G.tail b = .inr i ∧ G.head b = .inr j ∧ G.α i k = 1 ∧ G.upper i k = none) v u) :
    ∃ q, G.Rows 0 q ∧ (∃ x, G.Split q x) ∧ 0 < q a k ∧ ∀ b, q b G.water = 0 := by
  have walk {z} (p : Relation.ReflTransGen (fun i j => ∃ b,
      G.tail b = .inr i ∧ G.head b = .inr j ∧ G.α i k = 1 ∧ G.upper i k = none) v z) :
      ∃ t : A → ℝ, 0 ≤ t ∧ 0 < t a ∧
        (∀ b s, G.tail b = .inl s → t b = 0) ∧
        (∀ i b, b ∈ G.outgoing i → 0 < t b → G.α i k = 1 ∧ G.upper i k = none) ∧
        ∀ i, (∑ b ∈ G.outgoing i, t b) - (∑ b ∈ G.incoming i, t b) =
          (if u = i then 1 else 0) - (if z = i then 1 else 0) := by
    induction p with
    | refl =>
      refine ⟨Pi.single a 1,Pi.single_nonneg.mpr zero_le_one,by simp,?_,?_,?_⟩
      · intro b s hs
        have h : b ≠ a := by intro e; rw [e,ha] at hs; contradiction
        simp [h]
      · intro i b hb hp
        by_cases h : b = a
        · subst b
          have hi : u = i := Sum.inr.inj (ha.symm.trans (mem_filter.mp hb).2)
          exact hi ▸ hu
        · simp [h] at hp
      · intro i
        simp [Pi.single_apply,outgoing,incoming,ha,he]
    | @tail j z _ step ih =>
      obtain ⟨b,hb,hz,good⟩ := step
      obtain ⟨t,hn,hp,hs,ht,hbal⟩ := ih
      have hnn : 0 ≤ (Pi.single b 1 : A → ℝ) := Pi.single_nonneg.mpr zero_le_one
      refine ⟨t + Pi.single b 1, add_nonneg hn hnn,
        add_pos_of_pos_of_nonneg hp (hnn a),?_,?_,?_⟩
      · intro e s h
        have ne : e ≠ b := by intro eq; rw [eq,hb] at h; contradiction
        simp [ne,hs e s h]
      · intro i e hei pos
        by_cases h : e = b
        · subst e
          have hi : j = i := Sum.inr.inj (hb.symm.trans (mem_filter.mp hei).2)
          exact hi ▸ good
        · exact ht i e hei (by simpa [h] using pos)
      · intro i
        simp only [Pi.add_apply,sum_add_distrib,add_sub_add_comm,hbal]
        have ho : ∑ e ∈ G.outgoing i, (Pi.single b 1 : A → ℝ) e = if j = i then 1 else 0 := by
          simp [Pi.single_apply,outgoing,hb]
        have hi : ∑ e ∈ G.incoming i, (Pi.single b 1 : A → ℝ) e = if z = i then 1 else 0 := by
          simp [Pi.single_apply,incoming,hz]
        rw [ho,hi]
        ring
  obtain ⟨t,hn,hp,hs,ht,hbal⟩ := walk path
  have eq (i) := sub_eq_zero.mp ((hbal i).trans (sub_self _))
  obtain ⟨hr,hx⟩ := dry_split k hk t hn hs eq ht
  exact ⟨_,hr,hx,by simpa using hp,fun _ => by simp [hk.symm]⟩

/-- Total lower weight of a route from a unit or an outlet. -/
inductive RouteCost : D ⊕ U → ℝ → Prop
  | outlet (d : D) : RouteCost (.inl d) 0
  | unit {a u c} (ha : G.tail a = .inr u) (h : RouteCost (G.head a) c) :
      RouteCost (.inr u) (w a + c)

variable {G w}

theorem route_iff_cost {v : D ⊕ U} : G.Route v ↔ ∃ c, G.RouteCost w v c := by
  constructor
  · intro h
    induction h with
    | outlet d => exact ⟨0,.outlet d⟩
    | unit ha _ ih =>
      obtain ⟨c,hc⟩ := ih
      exact ⟨_,.unit ha hc⟩
  · rintro ⟨c,hc⟩
    induction hc with
    | outlet d => exact .outlet d
    | unit ha _ ih => exact .unit ha ih

/-- A route of least weight exists despite possible zero-cost cycles.
The potential cancels along each route except at the starting vertex. -/
theorem Route.shortest [Fintype A] {v : D ⊕ U} (h : G.Route v)
    (δ : U → ℝ) (hd : ∀ a u, G.tail a = .inr u →
      δ u ≤ w a + (G.head a).elim (fun _ => 0) δ) :
    ∃ c, IsLeast {x | G.RouteCost w v x} c := by
  let d := fun z : D ⊕ U => z.elim (fun _ => 0) δ
  let e := fun a => max 0 (w a + d (G.head a) - (G.tail a).elim (fun _ => 0) δ)
  let C := AddSubmonoid.closure (Set.range e)
  have hwf : (C : Set ℝ).IsWF :=
    ((Set.finite_range e).isPWO.addSubmonoid_closure (by
      rintro _ ⟨a,rfl⟩
      exact le_max_left _ _)).isWF
  have mem {z c} (hc : G.RouteCost w z c) : c - d z ∈ C := by
    induction hc with
    | outlet z => simp [d]
    | @unit a u c ha _ ih =>
      have he : e a = w a + d (G.head a) - δ u := by
        simp only [e,ha,Sum.elim_inr]
        exact max_eq_right (sub_nonneg.mpr (hd a u ha))
      have he' : e a ∈ C := AddSubmonoid.subset_closure (Set.mem_range_self _)
      have eq : w a + c - d (.inr u) = e a + (c - d (G.head a)) := by
        rw [he,show d (.inr u) = δ u from rfl]
        ring
      rw [eq]
      exact C.add_mem he' ih
  let costs := {r | ∃ c, G.RouteCost w v c ∧ r = c - d v}
  have hsub : costs ⊆ C := by
    rintro _ ⟨c,hc,rfl⟩
    exact mem hc
  obtain ⟨c,hc⟩ := (route_iff_cost (w := w)).mp h
  have hn : costs.Nonempty := ⟨_,c,hc,rfl⟩
  have hm := hwf.mono hsub
  obtain ⟨x,hx,he⟩ := hm.min_mem hn
  refine ⟨x,hx,fun y hy => ?_⟩
  have le := hm.min_le hn (show y - d v ∈ costs from ⟨y,hy,rfl⟩)
  rw [he] at le
  exact (sub_le_sub_iff_right _).mp le

/-- On reachable units the potential can be taken to be the shortest
distance itself. On all others, shift the original potential up by a
common amount to cover arcs into the unreachable set. -/
theorem shortest_potentials [Fintype A] [Fintype U]
    (hw : ∀ t, G.WaterFlow t → 0 ≤ ∑ a, t a * w a) :
    ∃ d : U → ℝ, (∀ a u, G.tail a = .inr u →
      d u ≤ w a + (G.head a).elim (fun _ => 0) d) ∧
      ∀ u, G.Route (.inr u) → IsLeast {c | G.RouteCost w (.inr u) c} (d u) := by
  obtain ⟨δ,hd⟩ := G.water_potentials w hw
  have dist (u : U) : ∃ x, G.Route (.inr u) → IsLeast {c | G.RouteCost w (.inr u) c} x := by
    by_cases h : G.Route (.inr u)
    · obtain ⟨x,hx⟩ := h.shortest δ hd
      exact ⟨x,fun _ => hx⟩
    · exact ⟨δ u,fun hr => (h hr).elim⟩
  choose x hx using dist
  let M := ∑ u, |x u - δ u|
  let d := fun u => if G.Route (.inr u) then x u else δ u + M
  have best (u) (hr : G.Route (.inr u)) : IsLeast {c | G.RouteCost w (.inr u) c} (d u) := by
    rw [show d u = x u from ite_eq_left hr]
    exact hx u hr
  refine ⟨d,fun a u hu => ?_,best⟩
  by_cases hr : G.Route (G.head a)
  · have cost : G.RouteCost w (G.head a) ((G.head a).elim (fun _ => 0) d) := by
      cases he : G.head a with
      | inl q => exact .outlet q
      | inr v => exact (best v (he ▸ hr)).1
    exact (best u (.unit hu hr)).2 (RouteCost.unit hu cost)
  · have le : d u ≤ δ u + M := by
      unfold d
      split
      · have hM : |x u - δ u| ≤ M :=
          single_le_sum (f := fun i => |x i - δ i|) (fun _ _ => abs_nonneg _) (mem_univ u)
        linarith [(le_abs_self (x u - δ u)).trans hM]
      · exact le_rfl
    have hh := hd a u hu
    cases he : G.head a with
    | inl q => exact (hr (he.symm ▸ Route.outlet q)).elim
    | inr v =>
      rw [he] at hh hr
      rw [Sum.elim_inr,show d v = δ v + M from ite_eq_right hr,← add_assoc]
      exact le.trans (add_le_add hh le_rfl)

end Plant

namespace Master

variable {Q C S I J R : Type*} [AddCommGroup Q] [Module ℝ Q]
    [AddCommGroup C] [Module ℝ C] [Fintype S] [Fintype I] [Fintype J] [Fintype R]
    [DecidableEq S] (M : Master Q C S I J R) (F : Finset (Q × S))

/-- Dual contributions of lower and upper bounds at fixed net price. -/
def boxDual (p l h : J → ℝ) : Set ℝ :=
  {d | ∃ α β : J → ℝ, 0 ≤ α ∧ 0 ≤ β ∧ (∀ j, p j = α j - β j) ∧
    ∑ j, (l j * α j - h j * β j) = d}

theorem boxDual_max (p l h : J → ℝ) (hlh : l ≤ h) :
    IsGreatest (boxDual p l h) (boxValue p l h) := by
  constructor
  · let α := fun j => max (p j) 0
    let β := fun j => max (-p j) 0
    refine ⟨α,β,fun _ => le_max_right _ _,fun _ => le_max_right _ _,fun j => ?_,
      sum_congr rfl fun j _ => ?_⟩
    · exact (max_zero_sub_max_neg_zero_eq_self (p j)).symm
    · rcases le_total 0 (p j) with hp|hp
      · simp [α,β,max_eq_left hp,max_eq_right (neg_nonpos.mpr hp),
          min_eq_left (mul_le_mul_of_nonneg_right (hlh j) hp)]
      · simp [α,β,max_eq_right hp,max_eq_left (neg_nonneg.mpr hp),
          min_eq_right (mul_le_mul_of_nonpos_right (hlh j) hp)]
  · rintro _ ⟨α,β,hα,hβ,he,rfl⟩
    refine sum_le_sum fun j _ => ?_
    rw [he, mul_sub, mul_sub]
    exact le_min (sub_le_sub_left (mul_le_mul_of_nonneg_right (hlh j) (hβ j)) _)
      (sub_le_sub (mul_le_mul_of_nonneg_right (hlh j) (hα j)) le_rfl)

/-- The LP dual with explicit multipliers for every homogeneous circulation
row. The equalities below set the Lagrangian coefficient of each unrestricted
circulation coordinate to zero. The walk weights are nonnegative. -/
def dualValues (φ : I → ℝ) (σ : S → ℝ) : Set ℝ :=
  {d | 0 ≤ φ ∧ (∀ P ∈ F, σ P.2 ≤ M.price φ P.1) ∧
    (∃ m : R → ℝ, 0 ≤ m ∧ ∀ c, M.price φ (M.D c) = ∑ j, m j * M.T j c) ∧
    ∃ s ∈ boxDual σ M.a M.b, ∃ t ∈ boxDual (M.auxPrice φ) M.l M.h,
      s + t - ∑ i, φ i * M.r i = d}

variable {M F} {φ : I → ℝ} {σ η : S → ℝ} {u : ℝ} {walks : Set (Q × S)}

omit [DecidableEq S] in
private theorem dual_feasible {d : ℝ} (hd : d ∈ M.dualValues F φ σ) :
    0 ≤ φ ∧ (∀ P ∈ F, σ P.2 ≤ M.price φ P.1) ∧
    (∀ c, M.cone c → 0 ≤ M.price φ (M.D c)) ∧ d ≤ M.bound φ σ := by
  obtain ⟨hφ,hF,⟨m,hm,he⟩,s,hS,t,hT,rfl⟩ := hd
  refine ⟨hφ,hF,?_,?_⟩
  · intro c hh
    rw [he]
    exact sum_nonneg fun j _ => mul_nonneg (hm j) (hh j)
  · exact sub_le_sub (add_le_add ((boxDual_max σ _ _ M.hab).2 hS)
      ((boxDual_max (M.auxPrice φ) _ _ M.hlh).2 hT)) le_rfl

/-- Elimination of the circulation and bound multipliers is exact at
the restricted optimum. In particular *any* optimal dual solution gives
a price nonnegative on the whole circulation cone. -/
theorem prices_iff_dual (hu : IsGLB (M.values F) u) :
    M.Prices F u φ σ ↔ u ∈ M.dualValues F φ σ := by
  have hs := boxDual_max σ _ _ M.hab
  have ht := boxDual_max (M.auxPrice φ) _ _ M.hlh
  constructor
  · intro hp
    obtain ⟨m,hm,_,he⟩ := Minlp.finite_farkas M.T (fun _ => 0) ((M.price φ).comp M.D)
      (fun c hc => hp.circulation c (fun j => hc j rfl))
    exact ⟨hp.nonneg,hp.column,⟨m,hm,he⟩,_,hs.1,_,ht.1,hp.value⟩
  · intro hd
    obtain ⟨hφ,hF,hc,hb⟩ := dual_feasible hd
    exact ⟨hφ,hc,hF,le_antisymm (hu.2 (M.lower F hφ hc hF)) hb⟩

/-- The maximum over the ordinary LP dual is attained and equals the
finite restricted infimum, including when the circulation cone is unbounded. -/
theorem dual_max (hu : IsGLB (M.values F) u) :
    IsGreatest {d | ∃ φ σ, d ∈ M.dualValues F φ σ} u := by
  obtain ⟨φ,σ,hp⟩ := M.prices F hu
  refine ⟨⟨φ,σ,(prices_iff_dual hu).mp hp⟩,?_⟩
  rintro d ⟨φ',σ',hd⟩
  obtain ⟨hφ,hF,hc,hb⟩ := dual_feasible hd
  exact hb.trans (hu.2 (M.lower F hφ hc hF))

/-- The same attaining restricted solution minimizes the unrestricted
lift when the certified bounds dominate the source linking prices. -/
theorem dual_attainment (hu : IsLeast (M.values F) u) (hd : u ∈ M.dualValues F φ σ)
    (hF : ↑F ⊆ walks) (hη : ∀ P ∈ walks, η P.2 ≤ M.price φ P.1) (hσ : σ ≤ η) :
    IsLeast (M.lifted walks) (M.bound φ η) ∧ M.bound φ η = u := by
  have hp := (prices_iff_dual hu.isGLB).mpr hd
  have he := (hp.exact hu.isGLB hF hη hσ).2
  exact ⟨⟨he.symm ▸ (show u ∈ M.lifted walks from ⟨F,hF,hu.1⟩),hp.lifted_lower hη⟩,he⟩

end Master

namespace Plant

variable {A U S D K I J : Type*} [Fintype A] [Fintype U] [Fintype K]
    [Fintype S] [Nonempty S] [Fintype I] [Fintype J] (G : Plant A U S D K)
    (M : Master ((A → K → ℝ) × (S → ℝ)) (A → K → ℝ) S I J (ClosedIndex A U K))
    {F : Finset (((A → K → ℝ) × (S → ℝ)) × S)} {u : ℝ} {φ : I → ℝ} {σ : S → ℝ}

/-- The restricted-master result with shortest distances as terminal
prices and with an attained minimum when the pricing test succeeds. -/
theorem restricted_optimum (hT : M.T = G.closedRows) (hD : M.D = G.closedMap)
    (hF : ↑F ⊆ G.columns) (hu : IsLeast (M.values F) u) (hd : u ∈ M.dualValues F φ σ)
    (hb : G.DryBox)
    (hg : ∀ a, G.Cyclic a → ∀ k, k ≠ G.water → 0 ≤ G.coefficient (M.price φ) a k) :
    let w := G.lowerWeight (M.price φ) G.sourceUpper
    (∀ r, G.Closed r → 0 ≤ M.price φ (G.treated r, 0)) ∧
    (∀ t, G.WaterFlow t → 0 ≤ ∑ a, t a * w a) ∧
    ∃ δ : U → ℝ, (∀ v, G.Route (.inr v) → IsLeast {c | G.RouteCost w (.inr v) c} (δ v)) ∧
    ∀ n, let η := G.priceMin (M.price φ) δ n σ
         (∀ W q, G.Lift W q → ∑ s, W s * η s ≤ M.price φ (q,W)) ∧
         M.bound φ η ∈ lowerBounds (M.lifted G.columns) ∧
         (σ ≤ η → IsLeast (M.lifted G.columns) (M.bound φ η) ∧ M.bound φ η = u) := by
  intro w
  have hp := (Master.prices_iff_dual hu.isGLB).mpr hd
  have hc (r) (hr : G.Closed r) : 0 ≤ M.price φ (G.treated r, 0) := by
    have he : M.cone r := by rw [Master.cone,hT]; exact (G.closedRows_iff r).mpr hr
    have ht := hp.circulation r he
    rw [hD] at ht
    exact ht
  have hw := G.no_negative_cycle _ G.sourceUpper hc hb hg
  obtain ⟨δ,hδ,hmin⟩ := shortest_potentials hw
  refine ⟨hc,hw,δ,hmin,fun n => ?_⟩
  have hm := G.column_min (M.price φ) hδ n σ
  refine ⟨fun W q h => h.pricing _ _ hc ?_,hp.lifted_lower hm,
    Master.dual_attainment hu hd hF hm⟩
  exact fun s a y ha hy => hm ((y,Pi.single s 1),s) ⟨a,ha,hy,rfl⟩

end Plant

end Minlp.TreatmentPaths
