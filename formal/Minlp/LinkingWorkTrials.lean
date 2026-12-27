module

public import Minlp.LinkingWorkBasis

@[expose] public section

/-!
# Exact trials of a symbolic linking basis

Every test is a univariate polynomial. The original variable and product
bounds and the original linking rows are checked again, so a formula
generated at one seed can safely be tried at other factors. Each factor
is either rational or one isolated root. A cross product on two such
roots suffices for comparing objective values.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Polynomial Set
open scoped Classical
open Expr

variable {I J : Type*} (m : Model I J)

namespace Sheet

variable (B : Sheet J)

def nonneg (p q : Expr) := (p.sub q).times B.Q

def leafTests (j : J) :=
  [B.nonneg (B.Z j) ((lit (m.l j)).times B.Q),
   B.nonneg ((lit (m.u j)).times B.Q) (B.Z j),
   B.nonneg (indet.times (B.Z j)) ((lit (m.p j)).times B.Q),
   B.nonneg ((lit (m.q j)).times B.Q) (indet.times (B.Z j))]

theorem nonneg_eval (p q : Expr) {x : ℝ} (hn : B.Q.poly.eval x ≠ 0) :
    0 ≤ (B.nonneg p q).poly.eval x ↔
    q.poly.eval x / B.Q.poly.eval x ≤ p.poly.eval x / B.Q.poly.eval x := by
  simp only [nonneg,Expr.sub,poly,eval_mul,eval_add,eval_neg]
  conv_rhs => rw [← mul_le_mul_iff_left₀ (sq_pos_of_ne_zero hn)]
  rw [sq,← mul_assoc,← mul_assoc,div_mul_cancel₀ _ hn,div_mul_cancel₀ _ hn]
  rw [add_mul,neg_mul,← sub_eq_add_neg,sub_nonneg]

theorem leaf_eval {x : ℝ} (hn : B.Q.poly.eval x ≠ 0) (j : J) :
    (∀ p ∈ B.leafTests m j, 0 ≤ p.poly.eval x) ↔
      (B.point x).2.1 j ∈ Icc (m.l j : ℝ) (m.u j) ∧
      (B.point x).2.2 j ∈ Icc (m.p j : ℝ) (m.q j) := by
  simp [leafTests,nonneg_eval B _ _ hn,poly,hn,point,mem_Icc,mul_div_assoc,and_assoc]

variable [Fintype J]

def rowTest (i : I) :=
  B.nonneg ((line (m.c i) (m.d i)).times B.Q)
    (total fun j => (line (m.A i j) (m.B i j)).times (B.Z j))

theorem row_eval {x : ℝ} (hn : B.Q.poly.eval x ≠ 0) (i : I) :
    0 ≤ (B.rowTest m i).poly.eval x ↔
      m.lhs (B.point x).2.1 (B.point x).2.2 i ≤ m.rhs x i := by
  rw [rowTest,nonneg_eval B _ _ hn]
  simp only [poly,total_poly,eval_finsetSum,eval_mul,line_poly,Model.eval_affine,
    mul_div_cancel_right₀ _ hn,Model.lhs,Model.rhs,point]
  simp only [div_eq_mul_inv,Finset.sum_mul]
  apply iff_of_eq
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  ring

def objective :=
  ((mulX m.α).times B.Q).plus
    (total fun j => (line (m.β j) (m.γ j)).times (B.Z j))

def value (x : ℝ) := (B.objective m).poly.eval x / B.Q.poly.eval x

theorem value_eq {x : ℝ} (hn : B.Q.poly.eval x ≠ 0) :
    B.value m x = m.pay (B.point x) := by
  simp only [value,objective,mulX,poly,total_poly,eval_finsetSum,eval_mul,line_poly,
    Model.eval_affine,eval_add,eval_C,eval_X,add_div,mul_div_cancel_right₀ _ hn,
    Model.pay,Model.obj,point]
  simp only [div_eq_mul_inv,Finset.sum_mul]
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  ring

def critical :=
  (((B.objective m).diff).times B.Q).sub ((B.objective m).times B.Q.diff)

variable [Fintype I]

def tests := scan (B.leafTests m) ++ scan (fun i => [B.rowTest m i])

