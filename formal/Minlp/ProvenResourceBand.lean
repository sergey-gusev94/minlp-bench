module

public import Minlp.PartitionPatternsEnum
public import Minlp.ResourceBand

@[expose] public section

/-!
# Recognition and carry extrema for dense resource bands

The quadratic identity is tested on the whole binary cube. At each positive
weight the first and last reachable digits suffice to bound all fee changes.
-/

namespace Minlp.ResourceBand

open Finset PatternEnumeration

section Recognition

variable {ι : Type*} [DecidableEq ι] (g : Row ι) (w p : ι → ℚ) (A : ℚ)

/-- Singleton and pair selections force all coefficients. The converse
uses the same marginal identity when adding one item at a time. -/
theorem square_iff :
    (∀ s, g.value s = (∑ i ∈ s, p i) + A * (∑ i ∈ s, w i) ^ 2) ↔
      (∀ i, p i = g.linear i - A * w i ^ 2) ∧
      (∀ i j, i ≠ j → g.q i j = 2 * A * w i * w j) := by
  have empty : g.value ∅ = 0 := by
    have he : (∅ : Finset ι).powersetCard 2 = ∅ := powersetCard_eq_empty.mpr (by simp)
    simp [Row.value, he]
  constructor
  · intro h
    have one (i : ι) : g.value {i} = g.linear i := by
      change g.value (insert i ∅) = _
      rw [Row.marginal g (by simp)]
      simp [empty, Row.conditioned]
    have lin (i : ι) := h {i}
    simp only [one, sum_singleton] at lin
    refine ⟨fun i => by linarith [lin i], ?_⟩
    intro i j hij
    have hi : i ∉ ({j} : Finset ι) := by simp [hij]
    have pair := h (insert i {j})
    rw [Row.marginal g hi, one, Row.conditioned, sum_singleton, sum_insert hi,
      sum_singleton, sum_insert hi, sum_singleton] at pair
    linarith only [pair, lin i, lin j]
  · rintro ⟨lin, pair⟩ s
    induction s using Finset.induction_on with
    | empty => simp [empty]
    | @insert i s hi ih =>
      have cross : ∑ j ∈ s, g.q i j = 2 * A * w i * ∑ j ∈ s, w j := by
        rw [mul_sum]
        exact sum_congr rfl fun j hj => pair i j (fun e => hi (e.symm ▸ hj))
      rw [Row.marginal g hi, ih, Row.conditioned, cross, sum_insert hi, sum_insert hi, lin]
      ring

omit [DecidableEq ι] in
private theorem negative_fees {T Z : Finset ι} (sub : T ⊆ Z) :
    ∑ i ∈ Z.filter (fun i => p i < 0), p i ≤ ∑ i ∈ T, p i := by
  calc
    _ ≤ ∑ i ∈ T.filter (fun i => p i < 0), p i := by
      apply sum_le_sum_of_subset_of_nonpos (filter_subset_filter _ sub)
      exact fun i hi _ => (mem_filter.mp hi).2.le
    _ ≤ _ := by
      apply sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
      exact fun i hi h => le_of_not_gt (fun hneg => h (mem_filter.mpr ⟨hi,hneg⟩))

/-- Zero-weight items can be optimized before grouping. Any further
constraints on their selection still have to be checked on the result. -/
theorem remove_zero {Z S T : Finset ι} (dis : Disjoint S Z) (sub : T ⊆ Z)
    (zero : ∀ i ∈ Z, w i = 0) :
    let best := Z.filter (fun i => p i < 0)
    (∑ i ∈ S ∪ best, w i) = ∑ i ∈ S ∪ T, w i ∧
    (∑ i ∈ S ∪ best, p i) ≤ ∑ i ∈ S ∪ T, p i := by
  have hbest : Disjoint S (Z.filter (fun i => p i < 0)) :=
    dis.mono_right (filter_subset _ _)
  have ht := dis.mono_right sub
  dsimp only
  rw [sum_union hbest, sum_union ht, sum_union hbest, sum_union ht]
  constructor
  · rw [sum_eq_zero (s := Z.filter (fun i => p i < 0))
      (fun i hi => zero i (mem_filter.mp hi).1), sum_eq_zero (s := T) (fun i hi => zero i (sub hi))]
  · exact add_le_add_right (negative_fees p sub) _

