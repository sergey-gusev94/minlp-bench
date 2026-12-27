module

public import Minlp.ProvenCommonFactorAnchorHulls
public import Minlp.ProvenBorderedZMatrixLifts

@[expose] public section

/-!
# An arithmetic cost model for anchor separation

An expression reads named rational registers, evaluates arithmetic operations,
and can test the sign of the result. A schedule composes such evaluations.
The width parameter bounds the inputs to each expression. Its proof also
bounds all intermediate fractions. A slot reserves 63 arithmetic operations
and one comparison, charged at a fixed polynomial in the working width.
-/

namespace Minlp.AnchorEnvelope.Sweep
open BorderedZ Finset

variable {B W k l : ℕ} {x y : ℚ} {S T U : Set ℚ}

theorem small_abs (h : Small B x) : |x| ≤ (2:ℚ)^B := by
  obtain ⟨a,b,hb,ha,_,rfl⟩ := h
  have hb' : (1:ℤ) ≤ |b| := by have := abs_pos.mpr hb; omega
  rw [abs_div,← Int.cast_abs,← Int.cast_abs]
  exact (div_le_self (by positivity) (by exact_mod_cast hb')).trans (by exact_mod_cast ha)

theorem small_integer (z : ℤ) (h : |(z:ℚ)| ≤ 2^B) : Small B (z:ℚ) :=
  ⟨z,1,one_ne_zero,by exact_mod_cast h,by simp [one_le_pow₀],by simp⟩

theorem small_floor (h : Small B x) : Small (B+1) (⌊x⌋:ℚ) := by
  apply small_integer
  rw [pow_succ]
  have h₁ := abs_le.mp (small_abs h)
  have h₂ := one_le_pow₀ (n := B) (by decide : (1:ℚ) ≤ 2)
  exact abs_le.mpr ⟨by linarith [Int.lt_floor_add_one x],by linarith [Int.floor_le x]⟩

theorem small_ceil (h : Small B x) : Small (B+1) (⌈x⌉:ℚ) := by
  apply small_integer
  rw [pow_succ]
  have h₁ := abs_le.mp (small_abs h)
  have h₂ := one_le_pow₀ (n := B) (by decide : (1:ℚ) ≤ 2)
  exact abs_le.mpr ⟨by linarith [Int.le_ceil x],by linarith [Int.ceil_lt_add_one x]⟩

/-- An expression with its exact rational value and arithmetic operation count. -/
inductive Code (S : Set ℚ) : ℚ → ℕ → Prop
  | read {x : ℚ} (h : x ∈ S) : Code S x 0
  | zero : Code S 0 0
  | one : Code S 1 0
  | two : Code S 2 0
  | neg {x : ℚ} {k : ℕ} (hx : Code S x k) : Code S (-x) (k+1)
  | floor {x : ℚ} {k : ℕ} (hx : Code S x k) : Code S (⌊x⌋:ℚ) (k+1)
  | ceil {x : ℚ} {k : ℕ} (hx : Code S x k) : Code S (⌈x⌉:ℚ) (k+1)
  | add {x y : ℚ} {k l : ℕ} (hx : Code S x k) (hy : Code S y l) : Code S (x+y) (k+l+1)
  | sub {x y : ℚ} {k l : ℕ} (hx : Code S x k) (hy : Code S y l) : Code S (x-y) (k+l+1)
  | mul {x y : ℚ} {k l : ℕ} (hx : Code S x k) (hy : Code S y l) : Code S (x*y) (k+l+1)
  | div {x y : ℚ} {k l : ℕ} (hx : Code S x k) (hy : Code S y l) : Code S (x/y) (k+l+1)

theorem Code.sq (h : Code S x k) : Code S (x^2) (k+k+1) := by
  rw [_root_.sq]
  exact h.mul h

def Bound (S : Set ℚ) (W : ℕ) := ∀ x ∈ S, Small W x

theorem Bound.mono (h : Bound S B) (e : B ≤ W) : Bound S W :=
  fun x hx => (h x hx).mono e

theorem Bound.union (h : Bound S W) (g : Bound T W) : Bound (S ∪ T) W :=
  fun x hx => hx.elim (h x) (g x)

def width (W k : ℕ) := (2*k+1)*(W+2)

private theorem unary : width W k + 1 ≤ width W (k+1) := by
  unfold width
  rw [show 2*(k+1)+1 = 2*k+1+2 by omega]
  simp only [Nat.add_mul]
  omega

private theorem binary : width W k + width W l + 1 ≤ width W (k+l+1) := by
  unfold width
  rw [show 2*(k+l+1)+1 = 2*k+1+(2*l+1)+1 by omega]
  simp only [Nat.add_mul]
  omega

/-- The same bound applies at every subexpression by monotonicity. -/
theorem Code.size (h : Code S x k) (hs : Bound S W) : Small (width W k) x := by
  induction h with
  | read ht => exact (hs _ ht).mono (by simp [width])
  | zero => exact Small.zero _
  | one => exact Small.one _
  | two =>
    have ht : Small 1 2 := by
      simpa using small_integer (B := 1) 2 (by norm_num)
    exact ht.mono (by simp [width])
  | neg _ ih => exact ih.neg.mono ((Nat.le_succ _).trans unary)
  | floor _ ih => exact (small_floor ih).mono unary
  | ceil _ ih => exact (small_ceil ih).mono unary
  | add _ _ i j => exact (i.add j).mono binary
  | sub _ _ i j => exact (i.sub j).mono binary
  | mul _ _ i j => exact (i.mul j).mono ((Nat.le_succ _).trans binary)
  | div _ _ i j => exact (i.div j).mono ((Nat.le_succ _).trans binary)

def Short (S : Set ℚ) (x : ℚ) := ∃ k, Code S x k ∧ k ≤ 63

theorem Code.short (h : Code S x k) (hk : k ≤ 63 := by decide) : Short S x :=
  ⟨k,h,hk⟩

def grow (W : ℕ) := width W 63

theorem grow_le (W : ℕ) : W ≤ grow W := by unfold grow width; omega

theorem grow_mono (h : B ≤ W) : grow B ≤ grow W :=
  Nat.mul_le_mul_left _ (Nat.add_le_add_right h _)

theorem Short.size (h : Short S x) (hs : Bound S W) : Small (grow W) x := by
  obtain ⟨_,e,hk⟩ := h
  exact (e.size hs).mono (Nat.mul_le_mul_right _ (by omega))

/-- A schedule with at most k slots. A slot materializes an expression and
its sign. Restriction permits reusing registers and discarding scratch values. -/
inductive Emits : Set ℚ → ℕ → ℕ → Set ℚ → Prop
  | read {S T : Set ℚ} {W : ℕ} (h : T ⊆ S) : Emits S W 0 T
  | eval {S : Set ℚ} {W : ℕ} {x : ℚ} (hs : Bound S W) (e : Short S x) : Emits S W 1 {x}
  | seq {S T U : Set ℚ} {W k l : ℕ} (a : Emits S W k T) (b : Emits T W l U) : Emits S W (k+l) U
  | keep {S T U : Set ℚ} {W k l : ℕ} (a : Emits S W k T) (b : Emits S W l U) : Emits S W (k+l) (T ∪ U)
  | weaken {S T S' T' : Set ℚ} {W W' k k' : ℕ} (a : Emits S W k T)
      (hs : S ⊆ S') (ht : T' ⊆ T) (hw : W ≤ W') (hk : k ≤ k') : Emits S' W' k' T'

namespace Emits

theorem bound (h : Emits S W k T) (hs : Bound S (grow W)) : Bound T (grow W) := by
  suffices ∀ M ≥ W, Bound S (grow M) → Bound T (grow M) from this W le_rfl hs
  clear hs
  induction h with
  | read ht => exact fun _ _ hs x hx => hs x (ht hx)
  | eval h e =>
    intro M hw _
    simpa [Bound] using e.size (h.mono hw)
  | seq _ _ i j => exact fun M hw hs => j M hw (i M hw hs)
  | keep _ _ i j => exact fun M hw hs => (i M hw hs).union (j M hw hs)
  | weaken _ he ht hw _ ih =>
    exact fun M hm hs x hx => ih M (hw.trans hm) (fun y hy => hs y (he hy)) x (ht hx)

theorem slots (h : Emits S W k T) (e : k ≤ l) : Emits S W l T :=
  h.weaken (Set.Subset.refl _) (Set.Subset.refl _) le_rfl e

theorem raise (h : Emits S B k T) (e : B ≤ W) : Emits S W k T :=
  h.weaken (Set.Subset.refl _) (Set.Subset.refl _) e le_rfl

theorem out (h : Emits S W k T) (e : U ⊆ T) : Emits S W k U :=
  h.weaken (Set.Subset.refl _) e le_rfl le_rfl

theorem start (h : Emits S W k T) (e : S ⊆ U) : Emits U W k T :=
  h.weaken e (Set.Subset.refl _) le_rfl le_rfl

theorem save (h : Emits S W k T) : Emits S W k (S ∪ T) := by
  simpa using (Emits.read (Set.Subset.refl S)).keep h

theorem each {ι : Type*} (s : Finset ι) (f : ι → Set ℚ)
    (h : ∀ i ∈ s, Emits S W k (f i)) :
    Emits S W (s.card*k) (⋃ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp; exact .read (Set.empty_subset _)
  | @insert i s hi ih =>
    have a := h i (mem_insert_self _ _)
    have b := ih fun j hj => h j (mem_insert_of_mem hj)
    rw [card_insert_of_notMem hi,Nat.succ_mul,Nat.add_comm,Finset.set_biUnion_insert]
    exact a.keep b

theorem all {ι : Type*} [Fintype ι] (f : ι → Set ℚ)
    (h : ∀ i, Emits S W k (f i)) :
    Emits S W (Fintype.card ι*k) (⋃ i, f i) := by
  simpa using each univ f (fun i _ => h i)

theorem pair (hs : Bound S W) (hx : Short S x) (hy : Short S y) :
    Emits S W 2 {x,y} := by
  simpa only [Set.singleton_union] using (Emits.eval hs hx).keep (.eval hs hy)

end Emits

/-- Keep a separate bound for running sums. The width is linear in the
number of summands because every partial sum uses each summand at most once. -/
def accum (W N : ℕ) := (N+1)*(grow W+1)

theorem accum_le (W N : ℕ) : grow W ≤ accum W N := by
  unfold accum
  rw [Nat.succ_mul]
  omega

theorem accum_mono {n m : ℕ} (e : n ≤ m) : accum W n ≤ accum W m :=
  Nat.mul_le_mul_right _ (Nat.add_le_add_right e _)

theorem Emits.sum {ι : Type*} {N : ℕ} {f : ι → ℚ} (s : Finset ι) (hn : s.card ≤ N)
    (hs : Bound S W) (h : ∀ i ∈ s, Short S (f i)) :
    Emits S (accum W N) (2*s.card+1) {∑ i ∈ s, f i} := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp only [card_empty,sum_empty,Nat.mul_zero,Nat.zero_add]
    exact (Emits.eval hs Code.zero.short).raise ((grow_le _).trans (accum_le _ _))
  | @insert i s hi ih =>
    rw [card_insert_of_notMem hi] at hn
    have h' := fun j (hj : j ∈ s) => h j (mem_insert_of_mem hj)
    have ha := (ih (by omega) h').save
    have a := Small.sum s fun j hj => (h' j hj).size hs
    have e : s.card*(grow W+1) ≤ accum W N :=
      Nat.mul_le_mul_right _ (by omega)
    have hsum : Bound {∑ j ∈ s, f j} (accum W N) := by simpa [Bound] using a.mono e
    have hb := (hs.mono ((grow_le _).trans (accum_le _ N))).union hsum
    have item := (Emits.eval hs (h i (mem_insert_self _ _))).raise
      ((grow_le _).trans (accum_le _ N))
    have both := ha.keep item
    have hi' : Bound {f i} (accum W N) := by
      simpa [Bound] using ((h i (mem_insert_self _ _)).size hs).mono (accum_le _ N)
    have add := Emits.eval (hb.union hi')
      ((Code.read (x := ∑ j ∈ s, f j) (Or.inl (Or.inr rfl))).add
        (.read (x := f i) (Or.inr rfl))).short
    rw [card_insert_of_notMem hi,sum_insert hi,add_comm (f i)]
    exact (both.seq add).slots (by omega)

end Minlp.AnchorEnvelope.Sweep
