module

public import Minlp.ReachableCurvature
public import Mathlib.LinearAlgebra.Dual.Lemmas

@[expose] public section

/-!
# Counting affine sign patterns

The reachable recourse test keeps only strict signs. The activation cover
also keeps equality faces. In either enumeration a prefix with more than
one continuation occurs on the inserted hyperplane. Restricting to its
kernel after translation reduces the dimension by one.
-/

open Set Module
noncomputable section
namespace Minlp.Arrangement

variable {I E : Type*} [AddCommGroup E] [Module ℝ E]

private def bound (c m d : ℕ) := ∑ j ∈ Finset.range (d + 1), c^j * m.choose j

private theorem bound_succ (c m d : ℕ) :
    bound c (m+1) (d+1) = bound c m (d+1) + c * bound c m d := by
  unfold bound
  rw [Finset.sum_range_succ', Finset.sum_range_succ' (fun j => c^j * m.choose j),
    Finset.mul_sum]
  simp only [Nat.choose_succ_succ, Nat.choose_zero_right, mul_add, Finset.sum_add_distrib,
    pow_succ', mul_assoc]
  simp only [Nat.succ_eq_add_one]
  omega

private theorem bound_mono (c m d : ℕ) : bound c m d ≤ bound c (m+1) d :=
  Finset.sum_le_sum fun j _ => Nat.mul_le_mul_left _ (Nat.choose_le_choose j (Nat.le_succ _))

private theorem cmp_lt {x : ℝ} : compare x 0 = .lt ↔ x < 0 := by
  rw [LinearOrder.compare_eq_compareOfLessAndEq, compareOfLessAndEq]
  split_ifs <;> simp_all

private theorem cmp_gt {x : ℝ} : compare x 0 = .gt ↔ 0 < x := by
  rw [LinearOrder.compare_eq_compareOfLessAndEq, compareOfLessAndEq]
  split_ifs <;> simp_all <;> grind

private theorem cmp_eq {x : ℝ} : compare x 0 = .eq ↔ x = 0 := by
  rw [LinearOrder.compare_eq_compareOfLessAndEq, compareOfLessAndEq]
  split_ifs <;> simp_all; grind

private theorem mix_sign {x y α β : ℝ} {o : Ordering}
    (hx : compare x 0 = o) (hy : compare y 0 = o)
    (ha : 0 ≤ α) (hb : 0 ≤ β) (hab : α + β = 1) : compare (α * x + β * y) 0 = o := by
  cases o with
  | lt =>
    exact cmp_lt.mpr
      (convex_Iio (0 : ℝ) (cmp_lt.mp hx) (cmp_lt.mp hy) ha hb hab)
  | gt =>
    exact cmp_gt.mpr
      (convex_Ioi (0 : ℝ) (cmp_gt.mp hx) (cmp_gt.mp hy) ha hb hab)
  | eq => simp only [cmp_eq] at hx hy ⊢
          simp [hx, hy]

private theorem cut {x y : ℝ} (h : compare x 0 ≠ compare y 0) :
    ∃ α β : ℝ, 0 ≤ α ∧ 0 ≤ β ∧ α + β = 1 ∧ α * x + β * y = 0 := by
  change 0 ∈ segment ℝ x y
  rw [segment_eq_uIcc, mem_uIcc]
  by_contra! hn
  rcases lt_trichotomy x 0 with hx | hx | hx
  · exact h ((cmp_lt.mpr hx).trans (cmp_lt.mpr (hn.1 hx.le)).symm)
  · subst x; grind
  · exact h ((cmp_gt.mpr hx).trans (cmp_gt.mpr (lt_of_not_ge fun h => (hn.2 h).not_ge hx.le)).symm)

private def Realizes (a : I → Dual ℝ E) (b : I → ℝ) (s : Finset I) (ties : Bool)
    (p : I → Ordering) (x : E) :=
  (∀ j ∈ s, compare (a j x + b j) 0 = p j ∧ (ties = true ∨ p j ≠ .eq)) ∧
  ∀ j ∉ s, p j = .eq

variable [DecidableEq I]

private def drop (i : I) (p : I → Ordering) := Function.update p i .eq

private theorem same (i : I) {p q : I → Ordering} (h : drop i p = drop i q)
    (h' : p i = q i) : p = q := by
  funext j
  by_cases hj : j = i
  · exact hj ▸ h'
  simpa [drop, hj] using congrFun h j

private theorem forget {a : I → Dual ℝ E} {b : I → ℝ} {s : Finset I} {ties : Bool}
    {i : I} {p : I → Ordering} {x : E} (hi : i ∉ s)
    (hp : Realizes a b (insert i s) ties p x) : Realizes a b s ties (drop i p) x := by
  constructor
  · intro j hj
    have h : j ≠ i := fun h => hi (h ▸ hj)
    simpa [drop, h] using hp.1 j (Finset.mem_insert_of_mem hj)
  intro j hj
  by_cases h : j = i
  · simp [drop, h]
  simpa [drop, h] using hp.2 j (by simp [h, hj])

private theorem split_at_zero {a : I → Dual ℝ E} {b : I → ℝ} {s : Finset I} {ties : Bool}
    {i : I} {p q : I → Ordering} {x y : E} (hi : i ∉ s)
    (hp : Realizes a b (insert i s) ties p x) (hq : Realizes a b (insert i s) ties q y)
    (hd : drop i p = drop i q) (hne : p ≠ q) :
    a i ≠ 0 ∧ ∃ z, a i z + b i = 0 ∧ Realizes a b s ties (drop i p) z := by
  have diff : compare (a i x + b i) 0 ≠ compare (a i y + b i) 0 := by
    rw [(hp.1 i (by simp)).1, (hq.1 i (by simp)).1]
    exact fun h => hne (same i hd h)
  obtain ⟨α,β,ha,hb,hab,hz⟩ := cut diff
  have mix (j : I) : a j (α • x + β • y) + b j = α * (a j x + b j) + β * (a j y + b j) := by
    rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
    linear_combination -b j * hab
  have hx := forget hi hp
  have hy := forget hi hq
  rw [← hd] at hy
  refine ⟨fun h => by simp [h] at diff, α • x + β • y, (mix i).trans hz, ?_, hx.2⟩
  intro j hj
  rw [mix]
  exact ⟨mix_sign (hx.1 j hj).1 (hy.1 j hj).1 ha hb hab, (hx.1 j hj).2⟩

open scoped Classical

private def branching (P : Finset (I → Ordering)) (i : I) :=
  (P.image (drop i)).filter fun q => 1 < (P.filter fun p => drop i p = q).card

private def extra (ties : Bool) : ℕ := if ties then 2 else 1

private theorem step_count (P : Finset (I → Ordering)) (i : I) (ties : Bool)
    (h : ∀ p ∈ P, ties = true ∨ p i ≠ .eq) :
    P.card ≤ (P.image (drop i)).card + extra ties * (branching P i).card := by
  let Q := P.image (drop i)
  let fiber := fun q => P.filter fun p => drop i p = q
  let allowed : Finset Ordering := if ties then {.lt,.eq,.gt} else {.lt,.gt}
  have size (q) : (fiber q).card ≤ 1 + extra ties := by
    rw [show 1 + extra ties = allowed.card by cases ties <;> decide]
    apply Finset.card_le_card_of_injOn (fun p => p i)
    · intro p hp
      have hm := h p (Finset.mem_filter.mp hp).1
      cases ties <;> cases e : p i <;> simp_all [allowed]
    · intro p hp p' hp' eq
      exact same i ((Finset.mem_filter.mp hp).2.trans (Finset.mem_filter.mp hp').2.symm) eq
  calc
    P.card = ∑ q ∈ Q, (fiber q).card :=
      Finset.card_eq_sum_card_fiberwise (f := drop i) (fun p hp => Finset.mem_image_of_mem _ hp)
    _ ≤ ∑ q ∈ Q, (1 + if 1 < (fiber q).card then extra ties else 0) := by
        apply Finset.sum_le_sum
        intro q _
        split
        · exact size q
        · omega
    _ = _ := by
        rw [Finset.sum_add_distrib, ← Finset.sum_filter]
        simp [Q, fiber, branching, mul_comm]

private theorem count (s : Finset I) (ties : Bool) [FiniteDimensional ℝ E]
    (a : I → Dual ℝ E) (b : I → ℝ) (P : Finset (I → Ordering))
    (h : ∀ p ∈ P, ∃ x, Realizes a b s ties p x) :
    P.card ≤ bound (extra ties) s.card (finrank ℝ E) := by
  induction s using Finset.induction_on generalizing E b P with
  | empty =>
    suffices P.card ≤ 1 by simpa [bound, Finset.sum_range_succ'] using this
    apply Finset.card_le_one.mpr
    intro p hp q hq
    obtain ⟨_,_,hp'⟩ := h p hp
    obtain ⟨_,_,hq'⟩ := h q hq
    exact funext fun j => (hp' j (by simp)).trans (hq' j (by simp)).symm
  | @insert i s hi ih =>
    rw [Finset.card_insert_of_notMem hi]
    have hpref := ih a b (P.image (drop i)) (by
      intro p hp
      obtain ⟨q,hq,rfl⟩ := Finset.mem_image.mp hp
      obtain ⟨x,hx⟩ := h q hq
      exact ⟨x,forget hi hx⟩)
    apply (step_count P i ties (fun p hp => ((h p hp).choose_spec.1 i (by simp)).2)).trans
    by_cases he : (branching P i).Nonempty
    · have split (q) (hq : q ∈ branching P i) :
          a i ≠ 0 ∧ ∃ z, a i z + b i = 0 ∧ Realizes a b s ties q z := by
        obtain ⟨p,hp,r,hr,hne⟩ := Finset.one_lt_card.mp (Finset.mem_filter.mp hq).2
        obtain ⟨hp₀,rfl⟩ := Finset.mem_filter.mp hp
        obtain ⟨hr₀,hr'⟩ := Finset.mem_filter.mp hr
        exact split_at_zero hi (h p hp₀).choose_spec (h r hr₀).choose_spec hr'.symm hne
      obtain ⟨hn,z,hz,_⟩ := split _ he.choose_spec
      let K := LinearMap.ker (a i)
      have hk := ih (fun j => (a j).domRestrict K) (fun j => a j z + b j)
        (branching P i) (by
          intro q hq
          obtain ⟨_,x,hx,hx'⟩ := split q hq
          have hm : x - z ∈ K := by rw [LinearMap.mem_ker, map_sub]; linarith
          refine ⟨⟨x-z,hm⟩, fun j hj => ?_, hx'.2⟩
          change compare (a j (x-z) + (a j z + b j)) 0 = q j ∧ _
          rw [map_sub, ← add_assoc, sub_add_cancel]
          exact hx'.1 j hj)
      have hd : finrank ℝ K + 1 = finrank ℝ E := Dual.finrank_ker_add_one_of_ne_zero hn
      rw [← hd, bound_succ]
      rw [← hd] at hpref
      exact Nat.add_le_add hpref (Nat.mul_le_mul_left _ hk)
    · rw [Finset.not_nonempty_iff_eq_empty.mp he, Finset.card_empty, mul_zero, add_zero]
      exact hpref.trans (bound_mono _ _ _)

variable [Fintype I] [FiniteDimensional ℝ E]

omit [DecidableEq I] in
/-- Every face, including lower-dimensional ties, counted by its sign vector.
The bound allows repeated hyperplanes, and even constant rows. -/
theorem face_bound (a : I → E →ₗ[ℝ] ℝ) (b : I → ℝ) :
    (Set.range (fun x : E => fun i => compare (a i x + b i) 0)).ncard ≤
      ∑ j ∈ Finset.range (finrank ℝ E + 1), 2^j * (Fintype.card I).choose j := by
  rw [Set.ncard_eq_toFinset_card]
  apply count Finset.univ true a b
  intro p hp
  rw [Set.Finite.mem_toFinset] at hp
  obtain ⟨x,rfl⟩ := hp
  exact ⟨x,fun _ _ => ⟨rfl,Or.inl rfl⟩,by simp⟩

omit [DecidableEq I] in
/-- The strict regions use the rank of the family of normals. We evaluate
each point on their span and count in the dual of that span. The domain
restriction can only remove sign patterns. -/
theorem strict_bound (a : I → E →ₗ[ℝ] ℝ) (b : I → ℝ) (Y : Set E) :
    {p : I → Ordering | ∃ x ∈ Y, ∀ i, compare (a i x + b i) 0 = p i ∧ p i ≠ .eq}.ncard ≤
      ∑ j ∈ Finset.range (finrank ℝ (Submodule.span ℝ (Set.range a)) + 1),
        (Fintype.card I).choose j := by
  let V := Submodule.span ℝ (Set.range a)
  let v (i : I) : V := ⟨a i, Submodule.subset_span (Set.mem_range_self _)⟩
  let f (i : I) := Dual.eval ℝ V (v i)
  rw [Set.ncard_eq_toFinset_card]
  refine le_trans (count Finset.univ false f b _ ?_) ?_
  · intro p hp
    rw [Set.Finite.mem_toFinset] at hp
    obtain ⟨x,_,hx⟩ := hp
    exact ⟨(Dual.eval ℝ E x).domRestrict V, fun i _ => ⟨(hx i).1, Or.inr (hx i).2⟩, by simp⟩
  · have eq : finrank ℝ (Dual ℝ V) = finrank ℝ V := Subspace.dual_finrank_eq (K := ℝ) (V := V)
    unfold bound
    rw [eq]
    simp [extra, V]

/-- Signed strict inequalities use the same positive margin. A tie stays
an exact equality, including when the pattern has no strict signs. -/
def margin (o : Ordering) (x t : ℝ) : Prop :=
  match o with
  | .lt => x ≤ -t
  | .eq => x = 0
  | .gt => t ≤ x

omit [DecidableEq I] in
theorem margin_iff (f : I → ℝ) (p : I → Ordering) :
    (∀ i, compare (f i) 0 = p i) ↔ ∃ t ∈ Ioc (0 : ℝ) 1, ∀ i, margin (p i) (f i) t := by
  constructor
  · intro h
    have aux (s : Finset I) : ∃ t ∈ Ioc (0 : ℝ) 1, ∀ i ∈ s, margin (p i) (f i) t := by
      induction s using Finset.induction_on with
      | empty => exact ⟨1, ⟨one_pos, le_rfl⟩, by simp⟩
      | @insert i s _ ih =>
        obtain ⟨t,⟨ht,ht'⟩,hs⟩ := ih
        have hpos := h i
        have one : ∃ u, 0 < u ∧ margin (p i) (f i) u := by
          cases hp : p i <;> rw [hp] at hpos
          · exact ⟨-f i, neg_pos.mpr (cmp_lt.mp hpos), by simp [margin]⟩
          · exact ⟨1, one_pos, cmp_eq.mp hpos⟩
          · exact ⟨f i, cmp_gt.mp hpos, le_rfl⟩
        obtain ⟨u,hu,hui⟩ := one
        have mono {j : I} {v w : ℝ} (hw : margin (p j) (f j) w) (hle : v ≤ w) :
            margin (p j) (f j) v := by
          cases hp : p j <;> rw [hp] at hw
          · exact le_trans hw (neg_le_neg hle)
          · exact hw
          · exact le_trans hle hw
        refine ⟨min t u, ⟨lt_min ht hu, le_trans (min_le_left _ _) ht'⟩, fun j hj => ?_⟩
        rcases Finset.mem_insert.mp hj with rfl | hj
        · exact mono hui (min_le_right _ _)
        · exact mono (hs j hj) (min_le_left _ _)
    simpa using aux Finset.univ
  · rintro ⟨t,ht,h⟩ i
    have hi := h i
    cases hp : p i <;> rw [hp] at hi
    · exact cmp_lt.mpr (lt_of_le_of_lt hi (neg_neg_of_pos ht.1))
    · exact cmp_eq.mpr hi
    · exact cmp_gt.mpr (lt_of_lt_of_le ht.1 hi)

omit [DecidableEq I] in
/-- The margin test can maximize its slack on a compact domain. This also
handles infeasible systems, for which there is no positive maximum. -/
theorem margin_max_iff {X : Type*} [TopologicalSpace X] {Y : Set X} (hY : IsCompact Y)
    (f : I → X → ℝ) (hf : ∀ i, Continuous (f i)) (p : I → Ordering) :
    (∃ x ∈ Y, ∀ i, compare (f i x) 0 = p i) ↔
    ∃ t > (0 : ℝ), IsGreatest {u ∈ Icc (0 : ℝ) 1 |
      ∃ x ∈ Y, ∀ i, margin (p i) (f i x) u} t := by
  constructor
  · rintro ⟨x,hx,h⟩
    obtain ⟨t,ht,hm⟩ := (margin_iff (fun i => f i x) p).mp h
    have hc : IsClosed {z : X × ℝ | ∀ i, margin (p i) (f i z.1) z.2} := by
      rw [ofPred_forall]
      apply isClosed_iInter
      intro i
      cases p i
      · exact isClosed_le ((hf i).comp continuous_fst) continuous_snd.neg
      · exact isClosed_eq ((hf i).comp continuous_fst) continuous_const
      · exact isClosed_le continuous_snd ((hf i).comp continuous_fst)
    have hk := (hY.prod (isCompact_Icc (a := (0 : ℝ)) (b := 1))).inter_right hc
    have mem : (x,t) ∈ (Y ×ˢ Icc (0 : ℝ) 1) ∩
        {z : X × ℝ | ∀ i, margin (p i) (f i z.1) z.2} :=
      ⟨⟨hx,ht.1.le,ht.2⟩,hm⟩
    obtain ⟨z,hz,hmx⟩ := hk.exists_isMaxOn ⟨(x,t),mem⟩ continuous_snd.continuousOn
    refine ⟨z.2,lt_of_lt_of_le ht.1 (hmx mem),⟨hz.1.2,z.1,hz.1.1,hz.2⟩,?_⟩
    rintro u ⟨hu,y,hy,hm'⟩
    exact hmx (a := (y,u)) ⟨⟨hy,hu⟩,hm'⟩
  rintro ⟨t,ht,⟨hu,x,hx,hm⟩,_⟩
  exact ⟨x,hx,(margin_iff (fun i => f i x) p).mpr ⟨t,⟨ht,hu.2⟩,hm⟩⟩

/-- A retained prefix has a strict witness for every threshold already tested. -/
def retained (a : I → Dual ℝ E) (b : I → ℝ) (Y : Set E) (s : Finset I) :=
  {p : s → Ordering | ∃ x ∈ Y, ∀ i : s, compare (a i x + b i) 0 = p i ∧ p i ≠ .eq}

omit [DecidableEq I] in
/-- Test both signs once for each retained prefix before each insertion.
The bound holds for any insertion order. -/
theorem two_sign_tests (a : I → Dual ℝ E) (b : I → ℝ) (Y : Set E)
    (stages : Fin (Fintype.card I) → Finset I) :
    (∑ k, 2 * (retained a b Y (stages k)).ncard) ≤
      Fintype.card I * (2 * ∑ j ∈ Finset.range
        (finrank ℝ (Submodule.span ℝ (Set.range a)) + 1), (Fintype.card I).choose j) := by
  have aux (s : Finset I) : (retained a b Y s).ncard ≤
      ∑ j ∈ Finset.range (finrank ℝ (Submodule.span ℝ (Set.range a)) + 1),
        (Fintype.card I).choose j := by
    let a' (i : s) := a i
    have sub : Set.range a' ⊆ Set.range a := by
      rintro _ ⟨i,rfl⟩
      exact ⟨i,rfl⟩
    have rank := Submodule.finrank_mono (Submodule.span_mono (R := ℝ) sub)
    apply (strict_bound a' (fun i => b i) Y).trans
    rw [Fintype.card_coe]
    exact (Finset.sum_le_sum fun j _ => Nat.choose_le_choose j s.card_le_univ).trans
      (Finset.sum_le_sum_of_subset (Finset.range_mono (Nat.succ_le_succ rank)))
  simpa using (Finset.sum_le_card_nsmul Finset.univ _ _
    (fun k _ => Nat.mul_le_mul_left 2 (aux (stages k))))

end Minlp.Arrangement

namespace Minlp.ReachableCurvature

open Minlp.Arrangement

variable {I E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- The two threshold signs in lower, upper order. -/
def Mode.signs : Mode → Bool → Ordering
  | .low, _ => .lt
  | .free, false => .gt
  | .free, true => .lt
  | .high, _ => .gt

def Term.offset (q : Term E) (j : Bool) :=
  -q.a - (if j then q.hi else q.lo) * q.d

theorem Term.strict_iff_signs (q : Term E) (m : Mode) (x : E) :
    q.strict x m ↔ ∀ j : Bool, compare (q.b x + q.offset j) 0 = m.signs j := by
  have h := mul_lt_mul_of_pos_right q.bounds q.pos
  cases m <;> simp only [strict, raw, Bool.forall_bool, Mode.signs, cmp_lt, cmp_gt,
    offset, Bool.false_eq_true, ↓reduceIte, div_lt_iff₀ q.pos, lt_div_iff₀ q.pos] <;>
    constructor <;> intro H <;> (try constructor) <;> linarith

namespace Model

variable [Fintype I] (M : Model I E)

/-- A positive feasible margin in the sign test suffices even if its
witness is a boundary point of the shared polytope. -/
theorem reachable_margin_iff {Y : Set E} (hY : Convex ℝ Y)
    (hf : (interior Y).Nonempty) (m : I → Mode) :
    M.reachable Y m ↔ ∃ x ∈ Y, ∃ t ∈ Ioc (0 : ℝ) 1, ∀ ij : I × Bool,
      margin ((m ij.1).signs ij.2) ((M.q ij.1).b x + (M.q ij.1).offset ij.2) t := by
  have test (x : E) : (∀ i, (M.q i).strict x (m i)) ↔
      ∃ t ∈ Ioc (0 : ℝ) 1, ∀ ij : I × Bool,
      margin ((m ij.1).signs ij.2) ((M.q ij.1).b x + (M.q ij.1).offset ij.2) t := by
    rw [← margin_iff (fun ij : I × Bool => (M.q ij.1).b x + (M.q ij.1).offset ij.2)
      (fun ij => (m ij.1).signs ij.2)]
    simp only [Term.strict_iff_signs, Prod.forall]
  constructor
  · rintro ⟨x,hx,h⟩
    exact ⟨x,interior_subset hx,(test x).mp h⟩
  rintro ⟨x,hx,h⟩
  have hi : x ∈ closure (interior Y) := by
    rw [hY.closure_interior_eq_closure_of_nonempty_interior hf]
    exact subset_closure hx
  have ho : IsOpen {z | ∀ i, (M.q i).strict z (m i)} := by
    rw [ofPred_forall]
    exact isOpen_iInter_of_finite fun i => (M.q i).strict_open _
  obtain ⟨z,hz,hz'⟩ := mem_closure_iff.mp hi _ ho ((test x).mpr h)
  exact ⟨z,hz',hz⟩

private theorem mix_strict (q : Term E) {m : Mode} {x y : E} {a b : ℝ}
    (hx : q.strict x m) (hy : q.weak y m) (ha : 0 < a) (hb : 0 < b) (hab : a + b = 1) :
    q.strict (a • x + b • y) m := by
  have mix : q.raw (a • x + b • y) = a * q.raw x + b * q.raw y := by
    unfold Term.raw
    rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul, ← mul_div_assoc,
      ← mul_div_assoc, ← add_div]
    congr 1
    linear_combination q.a * hab
  have low {u : ℝ} (h : q.raw x < u) (h' : q.raw y ≤ u) :
      a * q.raw x + b * q.raw y < u := by
    linarith only [mul_lt_mul_of_pos_left h ha, mul_le_mul_of_nonneg_left h' hb.le,
      congrArg (fun z => z * u) hab]
  have high {u : ℝ} (h : u < q.raw x) (h' : u ≤ q.raw y) :
      u < a * q.raw x + b * q.raw y := by
    linarith only [mul_lt_mul_of_pos_left h ha, mul_le_mul_of_nonneg_left h' hb.le,
      congrArg (fun z => z * u) hab]
  cases m <;> simp only [Term.strict, Term.weak, mix] at hx hy ⊢
  · exact low hx hy
  · exact ⟨high hx.1 hy.1,low hx.2 hy.2⟩
  · exact high hx hy

omit [Fintype I] in
/-- Weak inequalities give the exact closure of a reachable strict cell. -/
theorem reachable_closure {Y : Set E} (hY : Convex ℝ Y) (hc : IsClosed Y) {m : I → Mode}
    (hm : M.reachable Y m) :
    closure {x ∈ interior Y | ∀ i, (M.q i).strict x (m i)} = Y ∩ M.cell m := by
  apply Set.Subset.antisymm
  · exact closure_minimal (fun _ hx => ⟨interior_subset hx.1,
      fun i => (M.q i).weaken (hx.2 i)⟩) (hc.inter (M.cell_closed m))
  rintro y ⟨hy,hy'⟩
  obtain ⟨x,hx,hx'⟩ := hm
  have sub : openSegment ℝ x y ⊆ {z ∈ interior Y | ∀ i, (M.q i).strict z (m i)} := by
    rintro z hz
    refine ⟨hY.openSegment_interior_closure_subset_interior hx (subset_closure hy) hz, ?_⟩
    obtain ⟨a,b,ha,hb,hab,rfl⟩ := hz
    exact fun i => mix_strict (M.q i) (hx' i) (hy' i) ha hb hab
  exact closure_mono sub (segment_subset_closure_openSegment (right_mem_segment ℝ x y))

/-- Count the actual reachable patterns that index the conic formulation. -/
theorem reachable_count [FiniteDimensional ℝ E] (Y : Set E) :
    {m : I → Mode | M.reachable Y m}.ncard ≤
      ∑ j ∈ Finset.range (finrank ℝ
        (Submodule.span ℝ (Set.range fun i => (M.q i).b.toLinearMap)) + 1),
        (2 * Fintype.card I).choose j := by
  classical
  let a (ij : I × Bool) := (M.q ij.1).b.toLinearMap
  let b (ij : I × Bool) := (M.q ij.1).offset ij.2
  have hr : Set.range a = Set.range (fun i => (M.q i).b.toLinearMap) := by
    ext f
    constructor
    · rintro ⟨ij,rfl⟩
      exact ⟨ij.1,rfl⟩
    rintro ⟨i,rfl⟩
    exact ⟨(i,false),rfl⟩
  have hc := strict_bound a b (interior Y)
  rw [hr, Fintype.card_prod, Fintype.card_bool, mul_comm] at hc
  apply le_trans _ hc
  apply Set.ncard_le_ncard_of_injOn (fun m (ij : I × Bool) => (m ij.1).signs ij.2)
  · rintro m ⟨x,hx,h⟩
    refine ⟨x,hx,fun ⟨i,j⟩ => ⟨((M.q i).strict_iff_signs _ _).mp (h i) j,?_⟩⟩
    change (m i).signs j ≠ .eq
    cases m i <;> cases j <;> decide
  · intro m _ n _ h
    funext i
    have h₁ : (m i).signs false = (n i).signs false := congrFun h (i,false)
    have h₂ : (m i).signs true = (n i).signs true := congrFun h (i,true)
    cases hm : m i <;> cases hn : n i <;> simp_all [Mode.signs]

end Model
end Minlp.ReachableCurvature