def second := B.Q :: B.critical m :: B.tests m

def Pass (x : ℝ) := B.Q.poly.eval x ≠ 0 ∧ ∀ p ∈ B.tests m, 0 ≤ p.poly.eval x

theorem pass_iff {integer : Bool} {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b)
    (hi : Model.allowed integer x) :
    B.Pass m x ↔ B.Q.poly.eval x ≠ 0 ∧ B.point x ∈ m.original integer := by
  constructor
  · rintro ⟨hn,h⟩
    refine ⟨hn,hx,hi,fun j => ?_,fun i => (B.row_eval m hn i).mp
      (h _ (List.mem_append_right _ (mem_scan.mpr ⟨i,List.mem_singleton_self _⟩)))⟩
    have hj := (B.leaf_eval m hn j).mp fun p hp =>
      h _ (List.mem_append_left _ (mem_scan.mpr ⟨j,hp⟩))
    exact ⟨hj.1,hj.2,rfl⟩
  · rintro ⟨hn,_,_,leaf,rows⟩
    refine ⟨hn,fun p hp => ?_⟩
    rcases List.mem_append.mp hp with hl|hr
    · obtain ⟨j,hj⟩ := mem_scan.mp hl
      exact (B.leaf_eval m hn j).mpr ⟨(leaf j).1,(leaf j).2.1⟩ p hj
    obtain ⟨i,hp⟩ := mem_scan.mp hr
    rw [List.mem_singleton] at hp
    subst p
    exact (B.row_eval m hn i).mpr (rows i)

theorem pass_stable {l u x : ℝ} (free : ∀ t ∈ Ioo l u, t ∉ zeros (B.second m))
    (hx : x ∈ Ioo l u) (good : B.Pass m x) : ∀ t ∈ Ioo l u, B.Pass m t := by
  intro t ht
  have eq := constant_sign List.mem_cons_self free hx ht
  refine ⟨fun h => good.1 (le_antisymm (eq.2.mpr h.le) (eq.1.mpr h.ge)),
    fun p hp => ?_⟩
  exact (constant_sign (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hp))
    free hx ht).1.mp (good.2 p hp)

end Sheet

/-- The only required property of the sampling routine for correctness. -/
def Samples (r : ℝ → ℝ → ℚ) : Prop := ∀ l u, l < u → (r l u : ℝ) ∈ Ioo l u

def cuts (L : List Expr) := (m.a : ℝ) :: (m.b : ℝ) :: zeros L

def mesh (r : ℝ → ℝ → ℚ) (A : List ℝ) :=
  A ++ A.flatMap fun l => A.flatMap fun u => if l < u then [(r l u : ℝ)] else []

theorem between_mem {l u : ℝ} {A : List ℝ} (hl : l ∈ A) (hu : u ∈ A) (h : l < u)
    (r : ℝ → ℝ → ℚ) : (r l u : ℝ) ∈ mesh r A :=
  List.mem_append_right _ (List.mem_flatMap.mpr ⟨l,hl,List.mem_flatMap.mpr
    ⟨u,hu,by simp [h]⟩⟩)