omit [DecidableEq ι] in
/-- Reattach the zero-weight items before testing the side rows. These
rows may couple the two parts of the selection arbitrarily. -/
theorem Model.optimal_with_zeros (M : Model) (Z : Finset ι)
    (rows : Model.Selection → Finset ι → Prop) {q : ℕ}
    (hq : MinAt M.F M.candidates.1 M.candidates.2 q)
    (passes : rows (M.canonical q) (Z.filter (fun i => p i < 0))) :
    let best := Z.filter (fun i => p i < 0)
    M.Feasible (M.canonical q) ∧ best ⊆ Z ∧ rows (M.canonical q) best ∧
    ∀ z U, M.Feasible z → U ⊆ Z → rows z U →
      M.objective (M.canonical q) + ∑ i ∈ best, p i ≤ M.objective z + ∑ i ∈ U, p i := by
  obtain ⟨feas,least⟩ := M.optimal hq
  exact ⟨feas, filter_subset _ _, passes, fun z _ hz sub _ =>
    add_le_add (least z hz) (negative_fees p sub)⟩

end Recognition

section Extrema

variable {m : ℕ → ℕ} {L H k c : ℕ}

private theorem quotient_interval (hc : 0 < c) (hb : c ≤ m k) :
    occurs m L H k c ↔
      ∃ t, L / place m k + 1 ≤ t ∧ t ≤ H / place m k ∧ t % (m k + 1) = c := by
  have hp := place_pos m k
  rw [occurs_iff hc hb]
  simp only [carry_iff hc]
  constructor
  · rintro ⟨q,hl,hu,t,eq,rem⟩
    refine ⟨t, ?_, ?_, rem⟩
    · rw [Nat.succ_le_iff, Nat.div_lt_iff_lt_mul hp, mul_comm, ← eq]
      omega
    · rw [Nat.le_div_iff_mul_le hp, mul_comm, ← eq]
      omega
  · rintro ⟨t,hl,hu,rem⟩
    rw [Nat.succ_le_iff, Nat.div_lt_iff_lt_mul hp, mul_comm] at hl
    rw [Nat.le_div_iff_mul_le hp, mul_comm] at hu
    exact ⟨place m k * t - 1, by omega, by omega, t, by omega, rem⟩

private theorem div_order {u v R : ℕ} (hR : 0 < R) :
    u ≤ v ↔ u / R < v / R ∨ u / R = v / R ∧ u % R ≤ v % R := by
  have hu := Nat.mod_add_div u R
  have hv := Nat.mod_add_div v R
  constructor
  · intro h
    rcases (Nat.div_le_div_right (c := R) h).lt_or_eq with less|eq
    · exact .inl less
    · rw [eq] at hu
      exact .inr ⟨eq, by omega⟩
  · rintro (less|⟨eq,rem⟩)
    · have step := Nat.mul_le_mul_left R less
      rw [Nat.mul_succ] at step
      have := Nat.mod_lt u hR
      omega
    · rw [eq] at hu
      omega

private theorem residue_blocks {u v R : ℕ} (hc : c < R) (huv : u ≤ v) :
    (∃ t, u ≤ t ∧ t ≤ v ∧ t % R = c) ↔
    if u / R = v / R then u % R ≤ c ∧ c ≤ v % R
    else u % R ≤ c ∨ u / R + 2 ≤ v / R ∨ c ≤ v % R := by
  have hR : 0 < R := by omega
  have order := (div_order hR).mp huv
  constructor
  · rintro ⟨t,h₁,h₂,hr⟩
    rw [div_order hR, hr] at h₁ h₂
    split <;> omega
  · have use_block (j : ℕ)
        (lo : u / R < j ∨ u / R = j ∧ u % R ≤ c)
        (hi : j < v / R ∨ j = v / R ∧ c ≤ v % R) :
        ∃ t, u ≤ t ∧ t ≤ v ∧ t % R = c := by
      refine ⟨c + R*j, ?_⟩
      rw [div_order hR, div_order (u := c + R*j) hR, Nat.add_mul_div_left _ _ hR,
        Nat.div_eq_of_lt hc, zero_add, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hc]
      exact ⟨lo, hi, rfl⟩
    split
    · intro h
      exact use_block (u/R) (by omega) (by omega)
    · rintro (h|h|h)
      · exact use_block (u/R) (by omega) (by omega)
      · exact use_block (u/R+1) (by omega) (by omega)
      · exact use_block (v/R) (by omega) (by omega)

