module

public import Minlp.RecourseDataWork
public import Minlp.ProvenReachableRecourseCurvature

@[expose] public section

/-!
# Incremental rational sign tests

A partial pattern is stored as a full vector with equality markers in
unused slots. The LP uses one row per slot and a common margin. The
enumeration visits only the two extensions of each previous vector.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset BorderedZ RationalElimination Arrangement ReachableCurvature
open scoped Classical

structure Tests (K J D : Type) where
  poly : Poly K D
  a : J → D → ℚ
  b : J → ℚ

namespace Tests
variable {K J D : Type} [Fintype D] (A : Tests K J D) (O : LP)
  (s : Finset J) (p : J → Ordering) {n b : ℕ}

def normal (j : J) := linear (A.a j)
def shift (j : J) : ℝ := A.b j

def rank := Module.finrank ℝ (Submodule.span ℝ (Set.range A.normal))

def Fits (L : ℕ) :=
  A.poly.Fits L ∧ (∀ j i, Small L (A.a j i)) ∧ ∀ j, Small L (A.b j)

/-- The extra coordinate is the margin. An equality marker in an inserted
slot has the inconsistent row 0 ≤ -1. -/
def test : Poly (K ⊕ J ⊕ Bool) (Option D) where
  A := Matrix.of fun r i => match r with
    | .inl k => i.elim 0 (A.poly.A k)
    | .inr (.inl j) => if j ∈ s then
        match p j with
        | .lt => i.elim 1 (A.a j)
        | .eq => 0
        | .gt => i.elim 1 (-A.a j)
      else 0
    | .inr (.inr u) => i.elim (if u then 1 else -1) (fun _ => 0)
  rhs := fun r => match r with
    | .inl k => A.poly.rhs k
    | .inr (.inl j) => if j ∈ s then
        match p j with
        | .lt => -A.b j
        | .eq => -1
        | .gt => A.b j
      else 0
    | .inr (.inr u) => if u then 1 else 0

def target (i : Option D) : ℚ := i.elim 1 (fun _ => 0)

def pair (x : D → ℝ) (t : ℝ) (i : Option D) := i.elim t x

private theorem target_eval (v : Option D → ℝ) : lin target v = v none := by
  simp [lin,target,Fintype.sum_option]

theorem test_mem (v : Option D → ℝ) :
    v ∈ (A.test s p).rows.domain ↔ (fun i => v (some i)) ∈ A.poly.rows.domain ∧
      v none ∈ Set.Icc (0:ℝ) 1 ∧
      ∀ j ∈ s, p j ≠ .eq ∧ margin (p j) (A.normal j (fun i => v (some i)) + A.shift j) (v none) := by
  rw [Poly.mem,Poly.mem]
  have h (j : J) : lin ((A.test s p).A (.inr (.inl j))) v ≤
      ((A.test s p).rhs (.inr (.inl j)) : ℝ) ↔
      (j ∈ s → p j ≠ .eq ∧ margin (p j) (A.normal j (fun i => v (some i)) + A.shift j) (v none)) := by
    by_cases hj : j ∈ s
    · cases e : p j <;>
        simp [test,hj,e,lin,normal,linear,shift,Fintype.sum_option,margin,neg_mul] <;>
          constructor <;> intro hh <;> linarith
    simp [test,hj,lin]
  simp only [Sum.forall,Bool.forall_bool,h]
  simp [lin,test,Fintype.sum_option,Set.mem_Icc,and_assoc,and_comm,and_left_comm]

theorem test_compact (hc : IsCompact A.poly.rows.domain) :
    IsCompact (A.test s p).rows.domain := by
  let f (u : (D → ℝ) × ℝ) := pair u.1 u.2
  have cont : Continuous f := by
    apply continuous_pi
    rintro (_|i) <;> simp [f,pair] <;> fun_prop
  refine ((hc.prod (isCompact_Icc (a := (0:ℝ)) (b := 1))).image cont).of_isClosed_subset
    (A.test s p).closed ?_
  intro v hv
  have h := (A.test_mem s p v).mp hv
  exact ⟨((fun i => v (some i)),v none),⟨h.1,h.2.1⟩,funext fun i => by cases i <;> rfl⟩

