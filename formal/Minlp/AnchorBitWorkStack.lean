module

public import Minlp.AnchorBitWork

@[expose] public section

/-!
# Arithmetic for sorting, the line stack and the emitted atoms

The traces record the signs inspected by the comparison sort and by insertions.
The stack keeps the selected leaf index and orientation. Its atom locations
are strictly decreasing, so the mixed scan can read them in order.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset BorderedZ

variable {n W k : ℕ} {a b m v t : ℚ} {q w : Fin n → ℚ} {S : Set ℚ}

def data (a b m v t : ℚ) (q w : Fin n → ℚ) : Set ℚ :=
  {0,1,a,b,m,v,t} ∪ Set.range q ∪ Set.range w

structure Loaded (S : Set ℚ) (a b m v t : ℚ) (q w : Fin n → ℚ) : Prop where
  zero : 0 ∈ S
  one : 1 ∈ S
  left : a ∈ S
  right : b ∈ S
  mean : m ∈ S
  square : v ∈ S
  recip : t ∈ S
  leaf : ∀ j, q j ∈ S
  moment : ∀ j, w j ∈ S

theorem Loaded.data (a b m v t : ℚ) (q w : Fin n → ℚ) :
    Loaded (Sweep.data a b m v t q w) a b m v t q w := by
  constructor <;> simp [Sweep.data]

theorem Loaded.extend {T : Set ℚ} (h : Loaded S a b m v t q w) (e : S ⊆ T) :
    Loaded T a b m v t q w :=
  ⟨e h.zero,e h.one,e h.left,e h.right,e h.mean,e h.square,e h.recip,
    fun i => e (h.leaf i),fun i => e (h.moment i)⟩

/-- Each new stored number also tests its sign. -/
theorem Emits.cons {x : ℚ} {T : Set ℚ} (hs : Bound S W) (e : Short S x)
    (g : Emits S W k T) : Emits S W (1+k) (insert x T) := by
  rw [← Set.singleton_union]
  exact (.eval hs e : Emits S W _ _).keep g

/-- The six leaf slacks, the orientation test and both complemented coordinates.
The two leaf bounds also detect a parallel line after orientation. -/
def leafTrace (a b m q w : ℚ) : Set ℚ :=
  {q,1-q,w-a*q,b*q-w,(m-w)-a*(1-q),b*(1-q)-(m-w),w-m*q,m-w}

def preTrace (a b m t : ℚ) (q w : Fin n → ℚ) : Set ℚ :=
  {m-a,b-m,(a+b-m)/(a*b)-t} ∪ ⋃ i, leafTrace a b m (q i) (w i)

theorem pre_emits (hs : Bound S W) (h : Loaded S a b m v t q w) :
    Emits S W (3+n*8) (preTrace a b m t q w) := by
  have x := Code.read h.left
  have y := Code.read h.right
  have z := Code.read h.mean
  unfold preTrace
  refine Emits.keep (Emits.cons hs (z.sub x).short
    (Emits.pair hs (y.sub z).short ((((x.add y).sub z).div (x.mul y)).sub
      (.read h.recip)).short)) ?_
  have card : n*8 = Fintype.card (Fin n)*8 := by simp
  rw [card]
  apply Emits.all
  intro i
  have u := Code.read (h.leaf i)
  have r := Code.read (h.moment i)
  have d := Code.one.sub u
  have e := z.sub r
  exact .cons hs u.short (.cons hs d.short (.cons hs (r.sub (x.mul u)).short
    (.cons hs ((y.mul u).sub r).short (.cons hs (e.sub (x.mul d)).short
      (.cons hs ((y.mul d).sub e).short (.pair hs (r.sub (z.mul u)).short e.short))))))

def Known (S : Set ℚ) (x : Line) : Prop := x.q ∈ S ∧ x.w ∈ S

