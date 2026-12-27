module

public import Minlp.TreatmentMasterCycles
public import Minlp.TreatmentSearch

@[expose] public section

/-!
# A restricted master for a treatment plant

The homogeneous rows below impose exactly the closed circulation model.
The circulation has zero supply. Every walk contributes one unit of its
source's supply to the objective and side rows.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.TreatmentPaths.Plant

variable {A U S D K I J : Type*} [Fintype A] (G : Plant A U S D K)

/-- Nonnegativity, exclusion of boundary arcs, the two signs of each
unit balance and the two sides of each inlet box. -/
abbrev ClosedIndex (A U K : Type*) :=
  A × K ⊕ A × K ⊕ U × K ⊕ U × K ⊕ U × A × K ⊕ U × A × K

def coord (a : A) (k : K) : (A → K → ℝ) →ₗ[ℝ] ℝ :=
  { toFun := fun r => r a k, map_add' := by intros; rfl, map_smul' := by intros; rfl }

def net (u : U) (k : K) : (A → K → ℝ) →ₗ[ℝ] ℝ :=
  (∑ a ∈ G.outgoing u, coord a k) -
    ∑ a ∈ G.incoming u, G.keep a k • coord a k

def external (a : A) : Prop :=
  (∃ s, G.tail a = .inl s) ∨ (∃ d, G.head a = .inl d)

def closedRows : ClosedIndex A U K → (A → K → ℝ) →ₗ[ℝ] ℝ :=
  Sum.elim (fun x => coord x.1 x.2) <|
  Sum.elim (fun x => if G.external x.1 then -coord x.1 x.2 else 0) <|
  Sum.elim (fun x => G.net x.1 x.2) <|
  Sum.elim (fun x => -G.net x.1 x.2) <|
  Sum.elim (fun ⟨u,a,k⟩ => if a ∈ G.outgoing u then
      coord a k - G.lower u k • coord a G.water else 0)
    (fun ⟨u,a,k⟩ => if a ∈ G.outgoing u then
      (G.upper u k).elim 0 (fun b => b • coord a G.water - coord a k) else 0)

omit [Fintype A] in
private lemma coord_eval (a : A) (k : K) (r : A → K → ℝ) : coord a k r = r a k := rfl

private lemma net_eval (u : U) (k : K) (r : A → K → ℝ) :
    G.net u k r = (∑ a ∈ G.outgoing u, r a k) - G.inlet (G.treated r) u k := by
  simp [net, inlet, treated, LinearMap.sum_apply, coord_eval]

theorem closedRows_iff (r : A → K → ℝ) :
    (∀ j, 0 ≤ G.closedRows j r) ↔ G.Closed r := by
  constructor
  · intro h
    have hn : 0 ≤ r := fun a k => h (.inl (a,k))
    have hz (a) (he : G.external a) : r a = 0 := by
      funext k
      apply le_antisymm _ (hn a k)
      simpa [closedRows, he, coord_eval] using h (.inr (.inl (a,k)))
    refine ⟨hn,fun a s ha => hz a (.inl ⟨s,ha⟩),fun a d ha => hz a (.inr ⟨d,ha⟩),
      fun u k => ?_,fun u a ha k => ?_⟩
    · have e : G.net u k r = 0 :=
        le_antisymm (neg_nonneg.mp (h (.inr (.inr (.inr (.inl (u,k)))))))
          (h (.inr (.inr (.inl (u,k)))))
      exact sub_eq_zero.mp ((G.net_eval u k r).symm.trans e)
    · constructor
      · simpa [closedRows, ha, coord_eval] using h (.inr (.inr (.inr (.inr (.inl (u,a,k))))))
      · intro b he
        simpa [closedRows, ha, he, coord_eval] using
          h (.inr (.inr (.inr (.inr (.inr (u,a,k))))))
  · intro h j
    rcases j with ⟨a,k⟩ | ⟨a,k⟩ | ⟨u,k⟩ | ⟨u,k⟩ | ⟨u,a,k⟩ | ⟨u,a,k⟩
    · exact h.nonneg a k
    · by_cases he : G.external a
      · have hz : r a = 0 := by
          rcases he with ⟨s,hs⟩|⟨d,hd⟩
          · exact h.source _ _ hs
          · exact h.discharge _ _ hd
        simp [closedRows, he, coord_eval, hz]
      · simp [closedRows, he]
    · simp [closedRows, net_eval, h.balance]
    · simp [closedRows, net_eval, h.balance]
    · by_cases ha : a ∈ G.outgoing u
      · simpa [closedRows, ha, coord_eval] using (h.box u a ha k).1
      · simp [closedRows, ha]
    · by_cases ha : a ∈ G.outgoing u
      · cases hb : G.upper u k with
        | none => simp [closedRows, ha, hb]
        | some b => simpa [closedRows, ha, hb, coord_eval] using (h.box u a ha k).2 _ hb
      · simp [closedRows, ha]