theorem gap {L : List Expr} {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b)
    (he : x ∉ cuts m L) :
    ∃ l ∈ cuts m L, ∃ u ∈ cuts m L, (m.a : ℝ) ≤ l ∧ u ≤ (m.b : ℝ) ∧
      x ∈ Ioo l u ∧ ∀ y ∈ Ioo l u, y ∉ zeros L := by
  let A := (cuts m L).toFinset
  have ha : (m.a : ℝ) ∈ A := by simp [A,cuts]
  have hb : (m.b : ℝ) ∈ A := by simp [A,cuts]
  have h₁ : (m.a : ℝ) < x := lt_of_le_of_ne hx.1 (fun h => he (h ▸ List.mem_cons_self))
  have h₂ : x < (m.b : ℝ) := lt_of_le_of_ne hx.2
    (fun h => he (h.symm ▸ List.mem_cons_of_mem _ List.mem_cons_self))
  obtain ⟨l,hl,hlo⟩ := Finset.exists_max_image (A.filter (· < x)) id
    ⟨m.a,Finset.mem_filter.mpr ⟨ha,h₁⟩⟩
  obtain ⟨u,hu,hhi⟩ := Finset.exists_min_image (A.filter (x < ·)) id
    ⟨m.b,Finset.mem_filter.mpr ⟨hb,h₂⟩⟩
  obtain ⟨hl,hlx⟩ := Finset.mem_filter.mp hl
  obtain ⟨hu,hxu⟩ := Finset.mem_filter.mp hu
  refine ⟨l,List.mem_toFinset.mp hl,u,List.mem_toFinset.mp hu,
    hlo _ (Finset.mem_filter.mpr ⟨ha,h₁⟩),hhi _ (Finset.mem_filter.mpr ⟨hb,h₂⟩),
    ⟨hlx,hxu⟩,fun y hy hyL => ?_⟩
  have hyA : y ∈ A := List.mem_toFinset.mpr (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hyL))
  rcases lt_trichotomy y x with h|rfl|h
  · exact hy.1.not_ge (hlo _ (Finset.mem_filter.mpr ⟨hyA,h⟩))
  · exact he (List.mem_toFinset.mp hyA)
  · exact hy.2.not_ge (hhi _ (Finset.mem_filter.mpr ⟨hyA,h⟩))

/-- Binary search on a half-open interval of width two to the given power. -/
def bisect (x : ℝ) (z : ℤ) : ℕ → ℤ
  | 0 => z
  | i+1 =>
    let a := z+2^i
    if x < (a : ℝ) then bisect x z i else bisect x a i

theorem bisect_eq (x : ℝ) (z : ℤ) (i : ℕ)
    (h : (z : ℝ) ≤ x) (g : x < (z : ℝ) + 2^i) : bisect x z i = ⌊x⌋ := by
  induction i generalizing z with
  | zero =>
    simp only [bisect,pow_zero] at *
    exact (Int.floor_eq_iff.mpr ⟨h,g⟩).symm
  | succ i ih =>
    rw [bisect]
    split
    next hl => exact ih _ h (by push_cast at hl; exact hl)
    next hr =>
      refine ih _ (le_of_not_gt hr) ?_
      push_cast
      rw [pow_succ] at g
      linarith

def neighbors (b : ℕ) (x : ℝ) :=
  let z := bisect x (-(2^b)) (b+2)
  [((z-1 : ℤ) : ℝ), (z : ℝ), ((z+1 : ℤ) : ℝ)]

theorem neighbors_eq {b : ℕ} (h : m.DataSize b) {x : ℝ} (hx : x ∈ Icc (m.a : ℝ) m.b) :
    neighbors b x = [((⌊x⌋-1 : ℤ) : ℝ), (⌊x⌋ : ℝ), ((⌊x⌋+1 : ℤ) : ℝ)] := by
  have le := (abs_le.mp h.a.magnitude).1.trans hx.1
  have hi := hx.2.trans (abs_le.mp h.bnd.magnitude).2
  rw [neighbors,bisect_eq]
  · push_cast
    exact le
  · push_cast
    rw [pow_add]
    linarith [show 0 < (2 : ℝ)^b by positivity]

def ints (b : ℕ) (A : List ℝ) := A.flatMap fun x =>
  if x ∈ Icc (m.a : ℝ) m.b then neighbors b x else []

def probes (r : ℝ → ℝ → ℚ) (b : ℕ) (integer : Bool) (A : List ℝ) :=
  if integer then ints m b A else mesh r A

theorem casts {b : ℕ} {A : List ℝ} {x : ℝ} (hx : x ∈ ints m b A) : Model.allowed true x := by
  obtain ⟨t,_,ht⟩ := List.mem_flatMap.mp hx
  split at ht
  · simp only [neighbors,List.mem_cons,List.not_mem_nil,or_false] at ht
    intro _
    rcases ht with rfl|rfl|rfl <;> exact ⟨_,rfl⟩
  contradiction

