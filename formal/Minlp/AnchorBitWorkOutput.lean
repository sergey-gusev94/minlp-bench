module

public import Minlp.AnchorBitWorkTails

@[expose] public section

/-!
# Arithmetic schedule for a rational reciprocal decomposition

Compute each possible threshold mass once. Compare each leaf mass and its
complement with these bounds. Only the two selected tail moments per leaf
are needed. The final pass outputs all rational graph point coordinates.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

variable {k n j N W : ℕ} {A : Table k} {D : ℚ → Prop} {a b m v t z : ℚ}
  {q w : Fin n → ℚ} {S R : Set ℚ} {L : Atoms} {G : Set (Point n)}

theorem Emits.rows (f : Fin k → Set ℚ) (h : ∀ i, Emits S W j (f i)) :
    Emits S W (k*j) (⋃ i, f i) := by simpa using Emits.all f h

theorem Emits.total {f : Fin k → ℚ} (hn : k ≤ N) (hs : Bound S W)
    (h : ∀ i, Short S (f i)) :
    Emits S (accum W N) (2*k+1) {∑ i, f i} := by
  simpa using Emits.sum (f := f) (N := N) univ (by simpa) hs (fun i _ => h i)

theorem Emits.next {k l : ℕ} {U : Set ℚ} (x : Emits S W k R)
    (y : Emits R (grow W) l U) : Emits S (grow W) (k+l) U :=
  (x.raise (grow_le _)).seq y

def Table.cells (A : Table k) : Set ℚ := ⋃ i, {A.x i,A.p i}

theorem raw_emits (h : Holds S L) : Emits S W (L.length*2) (raw L).cells := by
  apply Emits.rows
  intro i
  have e : ({(raw L).x i,(raw L).p i} : Set ℚ) ⊆ S := by
    intro y hy
    rcases hy with rfl|rfl
    · exact (h.get i).1
    exact (h.get i).2
  exact (Emits.read e).slots (by decide)

theorem round_emits (h : Holds S L) (hs : Bound S W) :
    Emits S W ((L.length+L.length)*2) (roundTable L).cells := by
  apply Emits.rows
  intro i
  refine Fin.addCases (fun j => ?_) (fun j => ?_) i
  · have x := Code.read (h.get j).1
    have p := Code.read (h.get j).2
    simp only [roundTable,Fin.append_left]
    exact Emits.pair hs x.floor.short (p.mul (.sub .one (x.sub x.floor))).short
  have x := Code.read (h.get j).1
  have p := Code.read (h.get j).2
  simp only [roundTable,Fin.append_right]
  exact Emits.pair hs x.ceil.short (p.mul (x.sub x.floor)).short

theorem Code.ratio {u v t : ℚ} {i j l : ℕ} (x : Code S u i) (y : Code S v j)
    (z : Code S t l) : Code S (Sweep.ratio u v t) ((l+i+1)+(j+i+1)+1) :=
  (z.sub x).div (y.sub x)

def Table.Stored (A : Table k) (S : Set ℚ) := ∀ i, A.x i ∈ S ∧ A.p i ∈ S

theorem Table.stored (h : A.cells ⊆ S) : A.Stored S := by
  intro i
  exact ⟨h (Set.mem_iUnion.mpr ⟨i,Or.inl rfl⟩),
    h (Set.mem_iUnion.mpr ⟨i,Or.inr rfl⟩)⟩

theorem Table.Stored.extend (h : A.Stored S) (e : S ⊆ R) : A.Stored R :=
  fun i => ⟨e (h i).1,e (h i).2⟩

theorem Table.mix_emits (hs : Bound S W) (d : Loaded S a b m v t q w)
    (h : A.Stored S) (hz : z ∈ S) :
    Emits S W ((k+2)*2) (A.mix a b m (ratio z ((a+b-m)/(a*b)) t)).cells := by
  apply Emits.rows
  intro i
  have x := Code.read d.left
  have y := Code.read d.right
  have u := Code.read d.mean
  have r := (Code.read hz).ratio (((x.add y).sub u).div (x.mul y)) (.read d.recip)
  refine Fin.cases ?_ (fun l => Fin.cases ?_ (fun j => ?_) l) i <;> simp only
    [mix,Fin.cons_zero,Fin.cons_succ]
  · exact Emits.pair hs y.short (r.mul ((u.sub x).div (y.sub x))).short
  · exact Emits.pair hs x.short (r.mul ((y.sub u).div (y.sub x))).short
  exact Emits.pair hs (Code.read (h _).1).short
    ((Code.one.sub r).mul (.read (h _).2)).short

namespace Table

def levels (A : Table k) : Set ℚ :=
  (⋃ i, ⋃ j, {A.x i-A.x j}) ∪ ⋃ i, {A.above i,A.ties i}