def closedMap : (A → K → ℝ) →ₗ[ℝ] (A → K → ℝ) × (S → ℝ) where
  toFun r := (G.treated r, 0)
  map_add' r s := by ext a k <;> simp [treated, mul_add]
  map_smul' x r := by ext a k <;> simp [treated, mul_left_comm]

def columns : Set (((A → K → ℝ) × (S → ℝ)) × S) :=
  {P | ∃ a, G.tail a = .inl P.2 ∧ G.History a (G.c P.2) P.1.1 ∧ P.1.2 = Pi.single P.2 1}

variable [Fintype U] [Fintype K] [Fintype S] [Nonempty S]

omit [Fintype U] in
theorem column_min (p : ((A → K → ℝ) × (S → ℝ)) →ₗ[ℝ] ℝ)
    {δ : U → ℝ} (hd : ∀ a u, G.tail a = .inr u →
      δ u ≤ G.lowerWeight p G.sourceUpper a + (G.head a).elim (fun _ => 0) δ)
    (n : ℕ) (fallback : S → ℝ) :
    ∀ P ∈ G.columns, G.priceMin p δ n fallback P.2 ≤ p P.1 := by
  rintro ⟨⟨q,W⟩,s⟩ ⟨a,ha,hy,ht⟩
  change W = Pi.single s 1 at ht
  subst W
  have hw : ∀ a u γ, G.tail a = .inr u → 0 ≤ γ → γ ≤ G.sourceUpper → γ G.water = 1 →
      G.lowerWeight p G.sourceUpper a ≤ p (Pi.single a (fun k => G.keep a k * γ k), 0) :=
    fun a _ γ _ => G.lowerWeight_le p G.sourceUpper a γ
  obtain ⟨z,hz,hle⟩ := hy.cover hw hd (G.c_nonneg s) (G.le_sourceUpper s)
    (G.c_water s) (Pi.single s 1) n
  exact (G.priceMin_le p δ n fallback s _ (mem_biUnion.mpr ⟨a,
    mem_filter.mpr ⟨by simp [first, ha], hy.route⟩,mem_image.mpr ⟨z, hz, rfl⟩⟩)).trans hle

variable [Fintype I] [Fintype J]
  (M : Master ((A → K → ℝ) × (S → ℝ)) (A → K → ℝ) S I J (ClosedIndex A U K))
  {F : Finset (((A → K → ℝ) × (S → ℝ)) × S)} {u : ℝ} {φ : I → ℝ} {σ : S → ℝ}

/-- Combine the restricted dual, the cycle test and finite pricing.
`Master.prices` supplies optimal multipliers from the finite optimum.
The sign test is required only for the chosen optimal multipliers. -/
theorem restricted_master (hT : M.T = G.closedRows) (hD : M.D = G.closedMap)
    (hF : ↑F ⊆ G.columns) (hu : IsGLB (M.values F) u) (hp : M.Prices F u φ σ)
    (hb : G.DryBox)
    (hg : ∀ a, G.Cyclic a → ∀ k, k ≠ G.water → 0 ≤ G.coefficient (M.price φ) a k) :
    ∃ δ : U → ℝ, (∀ a v, G.tail a = .inr v →
      δ v ≤ G.lowerWeight (M.price φ) G.sourceUpper a + (G.head a).elim (fun _ => 0) δ) ∧
    ∀ n, let η := G.priceMin (M.price φ) δ n σ
         (∀ W q, G.Lift W q → ∑ s, W s * η s ≤ M.price φ (q,W)) ∧
         M.bound φ η ∈ lowerBounds (M.lifted G.columns) ∧
         (σ ≤ η → IsGLB (M.lifted G.columns) u ∧ M.bound φ η = u) := by
  have hc (r) (hr : G.Closed r) : 0 ≤ M.price φ (G.treated r, 0) := by
    have e : M.cone r := by rw [Master.cone, hT]; exact (G.closedRows_iff r).mpr hr
    have t := hp.circulation r e
    rw [hD] at t
    exact t
  obtain ⟨δ,hd⟩ := G.lowerWeight_potentials _ G.sourceUpper hc hb hg
  refine ⟨δ,hd,fun n => ?_⟩
  have hm := G.column_min (M.price φ) hd n σ
  refine ⟨fun W q h => h.pricing _ _ hc ?_,hp.lifted_lower hm,hp.exact hu hF hm⟩
  exact fun s a y ha hy => hm ((y,Pi.single s 1),s) ⟨a,ha,hy,rfl⟩