/-- Return the least and greatest positive residues reached between
quotients u and v. The last case crosses a block boundary. -/
def endpoints (u v R : ℕ) : Option (ℕ × ℕ) :=
  if v < u then none
  else if u/R = v/R then
    if v%R = 0 then none else some (max (u%R) 1, v%R)
  else some ((if u/R + 2 ≤ v/R ∨ 1 ≤ v%R then 1 else max (u%R) 1), R - 1)

def Reached (m : ℕ → ℕ) (L H k c : ℕ) : Prop :=
  0 < c ∧ c ≤ m k ∧ occurs m L H k c

/-- The direct quotient and remainder formula includes the cases of an
empty interval and of the isolated zero residue. -/
theorem digit_extrema (m : ℕ → ℕ) (L H k : ℕ) (hm : 0 < m k) :
    match endpoints (L / place m k + 1) (H / place m k) (m k + 1) with
    | none => ∀ c, ¬ Reached m L H k c
    | some (l,h) => Reached m L H k l ∧ Reached m L H k h ∧
        ∀ c, Reached m L H k c → l ≤ c ∧ c ≤ h := by
  set u := L / place m k + 1
  set v := H / place m k
  set R := m k + 1
  have hR : 0 < R := by unfold R; omega
  have ru : u % R < R := Nat.mod_lt _ hR
  have rv : v % R < R := Nat.mod_lt _ hR
  have r : R = m k + 1 := rfl
  by_cases small : v < u
  · rw [endpoints, ite_eq_left small]
    rintro c ⟨hc,hb,h⟩
    obtain ⟨t,ht,ht',_⟩ := (quotient_interval hc hb).mp h
    exact small.not_ge (ht.trans ht')
  have ord := (div_order hR).mp (le_of_not_gt small)
  have reached (c : ℕ) : Reached m L H k c ↔ 0 < c ∧ c ≤ m k ∧
      (if u/R = v/R then u%R ≤ c ∧ c ≤ v%R
       else u%R ≤ c ∨ u/R + 2 ≤ v/R ∨ c ≤ v%R) := by
    refine and_congr_right fun hc => and_congr_right fun hb => ?_
    exact (quotient_interval hc hb).trans
      (residue_blocks (Nat.lt_succ_of_le hb) (le_of_not_gt small))
  rw [endpoints, ite_eq_right small]
  by_cases same : u/R = v/R
  · rw [ite_eq_left same]
    by_cases z : v%R = 0
    · rw [ite_eq_left z]
      intro c
      rw [reached, ite_eq_left same]
      omega
    · rw [ite_eq_right z]
      simp only [reached, ite_eq_left same]
      refine ⟨by omega, by omega, fun c hc => by omega⟩
  · rw [ite_eq_right same]
    simp only [reached, ite_eq_right same]
    split <;> exact ⟨by omega, by omega, fun c hc => by omega⟩

/-- Sorted fees transfer the extrema of the digits to the extrema of the
changes. Both endpoint changes are realized by actual edges. -/
theorem Model.change_extrema (M : Model) (L H k : ℕ) (hk : k < M.n) (hm : 0 < M.m k) :
    match endpoints (L / place M.m k + 1) (H / place M.m k) (M.m k + 1) with
    | none => ∀ q, L ≤ q → q < H → ¬ Carry M.m q k
    | some (l,h) => Reached M.m L H k l ∧ Reached M.m L H k h ∧
        ∀ c, Reached M.m L H k c →
          change M.m M.f k l ≤ change M.m M.f k c ∧
          change M.m M.f k c ≤ change M.m M.f k h := by
  have spec := digit_extrema M.m L H k hm
  split at spec
  · intro q lo hi carry
    have pos : 0 < digit M.m (q+1) k := by rw [carry.step]; omega
    have bd := digit_bound M.m (q+1) k
    exact spec _ ⟨pos, bd, (occurs_iff pos bd).mpr ⟨q,lo,hi,carry,rfl⟩⟩
  · refine ⟨spec.1, spec.2.1, ?_⟩
    intro c hc
    obtain ⟨lo,hi⟩ := spec.2.2 c hc
    exact ⟨change_mono lo, change_mono hi⟩
  where
    change_mono {i j : ℕ} (h : i ≤ j) :
        change M.m M.f k i ≤ change M.m M.f k j :=
      sub_le_sub (M.sorted k hk (Nat.sub_le_sub_right h 1)) le_rfl

namespace Model

variable (M : Model)

/-- At most two fee changes per group, calculated directly from the
quotient interval. -/
def groupExtrema (L H k : ℕ) : Finset ℚ :=
  match endpoints (L / place M.m k + 1) (H / place M.m k) (M.m k + 1) with
  | none => ∅
  | some (l,h) => {change M.m M.f k l, change M.m M.f k h}

def extrema (L H : ℕ) : Finset ℚ := (range M.n).biUnion (M.groupExtrema L H)

theorem extrema_card (L H : ℕ) : (M.extrema L H).card ≤ 2 * M.n := by
  rw [mul_comm, ← card_range M.n]
  apply card_biUnion_le_card_mul
  intro k _
  unfold groupExtrema
  split
  · simp
  · exact (card_insert_le _ _).trans_eq (by rw [card_singleton])

private theorem mem_change {d : ℚ} :
    d ∈ M.changes L H ↔ ∃ k < M.n, ∃ c, Reached M.m L H k c ∧ change M.m M.f k c = d := by
  simp only [changes, mem_biUnion, mem_range, mem_image, mem_filter, mem_Icc,
    Reached, and_assoc, Nat.one_le_iff_ne_zero, Nat.pos_iff_ne_zero]

private theorem extrema_spec (L H : ℕ) (hm : ∀ k < M.n, 0 < M.m k) :
    M.extrema L H ⊆ M.changes L H ∧
    ∀ d ∈ M.changes L H, ∃ x ∈ M.extrema L H, ∃ y ∈ M.extrema L H, x ≤ d ∧ d ≤ y := by
  constructor
  · intro d hd
    obtain ⟨k,hk,hd⟩ := mem_biUnion.mp hd
    have hk' := mem_range.mp hk
    have spec := M.change_extrema L H k hk' (hm k hk')
    refine (M.mem_change).mpr ⟨k,hk',?_⟩
    unfold groupExtrema at hd
    split at spec <;> rename_i he <;> rw [he] at hd
    · exact (notMem_empty _ hd).elim
    · rcases mem_insert.mp hd with h|h
      · exact ⟨_, spec.1, h.symm⟩
      · exact ⟨_, spec.2.1, (mem_singleton.mp h).symm⟩
  · intro d hd
    obtain ⟨k,hk,c,hc,rfl⟩ := M.mem_change.mp hd
    have spec := M.change_extrema L H k hk (hm k hk)
    have mem {x : ℚ} (h : x ∈ M.groupExtrema L H k) : x ∈ M.extrema L H :=
      mem_biUnion.mpr ⟨k,mem_range.mpr hk,h⟩
    unfold groupExtrema at mem
    split at spec <;> rename_i he <;> rw [he] at mem
    · obtain ⟨q,lo,hi,carry,_⟩ := (occurs_iff hc.1 hc.2.1).mp hc.2.2
      exact (spec q lo hi carry).elim
    · exact ⟨_, mem (mem_insert_self ..), _, mem (mem_insert_of_mem (mem_singleton_self _)),
        spec.2.2 c hc⟩

