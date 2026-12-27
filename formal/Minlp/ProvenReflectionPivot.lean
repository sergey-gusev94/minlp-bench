module

public import Minlp.Reflection
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.Algebra.BigOperators.Ring.Finset

@[expose] public section

/-!
# Work of the reflection section search

Given a basis of the reflection group, test the restricted columns by
binary Gaussian elimination. For each surviving monomial, subtract the
number of pivots in its interval from its original span. Thus scoring
a pivot set never scans the ambient coordinate interval.
-/

noncomputable section
namespace Minlp.Reflection.Pivot
open Finset

section Rank

variable {I J : Type*} [LinearOrder I] [DecidableEq J]

/-- The active columns have trivial kernel on the active rows. -/
def Independent (A : I → J → ZMod 2) (R : Finset I) (S : Finset J) :=
  ∀ x : J → ZMod 2, (∀ r ∈ R, ∑ k ∈ S, A r k * x k = 0) → ∀ k ∈ S, x k = 0

/-- Every nonzero pivot equals one. -/
def clear (A : I → J → ZMod 2) (i : I) (j : J) (r : I) (k : J) :=
  A r k - A r j * A i k

omit [LinearOrder I] [DecidableEq J] in
private theorem clear_dot (A : I → J → ZMod 2) (i r : I) (j : J)
    (S : Finset J) (x : J → ZMod 2) :
    (∑ k ∈ S, clear A i j r k * x k) =
      (∑ k ∈ S, A r k * x k) - A r j * ∑ k ∈ S, A i k * x k := by
  simp only [clear,sub_mul,sum_sub_distrib,mul_assoc,mul_sum]

private theorem pivot_iff (A : I → J → ZMod 2) (R : Finset I) (S : Finset J)
    {i : I} {j : J} (hi : i ∈ R) (hj : j ∉ S) (hn : A i j ≠ 0) :
    Independent A R (insert j S) ↔ Independent (clear A i j) (R.erase i) S := by
  have one : A i j = 1 := (by decide : ∀ a : ZMod 2, a ≠ 0 → a = 1) _ hn
  constructor
  · intro h x hx k hk
    let y := Function.update x j (-(∑ l ∈ S, A i l * x l))
    have eq (l) (hl : l ∈ S) : y l = x l :=
      Function.update_of_ne (ne_of_mem_of_not_mem hl hj) _ _
    have zero (r) (hr : r ∈ R) : ∑ l ∈ insert j S, A r l * y l = 0 := by
      rw [sum_insert hj,sum_congr rfl (fun l hl => congrArg (A r l * ·) (eq l hl)),
        show y j = _ from Function.update_self ..]
      by_cases e : r = i
      · subst r
        rw [one,one_mul,neg_add_cancel]
      have t := hx r (mem_erase.mpr ⟨e,hr⟩)
      rw [clear_dot] at t
      rw [mul_neg,add_comm,← sub_eq_add_neg,t]
    exact (eq k hk).symm.trans (h y zero k (mem_insert_of_mem hk))
  · intro h x hx k hk
    have row (r) (hr : r ∈ R) : (∑ l ∈ S, A r l * x l) = -(A r j * x j) := by
      have e := hx r hr
      rw [sum_insert hj] at e
      exact eq_neg_of_add_eq_zero_right e
    have zero : ∀ l ∈ S, x l = 0 := by
      apply h x
      intro r hr
      rw [clear_dot,row r (mem_erase.mp hr).2,row i hi,one,one_mul,mul_neg,sub_self]
    rcases mem_insert.mp hk with rfl | he
    · have e := hx i hi
      rw [sum_insert hj,one,one_mul,sum_eq_zero (fun l hl => by rw [zero l hl,mul_zero]),
        add_zero] at e
      exact e
    · exact zero k he

/-- A pivot scan inspects each active row and finds the least eligible
one. The next matrix needs one binary update per remaining cell. -/
def eliminate : List J → Finset I → (I → J → ZMod 2) → Bool × ℕ
  | [], _, _ => (true,0)
  | j :: js, R, A =>
    let nz := R.filter fun i => A i j ≠ 0
    if h : nz.Nonempty then
      let i := nz.min' h
      let next := eliminate js (R.erase i) (clear A i j)
      (next.1, R.card + nz.card + (R.erase i).card * js.length + next.2)
    else (false,R.card)