theorem source_known (h : Loaded S a b m v t q w) (i : Fin n) :
    Known (S ∪ preTrace a b m t q w) (source m (q i) (w i) i) := by
  unfold source
  split
  · exact ⟨Or.inl (h.leaf i),Or.inl (h.moment i)⟩
  exact ⟨Or.inr (Or.inr (Set.mem_iUnion.mpr ⟨i,by simp [leafTrace]⟩)),
    Or.inr (Or.inr (Set.mem_iUnion.mpr ⟨i,by simp [leafTrace]⟩))⟩

def mergeTrace : List Line → List Line → Set ℚ
  | [], _ | _, [] => ∅
  | x::xs, y::ys => insert (x.q-y.q)
      (if y.q ≤ x.q then mergeTrace xs (y::ys) else mergeTrace (x::xs) ys)

theorem merge_emits (hs : Bound S W) (A B : List Line)
    (ha : ∀ x ∈ A, Known S x) (hb : ∀ x ∈ B, Known S x) :
    Emits S W (mergeCount A B) (mergeTrace A B) := by
  induction A generalizing B with
  | nil => simp [mergeTrace,mergeCount]; exact .read (Set.empty_subset _)
  | cons x xs ih =>
    induction B with
    | nil => simp [mergeTrace,mergeCount]; exact .read (Set.empty_subset _)
    | cons y ys hj =>
      obtain ⟨xa,xb⟩ := List.forall_mem_cons.mp ha
      obtain ⟨ya,yb⟩ := List.forall_mem_cons.mp hb
      have e := ((Code.read xa.1).sub (.read ya.1)).short
      rw [mergeCount,mergeTrace]
      split
      · rw [Nat.add_comm]
        exact .cons hs e (ih _ xb hb)
      rw [Nat.add_comm]
      exact .cons hs e (hj yb)

def sortTrace : List Line → Set ℚ
  | [] | [_] => ∅
  | x::y::xs =>
    let r := List.MergeSort.Internal.splitInTwo ⟨x::y::xs,rfl⟩
    have _hl := r.1.2
    have _hr := r.2.2
    sortTrace r.1 ∪ sortTrace r.2 ∪
      mergeTrace (r.1.val.mergeSort fun u v => decide (v.q ≤ u.q))
        (r.2.val.mergeSort fun u v => decide (v.q ≤ u.q))
termination_by L => L.length

theorem sort_emits (hs : Bound S W) (L : List Line) (h : ∀ x ∈ L, Known S x) :
    Emits S W (sortCount L) (sortTrace L) := by
  match L with
  | [] | [_] => simp [sortTrace,sortCount]; exact .read (Set.empty_subset _)
  | x::y::xs =>
    let r := List.MergeSort.Internal.splitInTwo ⟨x::y::xs,rfl⟩
    have _hl := r.1.2
    have _hr := r.2.2
    have eq : r.1.val ++ r.2.val = x::y::xs :=
      List.MergeSort.Internal.splitInTwo_fst_append_splitInTwo_snd _
    rw [← eq,List.forall_mem_append] at h
    rw [sortTrace,sortCount]
    exact ((sort_emits hs _ h.1).keep (sort_emits hs _ h.2)).keep
      (merge_emits hs _ _ (by simpa only [List.mem_mergeSort] using h.1)
        (by simpa only [List.mem_mergeSort] using h.2))
termination_by L.length

def Desc (L : Atoms) := L.Pairwise fun x y => y.1 < x.1

def Stack.All (P : Line → Prop) : Stack m → Prop
  | .base => True
  | .step p x => p.All P ∧ P x

def Stack.Good (P : Line → Prop) (s : Stack m) := s.All P ∧ Desc s.atoms

variable {s : Stack m} {x : Line} {P : Line → Prop}

