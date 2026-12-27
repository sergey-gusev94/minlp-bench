module

public import Minlp.TreatmentModel

@[expose] public section

/-!
# Exact projection with point inlet boxes

A finite mixture of physical histories and closed circulations obeys
the source equations and the total balance of every channel at each
unit. Point inlet and outlet rows then recover the original equations,
also at zero throughput. Both directions preserve the same supplies,
arc flows and masses, so extra side rows on these coordinates and
independent continuous auxiliary variables are unchanged.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.TreatmentPaths.Plant

variable {A U S D K : Type*} [Fintype A] {G : Plant A U S D K}
  {a : A} {γ : K → ℝ} {q r : A → K → ℝ} {W : S → ℝ}

omit [Fintype A] in
private theorem keep_pos (G : Plant A U S D K) (a : A) (k : K) :
    0 ≤ G.keep a k := by
  cases he : G.tail a <;> simp [keep, he, G.lo]

omit [Fintype A] in
private theorem History.nonneg (h : G.History a γ q) (hc : 0 ≤ γ) : 0 ≤ q := by
  induction h with
  | exit a γ _ _ =>
    exact Pi.single_nonneg.mpr fun k => mul_nonneg (keep_pos G a k) (hc k)
  | @next a b γ y u ha hb hy ih =>
    have ht : 0 ≤ fun k => G.keep a k * γ k :=
      fun k => mul_nonneg (keep_pos G a k) (hc k)
    exact add_nonneg (Pi.single_nonneg.mpr ht) (ih ht)

omit [Fintype A] in
private theorem History.at_source (h : G.History a γ q) {b : A} {s : S}
    (hb : G.tail b = .inl s) :
    q b = if b = a then γ else 0 := by
  induction h with
  | exit a γ _ _ =>
    by_cases he : b = a
    · subst b
      simp [keep, hb]
    · simp [he]
  | @next a d γ y u ha hd hy ih =>
    have e : b ≠ d := by intro he; subst d; simp [hb] at hd
    by_cases he : b = a
    · subst b
      simp [keep, hb, ih, e]
    · simp [he, ih, e]

omit [Fintype A] in
private theorem sum_single (J : Finset A) (b : A) (m : K → ℝ) (k : K) :
    (∑ a ∈ J, (Pi.single b m : A → K → ℝ) a k) = if b ∈ J then m k else 0 := by
  simp [Pi.single_apply, ite_apply]

/-- Every walk balances each unit. The correction term is the input
to its first arc when the walk is a suffix beginning at a unit. -/
theorem History.total (h : G.History a γ q) (u : U) (k : K) :
    (∑ b ∈ G.outgoing u, q b k) =
      (if G.tail a = .inr u then G.keep a k * γ k else 0) +
      G.α u k * G.inlet q u k := by
  induction h with
  | exit a γ d hd =>
    simp only [inlet, sum_single]
    simp [incoming, outgoing, hd]
  | @next a b γ y v ha hb hy ih =>
    simp only [inlet, Pi.add_apply, sum_add_distrib, sum_single, ih]
    by_cases he : v = u
    · subst v
      simp [incoming, outgoing, ha, hb, keep]
      ring
    · simp [incoming, outgoing, ha, hb, he]

/-- All homogeneous flow and mass equations common to lifted points,
before imposing the unit boxes. -/
structure Totals (G : Plant A U S D K) (W : S → ℝ) (q : A → K → ℝ) : Prop where
  nonneg : 0 ≤ q
  supply : ∀ s, (∑ a ∈ G.first s, q a G.water) = W s
  source : ∀ a s, G.tail a = .inl s → ∀ k, q a k = q a G.water * G.c s k
  total : ∀ u k, (∑ b ∈ G.outgoing u, q b k) = G.α u k * G.inlet q u k

theorem Closed.totals (h : G.Closed r) : G.Totals 0 (G.treated r) where
  nonneg a k := mul_nonneg (keep_pos G a k) (h.nonneg a k)
  supply s := sum_eq_zero fun a ha => by
    simp [treated, h.source a s (mem_filter.mp ha).2]
  source a s ha k := by simp [treated, h.source a s ha]
  total u k := by
    rw [← h.balance, mul_sum]
    exact sum_congr rfl fun b hb => by simp [treated, keep, (mem_filter.mp hb).2]