theorem eliminate_spec (order : List J) (nd : order.Nodup) (R : Finset I)
    (A : I → J → ZMod 2) :
    (eliminate order R A).1 = true ↔ Independent A R order.toFinset := by
  induction order generalizing R A with
  | nil => simp [eliminate,Independent]
  | cons j js ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    rw [eliminate,List.toFinset_cons]
    split
    · rename_i h
      obtain ⟨hi,hn⟩ := mem_filter.mp (min'_mem _ h)
      exact (ih nd _ _).trans (pivot_iff A R _ hi (by simpa using fresh) hn).symm
    · rename_i h
      refine ⟨by simp,fun bad => ?_⟩
      have zero (r) (hr : r ∈ R) : A r j = 0 :=
        by_contra fun nz => h ⟨r,mem_filter.mpr ⟨hr,nz⟩⟩
      have t := bad (fun k => if j = k then 1 else 0) (fun r hr => by simp [zero r hr])
        j (mem_insert_self _ _)
      simp at t

omit [DecidableEq J] in
theorem eliminate_work (order : List J) (R : Finset I) (A : I → J → ZMod 2)
    {d : ℕ} (hr : R.card ≤ d) (hc : order.length ≤ d) :
    (eliminate order R A).2 ≤ order.length * (d+d+d*d) := by
  induction order generalizing R A with
  | nil => simp [eliminate]
  | cons j js ih =>
    rw [List.length_cons] at hc
    rw [eliminate,List.length_cons,Nat.succ_mul]
    split
    · rename_i h
      have he := (card_le_card (erase_subset (min' _ h) R)).trans hr
      have lim : js.length ≤ d := by omega
      have htail := ih _ (clear A (min' _ h) j) he lim
      have hs := (card_filter_le R (fun i => A i j ≠ 0)).trans hr
      have hu := Nat.mul_le_mul he lim
      dsimp only
      omega
    · dsimp only
      omega

end Rank

variable {n d : ℕ} {G : Submodule (ZMod 2) (Fin n → ZMod 2)}
    (B : Module.Basis (Fin d) (ZMod 2) G) (P : Finset (Fin n))

/-- Restrict the given generators to the candidate rows. -/
def rankTest :=
  eliminate (univ : Finset (Fin d)).toList P (fun i j => (B j).val i)

theorem rankTest_spec (hp : P.card = d) :
    (rankTest B P).1 = true ↔ FullRank G P := by
  rw [rankTest,eliminate_spec _ (nodup_toList _),toList_toFinset]
  have dim : Module.finrank (ZMod 2) G = Module.finrank (ZMod 2) (P → ZMod 2) := by
    rw [Module.finrank_eq_card_basis B,Module.finrank_pi,Fintype.card_fin,Fintype.card_coe,hp]
  have eval (x : Fin d → ZMod 2) (i : Fin n) :
      (B.equivFun.symm x).val i = ∑ j, (B j).val i * x j := by
    simp [Module.Basis.equivFun_symm_apply,Finset.sum_apply,mul_comm]
  constructor
  · intro h
    have inj : Function.Injective (restrict G P) := by
      apply LinearMap.ker_eq_bot.mp
      apply LinearMap.ker_eq_bot'.mpr
      intro g hg
      have hh (i) (hi : i ∈ P) : ∑ j, (B j).val i * B.equivFun g j = 0 := by
        rw [← eval,B.equivFun.symm_apply_apply]
        exact congrFun hg ⟨i,hi⟩
      apply B.equivFun.injective
      rw [map_zero]
      exact funext fun j => h _ hh j (mem_univ _)
    exact ⟨inj,(LinearMap.injective_iff_surjective_of_finrank_eq_finrank dim).mp inj⟩
  · intro h x hx j _
    have e : restrict G P (B.equivFun.symm x) = 0 := by
      funext i
      exact (eval x i.val).trans (hx i.val i.property)
    have zero := h.injective (e.trans (map_zero (restrict G P)).symm)
    have hx' := congrArg B.equivFun zero
    rw [B.equivFun.apply_symm_apply,map_zero] at hx'
    exact congrFun hx' j

theorem rankTest_work (hp : P.card = d) :
    (rankTest B P).2 ≤ d * (d+d+d*d) := by
  have hn : (univ : Finset (Fin d)).toList.length = d := by simp
  simpa only [rankTest,hn] using eliminate_work _ P (fun i j => (B j).val i) hp.le hn.le

/-- Counting only pivots that fall in the original interval gives its
compressed width without scanning all coordinates in that interval. -/
theorem interval_count (i j : Fin n) :
    width P i j = j.val+1-i.val - (P.filter fun k => i ≤ k ∧ k ≤ j).card := by
  have h₁ : Icc i j \ P = Pᶜ.filter fun k => i ≤ k ∧ k ≤ j := by
    ext k
    simp [and_comm]
  have h₂ : Icc i j ∩ P = P.filter fun k => i ≤ k ∧ k ≤ j := by
    ext k
    simp [and_comm]
  have h := card_sdiff_add_card_inter (Icc i j) P
  rw [h₁,h₂,Fin.card_Icc] at h
  exact Nat.eq_sub_of_add_eq h

/-- Check each coordinate of the monomial against all pivots.
For surviving nonconstants, scan for each extreme and count pivots
between them. Charge one further operation for the score update. -/
def term (M : Finset (Fin n)) : Option ℕ × ℕ :=
  let pairs := M ×ˢ P
  if (pairs.filter fun e => e.1 = e.2).Nonempty then (none,pairs.card + 1)
  else if h : M.Nonempty then
    let i := M.min' h
    let j := M.max' h
    let lost := P.filter fun k => i ≤ k ∧ k ≤ j
    (some (j.val+1-i.val-lost.card),pairs.card + M.card + M.card + P.card + 1)
  else (some 0,pairs.card + 1)

theorem term_spec (M : Finset (Fin n)) :
    (term P M).1 = if Disjoint M P then some (span P M) else none := by
  have hit : ((M ×ˢ P).filter fun e => e.1 = e.2).Nonempty ↔ ¬Disjoint M P := by
    rw [not_disjoint_iff]
    constructor
    · rintro ⟨⟨i,j⟩,h⟩
      obtain ⟨ij,e⟩ := mem_filter.mp h
      obtain ⟨im,jp⟩ := mem_product.mp ij
      change i = j at e
      exact ⟨i,im,e.symm ▸ jp⟩
    · rintro ⟨i,im,ip⟩
      exact ⟨(i,i),mem_filter.mpr ⟨mem_product.mpr ⟨im,ip⟩,rfl⟩⟩
  simp only [term,hit]
  by_cases dis : Disjoint M P
  · by_cases h : M.Nonempty
    · simp [dis,h,span_eq P M h,interval_count]
    · simp [not_nonempty_iff_eq_empty.mp h,span]
  · simp [dis]

theorem term_work (M : Finset (Fin n)) (deg : M.card ≤ 4) (hp : P.card = d) :
    (term P M).2 ≤ 5*d+9 := by
  have pairs := Nat.mul_le_mul_right d deg
  simp only [term,card_product,hp]
  split_ifs <;> dsimp only <;> omega

/-- Return the largest surviving width, number of survivors and work. -/
def scan : List (Finset (Fin n)) → (ℕ × ℕ) × ℕ
  | [] => ((0,0),0)
  | M :: ms =>
    let t := term P M
    let rest := scan ms
    let key := match t.1 with
      | some w => (max w rest.1.1,rest.1.2 + 1)
      | none => rest.1
    (key,t.2 + rest.2)

theorem scan_spec (L : List (Finset (Fin n))) (nd : L.Nodup) :
    (scan P L).1 =
      let S := L.toFinset.filter fun M => Disjoint M P
      (S.sup (span P),S.card) := by
  induction L with
  | nil => simp [scan]
  | cons M L ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    simp only [scan,term_spec,ih nd,List.toFinset_cons,filter_insert]
    by_cases h : Disjoint M P
    · simp [h,sup_insert,fresh]
    · simp [h]

theorem scan_work (L : List (Finset (Fin n))) (deg : ∀ M ∈ L, M.card ≤ 4)
    (hp : P.card = d) : (scan P L).2 ≤ L.length * (5*d+9) := by
  induction L with
  | nil => simp [scan]
  | cons M L ih =>
    rw [scan,List.length_cons,Nat.succ_mul,add_comm (L.length * _)]
    exact Nat.add_le_add (term_work P M (deg M (by simp)) hp)
      (ih fun m hm => deg m (List.mem_cons_of_mem _ hm))

abbrev Key (n : ℕ) := ℕ ×ₗ ℕ ×ₗ List (Fin n)

variable (c : Finset (Fin n) →₀ ℤ)

/-- A candidate is given by its coordinates in increasing order.
Only full-rank candidates incur the cost of reading the terms. -/
def assess : Option (Key n) × ℕ :=
  let r := rankTest B P
  if r.1 then
    let a := scan P c.support.toList
    (some (toLex (a.1.1,toLex (a.1.2,P.sort))),r.2 + a.2)
  else (none,r.2)

theorem assess_spec (hp : P.card = d) (s : Key n) :
    (assess B P c).1 = some s ↔ FullRank G P ∧ score c P = s := by
  unfold assess
  dsimp only
  rw [← rankTest_spec B P hp]
  split
  next h =>
    simp only [scan_spec _ _ (nodup_toList _),toList_toFinset,Option.some.injEq,h,
      true_and,score,reach,surviving]
  next h => simp [h]

theorem assess_work (hp : P.card = d) (deg : ∀ M ∈ c.support, M.card ≤ 4) :
    (assess B P c).2 ≤ d * (d+d+d*d) + c.support.card * (5*d+9) := by
  have h := rankTest_work B P hp
  have s := scan_work P c.support.toList (by simpa using deg) hp
  rw [length_toList] at s
  unfold assess
  dsimp only
  split <;> dsimp only <;> omega

/-- Compare an incoming key to the incumbent. Each of the two scalar
fields and each pivot position can be compared once. -/
def pick (p : Finset (Fin n)) : Option (Key n) → Option (Key n) → Option (Key n) × ℕ
  | none,t => (t,0)
  | s,none => (s,0)
  | some s,some t => (some (min s t),2+p.card)

private theorem pick_le (a b : Option (Key n)) (k : Key n) :
    (∃ s, (pick P a b).1 = some s ∧ s ≤ k) ↔
      (∃ s, a = some s ∧ s ≤ k) ∨ (∃ s, b = some s ∧ s ≤ k) := by
  cases a <;> cases b <;> simp [pick,min_le_iff]

/-- Scan the proposed coordinate sets, retaining only the best key. -/
def search : List (Finset (Fin n)) → Option (Key n) × ℕ
  | [] => (none,0)
  | p :: ps =>
    let a := assess B p c
    let b := search ps
    let r := pick p a.1 b.1
    (r.1,a.2 + b.2 + r.2)

private theorem search_le (L : List (Finset (Fin n))) (sizes : ∀ p ∈ L, p.card = d)
    (k : Key n) :
    (∃ s, (search B c L).1 = some s ∧ s ≤ k) ↔
      ∃ p ∈ L, FullRank G p ∧ score c p ≤ k := by
  induction L with
  | nil => simp [search]
  | cons p ps ih =>
    simp only [search,pick_le,ih (fun q h => sizes q (List.mem_cons_of_mem _ h)),
      assess_spec B p c (sizes p (by simp)),List.mem_cons]
    grind

private theorem search_list_work (L : List (Finset (Fin n))) (sizes : ∀ p ∈ L, p.card = d)
    (deg : ∀ M ∈ c.support, M.card ≤ 4) :
    (search B c L).2 ≤ L.length * (d * (d+d+d*d) + c.support.card * (5*d+9) + (2+d)) := by
  induction L with
  | nil => simp [search]
  | cons p ps ih =>
    have hp := sizes p (by simp)
    have a := assess_work B p c hp deg
    have b := ih (fun q h => sizes q (List.mem_cons_of_mem _ h))
    have r (x y : Option (Key n)) : (pick p x y).2 ≤ 2 + d := by
      cases x <;> cases y <;> simp [pick,hp]
    have h := r (assess B p c).1 (search B c ps).1
    rw [search,List.length_cons,Nat.succ_mul]
    dsimp only
    omega

/-- One optimum score of the mathematical problem is exactly the output
of the scan, including the final tie by increasing pivot positions. -/
theorem search_spec (hp : FullRank G P) (best : ∀ Q, FullRank G Q → score c P ≤ score c Q) :
    (search B c ((univ : Finset (Fin n)).powersetCard d).toList).1 = some (score c P) := by
  have h (k : Key n) := search_le B c ((univ : Finset (Fin n)).powersetCard d).toList
    (fun q hq => (mem_powersetCard.mp (mem_toList.mp hq)).2) k
  have size : P.card = d := by
    rw [hp.card,Module.finrank_eq_card_basis B,Fintype.card_fin]
  obtain ⟨s,hs,le⟩ := (h (score c P)).mpr
    ⟨P,mem_toList.mpr (mem_powersetCard.mpr ⟨subset_univ _,size⟩),hp,le_rfl⟩
  obtain ⟨q,_,hq,qs⟩ := (h s).mp ⟨s,hs,le_rfl⟩
  exact hs.trans (congrArg some (le_antisymm le ((best q hq).trans qs)))

/-- For a nonzero polynomial and fixed group dimension the number of
rank, term and key operations is linear in the number of candidate-term
pairs. The input is a basis and an enumeration of the size-d subsets. -/
theorem search_work (deg : ∀ M ∈ c.support, M.card ≤ 4) (pos : c.support.Nonempty) :
    (search B c ((univ : Finset (Fin n)).powersetCard d).toList).2 ≤
      n.choose d * c.support.card * (d * (d+d+d*d) + (5*d+9) + (2+d)) := by
  have h := search_list_work B c ((univ : Finset (Fin n)).powersetCard d).toList
    (fun q hq => (mem_powersetCard.mp (mem_toList.mp hq)).2) deg
  rw [length_toList,card_powersetCard,card_univ,Fintype.card_fin] at h
  rw [Nat.mul_assoc (n.choose d),Nat.mul_add c.support.card,Nat.mul_add c.support.card]
  exact h.trans (Nat.mul_le_mul_left _ (Nat.add_le_add
    (Nat.add_le_add (Nat.le_mul_of_pos_left _ (card_pos.mpr pos)) le_rfl)
    (Nat.le_mul_of_pos_left _ (card_pos.mpr pos))))

end Minlp.Reflection.Pivot
