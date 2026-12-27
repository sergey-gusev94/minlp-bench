module

public import Minlp.TreatmentModel

@[expose] public section

/-!
# Finite pricing of treatment histories

Enumerate completed walks and unfinished prefixes up to any given
depth. For an unfinished prefix retain the price already paid plus a
lower bound from a feasible potential. Branches with no outlet route
may be discarded. This also handles a source with no completed walks.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.TreatmentPaths.Plant

variable {A U S D K : Type*} (G : Plant A U S D K)

/-- A finite route to any outlet, with no requirement on the split fractions. -/
inductive Route : D ⊕ U → Prop
  | outlet (d : D) : Route (.inl d)
  | unit {a u} (ha : G.tail a = .inr u) (h : Route (G.head a)) : Route (.inr u)

theorem History.route {G : Plant A U S D K} {a : A} {γ : K → ℝ} {y : A → K → ℝ}
    (h : G.History a γ y) : G.Route (G.head a) := by
  induction h with
  | exit a γ d hd => rw [hd]; exact .outlet d
  | next u ha hb _ ih => rw [ha]; exact .unit hb ih

def after (a : A) (γ : K → ℝ) (k : K) := G.keep a k * γ k

variable (p : ((A → K → ℝ) × (S → ℝ)) →ₗ[ℝ] ℝ) (δ : U → ℝ)

/-- Price a single traversal, adding any supply charge on the first arc. -/
def charge (a : A) (γ : K → ℝ) (v : S → ℝ) :=
  p (Pi.single a (G.after a γ), v)

/-- The distinct lower estimates for continuations. A depth of zero uses
the terminal potential immediately. -/
def frontier [Fintype A] : ℕ → D ⊕ U → (K → ℝ) → Finset ℝ
  | 0, h, _ => {h.elim (fun _ => 0) δ}
  | _+1, .inl _, _ => {0}
  | n+1, .inr u, γ =>
    ((G.outgoing u).filter fun a => G.Route (G.head a)).biUnion fun a =>
      (frontier n (G.head a) (G.after a γ)).image fun z => G.charge p a γ 0 + z

/-- The first arc and supply are priced exactly, followed by up to
`n` unit steps. -/
def prices [Fintype A] (n : ℕ) (s : S) :=
  ((G.first s).filter fun a => G.Route (G.head a)).biUnion fun a =>
    (G.frontier p δ n (G.head a) (G.after a (G.c s))).image fun z =>
      G.charge p a (G.c s) (Pi.single s 1) + z

variable {G p δ} {Γ : K → ℝ} {weight : A → ℝ}
  (hw : ∀ a u γ, G.tail a = .inr u → 0 ≤ γ → γ ≤ Γ → γ G.water = 1 →
    weight a ≤ p (Pi.single a (fun k => G.keep a k * γ k), 0))
  (hd : ∀ a u, G.tail a = .inr u →
    δ u ≤ weight a + (G.head a).elim (fun _ => 0) δ)

private theorem in_box {γ : K → ℝ} (a : A) (hn : 0 ≤ γ) (hg : γ ≤ Γ)
    (he : γ G.water = 1) :
    0 ≤ G.after a γ ∧ G.after a γ ≤ Γ ∧ G.after a γ G.water = 1 := by
  have hl (k) : 0 ≤ G.keep a k := by cases ha : G.tail a <;> simp [keep, ha, G.lo]
  have hu (k) : G.keep a k ≤ 1 := by cases ha : G.tail a <;> simp [keep, ha, G.hi]
  refine ⟨fun k => mul_nonneg (hl k) (hn k), fun k => ?_, ?_⟩
  · exact (mul_le_of_le_one_left (hn k) (hu k)).trans (hg k)
  · cases ha : G.tail a <;> simp [after, keep, ha, G.conserve, he]

private theorem price_add (a : A) (γ : K → ℝ) (y : A → K → ℝ) (v : S → ℝ) :
    p (Pi.single a (G.after a γ) + y, v) = G.charge p a γ v + p (y, 0) := by
  rw [charge, ← map_add]
  simp

include hw hd