theorem Stack.push_good (h : s.Good P) (hx : P x) : (s.push x).1.Good P := by
  induction s with
  | base => simp [Good,All,Desc,push,atoms,hx]
  | step p y ih =>
    have d := List.pairwise_cons.mp (show Desc ((cross p.top y,p.top.q-y.q)::p.atoms) from h.2)
    rw [push]
    split
    · exact h
    split
    · exact ih ⟨h.1.1,d.2⟩
    rename_i keep
    have e : cross p.top y < cross y x := lt_of_not_ge (fun c => keep (Or.inr c))
    refine ⟨⟨h.1,hx⟩,List.pairwise_cons.mpr ⟨?_,h.2⟩⟩
    rw [atoms,List.forall_mem_cons]
    exact ⟨e,fun z hz => (d.1 z hz).trans e⟩

theorem Stack.sweep_good {L : List Line} (h : s.Good P) (hl : ∀ x ∈ L, P x) :
    (s.sweep L).1.Good P := by
  induction L generalizing s with
  | nil => exact h
  | cons x xs ih =>
    obtain ⟨hx,hxs⟩ := List.forall_mem_cons.mp hl
    exact ih (push_good h hx) hxs

def zeroLine : Line := ⟨0,0,0,false⟩

def Origin (m : ℚ) (q w : Fin n → ℚ) (x : Line) : Prop := x ∈ inputs m q w

private theorem last_push (h : s.Good (Origin m q w)) :
    ∃ p : Stack m, (s.push zeroLine).1 = .step p zeroLine ∧ p.Good (Origin m q w) := by
  induction s with
  | base => exact ⟨_,rfl,h⟩
  | step p y ih =>
    have e : zeroLine.q ≠ y.q := ((inputs_mem y).mp h.1.2).2.1.ne
    rw [Stack.push,ite_eq_right (fun ht => e ht.1)]
    split
    · exact ih ⟨h.1.1,(List.pairwise_cons.mp h.2).2⟩
    exact ⟨_,rfl,h⟩

theorem final_stack (m : ℚ) (q w : Fin n → ℚ) :
    ∃ p : Stack m, (build m q w).1 = .step p zeroLine ∧ p.Good (Origin m q w) ∧
      Desc (build m q w).1.atoms := by
  have h := Stack.sweep_good (s := Stack.base (m := m)) (L := inputs m q w)
    (P := Origin m q w) ⟨trivial,List.Pairwise.nil⟩ (fun _ h => h)
  obtain ⟨p,e,hp⟩ := last_push h
  have g := Stack.sweep_good (s := Stack.base (m := m)) (L := inputs m q w)
    (P := fun x => Origin m q w x ∨ x = zeroLine) ⟨trivial,List.Pairwise.nil⟩
    (fun _ h => Or.inl h)
  exact ⟨p,e,hp,(Stack.push_good g (x := zeroLine) (Or.inr rfl)).2⟩

theorem Desc.unique {L : Atoms} (h : Desc L) {i j : Fin L.length}
    (e : (L.get i).1 = (L.get j).1) : i = j := by
  have d := List.pairwise_iff_getElem.mp h
  rcases lt_trichotomy i j with lt|eq|gt
  · exact ((d i j i.isLt j.isLt lt).ne e.symm).elim
  · exact eq
  exact ((d j i j.isLt i.isLt gt).ne e).elim

theorem Desc.mass_eq {L : Atoms} (h : Desc L) (i : Fin L.length) :
    mass L (L.get i).1 = (L.get i).2 := by
  rw [mass,sum_eq_single_of_mem _ (mem_univ i),ite_eq_left rfl]
  exact fun j _ ne => ite_eq_right (fun e => ne (h.unique e))

theorem Stack.top_known (hm : m ∈ S) (ho : 1 ∈ S) (h : s.All (Known S)) : Known S s.top := by
  cases s with
  | base => exact ⟨ho,hm⟩
  | step _ _ => exact h.2

theorem cross_code {y : Line} (hy : Known S y) (hx : Known S x) : Code S (cross y x) 3 :=
  ((Code.read hy.2).sub (.read hx.2)).div ((Code.read hy.1).sub (.read hx.1))