theorem History.totals {s : S} (h : G.History a (G.c s) q) (ha : G.tail a = .inl s) :
    G.Totals (G.origin (Pi.single a 1)) q where
  nonneg := h.nonneg (G.c_nonneg s)
  supply t := by
    refine sum_congr rfl fun b hb => ?_
    rw [h.at_source (s := t) (mem_filter.mp hb).2]
    simp [Pi.single_apply, ite_apply, G.c_water]
  source b t hb k := by
    rw [h.at_source hb]
    by_cases he : b = a
    · subst b
      rw [ha] at hb
      cases hb
      simp [G.c_water]
    · simp [he]
  total u k := by simpa [ha] using h.total u k

private theorem Totals.add_smul {V : S → ℝ}
    (h : G.Totals W q) (g : G.Totals V r) (z : ℝ) (hz : 0 ≤ z) :
    G.Totals (W + z • V) (q + z • r) where
  nonneg := add_nonneg h.nonneg (smul_nonneg hz g.nonneg)
  supply s := by
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, ← mul_sum,
      h.supply, g.supply]
  source a s ha k := by
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, h.source a s ha k, g.source a s ha k]
    ring
  total u k := by
    simp only [inlet, Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, ← mul_sum,
      h.total, g.total]
    ring

/-- The lifting preserves total balances on the whole network. -/
theorem Lift.totals (h : G.Lift W q) : G.Totals W q := by
  obtain ⟨r,F,w,hr,hF,hw,rfl,rfl⟩ := h
  induction F using Finset.induction_on with
  | empty => simpa using hr.totals
  | @insert y F hy ih =>
    have he : G.Totals (G.origin y.2) (G.treated y.1) := by
      obtain ⟨s,a,ha,hist,ht⟩ := hF y (mem_insert_self _ _)
      rw [ht]
      exact hist.totals ha
    have hx := (ih (fun x hx => hF x (mem_insert_of_mem hx))
      (fun x hx => hw x (mem_insert_of_mem hx))).add_smul he (w y) (hw y (mem_insert_self _ _))
    rw [sum_insert hy, sum_insert hy, add_comm (w y • G.origin y.2),
      add_comm (w y • G.treated y.1), ← add_assoc]
    exact hx


section Closed

variable [Fintype U]

/-- Summing the balances over all units leaves no treatment loss.
Both boundary sums vanish, including on arcs directly joining the
sources and outlets. -/
theorem Closed.lossless (h : G.Closed r) : G.treated r = r := by
  funext a k
  have ho : ∑ u, ∑ b ∈ G.outgoing u, r b k = ∑ b, r b k := by
    simp only [outgoing, sum_filter]
    rw [sum_comm]
    refine sum_congr rfl fun b _ => ?_
    cases he : G.tail b with
    | inl s => simp [h.source b s he]
    | inr u => simp
  have hi : ∑ u, G.inlet (G.treated r) u k = ∑ b, G.treated r b k := by
    simp only [inlet, incoming, sum_filter]
    rw [sum_comm]
    refine sum_congr rfl fun b _ => ?_
    cases he : G.head b with
    | inl d => simp [treated, h.discharge b d he]
    | inr u => simp
  have he : ∑ b, G.treated r b k = ∑ b, r b k := by
    rw [← hi, ← ho]
    exact sum_congr rfl fun u _ => (h.balance u k).symm
  have le (b : A) : G.treated r b k ≤ r b k := by
    refine mul_le_of_le_one_left (h.nonneg b k) ?_
    cases e : G.tail b <;> simp [keep, e, G.hi]
  exact (sum_eq_sum_iff_of_le (fun b _ => le b)).mp he a (mem_univ _)

/-- Positive mass in the closed component only passes through units
with unit retention for this contaminant. -/
theorem Closed.unit_retention (h : G.Closed r) {k : K} (hp : 0 < r a k) :
    G.keep a k = 1 := by
  have e := congrFun (congrFun h.lossless a) k
  exact mul_right_cancel₀ hp.ne' (e.trans (one_mul _).symm)

/-- Each channel is itself a nonnegative circulation. -/
theorem Closed.component_balance (h : G.Closed r) (u : U) (k : K) :
    ∑ a ∈ G.outgoing u, r a k = G.inlet r u k := by
  rw [h.balance, h.lossless]

end Closed

/-- An arc carrying a contaminant without water must lack a finite
upper concentration row for that channel. -/
theorem Closed.dry_arc (h : G.Closed r) {u : U} (ha : a ∈ G.outgoing u)
    {k : K} (hp : 0 < r a k) (hw : r a G.water = 0) : G.upper u k = none := by
  cases he : G.upper u k with
  | none => rfl
  | some b =>
    have hb := (h.box u a ha k).2 b he
    rw [hw, mul_zero] at hb
    exact (hp.not_ge hb).elim