theorem neighbors_mem {b : ℕ} (h : m.DataSize b) {A : List ℝ} {t : ℝ}
    (ht : t ∈ A) (hi : t ∈ Icc (m.a : ℝ) m.b) :
    (⌊t⌋ : ℝ) ∈ ints m b A ∧ ((⌊t⌋+1 : ℤ) : ℝ) ∈ ints m b A ∧
    ((⌈t⌉-1 : ℤ) : ℝ) ∈ ints m b A := by
  have add {x : ℝ} (hx : x ∈ neighbors b t) : x ∈ ints m b A :=
    List.mem_flatMap.mpr ⟨t,ht,by rwa [ite_eq_left hi]⟩
  refine ⟨add ?_,add ?_,add ?_⟩ <;> rw [neighbors_eq m h hi]
  · exact List.mem_cons_of_mem _ List.mem_cons_self
  · exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self)
  have lo : ⌊t⌋ ≤ ⌈t⌉ := Int.floor_le_ceil t
  have up : ⌈t⌉ ≤ ⌊t⌋+1 := Int.ceil_le.mpr (by push_cast; exact (Int.lt_floor_add_one t).le)
  rcases show ⌈t⌉ = ⌊t⌋ ∨ ⌈t⌉ = ⌊t⌋+1 by omega with e|e
  · rw [e]
    exact List.mem_cons_self
  · rw [e,add_sub_cancel_right]
    exact List.mem_cons_of_mem _ List.mem_cons_self

variable [Fintype I] [Fintype J]

def choices (r : ℝ → ℝ → ℚ) (b : ℕ) (integer : Bool) (B : Sheet J) :=
  (probes m r b integer (cuts m (B.second m))).filter fun x =>
    decide (x ∈ Icc (m.a : ℝ) m.b ∧ B.Pass m x)

variable {r : ℝ → ℝ → ℚ} {b : ℕ} {integer : Bool}

theorem choice_valid {B : Sheet J} {x : ℝ} (h : x ∈ choices m r b integer B) :
    B.Q.poly.eval x ≠ 0 ∧ B.point x ∈ m.original integer := by
  obtain ⟨hp,hx⟩ := List.mem_filter.mp h
  obtain ⟨hi,hpass⟩ := of_decide_eq_true hx
  apply (B.pass_iff m hi _).mp hpass
  cases integer
  · intro h; contradiction
  exact casts m hp