def Stack.pushTrace (x : Line) : Stack m → Set ℚ
  | .base => ∅
  | .step p y =>
    {x.q-y.q,x.w-y.w,cross y x - cross p.top y} ∪
      if x.q = y.q ∧ x.w < y.w then ∅
      else if x.q = y.q ∨ cross y x ≤ cross p.top y then p.pushTrace x
      else ∅

def Stack.sweepTrace (s : Stack m) : List Line → Set ℚ
  | [] => ∅
  | x::xs => s.pushTrace x ∪ (s.push x).1.sweepTrace xs

theorem Stack.push_emits (hs : Bound S W) (hm : m ∈ S) (ho : 1 ∈ S)
    (h : s.Good (Known S)) (hx : Known S x) :
    Emits S W (3*(s.push x).2) (s.pushTrace x) := by
  induction s with
  | base => exact (Emits.read (Set.empty_subset _)).slots (Nat.zero_le _)
  | step p y ih =>
    have hy := h.1.2
    have hz := top_known hm ho h.1.1
    have step := Emits.cons hs ((Code.read hx.1).sub (.read hy.1)).short
      (Emits.pair hs ((Code.read hx.2).sub (.read hy.2)).short
        ((cross_code hy hx).sub (cross_code hz hy)).short)
    rw [push,pushTrace]
    split
    · rw [Set.union_empty]
      exact step
    split
    · have e := ih ⟨h.1.1,(List.pairwise_cons.mp h.2).2⟩
      refine (step.keep e).slots ?_
      dsimp
      omega
    rw [Set.union_empty]
    exact step

theorem Stack.sweep_emits {L : List Line} (hs : Bound S W) (hm : m ∈ S) (ho : 1 ∈ S)
    (h : s.Good (Known S)) (hl : ∀ x ∈ L, Known S x) :
    Emits S W (3*(s.sweep L).2) (s.sweepTrace L) := by
  induction L generalizing s with
  | nil => simp [sweep,sweepTrace]; exact .read (Set.empty_subset _)
  | cons x xs ih =>
    obtain ⟨hx,hxs⟩ := List.forall_mem_cons.mp hl
    rw [sweep,sweepTrace]
    dsimp only
    rw [Nat.mul_add]
    exact (push_emits hs hm ho h hx).keep (ih (push_good h hx) hxs)

def atomSet (L : Atoms) : Set ℚ := ⋃ z ∈ L, {z.1,z.2}

def Holds (S : Set ℚ) (L : Atoms) := ∀ z ∈ L, z.1 ∈ S ∧ z.2 ∈ S

theorem Holds.get {L : Atoms} (h : Holds S L) (i : Fin L.length) :
    (L.get i).1 ∈ S ∧ (L.get i).2 ∈ S := h _ (List.get_mem _ _)

theorem Holds.support {L : Atoms} (h : Holds S L) (d : Desc L)
    {x : ℚ} (hx : x ∈ support L) : x ∈ S ∧ mass L x ∈ S := by
  obtain ⟨i,_,rfl⟩ := mem_image.mp hx
  rw [d.mass_eq]
  exact h.get i

theorem Stack.atoms_emits (hs : Bound S W) (hm : m ∈ S) (ho : 1 ∈ S)
    (h : s.All (Known S)) :
    Emits S W (2*s.atoms.length) (atomSet s.atoms) := by
  induction s with
  | base => simp [atoms,atomSet]; exact .read (Set.empty_subset _)
  | step p x ih =>
    have hy := top_known hm ho h.1
    have e := Emits.pair hs (cross_code hy h.2).short
      ((Code.read hy.1).sub (.read h.2.1)).short
    rw [atoms,List.length_cons,Nat.mul_succ,Nat.add_comm]
    have eq (z : ℚ × ℚ) (L : Atoms) : atomSet (z::L) = {z.1,z.2} ∪ atomSet L := by
      ext r
      simp only [atomSet,Set.mem_iUnion,List.mem_cons,Set.mem_union]
      grind
    rw [eq]
    exact e.keep (ih h.1)