omit [Fintype D] in
theorem test_fits (h : A.Fits b) : (A.test s p).Fits b := by
  have neg := (Small.one b).neg
  constructor
  · rintro (k|j|u) ( _ | i )
    · exact Small.zero _
    · exact h.1.1 _ _
    · by_cases hj : j ∈ s
      · cases e : p j <;> simp [test,hj,e,Small.one,Small.zero]
      simp [test,hj,Small.zero]
    · by_cases hj : j ∈ s
      · cases e : p j <;> simp [test,hj,e,Small.zero,h.2.1,(h.2.1 _ _).neg]
      simp [test,hj,Small.zero]
    · cases u <;> simp [test,Small.one,neg]
    exact Small.zero _
  rintro (k|j|u)
  · exact h.1.2 _
  · by_cases hj : j ∈ s
    · cases e : p j <;> simp [test,hj,e,neg,h.2.2,(h.2.2 _).neg]
    simp [test,hj,Small.zero]
  cases u <;> simp [test,Small.zero,Small.one]

variable [Fintype K] [Fintype J]

def Accept := O.above (A.test s p) target 0

theorem accept_iff (hc : IsCompact A.poly.rows.domain) :
    A.Accept O s p ↔ (fun j : s => p j) ∈ retained A.normal A.shift A.poly.rows.domain s := by
  rw [Accept,O.above_iff _ _ (A.test_compact s p hc)]
  simp only [test_mem,target_eval,Rat.cast_zero]
  constructor
  · rintro ⟨v,⟨hx,ht,hj⟩,hp⟩
    refine ⟨_,hx,fun i => ⟨?_,(hj _ i.property).1⟩⟩
    exact (margin_iff _ _).mpr ⟨_,⟨hp,ht.2⟩,fun j : s => (hj _ j.property).2⟩ i
  rintro ⟨x,hx,hs⟩
  obtain ⟨t,ht,h⟩ := (margin_iff (fun j : s => A.normal j x + A.shift j) (fun j => p j)).mp
    (fun j => (hs j).1)
  exact ⟨pair x t,⟨hx,⟨ht.1.le,ht.2⟩,fun i hi => ⟨(hs ⟨i,hi⟩).2,h ⟨i,hi⟩⟩⟩,ht.1⟩

theorem test_bound (hc : IsCompact A.poly.rows.domain) (h : A.Fits b)
    (hk : Fintype.card K ≤ n) (hj : Fintype.card J ≤ 2*n) (hd : Fintype.card D ≤ n) :
    O.queryWork (A.test s p) target 0 ≤ O.queryBound (n+2*n+2) b ∧
    ∀ j, Small (solveBits (n+2) b) (O.point (A.test s p) target j) := by
  have hv : Fintype.card (Option D) ≤ n+1 := by rw [Fintype.card_option]; omega
  have hc' := A.test_compact s p hc
  have fit := A.test_fits s p h
  refine ⟨O.query_bound _ _ _ hc' (by omega) ?_ fit ?_ (Small.zero _),O.small _ _ fit hv hc'⟩
  · rw [Fintype.card_sum,Fintype.card_sum,Fintype.card_bool]
    omega
  rintro (_|i)
  · exact Small.one _
  exact Small.zero _

structure Batch (J : Type) where
  patterns : Finset (J → Ordering)
  work : ℕ

def extend (i : J) (v : (J → Ordering) × Bool) (j : J) :=
  if j = i then (if v.2 then Ordering.gt else Ordering.lt) else v.1 j

/-- The second summand pays for copying sign vectors and, conservatively,
comparing each output vector with every other one. -/
def listWork (size count : ℕ) := 4*(size+1)*(count+1)*(count+1)