/-- Any minimizer on a generated sheet can be replaced by a tested
factor of the same value. The second list includes stationary roots. -/
theorem sheet_hit (sample : Samples r) (hs : m.DataSize b) (B : Sheet J) {x : ℝ}
    (hn : B.Q.poly.eval x ≠ 0) (h : B.point x ∈ m.original integer)
    (best : IsMinOn m.pay (m.original integer) (B.point x)) :
    ∃ y ∈ choices m r b integer B, m.pay (B.point y) = m.pay (B.point x) := by
  have hx : x ∈ Icc (m.a : ℝ) m.b := h.1
  have hi : Model.allowed integer x := h.2.1
  have pass := (B.pass_iff m hx hi).mpr ⟨hn,h⟩
  let A := cuts m (B.second m)
  by_cases he : x ∈ A
  · refine ⟨x,List.mem_filter.mpr ⟨?_,decide_eq_true ⟨hx,pass⟩⟩,rfl⟩
    cases integer
    · exact List.mem_append_left _ he
    obtain ⟨z,hz⟩ := hi rfl
    have e := (neighbors_mem m hs he hx).1
    rw [← hz,Int.floor_intCast,hz] at e
    exact e
  obtain ⟨l,hl,u,hu,al,ub,inside,free⟩ := gap m hx he
  have st := B.pass_stable m free inside pass
  have box (t : ℝ) (ht : t ∈ Ioo l u) : t ∈ Icc (m.a : ℝ) m.b :=
    ⟨al.trans ht.1.le,ht.2.le.trans ub⟩
  let P : Piece := ⟨l,u,(B.objective m).poly,B.Q.poly,fun t ht => (st t ht).1⟩
  have pay (t : ℝ) (ht : t ∈ Ioo l u) : P.value t = m.pay (B.point t) :=
    B.value_eq m (st t ht).1
  have low (t : ℝ) (ht : t ∈ Ioo l u) (hit : Model.allowed integer t) :
      P.value x ≤ P.value t := by
    rw [pay _ inside,pay t ht]
    exact best ((B.pass_iff m (box t ht) hit).mp (st t ht)).2
  have empty : P.rootsInside = ∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro t ht
    obtain ⟨hroot,ht⟩ := Finset.mem_filter.mp ht
    have eq : (B.critical m).poly = P.stationary := by
      simp only [Sheet.critical,Expr.sub,poly,P,Piece.stationary,sub_eq_add_neg]
    apply free t ht
    exact mem_zeros.mpr ⟨B.critical m,List.mem_cons_of_mem _ List.mem_cons_self,
      by rw [eq]; exact Multiset.mem_toFinset.mp hroot⟩
  have lt := inside.1.trans inside.2
  cases integer with
  | false =>
    have constant : P.stationary = 0 := by
      by_contra hh
      obtain ⟨t,ht,_⟩ := P.real_minimum inside (fun t h' => low t h' (by intro e; contradiction))
      simp [Piece.realCandidates,hh,empty] at ht
    have hq := sample l u lt
    refine ⟨_,List.mem_filter.mpr ⟨between_mem hl hu lt r,
      decide_eq_true ⟨box _ hq,st _ hq⟩⟩,?_⟩
    rw [← pay _ hq,← pay _ inside]
    exact P.constant constant hq inside
  | true =>
    obtain ⟨z,hz⟩ := hi rfl
    have hz' : (z : ℝ) ∈ Ioo l u := hz.symm ▸ inside
    obtain ⟨w,hw,eq⟩ := P.int_minimum hz' (fun v hv => by
      rw [hz]
      exact low v hv (fun _ => ⟨v,rfl⟩))
    have hw' := P.int_inside hw
    refine ⟨w,List.mem_filter.mpr ⟨?_,decide_eq_true ⟨box _ hw',st _ hw'⟩⟩,?_⟩
    · have hm : w = ⌊l⌋+1 ∨ w = ⌈u⌉-1 := by
        have hw'' := (Finset.mem_filter.mp hw).1
        simpa [empty,P] using hw''
      rcases hm with rfl|rfl
      · exact (neighbors_mem m hs hl ⟨al,lt.le.trans ub⟩).2.1
      · exact (neighbors_mem m hs hu ⟨al.trans lt.le,ub⟩).2.2
    rw [← pay _ hw',← pay _ inside,eq,hz]

structure Ticket (J : Type*) where
  form : Sheet J
  x : ℝ

def Ticket.point (w : Ticket J) := w.form.point w.x

def Ticket.value (w : Ticket J) := w.form.value m w.x

def collect (r : ℝ → ℝ → ℚ) (b : ℕ) (integer : Bool) (B : Sheet J) :=
  (choices m r b integer B).map fun x => Ticket.mk B x

variable [DecidableEq I]

def seeds (r : ℝ → ℝ → ℚ) (σ : I ↪ J ⊕ I) := mesh r (cuts m (first m σ))

theorem seed_hit (sample : Samples r) (σ : I ↪ J ⊕ I) {x : ℝ}
    (hx : x ∈ Icc (m.a : ℝ) m.b) :
    ∃ y ∈ seeds m r σ, sheet m σ y = sheet m σ x := by
  by_cases he : x ∈ cuts m (first m σ)
  · exact ⟨x,List.mem_append_left _ he,rfl⟩
  obtain ⟨l,hl,u,hu,_,_,inside,free⟩ := gap m hx he
  have h := inside.1.trans inside.2
  exact ⟨_,between_mem hl hu h r,sheet_stable m σ free (sample l u h) inside⟩

def pool (r : ℝ → ℝ → ℚ) (b : ℕ) (integer : Bool) :=
  scan fun σ => (seeds m r σ).flatMap fun y => collect m r b integer (sheet m σ y)

theorem pool_valid {w : Ticket J} (h : w ∈ pool m r b integer) :
    w.form.Q.poly.eval w.x ≠ 0 ∧ w.point ∈ m.original integer ∧ w.value m = m.pay w.point := by
  obtain ⟨σ,hσ⟩ := mem_scan.mp h
  obtain ⟨y,_,hy⟩ := List.mem_flatMap.mp hσ
  obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hy
  obtain ⟨hn,hf⟩ := choice_valid m hx
  exact ⟨hn,hf,Sheet.value_eq m _ hn⟩

theorem pool_hit (sample : Samples r) (hs : m.DataSize b)
    (h : (m.original integer).Nonempty) :
    ∃ w ∈ pool m r b integer, IsMinOn m.pay (m.original integer) w.point := by
  have cont : Continuous m.pay := by unfold Model.pay Model.obj; fun_prop
  obtain ⟨t,ht,hm⟩ := (m.compact_original integer).exists_isMinOn h cont.continuousOn
  obtain ⟨σ,hn,hf,le⟩ := conditional_sheet m (m.projects ht)
  have lo : IsMinOn m.pay (m.original integer) ((sheet m σ t.1).point t.1) :=
    fun _ hx => le.trans (hm hx)
  obtain ⟨x,hx,he⟩ := sheet_hit m sample hs _ hn hf lo
  obtain ⟨y,hy,eq⟩ := seed_hit m sample σ ht.1
  refine ⟨⟨sheet m σ t.1,x⟩,mem_scan.mpr ⟨σ,List.mem_flatMap.mpr ⟨y,hy,?_⟩⟩,?_⟩
  · rw [eq]
    exact List.mem_map.mpr ⟨x,hx,rfl⟩
  · exact fun _ h' => he.trans_le (lo h')