/-- Replacing all attained fee changes by the two endpoints of each
nonempty group leaves the computed window unchanged, including ties. -/
theorem shrink_extrema (L H : ℕ) (hm : ∀ k < M.n, 0 < M.m k) :
    M.shrink L H =
      let s := M.extrema L H
      if h : s.Nonempty then
        (leftEnd L H (2*M.coeff) M.coeff (s.max' h),
         rightEnd L H (2*M.coeff) M.coeff (s.min' h))
      else (L,H) := by
  obtain ⟨sub,bracket⟩ := M.extrema_spec L H hm
  unfold shrink
  dsimp only
  by_cases ne : (M.changes L H).Nonempty
  · obtain ⟨x,hx,_,_,lo,_⟩ := bracket _ (min'_mem _ ne)
    obtain ⟨_,_,y,hy,_,hi⟩ := bracket _ (max'_mem _ ne)
    have hs : (M.extrema L H).Nonempty := ⟨x,hx⟩
    have low : (M.changes L H).min' ne = (M.extrema L H).min' hs :=
      le_antisymm (min'_le _ _ (sub (min'_mem _ hs))) ((min'_le _ _ hx).trans lo)
    have high : (M.changes L H).max' ne = (M.extrema L H).max' hs :=
      le_antisymm (hi.trans (le_max' _ _ hy)) (le_max' _ _ (sub (max'_mem _ hs)))
    rw [dite_eq_left ne, dite_eq_left hs, low, high]
  · have empty : ¬ (M.extrema L H).Nonempty := fun h => ne (h.mono sub)
    rw [dite_eq_right ne, dite_eq_right empty]

end Model
end Extrema
end Minlp.ResourceBand
