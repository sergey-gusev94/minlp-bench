module

public import Minlp.ReflectionWindow
public import Minlp.Walsh

@[expose] public section

/-!
# Subset zeta evaluation of a reflection window

Each pass adds the value without a bit to the value with that bit.
The invariant identifies the distinct source terms in every partial sum.
The initial table and each later stage use exactly the current window.
The final table attains the section minimum for arbitrary fixed pivots,
even before imposing the rank condition for lifting a cube optimum.
-/

noncomputable section
namespace Minlp.Reflection.Window
open Finset
open scoped Classical

section Zeta

variable {L V : Type*} [DecidableEq V]

/-- Collect the coefficients of terms with a given local support. -/
def buckets (D : Finset L) (a : L → ℤ) (scope : L → Finset V) (S : Finset V) :=
  ∑ m ∈ D with scope m = S, a m

/-- Passes are executed from the end of the list to the beginning. -/
def zeta (h : Finset V → ℤ) : List V → Finset V → ℤ
  | [], S => h S
  | i :: order, S =>
    let prev := zeta h order
    if i ∈ S then prev S + prev (S.erase i) else prev S

/-- At an intermediate mask, a term can omit any processed bit.
It must agree with the mask on all unprocessed bits. -/
theorem zeta_partial (D : Finset L) (a : L → ℤ) (scope : L → Finset V)
    (order : List V) (hn : order.Nodup) (S : Finset V) :
    zeta (buckets D a scope) order S =
      ∑ m ∈ D with scope m ⊆ S ∧ S ⊆ scope m ∪ order.toFinset, a m := by
  induction order generalizing S with
  | nil =>
    rw [zeta, buckets]
    simp only [List.toFinset_nil, union_empty, ← le_antisymm_iff]
  | cons i order ih =>
    obtain ⟨hi,hn⟩ := List.nodup_cons.mp hn
    have fresh : i ∉ order.toFinset := by simpa using hi
    rw [zeta, List.toFinset_cons]
    by_cases h : i ∈ S
    · rw [ite_eq_left h, ih hn, ih hn]
      conv_rhs => rw [← sum_filter_add_sum_filter_not _ (fun m => i ∈ scope m)]
      congr 1
      · refine sum_congr ?_ fun _ _ => rfl
        ext m
        simp only [mem_filter,subset_iff,mem_union,mem_insert]
        grind
      · refine sum_congr ?_ fun _ _ => rfl
        ext m
        simp only [mem_filter,subset_iff,mem_union,mem_insert,mem_erase]
        grind
    · rw [ite_eq_right h, ih hn]
      refine sum_congr ?_ fun _ _ => rfl
      ext m
      simp only [mem_filter,subset_iff,mem_union,mem_insert]
      grind

/-- The completed transform evaluates the multilinear polynomial on
every subset of the window. -/
theorem zeta_eval (D : Finset L) (a : L → ℤ) (scope : L → Finset V)
    (order : List V) (hn : order.Nodup) {S : Finset V} (hs : S ⊆ order.toFinset) :
    zeta (buckets D a scope) order S = ∑ m ∈ D with scope m ⊆ S, a m := by
  rw [zeta_partial D a scope order hn]
  exact sum_congr (by
    ext m
    simp [hs.trans (subset_union_right (s₁ := scope m))]) fun _ _ => rfl

/-- A pass updates exactly those masks containing its selected bit. -/
theorem pass_count {W : Finset V} {i : V} (hi : i ∈ W) :
    (W.powerset.filter (i ∈ ·)).card = 2 ^ (W.card - 1) := by
  rw [← card_erase_of_mem hi, ← card_powerset]
  refine card_bij (fun S _ => S.erase i) ?_ ?_ ?_
  · intro S hs
    exact mem_powerset.mpr (erase_subset_erase _ (mem_powerset.mp (mem_filter.mp hs).1))
  · intro S hs T ht he
    rw [← insert_erase (mem_filter.mp hs).2, ← insert_erase (mem_filter.mp ht).2, he]
  · intro T ht
    have hT := subset_erase.mp (mem_powerset.mp ht)
    exact ⟨insert i T,mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hi hT.1),
      mem_insert_self _ _⟩,erase_insert hT.2⟩