def stackTrace (m : ℚ) (q w : Fin n → ℚ) : Set ℚ :=
  let initial := Stack.base (m := m)
  let L := inputs m q w
  sortTrace (candidates m q w) ∪
    (initial.sweepTrace L ∪ (initial.sweep L).1.pushTrace zeroLine) ∪
    atomSet (build m q w).1.atoms

def stackSlots (n : ℕ) := n*Nat.clog 2 (n+2) + 14*n+9

/-- The schedule includes the linear and upper tests, all sort comparisons,
the tests inside every retry, and extraction of locations and masses. -/
theorem stack_emits (hs : Bound S W) (h : Loaded S a b m v t q w) :
    Emits S (grow W) (stackSlots n) ((S ∪ preTrace a b m t q w) ∪ stackTrace m q w) := by
  let T := S ∪ preTrace a b m t q w
  have pre := (pre_emits hs h).save
  have ht : Bound T (grow W) := pre.bound (hs.mono (grow_le _))
  have hc : ∀ x ∈ candidates m q w, Known T x := by
    intro x hx
    obtain ⟨⟨i,rfl⟩,_⟩ := (inputs_mem x (m := m) (q := q) (w := w)).mp
      (by simpa only [inputs,List.mem_mergeSort] using hx)
    exact source_known h i
  have hl : ∀ x ∈ inputs m q w, Known T x := by
    simpa only [inputs,List.mem_mergeSort] using hc
  have start := h.extend (show S ⊆ T from Set.subset_union_left)
  have empty : (Stack.base (m := m)).Good (Known T) := ⟨trivial,List.Pairwise.nil⟩
  have hz : Known T zeroLine := ⟨start.zero,start.zero⟩
  have sw := Stack.sweep_emits ht start.mean start.one empty hl
  have sg := Stack.sweep_good empty hl
  have last := Stack.push_emits ht start.mean start.one sg hz
  have hg : (build m q w).1.Good (Known T) := Stack.push_good sg hz
  have ea := Stack.atoms_emits ht start.mean start.one hg.1
  have sc := sort_emits ht _ hc
  have total := ((sc.keep (sw.keep last)).keep ea).save
  refine ((pre.raise (grow_le _)).seq total).slots ?_
  have hc' : (candidates m q w).length ≤ n := candidates_length
  have hl' : (candidates m q w).length ≤ 2^Nat.clog 2 (n+2) :=
    (hc'.trans (by omega : n ≤ n+2)).trans (Nat.le_pow_clog (by decide) _)
  have k := (sortCount_le _ hl').trans (Nat.mul_le_mul_right _ hc')
  have cost := (build_spec m q w).2.2.2.1
  change (Stack.sweep (.base (m := m)) (inputs m q w)).2 +
    ((Stack.sweep (.base (m := m)) (inputs m q w)).1.push zeroLine).2 +
    (build m q w).1.atoms.length ≤ 2*(n+1) at cost
  unfold stackSlots
  omega

def stackStore (S : Set ℚ) (a b m t : ℚ) (q w : Fin n → ℚ) : Set ℚ :=
  (S ∪ preTrace a b m t q w) ∪ stackTrace m q w

theorem stack_holds : Holds (stackStore S a b m t q w) (build m q w).1.atoms := by
  intro z hz
  have e : ({z.1,z.2} : Set ℚ) ⊆ stackStore S a b m t q w := by
    intro x hx
    exact Or.inr (Or.inr (Set.mem_iUnion.mpr ⟨z,Set.mem_iUnion.mpr ⟨hz,hx⟩⟩))
  exact ⟨e (by simp),e (by simp)⟩

end Minlp.AnchorEnvelope.Sweep