/-- A potential lower-bounds the cost of a continuation starting at a unit. -/
theorem History.potential {a : A} {u : U} {γ : K → ℝ} {y : A → K → ℝ}
    (h : G.History a γ y) (ha : G.tail a = .inr u)
    (hn : 0 ≤ γ) (hg : γ ≤ Γ) (he : γ G.water = 1) : δ u ≤ p (y, 0) := by
  induction h generalizing u with
  | exit a γ d he' =>
    have ht := hd a u ha
    rw [he', Sum.elim_inl, add_zero] at ht
    exact ht.trans (hw a u γ ha hn hg he)
  | @next a b γ y v he' hb _ ih =>
    have ht := hd a u ha
    rw [he', Sum.elim_inr] at ht
    obtain ⟨hn',hg',he''⟩ := in_box a hn hg he
    rw [show (fun k => G.keep a k * γ k) = G.after a γ from rfl, price_add]
    exact ht.trans (add_le_add (hw a u γ ha hn hg he) (ih hb hn' hg' he''))

variable [Fintype A]

/-- Every complete walk has a lower estimate in the finite frontier. -/
theorem History.cover {a : A} {γ : K → ℝ} {y : A → K → ℝ}
    (h : G.History a γ y) (hn : 0 ≤ γ) (hg : γ ≤ Γ) (he : γ G.water = 1)
    (v : S → ℝ) (n : ℕ) :
    ∃ z ∈ G.frontier p δ n (G.head a) (G.after a γ), G.charge p a γ v + z ≤ p (y,v) := by
  induction h generalizing n v with
  | exit a γ d he' =>
    refine ⟨0, ?_, ?_⟩
    · cases n <;> simp [frontier, he']
    · rw [add_zero]; exact le_rfl
  | @next a b γ y u ha hb hy ih =>
    obtain ⟨hn',hg',he'⟩ := in_box a hn hg he
    rw [ha, show (fun k => G.keep a k * γ k) = G.after a γ from rfl, price_add]
    cases n with
    | zero =>
      exact ⟨δ u, by simp [frontier],
        add_le_add le_rfl (hy.potential hw hd hb hn' hg' he')⟩
    | succ n =>
      obtain ⟨z,hz,hc⟩ := ih hn' hg' he' 0 n
      refine ⟨_, ?_, add_le_add le_rfl hc⟩
      rw [frontier]
      exact mem_biUnion.mpr ⟨b, mem_filter.mpr ⟨by simp [outgoing, hb], hy.route⟩,
        mem_image.mpr ⟨z, hz, rfl⟩⟩

/-- A lower bound on the finite prices certifies the projected cut.
An empty price set places no restriction on the corresponding bound. -/
theorem Lift.prefix_pricing [Fintype S] (h : G.Lift W q) (n : ℕ) (η : S → ℝ)
    (hg : ∀ s, G.c s ≤ Γ) (hc : ∀ r, G.Closed r → 0 ≤ p (G.treated r, 0))
    (hη : ∀ s z, z ∈ G.prices p δ n s → η s ≤ z) :
    ∑ s, W s * η s ≤ p (q, W) := by
  apply h.pricing p η hc
  intro s a y ha hy
  obtain ⟨z,hz,hle⟩ := hy.cover hw hd (G.c_nonneg s) (hg s) (G.c_water s) (Pi.single s 1) n
  exact (hη s _ (mem_biUnion.mpr ⟨a, mem_filter.mpr ⟨by simp [first, ha], hy.route⟩,
    mem_image.mpr ⟨z, hz, rfl⟩⟩)).trans hle

omit hw hd

/-- No outlet route implies zero supply, even for a source with outgoing arcs. -/
theorem Lift.no_route {s : S} (h : G.Lift W q)
    (he : ∀ a, G.tail a = .inl s → ¬ G.Route (G.head a)) : W s = 0 := by
  obtain ⟨_,F,w,_,hf,_,_,hs⟩ := h
  rw [hs, Finset.sum_apply]
  refine sum_eq_zero fun y hy => ?_
  obtain ⟨t,a,ha,hh,ht⟩ := hf y hy
  have hst : s ≠ t := by
    rintro rfl
    exact he a ha hh.route
  rw [ht, origin_single ha]
  simp [hst]

variable (G p δ)

/-- A source with no walks may take any fallback price, for example its
linking price in the restricted master. -/
def priceMin (n : ℕ) (fallback : S → ℝ) (s : S) : ℝ :=
  if h : (G.prices p δ n s).Nonempty then (G.prices p δ n s).min' h else fallback s

theorem priceMin_le (n : ℕ) (fallback : S → ℝ) (s : S) (z : ℝ)
    (hz : z ∈ G.prices p δ n s) : G.priceMin p δ n fallback s ≤ z := by
  rw [priceMin, dite_eq_left (show (G.prices p δ n s).Nonempty from ⟨z, hz⟩)]
  exact min'_le _ _ hz

section Composition
omit [Fintype A]
variable [Fintype S] [Nonempty S]

/-- Tight coordinatewise upper bounds on the source compositions. -/
def sourceUpper (k : K) : ℝ := univ.sup' univ_nonempty fun s => G.c s k

theorem le_sourceUpper (s : S) : G.c s ≤ G.sourceUpper :=
  fun _ => le_sup' (fun t => G.c t _) (mem_univ s)

theorem sourceUpper_nonneg : 0 ≤ G.sourceUpper := by
  obtain ⟨s⟩ := ‹Nonempty S›
  exact (G.c_nonneg s).trans (G.le_sourceUpper s)

theorem sourceUpper_water : G.sourceUpper G.water = 1 := by
  simp [sourceUpper, G.c_water]

end Composition

end Minlp.TreatmentPaths.Plant