def limits (A : Table k) (q : Fin n → ℚ) : Set ℚ :=
  ⋃ j, ⋃ i, {q j-A.above i,A.above i+A.ties i-q j,
    (1-q j)-A.above i,A.above i+A.ties i-(1-q j)}

theorem levels_emits (hn : k ≤ N) (hs : Bound S W) (h : A.Stored S) :
    Emits S (accum W N) (k*k+k*(4*k+2)) A.levels := by
  have e : k*k = k*(k*1) := by simp
  unfold levels
  rw [e]
  refine Emits.keep ?_ ?_
  · refine Emits.rows _ (fun i => Emits.rows _ (fun j => ?_))
    exact (Emits.eval hs ((Code.read (h i).1).sub (.read (h j).1)).short).raise
      ((grow_le _).trans (accum_le _ _))
  rw [show 4*k+2 = (2*k+1)+(2*k+1) by omega]
  refine Emits.rows _ (fun i => ?_)
  rw [← Set.singleton_union]
  refine Emits.keep (Emits.total (f := fun j => if A.x i < A.x j then A.p j else 0) hn hs ?_)
    (Emits.total (f := fun j => if A.x i = A.x j then A.p j else 0) hn hs ?_)
  all_goals
    intro j
    split
    · exact (Code.read (h j).2).short
    exact Code.zero.short

theorem limits_emits (hs : Bound S W) (d : Loaded S a b m v t q w)
    (h : A.levels ⊆ S) :
    Emits S W (n*(k*4)) (A.limits q) := by
  refine Emits.rows _ (fun j => Emits.rows _ (fun i => ?_))
  have x := Code.read (d.leaf j)
  have y := Code.one.sub x
  have u := Code.read (h (show A.above i ∈ A.levels from
    Or.inr (Set.mem_iUnion.mpr ⟨i,Or.inl rfl⟩)))
  have p := Code.read (h (show A.ties i ∈ A.levels from
    Or.inr (Set.mem_iUnion.mpr ⟨i,Or.inr rfl⟩)))
  have r := u.add p
  exact .cons hs (x.sub u).short (.cons hs (r.sub x).short
    (.pair hs (y.sub u).short (r.sub y).short))

def values (A : Table k) (q : Fin n → ℚ) (u l : Fin n → Fin k) : Set ℚ :=
  ⋃ j, {A.mom (A.tail (q j) (u j)),A.mom (A.bottom (q j) (l j))}

theorem tail_cost (hx : A.Stored S) (hl : A.levels ⊆ S)
    (hz : z ∈ S) (i j : Fin k) :
    (∃ e ≤ 6, Code S (A.tail z i j) e) ∧
    (∃ e ≤ 8, Code S (A.bottom z i j) e) := by
  have f := Code.read hz
  have p := Code.read (hx j).2
  have u := Code.read (hl (show A.above i ∈ A.levels from
    Or.inr (Set.mem_iUnion.mpr ⟨i,Or.inl rfl⟩)))
  have v := Code.read (hl (show A.ties i ∈ A.levels from
    Or.inr (Set.mem_iUnion.mpr ⟨i,Or.inr rfl⟩)))
  simp only [bottom,tail]
  split
  · exact ⟨⟨_,by decide,p⟩,⟨_,by decide,p.sub p⟩⟩
  split
  · exact ⟨⟨_,by decide,(u.ratio (u.add v) f).mul p⟩,
      ⟨_,by decide,p.sub ((u.ratio (u.add v) (Code.one.sub f)).mul p)⟩⟩
  exact ⟨⟨_,by decide,.zero⟩,⟨_,by decide,p.sub .zero⟩⟩

theorem values_emits (hn : k ≤ N) (hs : Bound S W) (d : Loaded S a b m v t q w)
    (hx : A.Stored S) (hl : A.levels ⊆ S) (u l : Fin n → Fin k) :
    Emits S (accum W N) (n*(4*k+2)) (A.values q u l) := by
  rw [show 4*k+2 = (2*k+1)+(2*k+1) by omega]
  refine Emits.rows _ (fun j => ?_)
  rw [← Set.singleton_union]
  unfold mom
  refine Emits.keep (Emits.total hn hs ?_) (Emits.total hn hs ?_)
  · intro i
    obtain ⟨_,_,e⟩ := (tail_cost hx hl (d.leaf j) (u j) i).1
    exact (e.mul (.read (hx i).1)).short (by omega)
  intro i
  obtain ⟨_,_,e⟩ := (tail_cost hx hl (d.leaf j) (l j) i).2
  exact (e.mul (.read (hx i).1)).short (by omega)

end Table

namespace Table