def enumerate : List J → Batch J
  | [] => ⟨{fun _ => .eq},listWork (Fintype.card J) 1⟩
  | i :: l =>
    let before := enumerate l
    let pairs := before.patterns ×ˢ (univ : Finset Bool)
    let slots := (i::l).toFinset
    let kept := pairs.filter (fun v => A.Accept O slots (extend i v))
    let cost := ∑ v ∈ pairs, O.queryWork (A.test slots (extend i v)) target 0
    ⟨kept.image (extend i),before.work + cost + listWork (Fintype.card J) pairs.card⟩

theorem enumerate_spec (hc : IsCompact A.poly.rows.domain) (hne : A.poly.rows.domain.Nonempty)
    (l : List J) (hl : l.Nodup) :
    p ∈ (A.enumerate O l).patterns ↔ (∀ j, j ∉ l → p j = .eq) ∧
      (fun j : l.toFinset => p j) ∈ retained A.normal A.shift A.poly.rows.domain l.toFinset := by
  induction l generalizing p with
  | nil =>
    simp only [enumerate,mem_singleton,List.not_mem_nil,not_false_eq_true,true_implies,
      List.toFinset_nil]
    exact ⟨by rintro rfl; exact ⟨fun _ => rfl,_,hne.choose_spec,fun j => (notMem_empty _ j.property).elim⟩,
      fun h => funext h.1⟩
  | cons i l ih =>
    obtain ⟨hi,nd⟩ := List.nodup_cons.mp hl
    simp only [enumerate,mem_image,mem_filter,mem_product,mem_univ,and_true]
    constructor
    · rintro ⟨⟨q,u⟩,⟨hq,ht⟩,rfl⟩
      refine ⟨fun j hj => ?_,(A.accept_iff _ _ _ hc).mp ht⟩
      have h := (ih q nd).mp hq
      simp only [List.mem_cons,not_or] at hj
      simp [extend,hj.1,h.1 _ hj.2]
    rintro ⟨off,hr⟩
    let q : J → Ordering := fun j => if j = i then .eq else p j
    have hq : q ∈ (A.enumerate O l).patterns := by
      refine (ih q nd).mpr ⟨fun j hj => ?_,?_⟩
      · by_cases e : j = i
        · simp [q,e]
        simp [q,e,off j (by simp [e,hj])]
      obtain ⟨x,hx,h⟩ := hr
      refine ⟨x,hx,fun j => ?_⟩
      have ne : j.val ≠ i := by
        rintro e
        exact hi (e ▸ List.mem_toFinset.mp j.property)
      simp only [q,ite_eq_right ne]
      exact h ⟨j,by rw [List.toFinset_cons]; exact mem_insert_of_mem j.property⟩
    have ne : p i ≠ .eq := by
      obtain ⟨_,_,h⟩ := hr
      exact (h ⟨i,by simp⟩).2
    let u := decide (p i = .gt)
    have e : extend i (q,u) = p := by
      ext j
      by_cases h : j = i
      · subst j
        cases hp : p i <;> simp [extend,u,hp] at ne ⊢
      simp [extend,h,q]
    exact ⟨(q,u),⟨hq,by rw [e]; exact (A.accept_iff _ _ _ hc).mpr hr⟩,e⟩