end Zeta

variable {ι : Type*} [Fintype ι] [LinearOrder ι]
variable (c : Finset ι →₀ ℤ) (P : Finset ι)

omit [Fintype ι] [LinearOrder ι] in
/-- Each intermediate addition stays within the budget for distinct
source terms. This applies also when a bucket holds several terms. -/
theorem zeta_bound {D : Finset (Finset ι)} (hd : D ⊆ c.support)
    {V : Type*} [DecidableEq V] (scope : Finset ι → Finset V) (order : List V)
    (hn : order.Nodup) (S : Finset V) :
    |zeta (buckets D c scope) order S| ≤ ∑ M ∈ c.support, |c M| := by
  rw [zeta_partial D c scope order hn]
  exact (abs_sum_le_sum_abs _ _).trans
    (sum_le_sum_of_subset_of_nonneg ((filter_subset _ _).trans hd) fun _ _ _ => abs_nonneg _)

/-- The final state and one recorded bit per preceding stage recover a
minimizer of any section, including a section with no free variables. -/
theorem section_minimum (s : BooleanDP.Key (state c P Pᶜ.card))
    (hs : ∀ z, final c P s ≤ final c P z) :
    let y := toCube P (recover c P (Pᶜ.card - bits c P) (BooleanDP.decode _ s))
    reduced c P y = final c P s ∧ IsLeast (Set.range (reduced c P)) (final c P s) := by
  intro y
  have he : reduced c P y = final c P s := (reduced_eq c P y).trans (attains c P s)
  refine ⟨he,⟨y, he⟩,?_⟩
  rintro _ ⟨z,rfl⟩
  obtain ⟨x,rfl⟩ := onto P z
  refine (hs (BooleanDP.encode _ x)).trans ?_
  rw [final,lookup,← all_charged]
  exact BooleanDP.value_le _ _ fun _ _ => rfl

/-- Keep only the free coordinates of a term in the current window. -/
def localScope (k : ℕ) (M : Finset ι) : Finset (Fin Pᶜ.card) :=
  (state c P k).filter fun j => ((Pᶜ.orderIsoOfFin rfl) j).val ∈ M

def mask (k : ℕ) (x : Word P) : Finset (Fin Pᶜ.card) :=
  (state c P k).filter fun j => x j = true

/-- A pass over the current window suffices when every term's coordinates
outside it have value one. This allows the arriving bit to be factored out. -/
private theorem window_zeta (k : ℕ) (D : Finset (Finset ι)) (hd : D ⊆ surviving c P)
    (x : Word P) (order : List (Fin Pᶜ.card)) (hn : order.Nodup)
    (ho : order.toFinset = state c P k)
    (outside : ∀ M ∈ D, ∀ i : ↥(Pᶜ : Finset ι), i.val ∈ M →
      (Pᶜ.orderIsoOfFin rfl).symm i ∉ state c P k → x ((Pᶜ.orderIsoOfFin rfl).symm i) = true) :
    zeta (buckets D c (localScope c P k)) order (mask c P k x) =
      ∑ M ∈ D, term c P M x := by
  have sub : mask c P k x ⊆ order.toFinset := ho.symm ▸ filter_subset _ _
  rw [zeta_eval D c _ order hn sub, sum_filter]
  refine sum_congr rfl fun M hM => ?_
  have he : localScope c P k M ⊆ mask c P k x ↔
      ∀ i ∈ M, lift P (toCube P x) i ≠ 0 := by
    constructor
    · intro hs i hi
      have hf : i ∈ Pᶜ := mem_compl.mpr (disjoint_left.mp (mem_filter.mp (hd hM)).2 hi)
      let j : ↥(Pᶜ : Finset ι) := ⟨i,hf⟩
      have hx : x ((Pᶜ.orderIsoOfFin rfl).symm j) = true := by
        by_cases h : (Pᶜ.orderIsoOfFin rfl).symm j ∈ state c P k
        · exact (mem_filter.mp (hs (mem_filter.mpr ⟨h,by simpa [j] using hi⟩))).2
        · exact outside M hM j hi h
      rw [lift,dite_eq_left hf]
      change toCube P x ((Pᶜ.orderIsoOfFin rfl).symm j) ≠ 0
      simp [toCube,hx]
    · intro ht j hj
      obtain ⟨hs, hm⟩ := mem_filter.mp hj
      let i := (Pᶜ.orderIsoOfFin rfl) j
      have hx := ht i.val hm
      rw [lift,dite_eq_left i.property] at hx
      change toCube P x ((Pᶜ.orderIsoOfFin rfl).symm ((Pᶜ.orderIsoOfFin rfl) j)) ≠ 0 at hx
      rw [OrderIso.symm_apply_apply] at hx
      refine mem_filter.mpr ⟨hs,?_⟩
      cases he : x j
      · simp [toCube,he] at hx
      · rfl
  simp only [term, he]