theorem result_emits (hs : Bound S W) (d : Loaded S a b m v t q w)
    (hx : A.Stored S) (hl : A.levels ⊆ S) {u l : Fin n → Fin k}
    (hv : A.values q u l ⊆ S) :
    Emits S W (k*(3+n*2)) (A.result q w u l) := by
  refine Emits.rows _ (fun i => ?_)
  have x := Code.read (hx i).1
  have p := Code.read (hx i).2
  refine Emits.keep (Emits.cons hs p.short (.pair hs x.short (Code.one.div x).short))
    (Emits.rows _ (fun j => ?_))
  obtain ⟨_,_,upper⟩ := (tail_cost hx hl (d.leaf j) (u j) i).1
  obtain ⟨_,_,lower⟩ := (tail_cost hx hl (d.leaf j) (l j) i).2
  have hi := Code.read (hv (show A.mom (A.tail (q j) (u j)) ∈ A.values q u l from
    Set.mem_iUnion.mpr ⟨j,Or.inl rfl⟩))
  have lo := Code.read (hv (show A.mom (A.bottom (q j) (l j)) ∈ A.values q u l from
    Set.mem_iUnion.mpr ⟨j,Or.inr rfl⟩))
  have r := lo.ratio hi (.read (d.moment j))
  have y := (((Code.one.sub r).mul lower).add (r.mul upper)).div p
  exact .pair hs (y.short (by omega)) ((x.mul y).short (by omega))

def tableSlots (k n : ℕ) := k*k+k*(4*k+2)+n*(k*4)+n*(4*k+2)+k*(3+n*2)
def tableWidth (N W : ℕ) := grow (accum (grow (accum W N)) N)

theorem tableSlots_mono (hn : k ≤ N) (n : ℕ) : tableSlots k n ≤ tableSlots N n := by
  unfold tableSlots
  have e : 4*k+2 ≤ 4*N+2 := by omega
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add (Nat.mul_le_mul hn hn) (Nat.mul_le_mul hn e))
    (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hn))) (Nat.mul_le_mul_left _ e))
    (Nat.mul_le_mul_right _ hn)

theorem tableWidth_le (N W : ℕ) : grow W ≤ tableWidth N W :=
  (accum_le _ _).trans ((grow_le _).trans
    ((grow_le _).trans ((accum_le _ _).trans (grow_le _))))

/-- The chosen thresholds are among the tested rows, including when several
atoms have the same location. Every choice meeting the tests works. -/
theorem Ready.output_schedule (h : A.Ready D a b m t q w)
    (hg : Realizes G D a b) (hn : k ≤ N) (hs : Bound S W)
    (d : Loaded S a b m v t q w) (hx : A.Stored S) (lin : linear a b m q w) :
    ∃ R, Emits S (tableWidth N W) (tableSlots N n) R ∧
      A.levels ⊆ R ∧ A.limits q ⊆ R ∧ Outputs R G k m t q w := by
  have q₀ (j) : q j ∈ Set.Icc (0:ℚ) 1 := ⟨(lin.2.2 j).1,(lin.2.2 j).2.1⟩
  have q₁ (j) : 1-q j ∈ Set.Icc (0:ℚ) 1 :=
    ⟨sub_nonneg.mpr (q₀ j).2,sub_le_self _ (q₀ j).1⟩
  choose u hu using fun j => h.threshold (q₀ j)
  choose l hl using fun j => h.threshold (q₁ j)
  let R := S ∪ A.levels
  let H := grow (accum W N)
  have a₁ := (levels_emits hn hs hx).save
  have h₁ : Bound R H := a₁.bound
    (hs.mono ((grow_le _).trans ((accum_le _ _).trans (grow_le _))))
  have r : S ⊆ R := Set.subset_union_left
  have lev : A.levels ⊆ R := Set.subset_union_right
  have d₁ := d.extend r
  have b₁ := limits_emits h₁ d₁ lev
  have b₂ := values_emits hn h₁ d₁ (hx.extend r) lev u l
  have eh : H ≤ accum H N := (grow_le _).trans (accum_le _ _)
  let V := (R ∪ A.limits q) ∪ A.values q u l
  have a₂ : Emits S (accum H N) (k*k+k*(4*k+2)+n*(k*4)+n*(4*k+2)) V :=
    ((a₁.next b₁.save).raise eh).seq ((b₂.start
      (show R ⊆ R ∪ A.limits q from Set.subset_union_left)).save)
  have h₂ : Bound V (tableWidth N W) := a₂.bound (hs.mono ((grow_le _).trans (tableWidth_le _ _)))
  have c : R ⊆ V := fun _ e => Or.inl (Or.inl e)
  have a₃ := result_emits h₂ (d₁.extend c) (hx.extend (r.trans c))
    (lev.trans c) (show A.values q u l ⊆ V from Set.subset_union_right)
  refine ⟨V ∪ A.result q w u l,(a₂.next a₃.save).slots (tableSlots_mono hn n),
    fun _ e => Or.inl (c (lev e)),fun _ e => Or.inl (Or.inl (Or.inr e)),
    h.output hg hu hl Set.subset_union_right⟩

end Table

end Minlp.AnchorEnvelope.Sweep