theorem enumerate_count (hc : IsCompact A.poly.rows.domain) (hne : A.poly.rows.domain.Nonempty)
    (l : List J) (hl : l.Nodup) (hj : Fintype.card J ≤ 2*n) :
    (A.enumerate O l).patterns.card ≤ (2*n+1)^A.rank := by
  let slots := l.toFinset
  let pref (q : J → Ordering) : slots → Ordering := fun j => q j
  let pats := (A.enumerate O l).patterns
  have eq : Set.InjOn pref (pats : Set (J → Ordering)) := by
    intro x hx y hy e
    ext j
    by_cases h : j ∈ l
    · exact congrFun e ⟨j,List.mem_toFinset.mpr h⟩
    exact ((A.enumerate_spec O x hc hne l hl).mp hx).1 _ h |>.trans
      (((A.enumerate_spec O y hc hne l hl).mp hy).1 _ h).symm
  have bound : pats.card ≤ (retained A.normal A.shift A.poly.rows.domain slots).ncard := by
    rw [← Set.ncard_coe_finset]
    exact Set.ncard_le_ncard_of_injOn pref
      (fun x hx => ((A.enumerate_spec O x hc hne l hl).mp hx).2) eq
  let a (j : slots) := A.normal j
  have sub : Set.range a ⊆ Set.range A.normal := by
    rintro _ ⟨j,rfl⟩
    exact ⟨j,rfl⟩
  have rk := Submodule.finrank_mono (Submodule.span_mono (R := ℝ) sub)
  refine (bound.trans (strict_bound a (fun j => A.shift j) A.poly.rows.domain)).trans ?_
  apply (rank_power _ _).trans
  rw [Fintype.card_coe]
  exact (Nat.pow_le_pow_left (Nat.succ_le_succ (slots.card_le_univ.trans hj)) _).trans
    (Nat.pow_le_pow_right (by omega) rk)

def patternBound (N r : ℕ) := (2*N+1)^r

def roundBound (O : LP) (N L r : ℕ) :=
  let count := patternBound N r * 2
  count * O.queryBound (N+2*N+2) L + listWork (2*N) count

def signBound (O : LP) (N L r : ℕ) :=
  listWork (2*N) 1 + 2*N * roundBound O N L r

theorem enumerate_bound (hc : IsCompact A.poly.rows.domain) (hne : A.poly.rows.domain.Nonempty)
    (h : A.Fits b) (hk : Fintype.card K ≤ n) (hj : Fintype.card J ≤ 2*n)
    (hd : Fintype.card D ≤ n) (l : List J) (hl : l.Nodup) :
    (A.enumerate O l).work ≤ listWork (2*n) 1 + l.length * roundBound O n b A.rank := by
  induction l with
  | nil => simp only [enumerate,List.length_nil,zero_mul,add_zero,listWork]; gcongr
  | cons i l ih =>
    have nd := (List.nodup_cons.mp hl).2
    let pairs := (A.enumerate O l).patterns ×ˢ (univ : Finset Bool)
    let Q := O.queryBound (n+2*n+2) b
    have count : pairs.card ≤ patternBound n A.rank * 2 := by
      rw [card_product,card_univ,Fintype.card_bool]
      exact Nat.mul_le_mul_right _ (A.enumerate_count O hc hne l nd hj)
    let slots := (i::l).toFinset
    let call (v : (J → Ordering) × Bool) := O.queryWork (A.test slots (extend i v)) target 0
    have calls : (∑ v ∈ pairs, call v) ≤ patternBound n A.rank * 2 * Q := by
      refine (sum_le_sum (g := fun _ => Q)
        (fun v _ => (A.test_bound O slots (extend i v) hc h hk hj hd).1)).trans ?_
      rw [sum_const,smul_eq_mul]
      exact Nat.mul_le_mul_right _ count
    have costs : listWork (Fintype.card J) pairs.card ≤
        listWork (2*n) (patternBound n A.rank * 2) := by unfold listWork; gcongr
    rw [List.length_cons,Nat.succ_mul l.length,← add_assoc]
    change (A.enumerate O l).work + (∑ v ∈ pairs, call v) + listWork (Fintype.card J) pairs.card ≤ _
    rw [add_assoc]
    exact Nat.add_le_add (ih nd) (Nat.add_le_add calls costs)

def signs := A.enumerate O univ.toList