/-- The initial table includes all terms supported by the first window,
including the constant. -/
theorem initial_zeta (x : Word P) (order : List (Fin Pᶜ.card)) (hn : order.Nodup)
    (ho : order.toFinset = state c P (bits c P)) :
    let r := bits c P
    let D := (surviving c P).filter (Done P r)
    table c P r x = zeta (buckets D c (localScope c P r)) order (mask c P r x) := by
  dsimp only
  rw [initial]
  symm
  refine window_zeta c P _ _ (filter_subset _ _) x order hn ho ?_
  intro M hM i hi h
  exact (h (mem_filter.mpr ⟨mem_univ _,by omega,(mem_filter.mp hM).2 i hi⟩)).elim

/-- A later stage needs the preceding window alone for all terms whose
last bit is the new coordinate. A zero incoming bit incurs no cost. -/
theorem stage_zeta {k : ℕ} (hk : k < Pᶜ.card) (x : Word P)
    (order : List (Fin Pᶜ.card)) (hn : order.Nodup) (ho : order.toFinset = state c P k) :
    let D := (surviving c P).filter fun M => Done P (k+1) M ∧ ¬ Done P k M
    delta c P k x = if x ⟨k,hk⟩ then
      zeta (buckets D c (localScope c P k)) order (mask c P k x) else 0 := by
  dsimp only
  cases hx : x ⟨k,hk⟩ with
  | false => exact delta_zero c P hk x hx
  | true =>
    symm
    refine window_zeta c P _ _ (filter_subset _ _) x order hn ho ?_
    intro M hM i hi h
    obtain ⟨hm,hd,hf⟩ := mem_filter.mp hM
    unfold Done at hf
    push Not at hf
    obtain ⟨j,hj,hl⟩ := hf
    have hw : width P i.val j.val ≤ reach c P :=
      (le_sup (f := width P i.val) hj).trans
        ((le_sup (f := fun a => M.sup (width P a)) hi).trans (le_sup (f := span P) hm))
    rw [width_eq P i j] at hw
    have he : (Pᶜ.orderIsoOfFin rfl).symm i = ⟨k,hk⟩ := by
      apply Fin.ext
      refine le_antisymm (Nat.le_of_lt_succ (hd i hi)) ?_
      by_contra! hn
      apply h
      refine mem_filter.mpr ⟨mem_univ _,?_,hn⟩
      unfold bits
      omega
    rw [he]
    exact hx

/-- Number of additions over the initial transform and all later transforms.
For each bit a pass updates just the masks containing that bit. -/
theorem zeta_additions :
    (∑ k ∈ Icc (bits c P) Pᶜ.card, ∑ i ∈ state c P k,
      ((state c P k).powerset.filter (i ∈ ·)).card) =
    (Pᶜ.card - bits c P + 1) * (bits c P * 2 ^ (bits c P - 1)) := by
  have h (k) (hk : k ∈ Icc (bits c P) Pᶜ.card) :
      (∑ i ∈ state c P k, ((state c P k).powerset.filter (i ∈ ·)).card) =
        bits c P * 2 ^ (bits c P - 1) := by
    obtain ⟨hl,hu⟩ := mem_Icc.mp hk
    have he := states c P hl hu
    rw [BooleanDP.key_count] at he
    have hcard : (state c P k).card = bits c P := Nat.pow_right_injective (by decide : 2 ≤ 2) he
    rw [sum_congr rfl (fun _ hi => pass_count hi),sum_const,smul_eq_mul,hcard]
  have hn : bits c P ≤ Pᶜ.card := min_le_left _ _
  rw [sum_congr rfl h,sum_const,smul_eq_mul,Nat.card_Icc,show Pᶜ.card + 1 - bits c P =
    Pᶜ.card - bits c P + 1 by omega]