/-- Compare the two rational functions at their own factors. -/
def winner : List (Ticket J) → Option (Ticket J)
  | [] => none
  | w::ws =>
    match winner ws with
    | none => some w
    | some t => if w.value m ≤ t.value m then some w else some t

omit [Fintype I] [DecidableEq I] in
theorem winner_none {ws : List (Ticket J)} (h : winner m ws = none) : ws = [] := by
  cases ws with
  | nil => rfl
  | cons w ws =>
    rw [winner] at h
    cases eq : winner m ws with
    | none => simp [eq] at h
    | some t =>
      simp only [eq] at h
      split at h <;> contradiction

omit [Fintype I] [DecidableEq I] in
theorem winner_best {ws : List (Ticket J)} {v : Ticket J} (h : winner m ws = some v) :
    v ∈ ws ∧ ∀ w ∈ ws, v.value m ≤ w.value m := by
  induction ws generalizing v with
  | nil => contradiction
  | cons w ws ih =>
    rw [winner] at h
    cases eq : winner m ws with
    | none =>
      simp only [eq] at h
      cases h
      simp [winner_none m eq]
    | some t =>
      obtain ⟨ht,lo⟩ := ih eq
      simp only [eq] at h
      split at h
      next h' =>
        cases h
        exact ⟨List.mem_cons_self,fun j hj => (List.mem_cons.mp hj).elim (by rintro rfl; exact le_rfl)
          (fun g => h'.trans (lo j g))⟩
      next h' =>
        cases h
        exact ⟨List.mem_cons_of_mem _ ht,fun j hj => (List.mem_cons.mp hj).elim
          (by rintro rfl; exact le_of_not_ge h') (lo j)⟩

def search (r : ℝ → ℝ → ℚ) (b : ℕ) (integer : Bool) := winner m (pool m r b integer)

theorem exact_search (sample : Samples r) (hs : m.DataSize b) (integer : Bool) :
    match search m r b integer with
    | none => m.original integer = ∅
    | some w => w.point ∈ m.original integer ∧ w.value m = m.pay w.point ∧
        IsMinOn m.pay (m.original integer) w.point ∧
        IsMinOn m.pay (convexHull ℝ (m.original integer)) w.point := by
  unfold search
  cases hw : winner m (pool m r b integer) with
  | none =>
    apply Set.not_nonempty_iff_eq_empty.mp
    intro h
    obtain ⟨w,hm,_⟩ := pool_hit m sample hs h
    simp [winner_none m hw] at hm
  | some w =>
    obtain ⟨hm,lo⟩ := winner_best m hw
    obtain ⟨_,hf,eq⟩ := pool_valid m hm
    obtain ⟨v,hv,best⟩ := pool_hit m sample hs (show (m.original integer).Nonempty from ⟨_,hf⟩)
    have least : IsMinOn m.pay (m.original integer) w.point :=
      fun _ h => eq.symm.trans_le ((lo _ hv).trans (((pool_valid m hv).2.2).trans_le (best h)))
    exact ⟨hf,eq,least,m.hull_minimum least⟩

end Minlp.LinkingOracle.Work