/-- Equal columns may be identified, even when the two representations
give them different tags. Add their coefficients along each fiber. -/
private lemma regroup {X Y V : Type*} [AddCommGroup V] [Module ℝ V] (E : Finset X)
    (z : X → ℝ) (f : X → V) (g : Y → V) (good : Y → Prop)
    (h : ∀ x ∈ E, ∃ y, good y ∧ g y = f x) (hz : ∀ x ∈ E, 0 ≤ z x) :
    ∃ (F : Finset Y) (w : Y → ℝ), (∀ y ∈ F, good y) ∧ (∀ y ∈ F, 0 ≤ w y) ∧
      ∑ y ∈ F, w y • g y = ∑ x ∈ E, z x • f x := by
  choose k hk he using (fun x : E => h x.val x.property)
  let w (y) := ∑ x ∈ E.attach with k x = y, z x.val
  refine ⟨E.attach.image k, w, ?_,fun y _ => sum_nonneg (fun x _ => hz x.val x.property), ?_⟩
  · intro y hy
    obtain ⟨x,_,rfl⟩ := mem_image.mp hy
    exact hk x
  · rw [← E.sum_attach (fun x => z x • f x)]
    apply sum_image'
    intro x hx
    unfold w
    rw [sum_smul]
    refine sum_congr rfl fun y hy => ?_
    rw [← (mem_filter.mp hy).2, he]

omit [Fintype A] [Fintype U] [Fintype S] [Fintype K] [Nonempty S] in
private lemma untreated {a : A} {γ : K → ℝ} {q : A → K → ℝ} (h : G.History a γ q) :
    ∃ r, G.treated r = q := by
  have one (b : A) (v : K → ℝ) :
      G.treated (Pi.single b v) = Pi.single b (fun k => G.keep b k * v k) := by
    funext i k
    by_cases hi : i = b <;> simp [treated, hi]
  induction h with
  | exit a γ d ha => exact ⟨_,one a γ⟩
  | @next a b γ y u ha hb hy ih =>
    obtain ⟨r,hr⟩ := ih
    refine ⟨Pi.single a γ + r, ?_⟩
    rw [← hr, ← one]
    funext i k
    simp [treated, mul_add]

omit [Fintype U] [Fintype S] [Fintype K] [Nonempty S] in
/-- Equality of the physical lift and the walk-column representation.
The former keeps pre-treatment inventory and source-arc tags. The latter
only keeps observable columns and the identity of their source. -/
theorem lift_iff_columns (q : A → K → ℝ) (W : S → ℝ) :
    G.Lift W q ↔ ∃ (F : Finset (((A → K → ℝ) × (S → ℝ)) × S)) (z : (((A → K → ℝ) × (S → ℝ)) × S) → ℝ)
      (r : A → K → ℝ),
      ↑F ⊆ G.columns ∧ (∀ P ∈ F, 0 ≤ z P) ∧ G.Closed r ∧
      (∑ P ∈ F, z P • P.1) + (G.treated r, (0 : S → ℝ)) = (q,W) := by
  let read := fun y : (A → K → ℝ) × (A → ℝ) => (G.treated y.1,G.origin y.2)
  constructor
  · rintro ⟨r,E,w,hr,he,hw,hq,hs⟩
    have h (x) (hx : x ∈ E) : ∃ P ∈ G.columns, P.1 = read x := by
      obtain ⟨s,a,ha,hy,ht⟩ := he x hx
      refine ⟨(read x,s),⟨a,ha,hy,?_⟩,rfl⟩
      exact (congrArg G.origin ht).trans (origin_single ha)
    obtain ⟨F,z,hF,hz,hSum⟩ := regroup E w read Prod.fst (· ∈ G.columns) h hw
    refine ⟨F,z,r,fun _ => hF _,hz,hr,?_⟩
    rw [hSum,add_comm]
    apply Prod.ext
    · simpa only [read, Prod.fst_add, Prod.fst_sum, Prod.smul_fst] using hq.symm
    · simpa only [read, Prod.snd_add, Prod.snd_sum, Prod.smul_snd, zero_add] using hs.symm
  · rintro ⟨F,z,r,hF,hz,hr,hval⟩
    let tag := fun y : (A → K → ℝ) × (A → ℝ) => ∃ s a, G.tail a = .inl s ∧
      G.History a (G.c s) (G.treated y.1) ∧ y.2 = Pi.single a 1
    have h (P) (hP : P ∈ F) : ∃ x, tag x ∧ read x = P.1 := by
      obtain ⟨a,ha,hy,ht⟩ := hF hP
      obtain ⟨v,hv⟩ := G.untreated hy
      refine ⟨(v,Pi.single a 1),⟨P.2,a,ha,?_,rfl⟩,Prod.ext hv ((origin_single ha).trans ht.symm)⟩
      exact hv.symm ▸ hy
    obtain ⟨E,w,he,hw,hSum⟩ := regroup F z Prod.fst read tag h hz
    rw [← hSum, add_comm] at hval
    refine ⟨r,E,w,hr,he,hw,?_,?_⟩
    · simpa only [read, Prod.fst_add, Prod.fst_sum, Prod.smul_fst] using congrArg Prod.fst hval.symm
    · simpa only [read, Prod.snd_add, Prod.snd_sum, Prod.smul_snd, zero_add] using
        congrArg Prod.snd hval.symm