/-- No supply can be injected at a source without a complete outlet path. -/
theorem Lift.zero_of_no_history (h : G.Lift W q) (s : S)
    (hn : ∀ a, G.tail a = .inl s → ∀ y, ¬G.History a (G.c s) y) : W s = 0 := by
  obtain ⟨r,F,w,_,hF,_,_,hs⟩ := h
  rw [hs, Finset.sum_apply]
  refine sum_eq_zero fun x hx => ?_
  obtain ⟨t,a,ha,hy,ht⟩ := hF x hx
  have he : s ≠ t := by intro e; subst t; exact hn a ha _ hy
  simp [ht, origin_single ha, he]

/-- Inlet and outgoing-arc boxes, imposed on the aggregate. -/
structure Boxes (G : Plant A U S D K) (q : A → K → ℝ) : Prop where
  inlet : ∀ u, G.Box u (G.inlet q u)
  outlet : ∀ u a, a ∈ G.outgoing u → ∀ k,
    G.α u k * G.lower u k * q a G.water ≤ q a k ∧
    ∀ b, G.upper u k = some b → q a k ≤ G.α u k * b * q a G.water

theorem Lift.rows (h : G.Lift W q) (hb : G.Boxes q) : G.Rows W q :=
  ⟨h.totals.nonneg, h.totals.supply, h.totals.source,
    fun u => by simpa [G.conserve] using h.totals.total u G.water, hb.inlet⟩

/-- The mass variables satisfy the concentration equations at point boxes. -/
theorem Boxes.concentration (hb : G.Boxes q)
    (hp : ∀ u k, G.upper u k = some (G.lower u k)) :
    G.Concentration q G.lower := by
  intro u k
  obtain ⟨lo, hi⟩ := hb.inlet u k
  refine ⟨le_antisymm (hi _ (hp u k)) lo, fun a ha => ?_⟩
  obtain ⟨lo, hi⟩ := hb.outlet u a ha k
  exact le_antisymm (hi _ (hp u k)) lo

variable [Fintype K]

/-- Exact projection for point inlet boxes in the concentration form. -/
theorem point_concentration_iff (hp : ∀ u k, G.upper u k = some (G.lower u k)) :
    G.Lift W q ∧ G.Boxes q ↔ G.Rows W q ∧ G.Concentration q G.lower := by
  constructor
  · rintro ⟨hl, hb⟩
    exact ⟨hl.rows hb, hb.concentration hp⟩
  · rintro ⟨hr, hc⟩
    obtain ⟨x, hx⟩ := hr.split_of_concentration hc
    exact ⟨hx.decomposition hr, hr.box, fun _ _ ha k => hx.outlet hr ha k⟩

omit [Fintype K] in
/-- A split-fraction source permits a normalized split even at zero
supply. The same fractions reproduce every mass channel. -/
theorem Rows.source_fractions (h : G.Rows W q) (s : S) (hs : (G.first s).Nonempty) :
    ∃ y : G.first s → ℝ, 0 ≤ y ∧ ∑ a, y a = 1 ∧
      ∀ (a : G.first s) k, q a k = y a * (W s * G.c s k) := by
  have : Nonempty ↥(G.first s) := hs.to_subtype
  obtain ⟨y,hy,he,hq⟩ :=
    recover_split (fun a : G.first s => q a G.water) (W s)
      (fun a => h.nonneg a G.water) ((sum_coe_sort _ _).trans (h.supply s))
  refine ⟨y,hy,he,fun a k => ?_⟩
  rw [h.source a s (mem_filter.mp a.property).2 k, hq a, mul_assoc]

/-- Exact projection in the split-fraction form. The set S₀ designates
the sources that use explicit split variables. -/
theorem point_fraction_iff (S₀ : Set S)
    (hp : ∀ u k, G.upper u k = some (G.lower u k))
    (hu : ∀ u, (G.outgoing u).Nonempty) (hs : ∀ s ∈ S₀, (G.first s).Nonempty) :
    G.Lift W q ∧ G.Boxes q ↔
      G.Rows W q ∧ (∃ x, G.Split q x ∧ ∀ u, ∑ a ∈ G.outgoing u, x u a = 1) ∧
      ∀ s ∈ S₀, ∃ y : G.first s → ℝ, 0 ≤ y ∧ ∑ a, y a = 1 ∧
        ∀ (a : G.first s) k, q a k = y a * (W s * G.c s k) := by
  constructor
  · intro h
    obtain ⟨hr,hc⟩ := (point_concentration_iff hp).mp h
    obtain ⟨x,hx⟩ := hr.split_of_concentration hc
    exact ⟨hr, ⟨x, hx, fun u => hx.total u (hu u)⟩,
      fun s h₀ => hr.source_fractions s (hs s h₀)⟩
  · rintro ⟨hr,⟨x,hx,_⟩,_⟩
    exact ⟨hx.decomposition hr, hr.box, fun _ _ ha k => hx.outlet hr ha k⟩