theorem signs_bound (hc : IsCompact A.poly.rows.domain) (hne : A.poly.rows.domain.Nonempty)
    (h : A.Fits b) (hk : Fintype.card K ≤ n) (hj : Fintype.card J ≤ 2*n)
    (hd : Fintype.card D ≤ n) : (A.signs O).work ≤ signBound O n b A.rank := by
  apply (A.enumerate_bound O hc hne h hk hj hd univ.toList (nodup_toList _)).trans
  rw [length_toList,card_univ]
  exact Nat.add_le_add le_rfl (Nat.mul_le_mul_right _ hj)

theorem signs_spec (hc : IsCompact A.poly.rows.domain) (hne : A.poly.rows.domain.Nonempty) :
    p ∈ (A.signs O).patterns ↔ (fun j : (univ : Finset J) => p j) ∈
      retained A.normal A.shift A.poly.rows.domain univ := by
  rw [signs,A.enumerate_spec O p hc hne _ (nodup_toList _)]
  let ok (t : Finset J) := (fun j : t => p j) ∈ retained A.normal A.shift A.poly.rows.domain t
  change (_ ∧ ok univ.toList.toFinset) ↔ ok univ
  simp

end Tests

namespace Data

variable {K V I D : Type} [Fintype K] [Fintype V] [Fintype I] [Fintype D] (S : Data I V)
  (p : V → ℚ) (T : D → V → ℚ) (Y : Poly K D) (O : LP)

def tests : Tests K (S.Active T × Bool) D where
  poly := Y
  a := fun j k => (S.load T j.1 k).result
  b := fun j => (S.offset p j.1 j.2).result

omit [Fintype K] in
theorem normals : (S.tests p T Y).normal = fun j => ((S.reduced p T).q j.1).b.toLinearMap :=
  funext fun j => LinearMap.ext (fun y => S.load_eval T j.1 y)

theorem signs_exact (hc : IsCompact Y.rows.domain) (hi : (interior Y.rows.domain).Nonempty)
    (u : S.Active T × Bool → Ordering) :
    u ∈ ((S.tests p T Y).signs O).patterns ↔
      ∃! m, (S.reduced p T).reachable Y.rows.domain m ∧ ∀ i j, u (i,j) = (m i).signs j := by
  have shifts : (S.tests p T Y).shift = fun j => ((S.reduced p T).q j.1).offset j.2 :=
    funext fun j => S.offset_cast p T j.1 j.2
  have hne : Y.rows.domain.Nonempty := hi.mono interior_subset
  rw [(S.tests p T Y).signs_spec O u hc hne,normals,shifts]
  exact (S.reduced p T).retained_cells Y.rows.convex hi u

omit [Fintype K] in
theorem rank_eq :
    (S.tests p T Y).rank = Module.finrank ℝ
      (Submodule.span ℝ (Set.range fun i => ((S.reduced p T).q i).b.toLinearMap)) := by
  rw [Tests.rank,normals]
  have e : Set.range (fun j : S.Active T × Bool => ((S.reduced p T).q j.1).b.toLinearMap) =
      Set.range (fun i => ((S.reduced p T).q i).b.toLinearMap) := by
    ext f
    constructor
    · rintro ⟨j,rfl⟩
      exact ⟨j.1,rfl⟩
    rintro ⟨i,rfl⟩
    exact ⟨(i,false),rfl⟩
  rw [e]

omit [Fintype K] in
theorem patterns_bound {n : ℕ} (hi : Fintype.card I ≤ n) :
    Fintype.card ((S.reduced p T).Patterns Y.rows.domain) ≤
      Tests.patternBound n (S.tests p T Y).rank := by
  have h := (S.reduced p T).reachable_count Y.rows.domain
  rw [← Set.fintypeCard_eq_ncard] at h
  rw [Tests.patternBound,rank_eq]
  exact (h.trans (rank_power _ _)).trans (Nat.pow_le_pow_left
    (Nat.succ_le_succ (Nat.mul_le_mul_left 2 ((Fintype.card_subtype_le _).trans hi))) _)

end Data
end Minlp.RecourseWork