/-- The arithmetic bound counts the transform additions, at most two
additions and one comparison at each transition key, and a final scan.
The empty cube needs no such operations. -/
theorem arithmetic_bound :
    let r := bits c P
    let N := Pᶜ.card
    (∑ k ∈ Icc r N, ∑ i ∈ state c P k, ((state c P k).powerset.filter (i ∈ ·)).card) +
      3 * (∑ j ∈ range (N-r), Fintype.card (BooleanDP.Key (state c P (r + j + 1)))) +
      (Fintype.card (BooleanDP.Key (state c P N)) - 1) ≤
      4 * ((N-r+1) * (r * 2^r)) := by
  dsimp only
  rw [zeta_additions, trace_size, states c P (min_le_left _ _) le_rfl]
  by_cases he : Pᶜ.card = 0
  · simp [bits, he]
  have hp : 1 ≤ bits c P := by unfold bits; omega
  have h₁ := Nat.mul_le_mul_left (Pᶜ.card - bits c P + 1) (Nat.mul_le_mul_left (bits c P)
    (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le (bits c P) 1)))
  have h₂ := Nat.mul_le_mul_left (Pᶜ.card - bits c P + 1)
    (Nat.mul_le_mul_right (2 ^ bits c P) hp)
  rw [one_mul, Nat.succ_mul] at h₂
  have hf : 0 < (2 : ℕ) ^ bits c P := Nat.pow_pos (by decide)
  omega

omit [Fintype ι] in
/-- The subset scan only needs at most two to the degree bound times
the number of source terms. Cancellations may remove additional equations. -/
theorem walsh_scan (d : ℕ) (deg : ∀ M ∈ c.support, M.card ≤ d) :
    let masks := c.support.biUnion powerset
    (∀ S, coefficient d c S ≠ 0 → S ∈ masks) ∧
    masks.card ≤ (∑ M ∈ c.support, M.powerset.card) ∧
    (∑ M ∈ c.support, M.powerset.card) ≤ c.support.card * 2^d := by
  intro masks
  constructor
  · intro S hn
    by_contra h
    refine hn (sum_eq_zero fun M hm => ?_)
    exact ite_eq_right fun hs => h (mem_biUnion.mpr ⟨M,hm,mem_powerset.mpr hs⟩)
  · refine ⟨card_biUnion_le,?_⟩
    have le := sum_le_sum (s := c.support) (f := fun M => M.powerset.card)
      (g := fun _ => 2^d) fun M hM => (card_powerset M).le.trans
        (Nat.pow_le_pow_right (by decide) (deg M hM))
    simpa only [sum_const,smul_eq_mul] using le

omit [Fintype ι] in
/-- Partial Walsh sums need at most the source absolute budget multiplied
by the integer scale. For degree four the multiplier is sixteen. -/
theorem walsh_bound (d : ℕ) {D : Finset (Finset ι)} (hd : D ⊆ c.support) (S : Finset ι) :
    |∑ M ∈ D, if S ⊆ M then (-1)^S.card * (c M * 2^(d-M.card)) else 0| ≤
      (∑ M ∈ c.support, |c M|) * 2^d := by
  rw [sum_mul]
  have hn (M : Finset ι) : 0 ≤ |c M| * 2^d := mul_nonneg (abs_nonneg _) (by positivity)
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum ?_).trans
    (sum_le_sum_of_subset_of_nonneg hd fun M _ _ => hn M))
  intro M _
  split
  · simp only [abs_mul,abs_pow,abs_neg,abs_one,one_pow,one_mul,abs_of_pos (by decide : (0:ℤ) < 2)]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by decide) (Nat.sub_le ..)) (abs_nonneg _)
  · rw [abs_zero]
    exact hn M

end Minlp.Reflection.Window