omit [Fintype K] in
/-- A nonnegative circulation supported where channel k has full
retention and no upper bound can carry that contaminant at zero water
flow. In particular one may take the unit circulation on a cycle.
Normalized fractions are required at every unit with outgoing arcs. -/
theorem dry_split (k : K) (hk : k ≠ G.water) (t : A → ℝ) (hn : 0 ≤ t)
    (hs : ∀ a s, G.tail a = .inl s → t a = 0)
    (hb : ∀ u, ∑ a ∈ G.outgoing u, t a = ∑ a ∈ G.incoming u, t a)
    (ha : ∀ u a, a ∈ G.outgoing u → 0 < t a →
      G.α u k = 1 ∧ G.upper u k = none) :
    let m := fun a => (Pi.single k (t a) : K → ℝ)
    G.Rows 0 m ∧ ∃ x, G.Split m x := by
  let m := fun a => (Pi.single k (t a) : K → ℝ)
  let T (u : U) := ∑ a ∈ G.incoming u, t a
  have dry (a : A) : m a G.water = 0 := by simp [m, Ne.symm hk]
  have hit (u : U) : G.inlet m u k = T u := by simp [inlet, m, T]
  have miss (u : U) (i : K) (e : i ≠ k) : G.inlet m u i = 0 := by simp [inlet, m, e]
  have he (u : U) : G.inlet m u G.water = 0 := miss u _ (Ne.symm hk)
  change G.Rows 0 m ∧ ∃ x, G.Split m x
  constructor
  · refine ⟨fun a => Pi.single_nonneg.mpr (hn a), fun s => ?_, fun a s h i => ?_,
      fun u => ?_, fun u i => ?_⟩
    · simp [dry]
    · simp [m, hs a s h]
    · simp [dry, he]
    · rw [he]
      by_cases e : i = k
      · subst i
        rw [hit, ← show ∑ a ∈ G.outgoing u, t a = T u from hb u]
        refine ⟨by simpa using (sum_nonneg (s := G.outgoing u) (f := t)
          (fun a _ => (hn a : 0 ≤ t a))), fun b hu => ?_⟩
        rw [mul_zero]
        apply sum_nonpos
        intro a h
        exact not_lt.mp fun hp => by simp [(ha u a h hp).2] at hu
      · simp [miss u i e]
  · have localSplit (u : U) : ∃ z : A → ℝ, (∀ a ∈ G.outgoing u, 0 ≤ z a) ∧
        ((G.outgoing u).Nonempty → ∑ a ∈ G.outgoing u, z a = 1) ∧
        ∀ a ∈ G.outgoing u, t a = z a * T u := by
      by_cases hu : (G.outgoing u).Nonempty
      · have : Nonempty ↥(G.outgoing u) := hu.to_subtype
        obtain ⟨y,hy,he',ht⟩ := recover_split (fun a : G.outgoing u => t a) (T u)
          (fun a => hn a) ((sum_coe_sort _ _).trans (hb u))
        let z (a : A) := if e : a ∈ G.outgoing u then y ⟨a,e⟩ else 0
        refine ⟨z, fun a h => ?_, fun _ => ?_, fun a h => ?_⟩
        · simpa [z,h] using hy ⟨a,h⟩
        · rw [← sum_coe_sort]
          simpa [z] using he'
        · simpa [z,h] using ht ⟨a,h⟩
      · exact ⟨0,fun _ _ => le_rfl,fun h => (hu h).elim,fun a h => (hu ⟨a,h⟩).elim⟩
    choose z hz he' ht using localSplit
    refine ⟨z,hz,he',fun u a h i => ?_⟩
    by_cases e : i = k
    · subst i
      rw [hit, mul_left_comm, ← ht u a h]
      rcases (hn a : 0 ≤ t a).eq_or_lt with h₀ | hp
      · simp [m, ← h₀]
      · simp [m, (ha u a h hp).1]
    · simp [miss u i e, m, e]

end Minlp.TreatmentPaths.Plant