omit [Fintype A] [Fintype U] [Fintype S] [Fintype I] [Fintype J] [Fintype K] [Nonempty S] in
private lemma supply_eq (hD : M.D = G.closedMap) (hF : ↑F ⊆ G.columns)
    (z : (((A → K → ℝ) × (S → ℝ)) × S) → ℝ) (r : A → K → ℝ) :
    (M.readout F z r).2 = Master.supplied F z := by
  funext s
  simp only [Master.readout, hD, closedMap, LinearMap.coe_mk, AddHom.coe_mk,
    Prod.snd_add, Prod.snd_sum, Prod.smul_snd, add_zero, Finset.sum_apply,
    Pi.smul_apply, smul_eq_mul, Master.supplied, sum_filter]
  refine sum_congr rfl fun P hP => ?_
  obtain ⟨a,ha,hy,he⟩ := hF hP
  rw [he]
  simp [Pi.single_apply, eq_comm]

omit [Fintype U] [Fintype S] [Fintype I] [Fintype K] [Nonempty S] in
/-- The objective values of the full column master are exactly the
physical lift with the supply and auxiliary boxes and linear side rows. -/
theorem lifted_iff (hT : M.T = G.closedRows) (hD : M.D = G.closedMap) :
    u ∈ M.lifted G.columns ↔
      ∃ (q : A → K → ℝ) (W : S → ℝ) (y : J → ℝ),
        G.Lift W q ∧ M.a ≤ W ∧ W ≤ M.b ∧ M.l ≤ y ∧ y ≤ M.h ∧
        (∀ i, M.A i (q,W) + ∑ j, y j * M.B i j ≤ M.r i) ∧
        M.w (q,W) + ∑ j, y j * M.v j = u := by
  constructor
  · rintro ⟨F,hF,z,r,W,y,hz,hr,ha,hb,hl,hh,hrow,hw,hobj⟩
    have he : M.readout F z r = ((M.readout F z r).1, W) :=
      Prod.ext rfl ((G.supply_eq M hD hF z r).trans hw)
    refine ⟨(M.readout F z r).1,W,y,?_,ha,hb,hl,hh,?_,?_⟩
    · exact (G.lift_iff_columns (M.readout F z r).1 W).mpr
        ⟨F,z,r,hF,hz,(G.closedRows_iff r).mp (by rwa [← hT]),by
          unfold Master.readout at he ⊢
          rw [hD] at he ⊢
          exact he⟩
    · exact fun i => by rw [← he]; exact hrow i
    · rw [← he]
      exact hobj
  · rintro ⟨q,W,y,hlift,ha,hb,hl,hh,hrow,hobj⟩
    obtain ⟨F,z,r,hF,hz,hr,he⟩ := (G.lift_iff_columns q W).mp hlift
    have eq : M.readout F z r = (q,W) := by rw [Master.readout,hD]; exact he
    refine ⟨F,hF,z,r,W,y,hz,?_,ha,hb,hl,hh,?_,?_,?_⟩
    · rw [Master.cone,hT]
      exact (G.closedRows_iff r).mpr hr
    · rw [eq]
      exact hrow
    · rw [← G.supply_eq M hD hF z r, eq]
    · rw [eq]
      exact hobj

end Minlp.TreatmentPaths.Plant
